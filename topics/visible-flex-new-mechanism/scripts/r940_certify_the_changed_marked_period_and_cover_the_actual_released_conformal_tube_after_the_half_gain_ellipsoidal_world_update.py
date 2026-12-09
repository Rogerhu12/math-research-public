"""Reconstruct precisely the half-gain anisotropic integer movie and verify its marked energies and its own full tube input."""
from pathlib import Path
import json,hashlib
import numpy as np
from flint import arb,ctx
import conformal_weighted_area as raw
import cover_released_conformal as tube
from next_anisotropic_torus import net,Q
from directed_energy_pairs import integrate,fit,ratio,distance,points,Basis,SH,eigvalsh,report
from supported_world_step import receiver

def actual_half():
    K,ts,b,_=raw.actual()
    data=np.load(Path('previous')/'actual_anisotropic_integer_spline_knots_before_the_released_conformal_motion.npz')
    rec=json.loads((Path('previous')/'joint_anisotropic_physical_period_and_frozen_metric_exchange_with_repriced_released_conformal_endpoints.json').read_text())
    idx=int(data['selected'])
    if not rec['accepted'] or int(data['denominator'])!=Q or float(data['tested_gains'][idx])!=.5:raise ArithmeticError('wrong selected real shape')
    Kp=net(K,data[f'control_{idx}'])
    return Kp,ts,b,rec['directed_endpoints']

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,b,proof=actual_half()
    parent=json.loads((p/'directed_full_torus_marked_energy_after_the_nonzero_eighty_over_256_world_correction_and_its_entire_conformal_orbit.json').read_text())
    old=json.loads((p/'strict_parent_and_changed_harmonic_class_energy_and_full_hodge_comparison_on_the_actual_physical_update.json').read_text())
    ref=next(k for k in old['matrices'] if k.startswith('reference_'))
    R=list(map(arb,old['matrices'][ref]))
    f,base,_,_,_,_=receiver(lambda n:np.load(p/n))
    coarse=(33,39);B=Basis(points(coarse),*SH,1)
    ids=np.unique(np.r_[0,140,np.arange(0,len(ts),4),len(ts)-1])
    H=np.array([fit(K[j],coarse,B) for j in ids]);Hr=fit(base[int(ref.split('_')[1])],coarse,B)
    pair=max(((i,j) for i in range(len(ids)) for j in range(i)),key=lambda a:eigvalsh(H[a[0]],H[a[1]])[-1])
    wt=max(range(len(ids)),key=lambda j:max(eigvalsh(H[j],Hr)[-1],eigvalsh(Hr,H[j])[-1]))
    sel=sorted(set(map(int,[0,140,ids[pair[0]],ids[pair[1]],ids[wt]])))
    M,counts=integrate([K[j] for j in sel],o);mat=dict(zip(sel,M))
    low,hi=ratio(mat[140],mat[0],(11,12))
    gain=(arb(parent['class_interval'][0])-hi).lower();pairs=[];target=[]
    for i,j in enumerate(sel):
        for k in sel[:i]:
            l,h=distance(mat[j],mat[k]);pairs.append([j,k,str(l),str(h),str(((l-1)/(l+1)).lower())])
        l,h=distance(mat[j],R);target.append([j,str(l),str(h),str(((l*l-1)/(l*l+1)).lower())])
    info=dict(physical_hashes={j:hashlib.sha256(K[j].astype('<i8').tobytes()).hexdigest() for j in sel},
              H={k:list(map(str,v)) for k,v in mat.items()},counts=counts,class_interval=list(map(str,(low,hi))),
              strict_class_gain=str(gain),pairs=pairs,fixed_reference=target)
    print('true actual anisotropic period against the initial torus and the previous bound',str(low),str(hi),str(gain),
          max(pairs,key=lambda v:float(arb(v[-1]).mid())),max(target,key=lambda v:float(arb(v[-1]).mid())),flush=True)
    report(o,'directed_marked_periods_on_the_actual_half_gain_anisotropic_conformal_torus.json',info)
    tube.actual=actual_half
    tube.main()
if __name__=='__main__':main()
