"""Improve one complete comparison chart and metric on the saved true world.

Every additional map fixes the actual Cauchy core and receives an exact
global dyadic inverse bound. The physical carrier uses only the original
construction chart and metric. A later comparison update never changes it.
"""
import gc,json,sys,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from actual_local_world import ExactPrimitiveGamma,geometry
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier
from free_complete_radial_comparison import FreeRadialComparison,fit_complete_radial_metric
from fixed_core_comparison_maps import CompleteTargetWithGradient,compose_layer,rational_layer_certificate,variables,propose
from complete_material_layers import price,scalars

def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,data):Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
def grid(nr,na,offset):
    rad=np.arange(1,nr+1)/nr;ang=2*np.pi*(np.arange(na)+offset)/na
    return np.r_[0j,(rad[:,None]*np.exp(1j*ang)).ravel()]
def compose_all(Q,layers,cells):
    for layer in layers:Q=compose_layer(Q,layer,cells,.97)
    return Q

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","primitive","target","layers","bridge","saved_world","comparison_target"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("An actual frozen input changed: "+key)
    def read(member):
        with np.load(root/member,allow_pickle=False) as f:return {k:np.asarray(f[k]) for k in f}
    data=read(cfg["world_member"]);world=read(cfg["saved_world_member"])
    layers16=read(cfg["layers_member"]);bridge=read(cfg["bridge_member"])
    for key,want in (("fixed_target_sha256",cfg["target_sha256"]),("retained_complete_material_layers_sha256",cfg["layers_sha256"]),
                     ("original_Q64_bridge_sha256",cfg["bridge_sha256"]),("exact_waist_primitive_sha256",cfg["primitive_sha256"])):
        if str(world[key])!=want:raise ArithmeticError("A world construction input changed: "+key)
    if str(world["shoulder_sha256"])!=sha(root/cfg["shoulder_member"]):
        raise ArithmeticError("The numerical Cauchy position function changed")
    construction_chart=CompleteMaterialChart(data,layers16);g0,R=load_target(root,cfg,data)
    coordinates=CanonicalNegativeCoordinates(g0,R,cfg["lambda"],.45)
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    shoulder=PositionShoulder(root/cfg["shoulder_member"],gamma,float(world["exact_Cauchy_height"]))
    field=AdditiveCartesianField(int(world["outer_base_cells"]),world["outer_base_coefficients"],
                                 int(world["free_world_cells"]),world["free_world_coefficients"])
    carrier=GenuineShoulderCarrier(field,construction_chart,coordinates,shoulder,float(world["blend_core"]),float(world["blend_end"]))
    cdata=read(cfg["comparison_target_member"]);model=FreeRadialComparison(g0,int(cdata["control_count"]),.97)
    model.parameter=cdata["parameter"].copy()
    if not np.array_equal(model.controls(),cdata["control_matrices"]):
        raise ArithmeticError("The saved complete comparison tensor did not restore")
    extra=[];certificates=[];cells=int(cfg["new_material_cells"])
    if cfg.get("comparison_bundle_member"):
        if sha(root/cfg["comparison_bundle_member"])!=cfg["comparison_bundle_sha256"]:
            raise ArithmeticError("The previous complete comparison bundle changed")
        bundle=read(cfg["comparison_bundle_member"])
        if str(bundle["actual_frozen_world_sha256"])!=cfg.get("comparison_bundle_world_sha256",cfg["saved_world_sha256"]):
            raise ArithmeticError("The previous comparison bundle belongs to an unexpected physical parent")
        if int(bundle["new_layer_cells"])!=cells:raise ArithmeticError("The continued complete comparison grid changed")
        model.parameter=bundle["metric_parameter"].copy()
        if not np.array_equal(model.controls(),bundle["metric_control_matrices"]):
            raise ArithmeticError("The continued full tensor controls changed")
        extra=[x.copy() for x in bundle["new_layer_coefficients"]]
        for coeff in extra:
            certificate,L=rational_layer_certificate(coeff,cells,.97)
            if L>=1:raise ArithmeticError("A saved comparison layer is not globally invertible")
            certificates.append(certificate)
    target=CompleteTargetWithGradient(model)
    arrays=[grid(192,512,0),grid(*cfg["new_material_grid"],.281),bridge["reference_points"],world["complete_new_working_points"]]
    with np.load(root/cfg["old_witness_member"],allow_pickle=False) as f:
        arrays.extend(np.asarray(f[k]) for k in ("working_material_points","worst_metric_material_points",
                      "worst_focal_material_points","worst_point_ball_material_points"))
    for member in cfg["saved_witness_members"]:
        with np.load(root/member,allow_pickle=False) as f:
            arrays.append(np.asarray(f["material_points"]))
            if "working_points" in f:arrays.append(np.asarray(f["working_points"]))
    if cfg.get("comparison_bundle_member"):
        arrays.append(bundle["complete_comparison_working_points"])
        if "complete_comparison_material_bank" in bundle:arrays.append(bundle["complete_comparison_material_bank"])
    z=np.unique(np.concatenate(arrays));Q0=construction_chart.six(z);Q=compose_all(Q0.copy(),extra,cells)
    W=carrier.evaluate(z);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    r=float(world["normal_radius"]);D=float(world["diameter_bound"]);orientation=float(world["outward_sign"])
    ray=np.asarray(world["positive_ray_numerators"],float)/2**20
    geometric=geometry(W,r,D,orientation,ray)
    if geometric is None:raise ArithmeticError("The saved physical candidate is not immersed")
    derivative_audit=target.gradient_audit(Q[:,0])
    state=price(target,Q,G);initial=scalars(state)
    ids,nv=variables(cells,.97);work=np.unique(np.r_[np.arange(0,len(z),cfg["initial_stride"]),
                                                 np.argsort(state["relative_errors"])[-2048:]])
    history=[];metric_history=[];new_layers=0
    def snapshot():
        cutoff_numerator,cutoff_denominator=float(.97).as_integer_ratio()
        lower=Fraction(7,5000)
        for certificate in certificates:
            lower*=1-Fraction(int(certificate["exact_Lipschitz_upper_numerator"]),int(certificate["exact_Lipschitz_upper_denominator"]))
        coeffs=np.stack(extra) if extra else np.zeros((0,(cells+3)**2,2))
        np.savez_compressed(out/"actual-complete-fixed-core-comparison-chart-and-metric.npz",
            new_layer_coefficients=coeffs,new_layer_cells=np.asarray(cells),
            new_layer_certificates_json=np.asarray(json.dumps(certificates)),
            metric_parameter=model.parameter,metric_control_matrices=model.controls(),metric_control_knots=model.knots,
            metric_control_count=np.asarray(model.count),exact_cutoff_numerator=np.asarray(cutoff_numerator),exact_cutoff_denominator=np.asarray(cutoff_denominator),
            full_comparison_sigma_min_lower_numerator=np.asarray(str(lower.numerator)),
            full_comparison_sigma_min_lower_denominator=np.asarray(str(lower.denominator)),
            complete_comparison_working_points=z[work],complete_comparison_material_bank=z,
            actual_frozen_world_sha256=np.asarray(cfg["saved_world_sha256"]),
            fixed_world_construction_target_sha256=np.asarray(cfg["target_sha256"]),
            fixed_world_construction_material_layers_sha256=np.asarray(cfg["layers_sha256"]),
            exact_original_Q64_bridge_sha256=np.asarray(cfg["bridge_sha256"]),
            exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),
            parent_complete_comparison_metric_sha256=np.asarray(cfg["comparison_target_sha256"]))
        hot=np.argsort(state["relative_errors"])[-2048:]
        np.savez_compressed(out/"actual-fixed-core-comparison-witnesses.npz",material_points=z[hot],
                           full_relative_Gram_error=state["relative_errors"][hot],working_points=z[work])
        save(out/"actual-fixed-core-comparison-history.json",history)
        save(out/"actual-fixed-core-comparison-metric-history.json",metric_history)
    snapshot()
    emit("ACTUAL_FIXED_CORE_COMPLETE_COMPARISON_START",**initial,physical_geometry=scalars(geometric),
         whole_points=len(z),new_full_material_variables=nv,complete_target_gradient_audit=derivative_audit,
         construction_and_comparison_charts_are_separate=True)
    for iteration in range(cfg["maximum_material_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        old_error=state["complete_relative_Gram_error"]
        coeff,proposal=propose(target,Q[work],G[work],ids,nv,cells,.97,old_error,cfg)
        record=dict(iteration=iteration,parent_error=old_error,proposal=proposal)
        if coeff is None:
            record["accepted"]=False;history.append(record);snapshot();emit("ACTUAL_FIXED_CORE_COMPARISON_STEP",**record);break
        np.savez_compressed(out/("actual-full-comparison-direction-%03d.npz"%iteration),coefficient_increment=coeff,
                           actual_working_points=z[work],parent_number_of_extra_layers=np.asarray(len(extra)))
        trials=[];chosen=None;fresh=[]
        for k in range(cfg["line_search_steps"]):
            alpha=2.**(-k);step=alpha*coeff;certificate,L=rational_layer_certificate(step,cells,.97)
            if L>=Fraction(3,4):
                trials.append(dict(step=alpha,global_inverse_bound=float(L),accepted=False));continue
            trialQ=compose_layer(Q,step,cells,.97);trial=price(target,trialQ,G)
            trials.append(dict(step=alpha,global_inverse_bound=float(L),**scalars(trial)))
            fresh.extend(np.argsort(trial["relative_errors"])[-1024:].tolist())
            if trial["complete_relative_Gram_error"]<old_error-cfg["minimum_Gram_decrease"]:
                chosen=(trialQ,trial,step,certificate,alpha);break
        record["actual_trials"]=trials
        oldwork=len(work);work=np.unique(np.r_[work,fresh])
        if chosen is None:
            record.update(accepted=False,new_actual_bad_feet=len(work)-oldwork)
            history.append(record);snapshot();emit("ACTUAL_FIXED_CORE_COMPARISON_STEP",**record)
            if len(work)==oldwork:break
            continue
        Q,state,step,certificate,alpha=chosen
        extra.append(step.copy());certificates.append(certificate);new_layers+=1
        record.update(accepted=True,accepted_step=alpha,accepted_error=state["complete_relative_Gram_error"],
                      global_new_layer_certificate=certificate,new_actual_bad_feet=len(work)-oldwork)
        history.append(record);snapshot();emit("ACTUAL_FIXED_CORE_COMPARISON_STEP",**record)
        if new_layers%cfg["radial_metric_refresh_every"]==0:
            metric_cfg=dict(cfg["metric_refresh"]);metric_cfg["curvature_bound"]=cfg["curvature_safety_factor"]/r**2
            before=model.parameter.copy()
            metric_result,_,metric_work=fit_complete_radial_metric(model,Q,W,metric_cfg)
            state=price(target,Q,G);work=np.unique(np.r_[work,metric_work,np.argsort(state["relative_errors"])[-1024:]])
            metric_history.append(dict(after_new_material_layers=new_layers,actual=metric_result))
            snapshot();emit("ACTUAL_FULL_RADIAL_TARGET_REFRESH_ON_THE_SAME_NEW_COMPARISON_CHART",
                            after_new_material_layers=new_layers,actual_parameter_change=float(np.max(abs(model.parameter-before))),
                            **{k:v for k,v in metric_result.items() if k!="history"})
    fine=grid(*cfg["independent_material_grid"],.619)
    fineQ0=construction_chart.six(fine);fineQ=compose_all(fineQ0.copy(),extra,cells)
    fineW=carrier.evaluate(fine);fineG=fineW[:,1:3]@fineW[:,1:3].swapaxes(1,2);independent=price(target,fineQ,fineG)
    fine_geometry=geometry(fineW,r,D,orientation,ray)
    if fine_geometry is None:raise ArithmeticError("An independent true world foot lost rank")
    hard=np.sum(Q0[:,0]**2,axis=1)>=.97
    fixed=np.array_equal(Q[hard],Q0[hard])
    if not fixed:raise ArithmeticError("The complete hard Cauchy comparison traces changed")
    hot=np.argsort(independent["relative_errors"])[-2048:]
    np.savez_compressed(out/"independent-fixed-core-comparison-witnesses.npz",
                       material_points=fine[hot],full_relative_Gram_error=independent["relative_errors"][hot])
    geometric_hot=np.unique(np.r_[np.argsort(fine_geometry["focal"])[-4096:],
                                 np.argsort(fine_geometry["point"])[-512:],np.argsort(fine_geometry["support"])[:512]])
    np.savez_compressed(out/"independent-fixed-core-comparison-physical-feet.npz",
                       material_points=fine[geometric_hot],focal_ratios=1+fine_geometry["focal"][geometric_hot])
    snapshot()
    result=dict(initial=initial,final=scalars(state),new_accepted_material_layers=new_layers,total_extra_material_layers=len(extra),
                actual_fixed_world_sha256=cfg["saved_world_sha256"],all_original_world_coefficients_unchanged=True,
                actual_original_construction_chart_and_metric_unchanged=True,
                complete_hard_core_six_traces_bitwise_unchanged=fixed,
                positive_full_target_certificate=model.exact_positive_control_certificate(),
                independent_points=len(fine),independent=scalars(independent),independent_physical_geometry=scalars(fine_geometry),
                new_comparison_bundle_sha256=sha(out/"actual-complete-fixed-core-comparison-chart-and-metric.npz"),
                continuous_Gram_or_geometry_certificate_claimed=False,completion_claimed=False,
                wall_seconds=time.perf_counter()-began)
    save(out/"actual-fixed-core-comparison-summary.json",result)
    emit("ACTUAL_FIXED_CORE_COMPLETE_COMPARISON_RESULT",**result)

if __name__=="__main__":main()
