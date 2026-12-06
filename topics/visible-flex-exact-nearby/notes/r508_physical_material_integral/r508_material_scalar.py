"""Interval powers and physical-angle projections of the frozen balanced scalar.

All original input arrays are binary64 dyadics. Artificial files used by this
consumer consist solely of regenerated scalar jets and their separately
verified metadata; no large regenerated file belongs to the repository.
"""
import hashlib
import json
import math
from pathlib import Path
import numpy as np

EPS=2.0**-48
TINY=1.0e-300

class Ball:
    __slots__=("c","r")
    def __init__(self,c,r=0.0):
        self.c,self.r=c,r
    def __add__(x,y):
        if not isinstance(y,Ball): y=Ball(y)
        c=x.c+y.c; r=x.r+y.r
        return Ball(c,r+(abs(c)+r)*EPS+TINY)
    __radd__=__add__
    def __neg__(x): return Ball(-x.c,x.r)
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return y+(-x)
    def __mul__(x,y):
        if not isinstance(y,Ball): y=Ball(y)
        c=x.c*y.c
        r=abs(x.c)*y.r+abs(y.c)*x.r+x.r*y.r
        return Ball(c,r+(abs(c)+r)*EPS+TINY)
    __rmul__=__mul__
    def recip(x):
        z=(abs(x.c)-x.r)*(1-EPS)-TINY
        if np.any(z<=0): raise ArithmeticError("zero enclosure in reciprocal")
        c=1/x.c; r=abs(c)*x.r/z
        return Ball(c,r+(abs(c)+r)*EPS+TINY)
    def __truediv__(x,y): return x*(y if isinstance(y,Ball) else Ball(y)).recip()
    def sqrt(x):
        lo=(x.c-x.r)*(1-EPS)-TINY
        if np.any(lo<=0): raise ArithmeticError("zero enclosure in square root")
        c=np.sqrt(x.c);r=x.r/(np.sqrt(lo)+c)
        return Ball(c,r+(abs(c)+r)*EPS+TINY)
    def mag(x): return (abs(x.c)+x.r)*(1+EPS)+TINY
    def at(x,i): return Ball(x.c[i],x.r[i] if np.ndim(x.r) else x.r)
    def sum(x,axis=None):
        c=np.sum(x.c,axis=axis);r=np.sum(x.r+np.zeros_like(x.c),axis=axis)
        n=np.size(x.c) if axis is None else np.shape(x.c)[axis]
        total=np.sum(abs(x.c),axis=axis)+r
        return Ball(c,r+total*((n+4)*EPS)+n*TINY)
    def hull(x): return [(x.c-x.r),x.c+x.r]
    @staticmethod
    def endpoints(l,h):
        c=(l+h)*.5
        return Ball(c,np.maximum(abs(c-l),abs(h-c))+(abs(c)+abs(l)+abs(h))*EPS+TINY)

def prefix(v):
    c=v.c.copy();r=np.broadcast_to(v.r,c.shape).copy()
    step=1
    while step<len(c):
        b=Ball(c[step:],r[step:])+Ball(c[:-step],r[:-step])
        c[step:],r[step:]=b.c,b.r
        step*=2
    return Ball(np.concatenate((np.zeros_like(c[:1]),c)),np.concatenate((np.zeros_like(r[:1]),r)))

def ballstack(items):
    c=np.stack([a.c for a in items])
    r=np.stack([np.broadcast_to(a.r,np.shape(a.c)) for a in items]);return Ball(c,r)

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class Scalar:
    def __init__(self,meta,jets):
        if digest(meta)!="ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b" or digest(jets)!="55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5":
            raise ValueError("different physical scalar jets or time input")
        m=json.loads(Path(meta).read_text());e=m["e"];self.times=np.array(m["times"]);n=len(self.times)-1
        self.jets=np.memmap(jets,dtype="<f8",mode="r",shape=(n+1,e,3))
        self.v=Ball(np.empty((n+1,e)),np.empty((n+1,e)))
        self.p=Ball(np.empty((n+1,e)),np.empty((n+1,e)))
        self.ca=Ball(np.empty(e),np.empty(e));self.cb=Ball(np.empty(e),np.empty(e))
        h=Ball(self.times[1:,None])-Ball(self.times[:-1,None]);h2=h*h
        L=Ball(6.)-Ball(5.05);T=Ball(self.times[-1]);mid=(Ball(6.)+Ball(5.05))*.5
        for j in range(0,e,8):
            k=min(j+8,e);g=self.jets[:,j:k]
            A,B=Ball(g[:-1,:,0]),Ball(g[1:,:,0])
            D,E=h*Ball(g[:-1,:,1]),h*Ball(g[1:,:,1])
            F,G=h2*Ball(g[:-1,:,2]),h2*Ball(g[1:,:,2])
            p0=Ball(np.array(m["start"][e+j:e+k]));v0=Ball(np.array(m["start"][j:k]))
            pm=(A+B)*.5+(D-E)/10+(F+G)/120
            vm=(5*A+2*B)/14+(13*D-8*E)/210+(4*F+3*G)/840
            p=prefix(h*pm)+p0
            v=prefix(h*p.at(slice(None,-1))+h2*vm)+v0
            self.v.c[:,j:k],self.v.r[:,j:k]=v.c,v.r
            self.p.c[:,j:k],self.p.r[:,j:k]=p.c,p.r
            dp=p.at(-1)-Ball(np.array(m["end"][e+j:e+k]));dv=v.at(-1)-Ball(np.array(m["end"][j:k]))
            ca=-140*dp/L;cb=2520*(dv-(T-mid)*dp)/(L*L)
            self.ca.c[j:k],self.ca.r[j:k]=ca.c,ca.r;self.cb.c[j:k],self.cb.r[j:k]=cb.c,cb.r
    def data(self,i):
        h=Ball(self.times[i+1])-Ball(self.times[i]);q=Ball(self.jets[i,:,0]);d=h*Ball(self.jets[i,:,1])
        e=h*h*Ball(self.jets[i,:,2]);Q=Ball(self.jets[i+1,:,0]);D=h*Ball(self.jets[i+1,:,1])
        E=h*h*Ball(self.jets[i+1,:,2]);a=Q-q-d-e*.5;b=D-d-e;c=E-e
        return self.v.at(i),self.p.at(i),h,[q,d,e*.5,10*a-4*b+c*.5,-15*a+7*b-c,6*a-3*b+c*.5]

def root_table(N):
    if N<4 or N&(N-1):raise ValueError("power-of-two quadrature required")
    c,s=Ball(0.),Ball(1.)
    m=4
    while m<N:
        nc=((1+c)*.5).sqrt()
        # Stable half-angle sine, avoiding subtraction near one.
        s=s/(2*nc);c=nc;m*=2
    C,S=np.empty(N),np.empty(N);ec,es=np.empty(N),np.empty(N);x,y=Ball(1.),Ball(0.)
    for k in range(N//4):
        for j,(z,t) in enumerate(((x,y),(-y,x),(-x,-y),(y,-x))):
            i=k+j*N//4;C[i],ec[i],S[i],es[i]=z.c,z.r,t.c,t.r
        x,y=x*c-y*s,x*s+y*c
    return Ball(C,ec),Ball(S,es)

def rational_grid(N,e,arcs=False):
    c,s=root_table(N);K=np.arange(e);ix=(K[:,None]*np.arange(N)[None,:])%N
    co,si=Ball(c.c[ix],c.r[ix]),Ball(s.c[ix],s.r[ix]);a=Ball(.43)
    if arcs:
        h=3.141592653589794/N
        co=Ball(co.c,co.r+np.minimum(2.,h*K[:,None])*(1+EPS)+TINY)
        si=Ball(si.c,si.r+np.minimum(2.,h*K[:,None])*(1+EPS)+TINY)
        c=Ball(c.c,c.r+h*(1+EPS)+TINY);s=Ball(s.c,s.r+h*(1+EPS)+TINY)
    A=(1+a*a)/(1-a*a);B=(2*a)/(1-a*a)
    jac=A+B*c;J=3*jac;JJ=-3*B*s*J
    return (co,-Ball(K[:,None])*si,-Ball((K*K)[:,None])*co),jac,J,JJ

def dot_matrix(X,Y):
    # No subtraction of residual sums or unverified FFT. Each dot product is
    # a sum of at most e rounded products (FMA is also covered by this fee).
    c=X.c @ Y.c
    rx=np.broadcast_to(X.r,np.shape(X.c));ry=np.broadcast_to(Y.r,np.shape(Y.c))
    r=rx @ (np.abs(Y.c)+ry)+abs(X.c) @ ry
    g=(X.c.shape[-1]+5)*EPS
    m=abs(X.c) @ abs(Y.c)
    return Ball(c,r+(m+r)*g+TINY*(X.c.shape[-1]+5))

class AngleField:
    def __init__(self,scalar,N=1024,arcs=False):
        self.Z=scalar;self.N=N
        self.basis,self.jac,self.J,self.JJ=rational_grid(N,scalar.jets.shape[1],arcs)
        self.last=-1
        self.bubbles=self.project(ballstack([scalar.ca,scalar.cb]))
    def project(self,Z):
        a,b,c=(dot_matrix(Z,m) for m in self.basis)
        return (a,b*self.J,c*self.J*self.J+b*self.JJ)
    def base(self,i):
        if i!=self.last:
            v,p,h,a=self.Z.data(i)
            self.coeff=self.project(ballstack([v,p]+a));self.last=i
        return self.coeff
