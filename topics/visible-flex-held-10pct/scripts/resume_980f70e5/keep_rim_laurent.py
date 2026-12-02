"""Exact Laurent operations for a finite signed Cartesian curve and real-to-complex scalar continuation."""
from fractions import Fraction as Q
import math
import numpy as np

class L:
    """Complex Laurent coefficients with a common positive denominator and a symmetric exponent range."""
    def __init__(self,re,im,d=1):
        self.r=np.array(re,dtype=object);self.i=np.array(im,dtype=object);self.d=d
        assert len(self.r)==len(self.i) and len(self.r)%2==1 and self.d>0
    @property
    def m(self):return len(self.r)//2
    @classmethod
    def zero(cls):return cls([0],[0])
    @classmethod
    def trig(cls,cosine,sine):
        assert len(cosine)==len(sine)
        n=len(cosine)-1;d=2*math.lcm(*(z.denominator for z in (*cosine,*sine)));r=[0]*(2*n+1);i=r.copy()
        for k in range(1,n+1):
            r[n+k]=r[n-k]=int(cosine[k]*(d//2));i[n+k]=-int(sine[k]*(d//2));i[n-k]=-i[n+k]
        r[n]=int(cosine[0]*d);assert sine[0]==0
        return cls(r,i,d)
    def __mul__(a,b):
        if isinstance(b,L):
            c=np.convolve
            return L(c(a.r,b.r)-c(a.i,b.i),c(a.r,b.i)+c(a.i,b.r),a.d*b.d)
        q=Q(b);return L(a.r*np.array(q.numerator,dtype=object),a.i*np.array(q.numerator,dtype=object),a.d*q.denominator)
    __rmul__=__mul__
    def __add__(a,b):
        if not isinstance(b,L):b=L([Q(b).numerator],[0],Q(b).denominator)
        m=max(a.m,b.m);d=math.lcm(a.d,b.d)
        def grow(z):
            pad=[0]*(m-z.m); scale=d//z.d
            def row(a):return np.array(pad+[int(v)*scale for v in a]+pad,dtype=object)
            return row(z.r),row(z.i)
        r,i=grow(a);s,j=grow(b);return L(r+s,i+j,d)
    __radd__=__add__
    def __neg__(a):return L(-a.r,-a.i,a.d)
    def __sub__(a,b):return a+(-b)
    def deriv(a):
        k=np.arange(-a.m,a.m+1,dtype=object);return L(-k*a.i,k*a.r,a.d)
    def amp(a):
        return [Q(abs(int(x))+abs(int(y)),a.d) for x,y in zip(a.r,a.i,strict=True)]
    def norm(a,w):
        am=a.amp();return sum(z*w[abs(k)] for z,k in zip(am,range(-a.m,a.m+1),strict=True))
def dot(a,b):return sum((u*v for u,v in zip(a,b,strict=True)),L.zero())
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def weights(sigma,degree):
    # Round upward at each multiplication, conservatively bounding exp(k*sigma).
    cap=1<<128
    top=1/(1-sigma);v=Q(1);res=[v]
    for k in range(degree):
        z=v*top;v=Q(-((-z.numerator*cap)//z.denominator),cap);res.append(v)
    return res

