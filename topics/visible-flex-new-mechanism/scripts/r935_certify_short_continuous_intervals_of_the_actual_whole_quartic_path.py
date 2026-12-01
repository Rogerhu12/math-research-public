"""Continuous initial portions of the same stored path, with explicit dyadic load and amplitude."""
from fractions import Fraction as Q


def add(*a):return tuple(sum(x[i] for x in a) for i in range(3))


def product(a,b):
    return a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]


def scale(a,s):return tuple(abs(s)*x for x in a)


def invpower(k):
    # U^{-k/2}, U=b+(1-b)z^2, for |z|<=1 and U>=1/16.
    return 4**k,k*4**(k+2),k*4**(k+2)+k*(k+2)*4**(k+4)


def leg(j,der=0):
    # Markov's inequality on [-1,1] and |P_j|<=1. Apply it also to each derivative.
    def bound(q):
        if q>j:return 0
        ans=1
        for k in range(q):ans*=(j-k)**2
        return ans
    return tuple(bound(der+k) for k in range(3))


def ambient_bounds(model,modes):
    Z=(1,1,0);S=(1,2,2)
    A=add(*[scale(leg(j),Q.from_float(x)) for j,x in enumerate(model['A'])])
    Ap=add(*[scale(leg(j,1),Q.from_float(x)) for j,x in enumerate(model['A'])])
    A0=product(A,invpower(3))
    Cv=scale(add(scale(product(product(Z,A),invpower(1)),6),
                       product(product(S,Ap),invpower(1)),
                       scale(product(product(product(S,Z),A),invpower(3)),3)),Q(1,4))
    # |D^i(X^2-Y^2)|<=1,2,2 on the physical unit ball.
    horizontal=product(A0,(1,3,6));vertical=product(Cv,(1,2,2))
    out=[add(horizontal,horizontal,vertical)]
    for j,k,h in modes:
        # Re/Im (X+iY)^k/U^{k/2} times a real Legendre polynomial in physical z.
        bound=product(product(leg(j),invpower(k)),(1,k,k*(k-1)))
        out.extend([bound]*3)
    return out


def prefix(model,modes,poly,initial,positive):
    tau0=Q(initial['tau'])
    if not initial['whole_initial_reach'] or tau0<=Q(1,5):
        return dict(proof='pending initial directed covering at a radius strictly above 1/5')
    if not positive['complete'] or not positive['all_odd_coefficients_exact_zero']:
        return dict(proof='pending positivity of the actual first analytic mode')
    if any(float(x)!=0. for x in poly[0]) or any(float(x)!=0. for x in poly[1][1:]):
        raise ValueError('the actual first coefficient is not precisely the twofold direction')
    h=abs(Q.from_float(float(poly[1][0])))
    if not h:return dict(proof='zero radial coefficient')
    # A need not equal exactly 1 after the finite normalization. Compute A(0) over Q.
    weights=[Q.from_float(float(x)) for x in model['A']]
    f0,f1=Q(1),Q(0);az=weights[0]
    for j in range(2,len(weights)):
        f2=-Q(j-1,j)*f0;az+=weights[j]*f2;f0,f1=f1,f2
    if az<=0:return dict(proof='nonpositive center value')
    lead=h*az
    bounds=ambient_bounds(model,modes)
    B=[add(*[scale(m,Q.from_float(float(a))) for m,a in zip(bounds,c)]) for c in poly[1:]]
    def report(t,eta):
        E=add(*[scale(v,t**k) for k,v in enumerate(B,1)]);L,H=E[1:]
        rem=sum(v[0]*t**k for k,v in enumerate(B[1:],2))
        reach=(1-L)**2*tau0/(1+L+tau0*H)
        ok=(L<1 and reach>Q(1,5) and 2*L+L*L<=eta and lead*t<Q(1,4) and rem<lead*t/2)
        return ok,dict(load_dyadic=str(t),uniform_full_material_gram_upper=str(2*L+L*L),
                reach_lower=str(reach),material_lower_over_D0=str((lead*t-rem)/2),
                strict_image_change_at_some_time=True)
    levels=[]
    for asked in (Q(1,10**6),Q(1,10**12),Q(1,2**48)):
        t=Q(1)
        for k in range(500):
            ok,r=report(t,asked)
            if ok:levels.append(dict(requested=str(asked),**r));break
            t/=2
        else:levels.append(dict(requested=str(asked),unresolved=True))
    return dict(proof='continuous short initial intervals of this actual whole polynomial only',
                all_time_loads_start_at_zero=True,D0=2,center_mode=str(az),global_macro_threshold_certified=False,
                levels=levels)
