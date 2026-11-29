"""Observe the R872 physical rotating Gram forcing, full shape, two hard end data, frozen fields and whole meshes."""
import argparse
from functools import lru_cache
import json
import math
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
          "actual_mixed_and_longitudinal_second_form_verified",
          "signed_flow_core_positive_if_lambda_16","actual_feedback_sleeve_length",
          "actual_central_length","real_sleeve_mixed_exact","real_complete_sleeve_relative_gram_upper",
          "real_central_relative_gram_upper","actual_to_reference_pointwise_upper",
          "reference_final_source_longitude_bound","reference_source_latitude_upper_proved",
          "full_final_source_latitude_upper_proved","full_final_source_longitude_bound",
          "real_sleeve_ode_outputs","real_sleeve_all_principal_curvatures_upper",
          "real_sleeve_ambient_transverse_curvature_upper","shape_marker_scope","canonical_continuum_density_model","global_transverse_threshold_for_this_fitted_word_verified"}
MEASURED = ("full_second_form","unpaid_normal_pairs","signed_normal_flow","physical_sections")


def select(record, keys):
    return {key:record[key] for key in keys if key in record}


def domain(record):
    result = density.domain_fields(record)
    result.update(select(record,DOMAIN))
    return result


def chart_statistics(rows):
    if not isinstance(rows,list):
        return rows
    fields = {}
    for row in rows:
        phase = row["phase"]
        for key, item in row.items():
            if key=="phase":
                continue
            entries = enumerate(item) if isinstance(item,list) else ((None,item),)
            for index, number in entries:
                name = key if index is None else key+"["+str(index)+"]"
                entry = fields.setdefault(name,{"present":0,"null":0,"finite":0})
                entry["present"] += 1
                if number is None:
                    entry["null"] += 1
                    continue
                if not isinstance(number,(int,float)) or not math.isfinite(number):
                    continue
                entry["finite"] += 1
                if key in ("central_point_count","central_points","axis_uses","unavailable_primary",
                           "actual_height_chart_changes","unavailable_previous_at_change"):
                    entry["sum"] = entry.get("sum",0)+number
                if "least" not in entry or number<entry["least"][0]:
                    entry["least"] = [number,phase]
                if "greatest" not in entry or number>entry["greatest"][0]:
                    entry["greatest"] = [number,phase]
    return {"returned_phase_count":len(rows),"phase_extrema_and_counts":fields}


def chart_blocks(source):
    if "rotating_gram_transport" not in source:
        return {}
    raw = source["rotating_gram_transport"]
    if not isinstance(raw,dict):
        return {"rotating_gram_transport":raw}
    return {"rotating_gram_transport":{
        key:(chart_statistics(value) if key in ("outer_by_phase","inner_by_phase") else value)
        for key,value in raw.items()}}


@lru_cache(maxsize=64)
def collect_stage(path, sha):
    raw = density.macro.original.selected_fields(Path(path),{"actual","history","analytic_bounds"})
    result = dict(density.full_phase_stage(path,sha))
    actual = raw.get("actual")
    if isinstance(actual,dict):
        result.update(select(actual,MEASURED))
        result.update(chart_blocks(actual))
        if "density_moments" in result and isinstance(actual.get("density_moments"),dict):
            result["density_moments"]={**result["density_moments"],**select(actual["density_moments"],("maximum_inverse_arclength_residual","sleeve_length","central_length",
                         "observed_variable_yaw_interval","allowed_variable_yaw_interval",
                         "analytic_allocated_length_interval","analytic_allocated_second_component_interval",
                         "residual_mass_interval","maximum_nodal_ideal_trace_speed_over_allocated_density"))}
    fit = raw.get("history")
    if isinstance(fit,dict) and "full_phase_fit" in result:
        measured = dict(result["full_phase_fit"])
        measured.update(select(fit,("unpaid_normal_pairs",)))
        if isinstance(fit.get("lips"),list):
            measured["lips"] = [{**old,**select(source,("full_second_form","finite_entropy_recovery_angles","fixed_preallocation_factor","minimum_normalized_sampled_signed_flow","minimum_normalized_sampled_signed_flow_unit_weight","optimized_primary_ambient_flow_weight"))}
                                for old,source in zip(measured.get("lips",[]),fit["lips"])]
            for target,source in zip(measured["lips"],fit["lips"]):
                key = "rotating_gram_training_by_phase"
                if key in source:
                    target[key] = chart_statistics(source[key])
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
        records["R872_shared_finite_model_statements"] = statements

    for name, row in records.get("frozen_macro_lip_fields",{}).items():
        original = density.macro.original.selected_fields(root/name,{"evaluations"})
        ids = {v["level"]:v for v in row.get("evaluations",[]) if "level" in v}
        for sample in original.get("evaluations",[]):
            if sample.get("level") in ids:
                ids[sample["level"]].update(density.actual_fields(sample))
                ids[sample["level"]].update(select(sample,(*MEASURED,"independent_radial_representations","actual_fixed_angular_step")))
                ids[sample["level"]].update(chart_blocks(sample))
                stored=ids[sample["level"]].get("density_moments")
                if isinstance(stored,dict) and isinstance(sample.get("density_moments"),dict):
                    stored.update(select(sample["density_moments"],("maximum_inverse_arclength_residual","sleeve_length","central_length",
                         "observed_variable_yaw_interval","allowed_variable_yaw_interval",
                         "analytic_allocated_length_interval","analytic_allocated_second_component_interval",
                         "residual_mass_interval","maximum_nodal_ideal_trace_speed_over_allocated_density")))
    for name, row in records.get("continuous_macro_lip_bounds",{}).items():
        raw = density.macro.original.selected_fields(root/name,DOMAIN | density.DOMAIN)
        row.update(domain(raw))
    if not value.get("terminal"):
        # A full physical-stage file is still bound by its original SHA. The
        # public live record retains headline outcomes through all 18 stages.
        short = {}
        for name, stage in records.get("finite_stage_conclusions",{}).items():
            data = stage.get("entire_periodic_lips_and_true_initial_metric",{})
            row = {}
            partitions = data.get("physical_sections",{}).get("maxima",[])
            if len(partitions)==2 and all(len(side)==3 for side in partitions):
                row["three_section_actual_Gram_by_lip"] = [[section[0] for section in side] for side in partitions]
            for lip, rec in data.get("rotating_gram_transport",{}).items():
                if isinstance(rec,dict) and "phase_extrema_and_counts" in rec:
                    values = rec["phase_extrema_and_counts"]
                    row[lip] = {key:values[key] for key in
                        ("maximum_true_nonunit_relative_gram","least_initial_transverse_width",
                         "maximum_represented_meridian_ambient_curvature","maximum_source_norm",
                         "maximum_left_right_quadrature_defect[0]","maximum_left_right_quadrature_defect[1]") if key in values}
            if row:
                short[name] = row
        if short:
            records["current_physical_sections_and_rotating_gram"] = density.summaries.table(short)
    density.summaries.compact_stage_and_refinement(records)
    return (records if value.get("terminal") else receipt.durable_measurements(records)),generated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    runner = density.macro.original.runner
    receipt.install(runner,density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
