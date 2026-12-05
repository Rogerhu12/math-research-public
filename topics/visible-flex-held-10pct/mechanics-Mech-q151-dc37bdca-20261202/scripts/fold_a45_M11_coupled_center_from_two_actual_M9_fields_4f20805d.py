"""Find the 45-degree M11 coupled fold by relaxing each measured M9 fold field in the enlarged space."""
import inspect
import json
from pathlib import Path

import numpy as np

import fold_a45_M11_own_measured_source_border_4f20805d as local

branch,center,radial,require = local.branch,local.center,local.radial,local.require


class IncompleteStartingSection(Exception):
    """The source section stopped at a recorded physical field."""


def frame(a,p,tmp):
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['seed_state']])
    source=center.physical.verified(a,p['measured_fold'])
    require(source['centers']['G5']['npz_sha256']==p['seed_state'] and
            source['frame']['natural_h_mm']==.034 and source['frame']['retained']==3720 and
            source['frame']['new_columns']==24 and source['frame']['reference_sha256']==p['old_H0_sha256'],
            'Different measured 45-degree M9 material or fold')
    old,setup,oldreg,proof=local.native(a,p,tmp,contract)
    parents=local.read_fields(a,p,tmp,old,setup,source,oldreg)
    del old
    a.fold_M11_inputs=parents,proof,source,contract
    a.current_section_solver=local.make_solver(parents)
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    return setup,proof


def comparison(coarse,fine,keys):
    out={}
    for name in keys:
        u,v=coarse[name],fine[name]
        d=abs(u-v)
        rel=d/abs(v) if v else None
        out[name]=dict(M9=u,M11=v,absolute_difference=d,relative_to_M11=rel,
                       within_2pct=(rel<=.02 if rel is not None else d==0))
    return out


def seed(a,p,tmp,setup):
    parents,proof,actual,contract=a.fold_M11_inputs
    model,off,A,L,D,grid,rules=setup
    source=dict(study=contract,K=65,M=11,angle_deg=45,native_grid=grid,source=a.source_kernels,
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    report=dict(source_M9_fold=p['measured_fold'],source_archive=actual['producer'],
                current_material_reference=proof, old_material_scope=actual['frame'],fields={},comparisons={})
    out=a.out/'M11_sections_at_the_original_fold.json'
    radial.save(out,report)
    states={}
    for order in (3,5):
        key='G'+str(order)
        parent,index=parents['source',order]
        h,C=parent['m']['h_mm'],parent['m']['C_mm']
        a.target_h_mm=h
        info=dict(original_source=parent['receipt'],h_mm=h,C_mm=C)
        report['fields'][key]=info
        radial.save(out,report)
        with center.at_wall(a,model,h,contract):
            trial=a.current_section_solver(a,setup,source,contract,'original_45_center',order,'section',parent,C)
        if 'm' not in trial:
            info['physical_stop']=trial
            radial.save(out,report)
            raise IncompleteStartingSection(key)
        states[order]=trial
        ob=trial['m']['latest_observation']
        require(trial['m']['parent']['state_sha256']==parent['sha'] and trial['m']['order']==order and
                trial['m']['h_mm']==h and trial['m']['C_mm']==C and trial['m']['M']==11 and
                trial['m']['source_sha256']==a.source_kernels and trial['m']['angle_deg']==45,
                'Different initialized physical section or original parent')
        vals=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
        report['comparisons'][key]=comparison(actual['centers'][key]['physical_observables'],ob,vals)
        info.update(state=trial['member'],npz_sha256=trial['sha'],x_sha256=trial['m']['x_sha256'],
                    reaction_N=ob['force_N'],k_N_per_mm=ob['k_N_per_mm'],uncertainty_N=ob['linear_fixed_residual_force_bound_N'],
                    projected_inf=ob['projected_inf'],fixed_lambda=ob['fixed_section_lambda_min'])
        radial.save(out,report)
    pair=center.section.comparison(states)
    report['same_control_source_comparison']=pair
    radial.save(out,report)
    state=states[5]
    idx=a.out/Path(state['member']).parent/'blocks/full_section/index.json'
    directions=local.responses(idx,state,setup)
    return state,directions,dict(measured_M11_initial_sections=report,original_fold_h_mm=actual['local_fold_h_mm'],
                                actual_M11_response=directions[2])


def run(a,p,tmp):
    body=inspect.getsource(center.run)
    def solver():
        return a.current_section_solver
    for before,after in [
        ('K=65,M=9,angle_deg=90,native_grid=raw','K=65,M=11,angle_deg=45,native_grid=raw'),
        ("source_pair=p['pair']","source_M9_fold=p['measured_fold'],fixed_section_dimension=4516,physical_dimension=4524"),
        ('solve=branch.bound(roots.make_section_solver,adequate_section_read=section_read)()','solve=get_solver()'),
        ('original_pair_directional_rank_unresolved','enlarged_initial_section_directional_rank_unresolved')]:
        require(body.count(before)==1,'Changed measured fold continuation')
        body=body.replace(before,after)
    env=dict(center.run.__globals__,__file__=__file__,frame=frame,seed=seed,
             responses=local.responses,get_solver=solver)
    exec(compile(body,__file__+'::45_degree_M11_fold','exec'),env)
    try:
        env['run'](a,p,tmp)
    except IncompleteStartingSection as exc:
        radial.save(a.out/'connected_fold.json',dict(status='starting_M11_section_incomplete',source_rule=str(exc),
                    measured_centers={},local_fold_h_mm=None,converged_critical_h_mm=None))
        return
    path=a.out/'connected_fold.json'
    measured=json.loads(path.read_bytes())
    if measured.get('status')!='two_source_local_fold_candidates':
        return
    actual=center.physical.verified(a,p['measured_fold'])
    comparison_table={}
    for key,row in measured['measured_centers'].items():
        old=actual['centers'][key]
        scope=comparison(old,row,('h_mm','C_mm'))
        scope.update(comparison(old['physical_observables'],row['physical_observables'],
                                ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')))
        comparison_table[key]=scope
    measured['adjacent_M9_M11_fold']=comparison_table
    measured['angle_deg']=45
    measured['original_48_ring_M9_reference_sha256']=p['old_H0_sha256']
    radial.save(path,measured)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
