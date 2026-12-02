"""Run four bounded continuation software gates in one owned live host.
The immutable shell process and its numerical parameters remain untouched.
Children receive no GitHub credentials; only small software receipts are saved.
"""
import datetime, hashlib, io, json, os, subprocess, sys, tarfile, tempfile
from pathlib import Path

REPO="Rogerhu12/math-research-public"
RUN="46933018738"
HOST_SOURCE="a5632ad25713a7e468e27670ed8d2e791af59671"
SOURCE="84454bd3208850ce73edf7686bcb82398c504cc6"
LABEL="fold-H150-a30-P-F24-L12x16"
TASK="topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
OUTNAME="continuation_selfcheck_84454_c813950b.json"
CHECKS=(
    ("native_retry","check_amplitude_retry_c813950b.py",False),
    ("strict_zero_alias","check_amplitude_strict_zero_alias_c813950b.py",False),
    ("native_reference","check_native_reference_c813950b.py",True),
    ("positive_fold_scale","check_fold_scale_c813950b.py",True),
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
    marker=root/"q151-continuation-checks-84454-c813950b.json"
    if marker.exists():
        return
    lock=root/"q151-continuation-checks-84454-c813950b.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        return
    rec=dict(schema=1,status="not_completed",
        scope="software-only gates; immutable host shell process unchanged; no physical acceptance",
        run_id=RUN,source_commit=SOURCE,host_numerical_source=HOST_SOURCE,
        launcher_sha256=sha(Path(__file__)),
        at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),checks=[])
    stage="source"
    try:
        found=subprocess.run(["git","cat-file","-e",SOURCE+"^{commit}"],
            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=10)
        if found.returncode:
            subprocess.run(["git","fetch","--no-tags","--depth=1","--filter=blob:none","origin",SOURCE],
                check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60)
        stage="archive"
        packed=subprocess.run(["git","archive",SOURCE,TASK+"/scripts",TASK+"/parameters",
            TASK+"/requirements.txt","topics/visible-flex-held-10pct/scripts"],
            check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120).stdout
        with tempfile.TemporaryDirectory(prefix="q151-qa-84454-",dir=root) as td:
            work=Path(td)
            with tarfile.open(fileobj=io.BytesIO(packed),mode="r:") as arc:
                arc.extractall(work,filter="data")
            task=work/TASK
            scripts=task/"scripts"
            rec["script_sha256"]={p.name:sha(p) for p in sorted(scripts.glob("*.py"))}
            rec["requirements_sha256"]=sha(task/"requirements.txt")
            rec["parameter_sha256"]={p.name:sha(p) for p in sorted((task/"parameters").glob("amplitude*.json"))}
            clean={k:env[k] for k in ("PATH","LANG","LC_ALL","TMPDIR") if k in env}
            clean.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
                PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",MPLCONFIGDIR=str(work/"mpl"))
            for name,filename,details in CHECKS:
                stage=name
                argv=[sys.executable,str(scripts/filename)]
                target=work/(name+"_details.json")
                if details:
                    argv+=["--out",str(target)]
                started=datetime.datetime.now(datetime.timezone.utc)
                proc=subprocess.run(argv,env=clean,cwd=work,text=True,stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,timeout=90)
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
