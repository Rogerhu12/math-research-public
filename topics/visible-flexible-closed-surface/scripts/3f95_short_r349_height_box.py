#!/usr/bin/env python3
"""Pay a chosen original R21 cap box from the public full-curvature scalar theorem."""
import argparse
from fractions import Fraction as Q
import hashlib
import itertools
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
RECEIPT=HERE.parent/"notes/2026-11-29-3f95-short-r21-local-curvature-and-scaled-cap-receipt.json"
SHA="b891a86c33941da08e7f218dde21c69a82685788e478ea607dfd0483d4a4c4a6"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def display(x,upper):
    n=x.numerator*10**12//x.denominator
    return float(Q(n+(2 if upper else -1),10**12))


def bounds(wide,lr,hr,radius,K):
    lmin,lmax=map(Q,lr);hmin,hmax=map(Q,hr)
    if not (0<lmin<=lmax<=Q(1.015) and hmin<=hmax):
        raise ValueError("Require positive scales at most the original upper size scale")
    ref,h0,off=Q(.985),Q(-.225),Q(".79")
    original_z=Q("1.518")-ref*Q("1.000000013")*(Q("2.022")-Q(1.25))
    ww=[];zz=[]
    for l,h in itertools.product((lmin,lmax),(hmin,hmax)):
        q=l/ref;c=h-q*h0-off*(1-q)
        pivot_height=q*original_z+off*(1-q)
        if pivot_height<=0:raise ValueError("Offset homothety left the upper R347 chart")
        ww.append(Q(".39365")*q-abs(c)-Q(".0025")*abs(1-q))
        zz.append(pivot_height+c)
    support=min(ww)-Q("1e-10");z=min(zz)-Q("1e-10")
    curvature=K/lmin
    # Positive original and transformed z make the maximal norm/mixed at
    # the upper corner. Write that placement as a contraction of R354's
    # real upper corner plus a vertical translation.
    q=lmax/Q(1.015)
    dz=hmax-q*Q(-.175)
    arm_radius=Q("2.207")
    if arm_radius**2<=Q("2.194")**2+Q(".233")**2:
        raise ArithmeticError("Invalid fixed-arm support norm")
    norm=q*Q(wide["norm_upper"])+abs(dz)
    mixed=q*Q(wide["mixed_upper"])+(1-q)*arm_radius+abs(dz)
    if not (support>radius and z>Q(".233")+2*radius and curvature*radius<1
            and norm<Q("1.8795") and mixed<Q("3.759")):
        raise ValueError(("The proposed rectangle lacks full geometry margin",
             list(map(float,(support,z,curvature,norm,mixed)))))
    return dict(cut_interval=wide["cut_interval"],height=hr,new_W_lower=display(support,False),
                new_z_lower=display(z,False),max_intrinsic_curvature=display(curvature,True),
                full_radius=float(radius),norm_upper=display(norm,True),mixed_upper=display(mixed,True),
                original_curvature_upper=display(K,True),**{"lambda":lr})


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("wide","early","out"):ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--scale-range",nargs=2,type=float,default=(.8,.9))
    ap.add_argument("--heights",nargs=2,type=float,default=(-.228,.10))
    ap.add_argument("--radius",choices=(".113",".115"),default=".115")
    a=ap.parse_args()
    old=json.loads(a.wide.read_text());rec=json.loads(RECEIPT.read_text())
    if (sha(RECEIPT)!=SHA or rec["run"]!=46293421461 or rec["job"]!=141441917714
        or old["schema"]!="actual-R349-complete-lower-placement-and-later-cut-box-v1"
        or old["certificate_sha"]!=sha(HERE/"3f95_short_r349_lower_placements.cjs")
        or old["earlier_source_receipt"]!=sha(a.early) or old["cut_interval"]!=[1.25,1.8715]
        or old["upper_size_corner"]!={"scale":1.015,"height":-.175} or not old["actual_r349_r354_retained"]):
        raise ValueError("Different full R21 curvature or R354/R357 source geometry")
    new=bounds(old,a.scale_range,a.heights,Q(a.radius),Q(rec["local_curvature"]["whole_R21_upper"]))
    identities={k:old[k] for k in ("actual_r349_r354_retained","original_prefix","original_meta",
      "original_bridge","earlier_source_receipt","baseline_reference","r25_position_ledger",
      "full_original_cap_gram_upper","upper_size_corner")}
    result={**identities,**new,"schema":"R360-contracted-large-height-complete-cap-placement-v1",
      "certificate_sha":sha(Path(__file__)),"parent_wide_sha":sha(a.wide),"full_curvature_receipt":SHA,
      "parent_curvature_run":rec["run"],"actual_placed_upper_corner":{"scale":a.scale_range[1],"height":a.heights[1]}}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open("x") as fd:json.dump(result,fd,separators=(",",":"),allow_nan=False);fd.write("\n")
    print(json.dumps(result,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
