"""Enclose the two finite Cauchy lines of the actual Hermite core at X=-4/5.

The radii, ratio, and strength brackets below certify an open two-parameter
positive-cap matching condition. All arithmetic is rational.
"""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path


class I:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)

    def __add__(self, other):
        other = as_interval(other)
        return I(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) + (-self)

    def __mul__(self, other):
        other = as_interval(other)
        products = [a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return I(min(products),max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.lo*other.hi>0
        return self * I(1/other.hi,1/other.lo)

    def __rtruediv__(self, other):
        return as_interval(other) / self

    def bounds(self, power=12):
        d=10**power
        return [self.lo.numerator*d//self.lo.denominator,
                -((-self.hi.numerator*d)//self.hi.denominator)]


def as_interval(x):
    return x if isinstance(x,I) else I(x)


def polarity(j, theta):
    v=j*j+(j-j*j)*theta
    return 1-1/v


def cutoff(degree, bits):
    # r(-t) obeys y''=-2a y'+(t*t-A)y, y(0)=1, y'(0)=-1.
    # On the complex |t|<=2 disk, the max-norm first-order system is
    # bounded by 7. Thus |y|<=exp(14)<2**21. Cauchy's estimate applies.
    den=1<<bits
    lo=isqrt((10*den*den)//21)
    a=I(F(lo,den),F(lo+1,den))
    A=F(13,21)
    t=F(4,5)
    v=[I(1),I(-1)]
    for i in range(degree-1):
        prev=v[i-2] if i>=2 else I(0)
        v.append((prev-A*v[i]-2*a*(i+1)*v[i+1])/((i+1)*(i+2)))
    y=sum((c*t**k for k,c in enumerate(v)),I(0))
    yt=sum((k*v[k]*t**(k-1) for k in range(1,len(v))),I(0))
    x=t/2
    tail=(1<<21)*x**(degree+1)/(1-x)
    dtail=(1<<20)*x**degree*((degree+1)/(1-x)+x/(1-x)**2)
    y+=I(-tail,tail)
    yt+=I(-dtail,dtail)
    assert y.lo>0 and yt.hi<0
    q=-yt/y
    k2=(a+2*t)/q
    k5=(a+5*t-1/t)/q
    x2=1-1/k2
    ratio=(1-1/k5)/x2
    assert ratio.lo>F(32,25) and ratio.hi<F(8,5)
    # Invert the strictly increasing J5/J2 of the positive jump.  No
    # assertions depend on a guessed root value or on a floating-point word.
    def theta_bound(goal):
        left=F(0)
        right=F(1)
        for _ in range(68):
            mid=(left+right)/2
            value=polarity(5,mid)/polarity(2,mid)
            if value<goal:left=mid
            else:right=mid
        return left,right
    theta=I(theta_bound(ratio.lo)[0],theta_bound(ratio.hi)[1])
    before=polarity(2,theta)
    rho=x2/before
    assert 0<theta.lo<=theta.hi<1 and 0<rho.lo<=rho.hi<1
    kappa=(t*t-A)/(q*q)
    assert kappa.lo>0
    # All of the newly used [.75,.8] extension has positive r and r_X.
    # Interval powers below use the positive real t coordinate.
    for i in range(8):
        tl=F(3,4)+i/F(160)
        tu=tl+F(1,160)
        yr=sum((c*I(tl**k,tu**k) for k,c in enumerate(v)),I(0))
        ytseg=sum((k*v[k]*I(tl**(k-1),tu**(k-1)) for k in range(1,len(v))),I(0))
        assert yr.lo-tail>0 and ytseg.hi+dtail<0
    vals=dict(r0=y,q=q,k2=k2,k5=k5,ratio=ratio,theta=theta,rho=rho,kappa=kappa)
    return dict(degree=degree,bits=bits,scale=10**12,
                intervals={k:z.bounds() for k,z in vals.items()})


if __name__=='__main__':
    records=[cutoff(n,b) for n,b in [(48,96),(64,128),(80,160)]]
    out=Path('polar_connection_native')
    out.mkdir(exist_ok=True)
    (out/'rational.json').write_text(json.dumps(records,indent=2))
    print('ACTUAL_POLAR_LINE_CERTIFICATE '+json.dumps(records),flush=True)
