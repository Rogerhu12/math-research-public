"""Verify one accepted moving world using the immediate 429 parent for class reduction and the actual affine section for comparison."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import arb,ctx
from actual_integrable_successor_validator import load_actual
from directed_energy_pairs import integrate,fit,ratio,distance,points,Basis,SH,eigvalsh
from constant_area_parallel_repair import report
import cover_released_conformal as tube

def main():
    ctx.prec=185
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    X,identity,old=load_actual();K,ts,maps,proof=X
    if identity['target']!='immutable affine section 144':raise ArithmeticError('incorrect joint parent')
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
    rec=dict(physical_branch='accepted_frozen_affine_target_joint_half',successor_identity=identity,own_endpoints=proof,
        physical_hashes={j:hashlib.sha256(K[j].astype('<i8').tobytes()).hexdigest() for j in sel},H={j:list(map(str,v)) for j,v in mat.items()},
        counts=counts,class_interval=list(map(str,(lower,upper))),marked_class_reduction_from_429_parent=str(gain),pairs=pairs,actual_single_affine_target=fixed)
    report(o,'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json',rec)
    print('true joint world class interval and gain using its immediate parent and actual fixed reference',rec['class_interval'],str(gain),
          max(pairs,key=lambda v:float(arb(v[-1]).mid())),max(fixed,key=lambda v:float(arb(v[-1]).mid())),flush=True)
    tube.actual=lambda:X;tube.main()
if __name__=='__main__':main()
