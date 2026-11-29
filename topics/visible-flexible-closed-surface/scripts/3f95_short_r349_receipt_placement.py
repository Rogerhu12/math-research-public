#!/usr/bin/env python3
"""Apply the genuine signed R21 full-cap curvature receipt to physical placements."""
from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent/"notes"
RECEIPT = NOTES/"2026-11-29-3f95-short-original-203-signed-cap-rows-receipt.json"
RECEIPT_SHA = "2582d610f7216057188d39c5039c11524dfe020e2d814644513b3d1941566734"

def load(name):
    spec=spec_from_file_location(name,HERE/(name+".py"))
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

placed=load("3f95_short_r349_height_box")
sha=placed.sha

def main():
    ap=ArgumentParser(description=__doc__)
    for key in ("wide","early","out"):
        ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--scale-range",nargs=2,type=float,default=(.74,.80))
    ap.add_argument("--heights",nargs=2,type=float,default=(-.14,.165))
    ap.add_argument("--radius",choices=(".113",".115"),default=".113")
    args=ap.parse_args()
    wide=json.loads(args.wide.read_text());receipt=json.loads(RECEIPT.read_text())
    a=receipt["actual"]
    if (sha(RECEIPT)!=RECEIPT_SHA or receipt["run"]!=46302148370 or receipt["job"]!=141469259905
        or a["manifest_sha"]!="cc23977e25a09c34db91723dd784cab4b18b89e325fc2ca2fb8dd7ee6866a104"
        or a["counts"]!={"original_direct":28696,"original_121":121,"original_three":3,"actual_recomputed":203}
        or a["whole_upper"]!=max(a["inherited_upper"],a["recalculated_peak"]["bound"],5.547266,3.333334)):
        raise ValueError("Different genuine original signed curvature coverage")
    if (wide["schema"]!="actual-R349-complete-lower-placement-and-later-cut-box-v1" or
        wide["certificate_sha"]!=sha(HERE/"3f95_short_r349_lower_placements.cjs") or
        wide["earlier_source_receipt"]!=sha(args.early) or wide["cut_interval"]!=[1.25,1.8715] or
        wide["upper_size_corner"]!={"scale":1.015,"height":-.175} or not wide["actual_r349_r354_retained"]):
        raise ValueError("Different complete R349/R354/R357 receiving cap and size corner")
    result=placed.bounds(wide,args.scale_range,args.heights,Fraction(args.radius),Fraction(a["whole_upper"]))
    ids={k:wide[k] for k in ("actual_r349_r354_retained","original_prefix","original_meta","original_bridge",
        "earlier_source_receipt","baseline_reference","r25_position_ledger","full_original_cap_gram_upper","upper_size_corner")}
    out=dict(**ids,**result,schema="R21-203-signed-full-cap-physical-placement-v1",
        certificate_sha=sha(Path(__file__)),bound_arithmetic=sha(Path(placed.__file__)),
        parent_wide_sha=sha(args.wide),curvature_receipt=RECEIPT_SHA,complete_curvature_run=receipt["run"],
        actual_placed_upper_corner={"scale":args.scale_range[1],"height":args.heights[1]})
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x") as stream:
        json.dump(out,stream,allow_nan=False,separators=(",",":"))
    print(json.dumps(out,allow_nan=False,separators=(",",":")),flush=True)

if __name__=="__main__":
    main()
