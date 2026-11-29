#!/usr/bin/env python3
"""Certify the remaining true R21 cap rows against the exact scale .74 / radius .115 curvature gate."""
import argparse
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
GATE = Q(148, 23)
CUT = Q("6.43478")
RECEIPT = "2026-11-29-3f95-short-original-203-signed-cap-rows-receipt.json"
RECEIPT_SHA = "2582d610f7216057188d39c5039c11524dfe020e2d814644513b3d1941566734"
RUN_RANGES = ((22476,22507), (26552,26559), (27154,27159), (27240,27250),
              (27701,27724), (27810,27814), (28210,28213), (28227,28229), (28265,28280))
SIGNED_BLOB = "4ddc3c356942fd26f2292098fde528a83453ccc4"


def load(name):
    spec = spec_from_file_location(name,HERE/(name+".py"))
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def covered_ranges(ranges):
    return {k for a,b in ranges for k in range(a,b+1)}


def check_inputs(prev, shared, old):
    notes = old.NOTES
    if (old.sha(Path(shared.__file__)) != "d5f61c4a0afcf8bba0d2e6d1d78c612989a1edce3264d51e8ef4922819d3c5cc"
            or old.sha(Path(prev.__file__)) != "4b71fb929e41a120c3af58dbabc5a1b499bd836ff288cf0432b58c6b9077ddee"
            or old.sha(Path(prev.project.__file__)) != "7de4209050aa255202f1025ca02192220b78344d0e353ed0f982100361dc2fd6"
            or old.sha(notes/RECEIPT) != RECEIPT_SHA
            or old.sha(notes/prev.CERT121) != prev.CERT121_SHA):
        raise ValueError("Different definitions or previous signed R21 receipt")
    content = Path(prev.background.__file__).read_bytes()
    if sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest() != SIGNED_BLOB:
        raise ValueError("Different four-profile signed background")
    rec = json.loads((notes/RECEIPT).read_text())
    a = rec["actual"]
    if (rec["run"] != 46302148370 or rec["job"] != 141469259905
            or a["manifest_sha"] != old.EXPECTED[old.MANIFEST] or a["packet_sha"] != old.PACKET_SHA
            or a["old_rows_sha"] != old.ROWS_SHA or a["inputs_121"] != prev.CERT121_SHA
            or a["counts"] != {"original_direct":28696,"original_121":121,"original_three":3,"actual_recomputed":203}
            or a["recalculated_peak"]["bound"] != 6.4311183471992885
            or a["sources"][Path(prev.__file__).name] != old.sha(Path(prev.__file__))):
        raise ValueError("Incomplete archived 203-row certification")
    return a


def partition(rows, prev, receipt):
    # Exact historical row policy, including the three points computed before the 203 batch.
    prior_set = covered_ranges(prev.RANGES)-set(prev.THREE)
    from_data = {i for i,row in enumerate(rows) if prev.THRESHOLD < Q(row["principal_curvature_upper"])
                 <= Q("6.75") and i not in prev.THREE}
    if prior_set != from_data or len(prior_set) != 203:
        raise ValueError("The inherited 203 rows are not the same physical packet rows")
    old121 = {i for i,row in enumerate(rows) if Q(row["principal_curvature_upper"]) > Q("6.75")}
    direct = {i for i,row in enumerate(rows) if Q(row["principal_curvature_upper"]) <= CUT}
    todo = set(range(len(rows)))-old121-prior_set-direct
    if (todo != covered_ranges(RUN_RANGES) or len(todo) != 109 or len(old121) != 121
            or len(direct)+len(old121)+len(prior_set)+len(todo) != 29023
            or not set(prev.THREE) <= todo):
        raise ValueError("Different exact partition of the original 29,023 row ledger")
    inherited = max(max(rows[i]["principal_curvature_upper"] for i in direct),
                    receipt["original_121_upper"],receipt["recalculated_peak"]["bound"])
    return sorted(todo), inherited, dict(original=len(direct), signed121=len(old121), signed203=len(prior_set), new109=len(todo))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--source-directory",type=Path,action="append",default=[])
    ap.add_argument("--radial",type=int,default=4)
    ap.add_argument("--angular",type=int,default=256)
    ap.add_argument("--angular-max",type=int,default=1024)
    ap.add_argument("--depth",type=int,default=4)
    args = ap.parse_args()
    if args.radial < 1 or args.angular < 8 or not 0 <= args.depth <= 10 or args.angular_max < args.angular:
        raise ValueError("Invalid continuous enclosure settings")
    args.work.mkdir(parents=True,exist_ok=True)
    shared = load("3f95_r262_mirror_turning_lower")
    prev = load("3f95_short_r349_receiving_scale_074")
    old = shared.original()
    rec = check_inputs(prev,shared,old)
    near = [*args.source_directory,old.NOTES]
    geom,f,data,rows = shared.inputs(old,args.work,near)
    todo,inherited,groups = partition(rows,prev,rec)
    packet = json.loads((args.work/old.PACKET).read_text())
    signed = prev.background.SignedBackground(old,args.work,packet,near)
    meta = json.loads((args.work/old.MANIFEST).read_text())
    spans, raw, offset = [], [], 0
    for stage in reversed(meta["gridPlan"]):
        spans.append(offset)
        raw.append((stage["rawCell"],stage["rawSegment"]))
        offset += stage["nodes"]-1
    if offset != geom.N:
        raise ValueError("Original shooting-stage bounds differ from the normalized spans")
    tcache = {}
    def trig(n):
        if n not in tcache:
            tcache[n] = f.base.trigonometry(geom.M,n)
        return tcache[n]
    raw_counts = Counter()
    rows_now = []
    radial_cells = angular_retests = 0
    for k in todo:
        row = rows[k]
        span,eps = row["span_index"],row["metric_operator_upper"]
        profile = raw[bisect_right(spans,span)-1]
        raw_counts[profile] += 1
        ul,ur = (f.exact(data[key][k]) for key in ("u_left","u_right"))
        wfull,wrfull = (f.poly.target_scalar(data,key,k) for key in ("w","wr"))
        prior = min(row["principal_curvature_upper"],prev.THREE.get(k,rec["whole_upper"]))
        def enclose(l,h,depth):
            nonlocal radial_cells,angular_retests
            radial_cells += 1
            a,b = ul+(ur-ul)*l,ul+(ur-ul)*h
            rr = [geom.rq[span]+geom.lq[span]*u for u in (a,b)]
            fields = geom.fields(span,a,b)
            r,_,_ = geom.interval_radius(span,a,b)
            w0,wr0 = f.restricted(wfull,l,h),f.restricted(wrfull,l,h)
            w,wr,proof = signed.polynomials(f,*rr,w0,wr0)
            if tuple(proof["raw"]) != profile:
                raise ValueError("Shooting-stage tag disagrees with certified physical inverse")
            def local(q):
                return prev.project.projected(f,fields,r,w,wr,trig(q),eps,proof["kr"])["bound"]
            best = min(prior, local(args.angular))
            if Q(best) >= GATE:
                direct,bg = old.ranges(f,fields,r,w,wr,trig(args.angular),eps)
                ww,rad = f.value_range(w),f.value_range(r)
                angular = ww.abs()/(rad*(1+ww.square()).sqrt())
                local_bg = min(bg,max(max(abs(z) for z in proof["kr"]),float(angular.hi)))
                pert = (f.I(local_bg)+f.I(row["covariant_hessian_upper"]))/(1-f.I(eps))
                best = min(best,direct,float(pert.hi))
            if Q(best) >= GATE and depth >= min(2,args.depth):
                n = args.angular
                while n < args.angular_max and Q(best) >= GATE:
                    n = min(2*n,args.angular_max)
                    best = min(best,local(n))
                    angular_retests += 1
            result = dict(bound=best,radial=[str(l),str(h)],raw=list(profile),x=proof["x"],kr=proof["kr"])
            if Q(best) >= GATE and depth < args.depth:
                mid = (l+h)/2
                finer = max(enclose(l,mid,depth+1),enclose(mid,h,depth+1),key=lambda z:z["bound"])
                if finer["bound"] < best:
                    result = finer
            return result
        peak = max((enclose(Q(j,args.radial),Q(j+1,args.radial),0) for j in range(args.radial)),
                   key=lambda z:z["bound"])
        rows_now.append(dict(row=k,span=span,**peak))
        if len(rows_now)%16 == 0:
            print(json.dumps(dict(checked=len(rows_now),total=len(todo),new_peak=max(z["bound"] for z in rows_now))),flush=True)
    if raw_counts != {(1,3):32,(0,3):8,(0,5):46,(0,7):23}:
        raise ValueError("Different complete four-profile partition")
    worst = max(rows_now,key=lambda z:z["bound"])
    whole = max(inherited,worst["bound"],5.547266,3.333334)
    report = dict(scope="whole actual W=0 R21 closed surface, all phases",unchanged=groups,
                  raw_counts={str(key):v for key,v in sorted(raw_counts.items())},
                  original_rows=old.ROWS_SHA,manifest=old.EXPECTED[old.MANIFEST],packet=old.PACKET_SHA,
                  previous203=RECEIPT_SHA,weighted_primitive=prev.background.PRIMITIVE_SHA,
                  recalculated_peak=worst,inherited_upper=inherited,whole_upper=whole,
                  scale="37/50",radius="23/200",exact_gate=str(GATE),
                  whole_below_exact_gate=Q(whole)<GATE,remaining_rows_over_gate=sum(Q(z["bound"])>=GATE for z in rows_now),
                  radial_cells=radial_cells,angular_retests=angular_retests,radial=args.radial,
                  angular=args.angular,angular_max=args.angular_max,max_depth=args.depth,
                  source=old.sha(Path(__file__)),signed_source=old.sha(Path(prev.background.__file__)))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x") as stream:
        json.dump(dict(**report,rows=rows_now),stream,allow_nan=False,separators=(",",":"))
    print(json.dumps(report,allow_nan=False,separators=(",",":")),flush=True)


if __name__ == "__main__":
    main()
