"""Run the bounded recovery check on thirteen archived native fields in one owned live host.
The immutable shell process and its numerical parameters remain untouched.
Children receive no GitHub credentials; only small software receipts are saved.
"""
import datetime, hashlib, io, json, os, subprocess, sys, tarfile, tempfile
from pathlib import Path

REPO="Rogerhu12/math-research-public"
RUN="46933018738"
HOST_SOURCE="a5632ad25713a7e468e27670ed8d2e791af59671"
SOURCE="c55f7b6601697af207caa1c78950cfcf4a9e82bc"
HISTORY="09858fe74f8e663d63d8a52127dfb92639f045c5"
LABEL="fold-H150-a30-P-F24-L12x16"
TASK="topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
OUTNAME="continuation_selfcheck_c55f7b66_recovery_c813950b.json"
CHECKS=(
    ("native_checkpoint_recovery","check_historical_fold_recovery_c813950b.py",(),True),
)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def maybe_run(out,states,label):
    env=os.environ
    if not (env.get("GITHUB_ACTIONS")=="true" and env.get("GITHUB_REPOSITORY")==REPO
            and env.get("GITHUB_RUN_ID")==RUN and env.get("GITHUB_SHA")==HOST_SOURCE
            and env.get("GITHUB_JOB")=="fold" and label==LABEL):
        return
    root=Path(env.get("RUNNER_TEMP",""))
    if not root.is_absolute() or out!=root/"output" or states!=root/"states":
        return
    marker=root/"q151-continuation-checks-c55f7b66-recovery-c813950b.json"
    if marker.exists():
        return
    lock=root/"q151-continuation-checks-c55f7b66-recovery-c813950b.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        return
    rec=dict(schema=1,status="not_completed",
        scope="software-only gates; immutable host shell process unchanged; no physical acceptance",
        run_id=RUN,source_commit=SOURCE,test_source_commit=SOURCE,host_numerical_source=HOST_SOURCE,
        launcher_sha256=sha(Path(__file__)),
        at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),checks=[])
    stage="source"
    try:
        for revision in (SOURCE,HISTORY):
            found=subprocess.run(["git","cat-file","-e",revision+"^{commit}"],
                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=10)
            if found.returncode:
                subprocess.run(["git","fetch","--no-tags","--depth=1","--filter=blob:none","origin",revision],
                    check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60)
        stage="archive"
        current_paths=[TASK+"/scripts/"+name for name in (
            "check_historical_fold_recovery_c813950b.py",
            "restore_historical_fold_sections_c813950b.py",
            "amplitude_fold_log_checkpoint_c813950b.py")]
        current_paths += [TASK+"/parameters/amplitude_fold_recovery_snapshot_c813950b.json",TASK+"/requirements.txt"]
        packed=subprocess.run(["git","archive",SOURCE,*current_paths],
            check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60).stdout
        historic_paths=[TASK+"/results/amplitude_c813950b/status/"+LABEL+".json"]
        historic_paths += [TASK+"/results/amplitude_c813950b/runs/"+RUN+"/"+LABEL+"/"+name
            for name in ("seed_from_A.json","sections.json")]
        historic=subprocess.run(["git","archive",HISTORY,*historic_paths],
            check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60).stdout
        rec["historical_receipt_source"]=HISTORY
        with tempfile.TemporaryDirectory(prefix="q151-qa-c55f7b66-recovery-",dir=root) as td:
            work=Path(td)
            with tarfile.open(fileobj=io.BytesIO(packed),mode="r:") as arc:
                arc.extractall(work,filter="data")
            with tarfile.open(fileobj=io.BytesIO(historic),mode="r:") as arc:
                arc.extractall(work,filter="data")
            task=work/TASK
            scripts=task/"scripts"
            rec["script_sha256"]={p.name:sha(p) for p in sorted(scripts.glob("*.py"))}
            rec["requirements_sha256"]=sha(task/"requirements.txt")
            rec["parameter_sha256"]={p.name:sha(p) for p in sorted((task/"parameters").glob("amplitude*.json"))}
            clean={k:env[k] for k in ("PATH","LANG","LC_ALL","TMPDIR") if k in env}
            clean.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
                PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",MPLCONFIGDIR=str(work/"mpl"))
            for name,filename,extra,details in CHECKS:
                stage=name
                argv=[sys.executable,str(scripts/filename),*extra,
                      "--existing-output",str(out),"--existing-states",str(states)]
                target=work/(name+"_details.json")
                if details:
                    argv+=["--out",str(target)]
                started=datetime.datetime.now(datetime.timezone.utc)
                proc=subprocess.run(argv,env=clean,cwd=work,text=True,stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,timeout=25)
                row=dict(name=name,entrypoint=filename,entrypoint_sha256=sha(scripts/filename),
                    exit_code=proc.returncode,passed=proc.returncode==0,
                    elapsed_s=(datetime.datetime.now(datetime.timezone.utc)-started).total_seconds(),
                    stdout_sha256=hashlib.sha256(proc.stdout.encode()).hexdigest())
                if details and target.is_file():
                    row["details"]=json.loads(target.read_text())
                    row["details_sha256"]=sha(target)
                if proc.returncode:
                    row["failure_tail"]=proc.stdout[-3000:]
                rec["checks"].append(row)
            rec["status"]="passed" if all(x["passed"] for x in rec["checks"]) else "failed"
    except Exception as err:
        rec.update(status="not_completed",failed_stage=stage,error_type=type(err).__name__)
    finally:
        out.mkdir(parents=True,exist_ok=True)
        (out/OUTNAME).write_text(json.dumps(rec,indent=2,allow_nan=False)+"\n")
        marker.write_text(json.dumps({"status":rec["status"],"receipt":OUTNAME})+"\n")
        lock.rmdir()
        print(json.dumps({"event":"bounded_continuation_software_checks",
            "status":rec["status"],"source":SOURCE,"receipt":OUTNAME}),flush=True)
