"""Arclength translation of the whole latitude using the actual phase's mean longitudinal speed."""
import argparse
from functools import lru_cache
import json
import importlib.util
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


T=load('3f95_strong_waist_reflected_trace_exterior')
A,I,R,S,W,C,Q=T.A,T.I,T.R,T.S,T.W,T.C,T.Q


def window(s,length,fraction):
    width=fraction*length
    a=np.clip(s/width,0,1)
    b=np.clip((length-s)/width,0,1)
    def step(x):return x**3*(10-15*x+6*x*x)
    def slope(x):return 30*x*x*(1-x)**2/width
    return step(a)*step(b),slope(a)*step(b)-step(a)*slope(b)


class Family:
    def __init__(self,signed,nrad=75,nang=193,horizontal=0.,clamp=.035):
        self.base=signed
        self.m,self.original,self.rb=signed.m,signed.original,signed.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.arc=W.Through(signed,0)
        self.length=2*(A.arclength(1.)-A.arclength(signed.cut))
        self.nrad,self.nang=nrad,nang
        self.horizontal,self.clamp=float(horizontal),float(clamp)
        if not (nrad>=8 and nang>=8 and 0<=self.horizontal<=1 and 0<self.clamp<.5):
            raise ValueError('invalid finite mean or endpoint clamp resolution')
        self.identity=dict(physical_parent=signed.physical,parent=signed.identity,
                           nrad=nrad,nang=nang,horizontal=self.horizontal.hex(),clamp=self.clamp.hex(),
                           g=self.original.metric_id,source=C.sha(__file__))
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=24)
    def curve(self,h):
        angles=2*np.pi*np.arange(self.nang)/self.nang
        v=np.linspace(self.base.cut,1,self.nrad+1)
        pieces=[]
        for j,x in ((2,v),(3,1-v[-2::-1])):
            s,sx,sxx=self.base.coord(j,x)
            s=s+self.length/2
            z=self.base.six(j,x,angles,h)
            vel=z[1]/sx[:,None,None]
            acc=(z[3]-sxx[:,None,None]*vel)/sx[:,None,None]**2
            m=vel.mean(axis=1);ms=acc.mean(axis=1)
            centered=vel-m[:,None,:]
            variance=np.mean(np.sum(centered**2,axis=-1),axis=1)
            var_s=2*np.mean(np.sum(centered*(acc-ms[:,None,:]),axis=-1),axis=1)
            xy=self.horizontal*m[:,:2]
            xy_s=self.horizontal*ms[:,:2]
            square=1-variance-np.sum(xy*xy,axis=1)
            if square.min()<=0 or np.min(abs(m[:,2]))<=1.e-9:
                raise ValueError(('mean speed or its axial direction is singular',float(h),j,square.min(),min(abs(m[:,2]))))
            axial=np.sign(m[:,2])*np.sqrt(square)
            axial_s=(-var_s-2*np.sum(xy*xy_s,axis=1))/(2*axial)
            target=np.column_stack((xy,axial))
            target_s=np.column_stack((xy_s,axial_s))
            w0,ws=window(s,self.length,self.clamp)
            raw=target-m
            w=w0[:,None]*raw
            w_s=w0[:,None]*(target_s-ms)+ws[:,None]*raw
            pieces.append((s,w,w_s,axial))
        s,w,w_s,axial=[np.concatenate(x) for x in zip(*pieces)]
        if np.min(axial)*np.max(axial)<=0:
            raise ValueError('inconsistent axial orientation across the return')
        s[0]=0.;s[-1]=self.length
        w[[0,-1]]=0.;w_s[[0,-1]]=0.
        velocity=CubicHermiteSpline(s,w,w_s)
        prim=velocity.antiderivative()
        total=prim(self.length)-prim(0.)
        return velocity,prim,total

    def six(self,j,x,u,h=0.):
        x,u,h=np.asarray(x),np.asarray(u),float(h)
        z=self.base.six(j,x,u,h).copy()
        velocity,prim,total=self.curve(h)
        if j not in (2,3):
            opening=R.opening_jet(self.base.base.base,self.arc,j,x)
            for i,k in ((0,0),(1,1),(3,2)):
                z[i]-=.5*opening[k,:,None,None]*total
            return z
        s,sx,sxx=self.base.coord(j,x)
        s=s+self.length/2
        t=np.clip(s,0,self.length)
        z[0]+=(prim(t)-prim(0.)-.5*total)[:,None,:]
        moving=(s>0)&(s<self.length)
        if np.any(moving):
            v=velocity(t[moving]);a=velocity(t[moving],1)
            z[1,moving]+=(sx[moving,None]*v)[:,None,:]
            z[3,moving]+=(sx[moving,None]**2*a+sxx[moving,None]*v)[:,None,:]
        return z


class Exterior(T.Family):
    def ring_displacement(self,h):
        return self.rings.curve(float(h))[2].copy()


def load_family(exterior,opening,donor,profile=1,outer=None,analytic=False,horizontal=0.):
    if analytic:
        analytic_module=load('3f95_strong_waist_analytic_cauchy_reference')
        signed=analytic_module.load_family(exterior,opening,donor,.82,True)
    else:
        signed=A.load_family(exterior,opening,donor,.82,True)
    rings=Family(signed,horizontal=float(horizontal))
    base=Exterior(rings,T.PROFILES[int(profile)])
    return base if outer is None else Q.Band(base,outer,'outer')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('exterior','opening','donor','out'):p.add_argument(s,type=Path)
    p.add_argument('--analytic',action='store_true')
    p.add_argument('--profile',type=int,default=1)
    p.add_argument('--steps',type=int,default=0)
    o=p.parse_args()
    fields=[]
    for lam in (0.,.5,1.):
        f=load_family(o.exterior,o.opening,o.donor,o.profile,None,o.analytic,lam)
        q=T.observe(f,(91,169),23,[2,3])
        print(json.dumps(dict(stage='continuous-phase-latitude-speed',physical=f.physical,horizontal=lam,
                              wing_return=q[:2],seams=C.H.H.checks(f))),flush=True)
        fields.append((q[1][0],lam,f))
    value,lam,f=min(fields,key=lambda a:a[0])
    C.complete(f,79,159,19)
    if o.steps:
        Q.solve(f,o.out,40,16,9,o.steps,'outer')
        f=Q.Band(f,o.out,'outer')
        C.complete(f,89,179,23)
    print(json.dumps(dict(stage='continuous-phase-latitude-terminal',physical=f.physical,
                        horizontal=lam,identity=f.identity,material=W.material(*W.witnesses(f)))),flush=True)
