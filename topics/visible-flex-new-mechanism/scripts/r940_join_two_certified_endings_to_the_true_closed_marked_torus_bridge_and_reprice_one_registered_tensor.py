"""Join the two individually proved torus endings to an actual proved early and middle registered world."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import portable_registered_integer_world as portable
import cubic_pole_registered_torus as curved
import four_true_torus_periods as periods
import directed_energy_pairs as directed
from selected_proved_spliced_world import ID,ZIP

saved=portable.saved
fit=saved.fit
REG='standalone_registered_integer_world_with_all_material_maps_and_static_target_samples.npz'
MERGE='one_actual_torus_with_the_accepted_early_tensor_and_late_marked_period_corrections.json'
END='continuous_geometry_and_directed_markers_for_two_actual_changed_torus_endings.json'
ET='terminal_integer_nets_and_marked_matrices_for_the_two_actual_torus_endings.npz'
SMALL='continuous_proof_of_the_small_terminal_marked_response_at_the_final_hundred_focal_ancestors.json'
OUT='two_complete_joined_tori_with_early_tensor_and_both_late_marked_period_improvements.json'
PAR='the_selected_complete_time_path_with_both_changed_late_harmonic_classes.npz'


def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    m=read('bound_complete_physical_parent.json')
    if m['run']!=ID or m['sha256']!=ZIP:raise ArithmeticError('different verified middle bridge')
    prefix=read(MERGE);endings=read(END);last=read(SMALL)
    if not prefix['whole_geometric_proof'] or prefix['portable_two_jet_error']!=0.:
        raise ArithmeticError('missing common certified prefix and reproducible chart')
    orig,grid=portable.load(p/REG);K=orig.K;ts=orig.ts
    if fit.digest(K)!=prefix['whole_world'] or len(ts)!=333 or prefix['bridge']>=327:
        raise ArithmeticError('different complete interior world')
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as z:
        old=z['integer_world'].copy()
        if (fit.digest(old)!=endings['parent'] or not np.array_equal(K[327:],old[327:]) or
            not np.array_equal(K[0],old[0])):raise ArithmeticError('initial face or entire terminal input differs')
    with np.load(p/ET) as z: tails={str(i):z['ending_'+str(i)].copy() for i in (1,3)}
    newest=read('continuous_geometry_at_the_new_physical_terminal_spline_and_its_simultaneously_changed_conformal_pole.json')
    if not newest['all_time_thickness_proved']:raise ArithmeticError('third terminal variant')
    with np.load(p/'the_complete_integer_torus_and_its_two_combined_pole_clocks.npz') as z:
        donor=z['integer_world']
        if (not np.array_equal(donor[:328],old[:328]) or fit.digest(donor)!=newest['physical_world'] or
            not np.array_equal(z['pole_knots'],orig.g['maps']['knots']) or
            not np.array_equal(z['pole_centers'],orig.g['maps']['centers'])):
            raise ArithmeticError('different cubic-pole world or left seam')
        tails['7']=donor[327:].copy()
        extra=(z['additive_knots'].copy(),z['additive_centers'].copy(),int(z['additive_denominator']))
        if not np.array_equal(extra[1][0],np.zeros(3)) or not np.array_equal(extra[0],ts[[327,330,332]]):
            raise ArithmeticError('different extra pole seam')
    q=grid['price_material'];W=np.linalg.inv(np.linalg.cholesky(grid['held_reference_tensor']))
    T0=orig.jets(0.,q,orig.state(0.),1);W0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    times=np.unique(np.r_[grid['price_times'],grid['geometry_times'],ts,(ts[:-1]+ts[1:])/2,
        ts[327]+(1-ts[327])*(np.arange(73)+.413)/73])
    times=times[times>=ts[327]]
    results=dict(registered_prefix=prefix['whole_world'],initial_diameter=prefix['initial_diameter'],
        marked_0_315=prefix['marked_0_315'],common_target=grid['reference_sha'],
        material_sites=len(q),actual_ending_times=len(times),trials={},selected=None)
    worlds={}
    baseH=read('directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json')
    initialH=list(map(arb,baseH['matrices'][list(map(int,baseH['knots'])).index(0)]))
    lateH=list(map(arb,read('a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json')['new_certified_315']))
    if 327 in list(map(int,baseH['knots'])):
        seamH=list(map(arb,baseH['matrices'][list(map(int,baseH['knots'])).index(327)]));seam_counts=[]
    else:
        rr,seam_counts=directed.integrate([K[327]],o);seamH=rr[0]
    endingsH={'1':periods.from_hex(p/'full_terminal_marked_trial_hex.txt'),
        '3':list(map(arb,endings['smaller_directed_matrix'])),'7':periods.from_hex(p/'joint_pole_marked_trial_hex.txt')}
    results['four_marked_knots']=[0,315,327,332];results['seam_integration_work']=seam_counts
    results['common_three_measures']=[list(map(str,h)) for h in (initialH,lateH,seamH)]
    for name,tail in tails.items():
        if name=='7':
            proof=dict(raw_world=newest['physical_world'],ending=newest['endpoint'],marked_0_terminal=newest['marked_0_terminal'])
            closed=newest['all_time_thickness_proved']
        else:
            proof=endings['trials'][name]
            closed=proof['five_slabs_proved'] if name=='1' else last['all_time_thickness_proved']
        if not closed or name=='3' and last['physical_world']!=proof['raw_world']:raise ArithmeticError('terminal proof')
        donor=old.copy();donor[327:]=tail
        if fit.digest(donor)!=proof['raw_world'] or not np.array_equal(tail[0],K[327]):raise ArithmeticError('terminal array or seam')
        Y=K.copy();Y[327:]=tail
        model=curved.Movie(Y,ts,orig.g,orig.layers,extra if name=='7' else None)
        sides=np.zeros(4);hot=np.zeros((4,3))
        for t in times:
            T=model.jets(t,q,model.state(t),1)
            a,ii=saved.spectral(T,W);b,jj=saved.spectral(T,W0)
            costs=np.r_[a,b];idx=np.r_[ii,jj];mask=costs>sides
            if np.any(mask):hot[mask]=np.column_stack((np.full(mask.sum(),t),q[idx[mask]]))
            sides=np.maximum(sides,costs)
        sign=proof['ending']['signed'];image=proof['ending']['image']
        if min(map(arb,sign))<=arb(3)/10 or not arb(image)>0:raise ArithmeticError('terminal marks')
        # The unchanged portion is bounded by the proved-prefix world's old held envelope.
        whole=np.maximum(sides[:2],np.asarray(prefix['measured_whole_sides']))
        vals=dict(world=fit.digest(Y),terminal=proof['raw_world'],frozen_terminal_sides=sides[:2].tolist(),
            true_initial_terminal_sides=sides[2:].tolist(),whole_held_upper=whole.tolist(),
            terminal_sites=hot.tolist(),marked_0_terminal=proof['marked_0_terminal'],
            marked_motion=sign,image_motion=image,all_tube_slabs=332)
        vals['simultaneous_marked_test']=periods.simultaneous([initialH,lateH,seamH,endingsH[name]])
        vals['terminal_measure']=list(map(str,endingsH[name]))
        results['trials'][name]=vals;worlds[name]=Y;fit.report(o,OUT,results)
    pref=min(results['trials'],key=lambda k:(max(results['trials'][k]['whole_held_upper']),
        float(arb(results['trials'][k]['marked_0_terminal'][1]).upper())))
    Y=worlds[pref];results['selected']=pref
    with np.load(p/REG,allow_pickle=False) as z:
        table={k:z[k].copy() for k in z.files if k not in ('integer_world','world_sha')}
    if pref=='7':
        table.update(additive_knots=extra[0],additive_centers=extra[1],additive_denominator=extra[2])
    np.savez_compressed(o/PAR,integer_world=Y,world_sha=fit.digest(Y),**table)
    model,vg=curved.load(o/PAR)
    check=curved.Movie(Y,ts,orig.g,orig.layers,extra if pref=='7' else None)
    results['selected_material_two_jet_error']=portable.compare(model,check)
    t=(float(ts[330])+1.)/2;pts=grid['price_material'][:17]
    if not np.array_equal(model.jets(t,pts,model.state(t),2),check.jets(t,pts,check.state(t),2)):
        raise ArithmeticError('terminal curved-pole jet mismatch')
    fit.report(o,OUT,results);print('three completely proved endings on the same registered bridge',results,flush=True)


if __name__=='__main__':main()
