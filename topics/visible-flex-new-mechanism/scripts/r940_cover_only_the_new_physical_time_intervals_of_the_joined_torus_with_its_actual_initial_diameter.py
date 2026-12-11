"""Certify precisely the time intervals whose physical control nets changed on the joined torus."""
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

import conformal_weighted_area as conformal
import cover_released_conformal as tube
import registered_world_fourier_correction_on_the_closed_second_torus as saved
from selected_changed_physical_joined_torus import ID, ZIP

PRE='the_selected_complete_time_path_with_both_changed_late_harmonic_classes.npz'
REC='two_complete_joined_tori_with_early_tensor_and_both_late_marked_period_improvements.json'
NEW='the_changed_integer_spline_with_its_original_and_correction_pole_clocks_and_common_material_chart.npz'
RESULT='independent_early_and_late_physical_controls_on_the_joined_registered_torus_against_one_frozen_tensor.json'
OUT='continuous_geometry_in_every_really_changed_interval_of_the_jointly_corrected_registered_torus.json'


def main():
    ctx.prec=190
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    manifest=read('bound_complete_physical_parent.json');parent=read(REC);trial=read(RESULT)
    if manifest['run']!=ID or manifest['sha256']!=ZIP or not trial['finished']:
        raise ArithmeticError('different physical correction')
    parentworld=parent['trials'][parent['selected']]
    if (trial['source']!=parentworld['world'] or parentworld['all_tube_slabs']!=332 or
            parent['selected_material_two_jet_error']!=0):
        raise ArithmeticError('different previously certified physical path')
    with np.load(p/PRE,allow_pickle=False) as a,np.load(p/NEW,allow_pickle=False) as b:
        if set(a.files)!=set(b.files):raise ArithmeticError('portable schema mismatch')
        for k in a.files:
            if k not in ('integer_world','world_sha') and not np.array_equal(a[k],b[k]):
                raise ArithmeticError('changed previous registration, pole, or comparison tensor')
        K=a['integer_world'].copy();Y=b['integer_world'].copy();ts=b['clock'].copy()
        mp=dict(knots=b['pole_knots'].copy(),centers=b['pole_centers'].copy(),denominator=int(b['pole_denominator']))
        if 'additive_centers' in b:
            raise ArithmeticError('this actual selected ending must have the certified original linear pole clock')
    if saved.fit.digest(K)!=trial['source'] or saved.fit.digest(Y)!=trial['world_sha'] or not np.array_equal(K[0],Y[0]):
        raise ArithmeticError('different true initial section or corrected physical array')
    changed=np.any(K!=Y,axis=tuple(range(1,K.ndim)));ids=np.flatnonzero(changed[:-1]|changed[1:])
    groups=np.split(ids,np.flatnonzero(np.diff(ids)>1)+1) if len(ids) else []
    selected=trial['selected'];terminal=parentworld
    if selected['1']:
        terminal=trial['terminal_macro_checks'][str(selected['1'])]
        if not terminal['valid']:raise ArithmeticError('changed endpoint has no signed witnesses')
        marks,image=terminal['signed'],terminal['image']
    else:marks,image=terminal['marked_motion'],terminal['image_motion']
    if min(map(arb,marks))<=arb(3)/10 or not arb(image)>0:raise ArithmeticError('endpoint displacement')
    ep=read('a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json')['unchanged_endpoint_proof']
    cap=arb(read('prior_true_initial_cage_for_the_second_torus.json')['raw_cap'])
    if not cap<=arb(ep['raw_diameter']):raise ArithmeticError('different certified initial diameter')
    S=dict(physical_world=trial['world_sha'],certified_parent=trial['source'],initial_diameter=trial['initial_diameter'],
           changed_slabs=ids.tolist(),unchanged_certified=332-len(ids),groups=[],signed=marks,image=image,complete=False)
    # Price the complete held movie, including the original middle between the changed time bands.
    from cubic_pole_registered_torus import load as open_movie
    model,view=open_movie(p/NEW)
    q=view['price_material'];tt=np.unique(np.r_[view['price_times'],ts,(ts[:-1]+ts[1:])/2])
    W=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    q0=model.jets(0.,q,model.state(0.),1);W0=np.linalg.inv(np.linalg.cholesky(q0@q0.swapaxes(1,2)))
    measured=np.zeros((2,2))
    for t in tt:
        T=model.jets(float(t),q,model.state(float(t)),1)
        for j,L in enumerate((W,W0)):
            measured[j]=np.maximum(measured[j],saved.spectral(T,L)[0])
    S['whole_held_tensor_sides']=measured.tolist();S['whole_held_size']=[len(tt),len(q)]
    original_cpp=conformal.area.CPP;original_report=tube.report
    def save():original_report(o,OUT,S)
    save()
    for region in groups:
        for start in range(0,len(region),5):
            block=region[start:start+5];l,u=int(block[0]),int(block[-1]+1)
            conformal.area.CPP=original_cpp
            tube.actual=lambda:(Y[l:u+1],ts[l:u+1],mp,dict(ep,raw_diameter=str(cap)))
            def record(directory,name,v):
                group=dict(first=l,stop=u,focal=v['focal_remaining'],pairs=v['pair_remaining'],
                     focal_slabs=[l+j for j in v['focal_phases']],pair_slabs=[l+j for j in v['pair_phases']],
                     work=v['separated_and_focal_counts'])
                S['groups'].append(group)
                for name in ('remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt',
                     'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz',
                     'continuous-new-full-step-slab-counts.txt'):
                    source=o/name
                    if not source.exists():raise ArithmeticError('missing exact remaining addresses or slab input')
                    source.replace(o/('changed-%03d-%03d-'%(l,u)+name))
                save();print('certified or isolated actual joined-torus slab group',group,flush=True)
            tube.report=record;tube.main()
    S['complete']=True
    S['all_332_proved']=all(v['focal']==0 and v['pairs']==0 for v in S['groups'])
    save();print('actual changed registered torus intervals and inherited identical intervals',S,flush=True)


if __name__=='__main__':main()
