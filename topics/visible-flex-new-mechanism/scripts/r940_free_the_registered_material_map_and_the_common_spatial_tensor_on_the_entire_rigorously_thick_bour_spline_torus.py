"""Evaluate a physical spline, its independent material diffeomorphism, and a complete common SPD field on the same closed torus."""
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
import atlas
import mass

NU,NV=8,10
NCTRL=NU*NV
NW,NR=3*NCTRL,2*NCTRL
NK=7
K=NW+NR
NTOTAL=NK*K+3*NCTRL
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def hats(t):
    x=np.clip(t*(NK-1),0.,NK-1.);i=min(int(x),NK-2)
    a=np.zeros(NK);a[i]=i+1-x;a[i+1]=x-i;return a

def knot_time(c,t):
    v=np.clip(64*t,0.,64.);i=min(int(v),63);return c[i]+(v-i)*(c[i+1]-c[i])

_b=BSpline.basis_element(np.arange(7.),extrapolate=False)
def axis(x,n,order):
    t=x*n;j=np.floor(t).astype(int)[:,None]+np.arange(-2,4)[None]
    return j%n,[_b(t[:,None]-j+3.,nu=k)*n**k for k in range(order+1)]

class Basis:
    def __init__(self,x,n,m,order=2):
        self.n=n;self.m=m;self.x=x
        iu,a=axis(x[:,0],n,order);iv,b=axis(x[:,1],m,order)
        idx=(iu[:,:,None]*m+iv[:,None,:]).reshape(-1);ptr=36*np.arange(len(x)+1)
        self.b=[csr_matrix(((a[i][:,:,None]*b[j][:,None,:]).reshape(-1),idx,ptr),shape=(len(x),n*m))
                for i,j in ORD if i+j<=order]
    def jets(self,c):
        return np.stack([b@c.reshape(self.n*self.m,-1) for b in self.b],axis=1)

class Grid:
    def __init__(self,n,m,o):
        self.shape=(n,m);self.y=mass.grid(n,m,o).reshape(-1,2)/(2*np.pi)
        self.small=Basis(self.y,NU,NV);self.b=self.small.b
@lru_cache(maxsize=15)
def grid(n,m,o):return Grid(n,m,o)

class World:
    def __init__(self,src):
        self.w=np.fromfile(src/'world-time-spline-sites.bin','<f8').reshape(65,81,73,3)
        self.u=np.fromfile(src/'registered-chart-spline-sites.bin','<f8').reshape(65,81,73,3)
        self.frames={};self.raw={};self.references={};self.target=1.
        g=grid(81,89,.17);w=self.at_grid(0.,g)
        self.target=np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1).mean()
    def controls(self,t):
        if t not in self.frames:self.frames[t]=(knot_time(self.w,t),knot_time(self.u,t)[...,:2])
        return self.frames[t]
    def at_grid(self,t,g):
        key=(t,id(g))
        if key not in self.raw:self.raw[key]=Basis(g.y,81,73).jets(self.controls(t)[0])
        return self.raw[key]
    def inverse(self,t,y):
        u=self.controls(t)[1];x=y.copy()
        for i in range(22):
            a=Basis(x,81,73,1).jets(u);f=x+a[:,0]-y
            err=np.max(abs(f),axis=1)
            if err.max()<5e-13:return x
            J=np.eye(2)+a[:,1:3].swapaxes(1,2)
            d=np.linalg.solve(J,f[...,None])[...,0];left=err>1e-13
            for h in (1.,.5,.25,.125,.0625,.03125):
                ids=np.flatnonzero(left)
                if not len(ids):break
                xx=x[ids]-h*d[ids];r=xx+Basis(xx,81,73,0).jets(u)[:,0]-y[ids]
                take=np.max(abs(r),axis=1)<err[ids];x[ids[take]]=xx[take];left[ids[take]]=False
            if left.any():raise ArithmeticError('fixed positive material map inverse failed')
        raise ArithmeticError('material inverse iteration')
    def reference(self,g):
        if id(g) not in self.references:
            v=[]
            for t in np.linspace(0,1,9):
                w,u=self.controls(t);x=self.inverse(t,g.y);b=Basis(x,81,73,1)
                A=b.jets(w)[:,1:3];J=np.eye(2)+b.jets(u)[:,1:3].swapaxes(1,2)
                T=np.linalg.inv(J).swapaxes(1,2)@A;v.append(T@T.swapaxes(1,2))
            self.references[id(g)]=np.linalg.cholesky(np.mean(v,axis=0))
        return self.references[id(g)]

class Raw(atlas.State):
    def __init__(self,w,t,c):self.family=w;self.t=t;self.c=c
    def jets(self,g):return self.family.at_grid(self.t,g)+g.small.jets(self.c.reshape(NCTRL,3))
    def load(self,g,ids,L,W):
        a=np.zeros((NCTRL,3))
        for k in range(6):
            if np.any(L[:,k]):a+=g.b[k][ids].T@L[:,k]
        return a.ravel()

def chart_bound(C):
    c=C[:,NW:].reshape(NK,NU,NV,2)
    a=NU*np.max(abs(np.roll(c,-1,axis=1)-c),axis=(1,2))
    b=NV*np.max(abs(np.roll(c,-1,axis=2)-c),axis=(1,2))
    return np.sqrt(np.sum(a*a+b*b,axis=1)).max()

class Registered:
    def __init__(self,w,t,c,g):
        self.t=t;self.g=g;fc=c[:NW].reshape(NCTRL,3);mc=c[NW:].reshape(NCTRL,2)
        m=g.small.jets(mc);self.K=np.eye(2)+m[:,1:3].swapaxes(1,2)
        x=w.inverse(t,g.y+m[:,0]);a=Basis(x,81,73);self.local=Basis(x,NU,NV)
        base,raw=w.controls(t);W=a.jets(base)+self.local.jets(fc);P=a.jets(raw)
        J=np.eye(2)+P[:,1:3].swapaxes(1,2);self.inv=np.linalg.inv(J);T=self.inv.swapaxes(1,2)@W[:,1:3]
        H=W[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pjd,pabj->pabd',T,P[:,[3,4,4,5]].reshape(-1,2,2,2))
        self.H=np.einsum('pai,pabd,pbj->pijd',self.inv,H,self.inv,optimize=True);self.T=T
        self.Y=W[:,0];self.Ty=self.K.swapaxes(1,2)@T;self.G=self.Ty@self.Ty.swapaxes(1,2)
    def metric_row(self,i,d):
        v=d@self.Ty[i];k=self.K[i]@d;h=self.inv[i]@k
        b=h[0]*self.local.b[1].getrow(i)+h[1]*self.local.b[2].getrow(i)
        physical=(2*b.toarray().ravel()[:,None]*v).ravel()
        a0=2*np.einsum('d,jkd,k->j',v,self.H[i],k);a1=2*self.T[i]@v
        val=self.g.b[0].getrow(i).toarray().ravel()
        grad=(d[0]*self.g.b[1].getrow(i)+d[1]*self.g.b[2].getrow(i)).toarray().ravel()
        return np.r_[physical,(val[:,None]*a0+grad[:,None]*a1).ravel()]
    def positions(self,ids,force):
        fc=self.local.b[0][ids].T@force
        rc=self.g.b[0][ids].T@np.einsum('pjd,pd->pj',self.T[ids],force)
        return np.r_[fc.ravel(),rc.ravel()]

class Common:
    def __init__(self,w,g,h):
        self.g=g;self.L=w.reference(g);p=g.b[0]@h.reshape(-1,3)
        A=np.eye(2)+p[:,[0,1,1,2]].reshape(-1,2,2);self.G=self.L@A@self.L.swapaxes(1,2)
        if np.linalg.eigvalsh(self.G)[:,0].min()<=0:raise ArithmeticError('common tensor lost positivity')
    def row(self,i,d):
        a=self.L[i].T@d;return (self.g.b[0].getrow(i).toarray().ravel()[:,None]*np.array([a[0]**2,2*a[0]*a[1],a[1]**2])).ravel()
def target_bound(h):
    a=h.reshape(-1,3);return float(np.linalg.eigvalsh(np.eye(2)+a[:,[0,1,1,2]].reshape(-1,2,2))[:,0].min())
