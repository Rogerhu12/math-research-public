"""Angular/radial enrichment of the actual R327 local correction on the same metric."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import solveh_banded,LinAlgError

ROOT=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m
local=module("3f95_strong_local_bridge")
shared=module("3f95_short_banded_bridge")
replay=local.replay
import hashlib

def run(o):
    br,mat,ends=replay.physical_ports(o.collar,o.port,o.height)
    tag=hashlib.sha256(f"{replay.digest(o.port)}/{o.height.hex()}/{replay.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    collar_sha=replay.digest(o.collar)
    target,seed=[replay.read_state(p,collar_sha,tag) for p in (o.frozen,o.seed)]
    with np.load(o.previous,allow_pickle=False) as z:
        if str(z["seedSHA"])!=replay.digest(o.seed) or str(z["frozenSHA"])!=replay.digest(o.frozen):
            raise ValueError("Different physical seed or frozen target")
        old=z["C"].copy();a,b=z["region"].copy()
    L=seed[0];half=np.pi/3;m=o.modes
    if not 0<=a<b<=1:raise ValueError("Invalid physical window")
    desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
    n=len(desc)
    ref=replay.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def target_values(t):
        v,u=ref.jets(target,t,[(1,0),(0,1)])
        return np.stack([(q*q).sum(axis=2).mean(axis=1) for q in (v,u)],axis=1)
    def ang(nu,shift,native):
        return np.unique(np.r_[0.,half,(np.arange(nu)+shift)*half/nu,half-np.linspace(mat.PLATEAU,mat.JOINS[1],native)])
    def model(check):
        parts=(4 if check else 3)*o.spans+1
        t=np.unique(np.r_[a+(b-a)*(np.arange(parts)+(.397 if check else .683))/parts,np.linspace(a,b,o.spans+1),np.linspace(0,1,seed[1]+1),.095])
        t=t[(t>=a)&(t<=b)]
        u=ang((5 if check else 3)*m+11,.347 if check else .637,21 if check else 11)
        f=br.Field.__new__(br.Field);f.operator=False;f.shape=(len(t),len(u));f.t=t;f.u=u
        f.base={k:v.reshape(-1,3) for k,v in zip(local.orders,replay.Replay(br,ends,u).jets(seed,t,local.orders))}
        f.factors={k:(br.radial((t-a)/(b-a),o.spans,k[0])/(L*(b-a))**k[0],br.angular(desc,u,k[1])) for k in local.orders}
        return f,target_values(t)
    train,trg=model(False);test,tst=model(True)
    ts=np.linspace(0,1,8*max(o.spans,len(old)+1)+1)
    C=np.zeros((o.spans-1,n))
    C[:,:old.shape[1]]=np.linalg.lstsq(br.radial(ts,o.spans,0),br.radial(ts,len(old)+1,0)@old,rcond=None)[0]
    x=C.ravel()
    opts=argparse.Namespace(peak_weight=o.weight,kw=.014,sw=.016,kappa=8.25,support=.15)
    mu=1e-5;history=[]
    for step in range(o.steps+1):
        q=shared.objective(test,x,tst,np.ones(test.shape),opts)[1]
        print(step,json.dumps(q),flush=True);history.append(q)
        with o.out.with_suffix(".npz").open("wb") as f:
            np.savez_compressed(f,C=x.reshape(o.spans-1,n),region=[a,b],modes=m,seedSHA=replay.digest(o.seed),frozenSHA=replay.digest(o.frozen),
                                previousSHA=replay.digest(o.previous),effectiveMouthSHA=tag,sourceSHA=replay.digest(Path(__file__)))
        if step==o.steps:break
        H,g,w=shared.normal_system(train,x,trg,opts)
        sc=1/np.sqrt(np.maximum(H[0],1e-12))
        for j in range(len(H)):H[j,:len(x)-j]*=sc[j:]*sc[:len(x)-j]
        diag=H[0].copy()
        prev=max(shared.objective(train,x,trg,w,opts)[1]["gram"],q["gram"])
        best=None
        for trial in range(7):
            H[0]=diag+mu
            try:dx=sc*solveh_banded(H,-sc*g,lower=True,check_finite=False)
            except LinAlgError:mu*=5;continue
            for frac in (1.,.5,.25,.125,.0625,.03125):
                z=x+frac*dx
                rows=[shared.objective(f,z,y,np.ones(f.shape),opts)[1] for f,y in ((train,trg),(test,tst))]
                pk=max(v["gram"] for v in rows)
                if pk<prev*(1-1e-8) and max(v["kappa"] for v in rows)<8.65 and min(v["minimumSupport"] for v in rows)>.119:
                    if best is None or pk<best[0]:best=(pk,z)
            if best is not None:break
            mu*=5
        if best is None:break
        x=best[1];mu=max(mu*.67,1e-10)
    del train,test
    u=ang(641,.317,83)
    t=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,seed[1]+1),np.linspace(a,b,len(old)+2),np.linspace(a,b,o.spans+1),(np.arange(321)+.413)/321])
    observer=replay.Replay(br,ends,u);worst=[{},{}]
    for j in range(0,len(t),8):
        v=t[j:j+8];base=observer.jets(seed,v,local.orders);scale=target_values(v)
        for stage,C in enumerate([old,x.reshape(o.spans-1,n)]):
            extra=local.extension(br,[a,b],(C.shape[1]-2)//3,C,v,u,local.orders,L)
            P,V,U,A,B,D=[q+d for q,d in zip(base,extra)]
            E,F,G=[(y*z).sum(axis=2) for y,z in ((V,V),(U,V),(U,U))]
            e=E/scale[:,0,None]-1;g=G/scale[:,1,None]-1
            gram=abs(e+g)/2+np.hypot((e-g)/2,F/np.sqrt(scale[:,0,None]*scale[:,1,None]))
            N=np.cross(V,U);area=np.linalg.norm(N,axis=2);N/=area[:,:,None]
            l,mm,k=[(N*q).sum(axis=2) for q in (A,B,D)]
            trace=(G*l-2*F*mm+E*k)/area**2
            curv=abs(trace)/2+np.sqrt(np.maximum(0.,trace**2/4-(l*k-mm**2)/area**2))
            values=(gram,curv,(P*N).sum(axis=2),np.linalg.norm(P,axis=2),np.hypot(np.linalg.norm(P[:,:,:2],axis=2)+2.197,abs(P[:,:,2])+.233))
            for key,y in zip(("gram","kappa","negativeSupport","norm","mixed"),values):
                i,k=np.unravel_index(y.argmax(),y.shape)
                if key not in worst[stage] or y[i,k]>worst[stage][key][0]:worst[stage][key]=[float(y[i,k]),float(v[i]),float(u[k])]
    result=dict(sourceSHA=replay.digest(Path(__file__)),bandedSHA=replay.digest(ROOT/"3f95_short_banded_bridge.py"),
                stateSHA=replay.digest(o.out.with_suffix(".npz")),previousSHA=replay.digest(o.previous),frozenSHA=replay.digest(o.frozen),
                globalSHA=replay.digest(o.seed),radial=len(t),angles=len(u),region=[a,b],modes=m,spans=o.spans,height=o.height,length=L,
                history=history,independentBeforeAfter=worst)
    with o.out.open("x") as f:json.dump(result,f,indent=2);f.write("\n")
    print(json.dumps(worst),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","previous","out"):p.add_argument(k,type=Path)
    p.add_argument("--modes",type=int,default=30);p.add_argument("--spans",type=int,default=30)
    p.add_argument("--steps",type=int,default=9);p.add_argument("--weight",type=float,default=20);p.add_argument("--height",type=float,default=1.55)
    run(p.parse_args())
