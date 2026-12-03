"""Evaluate actual fold-side points or a common physical-wall escape pair without re-solving the parent center."""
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
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_native_angle_4f20805d as enhanced
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
import fold_original_K65_branch_to_wall_inputs_4f20805d as inputs
import fold_K65_actual_side_brackets_4f20805d as old_side
from fold_K65_angular_deformed_border_4f20805d import bound
from fold_K65_angular_saved_inputs_4f20805d import polynomial
from fold_native_angle_actual_successor_4f20805d import closed_native_axes
from fold_source_portable_G5_4f20805d import independent_native_rule

require=fold.require


def restore(a,sig,tmp):
    if not a.resume:return
    r,t,c,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/r/f'extension-{t}-{c}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different fixed-wall producer')
    need=['identity.json']
    pointers=[]
    for n in mf['outputs']:
        v=Path(n).parts
        if v[0]=='reference_matrices' or (len(v)>3 and v[0]=='points' and
                (('blocks' in v) or v[-1] in ('progress.json','source_block_receipts.json','physical_stop.json'))):
            need.append(n)
        if v[0]=='points' and v[-1]=='progress.json':pointers.append(n)
    root,proof=inputs.fetch.fetch_members(a,a.resume,need,tmp)
    require(json.loads((root/'identity.json').read_bytes())['contract']==sig,'Different physical wall or parent')
    fields=[str(Path(n).parent/json.loads((root/n).read_bytes())['checkpoint_file']) for n in pointers]
    if fields:inputs.fetch.fetch_members(a,a.resume,fields,tmp)
    for n in need+fields:
        to=a.out/n;to.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/n,to)
    radial.save(a.out/'resume.json',dict(contract=sig,source_manifest=proof['receipt_sha256'],members=len(need+fields)))


def setup(a,p,sig,parents,tmp):
    plan=a.fold_plan
    base=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.grid_dir/'native-mobile')
    old=fold.nested_shell(base,65)
    old._geom=fold.Q151Geometry.from_cache(a.cache)
    model=old if a.K==65 else fold.nested_shell(base,a.K)
    model._geom=old._geom
    raw=cp.grid_identity(old)
    axes=independent_native_rule(old.grid) if plan['original_grid'][0]==64 else closed_native_axes(old.grid,plan)
    refid=nested.signature(dict(plan=a.plan_sha,role='fixed_wall_original_native_metric',K=a.K,M=5))
    stored=sweeps.take_metric(a.out,refid,model.size)
    if stored is None:
        H=model.reference_stiffness()
        require(np.isfinite(H).all() and np.array_equal(H,H.T),'Invalid native physical reference')
        sweeps.retain_metric(a.out,refid,{'direct':H},dict(raw_grid=raw,reference_h_mm=plan['seed_h_mm']))
    else:
        H=stored[0]['direct'];model._reference=H
    RH=model.hessian_action(np.zeros(model.size))
    P=cp.reference_probes(model.size)
    referr=cp.max_relative(H@P,np.column_stack([RH(z) for z in P.T]))
    require(referr<=1e-8,'Physical reference changed on the original material rule')
    native_old=H@P if a.K==65 else np.column_stack([old.hessian_action(np.zeros(old.size))(z) for z in cp.reference_probes(old.size).T])
    witnesses={k:inputs.physical_witness(old,r['x'],r,native_old) for k,r in parents.items()}
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,A,_,_,_,lift,D,_=solver.control(a.angle,True)
    require(D.shape==(model.size,model.size-8),'Wrong full fixed-amplitude dimension')
    center=parents['center'];spec=p['center']
    doc=p['G3_source_pointer']
    root,proof=inputs.fetch.fetch_members(a,spec['producer'],[doc['member']],tmp)
    require(proof['members'][doc['member']]==doc['sha256'],'Wrong G3 source-rule pointer')
    g3=json.loads((root/doc['member']).read_bytes())
    require(g3['K']==65 and g3['M']==5 and g3['angle_deg']==a.angle and g3['order']==3 and g3['status']=='solved' and
            g3['original_ring_q']==center['m']['original_ring_q'],'Different source-axis precedent')
    rules={}
    axis_proof={}
    for order,stored in ((3,g3['axes']),(5,center['m']['axes'])):
        rule=radial.RadialRule(model._geom,order,128,16 if order==3 else 32)
        rules[order],axis_proof[order]=polynomial(rule,model._geom,stored)
    radial.save(a.out/'source_restore.json',dict(contract=sig,original_inputs={k:r['source'] for k,r in parents.items()},
        actual_field_witnesses=witnesses,exact_source_axes=axis_proof,independent_native_axes=axes,
        native_reference_sha256=radial.digest(H),native_metric_three_action_relative=referr,
        reference_thickness_mm=plan['seed_h_mm'],native_center_resolved_again=False))
    return old,model,off,A,lift,D,raw,rules


def point(a,root,setup,sig,label,mode,order,h,C,x,predecessor):
    old,model,off,A,lift,D,raw,rules=setup
    folder=root/('G'+str(order));folder.mkdir(parents=True,exist_ok=True)
    runid=nested.signature(dict(origin=sig,point=label,mode=mode,order=order,h_mm=h))
    ptr=folder/'progress.json'
    def current():
        d=json.loads(ptr.read_bytes());xp=folder/d['checkpoint_file']
        y,m,e=cp.load_state(xp,d['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(m['run_identity']==runid and m['wall_contract']==sig and m['mode']==mode and m['K']==a.K and
            m['M']==5 and m['angle_deg']==a.angle and m['order']==order and
            m['h_mm']==h and m['parent']['stage_predecessor']==predecessor and d['status']==m['status'] and d['x_sha256']==m['x_sha256'],'Different saved wall state')
        extra=json.loads((folder/'physical_stop.json').read_bytes()) if (folder/'physical_stop.json').exists() else {}
        return xp,y,m,e,dict(termination=extra)
    if ptr.exists():
        saved=current()
        r=saved[2]
        inputs.physical_witness(model,saved[1],dict(m=r,e=saved[3]),model._reference@cp.reference_probes(model.size))
        if r['status']=='solved':
            fold.trusted_parent(r);return saved
        if saved[4]['termination'] or r['status'] not in ('assembling_source_section','assessed_source_section',
                'outer_iteration_budget','pre_relaxing_source_section','pre_relaxed_source_section'):
            return saved
        x,C=saved[1],r['C_mm']
    q=radial.SplitQuadrature(model,rules[order],False)
    q.fold_output=folder;q.fold_external={};q.fold_coverage={};q.fold_skipped_indices=[];q.fold_cost_log=[]
    q.fold_source_contract=dict(wall_contract=sig,K=a.K,M=5,source=a.source_kernels,physical_grid=raw,
                                 fixed_section_D=radial.digest(D),lift=radial.digest(lift[:,0]))
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=a.source_kernels,wall_contract=sig,
        run_identity=runid,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        native_grid=raw,reference_seed_h_mm=a.fold_plan['seed_h_mm'],mode=mode,order=order,K=a.K,M=5,angle_deg=a.angle,
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(lift[:,0]),
        axes=q.rule.meta,initial_x_sha256=radial.digest(x),solver_tolerances=dict(inner=a.inner_target,
        curvature=a.curvature_target,force=a.force_target_N),parent=dict(wall=sig,initial_actual_source=a.initial_node,stage_predecessor=predecessor))
    child=copy(a);child.out=folder;child.mode=mode
    def prepared(unused,plan):return model,q,off,A,lift,D,x,h,C,meta
    try:
        bound(enhanced.run,prepare=prepared)(child,a.fold_plan)
    except ValueError as err:
        msg=str(err)
        if 'Requested section Newton budget exhausted' in msg:
            radial.save(folder/'numeric_budget.json',dict(kind='inner_iteration_budget',reason=msg))
        elif 'Section descent failed' in msg:
            radial.save(folder/'physical_stop.json',dict(kind='line_search_stalled',reason=msg))
        else:
            raise
    finally:fold.save_block_manifest(folder)
    val=current()
    if val[2]['status']=='solved':fold.trusted_parent(val[2])
    return val


def barrier(points,h):
    if any(points.get(k,{}).get(r,{}).get('status')!='solved' for k in ('saddle','minimum') for r in ('G3','G5')):
        return dict(real_pair_both_rules=False)
    out={}
    denominator=.168745121242193*(h/.6)**3
    positive=True
    for level in ('G3','G5'):
        s,w=(points[k][level] for k in ('saddle','minimum'))
        os,ow=s['observation'],w['observation']
        good=(os['radial_type']=='saddle' and ow['radial_type']=='minimum' and s['C_mm']<w['C_mm'] and
              s['h_mm']==w['h_mm']==h and os['fixed_section_minimum_resolved'] and ow['fixed_section_minimum_resolved'])
        delta=os['energy_J']-ow['energy_J']
        positive=bool(positive and good and delta>0)
        out[level]=dict(saddle_minus_well_J=delta,membrane_difference_J=os['membrane_J']-ow['membrane_J'],
            bending_difference_J=os['bending_J']-ow['bending_J'],ratio_to_prescribed=delta/denominator,
            saddle_C_mm=s['C_mm'],well_C_mm=w['C_mm'],same_registered_wall_and_radial_types=bool(good))
    lo,hi=out['G3']['saddle_minus_well_J'],out['G5']['saddle_minus_well_J']
    rel=abs(hi-lo)/abs(hi) if hi else None
    out.update(real_pair_both_rules=positive,prescribed_bending_J=denominator,barrier_G3_G5_absolute_J=abs(hi-lo),
        barrier_G3_G5_relative_to_abs_G5=rel,barrier_source_2pct=bool(positive and rel is not None and rel<=.02),
        adjacent_displacement_space_verified=False,thin_limit_verified=False)
    return out


def run(a,p,tmp):
    a.plan_sha=p['model_plan_sha256']
    f=a.base/p['model_plan'];require(radial.sha(f)==a.plan_sha,'Different immutable physical model')
    a.fold_plan=json.loads(f.read_bytes());a.angle=a.fold_plan['angle_deg'];a.K=p['target_K']
    grid=a.fold_plan['original_grid']
    require((grid==[64,128,25,5] and a.angle==90) or (grid==[48,128,21,5] and a.angle in (30,45,60)),
            'Different original material controls')
    require(a.K in (49,65) and ((p['kind']=='bracket' and a.K==65) or (p['kind']=='common_thin_wall' and a.angle==90)),
            'Unexpected physical request')
    a.source_kernels=(fold if grid[0]==64 else enhanced).source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==sha for k,sha in p['sources'].items()),'Changed physical continuation source')
    sig=nested.signature(dict(request=a.request_sha,original=a.source_kernels,auxiliary=p['sources'],entry=radial.sha(Path(__file__))))
    restore(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,model_plan_sha256=a.plan_sha,anchor=p['center'],kind=p['kind'],
               physical_wall_selector=p.get('target_h_mm',p.get('relative_wall_step'))))
    parents={k:inputs.original(a,p[k],tmp) for k in ('center','saddle','minimum') if k in p}
    setup_data=setup(a,p,sig,parents,tmp)
    old,model,off,A,lift,D,raw,rules=setup_data
    points={}
    for name,mode,h,C,y,audit in inputs.predictions(a,p,parents,model,old,off,A,lift,D):
        require(.001<=h<=1.3 and .38<=C/model.natural_C<=1.03,'Physical predictor left the original bounds')
        unprojected=y.copy()
        gauge_error_before=float(max(abs(model.gauge@y)))
        if gauge_error_before>1e-10:
            body=model.gauge/np.linalg.norm(model.gauge,axis=1)[:,None]
            y=y-body.T@np.linalg.solve(body@body.T,body@y)
        y=y+lift@([C,0.]-off-A@y)
        require(max(abs(model.gauge@y))<1e-8 and max(abs(off+A@y-[C,0.]))<1e-8,'Wall predictor left the original frame')
        root=a.out/'points'/name;root.mkdir(parents=True,exist_ok=True)
        a.initial_node=nested.signature(dict(contract=sig,case=name,actual_parent=parents['center']['m']['x_sha256'],wall=h,C=C))
        radial.save(root/'predictor.json',dict(original=audit,original_projection_source_sha256=radial.digest(unprojected),
            projected_x_sha256=radial.digest(y),gauge_error_before=gauge_error_before,control_and_gauge_correction_l2=float(np.linalg.norm(y-unprojected)),physical_h_mm=h,C_mm=C,source_stationarity_assumed=False))
        points[name]={}
        xx,cc=y,C
        predecessor=dict(initial_prediction=a.initial_node,original_center=parents['center']['m']['x_sha256'])
        for order in (3,5):
            result=point(a,root,setup_data,sig,name,mode,order,h,cc,xx,predecessor)
            s=old_side.summary(a.out,result)
            points[name][f'G{order}']=s
            good=s['status']=='solved' and (mode!='reaction_root' or s['observation']['radial_type']==name)
            out=dict(contract=sig,angle_deg=a.angle,target_K=a.K,M=5,native_grid=grid,kind=p['kind'],side=p['side'],
                actual_h_mm=h,center_h_mm=parents['center']['m']['h_mm'],points=points,
                conditional_side=old_side.qualify(p['side'],points) if p['kind']=='bracket' else None,
                common_wall_barrier=barrier(points,h) if p['kind']=='common_thin_wall' else None,
                new_center_computed=False,global_uniqueness_or_thin_limit_claimed=False)
            radial.save(a.out/'wall_results.json',out)
            if not good:break
            xx,cc=result[1],result[2]['C_mm']
            predecessor=dict(order=order,signed_field=radial.digest(xx),state_sha256=radial.sha(result[0]))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','request'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--minutes',type=float,default=274)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Invalid fixed wall request')
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps,a.fast_inner_steps=12,8,12
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:run(a,json.loads(a.request.read_bytes()),Path(t))
    except TimeoutError as e:radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)));raise


if __name__=='__main__':main()
