"""Enlarge the actual material chart by one exact cardinal subdivision.

Only the unique returned complete field is consumed. The physical field,
all points and all contact pairs are unchanged. Exact rational refinement
preserves the old real spline; one final binary rounding is paid by a
whole-domain C1 perturbation of the retained inverse certificate.
"""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from flint import arb,ctx
import all_material_one_radial_driver as R
import exact_cardinal_refinement as Refine
from bernstein_control_tools import binary,float_above,float_below

D,E,C,K,P=R.D,R.E,R.C,R.K,R.P

def transfer_inverse(model,prior,rounding,out):
    old_precision=ctx.prec;ctx.prec=max(old_precision,192)
    try:
        if not prior.get("full_disk_C2_diffeomorphism_certified"):
            raise ArithmeticError("The actual parent has no global inverse certificate")
        m=binary(prior["minimum_global_singular_value_lower"])
        lo,hi=prior["radial_scale_interval"]
        a,b=binary(lo),binary(hi)
        sigma=arb((a+b)/2,(b-a)/2)
        extension=binary(model.carrier.extension);transition=binary(model.carrier.transition)
        core=(-sigma*(extension+transition)).exp()
        cutoff_gradient=(arb(15)/8)/(sigma*transition*core)
        eta=binary(rounding["maximum_cardinal_vector_coefficient_rounding_error_upper"])
        derivative_error=(arb(2).sqrt()*model.material_chart.cells+cutoff_gradient)*eta
        lower=m-derivative_error
        if not lower>0:
            raise ArithmeticError("The actual rounding exceeded the saved inverse margin")
        parameters=out/"actual-refined-material-base-chart.npz"
        np.savez_compressed(parameters,
            material_chart_cells=model.material_chart.cells,
            material_chart_coefficients=model.material_chart.coefficients,
            period=model.period,extension=model.carrier.extension,transition=model.carrier.transition)
        proof=dict(parameter_member=parameters.name,
            parameter_sha256=hashlib.sha256(parameters.read_bytes()).hexdigest(),
            exact_base_parameter_identity_sha256=E.base_chart_identity(model),
            full_disk_C2_diffeomorphism_certified=True,
            chart_cells=model.material_chart.cells,
            minimum_global_singular_value_lower=float_below(lower),
            minimum_global_jacobian_determinant_lower=float_below(lower*lower),
            global_inverse_Lipschitz_constant_upper=float_above(1/lower),
            radial_scale_interval=[lo,hi],
            exact_identity_on_the_whole_open_cylindrical_collar=True,
            both_binary_runtime_and_exact_2pi_over_period_scales_enclosed=True,
            proof_method="exact rational cardinal subdivision plus directed C1 rounding perturbation",
            previous_parameter_sha256=prior["parameter_sha256"],
            previous_base_parameter_identity_sha256=prior["exact_base_parameter_identity_sha256"],
            previous_singular_value_lower=float(prior["minimum_global_singular_value_lower"]),
            new_whole_base_chart_derivative_perturbation_upper=float_above(derivative_error),
            whole_cutoff_gradient_upper=float_above(cutoff_gradient),
            coefficient_rounding_report=rounding,
            every_straight_intermediate_base_chart_has_positive_jacobian=True,
            compact_support_and_degree_one_give_the_global_inverse=True,
            original_refined_certificate_reused=False,
            previous_inverse_certificate_not_recomputed=True,
            all_unchanged_compact_material_map_factors_remain_certified=True,
            precision_bits=ctx.prec,
            physical_geometry_or_common_metric_certified=False,completion_claimed=False)
        (out/"current-base-chart-certificate.json").write_text(json.dumps(proof,indent=2,allow_nan=False)+"\n")
        model.chart_certificates[E.base_chart_identity(model)]=proof
        return proof
    finally:ctx.prec=old_precision

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True);cfg=dict(cfg)
    path=root/cfg["parent_member"]
    with np.load(path) as data:parent={key:np.asarray(data[key]).copy() for key in data.files}
    if int(parent["total_joint_steps"])!=cfg["expected_prior_joint_steps"]:
        raise ArithmeticError("The actual joint parent changed")
    cfg["_retained_radial_snapshot"]=str(path)
    if cfg["diameter_bound"]!=float(parent["diameter_bound"]):
        raise ArithmeticError("The actual diameter changed")
    if not np.array_equal(parent["waist_parameters"],np.asarray(cfg["waist_parameters"])):
        raise ArithmeticError("The actual closed-waist parameters changed")
    model=P.DiskModel(root,cfg);model.cfg=cfg
    if model.added_original_material_points or model.parent_north_count!=model.north_count:
        raise ArithmeticError("A representation refinement cannot drop or add true material feet")
    model.physical_size=model.size;model.prior_joint_steps=int(parent["total_joint_steps"])
    D.restore_remembered_contacts(model,path,cfg)
    full=model.complete();model.radial=D.RadialMetric(model,full,cfg)
    old_cells=int(parent["material_chart_cells"])
    base=C.C2DiskMaterialChart(model,old_cells,np.asarray(parent["material_chart_coefficients"]).copy())
    maps=[K.CompactDiskMap.restore(q) for q in json.loads(str(parent["material_map_composition_json"]))]
    model.material_chart=K.ComposedDiskChart(base,maps)
    prior,_=R.restore_current_base_proof(model,parent,root)
    R.frozen_parameters(model,parent)
    full=D.complete_metric(model,full,cfg);initial=full["report"].copy()
    for key,value in cfg["expected_parent_geometry"].items():
        error=abs(float(initial[key])-float(value))
        if error>cfg["parent_geometry_restore_tolerance"]*max(1.,abs(value)):
            raise ArithmeticError(("The actual full physical geometry changed",key,error))
    if abs(initial["maximum_absolute_radial_log_gram_error"]-cfg["expected_parent_log_peak"])>cfg["parent_geometry_restore_tolerance"]:
        raise ArithmeticError("The complete current metric did not restore")
    old_Q=full["metric_target"]["Q"]
    refined,rounding=Refine.refine_coefficients(model.material_chart.coefficients,old_cells)
    fine_cells=2*old_cells
    if fine_cells!=cfg["new_material_chart_cells"]:
        raise ArithmeticError("Only the requested single nested refinement may run")
    fine_base=C.C2DiskMaterialChart(model,fine_cells,refined)
    model.material_chart=K.ComposedDiskChart(fine_base,maps)
    cfg["material_chart_cells"]=fine_cells
    proof=transfer_inverse(model,prior,rounding,out)
    current=D.complete_metric(model,dict(full,report=initial.copy()),cfg)
    jet_errors=np.max(abs(current["metric_target"]["Q"]-old_Q),axis=(0,2))
    if float(np.max(jet_errors))>cfg["refinement_actual_two_jet_tolerance"]:
        raise ArithmeticError(("The true complete refined chart does not match its parent",jet_errors.tolist()))
    metric_difference=abs(current["report"]["maximum_absolute_radial_log_gram_error"]-
                          initial["maximum_absolute_radial_log_gram_error"])
    if metric_difference>cfg["parent_geometry_restore_tolerance"]:
        raise ArithmeticError("The new full-bank metric exceeds the allowed representation change")
    for key in R.GEOMETRY_KEYS:
        if current["report"][key]!=initial[key]:
            raise ArithmeticError(("A material representation change moved the physical field",key))
    compared=dict(parent,material_chart_cells=np.asarray(fine_cells),
        material_chart_coefficients=refined)
    R.frozen_parameters(model,compared)
    values={key:np.asarray(value).copy() for key,value in parent.items()}
    prior_refinements=int(parent.get("material_chart_representation_refinement_count",0))
    values.update(material_chart_cells=np.asarray(fine_cells),material_chart_coefficients=refined,
        actual_base_chart_certificate_json=np.asarray(json.dumps(proof,separators=(",",":"))),
        complete_material_chart_continuously_certified=True,
        material_chart_representation_refinement_count=prior_refinements+1,
        new_material_chart_representation_refinements=1,
        radial_log_density_coefficients=model.radial.coefficients,
        full_north_disk_log_density=current["log_radial_density"],
        full_north_disk_material_chart_six=current["metric_target"]["Q"],
        full_north_disk_pulled_back_common_metric=current["metric_target"]["target"],
        prior_joint_steps=model.prior_joint_steps,new_joint_steps=0,new_accepted_steps=0,
        prior_material_only_steps=int(parent["total_material_only_steps"]),
        material_only_steps_accepted=0,
        representation_refinement_does_not_repair_geometry_or_count_as_optimization=True)
    np.savez_compressed(out/"latest-actual-C2-complete-field-with-the-nested-material-chart.npz",**values)
    result=dict(initial=initial,final=current["report"],coefficient_refinement=rounding,
        exact_current_base_chart_certificate=proof,
        whole_retained_chart_two_jet_differences=jet_errors.tolist(),
        whole_same_bank_metric_peak_change=metric_difference,
        old_chart_cells=old_cells,new_chart_cells=fine_cells,
        new_independent_chart_parameters=model.material_chart.size,
        total_joint_steps=model.prior_joint_steps,total_geometry_steps=int(parent["total_geometry_steps"]),
        total_material_only_steps=int(parent["total_material_only_steps"]),
        new_physical_steps=0,new_material_optimization_steps=0,new_representation_refinements=1,
        all_actual_material_check_points=len(model.z),actual_material_maps=len(maps),
        current_physical_geometry_feasible=bool(
            initial["maximum_actual_dimensionless_geometry_violation"]<=cfg["actual_geometry_tolerance"]
            and initial["nonpositive_actual_disk_faces"]==0),
        actual_failed_contact_pairs_retained=len(model.retained_ball_pair_keys),
        physical_coefficients_waist_D_radius_and_every_old_foot_unchanged=True,
        saved_old_inverse_proof_reused_with_its_new_rounding_bound=True,
        no_old_PDE_cone_physical_step_or_inverse_certificate_repeated=True,
        seconds=time.perf_counter()-began,completion_claimed=False)
    D.save(out/"summary.json",result);D.emit("ACTUAL_C2_NESTED_MATERIAL_SPACE_RESULT",**result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
