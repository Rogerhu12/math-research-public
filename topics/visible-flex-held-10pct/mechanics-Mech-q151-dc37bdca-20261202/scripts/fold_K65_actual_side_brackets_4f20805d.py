"""Verify one side of the 90-degree source K65 local fold using its actual saved complete tangent."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import fold_actual_K65_saved_directions_4f20805d as saved
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_K33_from_G5_4f20805d import portable


require=fold.require


def restore_segments(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different side continuation')
    files=mf['outputs']
    pointers=[]
    for name in files:
        parts=Path(name).parts
        if (len(parts)==5 and parts[0]=='points' and parts[1] in
                ('force_minimum','saddle','minimum','left_probe','right_probe') and
                parts[2] in ('G3','G5') and parts[3].startswith('segment-') and
                len(parts[3][8:])==5 and parts[3][8:].isdigit() and parts[4]=='progress.json'):
            pointers.append(name)
    first=['side_contract.json',*pointers]
    root,proof=spectra.fetch_members(a,a.resume,first,tmp)
    require(json.loads((root/'side_contract.json').read_bytes())['contract']==contract,
            'Different actual center, side, or root family on restart')
    # Preserve the most advanced signed segment independently for each point and rule.
    latest={}
    for name in sorted(pointers):
        p=Path(name)
        require(len(p.parts)==5 and p.parts[2] in ('G3','G5') and p.parts[3].startswith('segment-') and
                p.parts[3][8:].isdigit(),'Invalid side segment path')
        latest[p.parts[:3]]=name
    take=set()
    for name in latest.values():
        folder=Path(name).parent
        v=json.loads((root/name).read_bytes())
        take.update([name,str(folder/v['checkpoint_file'])])
        outcome=str(folder/'stage_outcome.json')
        if outcome in files:
            take.add(outcome)
        if v['status']!='solved':
            bank=str(folder/'source_block_receipts.json')
            if bank in files:
                take.add(bank)
            take.update(k for k in files if k.startswith(str(folder/'states/blocks')+'/'))
    if take:
        root,_=spectra.fetch_members(a,a.resume,sorted(take),tmp)
        for name in take:
            target=a.out/name
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(root/name,target)
    radial.save(a.out/'restore.json',dict(original=proof,stages=len(latest),restored_files=len(take),contract=contract))


def segment_state(folder,a,label,order,mode):
    prog=folder/'progress.json'
    v=json.loads(prog.read_bytes())
    path=folder/v['checkpoint_file']
    x,m,e=cp.load_state(path,v['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    require(m['K']==65 and m['M']==5 and m['angle_deg']==90 and m['order']==order and m['mode']==mode and
            m['status']==v['status'] and m['x_sha256']==v['x_sha256'] and
            abs(m['h_mm']-a.side_h)<=1e-13,'Wrong physical side checkpoint')
    if m['status']=='solved':
        require(m['latest_observation']['all_fixed_coefficients']==2152 and
            m['latest_observation']['fixed_section_minimum_resolved'],'Incomplete physical fixed-section stability')
    outcome=folder/'stage_outcome.json'
    detail=json.loads(outcome.read_bytes()) if outcome.exists() else {}
    if detail:
        require(detail['checkpoint_sha256']==v['checkpoint_sha256'] and detail['x_sha256']==v['x_sha256'],
                'Side termination receipt does not match the physical field')
    return path,x,m,e,dict(label=label,order=order,checkpoint_sha256=v['checkpoint_sha256'],termination=detail)


def portable_side(a,actual,tag):
    path,digest=portable(a,a.fold_plan,actual,tag,False)
    report=a.out/(tag+'_parent_transfer.json')
    diag=json.loads(report.read_bytes())
    diag.pop('same_run_G5_validation_file',None)
    m=actual[2]
    diag.update(physical_model_reference='saved_K65_center.json',partial_field_claimed_stationary=False)
    if m['status']=='solved' and diag['status']!='exact_grid_and_original_state':
        # A reaction minimum or fixed-C probe has a legitimate nonzero force.
        # Compare to its own signed force; zero is required only by a radial root.
        test=copy(a)
        test.from_state,test.from_sha=path,digest
        test.order,test.mode=m['order'],m['mode']
        test.h_mm=test.c_fraction=test.from_block_index=test.from_block_sha=None
        model,q,off,rows,lift,D,x,h,C,_=fold.prepare(test,test.fold_plan)
        fold.wall(model,h)
        values,g,_=q.evaluate(x)
        p=D.T@g
        observed={'energy_J':values['total_J'],'membrane_J':values['membrane_J'],'bending_J':values['bending_J'],
            'mid_abs':values['quadrature_mid_abs'],'exterior_abs':values['quadrature_exterior_abs'],
            'interior_abs':values['quadrature_interior_abs'],'force_N':float(lift[:,0]@g),
            'projected_l2':float(np.linalg.norm(p))}
        delta={}
        for k,v in observed.items():
            old=m['latest_observation'][k]
            e=abs(v-old)
            tol=1e-9 if k in ('projected_l2','force_N') else 1e-7*max(abs(old),1e-12)
            require(e<=tol,'Different physical side replay: '+k)
            delta[k]=e
        require(max(abs(p))<=m['solver_tolerances']['inner'] and
                (m['mode']!='reaction_root' or abs(observed['force_N'])<=m['solver_tolerances']['force']),
                'Different signed side stationarity')
        diag.update(solved_parent_same_order_replay_differences=delta)
    radial.save(report,diag)
    return path,digest


def side_stage(a,name,mode,order,seed):
    base=a.out/'points'/name/f'G{order}'
    base.mkdir(parents=True,exist_ok=True)
    previous=sorted(p.parent for p in base.glob('segment-*/progress.json'))
    existing=sorted(p for p in base.glob('segment-*') if p.is_dir())
    serial=1+max((int(p.name.split('-')[-1]) for p in existing),default=0)
    child=copy(a)
    child.mode,child.order=mode,order
    child.out=base/f'segment-{serial:05d}'
    child.out.mkdir()
    child.h_mm=child.c_fraction=child.from_block_index=child.from_block_sha=None
    if previous:
        level=previous[-1]
        actual=segment_state(level,a,name,order,mode)
        if actual[2]['status']=='solved':
            fold.trusted_parent(actual[2])
            child.out.rmdir()
            return actual
        if (actual[2]['status'] not in ('assembling_source_section','assessed_source_section','outer_iteration_budget')
                or actual[4].get('termination',{}).get('kind')=='line_search_stalled'):
            child.out.rmdir()
            return actual
        if not (level/'source_block_receipts.json').exists():
            fold.save_block_manifest(level)
        bank=level/'source_block_receipts.json'
        if bank.exists():
            child.from_block_index,child.from_block_sha=bank,radial.sha(bank)
        child.from_state,child.from_sha=portable_side(child,actual,'continued_side')
    elif seed[2]['status']=='solved':
        fold.trusted_parent(seed[2])
        child.from_state,child.from_sha=portable_side(child,seed,'solved_side')
    else:
        child.from_state,child.from_sha=seed[0],radial.sha(seed[0])
    try:
        fold.run(child,a.fold_plan)
    except ValueError as exc:
        messages={'Requested section Newton budget exhausted; use the saved field':'inner_iteration_budget',
                  'Section descent failed; the last field and original inertia are preserved':'line_search_stalled'}
        kind=messages.get(str(exc))
        if kind is None or not (child.out/'progress.json').exists():
            raise
        witness=json.loads((child.out/'progress.json').read_bytes())
        radial.save(child.out/'stage_outcome.json',dict(kind=kind,message=str(exc),
            checkpoint_sha256=witness['checkpoint_sha256'],x_sha256=witness['x_sha256']))
    finally:
        fold.save_block_manifest(child.out)
    require((child.out/'progress.json').exists(),'No true side checkpoint was produced')
    return segment_state(child.out,a,name,order,mode)


def predictor(a,contract,record,case,center,model,off,rows,lift,x,w,vh):
    name,mode,C=case
    h=center['h_mm']
    dh=a.side_h-h
    dc=C-center['C_mm']
    y=x+dh*vh+dc*w
    drift=off+rows@y-[C,0.]
    require(max(abs(drift))<1e-8 and max(abs(model.gauge@y))<1e-8,
            'Combined physical predictor violates the registered section')
    y=y-lift@drift
    require(max(abs(off+rows@y-[C,0.]))<1e-8 and max(abs(model.gauge@y))<1e-8,
            'Original material controls failed after roundoff correction')
    fold.wall(model,a.fold_plan['seed_h_mm'])
    evidence=fold.geometry_evidence(model,off,rows)
    evidence['jets']=cp.sampled_jets(model,y)
    identity=nested.signature(dict(contract=contract,name=name,mode=mode,h=a.side_h,C=C,x=radial.digest(y)))
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=center['source_sha256'],
        native_grid=cp.grid_identity(model),M=5,K=65,order=3,angle_deg=90.,mode=mode,
        status='unassessed_side_predictor',h_mm=a.side_h,C_mm=C,C_over_C0=C/model.natural_C,
        original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        solver_tolerances=center['solver_tolerances'],reference_seed_h_mm=a.fold_plan['seed_h_mm'],
        latest_observation=None,trace=[],run_identity=identity,
        parent=dict(center_x_sha256=radial.digest(x),signed_source=record['parent'],
                    source_tangent_sha256=record['radial_direction_sha256'],
                    source_wall_derivative_sha256=record['wall_direction_sha256']))
    folder=a.out/'seeds'/name
    path=cp.save_state(folder,y,meta,evidence)
    return path,y,meta,evidence,dict(seed=name,stationarity_claimed=False)


def summary(root,result):
    path,x,m,_,details=result
    obs=m.get('latest_observation')
    values=None
    if obs:
        keys=('force_N','relaxed_radial_force_N','finite_section_force_correction_N',
              'k_N_per_mm','direct_schur_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max',
              'all_fixed_coefficients','fixed_section_minimum_resolved','negative','near_zero','projected_inf',
              'gauge_inf','registration_min_eigen_mm2','min_area_ratio','energy_J','membrane_J','bending_J',
              'mid_abs','exterior_abs','interior_abs','radial_type','directional_hessian_derivatives')
        values={k:obs[k] for k in keys if k in obs}
    return dict(status=m['status'],termination=details.get('termination',{}),mode=m['mode'],order=m['order'],h_mm=m['h_mm'],C_mm=m['C_mm'],
        state=str(path.relative_to(root)),x_sha256=radial.digest(x),npz_sha256=radial.sha(path),
        progress_sha256=radial.sha(path.parent.parent/'progress.json'),observation=values)


def qualify(side,points):
    required=('saddle','minimum','force_minimum') if side=='lower' else (
        'force_minimum','left_probe','right_probe')
    if any(n not in points or any(g not in points[n] or points[n][g]['status']!='solved'
            for g in ('G3','G5')) for n in required):
        return dict(both_rules_side_qualified=False,reason='actual target point incomplete')
    out={}
    margin=[]
    for g in ('G3','G5'):
        v={k:points[k][g] for k in required}
        force=v['force_minimum']['observation']
        kc=force['directional_hessian_derivatives']
        force_min=min(force['force_N'],force['relaxed_radial_force_N'])
        force_max=max(force['force_N'],force['relaxed_radial_force_N'])
        ordered=False
        if side=='lower':
            left,right=v['saddle'],v['minimum']
            ordered=left['C_mm']<v['force_minimum']['C_mm']<right['C_mm']
            shapes=left['observation']['radial_type']=='saddle' and right['observation']['radial_type']=='minimum'
            good=ordered and shapes
            delta=left['observation']['energy_J']-right['observation']['energy_J']
            signed_margin=-force_max
            out[g]=dict(saddle_negative_radial_and_well_positive=shapes,
                lower_saddle_to_well_barrier_J=delta,barrier_positive=delta>0)
            good=good and delta>0
        else:
            left,right=v['left_probe'],v['right_probe']
            ordered=left['C_mm']<v['force_minimum']['C_mm']<right['C_mm']
            probe_forces=[min(e['observation']['force_N'],e['observation']['relaxed_radial_force_N']) for e in (left,right)]
            left_k=max(left['observation']['k_N_per_mm'],left['observation']['direct_schur_N_per_mm'])
            right_k=min(right['observation']['k_N_per_mm'],right['observation']['direct_schur_N_per_mm'])
            good=ordered and left_k<0<right_k and min(probe_forces)>0
            signed_margin=min(force_min,*probe_forces)
            out[g]=dict(two_fixed_amplitude_probe_forces_N=probe_forces,
                left_max_schur_N_per_mm=left_k,right_min_schur_N_per_mm=right_k)
        minimum_resolved=min(kc['richardson'][0],kc['coarse'][0],kc['half'][0])>0
        good=bool(good and minimum_resolved)
        margin.append(signed_margin)
        out[g].update(actual_reaction_minimum_N=force['force_N'],relaxed_reaction_minimum_N=force['relaxed_radial_force_N'],
            reaction_minimum_resolved=bool(minimum_resolved),actual_amplitudes_ordered=bool(ordered),
            sign_and_inertia_conditions_met=good,signed_side_force_margin_N=signed_margin)
    observables={}
    for k in required:
        coarse,fine=points[k]['G3'],points[k]['G5']
        a,b=coarse['observation'],fine['observation']
        pairs={key:(a[key],b[key]) for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
        pairs.update(C_mm=(coarse['C_mm'],fine['C_mm']),h_mm=(coarse['h_mm'],fine['h_mm']))
        observables[k]={}
        for key,(u,v) in pairs.items():
            diff=abs(u-v)
            obs=dict(G3=u,G5=v,absolute_difference=diff,relative_to_abs_G5=diff/abs(v) if v else None)
            obs['adjacent_2pct']=None if not v else bool(obs['relative_to_abs_G5']<=.02)
            observables[k][key]=obs
    if side=='lower':
        u,v=(out[g]['lower_saddle_to_well_barrier_J'] for g in ('G3','G5'))
        diff=abs(u-v)
        rel=diff/abs(v) if v else None
        out['lower_barrier_adjacent_rule_check']=dict(G3_J=u,G5_J=v,absolute_difference_J=diff,
            relative_to_abs_G5=rel,adjacent_2pct=None if rel is None else bool(rel<=.02),
            included_in_side_or_thickness_gate=False)
    out['same_branch_observables_G3_G5']=observables
    source_root_locations=all(observables[k]['C_mm']['adjacent_2pct'] and observables[k]['h_mm']['adjacent_2pct']
                              for k in required)
    radial_error=abs(out['G3']['actual_reaction_minimum_N']-out['G5']['actual_reaction_minimum_N'])
    tolerance=max(1e-7,radial_error,*[abs(points[k][g]['observation']['finite_section_force_correction_N'])
                     for k in required for g in ('G3','G5')])
    out.update(minimum_observed_side_margin_N=min(margin),source_rule_force_difference_N=radial_error,
        force_resolution_floor_N=tolerance,locations_match=bool(source_root_locations),
        both_rules_side_qualified=bool(source_root_locations and min(margin)>tolerance and
            all(out[g]['sign_and_inertia_conditions_met'] for g in ('G3','G5'))))
    return out


def run(a,p,tmp):
    a.plan_sha=p['source_plan_sha256']
    plan=a.base/p['source_plan']
    require(radial.sha(plan)==a.plan_sha,'Different original 64-ring source fold model')
    a.fold_plan=json.loads(plan.read_bytes())
    a.K,a.order,a.mode=65,5,'fold'
    a.angle=90
    a.h_mm=a.c_fraction=a.from_state=a.from_sha=a.from_block_index=a.from_block_sha=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps=a.inner_steps=8
    a.fresh_native_grid=tmp/'fresh-original'
    a.fresh_native_grid.mkdir()
    model,off,rows,lift,x,w,vh,m,record=saved.restore(a,p,tmp)
    contract=nested.signature(dict(parent=p['parent'],side=p['side'],request=a.request_sha,
        solver=radial.sha(Path(__file__)),recovery=radial.sha(Path(saved.__file__)),source=m['source_sha256']))
    restore_segments(a,tmp,contract)
    radial.save(a.out/'side_contract.json',dict(contract=contract,request_sha256=a.request_sha,parent=p['parent']))
    radial.save(a.out/'saved_K65_center.json',record)
    h,C=m['h_mm'],m['C_mm']
    side=p['side']
    require(side in ('lower','upper') and p['relative_thickness_step']==.01,'Different source bracket rule')
    dh=(-.01 if side=='lower' else .01)*h
    a.side_h=h+dh
    obs=m['latest_observation']
    kc,kh=obs['directional_hessian_derivatives']['richardson']
    rh=obs['dr_dh_N_per_mm']
    require(kc>0 and rh>0,'Actual signed center does not have the requested fold orientation')
    halfwidth=float(np.sqrt(2*rh*abs(dh)/kc))
    mid=C-dh*kh/kc
    cases=[('force_minimum','reaction_minimum',mid)]
    cases+=([('saddle','reaction_root',mid-halfwidth),('minimum','reaction_root',mid+halfwidth)]
            if side=='lower' else [('left_probe','section',mid-1.5*halfwidth),
                                   ('right_probe','section',mid+1.5*halfwidth)])
    points={}
    for case in cases:
        name,mode,_=case
        seed=predictor(a,contract,record,case,m,model,off,rows,lift,x,w,vh)
        points[name]={}
        for order in (3,5):
            actual=side_stage(a,name,mode,order,seed)
            points[name][f'G{order}']=summary(a.out,actual)
            radial.save(a.out/'source_side.json',dict(contract=contract,side=side,central_h_mm=h,
                actual_side_h_mm=a.side_h,predictor_halfwidth_mm=halfwidth,points=points,checks=qualify(side,points),
                both_physical_sides_established_in_this_job=False,global_absence_of_other_branches_claimed=False))
            if actual[2]['status']!='solved':
                break
            fold.trusted_parent(actual[2])
            seed=actual


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','request'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Changed signed source side')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            run(a,json.loads(a.request.read_bytes()),Path(temp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
