"""Correct genuine whole-BVP predictions while three independent shoulder and core controls move."""
import argparse
from functools import partial
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
import broad_protected as broad
import broad_transport as warm
from plateau_profile import PlateauTurns
from solve import digest,write
from steep_joint import disk_port,step

def meta(path):return json.loads((path/"summary.json").read_text())

def install_direction(a):
    import solve as solver
    def initial(cls,port,obj,prior):
        r,x,y,pp,sc,ss,poly=warm.read(prior)
        with np.load(a.direction/"physical-directions.npz",allow_pickle=False) as f:
            if f["source"].item()!=r["raw_sha256"] or not np.array_equal(f["x"],x):
                raise ValueError("The physical tangent and actual spatial state are different")
            l=f["lam"].item();g,eta,width=f["controls"]
            if (r["support_gap_lambda_derivative"]!=eta or r.get("broad_outer_transition",.65)!=width):
                raise ValueError("The genuine material control directions came from a different core")
            du=((a.lam-l)*f["lambda"]+(a.angle-g)*f["angle"]
                +(a.growth-eta)*f["gap_rate"]+(a.width-width)*f["transition"])
        if obj.M!=r["modes"] or r["intermediate_cone_angle"]!=g or abs(obj.cfg["delta"]-r["reference_peak"])>2e-15:
            raise ValueError("The finite continuation tangent changed its parameterization")
        dy=du[:y.size].reshape(y.shape,order="F");dp=du[y.size:].copy();dp[1:]*=sc/obj.pscale[:len(dp)-1]
        base=warm.direct_parameters(obj,r,pp,sc);trials=[];best=None
        for alpha in (1.,.7,.4,0.):
            p=base+alpha*dp;v=y+alpha*dy
            try:
                inlet=obj.initial(p);flow=obj.flow(p[0]);s=obj.chart(x,p[0])[0]
                v=v+(inlet-v[:,0])[:,None]*warm.taper(flow,s)
                score,gates=warm.merit(obj,x,v,p)
                trials.append(dict(alpha=alpha,**gates))
                if best is None or score<best[0]:best=(score,v,p,alpha)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
                trials.append(dict(alpha=alpha,error=str(e)[:240]))
        if best is None:raise FloatingPointError("The full two-direction physical predictor left the original domain")
        _,v,p,alpha=best;obj.initial(p)
        info=dict(source=r["raw_sha256"],direction_sha=digest(a.direction/"physical-directions.npz"),delta_lambda=a.lam-l,
                  delta_angle=a.angle-g,delta_gap_rate=a.growth-eta,delta_transition=a.width-width,choice=alpha,original_function_trials=trials)
        write(a.out/"warm-readback.json",info);print(json.dumps({"two_control_predictor":info}),flush=True)
        return x,v,p
    solver.warm=initial

def stage(a):
    broad.GROWTH,broad.TRANSITION=a.growth,a.width
    prior=meta(a.restart)
    if "complement_core_anchor" in prior:
        from broad_complement_basis import install as use_material_anchor
        use_material_anchor(prior["complement_core_anchor"])
    class ActualTurns(PlateauTurns):intermediate_angle=a.angle
    if a.freeze is not None and (meta(a.freeze)["intermediate_cone_angle"]!=a.angle or
        meta(a.freeze)["support_gap_lambda_derivative"]!=a.growth or meta(a.freeze).get("broad_outer_transition",.65)!=a.width):
        raise ValueError("An angular refinement changed the frozen physical meridian")
    if a.direction is None:warm.install(a)
    else:install_direction(a)
    step(a,disk=broad.DISK,port_provider=partial(disk_port,broad.DISK),profile=ActualTurns,control=(2.7,2.35),
         profile_source=broad.PROFILE,core_builder=broad.install,gap_target=broad.target,keep_reference=True)

def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial
    current=meta(prior);lam=current["protection_homotopy"];angle=current["intermediate_cone_angle"]
    if current["config_sha256"]!=broad.DISK.sha256 or current["material_halfwidth"]!=broad.HALFWIDTH or not current["solver_success"]:
        raise ValueError("Require the genuine broad R=.52 W=.30 seed")
    growth=current["support_gap_lambda_derivative"];width=current.get("broad_outer_transition",.65)
    m=current["modes"];serial=0
    def attempt(v,g,eta,b,n,source=None,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;out=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",out,"--restart",prior,"--q",".08",
             "--lam",repr(v),"--angle",repr(g),"--growth",repr(eta),"--width",repr(b),"--modes",str(n),"--tol",str(tol)]
        if source is not None:cmd+=["--direction",source]
        if freeze is not None:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Recovered BVP or physical direction implementation exception")
        if rc or not (out/"accepted-ready").is_file():return None
        row=meta(out)
        if row["protection_homotopy"]!=v or row["intermediate_cone_angle"]!=g or row["cap_metric_sha256"]!=broad.DISK.sha256 or row["support_gap_lambda_derivative"]!=eta or row["broad_outer_transition"]!=b:
            raise ValueError("Another physical metric was returned")
        if source is not None:
            for file in ("physical-directions.json","physical-directions.npz"):shutil.copy2(source/file,out/file)
        (out/"controlled-ready").write_text(row["raw_sha256"]+"\n")
        print(json.dumps(dict(event="true_meridian_control",step=serial,lambda_core=v,physical_angle=g,
            gap_rate=eta,transition=b,modes=n,peak=row["peak"],gap=row["axis_support_gap"],metric=row["audit"]["metric_l1"],
            original_rms=row["rms"],raw=row["raw_sha256"])),flush=True)
        return out
    base_m=m
    for nominal in (m,m+2,m+4,m+6):
        if nominal!=m:
            inc=attempt(lam,angle,growth,width,nominal)
            if inc is None:continue
            prior=inc;m=nominal
        stride=a.initial_step
        while lam<1. and serial<70:
            r=meta(prior)
            initial_dir=json.loads((a.probe/"physical-directions.json").read_text())
            if initial_dir["seed"]==r["raw_sha256"]:source=a.probe;direction=initial_dir
            else:
                source=a.out/("direction-"+r["raw_sha256"][:14])
                if not (source/"physical-directions.json").is_file():
                    first=source/"primary"
                    subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("broad_angle_response.py")),
                                   "--source",a.source,"--seed",prior,"--out",first],check=True)
                    subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("broad_material_rates.py")),
                                   "--source",a.source,"--seed",prior,"--out",source,"--family","core","--directions",first],check=True)
                    (source/"direction-ready").write_text(r["raw_sha256"]+"\n")
                direction=json.loads((source/"physical-directions.json").read_text())
            v=min(1.,lam+stride)
            slopes=np.array(direction["fit"]["all"]["slope"])
            g,eta,b=(np.array([angle,growth,width])+slopes*(v-lam)).tolist()
            if not -math.atan(1/broad.DISK.slope)<g<0:raise ValueError("True intermediate cone leaves the ordered physical angle domain")
            out=attempt(v,g,eta,b,m,source)
            if out is None:
                stride/=2
                if stride<.0008:break
            else:
                prior=out;lam=v;angle=g;growth=eta;width=b;stride=min(.12,1.55*stride)
        if lam==1:break
    if lam!=1:raise RuntimeError("Steered full physical core stopped at "+str(lam))
    frozen=prior
    for n in sorted(set((m,m+2,min(24,m+6)))):
        out=attempt(1.,angle,growth,width,n,freeze=frozen,tol=2e-7)
        if out is None:raise RuntimeError("Frozen full protected metric refinement stopped")
        prior=out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out"):p.add_argument("--"+k,required=True,type=Path)
    for k in ("initial","probe","direction","restart","freeze"):p.add_argument("--"+k,type=Path)
    p.add_argument("--initial-step",type=float,default=.05)
    p.add_argument("--growth",type=float);p.add_argument("--width",type=float)
    p.add_argument("--lam",type=float);p.add_argument("--angle",type=float);p.add_argument("--q",type=float)
    p.add_argument("--modes",type=int);p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args()
    a.previous=None;a.variant="r052"
    try:(stage if a.restart is not None else branch)(a)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
