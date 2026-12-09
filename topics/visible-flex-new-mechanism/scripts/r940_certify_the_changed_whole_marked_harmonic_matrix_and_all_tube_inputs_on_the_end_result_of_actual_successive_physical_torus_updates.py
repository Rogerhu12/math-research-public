"""Verify the actual selected anisotropic or spatially quadratic integer movie against directed energies and its own continuous tube inputs."""
from pathlib import Path
import json,hashlib
import numpy as np
from flint import arb,ctx
import conformal_weighted_area as raw
import cover_released_conformal as tube
from next_anisotropic_torus import net,Q
from directed_energy_pairs import integrate,fit,ratio,distance,points,Basis,SH,eigvalsh,report
from supported_world_step import receiver

def actual_selected():
    from real_quadratic_world_trial import parent as actual_parent
    K,ts,b,proof,_,number=actual_parent()
    p=Path('previous')
    later=p/'actual_spatially_quadratic_world_with_true_markers_tube_and_complete_period_spectrum.json'
    if later.exists():
        from spatial_quadratic_world import apply_movie
        rec=json.loads(later.read_text());choice=rec['selected'] if rec['accepted'] else rec['physically_qualified']
        if choice is not None:
            z=np.load(p/'complete_quadratic_world_step_and_all_real_harmonic_matrices.npz')
            K=apply_movie(K,z['selected_coefficients' if rec['accepted'] else 'qualified_coefficients'])
            proof=rec['endpoint_proof'] if rec['accepted'] else rec['qualified_endpoints']
            number+=1
    if number==0:raise ArithmeticError('no changed integer knots')
    return K,ts,b,proof

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,b,proof=actual_selected()
    parent=json.loads((p/'directed_marked_periods_on_the_actual_half_gain_anisotropic_conformal_torus.json').read_text())
    old=json.loads((p/'strict_parent_and_changed_harmonic_class_energy_and_full_hodge_comparison_on_the_actual_physical_update.json').read_text())
    ref=next(k for k in old['matrices'] if k.startswith('reference_'))
    R=list(map(arb,old['matrices'][ref]))
    f,base,_,_,_,_=receiver(lambda n:np.load(p/n))
    coarse=(33,39);B=Basis(points(coarse),*SH,1)
    ids=np.unique(np.r_[0,140,np.arange(0,len(ts),4),len(ts)-1])
    H=np.array([fit(K[j],coarse,B) for j in ids]);Hr=fit(base[int(ref.split('_')[1])],coarse,B)
    pair=max(((i,j) for i in range(len(ids)) for j in range(i)),key=lambda a:eigvalsh(H[a[0]],H[a[1]])[-1])
    wt=max(range(len(ids)),key=lambda j:max(eigvalsh(H[j],Hr)[-1],eigvalsh(Hr,H[j])[-1]))
    sel=sorted(set(map(int,[0,24,140,ids[pair[0]],ids[pair[1]],ids[wt]])))
    M,counts=integrate([K[j] for j in sel],o);mat=dict(zip(sel,M))
    low,hi=ratio(mat[140],mat[0],(11,12))
    gain=(arb(parent['class_interval'][0])-hi).lower();pairs=[];target=[]
    for i,j in enumerate(sel):
        for k in sel[:i]:
            l,h=distance(mat[j],mat[k]);pairs.append([j,k,str(l),str(h),str(((l-1)/(l+1)).lower())])
        l,h=distance(mat[j],R);target.append([j,str(l),str(h),str(((l*l-1)/(l*l+1)).lower())])
    info=dict(own_endpoints=proof,physical_hashes={j:hashlib.sha256(K[j].astype('<i8').tobytes()).hexdigest() for j in sel},
              H={k:list(map(str,v)) for k,v in mat.items()},counts=counts,class_interval=list(map(str,(low,hi))),
              strict_class_gain=str(gain),pairs=pairs,fixed_reference=target)
    print('true actual anisotropic period against the initial torus and the previous bound',str(low),str(hi),str(gain),
          max(pairs,key=lambda v:float(arb(v[-1]).mid())),max(target,key=lambda v:float(arb(v[-1]).mid())),flush=True)
    report(o,'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json',info)
    tube.actual=actual_selected
    tube.main()
if __name__=='__main__':main()
