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
from observe_r945_true_island_and_complete_closed_sphere import summarize


def select(obj, names):
    return {k:obj[k] for k in names if isinstance(obj,dict) and k in obj}


def summary_headlines(records):
    out=dict(records)
    data=out.get("physical_return")
    if not data:
        return out
    wanted={"global_true_or_represented_gram","global_max_abs_principal","maximum_diagonal_chord_excess",
            "tangent_intrusion","opposite_overlap","held","grip_lower","half_moment_residual_max",
            "angular_rotation","angular_translation","transverse_rotation","transverse_translation",
            "wave","island","support","center_six_jets","cap_six_jets","normal","reach","reserved","port"}
    cols=data.get("finite_columns",[])
    trimmed=[]
    for im,lv,ik,grid,phase,ids,vals,ph,at in data.get("levels",[]):
        take=[j for j,c in enumerate(ids) if any(k in str(cols[c][1]).lower() for k in wanted)]
        trimmed.append([im,lv,ik,grid,phase,[ids[j] for j in take],[vals[j] for j in take],
                        [ph[j] for j in take],{str(ids[j]):at[str(ids[j])] for j in take if str(ids[j]) in at}])
    out["physical_return"]={**data,"levels":trimmed}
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
        os.environ["R945_RULES_COMMIT"]=head
        return head
    runner.checked_pull=checked_pull
    os.environ["R945_SOURCE_COMMIT"]=os.environ["GITHUB_SHA"]
    receipt.durable_measurements=summary_headlines
    receipt.install(runner,identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
