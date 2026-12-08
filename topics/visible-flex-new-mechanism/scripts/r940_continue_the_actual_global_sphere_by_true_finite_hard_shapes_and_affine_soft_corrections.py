"""Make an actual finite cap/waist change and solve its affine soft correction.

The finite hard displacement is evaluated anew for every outer hard factor.
Every soft trial uses b + tau*V, never tau*b as a replacement hard shape.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import finite_focal_continuation as K
import global_pressure_continuation as G
from actual_hard_offset_focal import (
    FiniteHardOffsetModel,GeometryState,physical_active_ids,pull_world_loads,
    solve_global_offset_cone,price_actual_offset,whole_offset_focal_report,
    choose_actual_hard_proposal)

B,S,C=K.B,K.S,K.C

def checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted):
    np.savez_compressed(out/"latest-actual-hard-offset-physical-coefficients.npz",
        parameters=z,metric_sites=mi,geometry_sites=gi,global_objective_values=values,
        actual_cap_parameters=M.cap_parameters(z),actual_waist_parameters=M.waist_parameters(z),
        new_global_physical_steps_accepted=accepted,
        prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
        prior_joint_steps_restored=cfg["restored_joint_steps"],physical_active_ids=M.active)
    for j,item in enumerate(loads):
        np.savez_compressed(out/("latest-actual-hard-offset-world-load-%d.npz"%j),
            parent_flat_ids=item["parent_flat_ids"],world_gradient=item["world_gradient"],
            whole_degree6_score=values[j],physical_vertices=full["F"][item["parent_flat_ids"],0],
            material_rows=np.asarray(maps[j]["material_rows"]),
            material_angle_ids=np.asarray(maps[j]["material_angle_ids"]))
    export_complete(M,M.data,full,z,cfg,out,accepted,values)

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=G.retained_inputs(cfg,root,out)
    M=FiniteHardOffsetModel(data,atlas,cfg);z=np.zeros(M.size)
    initial=K.full_state(M,z,cfg,mesh=True)
    if not G.complete_checks(M,initial,cfg,mesh=False):
        raise ArithmeticError(("The accepted complete parent failed its unchanged gates",initial["report"]))
    maps=[];loads=[];values=[]
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        saved=dict(np.load(B.named(root,item["retained_load_member"])))
        ids=np.asarray(saved["parent_flat_ids"],dtype=np.int64)
        if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],dtype=np.int64)):
            raise ArithmeticError(("The exact original global material scatter differs",j))
        if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
            raise ArithmeticError(("A global load belongs to another actual shape",j))
        value=float(saved["whole_degree6_score"])
        if abs(value-item["retained_objective_value"])>1e-12:
            raise ArithmeticError(("A parent global price differs",j,value))
        maps.append(mapping);values.append(value)
        loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
    values=np.asarray(values);old_values=values.copy()
    mi=B.restored_material_ids(parent["metric_sites"]);gi=B.restored_material_ids(parent["geometry_sites"])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("An inherited full-field station was dropped")
    gradients,pullback=pull_world_loads(M,loads)
    proposal,proposal_report=choose_actual_hard_proposal(M,loads,values)
    S.save(out/"actual-six-hard-shape-pressure-proposal.json",proposal_report)
    S.emit("ACTUAL_SIX_HARD_SHAPE_PRESSURE_PROPOSAL",proposal_report)
    S.save(out/"actual-soft-pressure-pullback.json",pullback)
    initial_record=dict(parent=initial["report"],global_objectives=values.tolist(),
        actual_parent_native_run=cfg["global_parent_native_run"],
        prior_joint_steps=cfg["restored_joint_steps"],
        prior_global_physical_steps=cfg["restored_global_physical_steps"],
        original_parent_Poisson_solves_repeated=0,all_original_material_stations=M.n)
    S.save(out/"initial.json",initial_record)
    S.emit("ACTUAL_FINITE_HARD_OFFSET_INITIAL",initial_record)
    checkpoint(M,initial,z,mi,gi,loads,values,maps,cfg,out,0)
    history=[];accepted=0;full=initial;stop="No nonzero actual hard proposal";new_reports=[]
    if proposal is not None:
        stop="No actual finite hard factor passed every original guard"
        for hard_attempt in range(cfg["hard_outer_attempts"]):
            if time.perf_counter()-began>cfg["seconds_budget"]:
                stop="configured scientific job budget";break
            hard_factor=cfg["hard_outer_initial_factor"]*2.**(-hard_attempt)
            target=np.r_[M.cap_base,M.waist_base]+hard_factor*proposal
            rec=dict(hard_attempt=hard_attempt,hard_factor=hard_factor,accepted=False)
            try:
                hard=M.set_actual_hard_target(target[:4],target[4:])
                rec["actual_hard_solve"]=hard
                np.savez_compressed(out/("actual-finite-hard-offset-%02d.npz"%hard_attempt),
                    actual_hard_offset=M.offset,actual_hard_raw_offset=M.hard_raw_offset,
                    actual_cap_parameters=target[:4],actual_waist_parameters=target[4:],
                    hard_factor=hard_factor)
                prices=price_actual_offset(M.offset,loads)
                rec["actual_hard_finite_displacement_prices"]=prices.tolist()
                # Re-initialize weights for this genuinely recomputed offset.
                M.focal_gamma=None;M.focal_gamma_radius=None
                initial.pop("_finite_focal",None)
                state=GeometryState(K.AffineView(M,mi,gi),z)
                pilot,pilot_report=solve_global_offset_cone(state,cfg,gradients,old_values,M.offset,prices,False)
                rec["unreserved_offset_pilot"]=pilot_report
                S.save(out/("actual-hard-offset-pilot-%02d.json"%hard_attempt),rec)
                S.emit("ACTUAL_FINITE_HARD_OFFSET_PILOT",rec)
                if pilot is None:
                    history.append(rec);S.save(out/"history.json",history);continue
                dF,_,_,dd=M.variation(pilot,z)
                reserve=K.full_reserve(M,initial)
                weights=reserve.choose_majorizers_from_direction(M.offset+dF,.1*dd)
                M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
                rec["actual_total_offset_majorizers"]=weights
                exchanges=[];direction=None;finite=None
                for exchange in range(cfg["maximum_same_base_exchanges"]):
                    if time.perf_counter()-began>cfg["seconds_budget"]:break
                    state=GeometryState(K.AffineView(M,mi,gi),z)
                    direction,conic=solve_global_offset_cone(state,cfg,gradients,old_values,M.offset,prices,True)
                    ex=dict(exchange=exchange,cone=conic)
                    if direction is not None:
                        finite,score=whole_offset_focal_report(M,initial,direction,cfg)
                        ex["actual_complete_focal"]=finite
                        candidate=K.full_state(M,direction,cfg,mesh=False)
                        score=np.maximum(score,candidate["gscore"])
                        fresh=B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                            cfg["full_linear_exchange_tolerance"],M.cut_groups)
                        ex["new_geometry_sites"]=fresh.tolist()
                        gi=np.unique(np.r_[gi,fresh]).astype(np.int64)
                        np.savez_compressed(out/("actual-hard-offset-direction-%02d-%02d.npz"%(hard_attempt,exchange)),
                            direction=direction,
                            hard_cap_parameters=target[:4],hard_waist_parameters=target[4:],
                            metric_sites=mi,geometry_sites=gi)
                    exchanges.append(ex)
                    S.save(out/("actual-hard-offset-exchanges-%02d.json"%hard_attempt),exchanges)
                    S.emit("ACTUAL_FINITE_HARD_OFFSET_EXCHANGE",dict(hard_attempt=hard_attempt,**ex))
                    if direction is None or not len(ex.get("new_geometry_sites",[])):break
                rec["same_hard_target_exchanges"]=exchanges
                if direction is None:
                    # A new hard factor is computed next. No linearized hard
                    # increment or rejected cone iterate is substituted.
                    history.append(rec);S.save(out/"history.json",history);continue
                soft_slopes=gradients@direction;trials=[]
                for trial_index in range(cfg["line_search_steps"]):
                    soft_factor=2.**(-trial_index)
                    trial=dict(soft_factor=soft_factor,hard_factor=hard_factor)
                    actual_direction=soft_factor*direction
                    cand=K.full_state(M,actual_direction,cfg,mesh=False)
                    trial["actual_complete_geometry"]=cand["report"]
                    trial["all_original_geometry_and_hard_checks"]=G.complete_checks(M,cand,cfg,mesh=False)
                    if not trial["all_original_geometry_and_hard_checks"]:
                        gi=np.unique(np.r_[gi,B.largest_ids(cand["gscore"],cfg["nonlinear_new_sites"])]).astype(np.int64)
                        trials.append(trial);continue
                    trial["all_original_complete_meshes"]=G.complete_checks(M,cand,cfg,mesh=True)
                    if not trial["all_original_complete_meshes"]:
                        trials.append(trial);continue
                    finite,score=whole_offset_focal_report(M,initial,actual_direction,cfg)
                    trial["actual_complete_finite_focal"]=finite
                    if (finite["trust_or_radius_failures"] or finite["inner_pass_but_actual_fail"]
                        or finite["minimum_proved_matrix_difference"]< -2e-10
                        or finite["minimum_inner_focal_eigenvalue"]< -cfg["actual_geometry_tolerance"]):
                        trials.append(trial);continue
                    reports,newloads=G.evaluate_new_physical_fields(M,cand["F"],maps)
                    newvalues=np.asarray([r["J"] for r in reports])
                    predicted=prices+soft_factor*soft_slopes
                    decreasing=np.all(newvalues<old_values+cfg["global_armijo_fraction"]*np.minimum(predicted,0.))
                    trial.update(actual_global_charts=reports,actual_global_objective_values=newvalues.tolist(),
                        actual_all_global_charts_valid=G.valid_global_charts(reports),
                        all_actual_global_objectives_decrease=bool(decreasing),
                        finite_hard_offset_is_not_scaled_with_the_soft_trial=True)
                    trials.append(trial)
                    if not decreasing or not trial["actual_all_global_charts_valid"]:continue
                    z=actual_direction;full=cand;values=newvalues;loads=newloads
                    new_reports=reports;accepted=1
                    rec.update(accepted=True,soft_factor=soft_factor,
                        new_global_objective_values=values.tolist(),actual_cap_parameters=target[:4].tolist(),
                        actual_waist_parameters=target[4:].tolist())
                    checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted)
                    stop="One genuine finite hard-shape and soft-correction step accepted"
                    break
                rec["trials"]=trials
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                rec["error"]=repr(err)
            history.append(rec);S.save(out/"history.json",history)
            S.emit("ACTUAL_FINITE_HARD_OFFSET_ATTEMPT",rec)
            if accepted:break
    if not accepted:
        M.set_actual_hard_target(M.cap_base,M.waist_base)
        z=np.zeros(M.size);full=initial
        checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,0)
    result=dict(seconds=time.perf_counter()-began,initial=initial_record,
        final_full=full["report"],whole_global_objective_values=values.tolist(),
        new_global_charts=new_reports,new_actual_hard_shape_steps_accepted=accepted,
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        old_joint_steps_restored=cfg["restored_joint_steps"],metric_sites=len(mi),geometry_sites=len(gi),
        stop=stop,actual_hard_target_recomputed_on_every_outer_backtrack=True,
        no_linear_hard_displacement_used_as_a_finite_hard_shape=True,
        continuous_global_metric_and_reach_certificates_still_required=True,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_FINITE_HARD_OFFSET_RESULT",result)

def export_complete(M,data,full,z,cfg,out,accepted,values):
    A,B,a,d=M.split(z)
    if hasattr(M,"export_material_six"):
        physical_normalized,physical_raw,q_raw,y_raw=M.export_material_six(full["F"],full["metric"].Q,full["Y"])
    else:
        physical_normalized=full["F"]
        physical_raw=S.transform_six(full["F"],M.Linv)
        q_raw=S.transform_six(full["metric"].Q,M.Linv)
        y_raw=S.transform_six(full["Y"],M.Linv)
    fields={key:np.asarray(data[key]) for key in data.files if not key.startswith("canonical_")}
    radial_snapshot=M.radial.snapshot(a)
    fields.update(world_six_global_rows=physical_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        pole_six=physical_raw[-2:],world_normal=full["geometry"].N[:M.ring_count].reshape(M.nr,M.na,3),
        V=full["F"][:,0],F=M.faces,physical_six_normalized=physical_normalized,source_chart_transform=M.L,
        Q_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),Q_pole_six=q_raw[-2:],
        Q_vertex=full["metric"].Q[:,0],raw_Y_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        raw_Y_pole_six=q_raw[-2:],
        unwarped_raw_Y_six_global_rows=y_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        unwarped_raw_Y_pole_six=y_raw[-2:],soft_mask_six_global_rows=M.raw_mask[:M.ring_count].reshape(M.nr,M.na,6,1),
        soft_mask_pole_six=M.raw_mask[-2:],
        pre_polar_soft_mask_six_global_rows=np.asarray(M.polar_atlas["pre_polar_soft_mask_six_global_rows"]),
        polar_mask_support_radius=M.radial.support_radius,
        polar_density_coefficients=radial_snapshot["polar_density_coefficients"],
        polar_density_powers=radial_snapshot["polar_density_powers"],
        polar_density_support_radius=radial_snapshot["polar_density_support_radius"],
        physical_coefficients=A,coordinate_coefficients=B,
        basis_orbit_centers=M.orbits,basis_radius=cfg["basis_radius"],physical_parameter_scales=M.scales,
        coordinate_parameter_scales=M.qscales,initial_diameter_epigraph=d,
        static_normal_radius_budget=full["geometry"].r,modulus_c=radial_snapshot["modulus_c"],spindle_R=M.radial.R,
        radial_log_density_knots=radial_snapshot["knots"],radial_log_density_coefficients=radial_snapshot["coefficients"],
        radial_log_density_degree=3,radial_log_density_eta_boundaries=radial_snapshot["eta_boundaries"],
        selected_modulus_increment=float(a[-1]),modulus_reference_c=M.radial.reference_c,
        modulus_reference_eta_boundaries=[M.radial.eta0,M.radial.reference_eta1],
        free_radial_coefficients=a,new_joint_steps_accepted=0,new_global_physical_steps_accepted=accepted,
        prior_joint_steps_restored=cfg["restored_joint_steps"],
        prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
        released_cap_parameters=M.cap_parameters(z),
        released_closed_waist_parameters=M.waist_parameters(z),released_closed_waist_parameter_scales=M.waist_scales,
        released_cap_parameter_scales=M.cap_scales,spindle_a=M.cap.R*M.cap_parameters(z)[0],
        spindle_aspect=M.cap_parameters(z)[0],actual_cap_raise=M.cap.reference_height+M.cap_parameters(z)[1],
        restored_previous_physical_steps=cfg["restored_physical_steps"],full_material_area_weights=M.weights)
    fields.update(global_objective_values=np.asarray(values),
        old_Q_and_radial_metric_retained_as_diagnostics=True,
        real_global_uniformizer_grid_count=len(values),actual_nonlinear_hard_offset_evaluated=True,
        new_actual_hard_shape_steps_accepted=accepted)
    np.savez_compressed(out/"complete-actual-hard-offset-pressure-sphere-with-finite-focal-reserves.npz",**fields)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
