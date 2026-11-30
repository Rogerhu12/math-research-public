"""Observe one full independent R1193 fixed-metric family, including its actual variable initial surface."""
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
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261130"))
from r1193_run152_whole_fixed_metric_receipt import summarize
from finite_conclusion_tables import table

runner=identities.runner

# These original Git helpers retain the old topic hash for older historical runs.
# Change the expected topic content in this process only. The actual pull/rebase,
# read, comparison and two-file policy checks run every time as before.
import publish_r734_exact_conclusion as rule_helper
rule_helper.RULES[TOPIC+"/README.md"]="03103037acd3f9b90750be108629a6369ef130265839c51644ce4b5f9e54d446"
rule_helper.RULES["README.md"]="539f1ea02feb8a63c5aa734ed560ab6ecbf3ff7f570212e46788413bb072f444"



def documents(value,note):
    root=Path(value["command"][-1])
    records=summarize(root,value["matrix_family"],bool(value.get("terminal")))
    log=root.parent/"complete-scientific-stdout-stderr.log"
    if log.is_file():
        with log.open("rb") as stream:
            stream.seek(0,2)
            stream.seek(max(0,stream.tell()-65536))
            tail=stream.read().decode("utf8","replace").splitlines()
        for line in reversed(tail):
            try:
                event=json.loads(line)
            except ValueError:
                continue
            if not isinstance(event,dict):
                continue
            keys=("family","evaluation","mode","phase","fixed_gram","principal_absmax",
                  "ordered_inverse","held_ratio","marked_whole_PL_distance","required_radius_from_sampled_D",
                  "required_radius_from_design_D_upper","largest_ball_shortfall_at_0990","optimization",
                  "iteration","peak_gram","ordered_training_inverse","lsmr_iterations",
                  "lsmr_stop","lsmr_augmented_residual","lsmr_augmented_normal_residual",
                  "lsmr_condition_estimate","temporal_preconditioner","accepted_direction","geometry_bundle","position_departure","terminal_phase",
                  "completed_phases","completed_meshes","status","where","type","message")
            fields={k:event[k] for k in keys if k in event}
            if fields and any(k in fields for k in ("phase","iteration","terminal_phase","status","where")):
                records["latest_actual_scientific_event"]=fields
                break
    audit=root/"actual-material-mesh-constructions.json"
    if audit.is_file():
        raw=audit.read_bytes()
        constructions=json.loads(raw).get("constructions",[])
        records["actual_material_mesh_generation"]=dict(
            file=dict(path=audit.name,bytes=len(raw),sha256=sha(raw)),
            distinct_actual_meshes=len(constructions),
            last_actual_mesh=constructions[-1] if constructions else None,
            scope="Whole original construction history remains with the runner. All material meshes use the same explicit factory; no original collision or full signed-pair guard is relaxed.",
            reused_inner_format="The complete unchanged Run152 scientific driver and receipt format are reused; this actual Run153 request/run/PID/source closure identifies the execution.")
    records["schema"]="run153-r1193-whole-fixed-metric-receipt-v1"
    if value.get("child_returncode") not in (None,0):
        log=root.parent/"complete-scientific-stdout-stderr.log"
        if log.is_file():
            with log.open("rb") as stream:
                stream.seek(0,2)
                stream.seek(max(0,stream.tell()-16384))
                lines=stream.read().decode("utf8","replace").splitlines()
            for line in reversed(lines):
                if re.match(r"^[a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception):",line):
                    records["last_original_exception"]=line[:500]
                    break
    return (records if value.get("terminal") else durable(records)),{}


def durable(records):
    """Represent repeated complete records with typed presence-aware rows when smaller."""
    # The terminal Actions receipt is emitted from the complete records. In Git
    # the per-phase files and stage returns have independent original hashes.
    # If the added finite witnesses dominate a note, retain their measured
    # extrema and identities here alongside that original receipt.
    dump=lambda v:json.dumps(v,separators=(",",":"),ensure_ascii=False,allow_nan=False)
    if len(dump(records).encode())>76000:
        import copy,hashlib
        result=copy.deepcopy(records)
        for key in ('stage','frozen','refit'):
            for item in result.get(key,[]):
                for m in (item.get('record',{}).get('measurements') or {}).values():
                    evidence=m.get('last_physical_witness')
                    if evidence:
                        m['last_physical_witness']=dict(
                            current_probe_identities=evidence['current_probe_identities'],
                            complete_witness_sha256=hashlib.sha256(dump(evidence).encode()).hexdigest(),
                            original_field='actual_extreme_addresses at the last measured phase')
        terminal=result.get('terminal') or {}
        schedule=terminal.get('current_probe_nodes_sha256_by_phase',{})
        for mode,rows in list(schedule.items()):
            selected={a['phase'] for a in terminal.get('measured_terminal_evidence',{}).get(mode,[])}
            schedule[mode]=dict(phase_count=len(rows),sha256=hashlib.sha256(dump(rows).encode()).hexdigest(),
                selected_actual_rows=[r for r in rows if r[0] in selected],
                complete_rows='original single terminal receipt and signed phase detail identities')
    else:result=dict(records)
    for key in ("stage","frozen","refit"):
        rows=result.get(key)
        if not isinstance(rows,list) or len(rows)<2:continue
        tab=table({str(i):row for i,row in enumerate(rows)})
        if len(dump(tab))<len(dump(rows)):
            result.pop(key)
            result.setdefault("typed_complete_row_tables",{})[key]=tab
    return result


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
        raise ValueError("Unexpected Run153 matrix family")
    prefix=request["attempt_note_prefix"]+"-"+family
    note=TOPIC+"/notes/"+prefix+"-"+run+"-"+attempt+".json"
    work=Path(os.environ["RUNNER_TEMP"])/(prefix+"-"+run+"-"+attempt)
    work.mkdir()
    frozen=work/"source"
    out=work/"field"
    script=frozen/request["scientific_inputs"]["script"]["path"]
    params=frozen/request["scientific_inputs"]["parameters"]["path"]
    command=[sys.executable,"-u",str(script),"--parameters",str(params),"--family",family,"--out",str(out)]
    contract=json.dumps(dict(commit=trigger,inputs=request["scientific_inputs"],family=family,argv=command),
        sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    git("config","user.name","math-research Actions")
    git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
    base=checked_pull()
    READ_SINCE_PUBLICATION.append([timestamp(),base])
    value=dict(schema=request["actual_observation_schema"],run_number=request["run_number"],
        handoff_marker=matrix["handoff_markers"][family], matrix_family=family,
        matrix_job_name="Run153 "+family+" complete physical family",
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
        value["actual_frozen_inputs"]=freeze_source(trigger,frozen,request["scientific_inputs"])
        if setup_conclusion!="success":
            raise RuntimeError("The pinned Python setup returned "+setup_conclusion)
        env=dict(os.environ)
        for key in ("GITHUB_TOKEN","GH_TOKEN","ACTIONS_RUNTIME_TOKEN","ACTIONS_ID_TOKEN_REQUEST_TOKEN"):
            env.pop(key,None)
        env.update(request["scientific_environment"])
        env["PYTHONPATH"]=os.pathsep.join(str(frozen/name) for name in request["scientific_path_arguments"])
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
            snap=observation(out/"family-return.json")
            digest=snap["file"]["sha256"] if snap else None
            count,line,_=stdout.sample()
            scientific=snap.get("complete_small_json") if snap else None
            stages=tuple(sorted(p.name for pattern in ("stage-*-return.json","frozen-level-*-return.json","fixed-metric-refit-*-return.json")
                                for p in out.glob(pattern)))
            status=(out/"terminal"/"closed-body-mesh"/"closed-geometry-index.json").is_file()
            stage_changed=len(stages)!=completed_stages or (status and status!=last_status)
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
            scientific_summary=observation(out/"family-return.json"),stdout_stderr=file_info(stdout.path),
            whole_runner_field_files=collect_fields(out,work),
            complete_scientific_stdout_and_runner_field_retained=True)
        if process.returncode:
            value["returned_terminal_log_lines"]=tail
        if stdout.error:
            value["stdout_capture_error"]=stdout.error
        if value["scientific_summary"] is None:
            value["scientific_summary_unavailable"]="the child returned without its family-return.json"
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
            scientific_summary=observation(out/"family-return.json"),whole_runner_field_files=collect_fields(out,work) if out.exists() else [])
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
    receipt.durable_measurements=durable
    receipt.install(runner,identities,documents)
    raise SystemExit(supervise_family(args.request,args.setup_conclusion,args.family))
