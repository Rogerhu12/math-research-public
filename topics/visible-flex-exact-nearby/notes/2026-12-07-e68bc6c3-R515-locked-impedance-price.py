"""Exact outward evaluation of the two R516 turning-label changes."""
from fractions import Fraction as F
from math import factorial
import json

Q=1<<128
def ceil(a,b):
    return -((-a)//b)
def nth_root(n,k):
    if n==0:return 0
    lo,hi=0,1<<ceil(n.bit_length(),k)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**k<=n:lo=m
        else:hi=m
    return lo
class I:
    def __init__(self,x):
        x=F(x)
        self.l=x.numerator*Q//x.denominator
        self.h=ceil(x.numerator*Q,x.denominator)
    @classmethod
    def box(cls,l,h):
        a=cls(0);a.l,a.h=l,h;return a
    @staticmethod
    def of(x):return x if isinstance(x,I) else I(x)
    def __add__(x,y):
        y=I.of(y);return I.box(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x):return I.box(-x.h,-x.l)
    def __sub__(x,y):return x+-I.of(y)
    def __rsub__(x,y):return I.of(y)+-x
    def __mul__(x,y):
        y=I.of(y);w=[a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I.box(min(w)//Q,ceil(max(w),Q))
    __rmul__=__mul__
    def inv(x):
        assert x.l*x.h>0
        return I.box(Q*Q//x.h,ceil(Q*Q,x.l))
    def __truediv__(x,y):return x*I.of(y).inv()
    def __rtruediv__(x,y):return I.of(y)*x.inv()
    def __pow__(x,t):
        t=F(t)
        if t<0:return (x**-t).inv()
        a,b=t.numerator,t.denominator
        assert x.l>=0
        if a==0:return I(1)
        l=x.l**a//Q**(a-1);h=ceil(x.h**a,Q**(a-1))
        if b==1:return I.box(l,h)
        j=nth_root(l*Q**(b-1),b);k=nth_root(h*Q**(b-1),b)
        return I.box(j,k+1)
def ex(x):
    assert x.l>=0 and x.h<4*Q
    v=s=I(1)
    for j in range(1,30):
        v=v*x/j;s+=v
    return s+(v*x/30)/(1-x/31)
pi=I.box(I("3.14159265358979").l,I("3.14159265358980").h)
p,q,a=F(2,3),F(5,3),F(1,6)
# Gamma(1/3)=3 int exp(-t^3)dt. The degree-41 Taylor minorant holds
# everywhere on [0,2] by the sign of its Lagrange remainder.
gamma0=sum(F(3*(-1)**j*2**(3*j+1),factorial(j)*(3*j+1)) for j in range(42))
assert F(2* pi.h,Q) < F("1.564")*F(3,2)*gamma0
cc=I("1.564")
def integ(l,h,r):
    assert r!=-1
    return (I.of(h)**(r+1)-I.of(l)**(r+1))/(r+1)
def tent(r):
    return 2*integ(F(1,2),1,r+1)-integ(F(1,2),1,r)+2*integ(1,2,r)-integ(1,2,r+1)
def price(par,J,d):
    m,M,B,C=map(I,par); d=I(d); s=1/(1-d**2/24)
    l=C/(12*m)+B**2/(8*m**2)+(1+M**2)/12
    h=C/(6*m)+B**2/(4*m**2)+(1+M**2)/4
    f=cc*s**q*ex(q*l*d**2)*q
    k0=f*l;k1=f*(q*l+h)
    k2=f*((q*s**2+q*q+2*s**2*ex(2*l*d**2))*l+2*q*h+q*h**2*d**2)
    t0=k0*tent(1-p)/pi
    t2=(k2*tent(-1-p)+2*k1*(2*integ(F(1,2),1,-p)+integ(1,2,-p))+k0*(2*I(F(1,2))**(1-p)+3+I(2)**(1-p)))/pi
    A=t0**(1-a)*t2**a
    r=d/2; ans=I(0)
    while (r*J).h>Q//(1<<27):
        ans+=I.box(0,min((A*r).h,(t2*r**-p/I(J)**(1+p)).h))
        r/=2
    ans+=2*A*r
    lo=d/2;g=pi*M/(2*m);v=B/(2*m);ratio=M/m;ci=(pi/2)**q
    far=cc*(g**q*(q*g**2*integ(lo,pi,-q-2)+q*q*(v**2*integ(lo,pi,-q)+2*v*ratio*integ(lo,pi,-q-1)+ratio**2*integ(lo,pi,-q-2)))+ci*(q*(pi/2)**2+q*q)*integ(lo,pi,-q-2))/pi
    far+=(2*k1*integ(lo,2*lo,-p)/lo+k0*(lo**(1-p)+(2*lo)**(1-p))/lo)/pi
    return ans+far/I(J)**(1+p)
bounds=[('south',['.81348742','1.52339064','7.414657','1906.74791'],['.0364','.0336','.0292','.0218'],['1.446','.649','.136','.0298']),('north',['.90493466','1.13516476','.474707','273.10714'],['.0716','.0668','.059','.0406'],['.120','.057','.013','.00302'])]
out=[]
for side,params,ds,limits in bounds:
    for J,d,limit in zip([8192,16384,65536,262144],ds,limits):
        cost=price(params,J,d)
        assert cost.h<I(limit).l,(side,J,cost.h/Q,limit)
        out.append({'side':side,'J':J,'delta':d,'completeWeightedKernelUpper':limit})
print(json.dumps(out,indent=2))
