#!/usr/bin/env python3
"""Prepare and read the original M24 BVP for the fixed rational double-resonance profile."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"

import numpy as np
from resume_f9f458c8_gauge.accepted import accepted_gauge,digest
from resume_f9f458c8_slow36_cartesian import save
from resume_f9f458c8_slow36_leaves import measure

SCRIPT=Path(__file__).resolve().parent


def prepare(work, reference, field, mixed15=False):
    from resume_f9f458c8_newton import make_model
    field.mkdir()
    gauge=.0002 if mixed15 else .001
    chart,port=(field/name for name in ("chart.json","linear-port.json"))
    for path,expected in ((chart,"dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93"),
                          (port,"55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2")):
        shutil.copyfile(reference/path.name,path)
        if digest(path)!=expected:
            raise ValueError("Original chart or M24 physical cut differs")
    profile=field/("mixed15-profile.json" if mixed15 else "double-resonance-profile.json")
    shutil.copyfile(SCRIPT/"resume_f9f458c8_gauge"/profile.name,profile)
    core=field/"core.json"
    save(core,dict(homotopy=0.,gauge_design=gauge,q_scale=.012))
    options={"source-topic":work/"multistage-source","short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
             "profile":profile,"chart":chart,"port":port,"core-module":SCRIPT/"resume_f9f458c8_gauge/material_support_factory.py",
             "core-config":core,"amplitude":.012,"warp-reference":.012,"modes":24,"angular":768,"audit-angular":1168,
             "nodes":401,"max-nodes":6000,"tol":"2e-7","bc-tol":"1e-7","physical-bc-tol":"2e-9","rhs-block":8}
    args=[a for key,val in options.items() for a in ("--"+key,str(val))]
    save(field/"command.json",dict(command=args))
    model=make_model(args)
    comparison=None
    source_name="geometry_f9f458c8_double_resonant_seed.py"
    if mixed15:
        from geometry_f9f458c8_mixed15_third_seed import mixed15_third_seed
        source_name="geometry_f9f458c8_mixed15_third_seed.py"
        sx,sy,sp,ss,second=mixed15_third_seed(model,order=2)
        second_dir=field/"quadratic-profile-mesh"
        second_dir.mkdir()
        np.savez_compressed(second_dir/"initial.npz",x=sx,y=sy,p=sp,pscale=ss)
        comparison=measure(model,sx,sy,sp,second_dir)
        comparison.update(nodes=len(sx),raw_sha256=digest(second_dir/"initial.npz"),parameters=sp.tolist(),
                          physical_coefficients=second["physical_coefficients"],physical_delta=second["physical_delta"])
        add_peak(model,sx,sy,sp,comparison)
        x,y,p,pscale,detail=mixed15_third_seed(model,order=3,radial_rms_target=1.85e-7,max_nodes=1800)
    else:
        from geometry_f9f458c8_double_resonant_seed import double_resonant_seed
        x,y,p,pscale,detail=double_resonant_seed(model,fraction9=.15,radial_rms_target=1.85e-7,max_nodes=1800)
    from fixed_metric_mode3_bvp import merge_profile_mesh
    base_x=merge_profile_mesh(np.linspace(0.,1.,401),model.chart_breaks)
    ind=np.searchsorted(x,base_x)
    actual=np.asarray(detail["physical_coefficients"])
    if (np.any(ind>=len(x)) or not np.array_equal(x[ind],base_x) or y.shape!=(73,len(x)) or
            p.shape!=(24,) or pscale.shape!=(23,) or not np.array_equal(p[1:]*pscale,actual[1:]) or
            not np.isclose(actual[2],.15*gauge,rtol=5e-15,atol=0.) or detail["physical_G"]!=gauge):
        raise ValueError("The original profile knots or complete physical parameters differ")
    if mixed15 and (not np.array_equal(sx,base_x) or not np.array_equal(ss,pscale) or sp[0]!=p[0]):
        raise ValueError("The quadratic and cubic fields do not share the same profile knots, excursion and units")
    raw=field/"initial.npz"
    np.savez_compressed(raw,x=x,y=y,p=p,pscale=pscale)
    base=field/"initial-profile-mesh"
    base.mkdir()
    np.savez_compressed(base/"initial.npz",x=base_x,y=y[:,ind],p=p,pscale=pscale)
    original=measure(model,base_x,y[:,ind],p,base)
    final=measure(model,x,y,p,field)
    if mixed15:
        add_peak(model,base_x,y[:,ind],p,original)
        add_peak(model,x,y,p,final)
    report=dict(physical_G=gauge,base_profile_sha256=digest(profile),chart_sha256=digest(chart),port_sha256=digest(port),
                seed_source_sha256=digest(SCRIPT/source_name),
                original_profile_nodes=len(base_x),original_profile_raw_sha256=digest(base/"initial.npz"),
                original_profile_mesh=original,refined_nodes=len(x),raw_sha256=digest(raw),refined=final,
                parameters=p.tolist(),pscale=pscale.tolist(),initial_coefficients=actual.tolist(),seed=detail,
                fixed_design_controls=["G"],initial_a9_share=.15,original_newton_calls=0)
    if mixed15:
        report.update(quadratic_on_identical_original_mesh=comparison,
                      cubic_delta_coefficient=-.04519621,linear_resonance_delta=.07297631341)
    save(field/("mixed15-input.json" if mixed15 else "double39-input.json"),report)
    tag="native_mixed15_input" if mixed15 else "native_double_resonance_input"
    print(json.dumps({tag:report},allow_nan=False),flush=True)
    if not final["finite_native_initial_field"]:
        raise SystemExit("Initial field left the original model domain")


def add_peak(model,x,y,p,result):
    if result["full"]["all_evaluated"]:
        from resume_f9f458c8_slow36_local_residual import original_components
        cell=result["full"]["worst_evaluated"]["cell"]
        peak=original_components(model,x,y,p,cell)
        peak["physical_s"]=model.chart(x[cell:cell+2],p[0])[0].tolist()
        result["original_peak_components"]=peak


def summarize(repo,work,field,mixed15=False):
    run=work/"returned/original-prefix/run.json"
    proof=work/"return-scalars.json"
    latest=work/"last-nodal"
    latest.mkdir(exist_ok=True)
    for name in ("latest-unaccepted-nodal-checkpoint.json","latest-unaccepted-newton-nodal.json"):
        pointer=run.parent/name
        if pointer.is_file():
            record=json.loads(pointer.read_text())
            path=run.parent/record["file"]
            if path.parent!=run.parent or digest(path)!=record["sha256"]:
                raise ValueError("Original saved nodal state changed")
            shutil.copyfile(path,latest/path.name)
            shutil.copyfile(pointer,latest/name)
    if not run.is_file():
        save(proof,dict(accepted=False,reason="Original solver has no returned run"))
        return False
    info=json.loads((field/("mixed15-input.json" if mixed15 else "double39-input.json")).read_text())
    config=json.loads((field/"core.json").read_text())
    gauge=float(config["gauge_design"])
    profile=field/("mixed15-profile.json" if mixed15 else "double-resonance-profile.json")
    if gauge!=info["physical_G"] or digest(profile)!=info["base_profile_sha256"]:
        raise ValueError("Native input profile or physical G changed")
    rec=json.loads(run.read_text())
    raw=rec.get("raw_return") or {}
    audit=rec.get("prefix_audit") or {}
    coeff=(raw.get("core_summary") or {}).get("coefficients")
    state=dict(physical_G=gauge,accepted=False,error=rec.get("error"),solver_success=rec.get("solver_success"),
               solver_status=raw.get("status"),message=raw.get("message"),nodes=raw.get("nodes"),
               rms=raw.get("rms"),metric=audit.get("metric_l1"),physical_bc=audit.get("physical_bc_max"),
               physical_coefficients=coeff,parameters=raw.get("parameters"),pscale=rec.get("parameter_scales"),
               delta=(rec.get("frozen_profile") or {}).get("delta"),raw_sha256=raw.get("sha256"),
               physical_sha256=rec.get("physical_sha256"),run_sha256=digest(run),original_gates=rec.get("gates"))
    if coeff:
        state["returned_a9_share"]=coeff[2]/gauge
    if rec.get("solver_success") and not rec.get("error") and audit.get("metric_l1",2.)<=1e-6:
        accepted_gauge(run,repo,gauge)
        if rec["core_settings"]!=config or rec["physical_profile"]!=json.loads(profile.read_text()):
            raise ValueError("The returned radial profile differs from the new physical design")
        state["accepted"]=True
    save(proof,state)
    tag="original_mixed15_return" if mixed15 else "original_double_resonance_return"
    print(json.dumps({tag:state},allow_nan=False),flush=True)
    return state["accepted"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase",choices=("prepare","summary"))
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--field",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--repo",type=Path)
    parser.add_argument("--mixed15",action="store_true",help="Use the fixed mixed15 four-part rising profile")
    args=parser.parse_args()
    if args.phase=="prepare":
        prepare(args.work.resolve(),args.reference.resolve(),args.field.resolve(),args.mixed15)
    elif not summarize(args.repo.resolve(),args.work.resolve(),args.field.resolve(),args.mixed15):
        sys.exit(2)
