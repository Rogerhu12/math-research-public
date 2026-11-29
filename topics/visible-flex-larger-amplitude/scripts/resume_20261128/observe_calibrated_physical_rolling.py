"""Both marked rolling returns and calibrated physical shape responses on each actual complete torus."""
import argparse
from functools import lru_cache
from math import isfinite
from pathlib import Path

import observe_marked_area_shear_responses as previous

base=previous.base
take=previous.take
selected=previous.parent.selected
identity=previous.parent.identity


def finite(row,path,phase,out):
    for key in path:
        if not isinstance(row,dict) or key not in row:return
        row=row[key]
    column=out.setdefault(tuple(path),dict(present=0,null=0,finite=0))
    column["present"]+=1
    if row is None:
        column["null"]+=1
    elif isinstance(row,bool):
        column["true"]=column.get("true",0)+int(row)
    elif isinstance(row,(float,int)) and isfinite(row):
        column["finite"]+=1
        for tag,lower in (("min",True),("max",False)):
            if tag not in column or (row<column[tag]["value"] if lower else row>column[tag]["value"]):
                column[tag]=dict(value=row,phase=phase)


def groups(failures):
    if not isinstance(failures,list):return failures
    counts={}
    for row in failures:
        k=tuple(row.get(i) for i in ("side","where","message"))
        c=counts.setdefault(k,dict(count=0,first_phase=row.get("phase")))
        c["count"]+=1
        c["last_phase"]=row.get("phase")
    return [dict(side=k[0],where=k[1],message=k[2],**v) for k,v in counts.items()]


def reduced(source,full):
    if not isinstance(source,dict):return source
    out=take(source,("world_area_targets","scope","error","requested_phases",
        "continuum_double_primitive_and_repair_Gram_bound","whole_embedding_and_reach_verified"))
    for side in ("outer","inner"):
        if side not in source:continue
        cell=source[side]
        if not isinstance(cell,dict):
            out[side]=cell
            continue
        rec=take(cell,("requested_phases","actual_rolling_directions_returned","actual_final_Gram_phases",
                       "actual_positive_area_roots","extrema"))
        if "failures" in cell:rec["failures"]=groups(cell["failures"])
        if full and isinstance(cell.get("rows"),list):
            outcols={}
            for row in cell["rows"]:
                phase=row.get("phase")
                for label in ("left","right"):
                    for key in ("maximum_abs_curvature_measure","maximum_abs_double_primitive",
                         "maximum_abs_curvature_difference_at_true_target","maximum_predicted_full_Gram_operator",
                         "maximum_abs_mixed_shear","minimum_signed_rolling_area","maximum_first_derivative","maximum_angular_connection"):
                        finite(row,("raw_rolling",label,key),phase,outcols)
                for side_key in ("left_true_area_to_shear","right_true_area_to_shear"):
                    for key in ("maximum_true_rolling_area_ratio_error","full_initial_mixed_seed_cost",
                            "actual_integrated_reference_turn_width_cost","actual_rolling_shear",
                            "maximum_shear_reconstructed_from_signed_area","quadrature_error_in_transport_identity",
                            "measured_area_based_Gram_upper","permitted_uniform_area_ratio_using_sampled_constants",
                            "curvature_free_continuum_assumptions_enclosed"):
                        finite(row,("raw_rolling",side_key,key),phase,outcols)
                finite(row,("raw_rolling","true_area_cell_rows_per_sweep"),phase,outcols)
                for key in ("maximum_overlap_or_endpoint_coordinate_position_difference","maximum_overlap_or_endpoint_frame_angle_difference",
                       "maximum_overlap_or_endpoint_world_difference","maximum_overlap_or_endpoint_full_first_material_derivative_difference","residual_rms"):
                    finite(row,("raw_rolling",key),phase,outcols)
                for key in ("weighted_area_derivative","signed_area_residual","amplitude","physical_weighted_area","target"):
                    finite(row,("physical_root",key),phase,outcols)
                for key in ("whole_domain_marked_diffeomorphism","minimum_sampled_final_map_determinant",
                         "maximum_target_position_disagreement_in_overlap","maximum_target_position_disagreement_at_both_rims",
                         "maximum_target_jacobian_disagreement_in_overlap","maximum_fitted_position_error_from_blended_original",
                         "maximum_fitted_derivative_error_from_blended_original","minimum_raw_signed_area",
                         "source_shape_embedding_or_reach_verified","continuum_error_between_final_map_and_raw_rolling"):
                    finite(row,("continuous_degree_one_map",key),phase,outcols)
            rec["two_direction_phase_extrema"]=[dict(path=list(k),**v) for k,v in outcols.items()]
        elif "rows" in cell and not isinstance(cell["rows"],list):rec["rows"]=cell["rows"]
        out[side]=rec
    return out


def fit(source):
    if not isinstance(source,dict):return source
    result=take(source,("physical_word_identity_shape","scope","error"))
    hist=source.get("history")
    if isinstance(hist,list):
        result["iterations"]=len(hist)
        if hist:
            last=hist[-1]
            result["last_step"]=take(last,("iteration","requested_crossings","initial_norm","actual_new_norm",
                "accepted_fraction","smallest_true_response_singular","weak_Jacobian_shape","unrelaxed_vector_norm"))
            if "actual_nonreturned" in last:result["unreturned"]=groups(last["actual_nonreturned"])
        extrema={}
        for step in hist:
            for row in step.get("active_root_variation",[]):
                for key in ("actual_positive_derivative","maximum_linearized_fixed_area_residual",
                            "maximum_fixed_area_amplitude_derivative","maximum_sampled_area_vector_derivative"):
                    finite(row,(key,),dict(phase=row.get("phase"),side=row.get("side"),iteration=step["iteration"]),extrema)
        result["physical_root_variation"]=[dict(path=list(k),**v) for k,v in extrema.items()]
    elif "history" in source:result["history"]=hist
    return result


@lru_cache(maxsize=80)
def stage(path,digest,full):
    source=selected(Path(path),{"independent_physical_curvature_rolling","curvature_physical_optimization","actual"})
    ret={}
    if "independent_physical_curvature_rolling" in source:
        ret["separate"]=reduced(source["independent_physical_curvature_rolling"],full)
    if "curvature_physical_optimization" in source:ret["fit"]=fit(source["curvature_physical_optimization"])
    a=source.get("actual")
    if isinstance(a,dict) and "physical_curvature_rolling" in a:
        r=reduced(a["physical_curvature_rolling"],full)
        if "separate" in ret and r==ret["separate"]:ret["actual_equals_separate"]=True
        else:ret["actual"]=r
    return ret


def documents(value,note):
    out,files=previous.documents(value,note)
    root=Path(value["command"][-1]);full=bool(value.get("terminal"))
    stages={};fixed={};ends={}
    for p in sorted(root.rglob("stage-*-return.json")):
        ref=identity(p,root);stages[ref["path"]]=stage(str(p),ref["sha256"],full)
    for p in sorted(root.rglob("fixed-field-refinement.json")):
        ref=identity(p,root);rows={}
        for evaluation in selected(p,{"evaluations"}).get("evaluations",[]):
            rec={}
            for key in ("primary","original_complete_rediscretization","fixed_physical_base_material_evaluation"):
                e=evaluation if key=="primary" else evaluation.get(key)
                if isinstance(e,dict) and "physical_curvature_rolling" in e:
                    rec[key]=reduced(e["physical_curvature_rolling"],full)
            rows[str(evaluation["level"])]=rec
        fixed[ref["path"]]=rows
    for p in sorted(root.rglob("actual-marked-curvature-rolling-terminal.json")):
        ref=identity(p,root)
        source=selected(p,{"outer","inner","world_area_targets","scope","error","requested_phases",
            "continuum_double_primitive_and_repair_Gram_bound","whole_embedding_and_reach_verified"})
        ends[ref["path"]]=dict(original=ref,finite=reduced(source,full))
    for key,rows in (("rolling_physical_stages",stages),("rolling_fixed_comparisons",fixed),("rolling_terminals",ends)):
        if rows:out[key]=base.density.summaries.table(rows)
    return out,files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=base.density.macro.original.runner
    base.density.macro.original.documents=base.physical_files
    base.receipt.durable_measurements=base.compact_durable
    base.receipt.install(runner,base.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
