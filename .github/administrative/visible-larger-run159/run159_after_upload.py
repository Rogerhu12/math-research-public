#!/usr/bin/env python3
"""Run159 actual full artifact receipts, original-parent restoration and continuation."""
from __future__ import annotations
import argparse,hashlib,json,os,shutil,stat,sys,tempfile,time,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path
from run159_admin import (Publisher,RulesChanged,bindings,api,utc,put,get_json,identity,
    inventory,dispatch,validate_scientific_source,REPO,TOKEN,API_VERSION,safe,
    canonical_artifact_digest)
from run159_producer import artifact_name

GET_EVENTS=[]

def read_only_retry(label,read,*,allow_404=False):
    delays=(2,4,8,16,32,60)
    for n in range(len(delays)+1):
        try:
            return read()
        except (urllib.error.URLError,TimeoutError,ConnectionError) as exc:
            status=getattr(exc,"code",None)
            headers=getattr(exc,"headers",{}) or {}
            limited=(status==403 and (headers.get("Retry-After") or headers.get("X-RateLimit-Remaining")=="0"))
            transient=(status is None or status in (408,429,500,502,503,504) or
                       (allow_404 and status==404) or limited)
            GET_EVENTS.append({"utc":utc(),"operation":label,"attempt":n+1,
                "http_status":status,"type":type(exc).__name__,"read_only":True})
            if not transient or n==len(delays):
                raise
            delay=delays[n]
            retry=headers.get("Retry-After","")
            if str(retry).isdigit():delay=max(delay,int(retry))
            reset=headers.get("X-RateLimit-Reset","")
            if limited and str(reset).isdigit():delay=max(delay,int(reset)-int(time.time())+1)
            time.sleep(max(1,delay))

def artifact_metadata(rec):
    status,doc=read_only_retry("artifact metadata "+str(rec["id"]),
        lambda:api("actions/artifacts/"+str(rec["id"])),allow_404=True)
    if (status!=200 or doc["id"]!=rec["id"] or doc["name"]!=rec["name"] or
        str(doc.get("workflow_run",{}).get("id"))!=str(rec["workflow_run"]) or
        doc.get("expired") is not False):
        raise RuntimeError("Actual artifact metadata does not match its immutable receipt")
    actual_digest=canonical_artifact_digest(doc.get("digest"))
    expected_digest=canonical_artifact_digest(rec.get("digest"))
    if actual_digest and expected_digest and actual_digest!=expected_digest:
        raise RuntimeError("Actual full artifact digest changed")
    return doc

def download_full_original(rec,destination,receipt_out):
    """Read and verify the full original ZIP; only GETs may be retried."""
    metadata=artifact_metadata(rec)
    expected_digest=canonical_artifact_digest(metadata.get("digest"))
    if expected_digest is None:
        raise RuntimeError("The actual complete artifact lacks its API whole-archive digest")
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kw):return None
    opener=urllib.request.build_opener(NoRedirect())
    fd,zname=tempfile.mkstemp(prefix="run159-original-",suffix=".zip")
    os.close(fd);zp=Path(zname)
    try:
        def read_archive_once():
            req=urllib.request.Request(
                "https://api.github.com/repos/"+REPO+"/actions/artifacts/"+str(rec["id"])+"/zip",
                headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
                         "X-GitHub-Api-Version":API_VERSION})
            try:
                response=opener.open(req,timeout=60)
            except urllib.error.HTTPError as exc:
                if exc.code not in (301,302,303,307,308):raise
                location=exc.headers.get("Location")
            else:
                response.close()
                raise RuntimeError("Expected the actual artifact redirect")
            parsed=urllib.parse.urlparse(location or "")
            host=(parsed.hostname or "").lower()
            allowed=any(host.endswith(s) for s in (
                ".blob.core.windows.net",".actions.githubusercontent.com",
                ".githubusercontent.com",".amazonaws.com"))
            if parsed.scheme!="https" or not allowed:
                raise RuntimeError("Unexpected original artifact host; no token forwarded")
            h=hashlib.sha256();size=0
            # A retry truncates our temporary ZIP and starts the SAME complete
            # actual artifact again. GitHub authorization never leaves its API.
            with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as r,zp.open("wb") as f:
                if r.status!=200:raise RuntimeError("Original full artifact download failed")
                while True:
                    chunk=r.read(1024*1024)
                    if not chunk:break
                    h.update(chunk);size+=len(chunk);f.write(chunk)
            return size,h.hexdigest()
        size,archive_sha=read_only_retry("full artifact GET "+str(rec["id"]),read_archive_once,allow_404=True)
        if size!=metadata["size_in_bytes"] or expected_digest!="sha256:"+archive_sha:
            raise RuntimeError("Downloaded complete original archive failed its actual digest")
        destination=Path(destination);destination.mkdir(parents=True,exist_ok=True)
        files=[]
        with zipfile.ZipFile(zp) as z:
            for info in z.infolist():
                rel=Path(info.filename)
                if rel.is_absolute() or ".." in rel.parts or not rel.parts:
                    raise RuntimeError("Unsafe member in the original archive")
                if stat.S_ISLNK(info.external_attr>>16):
                    raise RuntimeError("An unexpected archive symlink cannot replace an original file")
                target=destination/rel
                if info.is_dir():target.mkdir(parents=True,exist_ok=True);continue
                target.parent.mkdir(parents=True,exist_ok=True)
                if target.exists():
                    raise RuntimeError("Original artifact restore would overwrite an existing file")
                with z.open(info) as rf,target.open("wb") as wf:
                    shutil.copyfileobj(rf,wf,1024*1024)
                files.append({"path":str(rel),"whole_identity":identity(target)})
        put(receipt_out,{"actual_artifact":rec,"actual_metadata":metadata,
            "actual_full_archive_bytes":size,"actual_full_archive_sha256":archive_sha,
            "all_original_members_restored":True,"member_count":len(files),"members":files,
            "actual_read_events":list(GET_EVENTS),
            "completed_utc":utc(),"scientific_budget_or_state_changed":False})
    finally:
        zp.unlink(missing_ok=True)

def named_artifacts(run,names):
    """Bounded read-only propagation wait; exact names and actual run only."""
    names=set(names);found={}
    delays=(2,4,8,16,32,60)
    for attempt in range(len(delays)+1):
        observed={};page=1
        while True:
            endpoint="actions/runs/"+str(run)+"/artifacts?per_page=100&page="+str(page)
            status,doc=read_only_retry("artifact list "+str(run),lambda:api(endpoint),allow_404=True)
            if status!=200 or not isinstance(doc.get("artifacts"),list):
                raise RuntimeError("Incomplete actual workflow artifact list")
            rows=doc["artifacts"]
            for row in rows:
                if row.get("name") not in names:continue
                if str(row.get("workflow_run",{}).get("id"))!=str(run):
                    raise RuntimeError("Artifact list changed its actual workflow identity")
                if row.get("expired") is not False:continue
                if row["name"] in observed and observed[row["name"]]["id"]!=row["id"]:
                    raise RuntimeError("More than one actual artifact has the exact original name")
                observed[row["name"]]=row
            if len(rows)<100:break
            page+=1
        found=observed
        GET_EVENTS.append({"operation":"named original artifacts","workflow_run":str(run),
                           "attempt":attempt+1,"observed_utc":utc(),"read_only":True,
                           "required_names":sorted(names),"missing_names":sorted(names-set(found))})
        if names<=set(found):break
        if attempt<len(delays):time.sleep(delays[attempt])
    return found

def artifact_receipt(doc,b,task,phase,run,attempt):
    return {"id":doc["id"],"name":doc["name"],"workflow_run":str(run),
            "attempt":str(attempt),"root_run":b["root_run"],
            "source_commit":b["source_commit"],"admin_source_commit":b["admin_source_commit"],
            "phase":phase,"task":task,
            "digest":canonical_artifact_digest(doc.get("digest")),
            "size_in_bytes":doc["size_in_bytes"],"actual_api_created_at":doc.get("created_at"),
            "actual_metadata_observed_utc":utc()}

def fetch_control(args):
    b=bindings()
    if not b["parent_run"]:
        raise RuntimeError("No actual preceding control-map run was declared")
    name="run159-control-%s-%s-%s"%(b["root_run"],b["parent_run"],b["parent_attempt"])
    found=named_artifacts(b["parent_run"],[name])
    if name not in found:
        raise RuntimeError("Actual preceding control artifact remains unavailable; no fresh input is authorized")
    rec=artifact_receipt(found[name],b,"coordinator",b["parent_phase"],
                         b["parent_run"],b["parent_attempt"])
    out=Path(args.out)
    read_receipt=out.parent/("run159-control-read-"+b["parent_run"]+"-"+b["parent_attempt"]+".json")
    download_full_original(rec,out,read_receipt)
    m=get_json(out/"control-map.json")
    if (m.get("source_commit")!=b["source_commit"] or str(m.get("root_run"))!=b["root_run"] or
        str(m.get("workflow_run"))!=b["parent_run"] or
        str(m.get("workflow_attempt"))!=b["parent_attempt"] or
        m.get("phase")!=b["parent_phase"]):
        raise RuntimeError("The whole actual control map differs from the declared parent")
    # The old map's own administrative source is preserved in its full bytes.
    # It is never rewritten into the current executor identity.

def fetch_receipts(args):
    b=bindings();out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    keys=["seed-%02d"%i for i in range(12)] if b["phase"]=="design" else [b["phase"]]
    names={key:"run159-receipt-%s-%s-%s-%s"%
                 (b["root_run"],key,b["workflow_run"],b["workflow_attempt"]) for key in keys}
    found=named_artifacts(b["workflow_run"],names.values());errors={}
    for key,name in names.items():
        if name not in found:continue
        rec=artifact_receipt(found[name],b,key,b["phase"],b["workflow_run"],b["workflow_attempt"])
        try:
            download_full_original(rec,out/key,out/("read-"+key+".json"))
        except Exception as exc:
            # Coordinate may independently recover this exact worker's whole
            # raw artifact; failure here never authorizes fresh science.
            errors[key]={"type":type(exc).__name__,"error":safe(exc)}
    put(out/"actual-receipt-downloads.json",{
        "workflow_run":b["workflow_run"],"workflow_attempt":b["workflow_attempt"],
        "missing_names":sorted(set(names.values())-set(found)),
        "actual_read_errors":errors,"actual_read_events":list(GET_EVENTS)})

def worker_item(b,rec,result,worker_identity):
    valid=bool(result and result.get("source_commit")==b["source_commit"] and
               str(result.get("root_run"))==b["root_run"] and
               result.get("task")==b["task"] and
               str(result.get("workflow_run"))==b["workflow_run"] and
               str(result.get("workflow_attempt"))==b["workflow_attempt"])
    return {**b,"uploaded":rec,"worker_result_identity":worker_identity,
            "actual_worker_result_provenance_valid":valid,
            "scientific_task_complete":bool(valid and result.get("scientific_task_complete")),
            "continue_same_original_budget":bool(valid and result.get("continue_same_original_budget")),
            "science_failed":bool(not valid or result.get("science_failed")),
            "rule_change":bool(valid and result.get("rule_change")),
            "actual_error":result.get("actual_error") if valid else {"type":"MissingActualWorkerResult"},
            "topic_completion_claimed":False,"full_artifact_precedes_this_receipt":True}

def recover_raw_receipts(b,keys,out):
    names={key:"run159-full-%s-%s-%s-%s"%
                 (b["root_run"],key,b["workflow_run"],b["workflow_attempt"]) for key in keys}
    if not names:return {},{}
    found=named_artifacts(b["workflow_run"],names.values());recovered={};errors={}
    directory=Path(out)/"recovered-original-receipts";directory.mkdir(parents=True,exist_ok=True)
    for key,name in names.items():
        if name not in found:
            errors[key]={"type":"ActualFullArtifactStillUnavailable","expected_name":name}
            continue
        actual_bound={**b,"task":key,"seed":int(key[5:]) if key.startswith("seed-") else 0}
        rec=artifact_receipt(found[name],actual_bound,key,b["phase"],b["workflow_run"],b["workflow_attempt"])
        try:
            # All original members are restored together. The temporary full
            # copy does not get recursively packed into each control artifact.
            # Its unchanged actual public artifact remains the scientific parent.
            with tempfile.TemporaryDirectory(prefix="run159-recover-raw-") as tmp:
                read_receipt=directory/(key+"-full-read.json")
                download_full_original(rec,Path(tmp),read_receipt)
                wr=Path(tmp)/"worker-result.json"
                if not wr.is_file():
                    raise RuntimeError("Actual complete raw artifact lacks its original worker-result")
                result=get_json(wr);original_identity=identity(wr)
                saved=directory/(key+"-original-worker-result.json")
                shutil.copyfile(wr,saved)
                item=worker_item(actual_bound,rec,result,original_identity)
                item["actual_administrative_recovery"]={
                    "observed_utc":utc(),"recovery_run":os.environ["GITHUB_RUN_ID"],
                    "recovery_attempt":os.environ.get("GITHUB_RUN_ATTEMPT","1"),
                    "recovery_admin_commit":os.environ["RUN159_ADMIN_SOURCE_COMMIT"],
                    "complete_archive_read_receipt":identity(read_receipt),
                    "unchanged_original_worker_result":identity(saved),
                    "completion_flags_taken_only_from_original_worker_result":True,
                    "no_scientific_step_or_stage_count_added":True}
                put(directory/(key+"-control-receipt.json"),item)
                recovered[key]=item
        except Exception as exc:
            errors[key]={"type":type(exc).__name__,"error":safe(exc)}
    return recovered,errors


def write_outputs(values):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            for k,v in values.items():f.write(k+"="+str(v or "")+"\n")

def restore(args):
    b=bindings(); out=Path(os.environ.get("RUN159_OUTPUT","run159-output")).resolve()
    receipts=Path(os.environ.get("RUN159_PARENT_RECEIPTS_DIR","incoming-receipts")).resolve()
    receipts.mkdir(parents=True,exist_ok=True)
    control=Path(args.control) if args.control else None
    if control is None:
        if b["phase"]!="design" or b["parent_run"]:
            raise RuntimeError("Only a new design wave can start without original parents")
        out.mkdir(parents=True,exist_ok=True)
        write_outputs({"parent_run":"","parent_attempt":"1","parent_phase":""})
        return
    m=get_json(control)
    if m["source_commit"]!=b["source_commit"] or str(m["root_run"])!=b["root_run"]:
        raise RuntimeError("Control map is not this unchanged original scientific input")
    tasks=m["tasks"]
    if b["phase"]=="design":
        chosen=tasks.get(b["task"])
        if chosen is None:
            raise RuntimeError("The declared original control parent lacks this seed; preserve the administrative gap, never start a fresh design")
        rec=chosen["uploaded"]
        download_full_original(rec,out,receipts/"restored-full-archive.json")
        put(receipts/"selected"/"control-receipt.json",chosen)
        write_outputs({"parent_run":rec["workflow_run"],"parent_attempt":rec["attempt"],
                       "parent_phase":"design"})
        return
    if b["phase"]=="refine" and "refine" not in tasks:
        root=Path(os.environ["RUN159_DESIGN_PARENTS_DIR"]).resolve()
        for seed in range(12):
            key="seed-%02d"%seed; item=tasks.get(key)
            if not item or not item["scientific_task_complete"]:
                raise RuntimeError("All twelve actual D3 parents must precede the sole freeze")
            rec=item["uploaded"]
            download_full_original(rec,root/key,receipts/key/"restored-full-archive.json")
            put(receipts/key/"control-receipt.json",item)
        out.mkdir(parents=True,exist_ok=True)
        write_outputs({"parent_run":m["workflow_run"],"parent_attempt":m["workflow_attempt"],
                       "parent_phase":"design"})
        return
    key=b["phase"]
    if key not in tasks:
        if key=="audit" and tasks.get("refine",{}).get("scientific_task_complete"):
            key="refine"
        else:raise RuntimeError("Missing actual original continuation parent")
    item=tasks[key];rec=item["uploaded"]
    download_full_original(rec,out,receipts/"restored-full-archive.json")
    put(receipts/"selected"/"control-receipt.json",item)
    write_outputs({"parent_run":rec["workflow_run"],"parent_attempt":rec["attempt"],
                   "parent_phase":key})

def record(args):
    b=bindings();out=Path(os.environ.get("RUN159_OUTPUT","run159-output")).resolve()
    request=get_json(args.request);config=get_json(args.config)
    actual=validate_scientific_source(request)
    aid=os.environ.get("RUN159_ARTIFACT_ID")
    if not aid:raise RuntimeError("No actual successful full artifact upload")
    expected=artifact_name(b)
    rec={"id":int(aid),"name":expected,"workflow_run":b["workflow_run"],
         "attempt":b["workflow_attempt"],"root_run":b["root_run"],
         "source_commit":b["source_commit"],"admin_source_commit":b["admin_source_commit"],
         "phase":b["phase"],"task":b["task"],
         "digest":canonical_artifact_digest(os.environ.get("RUN159_ARTIFACT_DIGEST")),
         "url":os.environ.get("RUN159_ARTIFACT_URL") or None,
         "actual_uploaded_utc":utc()}
    doc=artifact_metadata(rec);rec["size_in_bytes"]=doc["size_in_bytes"]
    wr=out/"worker-result.json"
    result=get_json(wr) if wr.exists() else None
    item=worker_item(b,rec,result,identity(wr) if wr.exists() else None)
    item["actual_read_events"]=list(GET_EVENTS)
    put(out/"administrative"/"control-receipt.json",item)
    # The full raw artifact is already immutable. This small receipt is uploaded
    # separately by the workflow, so its actual ID is never presumed in itself.
    pub=Publisher(out,request,config)
    summary={"task":b["task"],**b,"actual_uploaded_artifact":rec,
             "actual_original_worker_result":{k:item[k] for k in (
                 "worker_result_identity","actual_worker_result_provenance_valid",
                 "scientific_task_complete","continue_same_original_budget",
                 "science_failed","rule_change","actual_error")},
             "original_complete_source_identities":actual,"request_identity":identity(args.request),
             "topic_completion_claimed":False}
    try:pub.publish(summary)
    except RulesChanged:
        item["rule_change"]=True;item["continue_same_original_budget"]=False
        put(out/"administrative"/"control-receipt.json",item)
        return 2
    except Exception as exc:
        put(out/"administrative"/"actual-after-upload-publication-error.json",
            {"type":type(exc).__name__,"error":safe(str(exc)),"utc":utc(),
             "actual_full_artifact_and_receipt_retained":True})
    return 0

def coordinate(args):
    b=bindings();request=get_json(args.request);config=get_json(args.config)
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    prior=get_json(args.control) if args.control else None
    tasks=dict(prior.get("tasks",{})) if prior else {}
    if prior and (prior["source_commit"]!=b["source_commit"] or str(prior["root_run"])!=b["root_run"]):
        raise RuntimeError("Coordinator inherited a different original input")
    expected={"seed-%02d"%i for i in range(12)} if b["phase"]=="design" else {b["phase"]}
    found=set(); fatal=False; rule=False
    for p in sorted(Path(args.receipts).rglob("control-receipt.json")):
        item=get_json(p);key=item["task"]
        if key not in expected:continue
        if key in found:raise RuntimeError("Duplicate actual worker receipt in this wave")
        if (str(item["workflow_run"])!=b["workflow_run"] or
            str(item["workflow_attempt"])!=b["workflow_attempt"] or
            item["source_commit"]!=b["source_commit"] or
            str(item["root_run"])!=b["root_run"]):
            raise RuntimeError("Receipt belongs to a different actual wave")
        artifact_metadata(item["uploaded"])
        tasks[key]=item;found.add(key)
        fatal=fatal or item["science_failed"]
        rule=rule or item["rule_change"]
    recovered,recovery_errors=recover_raw_receipts(b,sorted(expected-found),out)
    for key,item in recovered.items():
        tasks[key]=item;found.add(key)
        fatal=fatal or item["science_failed"]
        rule=rule or item["rule_change"]
    missing=sorted(expected-found)
    # A missing current receipt is an administrative gap, even if an older
    # complete parent remains. No new wave may replace unknown actual progress.
    complete=(not missing and all(tasks[k]["scientific_task_complete"] for k in expected))
    next_phase=None
    if not fatal and not rule and not missing:
        if b["phase"]=="design":next_phase="refine" if complete else "design"
        elif b["phase"]=="refine":next_phase="audit" if complete else "refine"
        elif not complete:next_phase="audit"
    control={"schema":"run159-actual-original-parent-map-v1",
             "source_commit":b["source_commit"],"admin_source_commit":b["admin_source_commit"],
             "root_run":b["root_run"],"workflow_run":b["workflow_run"],
             "workflow_attempt":b["workflow_attempt"],"phase":b["phase"],
             "tasks":tasks,"missing_current_worker_receipts":missing,
             "actual_raw_receipt_recoveries":sorted(recovered),
             "actual_recovery_errors":recovery_errors,"administrative_gap":bool(missing),
             "actual_read_events":list(GET_EVENTS),
             "all_actual_current_tasks_complete":complete,
             "science_failed":fatal,"rule_change":rule,"next_phase":next_phase,
             "original_numerical_budget_complete":b["phase"]=="audit" and complete,
             "topic_completion_claimed":False}
    put(out/"control-map.json",control)
    put(out/"next-dispatch.json",{"next_phase":next_phase,"parent_phase":b["phase"],
                                  "control_identity":identity(out/"control-map.json")})
    write_outputs({"dispatch_needed":"true" if next_phase else "false",
                   "next_phase":next_phase or "",
                   "original_numerical_budget_complete":"true" if control["original_numerical_budget_complete"] else "false"})
    pub=Publisher(out,request,config)
    try:
        pub.publish({**b,"task":"coordinator","actual_control_map":identity(out/"control-map.json"),
                     "missing_current_worker_receipts":missing,"science_failed":fatal,
                     "rule_change":rule,"next_phase_not_yet_dispatched":next_phase,
                     "original_numerical_budget_complete":control["original_numerical_budget_complete"],
                     "original_complete_source_identities":validate_scientific_source(request),
                     "topic_completion_claimed":False})
    except RulesChanged:
        control["rule_change"]=True;control["next_phase"]=None
        put(out/"control-map.json",control)
        put(out/"next-dispatch.json",{"next_phase":None,"parent_phase":b["phase"],
                                     "actual_rule_change":True})
        write_outputs({"dispatch_needed":"false","next_phase":""})
    except Exception as exc:
        put(out/"actual-coordinator-publication-error.json",{"error":safe(str(exc)),"utc":utc()})

def dispatch_wave(args):
    b=bindings();out=Path(args.out);config=get_json(args.config);request=get_json(args.request)
    nxt=get_json(out/"next-dispatch.json")
    aid=os.environ.get("RUN159_CONTROL_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual control-map upload must precede dispatch")
    name="run159-control-%s-%s-%s"%(b["root_run"],b["workflow_run"],b["workflow_attempt"])
    rec={"id":int(aid),"name":name,"workflow_run":b["workflow_run"],
         "attempt":b["workflow_attempt"],"source_commit":b["source_commit"],
         "root_run":b["root_run"],"digest":canonical_artifact_digest(os.environ.get("RUN159_CONTROL_ARTIFACT_DIGEST"))}
    artifact_metadata(rec)
    pub=Publisher(out,request,config)
    # A new actual rule change blocks only execution under the old rules; all
    # original state is already uploaded for root to resume under the new rules.
    pub.actual_pull()
    result={"actual_control_artifact":rec,"actual_dispatched":False,
            "topic_completion_claimed":False}
    if nxt["next_phase"]:
        attempted=out/"dispatch-attempted.json"
        if attempted.exists():
            raise RuntimeError("This successor dispatch was already attempted; reconcile its actual receipt")
        put(attempted,{"attempted_utc":utc(),"bound":b,"actual_control_artifact":rec,
                       "next_phase":nxt["next_phase"],"parent_phase":nxt["parent_phase"],
                       "single_POST":True,"accepted_or_child_started_not_yet_known":True})
        try:
            result["dispatch_receipt"]=dispatch(b,nxt["next_phase"],nxt["parent_phase"],config)
        except BaseException as exc:
            put(out/"actual-dispatch-error.json",{
                "utc":utc(),"actual_error":safe(exc),"type":type(exc).__name__,
                "dispatch_attempt":identity(attempted),
                "dispatch_acceptance_unknown":True,"automatic_POST_retry":False})
            raise
        result["actual_dispatched"]=True
    put(out/"actual-dispatch-receipt.json",result)
    try:pub.publish({**b,"task":"coordinator",**result,
                     "original_complete_source_identities":validate_scientific_source(request),
                     "topic_completion_claimed":False})
    except Exception as exc:
        put(out/"actual-dispatch-publication-error.json",{"error":safe(str(exc)),"utc":utc()})
    print(json.dumps(result),flush=True)

def task_name(args):
    write_outputs({"task":bindings()["task"]})

def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest="command",required=True)
    s.add_parser("task-name")
    for name in ("fetch-control","fetch-receipts"):
        a=s.add_parser(name);a.add_argument("--out",required=True)
    r=s.add_parser("restore");r.add_argument("--control")
    for name in ("record","coordinate","dispatch-wave"):
        a=s.add_parser(name);a.add_argument("--request",required=True);a.add_argument("--config",required=True)
        if name!="record":a.add_argument("--out",required=True)
        if name=="coordinate":
            a.add_argument("--receipts",required=True);a.add_argument("--control")
    a=p.parse_args()
    return {"restore":restore,"record":record,"coordinate":coordinate,"dispatch-wave":dispatch_wave,"task-name":task_name,"fetch-control":fetch_control,"fetch-receipts":fetch_receipts}[a.command](a)

if __name__=="__main__":sys.exit(main() or 0)
