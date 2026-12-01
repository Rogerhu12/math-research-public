"""Whole-sphere derivative upper bounds for two actual finite polar fields on the selected binary metric."""
from fractions import Fraction as Q
from math import comb,isqrt


def rational(x):
    return Q.from_float(float(x))


def power_to_bernstein(coefficients):
    # z=2t-1; return the Bernstein coefficients on t in [0,1].
    n=len(coefficients)-1
    p=[sum(coefficients[i]*comb(i,j)*(-1)**(i-j) for i in range(j,n+1))*2**j for j in range(n+1)]
    return [sum(p[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]


def halves(a):
    p=list(a);left=[];right=[]
    while p:
        left.append(p[0]);right.append(p[-1]);p=[(x+y)/2 for x,y in zip(p,p[1:])]
    return left,right[::-1]


def cells(p,depth):
    if not depth:return [p]
    l,r=halves(p)
    return cells(l,depth-1)+cells(r,depth-1)


def derivative(p):
    return [i*c for i,c in enumerate(p) if i] or [Q(0)]


def root_upper(a):
    if a==0:return Q(0)
    n=1<<64
    b=a*n*n
    return Q(isqrt(b.numerator//b.denominator)+1,n)


def whole_field_sizes(model,axis,fields,depth=4):
    b,a,d=[rational(model[k]) for k in ('b','a','secondary_bias')]
    U=[b,0,1-b+a-d,0,-a+3*d,0,-2*d]
    U=list(map(Q,U))
    Up=derivative(U)
    # W=zU-(1-z²)U'/2. The meridian round-tangent length squared before L is S+W²/U.
    W=[Q(0)]*(len(U)+1)
    for i,c in enumerate(U):W[i+1]+=c
    for i,c in enumerate(Up):W[i]-=c/2;W[i+2]+=c/2
    uc=cells(power_to_bernstein(U),depth);wc=cells(power_to_bernstein(W),depth)
    N=len(uc);left_min=min(rational(x)**2 for x in axis)
    # Physical W_j is L^{-T} times the three circular auxiliary components.
    response_scale=max(1/rational(x) for x in axis)
    out=[]
    for field in fields[:2]:
        profiles=[]
        for k,fs in field.items():
            exponents=(k+1,k-1,k) if k else (1,0)
            for e,f in zip(exponents,fs):
                coeff=f.polynomial()
                profiles.append((e,cells(power_to_bernstein(coeff),depth),cells(power_to_bernstein(derivative(coeff)),depth)))
        bound=Q(0)
        for i in range(N):
            zl=-1+Q(2*i,N);zr=-1+Q(2*(i+1),N)
            zmax=max(abs(zl),abs(zr));zmin=0 if zl<=0<=zr else min(abs(zl),abs(zr))
            sm=root_upper(1-zmin**2);umin=min(uc[i]);umax=max(uc[i])
            wl,wr=min(wc[i]),max(wc[i])
            wmin=0 if wl<=0<=wr else min(abs(wl),abs(wr))
            if umin<=0:return dict(closed=False,unresolved_cell=i)
            gmin=left_min*min(umin,1-zmax**2+wmin**2/umax)
            if gmin<=0:return dict(closed=False,unresolved_cell=i)
            total=Q(0)
            for e,cp,dp in profiles:
                M=max(abs(x) for x in cp[i]);D=max(abs(x) for x in dp[i])
                total+=D*sm**(e+1)
                if e:total+=e*(1+zmax)*M*sm**(e-1)
            bound=max(bound,(response_scale*total)**2/gmin)
        out.append(str(root_upper(bound)))
    return dict(closed=True,dyadic_cells=N,whole_dW2_and_dW3_upper=out,
                scope='actual finite auxiliary fields transported by the stored diagonal L inverse transpose in the original circular derivative convention')
