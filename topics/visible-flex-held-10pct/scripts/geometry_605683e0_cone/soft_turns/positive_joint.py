"""Design and freeze a low-curvature shoulder with the real R138 material core and nonlinear disk."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import turn_profile
from protected_profile import ProtectedTurns
from protected_joint import provider
from regular_joint import solve_step
from solve import HERE, digest

KIND="R138-protected-positive-turn-v1"
PARAMS={"mild":(2.55,2.05,.5194770500189617),"compact":(2.7,2.35,.5417839959827239)}
def stats_adapter(lam,controls,core_provider=provider):
    if not 0<=lam<=1:raise ValueError("Invalid material homotopy")
    attach=core_provider(lam)
    def install(obj):
        attach(obj)
        original=obj.physical_core_statistics
        def stats():
            data=original()
            path=obj.flow(obj._core_key[0] if obj.fixed else obj._flow_key).actual_turns
            data.update(physical_shoulder_kind=KIND,physical_shoulder_sha256=digest(HERE/"protected_profile.py"),
                first_curvature_budget=controls[0],down_curvature_budget=controls[1],
                protected_turn_end_angle=path.end_tau,protected_turn_length=path.protect_duration,
                characteristic_loss_lower=path.protect_loss_floor)
            return data
        obj.physical_core_statistics=stats
    return install


def step(a):
    import numpy as np
    turn_profile.Turns=ProtectedTurns
    up,down,peak=PARAMS[a.variant]
    prior=None
    if a.restart:
        prior=json.loads((a.restart/"summary.json").read_text())
        if not prior["solver_success"] or prior["physical_shoulder_kind"]!=KIND or prior["physical_shoulder_sha256"]!=digest(HERE/"protected_profile.py") or list(prior["turn_caps"])!=[up,down]:
            raise ValueError("Warm field does not belong to this actual protected shoulder design")
        peak=prior["peak"]
    if a.freeze and not prior:raise ValueError("A frozen physical design requires a genuine seed")
    arg=SimpleNamespace(source=a.source,out=a.out,freeze=a.freeze,restart=a.restart,q=a.q,modes=a.modes,
                         cap_modes=max(24,2*a.modes),radial=max(12,a.modes),tol=a.tol,
                         max_nodes=3200,turn_caps=[up,down],linear_peak=peak)
    solve_step(arg,stats_adapter(a.homotopy,(up,down)),design=a.freeze is None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ["source","out"]:p.add_argument("--"+key,type=Path,required=True)
    for key in ["restart","freeze"]:p.add_argument("--"+key,type=Path)
    p.add_argument("--variant",choices=tuple(PARAMS),required=True)
    p.add_argument("--homotopy",type=float);p.add_argument("--modes",type=int)
    p.add_argument("--q",type=float);p.add_argument("--tol",type=float,default=4e-6)
    a=p.parse_args()
    if a.homotopy is not None:step(a);return
    a.out.mkdir(parents=True,exist_ok=False)
    old=None;serial=0
    def attempt(q,m,lam,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",dest,"--variant",a.variant,
             "--q",str(q),"--modes",str(m),"--homotopy",str(lam),"--tol",str(tol)]
        if old is not None:cmd+=["--restart",old]
        if freeze is not None:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc or not (dest/"accepted-ready").exists():return None
        row=json.loads((dest/"summary.json").read_text())
        if not row["solver_success"] or row["protection_homotopy"]!=lam:raise ValueError("Missing original nonlinear boundary acceptance")
        print(json.dumps(dict(event="actual_protected_profile",stage=serial,homotopy=lam,q=row["actual_primary"],M=m,
                              peak=row["peak"],true_gap=row["axis_support_gap"],chi_floor=row["characteristic_loss_lower"],
                              arc_error=row["core_arc_curvature_residual"],metric=row["audit"]["metric_l1"])),flush=True)
        return dest
    for q,m in ((.025,4),(.045,6),(.065,8),(.08,8)):
        old=attempt(q,m,0)
        if old is None:raise RuntimeError("New protected shoulder failed on the initial actual-disk branch")
    lam=0.;targets=[.01,.03,.07,.14,.25,.4,.55,.7,.85,1.]
    while targets and serial<35:
        target=targets.pop(0)
        got=attempt(.08,8,target)
        if got is None:
            if target-lam<.002:raise RuntimeError("No protected design return from "+str(lam))
            targets[:0]=[(lam+target)/2,target]
        else:old=got;lam=target
    if lam!=1:raise RuntimeError("New physical shoulder reached only partial protection")
    freeze=old
    for m,tol in ((8,2e-7),(10,2e-7),(12,1e-7),(16,1e-7),(20,4e-8),(24,2e-8)):
        got=attempt(.08,m,1.,freeze,tol)
        if got is None:raise RuntimeError("Stopped during fixed full-protection refinement")
        old=got

if __name__=="__main__":main()
