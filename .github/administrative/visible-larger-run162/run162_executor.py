#!/usr/bin/env python3
"""Run162: continue the whole original Run158 audit with its explicit layout repair.

Original complete time records are immutable. A real interruption preserves
that full prefix; only its remaining original work is resumed on a true upload.
"""
from __future__ import annotations
import argparse,json,os,shutil,signal,subprocess,sys,time,traceback,urllib.error
from pathlib import Path
from run162_admin import (
    Publisher,RulesChanged,InfrastructureRetry,bindings,utc,put,get_json,identity,
    inventory,execution_identity,safe,validate_scientific_source)
from run162_artifacts import (artifact_name,receipt_from_environment,compact_identity,
                              original_prefixes,ready_from_base)

_STOP=False
def request_stop(signum,frame):
    global _STOP
    _STOP=True

def exact_process_start(pid):
    path=Path("/proc")/str(pid)/"stat"
    try:
        tail=path.read_text().rsplit(")",1)[1].split()
        return tail[19]
    except (OSError,IndexError):return None

def progress(ready):
    if not ready:return {"actual_original_input_ready":False}
    root=Path(ready["original_root"]);directory=Path(ready["native_audit_directory"])
    provenance=Path(ready["provenance_directory"])
    answer={"actual_original_input_ready":True,
            "actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
            "actual_original_word_identity":ready["original_word_identity"],
            "actual_complete_original_time_counts":original_prefixes(root)["actual_time_prefix_counts"],
            "current_layout_execution_identity":compact_identity(provenance/"layout-execution.json")
                 if (provenance/"layout-execution.json").exists() else None}
    final=directory/"audit.json"
    if final.exists():
        doc=get_json(final)
        answer["actual_native_audit_identity"]=compact_identity(final)
        answer["actual_small_native_report"]={k:doc.get(k) for k in
            ("status","metric_sha256","all_reported_sampled_checks_pass","failed_sampled_checks",
             "common_grid_refinement_errors","dense_gram_component_max",
             "normal_chord_mesh_infimum","whole_mesh_diameter_max",
             "analytic_late_phase_material_lower_bound",
             "continuous_all_time_certificate","topic_complete")}
    return answer

def native_budget(config):
    budget=config["complete_original_audit"]
    levels=[]
    for key in ("common_grid","dense_grid"):
        level=budget[key]
        levels.append({"name":level["name"],"ns":level["each_core_meridian_nodes"],
            "nu":level["each_shoulder_meridian_nodes"],"nq":level["full_circle_nodes"],
            "nt":level["time_nodes"],"nmetric":level["metric_and_integral_quadrature_nodes"]})
    pair=budget["normal_pairs"]
    return {"levels":levels,"normal_pairs":{"times":pair["time_nodes"],
        "core_meridian_nodes":pair["core_meridian_nodes"],"angular_nodes":pair["full_circle_nodes"],
        "shoulder_meridian_nodes":pair["shoulder_meridian_nodes"],"row_block":pair["row_block"],
        "target_radius":pair["signed_probe_radius"]},"mesh_times":budget["material_frames"]}

def classification(ready,returncode,config,environment_interrupted=False):
    directory=Path(ready["native_audit_directory"]);provenance=Path(ready["provenance_directory"])
    execution=provenance/"layout-execution.json";failure=provenance/"actual-layout-failure.json"
    record=get_json(execution) if execution.exists() else None
    if returncode==0 and record is not None:
        if (record.get("status")!="ORIGINAL_FULL_AUDIT_COMPLETED_WITH_EXPLICIT_LAYOUT_REPAIR" or
            record.get("all_original_audit_operations_completed") is not True or
            record.get("actual_original_states_unchanged") is not True or
            record.get("whole_existing_original_prefix_bytes_unchanged") is not True or
            record.get("original_source_bytes_preserved") is not True or
            record.get("actual_execution_is_not_claimed_unmodified") is not True or
            record.get("numerical_formula_grid_budget_state_and_frozen_metric_changed") is not False or
            record.get("topic_complete") is not False):
            raise RuntimeError("Actual original audit lacks complete coverage, unchanged states, or explicit repair scope")
        if (record.get("adapter_source_commit")!=ready["source_commit"] or
            record.get("original_source_commit")!=ready["original_source_commit"] or
            str(record.get("original_root_run"))!=str(ready["original_root_run"]) or
            str(record.get("actual_GITHUB_RUN_ID_not_relabelled"))!=ready["workflow_run"] or
            str(record.get("runtime",{}).get("actual_workflow_attempt"))!=ready["workflow_attempt"] or
            record.get("actual_current_parent_artifact")!=ready["actual_parent_receipt"] or
            {k:record.get("actual_parent_binding",{}).get(k) for k in ("bytes","sha256")}!=ready["parent_binding_identity"]):
            raise RuntimeError("Actual repaired audit belongs to a different parent, source or execution")
        expected=native_budget(config)
        if record.get("actual_unchanged_audit_budget")!=expected:
            raise RuntimeError("Actual original audit budget changed")
        for name,key in (("audit.json","actual_native_audit_identity"),
                         ("artifact_identity.json","actual_native_artifact_identity")):
            if compact_identity(directory/name)!={k:record.get(key,{}).get(k) for k in ("bytes","sha256")}:
                raise RuntimeError("Actual complete native audit identity differs")
        result=get_json(directory/"audit.json");mesh=get_json(directory/"mesh_manifest.json")
        python_files={Path(v["path"]).name:{k:v[k] for k in ("bytes","sha256")}
                      for v in config["original_run158_files"] if v["path"].endswith(".py")}
        expected_counts={"F1-A1":33,"F2-A1":33,"F3-A1":33,"F3-A2":65,"normal_pairs":17}
        counts=original_prefixes(Path(ready["original_root"]))["actual_time_prefix_counts"]
        if (result.get("run")!=158 or result.get("metric_sha256")!=ready["actual_frozen_metric_sha256"] or
            result.get("source_identity")!=python_files or
            result.get("full_budget",{}).get("audit_levels")!=expected["levels"] or
            result.get("full_budget",{}).get("normal_pairs")!=expected["normal_pairs"] or
            counts!=expected_counts or len(mesh.get("frames",[]))!=5 or
            [r.get("t") for r in mesh["frames"]]!=expected["mesh_times"] or
            result.get("continuous_all_time_certificate") is not False or
            result.get("topic_complete") is not False or result.get("global_reach_lower_bound") is not None):
            raise RuntimeError("Native full audit lacks its original metric, sources, time coverage or bounded scope")
        checks=result.get("sampled_numerical_checks",{})
        if not checks or any(type(v) is not bool for v in checks.values()):
            raise RuntimeError("The original sampled check classification is absent")
        passed=all(checks.values())
        failed=[k for k,v in checks.items() if not v]
        if (result.get("all_reported_sampled_checks_pass")!=passed or
            set(result.get("failed_sampled_checks",[]))!=set(failed)):
            raise RuntimeError("The actual native audit sampled classification is inconsistent")
        small={k:result.get(k) for k in (
            "status","metric_sha256","common_grid_refinement_errors","dense_gram_component_max",
            "normal_chord_mesh_infimum","whole_mesh_diameter_max",
            "analytic_late_phase_material_lower_bound","all_reported_sampled_checks_pass",
            "failed_sampled_checks","machine_floor_established","continuous_all_time_certificate",
            "global_reach_lower_bound","delta_E_proved","topic_complete")}
        return {"scientific_outcome":"ORIGINAL_FULL_AUDIT_COMPLETE_SAMPLED_GATES_PASS"
                                      if passed else "ORIGINAL_FULL_AUDIT_COMPLETE_SAMPLED_GATES_FAILED",
            "whole_original_audit_complete":True,"all_reported_sampled_checks_pass":passed,
            "retry_remaining_original_audit":False,"science_failed":False,
            "sampled_candidate_failed":not passed,
            "actual_complete_original_time_counts":counts,
            "actual_full_original_budget":config["complete_original_audit"],
            "actual_native_audit_identity":compact_identity(directory/"audit.json"),
            "actual_layout_execution_identity":compact_identity(execution),
            "actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
            "actual_all_five_material_frames_delivered":mesh.get("all_five_material_frames_delivered"),
            "actual_small_native_report":small,"continuous_all_time_certificate":False,
            "topic_completion_claimed":False}
    fail=get_json(failure) if failure.exists() else None
    error=fail.get("actual_error",{}) if fail else {}
    environmental=bool(environment_interrupted or (isinstance(returncode,int) and returncode<0) or
        error.get("type") in ("MemoryError","OSError","TimeoutError","ConnectionError","InterruptedError"))
    return {"scientific_outcome":"ENVIRONMENT_INTERRUPTED_ORIGINAL_AUDIT" if environmental
                                    else "ACTUAL_ORIGINAL_AUDIT_CONTINUATION_FAILED",
            "whole_original_audit_complete":False,"all_reported_sampled_checks_pass":False,
            "retry_remaining_original_audit":environmental,"science_failed":not environmental,
            "actual_scientific_returncode":returncode,
            "actual_failure_report":compact_identity(failure) if failure.exists() else None,
            "actual_error":error or None,
            "actual_complete_original_time_counts":original_prefixes(Path(ready["original_root"]))["actual_time_prefix_counts"],
            "actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
            "topic_completion_claimed":False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--request",required=True);p.add_argument("--config",required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    signal.signal(signal.SIGTERM,request_stop);signal.signal(signal.SIGINT,request_stop)
    request=get_json(args.request);config=get_json(args.config)
    out=Path(os.environ["RUN162_OUTPUT"]).resolve()
    live=Path(os.environ["RUN162_LIVE"]).resolve();live.mkdir(parents=True,exist_ok=True)
    bound=bindings();parent=receipt_from_environment()
    started=time.monotonic();last_attempt=-float("inf");publication_pending=True
    current={"schema":"run162-actual-supervision-v1",**bound,"supervisor_pid":os.getpid(),
             "started_utc":utc(),"setup_conclusion":args.setup_conclusion,"children":[],
             "expected_artifact_name":artifact_name(bound),"actual_uploaded_artifact":None,
             "actual_administrative_runtime":execution_identity(),
             "topic_completion_claimed":False}
    history=live/"supervision.json";put(history,current)
    publisher=None;child=None;actual=[];ready=None;result=None;stop_error=None
    science_started=False;soft=False
    def save():put(history,current)
    def publish():
        nonlocal last_attempt,publication_pending
        compact={k:current.get(k) for k in ("supervisor_pid","started_utc","status","returned_utc",
                    "scientific_pid","scientific_returncode","soft_deadline_signalled")}
        compact["last_actual_child"]=current["children"][-1] if current["children"] else None
        summary={**bound,"task":"audit_continuation","current_worker":compact,
                 "request_identity":identity(args.request),"original_complete_source_identities":actual,
                 "actual_parent_receipt":parent,
                 "actual_scientific_progress":progress(ready) if science_started else None,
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
        nonlocal child,soft,stop_error,science_started
        console=live/(label+".log");handle=console.open("w")
        env=os.environ.copy()
        if science:
            # The mathematical driver needs only already restored local inputs.
            # It receives no GitHub or user authentication credential.
            env.pop("GITHUB_TOKEN",None);env.pop("GH_TOKEN",None)
            env["RUN158_SOURCE_COMMIT"]=bound["original_source_commit"]
            env["RUN158_ROOT_RUN"]=str(bound["original_root_run"])
            science_started=True
        child=subprocess.Popen(command,stdout=handle,stderr=subprocess.STDOUT,
                               start_new_session=True,env=env)
        row={"role":label,"pid":child.pid,"proc_start_ticks":exact_process_start(child.pid),
             "command":command,"started_utc":utc(),"actual_returncode":None}
        current["children"].append(row);current["status"]="RUNNING_"+label.upper()
        if science:current["scientific_pid"]=child.pid
        save()
        signalled=False;signal_time=None
        try:
            pulse(force=True)
        except (RulesChanged,InfrastructureRetry) as exc:
            stop_error=exc
        while child.poll() is None:
            if stop_error is None:
                try:pulse()
                except (RulesChanged,InfrastructureRetry) as exc:stop_error=exc
            elif isinstance(stop_error,InfrastructureRetry):
                # Keep attempting actual pulls while the interrupted process returns.
                try:pulse()
                except (RulesChanged,InfrastructureRetry) as exc:
                    if isinstance(exc,RulesChanged):stop_error=exc
            expired=_STOP or time.monotonic()-started>=config["worker_soft_seconds"]
            if (expired or stop_error is not None) and not signalled:
                signalled=True;signal_time=time.monotonic();soft=soft or expired
                os.killpg(child.pid,signal.SIGTERM)
                row["actual_signal"]="SIGTERM";row["signal_utc"]=utc()
                row["signal_reason"]=type(stop_error).__name__ if stop_error else "original administrative soft deadline"
                current["soft_deadline_signalled"]=expired;save()
                # The original native audit persists only complete time slices.
                # The next genuine parent resumes that same consecutive prefix;
                # an unfinished time is evaluated again with its complete budget.
            if signalled and child.poll() is None and time.monotonic()-signal_time>=20:
                os.killpg(child.pid,signal.SIGKILL)
                row["actual_escalation"]="SIGKILL after actual 20-second TERM timeout"
                row["escalation_utc"]=utc();save()
            time.sleep(5)
        handle.close();row["actual_returncode"]=child.returncode
        row["returned_utc"]=utc();row["complete_console_identity"]=identity(console)
        if science:current["scientific_returncode"]=child.returncode
        save()
        return child.returncode
    try:
        actual=validate_scientific_source(request,config);save()
        if args.setup_conclusion!="success" or sys.version.split()[0]!=config["original_environment"]["python"]:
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
        rc=run([sys.executable,str(admin/"run162_artifacts.py"),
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
        command=[sys.executable,"-u",config["science_executable"],
                 "--request",args.request,
                 "--original-repo",os.environ["RUN162_ORIGINAL_CHECKOUT"],
                 "--parent-root",ready["original_root"],
                 "--parent-binding",ready["parent_binding"],
                 "--provenance-out",ready["provenance_directory"]]
        # Exactly the declared layout adapter calls the unchanged original A.main.
        # It reuses only actual immutable native complete-time records. No budget
        # or numerical formula is substituted by the administrative continuation.
        rc=run(command,"science",science=True)
        result=classification(ready,rc,config,environment_interrupted=soft or stop_error is not None)
        if stop_error is not None:
            result["rule_change"]=isinstance(stop_error,RulesChanged)
            result["actual_administrative_stop"]={"type":type(stop_error).__name__,"error":safe(str(stop_error))}
            if isinstance(stop_error,RulesChanged):result["retry_remaining_original_audit"]=False
        else:result["rule_change"]=False
    except BaseException as exc:
        if child is not None and child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=20)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL);child.wait()
            if current["children"]:
                current["children"][-1]["actual_returncode"]=child.returncode
                current["children"][-1]["returned_utc"]=utc()
                current["children"][-1]["actual_exception_shutdown"]=True
            if science_started:current["scientific_returncode"]=child.returncode
        retry=isinstance(exc,(InfrastructureRetry,urllib.error.URLError,TimeoutError,OSError,MemoryError))
        result={"scientific_outcome":"ACTUAL_WORKER_EXCEPTION",
                "whole_original_audit_complete":False,"all_reported_sampled_checks_pass":False,
                "retry_remaining_original_audit":retry,"science_failed":science_started and not retry and not isinstance(exc,RulesChanged),
                "input_or_administration_failed":not science_started and not retry and not isinstance(exc,RulesChanged),
                "rule_change":isinstance(exc,RulesChanged),
                "actual_error":{"type":type(exc).__name__,"error":safe(str(exc)),
                                "traceback":safe(traceback.format_exc()),"utc":utc()}}
    finally:
        current["returned_utc"]=utc();current["status"]="WORKER_RETURNED"
        current["actual_child_still_running"]=bool(child is not None and child.poll() is None)
        try:current["actual_scientific_progress"]=progress(ready) if science_started else None
        except Exception as exc:current["actual_progress_read_error"]=safe(str(exc))
        save()
        if result is None:
            result={"scientific_outcome":"NO_COMPLETED_WORKER_CLASSIFICATION",
                    "whole_original_audit_complete":False,"all_reported_sampled_checks_pass":False,
                    "retry_remaining_original_audit":False,"science_failed":True,"rule_change":False}
        result={"schema":"run162-actual-original-audit-result-v1",**bound,**result,
                "actual_supervisor_pid":os.getpid(),"actual_scientific_pid":current.get("scientific_pid"),
                "actual_scientific_returncode":current.get("scientific_returncode"),
                "actual_scientific_child_started":science_started,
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
        if not failed.exists():failed=live/"restore-started.json"
        if failed.exists():
            staging=Path(get_json(failed).get("actual_incomplete_staging_directory",""))
            if (staging.is_dir() and staging.parent==out.parent and
                    staging.name.startswith("run162-complete-restore-")):
                os.replace(staging,worker/"actual-incomplete-original-restore")
        # A restore can have finished before live/input-ready was persisted.
        # Recover its exact existing immutable binding; do not invent a parent.
        if ready is None:
            try:ready=ready_from_base(out,bound,parent,config,request)
            except Exception as exc:
                put(live/"actual-ready-recovery-error.json",{"error":safe(str(exc)),"utc":utc()})
        original_binding=out/"bindings"/"original-audit-word.json"
        native=Path(ready["native_audit_directory"]) if ready else None
        provenance=Path(ready["provenance_directory"]) if ready else None
        snapshot={"schema":"run162-actual-preupload-snapshot-v1",**bound,
                  "worker_result_identity":compact_identity(out/"worker-result.json"),
                  "actual_input_ready":bool(ready),
                  "original_word_identity":compact_identity(original_binding) if original_binding.exists() else None,
                  "actual_current_native_audit_directory":str(native.relative_to(out)) if native else None,
                  "actual_current_provenance_directory":str(provenance.relative_to(out)) if provenance else None,
                  "complete_current_native_audit_files":inventory(native) if native and native.exists() else [],
                  "complete_current_execution_files":inventory(provenance) if provenance and provenance.exists() else [],
                  "actual_child_still_running":current["actual_child_still_running"],
                  "full_raw_archive_is_the_complete_output_directory":True,
                  "all_original_raw_members_and_earlier_attempts_retained":True,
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
                stream.write("original_audit_complete="+("true" if result["whole_original_audit_complete"] else "false")+"\n")
        print(json.dumps({k:result.get(k) for k in ("scientific_outcome","whole_original_audit_complete",
              "all_reported_sampled_checks_pass","retry_remaining_original_audit","science_failed","rule_change")}),flush=True)
    return 1 if result.get("science_failed") or result.get("input_or_administration_failed") or result.get("rule_change") else 0

if __name__=="__main__":sys.exit(main())
