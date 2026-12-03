"""Continue a signed 48-ring K49/G5 fold to K65, preserving its original model and source fields."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import fold_native_angle_actual_successor_4f20805d as previous
import fold_actual_K49_to_K65_source_4f20805d as metrics

radial=previous.radial
fold=previous.fold
cp=previous.checkpoint
require=previous.require
resumable={'assembling_source_section','assessed_source_section','pre_relaxing_source_section',
           'pre_relaxed_source_section','outer_iteration_budget'}


def resume(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    receipt=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    mf=json.loads(receipt.read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Changed K65 receiving entry')
    names=[n for n in mf['outputs'] if n=='identity.json' or n.startswith(('G3/segment-','G5/segment-'))]
    src,proof=previous.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((src/'identity.json').read_bytes())['contract']==contract,'Different angle, control, source or parent')
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src/name,dst)
    radial.save(a.out/'resume.json',dict(source_receipt=proof['receipt_sha256'],restored_files=len(names),contract=contract))


def read_segment(path,a,order):
    doc=json.loads((path/'progress.json').read_bytes())
    check=path/doc['checkpoint_file']
    x,m,e=cp.load_state(check,doc['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    require(m['K']==a.K and m['M']==5 and m['mode']=='fold' and m['order']==order and m['angle_deg']==a.angle and
            m['source_sha256']==fold.source_id(a,a.fold_plan) and m['x_sha256']==doc['x_sha256'] and
            m['status']==doc['status'],'Changed angular center or partial source index')
    return check,x,m,e,dict(segment=str(path.relative_to(a.out)),checkpoint_sha256=doc['checkpoint_sha256'])


def exact_or_portable(a,source,dest):
    p,x,m,e,proof=source
    dest.mkdir(parents=True,exist_ok=True)
    worker=copy(a)
    worker.out=dest
    solved=m['status']=='solved'
    if solved:
        fold.trusted_parent(m)
        if m['order']==5:
            return previous.portable(worker,a.fold_plan,source)
    require(solved or m['status'] in resumable,'Physical stop cannot be promoted to a numerical continuation')
    base=fold.FreeShell(a.cache,*a.fold_plan['original_grid'],a.fold_plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    shell=fold.nested_shell(base,m['K'])
    raw=cp.grid_identity(shell)
    if raw==m['native_grid']:
        return p,radial.sha(p)
    old=m['native_grid']
    require(set(old)==set(raw) and raw['u']==old['u'] and raw['side']==old['side'] and all(
            raw[k]['dtype']==old[k]['dtype'] and raw[k]['shape']==old[k]['shape'] for k in raw),
            'Incompatible material arrays in partial stage')
    axes=previous.closed_native_axes(shell.grid,a.fold_plan)
    shell._geom=fold.Q151Geometry.from_cache(a.cache)
    solver=fold.PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,rows,*_=solver.control(a.angle,True)
    new=dict(m,native_grid=raw)
    proof=cp.check_parent(shell,x,off,rows,e,new,raw)
    require(np.max(abs(shell.grid.q[shell.rings]-m['original_ring_q']))<=1e-13 and
            cp.max_relative(shell.gauge,e['gauge'])<=1e-9 and np.max(abs(shell.gauge@x))<1e-8 and
            abs(shell.natural_C-m['natural_C_mm'])<=1e-10 and
            np.max(abs(off+rows@x-[m['C_mm'],0.]))<1e-8,'The partial physical field or original ring moved')
    replay=None
    if solved:
        require(m['order']==3,'Unexpected solved stage selected for a portable G3 replay')
        spec=next(r for r in a.fold_plan['rules'] if r['order']==m['order'])
        shell._geom=fold.Q151Geometry.from_cache(a.cache)
        fold.wall(shell,m['h_mm'])
        rule=radial.RadialRule(shell._geom,m['order'],spec['angular'],spec['cap_panels'])
        signed=m['axes']
        require(rule.meta['order']==signed['order']==3 and rule.meta['cap_panels']==signed['cap_panels']==16 and
                rule.meta['nt']==signed['nt']==128 and rule.meta['u_sha256']==signed['u_sha256'] and
                rule.meta['original_shoulder_knots_sha256']==signed['original_shoulder_knots_sha256'] and all(
                rule.meta['axes'][ch]['edges_sha256']==signed['axes'][ch]['edges_sha256'] and
                rule.meta['axes'][ch]['nodes']==signed['axes'][ch]['nodes'] for ch in ('shoulder','cap')),
                'The signed G3 spans or angular controls changed')
        obs,g,_=radial.SplitQuadrature(shell,rule,False).evaluate(x)
        _,_,_,_,_,lift,D,_=solver.control(a.angle,True)
        projected=D.T@g
        raw=dict(energy_J=obs['total_J'],membrane_J=obs['membrane_J'],bending_J=obs['bending_J'],
             mid_abs=obs['quadrature_mid_abs'],exterior_abs=obs['quadrature_exterior_abs'],
             interior_abs=obs['quadrature_interior_abs'],min_area_ratio=obs['min_area_ratio'],
             registration_min_eigen_mm2=shell.strains(x)['registration_min_eigen_mm2'],
             force_N=float(lift[:,0]@g),projected_inf=float(max(abs(projected))),projected_l2=float(np.linalg.norm(projected)))
        observation=m['latest_observation']
        replay={}
        for k,v in raw.items():
            tol=1e-9 if k in ('force_N','projected_inf','projected_l2') else 1e-7*max(abs(observation[k]),1e-12)
            require(np.isfinite(v) and abs(v-observation[k])<=tol,'The saved G3 field failed replay on its own rule: '+k)
            replay[k]=dict(current=v,signed=observation[k],absolute_difference=abs(v-observation[k]))
        require(raw['projected_inf']<=m['solver_tolerances']['inner'] and abs(raw['force_N'])<=m['solver_tolerances']['force'],
                'Original solved G3 field lost source stationarity')
    new['portable_same_field']=dict(archived_checkpoint=radial.sha(p),old_grid=old,physical_checks=proof,
                                 mathematical_native_axes=axes,source_order=m['order'],solved_same_rule_replay=replay,
                                 partial_stationarity_claimed=False)
    newpath=cp.save_state(dest,x,new,e)
    restored,_,_=cp.load_state(newpath,radial.sha(newpath),fold.SCHEMA,a.plan_sha)
    require(np.array_equal(x,restored),'Portable recovery changed the partial Cartesian coefficients')
    return newpath,radial.sha(newpath)


def stage(a,order,seed):
    root=a.out/f'G{order}'
    root.mkdir(exist_ok=True)
    parts=sorted(root.glob('segment-[0-9][0-9][0-9]'))
    previous_segments=[z for z in parts if (z/'progress.json').is_file()]
    bank=None
    if previous_segments:
        last=previous_segments[-1]
        chosen=read_segment(last,a,order)
        m=chosen[2]
        if m['status']=='solved':
            fold.trusted_parent(m)
            return chosen
        failure=last/'termination.json'
        if m['status'] not in resumable or (failure.is_file() and not json.loads(failure.read_bytes())['numerical']):
            return chosen
        fold.save_block_manifest(last)
        bank=last/'source_block_receipts.json'
    else:
        chosen=seed
    serial=max([int(x.name.split('-')[1]) for x in parts],default=-1)+1
    child=copy(a)
    child.out=root/f'segment-{serial:03d}'
    child.out.mkdir()
    child.order=order
    child.from_state,child.from_sha=exact_or_portable(a,chosen,child.out/'portable_seed')
    child.from_block_index=bank if bank is not None and bank.is_file() else None
    child.from_block_sha=radial.sha(child.from_block_index) if child.from_block_index is not None else None
    try:
        fold.run(child,a.fold_plan)
    except TimeoutError:
        raise
    except Exception as e:
        numerical='section Newton budget exhausted' in str(e)
        radial.save(child.out/'termination.json',dict(numerical=numerical,exception=type(e).__name__,message=str(e)))
        raise
    finally:
        fold.save_block_manifest(child.out)
    return read_segment(child.out,a,order)


def work(a,r,tmp):
    require(r['target_K']==65 and r['extended_edge']==[49,65] and r['parent']['K']==49 and
            r['parent']['order']==5 and r['parent']['h_mm']>0.,'Unsigned model transition')
    plan_path=a.base/r['source_plan']
    a.plan_sha=r['source_plan_sha256']
    require(radial.sha(plan_path)==a.plan_sha,'Changed original 48-ring material plan')
    orig=json.loads(plan_path.read_bytes())
    a.angle=orig['angle_deg']
    require(a.angle in (30,45,60) and orig['original_grid']==[48,128,21,5] and
            orig['allowed_nested_levels']==[[21,25],[25,33],[33,49]],'Unexpected original angle, ring or previous sequence')
    a.fold_plan=dict(orig,allowed_nested_levels=[*orig['allowed_nested_levels'],[49,65]])
    a.fresh_native_grid=tmp/'native'
    a.fresh_native_grid.mkdir()
    a.K,a.mode=65,'fold'
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps,a.fast_inner_steps=12,8,24
    a.h_mm=a.c_fraction=None
    seed=previous.read_actual(a,r['parent'],tmp)
    require(seed[2]['source_sha256']==fold.source_id(a,orig),'Changed original physical operator')
    contract=nested.signature(dict(request=a.request_sha,operator=seed[2]['source_sha256'],driver=radial.sha(Path(__file__)),
        next_edge=[49,65],parent=r['parent'],original_plan=a.plan_sha,source_angular=128))
    resume(a,tmp,contract)
    radial.save(a.out/'identity.json',dict(contract=contract,source_plan_sha256=a.plan_sha,original_plan_unchanged=True,
        request_sha256=a.request_sha,actual_parent=r['parent'],original_control_grid=orig['original_grid'],
        extended_angularly_fixed_meridian_K_edge=[49,65],new_snapshot_or_control=False))
    pair=dict(schema='q151-source48-K49-to-K65-real-centers-v1',request_sha256=a.request_sha,angle_deg=a.angle,
        source_plan_sha256=a.plan_sha,original_control_grid=orig['original_grid'],target_K=65,centers={},
        source_side_brackets_verified=False,original_native_equilibria_recomputed=False,displacement_space_convergence_verified=False)
    candidate=seed
    for order in (3,5):
        candidate=stage(a,order,candidate)
        path,x,m,e,proof=candidate
        segment=path.parent.parent
        doc=json.loads((segment/'progress.json').read_bytes())
        point=previous.center_entry(doc,a.out,segment)
        pair['centers'][f'G{order}']=point
        radial.save(a.out/'rule_pair.json',pair)
        if m['status']!='solved':
            return
        fold.trusted_parent(m)
    coarse,fine=pair['centers']['G3'],pair['centers']['G5']
    vals=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
    ref=seed[2]
    order_diff=metrics.compare(coarse,fine,('h_mm','C_mm'))
    order_diff.update(metrics.compare(coarse['observation'],fine['observation'],vals))
    space=metrics.compare(ref,fine,('h_mm','C_mm'))
    space.update(metrics.compare(ref['latest_observation'],fine['observation'],vals))
    pair.update(same_field_G3_G5=coarse['x_sha256']==fine['x_sha256'],G3_G5=order_diff,same_ring_K49_K65=space,
        h_only_adjacent_2pct=space['h_mm']['passes_2pct'],source_center_h_adjacent_2pct=order_diff['h_mm']['passes_2pct'],
        all_complete_fixed_sections_positive=all(c['observation']['all_fixed_coefficients']==2152 and
            c['observation']['fixed_section_minimum_resolved'] and c['observation']['negative']==0 and
            c['observation']['near_zero']==0 for c in (coarse,fine)),
        observations_at_distinct_critical_thicknesses=True,source_side_brackets_verified=False)
    radial.save(a.out/'rule_pair.json',pair)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('request','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--minutes',type=float,default=270)
    parser.add_argument('--resume')
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Different signed K49 source')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    fold.verify_one_ulp_replay()
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            work(a,json.loads(a.request.read_bytes()),Path(tmp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,message=str(e)))
        raise


if __name__=='__main__':
    main()
