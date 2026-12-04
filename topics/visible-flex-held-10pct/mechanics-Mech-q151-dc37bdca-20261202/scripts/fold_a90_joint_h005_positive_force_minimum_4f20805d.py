"""Measure the minimum released reaction and its physical flanks at the fixed positive wall of 0.005 mm."""
from copy import copy
import json
from pathlib import Path

import numpy as np

import amplitude_stride_preserving_samples_4f20805d as transport
import fold_a90_joint_h005_measured_sections_4f20805d as inputs
from fold_a45_fixed_wall_reaction_minimum_and_flanks_4f20805d import classify

branch, fold, cp, radial, require = inputs.branch, inputs.fold, inputs.cp, inputs.radial, inputs.require


def solve(a, setup, source, contract, role, order, mode, seed, target):
    model,off,A,L,D,raw,rules = setup
    folder = a.out/'points'/role/('G'+str(order))
    folder.mkdir(parents=True,exist_ok=True)
    parent = seed['m']
    h = .005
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
    q.fold_external = seed.get('external',{}) if order==3 else {}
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
                    predicted_C_mm=target))
    def prepare(args,plan):
        return model,q,off,A,L,D,x,h,C,meta
    try:
        branch.bound(branch.enhanced.run,prepare=prepare)(child,a.fold_plan)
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


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed physical source operator')
    contract = branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured_sections']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup,source,center,right,left,receipt = inputs.load_inputs(a,p,tmp)
    model=setup[0]
    try:
        cache = transport.StridePreservingSampleCache(model,dict(contract=contract,reference=radial.digest(model._reference),
            phase_units=radial.digest(model.phase_units),h_mm=.005),audit_path=a.out/'stride_preserving_cache.json',parent=a.grid_dir)
        cache.original=model.uncached_sample
        model.physical_sample_cache=cache
    except OSError as exc:
        cache=None
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
    report = dict(contract=contract,h_mm=.005,angle_deg=90,K=65,M=9,original_material_grid=[64,128],
        physical_directions=3744,all_fixed_section_directions=3736,old_measured_sections=p['measured_sections'],
        original_material_scope=receipt['common_material_registration'],by_rule={},
        old_roles_describe_M7_seeds=True,well_saddle_pair_solved=False,barrier_J=None,ratio_to_prescribed=None,
        continuous_positive_lower_bound_established=False,positive_wall_fold_solved=False)
    def write():
        radial.save(a.out/'fixed_wall_force_profile.json',report)
    candidate = receipt['local_minimum_predictor']['predicted_C_mm']
    try:
        write()
        for order in (3,5):
            measured={}
            row=report['by_rule']['G'+str(order)]={}
            for label,mode,first,control in (('force_minimum','reaction_minimum',center,candidate),
                    ('left','section',left,left['m']['C_mm']),('right','section',right,right['m']['C_mm'])):
                stage = first if order==3 and label=='right' else solve(a,setup,source,contract,label,order,mode,first,control)
                if 'm' not in stage:
                    row[label]=stage
                    write()
                    return
                measured[label]=stage
                row[label]=classify(stage,a.force_target_N)
                row[label]['directly_reused_G3_section']=order==3 and label=='right'
                write()
            peak=row['force_minimum']
            interior=row['left']['C_mm']<peak['C_mm']<row['right']['C_mm']
            slope_signs=[row[k]['slope_sign'] for k in ('left','right')]
            kc=peak['dk_dC_N_per_mm2']
            estimate=peak['k_N_per_mm']**2/(2*abs(kc)) if kc else None
            row.update(extremum_between_actual_flanks=interior,actual_flank_slope_signs=slope_signs,
                local_quadratic_force_offset_estimate_N=estimate,coordinate_offset_is_local_estimate=True,
                sampled_force_exceeds_estimated_offset=(None if estimate is None else abs(peak['force_N'])>estimate),
                measured_positive_local_minimum=bool(interior and slope_signs==[-1,1] and all(
                    row[k]['force_sign']==1 for k in ('force_minimum','left','right'))),
                opposite_force_brackets={k:interior and row[k]['force_sign']*peak['force_sign']==-1 for k in ('left','right')})
            center,left,right = [measured[k] for k in ('force_minimum','left','right')]
            candidate = center['m']['C_mm']
            write()
        table={}
        for label in ('force_minimum','left','right'):
            coarse,fine=[report['by_rule'][g][label] for g in ('G3','G5')]
            values={}
            for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                e0,e1=coarse['source_observables'][k],fine['source_observables'][k]
                d=abs(e1-e0)
                rel=d/abs(e1) if e1 else None
                values[k]=dict(G3=e0,G5=e1,difference=d,relative_to_G5=rel,passes_2pct=(rel<=.02 if rel is not None else d==0))
            table[label]=dict(G3_C_mm=coarse['C_mm'],G5_C_mm=fine['C_mm'],physical_response=values)
        report['source_rule_comparison']=table
        report['local_positive_samples_both_rules']=all(row['measured_positive_local_minimum'] for row in report['by_rule'].values())
        report['opposite_force_brackets_both_rules']={k:all(row['opposite_force_brackets'][k] for row in report['by_rule'].values())
                                                      for k in ('left','right')}
        report['scope']='Measured local extremum and its two sampled controls on this continued branch at fixed h.'
        write()
    finally:
        if cache is not None:
            cache.close()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
