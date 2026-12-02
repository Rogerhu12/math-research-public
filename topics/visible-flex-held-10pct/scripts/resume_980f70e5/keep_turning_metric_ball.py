"""Rational complex-disc arithmetic for the actual regular and absolute/relative macro profile around a simple turning radius."""
from fractions import Fraction as Q
class B:
    def __init__(self,m,r=0):self.m,self.r=Q(m),Q(r)
    def __add__(a,b):
        if not isinstance(b,B):b=B(b)
        return B(a.m+b.m,a.r+b.r)
    __radd__=__add__
    def __neg__(a):return B(-a.m,a.r)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,B):b=B(b)
        return B(a.m*b.m,abs(a.m)*b.r+abs(b.m)*a.r+a.r*b.r)
    __rmul__=__mul__
    def mag(a):return abs(a.m)+a.r

def metric_ball(R,W,windows,lo,hi,T):
    r=B((lo+hi)/2,(hi-lo)/2+hi*T/(1-T));u=r*(1/R);u2=u*u
    w=(15*W/8)*u*(1-Q(2,3)*u2+Q(1,5)*u2*u2);wp=(15*W/(8*R))*(1-u2)*(1-u2);w0,wp0=w,wp
    for typ,l,h,a in windows:
        if r.m+r.r<l or r.m-r.r>h:continue
        assert l<r.m-r.r<r.m+r.r<h
        t=(r-l)*(1/(h-l));g=t*(1-t);b=64*g*g*g;der=(192/(h-l))*g*g*(1-2*t)
        if typ=='relative':b,der=-w0*b,-(wp0*b+w0*der)
        w=w+a*b;wp=wp+a*der
    wu=w.mag();assert wu<1
    inv=1/(1-wu*wu)
    return (r*w*wp).mag()*inv,inv,wu
