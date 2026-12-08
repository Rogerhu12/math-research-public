"""L2 Cartan Taylor rows for the unresolved complete 47-mode material meridian."""
from fractions import Fraction as F
from math import isqrt
import json
import r596_first_jet_taylor as polar


def q(v):return F(str(v))


def rt(x):
    d=10**24
    return F(isqrt(x.numerator*d*d//x.denominator)+1,d)


def jet(base,sup=0,l2=0,second=0):return tuple(map(q,(base,sup,l2,second)))


def add(*x):return tuple(map(sum,zip(*x)))


def mul(x,y):
    a,b,c,d=x;A,B,C,D=y
    return a*A,a*B+b*A,a*C+c*A,a*D+d*A+min(b*C,c*B)


def prod(*xs):
    a=jet(1)
    for x in xs:a=mul(a,x)
    return a


def fun(x,maximum,lip,curv):
    _,s,t,r=x
    return maximum,lip*s,lip*t,lip*r+curv*s*t


def price(lo,hi):
    Y=q("3.265e-12");Y0=q("3.266e-12")
    L=q("3.47");U=q("1.003");gam=q("1.235")*Y/16;gp=q("24.2")*Y/16
    pp=q("1.515");aa=q(".516");low=q(".567");root=q(".7529")
    assert root**2<low
    # One-sided average of the angular scalar derivative on an interval of
    # length ell adjacent to the evaluation time. Its initial w lies in [lo,hi].
    # exp(1.003/16)<1.065.
    dt=min(q("1.065")*(q("9.644")*Y0/(lo*rt(h)*(1-q("1e-18")))
                         +hi*q(".000030")*h/2)
           for h in (F(1,2**k) for k in range(4,18)))+q("1.901e-12")/lo
    da=q("81")*Y/lo
    def slope(base,sup):
        return jet(base,sup+gam*base,Y/lo+gam*base*L,
                   gam*Y/lo+gam**2*base*L/2)
    def hess(base,first,constant):
        # M and C use their covariant numerators; constant is 1 only for C.
        f1=(138+U)*Y/lo**2+gp*first*L/lo
        f0=q(".000034")+gp*first/lo
        return jet(base,f0+2*gam*(base+constant),f1+2*gam*(base+constant)*L,
                   gp*Y/lo**2+2*gam*f1+2*gam**2*(base+constant)*L)
    p=slope(pp,dt);a=slope(aa,da);C=hess(10,pp,1);M=hess(3,aa,0)
    w=jet(hi,hi*gam,hi*gam*L,hi*gam**2*L/2)
    u=jet(U,gp,gp*L);R=jet("10.1",q("4.6")*Y,2*Y)
    S=add(R,mul(a,a));W=add(S,mul(p,p))
    isq=fun(W,1/root,1/(2*root*low),3/(8*root*low**2))
    sq=fun(W,q("3.2"),1/(2*root),1/(8*root**3))
    inv=lambda x:fun(x,1/low,1/low**2,1/low**3)
    si=inv(S);ri=inv(R)
    P=add(prod(w,p,C,si,isq),prod(u,sq,si))
    A=add(prod(w,p,M,si,isq),prod(w,a,sq,ri,si))
    V=add(prod(w,w,sq,ri,ri),prod(w,ri,add(mul(p,P),mul(a,A))))
    return [x[3] for x in (V,P,A)]


def cutprice(side):
    w,iw,scale,e=map(q,[(".018316","54.61",".000712",".00000014"),
                          (".009734","102.75",".000128",".00000028")][side])
    g=q("2.53e-13")
    # These three gross trace estimates do not assume improved angular
    # coefficients or a small radial slope from the unknown weak field.
    val=q("6.451e-12")
    ha=min(q("2.630e-10"),scale*e/2)
    haa=min(q("2.594e-8"),q("1.5")*scale*e)
    def scaled(x,dx,k):
        x=q(x)
        return polar.jet(x,iw**k*dx+k*x*g,k*g*iw**k*dx+q(k*k)*x*g*g/2)
    ww=polar.jet(w,w*g,w*g*g/2);R=polar.jet(5,2*val)
    p=scaled(".10",q("6.1")*scale*e,1);a=scaled(".002",ha,1)
    C=scaled(16,haa,2);u=polar.jet("1.001")
    S=polar.add(R,polar.times(a,a));W=polar.add(S,polar.times(p,p));lo=q("4.01")
    P=polar.prod(polar.iroot(W,lo,q(2)),
        polar.add(polar.prod(ww,p,polar.add(polar.jet(1),C),polar.inverse(S,lo)),u))
    return P[2]+46*scale*e**2

def main():
    cuts=list(map(q,(".00972",".01944",".03888",".07776",".15552",".31104",".62208","1.24416","1.727")))
    parts=[price(l,r) for l,r in zip(cuts,cuts[1:])]
    row=[rt(sum(v[k]**2 for v in parts)) for k in range(3)]
    # The eight value sets can be measured without locating interfaces. They
    # are disjoint at fixed interpolation parameter, and all the estimates above
    # hold uniformly along that parameter. The L2 norm of the integral remainder
    # is bounded by Minkowski's inequality.
    c=(cutprice(0)+cutprice(1))*q("1.00001")
    result=dict(squaredSourceByMetricBand=[[float(x*x)*(1+1e-12) for x in v] for v in parts],
                volumeRows=[float(x)*(1+1e-12) for x in row],cut=float(c)*(1+1e-12),
                cutUnit=[float(cutprice(i))*(1+1e-12) for i in range(2)],
                whole=float(rt(sum(x*x for x in row))+c)*(1+1e-12))
    print(json.dumps(result))

if __name__=="__main__":main()
