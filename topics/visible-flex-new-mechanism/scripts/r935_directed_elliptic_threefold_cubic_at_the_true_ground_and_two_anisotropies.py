"""Directed cubic coefficients for the true threefold ground on a positive horizontal ellipse."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product as signs
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,D,T2,DEN,ZERO,ONE,Table,whole_range,F,basis,combine
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import trim,plus,scale,product,derivative


def power(v,n):
    a=1
    for i in range(n):a=a*v
    return a


def reference(lo,hi,A):
    V=[0,1];S=[1,-1];ap=derivative(A);app=derivative(ap)
    def numerator(b):
        U=[b,1-b];uu=product(U,U)
        c=plus(scale(uu,-12),scale(S,8*b*(1-b)),scale(product(V,U),-16*(1-b)))
        return plus(scale(product(product(V,S),product(uu,app)),4),product(product(plus(scale(S,2),scale(V,-16)),uu),ap),product(c,A))
    m=numerator(lo);plus1=numerator(lo+1);minus1=numerator(lo-1)
    d=scale(plus(plus1,scale(minus1,-1)),Q(1,2));dd=plus(scale(plus(plus1,minus1),Q(1,2)),scale(m,-1))
    mag=lambda p:max(abs(v) for v in whole_range(p))
    amin,amax=whole_range(A);eta=(mag(m)+(hi-lo)*mag(d)+(hi-lo)**2*mag(dd))/(lo**2*amin)
    e=eta*(amax/amin)**2
    if amin<=0 or e>=1:raise ValueError('directed eigenfunction reference unresolved')
    rel=e/(1-e);B=plus(scale(A,-4),scale(product(S,ap),2))
    even=lambda a:[a[i//2] if i%2==0 else Q(0) for i in range(2*len(a)-1)]
    return even(A),[0]+even(B),Box.bounds(-amax*rel,amax*rel),Box.bounds(-(mag(B)+amax)*rel,(mag(B)+amax)*rel),dict(eta=str(eta),ratio=str(rel))


@lru_cache(maxsize=None)
def harmonic(tags):
    # Twice the exact constant Fourier coefficient of the stated real trig product.
    j=sum(t[0]=='s' for t in tags)
    if j%2:return 0
    a=0
    for s in signs((-1,1),repeat=len(tags)):
        if sum(x*k for x,(_,k) in zip(s,tags)):continue
        d=1
        for x,(t,k) in zip(s,tags):
            if t=='s':d*=x
        a+=d
    return Q(2*((-1)**(j//2))*a,2**len(tags))


def angular(k,proj,left,right,s,q,u,weight):
    cos=('c',2);sin=('s',2);v=Q(8,3);m=3
    terms=[]
    for i,j,f,extra in ((0,0,s,()),(0,0,q,(cos,)),(1,1,s,()),(1,1,-q,(cos,)),(0,1,-q,(sin,)),(1,0,-q,(sin,)),(2,2,u,())):
        if not f:continue
        x,a=left[i];y,b=right[j]
        v0=harmonic((proj,a,b)+extra)
        if v0:terms.append((x*y)*(f*v0)*(weight if i<2 else 1))
    return sum(terms,0)


def cubic(k,z,S,R,T,L,A,B,C,E,fields,s,q,u):
    fs,qs,f1,q1,hs,h1=fields;m=3;v=Q(8,3);c=('c',m);n=('s',m);a=('c',k);b=('s',k)
    vz=[(B,c),(-B/3,n),(E,c)];vp=[(-v*A,n),(0,c),(-3*C,n)]
    wz=[(f1,a),(q1,b),(h1,a)];wp=[(-k*fs-qs,b),(k*qs+fs,a),(-k*hs,b)]
    def dot(pr,U,V):return angular(k,pr,U,V,s,q,u,S)
    return -9*A/R*dot(c,vz,wz)+3*(B/R-A*T/(R*R))*(dot(n,vz,wp)+dot(n,vp,wz))-9*A*L/R*dot(c,vp,wp)


def geometry(z,A,B,b):
    S=1-z*z;R=(b+(1-b)*z*z).sqrt();T=-z*R+S*(1-b)*z/R
    L=-1+b*(1-b)*S*S/power(R,4)-2*(1-b)*z*z*S/(R*R)
    C=-(R*B+8*T*A)/9;E=-T*B
    return S,R,T,L,C,E


def force(k,z,A,B,b,s,q,u):
    S,R,T,L,C,E=geometry(z,A,B,b);v=Q(8,3)
    if k in (0,6):
        F=(s*S*v*v*A*A+9*u*C*C)/(4*R)
        if k==0:return -F,0,-(Q(10,9)*s*S*B*B+u*E*E)/4
        return F,(s*S*v*A*B+3*u*C*E)/2,-(Q(8,9)*s*S*B*B+u*E*E)/4
    a,beta,d={2:(Q(1,2),Q(4,9),Q(1,6)),4:(Q(-1,4),Q(4,9),Q(1,3)),8:(Q(-1,4),Q(1,9),Q(1,6))}[k]
    return -q*S*v*v*a*A*A/(2*R),q*S*d*v*A*B,-q*S*beta*B*B/2


def one(k,z,A,B,b,W,Wp,Wpp,s,q,u):
    S,R,T,L,C,E=geometry(z,A,B,b);zz=D(z,S);AA=D(A,B+4*z*A);BB=D(B,2*z*B-8*L*A)
    SS,RR,TT,LL,CC,EE=geometry(zz,AA,BB,b)
    Z=D(zz,SS);A2=D(AA,BB+4*zz*AA);B2=D(BB,2*zz*BB-8*LL*AA)
    f,J,H=force(k,Z,A2,B2,b,s,q,u);g=-5*zz*f.x+f.d
    if k==0:
        vals=(S*f.x.x,0,S*g.x,0,0,S*H.x.x-T*S*g.x)
        return (0,0,0,S*S*cubic(k,z,S,R,T,L,A,B,C,E,vals,s,q,u))
    w=D(W,S*Wp);dw=D(Wp,S*Wpp);jw=-(k+1)*zz*w+SS*dw
    sk=power(SS,(k-2)//2);K=SS*(Q(k,k-1)*g-k*J.x/RR)-sk*jw
    U=S*(-k*L*f.x.x+k*J.x.x*T/(R*R)+k*k*H.x.x/R)+(k*k-1)*power(S,(k-2)//2)*L*W+z*K.x-K.d
    fs=-S*f.x.x/(k-1)+power(S,(k-2)//2)*W;qs=(S*f.x.x-fs)/k
    f1=-S*g.x/(k-1)+power(S,(k-2)//2)*jw.x;q1=(S*g.x-f1)/k
    hs=(R*S*g.x-T*S*f.x.x-k*S*J.x.x-R*f1-(k*k-1)*T*fs)/(k*k)
    val=cubic(k,z,S,R,T,L,A,B,C,E,(fs,qs,f1,q1,hs,S*H.x.x-T*f1),s,q,u)
    # Response to f1 error=w'/s and fs error=w/s^3, respectively. All sources stay fixed.
    alf=cubic(k,z,S,R,T,L,A,B,C,E,(0,0,1,Q(-1,k),-R/(k*k),-T),s,q,u)
    bet=cubic(k,z,S,R,T,L,A,B,C,E,(1,Q(-1,k),0,0,-(k*k-1)*T/(k*k),0),s,q,u)
    return U,alf,bet,S*S*val


def test_endpoint(old,q,cfg,report):
    iso=old['exact_root_and_gaps'];l,r=map(Q,iso['bracket'])
    if not iso['complete'] or not all(iso['strict_positive_codimension_one'].values()):raise ValueError('saved ground bracket or gaps absent')
    ref=next(t for t in iso['signed_tests'] if Q(t['b'])==l and t['ground_sign']==-1)
    a,b,ea,eb,info=reference(l,r,list(map(Q,ref['A'])))
    report(dict(ground=info,trial_parameter=str(q)))
    sigma=Q(21,25);u=Q(1);s0,dq=map(F,old['selection'][:2])
    M=max(map(Q,iso['one_sided_integral_upper']));block=cfg['blocks'];base=Box.bounds(l,r);trial={}
    for k in (0,2,4,6,8):
        if k not in (0,6) and not q:continue
        if k:
            v=list(map(F,old['mixed_polar_fields'][str(k)][0]));factor=Q(2*k,k-1)*(q/dq if k!=6 else 1)
            W=scale(combine(v,basis(len(v),'C')),factor)
        else:W=[0]
        trial[k]=[Table(W,j,block) for j in range(block)]
    A=[Table(a,j,block) for j in range(block)];B=[Table(b,j,block) for j in range(block)]
    def kernel(x,j,k):
        av=A[j].values(x,3);bv=B[j].values(x,3);ww=trial[k][j].values(x,5)
        zz=T2(x,ONE);AA=T2(av[0]+ea,*av[1:]);BB=T2(bv[0]+eb,*bv[1:])
        return one(k,zz,AA,BB,base,T2(*ww[:3]),T2(*ww[1:4]),T2(*ww[2:5]),sigma,q,u)
    last=None
    for d in cfg['depths']:
        n=block*(1<<d);U={k:Q(0) for k in trial};ab={k:[0,0] for k in trial};integ=ZERO
        for i in range(n):
            z0,z1=Q(i,n),Q(i+1,n);j=i//(1<<d);xi=Box.bounds(z0,z1);xc=Box.exact((z0+z1)/2)
            dx=Box.bounds((z0-z1)/2,(z1-z0)/2);sq=Box.bounds(0,(z1-z0)**2/8)
            for k in trial:
                full=kernel(xi,j,k);center=kernel(xc,j,k)
                vals=[a.x.meet(c.x+c.d*dx+a.dd*sq) if isinstance(a,T2) else Box.exact(a) for a,c in zip(full,center)]
                U[k]+=Q(vals[0].mag(),n*DEN)
                for j0 in (0,1):ab[k][j0]=max(ab[k][j0],vals[j0+1].mag())
                integ+=vals[3]/n
        rem=Q(0);info={}
        for k in trial:
            if k==0:continue
            if k==2:C=Q(8,5)
            else:
                gap=min(Q(9,4)*(1-(k*k-1)*M),Q(9,4)*Q(k*k-9,8))
                shift=1+(k*k-1)*(1/l-2)
                C=1+shift/gap
            rem+=2*C*U[k]*Q(sum(ab[k]),DEN)
            info[str(k)]=dict(weak_residual_l1_upper=str(U[k]),response_bounds=[str(Q(x,DEN)) for x in ab[k]],inverse_bound=str(C))
        signed=2*integ+Box.bounds(-rem,rem);last=dict(q=str(q),cells=n,uncorrected=(2*integ).serialized(),
            absolute_true_field_remainder=str(rem),channels=info,whole=signed.serialized(),sign=1 if signed.a>0 else -1 if signed.b<0 else 0)
        report(last)
        if last['sign']:break
    return last
