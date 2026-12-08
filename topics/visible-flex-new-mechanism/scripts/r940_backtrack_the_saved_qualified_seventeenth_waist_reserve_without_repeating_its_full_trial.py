"""Backtrack the saved qualified fifth reserved direction on the actual seventeenth sphere.

No cone or old derivative probe is repeated. Only the already qualified saved
reserved direction is restored. Its tangent vector supplies a candidate, never an accepted field.
Every finite acceptance uses H(k0+alpha*dk), its real complete six-jet
difference from the accepted parent, and a newly evaluated finite focal
reserve. No linearized hard displacement is accepted as an actual field.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy import sparse
import clarabel
import actual_hard_offset_driver as D
from exact_normal_focal_bound import exact_normal_lower_bound

K,G,B,S,C=D.K,D.G,D.B,D.S,D.C
GeometryState=D.GeometryState

def hard_ids(M):
    first=2*M.nf+M.nafree
    return np.arange(first,first+M.nw+M.nc,dtype=np.int64)

def released_hard_slots(M):
    slots=np.asarray(M.cfg["joint_released_hard_slots"],dtype=np.int64)
    if not np.array_equal(slots,np.asarray([0,1],dtype=np.int64)):
        raise ValueError("This continuation releases exactly the two genuine waist slots")
    return slots

def joint_active_ids(M):
    return np.r_[np.arange(M.nf),hard_ids(M)[released_hard_slots(M)],M.size-1].astype(np.int64)

def assert_proposal(M,z):
    inactive=np.ones(M.size,dtype=bool);inactive[joint_active_ids(M)]=False
    if np.max(abs(np.asarray(z)[inactive]),initial=0)>1e-15:
        raise ArithmeticError("A joint proposal changed the frozen Q, radial field or positive-cap parameters")

def soft_only(M,z):
    assert_proposal(M,z)
    result=np.array(z,copy=True);result[hard_ids(M)]=0.
    return result

def reset_actual_hard(M):
    M.target_cap=M.cap_base.copy();M.target_waist=M.waist_base.copy()
    M.hard_raw_offset.fill(0.);M.offset_cap.fill(0.);M.offset_waist.fill(0.);M.offset.fill(0.)
    M.actual_cap_report=dict(M.original_actual_cap_report)
    M.actual_waist_report=dict(M.original_actual_waist_report)

def set_new_actual_hard_target(M,target):
    target=np.asarray(target,float)
    if np.array_equal(target,M.joint_hard_base):
        reset_actual_hard(M)
        return dict(actual_cap_parameters=M.cap_base.tolist(),actual_waist_parameters=M.waist_base.tolist(),
            zero_hard_increment=True,hard_kernel_evaluated=False)
    for old in M.cfg.get("previous_eight_hard_targets_in_waist_cap_order",[]):
        if np.max(abs(target-np.asarray(old)))<=1e-14:
            raise ValueError("This exact old hard target is already saved; no repeated hard solve is performed")
    M.new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0)+1
    result=M.set_actual_hard_target(target[2:],target[:2])
    M.new_hard_target_evaluations=getattr(M,"new_hard_target_evaluations",0)+1
    return result

def evaluate_true_joint_trial(M,initial,direction,factor,cfg,out,label):
    reset_actual_hard(M)
    target=M.joint_hard_base+factor*M.joint_hard_scales*direction[hard_ids(M)]
    hard=set_new_actual_hard_target(M,target)
    soft=factor*soft_only(M,direction)
    cand=K.full_state(M,soft,cfg,mesh=False)
    total=cand["F"]-initial["F"];dr=cand["geometry"].r-initial["geometry"].r
    reserve=K.full_reserve(M,initial)
    weights=reserve.choose_majorizers_from_direction(total,dr)
    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
    original_audit=reserve.actual_step_report(total,dr)
    audit,inner=exact_normal_lower_bound(reserve,total,dr,original_audit)
    fields=reserve.linear_fields(total,dr)
    minimum=np.linalg.eigvalsh(inner)[...,0].min(axis=1)
    tangent=np.linalg.norm(fields["A"].reshape(M.n,-1),axis=1)
    score=np.maximum.reduce([cand["gscore"],-minimum,tangent-reserve.a0])
    record=dict(factor=float(factor),actual_hard_parameters=target.tolist(),
        actual_hard_evaluation=hard,actual_complete_geometry=cand["report"],
        actual_complete_finite_focal=audit,actual_total_majorizers=weights,
        tangent_hard_field_not_substituted_for_finite_increment=True,
        all_original_geometry_and_hard_checks=G.complete_checks(M,cand,cfg,mesh=False),
        all_original_finite_focal_guards=bool(audit["trust_or_radius_failures"]==0
          and audit["inner_pass_but_actual_fail"]==0
          and audit["minimum_proved_matrix_difference"]>=-2e-10
          and audit["minimum_inner_focal_eigenvalue"]>=-cfg["actual_geometry_tolerance"]),
        accepted=False)
    np.savez_compressed(out/("actual-joint-hard-target-"+label+".npz"),
        actual_hard_raw_offset=M.hard_raw_offset,
        actual_cap_parameters=M.target_cap,actual_waist_parameters=M.target_waist,
        soft_parameters=soft,joint_proposal=direction,factor=factor)
    return cand,soft,score,record

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=G.retained_inputs(cfg,root,out)
    M=D.FiniteHardOffsetModel(data,atlas,cfg);zero=np.zeros(M.size)
    initial=K.full_state(M,zero,cfg,mesh=True)
    if not G.complete_checks(M,initial,cfg,mesh=True):
        raise ArithmeticError(("The exact retained seventeenth field failed its original gates",initial["report"]))
    M.active=joint_active_ids(M)
    M.joint_hard_base=np.r_[M.waist_base,M.cap_base]
    M.joint_hard_scales=np.r_[M.waist_scales,M.cap_scales]
    maps=[];loads=[];values=[]
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        saved=dict(np.load(B.named(root,item["retained_load_member"])))
        ids=np.asarray(saved["parent_flat_ids"],np.int64)
        if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],np.int64)):
            raise ArithmeticError(("The actual parent material scatter changed",j))
        if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
            raise ArithmeticError(("The retained world load belongs to a different surface",j))
        value=float(saved["whole_degree6_score"])
        if abs(value-item["retained_objective_value"])>1e-12:
            raise ArithmeticError(("The retained objective differs",j,value))
        maps.append(mapping);values.append(value)
        loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
    values=np.asarray(values);old_values=values.copy()
    mi=B.restored_material_ids(parent["metric_sites"]);gi=B.restored_material_ids(parent["geometry_sites"])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("A retained actual work station was lost")
    saved_exchanges=json.loads(B.named(root,cfg["retained_direction_report_member"]).read_text())
    saved_exchange=saved_exchanges[cfg["retained_direction_report_index"]]
    saved_report=saved_exchange["cone"]
    previous_full=saved_exchange["actual_full_nonlinear_trial"]
    if previous_full["factor"]!=1. or previous_full["accepted"] or previous_full["all_original_geometry_and_hard_checks"]:
        raise ArithmeticError("The saved whole factor is not the documented rejected full trial")
    if not previous_full["all_original_finite_focal_guards"]:
        raise ArithmeticError("The selected saved full direction lacks its documented original focal certificate")
    if cfg["initial_backtracking_index"]!=1:
        raise ValueError("The previously rejected full factor must not be replayed")
    raw=np.load(B.named(root,cfg["retained_direction_raw_member"]))
    status=str(np.asarray(raw["solver_status"]).item())
    if status not in ("Solved","AlmostSolved") or status!=saved_report["status"]:
        raise ArithmeticError("Only the already qualified saved reserved direction may supply this direction")
    if not bool(np.asarray(raw["reserved"]).item()) or not saved_report["tangent_proposal_quadratic_focal_reserve_enforced"]:
        raise ArithmeticError("This saved direction must be the independently qualified reserved cone")
    if saved_report["raw_solver_iterate_member"]!=Path(cfg["retained_direction_raw_member"]).name:
        raise ArithmeticError("The saved qualified report names another raw vector")
    if saved_report["maximum_original_unscaled_violation"]>cfg["cone_raw_tolerance"]:
        raise ArithmeticError("The saved qualified reserved direction did not pass its original unscaled gate")
    if not np.array_equal(np.asarray(raw["active_parameter_ids"],np.int64),M.active):
        raise ArithmeticError("The saved qualified reserved direction uses a different active parameter layout")
    if not np.array_equal(np.asarray(raw["at_parameters"]),zero):
        raise ArithmeticError("The saved qualified reserved direction did not start at this exact recentered parent")
    raw_mi=np.asarray(raw["metric_sites"],np.int64);raw_gi=np.asarray(raw["geometry_sites"],np.int64)
    if not np.array_equal(raw_mi,mi) or len(raw_gi)!=cfg["qualified_direction_geometry_sites"]:
        raise ArithmeticError("The qualified direction used another metric set or geometry count")
    if len(np.unique(raw_gi))!=len(raw_gi) or not np.isin(raw_gi,gi).all():
        raise ArithmeticError("The saved raw geometry set is not contained in the fully retained actual set")
    if not np.array_equal(np.asarray(saved_report["source_sphere_objective_values"]),values):
        raise ArithmeticError("The saved direction was priced on another true parent")
    if saved_report["geometry_sites"]!=len(raw_gi) or saved_report["metric_sites_retained"]!=len(mi):
        raise ArithmeticError("The report and saved raw working sets do not agree")
    x=np.asarray(raw["solver_primal"],float);scales=np.asarray(raw["right_scales"],float)
    n=len(M.active)
    if n!=282 or saved_report["finite_focal_epigraph_parameters"]!=len(raw_gi):
        raise ArithmeticError("The retained reserved epigraph layout is not the documented one")
    if x.shape!=(n+len(raw_gi)+1,) or scales.shape!=(n,) or not np.isfinite(x).all() or not np.isfinite(scales).all():
        raise ArithmeticError("The saved qualified reserved direction has invalid raw dimensions or values")
    if abs(float(x[-1])-saved_report["predicted_maximum_normalized_global_derivative"])>1e-12:
        raise ArithmeticError("The raw qualified reserved direction epigraph does not match its qualified report")
    slopes=np.asarray(saved_report["actual_global_directional_derivatives"])
    if np.max(slopes/values)>=-cfg["minimum_global_normalized_slope"]:
        raise ArithmeticError("The saved qualified reserved direction has no verified strict common slope")
    direction=np.zeros(M.size);direction[M.active]=x[:n]*scales;assert_proposal(M,direction)
    expected_full=M.joint_hard_base+M.joint_hard_scales*direction[hard_ids(M)]
    if not np.allclose(expected_full,np.asarray(previous_full["actual_hard_parameters"]),rtol=0.,atol=2e-15):
        raise ArithmeticError("The recovered reserved vector gives a different already rejected hard target")
    initial_record=dict(parent=initial["report"],global_objectives=values.tolist(),
        qualified_reserved_direction_native_run=cfg["retained_direction_native_run"],
        qualified_reserved_direction_report=saved_report,
        original_exact_position_load_gate_passed=True,
        original_active_parameter_layout_and_metric_set_match=True,
        original_raw_geometry_sites_retained_in_superset=True,
        qualified_raw_geometry_sites=len(raw_gi),all_actual_retained_geometry_sites=len(gi),
        already_rejected_full_factor_not_repeated=True,first_new_backtracking_factor=.5,
        all_four_positive_caps_frozen=True,
        original_qualified_reserved_cone_not_repeated=True,unqualified_reserved_vector_not_used=True,
        old_four_nonlinear_hard_derivative_probes_not_repeated=True,
        no_new_hard_tangent_columns_needed_for_true_nonlinear_acceptance=True,
        current_hard_increment_order=cfg["released_cap_darboux_order"],
        actual_parent_not_reprojected=True)
    S.save(out/"initial-saved-qualified-waist-reserve.json",initial_record)
    S.emit("ACTUAL_SAVED_QUALIFIED_WAIST_RESERVE_INITIAL",initial_record)
    D.checkpoint(M,initial,zero,mi,gi,loads,values,maps,cfg,out,0)
    full=initial;z=zero;accepted=0;history=[];reports=[]
    stop="No true nonlinear factor passed all original finite-field gates"
    for ls in range(cfg["initial_backtracking_index"],cfg["line_search_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="Native trial budget; the exact last accepted field is retained";break
        factor=2.**(-ls)
        if factor<=cfg["minimum_trial_factor"]:break
        try:
            cand,soft,score,record=evaluate_true_joint_trial(M,initial,direction,factor,cfg,out,"saved-waist-reserve-%02d"%ls)
            gi=np.unique(np.r_[gi,B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                cfg["full_linear_exchange_tolerance"],M.cut_groups)]).astype(np.int64)
            record["line_search_index"]=ls
            if record["all_original_geometry_and_hard_checks"] and record["all_original_finite_focal_guards"]:
                record["all_original_complete_meshes"]=G.complete_checks(M,cand,cfg,mesh=True)
                if record["all_original_complete_meshes"]:
                    prices=D.price_actual_offset(cand["F"]-initial["F"],loads)
                    new_reports,new_loads=G.evaluate_new_physical_fields(M,cand["F"],maps)
                    new_values=np.asarray([v["J"] for v in new_reports])
                    valid=G.valid_global_charts(new_reports)
                    decrease=bool(np.all(new_values<old_values+cfg["global_armijo_fraction"]*np.minimum(prices,0.)))
                    record.update(actual_global_charts=new_reports,actual_global_objectives=new_values.tolist(),
                        actual_total_displacement_prices=prices.tolist(),all_actual_global_charts_valid=bool(valid),
                        both_actual_global_objectives_decrease=decrease)
                    if valid and decrease:
                        accepted=1;record["accepted"]=True;full=cand;z=soft
                        values=new_values;loads=new_loads;reports=new_reports
                        stop="The saved qualified reserved direction produced a new true nonlinear complete accepted sphere"
        except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
            record=dict(factor=factor,line_search_index=ls,accepted=False,error=repr(error))
        history.append(record);S.save(out/"actual-saved-waist-reserve-nonlinear-trials.json",history)
        S.emit("ACTUAL_SAVED_QUALIFIED_WAIST_RESERVE_TRIAL",record)
        if accepted:break
    if not accepted:reset_actual_hard(M)
    D.checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted)
    result=dict(seconds=time.perf_counter()-began,initial=initial_record,final_full=full["report"],
        whole_global_objective_values=values.tolist(),new_global_charts=reports,
        new_actual_joint_hard_and_soft_steps_accepted=accepted,
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        old_joint_steps_restored=cfg["restored_joint_steps"],metric_sites=len(mi),geometry_sites=len(gi),
        new_cones_solved=0,old_parent_PDE_solves_repeated=0,old_nonlinear_hard_derivative_probes_repeated=0,
        previously_failed_full_factor_repeated=False,all_four_positive_caps_frozen=True,
        saved_qualified_direction_native_run=cfg["retained_direction_native_run"],
        saved_qualified_raw_member=cfg["retained_direction_raw_member"],
        unqualified_reserved_vector_used=False,actual_finite_line_trials=len(history),
        actual_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0),
        successful_new_hard_target_evaluations=getattr(M,"new_hard_target_evaluations",0),
        failed_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0)-getattr(M,"new_hard_target_evaluations",0),
        all_original_actual_hard_geometry_focal_mesh_and_global_objective_gates_unchanged=True,
        continuous_reach_or_common_metric_claimed=False,completion_claimed=False,stop=stop)
    S.save(out/"summary.json",result);S.emit("ACTUAL_SAVED_QUALIFIED_WAIST_RESERVE_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
