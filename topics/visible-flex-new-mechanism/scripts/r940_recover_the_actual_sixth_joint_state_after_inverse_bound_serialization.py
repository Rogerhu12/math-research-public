"""Recover the one actually accepted joint state interrupted during serialization.

No cone direction or rejected trial is recomputed. The world was already
saved after the sixth acceptance; the comparison bundle was still at five.
"""
import hashlib,json,shutil,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from actual_local_world import ExactPrimitiveGamma
from actual_old_world_optimizer import invsqrt,prices
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier
from free_complete_radial_comparison import FreeRadialComparison,curvature
from fixed_core_comparison_maps import compose_layer,rational_layer_certificate
from prior_physical_world import merit,new_bank,hot,scalars

def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def read_npz(path):
    with np.load(path,allow_pickle=False) as f:return {k:np.asarray(f[k]) for k in f}
def state_id(base,free,layers,parameter,D,r):
    h=hashlib.sha256()
    for a in (base,free,np.asarray(layers),parameter,np.asarray([D,r])):
        v=np.ascontiguousarray(a);h.update(str(v.shape).encode());h.update(v.tobytes())
    return h.hexdigest()
def positive_dyadic_lower(value):
    if not 0<value<=1:raise ArithmeticError("The actual inverse product is outside (0,1]")
    for bits in (256,512,1024,2048,4096):
        numerator=(value.numerator<<bits)//value.denominator
        if numerator:
            lower=Fraction(numerator,1<<bits)
            if not 0<lower<=value or value-lower>=Fraction(1,1<<bits):
                raise ArithmeticError("The directed dyadic inverse bound is invalid")
            return lower,dict(dyadic_bits=bits,positive_certified_lower=True,
                no_upward_rounding=True,strict_absolute_loss_below_two_to_minus_bits=True,
                exact_product_numerator_bits=value.numerator.bit_length(),
                exact_product_denominator_bits=value.denominator.bit_length())
    raise ArithmeticError("The positive inverse bound needs a larger explicit representation")

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();failed=root/"failed-parent"
    effective=json.loads((failed/"resolved-effective-input.json").read_text())
    native=json.loads((failed/"receipt.json").read_text())
    if native["status"]!="failed" or native["source_blob"]!=cfg["failed_source_blob"] or native["trigger"]!=cfg["failed_trigger"]:
        raise ArithmeticError("The known interrupted parent identity changed")
    if native["config_sha256"]!=sha(failed/"resolved-effective-input.json"):
        raise ArithmeticError("The interrupted run's actual effective input changed")
    if native["outer_wall_ns_including_import"]<effective["seconds_budget"]*10**9:
        raise ArithmeticError("The original science budget was not exhausted; recovery scope needs review")
    for key in ("world","primitive","target","layers","bridge","shoulder"):
        if sha(root/effective[key+"_member"])!=effective[key+"_sha256"]:
            raise ArithmeticError("An unchanged actual construction input changed: "+key)
    world_path=failed/"actual-genuine-quartic-shoulder-and-Cartesian-cap-world.npz"
    world=read_npz(world_path)
    oldbundle=read_npz(failed/"actual-complete-fixed-core-comparison-chart-and-metric.npz")
    oldpair=json.loads((failed/"actual-true-joint-world-and-comparison-pair.json").read_text())
    history=json.loads((failed/"actual-true-joint-XIQgD-history.json").read_text())
    direction=read_npz(failed/"actual-true-joint-diameter-direction-005.npz")
    if len(history)!=5 or sum(bool(v.get("accepted")) for v in history)!=5:
        raise ArithmeticError("The five successfully serialized acceptances changed")
    if int(world["accepted_joint_XYZ_Q_g_steps"])!=6 or int(world["accepted_new_world_steps"])!=34:
        raise ArithmeticError("The saved physical world is not the actual sixth accepted world")
    if str(world["immediate_parent_world_sha256"])!=effective["continued_world_sha256"]:
        raise ArithmeticError("The actual physical parent changed")
    if str(oldbundle["actual_frozen_world_sha256"])!=oldpair["world_sha256"]:
        raise ArithmeticError("The old complete comparison pair binding changed")
    if sha(failed/"actual-complete-fixed-core-comparison-chart-and-metric.npz")!=oldpair["comparison_sha256"]:
        raise ArithmeticError("The last fully serialized comparison bundle changed")
    oldextra=[v.copy() for v in oldbundle["new_layer_coefficients"]]
    if len(oldextra)!=66 or not np.array_equal(oldbundle["metric_parameter"],direction["parent_metric_parameter"]):
        raise ArithmeticError("The saved sixth direction does not start at the returned 66-layer tensor")
    oldD=float(direction["parent_diameter_bound"]);oldr=float(direction["parent_normal_radius"])
    previous_id=state_id(world["outer_base_coefficients"],direction["parent_free_world_coefficients"],
                         oldextra,oldbundle["metric_parameter"],oldD,oldr)
    if previous_id!=oldpair["actual_joint_state_sha256"] or previous_id!=str(oldbundle["actual_joint_state_sha256"]):
        raise ArithmeticError("The saved direction's exact parent state identity does not match")
    D=float(world["diameter_bound"]);r=float(world["normal_radius"])
    candidates=[]
    for power in range(effective["line_search_steps"]):
        alpha=2.**(-power)
        if (np.array_equal(world["free_world_coefficients"],
             direction["parent_free_world_coefficients"]+alpha*direction["world_coefficient_increment"]) and
            D==oldD+alpha*float(direction["diameter_increment"]) and
            r==float(np.nextafter(D/10,np.inf))):
            candidates.append(alpha)
    if len(candidates)!=1:raise ArithmeticError(("The accepted real step is not uniquely determined",candidates))
    alpha=candidates[0];step=alpha*direction["material_layer_increment"]
    if not np.any(step):raise ArithmeticError("This recovery expects the actual nonzero sixth material layer")
    parameter=oldbundle["metric_parameter"]+alpha*direction["metric_parameter_increment"]
    extra=oldextra+[step];cells=int(oldbundle["new_layer_cells"]);cutoff=.97
    recovered_id=state_id(world["outer_base_coefficients"],world["free_world_coefficients"],extra,parameter,D,r)
    if recovered_id!=str(world["actual_joint_state_sha256"]):
        raise ArithmeticError("The reconstructed complete comparison is not the actual saved sixth joint state")
    certificate,L=rational_layer_certificate(step,cells,cutoff)
    if L>=1:raise ArithmeticError("The actual saved accepted layer lost its inverse certificate")
    oldlower=Fraction(int(str(oldbundle["full_comparison_sigma_min_lower_numerator"])),
                      int(str(oldbundle["full_comparison_sigma_min_lower_denominator"])))
    lower,rounding=positive_dyadic_lower(oldlower*(1-L))
    certs=json.loads(str(oldbundle["new_layer_certificates_json"]))+[certificate]
    if len(certs)!=67:raise ArithmeticError("The full certificate sequence was split")
    data=read_npz(root/effective["world_member"]);base_layers=read_npz(root/effective["layers_member"])
    bridge=read_npz(root/effective["bridge_member"])
    for key in ("material_chart_coefficients","material_chart_cells","material_map_composition_json","period","extension","transition"):
        if not np.array_equal(data[key],bridge[key]):raise ArithmeticError("The original physical construction Q64 changed")
    chart=CompleteMaterialChart(data,base_layers)
    construction,R=load_target(root,effective,data)
    target=FreeRadialComparison(construction,int(oldbundle["metric_control_count"]),cutoff)
    target.parameter=oldbundle["metric_parameter"].copy()
    if not np.array_equal(target.controls(),oldbundle["metric_control_matrices"]):
        raise ArithmeticError("The previous actual global target controls do not restore")
    target.parameter=parameter.copy();positive=target.exact_positive_control_certificate()
    coordinates=CanonicalNegativeCoordinates(construction,R,effective["lambda"],.45)
    gamma=ExactPrimitiveGamma(root/effective["primitive_member"])
    shoulder=PositionShoulder(root/effective["shoulder_member"],gamma,float(world["exact_Cauchy_height"]))
    field=AdditiveCartesianField(int(world["outer_base_cells"]),world["outer_base_coefficients"],
                                int(world["free_world_cells"]),world["free_world_coefficients"])
    carrier=GenuineShoulderCarrier(field,chart,coordinates,shoulder,float(world["blend_core"]),float(world["blend_end"]))
    orientation=float(world["outward_sign"]);ray=np.asarray(effective["positive_ray_numerators"],float)/2**20
    z=world["complete_full_material_bank"]
    if not np.array_equal(z,oldbundle["complete_comparison_material_bank"]):
        raise ArithmeticError("The full actual parent bank differs")
    work=np.searchsorted(z,world["complete_new_working_points"])
    if not np.array_equal(z[work],world["complete_new_working_points"]):
        raise ArithmeticError("A saved actual sixth-step activity point was lost")
    Q0=chart.six(z);Q=Q0.copy()
    for c in extra:Q=compose_layer(Q,c,cells,cutoff)
    hard=np.sum(Q0[:,0]**2,axis=1)>=cutoff
    if not np.array_equal(Q[hard],Q0[hard]):raise ArithmeticError("The unchanged literal comparison core moved")
    W=carrier.evaluate(z);state=prices(W,invsqrt(target.pullback(Q)),len(z),r,D,orientation,ray)
    if state is None:raise ArithmeticError("The actual sixth accepted physical world lost rank")
    previous=history[-1]["actual_trials"][-1]
    oldmerit=previous["geometry_merit"];olderror=previous["complete_relative_Gram_error"]
    gm=merit(state,r,D,effective["support_floor"]);error=state["complete_relative_Gram_error"]
    accepted=(gm<oldmerit-effective["minimum_geometry_decrease"] and
              error<=olderror+effective["maximum_metric_cost_for_geometry_repair"] and
              error+effective["geometry_objective_weight"]*gm<
                    olderror+effective["geometry_objective_weight"]*oldmerit-1e-6)
    if not accepted:raise ArithmeticError("The saved exact sixth state does not reprice through its original acceptance gate")
    radial=np.unique(np.r_[0.,np.linspace(1e-4,1.,effective["curvature_radial_points"]),
                          np.unique(target.knots),np.unique(target.base.density.model.knots)])
    radial=radial[(radial>=0)&(radial<=1)]
    K=curvature(radial,target.radial_jets(radial))
    if np.max(abs(K))>effective["curvature_safety_factor"]/r**2+effective["maximum_curvature_roundoff"]:
        raise ArithmeticError("The actual saved sixth target fails its original curvature guard")
    # Preserve the actual saved world byte-for-byte. Only the interrupted
    # comparison serialization is completed with a shorter certified lower.
    wp=out/world_path.name;shutil.copyfile(world_path,wp)
    updated=dict(oldbundle)
    updated.update(new_layer_coefficients=np.asarray(extra),new_layer_certificates_json=np.asarray(json.dumps(certs)),
        metric_parameter=parameter,metric_control_matrices=target.controls(),
        complete_comparison_working_points=z[work],complete_comparison_material_bank=z,
        full_comparison_sigma_min_lower_numerator=np.asarray(str(lower.numerator)),
        full_comparison_sigma_min_lower_denominator=np.asarray(str(lower.denominator)),
        inverse_lower_directed_dyadic_rounding_json=np.asarray(json.dumps(rounding)),
        actual_frozen_world_sha256=np.asarray(sha(wp)),actual_joint_state_sha256=np.asarray(recovered_id))
    bp=out/"actual-complete-fixed-core-comparison-chart-and-metric.npz"
    np.savez_compressed(bp,**updated)
    pair=dict(actual_joint_state_sha256=recovered_id,world_member=wp.name,world_sha256=sha(wp),
        comparison_member=bp.name,comparison_sha256=sha(bp),actual_diameter_bound=D,actual_normal_radius=r,
        the_world_and_complete_comparison_bundle_must_be_restored_together=True,
        recovered_the_already_accepted_state_without_a_new_direction=True)
    save(out/"actual-true-joint-world-and-comparison-pair.json",pair)
    record=dict(iteration=5,accepted=True,accepted_step=alpha,
        physical_XYZ_changed=True,complete_material_chart_changed=True,one_global_radial_tensor_changed=True,
        actual_diameter_changed=bool(D!=oldD),actual_diameter_bound=D,actual_normal_radius=r,
        recovered_from_the_actual_saved_world_and_saved_direction=True,
        no_original_sixth_proposal_or_rejected_trial_recomputed=True,
        original_sixth_trial_and_proposal_report_were_not_serialized=True,
        original_acceptance_gate_repriced=True,whole_new_layer_inverse_certificate=certificate,
        actual_trials=[dict(step=alpha,geometry_merit=gm,**scalars(state))])
    history.append(record);save(out/"actual-true-joint-XIQgD-history.json",history)
    worst=hot(state)
    np.savez_compressed(out/"actual-new-Cauchy-cap-full-witnesses.npz",material_points=z[worst],
        working_points=z[work],complete_relative_errors=state["relative_error"][worst],
        focal_ratios=1+state["focal"][worst],world_points=W[worst,0])
    emit("ACTUAL_INTERRUPTED_JOINT_PAIR_RECOVERED",actual_pair=pair,accepted_step=alpha,
         previous_state_id=previous_id,complete_layers=len(extra),full_prices=scalars(state),
         directed_inverse_lower=rounding,no_physical_or_metric_parameter_changed_by_recovery=True)
    # This final independent grid was never reached by the failed parent.
    fine=new_bank(*effective["independent_final_grid"],offset=effective["independent_final_offset"])
    fineQ=chart.six(fine)
    for c in extra:fineQ=compose_layer(fineQ,c,cells,cutoff)
    fineW=carrier.evaluate(fine);fineprice=prices(fineW,invsqrt(target.pullback(fineQ)),len(fine),r,D,orientation,ray)
    if fineprice is None:raise ArithmeticError("The new independent final bank lost rank")
    worst=hot(fineprice)
    np.savez_compressed(out/"independent-new-Cauchy-cap-witnesses.npz",material_points=fine[worst],
        complete_relative_errors=fineprice["relative_error"][worst],focal_ratios=1+fineprice["focal"][worst])
    result=dict(initial=cfg["original_recorded_initial"],final=scalars(state),final_geometry_merit=gm,
        actual_accepted_joint_steps=6,actual_new_world_steps=6,actual_new_comparison_layers=6,
        actual_new_global_metric_steps=6,actual_new_diameter_steps=int(world["actual_new_diameter_steps"]),
        actual_diameter_bound=D,actual_normal_radius=r,minimum_allowed_diameter_bound=effective["minimum_diameter_bound"],
        radius_is_not_smaller_than_one_tenth_of_the_same_saved_D=bool(Fraction.from_float(r)>=Fraction.from_float(D)/10),
        total_world_steps=int(world["accepted_new_world_steps"]),total_complete_comparison_layers=len(extra),
        whole_material_bank=len(z),selected_last_proposal_points=len(work),
        independent_points=len(fine),independent=scalars(fineprice),
        independent_geometry_merit=merit(fineprice,r,D,effective["support_floor"]),actual_pair=pair,
        actual_complete_positive_control_certificate=positive,full_historical_bank_preserved=True,
        actual_last_target_curvature_min=float(np.min(K)),actual_last_target_curvature_max=float(np.max(K)),
        directed_inverse_bound_numerator=str(lower.numerator),directed_inverse_bound_denominator=str(lower.denominator),
        inverse_bound_rounding=rounding,
        restored_failed_native_receipt=native,original_parent_status_remains_failed=True,
        original_sixth_unserialized_trial_reports_not_invented=True,
        accepted_sixth_state_recovered_exactly_without_a_new_proposal=True,
        final_independent_bank_is_new_and_was_not_repeated=True,
        no_continuous_full_Gram_or_closed_reach_certificate_claimed=True,no_completion_claimed=True,
        recovery_wall_seconds=time.perf_counter()-began)
    save(out/"actual-true-joint-XIQgD-summary.json",result)
    emit("ACTUAL_RECOVERED_JOINT_DIAMETER_PAIR_RESULT",**result)

if __name__=="__main__":main()
