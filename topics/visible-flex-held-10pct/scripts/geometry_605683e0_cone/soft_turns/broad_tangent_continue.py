"""Predict in actual material lambda using the complete original collocation Jacobian, then correct."""
import argparse
from functools import partial
import json
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
import broad_protected as broad
import broad_transport
from plateau_profile import PlateauTurns
from solve import digest,write
from steep_joint import disk_port,step


def predictor(args):
    import solve as native
    def warm(cls,port,obj,prior):
        meta,x,y,po,sc,ss,poly=broad_transport.read(prior)
        with np.load(args.tangent/"tangent.npz",allow_pickle=False) as f:
            if f["source"].item()!=meta["raw_sha256"] or not np.array_equal(x,f["x"]):
                raise ValueError("Different full source for the original collocation tangent")
            dp=f["dp"].copy();dy=f["dy"];lam=f["lam"].item()
        if obj.M!=meta["modes"] or obj.fixed or args.lam<=lam:raise ValueError("Wrong physical chart for continuation")
        p=broad_transport.direct_parameters(obj,meta,po,sc);dp[1:]*=sc/obj.pscale[:len(dp)-1]
        log=[];best=None
        for alpha in (1.,.75,.45,0.):
            tau=(args.lam-lam)*alpha;pp=p+tau*dp;yy=y+tau*dy
            try:
                inlet=obj.initial(pp);flow=obj.flow(pp[0]);s=obj.chart(x,pp[0])[0]
                yy=yy+(inlet-yy[:,0])[:,None]*broad_transport.taper(flow,s)
                val,actual=broad_transport.merit(obj,x,yy,pp)
                log.append(dict(alpha=alpha,**actual))
                if best is None or val<best[0]:best=(val,yy,pp,alpha)
            except (FloatingPointError,ValueError,np.linalg.LinAlgError) as e:
                log.append(dict(alpha=alpha,error=str(e)[:200]))
        if best is None:raise FloatingPointError("Every actual tangent predictor left domain "+repr(log))
        _,yy,pp,alpha=best;obj.initial(pp)
        diag=dict(full_tangent_source=meta["raw_sha256"],tangent_sha256=digest(args.tangent/"tangent.npz"),
                  delta_lambda=args.lam-lam,selected=alpha,trials=log)
        write(args.out/"warm-readback.json",diag);print(json.dumps({"native_tangent_trials":diag}),flush=True)
        return x,yy,pp
    native.warm=warm

def branch(o):
    o.out.mkdir(parents=True,exist_ok=False);prior=o.seed
    source_meta=json.loads((prior/"summary.json").read_text());m=source_meta["modes"];lam=source_meta["protection_homotopy"]
    serial=0
    def advance(v,n,tangent=None,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=o.out/f"step-{serial:03d}"
        a=[sys.executable,"-u",__file__,"--source",o.source,"--out",dest,"--restart",prior,"--q",".08",
           "--modes",str(n),"--lam",str(v),"--tol",str(tol)]
        if tangent is not None:a+=["--tangent",tangent]
        if freeze is not None:a+=["--freeze",freeze]
        rc=subprocess.run(a).returncode
        if rc==22:raise RuntimeError("Original tangent implementation exception")
        if rc or not (dest/"accepted-ready").is_file():return None
        if tangent is not None:
            for file in ("tangent.npz","tangent.json"):shutil.copy2(tangent/file,dest/file)
        (dest/"predictor-ready").write_text("saved\n")
        r=json.loads((dest/"summary.json").read_text())
        print(json.dumps(dict(event="accepted_original_tangent",lam=v,step=serial,modes=n,metric=r["audit"]["metric_l1"],
             gap=r["axis_support_gap"],rms=r["rms"],peak=r["peak"],source=r["raw_sha256"])),flush=True)
        return dest
    base_m=m
    for n in (base_m,base_m+2,base_m+4,base_m+6):
        if n!=m:
            got=advance(lam,n)
            if got is None:continue
            prior=got;m=n
        stride=.02
        while lam<1. and serial<68:
            h=json.loads((prior/"summary.json").read_text())["raw_sha256"]
            folder=o.out/("tangent-"+h[:14])
            if not (folder/"tangent.npz").is_file():
                subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("broad_true_tangent.py")),
                                "--source",o.source,"--seed",prior,"--out",folder],check=True)
            v=min(1.,lam+stride)
            got=advance(v,m,folder)
            if got is None:
                stride/=2
                if stride<.0007:break
            else:
                prior=got;lam=v;stride=min(.13,1.7*stride)
        if lam==1:break
    if lam!=1:raise RuntimeError("Original finite tangent continuation stopped at "+str(lam))
    frozen=prior
    for n in sorted(set((m,m+2,min(24,m+6)))):
        out=advance(1.,n,freeze=frozen,tol=2e-7)
        if out is None:raise RuntimeError("Frozen metric refinement stopped")
        prior=out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","out"):p.add_argument("--"+key,required=True,type=Path)
    for key in ("restart","seed","tangent","freeze"):p.add_argument("--"+key,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--q",type=float);p.add_argument("--modes",type=int)
    p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args();a.variant="r052";a.previous=None
    try:
        if a.restart is None:branch(a)
        else:
            if a.tangent is None:broad_transport.install(a)
            else:predictor(a)
            step(a,disk=broad.DISK,port_provider=partial(disk_port,broad.DISK),profile=PlateauTurns,control=(2.7,2.35),
                 profile_source=broad.PROFILE,core_builder=broad.install,gap_target=broad.target,keep_reference=True)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
