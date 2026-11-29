"""Read R858's actual four-column moment closure, physical fixed trace, normal flow and whole torus."""
import argparse
from functools import lru_cache
import json
from pathlib import Path

import observe_global_positive_density_torus as density
import observe_finite_terminal_receipt as receipt


DOMAIN = {"true_vertical_separation","individual_true_core_reach_lower",
          "union_two_true_cores_reach_lower","cross_core_distance_lower",
          "all_outer_inner_lip_distance_lower","outer_lip_to_core_s_at_most_1_43_distance_lower",
          "inner_lip_to_core_s_at_least_1_60_distance_lower",
          "complete_same_meridian_reach_for_fitted_word","same_meridian_scope",
          "true_transverse_ambient_curvature_upper","exact_allocated_radius","signed_flow_tube_radius",
          "signed_flow_core_positive_if_lambda_1200","signed_flow_lips_continuum_verified",
          "actual_mixed_and_longitudinal_second_form_verified","positive_four_window_coordinates",
          "continuous_scaled_matrix_infinity_condition_upper","continuous_original_barycentric_mass_lower",
          "whole_fitted_isometry_verified"}
MEASURED = ("full_second_form","unpaid_normal_pairs","signed_normal_flow","four_window_moments")
WINDOW_SCALARS = ("minimum_scaled_window_matrix_singular_value","minimum_physical_window_matrix_singular_value",
                  "minimum_initial_barycentric_mass","maximum_inverse_arclength_residual")


def select(record, keys):
    return {key:record[key] for key in keys if key in record}


def domain(record):
    result = density.domain_fields(record)
    result.update(select(record,DOMAIN))
    return result


@lru_cache(maxsize=64)
def collect_stage(path, sha):
    raw = density.macro.original.selected_fields(Path(path),{"actual","history","analytic_bounds"})
    result = dict(density.full_phase_stage(path,sha))
    actual = raw.get("actual")
    if isinstance(actual,dict):
        result.update(select(actual,MEASURED))
        if "density_moments" in result and isinstance(actual.get("density_moments"),dict):
            result["density_moments"]={**result["density_moments"],**select(actual["density_moments"],WINDOW_SCALARS)}
    fit = raw.get("history")
    if isinstance(fit,dict) and "full_phase_fit" in result:
        measured = dict(result["full_phase_fit"])
        measured.update(select(fit,("unpaid_normal_pairs","four_window_moments")))
        if isinstance(fit.get("lips"),list):
            measured["lips"] = [{**old,**select(source,("full_second_form","fixed_preallocation_factor","minimum_normalized_sampled_signed_flow",
                                        "minimum_physical_window_matrix_singular_value","minimum_initial_barycentric_mass",
                                        "maximum_four_window_mass_norm","minimum_corrected_window_mass",
                                        "minimum_background_scale","minimum_density_above_full_reservation"))}
                                for old,source in zip(measured.get("lips",[]),fit["lips"])]
        result["full_phase_fit"] = measured
    bound = raw.get("analytic_bounds")
    result["actual_endpoint_domain"] = domain(bound) if isinstance(bound,dict) else bound
    return result


def documents(value, note):
    records, generated = density.macro.documents(value,note)
    root = Path(value["command"][-1])
    statements = {}
    labels = {}

    def reference(item):
        signature = json.dumps(item,sort_keys=True,separators=(",",":"),allow_nan=False)
        if signature not in labels:
            label = "model-"+str(len(labels)+1)
            labels[signature] = label
            statements[label] = item
        return {"same_full_model_statement":labels[signature]}

    for name,stage in records.get("finite_stage_conclusions",{}).items():
        full = dict(collect_stage(str(root/name),stage["original_report_sha256"]))
        if isinstance(full.get("actual_endpoint_domain"),dict):
            full["actual_endpoint_domain"] = reference(full["actual_endpoint_domain"])
        stage["entire_periodic_lips_and_true_initial_metric"] = full
        sheet = stage.get("macro_sheets_and_both_lips")
        if isinstance(sheet,dict) and isinstance(sheet.get("full_image_sufficient_bounds"),dict):
            sheet["full_image_sufficient_bounds"] = reference(sheet["full_image_sufficient_bounds"])
    if statements:
        records["R858_shared_finite_model_statements"] = statements

    for name, row in records.get("frozen_macro_lip_fields",{}).items():
        original = density.macro.original.selected_fields(root/name,{"evaluations"})
        ids = {v["level"]:v for v in row.get("evaluations",[]) if "level" in v}
        for sample in original.get("evaluations",[]):
            if sample.get("level") in ids:
                ids[sample["level"]].update(density.actual_fields(sample))
                ids[sample["level"]].update(select(sample,MEASURED))
                stored=ids[sample["level"]].get("density_moments")
                if isinstance(stored,dict) and isinstance(sample.get("density_moments"),dict):
                    stored.update(select(sample["density_moments"],WINDOW_SCALARS))
    for name, row in records.get("continuous_macro_lip_bounds",{}).items():
        raw = density.macro.original.selected_fields(root/name,DOMAIN | density.DOMAIN)
        row.update(domain(raw))
    matrices={}
    matrix_labels={}
    def bind_matrices(item):
        if not isinstance(item,dict) or not isinstance(item.get("sampled_window_geometry"),list):
            return
        row=[]
        for measured in item["sampled_window_geometry"]:
            token=json.dumps(measured,sort_keys=True,separators=(",",":"),allow_nan=False)
            if token not in matrix_labels:
                label="matrix-"+str(len(matrices)+1)
                matrix_labels[token]=label
                matrices[label]=measured
            row.append({"same_actual_window_matrix":matrix_labels[token]})
        item["sampled_window_geometry"]=row
    for st in records.get("finite_stage_conclusions",{}).values():
        v=st.get("entire_periodic_lips_and_true_initial_metric") or {}
        # collect_stage uses an immutable memo. Copy the exact nested
        # measurement before replacing repeated matrices with a reference.
        if isinstance(v.get("full_phase_fit"),dict):
            v["full_phase_fit"]=dict(v["full_phase_fit"])
        for owner in (v,v.get("full_phase_fit") or {}):
            if isinstance(owner.get("four_window_moments"),dict):
                owner["four_window_moments"]=dict(owner["four_window_moments"])
                bind_matrices(owner["four_window_moments"])
    for frozen in records.get("frozen_macro_lip_fields",{}).values():
        for v in frozen.get("evaluations",[]):
            bind_matrices(v.get("four_window_moments"))
    if matrices:
        records["R858_original_measured_window_matrices"]=matrices
    density.summaries.compact_stage_and_refinement(records)
    return records, generated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    runner = density.macro.original.runner
    receipt.install(runner,density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
