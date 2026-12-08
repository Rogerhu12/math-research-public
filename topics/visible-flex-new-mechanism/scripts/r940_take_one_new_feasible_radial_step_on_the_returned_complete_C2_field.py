"""One new exact finite radial minimax at a returned complete physical field.

The physical field, all complete material maps, the base chart, every
material foot and all geometry are retained bit for bit. A scalar radial
step never counts as a physical or joint step. An infeasible incoming
geometry is explicitly still infeasible; changing its metric is no repair.
"""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
import all_material_physical_driver as D
import retained_material_point_model as E
import disk_material_chart as C
import finite_material_maps as K

P=D.P
GEOMETRY_KEYS=(
    "maximum_actual_dimensionless_geometry_violation","max_abs_curvature",
    "min_gram_eigenvalue","diameter_centered_upper","inside_ball_diameter_upper",
    "min_capsule_support","min_opposite_ball_clearance",
    "min_ordinary_ball_clearance","nonpositive_actual_disk_faces",
    "minimum_actual_oriented_face","minimum_true_disk_radius_squared_gram")
BASE_KEYS=("material_chart_cells","material_chart_coefficients","period","extension","transition")

def restore_current_base_proof(model,parent,root):
    proof=json.loads(str(parent["actual_base_chart_certificate_json"]))
    if not isinstance(proof,dict) or not proof.get("full_disk_C2_diffeomorphism_certified"):
        raise ArithmeticError("The actual current base chart lacks its retained global proof")
    if proof.get("original_refined_certificate_reused"):
        path=root/"certified-original-base-parameters.npz"
    else:
        path=root/Path(proof["parameter_member"]).name
    if hashlib.sha256(path.read_bytes()).hexdigest()!=proof["parameter_sha256"]:
        raise ArithmeticError("The actual current base proof parameter bytes changed")
    with np.load(path) as certified:
        for key in BASE_KEYS:
            if not np.array_equal(certified[key],parent[key]):
                raise ArithmeticError(("A certificate belongs to a different actual chart",key))
    identity=E.base_chart_identity(model)
    if proof.get("exact_base_parameter_identity_sha256")!=identity:
        raise ArithmeticError("The actual current base identity changed")
    model.chart_certificates[identity]=proof
    return proof,path

def frozen_parameters(model,parent):
    actual=dict(coefficients=model.field.coefficients,cells=model.field.cells,
        period=model.period,h=model.carrier.h,extension=model.carrier.extension,
        transition=model.carrier.transition,outward_sign=model.carrier.outward_sign,
        reflections=model.reflections,waist_parameters=model.waist_parameters,
        material_chart_cells=model.material_chart.cells,
        material_chart_coefficients=model.material_chart.coefficients,
        diameter_bound=model.d,radius=model.r,
        supplementary_disk_points=model.supplementary_disk_points,
        retained_pair_north_count=model.north_count,material_metric_check_points=model.z)
    for key,value in actual.items():
        if not np.array_equal(np.asarray(value),parent[key]):
            raise ArithmeticError(("The supposedly fixed physical or material field changed",key))
    maps=json.loads(str(parent["material_map_composition_json"]))
    if [q.saved() for q in model.material_chart.maps]!=maps:
        raise ArithmeticError("An entire actual compact material map changed")
    pairs=sorted(model.retained_ball_pair_keys)
    old=sorted(zip(map(str,parent["retained_ball_pair_kinds"]),
                   map(int,parent["retained_ball_pair_first"]),
                   map(int,parent["retained_ball_pair_second"])))
    if pairs!=old:raise ArithmeticError("An original-material contact pair changed")
    return dict(bitwise_fixed_parameter_members=sorted(actual),
        complete_ordered_map_count=len(maps),retained_actual_contact_pairs=len(pairs),
        no_physical_geometry_step_and_no_base_chart_step=True)

def export(model,parent,full,accepted,out):
    values={key:np.asarray(value).copy() for key,value in parent.items()}
    before=int(parent.get("total_material_only_steps",0))
    values.update(radial_log_density_coefficients=model.radial.coefficients,
        full_north_disk_log_density=full["log_radial_density"],
        full_north_disk_material_chart_six=full["metric_target"]["Q"],
        full_north_disk_pulled_back_common_metric=full["metric_target"]["target"],
        prior_material_only_steps=before,material_only_steps_accepted=int(accepted),
        total_material_only_steps=before+int(accepted),
        prior_joint_steps=int(parent["total_joint_steps"]),new_joint_steps=0,
        new_accepted_steps=0,
        current_finite_geometry_passes_original_gate=bool(
            full["report"]["maximum_actual_dimensionless_geometry_violation"]<=
                model.cfg["actual_geometry_tolerance"] and
            full["report"]["nonpositive_actual_disk_faces"]==0),
        radial_only_step_does_not_repair_or_reclassify_an_infeasible_physical_input=True)
    np.savez_compressed(out/"latest-actual-C2-complete-field-after-one-feasible-radial-minimax.npz",**values)

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True);cfg=dict(cfg)
    path=root/cfg["parent_member"]
    with np.load(path) as data:parent={key:np.asarray(data[key]).copy() for key in data.files}
    cfg["_retained_radial_snapshot"]=str(path)
    for key,value in (("diameter_bound",float(parent["diameter_bound"])),
                      ("waist_parameters",parent["waist_parameters"].tolist())):
        if cfg[key]!=value:raise ArithmeticError(("The current physical input differs",key))
    if int(parent["total_joint_steps"])!=cfg["expected_prior_joint_steps"]:
        raise ArithmeticError("The current physical joint count changed")
    model=P.DiskModel(root,cfg);model.cfg=cfg
    if model.added_original_material_points or model.parent_north_count!=model.north_count:
        raise ArithmeticError("A scalar radial step cannot silently introduce new geometry")
    model.physical_size=model.size
    model.prior_joint_steps=int(parent["total_joint_steps"])
    D.restore_remembered_contacts(model,path,cfg)
    full=model.complete()
    model.radial=D.RadialMetric(model,full,cfg)
    base=C.C2DiskMaterialChart(model,int(parent["material_chart_cells"]),
        np.asarray(parent["material_chart_coefficients"]).copy())
    maps=json.loads(str(parent["material_map_composition_json"]))
    model.material_chart=K.ComposedDiskChart(base,[K.CompactDiskMap.restore(q) for q in maps])
    proof,proof_parameters=restore_current_base_proof(model,parent,root)
    baseline_audit=frozen_parameters(model,parent)
    full=D.complete_metric(model,full,cfg)
    initial=full["report"].copy()
    for key,value in cfg["expected_parent_geometry"].items():
        error=abs(float(initial[key])-float(value))
        if error>cfg["parent_geometry_restore_tolerance"]*max(1.,abs(value)):
            raise ArithmeticError(("The whole current physical field did not restore",key,error))
    old_peak=float(initial["maximum_absolute_radial_log_gram_error"])
    if abs(old_peak-cfg["expected_parent_log_peak"])>cfg["parent_geometry_restore_tolerance"]:
        raise ArithmeticError("The whole current pulled-back metric did not restore")
    geometric_feasible=bool(initial["maximum_actual_dimensionless_geometry_violation"]<=
        cfg["actual_geometry_tolerance"] and initial["nonpositive_actual_disk_faces"]==0)
    D.emit("ACTUAL_C2_NEW_RADIAL_COMPLETE_INPUT",physical_joint_steps=model.prior_joint_steps,
        prior_material_only_steps=int(parent.get("total_material_only_steps",0)),
        full_north_stations=len(model.z),initial=initial,
        full_frozen_field_audit=baseline_audit,
        current_physical_geometry_feasible=geometric_feasible,
        any_incoming_geometry_violation_remains_a_separate_physical_repair_obligation=True)
    old=model.radial.coefficients.copy()
    coefficients,lp=K.radial_minimax_on_actual_points(model,full["W"],model.z,
        cfg["radial_coefficient_step_trust"],cfg["material_radial_raw_tolerance"])
    D.save(out/"new-original-tolerance-radial-lp.json",lp)
    accepted=False;candidate=None
    if coefficients is not None:
        model.radial.coefficients=np.asarray(coefficients).copy()
        trial=D.complete_metric(model,dict(full,report=initial.copy()),cfg)
        candidate=trial["report"].copy()
        # The independent complete two-tensor evaluation must improve on
        # the identical retained point bank; no old small-grid comparison.
        accepted=bool(candidate["maximum_absolute_radial_log_gram_error"]<
            old_peak-cfg["material_minimum_decrease"])
        for key in GEOMETRY_KEYS:
            if candidate[key]!=initial[key]:
                raise ArithmeticError(("A radial-only step changed physical geometry",key))
        frozen_parameters(model,parent)
        if accepted:full=trial
        else:model.radial.coefficients=old
    if not accepted:
        full=D.complete_metric(model,dict(full,report=initial.copy()),cfg)
    frozen_parameters(model,parent)
    export(model,parent,full,accepted,out)
    result=dict(initial=initial,candidate=candidate,final=full["report"],
        radial_lp=lp,accepted_material_only_steps=int(accepted),new_physical_steps=0,
        total_joint_steps=model.prior_joint_steps,
        total_geometry_steps=int(parent["total_geometry_steps"]),
        total_material_only_steps=int(parent.get("total_material_only_steps",0))+int(accepted),
        actual_material_maps=len(model.material_chart.maps),
        all_actual_material_check_points=len(model.z),
        current_physical_geometry_feasible=geometric_feasible,
        finite_geometry_repair_required=not geometric_feasible,
        complete_current_base_chart_certificate=proof,
        all_physical_and_material_parameters_bitwise_fixed_except_radial_density=True,
        unchanged_original_radial_constraint_tolerance=cfg["material_radial_raw_tolerance"],
        original_optimizer_not_reclassified=True,old_rejected_LP_not_replayed=True,
        physical_joint_step_counter_unchanged=True,
        no_common_continuous_metric_claimed=True,completion_claimed=False,
        seconds=time.perf_counter()-began)
    D.save(out/"summary.json",result);D.emit("ACTUAL_C2_NEW_FEASIBLE_RADIAL_RESULT",**result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
