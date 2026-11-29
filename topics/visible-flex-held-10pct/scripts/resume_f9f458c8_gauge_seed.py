#!/usr/bin/env python3
"""Prepare or solve the plain support problem from the original strictly accepted material field."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def write(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("source_run","warm","outdir"):
        parser.add_argument(key,type=Path)
    parser.add_argument("--scripts",type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument("--solve",action="store_true")
    args=parser.parse_args()
    run=args.source_run.resolve()
    seed=json.loads(args.warm.read_text())
    rec=json.loads(run.read_text())
    if digest(run)!=seed["source_run_sha256"] or not rec["solver_success"]:
        raise ValueError("The warm projection belongs to a different accepted original field")
    raw=run.parent/rec["raw_return"]["file"]
    if digest(raw)!=rec["raw_return"]["sha256"]:
        raise ValueError("The original complete field changed")
    if (rec["gauge_q"]!=seed["state_normalization"] or rec["warp_reference"]!=seed["warp_reference"]
            or rec["frozen_profile"]["delta"]!=seed["seed_frozen_delta"]):
        raise ValueError("The physical scale, chart or source delta changed")
    with np.load(raw) as z:
        x,y,p,pscale=(z[key].copy() for key in ("x","y","p","pscale"))
    coefficients=np.asarray(seed["physical_normal_support_coefficients"],dtype=float)
    M=rec["modes"]
    if (coefficients.shape!=(M,) or pscale.shape!=(M-1,) or p.shape!=(M,)
            or y.shape!=(3*M+1,len(x)) or not np.isfinite(coefficients).all()):
        raise ValueError("The projected complete field or its scales have a different shape")
    # Use the recorded quadrature that produced this vector in the source.
    entries=[r for r in seed["levels"] if r["mode_count"]==M]
    gauge_row=max(entries,key=lambda r:r["nodes"])
    gauge=float(gauge_row["odd_sum"])
    measured=sum(float(a) for a in coefficients[::2])
    if abs(gauge-measured)>4*np.spacing(abs(gauge)):
        raise ValueError("Stored signed odd sum differs from the supplied vector")
    p[1:]=coefficients[1:]/pscale
    out=args.outdir.resolve()
    out.mkdir(exist_ok=False)
    raw_gauge=out/"initial.npz"
    np.savez_compressed(raw_gauge,x=x,y=y,p=p,pscale=pscale)
    factory=args.scripts.resolve()/"resume_f9f458c8_gauge/material_support_factory.py"
    runner=args.scripts.resolve()/"resume_f9f458c8_gauge_run.py"
    core=out/"core-config.json"
    config=dict(homotopy=0.,gauge_design=gauge,q_scale=rec["gauge_q"])
    original_core=rec["core_settings"]
    if "original_arc_nodes" in original_core:
        config["original_arc_nodes"]=original_core["original_arc_nodes"]
    write(core,config)
    command=rec["command"].copy()
    def use(flag,value):
        if flag in command:
            command[command.index(flag)+1]=str(value)
        else:
            command.extend((flag,str(value)))
    use("--core-config",core)
    use("--core-module",factory)
    use("--raw-restart",raw_gauge)
    use("--rhs-block",8)
    command_file=out/"command.json"
    solve=[sys.executable,"-u",str(runner),str(command_file),str(raw_gauge),str(out/"solve")]
    write(command_file,dict(kind="new_plain_gauge_design_scientific_options",command=command,
          actual_bounded_solver_command=solve,sources={str(path):digest(path) for path in
          (run,raw,args.warm.resolve(),factory,runner,core,raw_gauge)},source_run=str(run),
          original_physical_delta=rec["frozen_profile"]["delta"],preserved_additive_delta=float(p[0]),
          maximum_higher_control_roundoff=float(np.max(abs(pscale*p[1:]-coefficients[1:]))),
          original_strict_mode_count=M,grid_nodes=len(x),gauge_design=gauge,accepted_bvp=False))
    print(json.dumps(dict(initial=str(raw_gauge),initial_sha256=digest(raw_gauge),solve=solve)),flush=True)
    if args.solve:
        subprocess.run(solve,check=True)


if __name__=="__main__":
    main()
