"""Publish original finite four-piece torus conclusions with matching whole identities."""
import argparse
from functools import lru_cache
import math
from pathlib import Path

import observe_longitude_stage_conclusions as original


def finite(x):
    return isinstance(x,(float,int)) and not isinstance(x,bool) and math.isfinite(x)


@lru_cache(maxsize=64)
def stage(name, sha):
    data=original.selected_fields(Path(name))
    values={}
    for key,item in data.get("extrema",{}).items():
        if finite(item):
            values[key]={"value":item}
        elif isinstance(item,list) and item and finite(item[0]):
            values[key]={"value":item[0]}
            if len(item)>1 and finite(item[1]):
                values[key]["phase"]=item[1]
        elif isinstance(item,dict) and finite(item.get("value")):
            values[key]={k:item[k] for k in ("value","phase") if k in item}
    error=data.get("error")
    if isinstance(error,list):
        error=error[0] if error else None
    exc={}
    if isinstance(error,dict):
        exc={k:error[k] for k in ("type","where","knot","last_started_knot","returned_knots") if k in error}
        first=str(error.get("message","")).splitlines()
        if first:
            exc["first_line"]=first[0][:320]
    return values,exc


BOUND_KEYS={"D_upper","grip_lower","held_lower","held_ratio_lower","grip_ratio_lower",
            "uniform_lip_displacement_bound","initial_lip_displacement_bound",
            "radius_clock_in_proved_domain","held_target_on_entire_closed_image",
            "grip_target_on_entire_closed_image","reflection_allowed_strict_shape_if_embedded",
            "actual_continuous_reach_verified","lower_core_layout","full_lip_guide_envelope_radius","error"}


def continuous(data):
    result={}
    for key in BOUND_KEYS:
        value=data.get(key)
        if key in ("lower_core_layout","full_lip_guide_envelope_radius") and isinstance(value,(str,float,int)):
            result[key]=value
        elif isinstance(value,bool):
            result[key]=value
        elif isinstance(value,dict) and all(k in value for k in ("value","numerator","denominator")):
            result[key]={k:value[k] for k in ("value","numerator","denominator")}
        elif key=="error" and isinstance(value,dict):
            result["error_type"]=value.get("type")
            result["first_line"]=str(value.get("message","")).splitlines()[:1]
    return result


def chord_lengths(items):
    if not isinstance(items,(tuple,list)):
        return []
    keys=("piece","angular_nodes","radial_gauss_nodes","maximum_required_minus_initial_path","psi",
          "required_world_chord","actual_initial_path_quadrature","minimum_initial_path_to_required_ratio")
    return [{k:item[k] for k in keys if k in item and (finite(item[k]) or k=="piece")}
            for item in items if isinstance(item,dict)]


def piece_values(pieces):
    return {k:{s:v[s] for s in ("maximum_gram","maximum_curvature","minimum_relative_area")
               if finite(v.get(s))} for k,v in pieces.items() if isinstance(v,dict)}


@lru_cache(maxsize=64)
def piece_stage(name,sha):
    data=original.selected_fields(Path(name),{"actual","analytic_bounds","history"})
    actual=data.get("actual") or {}
    history=data.get("history") or []
    last=history[-1] if isinstance(history,list) and history else history
    result={"pieces":piece_values(actual.get("pieces",{}))}
    result["actual_closed_cross_time_lip_lengths"]=chord_lengths(actual.get("required_cross_time_lip_lengths"))
    sufficient=continuous(data.get("analytic_bounds") or {})
    if sufficient:
        result["full_image_sufficient_bounds"]=sufficient
    if isinstance(last,dict):
        keys=("maximum_actual_G0","maximum_lip_curvature","minimum_relative_area",
              "maximum_complete_sample_inverse_chord","maximum_measured_lip_correction",
              "final_old_core_peak_to_sampled_lips","maximum_true_chord_minus_initial_lip_quadrature")
        result["last_fitting_conclusions"]={k:last[k] for k in keys if finite(last.get(k))}
    return result


def documents(value,note):
    records,docs=original.documents(value,note)
    root=Path(value["command"][-1])
    for name,row in records.get("finite_stage_conclusions",{}).items():
        vals,exc=stage(str(root/name),row["original_report_sha256"])
        if vals:
            row["actual_finite_extrema"]=vals
        if exc:
            row["failure"]=exc
        row["macro_sheets_and_both_lips"]=piece_stage(str(root/name),row["original_report_sha256"])
    shells={}
    for name,mesh in records.get("returned_mesh_identities",{}).items():
        keep={"topology","initial_mesh_diameter","grip_open_sample_diameter_lower_over_D0_mesh",
              "open_grip_patch","material_witness","phase_count","all_phase_measurements_returned",
              "finite_extrema","four_piece_extrema","finite_shape_distance_witness","finite_held_witness"}
        fields=original.selected_fields(root/name,keep)
        bounds=fields.pop("finite_extrema",{})
        pick={}
        for key,pair in bounds.items():
            extreme="min" if key in ("minimum_relative_area","area_density_min") else "max"
            if isinstance(pair,dict) and finite(pair.get(extreme)):
                pick[key]={"value":pair[extreme],"phase":pair.get(extreme+"_phase")}
        topo=fields.get("topology",{})
        fields["topology"]={k:topo[k] for k in ("vertices","edges","triangles","components","euler",
            "edges_without_two_incident_faces","edges_with_inconsistent_face_orientation",
            "faces_le_i32_sha256") if k in topo}
        shells[name]={"original":mesh["original_index"],"point":mesh["point"],
                      "finite_measurements":pick,**fields}
    if shells:
        records["four_piece_physical_torus"]=shells
    refined={}
    for path in sorted(root.rglob("fixed-field-refinement.json")):
        item=original.selected_fields(path,{"family","point","frozen_words","fixed_inverse_metric","evaluations"})
        levels=[]
        for row in item.pop("evaluations",[]):
            keep=("level","success","phase_count","sampled_sixjet_sha256","maximum_gram",
                  "maximum_curvature","maximum_normal_chord","minimum_area","maximum_position_difference",
                  "maximum_sixjet_difference","maximum_gram_vs_finest_real_F0")
            values={k:row[k] for k in keep if k in row}
            if isinstance(row.get("actual_pieces"),dict):
                values["actual_pieces"]=piece_values(row["actual_pieces"])
            values["actual_closed_cross_time_lip_lengths"]=chord_lengths(row.get("required_cross_time_lip_lengths"))
            if isinstance(row.get("exception"),dict):
                values["exception_type"]=row["exception"].get("type")
                values["original_first_line"]=str(row["exception"].get("message","")).splitlines()[:1]
            levels.append(values)
        whole=original.identities.identity(path,root)
        refined[whole["path"]]={"original":whole,**item,"evaluations":levels}
    if refined:
        records["frozen_macro_lip_fields"]=refined
    bounded={}
    for path in sorted(root.rglob("continuous-macro-lip-bounds.json")):
        whole=original.identities.identity(path,root)
        bounded[whole["path"]]={"original":whole,**continuous(original.selected_fields(path,BOUND_KEYS))}
    if bounded:
        records["continuous_macro_lip_bounds"]=bounded
    return records,docs


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    original.runner.scientific_documents=documents
    original.runner.publish=original.identities.publish
    raise SystemExit(original.runner.supervise(args.request,args.setup_conclusion))
