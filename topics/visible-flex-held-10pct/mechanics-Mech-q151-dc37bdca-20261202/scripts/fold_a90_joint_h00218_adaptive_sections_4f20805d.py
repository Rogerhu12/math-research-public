"""Measure at most three fixed amplitudes at 0.00218 mm using the common 64-ring material dictionary."""
from copy import copy
import json
from pathlib import Path

import numpy as np

import amplitude_private_mapped_samples_4f20805d as transport
import fold_a90_joint_h00218_previous_fields_4f20805d as inputs
from fold_a45_fixed_wall_reaction_minimum_and_flanks_4f20805d import classify

branch, fold, cp, radial, require = inputs.branch, inputs.fold, inputs.cp, inputs.radial, inputs.require


def solve(a, setup, source, contract, role, order, mode, seed, target):
    model,off,A,L,D,raw,rules = setup
    folder = a.out/'points'/role/('G'+str(order))
    folder.mkdir(parents=True,exist_ok=True)
    parent = seed['m']
    h = a.target_h_mm
    node = branch.nested.signature([contract,role,order,mode,seed['sha'],target])
    pointer = folder/'progress.json'
    physical_stop = folder/'physical_stop.json'

    def saved():
        entry = json.loads(pointer.read_bytes())
        path = folder/entry['checkpoint_file']
        x,m,e = cp.load_state(path,entry['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(m['run_identity']==node and m['profile_contract']==contract and m['h_mm']==h and
                m['axes']==rules[order].meta and m['order']==order and m['mode']==mode and
                m['x_sha256']==entry['x_sha256'] and m['parent']['state_sha256']==seed['sha'],
                'Different fixed-wall stage or parent')
        branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@cp.reference_probes(model.size))
        return dict(x=x,m=m,member=str(path.relative_to(a.out)),sha=entry['checkpoint_sha256'])

    def terminal(state):
        m = state['m']
        return dict(status=m['status'],C_mm=m['C_mm'],x_sha256=m['x_sha256'],state=state['member'],
                    state_sha256=state['sha'],observation=m.get('latest_observation'),
                    reason=json.loads(physical_stop.read_bytes()) if physical_stop.exists() else None)

    if pointer.exists():
        state = saved()
        m = state['m']
        if m['status']=='solved':
            fold.trusted_parent(m)
            return state
        if physical_stop.exists() or m['status'] not in ('outer_iteration_budget','pre_relaxing_source_section',
                'pre_relaxed_source_section','assembling_source_section','assessed_source_section'):
            return terminal(state)
        C,x = m['C_mm'],state['x']
    else:
        C,x = target,seed['x']
        if C != parent['C_mm']:
            x = x + (C-parent['C_mm'])*seed.get('w',L[:,0])
            x = x+L@([C,0.]-off-A@x)
    require(.38*model.natural_C <= C <= 1.03*model.natural_C and max(abs(off+A@x-[C,0.]))<1e-8 and
            max(abs(model.gauge@x))<1e-8, 'Wrong fixed control or pose')
    q = radial.SplitQuadrature(model,rules[order],False)
    q.fold_output = folder
    q.fold_source_contract = source
    q.fold_external = {}
    q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log = {},[],[]
    child = copy(a)
    child.out,child.order,child.mode = folder,order,mode
    meta = dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=a.source_kernels,profile_contract=contract,
        run_identity=node,initial_x_sha256=radial.digest(x),K=65,M=9,angle_deg=90,mode=mode,order=order,
        original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,reference_seed_h_mm=.024,
        native_grid=raw,axes=rules[order].meta,fixed_section_D_sha256=radial.digest(D),
        one_mm_radial_lift_sha256=radial.digest(L[:,0]),material_phase_dictionary='M9/F15 plus 24 true F5 displacements',
        solver_tolerances=dict(inner=a.inner_target,force=a.force_target_N,curvature=a.curvature_target),
        parent=dict(x_sha256=parent['x_sha256'],state=seed['member'],state_sha256=seed['sha'],C_mm=parent['C_mm'],
                    incoming_h_mm=parent['h_mm'], predicted_C_mm=target))
    def prepare(args,plan):
        return model,q,off,A,L,D,x,h,C,meta
    def measured(quadrature, field, fixed, lift, guard):
        observation, dx, sensitivities = fold.full_section(quadrature,field,fixed,lift,guard)
        if sensitivities is not None:
            w = sensitivities[0]
            # lift-w = D y.  The measured induced infinity error of D.T H0 D
            # bounds its symmetric spectral error.  The new deformed H sets w.
            Qy = fixed.T @ (model._reference @ (lift-w))
            norm_limit = float(np.linalg.norm(Qy)/(1-a.reference_whitening_error))
            observation['coupling_response_l2_upper'] = norm_limit
            observation['linear_fixed_residual_force_bound_N'] = float(norm_limit*observation['projected_l2'])
        return observation,dx,sensitivities
    try:
        branch.bound(branch.enhanced.run,prepare=prepare,full_section=measured)(child,a.fold_plan)
    except ValueError as exc:
        if 'Requested section Newton budget exhausted' in str(exc):
            raise TimeoutError(str(exc)) from exc
        if 'Section descent failed' not in str(exc):
            raise
        radial.save(physical_stop,dict(status='line_search_stalled',reason=str(exc)))
    finally:
        fold.save_block_manifest(folder)
    require(pointer.exists(),'Missing stage pointer after physical return')
    state = saved()
    if state['m']['status']=='outer_iteration_budget':
        raise TimeoutError('Fixed-wall amplitude iterations exhausted at the saved physical field')
    if state['m']['status']!='solved' or physical_stop.exists():
        return terminal(state)
    fold.trusted_parent(state['m'])
    require(mode!='section' or abs(state['m']['C_mm']-target)<1e-10, 'Fixed flank moved')
    return state



def comparison(states):
    by_rule = {}
    for order, state in states.items():
        s = classify(state, 0.)
        s.pop('force_sign')
        s.pop('slope_sign')
        ob = state['m']['latest_observation']
        s.update(fixed_gradient_l2=ob['projected_l2'], response_l2_upper=ob['coupling_response_l2_upper'],
                 linear_force_uncertainty_N=ob['linear_fixed_residual_force_bound_N'],
                 measured_residual_correction_N=ob['finite_section_force_correction_N'])
        by_rule['G'+str(order)] = s
    coarse, fine = by_rule['G3'],by_rule['G5']
    require(coarse['C_mm']==fine['C_mm'] and coarse['h_mm']==fine['h_mm'] and
            coarse['fixed_section_positive'] and fine['fixed_section_positive'],
            'Different controls or unresolved full fixed section')
    force_difference = abs(coarse['relaxed_force_N']-fine['relaxed_force_N'])
    force_interval = [min(min(q['force_N'],q['relaxed_force_N'])-q['linear_force_uncertainty_N'] for q in by_rule.values())-force_difference,
                      max(max(q['force_N'],q['relaxed_force_N'])+q['linear_force_uncertainty_N'] for q in by_rule.values())+force_difference]
    slope_difference = abs(coarse['k_N_per_mm']-fine['k_N_per_mm'])
    slope_agreement = max(abs(q['k_N_per_mm']-q['direct_schur_N_per_mm']) for q in by_rule.values()) + slope_difference
    slope_interval = [min(q['k_N_per_mm'] for q in by_rule.values())-slope_agreement,
                      max(q['k_N_per_mm'] for q in by_rule.values())+slope_agreement]
    responses = {}
    for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
        u,v = coarse['source_observables'][key],fine['source_observables'][key]
        diff=abs(u-v)
        rel=diff/abs(v) if v else None
        responses[key]=dict(G3=u,G5=v,absolute_difference=diff,relative_to_G5=rel,
                            passes_2pct=rel<=.02 if rel is not None else diff==0)
    def sign(interval):
        return 1 if interval[0]>0 else -1 if interval[1]<0 else 0
    return dict(C_mm=fine['C_mm'], h_mm=fine['h_mm'], by_rule=by_rule, physical_response=responses,
        same_x=coarse['x_sha256']==fine['x_sha256'], G3_G5_relaxed_force_difference_N=force_difference,
        measured_force_interval_N=force_interval, measured_reaction_sign=sign(force_interval),
        measured_slope_interval_N_per_mm=slope_interval, measured_slope_sign=sign(slope_interval),
        interval_scope='Linearized fixed-section residual propagation, two physical source rules and direct versus relaxed contractions at this control. No nonlinear continuum error bound.')


def run(a, p, temp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed physical operator')
    a.target_h_mm=p['target_h_mm']
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['initial_fields'],a.target_h_mm])
    branch.bound(branch.restore,__file__=__file__)(a,contract,temp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup, fields, registration, predictor=inputs.recover(a,p,temp)
    model,_,_,lift,D,raw,rules=setup
    a.reference_whitening_error=registration['complete_natural_whitening_inf']
    source=dict(study=contract,material='retained_3720_plus_24',K=65,M=9,native_grid=raw,original_rules=a.source_kernels,
                fixed_section_D=radial.digest(D),radial_lift=radial.digest(lift[:,0]),physical_h_mm=a.target_h_mm)
    cache=None
    try:
        cache=transport.MappedSampleCache(model,dict(study=contract,natural_H=registration['reference_sha256'],
            phase_units=radial.digest(model.phase_units),h_mm=a.target_h_mm),
            audit_path=a.out/'mapped_samples.json',parent=a.grid_dir)
        cache.original=model.uncached_sample
        model.physical_sample_cache=cache
    except OSError as exc:
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
    report=dict(contract=contract,h_mm=a.target_h_mm,K=65,M=9,angle_deg=90,native_grid=[64,128],
        physical_coordinates=3744,fixed_section_coordinates=3736,prior_profile=p['minimum_receipt'],
        material_registration=dict(added_physical_labels=registration['added_physical_labels'],
            old_seed_labels=registration['old_seed_labels'],all35_native_independent=registration['all_35_pass_on_native_and_independent_samples'],
            original_35_jet_error=registration['all_35_previous_sixjet_replay'],
            old_label_maximum_by_jet=np.max(registration['old_native_true_seed_11_reconstruction_by_jet'],axis=0).tolist()),
        planned_amplitude_predictor_mm=predictor, assumptions='Positive local sections on this continuation within the registered material dictionary.',
        measured={},partial={},third_control=None,opposite_sign_intervals_mm=[],measured_barrier_J=None,critical_h_mm=None)
    def save():
        radial.save(a.out/'fixed_sections.json',report)
    def pair(label, parent, control):
        states={}
        for order in (3,5):
            state=solve(a,setup,source,contract,label,order,'section',parent,control)
            if 'm' not in state:
                report['partial'].setdefault(label,{})['G'+str(order)]=state
                save()
                return None
            states[order]=state
            report['partial'].setdefault(label,{})['G'+str(order)]=dict(x_sha256=state['m']['x_sha256'],
                state=state['member'],state_sha256=state['sha'],C_mm=state['m']['C_mm'])
            save()
            parent=state
        point=comparison(states)
        report['measured'][label]=point
        ordered=sorted(report['measured'].values(),key=lambda v:v['C_mm'])
        report['opposite_sign_intervals_mm']=[[u['C_mm'],v['C_mm']] for u,v in zip(ordered,ordered[1:])
                                            if u['measured_reaction_sign']*v['measured_reaction_sign']==-1]
        save()
        return states
    try:
        save()
        complete={}
        for label in ('middle','upper'):
            complete[label]=pair(label,fields[label],fields[label]['m']['C_mm'])
            if complete[label] is None:
                return
        lo,hi=(report['measured'][label] for label in ('middle','upper'))
        if lo['measured_reaction_sign']==-1 and hi['measured_reaction_sign']==1:
            seed=fields['lower']
            C=seed['m']['C_mm']
            report['third_control']=dict(C_mm=C,reason='Measure the other flank of the negative section')
        elif lo['measured_reaction_sign']==hi['measured_reaction_sign']==1 and (lo['measured_slope_sign'],hi['measured_slope_sign'])==(-1,1):
            k0,k1=lo['by_rule']['G5']['k_N_per_mm'],hi['by_rule']['G5']['k_N_per_mm']
            C=lo['C_mm']-k0*(hi['C_mm']-lo['C_mm'])/(k1-k0)
            require(lo['C_mm']<C<hi['C_mm'],'A measured slope interpolation left its bracket')
            near=min(('middle','upper'),key=lambda name:abs(report['measured'][name]['C_mm']-C))
            seed=complete[near][5]
            report['third_control']=dict(C_mm=C,reason='Secant of measured slopes between two positive force samples',
                incoming_new_wall_field=seed['m']['x_sha256'])
        else:
            report['third_control']=dict(reason='The measured forces and slopes do not select either registered third point')
            save()
            return
        save()
        pair('adaptive',seed,C)
    finally:
        if cache is not None:
            cache.close()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
