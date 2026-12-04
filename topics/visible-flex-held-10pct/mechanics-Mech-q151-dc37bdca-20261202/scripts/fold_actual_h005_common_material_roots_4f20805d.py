"""Seek the actual saddle and well at 0.005 mm in one shared original-ring M9 material space."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np

import fold_a90_h005_actual_F5_phase_screen_4f20805d as screen
import fold_measured_24_material_space_4f20805d as basis
from amplitude_fixed_sample_disk_cache_4f20805d import FrozenSampleCache

signed,phase=screen.signed,screen.phase
branch,fold,cp,radial,require=signed.branch,signed.fold,signed.cp,signed.radial,signed.require


def verified(a, input_pair):
    path,sha=input_pair
    require(radial.sha(a.base/path)==sha,'Changed registered input '+path)
    return json.loads((a.base/path).read_bytes())


def source(a,p,tmp):
    pred=verified(a,p['screen_request'])
    require(all(radial.sha(a.base/k)==v for k,v in pred['operators'].items()),'Different material screen operator')
    pair=verified(a,[pred['signed_M7_readback'],pred['signed_M7_readback_sha256']])
    a.plan_sha=pair['model_plan_sha256']
    a.fold_plan=verified(a,[pair['model_plan'],a.plan_sha])
    require(pair['h_mm']==.005 and a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['seed_h_mm']==.024 and
            a.fold_plan['angle_deg']==90 and pair['K']==65 and pair['M']==7 and
            all(radial.sha(a.base/k)==v for k,v in pair['operators'].items()),'Wrong source wall or operator')
    a.source_kernels=fold.source_id(a,a.fold_plan)
    spec=p['material_work']
    members=spec['members']
    folder,proof=signed.fetch(a,spec['producer'],list(members),tmp)
    require(proof['members']==members and proof['receipt_sha256']==spec['manifest_sha256'],'Different material-work archive')
    summary=json.loads((folder/'thin_wall_F5_material_screen.json').read_bytes())
    chart=json.loads((folder/'phase_chart.json').read_bytes())
    require(summary['request']==p['screen_request'][1] and summary['actual_parent']==pair['actual_pair']['producer'] and
        summary['coordinates_sha256']==members['phase_natural_coordinates.npz']==chart['coordinates_file_sha256'] and
        summary['K']==65 and summary['h_mm']==.005,'Different observation or natural material coordinates')
    with np.load(folder/'phase_natural_coordinates.npz',allow_pickle=False) as z:
        require(str(z['contract'])==chart['contract'],'Different raw natural border')
        saved={k:z[k].copy() for k in ('units','resolved','native_border')}
    roots=signed.original_fields(a,pred,pair,tmp)
    setup,embeds=signed.models(a,pred,pair,roots,tmp)
    _,m9,_,_,old_lift,D,grid,rules=setup
    native,geometry=phase.extend(m9)
    history_x={role:np.r_[x,np.zeros(35)] for role,x in embeds.items()}
    numerical=branch.nested.signature(dict(request=p['screen_request'][1],raw_grid=grid,
        natural_M9=pred['actual_M9_reference']['matrix_sha256'],units=radial.digest(native.phase_units),
        nested_M9_x={role:radial.digest(x) for role,x in history_x.items()},native_extra=[radial.digest(z) for z in native.basis.extra],
        native_gauge=radial.digest(native.gauge),observations=radial.digest(native.observables),retained_chart=radial.digest(D)))
    model,off,A,L,allowed,ids,registration=basis.full_space(m9,native,D,old_lift,saved,chart)
    # Any exact old gradient shortcut is conditional on the whole original
    # numerical frame, not solely the newly replayed near-identical native H.
    exact=numerical==chart['contract'] and np.array_equal(native.phase_units[basis.SELECT],saved['units'][basis.SELECT])
    registration['all_35_previous_sixjet_replay']=geometry['true_snapshot_replay_max_by_jet']
    registration['original_material_work_frame_exact']=exact
    registration['native_grid']=grid
    starts={r:np.r_[v,np.zeros(24)] for r,v in embeds.items()}
    for role,x in starts.items():
        checks=cp.sampled_jets(model,x)
        require(max(cp.max_relative(a,b) for a,b in zip(checks,cp.sampled_jets(m9,embeds[role]),strict=True))<1e-9 and
            np.array_equal(x[:3720],embeds[role]) and not np.any(x[3720:]) and
            max(abs(off+A@x-[roots[role]['m']['C_mm'],0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,'Embedded initial material field changed')
    initial={}
    for label,data in summary['by_rule'].items():
        order=int(label[1:])
        pick=data['material_pass']
        require(pick['rule']==rules[order].meta and pick['checkpoint_sha256']==members[pick['checkpoint']],
                'Changed signed material quadrature or first variation')
        with np.load(folder/pick['checkpoint'],allow_pickle=False) as z:
            require(z['gradient'].shape==(2,3755) and int(z['done'])==pick['blocks']==(328 if order==3 else 556),'Incomplete original virtual work')
            for i,role in enumerate(sorted(roots)):
                doc=data['roles'][role]
                require(doc['rejects_original_x'] and doc['old_x_sha256']==roots[role]['m']['x_sha256'] and
                    max(abs(z['energies'][i]/1000-np.asarray(doc['old_actual_energies_J'])))<1e-15,
                    'A different initial state was screened')
                g=z['gradient'][i,ids].copy()
                require(np.max(abs(g[:3720][m9.angular_parent_indices]-roots[role]['levels'][order]['force']))<=1e-8,
                        'Embedded same-rule M7 gradient differs')
                initial[role,order]=(float(z['energies'][i].sum()),g,float(z['base_minarea'][i]),
                    dict(producer=spec['producer'],checkpoint=pick['checkpoint'],sha256=members[pick['checkpoint']],
                         actual_parent_x=doc['old_x_sha256']))
    radial.save(a.out/'material_registration.json',registration)
    return model,off,A,L,allowed,grid,rules,roots,starts,initial,exact,registration


def stage(a,s,contract,role,order,x,C,pred,deadline):
    model,off,A,L,D,grid,rules,roots,starts,gradients,exact,registration=s
    h=.005
    directory=a.out/'points'/role/('G'+str(order))
    directory.mkdir(parents=True,exist_ok=True)
    signature=branch.nested.signature([contract,role,order,pred])
    progress=directory/'progress.json'
    def current():
        entry=json.loads(progress.read_bytes());path=directory/entry['checkpoint_file']
        v,m,e=cp.load_state(path,entry['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(m['wall_contract']==contract and m['run_identity']==signature and m['parent']['stage_predecessor']==pred and
           (m['order'],m['K'],m['M'],m['mode'],m['angle_deg'],m['h_mm'])==(order,65,9,'reaction_root',90,.005) and
           m['axes']==rules[order].meta and m['x_sha256']==entry['x_sha256'] and m['status']==entry['status'] and
           v.shape==(3744,), 'Different common material-state checkpoint')
        stop=directory/'physical_stop.json'
        return path,v,m,e,dict(termination=json.loads(stop.read_bytes()) if stop.exists() else {})
    if progress.exists():
        state=current()
        _,x,m,e,last=state
        C=m['C_mm']
        signed.branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@cp.reference_probes(model.size))
        if m['status']=='solved':
            fold.trusted_parent(m)
            return state
        if last['termination'] or m['status'] not in ('assembling_source_section','assessed_source_section',
                'outer_iteration_budget','pre_relaxing_source_section','pre_relaxed_source_section'):
            return state
    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=directory
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    q.fold_source_contract=dict(wall_contract=contract,K=65,M=9,phase_dictionary='retained_3720_plus_24',
            source=a.source_kernels,physical_grid=grid,fixed_section_D=radial.digest(D),lift=radial.digest(L[:,0]))
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=a.source_kernels,wall_contract=contract,
        run_identity=signature,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        native_grid=grid,reference_seed_h_mm=.024,K=65,M=9,angle_deg=90,mode='reaction_root',order=order,
        material_phase_dictionary='retained M9/F15 plus 24 independent true F5 displacements',
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(L[:,0]),axes=rules[order].meta,
        initial_x_sha256=radial.digest(x),solver_tolerances=dict(inner=a.inner_target,curvature=a.curvature_target,
        force=a.force_target_N),parent=dict(wall=contract,stage_predecessor=pred,original_M7_x=roots[role]['m']['x_sha256']))
    child=copy(a);child.out=directory;child.mode='reaction_root';child.deadline=deadline
    def prepared(args,plan):return model,q,off,A,L,D,x,h,C,meta
    def relax(qc,z,B,guard,admissible,**kw):
        initial=gradients[role,order] if exact and np.array_equal(starts[role],z) else None
        return branch.enhanced.relax_section(qc,z,B,guard,admissible,initial=initial,**kw)
    try:
        branch.bound(branch.enhanced.run,prepare=prepared,relax_section=relax)(child,a.fold_plan)
    except TimeoutError as exc:
        radial.save(directory/'numeric_budget.json',dict(kind='time_budget',reason=str(exc)))
        if not progress.exists():return None
    except ValueError as exc:
        msg=str(exc)
        if 'Requested section Newton budget exhausted' in msg:
            radial.save(directory/'numeric_budget.json',dict(kind='inner_iteration_budget',reason=msg))
        elif 'Section descent failed' in msg:
            radial.save(directory/'physical_stop.json',dict(kind='line_search_stalled',reason=msg))
        else:raise
    finally:
        fold.save_block_manifest(directory)
    value=current()
    if value[2]['status']=='solved':fold.trusted_parent(value[2])
    return value


def comparison(roots,points,barrier):
    if not barrier['real_pair_both_rules']:return None
    def diff(old,new):
        error=abs(new-old);relative=error/abs(new) if new else None
        return dict(M7_F15=old,common_material_M9=new,absolute_difference=error,
                    relative_to_fine=relative,passes_2pct=(relative<=.02 if relative is not None else None))
    changes={}
    for order in (3,5):
        label='G'+str(order)
        out={}
        baseline={}
        for role in ('minimum','saddle'):
            old=roots[role]['levels'][order]['m']
            a=old['latest_observation']; item=points[role][label];b=item['observation']
            require(old['h_mm']==item['h_mm']==.005 and a['radial_type']==b['radial_type']==role,
                    'Different absolute thickness or branch labels')
            out[role]={k:diff(a[k],b[k]) for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
            out[role]['maximum_surface_abs']=diff(max(a['exterior_abs'],a['interior_abs']),max(b['exterior_abs'],b['interior_abs']))
            out[role]['C_mm']=diff(old['C_mm'],item['C_mm'])
            baseline[role]=a['energy_J']
        wall=baseline['saddle']-baseline['minimum']
        out['barrier_J']=diff(wall,barrier[label]['saddle_minus_well_J'])
        out['ratio_to_prescribed']=diff(wall/barrier['prescribed_bending_J'],barrier[label]['ratio_to_prescribed'])
        changes[label]=out
    return changes


def run(a,p,tmp):
    require(all(radial.sha(a.base/name)==sha for name,sha in p['operators'].items()),'Changed common physical operator')
    a.K=65;a.angle=90
    contract=branch.nested.signature(dict(request=a.request_sha,entry=radial.sha(Path(__file__)),h_mm=.005))
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha,roles=['minimum','saddle']))
    state=source(a,p,tmp)
    model,_,_,_,_,_,_,roots,starts,_,_,reg=state
    fold.wall(model,.005)
    context=dict(physical_space=contract,reference=reg['reference_sha256'],phase_units=radial.digest(model.phase_units),h_mm=.005)
    cache=None
    try:
        cache=FrozenSampleCache(model,context,audit_path=a.out/'physical_sample_cache.json',parent=a.grid_dir)
    except OSError as exc:
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc),source='uncached physical sample'))
    if cache is not None:
        cache.original=model.uncached_sample
        model.physical_sample_cache=cache
    try:
        points={}
        for j,role in enumerate(('minimum','saddle')):
            # A slow root cannot consume the entire first allocation before
            # the second physical branch has its own saved state.
            finish=time.monotonic()+(a.deadline-time.monotonic())/(2-j)
            src=roots[role];x=starts[role];C=src['m']['C_mm']
            predecessor=dict(original_M7=src['m']['x_sha256'],embedded_actual=radial.digest(x))
            points[role]={}
            for order in (3,5):
                output=stage(a,state,contract,role,order,x,C,predecessor,finish)
                if output is None: break
                item=branch.old_side.summary(a.out,output)
                points[role]['G'+str(order)]=item
                b=branch.barrier(points,.005)
                radial.save(a.out/'wall_results.json',dict(contract=contract,angle_deg=90,K=65,M=9,h_mm=.005,
                    original_grid=[64,128],source_target='actual relaxed near-full well and adjacent saddle',
                    physical_directions=3744,all_fixed_section_directions=3736,
                    all_true_F5_labels=list(phase.DEGREES),added_independent_labels=reg['added_physical_labels'],
                    actual_sampled_common_label_sixjet_error_upper=model.old_label_error_upper.tolist(),
                    all_35_reproduce_on_measured_samples=bool(reg['all_35_pass_on_native_and_independent_samples'] and
                        np.max(model.old_label_error_upper)<1e-7),
                    registration_scope='Actual native, independent and presently sampled source nodes; finite M9+24 trial space.',
                    points=points,common_wall_barrier=b,same_absolute_h_M7_F15_to_augmented_M9=comparison(roots,points,b),
                    source_angular_256_measured=False,
                    adjacent_material_space_at_this_wall_qualified=False,thin_limit_established=False))
                if item['status']!='solved' or item['observation'].get('radial_type')!=role:break
                xp,x,m,_,_=output;C=m['C_mm']
                predecessor=dict(order=order,qualified_x=m['x_sha256'],state_sha256=radial.sha(xp))
    finally:
        if cache is not None:
            cache.close()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
