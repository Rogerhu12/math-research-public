"""Replay the actual closed R327 bridge sequence on one global, positive, seam-matched target."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def module(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m
loc=module("3f95_strong_local_bridge");rp=loc.replay
step=module("3f95_short_anchored_metric").flat_step
def run(o):
    br,mat,ends=rp.physical_ports(o.collar,o.port,1.55)
    form=rp.digest(ROOT/"3f95_strong_raised_bridge.py")
    tag=hashlib.sha256(f"{rp.digest(o.port)}/{float(1.55).hex()}/{form}".encode()).hexdigest()
    collar=rp.digest(o.collar)
    frozen,global_seed=[rp.read_state(p,collar,tag) for p in (o.frozen,o.global_seed)]
    half=np.pi/3
    L=frozen[0];width=.0001
    local=[]
    for p in o.local:
        with np.load(p,allow_pickle=False) as z:
            if str(z["seedSHA"])!=rp.digest(o.global_seed) or str(z["frozenSHA"])!=rp.digest(o.frozen):
                raise ValueError("Different physical material source")
            local.append((z["region"].tolist(),int(z["modes"]),z["C"].copy()))
    t=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,global_seed[1]+1),np.linspace(0,1,frozen[1]+1),
                       (np.arange(o.radial)+.413)/o.radial,width*np.linspace(0,1,25),1-width*np.linspace(0,1,25),
                       *[np.linspace(a,b,len(C)+2) for (a,b),m,C in local]])
    halfangles=np.unique(np.r_[0.,half,(np.arange(o.angles)+.317)*half/o.angles,
                               half-np.linspace(mat.PLATEAU,mat.JOINS[1],o.native)])
    u=np.unique(np.concatenate([j*half+(halfangles if j%2==0 else half-halfangles) for j in range(6)]))
    basis=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    common=[]
    for j in range(0,len(t),8):
        V,U=basis.jets(frozen,t[j:j+8],[(1,0),(0,1)])
        common.append(np.stack([(q*q).sum(axis=-1).mean(axis=1) for q in (V,U)],axis=1))
    raw=np.concatenate(common)
    X=.16+L*t;r=.675+L*(1-t);w=.000055*(r/.5)**(-17)
    left=np.stack((np.ones(len(t)),(1+10*X**4)**2),axis=1)
    right=np.stack((1+w*w,r*r),axis=1)
    a=1-step((t-width/3)/(2*width/3));b=1-step(((1-t)-width/3)/(2*width/3))
    gm=(raw+2.**-60)*(1-a-b)[:,None]+left*a[:,None]+right*b[:,None]
    if np.any(gm<=0):raise ArithmeticError("Nonpositive global target")
    rows=[dict(peak=-1.,seam=-1.) for _ in range(2+len(local))]
    for i in range(0,len(u),128):
        angles=u[i:i+128];observer=rp.Replay(br,ends,angles)
        for j in range(0,len(t),16):
            v=t[j:j+16];ee,gg=gm[j:j+16].T[:,:,None]
            keys=[(1,0),(0,1)]
            fj=observer.jets(frozen,v,keys);sj=observer.jets(global_seed,v,keys)
            def measure(jets,row):
                V,U=jets
                E=(V*V).sum(axis=2);F=(V*U).sum(axis=2);G=(U*U).sum(axis=2)
                se,sg=E/ee-1,G/gg-1
                error=abs(se+sg)/2+np.hypot((se-sg)/2,F/np.sqrt(ee*gg))
                x,y=np.unravel_index(error.argmax(),error.shape)
                if error[x,y]>row["peak"]:row.update(peak=float(error[x,y]),at=[float(v[x]),float(angles[y])])
                mask=(v<=width)|(v>=1-width)
                if mask.any():row["seam"]=max(row["seam"],float(error[mask].max()))
            measure(fj,rows[0]);measure(sj,rows[1])
            for ll,(region,m,C) in enumerate(local):
                z=loc.extension(br,region,m,C,v,angles,keys,L)
                measure([f+x for f,x in zip(sj,z)],rows[ll+2])
    return dict(heights=[1.55],L=L,seamWidth=width,positivePadding="2^-60",angularCount=len(u),radialCount=len(t),fullCircle=True,
                states=[rp.digest(p) for p in [o.frozen,o.global_seed,*o.local]],physicalMouthSHA=tag,
                baselineFrenetSource=rp.digest(ROOT/"2ecf-r262-material-curvature-k617-cut.py"),
                targetAndEvaluatorSHA=rp.digest(Path(__file__)),minimumSampledTarget=gm.min(axis=0).tolist(),
                maximumSampledRawToGlobalTarget=float(np.max(abs(raw/gm-1))),wholeAndSeam=rows)
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","global_seed","out"):ap.add_argument(k,type=Path)
    ap.add_argument("--local",type=Path,nargs="*",default=[]);ap.add_argument("--angles",type=int,default=193)
    ap.add_argument("--native",type=int,default=47);ap.add_argument("--radial",type=int,default=481)
    a=ap.parse_args();r=run(a)
    with a.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
    print(json.dumps(r),flush=True)
