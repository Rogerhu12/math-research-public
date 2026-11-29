#!/usr/bin/env python3
"""Pointwise exact Gauss/inertia and spectral-radius control with independent periodic angular and signed radial fields."""
import numpy as np
from r846_two_compressing_caps_and_closed_waist import bind_reference
bind_reference()
from r813_signed_gauss_weingarten_transfer import exp
import r846_flat_plateau_and_true_material_sphere as material
import r813_signed_band_metric_and_material_frames as geo

def invclip(x):return np.arctanh(np.clip(x,-.999999,.999999))
def norm(x):return np.linalg.norm(x,axis=-1)

class Space:
    def __init__(self,t,f,n):
        self.f=f;self.n=n;self.t=t;A=2*np.pi*t.s[:,None]*np.arange(1,f+1)/t.P
        self.a=np.column_stack((np.ones(len(A)),np.cos(A),np.sin(A),
             *(np.exp(-((t.qx-z)/.17)**2)*np.sign(t.F[:,t.mid,0,2]) for z in (-1.14,-.575,.575,1.14))))*t.active[:,None]
        self.na=self.a.shape[1];self.width=self.na*(6+2*n)
        self.rad=np.polynomial.chebyshev.chebvander(np.clip(t.w/geo.R,-1,1),n-1)
        self.rad*=material.smooth((geo.R-abs(t.w))/.006)[:,None]
    def unpack(self,x):
        c=x.reshape(self.na,6+2*self.n);a=self.a@c[:,:6];y=(self.a@c[:,6:]).reshape(len(self.t.s),self.n,2)
        return a,np.einsum('snc,wn->swc',y,self.rad)
    def prolong(self,old,x):
        if old is None or x is None:return np.zeros(self.width)
        d=np.zeros((self.na,6+2*self.n));c=x.reshape(old.na,6+2*old.n)
        pairs=[(0,0),*[(i+1,i+1) for i in range(old.f)],*[(1+self.f+i,1+old.f+i) for i in range(old.f)],
            *[(self.na-4+i,old.na-4+i) for i in range(4)]]
        for a,b in pairs:d[a,:6+2*old.n]=c[b]
        return d.ravel()

class Shape:
    def __init__(self,t,G,H,M):
        self.t=t;self.M=M;self.H=H;self.keep=geo.ortho(np.einsum('...ij,...j->...i',G[...,3:,:],geo.frame(G)[3][...,2]),t.a,t.b,t.c)
        K=t.K;l,m,n=np.moveaxis(H,-1,0);c=(l+n)/2;d=np.hypot((l-n)/2,m)
        self.angle=.5*np.arctan2(m,(l-n)/2);self.pos=K>0;self.neg=K<0;self.flat=K==0
        if np.max(abs(K))>M*M:raise ValueError('true fixed Gauss curvature exceeds quadratic radius allowance')
        self.maxtr=(M+K/M)/2;self.maxdev=(M-K/M)/2
        self.sign=np.where(t.I[...,0]+t.I[...,2]>=0,1.,-1.)
        self.param=np.zeros_like(K);self.param[self.neg]=invclip(c[self.neg]/self.maxtr[self.neg])
        self.param[self.pos]=invclip(d[self.pos]/np.maximum(self.maxdev[self.pos],1e-15))
        self.param[self.flat]=invclip(2*c[self.flat]/M)
        self.angle[self.flat&(c<0)]+=np.pi/2
    def field(self,variables):
        t=self.t;K=t.K;q=np.tanh(self.param+variables[...,0]);theta=self.angle+variables[...,1]
        c=np.zeros_like(K);d=np.zeros_like(K);i=self.neg;c[i]=self.maxtr[i]*q[i];d[i]=np.sqrt(c[i]**2-K[i])
        i=self.pos;d[i]=self.maxdev[i]*q[i];c[i]=self.sign[i]*np.sqrt(K[i]+d[i]**2)
        i=self.flat;c[i]=q[i]*self.M/2;d[i]=c[i]
        co=d*np.cos(2*theta);si=d*np.sin(2*theta);I=np.stack((c+co,si,c-co),axis=-1)
        I[t.known]=self.keep[t.known]
        return I
