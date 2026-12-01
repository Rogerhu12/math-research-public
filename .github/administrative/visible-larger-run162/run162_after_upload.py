#!/usr/bin/env python3
"""Run162 actual full audit upload, truthful outcome and real-prefix continuation."""
from __future__ import annotations
import argparse,json,os,shutil,signal,time,traceback
from pathlib import Path
from run162_admin import (
    Publisher,RulesChanged,InfrastructureRetry,bindings,api,utc,put,get_json,identity,
    inventory,execution_identity,safe,validate_scientific_source,canonical_artifact_digest,
    positive_integer,dispatch_next)
from run162_artifacts import (
    artifact_name,artifact_metadata,receipt_from_environment,compact_identity,
    ready_from_base,original_prefixes)

def outputs(values):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            for key,value in values.items():f.write(key+"="+str(value)+"\n")

def same_process(row):
    path=Path("/proc")/str(row.get("pid"))/"stat"
    if path.exists() and not row.get("proc_start_ticks"):
        raise RuntimeError("A still-existing process lacks its actual start-time identity")
    try:
        values=path.read_text().rsplit(")",1)[1].split()
        if values[0]=="Z":return False
        tick=values[19]
    except (OSError,IndexError):return False
    return bool(row.get("proc_start_ticks") and tick==row["proc_start_ticks"])

def current_result(path,bound):
    if not path.exists():return None
    result=get_json(path)
    if (result.get("schema")!="run162-actual-original-audit-result-v1" or
        any(str(result.get(k))!=str(bound[k]) for k in
            ("source_commit","admin_source_commit","root_run","attempt_index","workflow_run","workflow_attempt"))):
        return None
    return result

def preserve_previous(path,out,bound,label):
    if path.exists():
        directory=Path(out)/"administrative"/(label+"-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
        directory.mkdir(parents=True,exist_ok=True)
        target=directory/path.name
        if target.exists():
            if compact_identity(target)!=compact_identity(path):
                raise RuntimeError("A different prior owned record may not be overwritten")
            path.unlink()
        else:os.replace(path,target)

def prepare_upload(args):
    bound=bindings();out=Path(os.environ["RUN162_OUTPUT"]);live=Path(os.environ["RUN162_LIVE"])
    request=get_json(args.request);config=get_json(args.config)
    actual=validate_scientific_source(request,config);parent=receipt_from_environment()
    rule_changed=False;pull_error=None;publisher=None
    try:publisher=Publisher(live,request,config)
    except Exception as exc:pull_error=safe(str(exc))
    def checked_pull():
        nonlocal rule_changed,pull_error
        if publisher is None:return
        try:publisher.actual_pull()
        except RulesChanged as exc:rule_changed=True;pull_error=safe(str(exc))
        except Exception as exc:pull_error=safe(str(exc))
    checked_pull()
    history=live/"supervision.json";current=get_json(history) if history.exists() else None
    if current:
        if any(str(current.get(k))!=str(bound[k]) for k in
               ("workflow_run","workflow_attempt","source_commit","admin_source_commit","attempt_index")):
            raise RuntimeError("Preservation encountered a different actual process record")
        for child in current.get("children",[]):
            if child.get("actual_returncode") is None and same_process(child):
                os.killpg(int(child["pid"]),signal.SIGTERM)
                child["preservation_actual_signal"]="SIGTERM";child["preservation_signal_utc"]=utc()
                put(history,current);started=time.monotonic();killed=False
                while same_process(child):
                    if time.monotonic()-started>=20 and not killed:
                        os.killpg(int(child["pid"]),signal.SIGKILL);killed=True
                        child["preservation_actual_escalation"]="SIGKILL after an actual 20-second TERM timeout"
                        child["preservation_escalation_utc"]=utc();put(history,current)
                    last=publisher.last_successful_pull_monotonic if publisher is not None else None
                    if publisher is not None and not rule_changed and (
                        last is None or time.monotonic()-last>=config["publication_interval_seconds"]):
                        checked_pull()
                    time.sleep(5)
                child["quiescent_observed_utc"]=utc()
                # The exit code is not guessed by a process that was not its parent.
                child["exit_code_not_observed_by_preservation"]=True;put(history,current)
    out.mkdir(parents=True,exist_ok=True)
    worker=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
    worker.mkdir(parents=True,exist_ok=True)
    failed=live/"restore-failure.json"
    if not failed.exists():failed=live/"restore-started.json"
    if failed.exists():
        staging=Path(get_json(failed).get("actual_incomplete_staging_directory",""))
        if staging.is_dir() and staging.parent==out.parent and staging.name.startswith("run162-complete-restore-"):
            destination=worker/"actual-incomplete-original-restore"
            if destination.exists():raise RuntimeError("An earlier incomplete original restore may not be overwritten")
            os.replace(staging,destination)
    ready=None;binding_error=None
    try:ready=ready_from_base(out,bound,parent,config,request)
    except Exception as exc:
        binding_error={"type":type(exc).__name__,"error":safe(str(exc)),"utc":utc()}
        put(live/"actual-preservation-binding-error.json",binding_error)
    file=out/"worker-result.json";result=current_result(file,bound)
    if result is None:
        directory=Path(ready["provenance_directory"]) if ready else None
        failure=directory/"actual-layout-failure.json" if directory else None
        doc=get_json(failure) if failure is not None and failure.exists() else None
        environmental=bool(doc and doc.get("actual_error",{}).get("type") in
            ("MemoryError","OSError","TimeoutError","ConnectionError","InterruptedError"))
        unknown=doc is None
        result={"schema":"run162-actual-original-audit-result-v1",**bound,
          "scientific_outcome":"INTERRUPTED_WITHOUT_A_CURRENT_FINAL_WORKER_RESULT",
          "whole_original_audit_complete":False,"all_reported_sampled_checks_pass":False,
          "continuous_all_time_certificate":False,
          "retry_remaining_original_audit":environmental or unknown,
          "science_failed":not environmental and not unknown,
          "rule_change":False,"actual_original_input_ready":bool(ready),
          "actual_scientific_returncode":None,"actual_child_still_running":False,
          "actual_parent_receipt":parent,
          "actual_failure_report":identity(failure) if failure is not None and failure.exists() else None,
          "actual_error":doc,"complete_original_source_identities":actual,
          "actual_scientific_exit_not_reconstructed":True,
          "completion_not_inferred_from_job_outcome":True,"topic_completion_claimed":False}
        preserve_previous(file,out,bound,"recovered-before")
        put(file,result)
    if binding_error is not None:
        result["input_or_administration_failed"]=True
        result["retry_remaining_original_audit"]=False
        result["actual_preservation_binding_error"]=binding_error;put(file,result)
    if rule_changed:
        result["rule_change"]=True;result["retry_remaining_original_audit"]=False
        result["actual_rule_change_before_upload"]=pull_error;put(file,result)
    if result.get("actual_child_still_running"):
        raise RuntimeError("A live scientific child may not be snapshotted as a complete upload")
    binding=out/"bindings"/"original-audit-word.json"
    native=Path(ready["native_audit_directory"]) if ready else None
    provenance=Path(ready["provenance_directory"]) if ready else None
    snapshot={"schema":"run162-actual-preupload-snapshot-v1",**bound,
       "worker_result_identity":compact_identity(file),
       "actual_input_ready":bool(ready),
       "original_word_identity":compact_identity(binding) if binding.exists() else None,
       "actual_current_native_audit_directory":str(native.relative_to(out)) if native else None,
       "actual_current_provenance_directory":str(provenance.relative_to(out)) if provenance else None,
       "complete_current_native_audit_files":inventory(native) if native and native.exists() else [],
       "complete_current_execution_files":inventory(provenance) if provenance and provenance.exists() else [],
       "actual_complete_original_time_counts":original_prefixes(Path(ready["original_root"]))["actual_time_prefix_counts"] if ready else None,
       "all_original_output_files_and_earlier_attempts_included":True,
       "scientific_child_quiescent_before_snapshot":True,"observed_utc":utc(),
       "topic_completion_claimed":False}
    old=out/"preupload-snapshot.json"
    if old.exists():
        previous=get_json(old)
        if str(previous.get("workflow_run"))!=bound["workflow_run"] or str(previous.get("workflow_attempt"))!=bound["workflow_attempt"]:
            preserve_previous(old,out,bound,"snapshot-before")
    put(old,snapshot)
    if live.exists():shutil.copytree(live,worker/"supervision",dirs_exist_ok=True)
    outputs({"upload_ready":"true","artifact_name":artifact_name(bound)})

def record_upload(args):
    bound=bindings();out=Path(os.environ["RUN162_OUTPUT"]);after=Path(os.environ["RUN162_AFTER"])
    after.mkdir(parents=True,exist_ok=True)
    request=get_json(args.request);config=get_json(args.config)
    actual=validate_scientific_source(request,config)
    snapshot=get_json(out/"preupload-snapshot.json")
    if any(str(snapshot.get(k))!=str(bound[k]) for k in
           ("workflow_run","workflow_attempt","source_commit","attempt_index","root_run","admin_source_commit")):
        raise RuntimeError("Actual upload snapshot belongs to a different whole attempt")
    result=current_result(out/"worker-result.json",bound)
    if result is None or compact_identity(out/"worker-result.json")!=snapshot["worker_result_identity"]:
        raise RuntimeError("Actual worker result changed after its preupload snapshot")
    original_binding=out/"bindings"/"original-audit-word.json"
    if bool(original_binding.exists())!=bool(snapshot["original_word_identity"]):
        raise RuntimeError("Actual original audit-word presence changed during upload")
    if original_binding.exists() and compact_identity(original_binding)!=snapshot["original_word_identity"]:
        raise RuntimeError("Complete original audit-word binding changed during upload")
    for directory_key,inventory_key in (
        ("actual_current_native_audit_directory","complete_current_native_audit_files"),
        ("actual_current_provenance_directory","complete_current_execution_files")):
        directory=snapshot[directory_key]
        files=inventory(out/directory) if directory is not None and (out/directory).exists() else []
        if files!=snapshot[inventory_key]:
            raise RuntimeError("Actual original audit prefix or explicit execution record changed during upload")
    aid=positive_integer(os.environ.get("RUN162_ARTIFACT_ID"),"actual uploaded full raw artifact")
    digest=canonical_artifact_digest(os.environ.get("RUN162_ARTIFACT_DIGEST"))
    if digest is None:raise RuntimeError("Actual whole uploaded archive digest is absent")
    status,meta=api("actions/artifacts/"+str(aid))
    if status!=200:raise InfrastructureRetry("Actual uploaded artifact metadata is unavailable")
    rec={"schema":"run162-actual-uploaded-audit-parent-v1","kind":"audit_continuation",
         "source_commit":bound["source_commit"],"admin_source_commit":bound["admin_source_commit"],
         "original_source_commit":bound["original_source_commit"],
         "original_root_run":bound["original_root_run"],
         "root_run":bound["root_run"],"attempt_index":bound["attempt_index"],
         "run_id":int(bound["workflow_run"]),"run_attempt":int(bound["workflow_attempt"]),
         "artifact_id":aid,"artifact_name":artifact_name(bound),
         "archive_bytes":meta["size_in_bytes"],"archive_sha256":digest[7:],
         "actual_input_ready":snapshot["actual_input_ready"],
         "original_word_identity":snapshot["original_word_identity"],
         "actual_upload_url":os.environ.get("RUN162_ARTIFACT_URL") or None,
         "actual_uploaded_utc":utc()}
    metadata,workflow=artifact_metadata(rec,bound,uploaded_current=True)
    retry=bool(result.get("retry_remaining_original_audit") and not result.get("science_failed") and
               not result.get("input_or_administration_failed") and not result.get("rule_change"))
    # Even a failure before full restoration passes through this genuine uploaded
    # raw parent, preserving all prior attempts and the SAME original failed artifact.
    plan={"schema":"run162-actual-after-upload-plan-v1",**bound,
          "actual_uploaded_raw":rec,"actual_artifact_metadata":metadata,
          "actual_workflow_attempt":workflow,"actual_preupload_snapshot":snapshot,
          "actual_worker_result":result,
          "next_actual_parent_receipt":rec if retry else None,
          "next_attempt_index":bound["attempt_index"]+1 if retry else None,
          "actual_whole_original_audit_complete":bool(result.get("whole_original_audit_complete")),
          "actual_sampled_checks_pass":bool(result.get("all_reported_sampled_checks_pass")),
          "continuous_all_time_certificate":False,"full_public_raw_upload_precedes_this_plan":True,
          "actual_administrative_runtime":execution_identity(),"topic_completion_claimed":False}
    put(after/"control-receipt.json",plan)
    try:
        pub=Publisher(after,request,config)
        pub.publish({**bound,"task":"after-upload","actual_uploaded_artifact":rec,
             "actual_worker_status":{k:result.get(k) for k in
                 ("scientific_outcome","whole_original_audit_complete","all_reported_sampled_checks_pass",
                  "retry_remaining_original_audit","science_failed","input_or_administration_failed","rule_change","actual_error")},
             "actual_small_native_result":result.get("actual_small_native_report"),
             "actual_original_word_identity":snapshot["original_word_identity"],
             "actual_frozen_metric_sha256":result.get("actual_frozen_metric_sha256"),
             "original_complete_source_identities":actual,"request_identity":identity(args.request),
             "next_original_prefix_continuation_not_yet_dispatched":plan["next_attempt_index"],
             "topic_completion_claimed":False})
    except RulesChanged as exc:
        plan["actual_rule_change"]=safe(str(exc))
        plan["next_actual_parent_receipt"]=None;plan["next_attempt_index"]=None
        put(after/"control-receipt.json",plan)
    except Exception as exc:
        put(after/"actual-after-upload-publication-error.json",{"error":safe(str(exc)),"utc":utc(),
             "actual_complete_raw_artifact_retained":True})
    outputs({"dispatch_needed":"true" if plan["next_actual_parent_receipt"] is not None else "false",
             "actual_original_audit_complete":"true" if plan["actual_whole_original_audit_complete"] else "false"})

def dispatch(args):
    bound=bindings();after=Path(os.environ["RUN162_AFTER"])
    request=get_json(args.request);config=get_json(args.config)
    validate_scientific_source(request,config)
    plan=get_json(after/"control-receipt.json")
    if any(str(plan.get(k))!=str(bound[k]) for k in
           ("source_commit","admin_source_commit","root_run","workflow_run","workflow_attempt","attempt_index")):
        raise RuntimeError("After-upload plan belongs to a different actual original-audit worker")
    aid=positive_integer(os.environ.get("RUN162_RECEIPT_ARTIFACT_ID"),"actually uploaded control receipt")
    status,meta=api("actions/artifacts/"+str(aid))
    status2,run=api("actions/runs/"+bound["workflow_run"]+"/attempts/"+bound["workflow_attempt"])
    expected="run162-receipt-%s-audit-%s-%s-%s"%(bound["root_run"],bound["attempt_index"],bound["workflow_run"],bound["workflow_attempt"])
    digest=canonical_artifact_digest(os.environ.get("RUN162_RECEIPT_ARTIFACT_DIGEST"))
    if (status!=200 or status2!=200 or meta.get("id")!=aid or meta.get("name")!=expected or
        meta.get("expired") is not False or
        str(meta.get("workflow_run",{}).get("id"))!=bound["workflow_run"] or
        meta.get("workflow_run",{}).get("head_sha")!=bound["admin_source_commit"] or
        str(run.get("id"))!=bound["workflow_run"] or str(run.get("run_attempt"))!=bound["workflow_attempt"] or
        run.get("head_sha")!=bound["admin_source_commit"] or
        digest is None or canonical_artifact_digest(meta.get("digest"))!=digest):
        raise RuntimeError("Actual uploaded control receipt or actual attempt is missing or differs")
    receipt={"artifact_id":aid,"artifact_name":expected,"archive_bytes":meta["size_in_bytes"],
             "actual_digest":digest,"actual_run":bound["workflow_run"],"actual_attempt":bound["workflow_attempt"]}
    pub=Publisher(after,request,config);pub.actual_pull()
    record={"actual_control_receipt_artifact":receipt,"actual_dispatched":False,
            "actual_raw_parent":plan["actual_uploaded_raw"],"topic_completion_claimed":False}
    if plan["next_actual_parent_receipt"] is not None:
        put(after/"actual-dispatch-intent.json",{"actual_parent":plan["next_actual_parent_receipt"],
            "next_attempt_index":plan["next_attempt_index"],"created_utc":utc(),
            "same_original_full_audit_with_actual_complete_time_prefix":True,"acknowledgement_pending":True})
        try:
            record["actual_dispatch_response"]=dispatch_next(bound,plan["next_actual_parent_receipt"],config)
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
        after=Path(os.environ["RUN162_AFTER"]);after.mkdir(parents=True,exist_ok=True)
        put(after/"actual-administrative-exception.json",{
            "command":a.command,"type":type(exc).__name__,"error":safe(str(exc)),
            "traceback":safe(traceback.format_exc()),"utc":utc(),
            "actual_run":os.environ.get("GITHUB_RUN_ID"),"actual_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "actual_scientific_source":os.environ.get("RUN162_SOURCE_COMMIT"),
            "actual_administrative_source":os.environ.get("RUN162_ADMIN_SOURCE_COMMIT"),
            "topic_completion_claimed":False})
        raise

if __name__=="__main__":main()
