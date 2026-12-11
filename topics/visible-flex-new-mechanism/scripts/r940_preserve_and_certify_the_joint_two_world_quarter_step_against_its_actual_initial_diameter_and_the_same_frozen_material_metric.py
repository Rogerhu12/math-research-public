"""Preserve the attained two-world quarter step and verify both its periods and its own continuous normal tube."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import continuous_cover_on_the_returned_whole_knot_torus as prior
import portable_registered_integer_world as portable
import conformal_weighted_area as conformal
import cover_released_conformal as tube
import directed_energy_pairs as periods
import four_true_torus_periods as four
from selected_actual_two_world_quarter_step import ID,ZIP

OUT='directed_coverage_and_independent_full_metric_of_the_attained_two_world_quarter_step.json'
PAR='the_complete_registered_integer_torus_after_the_quarter_step_between_the_two_closed_worlds.npz'
CHANGED='d4eba49e43369dd52dc0d97b43d61a96d9be4e78f9ed474542d22af0287d7816'
REPORT='combined_early_and_terminal_strain_fields_on_the_two_actual_accepted_closed_physical_tori.json'
COEFF='the_attained_complete_spatial_torus_and_registered_control_fields_after_two_worlds_are_combined.npz'


def main():
    ctx.prec=190;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');rec=read(REPORT)
    if bind['run']!=ID or bind['sha256']!=ZIP or not rec['finished'] or rec['changed']!=CHANGED:
        raise ArithmeticError('wrong physical two-world acceptance')
    if rec['selected'] is None:raise ArithmeticError('no physical step')
    choice=rec['trials'][rec['selected']]
    with np.load(p/prior.PAR,allow_pickle=False) as z:bank={k:z[k].copy() for k in z.files}
    with np.load(p/COEFF,allow_pickle=False) as z:
        Y=z['raw_world'].copy()
        if str(z['source'])!=str(bank['world_sha']) or int(z['accepted_divisor'])!=choice['denominator']:
            raise ArithmeticError('different step on underlying control array')
        last=int(bank['smooth_layer_count'])-1
        if not np.array_equal(z['material'],bank['smooth_material_layer_'+str(last)]):raise ArithmeticError('material layer changed')
    if prior.step.fit.digest(Y)!=CHANGED:raise ArithmeticError('changed array')
    base,view=portable.load(p/prior.PAR);bank['integer_world']=Y;bank['world_sha']=CHANGED
    np.savez_compressed(out/PAR,**bank);model,_=portable.load(out/PAR);ts=model.ts
    err=portable.compare(portable.saved.Movie(Y,ts,base.g,base.layers),model)
    ep=rec['endpoint'];marks=[arb(v['lower']) for v in ep['signed']]
    if min(marks)<=arb(3)/10 or not arb(ep['image_motion'])>0:raise ArithmeticError('wrong endpoint')
    ids=np.arange(len(ts)-1)
    S=dict(world=CHANGED,source=rec['world'],initial_diameter=ep['initial_physical_diameter'],signed=list(map(str,marks)),
           image=ep['image_motion'],held=choice['held_sides'],reference=rec['reference'],groups=[],finished=False,
           portable_jet_error=err,geometry_sampling=choice['geometry'],changed_count=int(np.any(Y!=base.K,axis=(1,2,3)).sum()))
    def save():prior.step.fit.report(out,OUT,S)
    save()
    q=view['price_material'];L=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    times=np.unique(np.r_[view['price_times'],ts,(ts[:-1]+ts[1:])/2,(np.arange(173)+.3927)/173])
    results=[]
    for m in (base,model):
        v=np.zeros((2,2));dots=np.zeros((2,2,3));T=m.jets(0.,q,m.state(0.),1)
        W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        for t in times:
            T=m.jets(float(t),q,m.state(float(t)),1)
            for a,C in enumerate((L,W)):
                x,ind=portable.saved.spectral(T,C)
                for k in (0,1):
                    if x[k]>v[a,k]:v[a,k]=x[k];dots[a,k]=[t,*q[ind[k]]]
        results.append(dict(sides=v.tolist(),sites=dots.tolist()));save()
    S['independent_comparison']=results;S['independent_size']=[len(times),len(q)];save()
    indices=[0,164,315,327,332];mat,work=periods.integrate([Y[k] for k in indices],out)
    S['marked_indices']=indices;S['marked_measures']=[list(map(str,v)) for v in mat];S['period_cells']=work
    S['common_marked']=four.simultaneous(mat);save()
    cpp=conformal.area.CPP
    blocks=np.split(ids,np.flatnonzero(np.diff(ids)>1)+1) if len(ids) else []
    for connected in blocks:
        for j in range(0,len(connected),36):
            block=connected[j:j+36];a,b=int(block[0]),int(block[-1]+1)
            conformal.area.CPP=cpp
            tube.actual=lambda:(Y[a:b+1],ts[a:b+1],model.g['maps'],ep)
            def capture(directory,name,result):
                group=dict(first=a,stop=b,focal=result['focal_remaining'],pair=result['pair_remaining'],
                           focal_slabs=[a+y for y in result['focal_phases']],pair_slabs=[a+y for y in result['pair_phases']],
                           counts=result['separated_and_focal_counts'])
                for name in ('remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt',
                        'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz',
                        'continuous-new-full-step-slab-counts.txt'):
                    f=out/name
                    if not f.exists():raise ArithmeticError('incomplete native coverage archive')
                    f.replace(out/('all-knot-%03d-%03d-'%(a,b)+name))
                S['groups'].append(group);save()
                print('new all-knot physical slab coverage',group,flush=True)
            tube.report=capture;tube.main()
    S['finished']=True
    S['all_332_certified']=all(a['focal']==0 and a['pair']==0 for a in S['groups'])
    save();print('actual accepted all-knot closed torus with independent time-slab coverage',
        {k:S[k] for k in ('world','initial_diameter','signed','image','held','common_marked','all_332_certified')},flush=True)


if __name__=='__main__':main()
