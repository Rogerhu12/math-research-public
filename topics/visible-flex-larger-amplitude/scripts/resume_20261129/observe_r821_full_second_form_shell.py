"""Publish original R821 stage, two-cap shell and verified R820 global shape conclusions."""
import argparse
from functools import lru_cache
import math
from pathlib import Path
import observe_darboux_shell_conclusions as shells


identities = shells.identities
runner = identities.runner


def finite(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value)


@lru_cache(maxsize=64)
def stage_return(name, whole_sha):
    data = shells.selected_fields(Path(name))
    rec = {key: data[key] for key in ("stage", "level", "family", "design", "status",
           "score", "closed_point_sha256", "actual_returned_validation_phases") if key in data}
    rec["original_report_sha256"] = whole_sha
    errors = data.get("error")
    if errors:
        events = errors if isinstance(errors, list) else [errors]
        first = events[0]
        failure = {"returned_failure_count": len(events)}
        if isinstance(first, dict):
            failure.update({key: first[key] for key in ("where","type","knot") if key in first})
            first = first.get("message")
        if isinstance(first, str) and first.strip():
            failure["first_line"] = first.strip().splitlines()[0][:240]
        rec["failure"] = failure
    columns = data.get("phase_columns", [])
    rows = data.get("phase_rows", [])
    for key in ("actual_initial_gram","fixed_design_gram","curvature",
                "minimum_area","nearby_inverse_normal_chord"):
        if key not in columns:
            continue
        ix = columns.index(key)
        values = [(r[ix],r[0]) for r in rows if isinstance(r,list) and
                  len(r)>ix and finite(r[ix]) and finite(r[0])]
        if values:
            value, phase = (min if key=="minimum_area" else max)(values,key=lambda pair:pair[0])
            rec[key] = {"value":value,"phase":phase,"finite_phase_count":len(values)}
    other = {}
    for key in ("G","Gphi","codazzi_b","codazzi_y","connection","connection_phi","actual_tilt","tilt_error"):
        item = data.get("extrema",{}).get(key)
        if isinstance(item,(list,tuple)) and item and finite(item[0]):
            item = {"value":item[0],"phase":item[1] if len(item)>1 and finite(item[1]) else None}
        if isinstance(item,dict) and finite(item.get("value")):
            other[key] = {k:item[k] for k in ("value","phase") if k in item}
        elif finite(item):
            other[key] = {"value":item}
    if other:
        rec["full_second_form_and_two_rims"] = other
    return rec


def documents(value, note):
    # The original R780 input receipt, physical topology and per-mesh
    # whole-byte identities use the same actual shared R816 exporter.
    records, docs = shells.documents(value, note)
    root = Path(value["command"][-1])
    stages = {}
    for path in sorted(root.glob("stage-*-return.json")):
        whole = identities.identity(path,root)
        stages[whole["path"]] = stage_return(str(path),whole["sha256"])
    if stages:
        records["finite_stage_conclusions"] = stages
    refinements = {}
    for path in sorted(root.rglob("fixed-field-refinement.json")):
        item = shells.selected_fields(path,{"family","point","common_shape_radial_nodes",
            "fixed_infinite_potential","evaluations"})
        levels = []
        for row in item.pop("evaluations",[]):
            clean = {key:row[key] for key in ("level","success","theta","frozen_words",
                "world_coefficients_sha256","world_knots_sha256","maximum_world_position_difference",
                "maximum_world_sixjet_difference","maximum_gram_vs_finest_fixed_F0",
                "maximum_gram_vs_own_F0") if key in row}
            physical = row.get("physical_G_and_Codazzi",{})
            clean["whole_field_residuals"] = {k:physical[k] for k in
                ("G","Gp","codazzi_b","codazzi_y","connection","connection_phi",
                 "integrated_frame_curvature","maximum_actual_forward_backward_world_gap",
                 "radii","angles","physical_shape_tail") if finite(physical.get(k))}
            error = row.get("exception")
            if isinstance(error,dict):
                clean["error_type"] = error.get("type")
                clean["first_line"] = str(error.get("message","")).splitlines()[:1]
            levels.append(clean)
        whole = identities.identity(path,root)
        refinements[whole["path"]] = {"original":whole,**item,"evaluation_levels":levels}
    if refinements:
        records["frozen_field_independent_refinement"] = refinements
    continuous = {}
    for path in sorted(root.rglob("continuous-shape-distance.json")):
        item = shells.selected_fields(path,{
            "schema","angular_intervals","whole_ieee_input","annulus_horizontal_radius_squared_upper",
            "annulus_z_interval","true_grip_horizontal_radius_upper","true_grip_z_interval",
            "isolated_height_open_interval_inner_bounds","continuous_geometric_inequalities",
            "two_exact_isolated_section_heights","whole_field_delta_E_strictly_positive_by_R820","exception"})
        if isinstance(item.get("exception"),dict):
            error=item.pop("exception")
            item["error_type"]=error.get("type")
            item["first_line"]=str(error.get("message","")).splitlines()[:1]
        words = item.get("whole_ieee_input",{})
        item["whole_ieee_input"] = {k:words[k] for k in
            ("radial_knots_f64_le_sha256","coefficients_c128_le_sha256","coefficient_shape")
            if k in words}
        whole = identities.identity(path,root)
        continuous[whole["path"]] = {"original_report":whole,**item}
    if continuous:
        records["continuous_shape_registration"] = continuous
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    runner.scientific_documents = documents
    runner.publish = identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
