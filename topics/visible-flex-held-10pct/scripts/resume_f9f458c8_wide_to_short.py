#!/usr/bin/env python3
"""Keep the complete accepted wide-window field as an initial guess for the new window."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("accepted_run","warm_seed","outdir"):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    warm=json.loads(args.warm_seed.read_text())
    run=json.loads(args.accepted_run.read_text())
    if sha(args.accepted_run)!=warm["source_run_sha256"] or not run["solver_success"]:
        raise ValueError("The warm target's actual strictly accepted source differs")
    raw=args.accepted_run.parent/run["raw_return"]["file"]
    if sha(raw)!=run["raw_return"]["sha256"]:
        raise ValueError("The complete accepted source archive differs")
    with np.load(raw) as z:
        x,y,p,scale=(z[k] for k in ("x","y","p","pscale"))
    physical=np.asarray(warm["normal_support_coefficients"],dtype=np.float64)
    if len(physical)!=len(p) or physical[0]!=run["gauge_q"] or run["warp_reference"]!=physical[0]:
        raise ValueError("The target and the full material support basis differ")
    if run["physical_profile"]["delta"]+p[0]!=warm["seed_delta"]:
        raise ValueError("The frozen physical profile and additive delta do not give the warm seed")
    source_p=p.copy()
    p[1:]=physical[1:]/scale
    out=args.outdir.resolve()
    out.mkdir(exist_ok=False)
    state=out/"initial.npz"
    np.savez(state,x=x,y=y,p=p,pscale=scale)
    cfg=dict(run["core_settings"],halfwidth=warm["halfwidth_binary64"],homotopy=warm["new_lambda"])
    (out/"core-config.json").write_text(json.dumps(cfg,indent=2)+"\n")
    info=dict(status="unaccepted_new_short_window_full_field",accepted_run_sha256=sha(args.accepted_run),
              original_raw_sha256=sha(raw),warm_sha256=sha(args.warm_seed),state_sha256=sha(state),
              nodes=len(x),field_shape=list(y.shape),normalized_parameters=len(p),p0=float(p[0]),
              target_core=cfg,actual_delta=warm["seed_delta"],kept_full_x_y_and_parameter_scales=True,
              replaced_physical_support_coefficients=len(scale),
              maximum_physical_roundtrip_error=float(np.max(np.abs(p[1:]*scale-physical[1:]))),
              maximum_physical_adjustment=float(np.max(np.abs((p[1:]-source_p[1:])*scale))),
              accepted_BVP=False,old_cubic_or_rms_included=False)
    (out/"origin.json").write_text(json.dumps(info,indent=2)+"\n")
    print(json.dumps(info),flush=True)


if __name__=="__main__":
    main()
