"""Fit true normal variations of a two-window surface to actual position controls.

The linearized metric change of a normal displacement h n is -2 h II.
All trial directions are projected to the finite physical spline space, then
measured with the true first and second jets, including the tip and both ports.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.interpolate import BSpline
ROOT=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,ROOT/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def run(o):
    loc=load("3f95_strong_local_bridge");rp=loc.replay;stream=load("3f95_strong_streamed_inlet")
    chart=load("3f95_strong_material_warp");br,mat,ends=stream.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{stream.digest(o.port)}/{float(1.55).hex()}/{stream.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    frozen,seed=[rp.read_state(x,stream.digest(o.collar),tag) for x in (o.frozen,o.seed)];L=seed[0]
    with np.load(o.core) as z:core=(z["region"].copy(),int(z["modes"]),z["C"].copy())
    with np.load(o.overlay) as z:
        if str(z["previousSHA"])!=stream.digest(o.core):raise ValueError("Wrong physical composite")
        cap=z["window"].copy();oldm=int(z["modes"]);W=z["overlapC"].copy()
    n=o.spans;m=max(o.modes,oldm);half=np.pi/3
    oldn=len(W)+1;xs=np.linspace(0,1,oldn+1);new=np.linspace(0,1,n+1)
    if n%oldn or not np.array_equal(xs,new[::n//oldn]):raise ValueError("Nested physical width required")
    bs=BSpline(np.r_[np.zeros(5),xs,np.ones(5)],np.pad(W,((3,3),(0,0))),5)
    for j,t in enumerate(new):
        if j%(n//oldn):bs=bs.insert_knot(t)
    W=np.zeros((n-1,3*m+2));W[:,:3*oldm+2]=bs.c[3:-3]
    desc=[(i,3*k) for k in range(m+1) for i in range(3) if i!=1 or k]
    train_t=cap[0]+(cap[1]-cap[0])*(np.arange(4*n)+.5)/(4*n)
    nu=max(3*m+1,219);train_u=(np.arange(nu)+.5)*half/nu
    check_t=np.unique(np.r_[np.linspace(*cap,n+1),np.linspace(*core[0],len(core[2])+2),
            (np.arange(491)+.41)/491, .33+(np.arange(76)+.51)*.032/76,.001+(np.arange(43)+.32)*.035/43])
    check_t=check_t[(check_t>=cap[0])&(check_t<=cap[1])]
    check_u=np.unique(np.r_[0.,half,half*(np.arange(166)+.415)/166,half-np.linspace(mat.PLATEAU,mat.JOINS[1],23),np.linspace(0,.093,21)])
    ref=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    keys=[(1,0),(0,1),(2,0),(1,1),(0,2)]
    def prep(t,u):
        f=rp.Replay(br,ends,u);values=[[] for _ in keys];rhs=[]
        for i in range(0,len(t),8):
            v=t[i:i+8];base=f.jets(seed,v,keys);extra=loc.extension(br,*core,v,u,keys,L)
            rhs.append(chart.fixed_metric(ref,frozen,v))
            for j,(x,y) in enumerate(zip(base,extra)):values[j].append(x+y)
        return (t,u),np.concatenate(rhs),[np.concatenate(xx) for xx in values]
    train=prep(train_t,train_u);check=prep(check_t,check_u)
    def current(model,C):
        (t,u),rhs,base=model
        extra=loc.extension(br,cap,m,C,t,u,keys,L)
        V,U,A,B,D=[x+y for x,y in zip(base,extra)]
        NN=np.cross(V,U);ar=np.linalg.norm(NN,axis=2);NN/=ar[:,:,None]
        E,F,G=[(x*y).sum(axis=2) for x,y in ((V,V),(V,U),(U,U))]
        l,s,g=[(NN*x).sum(axis=2) for x in (A,B,D)]
        tr=(G*l-2*F*s+E*g)/ar**2
        K=np.abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-(l*g-s*s)/ar**2))
        e0,g0=rhs.T[:,:,None]
        defect=np.stack((E/e0-1,F/np.sqrt(e0*g0),G/g0-1),axis=2)
        second=np.stack((l/e0,s/np.sqrt(e0*g0),g/g0),axis=2)
        op=abs(defect[:,:,0]+defect[:,:,2])/2+np.hypot((defect[:,:,0]-defect[:,:,2])/2,defect[:,:,1])
        return NN,defect,second,float(K.max()),float(op.max())
    rt=br.radial((train_t-cap[0])/(cap[1]-cap[0]),n,0)
    ang=br.angular(desc,train_u,0);freq=np.asarray(desc)[:,1]
    lift=np.linalg.pinv(rt)
    def normal_directions(C):
        nn,q,b,_,_=current(train,C);weight=np.array([1.,2.,1.])
        denom=(b*b*weight).sum(axis=2);cross=(q*b*weight).sum(axis=2)
        for floor in (.25,1.5):
            amplitude=np.clip(cross/(2*(denom+floor)),-.0006,.0006)
            for spec in (22.,54.,120.):
                proj=np.einsum("tuc,uck->tk",amplitude[:,:,None]*nn,ang,optimize=True)/len(train_u)
                proj*=np.where(freq,2.,1.)/(1+(freq/spec)**4)
                yield floor,spec,lift@proj
    journal=[]
    for iteration in range(o.steps+1):
        _,_,_,kt,pt=current(train,W);_,_,_,kg,pg=current(check,W)
        peak=max(pt,pg);row=dict(step=iteration,peak=peak,kappa=max(kt,kg));journal.append(row)
        print(json.dumps(row),flush=True)
        if iteration==o.steps:break
        best=None
        for floor,spec,delta in normal_directions(W):
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                candidate=W+alpha*delta
                _,_,_,curve,pk=current(check,candidate)
                if not pk<peak or curve>o.ceiling:continue
                _,_,_,kc,pc=current(train,candidate)
                if max(kc,curve)<=o.ceiling and max(pc,pk)<peak*(1-1e-6) and (best is None or max(pc,pk)<best[0]):
                    best=max(pc,pk),candidate,floor,spec,alpha
        if best is None:break
        _,W,*row["selected"]=best
    with o.out.with_suffix(".npz").open("xb") as f:np.savez_compressed(f,overlapC=W,window=cap,modes=m,seedSHA=stream.digest(o.seed),
        frozenSHA=stream.digest(o.frozen),previousSHA=stream.digest(o.core),effectiveMouthSHA=tag,sourceSHA=stream.digest(Path(__file__)),previousOverlaySHA=stream.digest(o.overlay))
    d=dict(history=journal,sourceSHA=stream.digest(Path(__file__)),coreSHA=stream.digest(o.core),fromOverlaySHA=stream.digest(o.overlay),
           finalOverlaySHA=stream.digest(o.out.with_suffix(".npz")),projection=[n,m],gridShapes=[[len(train_t),len(train_u)],[len(check_t),len(check_u)]])
    with o.out.open("x") as f:json.dump(d,f,indent=2);f.write("\n")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","core","overlay","out"):p.add_argument(k,type=Path)
    p.add_argument("--spans",type=int,default=48);p.add_argument("--modes",type=int,default=80)
    p.add_argument("--ceiling",type=float,default=8.80);p.add_argument("--steps",type=int,default=4)
    run(p.parse_args())
