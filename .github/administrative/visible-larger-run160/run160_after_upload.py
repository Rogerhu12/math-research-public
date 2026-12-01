#!/usr/bin/env python3
"""Run160 truthful upload receipts and continuation after the real public upload."""
from __future__ import annotations
import argparse,json,os,shutil,signal,time,traceback
from pathlib import Path
from run160_admin import (
    Publisher,RulesChanged,InfrastructureRetry,bindings,api,utc,put,get_json,identity,
    execution_identity,safe,validate_scientific_source,canonical_artifact_digest,
    positive_integer,dispatch_next,GET_EVENTS)
from run160_artifacts import artifact_name,artifact_metadata,receipt_from_environment,compact_identity

def outputs(values):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            for key,value in values.items():f.write(key+"="+str(value)+"\n")

def same_process(row):
    path=Path("/proc")/str(row.get("pid"))/"stat"
    if path.exists() and not row.get("proc_start_ticks"):
        raise RuntimeError("A still-existing process cannot be classified without its actual start-time identity")
    try:
        values=path.read_text().rsplit(")",1)[1].split()
        if values[0]=="Z":return False
        tick=values[19]
    except (OSError,IndexError):return False
    return bool(row.get("proc_start_ticks") and tick==row["proc_start_ticks"])

def current_result(path,bound):
    if not path.exists():return None
    result=get_json(path)
    if (result.get("schema")!="run160-actual-unit-result-v1" or
        any(str(result.get(k))!=str(bound[k]) for k in
            ("source_commit","admin_source_commit","root_run","unit","workflow_run","workflow_attempt"))):
        return None
    return result

def prepare_upload(args):
    bound=bindings();out=Path(os.environ["RUN160_OUTPUT"]);live=Path(os.environ["RUN160_LIVE"])
    request=get_json(args.request);config=get_json(args.config)
    actual=validate_scientific_source(request,config)
    rule_changed=False;pull_error=None
    publisher=None
    try:publisher=Publisher(live,request,config)
    except Exception as exc:pull_error=safe(str(exc))
    def checked_pull():
        nonlocal rule_changed,pull_error
        if publisher is None:return
        try:publisher.actual_pull()
        except RulesChanged as exc:rule_changed=True;pull_error=safe(str(exc))
        except Exception as exc:pull_error=safe(str(exc))
    checked_pull()
    history=live/"supervision.json"
    current=get_json(history) if history.exists() else None
    if current:
        if any(str(current.get(k))!=str(bound[k]) for k in ("workflow_run","workflow_attempt","source_commit")):
            raise RuntimeError("Cleanup encountered a different actual worker process record")
        for child in current.get("children",[]):
            if child.get("actual_returncode") is None and same_process(child):
                # The current recorded driver may finish its current box. This
                # path does not replace that budget with a short kill deadline.
                os.killpg(int(child["pid"]),signal.SIGTERM)
                while same_process(child):
                    last=publisher.last_successful_pull_monotonic if publisher is not None else None
                    if publisher is not None and not rule_changed and (last is None or time.monotonic()-last>=config["publication_interval_seconds"]):
                        checked_pull()
                    time.sleep(5)
    out.mkdir(parents=True,exist_ok=True)
    file=out/"worker-result.json";result=current_result(file,bound)
    ready=(out/"bindings"/"actual-final-parent.json").exists() and (out/"original-input").is_dir()
    if result is None:
        failure=out/"certificate"/"certificate_failure.json"
        doc=get_json(failure) if failure.exists() else None
        if doc is not None:
            env=doc.get("actual_environment",{})
            if str(env.get("github_run_id"))!=bound["workflow_run"] or str(env.get("github_attempt"))!=bound["workflow_attempt"]:
                doc=None
        environmental=bool(doc and doc.get("error_type") in
            ("MemoryError","OSError","TimeoutError","ConnectionError","InterruptedError"))
        unknown=doc is None
        # An interrupted process without a final result is an actual interruption.
        # It is never promoted to a complete or positive scientific certificate.
        result={"schema":"run160-actual-unit-result-v1",**bound,
          "scientific_unit_outcome":"INTERRUPTED_WITHOUT_A_CURRENT_FINAL_WORKER_RESULT",
          "scientific_algorithm_complete":False,"continuous_geometric_certificate_proved":False,
          "continue_same_original_budget":environmental or unknown,
          "science_failed":not environmental and not unknown,"rule_change":False,
          "actual_original_input_ready":ready,"actual_scientific_returncode":None,
          "actual_child_still_running":False,"actual_parent_receipt":receipt_from_environment(),
          "actual_failure_report":identity(failure) if failure.exists() else None,
          "actual_error":doc,"complete_original_source_identities":actual,
          "completion_not_inferred_from_job_outcome":True,"topic_completion_claimed":False}
        if file.exists():
            old=out/"administrative"/("recovered-before-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
            old.mkdir(parents=True,exist_ok=True)
            os.replace(file,old/"previous-worker-result.json")
        put(file,result)
    if rule_changed:
        result["rule_change"]=True;result["continue_same_original_budget"]=False
        result["actual_rule_change_before_upload"]=pull_error
        put(file,result)
    if result.get("actual_child_still_running"):
        raise RuntimeError("A live scientific child may not be snapshotted as a finished upload")
    ledger=out/"certificate"/"continuous-proof.sqlite3"
    snapshot={"schema":"run160-actual-preupload-snapshot-v1",**bound,
       "worker_result_identity":compact_identity(file),"has_scientific_ledger":ledger.exists(),
       "ledger_identity":compact_identity(ledger) if ledger.exists() else None,
       "actual_input_ready":ready,
       "actual_input_binding_identity":compact_identity(out/"bindings"/"actual-final-parent.json") if ready else None,
       "all_original_output_files_included_in_upload":True,
       "scientific_child_quiescent_before_snapshot":True,"observed_utc":utc(),
       "topic_completion_claimed":False}
    old_snapshot=out/"preupload-snapshot.json"
    if old_snapshot.exists():
        old=get_json(old_snapshot)
        if str(old.get("workflow_run"))!=bound["workflow_run"] or str(old.get("workflow_attempt"))!=bound["workflow_attempt"]:
            archive=out/"administrative"/("snapshot-before-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
            archive.mkdir(parents=True,exist_ok=True);os.replace(old_snapshot,archive/"previous-preupload-snapshot.json")
    put(old_snapshot,snapshot)
    worker=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
    worker.mkdir(parents=True,exist_ok=True)
    if live.exists():shutil.copytree(live,worker/"supervision",dirs_exist_ok=True)
    outputs({"upload_ready":"true","artifact_name":artifact_name(bound)})

def record_upload(args):
    bound=bindings();out=Path(os.environ["RUN160_OUTPUT"]);after=Path(os.environ["RUN160_AFTER"])
    after.mkdir(parents=True,exist_ok=True)
    request=get_json(args.request);config=get_json(args.config)
    actual=validate_scientific_source(request,config)
    snapshot=get_json(out/"preupload-snapshot.json")
    if any(str(snapshot.get(k))!=str(bound[k]) for k in ("workflow_run","workflow_attempt","source_commit","unit","root_run")):
        raise RuntimeError("The actual upload snapshot is not this completed worker")
    result=current_result(out/"worker-result.json",bound)
    if result is None or compact_identity(out/"worker-result.json")!=snapshot["worker_result_identity"]:
        raise RuntimeError("The actual worker result changed after the preupload snapshot")
    ledger=out/"certificate"/"continuous-proof.sqlite3"
    if bool(ledger.exists())!=bool(snapshot["has_scientific_ledger"]):
        raise RuntimeError("The actual ledger presence changed after upload preparation")
    if ledger.exists() and compact_identity(ledger)!=snapshot["ledger_identity"]:
        raise RuntimeError("The complete scientific ledger changed during upload")
    aid=positive_integer(os.environ.get("RUN160_ARTIFACT_ID"),"actual uploaded raw artifact")
    digest=canonical_artifact_digest(os.environ.get("RUN160_ARTIFACT_DIGEST"))
    if digest is None:raise RuntimeError("No actual full uploaded archive digest")
    status,meta=api("actions/artifacts/"+str(aid))
    if status!=200:raise InfrastructureRetry("Actual uploaded artifact metadata is unavailable")
    rec={"schema":"run160-actual-uploaded-parent-v1","kind":"certificate",
         "source_commit":bound["source_commit"],"admin_source_commit":bound["admin_source_commit"],
         "original_source_commit":bound["original_source_commit"],
         "original_root_run":bound["original_root_run"],
         "root_run":bound["root_run"],"unit":bound["unit"],
         "run_id":int(bound["workflow_run"]),"run_attempt":int(bound["workflow_attempt"]),
         "artifact_id":aid,"artifact_name":artifact_name(bound),
         "archive_bytes":meta["size_in_bytes"],"archive_sha256":digest[7:],
         "has_scientific_ledger":snapshot["has_scientific_ledger"],
         "ledger_identity":snapshot["ledger_identity"],
         "actual_input_ready":snapshot["actual_input_ready"],
         "actual_upload_url":os.environ.get("RUN160_ARTIFACT_URL") or None,
         "actual_uploaded_utc":utc()}
    metadata,workflow=artifact_metadata(rec,bound,uploaded_current=True)
    next_parent=None;next_unit=None
    if result.get("continue_same_original_budget") and not result.get("science_failed") and not result.get("rule_change"):
        if snapshot["actual_input_ready"]:
            next_parent=rec;next_unit=bound["unit"]+1
        else:
            # An infrastructure failure before restoration has no ledger to
            # advance. Retry the same true parent, preserving this failed upload.
            next_parent=receipt_from_environment();next_unit=bound["unit"]
    plan={"schema":"run160-actual-after-upload-plan-v1",**bound,
          "actual_uploaded_raw":rec,"actual_artifact_metadata":metadata,
          "actual_workflow_attempt":workflow,"actual_preupload_snapshot":snapshot,
          "actual_worker_result":result,
          "next_actual_parent_receipt":next_parent,"next_unit":next_unit,
          "actual_driver_complete":bool(result.get("scientific_algorithm_complete")),
          "actual_continuous_geometric_certificate_proved":bool(result.get("continuous_geometric_certificate_proved")),
          "full_public_raw_upload_precedes_this_plan":True,
          "actual_administrative_runtime":execution_identity(),
          "topic_completion_claimed":False}
    put(after/"control-receipt.json",plan)
    try:
        pub=Publisher(after,request,config)
        pub.publish({**bound,"task":"after-upload","actual_uploaded_artifact":rec,
             "actual_worker_status":{k:result.get(k) for k in
                 ("scientific_unit_outcome","scientific_algorithm_complete",
                  "continuous_geometric_certificate_proved","continue_same_original_budget",
                  "science_failed","rule_change","actual_error")},
             "actual_ledger_identity":snapshot["ledger_identity"],
             "actual_frozen_metric_sha256":result.get("actual_frozen_metric_sha256"),
             "original_complete_source_identities":actual,
             "request_identity":identity(args.request),
             "next_unit_not_yet_dispatched":next_unit,"topic_completion_claimed":False})
    except RulesChanged as exc:
        plan["actual_rule_change"]=safe(str(exc));plan["next_actual_parent_receipt"]=None;plan["next_unit"]=None
        put(after/"control-receipt.json",plan)
    except Exception as exc:
        put(after/"actual-after-upload-publication-error.json",{"error":safe(str(exc)),"utc":utc(),
             "actual_complete_raw_artifact_retained":True})
    outputs({"dispatch_needed":"true" if plan["next_actual_parent_receipt"] is not None else "false",
             "actual_algorithm_complete":"true" if plan["actual_driver_complete"] else "false"})

def dispatch(args):
    bound=bindings();after=Path(os.environ["RUN160_AFTER"])
    request=get_json(args.request);config=get_json(args.config)
    validate_scientific_source(request,config)
    plan=get_json(after/"control-receipt.json")
    if any(str(plan.get(k))!=str(bound[k]) for k in ("source_commit","root_run","workflow_run","workflow_attempt","unit")):
        raise RuntimeError("After-upload plan belongs to a different actual worker")
    aid=positive_integer(os.environ.get("RUN160_RECEIPT_ARTIFACT_ID"),"actually uploaded control receipt artifact")
    status,meta=api("actions/artifacts/"+str(aid))
    expected="run160-receipt-%s-unit-%s-%s-%s"%(bound["root_run"],bound["unit"],bound["workflow_run"],bound["workflow_attempt"])
    digest=canonical_artifact_digest(os.environ.get("RUN160_RECEIPT_ARTIFACT_DIGEST"))
    if (status!=200 or meta.get("id")!=aid or meta.get("name")!=expected or
        meta.get("expired") is not False or
        str(meta.get("workflow_run",{}).get("id"))!=bound["workflow_run"] or
        meta.get("workflow_run",{}).get("head_sha")!=bound["admin_source_commit"] or
        digest is None or canonical_artifact_digest(meta.get("digest"))!=digest):
        raise RuntimeError("The actual uploaded control receipt is missing or differs")
    receipt={"artifact_id":aid,"artifact_name":expected,"archive_bytes":meta["size_in_bytes"],
             "actual_digest":digest,"actual_run":bound["workflow_run"],"actual_attempt":bound["workflow_attempt"]}
    pub=Publisher(after,request,config)
    pub.actual_pull()
    record={"actual_control_receipt_artifact":receipt,"actual_dispatched":False,
            "actual_raw_parent":plan["actual_uploaded_raw"],"topic_completion_claimed":False}
    if plan["next_actual_parent_receipt"] is not None:
        # Save actual intent before POST. An interrupted acknowledgement is not
        # blindly retried as though no child could have been dispatched.
        put(after/"actual-dispatch-intent.json",{"actual_parent":plan["next_actual_parent_receipt"],
            "next_unit":plan["next_unit"],"created_utc":utc(),"acknowledgement_pending":True})
        try:
            record["actual_dispatch_response"]=dispatch_next(
                bound,plan["next_actual_parent_receipt"],config,plan["next_unit"])
            record["actual_dispatched"]=True
        except BaseException as exc:
            record["actual_dispatch_error"]={"type":type(exc).__name__,"error":safe(str(exc)),"utc":utc(),
                                            "acknowledgement_not_assumed":True}
            put(after/"actual-dispatch-receipt.json",record)
            raise
    put(after/"actual-dispatch-receipt.json",record)
    try:
        pub.publish({**bound,"task":"dispatch",**record,"request_identity":identity(args.request),
                     "original_complete_source_identities":validate_scientific_source(request,config),
                     "topic_completion_claimed":False})
    except Exception as exc:
        put(after/"actual-dispatch-publication-error.json",{"error":safe(str(exc)),"utc":utc()})
    print(json.dumps(record),flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("command",choices=("prepare-upload","record-upload","dispatch"))
    p.add_argument("--request",required=True);p.add_argument("--config",required=True)
    a=p.parse_args()
    try:
        {"prepare-upload":prepare_upload,"record-upload":record_upload,"dispatch":dispatch}[a.command](a)
    except BaseException as exc:
        after=Path(os.environ["RUN160_AFTER"]);after.mkdir(parents=True,exist_ok=True)
        put(after/"actual-administrative-exception.json",{
            "command":a.command,"type":type(exc).__name__,"error":safe(str(exc)),
            "traceback":safe(traceback.format_exc()),"utc":utc(),
            "actual_run":os.environ.get("GITHUB_RUN_ID"),
            "actual_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "actual_scientific_source":os.environ.get("RUN160_SOURCE_COMMIT"),
            "actual_administrative_source":os.environ.get("RUN160_ADMIN_SOURCE_COMMIT"),
            "topic_completion_claimed":False})
        raise
    finally:
        after=Path(os.environ["RUN160_AFTER"]);after.mkdir(parents=True,exist_ok=True)
        put(after/"actual-read-only-GET-history.json",{
            "schema":"run160-actual-read-only-GET-history-v1","observed_utc":utc(),
            "actual_run":os.environ.get("GITHUB_RUN_ID"),
            "actual_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "actual_command":a.command,"events":list(GET_EVENTS),
            "POST_retried_by_this_policy":False})

if __name__=="__main__":main()
