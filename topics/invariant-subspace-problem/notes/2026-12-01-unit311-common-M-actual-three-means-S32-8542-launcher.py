#!/usr/bin/env python3
# Transport only: one registered child, one stdin write, one wait4 result.
# No source import, compilation, AST pass, probe, or mathematical retry.
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

def utc_now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def emit(phase, **fields):
    row = {"phase":phase, "utc":utc_now()}
    row.update(fields)
    print(json.dumps(row,sort_keys=True,separators=(",",":")),flush=True)

def checked_git(repo, *arguments):
    completed = subprocess.run(["git", "-C", str(repo), *arguments],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if completed.returncode:
        emit("TRANSPORT_GIT_FAILED_NO_MATH", arguments=list(arguments),
             returncode=completed.returncode,
             stdout=completed.stdout.decode("utf-8","replace")[-12000:],
             stderr=completed.stderr.decode("utf-8","replace")[-12000:])
        raise SystemExit(11)
    return completed.stdout

def metadata(data):
    return {"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}

parser = argparse.ArgumentParser()
parser.add_argument("--repo",required=True)
parser.add_argument("--source",required=True)
parser.add_argument("--input",required=True)
parser.add_argument("--proof",required=True)
parser.add_argument("--source-sha256",required=True)
parser.add_argument("--input-sha256",required=True)
parser.add_argument("--proof-sha256",required=True)
parser.add_argument("--root-readme-blob",required=True)
parser.add_argument("--topic-readme-blob",required=True)
args = parser.parse_args()
repo = Path(args.repo).resolve()
source_path = (repo/args.source).resolve()
input_path = (repo/args.input).resolve()
proof_path = (repo/args.proof).resolve()
for path in (source_path,input_path,proof_path):
    if repo not in path.parents:
        raise SystemExit("registered files must be inside the checked-out repository")
branch = checked_git(repo,"branch","--show-current").decode().strip()
if branch != "main":
    emit("TRANSPORT_WRONG_BRANCH_NO_MATH",branch=branch)
    raise SystemExit(12)
# This is the actual final pull/read, not a cached API snapshot.
pull_started = utc_now()
pull_output = checked_git(repo,"pull","--rebase","origin","main")
commit = checked_git(repo,"rev-parse","HEAD").decode().strip()
readmes = [
    ("README.md",args.root_readme_blob),
    ("topics/invariant-subspace-problem/README.md",args.topic_readme_blob),
]
read_records = []
for relative, expected in readmes:
    content = (repo/relative).read_bytes()
    actual = checked_git(repo,"hash-object","--",relative).decode().strip()
    record = {"path":relative,"blob":actual,"expected_blob":expected,
              "bytes":len(content),"sha256":hashlib.sha256(content).hexdigest(),
              "read_utc":utc_now()}
    read_records.append(record)
    if actual != expected:
        emit("RULES_CHANGED_NO_MATH",main=commit,readmes=read_records)
        raise SystemExit(13)
source_bytes = source_path.read_bytes()
input_bytes = input_path.read_bytes()
proof_bytes = proof_path.read_bytes()
registered = [
    ("source",source_bytes,args.source_sha256),
    ("input",input_bytes,args.input_sha256),
    ("proof",proof_bytes,args.proof_sha256),
]
for name,data,expected in registered:
    if hashlib.sha256(data).hexdigest() != expected:
        emit("REGISTERED_BYTES_MISMATCH_NO_MATH",main=commit,kind=name,
             actual=metadata(data),expected_sha256=expected)
        raise SystemExit(14)
parsed_input = json.loads(input_bytes.decode("utf-8"))
if parsed_input["source_sha256"] != args.source_sha256:
    emit("INPUT_BINDING_MISMATCH_NO_MATH",main=commit)
    raise SystemExit(15)
if parsed_input["budget"] != {"inner_seconds":900,"memory_bytes":6442450944,
                              "outer_seconds":960}:
    emit("BUDGET_MISMATCH_NO_MATH",main=commit)
    raise SystemExit(16)
emit("REGISTERED_PULL_AND_READ_COMPLETE",main=commit,
     pull_started_utc=pull_started,pull_completed_utc=utc_now(),
     pull_output=pull_output.decode("utf-8","replace")[-12000:],
     readmes=read_records,source=metadata(source_bytes),input=metadata(input_bytes),
     proof=metadata(proof_bytes))
# The mathematical child receives no credential variables.
child_env = {key:value for key,value in os.environ.items()
             if "TOKEN" not in key.upper() and "SECRET" not in key.upper()
             and key.upper() not in {"GH_ENTERPRISE_TOKEN","GITHUB_TOKEN","GH_TOKEN"}}
child_env["PYTHONUNBUFFERED"] = "1"
stdout_path = Path("/tmp/R150-common-M-S32-stdout.bin")
stderr_path = Path("/tmp/R150-common-M-S32-stderr.bin")
receipt_path = Path("/tmp/R150-common-M-S32-small-receipt.json")
start_utc = utc_now()
start_clock = time.monotonic()
outer_killed = False
stdin_error = None
stdin_write_returned = None
stdin_close_succeeded = False
# There is exactly one Popen in this launcher.
with stdout_path.open("wb") as stdout_stream, stderr_path.open("wb") as stderr_stream:
    child = subprocess.Popen([sys.executable,"-u",str(source_path)],
        cwd=str(repo),env=child_env,stdin=subprocess.PIPE,
        stdout=stdout_stream,stderr=stderr_stream,start_new_session=True)
    try:
        stdin_write_returned = child.stdin.write(input_bytes)
        child.stdin.close()
        stdin_close_succeeded = True
    except (BrokenPipeError,OSError) as error:
        stdin_error = type(error).__name__+": "+str(error)
        try:
            child.stdin.close()
        except OSError:
            pass
    deadline = start_clock+960.0
    while True:
        pid,status,usage = os.wait4(child.pid,os.WNOHANG)
        if pid == child.pid:
            break
        if time.monotonic() >= deadline:
            outer_killed = True
            try:
                os.killpg(child.pid,signal.SIGKILL)
            except ProcessLookupError:
                pass
            pid,status,usage = os.wait4(child.pid,0)
            break
        time.sleep(0.1)
    child.returncode = os.waitstatus_to_exitcode(status)
end_utc = utc_now()
elapsed = time.monotonic()-start_clock
stdout_bytes = stdout_path.read_bytes()
stderr_bytes = stderr_path.read_bytes()
# The source emits only small progress/receipt lines.  The certificate payload
# remains in /tmp and is neither read, uploaded, nor printed by this launcher.
stdout_limit = 131072
stderr_limit = 32768
if len(stdout_bytes) <= stdout_limit:
    output_text = stdout_bytes.decode("utf-8","replace")
else:
    output_text = (stdout_bytes[:65536].decode("utf-8","replace")+
                   "\n[transport stdout excerpt; full hash follows]\n"+
                   stdout_bytes[-65536:].decode("utf-8","replace"))
if output_text:
    print(output_text,end="" if output_text.endswith("\n") else "\n",flush=True)
if stderr_bytes:
    emit("CHILD_STDERR_EXCERPT",
         text=stderr_bytes[:stderr_limit].decode("utf-8","replace"),
         truncated=len(stderr_bytes)>stderr_limit)
terminal = None
for line in stdout_bytes[-131072:].decode("utf-8","replace").splitlines():
    try:
        item = json.loads(line)
    except (ValueError,TypeError):
        continue
    if isinstance(item,dict) and item.get("phase","").startswith("COMPLETE_FIXED_S32_"):
        terminal = item
receipt = {
    "schema":"R150-common-M-S32-single-process-receipt-v1",
    "main":commit,"process_attempt":1,"start_utc":start_utc,"end_utc":end_utc,
    "wall_seconds":elapsed,"returncode":child.returncode,
    "outer_killed":outer_killed,"stdin_payload_bytes":len(input_bytes),
    "stdin_write_returned":stdin_write_returned,"stdin_close_succeeded":stdin_close_succeeded,
    "stdin_error":stdin_error,"maximum_RSS_KiB":usage.ru_maxrss,
    "user_seconds":usage.ru_utime,"system_seconds":usage.ru_stime,
    "source":metadata(source_bytes),"input":metadata(input_bytes),
    "proof":metadata(proof_bytes),"stdout":metadata(stdout_bytes),
    "stderr":metadata(stderr_bytes),"readmes":read_records,
    "terminal":terminal,
    "payload_policy":"certificate is only in this runner's /tmp; no artifact or repository upload",
}
receipt_path.write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n",encoding="utf-8")
emit("SINGLE_REGISTERED_PROCESS_RECEIPT",receipt=receipt)
# A complete nonmember is a completed mathematical result, not a request to retry.
# Missing terminal or any failed process is preserved with no automatic replay.
if child.returncode != 0 or terminal is None:
    raise SystemExit(1)
