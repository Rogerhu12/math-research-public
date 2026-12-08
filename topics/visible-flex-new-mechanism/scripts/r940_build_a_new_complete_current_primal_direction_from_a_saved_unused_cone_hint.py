"""Build a new full-field primal proposal from a saved unused numerical hint.

The old InsufficientProgress iterate is not certified as an optimizer.
Only its physical coefficient direction is read. It is scaled, interpreted
at the new actual parent, and every original primal inequality is checked
on the complete 540930-station field before a true nonlinear trial. No old
cone or parent PDE is repeated; no solver status is relabelled successful.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import verified_true_hard_kernel as J

K,G,B,S,C,D=J.K,J.G,J.B,J.S,J.C,J.D

def complete_current_primal(M,initial,direction,gradients,values,hint_scales,cfg):
    J.assert_proposal(M,direction)
    field,dd=J.complete_linear_proposal(M,direction)
    geometry=initial["geometry"]
    reserve=K.full_reserve(M,initial)
    weights=reserve.choose_majorizers_from_direction(field,.1*dd)
    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
    focal=reserve.linear_fields(field,.1*dd)
    eta=np.sum(focal["convex_quadratic_coordinates"]**2,axis=1)
    gp,gs=geometry.jvp(field,dd)
    pencils=geometry.matrices+gp
    pencils[:,:2]-=eta[:,None,None,None]*geometry.G[:,None]
    triplets=C.triplet(pencils)
    center=J.FiniteBallCenterReserve(reserve,geometry.sign)
    center_weights=center.choose_majorizers_from_direction(field,.1*dd)
    M.center_gamma=center.gamma.copy();M.center_gamma_radius=center.gamma_radius.copy()
    center_score=center.inside_diameter_score(field,.1*dd,geometry.d,dd)
    delta_hard=M.joint_hard_scales*direction[J.hard_ids(M)]
    lower=np.maximum(-M.joint_hard_trust,M.joint_hard_lower-M.joint_hard_base)
    upper=np.minimum(M.joint_hard_trust,M.joint_hard_upper-M.joint_hard_base)
    tests=dict(
        complete_reserved_geometry=float(np.max(np.linalg.norm(triplets[...,1:],axis=-1)-triplets[...,0])),
        complete_linear_scalars=float(np.max((geometry.scalars+gs)/M.scalar_scales)),
        complete_world_trust=float(np.max(np.linalg.norm(field[:,0],axis=1))-cfg["world_step_trust"]),
        complete_first_jet_trust=float(np.max(np.linalg.norm(field[:,1:3].reshape(M.n,6),axis=1))-cfg["first_jet_step_trust"]),
        complete_focal_tangent_trust=float(np.max(np.linalg.norm(focal["A"].reshape(M.n,4),axis=1))-cfg["focal_tangent_frobenius_bound"]),
        complete_convex_point_diameter=float(np.max(2*np.linalg.norm(initial["F"][:,0]+field[:,0],axis=1)-geometry.d-dd)),
        complete_reserved_inside_ball_diameter=float(np.max(center_score)),
        original_hard_parameter_boxes=float(max(np.max(delta_hard-upper),np.max(lower-delta_hard))),
        original_diameter_interval=float(max(geometry.d+dd-cfg["maximum_diameter_epigraph"],
            cfg["minimum_diameter_epigraph"]-geometry.d-dd,abs(dd)-cfg["diameter_step_trust"])),
        retained_scaled_parameter_box=float(np.max(abs(direction[M.active]/hint_scales))-cfg["cone_scaled_parameter_box"]))
    slopes=np.asarray(gradients)@direction
    worst=max(0.,*tests.values())
    good=(all(np.isfinite(v) for v in tests.values()) and np.all(np.isfinite(slopes)) and worst<=cfg["cone_raw_tolerance"]
        and np.max(slopes/np.asarray(values))<-cfg["minimum_global_normalized_slope"])
    return bool(good),dict(actual_current_material_stations=M.n,
        current_primal_inequalities=tests,maximum_original_unscaled_violation=worst,
        original_primal_tolerance=cfg["cone_raw_tolerance"],
        actual_current_global_directional_derivatives=slopes.tolist(),
        maximum_current_normalized_global_slope=float(np.max(slopes/np.asarray(values))),
        focal_majorizers=weights,center_majorizers=center_weights,
        every_current_focal_and_center_epigraph_recomputed=True,
        no_dual_or_optimizer_certificate_claimed=True,
        current_primal_certified=bool(good))

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=G.retained_inputs(cfg,root,out)
    M=D.FiniteHardOffsetModel(data,atlas,cfg);zero=np.zeros(M.size)
    initial=K.full_state(M,zero,cfg,mesh=True)
    if not G.complete_checks(M,initial,cfg,mesh=True):
        raise ArithmeticError(("The actual accepted parent failed its original finite gates",initial["report"]))
    maps=[];loads=[];values=[]
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        saved=dict(np.load(B.named(root,item["retained_load_member"])))
        ids=np.asarray(saved["parent_flat_ids"],np.int64)
        if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],np.int64)):
            raise ArithmeticError("Actual saved material scatter changed")
        if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
            raise ArithmeticError("A saved objective belongs to another actual physical field")
        value=float(saved["whole_degree6_score"])
        if abs(value-item["retained_objective_value"])>1e-12:
            raise ArithmeticError(("The returned actual objective changed",j,value))
        maps.append(mapping);values.append(value)
        loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
    values=np.asarray(values);old_values=values.copy()
    mi=B.restored_material_ids(parent["metric_sites"]);gi=B.restored_material_ids(parent["geometry_sites"])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("An original actual work point was lost")
    columns=J.prepare_actual_hard_columns(M,out)
    nonlinear=J.audit_true_hard_nonlinearity(M,out)
    gradients,pullback=J.whole_joint_pressure_pullback(M,loads)
    initial_record=dict(parent=initial["report"],global_objectives=values.tolist(),
        actual_parent_native_run=cfg["global_parent_native_run"],
        prior_joint_steps=cfg["restored_joint_steps"],prior_global_steps=cfg["restored_global_physical_steps"],
        true_hard_columns=columns,new_nonlinear_column_audit=nonlinear,
        actual_joint_pressure_pullback=pullback,original_parent_Poisson_solves_repeated=0,
        current_cap_reference_order=cfg["released_cap_darboux_order"],
        current_cap_reference_ray_nodes=cfg["released_cap_ray_nodes"],
        actual_parent_positions_and_six_jets_preserved_without_projection=True,
        unused_saved_direction_is_only_a_new_input_not_a_current_certificate=True)
    S.save(out/"initial.json",initial_record);S.emit("ACTUAL_CURRENT_PRIMAL_HINT_INITIAL",initial_record)
    D.checkpoint(M,initial,zero,mi,gi,loads,values,maps,cfg,out,0)
    with np.load(B.named(root,cfg["saved_unused_direction_member"])) as saved:
        hint=np.asarray(saved["solver_primal"],float)
        ids=np.asarray(saved["active_parameter_ids"],np.int64)
        scales=np.asarray(saved["right_scales"],float)
        old_status=str(saved["solver_status"])
        old_metric=np.asarray(saved["metric_sites"],np.int64)
        old_geometry=np.asarray(saved["geometry_sites"],np.int64)
        if not bool(saved["reserved"]):raise ArithmeticError("The saved hint was not the separate focal/center proposal")
    if not np.array_equal(ids,M.active) or len(scales)!=len(ids) or len(hint)<len(ids):
        raise ArithmeticError("The saved physical coefficient layout is not the current layout")
    if not np.all(np.isfinite(hint)) or not np.all(np.isfinite(scales)) or np.any(scales<=0):
        raise ArithmeticError("The saved unused hint is not a finite coefficient vector")
    base_direction=np.zeros(M.size);base_direction[ids]=hint[:len(ids)]*scales
    J.assert_proposal(M,base_direction)
    provenance=dict(source_native_run=cfg["saved_unused_direction_native_run"],
        source_actual_cone_base=cfg["saved_unused_direction_parent_steps"],
        source_original_solver_status=old_status,
        source_raw_member=cfg["saved_unused_direction_member"],
        source_work_stations=[len(old_metric),len(old_geometry)],
        current_actual_parent_steps=cfg["restored_global_physical_steps"],
        old_solver_is_not_reclassified_as_solved=True,
        only_a_scaled_physical_direction_is_read_from_the_old_vector=True,
        old_epigraph_variables_and_old_primal_or_dual_residuals_not_used_as_a_current_proof=True)
    S.save(out/"unused-saved-direction-provenance.json",provenance)
    S.emit("ACTUAL_CURRENT_PRIMAL_HINT_PROVENANCE",provenance)
    accepted=0;full=initial;z=zero;history=[];primal=[];reports=[];chosen=None
    stop="No new whole-field primal proposal passed the original unscaled conditions"
    for multiplier in cfg["current_primal_hint_multipliers"]:
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="Finite native budget; actual parent and new current-base checks retained";break
        J.reset_actual_hard(M)
        candidate=float(multiplier)*base_direction
        good,proof=complete_current_primal(M,initial,candidate,gradients,old_values,scales,cfg)
        proof.update(multiplier=float(multiplier),source_original_solver_status=old_status,
            current_actual_parent_steps=cfg["restored_global_physical_steps"])
        primal.append(proof);S.save(out/"new-full-current-base-primal-proposals.json",primal)
        S.emit("ACTUAL_CURRENT_PRIMAL_HINT_CHECK",proof)
        if good:chosen=candidate;break
    raw_member="new-actual-current-base-primal-direction.npz"
    if chosen is not None:
        np.savez_compressed(out/raw_member,direction=chosen,active_parameter_ids=M.active,
            current_actual_parent_steps=cfg["restored_global_physical_steps"],
            source_original_solver_status=np.asarray(old_status),
            maximum_new_current_primal_violation=primal[-1]["maximum_original_unscaled_violation"])
        stop="No true nonlinear endpoint passed every unchanged original acceptance gate"
        for ls in range(cfg["line_search_steps"]):
            if time.perf_counter()-began>cfg["seconds_budget"]:break
            factor=2.**(-ls)
            if factor<=cfg["minimum_trial_factor"]:break
            try:
                cand,soft,score,record=J.evaluate_true_joint_trial(
                    M,initial,chosen,factor,cfg,out,"current-primal-line-%02d"%ls)
                gi=np.unique(np.r_[gi,B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                    cfg["full_linear_exchange_tolerance"],M.cut_groups)]).astype(np.int64)
                record.update(line_search_index=ls,
                    source_hint_multiplier=primal[-1]["multiplier"],
                    new_current_primal_direction_member=raw_member,
                    old_optimizer_status_is_not_an_acceptance_certificate=True)
                if record["all_original_geometry_and_hard_checks"] and record["all_original_finite_focal_guards"]:
                    record["all_original_complete_meshes"]=G.complete_checks(M,cand,cfg,mesh=True)
                    if record["all_original_complete_meshes"]:
                        prices=D.price_actual_offset(cand["F"]-initial["F"],loads)
                        new_reports,newloads=G.evaluate_new_physical_fields(M,cand["F"],maps)
                        newvalues=np.asarray([q["J"] for q in new_reports])
                        valid=G.valid_global_charts(new_reports)
                        decrease=bool(np.all(newvalues<old_values+
                            cfg["global_armijo_fraction"]*np.minimum(prices,0.)) and np.all(newvalues<old_values-cfg["minimum_new_actual_global_decrease"]))
                        record.update(actual_global_charts=new_reports,
                            actual_global_objectives=newvalues.tolist(),
                            actual_total_displacement_prices=prices.tolist(),
                            all_actual_global_charts_valid=bool(valid),
                            both_actual_global_objectives_decrease=decrease)
                        if valid and decrease:
                            accepted=1;record["accepted"]=True;full=cand;z=soft
                            values=newvalues;loads=newloads;reports=new_reports
                            stop="A new current-base primal direction produced a true endpoint passing every original nonlinear gate"
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
                record=dict(factor=factor,line_search_index=ls,accepted=False,error=repr(error))
            history.append(record);S.save(out/"actual-joint-hard-trials.json",history)
            S.emit("ACTUAL_TRUE_JOINT_HARD_TRIAL",record)
            if accepted:break
    if not accepted:J.reset_actual_hard(M)
    D.checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted)
    result=dict(seconds=time.perf_counter()-began,initial=initial_record,final_full=full["report"],
        whole_global_objective_values=values.tolist(),new_global_charts=reports,
        new_actual_joint_hard_and_soft_steps_accepted=accepted,
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        old_joint_steps_restored=cfg["restored_joint_steps"],metric_sites=len(mi),geometry_sites=len(gi),
        actual_new_cones=0,actual_new_current_full_primal_checks=len(primal),
        actual_nonlinear_line_trials=len(history),same_base_exchanges=0,
        old_parent_Poisson_solves_repeated=0,old_independent_hard_LP_repeated=0,
        retained_latest_qualified_direction_after_a_later_failure=False,
        final_qualified_direction_kind="new-current-full-primal" if chosen is not None else None,
        final_qualified_raw_member=raw_member if chosen is not None else None,
        old_unqualified_solver_vector_not_directly_accepted=True,
        old_failed_optimization_not_reclassified_as_successful=True,
        original_eight_hard_targets_repeated=0,
        actual_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0),
        successful_new_hard_target_evaluations=getattr(M,"new_hard_target_evaluations",0),
        failed_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0)-getattr(M,"new_hard_target_evaluations",0),
        previous_target_parameters_checked_before_every_new_hard_evaluation=True,
        accepted_steps_use_the_actual_complete_nonlinear_difference=True,
        original_nonlinear_metric_hard_geometry_mesh_focal_tolerances_unchanged=True,
        continuous_common_metric_or_reach_claimed=False,completion_claimed=False,stop=stop)
    S.save(out/"summary.json",result);S.emit("ACTUAL_TRUE_JOINT_HARD_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
