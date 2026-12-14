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


# Common driver formulas retain their caller-supplied dependencies.
def shared_domain(DOMAIN, density, select, record):
    result = density.domain_fields(record)
    result.update(select(record,DOMAIN))
    return result


def shared_chart_statistics(math, rows):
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
                if key in ("central_points","axis_uses","unavailable_primary",
                           "actual_height_chart_changes","unavailable_previous_at_change"):
                    entry["sum"] = entry.get("sum",0)+number
                if "least" not in entry or number<entry["least"][0]:
                    entry["least"] = [number,phase]
                if "greatest" not in entry or number>entry["greatest"][0]:
                    entry["greatest"] = [number,phase]
    return {"returned_phase_count":len(rows),"phase_extrema_and_counts":fields}


def shared_chart_blocks(chart_statistics, source):
    if "central_height_transport" not in source:
        return {}
    raw = source["central_height_transport"]
    if not isinstance(raw,dict):
        return {"central_height_transport":raw}
    return {"central_height_transport":{
        key:(chart_statistics(value) if key in ("outer_by_phase","inner_by_phase") else value)
        for key,value in raw.items()}}


def shared_full_width(width_statistics, source):
    key="full_width_curvature_transport"
    if key not in source:return {}
    raw=source[key]
    if not isinstance(raw,dict):return {key:raw}
    return {key:{k:width_statistics(v) if k in ("outer_by_phase","inner_by_phase") else v
                 for k,v in raw.items()}}


def shared_rotating_readout(select, source):
    if not isinstance(source,dict):return source
    result=select(source,("physical_matching_edge","physical_cauchy_width","coefficient_identity",
        "physical_phase_count","offset_count","outer_extent","actual_angular_nodes","actual_piece_radial_nodes",
        "analytic_radial_velocity_equals_radius","all_material_signed_positivity_verified",
        "all_principal_curvatures_verified","degree_one_and_complete_center_clearance_verified",
        "continuous_whole_reach_verified","error","requested_phases","position_derivative_definition"))
    for piece in ("0","1","2","3"):
        if piece not in source:continue
        item=source[piece]
        if not isinstance(item,dict):
            result[piece]=item
            continue
        facts=select(item,("maximum_normal_difference_from_original_tagged_sixjet",))
        for key,values in item.items():
            if not isinstance(values,dict):continue
            facts[key]=select(values,("signed_sites","nonpositive_sites","baseline_nonpositive",
                "baseline_failure_rotating_positive","baseline_positive_rotating_failure","minimum_raw",
                "minimum_normalized","minimum_offset_axis_radius","minimum_offset_center_distance",
                "minimum_word","negative_maximum_word","sites_with_offset_bound","sites_without_offset_bound",
                "strictly_positive_offset_bound_sites","minimum_offset_interpolation_lower_estimate"))
        result[piece]=facts
    return result


def shared_grouped(chart_statistics, rows, fields):
    if not isinstance(rows,list):
        return rows
    groups = {}
    for row in rows:
        key = tuple(row[field] for field in fields)
        groups.setdefault(key,[]).append({k:v for k,v in row.items() if k not in fields})
    return [{"side_and_end":dict(zip(fields,key)),"physical_statistics":chart_statistics(items)}
            for key,items in sorted(groups.items())]


def shared_collar_blocks(grouped, source):
    result = {}
    for key, grouping in (("true_cauchy_collars",("side",)),
                          ("cartesian_collar_against_prescribed_metric",("side","upper"))):
        if key in source:
            result[key] = grouped(source[key],grouping)
    return result


def shared_failure_blocks(reports):
    if not isinstance(reports,list):
        return reports
    groups = {}
    for row in reports:
        key = row["side"], row["message"]
        groups.setdefault(key,[]).append(row["phase"])
    return [{"side":key[0],"message":key[1],"count":len(phases),
             "first_phase":min(phases),"last_phase":max(phases)}
            for key,phases in sorted(groups.items())]


def shared_nonfinite_summary(fields):
    groups = {}
    for item in fields:
        path = item["path"]
        source = str(path[0]) if path else "(root)"
        group = groups.setdefault(source,{})
        kind = str(item["reported_ieee"])
        stats = group.setdefault(kind,{"count":0,"first_path":path})
        stats["count"] += 1
        stats["last_path"] = path
    return {"entry_count":len(fields),"fields_by_original_section_and_IEEE":groups}


def shared_harmonic_conclusions(select, source):
    if not isinstance(source,dict):
        return source
    summary=select(source,("regularity","physical_material_open_collar","evaluation_multiplier","error","requested_phase_count"))
    for name in ("outer","inner"):
        if name not in source:
            continue
        side=source[name]
        if not isinstance(side,dict):
            summary[name]=side
            continue
        result=select(side,("requested_phase_count","returned_phase_count","certified_continuous_annular_diffeomorphism_count","comparison_extrema"))
        if "failures" in side:
            failures=side["failures"]
            if isinstance(failures,list):
                grouped_errors={}
                for item in failures:
                    key=(item["type"],item["message"])
                    grouped_errors.setdefault(key,[]).append(item["phase"])
                result["failures"]=[{"type":key[0],"message":key[1],"affected_phases":len(phases),
                    "first_phase":min(phases),"last_phase":max(phases)} for key,phases in grouped_errors.items()]
            else:
                result["failures"]=failures
        summary[name]=result
    return summary


# Common driver formulas retain their caller-supplied dependencies.
def shared_width_statistics(math, rows):
    if not isinstance(rows,list):
        return rows
    columns={}
    def visit(value,path,phase):
        if isinstance(value,(list,dict)) and value:
            pairs=enumerate(value) if isinstance(value,list) else value.items()
            for key,entry in pairs:
                visit(entry,path+(key,),phase)
            return
        cell=columns.setdefault(path,{"present":0,"finite":0,"null":0})
        cell["present"]+=1
        if value is None:
            cell["null"]+=1
        elif isinstance(value,(int,float)) and math.isfinite(value):
            cell["finite"]+=1
            if "least" not in cell or value<cell["least"][0]:cell["least"]=[value,phase]
            if "greatest" not in cell or value>cell["greatest"][0]:cell["greatest"]=[value,phase]
            if path[-1] in ("points","angular_rays_with_sampled_C_sign_span","angular_ray_count"):
                cell["sum"]=cell.get("sum",0)+value
        else:
            examples=cell.setdefault("distinct_typed_values",[])
            if not any(type(v) is type(value) and v==value for v in examples):examples.append(value)
    for row in rows:
        for key,value in row.items():
            if key!="phase":visit(value,(key,),row["phase"])
    return {"returned_phase_count":len(rows),"typed_path_extrema":[
        {"path":list(path),**facts} for path,facts in columns.items()]}
