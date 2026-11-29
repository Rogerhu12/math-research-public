"""Scalar value and first/second ordinary derivatives in the material angle."""
import numpy as np


class Jet:
    __array_priority__=10000
    def __init__(self,value,first=0.,second=0.):
        self.v,self.d,self.dd=np.broadcast_arrays(np.asarray(value),np.asarray(first),np.asarray(second))
    def __add__(self,other):
        y=jet(other)
        return Jet(self.v+y.v,self.d+y.d,self.dd+y.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.dd)
    def __sub__(self,other):return self+-jet(other)
    def __rsub__(self,other):return jet(other)+-self
    def __mul__(self,other):
        y=jet(other)
        return Jet(self.v*y.v,self.d*y.v+self.v*y.d,self.dd*y.v+2*self.d*y.d+self.v*y.dd)
    __rmul__=__mul__
    def __truediv__(self,other):
        y=jet(other);r=1/y.v
        return self*unary(y,r,-r*r,2*r*r*r)
    def __rtruediv__(self,other):return jet(other)/self
    def __pow__(self,n):
        if n==0:return jet(np.ones_like(self.v))
        if n==1:return self
        return unary(self,self.v**n,n*self.v**(n-1),n*(n-1)*self.v**(n-2))
    def at(self,i):return Jet(self.v[i],self.d[i],self.dd[i])


def jet(x):return x if isinstance(x,Jet) else Jet(x)
def unary(x,v,one,two):
    return Jet(v,one*x.d,two*x.d*x.d+one*x.dd)
def sin(x):
    x=jet(x);v=np.sin(x.v)
    return unary(x,v,np.cos(x.v),-v)
def cos(x):
    x=jet(x);v=np.cos(x.v)
    return unary(x,v,-np.sin(x.v),-v)
def tanh(x):
    x=jet(x);v=np.tanh(x.v);d=1-v*v
    return unary(x,v,d,-2*v*d)
def atan(x):
    x=jet(x);d=1/(1+x.v*x.v)
    return unary(x,np.arctan(x.v),d,-2*x.v*d*d)
def acos(x):
    x=jet(x);d=1/np.sqrt(1-x.v*x.v)
    return unary(x,np.arccos(x.v),-d,-x.v*d**3)
def sqrt(x):
    x=jet(x);v=np.sqrt(x.v)
    return unary(x,v,.5/v,-.25/v**3)
def exp(x):
    x=jet(x);v=np.exp(x.v)
    return unary(x,v,v,v)
def pick(mask,x,y):
    x,y=jet(x),jet(y)
    return Jet(*[np.where(mask,a,b) for a,b in zip((x.v,x.d,x.dd),(y.v,y.d,y.dd))])
def clipclock(x):
    x=jet(x)
    y=pick(x.v.real<=0.,0.,pick(x.v.real>=1.,1.,x))
    return y**3*(10-15*y+6*y*y)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),0.)
def scale(s,v):return [s*x for x in v]
def add(a,b):return [x+y for x,y in zip(a,b)]
def maximum_piece(x):
    x=jet(x)
    return pick(x.v.real>0.,x,0.)
def stable_positive(x):
    y=sqrt(x*x+.0001)
    # Avoid subtracting nearly equal positive numbers on either branch.
    positive=x.v.real>=0
    den=pick(positive,1.,y-x)
    return pick(positive,(y+x)/2,.00005/den)
