"""Directed enclosures for the exact cubic splines and Fourier fields of the real material chart."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import numpy as np
import mpmath as mp
from scipy.interpolate import CubicSpline
from c9e73f4a_mobile_embedding import I,rounded,down,up
from c9e73f4a_curvature_packet import powers

def iv(q):
    return rounded(q)

def pair(a,b):
    return I(iv(a).lo,iv(b).hi)

def hull(a,b):
    return I(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))

def items(z,*a):
    return I(z.lo[a],z.hi[a])

def reduce_sum(x,axis):
    # Standard absolute backward-error bound for any order of at most n-1
    # binary64 additions; the offset also covers subnormal absolute roundoff.
    n=x.lo.shape[axis];m=np.maximum(abs(x.lo),abs(x.hi)).sum(axis=axis)
    d=up((4*n*np.finfo(float).eps)*(m+1e-245))
    return I(down(x.lo.sum(axis=axis)-d),up(x.hi.sum(axis=axis)+d))

def power(x,n):
    ans=I(1.)
    for _ in range(n):ans=ans*x
    return ans

def rjet(p,l,r,a,b):
    """Horner powers in native x=(t-l)/(r-l), together with true t derivative."""
    x=pair((a-l)/(r-l),(b-l)/(r-l));y=I(0.);v=I(0.)
    for k in reversed(range(p.lo.shape[0])):
        v=v*x+y;y=y*x+p[k]
    return y,v*iv(1/(r-l))

class ExactPieces:
    def __init__(self,edges,rule):
        self.edges=tuple(sorted(set(map(Q,edges))));self.rule=rule
    @lru_cache(maxsize=256)
    def coeffs(self,j):
        return iv(self.rule(self.edges[j],self.edges[j+1]))
    def get(self,a,b):
        j=min(len(self.edges)-2,bisect_right(self.edges,a)-1)
        if j<0 or b>self.edges[j+1]:raise ValueError('unpartitioned exact piece')
        return rjet(self.coeffs(j),self.edges[j],self.edges[j+1],a,b)
    @classmethod
    def from_spline(cls,s):
        return cls(s.tables[0][0],lambda a,b:powers(s,a,b))

class NotAKnot:
    """Enclose the exact interpolant of binary64 samples, not rounded SciPy piece joins."""
    def __init__(self,t,y):
        t=np.asarray(t);y=np.asarray(y);n=len(t)
        if n<4 or np.any(np.diff(t)<=0):raise ValueError('invalid interpolant mesh')
        self.edges=list(map(Q,t));self.y=iv(y)
        # The float solve only proposes interior second derivatives. Bound the
        # residual in the exact normalized linear system, eliminating both
        # endpoint not-a-knot rows. Every interior diagonal exceeds the sum of
        # off-diagonal moduli by >=1, including both eliminated endpoint rows.
        h=iv(np.array([b-a for a,b in zip(self.edges,self.edges[1:])],object)[:,None,None])
        approx=CubicSpline(t,y,axis=0);m=approx(t[1:-1],2);p=I(m);s=(self.y[1:]-self.y[:-1])*h.inv()
        S=h[:-1]+h[1:];rhs=6*(s[1:]-s[:-1])*S.inv()
        lo=np.minimum(0.,np.zeros_like(m));hi=lo.copy()
        first=h[0]*h[1].inv();last=h[-1]*h[-2].inv()
        for i,row in [(0,(2+first)*p[0]+(1-first)*p[1]),
                      (-1,(2+last)*p[-1]+(1-last)*p[-2])]:
            er=row-rhs[i];lo[i],hi[i]=er.lo,er.hi
        er=2*p[1:-1]+(h[1:-2]*p[:-2]+h[2:-1]*p[2:])*S[1:-1].inv()-rhs[1:-1]
        lo[1:-1],hi[1:-1]=er.lo,er.hi
        e=np.maximum(abs(lo),abs(hi)).max(axis=0);M=p+I(-e,e)
        u=M[0]+first*(M[0]-M[1]);v=M[-1]+last*(M[-1]-M[-2])
        self.M=I(np.concatenate([u.lo[None],M.lo,v.lo[None]]),np.concatenate([u.hi[None],M.hi,v.hi[None]]))
        self.error=float(e.max());self.n=n
        # Bound the rounded scipy PPoly against the unique exact interpolant:
        # convert descending powers of t-t_j to normalized x=(t-t_j)/h.
        gap=[0.,0.,0.]
        for j in range(n-1):
            H=h[j];exact=self.coeffs(j)
            diff=[exact[i]-I(approx.c[3-i,j])*power(H,i) for i in range(4)]
            for order in range(3):
                rad=I(0.)
                for i in range(order,4):
                    d=diff[i];fac=(1,i,i*(i-1))[order]
                    rad=rad+I(np.maximum(abs(d.lo),abs(d.hi)))*fac
                err=rad*power(H.inv(),order)
                gap[order]=max(gap[order],float(err.hi.max()))
        self.piece_error=gap
    @lru_cache(maxsize=1024)
    def coeffs(self,j):
        h=iv(self.edges[j+1]-self.edges[j]);f0=self.y[j];f1=self.y[j+1]
        m0=self.M[j]*h*h
        m1=self.M[j+1]*h*h
        c=(f0,f1-f0-(2*m0+m1)*iv(Q(1,6)),m0*I(.5),(m1-m0)*iv(Q(1,6)))
        return I(np.stack([h.lo for h in c]),np.stack([h.hi for h in c]))
    def get(self,a,b):
        j=min(self.n-2,bisect_right(self.edges,a)-1)
        if j<0 or b>self.edges[j+1]:raise ValueError('unpartitioned not-a-knot piece')
        return rjet(self.coeffs(j),self.edges[j],self.edges[j+1],a,b)

def gate(a,b,left,right):
    """Decreasing quintic gate with derivative, using monotonicity for values."""
    if b<=left:return I(1.),I(0.)
    if a>=right:return I(0.),I(0.)
    if not left<=a<=b<=right:raise ValueError('unpartitioned gate')
    l=(a-left)/(right-left);r=(b-left)/(right-left)
    f=lambda x:1-x**3*(10-15*x+6*x*x)
    d=lambda x:-30*x*x*(1-x)**2/(right-left)
    samples=[d(l),d(r)]
    if l<=Q(1,2)<=r:samples.append(d(Q(1,2)))
    return pair(f(r),f(l)),pair(min(samples),max(samples))

class Trigonometry:
    def __init__(self,N,maxk):
        mp.iv.dps=37;self.N=N
        cc=[];ss=[]
        for k in range(maxk+1):
            c=[];s=[]
            for j in range(N):
                x=mp.iv.pi*k*mp.iv.mpf([j,j+1])/(2*N)
                def enc(y):return (down(float(y.a)),up(float(y.b)))
                c.append(enc(mp.iv.cos(x)));s.append(enc(mp.iv.sin(x)))
            cc.append(c);ss.append(s)
        def box(y):
            z=np.array(y);return I(z[:,:,0],z[:,:,1])
        self.c,self.s=box(cc),box(ss)
    def eval(self,p,dp,k,odd):
        a=self.s if odd else self.c;v=self.c if odd else -self.s
        A=a[k];B=v[k]*I(k[:,None]);x=items(p,slice(None),None);dx=items(dp,slice(None),None)
        return (reduce_sum(x*A,0),reduce_sum(dx*A,0),reduce_sum(x*B,0))

def sumjets(A,B):
    return tuple(a+b for a,b in zip(A,B))

def prodjets(A,B):
    x,xt,xu=A;y,yt,yu=B
    return x*y,xt*y+x*yt,xu*y+x*yu
