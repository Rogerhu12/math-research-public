"""Observe four actual R862 scientific processes and their finite sphere/port measurements."""
import argparse
from functools import lru_cache
import os
from pathlib import Path

import finite_conclusion_tables as tables
import observe_finite_terminal_receipt as receipt
import observe_r846_complete_angular_sector_conclusions as previous


parent = previous.parent
HEADLINES = {
    "center": {"doubled_projection_max_unit_error", "doubled_raw_three_spatial_moment",
               "doubled_max_moment_vector"},
    "stress": {"doubled_all_angular_relative_gram", "doubled_all_mixed_relative_gram",
               "doubled_all_physical_radial_relative_gram"},
    "transfer": {"doubled_angular_period_rotation", "doubled_angular_period_translation",
                 "doubled_true_cap_transverse_period_rotation","doubled_true_cap_transverse_period_translation",
                 "doubled_radial_metric_end_rotation","doubled_radial_metric_end_position",
                 "doubled_two_rim_position","doubled_two_rim_frame"},
    "stage": {"max_gram","max_curvature","max_tested_inverse_radius","max_readme_ball_overlap",
              "max_readme_intrinsic_chord_arc_deficit","whole_image_grip_max_displacement",
              "whole_image_left_support_minus_initial_whole_max_Y"},
    "meshes": {"maximum_non_two_incidence_edges","minimum_triangle_area"},
}


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R862_RULES_COMMIT"] = checked
    return checked


@lru_cache(maxsize=48)
def rim_addresses(path, whole_sha):
    collected = {}
    for row in parent.phase_rows(Path(path)):
        for grid in ("native","doubled"):
            data = collected.setdefault(grid,{})
            # The original report stores the two sides first, all real angular
            # stations second, and five errors for each physical endpoint.
            for side,stations in enumerate(row.get(grid,{}).get("all_end_labels",[])):
                for station,values in enumerate(stations):
                    for key,val in zip(("position","angular_first","radial_first","radial_second","frame"),values):
                        previous.choose(data,key,val,{"phase":row.get("phase"),"side":(-1,1)[side],
                                                    "angular_station":station})
    return collected


def compact_headlines(records):
    # All other finite phase/address measurements are present together in the
    # single natural receipt on the original job. The durable record still
    # owns every whole report/OBJ and every original process outcome.
    out = {key:val for key,val in records.items()
           if key not in ("measured_extrema_by_report_kind","registered_reach_worst_cases",
                          "two_rim_labelled_extrema")}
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
            cases[label] = previous.worst_registered_pair(str(path),whole[1])
        if kind=="transfer":
            ends[label] = rim_addresses(str(path),whole[1])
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
    os.environ["R862_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    # Supply this independent process's family of finite headline tables to
    # the same original terminal-receipt implementation used by Run84–87.
    receipt.durable_measurements = compact_headlines
    receipt.install(runner,parent.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
