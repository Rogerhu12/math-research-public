"""Geometrically guarded physical bridge refinement on the long negative R327 port."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from scipy.linalg import solveh_banded,LinAlgError
ROOT=Path(__file__).resolve().parent
def module(n):
    p=ROOT/(n+".py");sp=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def run(o):
    prov=module("3f95_strong_long_negative_bridge");br,ends=prov.ends_for(o.state,o.port,o.height)
    shared=module("3f95_short_banded_bridge");rp=module("3f95_strong_replay_raised");step=module("3f95_short_anchored_metric").flat_step
    def read(p):
        with np.load(p) as z:
            if str(z["collarSHA"])!=ends.state_sha or str(z["portSHA"])!=ends.port_sha or float(z["length"])!=o.length:raise ValueError("Port mismatch")
            sp,m=int(z["spans"]),int(z["modes"])
            return (o.length,sp,m,z["x"].copy().reshape(sp-1,3*m+2))
    half=np.pi/3;ref=read(o.frozen) if o.frozen else None;reference=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def metric(grid,f,x):
        if ref is None:
            E,_,G=f.metric(x);return np.stack([z.reshape(f.shape).mean(axis=1) for z in (E,G)],axis=1)
        V,U=reference.jets(ref,grid,[(1,0),(0,1)])
        raw=np.stack([(z*z).sum(axis=2).mean(axis=1) for z in (V,U)],axis=1)+2.**-60
        y=1.23*.32+o.length*grid;c=.6;dec=.015;p0=40*.16**3;d0=120*.16**2;f0=1+10*.16**4
        rad=f0+p0*y+.5*c*y*y+(d0-c)*dec*(y-dec*(1-np.exp(-y/dec)))
        le=np.stack((np.ones_like(y),rad*rad),axis=1);r=.675+o.length*(1-grid)
        ri=np.stack((1+(.000055*(r/.5)**(-17))**2,r*r),axis=1);w=.0001
        a=1-step((grid-w/3)/(2*w/3));b=1-step(((1-grid)-w/3)/(2*w/3))
        return raw*(1-a-b)[:,None]+le*a[:,None]+ri*b[:,None]
    def model(check):
        nr=(3+int(check))*o.spans+3;nu=(3+2*int(check))*o.modes+23
        t=np.unique(np.r_[np.linspace(0,1,o.spans+1),(np.arange(nr)+(.47 if check else .69))/nr,.095,
                          .0001*np.linspace(0,1,7),1-.0001*np.linspace(0,1,7)])
        u=np.unique(np.r_[0.,half,half*(np.arange(nu)+(.417 if check else .673))/nu,half-np.linspace(.790,.869,12)])
        return br.Field(ends,t,u,o.spans,o.modes,o.length,operator=False)
    tr=model(False);gu=model(True);C=np.zeros((o.spans-1,3*o.modes+2))
    if o.initial:
        _,n,m,old=read(o.initial);xx=np.linspace(0,1,8*max(n,o.spans)+1)
        C[:,:old.shape[1]]=np.linalg.lstsq(br.radial(xx,o.spans,0),br.radial(xx,n,0)@old,rcond=None)[0]
    x=C.ravel();Htarget=[metric(f.t,f,x) if ref else None for f in (tr,gu)]
    opts=argparse.Namespace(peak_weight=o.weight,kw=o.kw,sw=o.sw,kappa=o.kappa-.28,support=o.support+.035)
    def observe(x):
        answer=[]
        for f,d in zip((tr,gu),Htarget):
            g=d if d is not None else metric(f.t,f,x)
            loss,obs=shared.objective(f,x,g,np.ones(f.shape),opts)
            P=f.jets(x,[(0,0)])[0]
            obs.update(loss=loss/np.prod(f.shape),norm=float(np.linalg.norm(P,axis=1).max()),
                       mixed=float(np.hypot(2.197+np.linalg.norm(P[:,:2],axis=1),.233+P[:,2]).max()))
            answer.append(obs)
        return dict(peak=max(z["gram"] for z in answer),loss=max(z["loss"] for z in answer),kappa=max(z["kappa"] for z in answer),
                    support=min(z["minimumSupport"] for z in answer),norm=max(z["norm"] for z in answer),mixed=max(z["mixed"] for z in answer))
    def acceptable(a):return a["kappa"]<o.kappa and a["support"]>o.support and a["norm"]<o.norm and a["mixed"]<o.mixed
    hist=[];mu=.0001
    for it in range(o.steps+1):
        before=observe(x);hist.append(before);print(it,json.dumps(before),flush=True)
        if it==o.steps:break
        target=Htarget[0] if ref else metric(tr.t,tr,x)
        H,g,w=shared.normal_system(tr,x,target,opts)
        sc=1/np.sqrt(np.maximum(H[0],1e-12));nn=len(x)
        for j in range(len(H)):H[j,:nn-j]*=sc[j:]*sc[:nn-j]
        dd=H[0].copy();best=None
        for damping in (mu,mu*.07,mu*16,.05,.5):
            H[0]=dd+damping
            try:dx=sc*solveh_banded(H,-sc*g,lower=True,check_finite=False)
            except LinAlgError:continue
            for f in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                z=x+f*dx;v=observe(z)
                if acceptable(v) and v["peak"]<before["peak"]*(1-1e-8) and (best is None or v["peak"]<best[0]):
                    best=v["peak"],z,damping
            if best is not None and best[0]<.998*before["peak"]:break
        if best is None:break
        _,x,muf=best;mu=max(min(muf*.7,.03),1e-8)
    with o.out.with_suffix(".npz").open("xb") as f:
        np.savez_compressed(f,x=x,spans=o.spans,modes=o.modes,length=o.length,collarSHA=ends.state_sha,portSHA=ends.port_sha)
    hh=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    d=dict(history=hist,height=o.height,length=o.length,sourceSHA=hh(Path(__file__)),stateSHA=hh(o.out.with_suffix(".npz")),
           frozenSHA=hh(o.frozen) if ref else None,initialSHA=hh(o.initial) if o.initial else None,terminalSHA=ends.state_sha)
    with o.out.open("x") as f:json.dump(d,f,indent=2);f.write("\n")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("state","port","out"):p.add_argument(n,type=Path)
    p.add_argument("--frozen",type=Path);p.add_argument("--initial",type=Path)
    p.add_argument("--spans",type=int,default=12);p.add_argument("--modes",type=int,default=8)
    p.add_argument("--steps",type=int,default=32);p.add_argument("--height",type=float,default=1.55);p.add_argument("--length",type=float,default=.94)
    p.add_argument("--weight",type=float,default=9.);p.add_argument("--kw",type=float,default=.018);p.add_argument("--sw",type=float,default=.065)
    p.add_argument("--kappa",type=float,default=8.76);p.add_argument("--support",type=float,default=.130)
    p.add_argument("--norm",type=float,default=1.869);p.add_argument("--mixed",type=float,default=3.74)
    run(p.parse_args())
