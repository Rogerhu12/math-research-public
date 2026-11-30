"""Binary64 outward intervals for Run149. Arithmetic is IEEE round-to-nearest
followed by nextafter on both ends. Trigonometry uses rational Taylor
coefficients and a proved analytic remainder, independent of a libm sine.
"""
from functools import lru_cache
from fractions import Fraction
from math import factorial
import numpy as np


def down(x): return np.nextafter(x, -np.inf)
def up(x): return np.nextafter(x, np.inf)


class I:
    __array_priority__ = 1000
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=np.float64)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=np.float64)

    def __add__(self, other):
        b = interval(other)
        return I(down(self.lo+b.lo), up(self.hi+b.hi))
    __radd__ = __add__
    def __neg__(self): return I(-self.hi, -self.lo)
    def __sub__(self, other): return self+(-interval(other))
    def __rsub__(self, other): return interval(other)+(-self)
    def __mul__(self, other):
        b = interval(other)
        v = (self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi)
        return I(down(np.minimum(np.minimum(v[0],v[1]),np.minimum(v[2],v[3]))),
                 up(np.maximum(np.maximum(v[0],v[1]),np.maximum(v[2],v[3]))))
    __rmul__ = __mul__
    def __truediv__(self, other):
        b=interval(other)
        if np.any((b.lo<=0.) & (b.hi>=0.)):
            raise ZeroDivisionError('interval denominator contains zero')
        return self*I(down(1./b.hi),up(1./b.lo))
    def __rtruediv__(self, other): return interval(other)/self
    def sq(self):
        a,b=self.lo*self.lo,self.hi*self.hi
        low=np.where((self.lo<=0.) & (self.hi>=0.),0.,down(np.minimum(a,b)))
        return I(np.maximum(0.,low),up(np.maximum(a,b)))
    def power(self, n):
        if n<0: return 1./self.power(-n)
        if n==0: return I(1.)
        if n==1: return self
        even=self.power(n//2).sq()
        return even*self if n%2 else even
    def root(self):
        if np.any(self.hi<0.): raise ValueError('empty square root')
        return I(np.maximum(0.,down(np.sqrt(np.maximum(0.,self.lo)))),
                 up(np.sqrt(np.maximum(0.,self.hi))))
    def abs(self):
        return I(np.where((self.lo<=0.) & (self.hi>=0.),0.,
                          np.minimum(abs(self.lo),abs(self.hi))),
                 np.maximum(abs(self.lo),abs(self.hi)))
    def bound(self, lo, hi):
        # Intersection only when the caller has proved the additional range.
        return I(np.maximum(self.lo,lo), np.minimum(self.hi,hi))
    def clip(self, lo, hi):
        return I(np.clip(self.lo,lo,hi),np.clip(self.hi,lo,hi))
    def plus(self):
        return I(np.maximum(0.,self.lo),np.maximum(0.,self.hi))


@lru_cache(maxsize=None)
def rational(value):
    q=Fraction(value)
    x=float(q)
    if Fraction.from_float(x)==q: return I(x)
    return I(down(x),up(x))


def interval(v):
    if isinstance(v,I): return v
    if isinstance(v,(int,np.integer)): return I(float(v))
    if isinstance(v,(str,Fraction)): return rational(v)
    if isinstance(v,(float,np.floating)): return rational(str(v))
    # Arrays are explicitly binary grid endpoints, not decimal scientific constants.
    return I(v)


def hull(a,b):
    return I(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))


def where(mask,a,b):
    a,b=interval(a),interval(b)
    return I(np.where(mask,a.lo,b.lo),np.where(mask,a.hi,b.hi))


def rise(x):
    x=x.clip(0.,1.)
    def value(t): return t.power(3)*(10+t*(-15+6*t))
    return I(np.maximum(0.,value(I(x.lo)).lo),np.minimum(1.,value(I(x.hi)).hi))


def int_rise(x):
    # integral_0^x Q(u) du on 0 <= x <= 1, increasing.
    x=x.clip(0.,1.)
    def value(t): return t.power(4)*(2.5+t*(-3+t))
    return I(np.maximum(0.,value(I(x.lo)).lo),np.minimum(.5,value(I(x.hi)).hi))


def primitive(d):
    # L, L', L''; all three are nondecreasing, including negative d.
    def point(t):
        x=(t/.01).clip(0.,1.); hi=(t-.01).plus()
        val=interval('.0001')*x.power(5)*(.5+x*(-.5+x/7))+hi*(.01+hi)/2
        slope=.01*x.power(4)*(2.5+x*(-3+x))+hi
        return val,slope
    vl,dl=point(I(d.lo));vh,dh=point(I(d.hi))
    return (I(np.maximum(0.,vl.lo),np.maximum(0.,vh.hi)),
            I(np.maximum(0.,dl.lo),np.maximum(0.,dh.hi)),rise(d/.01))


def tri(x, cosine=False):
    """Monotone endpoint enclosure on [-.35,.35]; cosine uses |x|."""
    if np.any(x.abs().hi>.351): raise ValueError('outside trigonometric range')
    def value(y):
        v=y.sq()
        start=0 if cosine else 1
        q=interval(Fraction((-1)**6,factorial(start+12)))
        for j in range(5,-1,-1):
            q=interval(Fraction((-1)**j,factorial(start+2*j)))+v*q
        z=q if cosine else y*q
        # .351^14 / 14! < 5.1e-18, also covers odd omitted terms.
        return z+I(-6.e-18,6.e-18)
    if cosine:
        z=x.abs()
        return I(value(I(z.hi)).lo,value(I(z.lo)).hi)
    return I(value(I(x.lo)).lo,value(I(x.hi)).hi)
