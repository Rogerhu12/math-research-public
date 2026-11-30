#!/usr/bin/env python3
"""Run156 original worker supervision, actual CLI rule pulls and complete raw lineage.
Every main mutation is an ordinary CLI commit/push. A handoff is not completion.
"""
from __future__ import annotations
import argparse,base64,datetime,hashlib,json,os,signal,subprocess,sys,tempfile,time,traceback
from pathlib import Path
from run156_topic_metadata_census import count_topic_bytes,execution_identity

TOP="topics/visible-flex-larger-amplitude/"
REPO="Rogerhu12/math-research-public"
TOKEN=os.environ.get("GITHUB_TOKEN","")
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(path):
    p=Path(path);b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def put(path,value):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    b=(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    q=p.with_suffix(p.suffix+".tmp");q.write_bytes(b);q.replace(p)
    return ident(p)
def safe(s):
    return str(s).replace(TOKEN,"***") if TOKEN else str(s)
def git(repo,args,check=True):
    header="AUTHORIZATION: basic "+base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()
    p=subprocess.run(["git","-c","http.https://github.com/.extraheader="+header,*args],
        cwd=str(repo) if repo else None,capture_output=True,text=True)
    if check and p.returncode:
        raise RuntimeError("git "+args[0]+" returned "+str(p.returncode)+": "+safe(p.stderr))
    return p
class RulesChanged(RuntimeError):pass
class Capacity(RuntimeError):pass

class Publisher:
    def __init__(self,out,request,params,note_name):
        self.out=out;self.request=request;self.params=params;self.note_name=note_name
        self.path=Path(tempfile.mkdtemp(prefix="run156-ordinary-main-"))
        pulls_path=out/"actual-rule-pulls.json";events_path=out/"ordinary-publications.json"
        self.pulls=json.loads(pulls_path.read_text()) if pulls_path.exists() else []
        self.events=json.loads(events_path.read_text()) if events_path.exists() else []
        git(None,["clone","--filter=blob:none","--depth=1","--no-checkout",
                  "https://github.com/"+REPO+".git",str(self.path)])
        git(self.path,["sparse-checkout","set","--no-cone",
            "/README.md","/"+TOP+"README.md","/"+TOP+"HANDOFF.md","/"+TOP+note_name])
        git(self.path,["checkout","main"])
        git(self.path,["config","user.name","Astra-larger-e4e2a2bf-20261126"])
        git(self.path,["config","user.email","math-research-astra@users.noreply.github.com"])
    def actual_pull(self):
        r=git(self.path,["pull","--rebase","origin","main"],False)
        if r.returncode:
            # This checkout owns only our unpublished note and one H marker.
            git(self.path,["rebase","--abort"],False)
            git(self.path,["fetch","--filter=blob:none","origin","main"])
            git(self.path,["reset","--hard","origin/main"])
            git(self.path,["pull","--rebase","origin","main"])
        head=git(self.path,["rev-parse","origin/main"]).stdout.strip()
        when=utc();reads={}
        for path,expected in self.params["expected_readmes"].items():
            actual=git(self.path,["rev-parse","origin/main:"+path]).stdout.strip()
            reads[path]={"expected":expected,"actual":actual,"unchanged":actual==expected}
        row={"actual_pull_utc":when,"actual_main_head":head,"readmes":reads}
        self.pulls.append(row);put(self.out/"actual-rule-pulls.json",self.pulls)
        if not all(x["unchanged"] for x in reads.values()):
            import difflib
            differences={}
            for path,value in reads.items():
                if value["unchanged"]:continue
                old=Path(path).read_text()
                new=(self.path/path).read_text()
                differences[path]="".join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
                    fromfile="original-source/"+path,tofile="actually-pulled/"+path))
            put(self.out/"actual-rule-change.json",{"pull":row,"actual_differences":differences,
                "requires_root_read":True,"old_rules_not_silently_reused":True})
            raise RulesChanged("Actually pulled README changed; scientific worker must stop for the new rules")
        return row
    def publish(self,note):
        while True:
            row=self.actual_pull()
            prior_path=self.path/TOP/self.note_name
            prior=json.loads(prior_path.read_text()) if prior_path.exists() else {}
            # Prior uploaded originals are immutable parents, even after a new worker starts.
            artifacts=[]
            for value in prior.get("actual_uploaded_original_artifacts",[])+note.get("actual_uploaded_original_artifacts",[]):
                if not any(x["id"]==value["id"] for x in artifacts):artifacts.append(value)
            if artifacts:note["actual_uploaded_original_artifacts"]=artifacts
            pulls=[]
            for value in prior.get("actual_worker_pull_history",[])+self.pulls:
                if not any((x["actual_pull_utc"],x["actual_main_head"])==
                    (value["actual_pull_utc"],value["actual_main_head"]) for x in pulls):pulls.append(value)
            self.pulls=pulls;put(self.out/"actual-rule-pulls.json",self.pulls)
            note["actual_rule_pull"]=row
            note["actual_worker_pull_history"]=self.pulls
            administrative=execution_identity()
            administrative_history=prior.get("administrative_runtime_history",[])
            key=(administrative["workflow_run"],administrative["workflow_attempt"],
                 administrative["executed_entrypoint"].get("git_blob_sha"))
            if not any((x["workflow_run"],x["workflow_attempt"],
                        x["executed_entrypoint"].get("git_blob_sha"))==key
                       for x in administrative_history):
                administrative_history.append(administrative)
            note["executed_administrative_runtime"]=administrative
            note["administrative_runtime_history"]=administrative_history
            note["original_complete_source_identity_scope"]=(
                "Unchanged original c867 scientific checkout files, including retained original "
                "administrative files. The actually executing external administrative runtime "
                "is separately identified; the retained old supervisor is not relabeled as it.")
            total,census=count_topic_bytes(self.path,TOP,self.out,git,REPO,TOKEN)
            note["actual_topic_metadata_census"]=census
            body=(json.dumps(note,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode()
            if len(body)>=90000:raise Capacity("Original compact scientific note exceeds its declared 90000-byte layout")
            hp=self.path/TOP/"HANDOFF.md";oldh=hp.read_bytes();h=oldh.decode()
            marker="<!--run156-static-ellipse-->"
            line=marker+"156 [原完整实测]("+self.note_name+") 双README真pull "+row["actual_main_head"]
            lines=h.splitlines()
            matches=[i for i,x in enumerate(lines) if x.startswith(marker)]
            if len(matches)>1:raise RuntimeError("Duplicate run156 H marker")
            if matches:lines[matches[0]]=line
            else:lines.extend(["",line])
            hb=("\n".join(lines)+"\n").encode()
            if len(hb)>=10000:raise Capacity("Handoff size would exceed original rule")
            target=self.path/TOP/self.note_name
            oldn=len(target.read_bytes()) if target.exists() else 0
            projected=total+len(hb)-len(oldh)+len(body)-oldn
            if projected>200000000:raise Capacity("Actual topic byte limit "+str((total,projected)))
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(body);hp.write_bytes(hb)
            git(self.path,["add","--sparse","--",TOP+self.note_name,TOP+"HANDOFF.md"])
            changed=git(self.path,["diff","--cached","--quiet"],False).returncode
            if not changed:return {"unchanged":True,"pull":row}
            git(self.path,["commit","-m","Record actual Run156 original worker state and unchanged rules"])
            candidate=git(self.path,["rev-parse","HEAD"]).stdout.strip()
            pushed=git(self.path,["push","origin","HEAD:main"],False)
            event={"candidate":candidate,"pull":row,"push_returncode":pushed.returncode,
                   "topic_projected_bytes":projected,"utc":utc()}
            self.events.append(event);put(self.out/"ordinary-publications.json",self.events)
            if pushed.returncode==0:return event
            reason=safe(pushed.stderr)
            if not any(w in reason.lower() for w in ("non-fast-forward","fetch first","rejected","remote contains")):
                raise RuntimeError("Actual ordinary push failed: "+reason)
            # Immediately perform the requested rebase; integrate a new owned candidate if H conflicts.
            rebased=git(self.path,["pull","--rebase","origin","main"],False)
            if rebased.returncode:git(self.path,["rebase","--abort"],False)
            git(self.path,["fetch","--filter=blob:none","origin","main"])
            git(self.path,["reset","--hard","origin/main"])

def condensed_progress(out):
    p=out/"current-progress.json"
    if not p.exists():return None
    full=json.loads(p.read_text())
    stages=[]
    for stage in full.get("completed_stage_reports",[]):
        geos=[]
        for g in stage["whole_closed_sampled_geometry"]:
            geos.append({k:g.get(k) for k in ("phase","point_count","finite","feasible",
                "sampled_normal_radius","sampled_diameter","max_abs_principal_curvature",
                "normal_pair","coincident_distinct_sample_pair","same_candidate_initial_sampled_diameter",
                "required_sampled_radius","sampled_curvature_and_pair_radius","sampled_radius_over_initial_diameter")})
        stages.append({k:stage.get(k) for k in ("id","kind","original_iterations",
            "actual_iterations","accepted_iterations","complete","whole_original_report",
            "doubled_metric","actual_quadrature_route_length","target_profile_diagnostics","frozen_metric_sha256")})
        stages[-1]["all_declared_phase_geometry"]=geos
    last=full.get("last_actual_iteration")
    if last:last={k:last.get(k) for k in ("iteration","design_metric","accepted","training_cost",
        "training_frobenius_max","route_pathlength","route_design_deficit",
        "linear_stop","linear_iterations","linear_normr","linear_normar","linear_norma",
        "linear_conda","physical_step_norm","next_damping")}
    return {"whole_original_progress":ident(p),
        **{k:full.get(k) for k in ("phase","source_commit","root_run","pid","stage_index",
            "next_iteration","metric_frozen","freeze_record","frozen_metric_coefficient_sha256",
            "actual_iteration_records","declared_original_budget","original_parameter_identity",
            "actual_full_word_identity","whole_continuation_identity","budget_complete")},
        "complete_stage_summaries":stages,"last_actual_iteration":last,
        "scope":"Producer's original fixed readout. Every full raw iteration/report/word remains in this original worker artifact; no scientific file is retired."}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--request",required=True);parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    request=json.loads(Path(args.request).read_text())
    params=json.loads(Path(request["parameters"]["path"]).read_text())
    out=Path(os.environ.get("RUN156_OUTPUT","run156-output")).resolve();out.mkdir(parents=True,exist_ok=True)
    source=os.environ.get("RUN156_SOURCE_COMMIT") or os.environ["GITHUB_SHA"]
    run=os.environ["GITHUB_RUN_ID"];attempt=os.environ.get("GITHUB_RUN_ATTEMPT","1")
    parent=os.environ.get("RUN156_PARENT_RUN","")
    state_path=out/"continuation-state.json"
    root_run=json.loads(state_path.read_text())["root_run"] if state_path.exists() else run
    history_path=out/"worker-history.json"
    history=json.loads(history_path.read_text()) if history_path.exists() else []
    worker={"workflow_run":run,"attempt":attempt,"parent_run":parent or None,
        "source_commit":source,"executed_workflow_head":os.environ.get("GITHUB_SHA"),
        "root_run":root_run,"supervisor_pid":os.getpid(),"started_utc":utc(),
        "child_pid":None,"child_returncode":None,"scientific_budget_complete":False,
        "setup_conclusion":args.setup_conclusion,
        "executed_administrative_runtime":execution_identity()}
    history.append(worker);put(history_path,history)
    actual_sources=[]
    for binding in request["complete_sources"]:
        path=Path(binding["path"])
        actual=ident(path) if path.exists() else {"path":str(path),"missing":True}
        actual_sources.append({"declared":binding,"actual":actual,
            "matches":actual.get("sha256")==binding["sha256"] and actual.get("bytes")==binding["bytes"]})
    note_name="notes/run156-static-ellipse-"+root_run+".json"
    publisher=Publisher(out,request,params,note_name)
    def note():
        return {"schema":"run156-original-worker-observation-v1","observed_utc":utc(),
            "root_run":root_run,"source_commit":source,"current_worker":worker,
            "all_original_worker_history":history,"request_identity":ident(args.request),
            "original_complete_source_identities":actual_sources,
            "actual_dependency_log":ident(out/"dependency-install.log") if (out/"dependency-install.log").exists() else None,
            "scientific_progress":condensed_progress(out),
            "whole_original_final":ident(out/"complete-original-final.json") if (out/"complete-original-final.json").exists() else None,
            "whole_raw_inventory":ident(out/"raw-object-inventory.json") if (out/"raw-object-inventory.json").exists() else None,
            "expected_full_artifact_name":"run156-full-"+run+"-"+attempt,
            "artifact_upload_state":"post-science workflow step; no artifact ID presumed",
            "topic_completion_claimed":False}
    last_pub=0.
    def publish():
        nonlocal last_pub
        try:
            event=publisher.publish(note());put(out/"last-publication.json",event)
        except RulesChanged:
            raise
        except Capacity as exc:
            put(out/"actual-publication-capacity-error.json",{"utc":utc(),"error":str(exc),
                "raw_science_retained":True,"scientific_budget_unchanged":True})
        except Exception as exc:
            # A publication/network failure must not kill an actual full scientific suffix.
            put(out/"actual-publication-error.json",{"utc":utc(),"type":type(exc).__name__,
                "error":safe(str(exc)),"traceback":safe(traceback.format_exc()),
                "raw_science_retained":True,"scientific_budget_unchanged":True,
                "retry_after_seconds":params["publication_interval_seconds"]})
        last_pub=time.monotonic()
    child=None;dep=None
    try:
        publish()
        dep_log=(out/"dependency-install.log").open("w")
        dep=subprocess.Popen([sys.executable,"-m","pip","install","--disable-pip-version-check",*params["dependencies"]],
            stdout=dep_log,stderr=subprocess.STDOUT)
        worker["dependency_pid"]=dep.pid;put(history_path,history)
        while dep.poll() is None:
            if time.monotonic()-last_pub>=params["publication_interval_seconds"]:publish()
            time.sleep(5)
        dep_log.close();worker["dependency_returncode"]=dep.returncode
        if dep.returncode:raise RuntimeError("Original scientific dependency installation failed")
        child_log=(out/"original-child-console.log").open("a")
        command=[sys.executable,"-u",request["driver"],"--parameters",request["parameters"]["path"],
            "--output",str(out),"--source-commit",source,"--root-run",root_run]
        child=subprocess.Popen(command,stdout=child_log,stderr=subprocess.STDOUT,start_new_session=True)
        worker["child_pid"]=child.pid;worker["child_started_utc"]=utc();put(history_path,history)
        publish()
        while child.poll() is None:
            if time.monotonic()-last_pub>=params["publication_interval_seconds"]:publish()
            time.sleep(5)
        child_log.close();worker["child_returncode"]=child.returncode
        worker["child_returned_utc"]=utc()
        result_path=out/"worker-result.json"
        result=json.loads(result_path.read_text()) if result_path.exists() else None
        worker["actual_worker_result"]=result
        worker["scientific_budget_complete"]=bool(result and result.get("scientific_budget_complete"))
        worker["handoff_requested"]=bool(child.returncode==75 and result and result.get("handoff"))
        put(history_path,history)
        # Inventory every original object, without copying its content into the main note.
        administrative={"raw-object-inventory.json","actual-rule-pulls.json","ordinary-publications.json",
            "last-publication.json","actual-publication-capacity-error.json","actual-publication-error.json","actual-final-publication-error.json"}
        inventory=[ident(p) for p in sorted(out.rglob("*")) if p.is_file() and p.name not in administrative]
        put(out/"raw-object-inventory.json",{"source_commit":source,"worker_run":run,
            "objects":inventory,"complete_scientific_collection":True,
            "separately_evolving_publication_bookkeeping":sorted(administrative),
            "science_budget_complete":worker["scientific_budget_complete"]})
        publish()
        outputs=os.environ.get("GITHUB_OUTPUT")
        if outputs:
            with open(outputs,"a") as handle:
                handle.write("continue_needed="+("true" if worker["handoff_requested"] else "false")+"\n")
                handle.write("source_commit="+source+"\n")
                handle.write("root_run="+root_run+"\n")
        return 0 if child.returncode in (0,75) else int(child.returncode or 1)
    except BaseException as exc:
        worker["actual_supervisor_exception"]={"type":type(exc).__name__,"message":safe(str(exc)),
            "traceback":safe(traceback.format_exc()),"utc":utc()}
        worker["requires_root_rule_read"]=isinstance(exc,RulesChanged)
        if child and child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=20)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL);child.wait()
            worker["child_returncode_after_actual_signal"]=child.returncode
            worker["signal_action_actual"]="TERM, then KILL only if actual 20-second wait expired"
        if dep and dep.poll() is None:
            dep.terminate();dep.wait()
        put(history_path,history)
        put(out/"actual-supervisor-exception.json",worker["actual_supervisor_exception"])
        if not isinstance(exc,RulesChanged):
            try:publish()
            except Exception as final:put(out/"actual-final-publication-error.json",{"error":safe(str(final)),"utc":utc()})
        raise

if __name__=="__main__":sys.exit(main())
