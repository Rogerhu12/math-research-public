"""Stream authenticated complete original inputs and all new disjoint negative cell records.

The physical calculation is exactly astra-fa7bea82-waist-negative-residual.py.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

REPO = "Rogerhu12/math-research-public"
PREFIX = "topics/visible-flex-exact-nearby/notes/astra-fa7bea82-waist-"
WORKFLOW = ".github/workflows/visible-exact-r200-negative-complement.yml"
SCIENCE = PREFIX+"negative-residual.py"
RESTORE = PREFIX+"restore-inputs.py"
THIS = PREFIX+"negative-actions.py"
SUBDIR = "topics/visible-flex-exact-nearby/"
DONORS = [
    (46383399073,141727666083,"5bc5241835f7707a97f929c81d822d3834bebfd1",
     "complete192.log",385060616,"9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac"),
    (46278486505,141395070092,"9e94070dc83fdc3e94a653f9d4baf918637a13a7",
     "native.log",49301286,"fb71ca0c35f5a69148a635f7990328f7df61e27643418def8b6d2aca5ae520a2")
]


def checked(ok, what):
    if not ok:
        raise ValueError(what)


def git(repo, *args):
    return subprocess.check_output(["git","-C",str(repo),*args]).decode().strip()


class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, location):
        next_request = super().redirect_request(request,fp,code,msg,headers,location)
        if next_request is not None:
            next_request.remove_header("Authorization")
        return next_request


def request(endpoint):
    req=urllib.request.Request("https://api.github.com/repos/"+REPO+"/actions/"+endpoint,
        headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"User-Agent":"R200-bilateral-complement",
                 "X-GitHub-Api-Version":"2022-11-28"})
    return urllib.request.build_opener(Redirect()).open(req,timeout=180)


def download(work, run, job, event, name, length, digest):
    with request("jobs/"+str(job)) as stream:
        meta=json.load(stream)
    with request("runs/"+str(run)+"/attempts/1") as stream:
        runmeta=json.load(stream)
    checked(meta["id"]==job and meta["run_id"]==runmeta["id"]==run and runmeta["run_attempt"]==1
            and meta["head_sha"]==runmeta["head_sha"]==event and meta["conclusion"]==runmeta["conclusion"]=="success",
            "original public donor identity")
    checked_path=work/name
    h=hashlib.sha256()
    with request("jobs/"+str(job)+"/logs") as stream, checked_path.open("wb") as out:
        while data:=stream.read(1<<20):
            h.update(data)
            out.write(data)
    checked(checked_path.stat().st_size==length and h.hexdigest()==digest,"whole original provider stream "+name)
    print("WAIST_COMPLEMENT_DONOR",job,length,digest,flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--stop",type=int,required=True)
    a=p.parse_args()
    repo,work=a.repo.resolve(),a.work.resolve()
    work.mkdir(parents=True,exist_ok=True)
    start,stop=a.start,a.stop
    checked(32<=start<stop<=3040 and os.environ["GITHUB_REPOSITORY"]==REPO,
            "new complement separated from R210 and from the actual local distal calculation")
    event=os.environ["GITHUB_SHA"]
    rules=["README.md",SUBDIR+"README.md"]
    inputs=[SCIENCE,RESTORE,THIS,WORKFLOW,SUBDIR+"scripts/fourfold_codazzi_complete192_first_root_residual.py",
            SUBDIR+"scripts/fourfold_codazzi_cayley_anchor_first_volume.py",SUBDIR+"scripts/fourfold_codazzi_negative_dense192.py",
            SUBDIR+"scripts/fourfold_codazzi_finite_negative_root_five_columns.py",SUBDIR+"scripts/fourfold_codazzi_finite_whole_cayley_waist.py"]
    def check_rules():
        git(repo,"pull","--rebase","origin","main")
        head=git(repo,"rev-parse","HEAD")
        for path in rules+inputs:
            checked(git(repo,"rev-parse",event+":"+path)==git(repo,"rev-parse",head+":"+path),
                    "governing or physical source changed at "+path)
        print("WAIST_COMPLEMENT_RULES",event,head,flush=True)
    check_rules()
    for donor in DONORS:
        download(work,*donor)
    spec=importlib.util.spec_from_file_location("waist_restore",repo/RESTORE)
    restore=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(restore)
    if subprocess.run(["git","-C",str(repo),"cat-file","-e",restore.PIN+"^{commit}"],capture_output=True).returncode:
        git(repo,"fetch","--no-tags","--filter=blob:none","--depth=1","origin",restore.PIN)
    parent=restore.manifest(repo,restore.PARENT,restore.PARENT_SHA)
    plan=parent["input_restoration"]
    commits={restore.PIN}
    commits.update(x["commit"] for x in parent["historical_inputs"]+plan["original_rows"] if "commit" in x)
    for commit in sorted(commits):
        if subprocess.run(["git","-C",str(repo),"cat-file","-e",commit+"^{commit}"],capture_output=True).returncode:
            git(repo,"fetch","--no-tags","--filter=blob:none","--depth=1","origin",commit)
    for stage in ("git","native","graph"):
        subprocess.run([sys.executable,"-u",str(repo/RESTORE),"--repo",str(repo),"--work",str(work),"--stage",stage],check=True)
    cmd=[sys.executable,"-u",str(repo/SCIENCE),"--repo",str(repo),"--work",str(work),"--start",str(start),"--stop",str(stop)]
    env=os.environ.copy()
    env.pop("GITHUB_TOKEN",None)
    process=subprocess.Popen(cmd,env=env)
    changed=work/"residual"/("negative-%d-%d-0-128.jsonl"%(start,stop))
    next_check=time.monotonic()+1500
    offset=0
    stated=start
    try:
        while True:
            finished=process.poll() is not None
            if changed.exists():
                with changed.open("rb") as stream:
                    stream.seek(offset)
                    while line:=stream.readline():
                        if not line.endswith(b"\n"):
                            break
                        row=json.loads(line)
                        checked(row["cell"]==stated,"every true complete original source packet in order")
                        print("WAIST_COMPLEMENT_ROW",line.decode().rstrip(),flush=True)
                        offset=stream.tell()
                        stated+=1
            if finished:
                break
            if time.monotonic()>=next_check:
                check_rules()
                next_check=time.monotonic()+1500
            time.sleep(2)
        checked(process.returncode==0 and stated==stop,"complete declared negative physical slice")
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait()
    check_rules()
    receipt=changed.with_suffix(".receipt.json").read_bytes()
    checked(json.loads(receipt)["whole_partial_log_sha256"]==hashlib.sha256(changed.read_bytes()).hexdigest(),
            "complete retained signed row chain")
    print("WAIST_COMPLEMENT_TERMINAL",json.dumps({"run":os.environ["GITHUB_RUN_ID"],"attempt":os.environ["GITHUB_RUN_ATTEMPT"],
          "event":event,"start":start,"stop":stop,"source_sha256":hashlib.sha256((repo/SCIENCE).read_bytes()).hexdigest(),
          "receipt_bytes":len(receipt),"receipt_sha256":hashlib.sha256(receipt).hexdigest(),
          "receipt":json.loads(receipt)},separators=(",",":"),sort_keys=True),flush=True)


if __name__=="__main__":
    main()
