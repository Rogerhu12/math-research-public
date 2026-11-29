#!/usr/bin/env python3
"""Interpolate a strict lower field and a recorded higher-target Newton assignment."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import PPoly


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("repo","accepted_run","upper_field","outdir"):
        parser.add_argument(name,type=Path)
    parser.add_argument("target",type=float)
    args=parser.parse_args()
    lowfile=args.accepted_run.resolve()
    upper=args.upper_field.resolve()
    sys.path.insert(0,str(args.repo.resolve()/"topics/visible-flex-held-10pct/scripts/resume_20261126"))
    from material_design_secant_predictor import accepted_original, option
    low,lraw=accepted_original(lowfile,args.repo)
    high=json.loads((upper.parent/"run.json").read_text())
    for prop in ("physical_profile","physical_tail_parameters","physical_tail_cut","angular_chart",
                 "gauge_q","warp_reference","modes","angular","parameter_scales","source_hashes","gates"):
        if low[prop]!=high[prop]:
            raise ValueError(f"The physical BVP contract differs at {prop}")
    for flag in ("--source-topic","--short-bridge","--profile","--chart","--port","--core-module","--audit-angular"):
        if option(low,flag)!=option(high,flag):
            raise ValueError(f"The physical input differs at {flag}")
    a,b=(dict(record["core_settings"]) for record in (low,high))
    left,right=(entry.pop("homotopy") for entry in (a,b))
    if a!=b or not left<args.target<right:
        raise ValueError("Expected the target between two identical-window models")
    received=sha(upper)
    row,=[json.loads(line) for line in (upper.parent/"accepted-newton-nodal-checkpoints.jsonl").read_text().splitlines()
          if json.loads(line)["file"]==upper.name]
    if row["sha256"]!=received or not row["original_Newton_step_accepted"]:
        raise ValueError("The recorded higher-target nonlinear field differs")
    with np.load(upper,allow_pickle=False) as data:
        x,y,p,scale=(data[key] for key in ("x","y","p","pscale"))
    if not np.array_equal(scale,lraw["pscale"]):
        raise ValueError("Parameter scales changed between source fields")
    if np.array_equal(x,lraw["x"]):
        lower_y=lraw["y"]
        grid="identical_complete_meshes"
    else:
        lower=PPoly.construct_fast(lraw["cubic_c"],lraw["cubic_x"],axis=1,extrapolate=False)
        lower_y=lower(x)
        if not np.all(np.isfinite(lower_y)) or x[0]!=lraw["x"][0] or x[-1]!=lraw["x"][-1]:
            raise ValueError("The complete computational intervals differ")
        grid="lower_accepted_cubic_on_complete_upper_mesh"
    beta=(args.target-left)/(right-left)
    lower_p=lraw["p"]
    applied_y=lower_y+beta*(y-lower_y)
    applied_p=lower_p+beta*(p-lower_p)
    out=args.outdir.resolve()
    out.mkdir(exist_ok=False)
    state=out/"initial.npz"
    np.savez_compressed(state,x=x,y=applied_y,p=applied_p,pscale=scale)
    receipt=dict(kind="unaccepted_complete_interpolated_nodal_initializer",target=args.target,
                 accepted_bvp=False,lower_lambda=left,upper_lambda=right,weight=beta,
                 lower_accepted_run=str(lowfile),lower_run_sha256=sha(lowfile),
                 lower_raw_sha256=low["raw_return"]["sha256"],upper_field=str(upper),
                 upper_field_sha256=received,upper_original_step_alpha=row["alpha"],
                 upper_step_accepted_by_original_Newton=True,upper_BVP_acceptance_used=False,
                 grid=grid,nodes=len(x),components=y.shape[0],parameters=len(p),
                 max_step_in_y=float(np.max(abs(applied_y-lower_y))),
                 max_step_in_physical_support=float(np.max(abs((applied_p[1:]-lower_p[1:])*scale))),
                 state=str(state),state_sha256=sha(state))
    (out/"initializer.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(json.dumps(receipt),flush=True)


if __name__=="__main__":
    main()
