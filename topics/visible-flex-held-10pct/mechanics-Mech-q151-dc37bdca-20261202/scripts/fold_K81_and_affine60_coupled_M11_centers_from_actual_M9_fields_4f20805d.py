"""Follow the local (radial force, stiffness) zero at the registered angle in its own M11 space."""
import inspect
from pathlib import Path

import numpy as np

import fold_original_K81_and_affine60_M9_centers_at_own_M11_control_4f20805d as fields


branch,center,radial,require=fields.branch,fields.center,fields.radial,fields.require


def comparison(initial,measured):
    rows={}
    for tag,new in measured.items():
        old=initial['original_centers'][tag]
        values=dict(new['physical_observables'],h_mm=new['h_mm'],C_mm=new['C_mm'])
        rows[tag]={}
        for name in ('h_mm','C_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
            before,after=old[name],values[name]
            diff=abs(after-before)
            rel=diff/abs(after) if after else (0. if not before else None)
            rows[tag][name]=dict(original_M9=before,measured_M11=after,absolute_difference=diff,
                                 relative_to_M11=rel,passes_2pct=rel is not None and rel<=.02)
    return rows


def coupled(a,p,setup,source,contract,parent,vec,initial,solve,at_wall,responses):
    # Retain the measured center driver's two-rule order, its step caps and its original convergence criteria.
    text=inspect.getsource(center.run)
    anchor="    out=dict(contract=contract,source_pair=p['pair'],initial=initial,measured_centers={},trials=[],"
    outcome="    out['converged_critical_h_mm']=None"
    require(text.count(anchor)==text.count(outcome)==1,'Different registered coupled center iteration')
    body=text[text.index(anchor):].replace("source_pair=p['pair']", "original_fold=p['old_centers'],original_fold_h_mm=p['old_h_mm']")
    body=body.replace(outcome,"    out['adjacent_M9_M11']=comparison(initial,out['measured_centers'])\n"+outcome)
    header=('def iterate(a,p,setup,source,contract,parent,vec,initial,solve,at_wall,responses):\n'
            '    model,off,A,L,D,grid,rules=setup\n')
    scope=dict(center.run.__globals__,comparison=comparison)
    exec(compile(header+body,center.__file__+'::K81_or_affine60_M11_center','exec'),scope)
    return scope['iterate'](a,p,setup,source,contract,parent,vec,initial,solve,at_wall,responses)


def run(a,p,tmp):
    from fold_K81_and_affine60_measured_M11_frames_4f20805d import registered_frame
    require(all(radial.sha(a.base/name)==v for name,v in p['operators'].items()),
            'Changed M9 source, M11 frame or center iteration')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['old_centers']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    frame=registered_frame(a,p,tmp)
    old,setup,keep,add=frame['old'],frame['new'],frame['keep'],frame['add']
    seeds,proof=fields.source_fields(a,p,tmp,old,setup,keep,add,frame['embed'],frame['chord_index'])
    del old
    model,off,A,L,D,grid,rules=setup
    at_wall=frame['at_wall']
    solve=frame['solver'](seeds,keep,add)
    responses=branch.bound(center.responses,unpack=frame['arrays'])
    degree,K,old_size,old_fixed,_,_,reference=p['physical_frame']
    h,C=p['old_h_mm'],p['old_C_mm']
    source=dict(study=contract,K=K,M=11,angle_deg=degree,native_grid=grid,source=a.source_kernels,
                original_M9_states={tag:q['state'] for tag,q in p['old_centers'].items()},
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.target_h_mm=h
    initial=dict(old_source=p['fold_archive'],degree=degree,natural_h_mm=reference,
                 old_physical=old_size,old_fixed=old_fixed,physical=model.size,fixed=D.shape[1],
                 original_centers={tag:v['measured_fold'] for tag,v in proof.items()},
                 old_source_replay=proof,initial_M11_sections={},common_control=dict(h_mm=h,C_mm=C),
                 original_affine_chord=p.get('original_affine_chord'))
    progress=a.out/'original_M9_and_initial_M11_sections.json'
    radial.save(progress,initial)
    states={}
    for order in (3,5):
        tag='G'+str(order)
        original=seeds['fold',order]
        if order==3:
            incoming=original
        else:
            # Both original rules reached this h,C. Use the G5 field as a trial from the new accepted G3 parent.
            incoming=dict(parent,transported_seed_x=original['x'])
        with at_wall(a,model,h,contract):
            trial=solve(a,setup,source,contract,'embedded_M9_fold_in_M11',order,'section',incoming,C)
            if 'm' not in trial:
                initial['initial_M11_sections'][tag]=dict(parent=incoming['sha'],stage=trial)
                radial.save(progress,initial)
                return
            m=trial['m']
            require(m['parent']['state_sha256']==incoming['sha'] and (m['K'],m['M'],m['angle_deg'])==(K,11,degree)
                    and m['h_mm']==h and m['C_mm']==C and m['reference_seed_h_mm']==reference and
                    m['source_sha256']==a.source_kernels and m['axes']==rules[order].meta and
                    m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0]),
                    'Changed M11 initial section parent or control')
            idx=a.out/'points'/'embedded_M9_fold_in_M11'/tag/'states/blocks/full_section/index.json'
            vec=responses(idx,trial,setup)
        initial['initial_M11_sections'][tag]=dict(state=trial['sha'],member=trial['member'],
            original_trial=original['sha'],parent=incoming['sha'],x=m['x_sha256'],initial_x=m['initial_x_sha256'],
            original_measurement=original['receipt']['old_x'],source=m['source_block_coverage']['full_section'],
            force_N=m['latest_observation']['force_N'],k_N_per_mm=m['latest_observation']['k_N_per_mm'],vectors=vec[2])
        radial.save(progress,initial)
        parent=states[order]=trial
    initial['same_control_source_comparison']=center.section.comparison(states)
    radial.save(progress,initial)
    return coupled(a,p,setup,source,contract,parent,vec,initial,solve,at_wall,responses)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
