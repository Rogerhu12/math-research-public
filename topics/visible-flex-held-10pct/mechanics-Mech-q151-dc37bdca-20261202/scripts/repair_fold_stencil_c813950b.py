"""Requalify the two underresolved saved fields of the H150 60-degree L24 fold stencil."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import time
from types import SimpleNamespace
import zipfile

import numpy as np

from amplitude_fold_coordinate_residual_c813950b import estimate


ROOT=Path(__file__).resolve().parents[1]
CRITICAL=ROOT/"parameters/amplitude_critical_c813950b.json"
SOURCE="afad9d25816e1c064f73c6166780c1a23c99e35b"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def dump(path,data):
    temp=path.with_suffix(".tmp")
    temp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    temp.replace(path)


def member(archive,name,max_bytes=3_000_000):
    if Path(name).name!=name:
        raise ValueError("unsafe archive member name")
    hit=[i for i in archive.infolist() if not i.is_dir() and Path(i.filename).name==name]
    if len(hit)!=1 or hit[0].file_size>max_bytes:
        raise ValueError("duplicate, absent or oversized archive member: "+name)
    return archive.read(hit[0])


def read_inputs(args):
    p=json.loads(args.parameters.read_bytes())
    if (p["source_run"],p["source_job"],p["source_artifact_id"],p["source_numerical_commit"])!=(47001639212,143946515386,15683467443,SOURCE):
        raise ValueError("this repair is restricted to the one terminal 60-degree fine job")
    if sha(args.archive.read_bytes())!=p["source_zip_sha256"]:
        raise ValueError("the terminal parent ZIP digest differs")
    args.out.mkdir(parents=True,exist_ok=True);args.states.mkdir(parents=True,exist_ok=True)
    def put(path,data):
        if path.exists() and sha(path.read_bytes())!=sha(data):
            raise ValueError("existing recovery object differs")
        path.write_bytes(data)
    with zipfile.ZipFile(args.archive) as z:
        inputs={}
        for name,field in (("seed_from_A","source_seed_sha256"),("sections","source_sections_sha256"),("event","source_event_sha256")):
            raw=member(z,name+".json")
            if sha(raw)!=p[field]:
                raise ValueError("terminal receipt digest differs: "+name)
            inputs[name]=json.loads(raw)
            put(args.out/("seed_from_A.json" if name=="seed_from_A" else "parent_"+name+".json"),raw)
        seed,sections,event=(inputs[k] for k in ("seed_from_A","sections","event"))
        if (str(seed["run_id"])!=str(p["source_run"]) or seed["source_commit"]!=SOURCE or
                str(sections["run"])!=str(seed["run_id"]) or sections["source"]!=SOURCE or seed["mesh"]!=p["mesh"] or
                sections["seed_sha256"]!=p["source_seed_sha256"] or event["status"]!=p["source_status"]
                or event["status"]!="candidate_directional_jacobian_or_equilibrated_difference_unresolved"
                or event["positive_scale_h_mm"]!=p["href_mm"] or event["requested_C_bracket_mm"]!=p["original_C_window_mm"]
                or event["requested_h_bracket_mm"]!=p["original_h_window_mm"] or event["parameters_sha256"]!=sha(CRITICAL.read_bytes())
                or len(sections["sections"])!=p["source_section_count"] or len(seed["records"])!=3):
            raise ValueError("source terminal status, controls, numerical parameters or inventory differ")
        for rel,expected in event["provenance"]["script_sha256"].items():
            if rel=="scripts/amplitude_critical_c813950b.py":
                expected="83d65134ab03067469f96f47321d3e513d448ec6ccb0d240309b467cd101566c"
            if sha((ROOT/rel).read_bytes())!=expected:
                raise ValueError("source material, integration, derivative or approved verifier differs: "+rel)
        for rel,expected in seed["input_sha256"].items():
            if Path(rel).is_absolute() or ".." in Path(rel).parts or sha((args.cache/rel).read_bytes())!=expected:
                raise ValueError("source geometric input differs")
        entries=[r["state"] for r in seed["records"]+sections["sections"]]+[event["state"]]
        for st in entries:
            raw=member(z,st["file"],100000)
            x=np.load(io.BytesIO(raw),allow_pickle=False)
            if (sha(raw)!=st["sha256"] or x.dtype!=np.float64 or x.shape!=(2254,) or
                    st["coefficients"]!=2254 or not np.isfinite(x).all()):
                raise ValueError("archived native section identity or coefficients differ")
            put(args.states/st["file"],raw)
    if len(p["stencil"])!=9 or not 0<p["strict_stencil_dual_max"]<=1e-9:
        raise ValueError("require both previously measured full and half stencils at the strict gate")
    keyed={}
    for entry in p["stencil"]:
        r=sections["sections"][entry["source_index"]];xy=(r["C_mm"],r["h_mm"]);info=r["state"]
        ref=r["native_reference_audit"];ine=r["section_inertia"]
        norms=(r["projected_residual"],ref["dual"])
        keep=max(norms)<=p["strict_stencil_dual_max"]
        if (xy!=(entry["C_mm"],entry["h_mm"]) or info!=entry["state"] or xy in keyed
                or ref["state_sha256"]!=info["sha256"] or r["native_tangent_state_sha256"]!=info["sha256"]
                or r["native_quadrature_identity"]!=p["common_integration_sha256"]
                or r["native_tangent_quadrature_identity"]!=p["common_integration_sha256"]
                or ref["native_quadrature_identity"]!=p["common_integration_sha256"] or not r["native_tangent_sha256"]
                or not r["native_stationarity_pass"] or r["native_tolerance"]!=entry["original_stopping_tolerance"]
                or tuple(norms)!=(entry["measured_compact_dual"],entry["measured_native_dual"])
                or not ine["full_inertia_checked"] or (ine["positive"],ine["negative"],ine["near_zero"])!=(2246,0,0)
                or entry["action"]!=("retain_by_measured_duals" if keep else "repolish")):
            raise ValueError("a stored state does not satisfy its declared source gate")
        keyed[xy]=(entry,r)
    labels={v[0]["name"]:v for v in keyed.values()}
    if ({k for k,v in labels.items() if v[0]["action"]=="repolish"}!={"center","h_plus_half"}
            or labels["center"][1]["state"]["sha256"]!=labels["h_plus_half"][1]["state"]["sha256"]):
        raise ValueError("this is not the documented underrelaxed thickness perturbation")
    return p,seed,sections,event,keyed


def run(a):
    p,seed,bundle,parent,points=read_inputs(a)
    log=dict(source_zip_sha256=p["source_zip_sha256"],source_event_sha256=p["source_event_sha256"],
             prior_native_sections=p["source_section_count"],verified_seed_fields=3,verified_archived_section_fields=len(bundle["sections"]),
             expected_strict_dual=p["strict_stencil_dual_max"],old_h_reference=p["href_mm"],derived_qualification=[])
    dump(a.out/"stencil_repair.json",dict(log,stage="terminal_archive_verified"))
    if a.preflight_only:
        return True
    from amplitude_critical_c813950b import Corrector,BranchFailure,catalog,mesh_key
    from amplitude_native_quadrature import NativeQuadrature
    from run_amplitude import save
    cfg=json.loads(CRITICAL.read_bytes())
    profile=catalog([a.out/"seed_from_A.json"],cfg)["profiles"]
    if len(profile)!=1:
        raise ValueError("expected only the original from-A full-amplitude seed path")
    profile=profile[0]
    c,h=parent["C_mm"],parent["h_mm"]
    args=SimpleNamespace(cache=a.cache,states=a.states,out=a.out/"repaired_event.json",parameters=CRITICAL,size="H150",alpha=60.,
                         mesh=mesh_key(p["mesh"]),h_bracket=p["original_h_window_mm"],C_bracket=p["original_C_window_mm"],
                         restart_ch=(c,h),pinned_restart=True,positive_scale_h_mm=p["href_mm"],native=True,
                         native_jacobian=True,verify_full_connection=True)
    corr=Corrector(args,cfg,None,profile)
    plan=NativeQuadrature(corr.base.geometry,corr.rb["order"],corr.rb["n_angle"],corr.quad_config).metadata()
    if plan["integration_sha256"]!=p["common_integration_sha256"] or plan["peak_rule_sha256"]!=p["common_peak_sha256"]:
        raise ValueError("the parent and new positive or peak axes differ")
    corr.prov.update(parent_event_sha256=p["source_event_sha256"],terminal_repair_script_sha256=sha(Path(__file__).read_bytes()),
                    source_section_sha256=p["source_sections_sha256"])
    history=list(bundle["sections"])
    started=time.monotonic()
    def save_bundle():
        out=dict(bundle,source=corr.prov["source_commit"],run=corr.prov["run_id"],sections=history,
                 parent_bundle_sha256=p["source_sections_sha256"],scope="Original 56 rows preserved; only later rows are newly evaluated.")
        dump(a.out/"sections.json",out)
    def record(x,r,prov):
        info=save(a.states,"repair_section_%03d"%len(history),x)
        if info["sha256"]!=r["native_tangent_state_sha256"]:
            raise ValueError("native tangent and new continuation coefficients differ")
        history.append(dict(r,state=info,attempt=0))
        save_bundle()
        print(json.dumps(dict(C_mm=r["C_mm"],h_mm=r["h_mm"],force_N=r["force_N"],section=len(history))),flush=True)
        if time.monotonic()-started>a.minutes*60:
            raise TimeoutError("new native section saved before the allocation limit")
    args.section_finished=record
    def loader(c,h,stage,m):
        item=points.get((c,h))
        if stage!="radial_corrector" or item is None or item[0]["action"]!="repolish":
            return None
        row=item[1]
        x=np.load(a.states/row["state"]["file"],allow_pickle=False)
        return x,dict(row,revalidate_native=True,archive_state=row["state"])
    args.resume_section=loader
    save_bundle()
    for (cc,hh),(entry,old) in points.items():
        if entry["action"]!="retain_by_measured_duals":
            continue
        x=np.load(a.states/old["state"]["file"],allow_pickle=False)
        rec=dict(old)
        rec["stencil_requalification"]=dict(source_state=old["state"],original_stopping_tolerance=old["native_tolerance"],
                 accepted_dual_cap=p["strict_stencil_dual_max"],operation="checked both already-measured norms without modifying this field")
        if max(abs(corr.base.constraints@x-corr.base.target(60.,cc/corr.base.C0)))>1e-8 or not corr.base.polar_frame_record(x)["frame_proper"]:
            raise ValueError("retained point is not on its declared fixed section")
        corr.cache[(cc,hh)]=(x,rec)
        corr.records.append(rec)
        log["derived_qualification"].append(dict(name=entry["name"],state=old["state"],compact_dual=old["projected_residual"],
                    native_dual=old["native_reference_audit"]["dual"],source_stopping_tolerance=old["native_tolerance"],operation="retained"))
    Hcenter=None
    for (cc,hh),(entry,old) in points.items():
        if entry["action"]!="repolish":
            continue
        # The default thickness scaling and its reference remain intact. Choose
        # the local multiplier so this one requested point meets the stricter absolute cap.
        scale=min(1.,(hh/p["href_mm"])**1.5)
        corr.cfg=dict(cfg,stationarity_tolerance=.99*p["strict_stencil_dual_max"]/scale)
        x,row=corr.section(cc,hh)
        if (max(row["projected_residual"],row["native_reference_audit"]["dual"])>p["strict_stencil_dual_max"]
                or row["native_tangent_state_sha256"]==old["state"]["sha256"]
                or row["initializer"]!="archived_native_field_for_current_physics_check"
                or row["archived_native_recheck"]["archive_state"]!=old["state"]):
            raise ValueError("the source field did not receive the stricter original-span correction")
        if entry["name"]=="center":
            Hcenter=corr.latest_tangent
        log["derived_qualification"].append(dict(name=entry["name"],old_state=old["state"],new_state=history[-1]["state"],
            source_stopping_tolerance=old["native_tolerance"],new_stopping_tolerance=row["native_tolerance"],
            compact_dual=row["projected_residual"],native_dual=row["native_reference_audit"]["dual"],operation="repolished"))
        dump(a.out/"stencil_repair.json",dict(log,stage="required_field_repolished"))
    log["parent_native_reference"]=parent["provenance"]["native_fixed_reference"]
    log["repair_native_reference"]=corr.native_metric.receipt
    corr.cfg=cfg;corr.latest_tangent=Hcenter
    args.resume_section=None
    args.certify_archived_center=dict(C_h_mm=[c,h],parent_event_sha256=p["source_event_sha256"],
                                     qualified_center_sha256=corr.cache[c,h][1]["native_tangent_state_sha256"])
    if len(corr.cache)!=9 or len(log["derived_qualification"])!=9:
        raise ValueError("incomplete two-stencil repair")
    dump(a.out/"stencil_repair.json",dict(log,stage="both_stencils_qualified_on_the_original_window"))
    try:
        event=corr.fold()
    except (BranchFailure,ArithmeticError,RuntimeError,TimeoutError,np.linalg.LinAlgError) as exc:
        event=dict(status="continuation_unresolved",reason=str(exc))
    inherit=("alpha_deg","size","mesh","direction","frame","requested_C_bracket_mm","requested_h_bracket_mm","parameters_sha256",
             "candidate_window","level","level_order","native_quadrature","recovery_window")
    result={k:parent[k] for k in inherit}
    result.update(event,corrector_sha256=sha(Path(__file__).with_name("amplitude_critical_c813950b.py").read_bytes()),
                  provenance=corr.prov,conditioned_evaluations=corr.records,outer_jacobians=[audit for _,audit in corr.jacobians.values()],
                  parent_event_sha256=p["source_event_sha256"])
    dump(a.out/"event.json",result)
    ok=result["status"]=="mesh_local_radial_fold"
    if "state" in result:
        actual=estimate(result,json.loads((a.out/"sections.json").read_bytes()),cfg)
        dump(a.out/"coordinate_residual.json",actual)
        ok=ok and actual["status"]=="coordinate_sensitivity_and_local_event_checks_passed"
    dump(a.out/"stencil_repair.json",dict(log,stage="terminal_original_fold_verification",event_status=result["status"],accepted_local_event=ok))
    return ok


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("parameters","archive","cache","out","states"):
        ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--preflight-only",action="store_true")
    ap.add_argument("--minutes",type=int,default=270)
    a=ap.parse_args()
    raise SystemExit(0 if run(a) else 3)
