"""Certified polynomial operations for a selected material Ritz residual.

Centers are arbitrary frozen binary64 values. Error is a uniform absolute
radius over the normalized closed segment. No large matrices leave the runner.
"""
import math
import numpy as np
EPS=2.0**-44
TINY=1e-270
def upper(x):
    return np.nextafter(x,np.inf)
class Ball:
    def __init__(self,c,e=0.):
        self.c=[np.asarray(v,dtype=float) for v in c]
        self.e=upper(np.asarray(e,dtype=float)*(1+EPS)+TINY)
    def norm(self):
        return upper((sum(np.abs(v) for v in self.c)+self.e)*(1+EPS)+TINY)
    def pick(self,at):
        return Ball([v[at] for v in self.c],self.e[at] if np.ndim(self.e) else self.e)
def plain(v):
    return Ball([v])
def box(lo,hi):
    c=(lo+hi)/2.
    return Ball([c],upper(np.maximum(c-lo,hi-c)*(1+EPS)+TINY))
def plus(a,b,sign=1):
    n=max(len(a.c),len(b.c));c=[]
    for j in range(n):
        av=a.c[j] if j<len(a.c) else 0.;bv=b.c[j] if j<len(b.c) else 0.
        c.append(av+sign*bv)
    return Ball(c,a.e+b.e+EPS*(a.norm()+b.norm())+TINY)
def times(a,b):
    c=[0.]*(len(a.c)+len(b.c)-1)
    for k,v in enumerate(a.c):
        for j,w in enumerate(b.c):c[k+j]=c[k+j]+v*w
    an=a.norm();bn=b.norm()
    return Ball(c,a.e*bn+b.e*an+EPS*(an*bn+TINY)+TINY)
def scale(a,v):return times(a,plain(v))
def mm(a,b):
    def prod(x,y):return np.einsum('nij,njk->nik',x,y,optimize=False)
    c=[0.]*(len(a.c)+len(b.c)-1)
    for k,v in enumerate(a.c):
        for j,w in enumerate(b.c):c[k+j]=c[k+j]+prod(v,w)
    an=a.norm();bn=b.norm();ae=np.broadcast_to(a.e,an.shape);be=np.broadcast_to(b.e,bn.shape)
    return Ball(c,prod(ae,bn)+prod(an,be)+EPS*(prod(an,bn)+TINY)+TINY)
def inner(a,b):
    q=times(a,b)
    return Ball([v.sum(axis=1) for v in q.c],
                q.e.sum(axis=1)+EPS*q.norm().sum(axis=1)+TINY)
def compose(c,t,e=0.):
    z=c[-1]
    for k in range(len(c)-2,-1,-1):z=plus(times(z,t),c[k])
    return Ball(z.c,z.e+e+TINY)
def transpose(a):return Ball([v.transpose(0,2,1) for v in a.c],np.asarray(a.e).transpose(0,2,1))
def average(a):
    cc=sum(v/(k+1) for k,v in enumerate(a.c) if not k%2)
    er=a.e+EPS*a.norm()+TINY
    return cc,upper(er*(1+EPS)+TINY)
def primitive_from_left(f,h):
    # h is the exact half width, in a directed constant ball.
    p=times(f,h);q=[v/(j+1) for j,v in enumerate(p.c)]
    z=sum((1 if j%2==0 else -1)*v for j,v in enumerate(q))
    return Ball([z,*q],2*p.e+EPS*p.norm()+TINY)
def slopes(v,grid,anchor):
    # Select frozen values only. Validity comes from the subsequent interval
    # evaluation of the entire quintic, even if this stencil were inaccurate.
    field=np.reshape(v,(len(grid),-1));ne=len(grid)-1
    sl=np.empty((ne,2,field.shape[1]));ss=sl.copy()
    for l,r in [(0,anchor),(anchor,ne)]:
        for k in range(l,r+1):
            start=max(l,min(k-2,r-4));ix=np.arange(start,start+5)
            z=grid[ix]-grid[k];h=np.max(np.abs(z));A=np.vstack([(z/h)**i for i in range(5)])
            b=np.zeros(5);b[1]=1/h;d=np.linalg.solve(A,b)@field[ix]
            b[:]=0;b[2]=2/h**2;dd=np.linalg.solve(A,b)@field[ix]
            if k<r:sl[k,0]=d;ss[k,0]=dd
            if k>l:sl[k-1,1]=d;ss[k-1,1]=dd
    return sl.reshape((ne,2)+v.shape[1:]),ss.reshape((ne,2)+v.shape[1:])
def coordinates(L,R,l,r,unit):
    # Subtract nearby dyadics before adding; the outward width is small even
    # on the shortest measured metric clock pieces.
    down=lambda x:np.nextafter(x,-np.inf)
    u=lambda x:np.nextafter(x,np.inf)
    den=(down(r-l),u(r-l))
    def ratio(lo,hi):
        v=np.stack([lo/den[0],lo/den[1],hi/den[0],hi/den[1]])
        return (down(np.min(v,axis=0)),u(np.max(v,axis=0)))
    lo0,hi0=ratio(down(down(L-l)+down(R-r)),u(u(L-l)+u(R-r)))
    lo1,hi1=ratio(down(R-L),u(R-L))
    if unit:lo0,hi0=down((lo0+1)/2),u((hi0+1)/2);lo1,hi1=down(lo1/2),u(hi1/2)
    q0=box(lo0,hi0);q1=box(lo1,hi1)
    return Ball([q0.c[0],q1.c[0]],q0.e+q1.e+TINY)
def extend(a):
    return Ball([v[:,None,None] for v in a.c],np.broadcast_to(a.e,a.c[0].shape)[:,None,None])
def hfield(allv,sl,ss,grid,idx,t,second=False):
    h=grid[idx+1]-grid[idx]
    H=box(np.nextafter(h,-np.inf)[:,None,None],np.nextafter(h,np.inf)[:,None,None])
    inv=box(np.nextafter(1/np.nextafter(h,np.inf),-np.inf)[:,None,None],
            np.nextafter(1/np.nextafter(h,-np.inf),np.inf)[:,None,None])
    v0=plain(allv[idx]);v1=plain(allv[idx+1]);p0=times(H,plain(sl[idx,0]));p1=times(H,plain(sl[idx,1]))
    h2=times(H,H);q0=times(h2,plain(ss[idx,0]));q1=times(h2,plain(ss[idx,1]))
    d0=plus(plus(plus(v1,v0,-1),p0,-1),scale(q0,.5),-1);d1=plus(plus(p1,p0,-1),q0,-1);d2=plus(q1,q0,-1)
    c=[v0,p0,scale(q0,.5),plus(plus(scale(d0,10),scale(d1,-4)),scale(d2,.5)),
       plus(plus(scale(d0,-15),scale(d1,7)),d2,-1),plus(plus(scale(d0,6),scale(d1,-3)),scale(d2,.5))]
    t=extend(t)
    y=compose(c,t);yp=times(inv,compose([scale(row,j) for j,row in enumerate(c) if j],t))
    df=plus(v1,v0,-1);lin=plus(v0,times(df,t));lp=times(df,inv)
    if second:
        twice=[scale(row,j*(j-1)) for j,row in enumerate(c) if j>=2]
        return y,yp,times(times(inv,inv),compose(twice,t))
    return y,yp,lin,lp
