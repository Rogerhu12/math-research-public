"""Directed true target Gaussian curvature at four points around two transition circles."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,dyad,pack,plus,scale,rot,dot,norm2,vals
from target_gauss_interval import mean,primitive,trig_cache
from interior_parabolic_rings_interval import merid,coefficients


def check(y,cu,angular,halfwidth=F(0)):
    src=Path(__file__).resolve().parent;opt=src.parent/'resonant-nonlinear-work'
    coeff=coefficients(y,src,opt,width=halfwidth,original=True);bs=merid(y,halfwidth)
    def j(d,k):
        v=[bs[d][0],I(0.),bs[d][1]] if k==0 else [I(0.),I(0.),I(0.)]
        for (m,c,p),cf in coeff.items():
            t=cu[m,p] if k==0 else (m if p else -m)*cu[m,1-p]
            v[c]=v[c]+(cf[d] if isinstance(cf[d],I) else dyad(cf[d]))*t
        return tuple(v)
    w,b,c,dw3=[plus(j(d,1),rot(j(d,0))) for d in range(4)]
    v,a=j(1,0),j(2,0);speed=norm2(w).sqrt();sy=dot(w,b)/speed
    syy=(norm2(b)+dot(w,c)-sy.sq())/speed
    r,r1,r2=mean(speed),mean(sy),mean(syy)
    Uu=speed/r;Uuy=sy/r-speed*r1/r.sq();width=pack([iv.pi/(3*angular)])[0]
    Uy=primitive(Uuy,width)
    Uyy=primitive(syy/r-2*sy*r1/r.sq()-speed*r2/r.sq()+2*speed*r1.sq()/(r*r*r),width)
    tau=Uy/Uu;tauy=Uyy/Uu-Uy*Uuy/Uu.sq()
    P=plus(v,scale(w,-tau));P1=plus(plus(a,scale(b,-tau)),scale(w,-tauy))
    e=mean(norm2(P)*Uu);ep=mean(2*dot(P,P1)*Uu+norm2(P)*Uuy)
    K=-(r2-ep*r1/(2*e))/(e*r)
    if not halfwidth:
        print(str(y),'fixed metric K',vals(K),flush=True);return vals(K)
    sy3=(3*dot(b,c)+dot(w,dw3)-3*sy*syy)/speed;r3=mean(sy3)
    U2=(syy-2*r1*Uuy-r2*Uu)/r
    U3=(sy3-3*r1*U2-3*r2*Uuy-r3*Uu)/r
    tau2=(primitive(U3,width)-2*tauy*Uuy-tau*U2)/Uu
    P2=plus(plus(j(3,0),scale(c,-tau)),plus(scale(b,-2*tauy),scale(w,-tau2)))
    e2=mean(2*(norm2(P1)+dot(P,P2))*Uu+4*dot(P,P1)*Uuy+norm2(P)*U2)
    H=-r2+ep*r1/(2*e)
    Hy=-r3+(e2*r1+ep*r2)/(2*e)-ep.sq()*r1/(2*e.sq())
    derivative=(Hy-H*(ep/e+r1/r))/(e*r)
    print(str(y),'half width',str(halfwidth),'fixed metric Ky',vals(derivative),flush=True)
    return vals(derivative)
if __name__=='__main__':
    n=8192;cu=trig_cache(n);h=F(1,50000)
    for y in (F('0.50006154983'),F('0.78312466065')):
        left,right=[check(y+e*h,cu,n) for e in (-1,1)]
        assert left[1]<0<right[0] or right[1]<0<left[0]
        derivative=check(y,cu,n,h)
        assert derivative[0]>0 or derivative[1]<0
