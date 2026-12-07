"""Finite signed Langer label changes, with rational upward rounding."""
from fractions import Fraction as F
from math import isqrt
import json

def up(a,p=10):
    s=10**p
    return F(-((-a.numerator*s)//a.denominator),s)

def rootup(q,n):
    scale=10**10
    lo,hi=0,scale
    total=q.numerator*scale**n
    while hi**n*q.denominator<total:hi*=2
    while lo+1<hi:
        m=(lo+hi)//2
        if m**n*q.denominator>=total:hi=m
        else:lo=m
    return F(hi,scale)

def run(i,X,ellipse):
    m,M,C2,C3,rho,G,U,Ux=map(F,(
        ['.65643044','1.22927531','2.097284','333.93424','.00017022677','10.756','9.358211','64.081581']
        if i==0 else ['.88092939','1.10505216','.324526','164.11543','.00142318078','1.48','54.944475','31.11542']))
    delta=2*X*rootup(X,2)
    if ellipse:
        opts=[]
        for i0 in range(30,64):
            r=rho*i0/64
            if delta>=r:continue
            # Log convex modulus of h''' between the real line and Im phi=r.
            p=up(delta/r,4)
            p= -((-p.numerator*128)//p.denominator)
            opts.append(C3*rootup((2*G/((rho-r)**2*C3))**p,128))
        if not opts:return
        C3=min(opts)
    C2s=C2+(delta*C3 if ellipse else 0)
    angshift=delta**2*C2s/2
    gap=delta*C2s
    trap=delta**2*C3/3
    rb=delta**2*C3/6
    l=m-gap
    a=m-rb
    if min(l,a)<=0:return
    # All denominators below are correlated with the same g=h'(phi).
    ep=delta**2*((1+gap/m)*C3/m+(C2s/m)**2)
    eb=rb/m
    if max(ep,eb)>=1:return
    # |1/P - g^(-4/3) B^(-2/3)| <= g^(-2)[ep/(1-ep) + eb/(1-eb)].
    fcost=(ep/(1-ep)+eb/(1-eb))/(m*m)
    bpower=rootup(1/a**2,3)
    V0=rootup(F(9,4),3)*U*rootup(M**4,3)
    face=V0*fcost/X+rootup(F(9,4),3)*Ux*angshift*bpower/X
    # The identity B²-P=(B-G0)(B+G0)+((g_+-g_-)/2)²,
    # G0=(g_++g_-)/2, with the exact trapezoidal error.
    corr=((2+(rb+gap)/m)*C3/(3*m**3)+C2s**2/m**4)
    proj=F(5,4)*corr/((1-ep)*(1-eb)**2)
    return dict(curvatureWindow=float(X),negativeX=ellipse,
                maxComplexThird=float(up(C3)),inversePrincipalFactor=float(up(1/l**2)),
                normalSlopeAdditive=float(up(face+proj)),pureProjective=float(up(proj)),
                transformedWindowRatioLower=float(1/rootup(1/a**2,3)))
if __name__=='__main__':
    print(json.dumps([[v for x in ['.000125','.00025','.0005','.001','.01'] for e in [True,False]
                       if (v:=run(i,F(x),e)) is not None] for i in range(2)],indent=2))
