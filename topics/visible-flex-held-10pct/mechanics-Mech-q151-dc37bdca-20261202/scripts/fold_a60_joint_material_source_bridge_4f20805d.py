"""Read the two physical gradients at the signed sixty-degree, single-chord fixed section."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import fold_a60_actual_material_chord_center_4f20805d as original
import fold_a60_actual_chord_to_common_materials_4f20805d as transfer
import fold_original48_registered_material_space_4f20805d as material
import fold_wall_complete_material_virtual_work_4f20805d as virtual
from fold_source_checkpoint_4f20805d import atomic_json

radial, require = original.radial, original.require
DEGREES = material.phase.DEGREES
STEPS = np.array([1.e-4, -1.e-4, 5.e-5, -5.e-5])


def common_frame(a, spec, state, tmp):
    """Use measured unit borders from the same material grid at the current reference h."""
    chord = state['model']
    old = chord.legacy_parent
    require(old.h == chord.h == .028 and old.size == 3720 and chord.size == 3721,
            'Different original 48-ring M9 material frame')
    family, evidence = material.phase.extend(old)
    folder, proof = original.prior.fetch.fetch_members(a, spec['producer'], list(spec['members']), tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and proof['members'] == spec['members'],
            'Wrong original unit-border producer')
    chart = json.loads((folder/'material_coordinate_replay.json').read_bytes())
    declared = json.loads((folder/'G5_measured_material_work.json').read_bytes())['actual_work']
    require(chart['native_reference_h_mm'] == .034 and chart['source_snapshot_sha256'] == radial.sha(Path(material.phase.__file__))
            and [v['angle'] for v in declared] == list(DEGREES), 'Different material registrations')
    total = np.zeros((3755, 35))
    for name, power in [('membrane_per_h',1), ('bending_per_h3',3)]:
        row = chart['measured_native_borders'][name]
        require(row['completed'] == 35 and row['index_sha256'] == spec['members'][row['index_file']]
                and row['HVP_relative'] < 2.e-8, 'Incomplete registered natural border')
        with np.load(folder/row['index_file'], allow_pickle=False) as z:
            b = z['columns']
            require(b.shape == total.shape and int(z['done']) == 35 and str(z['contract']) == row['contract']
                    and radial.digest(b) == row['columns_sha256'], 'Changed material border')
            total += old.h**power * b
    saved = dict(units=np.asarray(chart['geometry']['coordinate_units']), native_border=total,
                 resolved=np.array([v['natural_normalized'] for v in declared]))
    result = dict(columns=[dict(native_reference_resolved=v['natural_normalized']) for v in declared])
    # Undo only the original chord correction of the two affine lifts. It had zero old-mode tail.
    v, lifts = state['D'][:,-1], state['L']
    require(v[-1] != 0. and np.all(state['D'][-1,:-1] == 0.), 'Missing retained eight-constraint splitting')
    oldlift = lifts[:-1] - np.outer(v[:-1]/v[-1], lifts[-1])
    oldD = state['D'][:-1,:-1]
    old._reference = chord._reference[:-1,:-1]
    model, off, rows, L, D, _, audit = material.full_space(old, family, oldD, oldlift, saved, result, 60)
    audit.update(native_border_source=proof, measured_unit_border_h_mm=.034,
                 recombined_reference_h_mm=old.h, independent_material_markers=evidence['true_snapshot_replay_max_by_jet'])
    new_x, column, transfer_info = transfer.transfer(chord,model,state['x'])
    require(np.max(abs(off+rows@new_x-[state['C'],0])) < 1.e-8
            and np.max(abs(model.gauge@new_x)) < 1.e-8, 'Transferred field changed the physical controls')
    return model,new_x,column,L,D,audit,transfer_info


def initial_sums():
    return dict(grad=np.zeros(3744), mapped_grad=np.zeros(3744), old_chord=np.zeros(1), energies=np.zeros((2,2)),
                area=np.full(2,np.finfo(float).max), peaks=np.zeros(3), jets_error=np.zeros(6),
                old_label_errors=np.zeros((11,6)), shifts=np.zeros(4), trial_area=np.full(4,np.finfo(float).max),
                direct_work=np.zeros(1), absolute_work=np.zeros(1))


def surface_peaks(block,y,sign):
    _,_,e,k = block.forms_at(y)
    values=[]
    for q in (e,e-sign*block.h*k/2,e+sign*block.h*k/2):
        u,v,w=q
        m=.5*(block.s.ai[0]*u+2*block.s.ai[1]*v+block.s.ai[2]*w)
        radius=np.sqrt(np.maximum(0.,m*m-block.s.detai*(u*w-v*v)))
        values.append(np.max(abs(m)+radius))
    return values


def sweep(a, state, model, y, rule, direction, signature):
    terms = virtual.blocks.spans(rule)
    n = len(terms)
    require(len(rule.u) == 128 and n == (328 if rule.meta['order'] == 3 else 556),
            'Different meridian or angular integration')
    path = a.out/('G'+str(rule.meta['order'])+'_bridge.npz')
    sums=initial_sums()
    start=0
    if path.exists():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['contract']) == signature and set(z.files) == {'contract','done',*sums}, 'Different bridge prefix')
            start=int(z['done'])
            require(0 < start <= n,'Invalid bridge cursor')
            for key, value in sums.items():
                saved=z[key]
                require(value.shape == saved.shape and value.dtype == saved.dtype and np.isfinite(saved).all(),
                        'Changed partial array '+key)
                sums[key]=saved.copy()
    old_x, parent = state['x'],state['model']
    pri = parent.legacy_parent
    for i,(chart,side,part) in enumerate(terms[start:],start+1):
        if time.monotonic() >= a.deadline:
            raise TimeoutError('Source-angular material section prefix preserved')
        tile = original.prior.pieces.ChartBlock(rule,chart,side,part)
        (b,j0,sgn),=radial.SplitQuadrature(model,tile,False).blocks()
        q,_,u,_=tile.integration(chart,side)
        # Both fields and all virtual displacements live on the same physical tile.
        old_col=original.prior.probe.chord(pri,chart,q,u,side)/parent.chord_norm
        legacy=copy(b)
        legacy.basis=copy(b.basis)
        legacy.basis.extra=[*b.basis.extra[:len(pri.basis.extra)],old_col]
        legacy.size=parent.size
        actual,f,em,eb,jac = virtual.forces(legacy,old_x)
        mapped,fnew,um,ub,jm = virtual.forces(b,y)
        absolute=np.max(abs(actual-mapped),axis=(1,2,3))
        sums['jets_error']=np.maximum(sums['jets_error'],absolute/np.maximum(1.,np.max(abs(actual),axis=(1,2,3))))
        sums['grad'] += b.basis.adj(f)
        sums['mapped_grad'] += b.basis.adj(fnew)
        sums['old_chord'][0] += np.vdot(old_col[1:],f).real
        sums['energies'] += [[em.sum(),eb.sum()],[um.sum(),ub.sum()]]
        sums['area']=np.minimum(sums['area'],[np.min(jac/j0),np.min(jm/j0)])
        sums['peaks']=np.maximum(sums['peaks'],surface_peaks(b,actual,sgn))
        sums['old_label_errors']=np.maximum(sums['old_label_errors'],model.old_label_error_upper)
        if direction is not None:
            delta=b.basis.apply(direction)
            sums['direct_work'][0]+=np.vdot(f,delta[1:]).real
            sums['absolute_work'][0]+=np.sum(abs(f*delta[1:]))
            for k,scale in enumerate(STEPS):
                _,jt,et,kt=b.forms_at(actual+scale*delta)
                mt=b.s.invariant(et,b.Cm)[0]
                bt=b.s.invariant(kt,b.Cb)[0]
                sums['shifts'][k]+=np.sum(mt-em)+np.sum(bt-eb)
                sums['trial_area'][k]=min(sums['trial_area'][k],np.min(jt/j0))
        if i%8 == 0 or i == n or time.monotonic() >= a.deadline:
            virtual.checkpoint(path,contract=signature,done=i,**sums)
    return sums,dict(member=path.name,sha256=radial.sha(path),completed=n,restored=start,rule=rule.meta)


def assess(state,tag,s,source,L,D,column):
    oldg=state['gradients'][tag]
    ob=state['obs'][tag]
    g=s['grad']
    original_g=np.r_[g[:3720],s['old_chord'][0]]
    gerr=float(np.max(abs(original_g-oldg)))
    energy=s['energies']/1000
    prior=np.array([ob['membrane_J'],ob['bending_J']])
    expected=np.array([ob[k] for k in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')])
    require(gerr<=1.e-9+1.e-7*np.max(abs(oldg)) and np.all(abs(energy[0]-prior)<=1.e-18+1.e-7*abs(prior))
            and np.all(abs(s['peaks']-expected)<=1.e-15+1.e-7*expected)
            and abs(s['area'][0]-ob['min_area_ratio'])<1.e-10,'Signed actual field or physical first variation failed')
    projected=D.T@g
    candidate=D.T@s['mapped_grad']
    pull=transfer.gradient_on_original_coordinates(g,column)
    r,Lold=L.T@g,state['L'].T@oldg
    excess=float(np.max(abs(projected)))
    return dict(source=source,validated_original_gradient_sha256=radial.digest(oldg),
        original_old_gradient_max_abs_error=gerr,actual_energy_J=energy[0].tolist(),common_candidate_energy_J=energy[1].tolist(),
        actual_original_phase_quadrature_peaks=s['peaks'].tolist(),actual_min_area_ratio=float(s['area'][0]),
        transferred_candidate_min_area_ratio=float(s['area'][1]),
        old_label_maximum_source_relative_by_jet=s['old_label_errors'].tolist(),
        entire_source_transfer_jet_relative=s['jets_error'].tolist(),sampled_transfer_within_original_jet_tolerance=bool(max(s['jets_error'])<=1.e-7),
        actual_gradient_on_common_directions_sha256=radial.digest(g),common_candidate_gradient_sha256=radial.digest(s['mapped_grad']),
        original_restriction_control_reactions_N=Lold.tolist(),common_control_lift_work_at_original_field_N=r.tolist(),
        pulled_back_candidate_chord_vs_physical_chord_work=float(pull[-1]-oldg[-1]),
        actual_full_inf=excess,actual_full_l2=float(np.linalg.norm(projected)),retained_M9_inf=float(max(abs(projected[:-24]))),
        added_24_work=projected[-24:].tolist(),mapped_candidate_full_inf=float(max(abs(candidate))),
        mapped_candidate_full_l2=float(np.linalg.norm(candidate)),mapped_candidate_added_24_work=candidate[-24:].tolist(),
        actual_work_over_fixed_section_tolerance=bool(excess>1.e-8),
        actual_work_over_engineering_tolerance=bool(excess>radial.GATE))


def run(a, plan, tmp):
    for path,expected in plan['sources'].items():
        require(radial.sha(a.base/path)==expected,'Changed registered code '+path)
    section=original.signed(a.base,*plan['original_request'])
    parent=original.signed(a.base,*section['actual_section_receipt'])
    require(parent['producer']['producer']==plan['producer'] and parent['state']['x_sha256']==plan['original_x'],
            'Different measured 60-degree one-chord field')
    state=original.original_frame(a,section,parent,tmp)
    model,y,column,L,D,registration,representation=common_frame(a,plan['archived_unit_borders'],state,tmp)
    require(model.h==.028 and len(y)==3744 and D.shape==(3744,3736),'Different material model or reference units')
    coord=original.signature(dict(controls=radial.digest(model.observables),gauge=radial.digest(model.gauge),
                                  units=radial.digest(model.phase_units),chord=radial.digest(column),
                                  native=original.cp.grid_identity(model),coordinates=[radial.digest(v) for v in model.basis.extra]))
    contract=original.signature([a.plan_sha,plan['original_x'],radial.digest(y),coord,state['h'],state['C']])
    restore={}
    if a.resume:
        run_id,att,case,_,_=a.resume.split('/')
        receipt=json.loads((a.base/'results/runs'/run_id/('extension-'+att+'-'+case)/'run.json').read_bytes())
        require(receipt['script_sha256']==radial.sha(Path(__file__)),'Different bridge producer')
        names=[n for n in ('G3_bridge.npz','G5_bridge.npz','selected_trial.npz') if n in receipt['outputs']]
        if names:
            path,proof=original.prior.fetch.fetch_members(a,a.resume,names,tmp)
            for name in names:
                shutil.copyfile(path/name,a.out/name)
            restore=proof
    # The reference chart has now been checked. All variational reads use the actual 0.0081785 mm wall.
    original.fold.wall(model,state['h'])
    virtual.checkpoint(a.out/'material_transfer_state.npz',x=y,chord_column=column,original_x=state['x'],contract=contract)
    report=dict(contract=contract,reference=registration,registered_transfer=representation,field_member='material_transfer_state.npz',
                archived_unit_borders_from=plan['archived_unit_borders']['producer'],real_section=parent['producer'],
                h_mm=state['h'],C_mm=state['C'],physical_coefficients=3744,fixed_section_coefficients=3736,
                new_equilibrium_solved=False,new_fold_established=False,new_stability_evaluated=False,restore=restore,levels={})
    atomic_json(a.out/'bridge_source.json',report)
    selector=None
    direction=None
    g3_trial_work=None
    for order,rule in state['rules'].items():
        tag='G'+str(order)
        key=original.signature([contract,rule.meta,None if direction is None else radial.digest(direction)])
        s,src=sweep(a,state,model,y,rule,direction,key)
        row=assess(state,tag,s,src,L,D,column)
        if order==3:
            path=a.out/'selected_trial.npz'
            if path.exists():
                with np.load(path,allow_pickle=False) as z:
                    require(str(z['contract'])==contract and str(z['G3_gradient'])==radial.digest(s['grad']),
                            'The saved physical test direction belongs to a different G3 gradient')
                    selector=int(z['index'])
                    direction=z['direction'].copy()
            else:
                selector=3712+int(np.argmax(abs(np.asarray(row['added_24_work']))))
                direction=D[:,selector].copy()
                virtual.checkpoint(path,contract=contract,G3_gradient=radial.digest(s['grad']),index=selector,direction=direction)
            require(3712<=selector<3736 and direction.shape==(3744,) and np.isfinite(direction).all()
                    and abs(direction@(model._reference@direction)-1.)<1.e-5
                    and max(np.max(abs(model.gauge@direction)),np.max(abs(model.projected_equator(np.pi/3)[1]@direction)))<1.e-8,
                    'Saved physical trial no longer satisfies the natural normalization or fixed controls')
            g3_trial_work=float(direction@s['grad'])
            row['selected_common_material_trial']=dict(index=selector,original_fixed_section_size=3736,
                physical_vector_sha256=radial.digest(direction),state_archive_sha256=radial.sha(path),
                current_actual_work=g3_trial_work)
        else:
            slope=np.dot(direction,s['grad'])
            shifts=s['shifts']
            direct=float(s['direct_work'][0])
            central=np.array([(shifts[j]-shifts[j+1])/(2*STEPS[j]) for j in (0,2)])
            extrapolated=(4*central[1]-central[0])/3
            uncertainty=max(abs(slope-direct),abs(direct-extrapolated),abs(central[0]-central[1]),
                            64*np.finfo(float).eps*s['absolute_work'][0])
            row['actual_finite_step']=dict(direction_selected_on_G3=int(selector-3712),fixed_section_index=selector,
                G3_work=g3_trial_work,G5_signed_work=float(direct),
                pullback_work=float(slope),finite_difference_central=central.tolist(),discrepancy_bound=float(uncertainty),
                steps=STEPS.tolist(),delta_energy_J=(shifts/1000).tolist(),min_area=s['trial_area'].tolist(),
                all_constraints_inf=float(max(np.max(abs(model.gauge@direction)),np.max(abs(model.projected_equator(np.pi/3)[1]@direction)))),
                observed_decrease=bool(np.any((shifts < -64*np.finfo(float).eps*np.sum(abs(s['energies'][0]))) & (s['trial_area']>0))),
                differentiated_work_exceeds_engineering_tolerance=bool(abs(direct)-uncertainty>radial.GATE))
        report['levels'][tag]=row
        atomic_json(a.out/'bridge_result.json',report)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=267.)
    parser.add_argument('--resume')
    a=parser.parse_args()
    a.inner_target=1.e-8
    a.deadline=time.monotonic()+60*a.minutes
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            run(a,original.signed(a.base,a.plan,a.plan_sha),Path(t))
    except TimeoutError as exc:
        radial.save(a.out/'budget.json',dict(reason=str(exc),plan_sha256=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
