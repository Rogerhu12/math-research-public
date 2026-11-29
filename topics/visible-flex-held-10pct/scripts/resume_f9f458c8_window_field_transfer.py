#!/usr/bin/env python3
"""Transfer one actual M48 field into a new material window as an unaccepted Newton input."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from geometry_f9f458c8_tall_column_warm import solve


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("source","previous","outdir"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    receipt=args.source/"receipt.json"
    old=args.previous/"receipt.json"
    if (sha(receipt)!="2ab2b405ae387080fdf275431e629973cb25e473a5ee02d5809a9f0eceeb81d6" or
        sha(old)!="3bb867e25f7a6a09a09b0f735107c0ac91a0cfaba33e0862ff2e497c894451a9"):
        raise ValueError("Wrong original source or previous narrow-window run")
    failed=read(old)
    if failed["accepted_prefixes"] or failed["geometry"]["halfwidth"]!=.36:
        raise ValueError("Unexpected previously accepted narrow-window data")
    archive=args.source/"accepted"
    manifest=read(archive/"field-manifest.json")
    if sha(archive/"field-manifest.json")!="2fd34be54537337d10e0b3aeec1bb005d0bc98703470e77b347214ae91c53970":
        raise ValueError("Wrong accepted field manifest")
    for name,value in manifest["files"].items():
        if Path(name).name!=name or sha(archive/name)!=value:
            raise ValueError("Incomplete genuine full material field")
    record=read(archive/"run.json")
    retained=read(receipt)["accepted_prefixes"][-1]
    raw=archive/record["raw_return"]["file"]
    if (retained["field_sha256"]!=sha(raw) or retained["run_sha256"]!=sha(archive/"run.json")
        or not retained["accepted"] or not record["solver_success"] or record["modes"]!=48
        or record["core_settings"]["halfwidth"]!=.58 or retained["target"]!=.03484046310055957):
        raise ValueError("Wrong genuine M48 source seed")
    with np.load(raw,allow_pickle=False) as z:
        x,y,p,scales=[z[k].copy() for k in ("x","y","p","pscale")]
    source=np.r_[record["gauge_q"],p[1:]*scales]
    recorded=np.asarray(record["raw_return"]["core_summary"]["physical_parameters"])
    if (source.shape!=(48,) or source[0]!=.012 or not np.allclose(source,recorded,atol=1e-17,rtol=1e-14)
        or y.shape!=(145,len(x)) or len(x)!=retained["nodes"] or not np.all(scales>0)):
        raise ValueError("M48 physical controls or full states differ")
    rows=[]
    selected=recorded
    target=failed["attempts"][-1]["target"]
    fallback=None
    try:
        for n in (512,2048,8192):
            row,values=solve(source,n,old_halfwidth=.58,old_lambda=retained["target"],new_halfwidth=.36)
            rows.append(row)
        selected=np.asarray(values)
        target=rows[-1]["new_lambda"]
    except (ArithmeticError,ValueError) as error:
        fallback=str(error)
    newp=p.copy()
    if fallback is None:
        newp[1:]=selected[1:]/scales
    args.outdir.mkdir(parents=True,exist_ok=False)
    field=args.outdir/"unaccepted-field.npz"
    np.savez_compressed(field,x=x,y=y,p=newp,pscale=scales)
    info=dict(source_window=.58,target_window=.36,source_run=46256332689,
              source_run_sha256=retained["run_sha256"],source_field_sha256=sha(raw),
              previous_narrow_run=46261793947,previous_narrow_receipt_sha256=sha(old),
              previous_narrow_phase=failed["phase"],previous_narrow_accepted=len(failed["accepted_prefixes"]),
              previous_last_full_newton_pointer=(args.previous/"last-full-Newton-input/latest-unaccepted-nodal-checkpoint.json").is_file(),
              previous_unaccepted_manifest_sha256=sha(args.previous/"last-unaccepted/field-manifest.json") if (args.previous/"last-unaccepted/field-manifest.json").is_file() else None,
              old_lambda=retained["target"],new_lambda=target,source_delta=record["frozen_profile"]["delta"],
              physical_gauge=source[0],source_physical_support=source.tolist(),selected_physical_support=selected.tolist(),
              numeric_inverse_fallback=fallback,sampled_grids=rows,initial_sha256=sha(field),
              nodes=len(x),state_components=y.shape[0],original_nodal_field_copied_exactly=True,
              map_parameters_changed=int(np.count_nonzero(p!=newp)),accepted_prefix=False)
    (args.outdir/"cross-window.json").write_text(json.dumps(info,indent=2,allow_nan=False)+"\n")
    print(json.dumps(info,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
