"""Continue the actual broad R=.52 fields by measured secants and verified angular transfers."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys

import broad_protected as broad
from broad_transport import install as install_warm
from plateau_profile import PlateauTurns
from steep_joint import disk_port,step

def summary(path):return json.loads((path/"summary.json").read_text())

def branch(o):
    o.out.mkdir(parents=True,exist_ok=False)
    packets=[v for v in (o.seed,o.second,o.third) if v is not None]
    entries=sorted(((p,summary(p)) for p in packets),key=lambda a:(a[1]["protection_homotopy"],a[1]["modes"]))
    prior,meta=entries[-1];m=meta["modes"];lam=meta["protection_homotopy"]
    parent=None;serial=0
    for p,r in entries[:-1]:
        if r["modes"]==m and r["protection_homotopy"]<lam:parent=p
    def attempt(v,n,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=o.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",o.source,"--out",dest,"--restart",prior,
             "--q",".08","--lam",str(v),"--modes",str(n),"--tol",str(tol)]
        if parent is not None and summary(parent)["modes"]==n:cmd+=["--previous",parent]
        if freeze is not None:cmd+=["--freeze",freeze]
        r=subprocess.run(cmd).returncode
        if r==22:raise RuntimeError("The verified warm or its physical owner has an implementation exception")
        if r or not (dest/"accepted-ready").is_file():return None
        data=summary(dest)
        if not data["solver_success"] or data["cap_metric_sha256"]!=broad.DISK.sha256 or data["protection_homotopy"]!=v:
            raise ValueError("Different full state after continuation")
        print(json.dumps(dict(event="accepted_broad_transport",step=serial,lam=v,m=n,gap=data["axis_support_gap"],
            rms=data["rms"],metric=data["audit"]["metric_l1"],peak=data["peak"],raw=data["raw_sha256"])),flush=True)
        return dest
    ending=[.36,.45,.55,.65,.75,.85,.94,1.]
    original_m=m;starting=prior
    for newm in (m+2,m+4,m+6,min(24,m+10)):
        if newm!=m:
            inc=attempt(lam,newm)
            if inc is None and m==original_m:
                for fallback,row in reversed(entries[:-1]):
                    if row["modes"]!=original_m:continue
                    prior=fallback;lam=row["protection_homotopy"];parent=None
                    inc=attempt(lam,newm)
                    if inc is not None:break
                if inc is None:
                    prior=starting;lam=summary(prior)["protection_homotopy"]
            if inc is None:continue
            prior=inc;m=newm;parent=None
        targets=sorted(set([min(1.,lam+.007),min(1.,lam+.023)]+[t for t in ending if t>lam+1e-12]))
        while targets and serial<68:
            v=targets.pop(0);got=attempt(v,m)
            if got is None:
                if v-lam<.0018:break
                targets[:0]=[(v+lam)/2,v]
            else:parent,prior,lam=prior,got,v
        if lam==1:break
    if lam!=1:raise RuntimeError("Physical continuation stopped at "+str(lam))
    frozen=prior
    for n in sorted(set((m,m+2,min(24,m+6)))):
        got=attempt(1.,n,frozen,2e-7)
        if got is None:raise RuntimeError("Frozen metric refinement stopped")
        prior=got

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","out"):p.add_argument("--"+key,type=Path,required=True)
    for key in ("seed","second","third","restart","previous","freeze"):p.add_argument("--"+key,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--q",type=float);p.add_argument("--modes",type=int)
    p.add_argument("--tol",type=float,default=4e-6);o=p.parse_args();o.variant="r052"
    try:
        if o.restart is None:branch(o)
        else:
            install_warm(o)
            step(o,disk=broad.DISK,port_provider=partial(disk_port,broad.DISK),profile=PlateauTurns,control=(2.7,2.35),
                 profile_source=broad.PROFILE,core_builder=broad.install,gap_target=broad.target,keep_reference=True)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
