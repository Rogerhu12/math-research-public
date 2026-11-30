"""Run one complete R1034 closed-torus continuation in its independent public matrix job."""
import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime,timezone


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic(path,data):
    raw=(json.dumps(data,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    tmp=path.with_suffix(".pending")
    tmp.write_bytes(raw)
    tmp.replace(path)


def failure_type(path):
    with path.open("rb") as stream:
        stream.seek(0,os.SEEK_END)
        stream.seek(max(0,stream.tell()-32768))
        lines=stream.read().decode("utf-8",errors="replace").splitlines()
    for line in reversed(lines):
        match=re.match(r"^([a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception)):",line)
        if match:
            return match.group(1)
    return None


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--params",required=True,type=Path)
    parser.add_argument("--family",required=True)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    config=json.loads(args.params.read_text())
    if args.family not in config["modes"]:
        raise ValueError("Unknown physical continuation")
    solver=(Path.cwd()/config["solver_path"]).resolve()
    if hashlib.sha256(solver.read_bytes()).hexdigest()!=config["solver_sha256"]:
        raise ValueError("The scientific R1034 program differs from its launch parameter.")
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ)
    paths=[str((Path.cwd()/path).resolve()) for path in config["python_module_roots"]]
    paths.insert(0,str((Path.cwd()/"topics/visible-flex-larger-amplitude/scripts/resume_20261126/run135_geometry").resolve()))
    if env.get("PYTHONPATH"):
        paths.append(env["PYTHONPATH"])
    env["PYTHONPATH"]=os.pathsep.join(paths)
    jobs={}
    report=dict(schema="r1034-one-complete-physical-mode-return-v1",stages=[],branches={},
                source_commit=env["R1034_SOURCE_COMMIT"],initial_rules_commit=env["R1034_RULES_COMMIT"],
                run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
                status="starting one full concave cylindrical grip and closed torus continuation",mode=args.family)
    atomic(out/"summary.json",report)
    for mode in (args.family,):
        dest=out/mode
        dest.mkdir()
        argv=[sys.executable,"-u",str(solver),"--family",mode,"--out",str(dest)]
        item=dict(mode=mode,started_utc=now(),pid=None,returncode=None,argv=argv,
                  reports_returned=0,expected_reports=config["reports_per_mode"])
        report["branches"][mode]=item
        log=(dest/"original-stdout-stderr.log").open("wb")
        try:
            child=subprocess.Popen(argv,stdout=log,stderr=subprocess.STDOUT,env=env,cwd=Path.cwd())
            jobs[mode]=(child,log)
            item["pid"]=child.pid
        except OSError as exc:
            log.close()
            item.update(start_failure=type(exc).__name__,message=str(exc),finished_utc=now())
        atomic(out/"summary.json",report)
    def last_phase(path):
        if not path.is_file():
            return None
        with path.open("rb") as f:
            f.seek(max(0,path.stat().st_size-16384))
            for line in reversed(f.read().splitlines()):
                try:
                    v=json.loads(line)
                except (UnicodeError,ValueError):
                    continue
                if isinstance(v,dict) and all(k in v for k in
                            ("family","level","mode","phase","relative_gram","finite_radius")):
                    return v
        return None

    def observe():
        complete=[]
        for mode,item in report["branches"].items():
            names=[]
            for level in config["levels"]:
                for kind in config["logical_reports"]:
                    path=out/mode/(kind+"-"+str(level)+".json")
                    if path.is_file():
                        names.append(path.name)
            item["reports_returned"]=len(names)
            complete.extend(mode+"/"+name for name in names)
        phase=last_phase(out/args.family/"original-stdout-stderr.log")
        if phase is not None:report["actual_phase_return"]=phase
        report["stages"]=complete
        report["status"]=f"original returns {len(complete)}; workers running {len(jobs)}"
        atomic(out/"summary.json",report)
    while jobs:
        for mode,(child,log) in list(jobs.items()):
            rc=child.poll()
            if rc is None:
                continue
            log.close()
            report["branches"][mode].update(returncode=rc,finished_utc=now())
            if rc:
                report["branches"][mode]["returned_exception_type"]=failure_type(
                    out/mode/"original-stdout-stderr.log")
            del jobs[mode]
        observe()
        if jobs:
            time.sleep(10)
    observe()
    report["all_original_invocations_started"]=all(x["pid"] is not None for x in report["branches"].values())
    report["all_original_exit_zero"]=all(x["returncode"]==0 for x in report["branches"].values())
    report["all_original_reports_present"]=all(x["reports_returned"]==x["expected_reports"]
                                              for x in report["branches"].values())
    report.update(status="all original process attempts terminal",finished_utc=now())
    atomic(out/"summary.json",report)
    print(json.dumps({k:report[k] for k in ("run","attempt","all_original_invocations_started",
          "all_original_exit_zero","all_original_reports_present")}),flush=True)
    return 0 if report["all_original_exit_zero"] and report["all_original_reports_present"] else 1


if __name__=="__main__":
    raise SystemExit(main())
