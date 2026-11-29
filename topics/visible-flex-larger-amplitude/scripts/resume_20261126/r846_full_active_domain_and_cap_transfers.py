#!/usr/bin/env python3
"""True whole R846 interval/period grids, both cap six-jets, and 24 physical cap-side Cauchy transfers."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from r846_two_compressing_caps_and_closed_waist import bind_reference
bind_reference()
import r846_flat_plateau_and_true_material_sphere as material
from r742_tilted_disk_two_jets import J
from r838_whole_signed_radial_darboux import Grid as Radial,unique
from r838_actual_prebent_cap_cauchy_collars import cov,coefficients,prescribed
import r813_signed_band_metric_and_material_frames as geo

def curvature(s,o):
    (x,j),(z,k)=material.section(J(s,s=1.),o)
    return x.ss*j.v+z.ss*k.v
def labels(o,xs,offset):
    Q=material.quarter(o)
    def xval(s):
        (x,j),_=material.section(J(np.asarray(s)),o);return float(x.v+offset*j.v)
    return np.array([brentq(lambda u:xval(u)-x,lo,hi,xtol=2e-13) for x in xs for lo,hi in ((0,2*Q),(2*Q,4*Q))])

class Collar:
    def __init__(self,t,station,sg):
        self.o=t.o;self.station=station;self.sg=sg;self.s=station+np.linspace(-.009,.009,t.na)
        self.v=np.linspace(0,.08*material.E,t.nv+1);self.w=sg*(geo.R-self.v)
        self.i=np.array([np.argmin(abs(t.s-v)) for v in self.s]);self.j=np.array([np.argmin(abs(t.w-v)) for v in self.w])
        fine=np.linspace(0,.08*material.E,2*t.nv+1)
        A,U=np.meshgrid(self.s,sg*(geo.R-fine),indexing='ij')
        F=geo.full_jets(A,U,t.o,False);self.initial=cov(F)[...,0].transpose(1,0,2)
        self.C=coefficients(F).transpose(1,0,2,3)
    def solve(self,g,target):
        I=self.initial;mark=float(self.station);sg=self.sg
        if not g.phase:return I[::2].copy(),{'material_s':mark,'sign':sg,'true_initial_field':True,
            'requested_nodes':len(self.w),'completed_nodes':len(self.w),'requested_depth':float(self.v[-1]),
            'completed_depth':float(self.v[-1]),'min_abs_angular_form':0.,'failure':None}
        h0=cov(target[self.i,self.j[0]])[...,0]
        state=h0[:,:2]-I[0,:,:2];vals=[];low=np.inf;fail=None
        def form(k,x):
            nonlocal low
            ref=I[k];h=ref[:,:2]+x;L,M=h.T;L0,M0,N0=ref.T
            if not np.all(np.isfinite(h)) or np.min(abs(L))<1e-20:raise ArithmeticError('transverse cap chart reached zero angular form')
            low=min(low,float(np.min(abs(L))));N=N0+((M-M0)*(M+M0)-(L-L0)*N0)/L
            b=np.column_stack((L,M,N))
            if not np.all(np.isfinite(b)) or np.max(abs(b))>1e10:raise ArithmeticError('unresolved cap curvature through requested depth')
            return b
        def rhs(k,x):
            d=form(k,x)-I[k];ss,sw,ww=np.moveaxis(self.C[k],1,0);L,M,N=d.T
            rhs=np.stack((sw[:,0]*L+(sw[:,1]-ss[:,0])*M-ss[:,1]*N,ww[:,0]*L+(ww[:,1]-sw[:,0])*M-sw[:,1]*N),axis=-1)
            return CubicSpline(self.s,d[:,1:],axis=0)(self.s,1)+rhs
        for j,w in enumerate(self.w):
            try:
                vals.append(form(2*j,state))
                if j+1<len(self.w):
                    dw=self.w[j+1]-w;u=2*j;k1=rhs(u,state);k2=rhs(u+1,state+dw*k1/2)
                    k3=rhs(u+1,state+dw*k2/2);k4=rhs(u+2,state+dw*k3)
                    state=state+dw*(k1+2*k2+2*k3+k4)/6
            except ArithmeticError as exc:fail=str(exc);break
        return np.array(vals),{'material_s':mark,'sign':sg,'true_initial_field':False,'requested_nodes':len(self.w),
            'completed_nodes':len(vals),'requested_depth':float(self.v[-1]),'completed_depth':float(self.v[len(vals)-1]) if vals else 0.,
            'min_abs_angular_form':float(low) if np.isfinite(low) else None,'failure':fail}

class Grid:
    shoot=Radial.shoot
    def __init__(self,o,ns,nw,na,nv):
        self.o=o;self.P=4*material.quarter(o);self.na=na;self.nv=nv;dt=material.end(o)[1]
        self.stations=labels(o,[-1.14,-.8375,-.3125,.3125,.8375,1.14],dt)
        rim=np.r_[.02,.025,.05,.575,1.10,1.1008,1.1792,1.18,1.92]
        ang=[np.linspace(0,self.P,ns+1),labels(o,np.r_[-rim,rim],dt),labels(o,[-1.92,-.13,-.037,-.025,-.02,0,.02,.025,.037,.13,1.92],0.)]
        for a in self.stations:ang.append(a+np.linspace(-.009,.009,na))
        self.s=unique(np.concatenate(ang),1e-10)[:-1];self.ds=np.diff(np.r_[self.s,self.P])
        radial=np.r_[np.linspace(0,material.B,nw+1),material.B+np.linspace(0,material.L0,nw+1),
            geo.R+np.linspace(0,material.T-material.L0,5),abs(geo.radial_breaks()),geo.R-np.linspace(0,.08*material.E,nv+1)]
        self.w=unique(np.r_[-radial,radial],1e-13);self.mid=np.argmin(abs(self.w))
        self.S,self.W=np.meshgrid(self.s,self.w,indexing='ij');self.F=geo.full_jets(self.S,self.W,o,False)
        self.a,self.b,self.c,self.U=geo.frame(self.F);self.I=geo.second(self.F);self.initII=self.I
        self.cov0=cov(self.F)[...,0];self.Kjet=self.I[...,0]*self.I[...,2]-self.I[...,1]**2
        k=curvature(self.s,o);u=np.maximum(0,abs(self.w)-material.B);al,ak,_=material.alpha(u)
        di=material.mer(J(u),o)[1].v
        self.K=k[:,None]*(ak*np.cos(al))[None,:]/(1-k[:,None]*di)
        self.K[:,(abs(self.w)<=material.B)|(abs(self.w)>=geo.R)]=0.
        self.qx=self.F[:,self.mid,0,0];self.plat=abs(self.qx)<=.025+1e-12
        self.rigid=abs(self.F[...,0,0])>=1.92-2e-12;self.lips=abs(self.W)>=geo.R-2e-13
        self.known=self.plat[:,None]|self.rigid|self.lips
        self.active=material.smooth((abs(self.qx)-.025)/.07)*material.smooth((2.11-abs(self.qx))/.12)
        self.marked=np.array([np.argmin(abs(self.s-q)) for q in self.stations])
        self.collars=[Collar(self,s,sg) for s in self.stations for sg in (-1,1)]
    def prepare(self,g):
        if g.phase:G=geo.full_jets(self.S,self.W,self.o,False,g)
        else:G=self.F.copy()
        geom=cov(G)[...,0];H=geo.ortho(geom,self.a,self.b,self.c)
        R=geo.frame(G[:,self.mid])[3]@self.U[:,self.mid].swapaxes(-1,-2)
        if not g.phase:R=np.broadcast_to(np.eye(3),R.shape).copy()
        cc=[]
        for c in self.collars:
            h,rep=c.solve(g,G);cc.append((h,rep))
            n=len(h)
            if n:
                sl=(c.i[:,None],c.j[None,:n]);H[sl]=geo.ortho(h.transpose(1,0,2),self.a[sl],self.b[sl],self.c[sl])
        return G,H,G[:,self.mid,0].copy(),R,cc
