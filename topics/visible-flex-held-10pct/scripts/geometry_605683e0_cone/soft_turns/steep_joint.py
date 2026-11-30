"""True nonlinear protected-shoulder continuation ending on the fixed W=.20 regular metric."""
import argparse
from functools import lru_cache
import json
import math
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import material_complement
import turn_profile
from exact_protected_inlet import adapter
from protected_profile import ProtectedTurns
from regular_joint import solve_step
from regular_cap_factory import FIXED_W020
from solve import HERE,digest

VARIANTS={"compact":(2.70,2.35),"mild":(2.55,2.05)}

@lru_cache(maxsize=4)
def disk_port(disk):
    modes=list(range(2,49,2));D=disk.linear_slopes(len(modes))
    p=dict(full_config_sha256=disk.sha256,modes=modes,D=D,r=disk.radius,w=disk.slope)
    cut=dict(radius=disk.radius,backgroundSlope=disk.slope,backgroundSecond=0.,E=1+disk.slope**2,Ep=0.,
             _prefix_bridge={"kind":turn_profile.KIND})
    return dict(cut=cut,parameters=p,modes=modes,linearSlope=D),disk.config_path

def port():
    if FIXED_W020.slope!=.20 or FIXED_W020.radius!=.295:raise ValueError("Different physical rim")
    return disk_port(FIXED_W020)

def linear_peak(control,profile=ProtectedTurns,port_provider=port):
    data,_=port_provider();D=data["linearSlope"][0]
    def end(beta):
        curve=profile(beta,data["cut"],control);v=np.array([1.,0.])
        for a,b in zip(curve.breaks[:-1],curve.breaks[1:]):
            def rhs(s,y):
                r,rp,_=curve.profile([s]);rp=float(rp[0]);zp=math.sqrt(1.-rp*rp)
                dp=(-3*rp*y[0]-4*zp*y[1])/float(r[0])
                return [dp,-rp*dp/zp]
            ans=solve_ivp(rhs,(a,b),v,method="DOP853",rtol=2e-10,atol=1e-12)
            if not ans.success:raise ArithmeticError(ans.message)
            v=ans.y[:,-1]
        rp=-1/math.sqrt(data["cut"]["E"])
        return rhs(curve.end,v)[1]-rp*D*v[1]
    return brentq(end,.48,.56,xtol=2e-12)

def step(a,disk=FIXED_W020,port_provider=port,profile=ProtectedTurns,control=None,profile_source=None,core_builder=None,gap_target=None,keep_reference=False):
    control=VARIANTS[a.variant] if control is None else control
    turn_profile.Turns=profile
    if a.restart:
        prev=json.loads((a.restart/"summary.json").read_text())
        if not prev["solver_success"] or prev["config_sha256"]!=disk.sha256 or prev["cap_metric_sha256"]!=disk.sha256 or tuple(prev["turn_caps"])!=control:
            raise ValueError("The restart is not a complete return of this regular-disk metric")
        if profile_source is not None and prev.get("physical_shoulder_sha256")!=digest(profile_source):
            raise ValueError("Different complete material meridian in the precursor")
        beta=prev["reference_peak"] if keep_reference and not a.freeze else prev["peak"]
    else:beta=linear_peak(control,profile,port_provider)
    opt=SimpleNamespace(source=a.source,out=a.out,restart=a.restart,freeze=a.freeze,linear_peak=beta,q=a.q,
        modes=a.modes,turn_caps=control,cap_modes=max(24,2*a.modes),radial=max(12,a.modes),tol=a.tol,max_nodes=3600)
    level=min(1.,2*a.lam)
    connect=(adapter(a.lam,level,control,material_complement.material_complement) if core_builder is None
             else core_builder(a.lam,level,control))
    def install(obj):
        connect(obj);old=obj.physical_core_statistics
        def statistics():
            r=old();c=obj._core;gap=r["axis_support_gap"]
            goal=2*obj.support_amplitude if gap_target is None else gap_target(obj.support_amplitude,a.lam)
            if abs(gap-goal)>2e-11:raise ValueError("Signed Cartesian support gap differs")
            r.update(material_complement_gauge=True,tent_control=float(getattr(c,"tent_control",0.)),
                     tent_gap_derivative=float(getattr(c,"tent_derivative",0.)),physical_gap_control=goal,
                     actual_primary_role="half true physical support gap",tent_source_sha256=digest(material_complement.__file__),
                     shoulder_disk_joint_sha256=digest(__file__),background_terminal_radial_speed=-1/math.sqrt(1+disk.slope**2),
                     background_terminal_frenet_margin=disk.slope**2/(1+disk.slope**2))
            if gap_target is not None:
                r.update(actual_primary_role="raw support parameter with explicitly prescribed physical gap",
                         gap_target_source_sha256=digest(sys.modules[gap_target.__module__].__file__))
            if profile_source is not None:
                path=obj.flow(obj._core_key[0] if obj.fixed else obj._flow_key).actual_turns
                r.update(physical_shoulder_kind=path.family,physical_shoulder_sha256=digest(profile_source),
                         intermediate_cone_angle=path.intermediate_angle,intermediate_cone_length=path.intermediate_duration,
                         final_cone_length=path.final_duration)
            return r
        obj.physical_core_statistics=statistics
    solve_step(opt,install,design=a.freeze is None,disk=disk,port_provider=port_provider)

def run(a,disk=FIXED_W020,entry=__file__):
    a.out.mkdir(parents=True,exist_ok=False);prior=None;serial=0
    def advance(q,m,lam,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",entry,"--source",a.source,"--out",dest,"--variant",a.variant,
             "--q",str(q),"--modes",str(m),"--lam",str(lam),"--tol",str(tol)]
        if prior is not None:cmd+=["--restart",prior]
        if freeze is not None:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Implementation exception before the physics return")
        if rc or not (dest/"accepted-ready").is_file():return None
        r=json.loads((dest/"summary.json").read_text())
        if not r["solver_success"] or r["config_sha256"]!=disk.sha256 or r["cap_metric_sha256"]!=disk.sha256:
            raise ValueError("Different metric at accepted return")
        print(json.dumps(dict(event="actual_protected_material_disk",physical_slope=disk.slope,physical_radius=disk.radius,step=serial,q=q,M=m,lam=lam,peak=r["peak"],
             target_material_curvature=r["target_curvature"],actual_gap=r["axis_support_gap"],complement=r["tent_control"],
             gain=r["tent_gap_derivative"],metric=r["audit"]["metric_l1"],nodes=r["nodes"],rms=r["rms"],
             c2=r["measured_full_inlet_jet"],arc_error=r["core_arc_curvature_residual"],state=r["raw_sha256"])),flush=True)
        return dest
    for q,m in ((.025,4),(.045,6),(.065,8),(.08,8)):
        result=advance(q,m,0.)
        if result is None:raise RuntimeError("Fresh regular-disk shoulder stopped before its amplitude seed")
        prior=result
    lam=0.;m=8
    for resolution in (8,10,12,14,18):
        if resolution!=m:
            got=advance(.08,resolution,lam)
            if got is None:continue
            prior=got;m=resolution
        queue=[x for x in (.025,.07,.14,.25,.4,.55,.7,.85,1.) if x>lam+1e-12]
        while queue and serial<65:
            v=queue.pop(0);got=advance(.08,m,v)
            if got is not None:prior=got;lam=v
            elif v-lam>.003:queue[:0]=[(lam+v)/2,v]
            else:break
        if lam==1:break
    if lam!=1:raise RuntimeError("Complete protected arc not attained; last lambda="+str(lam))
    freeze=prior
    for n in sorted(set([m,m+2,m+4,min(24,m+8)])):
        got=advance(.08,n,1.,freeze,2e-7)
        if got is None:raise RuntimeError("The frozen regular-disk metric failed its refinement")
        prior=got

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","out"):p.add_argument("--"+name,required=True,type=Path)
    for name in ("restart","freeze"):p.add_argument("--"+name,type=Path)
    p.add_argument("--variant",required=True,choices=tuple(VARIANTS))
    p.add_argument("--q",type=float);p.add_argument("--modes",type=int);p.add_argument("--lam",type=float)
    p.add_argument("--tol",type=float,default=4e-6);args=p.parse_args()
    try:(run if args.lam is None else step)(args)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
