#!/usr/bin/env python3
"""Close the remaining actual R21 cap regions for scale .74 and radius .113."""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def load(name):
    spec = spec_from_file_location(name,HERE/(name+".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


project = load("3f95_short_r349_projected_tail_curvature")
background = load("3f95_short_r349_signed_background")
old = project.old
THRESHOLD = F("6.54867")
CERT121 = "2026-11-29-3f95-short-r21-local-curvature-and-scaled-cap-receipt.json"
CERT121_SHA = "b891a86c33941da08e7f218dde21c69a82685788e478ea607dfd0483d4a4c4a6"
THREE = {28227:6.537789813537186,28228:6.538076547030774,28229:6.537830775988332}
RANGES = [(26560,26569),(26725,26727),(27160,27172),(27196,27239),(27725,27809),(28214,28264)]


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--work",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--source-directory",type=Path,action="append",default=[])
    ap.add_argument("--radial",type=int,default=4)
    ap.add_argument("--angular",type=int,default=256)
    ap.add_argument("--max-bisections",type=int,default=3)
    args = ap.parse_args()
    if not (args.radial>0 and args.angular>0 and 0<=args.max_bisections<=12):
        raise ValueError("Invalid finite enclosure parameters")
    if old.sha(Path(old.__file__))!=project.OLD or old.sha(old.NOTES/CERT121)!=CERT121_SHA:
        raise ValueError("The original R21 or complete 121-row source differs")
    args.work.mkdir(parents=True,exist_ok=True)
    nearby = [*args.source_directory,old.NOTES]
    for name,digest in old.EXPECTED.items():
        old.material(args.work,name,digest,nearby)
    meta = json.loads((args.work/old.MANIFEST).read_text())
    pk = json.loads((args.work/old.PACKET).read_text())
    cert = json.loads((args.work/old.CERT).read_text())
    prev = json.loads((old.NOTES/CERT121).read_text())["local_curvature"]
    if (cert["manifest_sha256"]!=old.EXPECTED[old.MANIFEST] or
        cert["packet_sha256"]!=old.EXPECTED[old.PACKET] or
        pk["data_sha256"]!=old.PACKET_SHA or cert["packet_data_sha256"]!=old.PACKET_SHA or
        prev["manifest_sha"]!=cert["manifest_sha256"] or prev["threshold"]!=6.75 or
        prev["packet_sha"]!=old.PACKET_SHA or
        old.ROWS_SHA!=prev["old_rows_sha"] or cert["row_data_sha256"]!=old.ROWS_SHA):
        raise ValueError("Different old-R21 target, rows or data")
    with gzip.open(old.material(args.work,cert["row_data_file"],old.ROWS_SHA,nearby),"rt") as reader:
        rows = json.load(reader)
    for item in meta["files"]:
        old.material(args.work,Path(item["path"]).name,item["sha256"],nearby)
    old.material(args.work,pk["data_file"],old.PACKET_SHA,nearby)
    stream = old.source()
    f = stream.frozen
    for name,key in (("db6f-audit-tail-metric-curvature.py","script_sha256"),
                     ("db6f-audit-metric-polynomial.py","polynomial_backend_sha256"),
                     ("db6f-audit-continuous-hermite.py","interval_backend_sha256"),
                     ("db6f_tail_integrated.py","reader_sha256")):
        if old.sha(HERE/name)!=cert[key]:
            raise ValueError("Different outward arithmetic " + name)
    geom = stream.StreamingExactIntegratedTail(args.work/old.MANIFEST)
    _,archive,_ = f.load_packet(args.work/old.PACKET,geom)
    data = {k:archive[k] for k in archive.files}
    archive.close()
    if (len(rows)!=29023 or geom.N!=18552 or not all(r["curvature_resolved"] and
        r["packet_row"]==i and r["span_index"]==data["span_index"][i] for i,r in enumerate(rows))):
        raise ValueError("Incomplete original rows or normalized native geometry")
    groups = Counter()
    untouched = []
    todo = []
    for k,row in enumerate(rows):
        bound = row["principal_curvature_upper"]
        if F(bound)<=THRESHOLD:
            groups["original_direct"]+=1;untouched.append(bound)
        elif F(bound)>F("6.75"):
            groups["original_121"]+=1
        elif k in THREE:
            groups["original_three"]+=1
        else:
            groups["actual_recomputed"]+=1;todo.append(k)
    expected = sorted(set(k for a,b in RANGES for k in range(a,b+1))-set(THREE))
    if (todo!=expected or groups["original_121"]!=prev["processed"] or
        groups["original_121"]!=121 or groups["original_three"]!=3 or len(todo)!=203):
        raise ValueError("Rows are different from the independently rebinned original ledger")
    signed = background.SignedBackground(old,args.work,pk,nearby)
    first = []
    profiles = []
    index = 0
    for stage in reversed(meta["gridPlan"]):
        first.append(index);profiles.append([stage["rawCell"],stage["rawSegment"]])
        index+=stage["nodes"]-1
    if index!=geom.N:
        raise ValueError("Raw stage ledger and physical spans differ")
    trig = f.base.trigonometry(geom.M,args.angular)
    result = []
    calls = 0
    distribution = Counter()
    for count,k in enumerate(todo,1):
        row=rows[k];span=row["span_index"];eps=row["metric_operator_upper"]
        identity=profiles[bisect_right(first,span)-1]
        if identity not in ([0,3],[0,5],[0,7]):
            raise ValueError("Unexpected original raw span")
        distribution[identity[1]]+=1
        u0,u1=(f.exact(data[name][k]) for name in ("u_left","u_right"))
        oldw,oldwr=(f.poly.target_scalar(data,key,k) for key in ("w","wr"))
        def cover(l,h,depth):
            nonlocal calls
            calls+=1
            left,right=u0+(u1-u0)*l,u0+(u1-u0)*h
            wl,wh=(geom.rq[span]+geom.lq[span]*v for v in (left,right))
            fields=geom.fields(span,left,right)
            radius,_,_=geom.interval_radius(span,left,right)
            w0,wr0=f.restricted(oldw,l,h),f.restricted(oldwr,l,h)
            w,wr,true=signed.polynomials(f,wl,wh,w0,wr0)
            if true["raw"]!=identity:
                raise ValueError("Physical inverse and native stage disagree on the raw profile")
            refined=project.projected(f,fields,radius,w,wr,trig,eps,true["kr"])
            direct,bg=old.ranges(f,fields,radius,w,wr,trig,eps)
            perturb=float(((f.I(bg)+f.I(row["covariant_hessian_upper"]))/(1-f.I(eps))).hi)
            best=min(refined["bound"],direct,perturb,row["principal_curvature_upper"])
            if F(best)>THRESHOLD:
                original=project.projected(f,fields,radius,w0,wr0,trig,eps)
                best=min(best,original["bound"])
            if F(best)>THRESHOLD and depth<args.max_bisections:
                mid=(l+h)/2
                child=max((cover(l,mid,depth+1),cover(mid,h,depth+1)),key=lambda x:x["bound"])
                if child["bound"]<best:
                    return child
            return dict(bound=best,radial=[str(l),str(h)],ref_kr=true["kr"],x=true["x"],raw=true["raw"])
        peak=max((cover(F(j,args.radial),F(j+1,args.radial),0) for j in range(args.radial)),
                 key=lambda x:x["bound"])
        result.append(dict(row=k,span=span,**peak))
        if count%24==0:
            print(json.dumps(dict(processed=count,total=len(todo),actual_peak=max(q["bound"] for q in result))),flush=True)
    if distribution!={3:13,5:142,7:48}:
        raise ValueError("The actual raw profile coverage changed")
    inherited=max(max(untouched),prev["worst"]["bound"],max(THREE.values()))
    now=max(result,key=lambda a:a["bound"])
    all_k=max(inherited,now["bound"],5.547266,3.333334)
    report=dict(scope="whole actual R21 W0 closed surface, all phases",
        threshold="6.54867",scale=.74,radius=".113",counts=groups,raw_counts=distribution,
        old_rows_sha=old.ROWS_SHA,manifest_sha=old.EXPECTED[old.MANIFEST],packet_sha=old.PACKET_SHA,
        inputs_121=CERT121_SHA,original_121_upper=prev["worst"]["bound"],
        original_three=dict(run=46301335440,job=141466707896,upper=THREE),
        inherited_upper=inherited,untouched_original_upper=max(untouched),
        whole_upper=all_k,required=F(all_k)*F(".113")<F(.74),
        recalculated_peak=now,raw_background=signed.metadata,angular=args.angular,
        radial=args.radial,max_bisections=args.max_bisections,total_radial_cells=calls,
        sources={z:old.sha(HERE/z) for z in (Path(__file__).name,"3f95_short_r349_signed_background.py",
            "3f95_short_r349_projected_tail_curvature.py","3f95_short_r349_local_tail_curvature.py")})
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x") as out:
        json.dump(dict(**report,rows=result),out,allow_nan=False,separators=(",",":"))
    print(json.dumps(report,allow_nan=False,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
