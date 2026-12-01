#!/usr/bin/env python3
"""Run157 public original-budget producer; administrative source is independent."""
from __future__ import annotations
import argparse,json,os,shutil,signal,subprocess,sys,time,traceback
from pathlib import Path
from run157_admin import (Publisher,RulesChanged,Capacity,InfrastructureRetry,bindings,utc,put,get_json,
    identity,inventory,execution_identity,safe,validate_scientific_source,
    validate_parent_receipts,task_key)

def prepare_parents(out,bound):
    incoming=Path(os.environ.get("RUN157_PARENT_RECEIPTS_DIR","incoming-receipts"))
    receipts=[]
    if bound["phase"]!="design" and not bound["parent_run"]:
        raise RuntimeError("Refinement and audit require their actual complete original parents")
    if bound["parent_run"]:
        for file in sorted(incoming.rglob("control-receipt.json")):
            rec=get_json(file)
            if rec["source_commit"]!=bound["source_commit"] or str(rec["root_run"])!=bound["root_run"]:
                raise RuntimeError("Downloaded parent receipt is for a different original chain")
            if bound["phase"]=="design" and rec.get("task")!=bound["task"]:continue
            receipts.append(rec["uploaded"])
        if not receipts:raise RuntimeError("Actual parent receipts were not restored")
        put(out/"parent-receipts.json",receipts)
    else:
        if list(incoming.rglob("control-receipt.json")):
            raise RuntimeError("Initial original run received unexpected parent data")
    if bound["phase"]=="refine" and bound["parent_phase"]=="design":
        originals=Path(os.environ["RUN157_DESIGN_PARENTS_DIR"])
        copies=[]; seen=set()
        for folder in sorted(originals.iterdir()):
            if not folder.is_dir():continue
            result=folder/"worker-result.json"
            if not result.exists():continue
            r=get_json(result)
            if r.get("phase")!="design" or not r.get("scientific_task_complete"):
                raise RuntimeError("The freeze parent wave contains an incomplete original design")
            seed=int(r["seed"]); label="seed-%02d"%seed
            if seed in seen:raise RuntimeError("Duplicate original design parent")
            seen.add(seed)
            actual_parent=next((z for z in receipts if z.get("task")==label),None)
            if (r["source_commit"]!=bound["source_commit"] or
                str(r["root_run"])!=bound["root_run"] or actual_parent is None or
                str(r["workflow_run"])!=str(actual_parent["workflow_run"]) or
                str(r["workflow_attempt"])!=str(actual_parent["attempt"])):
                raise RuntimeError("Full original design parent has a different provenance")
            original_science=folder/"scientific"/label
            if not (original_science/"design_complete.json").exists():
                raise RuntimeError("Actual complete D3 input is missing")
            # Retain EVERY original file. Scientific design directories keep
            # their internal layout; all other original raw files are retained
            # under the corresponding immutable parent label.
            for file in sorted(folder.rglob("*")):
                if not file.is_file():continue
                rel=file.relative_to(folder)
                if file.is_relative_to(original_science):
                    dst=out/"scientific"/"designs"/label/file.relative_to(original_science)
                else:
                    dst=out/"parents"/label/rel
                dst.parent.mkdir(parents=True,exist_ok=True)
                if dst.exists():
                    if identity(dst)["sha256"]!=identity(file)["sha256"]:
                        raise RuntimeError("Restored original file would overwrite different bytes")
                else:
                    shutil.copyfile(file,dst)
                copies.append({"parent_file":str(rel),"seed":seed,
                    "retained_as":str(dst.relative_to(out)),
                    "whole_identity":identity(dst)})
        if seen!=set(range(12)):
            raise RuntimeError("All twelve actual completed D3 parents are required")
        put(out/"original-design-parent-file-map.json",copies)

def progress(out,bound):
    sci=out/"scientific"
    if bound["phase"]=="design":
        base=sci/("seed-%02d"%bound["seed"])
        latest=None
        for name in ("D1","D2","D3"):
            p=base/name/"complete.json"
            if p.exists():
                d=get_json(p)
                latest={"stage":name,"completed_steps":d["completed_steps"],
                        "declared_steps":d["declared_steps"],"quality":d["quality"],
                        "actual_original_report":identity(p)}
            q=base/name/"worker_status.json"
            if q.exists():
                w=get_json(q)
                if latest is None or name>=latest["stage"]:
                    latest={**w,"actual_original_report":identity(q)}
        final=base/"design_complete.json"
        return {"complete":final.exists(),"last_original_report":latest,
                "whole_original_complete":identity(final) if final.exists() else None}
    if bound["phase"]=="refine":
        frozen=sci/"frozen"/"frozen_metric.json"
        last=None
        for name in ("F1","F2","F3"):
            p=sci/"refinements"/name/"complete.json"
            if p.exists():
                d=get_json(p)
                last={"stage":name,"completed_steps":d["completed_steps"],
                      "declared_steps":d["declared_steps"],"quality":d["quality"],
                      "actual_original_report":identity(p)}
            q=sci/"refinements"/name/"worker_status.json"
            if q.exists():
                d=get_json(q)
                if last is None or name>=last["stage"]:
                    last={**d,"actual_original_report":identity(q)}
        final=sci/"refinements"/"refinement_complete.json"
        return {"complete":final.exists(),"last_original_report":last,
                "frozen_metric_sha256":get_json(frozen)["sha256"] if frozen.exists() else None,
                "whole_original_freeze":identity(frozen) if frozen.exists() else None,
                "whole_original_complete":identity(final) if final.exists() else None}
    final=sci/"audit"/"audit.json"
    return {"complete":final.exists(),"whole_original_complete":identity(final) if final.exists() else None,
            "actual_original_status":get_json(final).get("status") if final.exists() else None,
            "scope":"Completion here means the declared numerical audit, not topic completion."}

def science_command(out,bound,request):
    sci=out/"scientific"
    if bound["phase"]=="design":
        return [sys.executable,"-u",request["solver"],"design","--seed",str(bound["seed"]),
                "--out",str(sci/("seed-%02d"%bound["seed"]))]
    if bound["phase"]=="refine":
        if not (sci/"frozen"/"frozen_metric.json").exists():
            return [sys.executable,"-u",request["solver"],"freeze",
                    "--design-root",str(sci/"designs"),"--out",str(sci/"frozen")]
        return [sys.executable,"-u",request["solver"],"refine",
                "--frozen",str(sci/"frozen"),"--out",str(sci/"refinements")]
    return [sys.executable,"-u",request["audit"],"--frozen",str(sci/"frozen"),
            "--refinements",str(sci/"refinements"),"--out",str(sci/"audit")]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--request",required=True);ap.add_argument("--config",required=True)
    ap.add_argument("--setup-conclusion",required=True)
    args=ap.parse_args()
    request=get_json(args.request);config=get_json(args.config)
    out=Path(os.environ.get("RUN157_OUTPUT","run157-output")).resolve()
    out.mkdir(parents=True,exist_ok=True)
    admin=out/"administrative";admin.mkdir(parents=True,exist_ok=True)
    bound=bindings()
    current={**bound,"supervisor_pid":os.getpid(),"started_utc":utc(),
             "setup_conclusion":args.setup_conclusion,
             "actual_administrative_runtime":execution_identity(),
             "child_history":[],"topic_completion_claimed":False}
    hp=admin/"worker-history.json"
    history=get_json(hp) if hp.exists() else []
    history.append(current);put(hp,history)
    publisher=None;child=None;dep=None
    started=time.monotonic();last_publication_attempt=0.;soft=False;error=None;dependency_failed=False
    declared=request["complete_sources"]
    actual=[]
    try:
        prepare_parents(out,bound)
        parents=validate_parent_receipts(out,bound)
        actual=validate_scientific_source(request)
        if config["dependencies"]!=request["environment"]["pip_arguments"]:
            raise RuntimeError("Administrative dependencies differ from the original scientific environment")
        if sys.version.split()[0]!=request["environment"]["python"]:
            raise RuntimeError("Actual Python version differs from the original scientific environment")
        current["actual_original_parent_artifacts"]=parents
        put(hp,history)
        try:
            publisher=Publisher(out,request,config)
        except Exception as exc:
            raise InfrastructureRetry("Initial owned publication checkout failed: "+safe(str(exc))) from exc
        def publication_due():
            successful=publisher.last_successful_pull_monotonic
            return ((successful is None or time.monotonic()-successful>=config["publication_interval_seconds"])
                    and time.monotonic()-last_publication_attempt>=config["publication_retry_seconds"])
        def require_recent_pull():
            successful=publisher.last_successful_pull_monotonic
            if successful is None or time.monotonic()-successful>=config["max_rule_pull_age_seconds"]:
                raise InfrastructureRetry("An actual successful dual-README pull is unavailable or older than the declared hourly limit")
        def publish():
            nonlocal last_publication_attempt
            # A separate owned partial clone is actually pulled; the immutable
            # scientific checkout and saved coefficients are never git-pulled.
            compact_worker={k:current.get(k) for k in ("supervisor_pid","started_utc","dependency_pid",
                "dependency_returncode","returned_utc","soft_handoff","scientific_task_complete")}
            compact_worker["last_actual_child"]=current["child_history"][-1] if current["child_history"] else None
            summary={"task":bound["task"],**bound,"current_worker":compact_worker,
                     "request_identity":identity(args.request),
                     "original_complete_source_identities":actual,
                     "scientific_progress":progress(out,bound),
                     "complete_original_worker_history":identity(hp),
                     "expected_artifact_name":artifact_name(bound),
                     "actual_uploaded_artifact":None,"topic_completion_claimed":False}
            try:
                receipt=publisher.publish(summary)
                put(admin/"last-ordinary-publication.json",receipt)
            except RulesChanged:raise
            except Exception as exc:
                put(admin/"actual-publication-error.json",{
                    "utc":utc(),"kind":type(exc).__name__,"error":safe(str(exc)),
                    "science_retained_and_original_budget_unchanged":True})
            finally:
                last_publication_attempt=time.monotonic()
            current["last_successful_rule_pull"]=publisher.pulls[-1] if publisher.last_successful_pull_monotonic is not None else None
            put(hp,history)
        publish()
        while publisher.last_successful_pull_monotonic is None:
            if time.monotonic()-started>=config["max_rule_pull_age_seconds"]:
                raise InfrastructureRetry("No initial actual dual-README pull succeeded within the declared hourly limit")
            if publication_due():publish()
            time.sleep(5)
        require_recent_pull()
        if args.setup_conclusion!="success":
            raise RuntimeError("The original pinned Python setup did not succeed")
        dep_log=(admin/"dependency-install.log").open("a")
        pip_report=admin/("original-wheel-report-%s-%s.json"%(bound["workflow_run"],bound["workflow_attempt"]))
        dep=subprocess.Popen([sys.executable,"-m","pip","install","--disable-pip-version-check",
                              "--report",str(pip_report),*config["dependencies"]],stdout=dep_log,stderr=subprocess.STDOUT)
        current["dependency_pid"]=dep.pid;put(hp,history)
        while dep.poll() is None:
            if publication_due():publish()
            require_recent_pull()
            if time.monotonic()-started>=config["worker_soft_seconds"]:
                dep.terminate();dep.wait();soft=True;break
            time.sleep(5)
        dep_log.close();current["dependency_returncode"]=dep.returncode
        current["actual_wheel_install_report"]=identity(pip_report) if pip_report.exists() else None
        put(hp,history)
        if not soft and dep.returncode:
            dependency_failed=True
            raise RuntimeError("Pinned original dependency installation failed")
        unit=0; checked_retained_complete_state=False
        while not soft and (not checked_retained_complete_state or not progress(out,bound)["complete"]):
            if time.monotonic()-started>=config["worker_soft_seconds"]:
                soft=True;break
            require_recent_pull()
            command=science_command(out,bound,request)
            unit+=1
            console=admin/("child-%s-%s-%03d.log"%(bound["workflow_run"],bound["workflow_attempt"],unit))
            handle=console.open("w")
            child=subprocess.Popen(command,stdout=handle,stderr=subprocess.STDOUT,start_new_session=True)
            record={"pid":child.pid,"command":command,"started_utc":utc(),
                    "original_console":str(console.relative_to(out)),"returncode":None}
            current["child_history"].append(record);put(hp,history)
            publish()
            while child.poll() is None:
                if publication_due():publish()
                require_recent_pull()
                if time.monotonic()-started>=config["worker_soft_seconds"]:
                    soft=True
                    os.killpg(child.pid,signal.SIGTERM)
                    try:child.wait(timeout=20)
                    except subprocess.TimeoutExpired:
                        os.killpg(child.pid,signal.SIGKILL);child.wait()
                    record["actual_soft_handoff_signal"]="TERM; KILL only after an actual 20-second timeout"
                    break
                time.sleep(5)
            handle.close()
            record["returncode"]=child.returncode;record["returned_utc"]=utc()
            record["whole_console_identity"]=identity(console)
            put(hp,history)
            if soft:break
            if child.returncode!=0:
                raise RuntimeError("Original scientific child returned "+str(child.returncode))
            checked_retained_complete_state=True
            publish()
        current["returned_utc"]=utc()
        current["soft_handoff"]=soft
        current["actual_final_progress"]=progress(out,bound)
        complete=current["actual_final_progress"]["complete"]
        current["scientific_task_complete"]=complete
        put(hp,history)
        result={**bound,"actual_supervisor_pid":os.getpid(),"started_utc":current["started_utc"],
                "returned_utc":utc(),"scientific_task_complete":complete,
                "continue_same_original_budget":bool(not complete and soft),
                "soft_handoff":soft,"science_failed":False,"rule_change":False,
                "original_source_identity":actual,
                "actual_original_parent_artifacts":parents,
                "progress":current["actual_final_progress"],"topic_completion_claimed":False}
        put(out/"worker-result.json",result)
        put(out/"full-original-raw-inventory.json",{
            "source_commit":bound["source_commit"],"root_run":bound["root_run"],
            "task":bound["task"],"objects":inventory(out/"scientific"),
            "scientific_task_complete":complete,"topic_completion_claimed":False})
        publish()
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"],"a") as f:
                f.write("continue_needed="+("true" if result["continue_same_original_budget"] else "false")+"\n")
                f.write("task_complete="+("true" if complete else "false")+"\n")
        return 0
    except BaseException as exc:
        error={"type":type(exc).__name__,"error":safe(str(exc)),
               "traceback":safe(traceback.format_exc()),"utc":utc()}
        if child is not None and child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=20)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL);child.wait()
        if dep is not None and dep.poll() is None:
            dep.terminate();dep.wait()
        current["actual_exception"]=error;current["returned_utc"]=utc();put(hp,history)
        retry=dependency_failed or isinstance(exc,InfrastructureRetry)
        result={**bound,"actual_supervisor_pid":os.getpid(),"scientific_task_complete":False,
                "continue_same_original_budget":retry,
                "science_failed":not isinstance(exc,RulesChanged) and not retry,
                "infrastructure_dependency_retry":dependency_failed,
                "infrastructure_rule_pull_retry":isinstance(exc,InfrastructureRetry),
                "rule_change":isinstance(exc,RulesChanged),"actual_error":error,
                "original_source_identity":actual,"topic_completion_claimed":False}
        put(out/"worker-result.json",result);put(admin/"actual-supervisor-exception.json",error)
        if publisher is not None and not isinstance(exc,RulesChanged):
            try:publisher.publish({"task":bound["task"],**bound,"worker_failure":result,
                                   "complete_original_worker_history":identity(hp),
                                   "topic_completion_claimed":False})
            except Exception as second:
                put(admin/"actual-failure-publication-error.json",{"error":safe(str(second)),"utc":utc()})
        return 1

def artifact_name(bound):
    return "run157-full-%s-%s-%s-%s"%(bound["root_run"],bound["task"],
                                     bound["workflow_run"],bound["workflow_attempt"])

if __name__=="__main__":
    sys.exit(main())
