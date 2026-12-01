"""Full new fixed-initial spacetime displacement on a literal unchanged-initial physical parent."""
from copy import copy
import hashlib,json
from importlib import import_module
import numpy as np
from numpy.polynomial.legendre import legvander
from scipy.interpolate import BSpline
B=import_module('3f95_root_complete_waist_positions')


class Basis:
    def __init__(self,parent,spans=96,modes=12,order=6):
        self.parent=parent;self.space=copy(parent.space)
        if min(spans,modes,order)<1:raise ValueError("invalid enriched dimension")
        self.spans,self.modes,self.order=spans,modes,order
        self.space.bs=BSpline(np.arange(-5,spans+6,dtype=float)/spans,np.eye(spans)[np.arange(spans+5)%spans],5,extrapolate='periodic')
        self.shape=(order,spans,2*modes+1,3)
        self.endpoint=float(self.space.time_endpoint)

    def factors(self,j,x,u,h):
        tau=float(h)/self.endpoint
        if not 0<=tau<=1:raise ValueError('time outside original material path')
        t=tau*legvander(2*tau-1,self.order-1).ravel()
        co,si=np.cos(h),np.sin(h)
        rotation=np.array(((co,-si,0.),(si,co,0.),(0.,0.,1.)))
        return t,self.space.factors(j,x),[B.angular(u-h,self.modes,k) for k in range(3)],rotation

    def jets(self,c,f,indices=B.JET):
        t,r,a,frame=f
        v=np.tensordot(t,c,axes=(0,0))
        return np.stack([np.einsum('xr,rkc,uk->xuc',r[i],v,a[k],optimize=True)@frame.T for i,k in indices])

    def pull(self,f,pv,pu):
        t,r,a,frame=f
        v=np.einsum('xr,xuc,uk->rkc',r[1],pv@frame,a[0],optimize=True)
        v+=np.einsum('xr,xuc,uk->rkc',r[0],pu@frame,a[1],optimize=True)
        return t[:,None,None,None]*v

    def smooth(self,gradient,radial,angular,time):
        d=4*self.spans**2*np.sin(np.pi*np.fft.rfftfreq(self.spans))**2
        a=np.r_[0,np.arange(1,self.modes+1),np.arange(1,self.modes+1)]**2
        l=np.arange(self.order)*(1+np.arange(self.order))
        m=1/(1+radial*d[None,:,None]+angular*a[None,None,:]+time*l[:,None,None])**2
        return np.fft.irfft(np.fft.rfft(gradient,axis=1)*m[...,None],n=self.spans,axis=1)

    def identity(self,c):
        rec=dict(parent=self.parent.physical,metric=self.parent.original.metric_id,shape=list(self.shape),
            basis='global periodic cardinal quintic; full Fourier cos/sin; tau*Legendre(2tau-1); world rotation by h',
            h_end=self.endpoint,control_sha=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest())
        return hashlib.sha256(json.dumps(rec,sort_keys=True,separators=(',',':')).encode()).hexdigest(),rec


def rows(ref,actual):
    def dot(a,b):return np.einsum('...c,...c->...',a,b)
    v0,u0=ref[1:3];v,u=actual[1:3]
    e0,f0,g0=dot(v0,v0),dot(v0,u0),dot(u0,u0)
    l=1/np.sqrt(e0);m=1/np.sqrt(g0-f0*f0/e0);n=-m*f0/e0
    vhat=l[...,None]*v;uhat=n[...,None]*v+m[...,None]*u
    left=dot(vhat,vhat)-1.;off=dot(vhat,uhat);right=dot(uhat,uhat)-1.
    center=(left+right)/2;gap=np.hypot((left-right)/2,off)
    sign=np.where(center>=0,1.,-1.)
    angle=np.arctan2(2*off,left-right)/2+np.where(sign>0,0.,np.pi/2)
    pu=m*np.sin(angle);pv=l*np.cos(angle)+n*np.sin(angle)
    w=2*sign[...,None]*(v*pv[...,None]+u*pu[...,None])
    return np.abs(center)+gap,pv[...,None]*w,pu[...,None]*w


class Family:
    def __init__(self,parent,archive,alpha):
        self.parent=parent;self.original=parent.original;self.m=parent.m;self.space=parent.space
        self.alpha=alpha
        with np.load(archive,allow_pickle=False) as z:
            self.control=z['control']
            t,n,k,d=self.control.shape
            self.basis=Basis(parent,n,(k-1)//2,t)
            word,record=self.basis.identity(self.control)
            if word!=str(z['field']) or json.loads(str(z['identity']))!=record:
                raise ValueError('incorrect literal enriched direction or physical parent')
        self.identity=dict(direction=word,initial_metric=self.original.metric_id,parent=parent.physical,
                         exact_scale=[alpha.numerator,alpha.denominator])
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        for key in ('material_radial_nodes','material_angular_nodes','rf','flat','mark','manifest','collar'):
            if hasattr(parent,key):setattr(self,key,getattr(parent,key))

    def delta(self,j,x,u,h):
        return self.basis.jets(self.control,self.basis.factors(j,np.asarray(x),np.asarray(u),h))

    def six(self,j,x,u,h):
        old=self.parent.six(j,x,u,h)
        if h==0:return old
        return old+float(self.alpha)*self.delta(j,x,u,h)
