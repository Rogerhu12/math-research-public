#!/usr/bin/env python3
"""One actual Run160 public worker: restore, install, then one original driver unit.

A second scientific unit is never run locally under a fabricated parent.
The workflow uploads this complete state before its actual successor dispatch.
"""
from __future__ import annotations
import argparse,json,os,shutil,signal,subprocess,sys,time,traceback,urllib.error
from pathlib import Path
from run160_admin import (
    Publisher,RulesChanged,InfrastructureRetry,bindings,utc,put,get_json,identity,
    inventory,execution_identity,safe,validate_scientific_source)
from run160_artifacts import artifact_name,receipt_from_environment,compact_identity

_STOP=False
def request_stop(signum,frame):
    global _STOP
    _STOP=True

def exact_process_start(pid):
    path=Path("/proc")/str(pid)/"stat"
    try:
        tail=path.read_text().rsplit(")",1)[1].split()
        return tail[19]  # Field 22, after pid and the possibly-spaced comm field.
    except (OSError,IndexError):return None

def progress(out):
    cert=Path(out)/"certificate";answer={"actual_ledger_exists":(cert/"continuous-proof.sqlite3").exists()}
    for name in ("worker_status.json","continuous_certificate.json","certificate_failure.json","actual_ledger_identity.json"):
        path=cert/name
        if path.exists():
            answer[name]={"whole_identity":identity(path)}
            doc=get_json(path)
            for key in ("status","actual_input_binding_sha256","actual_final_x_sha256",
                        "actual_frozen_metric_sha256","complete_box_evaluations_this_worker",
                        "actual_stage_accounting","leaf_counts","original_complete_algorithm_termination",
                        "topic_complete","error_type","error"):
                if key in doc:answer[name][key]=doc[key]
    return answer

def classification(out,returncode,bound):
    cert=Path(out)/"certificate"
    final=cert/"continuous_certificate.json"
    status=cert/"worker_status.json"
    failure=cert/"certificate_failure.json"
    if returncode==0 and final.exists():
        doc=get_json(final)
        if (doc.get("schema")!="run158-actual-continuous-certificate-result-v1" or
            doc.get("complete_cover",{}).get("closed_dyadic_partition_verified") is not True or
            doc.get("complete_cover",{}).get("all_leaf_records_bind_the_same_original_input") is not True or
            doc.get("topic_complete") is not False):
            raise RuntimeError("The actual final driver report lacks its complete scientific cover or true scope")
        if doc.get("status") not in ("CONTINUOUS_GEOMETRIC_CERTIFICATE_PROVED","SUFFICIENT_CERTIFICATE_DISPROVED_OR_UNRESOLVED"):
            raise RuntimeError("Unknown actual completed certificate conclusion")
        return {"scientific_unit_outcome":"COMPLETE_ORIGINAL_CONTINUOUS_ALGORITHM",
                "scientific_algorithm_complete":True,"continuous_geometric_certificate_proved":
                    doc["status"]=="CONTINUOUS_GEOMETRIC_CERTIFICATE_PROVED",
                "actual_scientific_status":doc["status"],"continue_same_original_budget":False,
                "science_failed":False,"complete_report_identity":identity(final),
                "actual_final_x_sha256":doc.get("actual_final_x_sha256"),
                "actual_frozen_metric_sha256":doc.get("actual_frozen_metric_sha256"),
                "actual_input_binding_sha256":doc.get("actual_input_binding_sha256"),
                "original_complete_algorithm_termination":doc.get("original_complete_algorithm_termination")}
    if returncode==0 and status.exists():
        doc=get_json(status)
        if (doc.get("status")!="CONTINUE_SAME_ORIGINAL_CERTIFICATE" or
            doc.get("certificate_complete") is not False or doc.get("topic_complete") is not False):
            raise RuntimeError("The actual driver did not provide a valid original continuation status")
        return {"scientific_unit_outcome":"CONTINUE_ORIGINAL_COMPLETE_ALGORITHM",
                "scientific_algorithm_complete":False,"continuous_geometric_certificate_proved":False,
                "continue_same_original_budget":True,"science_failed":False,
                "actual_input_binding_sha256":doc.get("actual_input_binding_sha256"),
                "complete_box_evaluations_this_worker":doc.get("complete_box_evaluations_this_worker"),
                "actual_original_stage_accounting":doc.get("actual_stage_accounting"),
                "actual_leaf_counts":doc.get("leaf_counts")}
    fail=get_json(failure) if failure.exists() else None
    if fail is not None:
        env=fail.get("actual_environment",{})
        if str(env.get("github_run_id"))!=bound["workflow_run"] or str(env.get("github_attempt"))!=bound["workflow_attempt"]:
            fail=None
    infrastructure=bool(fail and fail.get("error_type") in
        ("MemoryError","OSError","TimeoutError","ConnectionError","InterruptedError"))
    return {"scientific_unit_outcome":"ACTUAL_SCIENTIFIC_CHILD_FAILED",
            "scientific_algorithm_complete":False,"continuous_geometric_certificate_proved":False,
            "continue_same_original_budget":infrastructure,"science_failed":not infrastructure,
            "actual_failure_report":identity(failure) if failure.exists() else None,
            "actual_error":fail,"actual_driver_returncode":returncode}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--request",required=True);p.add_argument("--config",required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    signal.signal(signal.SIGTERM,request_stop);signal.signal(signal.SIGINT,request_stop)
    request=get_json(args.request);config=get_json(args.config)
    out=Path(os.environ["RUN160_OUTPUT"]).resolve()
    live=Path(os.environ["RUN160_LIVE"]).resolve();live.mkdir(parents=True,exist_ok=True)
    bound=bindings();parent=receipt_from_environment()
    started=time.monotonic();last_attempt=-float("inf");publication_pending=True
    current={"schema":"run160-actual-supervision-v1",**bound,"supervisor_pid":os.getpid(),
             "started_utc":utc(),"setup_conclusion":args.setup_conclusion,"children":[],
             "expected_artifact_name":artifact_name(bound),"actual_uploaded_artifact":None,
             "actual_administrative_runtime":execution_identity(),
             "topic_completion_claimed":False}
    history=live/"supervision.json";put(history,current)
    publisher=None;child=None;actual=[];ready=None;result=None;stop_error=None
    driver_started=False;soft=False
    def save():put(history,current)
    def publish():
        nonlocal last_attempt,publication_pending
        compact={k:current.get(k) for k in ("supervisor_pid","started_utc","status","returned_utc",
                    "scientific_pid","scientific_returncode","soft_deadline_signalled")}
        compact["last_actual_child"]=current["children"][-1] if current["children"] else None
        summary={**bound,"task":"certificate","current_worker":compact,
                 "request_identity":identity(args.request),"original_complete_source_identities":actual,
                 "actual_parent_receipt":parent,
                 "actual_scientific_progress":progress(out) if driver_started else None,
                 "expected_artifact_name":artifact_name(bound),"actual_uploaded_artifact":None,
                 "whole_actual_supervision":identity(history),"topic_completion_claimed":False}
        try:
            event=publisher.publish(summary);put(live/"last-ordinary-publication.json",event)
            publication_pending=False
        except RulesChanged:raise
        except Exception as exc:
            publication_pending=True
            put(live/"actual-publication-error.json",{"type":type(exc).__name__,
                "error":safe(str(exc)),"utc":utc(),"original_budget_unchanged":True})
        finally:last_attempt=time.monotonic()
    def pulse(force=False):
        if publisher is None:raise InfrastructureRetry("No actual publication checkout exists")
        last=publisher.last_successful_pull_monotonic
        due=publication_pending or last is None or time.monotonic()-last>=config["publication_interval_seconds"]
        if force or (due and time.monotonic()-last_attempt>=config["publication_retry_seconds"]):
            publish()
        last=publisher.last_successful_pull_monotonic
        if last is None or time.monotonic()-last>=config["max_rule_pull_age_seconds"]:
            raise InfrastructureRetry("An actual successful dual-README pull is absent or at least one hour old")
    def run(command,label,science=False):
        nonlocal child,soft,stop_error,driver_started
        console=live/(label+".log");handle=console.open("w")
        env=os.environ.copy()
        if science:
            # The mathematical driver needs only already restored local inputs.
            # It receives no GitHub or user authentication credential.
            env.pop("GITHUB_TOKEN",None);env.pop("GH_TOKEN",None)
            env["RUN158_ROOT_RUN"]=str(bound["original_root_run"])
            env["RUN158_CERTIFICATE_SOURCE_COMMIT"]=bound["source_commit"]
            driver_started=True
        child=subprocess.Popen(command,stdout=handle,stderr=subprocess.STDOUT,
                               start_new_session=True,env=env)
        row={"role":label,"pid":child.pid,"proc_start_ticks":exact_process_start(child.pid),
             "command":command,"started_utc":utc(),"actual_returncode":None}
        current["children"].append(row);current["status"]="RUNNING_"+label.upper()
        if science:current["scientific_pid"]=child.pid
        save()
        signalled=False
        try:
            pulse(force=True)
        except (RulesChanged,InfrastructureRetry) as exc:
            stop_error=exc
        while child.poll() is None:
            if stop_error is None:
                try:pulse()
                except (RulesChanged,InfrastructureRetry) as exc:stop_error=exc
            elif isinstance(stop_error,InfrastructureRetry):
                # Keep attempting actual pulls while the current box returns.
                try:pulse()
                except (RulesChanged,InfrastructureRetry) as exc:
                    if isinstance(exc,RulesChanged):stop_error=exc
            expired=_STOP or time.monotonic()-started>=config["worker_soft_seconds"]
            if (expired or stop_error is not None) and not signalled:
                signalled=True;soft=soft or expired
                os.killpg(child.pid,signal.SIGTERM)
                row["actual_signal"]="SIGTERM";row["signal_utc"]=utc()
                row["signal_reason"]=type(stop_error).__name__ if stop_error else "original administrative soft deadline"
                current["soft_deadline_signalled"]=expired;save()
                # For science there is deliberately no 20-second kill window:
                # the unchanged driver completes its current atomic box.
            time.sleep(5)
        handle.close();row["actual_returncode"]=child.returncode
        row["returned_utc"]=utc();row["complete_console_identity"]=identity(console)
        if science:current["scientific_returncode"]=child.returncode
        save()
        return child.returncode
    try:
        actual=validate_scientific_source(request,config);save()
        if args.setup_conclusion!="success" or sys.version.split()[0]!=request["environment"]["python"]:
            raise InfrastructureRetry("The declared complete Python environment did not start")
        try:publisher=Publisher(live,request,config)
        except Exception as exc:raise InfrastructureRetry("Actual owned partial clone failed: "+safe(str(exc))) from exc
        # No science or raw restoration starts before an actual checked pull.
        while publisher.last_successful_pull_monotonic is None:
            try:pulse(force=time.monotonic()-last_attempt>=config["publication_retry_seconds"])
            except RulesChanged:raise
            except InfrastructureRetry:
                if _STOP or time.monotonic()-started>=config["worker_soft_seconds"]:raise
                time.sleep(5)
        admin=Path(__file__).resolve().parent
        rc=run([sys.executable,str(admin/"run160_artifacts.py"),
                "--request",args.request,"--config",args.config,
                "--out",str(out),"--live",str(live)],"restore")
        if stop_error:raise stop_error
        if rc:
            er=get_json(live/"restore-error-classification.json") if (live/"restore-error-classification.json").exists() else {}
            if er.get("infrastructure_retry"):raise InfrastructureRetry(er.get("error","actual full restore failed"))
            raise RuntimeError("Actual complete original parent restoration failed")
        ready=get_json(live/"input-ready.json")
        if soft:raise InfrastructureRetry("Original soft deadline occurred before scientific startup")
        pulse()
        report=live/"actual-wheel-report.json"
        rc=run([sys.executable,"-m","pip","install","--disable-pip-version-check",
                "--report",str(report),*config["dependencies"]],"dependencies")
        current["actual_wheel_report"]=identity(report) if report.exists() else None;save()
        if stop_error:raise stop_error
        if rc or soft:raise InfrastructureRetry("Actual pinned dependency installation did not complete in this worker")
        pulse()
        command=[sys.executable,"-u",request["entrypoint"],
                 "--original-source",os.environ["RUN160_ORIGINAL_CHECKOUT"],
                 "--input-root",ready["input_root"],"--input-binding",ready["input_binding"],
                 "--parameters",request["parameters"],"--out",str(out/"certificate")]
        if ready["resume_parent"]:command.extend(["--resume-parent",ready["resume_parent"]])
        # Exactly one unchanged original driver unit. A successor needs this
        # worker's actually uploaded public artifact and a new workflow run.
        rc=run(command,"science",science=True)
        result=classification(out,rc,bound)
        if stop_error is not None:
            result["rule_change"]=isinstance(stop_error,RulesChanged)
            result["actual_administrative_stop"]={"type":type(stop_error).__name__,"error":safe(str(stop_error))}
            if isinstance(stop_error,RulesChanged):result["continue_same_original_budget"]=False
        else:result["rule_change"]=False
    except BaseException as exc:
        if child is not None and child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            # Preserve a current complete scientific box; the workflow's actual
            # hard infrastructure timeout, if it occurs, is never called done.
            while child.poll() is None:
                if publisher is not None and not isinstance(exc,RulesChanged):
                    last=publisher.last_successful_pull_monotonic
                    if last is None or time.monotonic()-last>=config["publication_interval_seconds"]:
                        try:publisher.actual_pull()
                        except Exception:pass
                time.sleep(5)
        retry=isinstance(exc,(InfrastructureRetry,urllib.error.URLError,TimeoutError,OSError,MemoryError))
        result={"scientific_unit_outcome":"ACTUAL_WORKER_EXCEPTION",
                "scientific_algorithm_complete":False,"continuous_geometric_certificate_proved":False,
                "continue_same_original_budget":retry,"science_failed":not retry and not isinstance(exc,RulesChanged),
                "rule_change":isinstance(exc,RulesChanged),
                "actual_error":{"type":type(exc).__name__,"error":safe(str(exc)),
                                "traceback":safe(traceback.format_exc()),"utc":utc()}}
    finally:
        current["returned_utc"]=utc();current["status"]="WORKER_RETURNED"
        current["actual_child_still_running"]=bool(child is not None and child.poll() is None)
        try:current["actual_scientific_progress"]=progress(out) if driver_started else None
        except Exception as exc:current["actual_progress_read_error"]=safe(str(exc))
        save()
        if result is None:
            result={"scientific_unit_outcome":"NO_COMPLETED_WORKER_CLASSIFICATION",
                    "scientific_algorithm_complete":False,"continuous_geometric_certificate_proved":False,
                    "continue_same_original_budget":False,"science_failed":True,"rule_change":False}
        result={"schema":"run160-actual-unit-result-v1",**bound,**result,
                "actual_supervisor_pid":os.getpid(),"actual_scientific_pid":current.get("scientific_pid"),
                "actual_scientific_returncode":current.get("scientific_returncode"),
                "actual_scientific_child_started":driver_started,
                "actual_child_still_running":current["actual_child_still_running"],
                "actual_original_input_ready":bool(ready),
                "actual_parent_receipt":parent,"complete_original_source_identities":actual,
                "soft_deadline_signalled":current.get("soft_deadline_signalled",False),
                "returned_utc":utc(),"topic_completion_claimed":False}
        out.mkdir(parents=True,exist_ok=True)
        previous=out/"worker-result.json"
        if previous.exists():
            saved=out/"administrative"/("result-before-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
            saved.mkdir(parents=True,exist_ok=True)
            os.replace(previous,saved/"previous-worker-result.json")
        put(out/"worker-result.json",result)
        if publisher is not None and not result.get("rule_change"):
            try:publish()
            except Exception as exc:
                put(live/"actual-final-publication-error.json",{"error":safe(str(exc)),"utc":utc()})
        worker=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
        worker.mkdir(parents=True,exist_ok=True)
        shutil.copytree(live,worker/"supervision",dirs_exist_ok=True)
        failed=live/"restore-failure.json"
        if failed.exists():
            staging=Path(get_json(failed).get("actual_incomplete_staging_directory",""))
            if (staging.is_dir() and staging.parent==out.parent and
                    staging.name.startswith("run160-complete-restore-")):
                os.replace(staging,worker/"actual-incomplete-original-restore")
        ledger=out/"certificate"/"continuous-proof.sqlite3"
        snapshot={"schema":"run160-actual-preupload-snapshot-v1",**bound,
                  "worker_result_identity":compact_identity(out/"worker-result.json"),
                  "has_scientific_ledger":ledger.exists(),
                  "ledger_identity":compact_identity(ledger) if ledger.exists() else None,
                  "actual_input_ready":bool(ready),
                  "actual_input_binding_identity":compact_identity(out/"bindings"/"actual-final-parent.json")
                      if (out/"bindings"/"actual-final-parent.json").exists() else None,
                  "actual_child_still_running":current["actual_child_still_running"],
                  "full_raw_archive_is_the_complete_output_directory":True,
                  "all_original_raw_members_retained":True,
                  "topic_completion_claimed":False}
        old_snapshot=out/"preupload-snapshot.json"
        if old_snapshot.exists():
            old=get_json(old_snapshot)
            if str(old.get("workflow_run"))!=bound["workflow_run"] or str(old.get("workflow_attempt"))!=bound["workflow_attempt"]:
                archive=out/"administrative"/("snapshot-before-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
                archive.mkdir(parents=True,exist_ok=True)
                os.replace(old_snapshot,archive/"previous-preupload-snapshot.json")
        put(old_snapshot,snapshot)
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"],"a") as stream:
                stream.write("upload_ready="+("false" if current["actual_child_still_running"] else "true")+"\n")
                stream.write("algorithm_complete="+("true" if result["scientific_algorithm_complete"] else "false")+"\n")
        print(json.dumps({k:result.get(k) for k in ("scientific_unit_outcome","scientific_algorithm_complete",
              "continuous_geometric_certificate_proved","continue_same_original_budget","science_failed","rule_change")}),flush=True)
    return 1 if result.get("science_failed") or result.get("rule_change") else 0

if __name__=="__main__":sys.exit(main())
