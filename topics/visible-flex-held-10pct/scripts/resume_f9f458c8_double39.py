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
G=.001


def prepare(work, reference, field):
    from resume_f9f458c8_newton import make_model
    from geometry_f9f458c8_double_resonant_seed import double_resonant_seed
    field.mkdir()
    chart,port=(field/name for name in ("chart.json","linear-port.json"))
    for path,expected in ((chart,"dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93"),
                          (port,"55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2")):
        shutil.copyfile(reference/path.name,path)
        if digest(path)!=expected:
            raise ValueError("Original chart or M24 physical cut differs")
    profile=field/"double-resonance-profile.json"
    shutil.copyfile(SCRIPT/"resume_f9f458c8_gauge/double-resonance-profile.json",profile)
    core=field/"core.json"
    save(core,dict(homotopy=0.,gauge_design=G,q_scale=.012))
    options={"source-topic":work/"multistage-source","short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
             "profile":profile,"chart":chart,"port":port,"core-module":SCRIPT/"resume_f9f458c8_gauge/material_support_factory.py",
             "core-config":core,"amplitude":.012,"warp-reference":.012,"modes":24,"angular":768,"audit-angular":1168,
             "nodes":401,"max-nodes":6000,"tol":"2e-7","bc-tol":"1e-7","physical-bc-tol":"2e-9","rhs-block":8}
    args=[a for key,val in options.items() for a in ("--"+key,str(val))]
    save(field/"command.json",dict(command=args))
    model=make_model(args)
    x,y,p,pscale,detail=double_resonant_seed(model,fraction9=.15,radial_rms_target=1.85e-7,max_nodes=1800)
    from fixed_metric_mode3_bvp import merge_profile_mesh
    base_x=merge_profile_mesh(np.linspace(0.,1.,401),model.chart_breaks)
    ind=np.searchsorted(x,base_x)
    actual=np.asarray(detail["physical_coefficients"])
    if (np.any(ind>=len(x)) or not np.array_equal(x[ind],base_x) or y.shape!=(73,len(x)) or
            p.shape!=(24,) or pscale.shape!=(23,) or not np.array_equal(p[1:]*pscale,actual[1:]) or
            not np.isclose(actual[2],.15*G,rtol=5e-15,atol=0.) or detail["physical_G"]!=G):
        raise ValueError("The original profile knots or complete physical parameters differ")
    raw=field/"initial.npz"
    np.savez_compressed(raw,x=x,y=y,p=p,pscale=pscale)
    base=field/"initial-profile-mesh"
    base.mkdir()
    np.savez_compressed(base/"initial.npz",x=base_x,y=y[:,ind],p=p,pscale=pscale)
    original=measure(model,base_x,y[:,ind],p,base)
    final=measure(model,x,y,p,field)
    report=dict(physical_G=G,base_profile_sha256=digest(profile),chart_sha256=digest(chart),port_sha256=digest(port),
                seed_source_sha256=digest(SCRIPT/"geometry_f9f458c8_double_resonant_seed.py"),
                original_profile_nodes=len(base_x),original_profile_raw_sha256=digest(base/"initial.npz"),
                original_profile_mesh=original,refined_nodes=len(x),raw_sha256=digest(raw),refined=final,
                parameters=p.tolist(),pscale=pscale.tolist(),initial_coefficients=actual.tolist(),seed=detail,
                fixed_design_controls=["G"],initial_a9_share=.15,original_newton_calls=0)
    save(field/"double39-input.json",report)
    print(json.dumps({"native_double_resonance_input":report},allow_nan=False),flush=True)
    if not final["finite_native_initial_field"]:
        raise SystemExit("Initial field left the original model domain")


def summarize(repo,work,field):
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
    rec=json.loads(run.read_text())
    raw=rec.get("raw_return") or {}
    audit=rec.get("prefix_audit") or {}
    coeff=(raw.get("core_summary") or {}).get("coefficients")
    state=dict(accepted=False,error=rec.get("error"),solver_success=rec.get("solver_success"),
               solver_status=raw.get("status"),message=raw.get("message"),nodes=raw.get("nodes"),
               rms=raw.get("rms"),metric=audit.get("metric_l1"),physical_bc=audit.get("physical_bc_max"),
               physical_coefficients=coeff,parameters=raw.get("parameters"),pscale=rec.get("parameter_scales"),
               delta=(rec.get("frozen_profile") or {}).get("delta"),raw_sha256=raw.get("sha256"),
               physical_sha256=rec.get("physical_sha256"),run_sha256=digest(run),original_gates=rec.get("gates"))
    if coeff:
        state["returned_a9_share"]=coeff[2]/G
    if rec.get("solver_success") and not rec.get("error") and audit.get("metric_l1",2.)<=1e-6:
        accepted_gauge(run,repo,G)
        if rec["physical_profile"]!=json.loads((field/"double-resonance-profile.json").read_text()):
            raise ValueError("The returned radial profile differs from the new physical design")
        state["accepted"]=True
    save(proof,state)
    print(json.dumps({"original_double_resonance_return":state},allow_nan=False),flush=True)
    return state["accepted"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase",choices=("prepare","summary"))
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--field",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--repo",type=Path)
    args=parser.parse_args()
    if args.phase=="prepare":
        prepare(args.work.resolve(),args.reference.resolve(),args.field.resolve())
    elif not summarize(args.repo.resolve(),args.work.resolve(),args.field.resolve()):
        sys.exit(2)
