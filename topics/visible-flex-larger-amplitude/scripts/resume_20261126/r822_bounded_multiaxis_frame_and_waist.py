#!/usr/bin/env python3
"""R822 true waist placement and globally width/curvature-bounded independent ruling and bending controls."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline,BPoly,PchipInterpolator
from scipy.spatial.transform import Rotation
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r810_preloaded_central_and_full_sewing import reference,profile_jets
from r825_true_four_shoulder_waist_and_spatial_two_jets import orbit
from r815_full_phase_finite_axis_and_density_center import mat_arc,clock,A,EY

M=1/.1971
WIDTH=.241
SOFT=.002
M0=M*(1-WIDTH*SOFT)

def length(x):return np.linalg.norm(x,axis=-1)
def normalized(x):return x/np.maximum(length(x),1e-15)[...,None]

@lru_cache(maxsize=192)
def waist(g,pre):
    z=orbit(g,pre);x0=np.array([0.]);_,h=profile_jets(J(x0,s=1.),g.order,pre)
    p=z.mean-float(h.v[0])*z.n;p[2]=z.zc
    return p,z.u,z.n

class Grid:
    def __init__(self,o,cells,n,pre):
        self.o=o;self.n=n;self.cells=cells;self.pre=pre
        self.Q,self.sb,self.S,self.mapq,self.inv=mat_arc(o,cells,pre)
        pp=3*np.sqrt((27-np.sqrt(369))/36);ri=material.arc(np.arccos(-pp/3),o)
        self.ri=float(self.mapq(ri));S=self.S
        # All imported pre-bend clock knots are in the material inverse spline.
        extra=self.inv.x
        self.r=np.unique(np.r_[np.linspace(0.,S,cells+1),extra,self.ri]);self.r=self.r[np.r_[True,np.diff(self.r)>2e-10]]
        self.r[-1]=S;self.h=np.diff(self.r);self.mid=(self.r[:-1]+self.r[1:])/2
        F=reference(self.inv(self.r),o,pre);f=reference(self.inv(self.mid),o,pre)
        self.pos=F[:,0];self.T=normalized(F[:,1]);self.tm=normalized(f[:,1])
        self.dep=np.diff(self.pos,axis=0)
        nn=np.cross(EY,self.T);k=np.sum(nn*F[:,2],axis=1)/length(F[:,1])**2;k[np.argmin(abs(self.r-self.ri))]=0.
        self.kr=PchipInterpolator(self.r,k)
        full=n+8;inner=np.linspace(0.,S,full-2);self.knots=np.r_[[0.]*3,inner,[S]*3]
        self.basis=BSpline(self.knots,np.eye(full)[:,4:-4],3)
        self.km=self.kr(self.mid)
    def shape(self,word):
        n=self.n;v=np.r_[np.zeros(4),word[n:],np.zeros(4)];raw=BSpline(self.knots,v,3);d=raw.derivative().c
        scale=(1+np.sum((d/3.85)**8)+np.sum((v/1.25)**8))**.125
        ev=BSpline(self.knots,v/scale,3);sup=(np.sum((v/scale)**8))**.125
        sign_shift=WIDTH*sup
        def eta(r):return tuple(ev(r,k) for k in (0,1,2))
        def kappa(r):
            q=clock(r/.8)[0]*clock((self.S-r)/.8)[0];ref=self.kr(r+sign_shift*q)
            e,de,_=eta(r);limit=M*(1-WIDTH*np.hypot(de,SOFT))/(1+e**2)
            a=self.basis(r)@word[:n];branch=1-clock((r-(self.ri-sign_shift-.25))/.25)[0]
            # All outer elliptic-lobe labels keep the original sign. Inner waist coefficients
            # may change sign and generate genuinely different spatial ruling axes.
            u=np.arctanh(np.clip(ref/M0,-.9999,.9999))
            return limit*np.tanh(u*np.exp(2.8*np.tanh(a/2.8))+branch*a)
        return eta,kappa,float(np.max(abs(d))/scale),float(sup),float(sign_shift)

class Half:
    def __init__(self,g,grid,word):
        self.S=grid.S;self.Q=grid.Q;self.sb=grid.sb;self.mapq=grid.mapq
        self.grid=grid;self.d=g.d;start,self.u,B=waist(g,grid.pre)
        self.plane=np.eye(3)-2*np.outer(self.u,self.u);self.eta,kap,derbound,sup,shift=grid.shape(word)
        e=self.eta(grid.mid)[0];k=kap(grid.mid);v=((k-grid.km)[:,None]*EY+(k*e)[:,None]*grid.tm)*grid.h[:,None]
        inc=Rotation.from_rotvec(v).as_matrix();half=Rotation.from_rotvec(v/2).as_matrix()
        R=np.empty((len(grid.r),3,3));R[0]=np.column_stack((self.u,B,[0.,0.,1.]))
        pos=np.empty_like(grid.pos);pos[0]=start
        for i in range(len(v)):
            pos[i+1]=pos[i]+(R[i]@half[i])@grid.dep[i];R[i+1]=R[i]@inc[i]
        T=np.einsum('nij,nj->ni',R,grid.T);b=R@EY;N=np.cross(b,T);K=kap(grid.r)
        ee,ep,epp=self.eta(grid.r);D=b+ee[:,None]*T
        self.gamma=BPoly.from_derivatives(grid.r,list(zip(pos,T,K[:,None]*N)))
        self.ruler=BPoly.from_derivatives(grid.r,list(zip(D,ep[:,None]*T,epp[:,None]*T+(ep*K)[:,None]*N)))
        self.endpos=pos[-1]-grid.pos[-1];self.endrot=R[-1]-np.eye(3);self.corr=R[-1].T;self.trans=grid.pos[-1]-self.corr@pos[-1]
        self.stats={'ruling_derivative_bound':derbound,'ruling_absolute_bound':sup,'no_regression_bound':1-WIDTH*derbound,
            'continuum_principal_bound':M,'protected_inflection_shift':shift,'position_error':float(length(self.endpos)),
            'rotation_error':float(np.linalg.norm(self.endrot)),'waist_position':start,
            'sampled_axis_range':float(np.max(ee)-np.min(ee)),'sampled_peak_principal_from_controls':float(np.max(abs(K)*(1+ee**2)/(1-WIDTH*abs(ep))))}
