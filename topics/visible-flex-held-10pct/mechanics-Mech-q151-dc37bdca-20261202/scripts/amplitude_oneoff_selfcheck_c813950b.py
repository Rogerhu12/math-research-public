"""One bounded software-only check inside one already-running historical job.

The frozen shell process is untouched. Only boolean/scalar software results are
copied by the ordinary receipt publisher. No child test receives a GitHub token.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

REPO="Rogerhu12/math-research-public"
RUN="46933018738"
JOB_SOURCE="a5632ad25713a7e468e27670ed8d2e791af59671"
TEST_SOURCE="acc8b37ef68a63144b8880ae27609d954f0f36a9"
LABEL="fold-H150-a30-P-F24-L12x16"
TASK="topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
OUTNAME="software_selfcheck_acc8_c813950b.json"
FILES=("check_fold_log_checkpoint_c813950b.py","amplitude_fold_log_checkpoint_c813950b.py",
       "check_amplitude_native_cycle_c813950b.py","amplitude_native_cycle_c813950b.py",
       "amplitude_cycle_segment_c813950b.py","amplitude_free_spline.py",
       "amplitude_native_hessian.py","amplitude_native_polish.py","amplitude_native_readback.py")

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def maybe_run(out,states,label):
    env=os.environ
    if not (env.get("GITHUB_ACTIONS")=="true" and env.get("GITHUB_REPOSITORY")==REPO
            and env.get("GITHUB_RUN_ID")==RUN and env.get("GITHUB_SHA")==JOB_SOURCE
            and env.get("GITHUB_JOB")=="fold" and label==LABEL):
        return
    root=Path(env.get("RUNNER_TEMP",""))
    if not root.is_absolute() or out!=root/"output" or states!=root/"states":
        return
    marker=root/"q151-software-acc8-c813950b.json"
    if marker.exists():
        return
    lock=root/"q151-software-acc8-c813950b.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        return
    record=dict(schema=1,scope="software-only manufactured tests; frozen shell calculation unchanged",
        host_run_id=RUN,host_numerical_source=JOB_SOURCE,test_source_commit=TEST_SOURCE,
        hook_sha256=digest(Path(__file__)),status="not_completed",checks=[])
    stage="source_object"
    try:
        found=subprocess.run(["git","cat-file","-e",TEST_SOURCE+"^{commit}"],
            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=10)
        if found.returncode:
            stage="fetch_exact_test_source"
            fetched=subprocess.run(["git","fetch","--no-tags","--depth=1","--filter=blob:none","origin",TEST_SOURCE],
                stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=45)
            if fetched.returncode:
                record.update(status="source_unavailable",failed_stage=stage,exit_code=fetched.returncode)
                return
        stage="archive_exact_test_source"
        packed=subprocess.run(["git","archive",TEST_SOURCE,TASK+"/scripts","topics/visible-flex-held-10pct/scripts"],
            check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=20).stdout
        with tempfile.TemporaryDirectory(prefix="q151-qa-acc8-",dir=root) as td:
            work=Path(td)
            with tarfile.open(fileobj=io.BytesIO(packed),mode="r:") as arc:
                arc.extractall(work,filter="data")
            scripts=work/TASK/"scripts"
            record["script_sha256"]={name:digest(scripts/name) for name in FILES if (scripts/name).is_file()}
            clean={key:env[key] for key in ("PATH","LANG","LC_ALL","TMPDIR") if key in env}
            clean.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
                PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",MPLCONFIGDIR=str(work/"mpl"))
            for key,filename in (("fold_log_checkpoint",FILES[0]),("native_cycle",FILES[2])):
                stage=key
                argv=[sys.executable,str(scripts/filename)]
                details=work/"fold_check.json"
                if key=="fold_log_checkpoint":
                    argv+=["--out",str(details)]
                proc=subprocess.run(argv,env=clean,cwd=work,text=True,
                    stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=45)
                row=dict(name=key,entrypoint_sha256=digest(scripts/filename),
                    exit_code=proc.returncode,stdout_sha256=hashlib.sha256(proc.stdout.encode()).hexdigest(),
                    passed=proc.returncode==0)
                if key=="fold_log_checkpoint" and proc.returncode==0:
                    value=json.loads(details.read_text())
                    row["passed"]=value.get("status")=="passed"
                    row["details"]=value
                elif key=="native_cycle" and proc.returncode==0:
                    row["passed"]=any(s.startswith("PASS native parent chain,") for s in proc.stdout.splitlines())
                if proc.returncode:
                    # The tests contain no secrets or physical arrays. Keep only a
                    # bounded error tail; encoded test blocks are captured internally.
                    row["failure_tail"]=proc.stdout[-2500:]
                record["checks"].append(row)
            record["status"]="passed" if all(r["passed"] for r in record["checks"]) else "failed"
    except Exception as err:
        record.update(status="not_completed",failed_stage=stage,error_type=type(err).__name__)
    finally:
        out.mkdir(parents=True,exist_ok=True)
        (out/OUTNAME).write_text(json.dumps(record,indent=2)+"\n")
        marker.write_text(json.dumps({"status":record["status"],"receipt":OUTNAME})+"\n")
        lock.rmdir()
        print(json.dumps(dict(event="bounded_software_check",status=record["status"],
            test_source=TEST_SOURCE,receipt=OUTNAME)),flush=True)
