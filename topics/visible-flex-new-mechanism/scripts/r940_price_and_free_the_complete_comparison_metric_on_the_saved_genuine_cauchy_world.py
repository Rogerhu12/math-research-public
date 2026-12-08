"""Fit one global complete radial comparison tensor on the actual saved world.

The true Cauchy shoulder, physical field, complete construction material
chart, old comparison chart and all old metric coefficients are restored
by exact hashes. Only a new comparison tensor is optimized.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from actual_local_world import ExactPrimitiveGamma,geometry
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier
from r940_fit_a_free_complete_radial_tensor_while_freezing_the_genuine_shoulder_construction import (
    FreeRadialComparison,strict_core_containment,fit_complete_radial_metric,
    physical_in_base_frame,price,curvature,polar_base_jets)

def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,data):Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
def scalar(data):return {k:float(v) for k,v in data.items() if np.isscalar(v)}
def grid(nr,na,offset):
    radii=np.arange(1,nr+1)/nr;angles=2*np.pi*(np.arange(na)+offset)/na
    return np.r_[0j,(radii[:,None]*np.exp(1j*angles)).ravel()]

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","primitive","target","layers","bridge","saved_world"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("An actual frozen input changed: "+key)
    with np.load(root/cfg["world_member"],allow_pickle=False) as f:data={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["saved_world_member"],allow_pickle=False) as f:world={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["layers_member"],allow_pickle=False) as f:layers={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["bridge_member"],allow_pickle=False) as f:bridge={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["target_member"],allow_pickle=False) as f:target_data={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["primitive_member"],allow_pickle=False) as f:target_data["R_bounds"]=np.asarray(f["R"])
    target_data["extension"]=data["extension"];target_data["transition"]=data["transition"]
    for key,want in (("fixed_target_sha256",cfg["target_sha256"]),("retained_complete_material_layers_sha256",cfg["layers_sha256"]),
                     ("original_Q64_bridge_sha256",cfg["bridge_sha256"]),("exact_waist_primitive_sha256",cfg["primitive_sha256"])):
        if str(world[key])!=want:raise ArithmeticError("The saved world construction changed: "+key)
    if str(world["shoulder_sha256"])!=sha(root/cfg["shoulder_member"]):
        raise ArithmeticError("The actual one-position shoulder input changed")
    chart=CompleteMaterialChart(data,layers);base,R=load_target(root,cfg,data)
    coordinates=CanonicalNegativeCoordinates(base,R,cfg["lambda"],.45)
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    shoulder=PositionShoulder(root/cfg["shoulder_member"],gamma,float(world["exact_Cauchy_height"]))
    field=AdditiveCartesianField(int(world["outer_base_cells"]),world["outer_base_coefficients"],
                                 int(world["free_world_cells"]),world["free_world_coefficients"])
    carrier=GenuineShoulderCarrier(field,chart,coordinates,shoulder,float(world["blend_core"]),float(world["blend_end"]))
    core_certificate=strict_core_containment(target_data,float(world["blend_core"]))
    save(out/"strict-unchanged-genuine-core-containment.json",core_certificate)
    emit("ACTUAL_STRICT_UNCHANGED_CAUCHY_CORE_CONTAINMENT",**core_certificate)
    arrays=[grid(192,512,0.),grid(*cfg["new_fitting_grid"],.227),bridge["reference_points"],world["complete_new_working_points"]]
    with np.load(root/cfg["old_witness_member"],allow_pickle=False) as f:
        arrays.extend(np.asarray(f[k]) for k in ("working_material_points","worst_metric_material_points",
                      "worst_focal_material_points","worst_point_ball_material_points"))
    for member in cfg["saved_world_witness_members"]:
        with np.load(root/member,allow_pickle=False) as f:
            arrays.append(np.asarray(f["material_points"]))
            if "working_points" in f:arrays.append(np.asarray(f["working_points"]))
    with np.load(root/cfg["independent_focal_member"],allow_pickle=False) as f:arrays.append(np.asarray(f["material_points"]))
    z=np.unique(np.concatenate(arrays));Q=chart.six(z);W=carrier.evaluate(z)
    r=float(world["normal_radius"]);D=float(world["diameter_bound"])
    orientation=float(world["outward_sign"]);ray=np.asarray(world["positive_ray_numerators"],float)/2**20
    geo=geometry(W,r,D,orientation,ray)
    if geo is None:raise ArithmeticError("The actual saved physical world is not immersed")
    model=FreeRadialComparison(base,cfg["radial_control_count"],.97)
    metric_cfg=dict(cfg["metric_fit"]);metric_cfg["curvature_bound"]=cfg["curvature_safety_factor"]/r**2
    # The original curvature identity is an independent test of the radial jets.
    check=np.unique(np.r_[0.,np.linspace(1e-4,1.,513),base.angular.knots])
    G0,_=polar_base_jets(base,check);K0=curvature(check,G0)
    ax=np.minimum(base.density.at(check)/base.density.Af,1.)
    known=-2*np.pi**2*base.wspline(ax,2)/base.density.Af**2
    known[ax>=1]=0.
    curvature_identity_error=float(np.max(abs(K0-known)))
    if curvature_identity_error>2e-5:raise ArithmeticError(("The original curvature identity failed",curvature_identity_error))
    emit("ACTUAL_COMPLETE_RADIAL_TARGET_CURVATURE_IDENTITY",maximum_error=curvature_identity_error,
         original_min=float(np.min(K0)),original_max=float(np.max(K0)))
    def snapshot(actual,current,work,history):
        certificate=actual.exact_positive_control_certificate()
        np.savez_compressed(out/"actual-free-complete-radial-comparison-metric.npz",
            control_matrices=actual.controls(),parameter=actual.parameter,control_knots=actual.knots,
            degree=np.asarray(5),control_count=np.asarray(actual.count),
            exact_cutoff_numerator=np.asarray(97),exact_cutoff_denominator=np.asarray(100),
            complete_metric_working_material_points=z[work],
            fixed_physical_world_sha256=np.asarray(cfg["saved_world_sha256"]),
            fixed_world_construction_target_sha256=np.asarray(cfg["target_sha256"]),
            fixed_world_construction_material_layers_sha256=np.asarray(cfg["layers_sha256"]),
            fixed_comparison_material_layers_sha256=np.asarray(cfg["layers_sha256"]),
            exact_original_Q64_bridge_sha256=np.asarray(cfg["bridge_sha256"]),
            exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),
            positive_control_certificate_json=np.asarray(json.dumps(certificate)),
            construction_and_comparison_fields_are_distinct=np.asarray(True))
        hot=np.argsort(current["error"])[-2048:]
        np.savez_compressed(out/"actual-free-complete-radial-metric-witnesses.npz",
            material_points=z[hot],full_relative_Gram_error=current["error"][hot],
            working_points=z[work])
        save(out/"actual-free-complete-radial-metric-history.json",history)
    result,current,work=fit_complete_radial_metric(model,Q,W,metric_cfg,snapshot)
    snapshot(model,current,work,result["history"])
    fine=grid(*cfg["independent_metric_grid"],.713);fineQ=chart.six(fine);fineW=carrier.evaluate(fine)
    sf,Af=physical_in_base_frame(base,fineQ,fineW);fineprice=price(model,sf,Af)
    finegeo=geometry(fineW,r,D,orientation,ray)
    if finegeo is None:raise ArithmeticError("A new independent physical foot lost rank")
    fine_radial=np.unique(np.r_[0.,np.linspace(7e-5,1.,8193),np.unique(model.knots),np.unique(base.density.model.knots)])
    fineK=curvature(fine_radial,model.radial_jets(fine_radial))
    hot=np.argsort(fineprice["error"])[-2048:]
    np.savez_compressed(out/"independent-free-complete-radial-metric-witnesses.npz",
                       material_points=fine[hot],full_relative_Gram_error=fineprice["error"][hot])
    # On the exact identity tail the actual value evaluator returns the same g0.
    tail=np.sum(Q[:,0]**2,axis=1)>=.97
    exact_tail_same=bool(np.array_equal(model.at(Q[tail,0]),base.at(Q[tail,0])))
    if not exact_tail_same:raise ArithmeticError("The literal fixed tail evaluation changed")
    result.update(actual_fixed_world_sha256=cfg["saved_world_sha256"],
        actual_new_complete_metric_sha256=sha(out/"actual-free-complete-radial-comparison-metric.npz"),
        original_curvature_identity_audit=curvature_identity_error,
        strict_core_containment=core_certificate,identity_tail_values_bitwise_unchanged=exact_tail_same,
        independent_points=len(fine),independent_metric={k:v for k,v in fineprice.items() if k!="error"},
        independent_numerical_curvature_min=float(np.min(fineK)),independent_numerical_curvature_max=float(np.max(fineK)),
        physical_geometry_on_fitting_points=scalar(geo),physical_geometry_on_independent_points=scalar(finegeo),
        all_actual_physical_coefficients_unchanged=True,all_construction_coordinates_unchanged=True,
        no_continuous_geometry_or_full_Gram_certificate_inherited=True,completion_claimed=False,
        total_seconds=time.perf_counter()-began)
    save(out/"actual-free-complete-radial-metric-summary.json",result)
    display={k:v for k,v in result.items() if k!="history"}
    emit("ACTUAL_ONE_FREE_COMPLETE_RADIAL_COMPARISON_TENSOR_RESULT",**display)

if __name__=="__main__":main()
