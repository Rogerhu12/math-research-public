#!/usr/bin/env python3
"""One original Run163 seed00 reconstruction after the documented hosted-runner loss.
Administrative code only: no scientific import, replacement state, or new budget.
"""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, sys, tempfile, traceback, threading, time
from pathlib import Path
from urllib.parse import quote, urlparse
import run163_admin as R
import run163_after_upload as A

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SPEC=HERE/"run163-lost-runner-recovery-spec.json"
MANIFEST=HERE/"run163-lost-runner-recovery-manifest.json"
REQUEST="topics/visible-flex-larger-amplitude/computations/run163-periodic-torus-request.json"
CONFIG=HERE/"run163-admin-config.json"
WORKFLOW="visible-larger-run163-lost-runner-recovery.yml"
STANDARD="visible-larger-run163-periodic-torus.yml"
AUTH="RECONSTRUCT_ONLY_ORIGINAL_RUN163_SEED00"
SEED="seed-00"
SOURCE="ec15f4cfd2cfd82484cd9eb3f7cb9cb1effb633e"
OLD_ADMIN="a3010f44b1cf3d61b83774b1273dd241142edb03"
ORIGINAL_RUN="46643287633"
GET_LOG=R.GET_EVENTS
RULES=None

class AdministrativeGap(RuntimeError):
    pass

def require(condition,message):
    if not condition: raise AdministrativeGap(message)

def whole(path):
    path=Path(path); data=path.read_bytes()
    return {"path":str(path),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),
            "git_blob_sha":hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()}

def same_identity(got,expected):
    return all(got.get(k)==expected.get(k) for k in ("bytes","sha256","git_blob_sha"))

def require_file(base,pin):
    p=Path(base)/pin["path"]
    got=whole(p)
    require(same_identity(got,pin),"Complete file identity differs: "+pin["path"])
    return {"expected":pin,"actual":got}

def canonical(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),
                                     ensure_ascii=True,allow_nan=False).encode()).hexdigest()

def output(values):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a",encoding="utf-8") as f:
            for key,value in values.items():
                value="" if value is None else str(value)
                require("\n" not in value and "\r" not in value,"Invalid workflow output")
                f.write(key+"="+value+"\n")


class RuleMonitor:
    """An independent owned ordinary checkout during potentially long full GETs."""
    def __init__(self,out,request):
        self.out=Path(out);self.config=R.get_json(CONFIG)
        self.pub=R.Publisher(self.out,request,self.config)
        self.stopped=threading.Event();self.fatal=None;self.events=[]
        self.pub.actual_pull()
        self.thread=threading.Thread(target=self.watch,name="run163-actual-rule-pulls",daemon=True)
        self.thread.start()
    def check(self):
        if self.fatal is not None:raise self.fatal
        age=time.monotonic()-self.pub.last_successful_pull_monotonic
        if age>self.config["max_rule_pull_age_seconds"]:
            raise R.InfrastructureRetry("Recovery administration has no successful rule pull within one hour")
    def watch(self):
        retry_after=0.0
        while not self.stopped.wait(15):
            now=time.monotonic()
            age=now-self.pub.last_successful_pull_monotonic
            if age>self.config["max_rule_pull_age_seconds"]:
                self.fatal=R.InfrastructureRetry("Actual recovery rule-pull deadline expired")
                return
            if age<self.config["publication_interval_seconds"] or now<retry_after:continue
            try:
                self.pub.actual_pull()
            except R.RulesChanged as exc:
                self.fatal=exc
                return
            except Exception as exc:
                self.events.append({"observed_utc":R.utc(),"actual_error":R.safe(exc),
                                    "type":type(exc).__name__,"successful_pull_clock_advanced":False})
                try:R.put(self.out/"actual-rule-retry-errors.json",self.events)
                except Exception:pass
                retry_after=time.monotonic()+self.config["publication_retry_seconds"]
    def stop(self):
        self.stopped.set()
        while self.thread.is_alive():
            self.thread.join(timeout=30)
            self.check()
        self.check()

def start_rules(out,request):
    global RULES
    require(RULES is None,"One command has one actual rule-pull monitor")
    RULES=RuleMonitor(Path(out)/"actual-ordinary-rule-monitor",request)

def check_rules():
    if RULES is not None:RULES.check()

def api_document(path):
    check_rules()
    status,doc=R.api(path)
    check_rules()
    require(status==200,"Incomplete actual GET: "+path)
    return doc

def pages(path,key):
    rows=[]; number=1; expected=None
    while True:
        suffix=("&" if "?" in path else "?")+"per_page=100&page="+str(number)
        doc=api_document(path+suffix)
        if key is None:
            require(isinstance(doc,list),"Expected complete annotation page")
            batch=doc
        else:
            require(isinstance(doc,dict) and isinstance(doc.get(key),list),
                    "Expected complete actual "+key+" page")
            batch=doc[key]
            if "total_count" in doc:
                require(type(doc["total_count"]) is int,"Invalid total count")
                if expected is None: expected=doc["total_count"]
                require(doc["total_count"]==expected,"Actual list changed during its complete read")
        rows.extend(batch)
        if len(batch)<100:break
        number+=1
    if expected is not None:require(len(rows)==expected,"Actual metadata pagination was incomplete")
    ids=[x["id"] for x in rows if isinstance(x,dict) and "id" in x]
    require(len(ids)==len(set(ids)),"Duplicate identities in actual metadata list")
    return rows

def verify_ref(b):
    ref=os.environ["RUN163_ADMIN_DISPATCH_REF"]
    require(ref not in ("main","visible-larger-root-recovery"),"Recovery needs its reviewed dedicated ref")
    doc=api_document("git/ref/heads/"+quote(ref,safe=""))
    require(doc.get("object",{}).get("sha")==b["admin_source_commit"],
            "Actual dispatch branch no longer equals the exact reviewed A2")
    return doc

def verify_runtime(directory):
    b=R.bindings();spec=R.get_json(SPEC)
    require(b["source_commit"]==SOURCE and b["root_run"]==ORIGINAL_RUN,
            "Recovery is restricted to the unchanged original Run163 input")
    require(b["phase"]=="design" and b["seed"]==0 and b["task"]==SEED,
            "This workflow can execute only original design seed00")
    require(b["workflow_attempt"]=="1","A rerun cannot silently replace a recovery attempt")
    require(os.environ.get("RUN163_RECOVERY_AUTHORIZATION")==AUTH,
            "Explicit root workflow-dispatch authorization is absent")
    require(spec["status"]=="INACTIVE_UNTIL_EXPLICIT_ROOT_WORKFLOW_DISPATCH",
            "The fixed recovery specification was unexpectedly edited")
    require(spec["original_source_commit"]==SOURCE and spec["original_admin_commit"]==OLD_ADMIN,
            "Original immutable inputs were changed")
    supplied=os.environ.get("RUN163_RECOVERY_MANIFEST_SHA256","")
    actual_manifest=whole(MANIFEST)
    require(len(supplied)==64 and supplied==actual_manifest["sha256"],
            "Actual complete recovery manifest differs from the root-reviewed CLI binding")
    manifest=R.get_json(MANIFEST)
    own_rows=[require_file(ROOT,p) for p in manifest["recovery_files"]]
    old_root=Path(os.environ["RUN163_ORIGINAL_ADMIN_DIR"]).resolve()
    require(R.git(old_root,["rev-parse","HEAD"]).stdout.strip()==OLD_ADMIN,
            "The third, original administrative checkout has the wrong immutable HEAD")
    old_rows=[require_file(old_root,p) for p in spec["original_administrative_files"]]
    current_rows=[require_file(ROOT,p) for p in spec["current_unchanged_administrative_files"]]
    request=R.get_json(REQUEST)
    source_rows=[require_file(Path.cwd(),p) for p in spec["original_scientific_files"]]
    R.validate_scientific_source(request)
    require(request["complete_sources"]==spec["original_request_complete_sources"],
            "The original request's entire source list changed")
    require(R.get_json(CONFIG)["dependencies"]==request["environment"]["pip_arguments"],
            "The original complete pinned environment changed")
    current=api_document("actions/runs/"+b["workflow_run"])
    require(str(current.get("id"))==b["workflow_run"] and
            current.get("head_sha")==b["admin_source_commit"] and
            str(current.get("run_attempt"))==b["workflow_attempt"] and
            current.get("path")==".github/workflows/"+WORKFLOW and
            current.get("event")=="workflow_dispatch",
            "Actual current workflow run/attempt/source is not this recovery executor")
    ref=verify_ref(b)
    doc={"schema":"run163-lost-runner-executed-administration-v1","observed_utc":R.utc(),
         "actual_pid":os.getpid(),"bound":b,"actual_current_run":current,
         "actual_dispatch_ref":ref,"actual_scientific_checkout_HEAD":SOURCE,
         "actual_original_admin_checkout_HEAD":OLD_ADMIN,
         "actual_current_admin_checkout_HEAD":b["admin_source_commit"],
         "complete_recovery_manifest":actual_manifest,"complete_specification":whole(SPEC),
         "complete_recovery_files":own_rows,"complete_original_admin_files":old_rows,
         "unchanged_current_admin_files":current_rows,"complete_original_scientific_files":source_rows,
         "no_scientific_import_or_execution_by_helper":True,
         "scientific_source_budget_or_environment_changed":False}
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    R.put(directory/"actual-runtime.json",doc)
    return b,spec,request

def artifact_record(doc,b,task,phase,attempt):
    require(doc.get("expired") is False,"Actual full artifact expired")
    return {"id":doc["id"],"name":doc["name"],"workflow_run":str(doc["workflow_run"]["id"]),
            "attempt":str(attempt),"root_run":ORIGINAL_RUN,"source_commit":SOURCE,
            "admin_source_commit":doc["workflow_run"]["head_sha"],"phase":phase,"task":task,
            "digest":R.canonical_artifact_digest(doc.get("digest")),
            "size_in_bytes":doc["size_in_bytes"],"actual_metadata_observed_utc":R.utc()}

def metadata(rec,admin):
    require(rec.get("source_commit")==SOURCE and str(rec.get("root_run"))==ORIGINAL_RUN and
            str(rec.get("attempt"))=="1","Actual artifact receipt has different source/root/attempt")
    doc=A.artifact_metadata(rec)
    require(doc["size_in_bytes"]==rec["size_in_bytes"],"Actual whole ZIP byte size changed")
    require(R.canonical_artifact_digest(doc.get("digest"))==
            R.canonical_artifact_digest(rec.get("digest")) and rec.get("digest"),
            "Actual complete ZIP digest is missing or different")
    require(doc.get("workflow_run",{}).get("head_sha")==admin,
            "Artifact is not from the declared original/current administrative source")
    run=api_document("actions/runs/"+str(rec["workflow_run"]))
    require(run.get("head_sha")==admin and str(run.get("run_attempt"))==str(rec["attempt"]),
            "Actual artifact-producing run/attempt/source changed")
    expected_path=".github/workflows/"+(STANDARD if admin==OLD_ADMIN else WORKFLOW)
    require(run.get("path")==expected_path,"Actual artifact producer is not the reviewed workflow")
    return doc,run

def full_download(rec,destination,receipt,admin):
    meta,run=metadata(rec,admin)
    A.download_full_original(rec,destination,receipt)
    check_rules()
    read=R.get_json(receipt)
    require(read["actual_full_archive_bytes"]==rec["size_in_bytes"]==meta["size_in_bytes"],
            "Whole archive size differs from both its actual API record and pinned receipt")
    require("sha256:"+read["actual_full_archive_sha256"]==
            R.canonical_artifact_digest(rec["digest"]),"Whole original ZIP identity differs")
    read["actual_producing_workflow_run"]=run
    read["actual_metadata_checked_before_download"]=meta
    R.put(receipt,read)
    return read

def original_evidence(directory,spec,read_raw):
    """Full old control and dispatch; full API list, job and annotation; eleven unchanged parents."""
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    run=api_document("actions/runs/"+ORIGINAL_RUN)
    require(run.get("head_sha")==OLD_ADMIN and str(run.get("run_attempt"))=="1" and
            run.get("status")=="completed","Original run is not the finished original attempt")
    R.put(directory/"original-run.json",run)
    all_artifacts=pages("actions/runs/"+ORIGINAL_RUN+"/artifacts","artifacts")
    R.put(directory/"original-all-artifact-metadata.json",all_artifacts)
    require(not any("run163-full-"+ORIGINAL_RUN+"-seed-00-" in x.get("name","") or
                    "run163-receipt-"+ORIGINAL_RUN+"-seed-00-" in x.get("name","")
                    for x in all_artifacts),
            "An original seed00 raw or receipt now exists; fresh reconstruction is unauthorized")
    by_id={x["id"]:x for x in all_artifacts}
    for label in ("control","dispatch"):
        rec=spec["original_artifacts"][label]
        require(rec["id"] in by_id,"Pinned original "+label+" artifact is absent")
        full_download(rec,directory/label,directory/(label+"-full-read.json"),OLD_ADMIN)
    control=R.get_json(directory/"control"/"control-map.json")
    later=R.get_json(directory/"dispatch"/"control-map.json")
    for m in (control,later):
        require(m.get("source_commit")==SOURCE and str(m.get("root_run"))==ORIGINAL_RUN and
                str(m.get("workflow_run"))==ORIGINAL_RUN and str(m.get("workflow_attempt"))=="1" and
                m.get("phase")=="design","Original complete control has different provenance")
        require(set(m.get("tasks",{}))=={"seed-%02d"%i for i in range(1,12)} and
                m.get("missing_current_worker_receipts")==[SEED] and
                m.get("next_phase") is None and m.get("administrative_gap") is True,
                "Original complete map does not have exactly the documented seed00 gap")
    require(control["tasks"]==later["tasks"],"Original pre/post-dispatch eleven tasks differ")
    dispatch_file=directory/"dispatch"/"actual-dispatch-receipt.json"
    require(not (directory/"dispatch"/"dispatch-attempted.json").exists(),
            "Original coordinator attempted a dispatch; reconcile its actual acceptance first")
    if dispatch_file.is_file():
        dispatched=R.get_json(dispatch_file)
        require(dispatched.get("actual_dispatched") is False,
                "Original coordinator already dispatched; reconcile before reconstruction")
    # A missing old receipt is retained as an administrative fact. Its complete
    # fixed-source control has next_phase=None, and no attempted mutation exists.
    jobs=pages("actions/runs/"+ORIGINAL_RUN+"/attempts/1/jobs","jobs")
    R.put(directory/"original-all-jobs.json",jobs)
    pinned=spec["lost_job"]; job=api_document("actions/jobs/"+str(pinned["id"]))
    require(str(job.get("run_id"))==ORIGINAL_RUN and str(job.get("run_attempt"))=="1" and
            job.get("id")==pinned["id"] and job.get("status")=="completed" and
            job.get("conclusion")=="failure" and job.get("completed_at")==pinned["completed_at"] and
            any(x.get("id")==pinned["id"] for x in jobs),
            "Actual failed job no longer matches the documented hosted-runner loss")
    R.put(directory/"lost-job.json",job)
    check_url=job.get("check_run_url","")
    allowed="https://api.github.com/repos/"+R.REPO+"/check-runs/"
    require(check_url.startswith(allowed) and check_url[len(allowed):].isdigit(),
            "The actual failed job has no repository-local check identity")
    check=api_document(check_url); annotations=pages(check_url+"/annotations",None)
    require(check.get("conclusion")=="failure" and
            any("lost communication" in (str(x.get("message",""))+" "+str(x.get("title",""))).lower()
                and "hosted runner" in (str(x.get("message",""))+" "+str(x.get("title",""))).lower()
                for x in annotations),
            "The actual full check annotations do not establish hosted-runner communication loss")
    R.put(directory/"lost-check.json",check)
    R.put(directory/"lost-check-all-annotations.json",annotations)
    audit={}
    for key,item in sorted(control["tasks"].items()):
        rec=item["uploaded"];pin=spec["original_completed_raw"][key]
        require(item.get("source_commit")==SOURCE and str(item.get("root_run"))==ORIGINAL_RUN and
                str(item.get("workflow_run"))==ORIGINAL_RUN and str(item.get("workflow_attempt"))=="1" and
                item.get("task")==key and item.get("scientific_task_complete") is True and
                item.get("science_failed") is False and item.get("rule_change") is False and
                item.get("actual_worker_result_provenance_valid") is True,
                "One original completed task is not an actual unchanged successful design")
        for field in ("id","name","size_in_bytes"):
            require(rec.get(field)==pin[field],"Original raw parent changed: "+key+" "+field)
        require(R.canonical_artifact_digest(rec.get("digest"))==
                R.canonical_artifact_digest(pin["digest"]),"Original raw parent digest changed")
        meta,produced=metadata(rec,OLD_ADMIN)
        audit[key]={"unchanged_original_task_sha256":canonical(item),"actual_metadata":meta,
                    "actual_producing_run":produced,"original_full_raw_retained":True}
        if read_raw:
            with tempfile.TemporaryDirectory(prefix="run163-preserved-"+key+"-") as tmp:
                receipt=directory/"eleven-parent-reads"/(key+".json")
                full_download(rec,tmp,receipt,OLD_ADMIN)
                worker=Path(tmp)/"worker-result.json"; result=R.get_json(worker)
                require(result.get("source_commit")==SOURCE and result.get("task")==key and
                        str(result.get("root_run"))==ORIGINAL_RUN and
                        str(result.get("workflow_run"))==ORIGINAL_RUN and
                        str(result.get("workflow_attempt"))=="1" and
                        result.get("scientific_task_complete") is True and
                        result.get("science_failed") is False,
                        "An original complete archive disagrees with its actual worker result")
                completed=Path(tmp)/"scientific"/key/"design_complete.json"
                require(completed.is_file(),"Original completed D1-D3 design marker is absent")
                saved=directory/"eleven-original-results";saved.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(worker,saved/(key+"-worker-result.json"))
                shutil.copyfile(completed,saved/(key+"-design-complete.json"))
                audit[key]["complete_archive_read_receipt"]=whole(receipt)
                audit[key]["unchanged_worker_result"]=whole(worker)
                audit[key]["unchanged_design_complete"]=whole(completed)
    evidence={"observed_utc":R.utc(),"original_run":ORIGINAL_RUN,
              "original_admin_source_commit":OLD_ADMIN,"source_commit":SOURCE,
              "only_original_missing_task":SEED,"original_seed00_raw_exists":False,
              "actual_hosted_runner_loss_verified":True,"old_progress_not_a_checkpoint":spec["lost_progress"],
              "eleven_original_tasks":audit,"eleven_original_raws_fully_read_here":bool(read_raw),
              "original_control_map_identity":whole(directory/"control"/"control-map.json"),
              "original_dispatch_control_identity":whole(directory/"dispatch"/"control-map.json"),
              "actual_GET_events":list(GET_LOG),"no_original_completed_task_reexecuted":True}
    R.put(directory/"original-evidence.json",evidence)
    return control,evidence

def compare_eleven(control,original):
    for key in ("seed-%02d"%i for i in range(1,12)):
        require(control.get("tasks",{}).get(key)==original["tasks"][key],
                "A completed original task was altered or replaced: "+key)
    require(not(set(control.get("tasks",{}))-{"seed-%02d"%i for i in range(12)}),
            "A recovery design control contains an unrelated task")

def read_parent_control(directory,b,spec,original):
    require(b["parent_run"] and b["parent_phase"]=="design" and b["parent_attempt"]=="1",
            "A continuation must name one actual recovery design control")
    name="run163-control-%s-%s-%s"%(ORIGINAL_RUN,b["parent_run"],b["parent_attempt"])
    found=A.named_artifacts(b["parent_run"],[name])
    require(name in found,"Actual whole preceding recovery control is unavailable")
    rec=artifact_record(found[name],b,"coordinator","design",b["parent_attempt"])
    require(rec["admin_source_commit"]==b["admin_source_commit"],
            "A recovery continuation may not silently change A2")
    directory=Path(directory);target=directory/"recovery-parent-control"
    full_download(rec,target,directory/"recovery-parent-control-read.json",b["admin_source_commit"])
    m=R.get_json(target/"control-map.json")
    require(m.get("source_commit")==SOURCE and str(m.get("root_run"))==ORIGINAL_RUN and
            str(m.get("workflow_run"))==b["parent_run"] and
            str(m.get("workflow_attempt"))==b["parent_attempt"] and m.get("phase")=="design" and
            m.get("admin_source_commit")==b["admin_source_commit"],
            "Actual recovery control provenance differs")
    compare_eleven(m,original)
    require(m.get("next_phase")=="design","The actual preceding control did not request seed00 continuation")
    recover=m.get("lost_runner_recovery",{})
    require(recover.get("fixed_spec_sha256")==whole(SPEC)["sha256"] and
            recover.get("original_control_artifact")==spec["original_artifacts"]["control"] and
            recover.get("original_dispatch_artifact")==spec["original_artifacts"]["dispatch"],
            "Recovery control has a different original loss or fixed reconstruction contract")
    require(isinstance(recover.get("run_chain"),list) and recover["run_chain"] and
            str(recover["run_chain"][-1]["run_id"])==b["parent_run"],
            "Actual recovery history is incomplete")
    return m,rec

def require_one_actual_wave(b,prior):
    allowed={b["workflow_run"]}
    if prior:
        for row in prior["lost_runner_recovery"]["run_chain"]:
            require(row["admin_source_commit"]==b["admin_source_commit"] and
                    row["source_commit"]==SOURCE and str(row["attempt"])=="1",
                    "A preceding reconstruction wave has different provenance")
            allowed.add(str(row["run_id"]))
    runs=pages("actions/workflows/"+WORKFLOW+"/runs?head_sha="+b["admin_source_commit"],"workflow_runs")
    unexpected=[r for r in runs if r.get("head_sha")==b["admin_source_commit"] and str(r["id"]) not in allowed]
    require(not unexpected,"Another actual recovery wave exists; reconcile it, never fresh-start or duplicate-dispatch")
    require(any(str(r["id"])==b["workflow_run"] for r in runs),
            "The actual recovery workflow is not visible in its complete API list")
    return runs

def recovery_summary(b,evidence,mode,prior=None):
    return {**b,"task":"seed00-recovery-admin",
            "original_lost_runner_job":142627816135,"original_lost_runner_run":ORIGINAL_RUN,
            "actual_hosted_runner_loss_verified":True,"only_reexecuted_seed":0,
            "actual_reconstruction_mode":mode,"original_lost_progress_was_not_restored":True,
            "eleven_complete_original_tasks_reexecuted":False,
            "original_evidence":evidence,
            "actual_previous_control":prior,
            "complete_recovery_manifest":whole(MANIFEST),"complete_specification":whole(SPEC),
            "topic_completion_claimed":False}

def publish_actual(out,request,summary):
    pub=R.Publisher(out,request,R.get_json(CONFIG))
    try:
        pub.publish(summary)
    except R.RulesChanged:
        raise
    except Exception as exc:
        R.put(Path(out)/"recovery-publication-error.json",
              {"observed_utc":R.utc(),"actual_error":R.safe(exc),"type":type(exc).__name__,
               "actual_full_original_state_preserved":True,
               "scientific_failure_inferred":False})
    return pub

def prepare(args):
    work=Path(args.work).resolve()
    b,spec,request=verify_runtime(work/"current-runtime")
    start_rules(work,request)
    original,evidence=original_evidence(work/"original-evidence",spec,read_raw=not b["parent_run"])
    prior=None;control_receipt=None
    if b["parent_run"]:
        prior,control_receipt=read_parent_control(work,b,spec,original)
    runs=require_one_actual_wave(b,prior)
    R.put(work/"all-actual-recovery-runs.json",runs)
    out=Path(os.environ["RUN163_OUTPUT"]).resolve()
    receipts=Path(os.environ["RUN163_PARENT_RECEIPTS_DIR"]).resolve()
    require(not out.exists() or not any(out.iterdir()),"Recovery output is not an empty owned destination")
    require(not receipts.exists() or not any(receipts.iterdir()),
            "Unexpected inherited parent receipts at fresh administrative setup")
    receipts.mkdir(parents=True,exist_ok=True)
    if prior is None:
        out.mkdir(parents=True,exist_ok=True)
        mode="fresh_reconstruction_of_entire_original_D1_D2_D3_after_documented_state_loss"
        parent_run=""; parent_attempt="1"; parent_phase=""
    else:
        chosen=prior["tasks"].get(SEED)
        require(chosen and chosen.get("actual_worker_result_provenance_valid") is True and
                chosen.get("scientific_task_complete") is False and
                chosen.get("continue_same_original_budget") is True and
                chosen.get("science_failed") is False and chosen.get("rule_change") is False,
                "The actual control does not authorize remaining original seed00 work")
        require(chosen["uploaded"]["admin_source_commit"]==b["admin_source_commit"],
                "A soft handoff cannot silently change its execution source")
        rec=chosen["uploaded"]
        full_download(rec,out,receipts/"restored-full-archive.json",b["admin_source_commit"])
        R.put(receipts/"selected"/"control-receipt.json",chosen)
        parent_run=rec["workflow_run"];parent_attempt=rec["attempt"];parent_phase="design"
        mode="restore_complete_actual_seed00_raw_and_continue_only_its_remaining_original_budget"
    RULES.stop()
    saved=out/"lost-runner-recovery"/("wave-"+b["workflow_run"])
    require(not saved.exists(),"This exact recovery setup was already prepared")
    shutil.copytree(work,saved)
    R.put(saved/"prepare.json",{"bound":b,"mode":mode,"observed_utc":R.utc(),
                              "actual_supervisor_pid":os.getpid(),"original_eleven_item_hashes":{
                                  k:canonical(v) for k,v in original["tasks"].items()},
                              "initial_parent_receipts_empty":prior is None,
                              "original_scientific_request":whole(REQUEST),
                              "all_original_counts_and_grids_unchanged":True,
                              "lost_96_of_160_is_not_reconstructed_checkpoint":True})
    # This independent current administrative item survives the original producer
    # updating seed-00; the producer itself is executed unchanged by the workflow.
    publish_actual(out,request,recovery_summary(
        b,whole(saved/"original-evidence"/"original-evidence.json"),mode,control_receipt))
    output({"parent_run":parent_run,"parent_attempt":parent_attempt,"parent_phase":parent_phase,
            "prepared":"true","reconstruction_mode":mode})

def current_item(b,rec,directory):
    """Use the complete uploaded worker-result, never a local or inferred completion."""
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="run163-current-seed00-") as tmp:
        read=directory/"actual-current-full-read.json"
        full_download(rec,tmp,read,b["admin_source_commit"])
        wr=Path(tmp)/"worker-result.json"
        if not wr.is_file():
            gap={"type":"ActualFullRawHasNoWorkerResult","actual_full_archive":rec,
                 "scientific_failure_inferred":False,"automatic_fresh_reconstruction":False}
            R.put(directory/"actual-current-administrative-gap.json",gap)
            return None,gap
        result=R.get_json(wr)
        shutil.copyfile(wr,directory/"original-current-worker-result.json")
        valid=(result.get("source_commit")==SOURCE and
               result.get("admin_source_commit")==b["admin_source_commit"] and
               str(result.get("root_run"))==ORIGINAL_RUN and result.get("task")==SEED and
               str(result.get("workflow_run"))==b["workflow_run"] and
               str(result.get("workflow_attempt"))==b["workflow_attempt"] and
               result.get("phase")=="design" and result.get("seed")==0)
        if not valid:
            gap={"type":"ActualWorkerResultProvenanceMismatch","actual_full_archive":rec,
                 "actual_worker_result":whole(wr),"scientific_failure_inferred":False,
                 "automatic_fresh_reconstruction":False}
            R.put(directory/"actual-current-administrative-gap.json",gap)
            return None,gap
        item=A.worker_item(b,rec,result,R.identity(wr))
        item["lost_runner_recovery"]={
            "fixed_spec_sha256":whole(SPEC)["sha256"],
            "original_lost_run":ORIGINAL_RUN,"original_lost_attempt":"1",
            "original_lost_job":142627816135,
            "actual_complete_raw_read":whole(read),
            "actual_unchanged_worker_result":whole(directory/"original-current-worker-result.json"),
            "eleven_original_completed_tasks_preserved":True,
            "source_budget_environment_or_scientific_status_reinterpreted":False}
        if item["scientific_task_complete"]:
            require((Path(tmp)/"scientific"/SEED/"design_complete.json").is_file(),
                    "The actual complete worker-result lacks its original full design marker")
        return item,None

def record(args):
    out=Path(os.environ["RUN163_OUTPUT"]).resolve()
    b,spec,request=verify_runtime(out/"lost-runner-recovery"/("record-"+os.environ["GITHUB_RUN_ID"]))
    start_rules(Path(args.work),request)
    aid=os.environ.get("RUN163_ARTIFACT_ID")
    require(aid and aid.isdigit(),"No actual successful complete seed00 raw upload")
    doc=api_document("actions/artifacts/"+aid)
    require(doc.get("name")=="run163-full-%s-%s-%s-%s"%(
            ORIGINAL_RUN,SEED,b["workflow_run"],b["workflow_attempt"]),
            "The actual uploaded raw has another task/run/attempt name")
    rec=artifact_record(doc,b,SEED,"design",b["workflow_attempt"])
    require(R.canonical_artifact_digest(os.environ.get("RUN163_ARTIFACT_DIGEST"))==rec["digest"],
            "The upload output differs from the actual full archive digest")
    item,gap=current_item(b,rec,out/"lost-runner-recovery"/("record-read-"+b["workflow_run"]))
    if item is None:
        R.put(out/"administrative"/"current-raw-without-scientific-receipt.json",gap)
        output({"receipt_valid":"false","administrative_gap":"true"})
        return
    R.put(out/"administrative"/"control-receipt.json",item)
    publish_actual(out,request,{**b,"task":SEED,"actual_uploaded_artifact":rec,
        "actual_original_worker_result":{k:item[k] for k in (
            "worker_result_identity","actual_worker_result_provenance_valid",
            "scientific_task_complete","continue_same_original_budget","science_failed",
            "rule_change","actual_error")},
        "lost_runner_recovery":item["lost_runner_recovery"],
        "original_complete_source_identities":R.validate_scientific_source(request),
        "request_identity":R.identity(REQUEST),"topic_completion_claimed":False})
    output({"receipt_valid":"true","administrative_gap":"false"})

def coordinate(args):
    out=Path(args.work).resolve()
    b,spec,request=verify_runtime(out/"current-runtime")
    start_rules(out,request)
    original,evidence=original_evidence(out/"original-evidence",spec,read_raw=False)
    prior=None;prior_receipt=None
    if b["parent_run"]:
        prior,prior_receipt=read_parent_control(out,b,spec,original)
    runs=require_one_actual_wave(b,prior)
    R.put(out/"all-actual-recovery-runs.json",runs)
    tasks=dict(original["tasks"])
    raw_name="run163-full-%s-%s-%s-%s"%(ORIGINAL_RUN,SEED,b["workflow_run"],b["workflow_attempt"])
    receipt_name="run163-receipt-%s-%s-%s-%s"%(ORIGINAL_RUN,SEED,b["workflow_run"],b["workflow_attempt"])
    found=A.named_artifacts(b["workflow_run"],[raw_name,receipt_name])
    item=None;gap=None;receipt_doc=None;receipt_read=None;rule=False
    try:
        if receipt_name in found:
            rrec=artifact_record(found[receipt_name],b,SEED,"design",b["workflow_attempt"])
            full_download(rrec,out/"current-receipt",out/"current-receipt-full-read.json",
                          b["admin_source_commit"])
            rp=out/"current-receipt"/"control-receipt.json"
            require(rp.is_file(),"The actual small receipt archive lacks its whole control-receipt")
            receipt_doc=R.get_json(rp);receipt_read=whole(out/"current-receipt-full-read.json")
        if raw_name not in found:
            gap={"type":"ActualCurrentSeed00FullRawUnavailable","expected_name":raw_name,
                 "actual_workflow_run":b["workflow_run"],"actual_attempt":b["workflow_attempt"],
                 "scientific_failure_inferred":False,"no_fresh_replay_authorized":True}
        else:
            rec=artifact_record(found[raw_name],b,SEED,"design",b["workflow_attempt"])
            item,gap=current_item(b,rec,out/"current-complete-raw")
            if item is not None and receipt_doc is not None:
                for key in ("source_commit","admin_source_commit","root_run","workflow_run",
                            "workflow_attempt","phase","task","seed","scientific_task_complete",
                            "continue_same_original_budget","science_failed",
                            "actual_worker_result_provenance_valid"):
                    require(receipt_doc.get(key)==item.get(key),
                            "Actual small receipt disagrees with the whole original raw: "+key)
                require(receipt_doc["uploaded"]["id"]==item["uploaded"]["id"] and
                        R.canonical_artifact_digest(receipt_doc["uploaded"].get("digest"))==
                        item["uploaded"]["digest"],"Actual receipt points at another whole raw")
                for key in ("bytes","sha256"):
                    require(receipt_doc["worker_result_identity"][key]==item["worker_result_identity"][key],
                            "Actual receipt uses another original worker-result")
                rule=bool(receipt_doc.get("rule_change"))
    except Exception as exc:
        gap={"type":type(exc).__name__,"error":R.safe(exc),
             "actual_observed_utc":R.utc(),"scientific_failure_inferred":False,
             "no_fresh_replay_authorized":True}
        item=None
    if item is not None:tasks[SEED]=item
    fatal=bool(item and item.get("science_failed"))
    rule=rule or bool(item and item.get("rule_change"))
    complete=bool(item and item["scientific_task_complete"] and not fatal and not rule)
    next_phase=None
    if item is not None and not fatal and not rule:
        if complete:next_phase="refine"
        elif item.get("continue_same_original_budget") is True:next_phase="design"
    chain=list(prior["lost_runner_recovery"]["run_chain"]) if prior else []
    require(not any(str(x["run_id"])==b["workflow_run"] for x in chain),
            "The current administrative wave has already been coordinated")
    chain.append({"run_id":b["workflow_run"],"attempt":b["workflow_attempt"],
                  "source_commit":SOURCE,"admin_source_commit":b["admin_source_commit"],
                  "observed_utc":R.utc()})
    control={"schema":"run163-actual-original-parent-map-v1",
             "source_commit":SOURCE,"admin_source_commit":b["admin_source_commit"],
             "root_run":ORIGINAL_RUN,"workflow_run":b["workflow_run"],
             "workflow_attempt":b["workflow_attempt"],"phase":"design","tasks":tasks,
             "missing_current_worker_receipts":[] if item is not None else [SEED],
             "actual_raw_receipt_recoveries":[SEED] if item is not None and receipt_doc is None else [],
             "actual_recovery_errors":{} if gap is None else {SEED:gap},
             "administrative_gap":item is None,"all_actual_current_tasks_complete":complete,
             "science_failed":fatal,"rule_change":rule,"next_phase":next_phase,
             "original_numerical_budget_complete":False,"topic_completion_claimed":False,
             "lost_runner_recovery":{
                 "fixed_spec_sha256":whole(SPEC)["sha256"],
                 "complete_recovery_manifest":whole(MANIFEST),
                 "original_control_artifact":spec["original_artifacts"]["control"],
                 "original_dispatch_artifact":spec["original_artifacts"]["dispatch"],
                 "original_eleven_task_hashes":{k:canonical(v) for k,v in original["tasks"].items()},
                 "eleven_completed_original_tasks_unchanged":True,
                 "only_current_task":SEED,"actual_previous_control":prior_receipt,
                 "previous_seed00_item":prior["tasks"].get(SEED) if prior else None,
                 "actual_current_small_receipt_read":receipt_read,
                 "current_complete_raw_is_authoritative":True,
                 "run_chain":chain,"original_seed00_loss_not_checkpoint_resume":True,
                 "budget_reductions_or_extra_probe":False},
             "actual_read_events":list(GET_LOG)}
    compare_eleven(control,original)
    R.put(out/"control-map.json",control)
    R.put(out/"next-dispatch.json",{"next_phase":next_phase,"parent_phase":"design",
              "control_identity":whole(out/"control-map.json"),
              "target_workflow":STANDARD if next_phase=="refine" else WORKFLOW if next_phase else None})
    try:
        publish_actual(out,request,{**b,"task":"seed00-recovery-admin",
            "actual_control_map":whole(out/"control-map.json"),
            "actual_previous_control":prior_receipt,
            "preserved_eleven_original_raws":spec["original_completed_raw"],
            "actual_current_seed00_raw":item["uploaded"] if item else None,
            "actual_current_seed00_complete":complete,"administrative_gap":item is None,
            "actual_error":gap,"science_failed":fatal,"rule_change":rule,
            "next_phase_not_yet_dispatched":next_phase,
            "original_complete_source_identities":R.validate_scientific_source(request),
            "request_identity":R.identity(REQUEST),"topic_completion_claimed":False})
    except R.RulesChanged:
        control["rule_change"]=True;control["next_phase"]=None
        R.put(out/"control-map.json",control)
        R.put(out/"next-dispatch.json",{"next_phase":None,"parent_phase":"design",
                 "control_identity":whole(out/"control-map.json"),"actual_rule_change":True,
                 "target_workflow":None})
        next_phase=None
    output({"dispatch_needed":"true" if next_phase else "false","next_phase":next_phase or "",
            "seed00_complete":"true" if complete else "false",
            "administrative_gap":"true" if item is None else "false"})

def dispatch(args):
    out=Path(args.work).resolve()
    b,spec,request=verify_runtime(out/"dispatch-runtime")
    start_rules(out/"dispatch-rule-monitor",request)
    nxt=R.get_json(out/"next-dispatch.json");control=R.get_json(out/"control-map.json")
    require(same_identity(whole(out/"control-map.json"),nxt["control_identity"]),
            "The complete prepared control changed before actual upload/dispatch")
    aid=os.environ.get("RUN163_CONTROL_ARTIFACT_ID")
    require(aid and aid.isdigit(),"A complete actual control upload must precede dispatch")
    doc=api_document("actions/artifacts/"+aid)
    name="run163-control-%s-%s-%s"%(ORIGINAL_RUN,b["workflow_run"],b["workflow_attempt"])
    require(doc.get("name")==name,"Actual uploaded control name differs")
    rec=artifact_record(doc,b,"coordinator","design",b["workflow_attempt"])
    require(rec["digest"]==R.canonical_artifact_digest(
            os.environ.get("RUN163_CONTROL_ARTIFACT_DIGEST")),
            "Actual control upload output differs from its API whole digest")
    with tempfile.TemporaryDirectory(prefix="run163-control-confirm-") as tmp:
        full_download(rec,tmp,out/"actual-uploaded-control-read.json",b["admin_source_commit"])
        require(same_identity(whole(Path(tmp)/"control-map.json"),whole(out/"control-map.json")),
                "Actual uploaded whole control is not the complete prepared twelve-task map")
    # The immutable complete control exists before any mutation; later errors go
    # to the separate actual dispatch artifact, never into the uploaded parent.
    pub=R.Publisher(out,request,R.get_json(CONFIG));pub.actual_pull()
    result={"actual_control_artifact":rec,"actual_dispatched":False,
            "original_eleven_parents_preserved":True,"topic_completion_claimed":False}
    if nxt["next_phase"]:
        require(nxt["next_phase"] in ("design","refine") and
                nxt["target_workflow"]==(STANDARD if nxt["next_phase"]=="refine" else WORKFLOW),
                "A recovery successor may only continue seed00 or enter the original refine")
        require(control.get("administrative_gap") is False and
                control.get("rule_change") is False and control.get("science_failed") is False,
                "Actual administrative gap, rule change or scientific failure forbids automatic dispatch")
        if nxt["next_phase"]=="refine":
            require(set(control["tasks"])=={"seed-%02d"%i for i in range(12)} and
                    all(v.get("scientific_task_complete") is True for v in control["tasks"].values()),
                    "All twelve actual complete D3 parents must precede the unique original freeze")
        ref=verify_ref(b)
        workflow=api_document("actions/workflows/"+nxt["target_workflow"])
        require(workflow.get("state")=="active" and
                workflow.get("path")==".github/workflows/"+nxt["target_workflow"],
                "The exact original/recovery successor workflow is not registered active")
        attempted=out/"dispatch-attempted.json"
        require(not attempted.exists(),"A dispatch was already attempted; reconcile the actual receipt")
        if nxt["next_phase"]=="design":
            inputs={"admin_source_commit":b["admin_source_commit"],
                    "recovery_manifest_sha256":whole(MANIFEST)["sha256"],
                    "authorize_recovery":AUTH,
                    "parent_run":b["workflow_run"],"parent_attempt":b["workflow_attempt"]}
        else:
            inputs={"source_commit":SOURCE,"admin_source_commit":b["admin_source_commit"],
                    "root_run":ORIGINAL_RUN,"phase":"refine","parent_run":b["workflow_run"],
                    "parent_attempt":b["workflow_attempt"],"parent_phase":"design"}
        payload={"ref":os.environ["RUN163_ADMIN_DISPATCH_REF"],"inputs":inputs}
        R.put(attempted,{"attempted_utc":R.utc(),"actual_pid":os.getpid(),"bound":b,
                        "actual_control_artifact":rec,"target_workflow":nxt["target_workflow"],
                        "payload":payload,"actual_dispatch_ref":ref,"single_POST":True,
                        "acceptance_or_started_child_not_yet_known":True})
        try:
            check_rules()
            status,response=R.api("actions/workflows/"+nxt["target_workflow"]+"/dispatches",payload)
            require(status in (200,204),"Actual dispatch returned HTTP "+str(status))
        except BaseException as exc:
            R.put(out/"actual-dispatch-error.json",{
                "observed_utc":R.utc(),"actual_error":R.safe(exc),"type":type(exc).__name__,
                "actual_dispatch_attempt":whole(attempted),"acceptance_unknown":True,
                "automatic_POST_retry":False,"actual_complete_control_retained":rec})
            raise
        result.update({"actual_dispatched":True,"target_workflow":nxt["target_workflow"],
                       "dispatch_receipt":{"http_status":status,"actual_response_body":response,
                       "payload":payload,"actual_dispatched_utc":R.utc(),
                       "returned_workflow_run_id":response.get("workflow_run_id") if isinstance(response,dict) else None,
                       "child_started_claimed":False,"automatic_POST_retry":False}})
    R.put(out/"actual-dispatch-receipt.json",result)
    try:
        pub.publish({**b,"task":"seed00-recovery-admin",**result,
                     "complete_specification":whole(SPEC),
                     "original_complete_source_identities":R.validate_scientific_source(request),
                     "topic_completion_claimed":False})
    except Exception as exc:
        R.put(out/"actual-dispatch-publication-error.json",
              {"observed_utc":R.utc(),"actual_error":R.safe(exc),"type":type(exc).__name__,
               "dispatch_will_not_be_repeated":True,"actual_result_retained":True})
    print(json.dumps(result,sort_keys=True),flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=("prepare","record","coordinate","dispatch"))
    parser.add_argument("--work",required=True)
    args=parser.parse_args()
    try:
        {"prepare":prepare,"record":record,"coordinate":coordinate,"dispatch":dispatch}[args.command](args)
        if RULES is not None:RULES.stop()
        return 0
    except BaseException as exc:
        failure={"observed_utc":R.utc(),"actual_pid":os.getpid(),"command":args.command,
                 "actual_error":R.safe(exc),"error_type":type(exc).__name__,
                 "traceback":R.safe(traceback.format_exc()),"actual_GET_events":list(GET_LOG),
                 "scientific_failure_inferred":False,"topic_completion_claimed":False,
                 "rule_change":isinstance(exc,R.RulesChanged),
                 "all_actual_existing_original_state_retained":True}
        for directory in (Path(args.work),Path(os.environ["RUN163_OUTPUT"])/"administrative"):
            try:R.put(directory/("actual-recovery-"+args.command+"-failure.json"),failure)
            except Exception:pass
        print(json.dumps(failure,sort_keys=True),flush=True)
        return 2
    finally:
        if RULES is not None:
            RULES.stopped.set()
            RULES.thread.join(timeout=5)

if __name__=="__main__":
    sys.exit(main())
