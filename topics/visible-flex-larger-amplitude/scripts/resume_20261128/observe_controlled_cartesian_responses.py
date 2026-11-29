"""Finite whole-output identities and calibrated Cartesian response on both original physical inputs."""
import argparse
from functools import lru_cache
from pathlib import Path

import observe_two_physical_screened_shells as base

selected = base.density.macro.original.selected_fields
identity = base.density.macro.original.identities.identity
take = base.select


def shape_facts(data):
    if not isinstance(data,dict):
        return data
    out=take(data,("uniform_cartesian_displacement","continuum_relative_metric_and_Hessian_bounds",
                   "whole_reach_from_transfer","error","requested_phases"))
    for name in ("outer","inner"):
        if name not in data:
            continue
        side=data[name]
        if not isinstance(side,dict):
            out[name]=side
            continue
        report=take(side,("phases_requested","phases_returned","extrema"))
        if "failures" in side:
            rows=side["failures"]
            if isinstance(rows,list):
                groups={}
                for row in rows:
                    groups.setdefault((row.get("type"),row.get("message")),[]).append(row["phase"])
                report["failures"]=[dict(type=k[0],message=k[1],count=len(ts),first=min(ts),last=max(ts))
                                    for k,ts in groups.items()]
            else:report["failures"]=rows
        out[name]=report
    return out


def response_operator(source):
    if not isinstance(source,dict):
        return source
    out={k:v for k,v in source.items() if k not in ("returned_rays","note")}
    rays=source.get("returned_rays")
    if isinstance(rays,list):
        out["returned_rays_count"]=len(rays)
        extrema={}
        def keep(field,value,phase,side,name,largest):
            if not isinstance(value,(int,float)):
                return
            if field not in extrema or (value>extrema[field]["value"] if largest else value<extrema[field]["value"]):
                extrema[field]=dict(value=value,phase=phase,side=side,load=name)
        for ray in rays:
            for field in ("smallest_Cartesian_row_singular","smallest_integrated_normal_modal_singular",
                          "smallest_sampled_normal_kernel_Gram_eigenvalue"):
                keep(field,ray.get(field),ray["phase"],ray["side"],None,False)
            for load in ray.get("linear_rows",[]):
                for field in ("exact_finite_Cartesian_row_norm","finite_weak_normal_row_difference",
                              "sampled_normal_kernel_peak","physical_response_difference"):
                    value=load.get(field)
                    if field=="physical_response_difference" and isinstance(value,(float,int)):
                        value=abs(value)
                    keep(load["name"]+"/"+field,value,ray["phase"],ray["side"],load["name"],True)
        out["ray_extrema"]=extrema
    elif "returned_rays" in source:out["returned_rays"]=rays
    return out


def shape_fit(source):
    if not isinstance(source,dict):
        return source
    out=take(source,("foundation_scope","current_static_initial_surface_preserved","error"))
    if "complete_cartesian_shape_fit" in source:
        sub=source["complete_cartesian_shape_fit"]
        if isinstance(sub,dict):
            item=take(sub,("score","loss","success","error","status"))
            if "screened_physical_shape" in sub:item["screened_physical_shape"]=base.screened_fit(sub["screened_physical_shape"])
            out["complete_cartesian_shape_fit"]=item
        else:out["complete_cartesian_shape_fit"]=sub
    if "physical_normal_response_calibration" not in source:
        return out
    calib=source["physical_normal_response_calibration"]
    if not isinstance(calib,dict):
        out["calibration"]=calib
        return out
    report=take(calib,("actual_whole_objective","error"))
    if "final_actual_operator" in calib:report["final_actual_operator"]=response_operator(calib["final_actual_operator"])
    if isinstance(calib.get("refinement"),list):
        decisions=[]
        for it in calib["refinement"]:
            row=take(it,("iteration","accepted_scale","prior_whole_cost"))
            if "initial_operator" in it:row["initial_operator"]=response_operator(it["initial_operator"])
            trials=it.get("trials",[])
            row["trial_count"]=len(trials)
            if trials:row["final_trial"]=trials[-1]
            decisions.append(row)
        report["refinement"]=decisions
    elif "refinement" in calib:report["refinement"]=calib["refinement"]
    out["calibration"]=report
    return out


@lru_cache(maxsize=80)
def stage_facts(path,sha):
    s=selected(Path(path),{"independent_cartesian_shape","actual","cartesian_shape_history","stage_observation_outcomes","actual_whole_geometry_returned","error","independent_shared_world_rotating_flow"})
    r=take(s,("stage_observation_outcomes","actual_whole_geometry_returned"))
    if isinstance(s.get("error"),list):
        r["independent_failures"]=[take(e,("where","type","message")) if isinstance(e,dict) else e for e in s["error"]]
    if "independent_shared_world_rotating_flow" in s:
        a=s["independent_shared_world_rotating_flow"]
        r["separate_shared_flow_returned"]=a is not None
    if "independent_cartesian_shape" in s:r["independent_cartesian_shape"]=shape_facts(s["independent_cartesian_shape"])
    a=s.get("actual")
    if isinstance(a,dict) and "physical_cartesian_shape" in a:
        value=shape_facts(a["physical_cartesian_shape"])
        if "independent_cartesian_shape" in r and value==r["independent_cartesian_shape"]:
            r["actual_uses_independent_shape_result"]=True
        else:r["actual_physical_cartesian_shape"]=value
    if "cartesian_shape_history" in s:r["calibrated_physical_response"]=shape_fit(s["cartesian_shape_history"])
    return r


def documents(value,note):
    result,files=base.documents(value,note)
    root=Path(value["command"][-1])
    stages={}
    for p in sorted(root.rglob("stage-*-return.json")):
        ref=identity(p,root);item=stage_facts(str(p),ref["sha256"])
        if value.get("terminal"):
            stages[ref["path"]]=item
        else:
            record=take(item,("stage_observation_outcomes","actual_whole_geometry_returned","separate_shared_flow_returned","independent_failures"))
            measure=item.get("independent_cartesian_shape")
            if isinstance(measure,dict):
                for side in ("outer","inner"):
                    if isinstance(measure.get(side),dict):record[side]=take(measure[side],("phases_requested","phases_returned"))
            fit=item.get("calibrated_physical_response")
            if isinstance(fit,dict) and isinstance(fit.get("calibration"),dict):
                op=fit["calibration"].get("final_actual_operator")
                if isinstance(op,dict):record["last_operator"]=take(op,("numerical_rank","rows","full_finite_row_rank","minimum_actual_Cartesian_singular","selected_response_sup"))
            stages[ref["path"]]=record
    if stages:result["calibrated_Cartesian_stage_responses"]=base.density.summaries.table(stages)
    frozen={}
    for p in sorted(root.rglob("fixed-field-refinement.json")):
        ref=identity(p,root);s=selected(p,{"evaluations","frozen_cartesian_shape"})
        r=take(s,("frozen_cartesian_shape",));levels={}
        for item in s.get("evaluations",[]):
            rec=take(item,("finest_gram_comparison_error","comparison_errors","comparison_error"))
            if "physical_cartesian_shape" in item:rec["primary"]=shape_facts(item["physical_cartesian_shape"])
            for key in ("fixed_physical_base_material_evaluation","original_complete_rediscretization"):
                alt=item.get(key)
                if not isinstance(alt,dict):continue
                if "physical_cartesian_shape" in alt:
                    rec[key]=shape_facts(alt["physical_cartesian_shape"])
                for error in ("comparison_error","comparison_errors"):
                    if error in alt:rec[key+"_"+error]=alt[error]
            levels[str(item["level"])]=rec
        r["fields"]=levels;frozen[ref["path"]]=r
    if frozen:result["corrected_shape_fixed_conclusions"]=base.density.summaries.table(frozen)
    terminal={}
    for p in sorted(root.rglob("actual-cartesian-shape-terminal.json")):
        ref=identity(p,root)
        s=selected(p,{"outer","inner","uniform_cartesian_displacement","continuum_relative_metric_and_Hessian_bounds",
                      "whole_reach_from_transfer","error","requested_phases"})
        terminal[ref["path"]]=dict(original=ref,conclusions=shape_facts(s))
    if terminal:result["whole_cartesian_shape_terminals"]=terminal
    return result,files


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
