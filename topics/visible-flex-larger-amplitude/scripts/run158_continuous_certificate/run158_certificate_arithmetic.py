#!/usr/bin/env python3
"""Validated binary64 intervals and local polynomial models for Run158.

No scientific function executes on import. Basic arithmetic endpoints are
expanded outward. Matrix contraction uses an explicit error allowance for
every binary64 product and addition, including flushed subnormal quantities.
Transcendental scalar values are enclosed by exact rational series.
"""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
from itertools import product
import math
import numpy as np

U=2.0**-53
TINY=float.fromhex("0x1.0000000000000p-1022")
MAX_DOT_TERMS=1<<20

class RangeFailure(ArithmeticError):
    """A range was not defined or could not be enclosed at this precision."""

def down(x):
    x=np.asarray(x,dtype=np.float64)
    y=np.nextafter(x-TINY,-np.inf)
    if not np.all(np.isfinite(y)):raise RangeFailure("nonfinite lower arithmetic endpoint")
    return y

def up(x):
    x=np.asarray(x,dtype=np.float64)
    y=np.nextafter(x+TINY,np.inf)
    if not np.all(np.isfinite(y)):raise RangeFailure("nonfinite upper arithmetic endpoint")
    return y

def positive_product_up(a,b):
    a=np.asarray(a,dtype=np.float64);b=np.asarray(b,dtype=np.float64)
    if np.any(a<0) or np.any(b<0):raise RangeFailure("nonnegative product received negative input")
    v=up(a*b)
    return np.where((a==0)|(b==0),0.,v)

def positive_sum_up(a,axis=None):
    a=np.asarray(a,dtype=np.float64)
    if np.any(a<0) or not np.all(np.isfinite(a)):raise RangeFailure("invalid positive sum input")
    n=a.size if axis is None else a.shape[axis]
    if n>MAX_DOT_TERMS:raise RangeFailure("positive sum exceeds the declared arithmetic graph bound")
    s=np.sum(a,axis=axis,dtype=np.float64)
    g=16*n*U
    v=up((up(s+16*n*TINY))/(1-g))
    return np.where(np.all(a==0,axis=axis),0.,v)

def _fraction_bounds(x):
    x=Fraction(x)
    f=float(x)
    if not math.isfinite(f):raise RangeFailure("rational constant outside binary64 range")
    fx=Fraction.from_float(f)
    lo=math.nextafter(f,-math.inf) if fx>x else f
    hi=math.nextafter(f,math.inf) if fx<x else f
    if 0<abs(lo)<TINY:lo=-TINY if lo<0 else 0.
    if 0<abs(hi)<TINY:hi=TINY if hi>0 else 0.
    return lo,hi

class I:
    """Closed finite endpoint interval; arrays of intervals are supported."""
    __array_priority__=1000
    def __init__(self,lo,hi=None):
        self.lo=np.asarray(lo,dtype=np.float64)
        self.hi=np.asarray(lo if hi is None else hi,dtype=np.float64)
        self.lo,self.hi=np.broadcast_arrays(self.lo,self.hi)
        # Bitwise detection also works when the processor treats subnormal
        # inputs as zero. Every nonzero subnormal endpoint is first widened
        # to zero or the smallest normal number before any interval arithmetic.
        lb=self.lo.view(np.uint64);hb=self.hi.view(np.uint64)
        mask=np.uint64(0x7fffffffffffffff);normal=np.uint64(0x0010000000000000)
        la=lb&mask;ha=hb&mask
        ls=(la>0)&(la<normal);hs=(ha>0)&(ha<normal)
        ln=(lb>>np.uint64(63))!=0;hn=(hb>>np.uint64(63))!=0
        self.lo=np.where(ls,np.where(ln,-TINY,0.),self.lo)
        self.hi=np.where(hs,np.where(hn,0.,TINY),self.hi)
        if (not np.all(np.isfinite(self.lo)) or not np.all(np.isfinite(self.hi))
                or np.any(self.lo>self.hi)):
            raise RangeFailure("invalid finite interval endpoints")
    @classmethod
    def point(cls,x):
        a=np.asarray(x,dtype=np.float64)
        lo=np.where((a<0)&(a>-TINY),-TINY,a)
        hi=np.where((a>0)&(a<TINY),TINY,a)
        lo=np.where((a>0)&(a<TINY),0.,lo)
        hi=np.where((a<0)&(a>-TINY),0.,hi)
        return cls(lo,hi)
    @classmethod
    def rat(cls,p,q=1):
        return cls(*_fraction_bounds(Fraction(p,q)))
    @classmethod
    def symmetric(cls,r):
        r=float(r)
        if r<0 or not math.isfinite(r):raise RangeFailure("invalid remainder radius")
        return cls(-r,r)
    @classmethod
    def zeros(cls,shape=()):
        return cls(np.zeros(shape),np.zeros(shape))
    def copy(self):return I(self.lo.copy(),self.hi.copy())
    def __getitem__(self,key):return I(self.lo[key],self.hi[key])
    def reshape(self,*shape):return I(self.lo.reshape(*shape),self.hi.reshape(*shape))
    def transpose(self,*axes):return I(self.lo.transpose(*axes),self.hi.transpose(*axes))
    @property
    def T(self):return self.transpose()
    def scalar(self):
        if self.lo.size!=1:raise RangeFailure("scalar interval required")
        return I(float(self.lo.reshape(-1)[0]),float(self.hi.reshape(-1)[0]))
    def is_zero(self):return bool(np.all(self.lo==0)&np.all(self.hi==0))
    def __neg__(self):return I(-self.hi,-self.lo)
    def __add__(self,other):
        if isinstance(other,TM):return other+self
        b=as_i(other)
        if self.is_zero():return b.copy()
        if b.is_zero():return self.copy()
        lo=down(self.lo+b.lo);hi=up(self.hi+b.hi)
        az=(self.lo==0)&(self.hi==0);bz=(b.lo==0)&(b.hi==0)
        return I(np.where(az,b.lo,np.where(bz,self.lo,lo)),
                 np.where(az,b.hi,np.where(bz,self.hi,hi)))
    __radd__=__add__
    def __sub__(self,other):
        if isinstance(other,TM):return TM.const(other.s,self)-other
        return self+-as_i(other)
    def __rsub__(self,other):return as_i(other)+-self
    def __mul__(self,other):
        if isinstance(other,TM):return other*self
        b=as_i(other)
        if self.is_zero() or b.is_zero():
            return I.zeros(np.broadcast_shapes(self.lo.shape,b.lo.shape))
        v=np.stack(np.broadcast_arrays(self.lo*b.lo,self.lo*b.hi,
                                       self.hi*b.lo,self.hi*b.hi),axis=0)
        lo=down(np.min(v,axis=0));hi=up(np.max(v,axis=0))
        mask=((self.lo==0)&(self.hi==0))|((b.lo==0)&(b.hi==0))
        return I(np.where(mask,0.,lo),np.where(mask,0.,hi))
    __rmul__=__mul__
    def reciprocal(self):
        if np.any((self.lo<=0)&(self.hi>=0)):raise RangeFailure("division interval contains zero")
        return I(down(1/self.hi),up(1/self.lo))
    def __truediv__(self,other):
        if isinstance(other,TM):return TM.const(other.s,self)/other
        return self*as_i(other).reciprocal()
    def __rtruediv__(self,other):return as_i(other)*self.reciprocal()
    def __pow__(self,n):
        if type(n) is not int:raise TypeError("interval powers require an integer")
        if n<0:return (self.reciprocal())**(-n)
        r=I.point(1.);b=self
        while n:
            if n&1:r=r*b
            n//=2
            if n:b=b*b
        return r
    def magnitude(self):return np.maximum(np.abs(self.lo),np.abs(self.hi))
    def midpoint_radius(self):
        same=self.lo==self.hi
        c=self.lo/2+self.hi/2
        c=np.where(same,self.lo,c)
        c=np.where(np.abs(c)<TINY,0.,c)
        r=up(np.maximum(np.abs(self.lo-c),np.abs(self.hi-c)))
        r=np.where(same&(c==self.lo),0.,r)
        return c,r
    def sum(self,axis=None):
        a=self.lo.reshape(-1) if axis is None else self.lo
        b=self.hi.reshape(-1) if axis is None else self.hi
        c,r=I(a,b).midpoint_radius()
        n=c.size if axis is None else c.shape[axis]
        if n>MAX_DOT_TERMS:raise RangeFailure("interval sum too long")
        y=np.sum(c,axis=axis,dtype=np.float64)
        absolute=positive_sum_up(np.abs(c),axis)
        rem=positive_sum_up(r,axis)
        err=positive_sum_up(np.stack(np.broadcast_arrays(
            positive_product_up(16*n*U,absolute),rem,16*n*TINY),axis=0),axis=0)
        zero=np.all((a==0)&(b==0),axis=axis)
        return I(np.where(zero,0.,down(y-err)),np.where(zero,0.,up(y+err)))
    def to_json(self):
        if self.lo.size==1:return [float(self.lo),float(self.hi)]
        return {"lo":self.lo.tolist(),"hi":self.hi.tolist()}

def as_i(x):
    if isinstance(x,I):return x
    if isinstance(x,Fraction):return I.rat(x.numerator,x.denominator)
    return I.point(x)

def imatmul(a,b):
    """Every original summand retained; no BLAS accuracy hypothesis is used.

    Each center entry is np.sum(np.multiply(...)) over the explicit inner
    dimension. The allowance 16*n*U exceeds the product/addition gamma bound.
    Positive error sums are themselves expanded by positive_sum_up.
    """
    a=as_i(a);b=as_i(b)
    if a.lo.ndim!=2 or b.lo.ndim!=2 or a.lo.shape[1]!=b.lo.shape[0]:
        raise RangeFailure("invalid interval matrix product shape")
    if a.is_zero() or b.is_zero():return I.zeros((a.lo.shape[0],b.lo.shape[1]))
    n=a.lo.shape[1]
    if n>MAX_DOT_TERMS:raise RangeFailure("matrix inner dimension exceeds arithmetic bound")
    ac,ar=a.midpoint_radius();bc,br=b.midpoint_radius()
    ls=[];hs=[]
    for start in range(0,len(ac),64):
        aa=ac[start:start+64];rr=ar[start:start+64]
        center=np.sum(aa[:,:,None]*bc[None,:,:],axis=1,dtype=np.float64)
        mag=positive_sum_up(positive_product_up(np.abs(aa)[:,:,None],np.abs(bc)[None,:,:]),1)
        input_terms=np.stack((
            positive_product_up(np.abs(aa)[:,:,None],br[None,:,:]),
            positive_product_up(rr[:,:,None],np.abs(bc)[None,:,:]),
            positive_product_up(rr[:,:,None],br[None,:,:])),axis=0)
        input_error=positive_sum_up(positive_sum_up(input_terms,axis=0),axis=1)
        err=positive_sum_up(np.stack(np.broadcast_arrays(
            positive_product_up(16*n*U,mag),input_error,16*n*TINY),axis=0),axis=0)
        zero=np.all(
            (((a.lo[start:start+64]==0)&(a.hi[start:start+64]==0))[:,:,None]|
             ((b.lo==0)&(b.hi==0))[None,:,:]),axis=1)
        ls.append(np.where(zero,0.,down(center-err)))
        hs.append(np.where(zero,0.,up(center+err)))
    return I(np.concatenate(ls,axis=0),np.concatenate(hs,axis=0))

def idot(a,b):
    a=as_i(a);b=as_i(b)
    if np.all(((a.lo==0)&(a.hi==0))|((b.lo==0)&(b.hi==0))):return I.point(0.)
    return imatmul(a.reshape(1,-1),b.reshape(-1,1)).scalar()

def _sqrt_point_bounds(x):
    if x<0:raise RangeFailure("negative square root")
    if x==0:return 0.,0.
    f=math.sqrt(x);exact=Fraction.from_float(float(x))
    lo=hi=f
    while Fraction.from_float(lo)**2>exact:lo=math.nextafter(lo,-math.inf)
    while Fraction.from_float(hi)**2<exact:hi=math.nextafter(hi,math.inf)
    return lo,hi

def isqrt(x):
    x=as_i(x).scalar()
    if x.lo<0:raise RangeFailure("square-root interval meets negative values")
    return I(_sqrt_point_bounds(float(x.lo))[0],_sqrt_point_bounds(float(x.hi))[1])

def _rational_exp_point(x):
    v=Fraction.from_float(float(x));k=0
    while abs(v)>Fraction(1,8):
        v/=2;k+=1
        if k>16:raise RangeFailure("exponential range exceeds fixed arithmetic envelope")
    term=Fraction(1);total=term
    for j in range(1,49):
        term=term*v/j;total+=term
    tail=2*abs(v)**49/math.factorial(49)
    ans=I(_fraction_bounds(total-tail)[0],_fraction_bounds(total+tail)[1])
    for _ in range(k):ans=ans*ans
    return ans

def iexp(x):
    x=as_i(x).scalar()
    return I(float(_rational_exp_point(float(x.lo)).lo),
             float(_rational_exp_point(float(x.hi)).hi))

def _rational_sincos_point(x):
    v=Fraction.from_float(float(x))
    if abs(v)>8:raise RangeFailure("elementary sine center outside declared rational enclosure")
    st=ss=v;ct=cs=Fraction(1)
    for j in range(1,41):
        st=-st*v*v/((2*j)*(2*j+1));ss+=st
        ct=-ct*v*v/((2*j-1)*(2*j));cs+=ct
    se=abs(v)**82/math.factorial(82)
    ce=abs(v)**81/math.factorial(81)
    return (I(_fraction_bounds(ss-se)[0],_fraction_bounds(ss+se)[1]),
            I(_fraction_bounds(cs-ce)[0],_fraction_bounds(cs+ce)[1]))

def _rational_atan_point(x):
    v=Fraction.from_float(float(x))
    if abs(v)>Fraction(13,20):raise RangeFailure("arctangent center outside declared half-angle chart")
    total=Fraction(0);power=v
    for j in range(96):
        total+=(-1 if j&1 else 1)*power/(2*j+1)
        power*=v*v
    tail=abs(v)**193/193
    return I(_fraction_bounds(total-tail)[0],_fraction_bounds(total+tail)[1])

def rational_sin_cos(p,q=1):
    x=Fraction(p,q);sf=Fraction(0);cf=Fraction(0)
    for j in range(41):
        sf+=(-1 if j&1 else 1)*x**(2*j+1)/math.factorial(2*j+1)
        cf+=(-1 if j&1 else 1)*x**(2*j)/math.factorial(2*j)
    se=abs(x)**82/math.factorial(82);ce=abs(x)**81/math.factorial(81)
    return (I(_fraction_bounds(sf-se)[0],_fraction_bounds(sf+se)[1]),
            I(_fraction_bounds(cf-ce)[0],_fraction_bounds(cf+ce)[1]))

class Spec:
    def __init__(self,degree,dimension=3):
        self.p=int(degree);self.d=int(dimension)
        self.idx=sorted((a for a in product(range(self.p+1),repeat=self.d)
                         if sum(a)<=self.p),key=lambda a:(sum(a),a))
        self.pos={a:i for i,a in enumerate(self.idx)};self.n=len(self.idx)
        self.conv=[]
        self.dropped=[]
        for a in self.idx:
            pairs=[(i,j) for i,b in enumerate(self.idx) for j,c in enumerate(self.idx)
                   if tuple(x+y for x,y in zip(b,c))==a]
            self.conv.append((np.array([v[0] for v in pairs],np.int64),
                              np.array([v[1] for v in pairs],np.int64)))
        for i,a in enumerate(self.idx):
            for j,b in enumerate(self.idx):
                if sum(a)+sum(b)>self.p:self.dropped.append((i,j))
        self.drop_a=np.array([v[0] for v in self.dropped],np.int64)
        self.drop_b=np.array([v[1] for v in self.dropped],np.int64)
        self._bernstein=None
    def bernstein(self):
        if self._bernstein is not None:return self._bernstein
        rows=list(product(range(self.p+1),repeat=self.d))
        lo=np.empty((len(rows),self.n));hi=lo.copy()
        @lru_cache(None)
        def weight(k,b):
            return sum((Fraction(math.comb(k,j)*2**j*(-1)**(k-j)*math.comb(b,j),
                                 math.comb(self.p,j))
                        for j in range(min(k,b)+1)),Fraction(0))
        for j,b in enumerate(rows):
            for k,a in enumerate(self.idx):
                z=Fraction(1)
                for aa,bb in zip(a,b):z*=weight(aa,bb)
                lo[j,k],hi[j,k]=_fraction_bounds(z)
        self._bernstein=I(lo,hi)
        return self._bernstein

class TM:
    """Finite total-degree polynomial in the same box labels plus an interval."""
    def __init__(self,spec,coeff=None,error=None):
        self.s=spec
        self.c=I.zeros(spec.n) if coeff is None else as_i(coeff)
        if self.c.lo.shape!=(spec.n,):raise RangeFailure("Taylor coefficient shape mismatch")
        self.e=I.point(0.) if error is None else as_i(error).scalar()
    @classmethod
    def const(cls,spec,x):
        x=as_i(x).scalar();lo=np.zeros(spec.n);hi=lo.copy()
        lo[0]=x.lo;hi[0]=x.hi
        return cls(spec,I(lo,hi))
    @classmethod
    def var(cls,spec,axis,center,half):
        ans=cls.const(spec,center)
        unit=tuple(1 if k==axis else 0 for k in range(spec.d))
        ans.c.lo[spec.pos[unit]]=float(half);ans.c.hi[spec.pos[unit]]=float(half)
        return ans
    def copy(self):return TM(self.s,self.c.copy(),self.e.copy())
    def _other(self,x):
        if isinstance(x,TM):
            if x.s is not self.s:raise RangeFailure("different Taylor boxes cannot be combined")
            return x
        return TM.const(self.s,x)
    def __neg__(self):return TM(self.s,-self.c,-self.e)
    def __add__(self,x):
        b=self._other(x);return TM(self.s,self.c+b.c,self.e+b.e)
    __radd__=__add__
    def __sub__(self,x):return self+-self._other(x)
    def __rsub__(self,x):return self._other(x)+-self
    def polynomial_range(self,bernstein=True):
        if bernstein:
            b=imatmul(self.s.bernstein(),self.c.reshape(-1,1))
            return I(float(np.min(b.lo)),float(np.max(b.hi)))
        r=float(positive_sum_up(self.c.magnitude()[1:]))
        return self.c[0]+I.symmetric(r)
    def range(self,bernstein=True):return self.polynomial_range(bernstein)+self.e
    def __mul__(self,x):
        if not isinstance(x,TM):
            scale=as_i(x).scalar()
            return TM(self.s,self.c*scale,self.e*scale)
        b=self._other(x)
        if self.c.is_zero() and self.e.is_zero():return TM.const(self.s,0.)
        if b.c.is_zero() and b.e.is_zero():return TM.const(self.s,0.)
        lo=np.zeros(self.s.n);hi=lo.copy()
        for k,(ii,jj) in enumerate(self.s.conv):
            z=idot(self.c[ii],b.c[jj]);lo[k]=z.lo;hi[k]=z.hi
        tail=0.
        if len(self.s.drop_a):
            tail=float(positive_sum_up(positive_product_up(
                self.c.magnitude()[self.s.drop_a],b.c.magnitude()[self.s.drop_b])))
        err=I.symmetric(tail)+self.polynomial_range(False)*b.e+b.polynomial_range(False)*self.e+self.e*b.e
        return TM(self.s,I(lo,hi),err)
    __rmul__=__mul__
    def __pow__(self,n):
        if type(n) is not int:raise TypeError("Taylor integer power required")
        if n<0:return tinv(self)**(-n)
        ans=TM.const(self.s,1.);b=self
        while n:
            if n&1:ans=ans*b
            n//=2
            if n:b=b*b
        return ans
    def __truediv__(self,x):
        if not isinstance(x,TM):return self*as_i(x).reciprocal()
        return self*tinv(self._other(x))
    def __rtruediv__(self,x):return self._other(x)*tinv(self)

def _absrange(x):
    return float(x.range().magnitude())

def _extra(x,r):
    x.e=x.e+I.symmetric(float(r));return x

def tinv(x):
    r=x.range()
    if r.lo<=0<=r.hi:raise RangeFailure("Taylor denominator cannot yet be separated from zero")
    c=float(r.lo/2+r.hi/2)
    if c==0:raise RangeFailure("zero reciprocal center")
    y=(x-TM.const(x.s,c))*I.point(c).reciprocal()
    theta=_absrange(y)
    if theta>=1:raise RangeFailure("reciprocal geometric series not contractive")
    n=2*x.s.p+16
    total=TM.const(x.s,1.);power=TM.const(x.s,1.)
    for k in range(1,n+1):
        power=power*(-y);total=total+power
    ans=total*I.point(c).reciprocal()
    tail=I.point(float(I.point(c).reciprocal().magnitude()))*I.point(theta)**(n+1)/(I.point(1.)-I.point(theta))
    return _extra(ans,float(tail.hi))

def tsqrt(x):
    r=x.range()
    if r.lo<=0:raise RangeFailure("Taylor square root not yet strictly positive")
    c=float(r.lo/2+r.hi/2)
    y=(x-TM.const(x.s,c))*I.point(c).reciprocal()
    theta=_absrange(y)
    if theta>=1:raise RangeFailure("square-root binomial series not contractive")
    n=2*x.s.p+16;co=Fraction(1)
    total=TM.const(x.s,1.);power=TM.const(x.s,1.)
    for k in range(1,n+1):
        power=power*y;co*=Fraction(3-2*k,2*k);total=total+power*co
    base=isqrt(I.point(c));ans=total*base
    tail=base*I.point(theta)**(n+1)/(I.point(1.)-I.point(theta))
    return _extra(ans,float(tail.hi))

def texp(x):
    center=float(x.c[0].lo/2+x.c[0].hi/2)
    y=x-center;theta=_absrange(y);n=2*x.s.p+16
    total=TM.const(x.s,1.);power=TM.const(x.s,1.)
    for k in range(1,n+1):
        power=power*y/k;total=total+power
    base=iexp(I.point(center));ans=total*base
    tail=(iexp(I.point(theta))*I.point(theta)**(n+1)/I.rat(math.factorial(n+1)))
    return _extra(ans,float((base*tail).magnitude()))

def tsincos(x):
    center=float(x.c[0].lo/2+x.c[0].hi/2)
    s0,c0=_rational_sincos_point(center)
    y=x-center;theta=_absrange(y);n=2*x.s.p+20
    ss=TM.const(x.s,s0);cc=TM.const(x.s,c0);power=TM.const(x.s,1.)
    for k in range(1,n+1):
        power=power*y/k
        sc=(s0,c0,-s0,-c0)[k%4];co=(c0,-s0,-c0,s0)[k%4]
        ss=ss+power*sc;cc=cc+power*co
    tail=I.point(theta)**(n+1)/I.rat(math.factorial(n+1))
    return _extra(ss,float(tail.hi)),_extra(cc,float(tail.hi))

def tatan_small(x):
    center=float(x.c[0].lo/2+x.c[0].hi/2)
    if abs(center)>.65:raise RangeFailure("arctangent local center outside interval chart")
    y=(x-center)/(1+center*x)
    theta=_absrange(y)
    if theta>=1:raise RangeFailure("arctangent power series not contractive")
    total=TM.const(x.s,_rational_atan_point(center));power=y;square=y*y
    for k in range(48):
        total=total+power*Fraction((-1)**k,2*k+1)
        power=power*square
    tail=I.point(theta)**97/I.rat(97)
    return _extra(total,float(tail.hi))

def tatan(x):
    y=x/(1+tsqrt(1+x*x))
    return 2*tatan_small(y)

def tpower(x,p):
    p=Fraction(p)
    if p.denominator not in (1,2):raise RangeFailure("only integer and half powers are declared")
    if p.denominator==1:return x**p.numerator
    if p<0:return tinv(tpower(x,-p))
    return x**(p.numerator//2)*tsqrt(x)

def tdot(a,b):
    if len(a)!=len(b):raise RangeFailure("vector dot shape mismatch")
    return sum((x*y for x,y in zip(a,b)),TM.const(a[0].s,0.))

def tcross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]

def tmatmul(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),TM.const(a[0][0].s,0.))
             for j in range(len(b[0]))] for i in range(len(a))]

def tdet2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
