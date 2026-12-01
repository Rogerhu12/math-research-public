"""Rigorous l1-coefficient balls on a fixed dyadic grid for the rational polynomial audit."""
from fractions import Fraction as F
from math import comb,lcm
import numpy as np

class FixedPoly:
    bits=224
    one=1<<bits
    def __init__(self,coeff,radius=0):
        self.a=np.asarray(coeff,dtype=object);self.error=int(radius)
    @classmethod
    def rational(cls,values):
        z=np.asarray(values,dtype=object);a=[];e=0
        for x in z.ravel():
            y=F(x)*cls.one;q,b=divmod(y.numerator,y.denominator);a.append(q);e+=int(b!=0)
        return cls(np.asarray(a,dtype=object).reshape(z.shape),e)
    @classmethod
    def scalar(cls,s):return cls.rational([[F(s)]])
    def __neg__(self):return type(self)(-self.a,self.error)
    def __add__(self,other):
        if not isinstance(other,type(self)):other=self.scalar(other)
        x,y=self.a,other.a;w=max(x.shape[1],y.shape[1]);out=np.zeros((max(len(x),len(y)),w),dtype=object)
        for a in (x,y):
            m=(w-a.shape[1])//2;out[:len(a),m:m+a.shape[1]]+=a
        return type(self)(out,self.error+other.error)
    __radd__=__add__
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        cls=type(self)
        if not isinstance(other,cls):
            s=F(other);z=self.a*s.numerator
            if s.denominator==1:return cls(z,self.error*abs(s.numerator))
            return cls(z//s.denominator,(self.error*abs(s.numerator)+s.denominator-1)//s.denominator+z.size)
        x,y=self.a,other.a;out=np.zeros((len(x)+len(y)-1,x.shape[1]+y.shape[1]-1),dtype=object)
        for i,aa in enumerate(x):
            for j,bb in enumerate(y):
                if len(bb)==1:out[i+j]+=aa*bb[0]
                elif len(aa)==1:out[i+j]+=bb*aa[0]
                else:out[i+j]+=np.convolve(aa,bb)
        er=(sum(abs(x.ravel()))*other.error+sum(abs(y.ravel()))*self.error+self.error*other.error+self.one-1)//self.one
        return cls(out>>self.bits,er+out.size)
    __rmul__=__mul__
    def radial_derivative(self,step):
        n=len(self.a)-1;z=self.a[1:]*np.arange(1,n+1,dtype=object)[:,None]
        return type(self)(z,n*self.error)*(1/step)
    def angular(self):
        n=self.a.shape[1]-1
        return type(self)(self.a*np.arange(-n,n+1,2,dtype=object),n*self.error)
    def upper(self):
        n=len(self.a)-1;com=lcm(*(comb(n,k) for k in range(n+1)))
        z=self.a*np.array([com//comb(n,k) for k in range(n+1)],dtype=object)[:,None]
        numer=max(sum(abs(sum(comb(i,k)*z[k] for k in range(i+1)))) for i in range(n+1))
        return F(numer+com*self.error,self.one*com)
