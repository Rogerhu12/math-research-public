#!/usr/bin/env python3
"""One-time administrative recovery of Run157's actual first-wave full uploads.

No scientific module is imported, no numerical state is decoded, and no budget
or scientific completion rule is recomputed. Original artifacts remain parents.
"""
from __future__ import annotations
import argparse,hashlib,json,os,re,sys,tempfile,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path
from run157_admin import (
    Publisher,RulesChanged,bindings,api,utc,put,identity,git,
    validate_scientific_source,canonical_artifact_digest,REPO,TOKEN,API_VERSION,safe,
)
from run157_after_upload import download_full_original,write_outputs

ORIGINAL_RUN="46570754223"
ORIGINAL_ATTEMPT="1"
ORIGINAL_ADMIN="7255a38d9031b52be2c1971e4ce256a00c78c9ec"
ORIGINAL_SOURCE=ORIGINAL_ADMIN
ROOT_RUN=ORIGINAL_RUN
REQUEST_SHA256="c7a75cc86e56700b0dddaabec604339af349c3aa689e43362532f9492929dae8"
COMMON_SHA256="a010a2a6abaf33534f00c51984306e7c297b98e5db4426ef0a4a6bc424030f6c"
AFTER_SHA256="c5967ce1565115a63927fd078a648a9fbd474f55df5f2a5e67a2d504e6fc4497"

def small_json(path):
    path=Path(path)
    size=path.stat().st_size
    if size>=100000:
        raise RuntimeError("Whole JSON exceeds the declared small-text boundary: "+str(path))
    raw=path.read_bytes()
    if len(raw)!=size:
        raise RuntimeError("Whole JSON size changed during reading")
    raw.decode("utf-8")
    return json.loads(raw),identity(path)

def safe_relative(value):
    p=Path(value)
    if p.is_absolute() or ".." in p.parts or not p.parts or str(p)==".":
        raise RuntimeError("Original inventory has an unsafe relative path")
    return p

def same_whole(actual,declared):
    return (isinstance(declared,dict) and actual["bytes"]==declared.get("bytes")
            and actual["sha256"]==declared.get("sha256"))

def paged(path,key):
    rows=[];seen=set();page=1
    while True:
        separator="&" if "?" in path else "?"
        status,doc=api(path+separator+"per_page=100&page="+str(page))
        if status!=200 or not isinstance(doc.get(key),list):
            raise RuntimeError("Original API metadata page is incomplete")
        total=doc.get("total_count")
        batch=doc[key]
        for row in batch:
            if row["id"] in seen:
                raise RuntimeError("Duplicate original API object across pages")
            seen.add(row["id"]);rows.append(row)
        if len(batch)<100:
            if type(total) is int and len(rows)!=total:
                raise RuntimeError("Original API metadata total is incomplete")
            return rows
        page+=1

def original_wave(out):
    status,run=api("actions/runs/"+ORIGINAL_RUN+"/attempts/"+ORIGINAL_ATTEMPT)
    if (status!=200 or str(run.get("id"))!=ORIGINAL_RUN or
        str(run.get("run_attempt"))!=ORIGINAL_ATTEMPT or
        run.get("head_sha")!=ORIGINAL_ADMIN or run.get("status")!="completed"):
        raise RuntimeError("Wait for the actual immutable original wave to finish")
    jobs=paged("actions/runs/"+ORIGINAL_RUN+"/attempts/"+ORIGINAL_ATTEMPT+"/jobs","jobs")
    workers={}
    for job in jobs:
        match=re.fullmatch(r"worker \((\d+)\)",job.get("name",""))
        if not match:
            continue
        seed=int(match.group(1))
        if seed in workers or not 0<=seed<12 or job.get("status")!="completed":
            raise RuntimeError("Original worker metadata is duplicated or still active")
        workers[seed]=job
    if set(workers)!=set(range(12)):
        raise RuntimeError("The complete twelve-worker original wave is not identified")
    artifacts=paged("actions/runs/"+ORIGINAL_RUN+"/artifacts","artifacts")
    chosen={}
    for seed in range(12):
        name="run157-full-%s-seed-%02d-%s-%s"%(ROOT_RUN,seed,ORIGINAL_RUN,ORIGINAL_ATTEMPT)
        hits=[a for a in artifacts if a.get("name")==name]
        if len(hits)!=1:
            raise RuntimeError("Missing or duplicate actual original full upload for "+name)
        item=hits[0]
        if (item.get("expired") is not False or
            str(item.get("workflow_run",{}).get("id"))!=ORIGINAL_RUN or
            not canonical_artifact_digest(item.get("digest"))):
            raise RuntimeError("Original full upload lacks its actual run or whole digest")
        upload=[s for s in workers[seed].get("steps",[])
                if s.get("name")=="Preserve every complete original raw state and report"]
        if len(upload)!=1 or upload[0].get("conclusion")!="success":
            raise RuntimeError("Original successful full upload step is not established")
        chosen[seed]=item
    put(out/"administrative"/"actual-original-run.json",run)
    put(out/"administrative"/"actual-original-jobs.json",{"jobs":jobs})
    put(out/"administrative"/"actual-original-artifacts.json",{"artifacts":artifacts})
    return workers,chosen

def original_source_rows(result,actual):
    # This is the original producer's source check, not a numerical gate.
    if result.get("original_source_identity")!=actual:
        raise RuntimeError("Original worker does not bind the unchanged complete scientific input")

def verify_original_inventory(folder,result):
    path=folder/"full-original-raw-inventory.json"
    if not path.exists():
        if result["scientific_task_complete"]:
            raise RuntimeError("The original completed worker's raw inventory is missing")
        return {"present":False,"original_partial_state_retained_completely":True}
    inv,whole=small_json(path)
    if (inv.get("source_commit")!=ORIGINAL_SOURCE or
        str(inv.get("root_run"))!=ROOT_RUN or inv.get("task")!=result["task"]):
        raise RuntimeError("Original full raw inventory has different provenance")
    seen=set();verified=[]
    for item in inv["objects"]:
        rel=safe_relative(item["relative_path"])
        name=rel.as_posix()
        if name in seen:
            raise RuntimeError("Duplicate original scientific inventory path")
        seen.add(name)
        actual=identity(folder/"scientific"/rel)
        if not same_whole(actual,item):
            raise RuntimeError("A complete original scientific member changed: "+name)
        verified.append({"relative_path":name,"bytes":actual["bytes"],"sha256":actual["sha256"]})
    files={p.relative_to(folder/"scientific").as_posix()
           for p in (folder/"scientific").rglob("*") if p.is_file()}
    if files!=seen:
        raise RuntimeError("The restored original scientific inventory is incomplete")
    return {"present":True,"whole_original_inventory":whole,
            "all_original_scientific_members_match":True,"member_count":len(verified)}

def recover_seed(seed,metadata,job,out,bound,actual_sources):
    task="seed-%02d"%seed
    rec={"id":metadata["id"],"name":metadata["name"],
         "workflow_run":ORIGINAL_RUN,"attempt":ORIGINAL_ATTEMPT,
         "root_run":ROOT_RUN,"source_commit":ORIGINAL_SOURCE,
         "admin_source_commit":ORIGINAL_ADMIN,"phase":"design","task":task,
         "digest":canonical_artifact_digest(metadata["digest"]),
         "size_in_bytes":metadata["size_in_bytes"],
         "actual_uploaded_utc":metadata.get("created_at")}
    folder=out/"original-parents"/task
    restored=out/"administrative"/task/"full-original-restore-receipt.json"
    download_full_original(rec,folder,restored)
    result,wrid=small_json(folder/"worker-result.json")
    if (result.get("source_commit")!=ORIGINAL_SOURCE or
        result.get("admin_source_commit")!=ORIGINAL_ADMIN or
        str(result.get("root_run"))!=ROOT_RUN or result.get("phase")!="design" or
        result.get("seed")!=seed or result.get("task")!=task or
        str(result.get("workflow_run"))!=ORIGINAL_RUN or
        str(result.get("workflow_attempt"))!=ORIGINAL_ATTEMPT):
        raise RuntimeError("Original worker result has different source/root/run/task identity")
    for key in ("scientific_task_complete","continue_same_original_budget","science_failed","rule_change"):
        if type(result.get(key)) is not bool:
            raise RuntimeError("Original worker result lacks its actual boolean "+key)
    original_source_rows(result,actual_sources)
    raw_inventory=verify_original_inventory(folder,result)
    design=folder/"scientific"/task/"design_complete.json"
    complete=result["scientific_task_complete"]
    marker_identity=None
    if design.exists():
        _,marker_identity=small_json(design)
    if complete:
        # Exactly the original producer's genuine completion marker and its
        # own whole identity. Do not infer completion from worker_status,
        # recompute stage steps, parse NPZ, or add any numerical acceptance test.
        progress=result.get("progress",{})
        if (marker_identity is None or progress.get("complete") is not True or
            not same_whole(marker_identity,progress.get("whole_original_complete"))):
            raise RuntimeError("The original claimed design completion marker is missing or changed")
    elif marker_identity is not None:
        raise RuntimeError("Original completion records disagree; preserve and ask root to resolve")
    original_texts=[]
    for rel in ("manifest.json","source_identity.json","D1/complete.json",
                "D2/complete.json","D3/complete.json","worker_status.json"):
        path=folder/"scientific"/task/rel
        if path.exists():
            # Preserve and identify full original records. Their numeric fields
            # do not replace the original worker's completion definition.
            original_texts.append({"relative_path":rel,"whole_original_identity":identity(path)})
    recovery={"workflow_run":bound["workflow_run"],
              "workflow_attempt":bound["workflow_attempt"],
              "admin_source_commit":bound["admin_source_commit"],
              "observed_utc":utc(),"original_job":job["id"],
              "original_job_conclusion":job.get("conclusion"),
              "full_original_restore_receipt":identity(restored),
              "full_original_inventory_review":raw_inventory,
              "original_design_complete_identity":marker_identity,
              "other_original_record_identities":original_texts,
              "original_worker_status_not_used_as_completion_gate":True,
              "scientific_execution":False,"scientific_budget_changed":False}
    original_bound={k:result.get(k) for k in (
        "source_commit","admin_source_commit","root_run","phase","seed","task",
        "workflow_run","workflow_attempt","parent_run","parent_attempt","parent_phase")}
    item={**original_bound,"uploaded":rec,"worker_result_identity":wrid,
          "actual_worker_result_provenance_valid":True,
          "scientific_task_complete":complete,
          "continue_same_original_budget":result["continue_same_original_budget"],
          "science_failed":result["science_failed"],"rule_change":result["rule_change"],
          "actual_error":result.get("actual_error"),"topic_completion_claimed":False,
          "full_artifact_precedes_this_receipt":True,
          "administrative_recovery":recovery}
    receipt=out/"recovered-receipts"/task/"control-receipt.json"
    put(receipt,item)
    return item,{"task":task,"original_uploaded":rec,
                 "original_worker_result":wrid,"recovered_receipt":identity(receipt),
                 "scientific_task_complete":complete,
                 "continue_same_original_budget":item["continue_same_original_budget"],
                 "science_failed":item["science_failed"],"rule_change":item["rule_change"]}

def optional_original_step_log(out):
    """Read at most one complete independently stored small step-10 log."""
    target=out/"administrative"/"original-step10-log-review.json"
    archive=None
    try:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self,*args,**kwargs):return None
        opener=urllib.request.build_opener(NoRedirect())
        url="https://api.github.com/repos/"+REPO+"/actions/runs/"+ORIGINAL_RUN+"/attempts/"+ORIGINAL_ATTEMPT+"/logs"
        req=urllib.request.Request(url,headers={
            "Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
            "X-GitHub-Api-Version":API_VERSION})
        try:
            response=opener.open(req,timeout=60)
        except urllib.error.HTTPError as exc:
            if exc.code not in (301,302,303,307):raise
            location=exc.headers.get("Location")
        else:
            response.close()
            raise RuntimeError("Expected original log archive redirect")
        parsed=urllib.parse.urlparse(location or "")
        host=(parsed.hostname or "").lower()
        if parsed.scheme!="https" or not any(host.endswith(s) for s in (
                ".blob.core.windows.net",".actions.githubusercontent.com",
                ".githubusercontent.com",".amazonaws.com")):
            raise RuntimeError("Unexpected original log archive host")
        fd,name=tempfile.mkstemp(prefix="run157-original-logs-",suffix=".zip")
        os.close(fd);archive=Path(name);h=hashlib.sha256();count=0
        # Whole raw archive streams only on this public administrative runner.
        # No GitHub token is forwarded to the signed storage URL.
        with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as response,archive.open("wb") as f:
            if response.status!=200:raise RuntimeError("Original log archive download failed")
            while True:
                block=response.read(1024*1024)
                if not block:break
                f.write(block);h.update(block);count+=len(block)
        with zipfile.ZipFile(archive) as z:
            candidates=[i for i in z.infolist() if not i.is_dir() and
                        "Record the actual original upload by ordinary git" in i.filename and
                        i.filename.endswith(".txt")]
            metadata=[{"path":i.filename,"bytes":i.file_size,"compressed_bytes":i.compress_size}
                      for i in candidates]
            small=sorted((i for i in candidates if i.file_size<100000),key=lambda i:i.filename)
            report={"original_run":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
                    "archive_bytes":count,"archive_sha256":h.hexdigest(),
                    "candidate_member_metadata":metadata,"scientific_execution":False,
                    "continuation_gate":False}
            if small:
                member=small[0];raw=z.read(member)
                if len(raw)!=member.file_size:raise RuntimeError("Whole step-log size differs")
                raw.decode("utf-8")
                file=out/"administrative"/"original-step10-complete.txt"
                with file.open("xb") as f:f.write(raw)
                report.update(whole_member=member.filename,whole_log_identity=identity(file),
                              complete_small_member_read=True)
            else:
                report.update(complete_small_member_read=False,
                              reason="No independently stored step-10 text member is below 100000 bytes")
            put(target,report)
    except Exception as exc:
        put(target,{"original_run":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
                    "nonblocking_log_read_error_type":type(exc).__name__,
                    "continuation_gate":False,"scientific_execution":False})
    finally:
        if archive is not None:archive.unlink(missing_ok=True)

def recover(args):
    out=Path(args.out).resolve();out.mkdir(parents=True,exist_ok=True)
    bound=bindings()
    if (bound["source_commit"]!=ORIGINAL_SOURCE or bound["root_run"]!=ROOT_RUN or
        bound["phase"]!="design" or bound["admin_source_commit"]==ORIGINAL_ADMIN):
        raise RuntimeError("Recovery requires the original S/root and an independently reviewed A2")
    admin=Path(__file__).resolve().parent
    if (identity(admin/"run157_admin.py")["sha256"]!=COMMON_SHA256 or
        identity(admin/"run157_after_upload.py")["sha256"]!=AFTER_SHA256):
        raise RuntimeError("Recovery is not executing the complete reviewed digest fix")
    request,rid=small_json(args.request);config,_=small_json(args.config)
    if rid["bytes"]!=4535 or rid["sha256"]!=REQUEST_SHA256:
        raise RuntimeError("The complete original scientific request changed")
    actual=validate_scientific_source(request)
    continuation=os.environ["RUN157_ADMIN_DISPATCH_REF"]
    if continuation in ("main","visible-larger-root-recovery") or not continuation:
        raise RuntimeError("Root must bind a dedicated reviewed A2 continuation ref")
    status,ref=api("git/ref/heads/"+urllib.parse.quote(continuation,safe=""))
    if status!=200 or ref.get("object",{}).get("sha")!=bound["admin_source_commit"]:
        raise RuntimeError("The actual continuation ref does not identify A2")
    pub=Publisher(out,request,config)
    pub.actual_pull()
    jobs,artifacts=original_wave(out)
    tasks={};summaries=[]
    for seed in range(12):
        item,summary=recover_seed(seed,artifacts[seed],jobs[seed],out,bound,actual)
        tasks[item["task"]]=item;summaries.append(summary)
    expected={"seed-%02d"%i for i in range(12)}
    if set(tasks)!=expected:
        raise RuntimeError("All twelve real original parents must be retained; no fresh-design fallback")
    fatal=any(item["science_failed"] for item in tasks.values())
    rule=any(item["rule_change"] for item in tasks.values())
    complete=all(item["scientific_task_complete"] for item in tasks.values())
    next_phase=None
    if not fatal and not rule:
        if complete:
            next_phase="refine"
        elif all(item["scientific_task_complete"] or item["continue_same_original_budget"]
                 for item in tasks.values()):
            next_phase="design"
    control={"schema":"run157-actual-original-parent-map-v1",
             "source_commit":ORIGINAL_SOURCE,"admin_source_commit":bound["admin_source_commit"],
             "root_run":ROOT_RUN,"workflow_run":bound["workflow_run"],
             "workflow_attempt":bound["workflow_attempt"],"phase":"design",
             "tasks":tasks,"missing_current_worker_receipts":[],
             "all_actual_current_tasks_complete":complete,
             "science_failed":fatal,"rule_change":rule,"next_phase":next_phase,
             "original_numerical_budget_complete":False,"topic_completion_claimed":False,
             "administrative_recovery_of_original_wave":{
                 "original_run":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
                 "original_admin_source_commit":ORIGINAL_ADMIN,
                 "recovery_run":bound["workflow_run"],"recovery_attempt":bound["workflow_attempt"],
                 "recovery_admin_source_commit":bound["admin_source_commit"],"utc":utc(),
                 "old_parent_run_attempt_admin_preserved":True,
                 "full_original_members_restored":True,
                 "scientific_execution":False,"no_missing_receipt_fresh_design_fallback":True}}
    put(out/"control-map.json",control)
    put(out/"next-dispatch.json",{"next_phase":next_phase,"parent_phase":"design",
                                 "control_identity":identity(out/"control-map.json")})
    put(out/"administrative"/"complete-original-recovery.json",{
        "schema":"run157-full-original-upload-administrative-recovery-v1",
        "actual_recovery":bound,"original_run":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
        "unchanged_source":ORIGINAL_SOURCE,"original_admin":ORIGINAL_ADMIN,
        "executed_recovery_source":identity(Path(__file__)),
        "request_identity":rid,"original_complete_source_identities":actual,
        "tasks":summaries,"all_original_parents_present":True,
        "next_phase":next_phase,"scientific_execution":False,
        "no_new_scientific_gate":True,"topic_completion_claimed":False})
    # Optional historical error evidence is never a continuation gate.
    optional_original_step_log(out)
    try:
        pub.publish({**bound,"task":"administrative-recovery",
                     "actual_control_map":identity(out/"control-map.json"),
                     "actual_recovery_record":identity(out/"administrative"/"complete-original-recovery.json"),
                     "original_wave":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
                     "all_twelve_original_parent_artifacts":True,
                     "all_actual_current_tasks_complete":complete,
                     "science_failed":fatal,"rule_change":rule,
                     "next_phase_not_yet_dispatched":next_phase,
                     "original_complete_source_identities":actual,
                     "request_identity":rid,"scientific_execution":False,
                     "topic_completion_claimed":False})
    except RulesChanged:
        control["rule_change"]=True;control["next_phase"]=None
        put(out/"control-map.json",control)
        put(out/"next-dispatch.json",{"next_phase":None,"parent_phase":"design",
                                     "actual_rule_change":True})
        next_phase=None
    except Exception as exc:
        put(out/"administrative"/"actual-recovery-publication-error.json",{
            "type":type(exc).__name__,"error":safe(str(exc)),"utc":utc(),
            "complete_original_parents_and_control_map_retained":True})
    write_outputs({"dispatch_needed":"true" if next_phase else "false",
                   "next_phase":next_phase or "",
                   "all_actual_current_tasks_complete":"true" if complete else "false"})
    return 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",required=True)
    parser.add_argument("--config",required=True)
    parser.add_argument("--out",required=True)
    args=parser.parse_args()
    try:
        return recover(args)
    except Exception as exc:
        out=Path(args.out).resolve();out.mkdir(parents=True,exist_ok=True)
        put(out/"administrative"/"actual-recovery-failure.json",{
            "error_type":type(exc).__name__,"error":safe(str(exc)),"utc":utc(),
            "actual_recovery_run":os.environ.get("GITHUB_RUN_ID"),
            "actual_recovery_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "original_run":ORIGINAL_RUN,"original_attempt":ORIGINAL_ATTEMPT,
            "scientific_execution":False,"no_original_member_deleted":True,
            "dispatch_authorized_by_this_record":False})
        print("Original-parent recovery stopped; all restored originals are retained:",safe(str(exc)),flush=True)
        return 1

if __name__=="__main__":
    sys.exit(main())
