"""Three-grid exchange of physical Rayleigh rows on two clamped bands of the rolled waist."""
import argparse
import importlib.util
import json
import hashlib
from pathlib import Path
from types import SimpleNamespace

import numpy as np

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj

D=module('3f95_short_waist_rolled_two_bands')
P,R=D.P,D.R


class Physical(P.Data):
    def __init__(self,grid,coeff):
        super().__init__(grid,coeff)
        self.u+=grid.b[:,None]*self.V
        self.G=self.grams(self.v,self.u)

    def metric(self,trial,count):
        rows=[];g=self.g
        for sign in (-1,1):
            e,f,h=trial.G.T
            phi=np.arctan2(sign*np.sqrt(2)*f,sign*(e-h))/2
            value=sign*(e+h)+np.hypot(e-h,np.sqrt(2)*f)
            ids=trial.candidates(value,count)
            p=np.cos(phi[ids]);q=np.sin(phi[ids])
            w=p[:,None]*self.v[ids]+q[:,None]*self.u[ids]
            ds=(p*g.l[ids]+q*g.b[ids])[:,None,None]
            du=(q*g.m[ids])[:,None,None]
            basis=ds*self.basis(1,ids)+du*self.basis(2,ids)
            jac=2*sign*basis[:,:,:,None]*w[:,None,None,:]
            rows.append((jac,sign*(D.dot(w,w)-1)))
        return rows


class BandRiesz:
    def __init__(self,s,ell):
        self.nr=s.one.nr
        self.blocks=[P.Riesz(SimpleNamespace(spans=s.spans,bs=s.one.bs,ks=s.ks,L=length),ell) for length in (s.outer,s.inner)]
    def inverse(self,jac):
        return np.concatenate([block.inverse(q) for block,q in zip(self.blocks,np.split(jac,[self.nr],axis=1))],axis=1)


def main():
    p=argparse.ArgumentParser();p.add_argument('seed',type=Path);p.add_argument('warm',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--parent-source',type=Path);p.add_argument('--spans',type=int)
    p.add_argument('--degree',type=int);p.add_argument('--steps',type=int,default=10);p.add_argument('--rad',type=int,default=55)
    p.add_argument('--angles',type=int,default=115);p.add_argument('--sites',type=int,default=6)
    o=p.parse_args();F=D.module('3f95_strong_waist_complete_rolled_shoulder',o.parent_source)
    m=F.Outer(o.seed)
    with np.load(o.warm,allow_pickle=False) as f:
        meta={k:f[k] for k in f.files if k!='c'};c=f['c']
    assert str(meta['physics'])==F.EXPECTED and str(meta['target'])==D.TARGET and str(meta['radial'])=='clamped-two-bands'
    assert D.X.sha(c)==o.expected
    n=int(meta['spans']);oldks=meta['ks'];s=D.Bands(m,o.spans or n,o.degree or len(oldks))
    if n!=s.spans or len(s.ks)!=len(oldks):
        from scipy.interpolate import BSpline
        old=D.X.J.Eq.knots(n,3);new=s.one.bs.t
        assert s.spans%n==0 and np.array_equal(s.ks[:len(oldks)],oldks)
        raw=c.reshape(2,len(old)-12,1+2*len(oldks),3)
        c=np.zeros((s.nr*s.nu,3));dest=c.reshape(2,s.one.nr,s.nu,3)
        inds=np.r_[0,np.arange(1,len(oldks)+1),1+len(s.ks)+np.arange(len(oldks))]
        for i in (0,1):
            b=BSpline(old,np.pad(raw[i],((3,3),(0,0),(0,0))),5)
            for knot,mult in zip(*np.unique(new,return_counts=True)):
                k=mult-np.count_nonzero(old==knot)
                if k:b=b.insert_knot(knot,int(k))
            assert np.array_equal(b.t,new);dest[i][:,inds,:]=b.c[3:-3]
        meta.update(spans=s.spans,ks=s.ks)
    grids=[D.Grid(s,o.rad+dr,o.angles+du,off,h*np.pi/3) for dr,du,off,h in [(0,0,.531,0),(9,15,.293,1),(17,29,.732,.41)]]
    metrics=[BandRiesz(s,ell) for ell in (.052,.105,.026)]
    def summary(c):return [g.evaluate(c) for g in grids]
    print('start',o.expected,D.X.sha(c),json.dumps(summary(c)),flush=True)
    accepted=0
    for step in range(o.steps):
        old=summary(c);peak=max(v['peak'] for v in old);k0=max(v['K'] for v in old)
        data=[Physical(g,c) for g in grids]
        rows=[row for d in data for row in d.metric(d,o.sites)]
        walls=[(a,b-peak) for d in data for a,b in d.walls(5,max(1/.369-.001,k0+.00001),peak,scale=.05)]
        best=None;best_raw=None;why={}
        for metric in metrics:
            for delta in R.proposals(rows,walls,metric,s,peak):
                for a in (1.,.55,.27,.13,.06,.025,.01):
                    y=c+a*delta;obs=summary(y);top=max(k['peak'] for k in obs)
                    if best_raw is None or top<best_raw[0]:best_raw=(top,y)
                    if any(q['peak']>=r['peak'] for q,r in zip(obs,old)):reason='gram'
                    elif max(q['K'] for q in obs)>max(1/.3688,k0-1e-5):reason='K'
                    elif max(q['rmax'] for q in obs)>=1.848:reason='size'
                    else:
                        mat=D.material(s,y)
                        if mat>.185:
                            if best is None or top<best[0]:best=(top,y,obs,a,mat)
                            continue
                        reason='material'
                    why[reason]=why.get(reason,0)+1
            if best is not None:break
            if best_raw is not None:
                for d,g in zip(data,grids):rows.extend(d.metric(Physical(g,best_raw[1]),3))
        if best is None:print('stop',json.dumps(why),flush=True);break
        top,c,obs,a,mat=best;accepted+=1
        np.savez(o.out,c=c,**meta)
        print('accepted',json.dumps(dict(n=accepted,field=D.X.sha(c),grids=obs,material=mat,alpha=a,declined=why)),flush=True)
    print('final',json.dumps(dict(parent=o.expected,accepted=accepted,field=D.X.sha(c),grids=summary(c))),flush=True)


if __name__=='__main__':main()
