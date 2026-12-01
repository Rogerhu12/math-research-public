#!/usr/bin/env python3
"""Run161: one entire unchanged Run159 posterior in one new actual attempt.

There is no scientific chunk, skipped prefix, or invented partial resume.
Every environment retry preserves its old whole raw output and starts afresh.
"""
from __future__ import annotations
import argparse,json,os,shutil,signal,subprocess,sys,time,traceback,urllib.error
from pathlib import Path
from run161_admin import (
    Publisher,RulesChanged,InfrastructureRetry,bindings,utc,put,get_json,identity,
    inventory,execution_identity,safe,validate_scientific_source)
from run161_artifacts import artifact_name,receipt_from_environment,compact_identity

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
    directory=Path(ready["output_directory"])
    answer={"actual_original_input_ready":True,"actual_output_directory":str(directory),
            "actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
            "all_existing_output_files":inventory(directory) if directory.exists() else []}
    final=directory/"posterior-result.json"
    if final.exists():
        doc=get_json(final)
        answer["actual_small_final_report"]={k:doc.get(k) for k in
            ("all_declared_posterior_operations_completed","actual_terminal_input_state_sha256",
             "coefficient_criterion","filled_support_criterion",
             "strict_positive_image_distance_conditional_on_both_phase_embeddings",
             "embedding_was_not_certified_by_this_program","unconditional_positive_image_distance_claim",
             "task_completion_claim","unresolved_if_both_criteria_negative")}
    return answer

def classification(ready,returncode,config,environment_interrupted=False):
    directory=Path(ready["output_directory"])
    final=directory/"posterior-result.json"
    failure=directory/"posterior-failure.json"
    if returncode==0 and final.exists():
        result=get_json(final)
        if (result.get("all_declared_posterior_operations_completed") is not True or
            result.get("embedding_was_not_certified_by_this_program") is not True or
            result.get("unconditional_positive_image_distance_claim") is not False or
            result.get("task_completion_claim") is not False or
            result.get("actual_terminal_input_state_sha256")!=ready["actual_original_files"]["F3_complete"]["sha256"]):
            raise RuntimeError("The actual complete posterior lacks its true input or conditional scope")
        names=("original-word-binding.json","all-portal-columns.json","all-continuous-supports.json")
        contributed=result.get("actual_whole_inputs_and_outputs",{})
        if set(contributed)!=set(names):raise RuntimeError("Complete original output identities are absent")
        for name in names:
            if compact_identity(directory/name)!={k:contributed[name].get(k) for k in ("bytes","sha256")}:
                raise RuntimeError("Actual posterior contributor differs from its whole final identity")
        binding=get_json(directory/names[0]);exact=get_json(directory/names[1]);support=get_json(directory/names[2])
        expected=config["complete_original_budget"]
        if (binding.get("original_scientific_commit")!=ready["original_source_commit"] or
            str(binding.get("original_design_run"))!=str(ready["original_root_run"]) or
            str(binding.get("original_freeze_workflow"))!=str(ready["original_freeze_run"]) or
            str(binding.get("original_refine_workflow"))!=str(ready["original_refine_run"]) or
            binding.get("actual_frozen_metric_sha256")!=ready["actual_frozen_metric_sha256"]):
            raise RuntimeError("Final posterior binding differs from its actual original producers")
        for key,role in (("frozen_metric.json","frozen_record"),("frozen_input.npz","frozen_input"),
                         ("refinement_complete.json","refinement_record"),("F3/complete.npz","F3_complete")):
            reported=binding.get("original_files",{}).get(key,{})
            if {k:reported.get(k) for k in ("bytes","sha256")}!={k:ready["actual_original_files"][role][k] for k in ("bytes","sha256")}:
                raise RuntimeError("Posterior did not consume the full bound original "+role)
        columns=exact.get("columns",[])
        levels=exact.get("all_three_original_interval_levels",[])
        wanted_frequencies={m for m in range(1,expected["m_max"]+1) if m%4}
        if (exact.get("stage")!="F3" or exact.get("radial_degree")!=expected["radial_degree"] or
            exact.get("maximum_angular_mode")!=expected["m_max"] or
            exact.get("all_original_tested_column_count")!=expected["all_cosine_sine_columns"] or
            exact.get("tested_scalar_entries")!=expected["exact_dyadic_scalar_tests"] or
            len(columns)!=expected["all_cosine_sine_columns"] or
            {(v.get("frequency"),v.get("bank")) for v in columns}!=
                {(m,b) for m in wanted_frequencies for b in ("cosine","sine")} or
            any(v.get("radial_coefficients")!=expected["radial_degree"]+1 for v in columns) or
            [v.get("decimal_precision") for v in levels]!=expected["all_germ_interval_decimal_levels"] or
            any(len(v.get("frequencies",[]))!=len(wanted_frequencies) or
                {z.get("m") for z in v.get("frequencies",[])}!=wanted_frequencies for v in levels)):
            raise RuntimeError("The actual posterior lacks all 23496 scalar tests or all three complete interval levels")
        if (support.get("unmarked_rectangles")!=expected["complete_rectangles"] or
            support.get("angular_cells")!=expected["support_q_cells"] or
            support.get("radial_cells_by_zone")!=expected["support_whole_radial_zones"] or
            support.get("all_primitive_cube_directions")!=expected["all_primitive_integer_directions"] or
            len(support.get("all_directional_bounds",[]))!=expected["all_primitive_integer_directions"]):
            raise RuntimeError("The actual continuous cover lacks its complete original boxes or directions")
        got=bool(exact.get("finite_nonzero_column") or support.get("filled_support_detects_forced_motion"))
        if (result.get("coefficient_criterion")!=exact.get("finite_nonzero_column") or
            result.get("filled_support_criterion")!=support.get("filled_support_detects_forced_motion") or
            result.get("strict_positive_image_distance_conditional_on_both_phase_embeddings")!=got or
            result.get("unresolved_if_both_criteria_negative")!=(not got)):
            raise RuntimeError("The actual completed report is inconsistent with its whole contributors")
        return {"scientific_outcome":"COMPLETE_CONDITIONAL_IMAGE_DETECTION" if got else "COMPLETE_IMAGE_DETECTION_UNRESOLVED",
                "whole_posterior_complete":True,"conditional_image_detection":got,
                "unconditional_image_claim":False,"retry_entire_original_posterior":False,
                "science_failed":False,"complete_report_identity":identity(final),
                "actual_final_state_sha256":result["actual_terminal_input_state_sha256"],
                "actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
                "actual_full_budget":expected,"actual_small_final_report":result,
                "task_completion_claimed":False}
    fail=get_json(failure) if failure.exists() else None
    environmental=bool(environment_interrupted or (isinstance(returncode,int) and returncode<0) or
        (fail and fail.get("type") in ("MemoryError","OSError","TimeoutError","ConnectionError","InterruptedError")))
    return {"scientific_outcome":"ENVIRONMENT_INTERRUPTED_FULL_POSTERIOR" if environmental else "ACTUAL_POSTERIOR_FAILED",
            "whole_posterior_complete":False,"conditional_image_detection":False,
            "unconditional_image_claim":False,"retry_entire_original_posterior":environmental,
            "science_failed":not environmental,"actual_scientific_returncode":returncode,
            "actual_failure_report":identity(failure) if failure.exists() else None,
            "actual_error":fail,"actual_frozen_metric_sha256":ready["actual_frozen_metric_sha256"],
            "task_completion_claimed":False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--request",required=True);p.add_argument("--config",required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    signal.signal(signal.SIGTERM,request_stop);signal.signal(signal.SIGINT,request_stop)
    request=get_json(args.request);config=get_json(args.config)
    out=Path(os.environ["RUN161_OUTPUT"]).resolve()
    live=Path(os.environ["RUN161_LIVE"]).resolve();live.mkdir(parents=True,exist_ok=True)
    bound=bindings();parent=receipt_from_environment()
    started=time.monotonic();last_attempt=-float("inf");publication_pending=True
    current={"schema":"run161-actual-supervision-v1",**bound,"supervisor_pid":os.getpid(),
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
        summary={**bound,"task":"posterior","current_worker":compact,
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
            env["RUN159_SOURCE_COMMIT"]=bound["original_source_commit"]
            env["RUN159_ROOT_RUN"]=str(bound["original_root_run"])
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
                # This original posterior has no atomic-box resume interface.
                # An interruption restarts its entire unchanged budget later.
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
        rc=run([sys.executable,str(admin/"run161_artifacts.py"),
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
        files=ready["actual_original_files"]
        command=[sys.executable,"-u",config["science_executable"],
                 "--repo",os.environ["RUN161_ORIGINAL_CHECKOUT"],
                 "--frozen",ready["frozen_directory"],
                 "--refinements",ready["refinements_directory"],
                 "--out",ready["output_directory"],
                 "--original-freeze-run",str(ready["original_freeze_run"]),
                 "--original-refine-run",str(ready["original_refine_run"]),
                 "--expected-frozen-record-sha256",files["frozen_record"]["sha256"],
                 "--expected-frozen-state-sha256",files["frozen_input"]["sha256"],
                 "--expected-refinement-record-sha256",files["refinement_record"]["sha256"],
                 "--expected-f3-state-sha256",files["F3_complete"]["sha256"]]
        # Exactly one whole unchanged program. There is no numerical sub-budget
        # or partial scientific restart option in this source.
        rc=run(command,"science",science=True)
        result=classification(ready,rc,config,environment_interrupted=soft or stop_error is not None)
        if stop_error is not None:
            result["rule_change"]=isinstance(stop_error,RulesChanged)
            result["actual_administrative_stop"]={"type":type(stop_error).__name__,"error":safe(str(stop_error))}
            if isinstance(stop_error,RulesChanged):result["retry_entire_original_posterior"]=False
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
                "whole_posterior_complete":False,"conditional_image_detection":False,
                "retry_entire_original_posterior":retry,"science_failed":science_started and not retry and not isinstance(exc,RulesChanged),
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
                    "whole_posterior_complete":False,"conditional_image_detection":False,
                    "retry_entire_original_posterior":False,"science_failed":True,"rule_change":False}
        result={"schema":"run161-actual-whole-posterior-result-v1",**bound,**result,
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
                    staging.name.startswith("run161-complete-restore-")):
                os.replace(staging,worker/"actual-incomplete-original-restore")
        original_binding=out/"bindings"/"actual-original-word.json"
        snapshot={"schema":"run161-actual-preupload-snapshot-v1",**bound,
                  "worker_result_identity":compact_identity(out/"worker-result.json"),
                  "actual_input_ready":bool(ready),
                  "original_binding_identity":compact_identity(original_binding) if original_binding.exists() else None,
                  "actual_current_posterior_directory":str(Path(ready["output_directory"]).relative_to(out)) if ready else None,
                  "complete_current_output_files":inventory(Path(ready["output_directory"])) if ready and Path(ready["output_directory"]).exists() else [],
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
                stream.write("posterior_complete="+("true" if result["whole_posterior_complete"] else "false")+"\n")
        print(json.dumps({k:result.get(k) for k in ("scientific_outcome","whole_posterior_complete",
              "conditional_image_detection","retry_entire_original_posterior","science_failed","rule_change")}),flush=True)
    return 1 if result.get("science_failed") or result.get("input_or_administration_failed") or result.get("rule_change") else 0

if __name__=="__main__":sys.exit(main())
