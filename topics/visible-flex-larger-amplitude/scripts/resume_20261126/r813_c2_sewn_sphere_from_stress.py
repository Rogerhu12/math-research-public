#!/usr/bin/env python3
"""Spatial C2 sewing of the full Gauss--Weingarten field and all real endpoint jet discrepancies."""
import numpy as np
from scipy.interpolate import CubicSpline
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import native
import r813_signed_band_metric_and_material_frames as geo

POLY=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
               [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]).T
DER=[np.polynomial.polynomial.polyder(POLY,m=i,axis=0) for i in (0,1,2)]
POWER=np.array([0,1,2,0,1,2])

def weights(t,length,derivative):
    length=np.broadcast_to(length,np.shape(t))
    return np.polynomial.polynomial.polyval(t,DER[derivative]).T*length[...,None]**(POWER-derivative)

def values(c,x,derivative):
    h=x[...,None,None]
    if not derivative:return ((c[0]*h+c[1])*h+c[2])*h+c[3]
    if derivative==1:return (3*c[0]*h+2*c[1])*h+c[2]
    return 6*c[0]*h+2*c[1]

class Surface:
    def __init__(self,g,t,z,guidefield):
        self.g=g;self.t=t;D=(z['jet']-guidefield)[...,[0,2,5],:]
        boundary=np.concatenate((D[:,0],D[:,-1]),axis=1)
        # Subtract only the extension of the actual difference in the two terminal spatial 2-jets.
        # For a compatible transfer that correction is zero throughout the meridian.
        u=(t.w+geo.R)/(2*geo.R);adjust=np.stack([np.einsum('wf,sfk->swk',weights(u,2*geo.R,i),boundary) for i in (0,1,2)],axis=2)
        self.closing_adjustment=float(np.max(np.linalg.norm(adjust[:,:,0],axis=-1)))
        d=D-adjust;d[:,[0,-1]]=0.
        self.c=CubicSpline(np.r_[t.s,t.P],np.concatenate((d,d[:1]),axis=0),bc_type='periodic',axis=0).c
    def delta(self,s,w):
        s=np.mod(s,self.t.P);w=np.asarray(w,float);a=np.searchsorted(self.t.s,s,side='right')-1
        j=np.clip(np.searchsorted(self.t.w,w,side='right')-1,0,len(self.t.w)-2)
        h=self.t.w[j+1]-self.t.w[j];u=(w-self.t.w[j])/h;dx=s-self.t.s[a]
        c0=self.c[:,a,j];c1=self.c[:,a,j+1]
        nodal=[np.concatenate((values(c0,dx,d),values(c1,dx,d)),axis=1) for d in (0,1,2)]
        b=[weights(u,h,d) for d in (0,1,2)]
        f=np.stack([np.einsum('nf,nfk->nk',b[k],nodal[i]) for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
        return f
    def field(self,ch,s,u):
        f=self.g.field(native(ch),s,u)
        if ch.startswith(('disk','normal')):return f
        sign=1 if ch.endswith('+') else -1
        w=u if ch=='center' else sign*(material.B+u)
        use=np.flatnonzero(abs(w)<geo.R);out=f.copy()
        for k in range(0,len(use),512):
            ix=use[k:k+512];z=self.delta(s[ix],w[ix])
            if sign<0 and ch!='center':z=z*np.array([1,1,-1,1,-1,1])[None,:,None]
            out[ix]+=z
        return out
    def subsample(self,guidefield,ind):
        s=self.t.S[ind].ravel();w=self.t.W[ind].ravel()
        return guidefield[ind].reshape(-1,6,3)+self.delta(s,w)
