"""Put the R433 complement on explicit native quintic charts with exact seam rules."""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

import numpy as np
from scipy.interpolate import BPoly

spec=importlib.util.spec_from_file_location("observer",Path(__file__).with_name("3f95_short_waist_fixed_annulus_observer.py"))
O=importlib.util.module_from_spec(spec);spec.loader.exec_module(O)
F=O.F
OPENING="47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596"
TARGET="R395-original-angular-mean-and-original-inner-marks"

def physical_parent(o):
    with np.load(o.parent,allow_pickle=False) as f:
        co=f["c"].copy();body=F.H.C.F.Outer(int(f["spans"]),co)
    fixed=F.Closed(body,o.old,o.front,o.width,o.decay)
    if F.digest(o.front)!=OPENING:raise ValueError("wrong identical R433 opening")
    with np.load(o.child,allow_pickle=False) as f:
        src=(F.digest(o.old),OPENING,F.H.C.F.R.sha(co),o.width,o.decay)
        if str(f["src"])!=str(src):raise ValueError("wrong complementary field")
        shape=F.Shape(fixed,int(f["spans"]),int(f["modes"]));control=f["c"].copy()
    return O.Actual(fixed,shape,control)

def unmarked(actual,chart,x,u):
    jets=actual.six(chart,x,u,0.)
    if chart==4:
        ref=actual.base.body.ref
        jets-=ref._jets(chart,x,u,0.,None,True)-ref._jets(chart,x,u,0.,None,False)
    return jets

def make(o):
    actual=physical_parent(o)
    u=np.arange(o.samples)*2*np.pi/o.samples
    with np.load(o.front,allow_pickle=False) as f:
        rim=f["coef"][0].copy();v0=f["v"][0]
    modes=len(rim[0])
    if o.samples<=2*modes:raise ValueError("too few angular nodes")
    raw=dict(front=OPENING,target=TARGET,child=F.digest(o.child),old=F.digest(o.old),samples=o.samples)
    for j,end in ((3,1.),(4,1.),(5,v0)):
        exact_end=Fraction(float(end))
        regular={exact_end*i/o.stations for i in range(o.stations+1)}
        breaks={Fraction(9,200),Fraction(191,200),Fraction(1,6),Fraction(5,6)}
        x=np.array([float(a) for a in sorted(regular|{a for a in breaks if 0<a<exact_end})])
        if np.diff(x).min()<1e-8:raise ValueError("degenerate native interpolation interval")
        data=[]
        for start in range(0,len(x),4):
            field=unmarked(actual,j,x[start:start+4],u)
            jets=field[:,:,[0,1,3],:].transpose(0,2,1,3)
            data.append(np.fft.rfft(jets,axis=2)[:,:,:modes,:]/o.samples)
        raw["x"+str(j)]=x;raw["c"+str(j)]=np.concatenate(data)
    # The following slots are read by exact analytic rules. Dyadic values here are for observation.
    raw["c3"][0,0,:,2]=0.;raw["c3"][0,1,:,:2]=0.
    raw["c3"][0,2,:,2]=(-400/391)*raw["c3"][0,1,:,2]
    for j,idx,flat in ((3,-1,0),(5,0,-1)):
        joint=raw["c4"][flat]
        raw["c"+str(j)][idx]=joint*np.array([1,25*np.sqrt(2)/4,625/8])[:,None,None]
    raw["c5"][-1]=rim
    np.savez_compressed(o.out,**raw)

class Native:
    def __init__(self,parent,archive,front):
        if F.digest(front)!=OPENING:raise ValueError("wrong certified front")
        with np.load(parent,allow_pickle=False) as f:
            co=f["c"].copy();self.body=F.H.C.F.Outer(int(f["spans"]),co)
        with np.load(front,allow_pickle=False) as f:
            v=f["v"];c=f["coef"]
            self.v0=v[0];self.vlast=v[-2]
            self.front=BPoly.from_derivatives(v,c)
            self.frontseam=BPoly.from_derivatives([v[-2],1.],[[0,0,0],[0,0,-311/880453727150931968]])
            rim=c[0]
        with np.load(archive,allow_pickle=False) as f:
            if str(f["target"])!=TARGET or str(f["front"])!=OPENING:raise ValueError("wrong physical archive")
            self.rad=[f["x"+str(j)].copy() for j in (3,4,5)]
            c=[f["c"+str(j)].copy() for j in (3,4,5)]
        if not np.array_equal(c[2][-1],rim):raise ValueError("nonidentical full boundary jet")
        for j,idx,flat in ((0,-1,0),(2,0,-1)):
            c[j][idx]=c[1][flat]*np.array([1,25*np.sqrt(2)/4,625/8])[:,None,None]
        c[0][0,0,:,2]=0.;c[0][0,1,:,:2]=0.;c[0][0,2,:,2]=(-400/391)*c[0][0,1,:,2]
        self.base=[BPoly.from_derivatives(x,v) for x,v in zip(self.rad,c)]
    def six(self,j,x,u,h):
        flip=j<3;k=5-j if flip else j;t=(1-x) if flip else x
        inside=(t<self.v0) if k==5 else np.ones(len(t),bool)
        s=-1 if flip else 1
        cs=np.cos(h);sn=np.sin(h);R=np.array([[cs,sn,0],[-sn,cs,0],[0,0,s]])
        rows=[]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            q=np.empty((len(t),len(u),3))
            if inside.any():q[inside]=F.angular(self.base[k-3](t[inside],a),u-h,b)
            if (~inside).any():
                v=t[~inside];z=F.angular(self.front(v,a),u-h,b)
                late=v>=self.vlast
                if not b:z[late,:,2]+=self.frontseam(v[late],a)[:,None]
                q[~inside]=z
            rows.append((s**a*q)@R)
        result=np.stack(rows,axis=-2)
        if j in (1,4):
            ref=self.body.ref
            result+=ref._jets(j,x,u,0.,None,True)-ref._jets(j,x,u,0.,None,False)
        return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("parent","old","front","child","out"):p.add_argument(name,type=Path)
    p.add_argument("--stations",type=int,default=128);p.add_argument("--samples",type=int,default=384)
    p.add_argument("--width",type=float,default=.9);p.add_argument("--decay",type=float,default=.35)
    p.add_argument("--observe",type=int,default=85);p.add_argument("--angles",type=int,default=169);p.add_argument("--phases",type=int,default=7)
    o=p.parse_args();make(o);n=Native(o.parent,o.out,o.front)
    rows=F.W.Whole.observe(n,o.observe,o.angles,np.linspace(0,np.pi/3,o.phases))
    print(json.dumps(dict(archive=F.digest(o.out),child=F.digest(o.child),target=TARGET,
                    gram=max(r["error"] for r in rows),K=max(r["curvature"] for r in rows),
                    largest=max(rows,key=lambda r:r["error"]))))

