#!/usr/bin/env python3
"""Recover the Run159 first design wave solely from its immutable public artifacts."""
from __future__ import annotations
import argparse,json,os,shutil,tempfile
from pathlib import Path
from run159_admin import (Publisher, RulesChanged, api, bindings, canonical_artifact_digest,
                          get_json, identity, put, utc, validate_scientific_source)
from run159_topic_metadata_census import execution_identity
from run159_after_upload import (GET_EVENTS, artifact_receipt, download_full_original,
                                 named_artifacts, read_only_retry, worker_item)

ROOT="46596944893"
ORIGINAL="bab735a6d7d488932ee7488bfeceec4d433ee1fb"
SEED01=(15478290571,941462,"sha256:9bb659ab8ec02fa2c9f36db5d0aebfeb83b705ed5e940ad60730263c8a3548aa")
RETURN01=(942,"b2c9d12066e4ae4735cc3b87aae95fd8e23023131b894138e33525466f43b188")
def need(ok,message):
    if not ok:raise RuntimeError(message)
def read_small_artifact(meta,b,key,tmp,receipt):
    rec=artifact_receipt(meta,b,key,"design",ROOT,"1")
    download_full_original(rec,tmp,receipt)

def main():
    cli=argparse.ArgumentParser()
    for name in ("out","request","config"):cli.add_argument("--"+name,required=True)
    args=cli.parse_args()
    b=bindings();out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    need(b["root_run"]==ROOT and b["source_commit"]==ORIGINAL and b["admin_source_commit"]!=ORIGINAL and
         b["phase"]=="design" and b["parent_run"]==ROOT and b["parent_attempt"]=="1" and
         b["parent_phase"]=="design" and os.environ["RUN159_INCOMING_ADMIN"]==ORIGINAL and
         os.environ["GITHUB_REF_NAME"]=="visible-larger-run159-control",
         "This administrative bridge accepts only the actual original Run159 design parent")
    sources=validate_scientific_source(get_json(args.request))
    p=Publisher(out,get_json(args.request),get_json(args.config))
    p.actual_pull()
    status,run=read_only_retry("original first wave",lambda:api("actions/runs/"+ROOT),allow_404=True)
    need(status==200 and str(run["id"])==ROOT and run["run_attempt"]==1 and run["head_sha"]==ORIGINAL and
         run["head_branch"]=="visible-larger-run159-control" and run["status"]=="completed",
         "The bound original design run must have finished before making its successor")
    put(out/"original-run.json",run)
    keys=["seed-%02d"%i for i in range(12)]
    rawname=lambda k:"run159-full-"+ROOT+"-"+k+"-"+ROOT+"-1"
    smallname=lambda k:"run159-receipt-"+ROOT+"-"+k+"-"+ROOT+"-1"
    cname="run159-control-"+ROOT+"-"+ROOT+"-1"
    raw=named_artifacts(ROOT,[rawname(k) for k in keys])
    need(set(raw)=={rawname(k) for k in keys},"At least one actual original full upload is absent; no fresh worker is authorized")
    # Original receipt uploads, if present, can additionally record a late README change.
    # One paginated complete read suffices for optional receipts after all raw have appeared.
    extras={};wanted={smallname(k) for k in keys}|{cname};page=1
    while True:
        endpoint="actions/runs/"+ROOT+"/artifacts?per_page=100&page="+str(page)
        status,doc=read_only_retry("original optional receipt list",lambda:api(endpoint),allow_404=True)
        need(status==200 and isinstance(doc.get("artifacts"),list),"Incomplete original artifact listing")
        rows=doc["artifacts"]
        for row in rows:
            if row["name"] not in wanted:continue
            need(not row["expired"] and str(row["workflow_run"]["id"])==ROOT and row["name"] not in extras,
                 "Duplicate, expired, or misbound original receipt")
            extras[row["name"]]=row
        if len(rows)<100:break
        page+=1
    base={**b,"admin_source_commit":ORIGINAL,"workflow_run":ROOT,"workflow_attempt":"1",
          "parent_run":None,"parent_attempt":"1","parent_phase":None}
    ev=out/"original-evidence";ev.mkdir(exist_ok=True)
    oldmap=None
    if cname in extras:
        with tempfile.TemporaryDirectory() as tmp:
            td=Path(tmp);read_small_artifact(extras[cname],base,"coordinator",td,ev/"original-control-archive.json")
            path=td/"control-map.json";oldmap=get_json(path)
            need(oldmap["source_commit"]==ORIGINAL and oldmap["admin_source_commit"]==ORIGINAL and
                 str(oldmap["root_run"])==ROOT and str(oldmap["workflow_run"])==ROOT and
                 str(oldmap["workflow_attempt"])=="1" and oldmap["phase"]=="design","Wrong original map")
            shutil.copyfile(path,ev/"original-control-map.json")
    tasks={};details={};rule=bool(oldmap and oldmap["rule_change"]);fatal=bool(oldmap and oldmap["science_failed"])
    for i,key in enumerate(keys):
        bound={**base,"task":key,"seed":i}
        meta=raw[rawname(key)]; rec=artifact_receipt(meta,bound,key,"design",ROOT,"1")
        if i==1:
            need((rec["id"],rec["size_in_bytes"],rec["digest"])==SEED01,"Wrong seed01 original full archive")
        with tempfile.TemporaryDirectory() as tmp:
            td=Path(tmp);proof=ev/(key+"-full-read.json")
            download_full_original(rec,td,proof)
            result_path=td/"worker-result.json"; result=get_json(result_path)
            for field in ("source_commit","admin_source_commit","root_run","workflow_run","workflow_attempt",
                          "phase","seed","task","parent_run","parent_phase","parent_attempt"):
                need(result.get(field)==bound.get(field),"Original worker binding mismatch: "+key+" "+field)
            for field in ("scientific_task_complete","science_failed","rule_change","continue_same_original_budget"):
                need(type(result.get(field)) is bool,"Invalid original terminal flag "+key+" "+field)
            saved=ev/(key+"-worker-result.json");shutil.copyfile(result_path,saved)
            ident=identity(result_path); ident["path"]="worker-result.json"
            item=worker_item(bound,rec,result,ident)
            desc={"full_read":identity(proof),"worker_result":identity(saved)}
            if result["scientific_task_complete"]:
                complete=td/"scientific"/key/"design_complete.json"; complete_id=identity(complete)
                if i==1:need((complete_id["bytes"],complete_id["sha256"])==RETURN01,"Wrong completed D3 from seed01")
                copy=ev/(key+"-design-complete.json");shutil.copyfile(complete,copy);desc["actual_design_complete"]=identity(copy)
        previous=[]
        if oldmap and key in oldmap.get("tasks",{}):previous.append(oldmap["tasks"][key])
        if smallname(key) in extras:
            with tempfile.TemporaryDirectory() as tmp:
                td=Path(tmp);receipt=ev/(key+"-original-receipt-archive.json")
                read_small_artifact(extras[smallname(key)],bound,key,td,receipt)
                rp=td/"control-receipt.json";previous.append(get_json(rp))
                dest=ev/(key+"-original-receipt.json");shutil.copyfile(rp,dest);desc["old_receipt"]=identity(dest)
        for orig in previous:
            need(orig["uploaded"]["id"]==rec["id"] and orig["source_commit"]==ORIGINAL and
                 orig["admin_source_commit"]==ORIGINAL and str(orig["root_run"])==ROOT and
                 str(orig["workflow_run"])==ROOT and orig["task"]==key and
                 orig["worker_result_identity"]["sha256"]==item["worker_result_identity"]["sha256"] and
                 orig["scientific_task_complete"]==item["scientific_task_complete"],"原回执与真实raw不一致 "+key)
            rule=rule or orig["rule_change"];fatal=fatal or orig["science_failed"]
        desc["original_receipt_observed"]=smallname(key) in extras
        item["actual_administrative_recovery"]={"bridge_run":b["workflow_run"],"bridge_attempt":b["workflow_attempt"],
            "bridge_admin_commit":b["admin_source_commit"],"recorded_utc":utc(),"evidence":desc}
        tasks[key]=item;details[key]=desc
        rule=rule or item["rule_change"];fatal=fatal or item["science_failed"]
    complete=all(v["scientific_task_complete"] for v in tasks.values())
    nxt=None if rule or fatal else ("refine" if complete else "design")
    control={"schema":"run159-actual-original-parent-map-v1","source_commit":ORIGINAL,
        "admin_source_commit":b["admin_source_commit"],"root_run":ROOT,"workflow_run":b["workflow_run"],
        "workflow_attempt":b["workflow_attempt"],"phase":"design","tasks":tasks,
        "original_source_run":ROOT,"original_source_attempt":"1","original_source_admin":ORIGINAL,
        "missing_current_worker_receipts":[],"original_missing_receipt_uploads":[k for k in keys if smallname(k) not in extras],
        "actual_read_events":GET_EVENTS,"all_actual_current_tasks_complete":complete,
        "science_failed":fatal,"rule_change":rule,"next_phase":nxt,"original_numerical_budget_complete":False,
        "topic_completion_claimed":False}
    put(out/"control-map.json",control)
    put(out/"next-dispatch.json",{"next_phase":nxt,"parent_phase":"design","control_identity":identity(out/"control-map.json")})
    put(out/"recovery-result.json",{"source":ORIGINAL,"source_admin":ORIGINAL,"actual_recovery":b,
        "actual_administrative_source_identities":execution_identity(),
        "actual_recovery_program":identity(Path(__file__)),
        "immutable_seed01_archive":tasks["seed-01"]["uploaded"],"all_source_files":sources,"all_twelve_actual_workers":details,
        "computed_scientific_steps":0,"next_phase_not_yet_dispatched":nxt,"utc":utc()})
    print(json.dumps({"root_run":ROOT,"bridge":b["workflow_run"],"original_workers":len(tasks),"next_phase":nxt}),flush=True)
if __name__=="__main__":main()
