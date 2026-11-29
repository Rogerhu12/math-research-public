"""Four R885 sphere fits, both real cap loops, all thirteen charts and two physical normal-ball radii."""
import argparse
from functools import lru_cache
import os
from pathlib import Path

import finite_conclusion_tables as tables
import observe_finite_terminal_receipt as receipt
import observe_r846_complete_angular_sector_conclusions as previous


parent = previous.parent
HEADLINES = {
    "center":{"doubled_exact_center_gram","doubled_flat_center_detII","doubled_actual_full_ruling_length_error"},
    "stress":{"doubled_1_relative_operator","doubled_-1_relative_operator","doubled_1_fixed_metric_gauss","doubled_-1_fixed_metric_gauss"},
    "transfer":{"doubled_cross_rotation","doubled_cross_translation","doubled_cross_origin_translation",
                "doubled_1_radial_end_rotation","doubled_-1_radial_end_rotation"},
    "stage":{"max_relative_gram","max_principal_abs","min_area","unresolved","max_readme_ball_overlap",
             "max_readme_tangent_ball_intrusion","max_readme_principal_excess","directed_analytic_center_witness"},
    "meshes":{"vertices","faces"},
}


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R885_RULES_COMMIT"] = checked
    return checked


@lru_cache(maxsize=48)
def addresses(path,whole_sha):
    out={}
    for row in parent.phase_rows(Path(path)):
        phase=row.get("phase")
        for entry in row.get("readme_reach",[]):
            key=str(entry["radius"])
            group=out.setdefault("ball_radius_"+key,{})
            for metric,site,charts in (("tangent_intrusion","tangent_site","tangent_charts"),
                                       ("opposite_overlap","opposite_site","opposite_charts")):
                if metric not in entry:continue
                previous.choose(group,metric,entry[metric],{"phase":phase,"physical_radius":entry["radius"],
                     "material_addresses":entry.get(site),"charts":entry.get(charts)})
        for grid in ("native","doubled"):
            cross=row.get(grid,{}).get("cross_cap_loop",{})
            for metric in ("rotation","translation"):
                if metric not in cross:continue
                group=out.setdefault(grid+"_true_cross_cap_loop",{})
                previous.choose(group,metric,cross[metric],{"phase":phase,"material":cross.get(metric+"_material")})
    return out


def compact_headlines(records):
    # All other finite phase/address measurements are present together in the
    # single natural receipt on the original job. The durable record still
    # owns every whole report/OBJ and every original process outcome.
    out = {key:val for key,val in records.items()
           if key not in ("measured_extrema_by_report_kind","registered_reach_worst_cases",
                          "registered_signed_ball_and_cross_loop_addresses")}
    blocks = records.get("measured_extrema_by_report_kind",{})
    subset = {}
    for kind, group in blocks.items():
        sheet = group["measurements"]
        paths = sheet["column_paths"]
        keys = HEADLINES.get(kind,set())
        for idx, label in enumerate(sheet["row_labels"]):
            kept = {}
            pattern = sheet["presence_patterns"][sheet["row_presence_pattern"][idx]]
            phases = group["original_phase_values"][label]
            for j, path in enumerate(paths):
                present = j in pattern["present"] if "present" in pattern else j not in pattern["absent"]
                if not present or len(path)!=2 or path[0] not in keys:
                    continue
                value = sheet["values"][idx][j]
                if path[1]=="phase" and type(value) is int:
                    value = phases[value]
                kept.setdefault(path[0],{})[path[1]] = value
            subset[label] = kept
    if subset:
        groups = {}
        for label, values in subset.items():
            kind = label.rsplit("/",1)[-1].split("-",1)[0]
            groups.setdefault(kind,{})[label] = values
        out["finite_headlines_by_report_kind"] = {kind:tables.table(rows) for kind,rows in groups.items()}
    return out


def documents(value,note):
    records, files = parent.documents(value,note)
    root = Path(value["command"][-1])
    for mode, branch in records.get("original_processes",{}).items():
        path = root/mode/"original-stdout-stderr.log"
        if path.is_file() and branch.get("returncode") is not None:
            branch["complete_original_stdout_stderr"] = parent.identities.identity(path,root)
        exc = branch.get("returned_exception_type")
        if isinstance(exc,str) and branch.get("returncode") not in (None,0):
            branch.update(previous.original_failure(str(path), exc))
    cases = {}
    ends = {}
    for label, whole in records.get("original_report_whole_identities",{}).items():
        path = root/label
        kind = path.name.split("-",1)[0]
        if kind=="stage":
            cases[label] = addresses(str(path),whole[1])
        if kind=="transfer":
            ends[label] = addresses(str(path),whole[1])
    if cases:
        records["registered_reach_worst_cases"] = tables.table(cases)
    if ends:
        records["two_rim_labelled_extrema"] = tables.table(ends)
    tables.compact_branch_extrema(records)
    return (records if value.get("terminal") else compact_headlines(records)),files


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    os.environ["R885_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    # Supply this independent process's family of finite headline tables to
    # the same original terminal-receipt implementation used by Run84–87.
    receipt.durable_measurements = compact_headlines
    receipt.install(runner,parent.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
