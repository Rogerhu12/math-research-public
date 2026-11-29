#!/usr/bin/env python3
"""Independent through-shoulder Euclidean frame transports anchored on the actual R815 middle/caps."""
import numpy as np
from scipy.interpolate import CubicSpline
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import native
import r813_signed_band_metric_and_material_frames as geo
from r813_signed_gauss_weingarten_transfer import Transfer,linear_table
from r813_c2_sewn_sphere_from_stress import Surface,weights

class SideTransfer(Transfer):
    def __init__(self,b,ns,nw):
        self.band=b;self.o=b.o;self.pre=b.pre
        sn,wn,_=geo.axes(self.o,ns,nw);sn=np.sort(np.r_[sn,geo.cap_clock_rays(self.o,self.pre)]);sn=sn[np.r_[True,np.diff(sn)>2e-9]]
        self.s=sn[:-1];self.P=sn[-1];wa=np.unique(np.r_[wn,geo.radial_breaks()]);self.w=wa[b.sign*wa>=material.B-2e-13]
        self.S,self.W=np.meshgrid(self.s,self.w,indexing='ij');self.ds=np.diff(sn);self.dw=np.diff(self.w)
        self.F=geo.full_jets(self.S,self.W,self.o,self.pre);self.a,self.b,self.c,self.U=geo.frame(self.F)
        self.initII=geo.second(self.F);self.K=self.initII[...,0]*self.initII[...,2]-self.initII[...,1]**2
        self.si=linear_table(self.s,b.x,True,self.P);self.wi=linear_table(self.w,b.y)
    def prepare(self,ob):return ob.signed(self.S,self.W)

class SideSurface(Surface):
    def __init__(self,t,z,F):
        self.t=t;D=(z['jet']-F)[...,[0,2,5],:];boundary=np.concatenate((D[:,0],D[:,-1]),axis=1)
        length=t.w[-1]-t.w[0];u=(t.w-t.w[0])/length
        adjust=np.stack([np.einsum('wf,sfk->swk',weights(u,length,k),boundary) for k in (0,1,2)],axis=2)
        self.closing_adjustment=float(np.max(np.linalg.norm(adjust[:,:,0],axis=-1)));d=D-adjust;d[:,[0,-1]]=0.
        self.c=CubicSpline(np.r_[t.s,t.P],np.concatenate((d,d[:1]),axis=0),bc_type='periodic',axis=0).c

class Entire:
    def __init__(self,ob,shoulders):
        self.ob=ob;self.shoulders=shoulders
    def field(self,ch,s,u):
        base=self.ob.field(ch,s,u)
        if not ch.startswith('roll'):return base
        sign=1 if ch.endswith('+') else -1
        ix=np.flatnonzero((u>0)&(u<material.L0));sf=self.shoulders[1 if sign>0 else 0]
        for k in range(0,len(ix),512):
            v=ix[k:k+512];w=sign*(material.B+u[v]);z=sf.delta(s[v],w)
            base[v]+=z*np.array([1,1,sign,1,sign,1])[None,:,None]
        return base

def side_moments(t,II):
    a,b,c=t.a,t.b,t.c;l,m,n=np.moveaxis(II,-1,0);mix=(b*c*(l-n)+(c*c-b*b)*m)/np.hypot(b,c)
    out=[];weights0=(np.ones_like(t.w),geo.weights(t.w)[1 if t.band.sign<0 else 3][0])
    for lo,hi in t.band.edges:
        i=np.argmin(abs(t.s-lo));j=np.argmin(abs(t.s-hi))
        out.extend(np.trapezoid((mix[j]-mix[i])*w,t.w) for w in weights0)
    return np.asarray(out)

def physical_report(t,z):
    e=z['cap_gap'];r=np.linalg.norm(z['period_rotation'],axis=(-1,-2));d=np.linalg.norm(z['period_translation'],axis=-1)
    out={'max_absolute_gauss':float(np.max(abs(z['gauss']))),'period_rotation':float(np.max(r)),'period_translation':float(np.max(d)),
        'angular_position':float(np.max(np.linalg.norm(z['angular_position'],axis=-1))),
        'angular_frame':float(np.max(np.linalg.norm(z['angular_frame'],axis=(-1,-2)))),
        'true_positive_gauss_sites':int(np.sum(t.K>0)),'true_negative_gauss_sites':int(np.sum(t.K<0))}
    names=('cap','center') if t.band.sign<0 else ('center','cap')
    for i,p in enumerate(names):
        out[p+'_position']=float(np.max(np.linalg.norm(e[:,i,0],axis=-1)))
        out[p+'_frame']=float(np.max(np.linalg.norm(e[:,i,1:3],axis=-1)))
        out[p+'_second_jet']=float(np.max(np.linalg.norm(e[:,i,3:],axis=-1)))
        out[p+'_transverse_second']=float(np.max(np.linalg.norm(e[:,i,5],axis=-1)))
    return out,np.column_stack((t.w,r,d))
