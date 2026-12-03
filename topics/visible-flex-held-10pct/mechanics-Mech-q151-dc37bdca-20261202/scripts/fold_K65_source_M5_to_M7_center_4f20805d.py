"""Follow the original 64-ring, 90-degree K65 fold from its signed M5 field into M7 on G3 and G5."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import amplitude_local_angular_order_4f20805d as angular
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
import fold_K65_angular_saved_inputs_4f20805d as original
import fold_K65_angular_deformed_border_4f20805d as border
from fold_actual_K49_to_K65_source_4f20805d import compare
from fold_source_portable_G5_4f20805d import independent_native_rule

require=fold.require
STAGES=('G3','G5')


def restore(a,contract,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    manifest=json.loads(path.read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different K65 angular continuation')
    docs=manifest['outputs']
    needed=['continuation_identity.json']
    needed.extend(n for n in docs if n.startswith('reference_matrices/'))
    for label in STAGES:
        needed.extend(n for n in docs if n.startswith(label+'/') and ('/states/blocks/' in n or
                      n in (label+'/progress.json',label+'/physical_stop.json',label+'/source_block_receipts.json')))
        pp=label+'/progress.json'
        if pp in docs:
            root,_=original.spectrum.fetch_members(a,a.resume,[pp],tmp)
            point=json.loads((root/pp).read_bytes())
            needed.append(label+'/'+point['checkpoint_file'])
    root,proof=original.spectrum.fetch_members(a,a.resume,sorted(set(needed)),tmp)
    require(json.loads((root/'continuation_identity.json').read_bytes())['contract']==contract,'Different origin for angular fold')
    for n in needed:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/n,dest)
    radial.save(a.out/'restoration.json',dict(source=a.resume,contract=contract,member_count=len(needed),
                                            receipt_sha256=proof['receipt_sha256']))


def evidence(model,x,off,rows,e,stored,raw):
    old=stored['native_grid']
    require(set(old)==set(raw) and all(old[k]['shape']==raw[k]['shape'] and old[k]['dtype']==raw[k]['dtype'] for k in raw)
            and old['u']==raw['u'] and old['side']==raw['side'],'Different native coordinates or grid family')
    g=cp.sampled_jets(model,x)
    diffs=[cp.max_relative(i,j) for i,j in zip(e['jets'],g,strict=True)]
    rr=cp.max_relative(rows,e['control_rows'])
    gg=cp.max_relative(model.gauge,e['gauge'])
    ref=cp.max_relative(model.reference_stiffness()@cp.reference_probes(model.size),e['reference_actions'])
    cc=float(max(abs(off+rows@x-[stored['C_mm'],0.])))
    pose=float(max(abs(model.gauge@x)))
    ring=float(max(abs(model.grid.q[model.rings]-np.asarray(stored['original_ring_q']))))
    require(max(diffs)<=1e-9 and gg<=1e-9 and rr<=1e-10 and ref<=1e-9 and
            max(abs(off-e['offset']))<1e-9 and abs(model.natural_C-stored['natural_C_mm'])<1e-10 and
            cc<1e-8 and pose<1e-8 and ring<1e-13,'Signed original controls, field, frame or stiffness changed')
    return dict(six_jet_relative=diffs,native_grid_raw_equal=old==raw,different_native_arrays=[k for k in raw if old[k]!=raw[k]],
        native_four_point_rule=independent_native_rule(model.grid),reference_three_actions_relative=ref,ring_error_mm=ring,
        control_rows_relative=rr,gauge_rows_relative=gg,actual_control_error_mm=cc,pose_inf=pose)


def models(a,parents,sig):
    plan=a.fold_plan
    base=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    old=fold.nested_shell(base,65)
    old._geom=fold.Q151Geometry.from_cache(a.cache)
    m,structure=angular.build(old,7)
    x=parents[5]['x']
    y,transfer=angular.embed(old,m,x,90.)
    audit=angular.audit_new_jets(m,5)
    ids=m.angular_parent_indices
    require(old.size==2160 and m.size==2940 and audit['cartesian_coordinates']==780 and np.array_equal(y[ids],x),
            'Missing an original K65/M5 or a new M7 coordinate')
    raw=cp.grid_identity(m)
    natural=nested.signature(dict(contract=sig,role='K65_M7_native_reference',reference_h=plan['seed_h_mm']))
    stored=sweeps.take_metric(a.out,natural,m.size)
    if stored is None:
        H=m.reference_stiffness()
        require(np.isfinite(H).all() and np.array_equal(H,H.T),'Invalid natural reference')
        sweeps.retain_metric(a.out,natural,{'direct':H},dict(native_grid=raw,reference_h_mm=plan['seed_h_mm'],
              new_natural_matrix=True,old_natural_matrix_available=False,used_as_reference_only=True))
    else:
        H=stored[0]['direct']
        m._reference=H
    probe=cp.reference_probes(m.size)
    action=m.hessian_action(np.zeros(m.size))
    err=cp.max_relative(H@probe,np.column_stack([action(v) for v in probe.T]))
    require(err<=1e-8,'Saved M7 native metric failed its physical reference actions')
    old._reference=H[np.ix_(ids,ids)].copy()
    opts=SimpleNamespace(maxiter=0,stationarity=radial.GATE)
    oldsolver=fold.PathSolver(old,opts)
    oldoff,oldA,*_,oldlift,oldD,_=oldsolver.control(90.,True)
    witnesses={}
    rules={}
    for order,r in parents.items():
        info=r['m']
        witnesses[order]=evidence(old,r['x'],oldoff,oldA,r['e'],info,raw)
        mat=r['arrays']
        er,eb=mat['totals'][:2]/1000.
        f=mat['force']
        vals=dict(energy_J=er,membrane_J=er-eb,bending_J=eb,mid_abs=mat['strain'][0],
            exterior_abs=mat['strain'][1],interior_abs=mat['strain'][2],force_N=float(oldlift[:,0]@f),
            projected_inf=float(np.max(abs(oldD.T@f))))
        old_rec=info['latest_observation']
        for k,value in vals.items():
            tol=1e-9 if k in ('projected_inf','force_N') else max(1e-18,1e-7*abs(old_rec[k]))
            require(abs(value-old_rec[k])<=tol,'Different original stored observation '+k)
        rr=radial.RadialRule(m._geom,order,128,16 if order==3 else 32)
        rules[order],witnesses[order]['exact_source_rule']=original.polynomial(rr,m._geom,info['axes'])
        witnesses[order]['old_source_array_replay']={k:float(v) for k,v in vals.items()}
    solver=fold.PathSolver(m,opts)
    off,rows,_,_,_,lift,D,_=solver.control(90.,True)
    require(D.shape==(2940,2932) and max(abs(off+rows@y-[parents[5]['m']['C_mm'],0.]))<1e-8,
            'Incorrect M7 fixed section')
    radial.save(a.out/'actual_M5_to_M7_transfer.json',dict(contract=sig,structure=structure,registered_transfer=transfer,
        independent_added_columns=audit,original_sources=witnesses,natural_identity=natural,
        natural_metric_sha256=radial.digest(H),reused_saved_M7_reference=stored is not None,native_metric_three_current_HVP_relative=err,
        old_natural_metric_available_in_original=False,old_center_optimization_performed=False))
    return m,off,rows,lift,D,y,raw,rules


def stage(a,contract,operators,setup,parents,order,seed_h,seed_C,seed_x):
    model,off,rows,lift,D,embedded,raw,rules=setup
    root=a.out/('G'+str(order))
    root.mkdir(exist_ok=True)
    pp=root/'progress.json'
    runid=nested.signature(dict(contract=contract,order=order,mode=a.mode))
    src=parents[order]
    x,h,C=seed_x,seed_h,seed_C
    prev=None
    if pp.is_file():
        pointer=json.loads(pp.read_bytes())
        x,prev,e=cp.load_state(root/pointer['checkpoint_file'],pointer['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(prev['run_identity']==runid and prev['angular_extension_contract']==contract and prev['K']==65 and
            prev['M']==7 and prev['order']==order and prev['x_sha256']==pointer['x_sha256'] and
            prev['status']==pointer['status'],'Different recovered M7 stage')
        h,C=prev['h_mm'],prev['C_mm']
        evidence(model,x,off,rows,e,prev,raw)
        if prev['status']=='solved':
            fold.trusted_parent(prev)
            return x,prev,pointer
        if (root/'physical_stop.json').is_file() or prev['status'] not in (
                'assembling_source_section','assessed_source_section','outer_iteration_budget'):
            return x,prev,pointer
    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=root
    q.fold_external={}
    q.fold_coverage={}
    q.fold_skipped_indices=[]
    q.fold_cost_log=[]
    q.original_source=src
    q.angular_embedding=radial.digest(embedded)
    q.fold_source_contract=dict(contract=contract,native=raw,K=65,M=7,D=radial.digest(D),lift=radial.digest(lift[:,0]),
        old_deformed_index=src['receipt']['full_H_index'])
    child=copy(a)
    child.out=root
    cp_parent=dict(source=src['receipt'],x_sha256=src['m']['x_sha256'],ordered_source=order,
        input_hash=radial.digest(seed_x),continued_from=prev['x_sha256'] if prev else None)
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=src['m']['source_sha256'],
        angular_extension_sources=operators,angular_extension_contract=contract,parent=cp_parent,run_identity=runid,
        native_grid=raw,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        solver_tolerances=dict(inner=a.inner_target,force=a.force_target_N,curvature=a.curvature_target),
        reference_seed_h_mm=a.fold_plan['seed_h_mm'],K=65,M=7,angle_deg=90,mode='fold',order=order,axes=q.rule.meta,
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(lift[:,0]),
        initial_x_sha256=radial.digest(x),input_pre_projection_x_sha256=radial.digest(x),unchanged_control_preserved_exact_bytes=True)
    def prepared(unused,plan):
        return model,q,off,rows,lift,D,x,h,C,meta
    try:
        border.bound(fold.run,prepare=prepared,full_section=border.conditional_section)(child,a.fold_plan)
    except ValueError as exc:
        if 'Requested section Newton budget exhausted' in str(exc):
            raise TimeoutError(str(exc)) from exc
        if 'Section descent failed' not in str(exc):
            raise
        radial.save(root/'physical_stop.json',dict(reason=str(exc),status='source_section_line_search_stalled'))
    finally:
        fold.save_block_manifest(root)
    pointer=json.loads(pp.read_bytes())
    xx,mm,_=cp.load_state(root/pointer['checkpoint_file'],pointer['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    if mm['status']=='solved':
        fold.trusted_parent(mm)
    return xx,mm,pointer


def run(a,p,tmp):
    operators=fold.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==v for k,v in p['additional_source'].items()),'Different auxiliary operators')
    operators=dict(operators,**p['additional_source'])
    contract=nested.signature(dict(request=a.request_sha,source=operators,entry=radial.sha(Path(__file__)),
                              physical_model_plan=a.plan_sha,math='K65 M5 to M7; native64 fixed C,S at 90'))
    restore(a,contract,tmp)
    radial.save(a.out/'continuation_identity.json',dict(contract=contract,producer=p['parent'],inputs=p['stages'],
        request_sha256=a.request_sha,solver_source_sha256=radial.sha(Path(__file__))))
    parents=original.recover(a,p,tmp)
    setup=models(a,parents,contract)
    h,C=p['parent']['h_mm'],p['parent']['C_mm']
    x=setup[5]
    stages={}
    for order in (3,5):
        x,m,doc=stage(a,contract,operators,setup,parents,order,h,C,x)
        h,C=m['h_mm'],m['C_mm']
        o=m.get('latest_observation')
        label='G'+str(order)
        stages[label]=dict(status=m['status'],order=order,K=65,M=7,h_mm=h,C_mm=C,x_sha256=m['x_sha256'],
            checkpoint_file=label+'/'+doc['checkpoint_file'],checkpoint_sha256=doc['checkpoint_sha256'],
            observation=o,physical_stop=(json.loads((a.out/label/'physical_stop.json').read_bytes())
                       if (a.out/label/'physical_stop.json').exists() else None))
        out=dict(original=p['parent'],contract=contract,centers=stages,both_center_equations_solved=False,
            source_side_brackets_verified=False,adjacent_radial_space_at_M7_measured=False)
        radial.save(a.out/'rule_pair.json',out)
        if m['status']!='solved':
            return
    names=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
    old=parents[5]['m']
    rule=compare(stages['G3'],stages['G5'],('h_mm','C_mm'))
    across=compare(old,stages['G5'],('h_mm','C_mm'))
    K5=old['latest_observation']
    observed=compare(stages['G3']['observation'],stages['G5']['observation'],names)
    corresponding=compare(K5,stages['G5']['observation'],names)
    require(all(stages[s]['observation']['all_fixed_coefficients']==2932 for s in STAGES),'Incomplete M7 physical tangents')
    out.update(both_center_equations_solved=True,source_rule_h_and_C=rule,angular_M5_to_M7=across,
        critical_h_adjacent_angular_2pct=across['h_mm']['passes_2pct'],critical_h_radial_source_2pct=rule['h_mm']['passes_2pct'],
        source_center_observables=observed,angular_observables_at_each_centers_own_h=corresponding,
        new_side_points_solved=False,old_complete_M5_section_reused_only_at_identical_field_and_rule=True,
        no_requirement_of_center_energy_2pct_for_hc=True)
    radial.save(a.out/'rule_pair.json',out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','request'):
        p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',default=Path(__file__).resolve().parents[1],type=Path)
    p.add_argument('--minutes',type=float,default=278.)
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Wrong physical request or budget')
    v=json.loads(a.request.read_bytes())
    a.plan_sha=v['fold_plan_sha256']
    require(radial.sha(a.base/v['fold_plan'])==a.plan_sha and v['original_ring']==[64,128] and
         v['K']==65 and v['M']==[5,7],'Wrong physical model')
    a.fold_plan=json.loads((a.base/v['fold_plan']).read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==90,'Wrong native material controls')
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.mode='fold'
    a.outer_steps,a.inner_steps=12,8
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,v,Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
