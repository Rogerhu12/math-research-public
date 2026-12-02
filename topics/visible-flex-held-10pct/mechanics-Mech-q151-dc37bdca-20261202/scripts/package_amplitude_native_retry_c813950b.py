"""Verify, unpack and seal the two q151 H150 .6 alpha-30 native retry lanes."""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from zipfile import ZipFile

TASK=Path(__file__).resolve().parents[1]
REQUEST=TASK/"parameters"/"amplitude_native_retry_H150h060_L12_a30_c813950b.json"


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read(p):
    return json.loads(p.read_text())


def write(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(".tmp")
    tmp.write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,p)


def lane(req,direction):
    a,=[v for v in req["lanes"] if v["direction"]==direction]
    return a


def check_launch(launch):
    req=read(REQUEST)
    cfg=read(launch)
    qid=str(cfg["qa_run_id"])
    if (not qid.isdigit() or cfg["request_id"]!=req["request_id"] or
            cfg["request_sha256"]!=sha(REQUEST)):
        raise ValueError("Request identity or digest differs")
    base=TASK/"results"/"amplitude_c813950b"/"runs"/qid
    if qid=="46933018738":
        qa=base/"fold-H150-a30-P-F24-L12x16"/"continuation_selfcheck_84454_c813950b.json"
    else:
        qa=base/("software-check-"+qid)/"selfcheck.json"
    review=read(qa)
    if (sha(qa)!=cfg["qa_receipt_sha256"] or review.get("status")!="passed" or
            str(review.get("run_id"))!=qid or review.get("source_commit")!=req["source_ref"]):
        raise ValueError("Require the successful, hash-matching QA receipt on the frozen numerical source")
    expected={"native_retry":"check_amplitude_retry_c813950b.py",
              "strict_zero_alias":"check_amplitude_strict_zero_alias_c813950b.py",
              "native_reference":"check_native_reference_c813950b.py",
              "positive_fold_scale":"check_fold_scale_c813950b.py"}
    checks=review["checks"]
    if len(checks)!=len(expected) or {item["name"] for item in checks}!=set(expected):
        raise ValueError("The frozen four-test QA suite is incomplete")
    for item in checks:
        filename=expected[item["name"]]
        if (not item["passed"] or item["exit_code"]!=0 or item["entrypoint"]!=filename or
                item["entrypoint_sha256"]!=review["script_sha256"][filename]):
            raise ValueError("One of the four frozen software gates did not pass")
    return req


def unpack(req,l,work):
    original=work/"original"
    states=original/"states"
    states.mkdir(parents=True,exist_ok=True)
    archive=work/"parent.zip"
    if sha(archive)!=req["artifact_zip_sha256"]:
        raise ValueError("Parent ZIP digest differs")
    with ZipFile(archive) as z:
        def member(name,expected,dest):
            if Path(name).name!=name:
                raise ValueError("Invalid member basename")
            info,=[f for f in z.infolist() if not f.is_dir() and PurePosixPath(f.filename).name==name]
            data=z.read(info)
            if hashlib.sha256(data).hexdigest()!=expected:
                raise ValueError("Member digest differs: "+name)
            dest.write_bytes(data)
        path=original/l["receipt"]
        member(l["receipt"],l["receipt_sha256"],path)
        doc=read(path)
        if (str(doc["run_id"])!=str(req["parent_run_id"]) or doc["source_commit"]!=req["parent_source"]
                or doc["case_id"]!=req["case_id"] or doc["level"]!=req["level"] or doc["branch"]!="fixed"
                or doc["continuation_direction"]!=l["direction"] or
                any(r["alpha_deg"]!=req["alpha_deg"] for r in doc["records"])):
            raise ValueError("Parent lane scope differs")
        accept=[r["fraction"] for r in doc["records"] if r["converged"]]
        failed=[{"fraction":r["fraction"],"sha256":r["state"]["sha256"]} for r in doc["records"] if not r["converged"]]
        if accept!=l["accepted_fractions"] or failed!=l["failed_states"] or len(accept)!=7 or len(failed)!=6:
            raise ValueError("The requested fourteen reused and twelve corrected states differ")
        for r in doc["records"]:
            for e in (r["state"],r["solver_state_before_native_polish"]):
                member(e["file"],e["sha256"],states/e["file"])
    print(json.dumps({"lane":l["direction"],"verified_parent_accepted":7,"verified_failed":6}))


def copy_field(src,dest,e,rename=None):
    path=src/e["file"]
    name=rename or e["file"]
    if Path(name).name!=name or path.name!=e["file"] or sha(path)!=e["sha256"]:
        raise ValueError("Staged state name/hash differs")
    dest.mkdir(parents=True,exist_ok=True)
    target=dest/name
    if target.exists() and sha(target)!=e["sha256"]:
        raise ValueError("Conflicting state destination")
    shutil.copyfile(path,target)
    if sha(target)!=e["sha256"]:
        raise ValueError("Copied state digest differs")
    return dict(e,file=name)


def seal(req,l,work,launch):
    original=work/"original"
    root=work/"retry"
    out=work/"bundle"
    states=out/"states"
    old=read(original/l["receipt"])
    manifest=read(root/"manifest.json")
    if manifest["parent_receipt_sha256"]!=l["receipt_sha256"] or manifest["active_source"]!=req["source_ref"]:
        raise ValueError("Retry manifest differs")
    fail={r["sha256"] for r in l["failed_states"]}
    records=[]
    pending=[]
    successes=0
    for i,r in enumerate(old["records"]):
        e=r["state"]
        if e["sha256"] not in fail:
            if not r["converged"]:
                raise ValueError("A reused row was not originally accepted")
            row=copy.deepcopy(r)
            row["state"]=copy_field(original/"states",states,e)
            row["solver_state_before_native_polish"]=copy_field(original/"states",states,r["solver_state_before_native_polish"])
            row["native_retry_origin"]=dict(role="reused_original_with_verified_npy_no_new_solve",
                source_commit=req["parent_source"],parent_state_sha256=e["sha256"])
        else:
            part=root/f"part-{i:04d}-{e['sha256'][:16]}"
            path=part/"receipt.json"
            if not path.is_file():
                pending.append(r["fraction"])
                continue
            staged=read(path)
            if (staged["retry_parent_state"]!=e or staged["retry_manifest_sha256"]!=sha(root/"manifest.json")
                    or staged["source_commit"]!=req["source_ref"]):
                raise ValueError("Staged parent or source binding differs")
            row,=copy.deepcopy(staged["records"])
            x=row["state"]
            ni=row["native_polish"]
            rb=row["native_readback"]
            if (x["sha256"]!=ni["state_sha256"] or x["sha256"]!=rb["state_sha256"] or
                    row["solver_state_before_native_polish"]["sha256"]!=e["sha256"] or row["fraction"]!=r["fraction"]):
                raise ValueError("Final native state, gradient, tangent or predictor custody differs")
            if row["converged"]:
                inertia=ni.get("critical_tangent_inertia",{})
                if not (ni.get("native_stationarity_pass") and ni.get("stable_computed_tangent")
                        and ni.get("hessian_quadrature_identity")==rb["native_quadrature_identity"]
                        and rb["projected_gradient_dual_norm"]<=req["native_tolerance"]
                        and rb["native_peak_search_performed"] and inertia.get("negative")==0 and inertia.get("near_zero")==0):
                    raise ValueError("Final claimed acceptance does not meet the native gates")
                successes+=1
            row["state"]=copy_field(part/"states",states,x)
            row["solver_state_before_native_polish"]=copy_field(part/"states",states,row["solver_state_before_native_polish"])
            compact=r["solver_state_before_native_polish"]
            row["original_compact_state"]=copy_field(original/"states",states,compact,
                                      Path(compact["file"]).stem+"_original.npy")
            row["native_retry_origin"]=dict(role="corrected_from_original_failed_native_checkpoint",
                source_commit=req["source_ref"],parent_state_sha256=e["sha256"],part_receipt_sha256=sha(path))
        records.append(row)
    cfg=manifest["effective_parameters"]
    complete=len(records)==13 and successes==6
    result=dict(old,run_id=os.environ["GITHUB_RUN_ID"],source_commit=req["source_ref"],
                script_sha256=manifest["active_sha256"],parameters=cfg,records=records,
                status="complete_original_span_correction_and_inertia" if complete else "partial_native_retry",
                per_row_native_sources=True,new_execution_scope="six previously failed coefficients; seven retained accepted rows",
                parent_original_run_id=str(req["parent_run_id"]),parent_original_source=req["parent_source"],
                parent_original_sha256=old["script_sha256"],
                retry_manifest_sha256=sha(root/"manifest.json"),request_sha256=sha(REQUEST),
                launch_sha256=sha(launch),archive_sha256=req["artifact_zip_sha256"],
                parent_receipt_sha256=l["receipt_sha256"],newly_accepted=successes,unprocessed_fractions=pending)
    write(out/"out"/l["receipt"],result)
    write(out/"out"/"retry_manifest.json",manifest)
    write(out/"out"/"retry_inputs.json",dict(request=req,launch=read(launch),tool_sha256=sha(Path(__file__))))
    print(json.dumps({"complete":complete,"retained":7,"newly_accepted":successes,"pending":pending}))
    return complete


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("gate","unpack","seal"))
    p.add_argument("--launch",required=True,type=Path)
    p.add_argument("--work",required=True,type=Path)
    p.add_argument("--direction",required=True,choices=("from_A","from_B"))
    a=p.parse_args()
    req=check_launch(a.launch)
    selected=lane(req,a.direction)
    if a.action=="unpack":
        unpack(req,selected,a.work)
    elif a.action=="seal":
        if not seal(req,selected,a.work,a.launch):
            raise SystemExit(2)


if __name__=="__main__":
    main()
