"""Both original physical jobs, screened and unscreened boundary responses, exact material lift and full terminal identities."""
import argparse
from hashlib import sha256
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
          "real_sleeve_ambient_transverse_curvature_upper","shape_marker_scope","analytic_full_skew_primitive_period_zero","real_core_uniform_positive_angular_second_form",
          "positive_hyperbolic_uniform_width_exists","certified_specific_physical_gc_width",
          "actual_gc_width","actual_matching_width","actual_gc_metric_gamma",
          "conditional_exact_transverse_radius_on_real_central_moment_domain","conditional_shape_scope",
          "conditional_macro_if_uniform_entire_collar_tangent_change_below_012",
          "continuous_tangent_change_below_012_certified"}
MEASURED = ("full_second_form","unpaid_normal_pairs","signed_normal_flow","physical_sections","positive_packet_period")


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
                if key in ("central_points","axis_uses","unavailable_primary",
                           "actual_height_chart_changes","unavailable_previous_at_change"):
                    entry["sum"] = entry.get("sum",0)+number
                if "least" not in entry or number<entry["least"][0]:
                    entry["least"] = [number,phase]
                if "greatest" not in entry or number>entry["greatest"][0]:
                    entry["greatest"] = [number,phase]
    return {"returned_phase_count":len(rows),"phase_extrema_and_counts":fields}


def chart_blocks(source):
    if "central_height_transport" not in source:
        return {}
    raw = source["central_height_transport"]
    if not isinstance(raw,dict):
        return {"central_height_transport":raw}
    return {"central_height_transport":{
        key:(chart_statistics(value) if key in ("outer_by_phase","inner_by_phase") else value)
        for key,value in raw.items()}}


def width_statistics(rows):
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


def full_width(source):
    key="full_width_curvature_transport"
    if key not in source:return {}
    raw=source[key]
    if not isinstance(raw,dict):return {key:raw}
    return {key:{k:width_statistics(v) if k in ("outer_by_phase","inner_by_phase") else v
                 for k,v in raw.items()}}


def rotating_readout(source):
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


def grouped(rows, fields):
    if not isinstance(rows,list):
        return rows
    groups = {}
    for row in rows:
        key = tuple(row[field] for field in fields)
        groups.setdefault(key,[]).append({k:v for k,v in row.items() if k not in fields})
    return [{"side_and_end":dict(zip(fields,key)),"physical_statistics":chart_statistics(items)}
            for key,items in sorted(groups.items())]


def collar_blocks(source):
    result = {}
    for key, grouping in (("true_cauchy_collars",("side",)),
                          ("cartesian_collar_against_prescribed_metric",("side","upper"))):
        if key in source:
            result[key] = grouped(source[key],grouping)
    return result


def failure_blocks(reports):
    if not isinstance(reports,list):
        return reports
    groups = {}
    for row in reports:
        key = row["side"], row["message"]
        groups.setdefault(key,[]).append(row["phase"])
    return [{"side":key[0],"message":key[1],"count":len(phases),
             "first_phase":min(phases),"last_phase":max(phases)}
            for key,phases in sorted(groups.items())]



def nonfinite_summary(fields):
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


def harmonic_conclusions(source):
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


def screened_readout(source):
    if not isinstance(source,dict):return source
    out=select(source,("radial_gauss_nodes","angular_periodic_nodes","trace_harmonic_degree","parameters","continuum_integral_certificate","scope","error","requested_phases"))
    for name in ("outer","inner"):
        if name not in source:continue
        side=source[name]
        if not isinstance(side,dict):
            out[name]=side;continue
        result=select(side,("requested_phase_count","physical_return_count","registered_return_count","initial_available","comparison_extrema"))
        if "errors" in side:
            errors=side["errors"]
            if isinstance(errors,list):
                mapping={}
                for e in errors:
                    sign=e.get("where"),e.get("type"),e.get("message")
                    mapping.setdefault(sign,[]).append(e["phase"])
                result["errors"]=[dict(where=k[0],type=k[1],message=k[2],count=len(ts),first_phase=min(ts),last_phase=max(ts)) for k,ts in mapping.items()]
            else:result["errors"]=errors
        out[name]=result
    return out

def screened_fit(fit):
    if not isinstance(fit,dict):return fit
    out={k:v for k,v in fit.items() if k!="complete_training_invariants"}
    samples=fit.get("complete_training_invariants")
    if isinstance(samples,list):
        for n in (0,1):
            out["side_"+str(n)]=width_statistics([r for r in samples if r["side"]==n])
    return out

def physical_files(value,note):
    source=density.macro.original
    out,files=source.identities.documents(value,note)
    root=Path(value["command"][-1]);stages={};meshes={}
    for p in sorted(root.rglob("stage-*-return.json")):
        identity=source.identities.identity(p,root)
        stages[identity["path"]]=source.finite_record(str(p),identity["sha256"])
    for p in sorted(root.rglob("closed-geometry-index.json")):
        identity=source.identities.identity(p,root)
        fields=source.selected_fields(p,{"meshes","point_sha256","complete_requested_meshes","completed_phases","phase_count","errors"})
        row={"original_index":identity}
        if "point_sha256" in fields:row["point"]=fields["point_sha256"]
        if "complete_requested_meshes" in fields:row["all_requested_meshes"]=fields["complete_requested_meshes"]
        if "meshes" in fields:row["files"]=[select(x,("phase","path","bytes","sha256","ply_bytes","ply_sha256")) for x in fields["meshes"]]
        row.update(select(fields,("completed_phases","phase_count","errors")))
        meshes[identity["path"]]=row
    if stages:out["finite_stage_conclusions"]=stages
    if meshes:out["returned_mesh_identities"]=meshes
    branches={}
    for label,loc in (("positive-endpoint-domain",root),("original-moment-domain",root/"original-moment-domain")):
        p=loc/"summary.json"
        if p.is_file():branches[label]={"summary":source.identities.identity(p,root)}
    paired=root/"both-physical-inputs.json"
    if paired.is_file():
        reports=json.loads(paired.read_bytes())
        for label in reports:branches.setdefault(label,{}).update(reports[label])
        out["both_original_physical_workers_file"]=source.identities.identity(paired,root)
    pid=value.get("child_pid")
    if pid:
        process=Path("/proc")/str(pid)
        try:children=(process/"task"/str(pid)/"children").read_text().split()
        except OSError:children=[]
        for child in children:
            try:
                args=(Path("/proc")/child/"cmdline").read_bytes().decode().split("\x00")
                if "--physical-input" not in args:continue
                label=args[args.index("--physical-input")+1]
                if label in ("positive-endpoint-domain","original-moment-domain"):
                    branches.setdefault(label,{})["observed_live_pid"]=int(child)
            except (OSError,ValueError,IndexError,UnicodeError):pass
    if branches:out["original_physical_input_workers"]=branches
    return out,files


def reduced_comparison(source):
    if not isinstance(source,dict):
        return source
    result=select(source,("success","level","phase_count","errors","exception","available","physical_base_resolution","material_evaluation_multiplier","sampled_sixjet_sha256","actual_stencil_step","maximum_gram","maximum_curvature","maximum_normal_chord","minimum_area","maximum_own_initial_metric","actual_five_sections","physical_sections","same_cartesian_initial_sixjet_maximum_difference","position_difference_to_frozen","sixjet_difference_to_frozen","maximum_initial_Gram_difference","complete_sixjet_sha256","independent_closed_lip_rows","density_moments","full_second_form","unpaid_normal_pairs","signed_normal_flow","positive_packet_period","initial_angular_dependence_and_K","minimum_observed_endpoint_matrix_singular","maximum_endpoint_quadrature_residual","hard_transverse_metric_relative","actual_pieces","consistent_prefix_and_stencil","positive_endpoint_domain","harmonic_two_rim_registration"))
    result.update(chart_blocks(source));result.update(full_width(source));result.update(collar_blocks(source))
    if "shared_world_rotating_flow" in source:result["shared_world_rotating_flow"]=rotating_readout(source["shared_world_rotating_flow"])
    if "nonfinite_numerical_fields" in source:result["nonfinite_numerical_fields"]=nonfinite_summary(source["nonfinite_numerical_fields"])
    if "screened_physical_response" in source:result["screened_physical_response"]=screened_readout(source["screened_physical_response"])
    if "harmonic_two_rim_registration" in result:
        result["harmonic_two_rim_registration"]=harmonic_conclusions(result["harmonic_two_rim_registration"])
    return result

@lru_cache(maxsize=64)
def collect_stage(path, sha):
    raw = density.macro.original.selected_fields(Path(path),{"actual","history","analytic_bounds","returned_gc_periods","failed_gc_periods","nonfinite_numerical_fields","error","separate_actual_prefix_and_collars","independent_two_rim_registration","independent_screened_response","independent_positive_endpoint_domain"})
    result = dict(density.full_phase_stage(path,sha))
    if "independent_screened_response" in raw:result["independent_screened_response"]=screened_readout(raw["independent_screened_response"])
    if "independent_positive_endpoint_domain" in raw:result["independent_positive_endpoint_domain"]=raw["independent_positive_endpoint_domain"]
    if "independent_two_rim_registration" in raw:
        result["independent_two_rim_registration"]=harmonic_conclusions(raw["independent_two_rim_registration"])
    if "separate_actual_prefix_and_collars" in raw:
        result["consistent_prefix_and_stencil"] = raw["separate_actual_prefix_and_collars"]
    if isinstance(raw.get("error"),list):
        result["original_exceptions"] = [select(e,("where","type","message")) for e in raw["error"]]
    if isinstance(raw.get("nonfinite_numerical_fields"),list):
        result["nonfinite_numerical_fields"] = nonfinite_summary(raw["nonfinite_numerical_fields"])
    if "returned_gc_periods" in raw:
        result["returned_gc_periods"] = grouped(raw["returned_gc_periods"],("side",))
    if "failed_gc_periods" in raw:
        result["failed_gc_periods"] = failure_blocks(raw["failed_gc_periods"])
    actual = raw.get("actual")
    if isinstance(actual,dict):
        result.update(select(actual,MEASURED))
        if "screened_physical_response" in actual:
            energy=screened_readout(actual["screened_physical_response"])
            if "independent_screened_response" in result and energy==result["independent_screened_response"]:
                result["actual_screened_response_uses_independent_result"]=True
            else:result["actual_screened_response"]=energy
        if "harmonic_two_rim_registration" in actual:
            registered=harmonic_conclusions(actual["harmonic_two_rim_registration"])
            if "independent_two_rim_registration" in result and registered==result["independent_two_rim_registration"]:
                result["actual_harmonic_registration_uses_independent_result"]=True
            else:
                result["actual_harmonic_two_rim_registration"]=registered
        result.update(chart_blocks(actual))
        result.update(collar_blocks(actual))
        result.update(full_width(actual))
        if "shared_world_rotating_flow" in actual:
            result["shared_world_rotating_flow"]=rotating_readout(actual["shared_world_rotating_flow"])
        if "density_moments" in result and isinstance(actual.get("density_moments"),dict):
            result["density_moments"]={**result["density_moments"],**select(actual["density_moments"],("maximum_inverse_arclength_residual","sleeve_length","central_length",
                         "observed_variable_yaw_interval","allowed_variable_yaw_interval",
                         "analytic_allocated_length_interval","analytic_allocated_second_component_interval",
                         "residual_mass_interval","minimum_remaining_six_waypoint_hull_scaled_margin",
                         "observed_exact_five_arc_allocated_length_interval","maximum_exact_reserved_lateral_vector_component",
                         "maximum_variable_waypoint_yaw_deflection"))}
    fit = raw.get("history")
    if isinstance(fit,dict) and "full_phase_fit" in result:
        measured = dict(result["full_phase_fit"])
        if "screened_physical_shape" in fit:measured["screened_physical_shape"]=screened_fit(fit["screened_physical_shape"])
        measured.update(select(fit,("unpaid_normal_pairs","shared_rotating_field")))
        if isinstance(fit.get("lips"),list):
            measured["lips"] = [{**old,**select(source,("full_second_form","finite_entropy_recovery_angles","fixed_preallocation_factor","minimum_normalized_sampled_signed_flow","minimum_normalized_sampled_signed_flow_unit_weight","optimized_primary_ambient_flow_weight"))}
                                for old,source in zip(measured.get("lips",[]),fit["lips"])]
            for target,source in zip(measured["lips"],fit["lips"]):
                key = "three_chart_transport_training_by_phase"
                if key in source:
                    target[key] = chart_statistics(source[key])
                key="full_width_transport_by_phase"
                if key in source:target[key]=width_statistics(source[key])
                target.update(select(source,("minimum_six_waypoint_hull_scaled_margin","actual_five_arc_reservation_length_range")))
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
        records["R881_shared_finite_model_statements"] = statements

    for name, row in records.get("frozen_macro_lip_fields",{}).items():
        original = density.macro.original.selected_fields(root/name,{"evaluations"})
        ids = {v["level"]:v for v in row.get("evaluations",[]) if "level" in v}
        for sample in original.get("evaluations",[]):
            if sample.get("level") in ids:
                ids[sample["level"]].update(density.actual_fields(sample))
                for key in ("consistent_prefix_and_stencil","separate_actual_prefix_and_collars",
                            "actual_stencil_step"):
                    if key in sample:ids[sample["level"]][key]=sample[key]
                if "screened_physical_response" in sample:ids[sample["level"]]["screened_physical_response"]=screened_readout(sample["screened_physical_response"])
                for key in ("positive_endpoint_domain","errors"):
                    if key in sample:ids[sample["level"]][key]=sample[key]
                for key in ("fixed_physical_base_material_evaluation","original_complete_rediscretization"):
                    if key in sample:ids[sample["level"]][key]=reduced_comparison(sample[key])
                for key in ("harmonic_two_rim_registration","independent_two_rim_registration"):
                    if key in sample:ids[sample["level"]][key]=harmonic_conclusions(sample[key])
                if isinstance(sample.get("nonfinite_numerical_fields"),list):
                    ids[sample["level"]]["nonfinite_numerical_fields"] = nonfinite_summary(sample["nonfinite_numerical_fields"])
                ids[sample["level"]].update(select(sample,MEASURED))
                ids[sample["level"]].update(chart_blocks(sample))
                ids[sample["level"]].update(collar_blocks(sample))
                ids[sample["level"]].update(full_width(sample))
                if "shared_world_rotating_flow" in sample:
                    ids[sample["level"]]["shared_world_rotating_flow"]=rotating_readout(sample["shared_world_rotating_flow"])
                stored=ids[sample["level"]].get("density_moments")
                if isinstance(stored,dict) and isinstance(sample.get("density_moments"),dict):
                    stored.update(select(sample["density_moments"],("maximum_inverse_arclength_residual","sleeve_length","central_length",
                         "observed_variable_yaw_interval","allowed_variable_yaw_interval",
                         "analytic_allocated_length_interval","analytic_allocated_second_component_interval",
                         "residual_mass_interval","minimum_remaining_six_waypoint_hull_scaled_margin",
                         "observed_exact_five_arc_allocated_length_interval","maximum_exact_reserved_lateral_vector_component",
                         "maximum_variable_waypoint_yaw_deflection")))
    for name, row in records.get("continuous_macro_lip_bounds",{}).items():
        raw = density.macro.original.selected_fields(root/name,DOMAIN | density.DOMAIN)
        row.update(domain(raw))
    flow_files={}
    for path in sorted(root.rglob("shared-world-flow-terminal.json")):
        data=path.read_bytes()
        try:
            raw=json.loads(data)
        except (ValueError,UnicodeError):
            continue
        key=path.relative_to(root).as_posix()
        rec=dict(bytes=len(data),sha256=sha256(data).hexdigest())
        if value.get("terminal"):
            rec["physical_conclusions"]=rotating_readout(raw)
        elif "error" in raw:
            rec["error"]=raw["error"]
        else:
            rec["returned_phases"]=raw.get("physical_phase_count")
            rec["signed_offset_count"]=raw.get("offset_count")
        flow_files[key]=rec
    if flow_files:records["R881_final_shared_world_flow"]=flow_files
    registration_files={}
    for path in sorted(root.rglob("harmonic-two-rim-terminal.json")):
        digest=sha256()
        size=0
        with path.open("rb") as stream:
            for block in iter(lambda:stream.read(65536),b""):
                digest.update(block)
                size+=len(block)
        key=path.relative_to(root).as_posix()
        item={"bytes":size,"sha256":digest.hexdigest()}
        selected=density.macro.original.selected_fields(path,{"outer","inner","error","requested_phase_count","evaluation_multiplier","physical_material_open_collar"})
        item["necessary_conclusions"]=harmonic_conclusions(selected)
        registration_files[key]=item
    if registration_files:records["two_rim_terminal_identities_and_conclusions"]=registration_files
    extra={}
    ident=density.macro.original.identities.identity
    for pattern in ("screened-two-rim-terminal.json","positive-endpoint-domain-terminal.json"):
        for path in sorted(root.rglob(pattern)):
            ref=ident(path,root)
            if pattern.startswith("screened"):
                keep={"outer","inner","radial_gauss_nodes","angular_periodic_nodes","trace_harmonic_degree","parameters",
                       "continuum_integral_certificate","scope","error","requested_phases"}
                summary=screened_readout(density.macro.original.selected_fields(path,keep))
            else:
                keep={"outer","inner","donor_material_bound","locus","whole_continuous_phase_horizontal_bound","allocated_transverse_radius","central_length","permitted_theta_interval","uniform_base_if_p_at_least_point72_and_theta_at_most_point04_and_length_at_least_point908","error","requested_phases"}
                summary=density.macro.original.selected_fields(path,keep)
            extra[ref["path"]]={"original":ref,"necessary_conclusions":summary}
    if extra:records["screened_and_endpoint_terminals"]=extra
    if not value.get("terminal"):
        # A full physical-stage file is still bound by its original SHA. The
        # public live record retains headline outcomes through all 18 stages.
        short = {}
        for name, stage in records.get("finite_stage_conclusions",{}).items():
            data = stage.get("entire_periodic_lips_and_true_initial_metric",{})
            row = {}
            partitions = data.get("physical_sections",{}).get("maxima",[])
            if len(partitions)==2 and all(len(side)==5 for side in partitions):
                row["five_section_actual_Gram_by_lip"] = [[section[0] for section in side] for side in partitions]
            for lip, rec in data.get("central_height_transport",{}).items():
                if isinstance(rec,dict) and "phase_extrema_and_counts" in rec:
                    values = rec["phase_extrema_and_counts"]
                    row[lip] = {key:values[key] for key in
                        ("unavailable_primary","minimum_signed_squared_chart_margin",
                         "maximum_normalized_actual_angular_vector_error") if key in values}
            flow_result=data.get("shared_world_rotating_flow")
            if isinstance(flow_result,dict):
                row["rotating_flow_by_piece"]=[
                    {key:(val.get("value") if isinstance(val,dict) else val) for key,val in
                     select(flow_result.get(piece,{}).get("whole_piece",{}),("minimum_normalized",
                        "nonpositive_sites","baseline_failure_rotating_positive")).items()}
                    for piece in ("0","1","2","3")]
            if "failed_gc_periods" in data:
                row["failed_cauchy_periods"] = data["failed_gc_periods"]
            packet=data.get("positive_packet_period")
            if isinstance(packet,dict):
                row.update(select(packet,("maximum_real_full_skew_primitive_period_norm","calibration_minimum_singular","real_gc_width")))
            isolated=data.get("consistent_prefix_and_stencil")
            if isinstance(isolated,dict):
                prefix=isolated.get("donor_and_stencil",{})
                row["actual_C2_core_and_cubic_reference"]={key:entry.get("value") for key,entry in
                     prefix.get("maximum_by_metric",{}).items()}
                row["true_Cauchy_and_matching_Gram"]=[{key:record.get("value") for key,record in
                     side.get("actual_frozen_Gram_by_section",{}).items()} for side in isolated.get("true_sleeves",[])]
            if "independent_two_rim_registration" in data:
                result=data["independent_two_rim_registration"]
                if isinstance(result,dict):
                    row["two_marked_lips"]={p:select(item,("requested_phase_count","returned_phase_count",
                        "certified_continuous_annular_diffeomorphism_count","failures")) for p,item in result.items()
                        if p in ("inner","outer") and isinstance(item,dict)}
                    for p in row["two_marked_lips"]:
                        item=result[p]
                        if isinstance(item.get("comparison_extrema"),dict):
                            row["two_marked_lips"][p]["extrema"]=select(item["comparison_extrema"],(
                              "full_collocation_gram_before_registration","full_collocation_gram_after_registration",
                              "minimum_material_jacobian","relative_period_error","physical_core_lip_seam_sixjet"))
                else:row["two_marked_lips"]=result
            if "independent_screened_response" in data:
                measured=data["independent_screened_response"]
                if isinstance(measured,dict):
                    row["screened_energy_counts"]={p:select(x,("requested_phase_count","physical_return_count","registered_return_count")) for p,x in measured.items() if p in ("outer","inner") and isinstance(x,dict)}
                else:row["screened_energy_counts"]=measured
            if row:
                short[name] = row
        if short:
            records["current_five_sections_cauchy_development_and_positive_packet"] = density.summaries.table(short)
    for name,row in records.get("continuous_macro_lip_bounds",{}).items():
        raw = density.macro.original.selected_fields(root/name,{"material_relabeling_scope","achieved_three_Gram_verified","achieved_whole_reach_verified","scope","represented_spatial_primitive_period_closed_by_declared_correction","continuous_finite_core_reach_lower","full_shell_reach","full_isometry","exact_transverse_curvature_bound_for_final_interpolated_surface","positive_angular_second_form_on_this_entire_finite_surface_verified","original_continuous_R873_reference"})
        if isinstance(raw.get("original_continuous_R873_reference"),dict):
            raw["original_continuous_R873_reference"]=domain(raw["original_continuous_R873_reference"])
        row.update(raw)
    density.summaries.compact_stage_and_refinement(records)
    return (records if value.get("terminal") else receipt.durable_measurements(records)),generated


original_durable=receipt.durable_measurements

def compact_durable(records):
    kept=original_durable(records)
    inv=kept.get("runner_output_inventory")
    if isinstance(inv,dict):kept["runner_output_inventory"]={k:v for k,v in inv.items() if k!="files"}
    for key in ("R881_shared_finite_model_statements","current_five_sections_cauchy_development_and_positive_packet"):
        kept.pop(key,None)
    for group,selectkeys in (
        ("four_piece_physical_torus",("original","point","finite_measurements","all_phase_measurements_returned")),
        ("continuous_macro_lip_bounds",("original","actual_continuous_reach_verified","full_shell_reach","full_isometry")),
        ("R881_final_shared_world_flow",("bytes","sha256","error","returned_phases","signed_offset_count")),
        ("frozen_macro_lip_fields",("original","family","fixed_inverse_metric","frozen_words","point","evaluations"))):
        if group in kept:
            kept[group]={k:select(v,selectkeys) if isinstance(v,dict) else v for k,v in kept[group].items()}
    for label in ("two_rim_terminal_identities_and_conclusions","screened_and_endpoint_terminals"):
        if label not in kept:continue
        values={}
        for k,v in kept[label].items():
            item=select(v,("bytes","sha256","original"))
            src=v.get("necessary_conclusions")
            if isinstance(src,dict):
                facts=select(src,("error","requested_phases","requested_phase_count","whole_continuous_phase_horizontal_bound","allocated_transverse_radius"))
                for piece in ("outer","inner"):
                    if not isinstance(src.get(piece),dict):continue
                    row=src[piece]
                    facts[piece]=select(row,("requested_phase_count","returned_phase_count",
                      "certified_continuous_annular_diffeomorphism_count","physical_return_count","registered_return_count","initial_available",
                      "requested_phases","returned_phases","all_finite_moments_returned","whole_angular_point72_count"))
                    if isinstance(row.get("comparison_extrema"),dict):
                        facts[piece]["comparison_extrema"]=select(row["comparison_extrema"],("full_collocation_gram_before_registration",
                            "full_collocation_gram_after_registration","minimum_material_jacobian","physical_actual_relative_area_change",
                            "registered_actual_relative_area_change","physical_zero_screening_derivative_change",
                            "registered_zero_screening_derivative_change","canonical_product_change_after_registration"))
                item["necessary_conclusions"]=facts
            elif "necessary_conclusions" in v:item["necessary_conclusions"]=src
            values[k]=item
        kept[label]=values
    return kept

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    runner = density.macro.original.runner
    density.macro.original.documents=physical_files
    receipt.durable_measurements=compact_durable
    receipt.install(runner,density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
