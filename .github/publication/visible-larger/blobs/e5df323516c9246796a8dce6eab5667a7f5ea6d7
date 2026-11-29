"""Publish immutable physical report and mesh identities with their finite scientific conclusions."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import observe_science_output_identities as identities
import observe_finite_terminal_receipt as receipt
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
from r930_run116_finite_receipt import summarize


def select(obj, names):
    return {k:obj[k] for k in names if isinstance(obj,dict) and k in obj}


def summary_headlines(records):
    out=dict(records)
    data=out.get("physical_return")
    if not data:
        return out
    rows={}
    def keep_physical(v):
        return select(v,("requested","real_phases","driver_error","extrema","phase_errors","independent_measurement_errors","natural_whole_phase_reports","spatial_sixjet_max","temporal_sixjet_max"))
    for name,f in data.get("families",{}).items():
        dest=dict(f)
        dest["stages"]={}
        for label,v in f.get("stages",{}).items():
            row=select(v,("whole","stage","level","seed","finite_status","point","read_error","branch_returns"))
            if "validation" in v:row["validation"]=keep_physical(v["validation"])
            dest["stages"][label]=row
        for category in ("independent_frozen_levels",):
            if category in f:
                dest[category]={}
                for label,v in f[category].items():
                    row=select(v,("whole","path","read_error"))
                    if "physical" in v:row["physical"]=keep_physical(v["physical"])
                    dest[category][label]=row
        if isinstance(f.get("terminal"),dict):
            row=dict(f["terminal"])
            if "physical" in row:row["physical"]=keep_physical(row["physical"])
            dest["terminal"]=row
        rows[name]=dest
    out["physical_return"]={**data,"families":rows}
    return out


def exception(path):
    if not path.is_file():
        return None
    with path.open("rb") as f:
        f.seek(0,2)
        f.seek(max(0,f.tell()-16384))
        tail=f.read().decode("utf8",errors="replace").splitlines()
    for line in reversed(tail):
        if re.match(r"^[a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception):",line):
            return line[:500]
    return None


def documents(value,note):
    root=Path(value["command"][-1])
    if not root.is_dir():
        return {},{}
    final=bool(value.get("terminal"))
    records={}
    source=root/"summary.json"
    if source.is_file():
        records["summary"]={"file":identities.identity(source,root)}
        original=json.loads(source.read_text())
        if "original_scientific_pid" in original:
            records["original_scientific_process"]=select(original,("original_scientific_pid","returncode","status"))
        if "branches" in original:
            branches={}
            for name,x in original["branches"].items():
                branch=select(x,("pid","returncode","started_utc","finished_utc","returned_exception_type","reports_returned","expected_reports","start_failure","message"))
                log=root/name/"original-stdout-stderr.log"
                if branch.get("returncode") is not None and log.is_file():
                    branch["stdout_stderr"]=identities.identity(log,root)
                    if branch["returncode"]:
                        branch["exception"]=exception(log)
                branches[name]=branch
            records["original_processes"]=branches
    if final and value.get("child_returncode") not in (None,0):
        records["original_driver_error"]=exception(root.parent/"complete-scientific-stdout-stderr.log")
    records["physical_return"]=summarize(root,terminal=final)
    return (records if final else summary_headlines(records)),{}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=identities.runner
    old_pull=runner.checked_pull
    def checked_pull(*a,**kw):
        head=old_pull(*a,**kw)
        os.environ["R930_RULES_COMMIT"]=head
        return head
    runner.checked_pull=checked_pull
    os.environ["R930_SOURCE_COMMIT"]=os.environ["GITHUB_SHA"]
    receipt.durable_measurements=summary_headlines
    receipt.install(runner,identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
