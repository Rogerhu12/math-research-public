"""Publish R824's actual odd/even Gauss and signed two-spoke conclusions."""
import argparse
from functools import lru_cache
from pathlib import Path
import observe_r821_full_second_form_shell as full


@lru_cache(maxsize=64)
def parity_return(name, whole_sha):
    data=full.shells.selected_fields(Path(name),{"extrema"})
    results={}
    for key in ("odd_G","even_G","opposite_center_real","opposite_center_imag",
                "even_arc_budget","odd_tilt","conditional_odd_residual"):
        entry=data.get("extrema",{}).get(key)
        if isinstance(entry,list) and entry and full.finite(entry[0]):
            results[key]=entry[0]
    return results


def documents(value,note):
    records,docs=full.documents(value,note)
    root=Path(value["command"][-1])
    for name,row in records.get("finite_stage_conclusions",{}).items():
        extra=parity_return(str(root/name),row["original_report_sha256"])
        if extra:
            row["half_turn_gauss_and_opposite_spokes"]=extra
    for name,row in records.get("frozen_field_independent_refinement",{}).items():
        item=full.shells.selected_fields(root/name,{"signed_spoke"}).get("signed_spoke",{})
        kept={k:item[k] for k in ("even_lift_angle","odd_lift_angle","maximum_rim_moment")
              if full.finite(item.get(k))}
        rows=item.get("exact_potential_angle_rows",[])
        if isinstance(rows,list) and len(rows)==2 and all(full.finite(x) for x in rows):
            kept["exact_potential_angle_rows"]=rows
        for key in ("even_potential_tail","odd_potential_tail"):
            v=item.get(key)
            if full.finite(v):
                kept[key]=v
            elif isinstance(v,dict):
                kept[key]={k:z for k,z in v.items() if full.finite(z)}
        if kept:
            row["actual_two_spoke_and_full_rim"]=kept
    return records,docs


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    full.runner.scientific_documents=documents
    full.runner.publish=full.identities.publish
    raise SystemExit(full.runner.supervise(args.request,args.setup_conclusion))
