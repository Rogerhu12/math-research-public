#!/usr/bin/env python3
"""Certify a complete R21 receiving cap under scaling about the R347 offset."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHA_ROWS = "cb88576c24f831803b5fc2cf99bbb3dfa9a5be57e6337821c5d3bf7dc43fbaab"
SHA_PACKET = "47509eb91f8b714dc78bd02a17f5386737582a88fb50c72fcee604a8b9a6ff69"
SHA_MANIFEST = "cc23977e25a09c34db91723dd784cab4b18b89e325fc2ca2fb8dd7ee6866a104"
CHOICES = ((.80,-.228),(.82,-.25),(.84,-.27),(.86,-.29),(.88,-.32),
           (.90,-.35),(.925,-.38),(.95,-.415),(.958,-.45),(.975,-.455))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def outward(x, upper):
    # An explicit extra 1e-12 protects conversion of the display to binary64.
    n = x.numerator*10**12//x.denominator
    return float(F(n+(2 if upper else -1),10**12))


def original_curvature(report):
    if report is None:
        return F("8.46256000000001")
    if (report["schema"]!="R21-local-second-form-recheck-v1" or
        report["code_sha"] != sha(HERE/"3f95_short_r349_local_tail_curvature.py") or
        report["manifest_sha"] != SHA_MANIFEST or report["old_rows_sha"] != SHA_ROWS or
        report["packet_sha"] != SHA_PACKET or report["total"]!=29023 or
        report["native_spans"]!=18552 or report["processed"]!=len(report["cells"])):
        raise ValueError("Different R21 curvature or background certificate")
    selected = [x["row"] for x in report["cells"]]
    if selected != sorted(set(selected)) or not selected:
        raise ValueError("Invalid curvature row coverage")
    tail = max([report["untouched_upper"]]+[x["bound"] for x in report["cells"]])
    if report["all_tail_upper"]!=tail or report["whole_R21_upper"]!=max(tail,5.547266):
        raise ValueError("Incorrect all-piece peak in the new proof")
    return min(F(report["whole_R21_upper"]), F("8.46256000000001"))


def budget(old, curvature, radius, choice):
    reference = F(.985)
    original_height = F(-.225)
    center = F(".79")
    minimum_cut = F(1.25)
    original_z = F("1.518")-reference*F("1.000000013")*(F("2.022")-minimum_cut)
    lo, bottom = map(F, choice)
    hi, top = map(F, (1.015,-.175))
    lower_support, lower_z = [], []
    for scale in (lo,hi):
        q = scale/reference
        for height in (bottom,top):
            c = height-q*original_height-center*(1-q)
            # phi(q*r)-q*phi(r) is bounded by .0025*abs(1-q), for all r.
            lower_support.append(q*F(".39365")-abs(c)-F(".0025")*abs(q-1))
            lower_z.append(q*original_z+center*(1-q)+c)
    support, z = min(lower_support)-F("1e-10"), min(lower_z)-F("1e-10")
    k = curvature/lo
    if support<=radius or k*radius>=1 or z<=F(".233")+2*radius:
        return None
    if hi!=F(old["lambda"][1]) or top!=F(old["height"][1]):
        raise ValueError("The independent cap size corner is different")
    # The first expression is jointly concave in (q,h), the second affine.
    # For the size gate, rho increases with scale and positive z increases
    # with both placement parameters since original X_z is positive.
    return dict(cut_interval=old["cut_interval"],lambda_bounds=list(map(float,(lo,hi))),
                height=list(map(float,(bottom,top))),new_W_lower=outward(support,False),
                new_z_lower=outward(z,False),max_intrinsic_curvature=outward(k,True),
                full_radius=float(radius),norm_upper=old["norm_upper"],
                mixed_upper=old["mixed_upper"],original_curvature_upper=outward(curvature,True))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--wide",type=Path,required=True)
    ap.add_argument("--early",type=Path,required=True)
    ap.add_argument("--curvature",type=Path)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--radius",choices=[".113",".115"],default=".113")
    ap.add_argument("--require-placement",type=float,nargs=2,metavar=("SCALE","HEIGHT"),
                    help="Choose the lowest-scale certified rectangle containing this warm physical placement")
    args=ap.parse_args()
    old=json.loads(args.wide.read_text())
    if (old["schema"]!="actual-R349-complete-lower-placement-and-later-cut-box-v1" or
        not old["actual_r349_r354_retained"] or old["certificate_sha"]!=sha(HERE/"3f95_short_r349_lower_placements.cjs") or
        old["earlier_source_receipt"]!=sha(args.early) or old["cut_interval"]!=[1.25,1.8715]):
        raise ValueError("Need the actual original R354/R357 cap and certified upper size corner")
    ledger=json.loads(args.curvature.read_text()) if args.curvature else None
    k=original_curvature(ledger)
    radius=F(args.radius)
    boxes=[box for pair in CHOICES if (box:=budget(old,k,radius,pair)) is not None]
    if not boxes:
        raise ValueError("No whole-cap placement rectangle passes")
    valid=boxes
    if args.require_placement is not None:
        scale,height=args.require_placement
        valid=[b for b in boxes if b["lambda_bounds"][0]<=scale<=b["lambda_bounds"][1]
               and b["height"][0]<=height<=b["height"][1]]
        if not valid:
            raise ValueError("This placement falls outside every proved rectangle")
    best=valid[0].copy()
    best["lambda"]=best.pop("lambda_bounds")
    identities={key:old[key] for key in ("actual_r349_r354_retained","original_prefix","original_meta",
                "original_bridge","earlier_source_receipt","baseline_reference","upper_size_corner",
                "r25_position_ledger","full_original_cap_gram_upper")}
    report={**identities,**best,"schema":"actual-R349-local-shape-offset-scaled-placement-v1",
            "certificate_sha":sha(Path(__file__)),"parent_wide_sha":sha(args.wide),
            "parent_wide_checker":old["certificate_sha"],
            "curvature_certificate":sha(args.curvature) if args.curvature else None,
            "all_rectangles":boxes,"size_upper_corner":old["upper_size_corner"]}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x") as fd:
        json.dump(report,fd,allow_nan=False,separators=(",",":"))
        fd.write("\n")
    print(json.dumps(best,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
