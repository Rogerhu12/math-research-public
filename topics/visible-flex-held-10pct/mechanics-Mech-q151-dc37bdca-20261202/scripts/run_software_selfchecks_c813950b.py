"""Run a small, explicit cloud software check set; never claim shell convergence."""
import argparse, datetime, hashlib, json, os, platform, re, subprocess, sys
from pathlib import Path

CHECKS = {
    "fold_log_checkpoint": ("check_fold_log_checkpoint_c813950b.py", False),
    "native_cycle": ("check_amplitude_native_cycle_c813950b.py", False),
    "saved_field": ("check_amplitude_saved_field_c813950b.py", True),
    "native_retry": ("check_amplitude_retry_c813950b.py", False),
    "strict_zero_alias": ("check_amplitude_strict_zero_alias_c813950b.py", False),
    "native_reference": ("check_native_reference_c813950b.py", False),
    "positive_fold_scale": ("check_fold_scale_c813950b.py", False),
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--frozen",type=Path,required=True)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path)
    a=p.parse_args();cfg=json.loads(a.request.read_text())
    source=cfg["source_commit"]
    if not re.fullmatch("[0-9a-f]{40}",source):
        raise ValueError("a complete immutable source commit is required")
    if not isinstance(cfg["checks"],list) or not cfg["checks"] or len(set(cfg["checks"]))!=len(cfg["checks"]):
        raise ValueError("checks must be a nonempty unique list")
    if any(x not in CHECKS for x in cfg["checks"]):
        raise ValueError("unknown software check")
    a.out.mkdir(parents=True,exist_ok=True)
    scripts=a.frozen/"scripts"
    result=dict(schema=1,status="running",scope="software checks only; no new physical equilibrium or convergence claimed",
        source_commit=source,run_id=os.environ.get("GITHUB_RUN_ID"),request_sha256=sha(a.request),
        runner_sha256=sha(Path(__file__)),requirements_sha256=sha(a.frozen/"requirements.txt"),
        python=platform.python_version(),at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        script_sha256={p.name:sha(p) for p in sorted(scripts.glob("*.py"))},checks=[])
    try:
        for name in cfg["checks"]:
            filename,needs_geometry=CHECKS[name]
            command=[sys.executable,str(scripts/filename)]
            if needs_geometry:
                if a.cache is None:
                    raise ValueError("saved-field check needs verified input cache")
                command+=["--cache",str(a.cache),"--out",str(a.out/(name+"_details.json"))]
            elif name in ("fold_log_checkpoint", "native_reference", "positive_fold_scale"):
                command+=["--out",str(a.out/(name+"_details.json"))]
            started=datetime.datetime.now(datetime.timezone.utc)
            process=subprocess.run(command,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                timeout=900,env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1"))
            log=process.stdout
            (a.out/(name+".log")).write_text(log)
            row=dict(name=name,entrypoint=filename,entrypoint_sha256=sha(scripts/filename),
                exit_code=process.returncode,elapsed_s=(datetime.datetime.now(datetime.timezone.utc)-started).total_seconds(),
                stdout_sha256=hashlib.sha256(log.encode()).hexdigest(),passed=process.returncode==0)
            if process.returncode:
                row["failure_tail"]=log[-3000:]
            result["checks"].append(row)
            print(json.dumps(row),flush=True)
        result["status"]="passed" if all(x["passed"] for x in result["checks"]) else "failed"
    except Exception as err:
        result["status"]="failed";result["error"]=type(err).__name__+": "+str(err)
        raise
    finally:
        (a.out/"selfcheck.json").write_text(json.dumps(result,indent=2)+"\n")
    raise SystemExit(0 if result["status"]=="passed" else 1)

if __name__=="__main__":
    main()
