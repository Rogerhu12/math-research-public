"""Follow the local force minimum of the measured 90-degree root pair to a positive-wall fold."""
from contextlib import contextmanager
from pathlib import Path
import hashlib
import json
import time

import numpy as np
import fold_a90_h00218_connected_fixed_wall_root_4f20805d as roots
from fold_theta256_saved_arrays_4f20805d import unpack

section,branch,radial,require=roots.section,roots.branch,roots.radial,roots.require
fold,cp,physical=section.fold,section.cp,roots.inputs.physical


def frame(a,p,tmp):
    spec=physical.verified(a,p['connected_minimum_plan'])
    original=physical.verified(a,spec['source_request'])
    old=physical.verified(a,original['wall_space'])
    require(all(radial.sha(a.base/n)==s for reg in (spec,original,old)
                for n,s in reg['operators'].items()),'Changed physical material source')
    a.K,a.angle,a.target_h_mm=65,90,.00218
    built=physical.source(a,old,tmp)
    setup,reg=built[:7],built[-1]
    model,off,A,L,D,raw,rules=setup
    require(model.size==3744 and D.shape==(3744,3736) and reg['natural_h_mm']==.024 and
            reg['complete_natural_whitening_inf']<1e-5,'Different finite material frame')
    a.reference_whitening_error=reg['complete_natural_whitening_inf']
    return setup,reg


def seed(a,p,tmp,setup):
    model,off,A,L,D,raw,rules=setup
    pair=physical.verified(a,p['pair'])
    sad,minim=pair['roots']['saddle'],pair['roots']['minimum']
    require(pair['angle_deg']==90 and pair['h_mm']==.00218 and
            sad['common_starting_checkpoint']==minim['common_starting_checkpoint'] and
            pair['barrier']['G5']['saddle_minus_well_J']>0 and
            sad['measured_relaxed_k_interval_N_per_mm'][1]<0<minim['measured_relaxed_k_interval_N_per_mm'][0],
            'The two measured endpoints do not identify the same finite fold branch')
    src=sad['source']
    run,attempt,case,_,_=src.split('/')
    path=a.base/'results/runs'/run/('extension-'+attempt+'-'+case)
    body=(path/'run.json').read_bytes()
    git=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
    mf=json.loads(body)
    require(len(body)==p['run_bytes'] and git==p['run_blob'] and str(mf['run_id'])==run and
            str(mf['attempt'])==attempt and mf['case']==case and mf['source_sha']==pair['source_commit'] and
            mf['solver_step']=='success' and mf['script_sha256']==radial.sha(Path(roots.__file__)),
            'Different measured saddle producer')
    d=json.loads((path/'output/connected_root.json').read_bytes())
    require(radial.sha(path/'output/connected_root.json')==sad['source_json_sha256']==mf['outputs']['connected_root.json']['sha256'] and
            d['qualified_root']['actual_G5_checkpoint']==sad['source_levels']['G5']['state_sha256'],
            'Changed connected saddle history')
    step=next(t for t in d['measured_neighbor_steps'] if t.get('continuation_accepted') and
              t['measurement']['by_rule']['G5']['state_sha256']==p['seed_state'])
    obs=step['measurement']['by_rule']['G5']
    audit=step['radial_tangent']
    require(sad['C_mm']<obs['C_mm']<minim['C_mm'] and obs['source_blocks']==556 and
            step['local_continuation']['parent_checkpoint']==sad['common_starting_checkpoint'] and
            obs['fixed_section_positive'],'Changed interior source control')
    prefix=Path(obs['state']).parents[1]
    index=str(prefix/'states/blocks/full_section/index.json')
    ipath=path/'output'/index
    pr=str(prefix/'progress.json')
    record=json.loads((path/'output'/pr).read_bytes())
    header=json.loads(ipath.read_bytes())
    require(radial.sha(path/'output'/pr)==p['seed_progress_sha256']==mf['outputs'][pr]['sha256'] and
            radial.sha(ipath)==record['source_block_coverage']['full_section']['index_sha256']==mf['outputs'][index]['sha256']
            and header['completed']==header['total']==556,'Changed full interior tangent')
    names=[obs['state'],index]+[str(Path(index).parent/z['file']) for parts in header['members'].values() for z in parts]
    files,proof=physical.signed.fetch(a,src,list(dict.fromkeys(names)),tmp)
    require(proof['receipt_sha256']==radial.sha(path/'run.json') and
            all(mf['outputs'][n]['sha256']==proof['members'][n] for n in names),'Different saved full tangent')
    x,m,e=cp.load_state(files/obs['state'],obs['state_sha256'],fold.SCHEMA,a.plan_sha)
    fold.trusted_parent(m)
    require(m['x_sha256']==obs['x_sha256']==radial.digest(x) and m['profile_contract']==d['contract'] and
            m['h_mm']==pair['h_mm'] and m['C_mm']==obs['C_mm'] and m['source_sha256']==a.source_kernels and
            m['axes']==rules[5].meta and m['order']==5 and m['mode']=='section','Different physical source field')
    fold.wall(model,m['h_mm'])
    witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@cp.reference_probes(model.size))
    state=dict(x=x,m=m,sha=p['seed_state'],member=src+'/'+obs['state'])
    vectors=responses(files/index,state,setup)
    require(vectors[2]['H_sha256']==audit['H_sha256'],'Different archived source Hessian')
    return state,vectors,dict(source=src,point=obs,physical_witness=witness,
                              saved_full_tangent=vectors[2],field_hessian_recomputed=False)


def responses(index,state,setup):
    model,off,A,L,D,raw,rules=setup
    cover=state['m']['source_block_coverage']['full_section']
    doc=json.loads(index.read_bytes())
    require(doc['completed']==doc['total']==cover['completed_blocks'] and
            doc['contract_sha256']==cover['contract_sha256'] and radial.sha(index)==cover['index_sha256'],
            'Different fixed-section accumulator')
    w,vh,proof=branch.inputs.sensitivities(dict(state,arrays=unpack(index,model.size)),D,L[:,0])
    require(max(abs(A@w-[1.,0.]))<1e-8 and max(abs(A@vh))<1e-8 and max(abs(model.gauge@w))<1e-8 and
            max(abs(model.gauge@vh))<1e-8,'Source sensitivities changed the controls or pose')
    return w,vh,proof


def section_read(ob,a,C0):
    if ob['projected_inf']>a.inner_target or not ob['fixed_section_minimum_resolved']:
        return ob['projected_inf']<=a.inner_target
    uncertainty=ob['linear_fixed_residual_force_bound_N']
    scale=max(abs(ob['dr_dh_N_per_mm'])*.001*a.target_h_mm,.05*abs(ob['relaxed_radial_force_N']))
    return uncertainty<=scale or ob['projected_inf']<=a.preferred_inner_read_target


def derivative(a,setup,source,label,state,vectors):
    model,off,A,L,D,raw,rules=setup
    obs=state['m']['latest_observation']
    m=state['m'];h,C=m['h_mm'],m['C_mm'];order=m['order']
    w,vh,proof=vectors
    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=a.out/'points'/label/('G'+str(order));q.fold_output.mkdir(parents=True,exist_ok=True)
    q.fold_source_contract=source
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved the current directional products or fixed-section state')
    slopes,detail=fold.curvature_derivatives(q,state['x'],w,vh,L[:,0],obs['k_N_per_mm'],
                                            .001*model.natural_C,.001*h,guard)
    condition=fold.directional_condition(obs,detail,h,model.natural_C)
    output=dict(state=state['member'],npz_sha256=state['sha'],x_sha256=m['x_sha256'],order=order,h_mm=h,C_mm=C,
        physical_observables={k:obs[k] for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs',
            'interior_abs','actual_C_S_mm','min_area_ratio','gauge_inf','registration_min_eigen_mm2')},
        energy_J=obs['energy_J'],section_g_inf=obs['projected_inf'],fixed_lambda_min=obs['fixed_section_lambda_min'],
        r_N=obs['force_N'],relaxed_r_N=obs['relaxed_radial_force_N'],k_N_per_mm=obs['k_N_per_mm'],
        dr_dh_N_per_mm=obs['dr_dh_N_per_mm'],dk_dC_N_per_mm2=float(slopes[0]),dk_dh_N_per_mm2=float(slopes[1]),
        actual_derivative_tests=detail,physical_rank=condition,directional_blocks=q.fold_coverage,
        full_tangent=proof,source_force_error_N=obs['linear_fixed_residual_force_bound_N'])
    if not condition['fold_rank_resolved'] or min(detail['coarse'][0],detail['half'][0],slopes[0])<=0:
        return output,None
    J=np.array([[obs['dr_dh_N_per_mm'],obs['k_N_per_mm']],[slopes[1],slopes[0]]])
    rhs=np.array([obs['relaxed_radial_force_N'],obs['k_N_per_mm']])
    correction=np.linalg.solve(J,-rhs)
    error=np.array([max(abs(obs['force_N']-rhs[0]),obs['linear_fixed_residual_force_bound_N']),
                    abs(obs['direct_schur_N_per_mm']-rhs[1])])
    propagation=abs(np.linalg.inv(J))@error
    output.update(proposed_h_C_step_mm=correction.tolist(),linear_h_C_resolution_mm=propagation.tolist(),
        proposed_h_mm=float(h+correction[0]),proposed_C_mm=float(C+correction[1]))
    return output,correction


@contextmanager
def at_wall(a,model,h,identity):
    fold.wall(model,h)
    cache=None
    try:
        cache=section.transport.MappedSampleCache(model,dict(fold=identity,h_mm=h),audit_path=a.out/'fold_sample_cache.json',
                                                   parent=a.grid_dir)
        cache.original=model.uncached_sample
        model.physical_sample_cache=cache
    except OSError as exc:
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
    try:
        yield
    finally:
        model.physical_sample_cache=None
        if cache is not None:cache.close()


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed coupled fold operator')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['seed_state']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup,reg=frame(a,p,tmp)
    model,off,A,L,D,raw,rules=setup
    parent,vec,initial=seed(a,p,tmp,setup)
    source=dict(study=contract,K=65,M=9,angle_deg=90,native_grid=raw,source=a.source_kernels,
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    a.preferred_inner_read_target=2e-11
    solve=branch.bound(roots.make_section_solver,adequate_section_read=section_read)()
    out=dict(contract=contract,source_pair=p['pair'],initial=initial,measured_centers={},trials=[],
             local_fold_h_mm=None,displacement_space_convergence_verified=False,side_validation_complete=False)
    filename=a.out/'connected_fold.json'
    def save():radial.save(filename,out)
    def evaluate(label,state,vectors):
        with at_wall(a,model,state['m']['h_mm'],contract):
            return derivative(a,setup,source,label,state,vectors)
    first,delta=evaluate('original_interior',parent,vec)
    out['initial']['new_directional_read']=first
    save()
    if delta is None:
        out['status']='original_pair_directional_rank_unresolved';save();return
    for order in (3,5):
        # G5 checks the actual G3 center at its own source before proposing a change.
        if order==5:delta=np.zeros(2)
        for i in range(1,13):
            h,C=parent['m']['h_mm'],parent['m']['C_mm']
            dh,dc=map(float,delta)
            scale=min(1.,.03*h/max(abs(dh),1e-30),.03*model.natural_C/max(abs(dc),1e-30))
            hn,cn=h+scale*dh,C+scale*dc
            label='center-G'+str(order)+'-'+str(i).zfill(2)
            saved_pointer=a.out/'points'/label/('G'+str(order))/'progress.json'
            if saved_pointer.is_file():
                record=json.loads(saved_pointer.read_bytes())
                require(record['profile_contract']==contract and record['order']==order and
                        record['parent']['state_sha256']==parent['sha'] and
                        abs(record['h_mm']-hn)<=1e-7*hn and abs(record['C_mm']-cn)<=1e-7*model.natural_C,
                        'Stored center trial belongs to a different physical step')
                hn,cn=record['h_mm'],record['C_mm']
            require(.001<=hn<=1.3 and .38*model.natural_C<=cn<=1.03*model.natural_C,
                    'Fold correction left original physical control bounds')
            pred=parent['x']+(hn-h)*vec[1]
            pred=pred+L@([C,0.]-off-A@pred)
            incoming=dict(parent,x=pred,w=vec[0])
            a.target_h_mm=hn
            with at_wall(a,model,hn,contract):
                trial=solve(a,setup,source,contract,label,order,'section',incoming,cn)
                if 'm' not in trial:
                    out.update(status='physical_section_unresolved',stage=trial);save();return
                idx=a.out/'points'/label/('G'+str(order))/'states/blocks/full_section/index.json'
                vect=responses(idx,trial,setup)
                data,newdelta=derivative(a,setup,source,label,trial,vect)
            out['trials'].append(dict(source_parent=parent['sha'],source_parent_C_mm=C,source_parent_h_mm=h,
                wall_and_amplitude_damping=scale,**data))
            save()
            if newdelta is None:
                out['status']='local_fold_rank_unresolved';save();return
            parent,vec,delta=trial,vect,newdelta
            if max(abs(data['r_N']),abs(data['relaxed_r_N']))<a.force_target_N and abs(data['k_N_per_mm'])<a.curvature_target and (
                    abs(delta[0])<=.001*hn and abs(delta[1])<=.001*model.natural_C):
                out['measured_centers']['G'+str(order)]=data
                save()
                break
        else:
            out['status']='coupled_iteration_budget';save();return
    g3,g5=out['measured_centers']['G3'],out['measured_centers']['G5']
    out['local_fold_h_mm']=g5['h_mm']
    out['local_source_linear_h_envelope_mm']=[min(v['h_mm']-v['linear_h_C_resolution_mm'][0] for v in (g3,g5)),
        max(v['h_mm']+v['linear_h_C_resolution_mm'][0] for v in (g3,g5))]
    out['source_G3_G5_at_same_h_C']=(g3['h_mm']==g5['h_mm'] and g3['C_mm']==g5['C_mm'])
    out['resolution_scope']='Local coupled estimate from the measured finite branch. Positive-wall side confirmation and adjacent displacement-space comparisons are separate.'
    out['converged_critical_h_mm']=None
    out['source_h_relative_difference']=abs(g3['h_mm']-g5['h_mm'])/abs(g5['h_mm'])
    out['source_C_relative_difference']=abs(g3['C_mm']-g5['C_mm'])/abs(g5['C_mm'])
    out['source_h_pass_2pct']=out['source_h_relative_difference']<=.02
    out['status']='two_source_local_fold_candidates'
    save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
