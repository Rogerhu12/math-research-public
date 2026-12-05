"""Restore the accepted 3745-coordinate physical field and evaluate its resolved wall/amplitude response."""
from pathlib import Path
import inspect
import json

import numpy as np

import fold_a60_actual_3745_fixed_section_relaxation_4f20805d as prior
import fold_a90_h00218_connected_fixed_wall_root_4f20805d as connected
import fold_a45_joint_h00285_adaptive_sections_4f20805d as sections
from fold_theta256_saved_arrays_4f20805d import unpack

branch,fold,cp,radial,require=sections.branch,sections.fold,sections.cp,sections.radial,sections.require


def checked(a,spec):
    return prior.original.signed(a.base,*spec)


def initial(a,p,tmp):
    rec=checked(a,p['accepted_receipt'])
    reg=checked(a,p['receipt_registration'])
    physical=checked(a,p['physical_section_request'])
    require(rec['producer']==reg['producer'] and rec['producer_commit']==reg['source_sha'] and
            p['physical_section_request']==[reg['plan'],reg['plan_sha256']] and
            all(radial.sha(a.base/n)==v for n,v in physical['operators'].items()),
            'Different sixty-degree source or physical section')
    a.plan_sha=p['physical_section_request'][1]
    st,model,y,D,L,chord,coordinates,work,g0,rank,audit=prior.setup.build(a,physical,tmp)
    h,C=st['h'],st['C']
    require((h,C)==(rec['actual_controls']['h_mm'],rec['actual_controls']['C_mm']) and
            rec['actual_controls']['angle_deg']==60 and model.size==3745 and D.shape==(3745,3736) and
            not rank['chord_residual_resolved'] and audit['reference_h_mm']==.028 and
            not np.any(D[-1]) and not np.any(L[-1]),'Different resolved section or physical chord')
    source=reg['source']
    folder=a.base/source
    raw=(folder/'run.json').read_bytes()
    mf=json.loads(raw)
    require(len(raw)==reg['manifest']['bytes'] and radial.sha(folder/'run.json')==reg['manifest']['sha256']
            and mf['source_sha']==reg['source_sha'] and mf['script_sha256']==reg['script_sha256']
            and reg['plan_sha256'] in mf['job']['args'] and mf['solver_step']=='success',
            'Different 3745-coordinate producer')
    members=[r['member'] for r in rec['stages'].values()]
    packet,proof=prior.original.prior.fetch.fetch_members(a,reg['producer'],members+list(reg['files']),tmp)
    require(proof['receipt_sha256']==reg['manifest']['sha256'],'Different original 3745-state artifact')
    for n,v in reg['files'].items():
        file=packet/n
        require(mf['outputs'][n]['sha256']==proof['members'][n]==v['sha256'] and
                file.stat().st_size==v['bytes'] and radial.sha(file)==v['sha256'],'Changed original physical record '+n)
    original=json.loads((packet/'fixed_section_result.json').read_bytes())
    require(original['both_sources_stationary_on_optimized_chart'] and
            original['optimized_directions']==3736,'Different accepted fixed section')
    parents={}
    off,A=model.projected_equator(np.pi/3)
    for order in (3,5):
        key='G'+str(order)
        row=rec['stages'][key]
        observed=row['actual']
        entry=original['stages'][key]
        file=packet/row['member']
        require(row['npz_sha256']==mf['outputs'][row['member']]['sha256']==proof['members'][row['member']]
                and entry['actual_state']['npz_sha256']==row['npz_sha256'] and
                entry['status']=='stationary' and observed==entry['observables'],'Different original field')
        with np.load(file,allow_pickle=False) as z:
            x,g,old_jets=z['x'].copy(),z['g'].copy(),z['material_jets'].copy()
        require(x.shape==g.shape==(3745,) and radial.digest(x)==observed['x_sha256'] and
                radial.digest(g)==observed['gradient_sha256'] and x[-1]==observed['exact_chord_coordinate'] and
                max(cp.max_relative(v,w) for v,w in zip(cp.sampled_jets(model,x),old_jets,strict=True))<1e-9
                and max(abs(off+A@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8 and
                max(abs(L.T@g-observed['control_reactions_N']))<1e-9 and
                np.max(abs(D.T@g))<=a.inner_target,'Changed original physical field or source forces')
        parents[order]=dict(x=x,g=g,m=dict(x_sha256=observed['x_sha256'],h_mm=h,C_mm=C),
                 sha=row['npz_sha256'],member=reg['producer']+'/'+row['member'],observed=observed)
    require(np.array_equal(parents[3]['x'],parents[5]['x']),'Different two-rule anchor field')
    a.K,a.angle=65,60
    registered_plan=checked(a,p['fold_plan'])
    require(a.fold_plan==registered_plan and a.fold_plan['seed_h_mm']==.028,'Different physical reference')
    a.plan_sha=p['fold_plan'][1]
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    a.reference_whitening_error=float(np.linalg.norm(D.T@(model._reference@D)-np.eye(D.shape[1]),ord=np.inf))
    require(a.reference_whitening_error<1e-5,'Different fixed-section reference')
    fold.wall(model,h)
    setup=(model,off,A,L,D,st['raw'],st['rules'])
    return setup,parents,chord,dict(coordinates=coordinates,original_3745_field=parents[5]['m']['x_sha256'],
        preserved_chord_coordinate=float(parents[5]['x'][-1]),independent_directions=3736,
        raw_chord_status=rank,old_reference_h_mm=.028,gauge_H0_whitening_inf=a.reference_whitening_error,
        all_35_target_phases_replayed=audit['all_35_pass_on_native_and_independent_samples'])


def solver():
    # The original Cartesian section kernel takes its whole model from setup.
    # Only these two fixed source metadata literals belonged to its 45-degree caller.
    source=inspect.getsource(sections.solve)
    require(source.count('angle_deg=45')==source.count('reference_seed_h_mm=.034')==1,
            'Fixed-wall section metadata changed')
    source=source.replace('angle_deg=45','angle_deg=60').replace('reference_seed_h_mm=.034','reference_seed_h_mm=.028')
    source=source.replace('M9/F15 plus 24 true F5 displacements','M9/F15 plus 24 material directions and fixed original chord offset')
    marker='            w = sensitivities[0]'
    require(source.count(marker)==1,'Changed fixed-section sensitivity interface')
    source=source.replace(marker,marker+"\n            a.last_sensitivities=(order,radial.digest(field),sensitivities)")
    env=dict(sections.solve.__globals__)
    exec(compile(source,sections.__file__+'::60_actual_chord_section','exec'),env)
    from types import SimpleNamespace
    section60=SimpleNamespace(solve=env['solve'])
    return branch.bound(connected.make_section_solver,section=section60,branch=branch)()


def response(a,setup,stage,role,order,chord,actual=None,vectors=None):
    model,_,A,L,D,_,_=setup
    m=stage['m']
    rec=m['latest_observation']
    index=a.out/'points'/role/('G'+str(order))/'states/blocks/full_section/index.json'
    reg=json.loads(index.read_bytes())
    cover=m['source_block_coverage']['full_section']
    require(reg['completed']==reg['total']==cover['completed_blocks']==(328 if order==3 else 556)
            and radial.sha(index)==cover['index_sha256'] and reg['contract_sha256']==cover['contract_sha256'],
            'Different physical response accumulator')
    data=unpack(index,3745)
    if vectors is None:
        w,vh,proof=branch.inputs.sensitivities(dict(m=m,x=stage['x'],arrays=data),D,L[:,0])
    else:
        w,vh=vectors
        proof=dict(H_sha256=radial.digest(data['H']))
    g,gb=data['force'],data['force_bend']
    require(max(abs(A@w-[1.,0.]))<1e-8 and max(abs(model.gauge@w))<1e-8 and
            max(abs(A@vh))<1e-8 and max(abs(model.gauge@vh))<1e-8,'Physical sensitivities left their controls')
    fm,fb=float(w@(g-gb)),float(w@gb)
    rh=(fm+3*fb)/m['h_mm']
    require(abs((fm+fb)-rec['relaxed_radial_force_N'])<=1e-9 and
            abs(rh-rec['dr_dh_N_per_mm'])<=1e-9,'Split physical response differs from the unshifted derivative')
    if actual is not None:
        require(np.array_equal(actual['x'],stage['x']) and
                abs(rec['energy_J']-actual['observed']['total_J'])<=1e-18+1e-7*abs(rec['energy_J']) and
                np.max(abs(g-actual['g']))<=1e-9+1e-7*np.max(abs(g)),
                'The original actual source did not replay at its fixed field')
    require(stage['x'][-1]==a.chord_coordinate,'The retained affine chord coefficient changed')
    return w,vh,dict(amplitude_direction_sha256=radial.digest(w),wall_direction_sha256=radial.digest(vh),
        membrane_gradient_sha256=radial.digest(g-gb),bending_gradient_sha256=radial.digest(gb),
        total_gradient_sha256=radial.digest(g),membrane_amplitude_work_N=fm,bending_amplitude_work_N=fb,
        dr_dh_N_per_mm=rh,k_N_per_mm=rec['k_N_per_mm'],raw_original_chord_work=float(chord@g),
        field=m['x_sha256'],checkpoint=stage['sha'],full_H_sha256=proof['H_sha256'],source_index=cover,
        full_source_replayed_at_previous_actual_field=(actual is not None))
