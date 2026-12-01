"""Fit the two intervening physical flanks while keeping both R433 and the moving collar fixed."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


B=load('3f95_strong_waist_two_compatible_annuli')
Y=load('3f95_strong_waist_joint_time_return')
H,K,Q,W,C,R,S=Y.H,Y.K,Y.Q,Y.W,Y.C,Y.R,Y.S
D=Y.D


class Arc:
    def __init__(self,parent,t,upper):
        self.full=W.Through(parent,t).half
        self.length=float(self.full.outer_s(.56))
        self.junction=self.full.mid
        self.fv=self.full.fv;self.Kg=self.full.Kg
        self.upper=upper;self.t=t
    def orientation(self,s):return (1 if self.upper else -1)*self.full.orientation(s)
    def baseline(self,s,u):
        z=self.full.eval_s(s,u,self.upper,self.t)
        return z if self.upper else z*W.O.reflect


class Geometry(Y.Geometry):
    def __init__(self,parent,side,ns,m,nt,times,sets):
        self.parent=parent;self.kind=side;self.ns=ns;self.modes=m;self.nt=nt
        self.axes=Y.Axes(ns,m);self.shape=(nt,(ns-1)*(2*m+1),3)
        self.N=int(np.prod(self.shape));self.blocks=[]
        for t in times:
            arc=Arc(parent,float(t),side=='upper');h=float(t)*np.pi/3
            grids=[]
            for nr,nu,a,b in sets:
                s=np.unique(np.r_[0.,arc.junction,arc.length,(np.arange(nr)+a)*arc.length/nr])
                u=2*np.pi*(np.arange(nu)+b)/nu
                grids.append((s,u,Q.Grid(arc,s,u,ns,m)))
            self.blocks.append((h,arc,Y.tbasis(nt,h),grids))


class Family:
    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            self.ns=int(z['spans']);self.modes=int(z['modes']);self.co=z['c']
            if str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id or str(z['source'])!=C.sha(__file__):
                raise ValueError('wrong clamped-flank parent, metric or solver')
        self.axes=Y.Axes(self.ns,self.modes);self.arc=Arc(parent,0.,True)
        self.rad=W.bspline(self.arc.length,self.ns)
        self.identity=dict(parent=parent.identity,physical_parent=parent.physical,
            archive=C.sha(path),source=C.sha(__file__),normal=C.sha(H.__file__),coupled_actuator=C.sha(Y.__file__),
            g=self.original.metric_id,rule='two independent C2 clamped bands from shoulder edge to v=.56')
        self.physical=S.identity(self.identity)
    @lru_cache(maxsize=64)
    def at(self,side,h):
        return self.axes.change(np.einsum('t,tic->ic',Y.tbasis(self.co.shape[1],h),self.co[side]),-h)
    def six(self,j,x,u,h=0.):
        x,u=np.asarray(x),np.asarray(u);z=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return z
        s,live=self.arc.full.scalar(j,x)
        live=live&(s<self.arc.length)
        if not np.any(live):return z
        side=int(j>=3);s=s[live]
        c=self.at(side,float(h)).reshape(self.ns-1,2*self.modes+1,3)
        ang=W.fvectors(u,self.modes)
        delta=np.stack([np.einsum('ri,iuc->ruc',self.rad(s,d),np.einsum('uk,ikc->iuc',ang[k],c))
                        for d,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        g,ga,_=self.original.geometry(j,x[live],np.array([.381]))
        sx=(-1 if side==0 else 1)*np.sqrt(g[:,0,0,0])
        z[:,live]+=S.apply_radial(delta,sx,sx*ga[:,0,0,0])
        return z


def solve(parent,side,ns,m,nt,steps,regularizer):
    times=np.unique(np.r_[np.linspace(0,1,nt+1),(.39+np.arange(nt-1))/(nt-1)])
    train=Geometry(parent,side,ns,m,nt,times,[(29,41,.19,.26)])
    test=Geometry(parent,side,ns,m,nt,np.linspace(0,1,nt+4),[(36,47,.62,.84)])
    c=np.zeros(train.shape)
    current=np.maximum(train.score(c),test.score(c))
    ceilings=np.maximum(current[1:]+2e-6,[2.703,1e-7])
    D.report('two-fixed-annulus-flank-start',side=side,current=current.tolist(),shape=train.shape,
             start=parent.physical,g=parent.original.metric_id)
    for it in range(steps):
        raw,pre=Y.direct(train,c,current[0],regularizer,150,it==0)
        rays,_=Y.contact_directions(train,c,raw,pre,current,*ceilings,np.inf)
        best=None
        for name,d in rays:
            for alpha in (1.,.5,.22,.07,.021,.006,.0015):
                q=c+alpha*d
                score=np.maximum(train.score(q),test.score(q))
                if score[0]>=current[0]*(1-1e-7) or np.any(score[1:]>ceilings):continue
                if best is None or score[0]<best[0][0]:best=(score,q,name,alpha)
        if best is None:break
        current,c,name,alpha=best
        D.report('two-fixed-annulus-flank-accepted',side=side,step=it+1,alpha=alpha,direction=name,fit=current.tolist())
    return c


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','front','out'):p.add_argument(k,type=Path)
    p.add_argument('--spans',type=int,default=10);p.add_argument('--modes',type=int,default=4)
    p.add_argument('--time-controls',type=int,default=4);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--phase',type=float,default=0.);p.add_argument('--width',type=float,default=.12)
    o=p.parse_args();parent=B.Family(R.Parent(o.exterior),o.front,0.,o.width,o.phase,0.)
    c=np.stack([solve(parent,side,o.spans,o.modes,o.time_controls,o.steps,2e-7)
                for side in ('upper','lower')])
    np.savez_compressed(o.out,c=c,spans=o.spans,modes=o.modes,parent=parent.physical,
                        g=parent.original.metric_id,source=C.sha(__file__))
    f=Family(parent,o.out)
    D.report('actual-two-fixed-annulus-flanks',physical=f.physical,parent=parent.physical,archive=C.sha(o.out),
             material=W.material(*W.witnesses(f)),seams=C.H.H.checks(f))
    C.complete(f,79,137,13)
