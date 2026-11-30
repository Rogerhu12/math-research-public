"""Finite Laurent centers with an outward weighted Wiener-norm error, using integer convolution."""
from fractions import Fraction as F
import math
import numpy as np

N=128
D=1<<116
L=2*N+1
R=F(257,256)
def ceil(x,y):return -((-x)//y)
def rnd(x,y):return (2*x+y)//(2*y)
def zero():return np.zeros(L,dtype=object)
def weight(k):
    q=R**abs(k)
    return ceil(D*q.numerator,q.denominator)
weights=[weight(i) for i in range(2*N+1)]
wn=np.array([weights[abs(j)] for j in range(-2*N,2*N+1)],dtype=object)
def normcenter(x,y):
    return ceil(int((wn[N:3*N+1]*(abs(x)+abs(y))).sum()),D)
def frac(f):
    f=F(f);v=rnd(D*f.numerator,f.denominator)
    return v,ceil(abs(D*f.numerator-v*f.denominator),f.denominator)
class W:
    def __init__(self,x=None,y=None,err=0):
        self.x=zero() if x is None else x;self.y=zero() if y is None else y
        self.err=int(err);self.cn=normcenter(self.x,self.y)
    def n(self):return self.cn+self.err
    def size(self):return F(self.n(),D)
    def widen(self,err):return W(self.x,self.y,self.err+int(err))
    def __add__(self,b):
        b=c(b);return W(self.x+b.x,self.y+b.y,self.err+b.err)
    __radd__=__add__
    def __neg__(self):return W(-self.x,-self.y,self.err)
    def __sub__(self,b):return self+(-c(b))
    def __rsub__(self,b):return c(b)+(-self)
    def __mul__(self,b):
        b=c(b)
        X=np.convolve(self.x,b.x)-np.convolve(self.y,b.y)
        Y=np.convolve(self.x,b.y)+np.convolve(self.y,b.x)
        x=(X[N:3*N+1]+D//2)//D;y=(Y[N:3*N+1]+D//2)//D
        X[N:3*N+1]-=D*x;Y[N:3*N+1]-=D*y
        rem=ceil(int((wn*(abs(X)+abs(Y))).sum()),D*D)
        op=ceil(self.cn*b.err+b.cn*self.err+self.err*b.err,D)
        return W(x,y,rem+op)
    __rmul__=__mul__
    def inv(self):
        b=self.proposal(lambda v:1/v)
        e=(1-self*b).n()
        assert e<D,(e/D,self.x[N]/D)
        return b.widen(ceil(b.n()*e,D-e))
    def root(self):
        b=self.proposal(np.sqrt)
        # A real Fourier-symmetric center, positive at every real angle.
        assert np.array_equal(b.x,b.x[::-1]) and np.array_equal(b.y,-b.y[::-1])
        assert 2*b.x[N]>b.cn
        h=b.inv();v=((self-b*b)*h*h).n()
        assert v<D
        return b.widen(ceil(b.n()*v,D-v))
    def exponential(self):
        e=self.n();assert 10*e<D
        term=c(1);total=term
        for j in range(1,10):
            term=term*self*c(F(1,j));total+=term
        return total.widen(ceil(2*e**10,D**9*math.factorial(10)))
    def integral(self):
        # Mean-zero periodic primitive, including projection to nonzero frequencies.
        x=zero();y=zero();err=self.err
        for i in range(L):
            k=i-N
            if k==0:continue
            den=abs(k);t=1 if k>0 else -1
            x[i]=rnd(t*self.y[i],den);y[i]=rnd(-t*self.x[i],den)
            err+=ceil((abs(t*self.y[i]-den*x[i])+abs(-t*self.x[i]-den*y[i]))*weights[den],den*D)
        return W(x,y,err)
    def proposal(self,fn):
        k=np.arange(-N,N+1);buf=np.zeros(2048,complex)
        buf[k%len(buf)]=np.array(self.x,dtype=float)/D+1j*np.array(self.y,dtype=float)/D
        points=fn(np.fft.ifft(buf)*len(buf))
        data=(np.fft.fft(points)/len(buf))[k%len(buf)]
        xr=zero();yi=zero()
        # Current proposals are for real and even functions. Enforce that symmetry exactly.
        assert np.array_equal(self.x,self.x[::-1]) and not any(self.y)
        for j in range(N+1):xr[N-j]=xr[N+j]=int(round(data[N+j].real*D))
        return W(xr,yi)
    def __truediv__(self,b):return self*c(b).inv()
def c(z):
    if isinstance(z,W):return z
    v,e=frac(z);x=zero();x[N]=v;return W(x,err=e)
def modes(rows):
    x=zero();y=zero();err=0
    for k,a,b in rows:
        q,e=frac(a);h,f=frac(b);x[N+k]+=q;y[N+k]+=h
        err+=ceil((e+f)*weights[abs(k)],D)
    return W(x,y,err)
def cosine(k,v):return modes([(k,F(v)/2,0),(-k,F(v)/2,0)])
def sine(k,v):return modes([(k,0,-F(v)/2),(-k,0,F(v)/2)])
J=modes([(0,0,1)])
