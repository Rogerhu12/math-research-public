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

def reconstruct():
    p=Path('previous');old,ts,maps,_,kind=accepted();prj=Projector();_,_,g,_=load_world()
    a=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
    half=prj.world(old,a['selected_ticks'])
    prev=json.loads((p/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    if kind!='integrable_periodic_spatial_controls' or prev['physical_branch']!='accepted_frozen_affine_target_joint_half':
        raise ArithmeticError('wrong base world or directed half-step parent')
    if any(hashlib.sha256(half[int(j)].astype('<i8').tobytes()).hexdigest()!=v for j,v in prev['physical_hashes'].items()):
        raise ArithmeticError('wrong certified half-step physical hashes')
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        names={Path(n).name for n in ar.namelist()}
    product='the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json'
    centers='real_conformal_center_motion_on_the_full_unaccepted_larger_raw_physical_torus.json'
    gauss='the_physical_full_three_gram_gauss_newton_correction_relative_to_one_fixed_positive_spatial_section_metric.json'
    matches=names.intersection([product,centers,gauss])
    if len(matches)!=1:raise ArithmeticError('one primary successor family required')
    which=next(iter(matches));step=json.loads((p/which).read_text())
    extra=[]
    if which==centers:
        if step['chosen'] is None:raise ArithmeticError('no accepted conformal-center return')
        z=np.load(p/'the_full_joint_raw_torus_and_the_new_conformal_supports_for_its_true_physical_geometry.npz')
        K=prj.world(old,z['raw_physical_ticks']);Z=dict(maps);Z['centers']=z['centers']
        if int(Z['denominator'])!=int(z['denominator']) or not np.array_equal(Z['knots'],z['knots']) or not np.array_equal(Z['centers'][[0,-1]],maps['centers'][[0,-1]]):
            raise ArithmeticError('conformal endpoints or interpolation clock changed')
        if hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()!=step['raw_world_hash']:raise ArithmeticError('raw full gain hash')
        maps=Z;proof=step['full_end'];extra=[z['material_ticks']];tag='full_gain_conformal_centers'
    else:
        K=half;extra=[a['material_ticks']]
        w=json.loads((p/product).read_text())
        if w['selected'] is not None:
            f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
            K=prj.world(K,f['selected_ticks']);extra.append(f['material_ticks'])
        if which==product:
            if w['selected'] is None:raise ArithmeticError('no accepted fixed-product world')
            proof=w['actual_new_endpoint'];tag='accepted_fixed_product_step'
        else:
            if step['previous_selection']!=w['selected'] or step['chosen'] is None:raise ArithmeticError('wrong Gauss-Newton parent or absent acceptance')
            d=np.load(p/'true_full_three_component_gauss_newton_torus_world_and_registered_shear_directions.npz')
            if hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()!=step['previous_world_sha']:raise ArithmeticError('wrong Gauss-Newton base')
            K=prj.world(K,d['selected_ticks']);extra.append(d['material_ticks'])
            if hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()!=str(d['world_sha']):raise ArithmeticError('wrong Gauss-Newton world')
            proof=step['endpoint'];tag='accepted_full_gram_Gauss_Newton'
    margins=[det_margin(c,g['locks'].radius) for c in extra]
    if np.min(margins)<=0:raise ArithmeticError('unproved material layer')
    return (K,ts,maps,proof),dict(target=tag,material_margins=margins),prev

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
    sel=sorted(set(map(int,[0,24,140,292,ids[pair[0]],ids[pair[1]],ids[extreme]])))
    mat,counts=integrate([K[j] for j in sel],o);mat=dict(zip(sel,mat))
    lower,upper=ratio(mat[140],mat[0],(11,12));gain=(arb(old['class_interval'][0])-upper).lower()
    pairs=[];fixed=[]
    for i,j in enumerate(sel):
        for k in sel[:i]:
            lo,hi=distance(mat[j],mat[k]);pairs.append([j,k,str(lo),str(hi),str(((lo-1)/(lo+1)).lower())])
        lo,hi=distance(mat[j],R);fixed.append([j,str(lo),str(hi),str(((lo*lo-1)/(lo*lo+1)).lower())])
    rec=dict(physical_branch=identity['target'],successor_identity=identity,own_endpoints=proof,
        physical_hashes={j:hashlib.sha256(K[j].astype('<i8').tobytes()).hexdigest() for j in sel},H={j:list(map(str,v)) for j,v in mat.items()},
        counts=counts,class_interval=list(map(str,(lower,upper))),marked_class_reduction_from_certified_joint_half=str(gain),pairs=pairs,actual_single_affine_target=fixed)
    report(o,'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json',rec)
    print('true changed integrable world class interval and gain relative to the certified registered half',rec['class_interval'],str(gain),
          max(pairs,key=lambda v:float(arb(v[-1]).mid())),max(fixed,key=lambda v:float(arb(v[-1]).mid())),flush=True)
    tube.actual=lambda:X;tube.main()
if __name__=='__main__':main()
