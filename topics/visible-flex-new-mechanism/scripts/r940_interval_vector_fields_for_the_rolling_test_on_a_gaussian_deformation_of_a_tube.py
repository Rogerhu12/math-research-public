"""Outward IEEE elementary arithmetic and an Arb-enclosed Gaussian table."""
import numpy as np
from flint import arb
Q=10**12
def down(a):return np.nextafter(a,-np.inf)
def up(a):return np.nextafter(a,np.inf)
class I:
    def __init__(self,l,u=None):
        self.l=np.asarray(l,dtype=float);self.u=self.l if u is None else np.asarray(u,dtype=float)
    def __add__(self,y):
        y=iv(y);return I(down(self.l+y.l),up(self.u+y.u))
    __radd__=__add__
    def __neg__(self):return I(-self.u,-self.l)
    def __sub__(self,y):return self+-iv(y)
    def __rsub__(self,y):return iv(y)+-self
    def __mul__(self,y):
        y=iv(y);a=self.l*y.l;b=self.l*y.u;c=self.u*y.l;d=self.u*y.u
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(self):
        if np.any((self.l<=0)&(self.u>=0)):raise ArithmeticError('interval inverse contains zero')
        return I(down(1/self.u),up(1/self.l))
    def __truediv__(self,y):return self*iv(y).inv()
    def sq(self):
        low=np.maximum(0,np.maximum(self.l,-self.u));high=np.maximum(abs(self.l),abs(self.u))
        return I(down(low*low),up(high*high))
    def sqrt(self):
        if np.any(self.u<0):raise ArithmeticError('impossible square root')
        return I(down(np.sqrt(np.maximum(0,self.l))),up(np.sqrt(np.maximum(0,self.u))))
def iv(x):return x if isinstance(x,I) else I(x)
def ai(a):
    l=down(float(a.lower()));u=up(float(a.upper()))
    if not (arb(l)<a and arb(u)>a):raise ArithmeticError('Arb to IEEE enclosure failed')
    return I(l,u)
def quant(l,u,q):
    l=np.asarray(l);u=np.asarray(u)
    if max(np.max(abs(l)),np.max(abs(u)),q)>2**52:raise ArithmeticError('integer conversion range')
    return I(down(l.astype(float)/q),up(u.astype(float)/q))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def ss(a):return sum(x.sq() for x in a)
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mul(a,b):return [x*b for x in a]
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def mt(m):return list(zip(*m))
def mv(m,v):return [dot(a,v) for a in m]
def cof(m):return [cross(m[1],m[2]),cross(m[2],m[0]),cross(m[0],m[1])]
def normalized(v):
    n=ss(v).sqrt().inv()
    return mul(v,n)
_table=None
def gauss(q):
    global _table
    K=4096;n=32*K
    if _table is None:
        low=[];hi=[]
        for i in range(n+1):
            a=(-arb(i)/K).exp();z=ai(a);low.append(float(z.l));hi.append(float(z.u))
        _table=np.asarray(low),np.asarray(hi)
    # 4096 is a power of two, so the table index multiplication is exact.
    s=np.maximum(0,q.l);t=np.maximum(0,q.u)
    il=np.minimum(n,np.floor(s*K)).astype(int);ih=np.minimum(n,np.ceil(t*K)).astype(int)
    return I(np.where(t>32,0.,_table[0][ih]),_table[1][il])
