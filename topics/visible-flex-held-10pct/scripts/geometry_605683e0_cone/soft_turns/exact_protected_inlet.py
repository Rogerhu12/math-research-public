"""Retain the complete true material inlet and its two jets in the actual protected-turn shoulder BVP."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

import numpy as np

import turn_profile
from positive_joint import KIND, PARAMS, stats_adapter
from protected_profile import ProtectedTurns
from regular_joint import solve_step
from solve import HERE, digest


SUPPORT=HERE.parents[1]/"resume_m3"
LIB=SUPPORT/"round_raw_lib"
sys.path[:0]=[str(LIB),str(SUPPORT),str(HERE.parents[1]/"resume_transfer")]
from material_flattened_support_core import parameter_jets
from synchronous_core_lift import derived_sources

def make_lift(obj,level):
    if not 0<level<=1:raise ValueError("Invalid fixed reference lift multiplier")
    source=derived_sources();mods={}
    for name,body in source.items():
        mod=ModuleType("twofold_complete_"+name)
        mod.__file__=str(LIB/name)+".py"
        mod.__dict__["LIFT_STRENGTH"]=level
        exec(compile(body,mod.__file__,"exec"),mod.__dict__)
        mods[name]=mod
    # Use the true material-support parameter jets; the default imported Jacobian is for another core family.
    mods["parameter_jacobian"].parameter_jets=parameter_jets
    native=obj.initial.__func__
    del obj.initial
    base=type("TwofoldProtectedInlet",(type(obj),),{"initial":native})
    window=(.5,.9)
    lifted=mods["lift"].install_core_lift(type(obj.flow(0.)),base,window=window)
    mods["parameter_jacobian"].install(lifted,window=window)
    obj.__class__=lifted

def adapter(lam,level,controls,inlet_transform=None,core_provider=None):
    attach=stats_adapter(lam,controls) if core_provider is None else stats_adapter(lam,controls,core_provider)
    def install(obj):
        attach(obj)
        if inlet_transform is not None:inlet_transform(obj)
        if level>0:make_lift(obj,level)
        original=obj.physical_core_statistics
        def stats():
            flow=obj.fixed_flow if obj.fixed else obj._flow
            n=max(2048,128*obj.M)
            B,B1,B2=flow.basis(n);g=flow.geo(np.array([0.]),n)
            ang=flow.angular(n);zz=obj._core.evaluate(ang[1])
            data=[]
            for name,b,target in (("pos",B,zz["F"]),("p1",B1,zz["Ft"]*ang[2][:,None]),
                                  ("p2",B2,zz["Ftt"]*ang[2][:,None]**2+zz["Ft"]*ang[3][:,None])):
                got=g[name][0]+obj.q*flow.values(obj._initial[:,None],b)[0]
                data.append(float(np.max(np.linalg.norm(got-target,axis=1))))
            obj._inlet_metrics.update(position=data[0],first=data[1],second=data[2])
            out=original()
            if level==1 and max(data)>5e-11:raise ValueError("Full independent inlet two-jet differs from exact material core")
            out.update(true_inlet_lift=level,inlet_theta_samples=n,measured_full_inlet_jet=data,
                       lift_base_sha256=digest(LIB/"exact_core_lift.py"),lift_control_sha256=digest(LIB/"analytic_adaptive_core_jac.py"),
                       inlet_builder_sha256=digest(__file__),lift_window=list((.5,.9)))
            return out
        obj.physical_core_statistics=stats
    return install

def solve(a):
    raw=json.loads((a.restart/"summary.json").read_text())
    if not raw["solver_success"] or raw["physical_shoulder_kind"]!=KIND or raw["physical_shoulder_sha256"]!=digest(HERE/"protected_profile.py"):
        raise ValueError("Require the accepted actual protected-turn field")
    control=list(raw["turn_caps"]);turn_profile.Turns=ProtectedTurns
    m=a.modes or raw["modes"];q=raw["requested_q"]
    o=SimpleNamespace(source=a.source,out=a.out,freeze=a.freeze,restart=a.restart,modes=m,q=q,
                      cap_modes=max(24,2*m),radial=max(12,m),tol=a.tol,max_nodes=3600,turn_caps=control,linear_peak=raw["peak"])
    solve_step(o,adapter(a.lam,a.lift,control),design=a.freeze is None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ["source","out"]:p.add_argument("--"+key,type=Path,required=True)
    for key in ["initial","restart","freeze"]:p.add_argument("--"+key,type=Path)
    for key in ["lift","lam"]:p.add_argument("--"+key,type=float)
    p.add_argument("--modes",type=int);p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args()
    if a.restart:solve(a);return
    a.out.mkdir(parents=True,exist_ok=False)
    prior=a.initial;raw=json.loads((prior/"summary.json").read_text())
    lam=raw["protection_homotopy"];mu=raw.get("true_inlet_lift",0.);serial=0
    def attempt(newlam,newmu,m,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",dest,"--restart",prior,"--modes",str(m),
             "--lam",str(newlam),"--lift",str(newmu),"--tol",str(tol)]
        if freeze:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Inlet implementation exception; see original traceback")
        if rc or not (dest/"accepted-ready").exists():return None
        row=json.loads((dest/"summary.json").read_text())
        print(json.dumps(dict(event="actual_untruncated_core",step=serial,lambda_core=newlam,reference_lift=newmu,modes=m,
                              readback=row["measured_full_inlet_jet"],peak=row["peak"],metric=row["audit"]["metric_l1"],
                              arc_error=row["core_arc_curvature_residual"],q_control=row["actual_primary"])),flush=True)
        return dest
    m=raw["modes"]
    for dimension,initial,targets in (("lifting",mu,[.05,.17,.4,.7,1.]),("protection",lam,[.15,.25,.40,.55,.70,.85,1.])):
        at=initial;queue=[x for x in targets if x>at+1e-10]
        while queue and serial<38:
            target=queue.pop(0)
            nl,nm=(lam,target) if dimension=="lifting" else (target,1.)
            got=attempt(nl,nm,m)
            if got is None:
                if target-at<.001:raise RuntimeError("Stopped during "+dimension+" at "+str(at))
                queue[:0]=[(at+target)/2,target]
            else:prior=got;at=target;mu=nm;lam=nl
        if at!=1:raise RuntimeError("Budget stopped during "+dimension+" at "+str(at))
    freeze=prior
    for level in [m,m+2,m+4,m+8,24]:
        got=attempt(1.,1.,level,freeze,2e-7)
        if got is None:raise RuntimeError("Exact protected core fixed-metric refinement stopped")
        prior=got

if __name__=="__main__":
    try:main()
    except (AttributeError,KeyError,TypeError,ImportError,IndexError):
        import traceback
        traceback.print_exc()
        sys.exit(22)
