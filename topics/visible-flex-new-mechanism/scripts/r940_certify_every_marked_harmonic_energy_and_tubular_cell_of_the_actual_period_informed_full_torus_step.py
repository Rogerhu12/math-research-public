"""Verify one accepted moving world using the immediate 429 parent for class reduction and the actual affine section for comparison."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
import zipfile
from registered_torus_changed_physical_proof import accepted
from large_periodic_world_loads import Projector
from positive_registered_final_world import det_margin
from selected_embedded_reference import load_world
from directed_energy_pairs import integrate,fit,ratio,distance,points,Basis,SH,eigvalsh
from constant_area_parallel_repair import report
import cover_released_conformal as tube

def hash_world(v):
    return hashlib.sha256(v.astype('<i8').tobytes()).hexdigest()

def reconstruct():
    p=Path('previous');old,ts,maps,_,kind=accepted();project=Projector();_,_,g,_=load_world()
    first=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
    half=project.world(old,first['selected_ticks']);layers=[first['material_ticks']]
    half_period=json.loads((p/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    if kind!='integrable_periodic_spatial_controls' or half_period['physical_branch']!='accepted_frozen_affine_target_joint_half':
        raise ArithmeticError('first half identity')
    if any(hash_world(half[int(j)])!=v for j,v in half_period['physical_hashes'].items()):raise ArithmeticError('certified half physical hashes')
    complete=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if complete['selected']!=2:raise ArithmeticError('actual selected product step')
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    quarter=project.world(half,f['selected_ticks']);layers.append(f['material_ticks'])
    previous=json.loads((p/'certified_quarter_marked_harmonic_matrices.json').read_text())
    if previous['physical_branch']!='accepted_fixed_product_step' or any(hash_world(quarter[int(j)])!=v for j,v in previous['physical_hashes'].items()):
        raise ArithmeticError('physical hashes of the immediate certified predecessor')
    bridge=json.loads((p/'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json').read_text())
    step=json.loads((p/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json').read_text())
    z=np.load(p/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz')
    if bridge['selected'] is not None or step['bridge_selection'] is not None or step['chosen'] is None:
        raise ArithmeticError('requires the actual accepted period-informed physical step')
    if len({bridge['physical_parent'],step['previous_world_sha'],str(z['previous_sha']),hash_world(quarter)})!=1:
        raise ArithmeticError('release and complete joint predecessor identity')
    K=project.world(quarter,z['selected_ticks']);layers.append(z['material_ticks'])
    if hash_world(K)!=str(z['world_sha']) or np.array_equal(K,quarter):raise ArithmeticError('no changed whole integer world')
    chosen=step['trials'][step['chosen']]
    if chosen['geometry']>=1 or min(chosen['signed'])<=.3 or not arb(chosen['image'])>0:raise ArithmeticError('failed endpoint return')
    margin=[det_margin(c,g['locks'].radius) for c in layers]
    if np.min(margin)<=0:raise ArithmeticError('material regularity')
    return (K,ts,maps,step['endpoint']),dict(target='shape_changed_by_the_actual_joint_marked_period_and_three_gram_step',
        material_margins=margin,previous=hash_world(quarter),changed=hash_world(K),frozen_target=step['target_sha'],selected=int(step['chosen'])),previous

def main():
    ctx.prec=185
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    X,identity,old=reconstruct();K,ts,maps,proof=X
    ref=json.loads((p/'actual_fixed_affine_reference_harmonic_matrix_and_its_canonical_metric_error_from_the_returned_429_control_world.json').read_text())
    R=list(map(arb,ref['matrix']))
    coarse=(33,39);B=Basis(points(coarse),*SH,1);ids=np.unique(np.r_[0,140,np.arange(0,len(ts),4),len(ts)-1])
    H=np.array([fit(K[j],coarse,B) for j in ids])
    pair=max(((i,j) for i in range(len(ids)) for j in range(i)),key=lambda a:eigvalsh(H[a[0]],H[a[1]])[-1])
    target=np.array([float(x.mid()) for x in R]);target=np.array([[target[0],target[1]],[target[1],target[2]]])
    extreme=max(range(len(ids)),key=lambda j:max(eigvalsh(H[j],target)[-1],eigvalsh(target,H[j])[-1]))
    sel=sorted(set(map(int,[0,24,140,164,292,len(ts)-1,ids[pair[0]],ids[pair[1]],ids[extreme]])))
    mat,counts=integrate([K[j] for j in sel],o);mat=dict(zip(sel,mat))
    lower,upper=ratio(mat[140],mat[0],(11,12));gain=(arb(old['class_interval'][0])-upper).lower()
    pairs=[];fixed=[]
    for i,j in enumerate(sel):
        for k in sel[:i]:
            lo,hi=distance(mat[j],mat[k]);pairs.append([j,k,str(lo),str(hi),str(((lo-1)/(lo+1)).lower())])
        lo,hi=distance(mat[j],R);fixed.append([j,str(lo),str(hi),str(((lo*lo-1)/(lo*lo+1)).lower())])
    rec=dict(physical_branch=identity['target'],successor_identity=identity,own_endpoints=proof,
        physical_hashes={j:hashlib.sha256(K[j].astype('<i8').tobytes()).hexdigest() for j in sel},H={j:list(map(str,v)) for j,v in mat.items()},
        counts=counts,class_interval=list(map(str,(lower,upper))),marked_class_reduction_from_certified_quarter=str(gain),independent_endpoint_pair=[str(x) for x in distance(mat[0],mat[len(ts)-1])],pairs=pairs,actual_single_affine_target=fixed)
    report(o,'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json',rec)
    print('true changed integrable world class interval and gain relative to the certified registered quarter',rec['class_interval'],str(gain),
          max(pairs,key=lambda v:float(arb(v[-1]).mid())),max(fixed,key=lambda v:float(arb(v[-1]).mid())),flush=True)
    tube.actual=lambda:X;tube.main()
if __name__=='__main__':main()
