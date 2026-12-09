"""New pole-to-waist path diagnostics of one already returned complete physical pair.
Only restoration is reused. No old optimization, full grid or PDE is repeated.
Quadrature differences are reported as diagnostics, not directed certificates.
"""
import json,sys,time,hashlib
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from current_joint_world import *

def restore_same_pair(cfgpath,root,out):
    cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","primitive","target","layers","bridge","continued_world","comparison_bundle","shoulder"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("A pinned actual joint input changed: "+key)
    data=load_npz(root/cfg["world_member"]);layers=load_npz(root/cfg["layers_member"])
    bridge=load_npz(root/cfg["bridge_member"]);parent=load_npz(root/cfg["continued_world_member"])
    bundle=load_npz(root/cfg["comparison_bundle_member"])
    previous=json.loads((root/cfg["continued_summary_member"]).read_text())
    parent_pair=json.loads((root/cfg["continued_pair_member"]).read_text())
    if parent_pair["world_sha256"]!=cfg["continued_world_sha256"] or parent_pair["comparison_sha256"]!=cfg["comparison_bundle_sha256"]:
        raise ArithmeticError("The actual returned world/comparison pair was split")
    if str(parent["actual_joint_state_sha256"])!=str(bundle["actual_joint_state_sha256"]) or str(parent["actual_joint_state_sha256"])!=parent_pair["actual_joint_state_sha256"]:
        raise ArithmeticError("The parent joint state identity changed")
    for key in ("material_chart_coefficients","material_chart_cells","material_map_composition_json","period","extension","transition"):
        if not np.array_equal(data[key],bridge[key]):raise ArithmeticError("The original construction Q64 changed")
    for key,want in (("fixed_target_sha256",cfg["target_sha256"]),
                     ("retained_complete_material_layers_sha256",cfg["layers_sha256"]),
                     ("original_Q64_bridge_sha256",cfg["bridge_sha256"]),
                     ("exact_waist_primitive_sha256",cfg["primitive_sha256"]),
                     ("shoulder_sha256",cfg["shoulder_sha256"])):
        if str(parent[key])!=want:raise ArithmeticError("The physical construction pin changed: "+key)
    if str(bundle["actual_frozen_world_sha256"])!=cfg["comparison_bundle_fitted_world_sha256"]:
        raise ArithmeticError("The saved comparison bundle's original fitted world changed")
    chart=CompleteMaterialChart(data,layers)
    construction_target,R=load_target(root,cfg,data)
    coordinates=CanonicalNegativeCoordinates(construction_target,R,cfg["lambda"],.45)
    # SciPy's dense solution cannot concatenate an empty query. The original
    # formula legitimately asks for it when all selected shoulder points lie
    # on the exact cylindrical part. Return the mathematically empty result;
    # every nonempty value is delegated unchanged to the pinned dense solver.
    original_dense_output=coordinates.primitive.sol
    def dense_output_including_empty(value):
        if np.asarray(value).size==0:return np.empty((1,0),float)
        return original_dense_output(value)
    coordinates.primitive.sol=dense_output_including_empty
    target=FreeRadialComparison(construction_target,int(bundle["metric_control_count"]),.97)
    target.parameter=bundle["metric_parameter"].copy()
    if not np.array_equal(target.controls(),bundle["metric_control_matrices"]) or not np.array_equal(target.knots,bundle["metric_control_knots"]):
        raise ArithmeticError("The one complete saved comparison tensor did not restore")
    target.exact_positive_control_certificate()
    extra=[x.copy() for x in bundle["new_layer_coefficients"]];cells=int(bundle["new_layer_cells"]);cutoff_s=.97
    certificates=json.loads(str(bundle["new_layer_certificates_json"]))
    if len(extra)!=cfg["expected_comparison_layers"] or len(certificates)!=len(extra):
        raise ArithmeticError("The complete comparison layer sequence changed")
    for c in certificates:
        if Fraction(int(c["exact_Lipschitz_upper_numerator"]),int(c["exact_Lipschitz_upper_denominator"]))>=1:
            raise ArithmeticError("A retained actual map lacks its global inverse certificate")
    base_inverse=Fraction(int(bundle["full_comparison_sigma_min_lower_numerator"]),int(bundle["full_comparison_sigma_min_lower_denominator"]))
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"]);height=float(parent["exact_Cauchy_height"])
    if height!=float(data["h"])+float(data["extension"]):raise ArithmeticError("The unchanged Cauchy height differs")
    shoulder=PositionShoulder(root/cfg["shoulder_member"],gamma,height)
    field=AdditiveCartesianField(int(parent["outer_base_cells"]),parent["outer_base_coefficients"],
                                int(parent["free_world_cells"]),parent["free_world_coefficients"])
    begin=float(parent["blend_core"]);end=float(parent["blend_end"])
    carrier=GenuineShoulderCarrier(field,chart,coordinates,shoulder,begin,end)
    r=float(parent["normal_radius"]);D=float(parent["diameter_bound"]);orientation=float(parent["outward_sign"])
    ray=np.asarray(cfg["positive_ray_numerators"],float)/2**20
    if r!=float(cfg["normal_radius"]) or D!=float(cfg["diameter_bound"]) or not np.array_equal(np.asarray(cfg["positive_ray_numerators"]),parent["positive_ray_numerators"]):
        raise ArithmeticError("The restored parent radius, diameter or positive flow changed")
    if D<cfg["minimum_diameter_bound"] or Fraction.from_float(r)<Fraction.from_float(D)/10:
        raise ArithmeticError("The actual restored D/r relation is invalid")
    return dict(carrier=carrier,chart=chart,extra=extra,cells=cells,target=target,gamma=gamma,height=height,parent=parent,bundle=bundle,cfg=cfg,D=D,r=r)


def comparison_six(objects,z):
    Q=objects["chart"].six(z)
    for c in objects["extra"]:
        Q=compose_layer(Q,c,objects["cells"],.97)
    return Q

def actual_inverse_five(objects):
    target=np.array([[0.,0.],[1.,0.],[0.,1.],[-1.,0.],[0.,-1.]])
    z=target[:,0]+1j*target[:,1];history=[]
    for iteration in range(20):
        Q=comparison_six(objects,z);error=Q[:,0]-target
        residual=float(np.max(np.linalg.norm(error,axis=1)))
        history.append(dict(iteration=iteration,maximum_actual_residual=residual))
        if residual<2e-14:break
        change=np.linalg.solve(Q[:,1:3].transpose(0,2,1),error[:,:,None])[:,:,0]
        z-=change[:,0]+1j*change[:,1]
    Q=comparison_six(objects,z);residual=float(np.max(np.linalg.norm(Q[:,0]-target,axis=1)))
    if residual>2e-12:raise ArithmeticError("The actual complete comparison inverse did not converge")
    if np.any(abs(z)>1+2e-12):raise ArithmeticError("A recovered material endpoint lies outside the disk")
    return z,history

def curve_prices(objects,z,parts,order):
    x,w=leggauss(order);tau=((np.arange(parts)[:,None]+(x[None,:]+1)/2)/parts).ravel()
    weights=np.broadcast_to(w[None,:]/(2*parts),(parts,order)).ravel()
    pole=z[0];delta=z[1:]-pole;nodes=(pole+tau[:,None]*delta[None,:]).reshape(-1)
    W=objects["carrier"].evaluate(nodes).reshape(len(tau),4,6,3)
    V=W[:,:,1]*delta.real[None,:,None]+W[:,:,2]*delta.imag[None,:,None]
    acceleration=(W[:,:,3]*delta.real[None,:,None]**2+
                  2*W[:,:,4]*delta.real[None,:,None]*delta.imag[None,:,None]+
                  W[:,:,5]*delta.imag[None,:,None]**2)
    speed=np.linalg.norm(V,axis=2)
    lengths=weights@speed
    # The speed and acceleration below are sampled maxima; no unsampled
    # Lipschitz or quadrature-error guarantee is inferred from them.
    return dict(subintervals=parts,Gauss_order=order,new_curve_samples=len(nodes),
        physical_path_lengths=lengths.tolist(),minimum_sampled_speed=np.min(speed,axis=0).tolist(),
        maximum_sampled_acceleration=np.max(np.linalg.norm(acceleration,axis=2),axis=0).tolist(),
        no_directed_quadrature_claimed=True)

def run(cfgpath,root,out):
    began=time.perf_counter();objects=restore_same_pair(cfgpath,root,out);cfg=objects["cfg"]
    z,history=actual_inverse_five(objects)
    (out/"actual-five-inverse-points-checkpoint.json").write_text(json.dumps(dict(material_points=[[float(q.real),float(q.imag)] for q in z],inverse_history=history),indent=2)+"\n")
    W=objects["carrier"].evaluate(z);X=W[:,0]
    chords=np.linalg.norm(X[1:]-X[0],axis=1)
    curves=[curve_prices(objects,z,int(parts),int(cfg["path_Gauss_order"]))
            for parts in cfg["path_subdivisions"]]
    for item in curves:print("ACTUAL_SAME_PAIR_POLE_PATH_PRICE",json.dumps(item),flush=True)
    lengths=np.array(curves[-1]["physical_path_lengths"])
    long_index=int(np.argmax(chords));short_index=int(np.argmin(lengths))
    A=float(chords[long_index]);B=float(lengths[short_index])
    estimated_floor=max(0.,(A*A-B*B)/(A*A+B*B))
    def native_sha(p):
        with p.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
    np.savez_compressed(out/"actual-complete-comparison-pole-and-four-waist-material-points.npz",
        material_points=z,position_six=W,target_polar_points=np.array([0,1,1j,-1,-1j]))
    result=dict(status="actual_new_path_diagnostic_complete",actual_world_sha256=cfg["continued_world_sha256"],
        actual_comparison_sha256=cfg["comparison_bundle_sha256"],
        actual_state_sha256=str(objects["parent"]["actual_joint_state_sha256"]),
        actual_comparison_layers=len(objects["extra"]),actual_diameter_bound=objects["D"],
        actual_normal_radius=objects["r"],inverse_history=history,
        actual_material_points=[[float(q.real),float(q.imag)] for q in z],
        actual_world_endpoints=X.tolist(),pole_to_waist_chord_lengths=chords.tolist(),
        physical_path_quadratures=curves,
        changes_between_last_two_quadratures=(np.array(curves[-1]["physical_path_lengths"])-np.array(curves[-2]["physical_path_lengths"])).tolist(),
        longest_chord_waist_index=long_index,shortest_trial_path_waist_index=short_index,
        numerical_pole_to_equal_radius_distance_obstruction=estimated_floor,
        comparison_orbit_scope="The current complete comparison pole and equal-radius waist orbit only; an unrelated future registration may move its pole.",
        no_finite_quadrature_promoted_to_a_strict_distance_or_metric_lower_bound=True,
        no_optimization_no_PDE_no_old_full_grid_no_prior_inverse_grid_repeated=True,
        point_array_sha256=native_sha(out/"actual-complete-comparison-pole-and-four-waist-material-points.npz"),
        wall_seconds=time.perf_counter()-began)
    (out/"actual-current-pole-and-waist-path-summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ACTUAL_SAME_PAIR_POLE_PATH_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":
    cfgpath,root,out=map(Path,sys.argv[1:]);run(cfgpath,root,out)
