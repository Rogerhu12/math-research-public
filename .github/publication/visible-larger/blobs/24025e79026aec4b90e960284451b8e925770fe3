"""Observe one original R1005 full-sphere job with its own frozen inputs and publication."""
import argparse
from contextlib import suppress
import json
import os
from pathlib import Path
import platform
import re
import signal
import subprocess
import sys
import time
import traceback
from observe_run48_readme_publications import (
    LiveLog, READ_SINCE_PUBLICATION, REPOSITORY, TOPIC, blob_at, checked_pull,
    collect_fields, file_info, freeze_source, git, observation, revision, sha, timestamp,
)
import observe_science_output_identities as identities
import observe_finite_terminal_receipt as receipt
import observe_r945_true_island_and_complete_closed_sphere as physical
from observe_r945_true_island_and_complete_closed_sphere import summarize

r945_observations=physical.observations
def r1005_observations(kind,data):
    yield from r945_observations(kind,data)
    if kind=="routes":
        for label,row in (("whole",data),("island",data["paid_frontier_to_any_rim"])):
            probe=row["independent_same_node_cartesian_integral"]
            yield label+"_independent_winning_route_difference",probe["difference"],"abs",row["worst_actual_pair"]

physical.observations=r1005_observations

runner=identities.runner

def select(obj, names):
    return {k:obj[k] for k in names if isinstance(obj,dict) and k in obj}


def summary_headlines(records):
    out=dict(records)
    data=out.get("physical_return")
    if not data:
        return out
    wanted={"global_true_or_represented_gram","global_max_abs_principal","maximum_diagonal_chord_excess",
            "tangent_intrusion","opposite_overlap","held","grip_lower","half_moment_residual_max",
            "angular_rotation","angular_translation","transverse_rotation","transverse_translation",
            "wave","island","support","independent_winning_route","center_six_jets","cap_six_jets","normal","reach","reserved","port"}
    cols=data.get("finite_columns",[])
    trimmed=[]
    for im,lv,ik,grid,phase,ids,vals,ph,at in data.get("levels",[]):
        take=[j for j,c in enumerate(ids) if any(k in str(cols[c][1]).lower() for k in wanted)]
        trimmed.append([im,lv,ik,grid,phase,[ids[j] for j in take],[vals[j] for j in take],
                        [ph[j] for j in take],{str(ids[j]):at[str(ids[j])] for j in take if str(ids[j]) in at}])
    out["physical_return"]={**data,"levels":trimmed}
    return out


def exception(path):
    if not path.is_file():
        return None
    with path.open("rb") as f:
        f.seek(0,2)
        f.seek(max(0,f.tell()-16384))
        tail=f.read().decode("utf8",errors="replace").splitlines()
    for line in reversed(tail):
        if re.match(r"^[a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception):",line):
            return line[:500]
    return None


def documents(value,note):
    root=Path(value["command"][-1])
    if not root.is_dir():
        return {},{}
    final=bool(value.get("terminal"))
    records={}
    source=root/"summary.json"
    if source.is_file():
        records["summary"]={"file":identities.identity(source,root)}
        original=json.loads(source.read_text())
        if "original_scientific_pid" in original:
            records["original_scientific_process"]=select(original,("original_scientific_pid","returncode","status"))
        if "branches" in original:
            branches={}
            for name,x in original["branches"].items():
                branch=select(x,("pid","returncode","started_utc","finished_utc","returned_exception_type","reports_returned","expected_reports","start_failure","message"))
                log=root/name/"original-stdout-stderr.log"
                if branch.get("returncode") is not None and log.is_file():
                    branch["stdout_stderr"]=identities.identity(log,root)
                    if branch["returncode"]:
                        branch["exception"]=exception(log)
                branches[name]=branch
            records["original_processes"]=branches
    if final and value.get("child_returncode") not in (None,0):
        records["original_driver_error"]=exception(root.parent/"complete-scientific-stdout-stderr.log")
    mode=value["matrix_family"]
    measured=summarize(root,terminal=final)
    measured.update(kind="R1005-run124-one-complete-sphere",matrix_mode=mode,
         complete_expected_return=(measured["returned_reports"]==15 and measured["verified_mesh_objects"]==21
                                   and not measured["problems"]))
    records["physical_return"]=measured
    grids={}
    for file in sorted((root/mode).glob("zero-*.json")):
        z=json.loads(file.read_text())
        fixed=z.pop("fixed_reference_parameters")
        table=records.setdefault("fixed_reference_parameter_sets",{})
        raw=(json.dumps(fixed,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
        pointer=sha(raw)
        table.setdefault(pointer,fixed)
        grids[file.name]={"identity":identities.identity(file,root),**z,
            "fixed_reference_parameters_sha256":pointer,
            "fixed_reference_parameters_pointer":"/scientific_documents/fixed_reference_parameter_sets/"+pointer}
    if grids:records["actual_zero_phase"]=grids
    progress=root/mode/"progress.json"
    if progress.is_file():
        records["actual_continuation_progress"]=json.loads(progress.read_text())
    return (records if final else summary_headlines(records)),{}


def supervise_family(request_path, setup_conclusion, family):
    if os.environ.get("GITHUB_ACTIONS")!="true" or os.environ.get("GITHUB_REPOSITORY")!=REPOSITORY:
        raise RuntimeError("This scientific entry runs on the designated public GitHub Actions repository")
    repo=Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    os.chdir(repo)
    trigger=os.environ["GITHUB_SHA"]
    revision(trigger+"^{commit}")
    request_relative=str(request_path.resolve().relative_to(repo))
    request_raw=blob_at(trigger,request_relative)
    request=json.loads(request_raw)
    run,attempt=os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_RUN_ATTEMPT"]
    matrix = request["family_execution"]
    if family not in matrix["families"]:
        raise ValueError("Unexpected Run124 matrix family")
    prefix=request["attempt_note_prefix"]+"-"+family
    note=TOPIC+"/notes/"+prefix+"-"+run+"-"+attempt+".json"
    work=Path(os.environ["RUNNER_TEMP"])/(prefix+"-"+run+"-"+attempt)
    work.mkdir()
    frozen=work/"source"
    out=work/"field"
    adapter=request["control_only"]["family_execution_adapter"]
    script=frozen/adapter["path"]
    params=frozen/request["scientific_inputs"]["parameters"]["path"]
    command=[sys.executable,"-u",str(script),"--params",str(params),"--family",family,"--out",str(out)]
    contract=json.dumps(dict(commit=trigger,inputs=request["scientific_inputs"],family=family,adapter=adapter,argv=command),
        sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    git("config","user.name","math-research Actions")
    git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
    base=checked_pull()
    READ_SINCE_PUBLICATION.append([timestamp(),base])
    value=dict(schema=request["actual_observation_schema"],run_number=request["run_number"],
        handoff_marker=matrix["handoff_markers"][family], matrix_family=family,
        matrix_job_name="Run124 "+family+" complete physical family",
        declared_execution_adapter=adapter, actual_frozen_execution_adapter=None,
        run=run,attempt=attempt,source_commit=trigger,initial_readme_checked_commit=base,
        command_identity_sha256=sha(contract),request=dict(path=request_relative,bytes=len(request_raw),sha256=sha(request_raw)),
        scientific_inputs=request["scientific_inputs"],actual_frozen_inputs=None,
        command=command,runner_scope="public ubuntu-latest 4 vCPU 16 GB",python=sys.version,
        machine=platform.machine(),system=platform.platform(),actual_logical_cpu_count=os.cpu_count(),
        actual_cpu_affinity=(sorted(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else None),
        setup_python_step=setup_conclusion,
        run_started_utc=timestamp(),phase="initialization",terminal=False,child_started=False,
        child_pid=None,child_returncode=None,latest_observed_scalar_line=None,scientific_summary=None,
        whole_runner_field_files=None,scientific_sampled_success_inferred_by_launcher=False,
        exact_metric_or_global_geometry_inferred_by_launcher=False)
    process=None
    stdout=None
    last_summary=None
    completed_stages=0
    last_status=None
    observed=0
    last_publish=0.
    last_sync=time.monotonic()
    try:
        inputs=dict(request["scientific_inputs"],family_execution_adapter=adapter)
        captured=freeze_source(trigger,frozen,inputs)
        value["actual_frozen_execution_adapter"]=captured.pop("family_execution_adapter")
        value["actual_frozen_inputs"]=captured
        if setup_conclusion!="success":
            raise RuntimeError("The pinned Python setup returned "+setup_conclusion)
        env=dict(os.environ)
        for key in ("GITHUB_TOKEN","GH_TOKEN","ACTIONS_RUNTIME_TOKEN","ACTIONS_ID_TOKEN_REQUEST_TOKEN"):
            env.pop(key,None)
        env.update(request["scientific_environment"])
        env.update(R1005_SOURCE_COMMIT=trigger,R1005_RULES_COMMIT=base)
        env["GITHUB_WORKSPACE"]=str(frozen)
        install=[sys.executable,"-m","pip","install","--disable-pip-version-check","--no-input",
            "--only-binary=:all:",*request["dependencies"]]
        value.update(phase="installing-declared-numerical-dependencies",dependency_command=install)
        runner.publish_live(value,note)
        dependency=subprocess.run(install,cwd=frozen,env=env,check=False)
        value["dependency_returncode"]=dependency.returncode
        if dependency.returncode:
            raise RuntimeError("Pinned numerical dependency install returned "+str(dependency.returncode))
        from importlib.metadata import version
        package_names=[spec.split("==",1)[0] for spec in request["dependencies"]]
        value["actual_numeric_versions"]={name:version(name) for name in package_names}
        out.mkdir()
        value["scientific_environment"] = dict(request["scientific_environment"])
        value["phase"]="scientific-entry"
        process=subprocess.Popen(command,cwd=frozen,env=env,stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT,start_new_session=True)
        stdout=LiveLog(process.stdout,work/"complete-scientific-stdout-stderr.log")
        stdout.thread.start()
        value.update(child_started=True,child_pid=process.pid,child_started_utc=timestamp())
        runner.publish_live(value,note)
        last_publish=time.monotonic()
        while process.poll() is None:
            time.sleep(request["observe_period_seconds"])
            now=time.monotonic()
            snap=observation(out/"summary.json")
            digest=snap["file"]["sha256"] if snap else None
            count,line,_=stdout.sample()
            scientific=snap.get("complete_small_json") if snap else None
            stages=scientific.get("stages",[]) if isinstance(scientific,dict) else []
            status=scientific.get("status") if isinstance(scientific,dict) else None
            stage_changed=(digest is not None and digest!=last_summary
                and (len(stages)!=completed_stages or status!=last_status))
            scalar_due=(count!=observed or digest!=last_summary) and now-last_publish>=request["live_scalar_publish_period_seconds"]
            if (stage_changed or scalar_due) and now-last_publish>=request["minimum_publish_retry_seconds"]:
                value.update(phase="candidate-return" if stage_changed else "live-scalar",
                    observed_utc=timestamp(),latest_observed_scalar_line=line,
                    original_scalar_line_count=count,scientific_summary=snap)
                last_publish=now
                if runner.publish_live(value,note):
                    observed,last_summary=count,digest
                    completed_stages,last_status=len(stages),status
                    last_sync=now
            if now-last_sync>=request["readme_pull_period_seconds"]:
                value.update(phase="readme-maintenance",observed_utc=timestamp())
                if runner.publish_live(value,note):
                    last_sync=time.monotonic()
        stdout.thread.join()
        process.stdout.close()
        count,line,tail=stdout.sample()
        value.update(child_returncode=process.returncode,child_returned_utc=timestamp(),
            phase="scientific-return",latest_observed_scalar_line=line,original_scalar_line_count=count,
            scientific_summary=observation(out/"summary.json"),stdout_stderr=file_info(stdout.path),
            whole_runner_field_files=collect_fields(out,work),
            complete_scientific_stdout_and_runner_field_retained=True)
        if process.returncode:
            value["returned_terminal_log_lines"]=tail
        if stdout.error:
            value["stdout_capture_error"]=stdout.error
        if value["scientific_summary"] is None:
            value["scientific_summary_unavailable"]="the child returned without its summary.json"
    except BaseException as error:
        if process is not None and process.poll() is None:
            with suppress(ProcessLookupError):
                os.killpg(process.pid,signal.SIGTERM)
            try:process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                with suppress(ProcessLookupError):
                    os.killpg(process.pid,signal.SIGKILL)
                process.wait()
        if stdout is not None:
            stdout.thread.join(timeout=30)
            if stdout.path.exists():value["stdout_stderr"]=file_info(stdout.path)
        value.update(phase="runner-or-entry-error",returned_utc=timestamp(),
            exception=dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()),
            child_returncode=None if process is None else process.returncode,
            scientific_summary=observation(out/"summary.json"),whole_runner_field_files=collect_fields(out,work) if out.exists() else [])
    value["terminal"]=True
    value["final_observed_utc"]=timestamp()
    final_body=(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
    (work/"complete-runner-conclusion.json").write_bytes(final_body)
    print(json.dumps(file_info(work/"complete-runner-conclusion.json")),flush=True)
    while True:
        try:
            if runner.publish(value,note):
                break
        except Exception as error:
            message=str(error)
            if any(reason in message for reason in ("Changed README at ","foreign attempt owns",
                    "terminal record cannot be replaced","Duplicate scientific run","Unexpected local change")):
                raise
            print(json.dumps(dict(terminal_publication_retry=message,utc=timestamp())),flush=True)
        time.sleep(20)
    rc=value["child_returncode"]
    if rc is not None and rc!=0:
        return rc if rc>=0 else 128-rc
    if value["phase"]=="runner-or-entry-error" or value["scientific_summary"] is None:
        return 1
    return 0


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--request",required=True,type=Path)
    cli.add_argument("--family",required=True)
    cli.add_argument("--setup-conclusion",required=True)
    args=cli.parse_args()
    receipt.durable_measurements=summary_headlines
    receipt.install(runner,identities,documents)
    raise SystemExit(supervise_family(args.request,args.setup_conclusion,args.family))
