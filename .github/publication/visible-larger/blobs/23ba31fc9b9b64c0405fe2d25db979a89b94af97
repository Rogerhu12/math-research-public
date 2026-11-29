"""Run the complete R930 program and report its original PID and immutable stage names."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def checkpoint(out, snapshot):
    pending = out/"summary.pending"
    pending.write_text(json.dumps(snapshot,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n")
    pending.replace(out/"summary.json")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--params",type=Path,required=True)
    parser.add_argument("--solver-source",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    solver=args.solver_source.resolve()
    env=dict(os.environ)
    support=solver.parent.parent/"resume_20261128"
    paths=[str(solver.parent),str(support)]
    if env.get("PYTHONPATH"):paths.append(env["PYTHONPATH"])
    env["PYTHONPATH"]=os.pathsep.join(paths)
    command=[sys.executable,"-u",str(solver),"--spec",str(args.params.resolve()),"--out",str(out)]
    worker=subprocess.Popen(command,env=env)
    summary={"original_scientific_pid":worker.pid,"returncode":None,"stages":[],"status":"original science started"}
    checkpoint(out,summary)
    prior=None
    while worker.poll() is None:
        stages=sorted(str(p.relative_to(out)) for p in out.glob("*/*-level-*-seed-*/stage.json"))
        frozen=sum(1 for _ in out.glob("*/fixed-level-*.json"))
        terminal=sum(1 for _ in out.glob("*/terminal/closed-geometry-index.json"))
        state=(len(stages),frozen,terminal)
        if state!=prior:
            summary.update(stages=stages,status=f"{len(stages)} original stages, {frozen} frozen levels, {terminal} terminal indexes")
            checkpoint(out,summary)
            prior=state
        time.sleep(5)
    summary.update(stages=sorted(str(p.relative_to(out)) for p in out.glob("*/*-level-*-seed-*/stage.json")),
                   status="original scientific process returned",returncode=worker.returncode)
    checkpoint(out,summary)
    return worker.returncode


if __name__=="__main__":
    raise SystemExit(main())
