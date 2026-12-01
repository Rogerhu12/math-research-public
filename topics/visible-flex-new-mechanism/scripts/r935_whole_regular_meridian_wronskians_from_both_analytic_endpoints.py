"""Directed pole-to-center Wronskians for the finitely many higher regular meridian harmonics."""
from fractions import Fraction as Q
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,ONE,ZERO,DEN


def plus(a,b):
    out=[ZERO]*max(len(a),len(b))
    for j,v in enumerate(a):out[j]+=v
    for j,v in enumerate(b):out[j]+=v
    return out


def scaled(a,t):return [v*t for v in a]


def times(a,b):
    out=[ZERO]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out


def polys(b,k,center,direction):
    v=[Box.exact(center),Box.exact(direction)];S=plus([ONE],scaled(v,-1))
    U=plus([b],scaled(v,1-b));U2=times(U,U);p=k*k-1
    A=scaled(times(times(v,S),U2),4)
    B=scaled(times(plus(scaled(S,2),scaled(v,-4*(k+1))),U2),direction)
    C=plus(plus(scaled(U2,-k*(k+1)),scaled(S,p*b*(1-b))),scaled(times(v,U),-2*p*(1-b)))
    return A,B,C


def positive_lower(x):return Q(x.a,DEN)


def magnitude(x):return Q(x.mag(),DEN)


def shrink(Y):
    # Change coordinates on the projective line only where the denominator is proved nonzero.
    scores=[max(u.a,-u.b) for u in Y];j=0 if scores[0]>scores[1] else 1
    if scores[j]<=0:return Y
    if j==0:return [ONE,Y[1]/Y[0]]
    return [Y[0]/Y[1],ONE]


def engine(poly,X,singular,x,r,N):
    A,B,C=poly;shift=1 if singular else 2;lead=positive_lower(A[1 if singular else 0])
    if lead<=0:raise ValueError('unresolved local analytic leading coefficient')
    if singular and (A[0].a!=0 or A[0].b!=0 or B[0].a<=0):
        raise ValueError('unresolved regular singular edge')
    if singular:
        major=sum(magnitude(v)*r**(j-1) for j,v in enumerate(A) if j>=2)
        major+=sum(magnitude(v)*r**j for j,v in enumerate(B) if j>=1)/(N+1)
        major+=sum(magnitude(v)*r**(j+1) for j,v in enumerate(C))/(N*(N+1))
    else:
        major=sum(magnitude(v)*r**j for j,v in enumerate(A) if j)
        major+=sum(magnitude(v)*r**(j+1) for j,v in enumerate(B))/(N+2)
        major+=sum(magnitude(v)*r**(j+2) for j,v in enumerate(C))/((N+1)*(N+2))
    if major>=lead:raise ValueError('choose a shorter radius for the recurrence majorant')
    coeff=list(X)
    for n in range(N):
        j0=n+shift;rhs=ZERO
        for j,v in enumerate(A):
            i=n+2-j
            if 2<=i<j0:rhs+=i*(i-1)*v*coeff[i]
        for j,v in enumerate(B):
            i=n+1-j
            if 1<=i<j0:rhs+=i*v*coeff[i]
        for j,v in enumerate(C):
            i=n-j
            if i>=0:rhs+=v*coeff[i]
        den=(n+1)*(n*A[1]+B[0]) if singular else (n+1)*(n+2)*A[0]
        coeff.append(-rhs/den)
    top=len(coeff)-1;span=max(len(A),len(B),len(C))+2
    M=max(magnitude(coeff[j])*r**j for j in range(max(0,top-span),top+1));t=x/r
    er=M*t**(top+1)/(1-t);ed=M/r*(t**top*((top+1)-top*t))/(1-t)**2
    y=dy=ZERO
    for j in range(top,-1,-1):
        if j:dy=dy*x+j*coeff[j]
        y=y*x+coeff[j]
    return [y+Box.bounds(-er,er),dy+Box.bounds(-ed,ed)]


def step(b,k,v,direct,singular,x,Y,opt):
    poly=polys(b,k,v,direct)
    for m in opt['radii_factors']:
        r=x*Q(m)
        if r<=x:continue
        try:return shrink(engine(poly,Y,singular,x,r,opt['terms']))
        except ValueError:continue
    if x<=Q(1,opt['max_split']):raise ValueError('no proved analytic radius at prescribed minimum step')
    h=x/2;mid=step(b,k,v,direct,singular,h,Y,opt)
    return step(b,k,v+direct*h,direct,False,h,mid,opt)


def one(b,k,options):
    reports=[]
    for opt in options:
        try:
            def transfer(direction):
                center=Q(0 if direction==1 else 1);Y=[ONE]
                N=opt['half_steps'];h=Q(1,2*N)
                for j in range(N):
                    Y=step(b,k,center+direction*j*h,direction,j==0,h,Y,opt)
                return Y
            l=transfer(1);r=transfer(-1)
            # Right derivative uses proximity to the pole, x=1-v.
            W=l[0]*r[1]+l[1]*r[0]
            reports.append(dict(options=opt,left=[x.serialized() for x in l],right=[x.serialized() for x in r],
                                signed_wronskian_with_projective_gauges=W.serialized(),excludes_zero=W.a>0 or W.b<0))
            if reports[-1]['excludes_zero']:break
        except ValueError as ex:reports.append(dict(options=opt,error=str(ex),excludes_zero=False))
    return dict(k=k,attempts=reports,even_regular_inverse=reports[-1]['excludes_zero'])
