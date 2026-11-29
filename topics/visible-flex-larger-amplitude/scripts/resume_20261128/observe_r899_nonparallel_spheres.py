"""Four R899 sphere fits, both real cap loops, all thirteen charts and two physical normal-ball radii."""
import argparse
from functools import lru_cache
import os
from pathlib import Path

import finite_conclusion_tables as tables
import observe_finite_terminal_receipt as receipt
import observe_r846_complete_angular_sector_conclusions as previous


parent = previous.parent
HEADLINES = {
    "center":{"doubled_exact_center_gram","doubled_flat_center_detII","doubled_actual_full_ruling_length_error","doubled_actual_ruling_vector_error","doubled_min_inverse_factor","doubled_max_eta_prime","doubled_actual_mixed_second_form","doubled_actual_axial_second_form"},
    "stress":{"doubled_1_relative_operator","doubled_-1_relative_operator","doubled_1_fixed_metric_gauss","doubled_-1_fixed_metric_gauss"},
    "transfer":{"doubled_cross_rotation","doubled_cross_translation","doubled_cross_origin_translation","doubled_central_arc_0_rotation","doubled_central_arc_0_translation","doubled_central_arc_1_rotation","doubled_central_arc_1_translation","doubled_fitted_material_path_excess","doubled_witness_material_path_excess",
                "doubled_1_radial_end_rotation","doubled_-1_radial_end_rotation",
                "doubled_r899_fitted_full_rim_1_chord_excess","doubled_r899_fitted_full_rim_-1_chord_excess",
                "doubled_r899_fitted_full_rim_1_support_excess","doubled_r899_fitted_full_rim_-1_support_excess",
                "doubled_r899_fitted_full_rim_1_turn_excess","doubled_r899_fitted_full_rim_-1_turn_excess"},
    "stage":{"max_relative_gram","max_principal_abs","min_area","unresolved","max_readme_ball_overlap",
             "max_readme_tangent_ball_intrusion","max_readme_principal_excess","directed_analytic_center_witness"},
    "meshes":{"vertices","faces"},
}


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R899_RULES_COMMIT"] = checked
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
            for branch in ("r899_fitted_material_paths","r899_witness_material_paths"):
                graph=row.get(grid,{}).get(branch)
                if not isinstance(graph,dict):
                    continue
                group=out.setdefault(grid+"_"+branch,{})
                for pair,extreme in graph.get("domains",{}).items():
                    if not isinstance(extreme,dict) or "excess" not in extreme:
                        continue
                    at={"phase":phase,"first_material_s":extreme.get("first"),"second_material_s":extreme.get("second"),
                        "physical_chord":extreme.get("physical_chord"),"material_path":extreme.get("material_path")}
                    previous.choose(group,pair,extreme["excess"],at)
                if "max_excess" in graph:
                    previous.choose(group,"all_marks",graph["max_excess"],
                        {"phase":phase,"worst_domain":graph.get("worst"),"vertices":graph.get("vertices"),
                         "edges":graph.get("edges"),"edges_by_chart":graph.get("edges_by_chart"),
                         "marks":graph.get("marks"),"unordered_distinct_pairs":graph.get("unordered_distinct_pairs"),
                         "cap_radial_cells":graph.get("cap_radial_cells"),"quadrature":graph.get("quadrature")})
            for branch in ("r899_witness_full_rim","r899_fitted_full_rim"):
                families=row.get(grid,{}).get(branch,{})
                for sign,item in families.items():
                    if not isinstance(item,dict):continue
                    for name,region in [("whole",item),*item.get("marked_sectors",{}).items()]:
                        group=out.setdefault(grid+"_"+branch+"_"+sign+"_"+name,{})
                        for prefix in ("chord","support","turn"):
                            key=prefix+"_excess"
                            if key not in region:continue
                            at={"phase":phase,"material_s":region.get(prefix+"_site"),"cap_sign":sign}
                            if prefix=="support":
                                at.update(support_axis=region.get("support_axis"),axis_vector=region.get("axis_vector"))
                            previous.choose(group,key,region[key],at)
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
    if "two_rim_labelled_extrema" in out:
        # Full uncollapsed original witness addresses are in the natural receipt.
        existing=out.pop("two_rim_labelled_extrema")
        out["original_rim_witness_report_count"]=len(existing["row_labels"])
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
    os.environ["R899_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    # Supply this independent process's family of finite headline tables to
    # the same original terminal-receipt implementation used by Run84–87.
    receipt.durable_measurements = compact_headlines
    receipt.install(runner,parent.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
