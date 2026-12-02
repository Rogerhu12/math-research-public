"""Time-dependent XYZ correction on the actual released rim, including both former rotational caps."""
import argparse
import hashlib
import importlib
import json
import resource
from pathlib import Path

import numpy as np
from scipy.sparse import vstack

S=importlib.import_module('2026-12-02-2f975-fixed-three-developable-rim-sectors')
G=importlib.import_module('2026-12-02-2f975-fixed-r436-guarded-gram')
A,D=G.A,G.D

def rot(h):
    z,t=np.cos(h),np.sin(h)
    return np.array([[z,t,0.],[-t,z,0.],[0.,0.,1.]])

def time_columns(h):
    return (1.,np.cos(3*h))

class Modes:
    def __init__(self,phy,h):
        self.phy=phy;self.h=h;self.n=2*phy.n
    def angular(self,u,k):
        a=self.phy.angular(u,k)
        return np.concatenate([t*a for t in time_columns(self.h)],axis=1)

class Body:
    def __init__(self,base,h):
        self.base=base;self.h=h;self.field=None
    def _data(self,j,x):return self.base.original._data(j,x)
    def _jets(self,j,x,w,unused,unused_field,marks):
        # All records here are on the bare active sheets, outside every fiducial.
        raw=self.base.base.six(j,x,w,0.)
        y=self.base.warp(raw@rot(self.h))@rot(-self.h)
        return np.moveaxis(y,0,-2)

def coords(s,j,x):
    q=A.qpos(s,j,x);sel=(q>=0)&(q<=1)
    return np.clip(q,0.,1.),sel

def space(base,spans,degree):
    s=A.N.Eq.space(A.N.A,base.m,spans,np.arange(1,degree+1),3)
    phy=A.N.Physical(s);kn=s.bs.t
    ix=(kn[9:9+s.nr]<=.16)|(kn[3:3+s.nr]>=.84)
    return s,phy,ix

def radial(s,ix,base,j,x):
    q,ok=coords(s,j,x)
    d=base.original._data(j,x);v=np.hypot(d[4],d[5])
    a=(d[4]*d[8]+d[5]*d[9])/v
    return [r[:,ix]*ok[:,None] for r in (s.bs(q),s.bs(q,1)*(v/s.L)[:,None],
        s.bs(q,2)*(v/s.L)[:,None]**2+s.bs(q,1)*(a/s.L)[:,None])]

class FullSectorBands(G.Bands):
    def __init__(self,base,s,phy,ix,h,nr,nu):
        self.blocks=[]
        body=Body(base,h);modes=Modes(phy,h)
        u=np.linspace(0,2*np.pi/3,nu+1)
        for j in (5,0):
            v=np.linspace(.023,.027,nr);x=v if j==5 else 1-v
            rb=radial(s,ix,base,j,x)
            self.blocks.append((rb,[modes.angular(u,k) for k in range(3)],
                                body._jets(j,x,u,0.,None,False)))

class Family:
    def __init__(self,base,spans,degree,c):
        self.base=base;self.original=base.original;self.m=base.m
        self.s,self.phy,self.ix=space(base,spans,degree)
        self.c=c;self.metric_id=base.metric_id
        if c.shape!=(int(self.ix.sum()),2*self.phy.n):raise ValueError('unknown XYZ/time shape')
        self.physical=S.key(dict(parent=base.physical,metric=base.metric_id,source=S.sha(__file__),
            controls=hashlib.sha256(c.tobytes()).hexdigest(),spans=spans,degree=degree))
    def six(self,j,x,u,h=0.):
        p=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return p
        rb=radial(self.s,self.ix,self.base,j,x)
        az=[Modes(self.phy,h).angular(u-h,k) for k in range(3)]
        for k,(n,m) in enumerate(A.W.JET):
            p[k]+=np.einsum('ri,id,udk->ruk',rb[n],self.c,az[m],optimize=True)@rot(h)
        return p
    def metric(self,j,x,u):return self.base.metric(j,x,u)

def load(native,reference,overlay,file):
    with np.load(file,allow_pickle=False) as z:
        base=S.Family(native,reference,overlay,float(z['k']))
        f=Family(base,int(z['spans']),int(z['degree']),z['c'])
        if str(z['physical'])!=f.physical or str(z['metric'])!=f.metric_id:raise ValueError('foreign checkpoint')
    return f

def grid(base,s,phy,ix,nr,nu,offset,h,wide):
    g=A.Grid(base.original,s,phy,nr,nu,offset)
    if wide:g.u=2*g.u
    modes=Modes(phy,h)
    g.harm=[modes.angular(g.u,k) for k in range(3)]
    body=Body(base,h)
    g.records=[(j,t,[r[:,ix] for r in rb],body._jets(j,t,g.u,0.,None,False),e,gg) for j,t,rb,unused,e,gg in g.records]
    return g

def opts():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('native','reference','overlay','out'):p.add_argument(name,type=Path)
    p.add_argument('--k',type=float,default=.004);p.add_argument('--spans',type=int,default=128)
    p.add_argument('--degree',type=int,default=16);p.add_argument('--steps',type=int,default=7)
    p.add_argument('--damping',type=float,default=1e-7)
    return p.parse_args()

def main():
    a=opts();a.out.mkdir(parents=True,exist_ok=True)
    base=S.Family(a.native,a.reference,a.overlay,a.k)
    s,phy,ix=space(base,a.spans,a.degree)
    c=np.zeros((int(ix.sum()),2*phy.n))
    specs=[(256,103,0.,0.,False),(256,106,.5,0.,False),(268,109,.217,0.,False),
        (521,129,.7291,0.,False),(601,143,.3511,0.,False),(757,157,.417,0.,False),
        (257,108,.411,np.pi/9,True),(287,107,.333,np.pi/6,True),
        (311,119,.283,np.pi/3,True),(369,127,.619,np.pi/14,True)]
    grids=[grid(base,s,phy,ix,*a0) for a0 in specs]
    hs=[0.,np.pi/6,np.pi/3]
    guards=[FullSectorBands(base,s,phy,ix,h,11,151) for h in hs]
    checks=[FullSectorBands(base,s,phy,ix,h,17,227) for h in hs]
    def scores(y):return [g.score(y)[0] for g in grids]
    def bands(y):return np.array([val for b in checks for val in b.data(y)])
    def save(y,n):
        f=Family(base,a.spans,a.degree,y)
        dst=a.out/f'step-{n}.npz';tmp=dst.with_suffix('.tmp.npz')
        np.savez(tmp,c=y,spans=a.spans,degree=a.degree,k=a.k,metric=f.metric_id,physical=f.physical)
        tmp.replace(dst)
        return f.physical,S.sha(dst)
    rows=scores(c);initial=bands(c)
    print(json.dumps(dict(stage='start',base=base.physical,metric=base.metric_id,controls=c.size,
        rows=rows,bands=initial.tolist(),specs=specs)),flush=True)
    floor=min(.00020,float(initial.min())*.8)
    for step in range(1,a.steps+1):
        before=max(r['peak'] for r in rows)
        obs=[g.data(c,True) for g in guards]
        low=np.concatenate([b for _,b,J in obs]);J=vstack([J for _,b,J in obs],format='csr')
        del obs
        gg,JJ=G.curvature_constraints(grids,c,2.685)
        low=np.r_[low,floor+gg];J=vstack((J,JJ),format='csr');del JJ
        best=None
        for power in (2.,8.):
            op=D.System([grids[i] for i in (0,4,6,8)],c,power,a.damping)
            dc,info,sc,fac=op.solve_banded(return_factor=True)
            for proj in (True,False):
                d,n=G.protect(dc,low,J,sc,fac,floor) if proj else (dc,0)
                for scale0 in (1.,.65,.40,.22,.12,.06,.03,.012,.005,.002,.0006):
                    y=c+scale0*d;bb=bands(y)
                    if bb.min()<floor:continue
                    rr=[]
                    for g in grids:
                        r=g.score(y)[0]
                        if r['peak']>=before or r['K']>=2.7 or r['support']<=.370 or r['offset']>=1.8 or r['D']>=3.70 or r['rho']<=.4:break
                        rr.append(r)
                    if len(rr)!=len(grids):continue
                    value=max(r['peak'] for r in rr)
                    if best is None or value<best[0]:best=(value,y,rr,bb,scale0,power,proj,n)
                    break
            del op
        if best is None:
            print(json.dumps(dict(stage='stop',step=step,peak=before)),flush=True);break
        peak,c,rows,bb,scale0,power,proj,n=best
        physical,archive=save(c,step)
        print(json.dumps(dict(stage='accepted',step=step,peak=peak,rows=rows,bands=bb.tolist(),
            physical=physical,archive=archive,scale=scale0,power=power,projected=proj,cuts=n,
            time_amplitude=float(np.max(abs(c[:,phy.n:]))),RSS=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
if __name__=='__main__':main()
