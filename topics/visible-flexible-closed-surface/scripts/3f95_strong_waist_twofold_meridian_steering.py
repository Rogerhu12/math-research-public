"""Endpoint steering of genuine R395 constant-angle meridians between two D2 shoulders.

The inequality derived here is necessary for an exact isometry whose second
fundamental form has both principal curvatures bounded by K. The directional
search and numerical arclength in this executable are physical observations.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad


spec=importlib.util.spec_from_file_location('free_bands',Path(__file__).with_name('3f95_strong_waist_twofold_free_equator.py'))
W=importlib.util.module_from_spec(spec);spec.loader.exec_module(W)
M=W.M


def directions(n):
    i=np.arange(n)
    z=(2*i+1)/n-1;az=np.pi*(3-np.sqrt(5))*i
    rc=np.sqrt(1-z*z)
    return np.vstack([np.column_stack([rc*np.cos(az),rc*np.sin(az),z]),np.eye(3),-np.eye(3)])


def loss(angle,length,K):
    end=np.maximum(angle-K*length,0)
    return (angle-end-np.sin(angle)+np.sin(end))/K


def ceiling(d0,d1,L,K):
    mid=np.clip((K*L+d0-d1)/(2*K),0,L)
    return L-loss(d0,mid,K)-loss(d1,L-mid,K)


def endpoints(p,outer,u,yaw):
    r=p.rf if outer else 1.;side=1 if outer else -1
    x=p.flat_jets(np.array([r]),u)[:,0]
    y=p.flat_jets(np.array([r]),u-yaw)[:,0]@W.rotate(yaw)
    x[0,:,2]+=p.h;y[0,:,2]+=p.h
    y[...,2]*=-1
    t0=side*x[1]/np.linalg.norm(x[1],axis=-1)[:,None]
    t1=-side*y[1]/np.linalg.norm(y[1],axis=-1)[:,None]
    return y[0]-x[0],t0,t1


def screen(p,outer,u,ws,yaw,L,K):
    chord,v,w=endpoints(p,outer,u,yaw)
    T0=np.arccos(np.clip(v@ws.T,-1,1));T1=np.arccos(np.clip(w@ws.T,-1,1))
    cap=ceiling(T0,T1,L,K)
    slack=cap-chord@ws.T
    # At half-height change H, Delta P changes by -2H e_z. Negative
    # directional heights give upper bounds on H; positive give lower bounds.
    z=ws[:,2];pos=z>1e-9;neg=z<-1e-9
    lower=-slack[:,pos]/(2*z[pos])
    upper=-slack[:,neg]/(2*z[neg])
    li,lj=np.unravel_index(np.argmax(lower),lower.shape)
    ui,uj=np.unravel_index(np.argmin(upper),upper.shape)
    mi,mj=np.unravel_index(np.argmin(slack),slack.shape)
    return dict(band='outer' if outer else 'inner',L=L,lower=float(lower[li,lj]),upper=float(upper[ui,uj]),
                lower_witness=[float(u[li]),ws[pos][lj].tolist()],
                upper_witness=[float(u[ui]),ws[neg][uj].tolist()],
                original_slack=float(slack[mi,mj]),original_witness=[float(u[mi]),ws[mj].tolist()],
                horizontal_slack=float(slack[:,abs(z)<1e-12].min()))


def minimum_K(p,outer,u,ws,yaw,L,height):
    chord,a,b=endpoints(p,outer,u,yaw);chord[:,2]-=2*height
    aa=np.arccos(np.clip(a@ws.T,-1,1));bb=np.arccos(np.clip(b@ws.T,-1,1))
    d=chord@ws.T;tangent=np.max(np.arccos(np.clip(np.sum(a*b,axis=1),-1,1)))/L
    def ok(k):return k>=tangent and np.min(ceiling(aa,bb,L,k)-d)>=0
    if not ok(1000):return None
    lo=0.;hi=1000.
    for _ in range(45):
        mid=(lo+hi)/2
        if ok(mid):hi=mid
        else:lo=mid
    return float(hi)


class HeightField(W.Field):
    def __init__(self,shoulder,old,yaw,height,quarter=None):
        pair=lambda d:[(d/f if (d/f).exists() else None) for f in ('outer.npz','inner.npz')]
        super().__init__(shoulder,*([None,None] if old is None else pair(old)),yaw=yaw,
                         overlays=[] if quarter is None else [pair(quarter)])
        self.pose_height=height
        self.descriptor=dict(parent=self.descriptor,parent_id=self.physical_id,
                         axial_half_separation_change=height,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.bind()

    def wall(self,outer,q,u):
        z=super().wall(outer,q,u)
        a=self.pose_height
        smooth=q**3*(10-15*q+6*q*q)
        z[0,...,2]+=a*(1-2*smooth[:,None])
        z[1,...,2]+=-60*a*(q*q*(1-q)**2)[:,None]
        z[3,...,2]+=-120*a*(q*(1-q)*(1-2*q))[:,None]
        return z

    def six(self,j,t,u,h=0.,mark=True):
        z=super().six(j,t,u,h,mark)
        if j in (1,4):z[0,...,2]+=self.pose_height*(1 if j==1 else -1)
        return z


def main():
    a=argparse.ArgumentParser();a.add_argument('shoulder',type=Path)
    a.add_argument('--old',type=Path);a.add_argument('--quarter',type=Path)
    a.add_argument('--u',type=int,default=96);a.add_argument('--sphere',type=int,default=720)
    a.add_argument('--K',type=float,default=2.67)
    a.add_argument('--yaw',type=float,nargs='+',default=[0.,np.pi/4,np.pi/2])
    a.add_argument('--height',type=float,nargs='+',default=[-.17,-.08,0.,.05])
    a.add_argument('--observe',action='store_true')
    o=a.parse_args();p=M.Outer(o.shoulder)
    u=2*np.pi*np.arange(o.u)/o.u;ws=directions(o.sphere)
    lengths=[]
    for j in (5,2):
        def integrand(v):return float(np.sqrt(p.m.target(j,np.array([v]))[0][0]))
        length,err=quad(integrand,0,1,points=[.045],epsabs=1e-12,epsrel=2e-12,limit=250)
        lengths.append(2*length)
        print(json.dumps(dict(stage='constant-angle-length',chart=j,length=2*length,quadrature_estimate=2*err)),flush=True)
    for yaw in o.yaw:
        bounds=[screen(p,side,u,ws,yaw,L,o.K) for side,L in zip((True,False),lengths)]
        print(json.dumps(dict(stage='actual-meridian-endpoint-steering',shoulder=p.shoulder_archive,observed=True,
              delta_yaw=yaw,K=o.K,two_bands=bounds,compatible_half_height_sample=[max(q['lower'] for q in bounds),min(q['upper'] for q in bounds)])),flush=True)
        for h in o.height:
            lower=[minimum_K(p,side,u,ws,yaw,L,h) for side,L in zip((True,False),lengths)]
            result=dict(stage='actual-D2-rim-pose',yaw=yaw,height=h,endpoint_K_floor=lower)
            if o.observe:
                if o.quarter and abs(yaw-np.pi/2)>1e-12:raise ValueError('quarter-turn controls require their true parent')
                f=HeightField(o.shoulder,o.old,yaw,h,o.quarter)
                result['seams']=W.B.seams(f)
                result.update(M.observe(f,22,59,3))
            print(json.dumps(result),flush=True)


if __name__=='__main__':main()
