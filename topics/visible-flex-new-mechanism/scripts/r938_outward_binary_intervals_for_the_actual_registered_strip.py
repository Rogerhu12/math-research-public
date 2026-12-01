"""Outward binary64 intervals for the registered rounded strip, including signed dot products."""
from math import factorial
import numpy as np

def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)

class Box:
    __array_priority__=1000
    def __init__(self,lo,hi=None):
        self.lo=np.asarray(lo,dtype=float)
        self.hi=self.lo if hi is None else np.asarray(hi,dtype=float)
    def __add__(self,b):
        b=asbox(b)
        return Box(down(self.lo+b.lo),up(self.hi+b.hi))
    __radd__=__add__
    def __neg__(self):return Box(-self.hi,-self.lo)
    def __sub__(self,b):return self+(-asbox(b))
    def __rsub__(self,b):return asbox(b)+(-self)
    def __mul__(self,b):
        b=asbox(b)
        a=self.lo*b.lo;c=self.lo*b.hi;d=self.hi*b.lo;e=self.hi*b.hi
        return Box(down(np.minimum(np.minimum(a,c),np.minimum(d,e))),up(np.maximum(np.maximum(a,c),np.maximum(d,e))))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=asbox(b)
        if np.any((b.lo<=0)&(b.hi>=0)):raise ArithmeticError('interval division through zero')
        return self*Box(down(1./b.hi),up(1./b.lo))
    def __getitem__(self,i):return Box(self.lo[i],self.hi[i])
    def clip(self,a,b):return Box(np.clip(self.lo,a,b),np.clip(self.hi,a,b))
    def abs(self):
        h=np.maximum(abs(self.lo),abs(self.hi))
        l=np.where(self.lo>0,self.lo,np.where(self.hi<0,-self.hi,0.))
        return Box(l,h)
    def sq(self):
        z=self.abs()
        return Box(np.maximum(0.,down(z.lo*z.lo)),up(z.hi*z.hi))

def asbox(x):return x if isinstance(x,Box) else Box(x)
def exact_monotone(f,x):return Box(f(Box(x.lo)).lo,f(Box(x.hi)).hi)
def sm(x):
    def value(t):
        t=t.clip(0.,1.)
        return (t*t*t*(10+t*(-15+6*t))).clip(0.,1.)
    return exact_monotone(value,x)

def primitive_smooth(x):
    def value(v):
        z=v.clip(0.,1.)
        return z.sq().sq()*(2.5+z*(-3+z))+(v-1).clip(0.,np.inf)
    return exact_monotone(value,x)

def exponential_grid():
    t=Box(np.arange(64*4096+1,dtype=float)*(2.**-19))
    v=Box(1.)
    for k in range(10,0,-1):v=1.-t*v/k
    err=Box(1.)
    for k in range(1,12):err=err*t/k
    z=Box((v-err).lo,v.hi)
    for _ in range(7):z=z.sq()
    return z.clip(0.,1.)

def negative_exponential(x):
    """Outward monotone table. Its dyadic abscissas and index scaling are exact."""
    if getattr(negative_exponential,'fine',False):
        def at(y):
            t=Box(np.minimum(y,64.))/128.
            v=Box(1.);err=Box(1.)
            for k in range(10,0,-1):v=1.-t*v/k
            for k in range(1,12):err=err*t/k
            z=Box((v-err).lo,v.hi)
            for _ in range(7):z=z.sq()
            return Box(np.where(y>64.,0.,z.lo),np.where(y>64.,2.**-64,z.hi))
        return Box(at(np.maximum(0.,x.hi)).lo,at(np.maximum(0.,x.lo)).hi).clip(0.,1.)
    if not hasattr(negative_exponential,'tab'):negative_exponential.tab=exponential_grid()
    tab=negative_exponential.tab
    l=np.maximum(0.,x.lo);h=np.maximum(0.,x.hi)
    j=np.floor(4096*np.minimum(l,64.)).astype(np.int64)
    k=np.ceil(4096*np.minimum(h,64.)).astype(np.int64)
    return Box(np.where(h>64.,0.,tab.lo[k]),np.where(l>64.,2.**-64,tab.hi[j]))

def sincos(x):
    """The endpoint field uses |angle|<4. Taylor at one binary midpoint plus an interval Lipschitz bound."""
    center=(x.lo+x.hi)*.5
    if np.any(abs(center)>4.):raise ArithmeticError('trigonometric expansion outside its bound')
    v=Box(center)
    real=Box(1.);imag=Box(0.)
    for k in range(34,0,-1):
        real,imag=1.-imag*v/k,real*v/k
    # 4^35/35! is smaller than 2^-55 (the integral form uses unit complex modulus).
    radius=up(np.maximum(up(center-x.lo),up(x.hi-center))+2.**-55)
    return (real+Box(-radius,radius)).clip(-1.,1.),(imag+Box(-radius,radius)).clip(-1.,1.)

def stack(items,axis=-1):
    return Box(np.stack([x.lo for x in items],axis),np.stack([x.hi for x in items],axis))

def total(x,axis):
    n=x.lo.shape[axis]
    # Independently rounded sums, allowing any summation order in the IEEE binary64 reduction.
    if n>1024:raise ArithmeticError('reduction exceeds the stated accumulation budget')
    scale=up(np.sum(np.maximum(abs(x.lo),abs(x.hi)),axis=axis))
    pad=up((4*n*np.finfo(float).eps)*scale+1.e-290)
    return Box(down(np.sum(x.lo,axis=axis)-pad),up(np.sum(x.hi,axis=axis)+pad))

def linear(x,coeff):
    return total(x[...,None]*asbox(coeff),axis=-2)

def polynomial(x,c):
    p=Box(c[-1])
    for a in c[-2::-1]:p=p*x+a
    return p
