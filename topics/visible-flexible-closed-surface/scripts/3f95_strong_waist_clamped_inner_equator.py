"""Fit the actual remaining inner equator between the two retained reflected Cauchy wings."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator


def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m


M=load('3f95_strong_waist_continuous_phase_mean_velocity')
Q,A,R,C,S,W=M.Q,M.A,M.R,M.C,M.S,M.W
T=M.T


class Arc:
    def __init__(self,f,t):
        self.f=f
        self.t=t
        self.cut=.82
        self.Lcut=A.arclength(self.cut)
        self.Leq=A.arclength(1.)
        self.length=2*(self.Leq-self.Lcut)
        v=np.linspace(self.cut,1,2049)
        self.inverse=PchipInterpolator([A.arclength(float(z))-self.Lcut for z in v],v)
        sample=self.baseline(np.array([self.length/2]),np.arange(31)*2*np.pi/31,0.)
        _,V,U,_,_,D=sample
        n=np.cross(V,U)
        n/=np.linalg.norm(n,axis=-1)[...,None]
        normal_circle=np.sum(n*D,axis=-1)/np.sum(U*U,axis=-1)
        if np.min(abs(normal_circle))<.02 or normal_circle.min()*normal_circle.max()<=0:
            raise ArithmeticError('the equator does not determine a common signed branch')
        self.sign=float(np.sign(normal_circle[0,0]))
    def radius_parameter(self,s):
        return self.inverse(np.clip(np.minimum(s,self.length-s),0,self.length/2))
    def fv(self,s):return np.array([A.D.metric(v)[0] for v in self.radius_parameter(s)])
    def Kg(self,s):return np.array([A.D.metric(v)[4] for v in self.radius_parameter(s)])
    def orientation(self,s):return np.full_like(s,self.sign)
    def baseline(self,s,u,t=None):
        s=np.asarray(s)
        h=(self.t if t is None else t)*np.pi/3
        result=np.empty((6,len(s),len(u),3))
        vv=self.radius_parameter(s)
        for j,mask in ((2,s<=self.length/2),(3,s>self.length/2)):
            if not np.any(mask):continue
            x=vv[mask] if j==2 else 1-vv[mask]
            z=self.f.six(j,x,u,h)
            g,ga,_=self.f.original.geometry(j,x,np.array([.217]))
            e=g[:,0,0,0]
            result[:,mask]=S.apply_radial(z,1/np.sqrt(e),-ga[:,0,0,0]/e)
        return result


def solve(parent,out,ns,modes,phases,steps):
    # Reuse the actual three-grid contact and fourth-grid observer for a new
    # meridian interval.  The transient original-format file is never exposed as
    # an all-inner-wall field.  Its complete shape package is bound below.
    tmp=out.with_name(out.stem+'-proposals.npz')
    saved=Q.InnerArc
    try:
        Q.InnerArc=Arc
        Q.solve(parent,tmp,ns,modes,phases,steps,'inner')
    finally:
        Q.InnerArc=saved
    with np.load(tmp,allow_pickle=False) as z:
        if str(z['parent'])!=parent.physical or str(z['source'])!=C.sha(Q.__file__):
            raise ValueError('central physical solver parent/producer mismatch')
        np.savez_compressed(out,c=z['c'],spans=ns,modes=modes,parent=parent.physical,
                            g=parent.original.metric_id,producer=C.sha(Q.__file__),
                            interval=C.sha(__file__),cut=.82,kind='inner-equator-only')
    tmp.unlink()


class Family:
    def __init__(self,parent,path):
        self.base=parent
        self.original,self.m,self.rb=parent.original,parent.m,parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if (str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id
                    or str(z['producer'])!=C.sha(Q.__file__) or str(z['interval'])!=C.sha(__file__)
                    or str(z['kind'])!='inner-equator-only' or float(z['cut'])!=.82):
                raise ValueError('field has different physical clamping interval or source')
            self.co=z['c'];self.ns=int(z['spans']);self.modes=int(z['modes'])
        self.arc=Arc(parent,0.)
        self.spl=W.bspline(self.arc.length,self.ns)
        ts=np.linspace(0,np.pi/3,len(self.co))
        self.time=CubicSpline(ts,np.stack([R.Family.change(self,c,h) for c,h in zip(self.co,ts)]))
        self.identity=dict(parent=parent.identity,physical_parent=parent.physical,archive=C.sha(path),
                           g=self.original.metric_id,source=C.sha(__file__),rule='cubic in corotating coefficients')
        self.physical=S.identity(self.identity)
    def six(self,j,x,u,h=0.):
        x,u,h=np.asarray(x),np.asarray(u),float(h)
        z=self.base.six(j,x,u,h).copy()
        if j not in (2,3):return z
        v=x if j==2 else 1-x
        live=v>.82
        if not np.any(live):return z
        s0=np.array([A.arclength(float(a))-self.arc.Lcut for a in v[live]])
        s=np.clip(s0 if j==2 else self.arc.length-s0,0,self.arc.length)
        g,ga,_=self.original.geometry(j,x[live],np.array([.214]))
        sx=np.sqrt(g[:,0,0,0]);sxx=sx*ga[:,0,0,0]
        c=R.Family.change(self,self.time(h),-h).reshape(self.ns-1,2*self.modes+1,3)
        fv=W.fvectors(u,self.modes)
        d=np.stack([np.einsum('ri,iuc->ruc',self.spl(s,i),np.einsum('uk,ikc->iuc',fv[k],c))
                    for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        z[:,live]+=S.apply_radial(d,sx,sxx)
        return z


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for w in ('exterior','opening','donor','out'):
        p.add_argument(w,type=Path)
    p.add_argument('--analytic',action='store_true')
    p.add_argument('--horizontal',type=float,default=0.)
    p.add_argument('--profile',type=int,default=1)
    p.add_argument('--spans',type=int,default=20)
    p.add_argument('--modes',type=int,default=8)
    p.add_argument('--phases',type=int,default=9)
    p.add_argument('--steps',type=int,default=5)
    a=p.parse_args()
    parent=M.load_family(a.exterior,a.opening,a.donor,a.profile,None,a.analytic,a.horizontal)
    solve(parent,a.out,a.spans,a.modes,a.phases,a.steps)
    child=Family(parent,a.out)
    print(json.dumps(dict(stage='true-inner-equator-refinement',parent=parent.physical,physical=child.physical,
                        archive=C.sha(a.out),groups=T.observe(child,(99,181),23,[2,3]),
                        seams=C.H.H.checks(child))),flush=True)
    C.complete(child,81,159,19)
