"""Carry an actual source fold into a strictly nested K while preserving its original material ring."""
import argparse
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_checkpoint_4f20805d as checkpoint
import fold_source_native_angle_4f20805d as fold
from q151_ritz import L,R,DC,D

require=fold.require


def closed_native_axes(grid,plan):
    nr,nt=plan['original_grid'][:2]
    require(nr==48 and nt==128,'This successor retains the original 48-ring material control')
    v=np.sqrt(6./5.)
    outer,inner=np.sqrt((3.+2*v)/7.),np.sqrt((3.-2*v)/7.)
    z=np.array([-outer,-inner,inner,outer])
    weights=(18.+np.array([-1.,1.,1.,-1.])*np.sqrt(30.))/36.
    qs,ws,sides=[],[],[]
    for side in (1,-1):
        for radius,n,extra in ((L,nr,(L+DC-.1*D,L+DC-.15*D)),(R,max(2,(nr+5)//6),())):
            edges=np.unique(np.r_[np.linspace(0.,radius,n+1),[q for q in extra if 0<q<radius]])
            widths=np.diff(edges)[:,None]
            q=(edges[:-1,None]+.5*widths*(1+z)).ravel()
            qs.extend(q)
            ws.extend((.5*widths*weights).ravel())
            sides.extend(np.full(len(q),side))
    require(len(qs)==len(grid.q),'Regenerated native axis size changed')
    error=dict(q_max_abs=float(max(abs(grid.q-np.asarray(qs)))),
        w_max_abs=float(max(abs(grid.w-np.asarray(ws)))),
        side_equal=bool(np.array_equal(grid.side,sides)),
        angular_max_abs=float(max(abs(grid.u-np.arange(nt)*2*np.pi/nt))))
    eps=np.finfo(float).eps
    require(error['q_max_abs']<=64*eps*max(1.,L) and error['w_max_abs']<=64*eps and
            error['angular_max_abs']<=64*eps and error['side_equal'],'Closed native axes did not replay')
    return error


def read_actual(a,parent,tmp):
    run,attempt,case,_,_=parent['producer'].split('/')
    official=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(official)==parent['receipt_sha256'],'Signed actual parent manifest differs')
    names=[parent['document'],parent['checkpoint_file']]
    folder,proof=spectrum.fetch_members(a,parent['producer'],names,tmp)
    require(proof['receipt_sha256']==parent['receipt_sha256'] and
            proof['members'][parent['document']]==parent['document_sha256'] and
            proof['members'][parent['checkpoint_file']]==parent['checkpoint_sha256'],'Parent member identity differs')
    path=folder/parent['checkpoint_file']
    x,m,e=checkpoint.load_state(path,parent['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    progress=json.loads((folder/parent['document']).read_bytes())
    require(progress['checkpoint_sha256']==parent['checkpoint_sha256'] and
            progress['x_sha256']==m['x_sha256']==parent['x_sha256'] and progress['status']==m['status']=='solved' and
            m['K']==parent['K'] and m['order']==parent['order']==5 and m['angle_deg']==a.angle and
            m['h_mm']==parent['h_mm'] and m['C_mm']==parent['C_mm'] and m['mode']=='fold' and
            Path(parent['document']).parent/progress['checkpoint_file']==Path(parent['checkpoint_file']),
            'Parent is not the specified actual source center')
    fold.trusted_parent(m)
    return path,x,m,e,proof


def fixed_replay(model,solver,x,m,angle):
    fold.wall(model,m['h_mm'])
    rule=radial.RadialRule(model._geom,m['order'],128,32)
    old=m['axes']
    require(rule.meta['order']==old['order']==5 and rule.meta['nt']==old['nt']==128 and
            rule.meta['cap_panels']==old['cap_panels']==32 and
            rule.meta['original_shoulder_knots_sha256']==old['original_shoulder_knots_sha256'] and
            rule.meta['u_sha256']==old['u_sha256'] and all(
                rule.meta['axes'][chart]['edges_sha256']==old['axes'][chart]['edges_sha256'] and
                rule.meta['axes'][chart]['nodes']==old['axes'][chart]['nodes']
                for chart in ('shoulder','cap')),
            'Original source spans, degree or angular grid differ')
    # The verified original RadialRule code and all mathematical inputs are
    # identical. Floating Gaussian-node bytes are recorded, while the unchanged
    # fixed-field physical tests below decide a portable replay.
    source_grid_audit=dict(exact_metadata=rule.meta==old,
        current_rule=rule.meta,original_rule=old,source_operator_unchanged=True)
    observation,g,_=radial.SplitQuadrature(model,rule,False).evaluate(x)
    _,_,_,_,_,lift,allowed,_=solver.control(angle,True)
    projected=allowed.T@g
    actual=dict(energy_J=observation['total_J'],membrane_J=observation['membrane_J'],
        bending_J=observation['bending_J'],mid_abs=observation['quadrature_mid_abs'],
        exterior_abs=observation['quadrature_exterior_abs'],interior_abs=observation['quadrature_interior_abs'],
        min_area_ratio=observation['min_area_ratio'],force_N=float(lift[:,0]@g),
        projected_inf=float(max(abs(projected))),projected_l2=float(np.linalg.norm(projected)),
        registration_min_eigen_mm2=model.strains(x)['registration_min_eigen_mm2'])
    reference=m['latest_observation']
    tests={}
    for key,value in actual.items():
        limit=1e-9 if key in ('force_N','projected_inf','projected_l2') else 1e-7*max(abs(reference[key]),1e-12)
        difference=abs(value-reference[key])
        require(np.isfinite(value) and difference<=limit,'Actual same-field source replay failed: '+key)
        tests[key]=dict(value=value,stored=reference[key],absolute_difference=difference,limit=limit)
    require(actual['projected_inf']<=m['solver_tolerances']['inner'] and
            abs(actual['force_N'])<=m['solver_tolerances']['force'],'Original source parent lost stationarity')
    tests['source_rule_replay_metadata']=source_grid_audit
    return tests


def portable(a,plan,stored):
    path,x,m,e,proof=stored
    require(fold.source_id(a,plan)==m['source_sha256'],'Original source operator or its exact code changed')
    model=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    if m['K']!=plan['original_grid'][2]:
        model=fold.nested_shell(model,m['K'])
    raw=checkpoint.grid_identity(model)
    old=m['native_grid']
    audit=dict(producer=proof,original_state_sha256=radial.sha(path),
        original_x_sha256=radial.digest(x),old_grid=old,new_grid=raw,
        differing_buffers=[k for k in old if old[k]!=raw.get(k)])
    if raw==old:
        audit.update(status='exact_grid_original_state',accepted_state_sha256=radial.sha(path))
        radial.save(a.out/'actual_parent_transfer.json',audit)
        return path,radial.sha(path)
    require(set(old)==set(raw) and all(old[k]['shape']==raw[k]['shape'] and old[k]['dtype']==raw[k]['dtype']
            for k in old) and raw['u']==old['u'] and raw['side']==old['side'],
            'Native coordinates or array types changed')
    audit['closed_native_axes']=closed_native_axes(model.grid,plan)
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    fold.wall(model,plan['seed_h_mm'])
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    offset,rows,_,_,_,_,_,_=solver.control(a.angle,True)
    corrected=dict(m,native_grid=raw)
    witness=checkpoint.check_parent(model,x,offset,rows,e,corrected,raw)
    witness.pop('native_grid_raw_equal')
    witness.update(gauge_rows_relative=checkpoint.max_relative(model.gauge,e['gauge']),
        ring_q_max_abs=float(max(abs(model.grid.q[model.rings]-np.asarray(m['original_ring_q'])))),
        C0_abs_mm=abs(model.natural_C-m['natural_C_mm']),
        gauge_inf=float(max(abs(model.gauge@x))),
        actual_C_S_error_mm=float(max(abs(offset+rows@x-[m['C_mm'],0.]))))
    require(witness['gauge_rows_relative']<=1e-9 and witness['ring_q_max_abs']<=1e-13 and
            witness['C0_abs_mm']<=1e-10 and witness['gauge_inf']<1e-8 and witness['actual_C_S_error_mm']<1e-8,
            'Physical parent controls or body frame differ')
    audit['physical_witnesses']=witness
    audit['same_field_source_replay']=fixed_replay(model,solver,x,m,a.angle)
    corrected['portable_transfer']=dict(original_state_sha256=radial.sha(path),
        original_grid=old,original_x_unchanged=True)
    new=checkpoint.save_state(a.out/'portable_parent',x,corrected,e)
    checksum=radial.sha(new)
    recovered,_,_=checkpoint.load_state(new,checksum,fold.SCHEMA,a.plan_sha)
    require(np.array_equal(recovered,x),'Physical parent coefficients changed')
    audit.update(status='portable_witnesses_accepted',accepted_state_sha256=checksum)
    radial.save(a.out/'actual_parent_transfer.json',audit)
    return new,checksum


def center_entry(progress,root,path):
    return dict(status=progress['status'],progress_sha256=radial.sha(path/'progress.json'),
        checkpoint_sha256=progress['checkpoint_sha256'],checkpoint_file=str((path/progress['checkpoint_file']).relative_to(root)),
        x_sha256=progress['x_sha256'],h_mm=progress['h_mm'],C_mm=progress['C_mm'],
        observation=progress.get('latest_observation'))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','request'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--minutes',type=float,default=255.)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha,'Actual successor request differs')
    request=json.loads(a.request.read_bytes())
    a.plan_sha=request['source_plan_sha256']
    planfile=a.base/request['source_plan']
    require(radial.sha(planfile)==a.plan_sha,'Original physical source plan differs')
    plan=json.loads(planfile.read_bytes())
    a.angle=plan['angle_deg']
    a.K=request['target_K']
    parent=request['parent']
    require(a.angle in (30,45,60) and [parent['K'],a.K] in plan['allowed_nested_levels'] and
            plan['original_grid'][:2]==[48,128] and plan['original_grid'][3]==5 and
            np.isfinite(a.minutes) and a.minutes>0,'Unsupported original-control successor')
    a.order,a.mode=3,'fold'
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.inner_steps=a.outer_steps=8
    a.fast_inner_steps=request.get('fast_inner_steps',24)
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60.
    fold.verify_one_ulp_replay()
    root=a.out
    pair=dict(schema='q151-native-angle-actual-source-nested-rule-pair-v1',request_sha256=a.request_sha,
        source_plan_sha256=a.plan_sha,original_control_grid=plan['original_grid'],target_K=a.K,
        angle_deg=a.angle,centers={},original_native_equilibria_recomputed=False,
        displacement_space_convergence_verified=False,source_side_brackets_verified=False)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            work=Path(temporary)
            a.fresh_native_grid=work/'native'
            a.fresh_native_grid.mkdir()
            stored=read_actual(a,parent,work)
            original=stored[2]
            a.from_state,a.from_sha=portable(a,plan,stored)
            for order in (3,5):
                a.order=order
                a.out=root/('G'+str(order))
                a.out.mkdir(parents=True,exist_ok=True)
                try:
                    fold.run(a,plan)
                finally:
                    fold.save_block_manifest(a.out)
                pt=json.loads((a.out/'progress.json').read_bytes())
                pair['centers']['G'+str(order)]=center_entry(pt,root,a.out)
                radial.save(root/'rule_pair.json',pair)
                if pt['status']!='solved':
                    break
                fold.trusted_parent(pt)
                if order==3:
                    a.from_state=a.out/pt['checkpoint_file']
                    a.from_sha=pt['checkpoint_sha256']
            if len(pair['centers'])==2 and all(c['status']=='solved' for c in pair['centers'].values()):
                coarse,fine=pair['centers']['G3'],pair['centers']['G5']
                pair['same_field_G3_G5']=coarse['x_sha256']==fine['x_sha256']
                pair['source_center_relative_to_G5']={key:abs(coarse[key]-fine[key])/abs(fine[key]) for key in ('h_mm','C_mm')}
                pair['source_primary_relative_to_G5']={key:abs(coarse['observation'][key]-fine['observation'][key])/abs(fine['observation'][key])
                    for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
                comparison={}
                for key in ('h_mm','C_mm'):
                    old,new=original[key],fine[key]
                    comparison[key]=dict(parent=old,child=new,relative_to_child=abs(new-old)/abs(new))
                for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                    old,new=original['latest_observation'][key],fine['observation'][key]
                    comparison[key]=dict(parent=old,child=new,relative_to_child=abs(new-old)/abs(new))
                pair['actual_same_control_spatial_comparison']=comparison
                pair['h_only_adjacent_2pct']=comparison['h_mm']['relative_to_child']<=.02
                pair['all_listed_primary_adjacent_2pct']=all(c['relative_to_child']<=.02 for c in comparison.values())
                radial.save(root/'rule_pair.json',pair)
    except TimeoutError as error:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(error)))
    except Exception as error:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(error).__name__,message=str(error)))
        raise
    finally:
        fold.save_block_manifest(a.out)


if __name__=='__main__':
    main()
