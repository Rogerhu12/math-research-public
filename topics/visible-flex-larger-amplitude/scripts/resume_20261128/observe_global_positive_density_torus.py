"""Record the positive arclength density, global exit and measured periodic lip metric and closed torus."""
import argparse
from functools import lru_cache
import json
from pathlib import Path

import observe_macro_lip_torus_conclusions as macro
import finite_conclusion_tables as summaries


TRAIN = ("piece","maximum_true_initial_operator","maximum_mixed_difference",
         "maximum_angular_difference","physical_l","material_psi","alpha",
         "maximum_vector_exit","minimum_exit_singular","minimum_physical_covariance_eigenvalue",
         "minimum_remaining_tetrahedral_margin","minimum_curvature_reserve_factor",
         "maximum_true_transverse_curvature","maximum_scaled_dual_norm")
ROWS = ("piece","maximum_true_initial_operator","maximum_mixed_difference",
        "maximum_angular_difference","maximum_lip_motion_at_core_grip_longitudes",
        "maximum_lip_first_jet_change_at_core_grip_longitudes")
INITIAL = ("piece","maximum_initial_angular_gram_spread","maximum_initial_mixed_gram_spread",
           "largest_angular_minimum_gaussian_curvature","smallest_angular_maximum_gaussian_curvature")
WORLD = ("hard_transverse_metric_relative","maximum_endpoint_quadrature_residual",
         "minimum_observed_endpoint_matrix_singular")
DENSITY = ("minimum_scaled_covariance_eigenvalue","minimum_physical_covariance_eigenvalue",
           "minimum_remaining_tetrahedral_margin","minimum_curvature_reserve_factor",
           "nominal_transverse_curvature_reserve","maximum_true_transverse_curvature",
           "maximum_finite_integrated_position_derivative_vs_unit_tangent",
           "maximum_observed_real_exit_residual")
DOMAIN = {"unconditional_real_three_component_endpoint","uniform_simple_endpoint_domain",
          "permitted_word_bound","model_transverse_length","fixed_angular_reserve_theta",
          "full_final_source_longitude_bound","full_final_source_latitude_upper_proved",
          "initial_centered_ball_upper","D_upper","grip_lower","held_lower",
          "grip_ratio_lower","held_ratio_lower","grip_target_on_entire_closed_image",
          "held_target_on_entire_closed_image","reflection_allowed_strict_shape_if_embedded",
          "all_phases_embedding_verified","actual_continuous_reach_verified",
          "nominal_transverse_radius","global_transverse_threshold_for_this_fitted_word_verified"}


def finite_fields(record, keys):
    return {k:record[k] for k in keys if k in record and
            (macro.finite(record[k]) or record[k] is None)}


def actual_fields(data):
    row = finite_fields(data,WORLD)
    if isinstance(data.get("density_moments"),dict):
        row["density_moments"] = finite_fields(data["density_moments"], DENSITY)
    if "independent_closed_lip_rows" in data:
        values = []
        for lip in data["independent_closed_lip_rows"]:
            actual = finite_fields(lip, ROWS)
            if "worst_operator" in lip:
                address = lip["worst_operator"]
                actual["worst_operator"] = finite_fields(address,("alpha","material_x","material_psi")) if isinstance(address,dict) else address
            values.append(actual)
        row["independent_closed_lip_rows"] = values
    if "initial_angular_dependence_and_K" in data:
        row["initial_angular_dependence_and_K"] = [
            finite_fields(v,INITIAL) for v in data["initial_angular_dependence_and_K"]]
    return row


def domain_fields(data):
    limits = {}
    for name in DOMAIN:
        if name not in data:
            continue
        item = data[name]
        if item is None or isinstance(item, bool) or macro.finite(item):
            limits[name] = item
        elif isinstance(item, dict) and all(k in item for k in ("value","numerator","denominator")):
            limits[name] = {k:item[k] for k in ("value","numerator","denominator")}
    return limits


@lru_cache(maxsize=64)
def full_phase_stage(path, sha):
    data = macro.original.selected_fields(Path(path), {"history","actual","analytic_bounds"})
    fit = data.get("history") or {}
    item = actual_fields(data.get("actual") or {})
    if fit:
        item["full_phase_fit"] = finite_fields(fit, ("objective","all_static_and_phase_coefficients",
                  "angular_nodes","transverse_nodes","maximum_sampled_inverse_normal_chord"))
        item["full_phase_fit"]["trained_phase_count"] = len(fit.get("training_phases",[]))
        item["full_phase_fit"]["lips"] = [finite_fields(v,TRAIN) for v in fit.get("lips",[])]
    item["actual_endpoint_domain"] = domain_fields(data.get("analytic_bounds") or {})
    return item


def documents(value, note):
    records, docs = macro.documents(value, note)
    root = Path(value["command"][-1])
    for name, stage in records.get("finite_stage_conclusions", {}).items():
        stage["entire_periodic_lips_and_true_initial_metric"] = full_phase_stage(str(root/name), stage["original_report_sha256"])
    for name, item in records.get("frozen_macro_lip_fields", {}).items():
        raw = macro.original.selected_fields(root/name, {"evaluations"})
        by_level = {r["level"]:r for r in item.get("evaluations", []) if "level" in r}
        for redo in raw.get("evaluations", []):
            if redo.get("level") in by_level:
                by_level[redo["level"]].update(actual_fields(redo))
    for name, item in records.get("continuous_macro_lip_bounds", {}).items():
        item.update(domain_fields(macro.original.selected_fields(root/name, DOMAIN)))
    # Record the identical R851 theorem values once across the original
    # stages. Keep an exact label for each actual proof record with this word.
    statements = {}
    seen = {}
    def model_reference(data):
        canonical = json.dumps(data,sort_keys=True,allow_nan=False,separators=(",",":"))
        if canonical not in seen:
            key = "model-"+str(len(seen)+1)
            seen[canonical] = key
            statements[key] = data
        return {"same_full_model_statement":seen[canonical]}
    for stage in records.get("finite_stage_conclusions",{}).values():
        key = "entire_periodic_lips_and_true_initial_metric"
        actual = stage.get(key) or {}
        domain = actual.get("actual_endpoint_domain")
        if isinstance(domain,dict):
            stage[key] = {**actual,"actual_endpoint_domain":model_reference(domain)}
        old = stage.get("macro_sheets_and_both_lips") or {}
        prior = old.get("full_image_sufficient_bounds")
        if isinstance(prior,dict):
            stage["macro_sheets_and_both_lips"] = {**old,"full_image_sufficient_bounds":model_reference(prior)}
    if statements:
        records["R851_shared_finite_model_statements"] = statements
    summaries.compact_stage_and_refinement(records)
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--setup-conclusion", required=True)
    args = parser.parse_args()
    macro.original.runner.scientific_documents = documents
    macro.original.runner.publish = macro.original.identities.publish
    raise SystemExit(macro.original.runner.supervise(args.request,args.setup_conclusion))
