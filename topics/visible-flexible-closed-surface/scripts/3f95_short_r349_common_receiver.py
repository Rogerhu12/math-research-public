"""Use the original common-corrected R21 receiving surface past its old fitting window.

The complete upper cap for each later cut is a subset of the wide-placement
cap certified from 1.25. The physical input includes the verified integrated
M12 tail endpoint and the original common-cut quintic. Check its nine jets by
two independent native algorithms and check the new cut-depth derivative.
"""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
NOTES=HERE.parent/"notes"


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


gentle=module("3f95_short_arc_gentle_r349")
recover=module("6a65-m12-stream-tail-exact-endpoint")
native=gentle.cut_column
proj,reg,design,arc=gentle.proj,gentle.reg,gentle.design,gentle.arc
api=native.api
MANIFEST=NOTES/"2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json"


def install(port,data,report,cache,parent_cache=None,parent_report=None):
    rec=json.loads(report.read_text())
    meta=json.loads(MANIFEST.read_text())
    if (rec["manifest_sha256"]!=arc.hashfile(MANIFEST) or rec["endpoint_cache_sha256"]!=arc.hashfile(cache)
            or arc.hashfile(data)!=api.joint.ad.base.DATA_SHA):
        raise ValueError("Different original integrated common-cut data")
    if rec["schema"]=="3f95-original-R21-compact-common-cut-endpoint-v1":
        if rec["script_sha256"]!=arc.hashfile(HERE/"3f95_r262_compact_common_endpoint.py"):
            raise ValueError("Different compact endpoint producer")
        source=rec["source"]
        if "existing_cache_sha256" in source:
            if parent_cache is None or parent_report is None:
                raise ValueError("Supply both parents of the compact endpoint cache")
            parent=json.loads(parent_report.read_text())
            if (arc.hashfile(parent_cache)!=source["existing_cache_sha256"]
                    or arc.hashfile(parent_report)!=source["existing_report_sha256"]
                    or parent["manifest_sha256"]!=rec["manifest_sha256"]
                    or parent["endpoint_cache_sha256"]!=source["existing_cache_sha256"]):
                raise ValueError("The compact endpoint has a different full-cache source")
            with np.load(parent_cache,allow_pickle=False) as prior,np.load(cache,allow_pickle=False) as actual:
                if any(not np.array_equal(actual[k],prior[k]) for k in rec["components"]):
                    raise ArithmeticError("The compact endpoint changed an original native component")
        elif (source["original_source_pieces"]!=24 or source["original_integrated_spans"]!=18552
                or source["compressed_bytes"]!=sum(f["bytes"] for f in meta["files"])):
            raise ValueError("The compact endpoint did not integrate the original 24 pieces")
    else:
        rows=rec["source_blocks"]
        if (len(rows)!=24 or len(meta["files"])!=len(rows)
                or rec["script_sha256"]!=arc.hashfile(HERE/"6a65-m12-stream-tail-exact-endpoint.py")
                or rec["integrated_spans"]!=18552 or not rec["exact_radial_normalization_checked"]
                or rec["source_commit"]!=recover.SOURCE_COMMIT):
            raise ValueError("Different original integrated common-cut data")
        for row,source in zip(rows,meta["files"]):
            name=Path(source["path"]).name
            key=name.split("-raw")[1].split(".f64")[0].replace("-part","-")
            if (row["file"]!=name or row["git_blob"]!=recover.BLOBS[key]
                    or any(row[k]!=source[k] for k in ("sha256","bytes","rows"))):
                raise ValueError("Different original integrated tail source block")
    original=port.raw.src
    src=api.joint.CommonCutSource(data,api.native.META,api.native.BRIDGE,report,cache)
    if (not np.array_equal(original.mesh,src.mesh) or original.metric.total!=src.metric.total
            or not np.any(src.cut_delta) or len(src.common_cut_target)!=3):
        raise ValueError("The genuine common-cut correction was not recovered")
    port.raw.src=src
    port.native_tables={}
    return original,src


def cap_budget(file,early):
    box=json.loads(file.read_text())
    checkers={"actual-R349-complete-lower-placement-and-later-cut-box-v1":
              "3f95_short_r349_lower_placements.cjs",
              "actual-R349-local-shape-offset-scaled-placement-v1":
              "3f95_short_r349_scaled_placements.py",
              "R360-contracted-large-height-complete-cap-placement-v1":
              "3f95_short_r349_height_box.py",
              "R21-203-signed-full-cap-physical-placement-v1":
              "3f95_short_r349_receipt_placement.py"}
    checker=checkers.get(box["schema"])
    if (checker is None or box["earlier_source_receipt"]!=arc.hashfile(early)
       or box["certificate_sha"]!=arc.hashfile(HERE/checker)
       or not box["actual_r349_r354_retained"] or box["cut_interval"][0]!=1.25):
        raise ValueError("A complete upstream receiving-cap certificate is required")
    meta=json.loads(api.native.META.read_text())
    bridge=json.loads(api.native.BRIDGE.read_text())
    if (arc.hashfile(api.native.META)!=box["original_meta"] or arc.hashfile(api.native.BRIDGE)!=box["original_bridge"]
            or not bridge["unique_root_in_box"]):
        raise ValueError("Different physical arclength interval")
    cfg=meta["frozen_profile"]
    delta,up,down,ramp=[Q.from_float(float(cfg[k])) for k in ("delta","vu","vd","ramp")]
    prefix=delta*(1/up+1/down)/(1-ramp)
    tip=(prefix+Q(bridge["exact_L"]["lo"]),prefix+Q(bridge["exact_L"]["hi"]))
    if not Q("2.02177589510")<tip[0]<=tip[1]<Q("2.02177589511"):
        raise ArithmeticError("The true native end escaped its rational enclosure")
    # Pointwise bounds on the region s >= 1.25 transfer to each subset.
    box=dict(box,true_prefix_end_enclosure=list(map(str,tip)),cut_by_restriction=[1.25,2.02])
    return box,dict(retained_norm_upper=box["norm_upper"],retained_mixed_upper=box["mixed_upper"],
        retained_W_lower=box["new_W_lower"],retained_z_lower=box["new_z_lower"],
        retained_arm_height_gap=box["new_z_lower"]-.463,retained_original_K=box["max_intrinsic_curvature"],
        complete_retained_proof=True,cap_norm_gate=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("manifest","data","early","cap-box","endpoint-report","endpoint-cache","from-work","out"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--parent-cache",type=Path)
    p.add_argument("--parent-report",type=Path)
    p.add_argument("--cuts",default="1.84,1.87,1.89,1.92,1.95,1.98,2.005")
    args=p.parse_args()
    sha=arc.hashfile
    capbox,cap=cap_budget(args.cap_box,args.early)
    port=gentle.GentlePorts(args.manifest,args.data)
    if port.analytic["case"]!="gentle07":raise ValueError("Expected the currently selected complete donor")
    original,src=install(port,args.data,args.endpoint_report,args.endpoint_cache,args.parent_cache,args.parent_report)
    begin=float(src.common_start/src.metric.lam);end=float(src.metric.total)
    cuts=tuple(map(float,args.cuts.split(",")))
    if not cuts or min(cuts)<capbox["cut_by_restriction"][0] or max(cuts)>capbox["cut_by_restriction"][1] or max(cuts)>=end:
        raise ValueError("Cuts must lie on the retained open corrected native prefix")
    choices=list(args.from_work.rglob("fixed-target.npz"))
    if len(choices)!=1:raise ValueError("One literal complete-germ warm packet is required")
    with np.load(choices[0],allow_pickle=False) as z:
        d0=tuple(map(float,z["physical"]));space=tuple(map(int,z["space"]));x=z["x"].copy()
        rot=int(z["rotation"]);target=str(z["target_sha"]);recorded=z["g"].copy();grid=z["t"].copy()
        if str(z["donor"])!=port.payload_sha or space!=(24,14):
            raise ValueError("Different warm physical donor or radial/angular space")
    # Before the common transition, padding zeros changes NumPy matrix summation
    # order. Bind the historical bytes with the pre-common evaluator itself.
    port.raw.src=original
    pre=reg.registered(port,rot)
    g=gentle.metric.target(design,pre,d0,grid,space,x)
    if not np.array_equal(g,recorded):raise ValueError("Warm complete-germ metric was not reproduced")
    port.raw.src=src
    real=reg.registered(port,rot)
    t=np.unique(np.r_[np.linspace(0,1,59),.003,.009,.022,.045,.955,.978,.991,.997])
    u=np.linspace(0,np.pi/3,73)
    angles=np.linspace(0,np.pi/3,23)
    checks=[]
    for end1 in cuts:
        checks.append(native.check(real,end1,angles,scale=d0[1],height=d0[2]))
    costs=[]
    for end1 in cuts:
        jets=real.right(end1,d0[1],d0[2],angles)
        old=pre.right(end1,d0[1],d0[2],angles)
        difference=np.linalg.norm(jets-old,axis=-1).max(axis=-1)
        best=None
        lengths=np.clip([d0[3]+beta*(end1-d0[0]) for beta in (0.,.55,1.)],.22,.78)
        for scale in np.unique([d0[1],.97,1.]):
            for h in np.unique([d0[2],-.25,-.28]):
                if not capbox["lambda"][0]<=scale<=capbox["lambda"][1] or not capbox["height"][0]<=h<=capbox["height"][1]:
                    continue
                for L in np.unique(lengths):
                    d=(end1,scale,h,float(L))
                    model=design.Field(real,d,t,u,*space)
                    q=design.mean_metric(model,x)
                    obs=design.observe(model,x,q,dict(cap,L=L))
                    ok=gentle.geo.sample_feasible(obs)
                    score=design.score(obs,cap)
                    row=dict(design=d,observer=obs,feasible=ok,score=score)
                    costs.append(row)
                    if best is None or (not ok,score)<(not best["feasible"],best["score"]):best=row
        if best is None:raise ValueError("No placement in certified box")
        proj.emit("genuine_common_receiver_cut",start_of_correction=begin,physical_original_cut=end,
                  cut=end1,best=best,change_due_to_common_correction=difference.tolist())
    checks_summary=dict(max_six=max(max(z["direct_original_six"]) for z in checks),
        max_nine=max(max(z["independent_original_nine"]) for z in checks),
        max_scaled_derivative=max(float(np.max(z["cut_col_relative"])) for z in checks))
    report=dict(schema="actual-corrected-R21-common-cut-gentle07-warm-entrance-scan-v1",
        donor=port.payload_sha,original_prefix=sha(args.data),source_identity=src.source_identity,
        warm_field_packet=sha(choices[0]),warm_target=target,warm_coeff=design.arrsha(x),
        complete_cap_certificate=sha(args.cap_box),range_from_subset=capbox["cut_by_restriction"],true_native_end_interval=capbox["true_prefix_end_enclosure"],
        common_from=begin,angles=list(map(int,(len(t),len(u)))),registration=rot,
        source_sha=sha(Path(__file__)),cut_derivative=sha(HERE/"3f95_short_r349_native_cut_derivative.py"),
        tests=checks,checks=checks_summary,cases=costs)
    with args.out.open("xb") as fp:fp.write(proj.canonical(report)+b"\n")
    proj.emit("genuine_common_receiver_screen",source=report["source_sha"],receipt=sha(args.out),
        num_cases=len(costs),accepted=sum(x["feasible"] for x in costs),
        best=min(costs,key=lambda r:(not r["feasible"],r["score"])),**checks_summary)


if __name__=="__main__":
    main()
