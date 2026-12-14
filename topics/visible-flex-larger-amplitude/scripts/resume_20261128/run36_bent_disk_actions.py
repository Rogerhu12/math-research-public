#!/usr/bin/env python3
"""Run the finite-amplitude disk/shoulder search and publish its actual small observations."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import threading
import time
import traceback

HISTORICAL_SCRIPTS = Path(__file__).resolve().parents[1]/"resume_20261126"
sys.path.insert(0,str(HISTORICAL_SCRIPTS))
from publish_r734_exact_conclusion import (
    CREDENTIAL,HANDOFF,LIMIT,REPOSITORY,TOPIC,blob_at,complete_tree_bytes,git,optional_blob,revision,sha)
from publish_r738_exact_gap import checked_pull

MARK = b"<!--run36-bent-disk-->"
PUBLIC_TEXT_LIMIT = 100000


def timestamp():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())


def file_info(path):
    path = Path(path)
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as handle:
        for part in iter(lambda:handle.read(1<<20),b""):
            h.update(part)
            size += len(part)
    return dict(path=str(path),bytes=size,sha256=h.hexdigest())


def collect_fields(directory,work):
    files=[file_info(path) for path in sorted(directory.rglob("*.npz")) if path.is_file()]
    inventory=work/"complete-field-file-inventory.json"
    inventory.write_text(json.dumps(files,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    return dict(complete_inventory=file_info(inventory),original_file_count=len(files),
        complete_file_records=files,best_field_records=[r for r in files if "best" in Path(r["path"]).name.lower()])


def observation(path):
    if not path.exists():
        return None
    with path.open("rb") as handle:
        name = str(path)
        size = os.fstat(handle.fileno()).st_size
        if size >= PUBLIC_TEXT_LIMIT:
            h = hashlib.sha256()
            for part in iter(lambda:handle.read(1<<20),b""):
                h.update(part)
            return dict(file=dict(path=name,bytes=size,sha256=h.hexdigest()),complete_small_json=None,
                reason="whole runner output exceeds the public small-text limit")
        raw = handle.read()
    record = dict(path=name,bytes=len(raw),sha256=sha(raw))
    try:
        value = json.loads(raw)
        json.dumps(value,allow_nan=False)
    except (ValueError,UnicodeError) as error:
        return dict(file=record,complete_small_json=None,reason=str(error))
    return dict(file=record,complete_small_json=value)


def handoff_marker(base,note):
    previous = blob_at(base,HANDOFF)
    lines = previous.splitlines(keepends=True)
    if sum(line.startswith(MARK) for line in lines)>1:
        raise ValueError("Duplicate run36 handoff marker")
    other = b"".join(line for line in lines if not line.startswith(MARK))
    if other and not other.endswith(b"\n"):
        other += b"\n"
    for label in ("36 [实测](notes/"+Path(note).name+") ","36 "):
        new = other+MARK+(label+"双README真pull "+base+"\n").encode()
        if len(new)<10000:
            return previous,new
    return previous,None


def publish(value, note):
    """Ordinary pull/rebase before every write. Replace only this attempt's compact current note."""
    body = (json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
    if len(body)>=PUBLIC_TEXT_LIMIT:
        logical=dict(value)
        fields=value.get("whole_runner_field_files")
        if isinstance(fields,dict):
            logical["whole_runner_field_files"]={k:v for k,v in fields.items() if k!="complete_file_records"}
        logical.pop("returned_terminal_log_lines",None)
        body=(json.dumps(logical,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
        if len(body)>=PUBLIC_TEXT_LIMIT and value.get("scientific_summary") is not None:
            logical["scientific_summary"]=dict(file=value["scientific_summary"]["file"],
                reason="whole result exceeds repository public text limit even with compact encoding")
            body=(json.dumps(logical,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    if len(body)>=PUBLIC_TEXT_LIMIT:
        raise ValueError("The complete logical inventory identity does not fit the public text contract")
    while True:
        base=checked_pull(note,body)
        old_h,new_h=handoff_marker(base,note)
        previous=optional_blob(base,note)
        if previous is not None:
            old=json.loads(previous)
            keys=("run","attempt","source_commit","command_identity_sha256")
            if any(old.get(k)!=value.get(k) for k in keys):
                raise RuntimeError("A foreign attempt owns this immutable run path")
            if old.get("terminal") and previous!=body:
                raise RuntimeError("A returned terminal record cannot be replaced by later progress")
        topic_size=complete_tree_bytes(revision(base+":"+TOPIC))
        planned=topic_size+len(body)-len(previous or b"")+(0 if new_h is None else len(new_h)-len(old_h))
        if new_h is None or planned>LIMIT:
            print(json.dumps(dict(publish_deferred=True,actual_topic_bytes=topic_size,
                planned_bytes=planned,readme_commit=base,note=note)),flush=True)
            return False
        local=revision("HEAD")!=base
        if local:
            changed=set(git("diff","--name-only",base,"HEAD").stdout.decode().splitlines())
            if not changed.issubset({HANDOFF,note}) or git("rev-list","--count",base+"..HEAD").stdout.strip()!=b"1":
                raise RuntimeError("Unexpected local change outside this attempt's note and handoff")
        Path(HANDOFF).write_bytes(new_h)
        Path(note).parent.mkdir(parents=True,exist_ok=True)
        Path(note).write_bytes(body)
        git("add","--",HANDOFF,note)
        rc=git("diff","--cached","--quiet",check=False).returncode
        if rc==1:
            if local:
                git("commit","--amend","--no-edit")
            else:
                git("commit","-m","Record run36 disk and shoulder "+value["phase"])
        elif rc!=0:
            raise RuntimeError("The run36 publication index is unreadable")
        elif not local:
            return True
        p=git("-c","credential.helper=","-c","credential.helper="+CREDENTIAL,
              "push","origin","HEAD:refs/heads/main",check=False)
        if p.returncode==0:
            print(json.dumps(dict(published=note,bytes=len(body),sha256=sha(body),
                publication_commit=revision("HEAD"),readme_commit=base,topic_bytes=planned)),flush=True)
            return True
        msg=(p.stdout+p.stderr).decode(errors="replace")
        if not any(s in msg for s in ("non-fast-forward","fetch first","cannot lock ref",
                "remote ref updated","failed to update ref","stale info")):
            raise RuntimeError(msg)
        print("Remote main moved, immediately pulling/rebasing before ordinary push",flush=True)


def publish_live(value,note):
    try:
        return publish(value,note)
    except Exception as error:
        if "Changed README at " in str(error):
            raise
        value["last_live_publication_error"]=dict(utc=timestamp(),type=type(error).__name__,message=str(error))
        print(json.dumps(value["last_live_publication_error"],ensure_ascii=False),flush=True)
        return False


class LiveLog:
    """Forward every original output byte and retain the latest complete small scalar JSON record."""
    def __init__(self,stream,path):
        self.stream,self.path=stream,path
        self.lock=threading.Lock()
        self.last=None
        self.count=0
        self.tail=[]
        self.error=None
        self.thread=threading.Thread(target=self.copy,daemon=True)

    def copy(self):
        try:
            with self.path.open("xb") as log:
                for raw in self.stream:
                    log.write(raw)
                    log.flush()
                    sys.stdout.buffer.write(raw)
                    sys.stdout.buffer.flush()
                    if len(raw)>8192:
                        continue
                    line=raw.decode("utf-8",errors="replace").rstrip()
                    try:
                        data=json.loads(line)
                        valid=isinstance(data,dict)
                        if valid:json.dumps(data,allow_nan=False)
                    except (ValueError,UnicodeError):
                        valid=False
                    with self.lock:
                        self.tail=(self.tail+[line])[-12:]
                        if valid:
                            self.count+=1
                            self.last=dict(ordinal=self.count,utc=timestamp(),original=data)
        except Exception:
            self.error=traceback.format_exc()

    def sample(self):
        with self.lock:
            return self.count,self.last,list(self.tail)


def freeze_source(commit,root,records):
    git("worktree","add","--detach","--no-checkout",str(root),commit)
    captured={}
    for role,record in records.items():
        relative=record["path"]
        raw=blob_at(commit,relative)
        blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        if (len(raw),sha(raw),blob)!=(record["bytes"],record["sha256"],record["git_blob_sha"]):
            raise ValueError("The pinned "+role+" source at this commit differs from the launch request")
        target=root/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(raw)
        captured[role]=dict(original_path=relative,git_blob_sha=blob,**file_info(target))
    return captured


def supervise(request_path,setup_conclusion):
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
    note=TOPIC+"/notes/run36-bent-disk-"+run+"-"+attempt+".json"
    work=Path(os.environ["RUNNER_TEMP"])/("run36-bent-disk-"+run+"-"+attempt)
    work.mkdir()
    frozen=work/"source"
    out=work/"field"
    script=frozen/request["scientific_inputs"]["script"]["path"]
    params=frozen/request["scientific_inputs"]["parameters"]["path"]
    command=[sys.executable,"-u",str(script),"--params",str(params),"--out",str(out)]
    contract=json.dumps(dict(commit=trigger,inputs=request["scientific_inputs"],argv=command),
        sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    git("config","user.name","math-research Actions")
    git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
    base=checked_pull()
    value=dict(schema="visible-larger-run36-actual-finite-amplitude-disk-shoulder-v1",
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
        env["GITHUB_WORKSPACE"]=str(frozen)
        install=[sys.executable,"-m","pip","install","--disable-pip-version-check","--no-input",
            "--only-binary=:all:",*request["dependencies"]]
        value.update(phase="installing-declared-numerical-dependencies",dependency_command=install)
        publish_live(value,note)
        dependency=subprocess.run(install,cwd=frozen,env=env,check=False)
        value["dependency_returncode"]=dependency.returncode
        if dependency.returncode:
            raise RuntimeError("Pinned numerical dependency install returned "+str(dependency.returncode))
        from importlib.metadata import version
        value["actual_numeric_versions"]={name:version(name) for name in ("numpy","scipy")}
        out.mkdir()
        value["scientific_environment"] = dict(request["scientific_environment"])
        value["phase"]="scientific-entry"
        process=subprocess.Popen(command,cwd=frozen,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        stdout=LiveLog(process.stdout,work/"complete-scientific-stdout-stderr.log")
        stdout.thread.start()
        value.update(child_started=True,child_pid=process.pid,child_started_utc=timestamp())
        publish_live(value,note)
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
                if publish_live(value,note):
                    observed,last_summary=count,digest
                    completed_stages,last_status=len(stages),status
                    last_sync=now
            elif now-last_sync>=request["readme_pull_period_seconds"]:
                value["latest_periodic_readme_checked_commit"]=checked_pull()
                last_sync=now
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
            process.terminate()
            try:process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                process.kill()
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
    if len(final_body)<PUBLIC_TEXT_LIMIT:
        print(final_body.decode(),flush=True)
    else:
        print(json.dumps(file_info(work/"complete-runner-conclusion.json")),flush=True)
    while True:
        try:
            if publish(value,note):
                break
        except Exception as error:
            message=str(error)
            if any(reason in message for reason in ("Changed README at ","foreign attempt owns",
                    "terminal record cannot be replaced","Duplicate run36","Unexpected local change")):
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
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",required=True,type=Path)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    raise SystemExit(supervise(args.request,args.setup_conclusion))


# Shared formulas retain their caller-supplied dependencies.
def shared_handoff_marker(HANDOFF, Path, blob_at, base, note, run_number, mark):
    previous = blob_at(base,HANDOFF)
    lines = previous.splitlines(keepends=True)
    if sum(line.startswith(mark) for line in lines)>1:
        raise ValueError("Duplicate scientific run handoff marker")
    other = b"".join(line for line in lines if not line.startswith(mark))
    if other and not other.endswith(b"\n"):
        other += b"\n"
    for label in (str(run_number)+" [实测](notes/"+Path(note).name+") ",str(run_number)+" "):
        new = other+mark+(label+"双README真pull "+base+"\n").encode()
        if len(new)<10000:
            return previous,new
    return previous,None


def shared_scalar_packet(PUBLIC_TEXT_LIMIT, json, os, sha, path):
    with path.open("rb") as handle:
        size=os.fstat(handle.fileno()).st_size
        if size>=PUBLIC_TEXT_LIMIT:
            from hashlib import sha256
            h=sha256()
            for part in iter(lambda:handle.read(1<<20),b""):
                h.update(part)
            return dict(path=str(path),bytes=size,sha256=h.hexdigest()),None
        raw=handle.read()
    stat=dict(path=str(path),bytes=len(raw),sha256=sha(raw))
    obj=json.loads(raw)
    json.dumps(obj,allow_nan=False)
    return stat, raw


def shared_publish(CREDENTIAL, HANDOFF, LIMIT, PUBLIC_TEXT_LIMIT, Path, TOPIC, checked_pull, complete_tree_bytes, git, handoff_marker, json, optional_blob, revision, scientific_documents, sha, value, note):
    """Publish the original small scientific documents and the parent observation on one current base."""
    logical=dict(value)
    records,documents=scientific_documents(value,note)
    logical["scientific_documents"]=records
    if logical.get("scientific_summary") is not None:
        logical["scientific_summary"]=(records.get("summary") or
                                        {"file":logical["scientific_summary"]["file"]})
    body=(json.dumps(logical,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    if len(body)>=PUBLIC_TEXT_LIMIT:
        fields=logical.get("whole_runner_field_files")
        if isinstance(fields,dict):
            logical["whole_runner_field_files"]={k:v for k,v in fields.items() if k!="complete_file_records"}
        body=(json.dumps(logical,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    if len(body)>=PUBLIC_TEXT_LIMIT:
        raise ValueError("Scientific attempt observation exceeds the small-file ceiling")
    documents[note]=body
    owned=set(documents)|{HANDOFF}
    while True:
        base=checked_pull(note,body)
        old_h,new_h=handoff_marker(base,note,value["run_number"],value["handoff_marker"].encode("ascii"))
        previous={p:optional_blob(base,p) for p in documents}
        if previous[note] is not None:
            old=json.loads(previous[note])
            keys=("run","attempt","source_commit","command_identity_sha256")
            if any(old.get(k)!=value.get(k) for k in keys):
                raise RuntimeError("A foreign attempt owns this immutable run path")
            if old.get("terminal") and previous[note]!=body:
                raise RuntimeError("A returned terminal record cannot be replaced by later progress")
        for p,data in documents.items():
            if p not in (note,note[:-5]+"-summary.json") and previous[p] not in (data,None):
                raise ValueError("Independent stage or extracted terminal index changed at "+p)
        topic_size=complete_tree_bytes(revision(base+":"+TOPIC))
        planned=topic_size+sum(len(data)-len(previous[p] or b"") for p,data in documents.items())
        planned+=0 if new_h is None else len(new_h)-len(old_h)
        if new_h is None or planned>LIMIT:
            print(json.dumps(dict(publish_deferred=True,actual_topic_bytes=topic_size,
                planned_bytes=planned,readme_commit=base,note=note)),flush=True)
            return False
        local=revision("HEAD")!=base
        if local:
            changed=set(git("diff","--name-only",base,"HEAD").stdout.decode().splitlines())
            if not changed.issubset(owned) or git("rev-list","--count",base+"..HEAD").stdout.strip()!=b"1":
                raise RuntimeError("Unexpected local change outside this attempt's scientific documents")
        Path(HANDOFF).write_bytes(new_h)
        for p,data in documents.items():
            Path(p).parent.mkdir(parents=True,exist_ok=True)
            Path(p).write_bytes(data)
        git("add","--",HANDOFF,*documents)
        rc=git("diff","--cached","--quiet",check=False).returncode
        if rc==1:
            if local:
                git("commit","--amend","--no-edit")
            else:
                git("commit","-m","Record run"+str(value["run_number"])+" "+value["phase"])
        elif rc!=0:
            raise RuntimeError("The scientific publication index is unreadable")
        elif not local:
            return True
        p=git("-c","credential.helper=","-c","credential.helper="+CREDENTIAL,
              "push","origin","HEAD:refs/heads/main",check=False)
        if p.returncode==0:
            print(json.dumps(dict(published=note,bytes=len(body),sha256=sha(body),
                publication_commit=revision("HEAD"),readme_commit=base,topic_bytes=planned)),flush=True)
            return True
        msg=(p.stdout+p.stderr).decode(errors="replace")
        if not any(s in msg for s in ("non-fast-forward","fetch first","cannot lock ref",
                "remote ref updated","failed to update ref","stale info")):
            raise RuntimeError(msg)
        print("Remote main moved, immediately pulling/rebasing before ordinary push",flush=True)


def shared_scientific_documents(Path, json, scalar_packet, value, note):
    """Take immutable per-call byte snapshots. A phase mesh or coordinate array never enters git."""
    directory=Path(value["command"][-1])
    documents={}
    records={}
    base_note=note[:-5]
    summary=directory/"summary.json"
    phase_index=directory/"closed-geometry-index.json"
    tube_index=directory/"tube-reference"/"closed-geometry-index.json"
    for name,path in (("summary",summary),("geometry",phase_index),("tube-reference-geometry",tube_index)):
        if not path.is_file():
            continue
        stat,raw=scalar_packet(path)
        records[name]=dict(file=stat)
        if raw is None:
            records[name]["scope"]="immutable whole runner file identity; scientific-source stage documents carry the individual finite returns"
            continue
        git_path=base_note+"-"+name+".json"
        documents[git_path]=raw
        records[name]["public_path"]=git_path
        if name=="summary":
            obj=json.loads(raw)
            records[name]["stage_count"]=len(obj.get("stages",[]))
            records[name]["status"]=obj.get("status")
    for path in sorted(directory.glob("stage-*-return.json")):
        stat,raw=scalar_packet(path)
        key=path.stem
        records[key]=dict(file=stat)
        if raw is not None:
            git_path=base_note+"-"+path.name
            documents[git_path]=raw
            records[key]["public_path"]=git_path
    return records,documents
