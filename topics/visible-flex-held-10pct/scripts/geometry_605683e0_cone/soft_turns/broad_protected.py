"""Broad exact circular material window with its prescribed gap on the true R=.52,W=.30 disk."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys
from types import MethodType

import numpy as np

from exact_protected_inlet import adapter
from material_complement import compensate
from physical_gap_protected import get_cell,replace_cell
from protected_joint import provider
from regular_joint import CAP
from regular_cap_factory import FIXED_R052_W030 as DISK
from plateau_profile import PlateauTurns
from steep_joint import disk_port,step

K=.72
HALFWIDTH=.83
TRANSITION=.65
ETA=.16
GROWTH=.18
PROFILE=Path(__file__).with_name("plateau_profile.py")

def target(q,lam):
    return 2*q+GROWTH*lam

def core_control(obj,fixed_gap=None):
    native=obj.initial.__func__;factory=get_cell(native,"PlanarSupportCore")
    lam=factory.flattening_settings["homotopy"]
    def core(q,corrections=(),base_mode=2):
        if base_mode!=2:raise ValueError("Twofold material curve required")
        a=np.asarray(corrections,float)
        # h(0)-h(pi/2)=2 sum of the odd-indexed support coefficients.
        # This makes the new control reduce to precisely the seed's old true-gap gauge at lambda=0.
        raw=float(q-np.sum(a[1::2]))
        if raw<0.:raise FloatingPointError("The raw support trial left the source nonnegative-amplitude domain")
        c=factory(raw,a,base_mode)
        physical=c._phase_fields
        def covariant(t):
            f=physical(t)
            for name in ("phi_p","kappa_p"):
                f[name][2::2]-=f[name][0]
            return f
        c._phase_fields=covariant
        return compensate(c,target(q,lam),ETA,GROWTH) if fixed_gap is None else compensate(c,fixed_gap,ETA,0.,0.)
    obj.initial=MethodType(replace_cell(native,"PlanarSupportCore",core),obj)

def install(lam,level,control,fixed_gap=None):
    factory=partial(provider,halfwidth=HALFWIDTH,transition=TRANSITION,curvature=K)
    material=core_control if fixed_gap is None else partial(core_control,fixed_gap=float(fixed_gap))
    setup=adapter(lam,level,control,material,factory)
    def attach(obj):
        setup(obj);prior=obj.physical_core_statistics
        def measure():
            row=prior();c=obj._core
            if hasattr(c,"local_material_anchor"):
                row.update(complement_core_anchor=c.local_material_anchor,complement_core_coordinates=c.local_material_coefficients.tolist(),
                           complement_window_fraction=.22,complement_source_sha256=__import__("solve").digest(Path(__file__).with_name("broad_complement_basis.py")))
            row.update(broad_outer_transition=TRANSITION,material_tent_transition=ETA,support_gap_lambda_derivative=GROWTH,
                       support_gap_q_derivative=2.,tent_control_lambda_derivative=c.tent_lambda_derivative)
            if fixed_gap is not None:
                row.update(frozen_core_gap=float(fixed_gap),support_gap_q_derivative=0.,actual_gap_lambda_derivative=0.)
            if lam==1 and (row["material_halfwidth"]!=HALFWIDTH or row["target_curvature"]!=K or row["core_arc_curvature_residual"]>1e-11):
                raise ValueError("The accurate broad protected arc failed its independent return")
            return row
        obj.physical_core_statistics=measure
    return attach


def continue_field(o):
    seed=o.initial;raw=json.loads((seed/"summary.json").read_text())
    if (not raw["solver_success"] or raw["protection_homotopy"]!=0. or raw["requested_q"]!=.08
        or raw["config_sha256"]!=DISK.sha256 or raw["physical_shoulder_kind"]!=PlateauTurns.family):
        raise ValueError("An accepted unflattened R=.52 plateau field at physical gap .16 is required")
    o.out.mkdir(parents=True,exist_ok=False);prior=seed;serial=0;last=0.;m=raw["modes"]
    def attempt(point,modes,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=o.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",o.source,"--out",dest,"--restart",prior,"--q",".08",
             "--modes",str(modes),"--lam",str(point),"--tol",str(tol)]
        if freeze:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Broad physical core implementation exception")
        if rc or not (dest/"accepted-ready").is_file():return None
        r=json.loads((dest/"summary.json").read_text())
        if not r["solver_success"] or r["cap_metric_sha256"]!=DISK.sha256 or r["material_halfwidth"]!=HALFWIDTH:
            raise ValueError("Different broad material configuration")
        print(json.dumps(dict(event="actual_broad_material",step=serial,lam=point,M=modes,raw=r["raw_sha256"],
             peak=r["peak"],gain=r["tent_gap_derivative"],complement=r["tent_control"],d_control_dlambda=r["tent_control_lambda_derivative"],
             physical_gap=r["axis_support_gap"],rms=r["rms"],inlet=r["measured_full_inlet_jet"],
             metric=r["audit"]["metric_l1"],arc_error=r["core_arc_curvature_residual"])),flush=True)
        return dest
    for end,desired in ((.16,8),(.4,10),(.66,12),(.86,14),(1.,16)):
        if desired>m:
            shift=attempt(last,desired)
            if shift is not None:prior=shift;m=desired
        goals=[x for x in (.025,.07,.12,.16,.23,.32,.4,.5,.58,.66,.76,.86,.93,1.) if last<x<=end]
        while goals and serial<75:
            v=goals.pop(0);out=attempt(v,m)
            if out is not None:prior=out;last=v
            elif v-last>.0015:goals[:0]=[(last+v)/2,v]
            else:break
        if last==1.:break
    if last!=1.:raise RuntimeError("Broad physical protected input stopped at lambda="+str(last))
    freeze=prior
    for n,tol in ((m,2e-7),(m+2,2e-7),(m+4,1e-7),(24,5e-8)):
        if n<m:continue
        got=attempt(1.,n,freeze,tol)
        if got is None:raise RuntimeError("Fixed complete broad physical meridian refinement stopped")
        prior=got

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","out"):p.add_argument("--"+name,type=Path,required=True)
    for name in ("initial","restart","freeze"):p.add_argument("--"+name,type=Path)
    p.add_argument("--q",type=float);p.add_argument("--modes",type=int);p.add_argument("--lam",type=float)
    p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args();a.variant="r052"
    try:
        if a.lam is None:continue_field(a)
        else:step(a,disk=DISK,port_provider=partial(disk_port,DISK),profile=PlateauTurns,
                  control=(2.7,2.35),profile_source=PROFILE,core_builder=install,gap_target=target)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
