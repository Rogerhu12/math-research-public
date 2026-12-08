"""Evaluate a genuine curved hard-and-soft path from a saved verified direction.

No old hard proposal, pilot, reserved cone, or parent Poisson problem is rerun.
The old rejected fixed-hard trials stay rejected. For alpha<1 the exact hard
shape H(k0+alpha*(k1-k0)) is recomputed, and the actual soft coefficients are
alpha*v. Every original physical/focal/chart/objective gate remains in force.
"""
import json,sys,time
from pathlib import Path
import numpy as np
import actual_hard_offset_driver as D

K,G,B,S=D.K,D.G,D.B,D.S
FiniteHardOffsetModel=D.FiniteHardOffsetModel


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=G.retained_inputs(cfg,root,out)
    M=FiniteHardOffsetModel(data,atlas,cfg);zero=np.zeros(M.size)
    initial=K.full_state(M,zero,cfg,mesh=True)
    if not G.complete_checks(M,initial,cfg,mesh=True):
        raise ArithmeticError(("The true original accepted parent failed its old gates",initial["report"]))
    maps=[];loads=[];values=[]
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        saved=dict(np.load(B.named(root,item["retained_load_member"])))
        ids=np.asarray(saved["parent_flat_ids"],np.int64)
        if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],np.int64)):
            raise ArithmeticError(("Wrong original global material scatter",j))
        if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
            raise ArithmeticError(("The retained world load belongs to another true parent",j))
        value=float(saved["whole_degree6_score"])
        if abs(value-item["retained_objective_value"])>1e-12:
            raise ArithmeticError(("Retained original global price changed",j,value))
        maps.append(mapping);values.append(value)
        loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
    values=np.asarray(values);old_values=values.copy()
    saved=dict(np.load(B.named(root,cfg["retained_direction_member"])))
    checkpoint=dict(np.load(B.named(root,cfg["retained_zero_step_checkpoint"])))
    direction=np.asarray(saved["direction"])
    if direction.shape!=(M.size,):raise ArithmeticError(("Saved actual direction dimension",direction.shape,M.size))
    inactive=np.ones(M.size,bool);inactive[M.active]=False
    if np.any(direction[inactive]!=0):
        raise ArithmeticError("A retained direction would alter the frozen coordinate/radial field")
    base=np.r_[M.cap_base,M.waist_base]
    target=np.r_[saved["hard_cap_parameters"],saved["hard_waist_parameters"]]
    if np.max(abs(target-np.asarray(cfg["expected_saved_hard_target"])))>1e-14:
        raise ArithmeticError("The exact saved hard target is not the registered one")
    mi=np.unique(np.r_[B.restored_material_ids(parent["metric_sites"]),
        B.restored_material_ids(checkpoint["metric_sites"]),B.restored_material_ids(saved["metric_sites"])])
    gi=np.unique(np.r_[B.restored_material_ids(parent["geometry_sites"]),
        B.restored_material_ids(checkpoint["geometry_sites"]),B.restored_material_ids(saved["geometry_sites"])])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("A saved actual work station was lost")
    original_hard=np.asarray(np.load(B.named(root,cfg["retained_full_hard_offset_member"]))["actual_hard_offset"])
    if original_hard.shape!=M.W.shape:raise ArithmeticError("The saved full hard offset has a different material domain")
    initial_record=dict(parent=initial["report"],global_objectives=values.tolist(),
        saved_direction_member=cfg["retained_direction_member"],
        saved_hard_target=target.tolist(),actual_parent_native_run=cfg["global_parent_native_run"],
        actual_saved_direction_native_run=47963538205,old_proposal_and_cones_repeated=0,
        original_parent_Poisson_solves_repeated=0,all_original_material_stations=M.n,
        metric_sites=len(mi),geometry_sites=len(gi))
    S.save(out/"initial.json",initial_record);S.emit("ACTUAL_CURVED_HARD_SOFT_PATH_INITIAL",initial_record)
    D.checkpoint(M,initial,zero,mi,gi,loads,values,maps,cfg,out,0)
    accepted=0;z=zero;full=initial;new_reports=[];history=[]
    stop="No new genuine curved hard/soft trial passed all original gates"
    for trial_index,alpha in enumerate(cfg["genuine_hard_soft_factors"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="native budget; actual endpoint retained";break
        if not 0<alpha<1:raise ValueError("Only genuinely new curved hard targets are scheduled")
        rec=dict(alpha=float(alpha),accepted=False,
            scaled_old_hard_offset_not_used=True,old_fixed_hard_trial_not_relabelled=True)
        try:
            current=base+alpha*(target-base)
            hard=M.set_actual_hard_target(current[:4],current[4:])
            actual_direction=alpha*direction
            cand=K.full_state(M,actual_direction,cfg,mesh=False)
            actual_total=cand["F"]-initial["F"]
            soft,_,_,dd=M.variation(actual_direction,zero)
            discrepancy=float(np.max(abs(actual_total-M.offset-soft)/np.maximum(1.,abs(initial["F"]))))
            curved=float(np.max(abs(M.offset-alpha*original_hard)))
            rec.update(actual_hard_solve=hard,actual_complete_geometry=cand["report"],
                actual_total_six_jet_relative_affine_identity_error=discrepancy,
                actual_curved_hard_offset_minus_scaled_old_offset_max=curved)
            if discrepancy>2e-12:raise ArithmeticError(("Actual curved total six-jet identity",discrepancy))
            geometry_ok=G.complete_checks(M,cand,cfg,mesh=False)
            rec["all_original_geometry_and_hard_checks"]=bool(geometry_ok)
            if geometry_ok:
                mesh_ok=G.complete_checks(M,cand,cfg,mesh=True)
                rec["all_original_complete_meshes"]=bool(mesh_ok)
                if mesh_ok:
                    M.focal_gamma=None;M.focal_gamma_radius=None;initial.pop("_finite_focal",None)
                    reserve=K.full_reserve(M,initial)
                    actual_dr=cand["geometry"].r-initial["geometry"].r
                    weights=reserve.choose_majorizers_from_direction(actual_total,actual_dr)
                    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
                    audit=reserve.actual_step_report(actual_total,actual_dr)
                    rec.update(actual_complete_finite_focal=audit,actual_total_majorizers=weights)
                    finite_ok=(audit["trust_or_radius_failures"]==0
                        and audit["inner_pass_but_actual_fail"]==0
                        and audit["minimum_proved_matrix_difference"]>=-2e-10
                        and audit["minimum_inner_focal_eigenvalue"]>=-cfg["actual_geometry_tolerance"])
                    rec["all_original_finite_focal_guards"]=bool(finite_ok)
                    if finite_ok:
                        prices=D.price_actual_offset(actual_total,loads)
                        reports,newloads=G.evaluate_new_physical_fields(M,cand["F"],maps)
                        newvalues=np.asarray([r["J"] for r in reports])
                        decrease=bool(np.all(newvalues<old_values+
                            cfg["global_armijo_fraction"]*np.minimum(prices,0.)))
                        valid=G.valid_global_charts(reports)
                        rec.update(actual_finite_total_displacement_prices=prices.tolist(),
                            actual_global_charts=reports,actual_global_objective_values=newvalues.tolist(),
                            actual_all_global_charts_valid=bool(valid),
                            all_actual_global_objectives_decrease=decrease)
                        if decrease and valid:
                            accepted=1;z=actual_direction;full=cand;values=newvalues;loads=newloads
                            new_reports=reports;rec["accepted"]=True
                            stop="One genuine curved finite-hard and soft step passed every original guard"
            if not accepted:
                gi=np.unique(np.r_[gi,B.largest_ids(cand["gscore"],cfg["nonlinear_new_sites"])]).astype(np.int64)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
            rec["error"]=repr(err)
        history.append(rec)
        S.save(out/("actual-curved-hard-soft-trial-%02d.json"%trial_index),rec)
        S.save(out/"history.json",history)
        S.emit("ACTUAL_CURVED_HARD_SOFT_PATH_TRIAL",rec)
        if accepted:
            D.checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted);break
    if not accepted:
        M.set_actual_hard_target(M.cap_base,M.waist_base)
        D.checkpoint(M,initial,zero,mi,gi,loads,values,maps,cfg,out,0)
    result=dict(seconds=time.perf_counter()-began,initial=initial_record,
        final_full=full["report"],whole_global_objective_values=values.tolist(),
        new_global_charts=new_reports,new_actual_hard_shape_steps_accepted=accepted,
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        old_joint_steps_restored=cfg["restored_joint_steps"],metric_sites=len(mi),geometry_sites=len(gi),
        genuine_curved_trials=len(history),old_hard_targets_repeated=0,new_cones=0,
        original_parent_Poisson_solves_repeated=0,
        true_H_recomputed_for_every_new_hard_target=True,
        old_rejected_trials_remain_rejected=True,
        stop=stop,continuous_global_metric_and_reach_certificates_still_required=True,
        completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_CURVED_HARD_SOFT_PATH_RESULT",result)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
