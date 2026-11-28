"""Run the four independent original R808 physical programs on one public runner."""
import argparse
import hashlib
import json
import os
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


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--params",required=True,type=Path)
    parser.add_argument("--solver-source",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    config=json.loads(args.params.read_text())
    solver=args.solver_source.resolve()
    if hashlib.sha256(solver.read_bytes()).hexdigest()!=config["solver_sha256"]:
        raise ValueError("The scientific R808 program differs from its launch parameter.")
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ)
    paths=[str((Path.cwd()/path).resolve()) for path in config["python_module_roots"]]
    if env.get("PYTHONPATH"):
        paths.append(env["PYTHONPATH"])
    env["PYTHONPATH"]=os.pathsep.join(paths)
    jobs={}
    report=dict(schema="r808-four-programs-natural-return-v1",stages=[],branches={},
                source_commit=env["R808_SOURCE_COMMIT"],initial_rules_commit=env["R808_RULES_COMMIT"],
                run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
                status="starting original programs")
    atomic(out/"summary.json",report)
    for mode in config["modes"]:
        dest=out/mode
        dest.mkdir()
        argv=[sys.executable,"-u",str(solver),"--mode",mode,"--folder",str(dest)]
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
