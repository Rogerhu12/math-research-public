"""Record the actual frozen static cell, its moving-world transport and closed torus."""
import argparse
from functools import lru_cache
from pathlib import Path

import observe_macro_lip_torus_conclusions as macro


STATIC_KEYS = ("piece", "maximum_relative_static_operator", "maximum_mixed_difference",
               "maximum_angular_difference", "maximum_hard_transverse_difference",
               "material_x", "material_psi", "sufficient_true_phase_bound_if_uniform")
TRAIN_KEYS = ("side", "delta_mixed", "delta_angular", "static_relative_operator",
              "worst_physical_l", "worst_material_psi", "true_vector_exit_residual",
              "endpoint_matrix_minimum_singular", "maximum_three_d_root")
TRANSPORT = ("piece", "alpha", "maximum_position_rigid_transfer_error",
             "maximum_sixjet_rigid_transfer_error")
WORLD = ("hard_transverse_metric_relative", "maximum_endpoint_quadrature_residual",
         "minimum_observed_endpoint_matrix_singular")
DOMAIN = {"certified_uniform_simple_endpoint_domain", "uniform_input_bound", "root_ball",
          "uniform_displacement_bound", "D_upper", "grip_lower", "held_lower",
          "grip_ratio_lower", "held_ratio_lower", "grip_target_on_entire_closed_image",
          "held_target_on_entire_closed_image", "reflection_allowed_strict_shape_if_embedded",
          "actual_continuous_reach_verified"}


def finite_fields(record, keys):
    return {k: record[k] for k in keys if k in record and
            (macro.finite(record[k]) or record[k] is None)}


def actual_fields(row):
    fields = finite_fields(row, WORLD)
    fields["independently_evaluated_static_lips"] = [
        finite_fields(v, STATIC_KEYS) for v in row.get("independently_evaluated_static_lips", [])]
    fields["whole_static_cell_rigid_transfer"] = [
        finite_fields(v, TRANSPORT) for v in row.get("whole_static_cell_rigid_transfer", [])]
    return fields


def domain_fields(data):
    limits = {}
    for name in DOMAIN:
        if name not in data:
            continue
        item = data[name]
        if item is None or isinstance(item, bool):
            limits[name] = item
        elif isinstance(item, dict) and all(k in item for k in ("value","numerator","denominator")):
            limits[name] = {k:item[k] for k in ("value","numerator","denominator")}
    return limits


@lru_cache(maxsize=64)
def cell_stage(path, sha):
    data = macro.original.selected_fields(Path(path), {"history","actual","analytic_bounds"})
    fit = data.get("history") or {}
    item = actual_fields(data.get("actual") or {})
    if fit:
        item["static_fit"] = finite_fields(fit, ("objective","all_static_coefficients","static_peak",
            "sufficient_full_phase_gram_bound","necessary_one_cell_from_required_tolerance",
            "static_complete_inverse_chord"))
        item["static_fit"]["lips"] = [finite_fields(v, TRAIN_KEYS) for v in fit.get("lips", [])]
    item["actual_endpoint_domain"] = domain_fields(data.get("analytic_bounds") or {})
    return item


def documents(value, note):
    records, docs = macro.documents(value, note)
    root = Path(value["command"][-1])
    for name, stage in records.get("finite_stage_conclusions", {}).items():
        stage["static_metric_and_world_transfer"] = cell_stage(str(root/name), stage["original_report_sha256"])
    for name, item in records.get("frozen_macro_lip_fields", {}).items():
        raw = macro.original.selected_fields(root/name, {"evaluations"})
        by_level = {r["level"]:r for r in item.get("evaluations", []) if "level" in r}
        for redo in raw.get("evaluations", []):
            if redo.get("level") in by_level:
                by_level[redo["level"]].update(actual_fields(redo))
    for name, item in records.get("continuous_macro_lip_bounds", {}).items():
        item.update(domain_fields(macro.original.selected_fields(root/name, DOMAIN)))
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--setup-conclusion", required=True)
    args = parser.parse_args()
    macro.original.runner.scientific_documents = documents
    macro.original.runner.publish = macro.original.identities.publish
    raise SystemExit(macro.original.runner.supervise(args.request,args.setup_conclusion))
