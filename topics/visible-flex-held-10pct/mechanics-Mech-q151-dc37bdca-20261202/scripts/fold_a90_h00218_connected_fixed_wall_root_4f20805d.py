"""Trace one of the two amplitude roots from the common negative-reaction field at h=.00218 mm."""
from pathlib import Path
import inspect
from types import SimpleNamespace

import numpy as np

import fold_a90_h00218_connected_root_inputs_4f20805d as inputs

section,branch,radial,require = inputs.section,inputs.branch,inputs.radial,inputs.require


def adequate_section_read(ob,a,C0):
    actual=ob['projected_inf']
    if actual>1e-8 or not ob['fixed_section_minimum_resolved']:
        return actual<=1e-8
    if actual<=a.preferred_inner_read_target:
        return True
    force=(ob['force_N'],ob['relaxed_radial_force_N'])
    uncertainty=ob['linear_fixed_residual_force_bound_N']
    k=ob['k_N_per_mm']
    resolved_sign=min(force)>uncertainty or max(force)<-uncertainty
    position_scale=(max(abs(v) for v in force)+uncertainty)/abs(k) if k else float('inf')
    return resolved_sign or position_scale<=.001*C0


def make_section_solver():
    # Keep the existing native physical Newton, source blocks and all controls.
    # Only select whether the already measured residual needs another correction.
    source=inspect.getsource(branch.enhanced.run)
    old='if rec[\'projected_inf\']<=a.inner_target and force_resolved and schur_resolved:'
    new='if adequate_section_read(rec,a,C0) and force_resolved and schur_resolved:'
    require(source.count(old)==1,'The original section stopping location changed')
    env=dict(branch.enhanced.run.__globals__,adequate_section_read=adequate_section_read)
    exec(compile(source.replace(old,new),branch.enhanced.__file__+'::measured_force_resolution','exec'),env)
    enhanced=SimpleNamespace(**dict(vars(branch.enhanced),run=env['run']))
    local=SimpleNamespace(**dict(vars(branch),enhanced=enhanced))
    return branch.bound(section.solve,branch=local)


def travel(a,setup,seed,source,contract,target,index):
    role=f'section-{index:03d}'
    stages={}
    incoming=seed
    for order in (3,5):
        state=a.solve_section(a,setup,source,contract,role,order,'section',incoming,float(target))
        if 'm' not in state:
            return None,dict(status='unfinished_or_unresolved_fixed_section',order=order,stage=state)
        stages[order]=state
        incoming=state
    measured=section.comparison(stages)
    state=stages[5]
    delta=target-seed['m']['C_mm']
    predicted=delta*seed['w']
    actual=state['x']-seed['x']
    deviation=actual-predicted
    # Both vectors are literal Cartesian material displacements in this same
    # chart. The physical natural metric measures predictor and correction size.
    H0=setup[0]._reference
    inner=lambda x,y:float(x@(H0@y))
    norm=lambda x:float(np.sqrt(max(0.,inner(x,x))))
    guide=max(norm(predicted),np.finfo(float).tiny)
    linkage=dict(parent_x=seed['m']['x_sha256'],parent_C_mm=seed['m']['C_mm'],
        parent_checkpoint=seed['sha'],source_path=role,step_mm=delta,
        natural_predictor_norm=guide,actual_increment_norm=norm(actual),
        correction_to_predictor_ratio=norm(deviation)/guide,
        oriented_actual_increment=inner(actual,predicted)/(guide*guide),
        literal_G3_parent=stages[3]['m']['parent'],literal_G5_parent=state['m']['parent'])
    state['summary']=measured
    state['w'],audit=inputs.direction(a.out/'points'/role/'G5/states/blocks/full_section/index.json',state,setup)
    return state,dict(status='measured',measurement=measured,local_continuation=linkage,radial_tangent=audit)


def root_accuracy(state,expected):
    measured=state['summary']
    rr=measured['measured_force_interval_N']
    kk=measured['measured_slope_interval_N_per_mm']
    if measured['measured_slope_sign']!=expected:
        return None
    fmax=max(abs(v) for v in rr)
    kmin=min(abs(v) for v in kk)
    energy_scales={}
    for label,s in measured['by_rule'].items():
        energy_scales[label]=dict(fixed_face_residual_J=s['fixed_gradient_l2']**2/(2*s['minimum_fixed_eigenvalue']*1000),
                                  radial_residual_J=fmax**2/(2*kmin*1000))
    return dict(maximum_linearized_force_N=fmax,minimum_measured_abs_k_N_per_mm=kmin,
        linearized_distance_mm=fmax/kmin,local_energy_correction_scales=energy_scales,
        scale_scope='Local linear/quadratic estimates at this solved field, not a bound on the continuum.')


def run(a,p,tmp):
    require(p['role'] in ('saddle','minimum') and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Changed connected root implementation')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['role'],p['bracket_receipt']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup,reg,middle,far=inputs.recover(a,p,tmp)
    model,_,_,lift,D,raw,_=setup
    a.reference_whitening_error=reg['complete_natural_whitening_inf']
    # Use tighter inner force reads only to discriminate reactions of order
    # 1e-8 N on the thin wall. The original force and amplitude criteria remain.
    a.inner_target=1e-8
    a.preferred_inner_read_target=p['inner_force_read_target']
    a.solve_section=make_section_solver()
    a.force_target_N=p['root_force_read_target_N']
    direction=-1 if p['role']=='saddle' else 1
    C0=model.natural_C
    cstart=middle['m']['C_mm']
    require(direction*(far-cstart)>0 and middle['summary']['measured_reaction_sign']==-1 and
            0<a.preferred_inner_read_target<=a.inner_target and 0<a.force_target_N<=1e-7,'Invalid branch side or force resolution')
    source=dict(study=contract,material='retained_3720_plus_24',K=65,M=9,native_grid=raw,
        original_rules=a.source_kernels,fixed_section_D=radial.digest(D),radial_lift=radial.digest(lift[:,0]),
        physical_h_mm=a.target_h_mm)
    out=dict(contract=contract,role=p['role'],h_mm=a.target_h_mm,starting_C_mm=cstart,
        starting_x=middle['m']['x_sha256'],trial_endpoint_C_mm=far,measured_neighbor_steps=[],
        same_branch_opposite_sign_bracket_mm=None,qualified_root=None,status='tracing_from_common_middle')
    cache=None
    def save():
        radial.save(a.out/'connected_root.json',out)
    try:
        try:
            cache=section.transport.MappedSampleCache(model,dict(study=contract,h_mm=a.target_h_mm,
                natural=reg['reference_sha256'],phase=radial.digest(model.phase_units)),
                audit_path=a.out/'mapped_samples.json',parent=a.grid_dir)
            cache.original=model.uncached_sample
            model.physical_sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        save()
        inside=middle
        outside=None
        current=middle
        retry=None
        for index in range(1,33):
            if retry is not None:
                parent,target=retry
                retry=None
            elif outside is None:
                distance=abs(far-current['m']['C_mm'])
                if distance<.001*C0:
                    out['status']='opposite_sign_not_reached_on_traced_branch'
                    break
                # Stay inside the old trial interval. Only use an independently
                # measured positive force reached from the common parent.
                target=current['m']['C_mm']+direction*min(.03*C0,.68*distance)
                parent=current
            else:
                left,right=sorted((inside,outside),key=lambda t:t['m']['C_mm'])
                lo,hi=left['m']['C_mm'],right['m']['C_mm']
                parent=min((left,right),key=lambda t:abs(t['summary']['by_rule']['G5']['relaxed_force_N']))
                r=parent['summary']['by_rule']['G5']
                target=parent['m']['C_mm']-r['relaxed_force_N']/r['k_N_per_mm'] if r['k_N_per_mm'] else (lo+hi)/2
                if not lo+.04*(hi-lo)<target<hi-.04*(hi-lo):
                    target=(lo+hi)/2
            point,detail=travel(a,setup,parent,source,contract,target,index)
            out['measured_neighbor_steps'].append(detail)
            save()
            if point is None:
                out['status']='unfinished_or_unresolved_fixed_section'
                break
            link=detail['local_continuation']
            if link['oriented_actual_increment']<=0 or link['correction_to_predictor_ratio']>1.:
                # Reject possible branch jumps only as predictors. Keep the
                # actual solved field in the report and try a shorter C step.
                detail['continuation_accepted']=False
                if abs(target-parent['m']['C_mm'])<=1e-7*C0:
                    out['status']='local_continuation_unresolved'
                    break
                retry=(parent,(target+parent['m']['C_mm'])/2)
                save()
                continue
            detail['continuation_accepted']=True
            measured=point['summary']
            sign=measured['measured_reaction_sign']
            if sign>0:outside=point
            if sign<0:inside=point
            current=point
            if outside is None:
                continue
            out['same_branch_opposite_sign_bracket_mm']=sorted([inside['m']['C_mm'],outside['m']['C_mm']])
            resolution=root_accuracy(point,direction)
            if resolution and (resolution['linearized_distance_mm']<=.001*C0 and
                    max(abs(measured['by_rule'][t][key]) for t in ('G3','G5') for key in ('force_N','relaxed_force_N'))<=a.force_target_N and
                    resolution['maximum_linearized_force_N']<=1e-7):
                out['qualified_root']=dict(measurement=measured,candidate_class=p['role'],resolution=resolution,
                    actual_G5_checkpoint=point['sha'],actual_G5_member=point['member'],
                    fixed_section_positive=True,radial_inertia_sign=direction)
                out['status']='solved_on_traced_finite_material_branch'
                break
            if sign==0:
                out['status']='force_sign_or_root_position_unresolved_at_measured_accuracy'
                break
            save()
        else:
            out['status']='sample_iteration_budget'
        save()
    finally:
        if cache is not None:
            cache.close()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
