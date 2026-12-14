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
    return identities.shared_exception(re, path)


def documents(value,note):
    return identities.shared_documents_observe_run116_original_physical_sphere(Path, exception, identities, json, select, summarize, summary_headlines, value, note)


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
