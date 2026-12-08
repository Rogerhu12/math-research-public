"""Continue the actual nine-step endpoint with conditioned true global cones.

Continue the actual accepted global-pressure sphere by the TWO FINER whole-grid pressures.

This is a different physical objective from the retained finite Q/lambda
minimax.  All original geometry and hard-material checks remain.  No old
Poisson solve or accepted physical step is replayed.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import finite_focal_continuation as K
from global_physical_focal_cone import GeometryState,physical_active_ids,pull_world_loads,solve_global_cone
from global_trial_objective import evaluate_raw_world_trial

B,S,C=K.B,K.S,K.C

def serial_report(item):
    return {k:v for k,v in item.items() if k not in ("world_gradient","parent_flat_ids")}

def actual_raw_physical(M,F):
    delta=M.change_second_coordinates(F-M.W,1)
    return M.raw+S.transform_six(delta,M.Linv)

def evaluate_new_physical_fields(M,F,grid_maps):
    raw=actual_raw_physical(M,F)
    rows=raw[:M.ring_count].reshape(M.nr,M.na,6,3)
    reports=[];loads=[]
    for mapping in grid_maps:
        value=evaluate_raw_world_trial(rows,raw[-2:],M.data["material_s"],M.P,
            mapping,order=6,return_world_gradient=True)
        if not np.array_equal(np.asarray(value["parent_flat_ids"]),np.asarray(mapping["parent_flat_ids"])):
            raise ArithmeticError("The current physical objective changed its original material scatter")
        loads.append(dict(parent_flat_ids=np.asarray(value["parent_flat_ids"],dtype=np.int64),
                          world_gradient=np.asarray(value["world_gradient"])))
        reports.append(serial_report(value))
    return reports,loads

def valid_global_charts(reports):
    for report in reports:
        if report["base_reversed_faces"] or abs(abs(report["raw_degree"])-1)>1e-8:
            return False
        if report["minimum_oriented_determinant"]<=0 or report["global_Mobius_nonsingularity"]<=0:
            return False
    return True

def retained_inputs(cfg,root,out):
    data=np.load(B.named(root,cfg["physical_member"]))
    atlas=np.load(B.named(root,cfg["atlas_member"]))
    parent=np.load(B.named(root,cfg["parent_checkpoint_member"]))
    if int(data["new_physical_steps_accepted"])!=cfg["restored_physical_steps"]:
        raise ValueError("Incorrect original physical parent")
    inherited=int(data["new_joint_steps_accepted"])+int(data["prior_joint_steps_restored"])
    if inherited!=cfg["restored_joint_steps"] or int(data["new_joint_steps_accepted"])!=cfg["restored_parent_joint_steps"]:
        raise ValueError("The actual completed 26-step parent differs")
    total_global=int(data["new_global_physical_steps_accepted"])
    if "prior_global_physical_steps_restored" in data.files:
        total_global+=int(data["prior_global_physical_steps_restored"])
    if total_global!=cfg["restored_global_physical_steps"]:
        raise ValueError("The accepted physical global-pressure parent differs")
    cfg=dict(cfg)
    cfg["_released_cap_cache_path"]=str(B.named(root,cfg["released_cap_cache_member"]))
    cfg["_released_waist_cache_path"]=str(B.named(root,cfg["released_waist_cache_member"]))
    waist=json.loads((root/cfg["waist_audit_summary_path"]).read_text())
    receipt=json.loads((root/cfg["waist_audit_receipt_path"]).read_text())
    if waist.get("kernel_audit_passed") is not True or receipt["source_blob"]!=cfg["waist_audit_source_blob"] or receipt["config_sha256"]!=cfg["waist_audit_config_sha256"]:
        raise ArithmeticError("The original waist audit did not restore")
    focal=json.loads((root/cfg["retained_focal_algebra_audit_path"]).read_text())
    if focal.get("passed") is not True or focal.get("kernel_source_blob")!=cfg["finite_focal_kernel_source_blob"]:
        raise ArithmeticError("The original finite focal theorem audit did not restore")
    polar=json.loads((root/cfg["retained_polar_kernel_audit_path"]).read_text())
    if not isinstance(polar,dict) or not polar:raise ArithmeticError("The original polar audit did not restore")
    S.save(out/"original-audits-restored-without-repetition.json",dict(
        waist=waist,waist_receipt=receipt,focal=focal,polar=polar,
        all_old_accepted_steps_repeated=0,original_global_parent_Poisson_solves_repeated=0))
    return data,atlas,parent,cfg

def complete_checks(M,full,cfg,mesh):
    report=full["report"]
    okay=(report["geometry"]["maximum_actual_inequality_violation"]<=cfg["actual_geometry_tolerance"]
        and report["chart"]["maximum_coordinate_inequality_violation"]<=cfg["actual_geometry_tolerance"]
        and report["hard_relative_metric_error"]<=cfg["hard_metric_tolerance"]
        and max(report["hard_physical_six_difference"],report["hard_coordinate_six_difference"],
                report["unchanged_true_weak_seat_six_difference"])<=cfg["hard_jet_tolerance"])
    if mesh:
        report.update(C.physical_mesh_report(full["F"],full["geometry"].N,M.faces))
        signed=M.qsign*S.sphere_area(full["metric"].Q[:,0],M.faces)
        report["chart"].update(nonpositive_faces=int((signed<=0).sum()),
            minimum_oriented_face_area=float(signed.min()),absolute_degree=float(signed.sum()/(4*np.pi)))
        okay=okay and not report["nonpositive_physical_mesh_faces"] and not report["chart"]["nonpositive_faces"] and abs(report["chart"]["absolute_degree"]-1)<=1e-8
    return bool(okay)

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=retained_inputs(cfg,root,out)
    M=K.Model(data,atlas,cfg);M.active=physical_active_ids(M);z=np.zeros(M.size)
    full=K.full_state(M,z,cfg,mesh=True)
    if not complete_checks(M,full,cfg,mesh=False):
        raise ArithmeticError(("The true accepted complete global-pressure parent failed reconstruction",full["report"]))
    grid_maps=[];loads=[];values=[];base_reports=[]
    new_parent_solves=sum(not item.get('retained_load_member') for item in cfg['global_grid_inputs'])
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        if item.get("retained_load_member"):
            saved=dict(np.load(B.named(root,item["retained_load_member"])))
            ids=np.asarray(saved["parent_flat_ids"],dtype=np.int64)
            if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],dtype=np.int64)):
                raise ArithmeticError(("The retained load changed the exact original material scatter",j))
            if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
                raise ArithmeticError(("A retained load belongs to a different actual parent",j))
            value=float(saved["whole_degree6_score"])
            if abs(value-item["retained_objective_value"])>1e-12:
                raise ArithmeticError(("The actual global objective did not restore",j,value))
            loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
            values.append(value)
            base_reports.append(dict(grid=j,J=value,restored_without_a_Poisson_solve=True))
        else:
            # This mapping was used on the earlier physical parent. Its old
            # values and gradients are deliberately not loaded as new data.
            reports,newloads=evaluate_new_physical_fields(M,full["F"],[mapping])
            if not valid_global_charts(reports):
                raise ArithmeticError(("The new full-grid parent uniformizer is not oriented",j,reports))
            loads.extend(newloads);values.append(float(reports[0]["J"]))
            base_reports.append(dict(grid=j,**reports[0],first_Poisson_solve_on_this_actual_parent=True))
        grid_maps.append(mapping)
    S.save(out/"actual-global-two-finer-grid-parent-prices.json",base_reports)
    S.emit("ACTUAL_GLOBAL_TWO_FINER_GRID_PARENT",dict(reports=base_reports,
        prior_parent_Poisson_solves_repeated=0,new_full_grid_solves_on_current_parent=new_parent_solves))
    values=np.asarray(values)
    mi=B.restored_material_ids(parent["metric_sites"])
    gi=B.restored_material_ids(parent["geometry_sites"])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("A completed parent working station was dropped")
    initial=dict(actual_complete_parent=full["report"],whole_global_objective_values=values.tolist(),
        global_parent_native_run=cfg["global_parent_native_run"],physical_sites=M.n,
        old_metric_sites_retained=len(mi),old_geometry_sites_retained=len(gi),
        old_actual_global_Poisson_solves_repeated=0,new_finer_grid_Poisson_solves_on_this_parent=new_parent_solves,
        prior_joint_steps_restored=cfg["restored_joint_steps"],
        prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
        diagnostic_metric_is_not_the_optimization_target=True,
        physical_and_diameter_parameters=len(M.active),
        original_hard_shapes_Q_density_and_modulus_fixed=True,
        continuous_metric_and_reach_certification_not_claimed=True)
    S.save(out/"actual-global-physical-initial.json",initial)
    S.emit("ACTUAL_GLOBAL_PHYSICAL_FOCAL_INITIAL",initial)
    history=[];accepted=0;stop="configured actual global physical step count";global_reports=base_reports
    # Keep the newly priced full-grid parent even if a later solve fails.
    for j,item in enumerate(loads):
        np.savez_compressed(out/("initial-two-finer-grid-world-load-%d.npz"%j),
            parent_flat_ids=item["parent_flat_ids"],world_gradient=item["world_gradient"],
            whole_degree6_score=values[j],physical_vertices=full["F"][item["parent_flat_ids"],0],
            material_rows=np.asarray(grid_maps[j]["material_rows"]),
            material_angle_ids=np.asarray(grid_maps[j]["material_angle_ids"]))
    np.savez_compressed(out/"initial-two-finer-grid-physical-coefficients.npz",
        parameters=z,metric_sites=mi,geometry_sites=gi,global_objective_values=values,
        new_global_physical_steps_accepted=0,
        prior_joint_steps_restored=cfg["restored_joint_steps"],
        prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
        physical_active_ids=M.active)
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="configured original scientific job budget";break
        gradients,pullback=pull_world_loads(M,loads)
        S.save(out/("actual-world-pressure-pullback-%03d.json"%outer),pullback)
        np.savez_compressed(out/("actual-global-objective-coefficients-%03d.npz"%outer),
            gradients=gradients,values=values,at_parameters=z,physical_active_ids=M.active)
        pilot_state=GeometryState(K.AffineView(M,mi,gi),z)
        pilot,pilot_report=solve_global_cone(pilot_state,cfg,gradients,values,False)
        S.save(out/("actual-global-weight-pilot-%03d.json"%outer),pilot_report)
        S.emit("ACTUAL_GLOBAL_PHYSICAL_WEIGHT_PILOT",dict(outer=outer,**pilot_report))
        if pilot is None:
            stop="The new physical pilot did not pass its solver status or original-scale direction gates; see the retained report";break
        np.savez_compressed(out/("actual-global-weight-pilot-%03d.npz"%outer),direction=pilot,at_parameters=z)
        K.update_weights(M,full,pilot,"new common two-finer-grid global-pressure pilot; no physical update accepted")
        exchanges=[];direction=None;linear=None
        for exchange in range(cfg["maximum_same_base_exchanges"]):
            if exchange and time.perf_counter()-began>cfg["seconds_budget"]:break
            state=GeometryState(K.AffineView(M,mi,gi),z)
            direction,conic=solve_global_cone(state,cfg,gradients,values,True)
            if direction is None:
                failure=dict(exchange=exchange,cone=conic)
                exchanges.append(failure)
                S.save(out/("actual-global-focal-exchanges-%03d.json"%outer),exchanges)
                S.emit("ACTUAL_GLOBAL_PHYSICAL_FOCAL_CONE_REJECTED",dict(outer=outer,**failure))
                break
            np.savez_compressed(out/("actual-global-focal-direction-%03d-%02d.npz"%(outer,exchange)),
                direction=direction,at_parameters=z,metric_sites=mi,geometry_sites=gi)
            # Q and lambda are fixed diagnostics. The arbitrary finite log
            # epigraph is not an acceptance condition for the global goal.
            linear,_,score=K.full_linear_check(M,full,direction,10.,cfg)
            fresh=B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                cfg["full_linear_exchange_tolerance"],M.cut_groups)
            record=dict(exchange=exchange,cone=conic,all_actual_geometry=linear,
                        new_geometry_sites=fresh.tolist())
            exchanges.append(record);gi=np.unique(np.r_[gi,fresh]).astype(np.int64)
            S.save(out/("actual-global-focal-exchanges-%03d.json"%outer),exchanges)
            S.emit("ACTUAL_GLOBAL_PHYSICAL_SAME_BASE_EXCHANGE",dict(outer=outer,**record))
            if not len(fresh):break
        if direction is None:
            # A rejected/unsolved conic iterate is never used. The separate
            # solved physical pilot already passed the original cone audits.
            # Its ACTUAL full displacement is now clipped by the same finite
            # focal theorem and all true scalar checks on every material site.
            direction=np.array(pilot,copy=True)
            K.assert_affine_direction(M,direction)
            linear,_,score=K.full_linear_check(M,full,direction,10.,cfg)
            fresh=B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                cfg["full_linear_exchange_tolerance"],M.cut_groups)
            gi=np.unique(np.r_[gi,fresh]).astype(np.int64)
            fallback=dict(outer=outer,source="separately solved and audited common physical pilot",
                full_field_finite_focal_safeguard=linear,new_geometry_sites=fresh.tolist(),
                no_rejected_solver_iterate_used=True)
            S.save(out/("actual-full-field-pilot-safeguard-%03d.json"%outer),fallback)
            S.emit("ACTUAL_GLOBAL_PHYSICAL_TRUE_PILOT_SAFEGUARD",fallback)
            np.savez_compressed(out/("actual-full-field-pilot-safeguard-%03d.npz"%outer),
                direction=direction,at_parameters=z,metric_sites=mi,geometry_sites=gi)
        guard=float(linear["full_linear_geometry_and_trust_factor"])
        slopes=gradients@direction;trials=[];chosen=None;nextloads=None;nextreports=None
        extra=[];old_values=values.copy()
        for attempt in range(cfg["line_search_steps"]):
            factor=guard*2.**(-attempt)
            if factor<=cfg["minimum_trial_factor"]:break
            try:
                cand=K.full_state(M,z+factor*direction,cfg,mesh=False)
                trial=dict(factor=factor,actual_complete_geometry=cand["report"])
                trial["all_original_geometry_and_hard_checks"]=complete_checks(M,cand,cfg,mesh=False)
                if not trial["all_original_geometry_and_hard_checks"]:
                    extra.extend(B.largest_ids(cand["gscore"],cfg["nonlinear_new_sites"]).tolist())
                    trials.append(trial);continue
                trial["all_original_complete_meshes"]=complete_checks(M,cand,cfg,mesh=True)
                if not trial["all_original_complete_meshes"]:
                    trials.append(trial);continue
                dF,_,_,dd=M.variation(direction,z)
                finite=K.full_reserve(M,full).actual_step_report(factor*dF,.1*factor*dd)
                trial["actual_complete_finite_focal_check"]=finite
                if finite["trust_or_radius_failures"] or finite["inner_pass_but_actual_fail"] or finite["minimum_proved_matrix_difference"]< -2e-10:
                    raise ArithmeticError(("The complete actual finite-focal check failed",finite))
                reports,newloads=evaluate_new_physical_fields(M,cand["F"],grid_maps)
                newvalues=np.asarray([r["J"] for r in reports])
                trial.update(actual_global_charts=reports,actual_global_objective_values=newvalues.tolist(),
                    actual_common_normalized_decrease=((old_values-newvalues)/old_values).tolist(),
                    actual_all_global_charts_valid=valid_global_charts(reports))
                decreasing=np.all(newvalues<old_values+cfg["global_armijo_fraction"]*factor*slopes)
                trial["all_true_global_objectives_decrease"]=bool(decreasing)
                trials.append(trial)
                if not decreasing or not trial["actual_all_global_charts_valid"]:continue
                z=z+factor*direction;full=cand;values=newvalues;loads=newloads
                global_reports=reports;accepted+=1;chosen=factor;break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
                trials.append(dict(factor=factor,error=repr(error)))
        gi=np.unique(np.r_[gi,np.asarray(extra,dtype=np.int64)]).astype(np.int64)
        rec=dict(outer=outer,new_global_physical_steps_accepted=accepted,accepted_factor=chosen,
            old_global_objective_values=old_values.tolist(),new_global_objective_values=values.tolist(),
            exact_directional_derivatives=slopes.tolist(),same_base_exchanges=exchanges,trials=trials,
            complete_diagnostic_metric=full["report"]["metric"])
        history.append(rec)
        np.savez_compressed(out/"latest-global-physical-coefficients.npz",
            parameters=z,metric_sites=mi,geometry_sites=gi,global_objective_values=values,
            new_global_physical_steps_accepted=accepted,prior_joint_steps_restored=cfg["restored_joint_steps"],
            prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
            total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
            physical_active_ids=M.active)
        for j,item in enumerate(loads):
            np.savez_compressed(out/("latest-global-world-load-%d.npz"%j),
                parent_flat_ids=item["parent_flat_ids"],world_gradient=item["world_gradient"],
                whole_degree6_score=values[j],physical_vertices=full["F"][item["parent_flat_ids"],0],
                material_rows=np.asarray(grid_maps[j]["material_rows"]),
                material_angle_ids=np.asarray(grid_maps[j]["material_angle_ids"]))
        S.save(out/"actual-global-physical-history.json",history)
        S.emit("ACTUAL_GLOBAL_PHYSICAL_FOCAL_UPDATE",rec)
        if chosen is None:
            stop="No trial passed all actual common-price, finer-chart, physical and hard conditions; see every separate recorded condition"
            break
    # Persist the last failed attempt too, even if no subsequent step exists.
    S.save(out/"actual-global-physical-history.json",history)
    export_complete(M,data,full,z,cfg,out,accepted,values)
    result=dict(seconds=time.perf_counter()-began,initial=initial,final_full=full["report"],
        whole_global_objective_values=values.tolist(),final_global_charts=global_reports,
        new_global_physical_steps_accepted=accepted,prior_joint_steps_restored=cfg["restored_joint_steps"],
        prior_global_physical_steps_restored=cfg["restored_global_physical_steps"],
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        metric_sites=len(mi),geometry_sites=len(gi),stop=stop,
        two_finer_discrete_global_objectives_are_not_a_continuous_error_certificate=True,
        diagnostic_Q_and_lambda_were_not_optimized=True,
        full_parameter_values_not_frozen=True,continuous_changed_geometry_not_certified=True,
        continuous_sphere_diffeomorphism_not_certified=True,moving_panel_not_certified_for_changed_shape=True,
        completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_GLOBAL_PHYSICAL_FOCAL_RESULT",result)

def export_complete(M,data,full,z,cfg,out,accepted,values):
    A,B,a,d=M.split(z)
    if hasattr(M,"export_material_six"):
        physical_normalized,physical_raw,q_raw,y_raw=M.export_material_six(full["F"],full["metric"].Q,full["Y"])
    else:
        physical_normalized=full["F"]
        physical_raw=S.transform_six(full["F"],M.Linv)
        q_raw=S.transform_six(full["metric"].Q,M.Linv)
        y_raw=S.transform_six(full["Y"],M.Linv)
    # Q and the density have zero increments in this physical-only solve.
    # Copy the original complete material Q jets exactly instead of applying
    # an unnecessary inverse second-coordinate transform to their large raw Hessians.
    if np.max(abs(B),initial=0.)>1e-15 or np.max(abs(a),initial=0.)>1e-15:
        raise ArithmeticError("A frozen diagnostic coordinate or density was changed")
    q_raw=np.concatenate((np.asarray(data["Q_six_global_rows"]).reshape(-1,6,3),
                          np.asarray(data["Q_pole_six"])))
    y_raw=q_raw.copy()
    fields={key:np.asarray(data[key]) for key in data.files if not key.startswith("canonical_")}
    radial_snapshot=M.radial.snapshot(a)
    fields.update(world_six_global_rows=physical_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
        pole_six=physical_raw[-2:],world_normal=full["geometry"].N[:M.ring_count].reshape(M.nr,M.na,3),
        V=full["F"][:,0],F=M.faces,physical_six_normalized=physical_normalized,source_chart_transform=M.L,
        Q_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),Q_pole_six=q_raw[-2:],
        Q_vertex=q_raw[:,0],raw_Y_six_global_rows=q_raw[:M.ring_count].reshape(M.nr,M.na,6,3),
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
        real_global_uniformizers_priced_independently_on_two_finer_material_grids=True)
    np.savez_compressed(out/"complete-actual-two-finer-pressure-sphere-with-full-field-finite-focal-safeguards.npz",**fields)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
