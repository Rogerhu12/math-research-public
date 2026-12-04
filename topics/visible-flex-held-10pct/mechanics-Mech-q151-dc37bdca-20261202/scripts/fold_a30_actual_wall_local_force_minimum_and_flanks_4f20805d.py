"""At one registered positive wall, find the local minimum of released-amplitude force and measure its flanks."""
from copy import copy
import json
from pathlib import Path

import numpy as np

import amplitude_stride_preserving_samples_4f20805d as transport
import fold_a30_fixed_wall_material_checkpoint_4f20805d as inputs
from fold_a45_fixed_wall_reaction_minimum_and_flanks_4f20805d import classify

physical,branch,radial,fold,cp,require,bound=(
    inputs.physical,inputs.branch,inputs.radial,inputs.fold,inputs.cp,inputs.require,inputs.bound)


def solve(a,setup,actual,contract,role,order,mode,seed,Cstar):
    model,off,A,L,D,_,raw,rules=setup
    folder=a.out/'points'/role/('G'+str(order))
    folder.mkdir(parents=True,exist_ok=True)
    origin=seed['m']
    h=actual['m']['h_mm']
    require(origin['h_mm']==h and 0.38*model.natural_C<=Cstar<=1.03*model.natural_C,'Wrong fixed wall or amplitude')
    node=branch.nested.signature(dict(contract=contract,role=role,order=order,mode=mode,source=origin['x_sha256'],
                                       initial_C=Cstar,h_mm=h))
    point=folder/'progress.json'
    stop=folder/'physical_stop.json'
    if point.exists():
        pointer=json.loads(point.read_bytes())
        x,m,e=cp.load_state(folder/pointer['checkpoint_file'],pointer['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(m['run_identity']==node and m['fixed_wall_profile_contract']==contract and m['h_mm']==h and
                (m['mode'],m['order'])==(mode,order) and pointer['x_sha256']==m['x_sha256']==radial.digest(x),
                'Wrong saved physical state or branch role')
        physical.recorded.evidence(model,x,off,A,e,m,raw,a.fold_plan)
        if m['status']=='solved':
            fold.trusted_parent(m)
            return dict(m=m,x=x,member=str((folder/pointer['checkpoint_file']).relative_to(a.out)),sha=pointer['checkpoint_sha256'])
        if stop.exists() or m['status'] not in ('pre_relaxing_source_section','pre_relaxed_source_section',
                'assembling_source_section','assessed_source_section','outer_iteration_budget'):
            return dict(status=m['status'],last_x_sha256=m['x_sha256'],latest=m.get('latest_observation'),
                        termination=json.loads(stop.read_bytes()) if stop.exists() else None)
        C=m['C_mm']
    else:
        x=seed['x']
        C=Cstar
        if C!=origin['C_mm']:
            w=seed.get('w')
            direction=L[:,0] if w is None else w
            x=x+(C-origin['C_mm'])*direction
            x=x+L@([C,0.]-off-A@x)
        require(max(abs(off+A@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,'Wrong section predictor')

    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=folder
    q.fold_external={}
    q.fold_coverage={};q.fold_skipped_indices=[];q.fold_cost_log=[]
    q.fold_source_contract=actual['source_contract'] if order==3 else dict(
        study=contract,K=81,M=9,reference_frame=radial.digest(D),lift=radial.digest(L[:,0]),native=raw)
    child=copy(a);child.out=folder;child.mode=mode;child.order=order
    start=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=actual['m']['source_sha256'],
        fixed_wall_profile_contract=contract,angular_extension_sources=actual['m']['angular_extension_sources'],
        run_identity=node,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        native_grid=raw,reference_seed_h_mm=a.fold_plan['seed_h_mm'],K=81,M=9,angle_deg=30,mode=mode,order=order,
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(L[:,0]),axes=rules[order].meta,
        solver_tolerances=dict(inner=a.inner_target,force=a.force_target_N,curvature=a.curvature_target),
        initial_x_sha256=radial.digest(x),parent=dict(incoming=origin['x_sha256'],state_sha256=seed['sha'],
                                                      original_C_mm=origin['C_mm'],new_initial_C_mm=Cstar))
    def prepared(args,plan):
        return model,q,off,A,L,D,x,h,C,start
    def relax(qc,field,B,guard,admissible,**kwargs):
        if order==3 and radial.digest(field)==actual['m']['x_sha256']:
            return field,None
        return branch.enhanced.relax_section(qc,field,B,guard,admissible,**kwargs)
    sensitivity={}
    def section(qc,field,T,lift,guard):
        rec,dx,der=inputs.source_section(qc,field,T,lift,guard,actual)
        if order==3 and radial.digest(field)==actual['m']['x_sha256']:
            prior=actual['pre_relax']
            require(abs(rec['energy_J']-prior['final_energy_J'])<=2e-12+2e-7*abs(rec['energy_J']),
                    'Changed signed G3 energy at the incoming physical field')
            exact=radial.digest(T)==prior['fixed_section_D_sha256']
            if exact:
                require(abs(rec['projected_inf']-prior['final_projected_inf'])<=2e-9,
                        'The completed G3 force disagrees with the saved G3 pre-relaxation')
            at_parent=dict(rec,h_mm=h,C_mm=actual['m']['C_mm'],x_sha256=radial.digest(field),
                           actual_C_S_mm=(off+A@field).tolist(),gauge_inf=float(np.max(np.abs(model.gauge@field))),
                           independent_unfinished_parent_pre_relax_g_inf=prior['final_projected_inf'],
                           current_tangent_frame_reproduced=exact)
            if der is not None and rec['projected_inf']<=a.inner_target and abs(rec['finite_section_force_correction_N'])<=a.force_target_N and abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm'])<=.1*a.curvature_target:
                radial.save(a.out/'initial_same_wall_section.json',dict(contract=contract,
                    x_sha256=radial.digest(field),h_mm=h,C_mm=actual['m']['C_mm'],observation=at_parent))
        if der is not None:
            sensitivity.update(x=radial.digest(field),w=der[0])
        return rec,dx,der
    try:
        bound(branch.enhanced.run,prepare=prepared,full_section=section,relax_section=relax)(child,a.fold_plan)
    except ValueError as exc:
        if 'Requested section Newton budget exhausted' in str(exc):
            raise TimeoutError(str(exc)) from exc
        if 'Section descent failed' not in str(exc):
            raise
        radial.save(stop,dict(status='section_descent_stalled',reason=str(exc)))
    finally:
        fold.save_block_manifest(folder)
    if not point.is_file():
        raise TimeoutError('Source calculations have no accepted section pointer yet')
    pointer=json.loads(point.read_bytes())
    path=folder/pointer['checkpoint_file']
    x,m,_=cp.load_state(path,pointer['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    require(m['run_identity']==node and m['h_mm']==h,'Source solver changed the fixed wall')
    if m['status']!='solved':
        if m['status']=='outer_iteration_budget':
            raise TimeoutError('Fixed-wall amplitude iteration budget ended at a signed state')
        return dict(status=m['status'],last_x_sha256=m['x_sha256'],latest=m.get('latest_observation'),
                    termination=json.loads(stop.read_bytes()) if stop.exists() else None)
    fold.trusted_parent(m)
    require(mode!='section' or abs(m['C_mm']-Cstar)<1e-10,'Flank did not retain its target C')
    return dict(x=x,m=m,sha=pointer['checkpoint_sha256'],member=str(path.relative_to(a.out)),
                w=sensitivity.get('w') if sensitivity.get('x')==m['x_sha256'] else None)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed source or continuation operator')
    contract=branch.nested.signature(dict(request=a.request_sha,entry=radial.sha(Path(__file__)),actual=p['actual']))
    bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha,actual=p['actual']))
    if a.resume:
        rid,attempt,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/rid/f'extension-{attempt}-{case}'/'run.json').read_bytes())
        name='initial_same_wall_section.json'
        if name in mf['outputs']:
            folder,proof=physical.inputs.archive.spectrum.fetch_members(a,a.resume,[name],tmp)
            previous=json.loads((folder/name).read_bytes())
            require(previous['contract']==contract and previous['x_sha256']==p['actual']['x_sha256'] and
                    proof['members'][name]==mf['outputs'][name]['sha256'],'Wrong completed initial G3 section')
            radial.save(a.out/name,previous)
    setup,actual=inputs.restore_source(a,p,tmp)
    model=setup[0];h=actual['m']['h_mm']
    actual.update(sha=p['actual']['checkpoint_sha256'],member=p['actual']['producer']+'/G3/'+p['actual']['checkpoint'])
    fold.wall(model,h)
    cache=None
    try:
        cache=transport.StridePreservingSampleCache(model,dict(contract=contract,wall=h,
            phase_units=radial.digest(model.phase_units)),audit_path=a.out/'fixed_geometry_cache.json',parent=a.grid_dir)
        cache.original=model.uncached_sample
        model.physical_sample_cache=cache
    except OSError as exc:
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
    result=dict(physical_scope='Measured local high-amplitude branch at one positive wall at 30 degrees, K81/M9/F15 plus 24 original-ring material directions.',
                contract=contract,h_mm=h,source_parent=p['actual'],original_G3_pre_relax_and_partial_tangent=dict(g_inf=actual['pre_relax']['final_projected_inf'],
                    full_hessian_blocks=88,full_source_blocks=328),
                by_rule={},positive_wall_fold_solved=False,well_saddle_pair_solved=False)
    def write():
        radial.save(a.out/'fixed_wall_force_profile.json',result)
    def add(rows,label,stage):
        if 'm' not in stage:
            rows[label]=stage
            write()
            return False
        rows[label]=classify(stage,a.force_target_N)
        write()
        return True
    write()
    try:
        old_min=actual
        left_target=right_target=None
        old_flanks={}
        for order in (3,5):
            rows=result['by_rule']['G'+str(order)]={}
            value=solve(a,setup,actual,contract,'minimum_force',order,'reaction_minimum',old_min,old_min['m']['C_mm'])
            if not add(rows,'force_minimum',value):
                return
            c=value['m']['C_mm']
            initial=a.out/'initial_same_wall_section.json'
            measured_parent=None
            if initial.exists():
                received=json.loads(initial.read_bytes())
                require(received['contract']==contract and received['x_sha256']==actual['m']['x_sha256'] and
                        received['h_mm']==h and received['C_mm']==actual['m']['C_mm'],'Changed initial wall readback')
                measured_parent=dict(actual,m=dict(actual['m'],latest_observation=received['observation'],mode='section',
                    status='section_measured_within_force_minimum_search'))
                result['original_G3_completed_at_registered_field']=classify(measured_parent,a.force_target_N)
            if order==3:
                c0=model.natural_C
                neighbor=min(.06*c0,max(.03*c0,abs(actual['m']['C_mm']-c)))
                left_target=max(.38*c0,c-neighbor)
                right_target=min(1.03*c0,c+neighbor)
                # Retain the actual initial same-h section as the flank on its own side.
                if measured_parent and actual['m']['C_mm']>=c+.01*c0:
                    right_target=actual['m']['C_mm']
                elif measured_parent and actual['m']['C_mm']<=c-.01*c0:
                    left_target=actual['m']['C_mm']
            for label,control in (('left',left_target),('right',right_target)):
                if order==3 and measured_parent and control==actual['m']['C_mm']:
                    point=measured_parent
                else:
                    start=value if order==3 else old_flanks[label]
                    point=solve(a,setup,actual,contract,label,order,'section',start,control)
                if not add(rows,label,point):
                    return
                if order==3:
                    old_flanks[label]=point
            old_min=value
            interior=rows['left']['C_mm']<c<rows['right']['C_mm']
            slopes=(rows['left']['slope_sign'],rows['right']['slope_sign'])
            minimum=rows['force_minimum']
            kc=minimum['dk_dC_N_per_mm2']
            estimate=None if not kc else abs(minimum['k_N_per_mm'])**2/(2*abs(kc))
            rows['estimated_force_offset_from_sampled_extremum_N']=estimate
            rows['sample_r_magnitude_exceeds_coordinate_offset_estimate']=bool(
                estimate is not None and abs(minimum['force_N'])>estimate)
            rows['coordinate_offset_is_local_approximation']=True
            rows['critical_point_in_flank_interval']=interior
            rows['left_and_right_slope_resolved']=interior and slopes==(-1,1)
            rows['opposite_force_brackets']={name:interior and rows['force_minimum']['force_sign']*rows[name]['force_sign']==-1
                                              for name in ('left','right')}
            rows['positive_measured_local_minimum']=bool(rows['left_and_right_slope_resolved'] and
                all(rows[n]['force_sign']==1 for n in ('left','force_minimum','right')))
            write()
        comparisons={}
        for role in ('left','right','force_minimum'):
            lo,hi=[result['by_rule'][rule][role] for rule in ('G3','G5')]
            comp={}
            for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                coarse,fine=lo['source_observables'][key],hi['source_observables'][key]
                delta=abs(fine-coarse)
                rel=delta/abs(fine) if fine else None
                comp[key]=dict(G3=coarse,G5=fine,absolute=delta,relative_to_G5=rel,
                               passes_2pct=(rel<=.02 if rel is not None else delta==0.))
            comparisons[role]=dict(G3_C_mm=lo['C_mm'],G5_C_mm=hi['C_mm'],source_observables=comp)
        result['same_wall_radial_rule_comparison']=comparisons
        result['positive_local_minimum_confirmed_by_both_sources']=all(
            row['positive_measured_local_minimum'] for row in result['by_rule'].values())
        result['scope_of_positive_samples']='Three actual controls around the measured local force extremum on this continued branch.'
        result['continuous_positive_lower_bound_established']=False
        result['near_full_radial_root_pair_needs_independent_signed_brackets']=True
        result['confirmed_signed_brackets']={name:all(row['opposite_force_brackets'][name]
            for row in result['by_rule'].values()) for name in ('left','right')}
        write()
    finally:
        if cache is not None:
            cache.close()


if __name__=='__main__':
    bound(branch.main,__file__=__file__,run=run)()
