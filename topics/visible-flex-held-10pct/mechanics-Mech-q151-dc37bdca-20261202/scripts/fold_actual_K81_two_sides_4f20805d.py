"""Measure both local sides of an original material-ring fold using one native reference and the saved center tangent."""
import argparse
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import fold_original_ring_fixed_wall_branches_4f20805d as branch

fold,cp,radial,require=branch.fold,branch.cp,branch.radial,branch.require


def center(a,p,tmp):
    s=p['parent'];run,at,case,_,_=s['producer'].split('/')
    path=a.base/'results'/'runs'/run/f'extension-{at}-{case}'/'run.json'
    require(radial.sha(path)==s['manifest_sha256'],'Different original center manifest')
    mf=json.loads(path.read_bytes())
    require(str(mf['run_id'])==run and mf['case']==case and mf['solver_step']=='success' and
            mf['script_sha256']==s['entry_sha256'] and mf['source_sha']==s['source_sha'],'Different measured center')
    selected=['rule_pair.json',s['field'],s['G3_progress'],s['G5_progress'],s['index']]
    out,proof=branch.inputs.fetch.fetch_members(a,s['producer'],selected,tmp)
    for n in ['field','G3_progress','G5_progress','index']:
        require(proof['members'][s[n]]==s[n+'_sha256'],'Changed original source member '+n)
    require(proof['members']['rule_pair.json']==s['pair_sha256'],'Changed measured two-rule center')
    pair=json.loads((out/'rule_pair.json').read_bytes())
    x,m,e=cp.load_state(out/s['field'],s['field_sha256'],fold.SCHEMA,a.plan_sha)
    docs={i:json.loads((out/s['G'+str(i)+'_progress']).read_bytes()) for i in (3,5)}
    require(pair['target_K']==a.K and pair['angle_deg']==a.angle and pair['original_control_grid']==a.fold_plan['original_grid'] and
            pair['same_field_G3_G5'] and pair['h_only_adjacent_2pct'] and pair['source_center_h_adjacent_2pct'] and
            mf['outputs'][s['field']]['npy_raw_payload_sha256']['x.npy']==s['x_sha256']==m['x_sha256'] and
            pair['centers']['G5']['checkpoint_file']==s['field'] and m['status']=='solved' and m['mode']=='fold',
            'No converged signed original center in the requested space')
    for i,d in docs.items():
        q=pair['centers']['G'+str(i)]
        require(q['progress_sha256']==s['G'+str(i)+'_progress_sha256'] and q['h_mm']==d['h_mm']==m['h_mm'] and
                q['C_mm']==d['C_mm']==m['C_mm'] and q['x_sha256']==d['x_sha256']==m['x_sha256'] and
                d['M']==5 and d['K']==a.K and d['angle_deg']==a.angle and d['order']==i and d['source_sha256']==a.source_kernels and
                d['latest_observation']['all_fixed_coefficients']==len(x)-8,'Different registered source model or stage')
        fold.trusted_parent(d)
    fold.trusted_parent(m)
    index=out/s['index'];raw=json.loads(index.read_bytes())
    coverage=m['source_block_coverage']['full_section']
    require(coverage['contract_sha256']==raw['contract_sha256'] and raw['phase']=='full_section' and
            raw['total']==raw['completed']==coverage['completed_blocks']==556 and
            coverage['index_sha256']==s['index_sha256'],'Incomplete measured center tangent')
    parts=[str(Path(s['index']).parent/i['file']) for group in raw['members'].values() for i in group]
    branch.inputs.fetch.fetch_members(a,s['producer'],sorted(set(parts)),tmp)
    return dict(x=x,m=m,e=e,source=s,arrays=branch.inputs.unpack(index,len(x))),docs


def run(a,p,tmp):
    a.K,a.angle=p['K'],p['degree']
    a.plan_sha=p['model_plan_sha256']
    f=a.base/p['model_plan']
    require(radial.sha(f)==a.plan_sha and all(radial.sha(a.base/k)==s for k,s in p['operators'].items()),
            'Different original shell plan or equation implementation')
    a.fold_plan=json.loads(f.read_bytes())
    require(a.fold_plan['original_grid']==[48,128,21,5] and a.fold_plan['angle_deg']==a.angle and
            a.K==81 and a.angle==30 and p['fraction']==.01,'Wrong source ring, angle, side spacing or basis')
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    sig=branch.nested.signature(dict(request=a.request_sha,source=a.source_kernels,entry=radial.sha(Path(__file__))))
    branch.bound(branch.restore,__file__=__file__)(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,request_sha256=a.request_sha,source=p['parent']))
    src,docs=center(a,p,tmp)
    base=fold.FreeShell(a.cache,*a.fold_plan['original_grid'],a.fold_plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    model=fold.nested_shell(base,a.K);model._geom=fold.Q151Geometry.from_cache(a.cache)
    raw=cp.grid_identity(model)
    orig=branch.closed_native_axes(model.grid,a.fold_plan)
    key=branch.nested.signature(dict(plan=a.plan_sha,tag='two_sides_original_native',K=a.K,M=5,raw=raw))
    existing=branch.sweeps.take_metric(a.out,key,model.size)
    if existing is None:
        H=model.reference_stiffness()
        require(np.array_equal(H,H.T) and np.isfinite(H).all(),'Invalid native natural tangent')
        branch.sweeps.retain_metric(a.out,key,{'direct':H},dict(raw_grid=raw,reference_h_mm=a.fold_plan['seed_h_mm']))
    else:
        H=existing[0]['direct'];model._reference=H
    probes=cp.reference_probes(model.size);native=model.hessian_action(np.zeros(model.size))
    err=cp.max_relative(H@probes,np.column_stack([native(v) for v in probes.T]))
    require(err<=1e-8,'Different measured natural response')
    witness=branch.inputs.physical_witness(model,src['x'],src,H@probes)
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,A,_,_,_,L,D,_=solver.control(a.angle,True)
    rules={}
    align={}
    for i,m in docs.items():
        rr=radial.RadialRule(model._geom,i,128,16 if i==3 else 32)
        rules[i],align[i]=branch.polynomial(rr,model._geom,m['axes'])
    w,vh,check=branch.inputs.sensitivities(src,D,L[:,0])
    radial.save(a.out/'source_restore.json',dict(native_reference_sha256=radial.digest(H),native_metric_three_action_relative=err,
        reference_thickness_mm=a.fold_plan['seed_h_mm'],native_metric_identity=key,native_metric_computed_once_for_both_sides=True,
        own_original_native_rule=orig,original_source_axes=align,center_witness=witness,original_tangent_readback=check))
    m=src['m'];obs=m['latest_observation'];hc,Cc=m['h_mm'],m['C_mm']
    kc,kh=obs['directional_hessian_derivatives']['richardson'];rh=obs['dr_dh_N_per_mm']
    require(kc>0 and rh>0 and D.shape==(model.size,model.size-8),'Unsupported direction or incomplete fixed section')
    setup=(model,model,off,A,L,D,raw,rules)
    points={'lower':{},'upper':{}}
    for side,name,mode,step in (('lower','force_minimum','reaction_minimum',0),('upper','force_minimum','reaction_minimum',0),
            ('lower','saddle','reaction_root',-1),('lower','minimum','reaction_root',1),
            ('upper','left_probe','section',-1.5),('upper','right_probe','section',1.5)):
        dh=(-1 if side=='lower' else 1)*hc*p['fraction'];h=hc+dh
        dc=-dh*kh/kc+step*np.sqrt(2*rh*abs(dh)/kc);C=Cc+dc
        y=src['x']+dh*vh+dc*w
        if max(abs(model.gauge@y))>1e-10:
            G=model.gauge/np.linalg.norm(model.gauge,axis=1)[:,None]
            y-=G.T@np.linalg.solve(G@G.T,G@y)
        y+=L@([C,0.]-off-A@y)
        require(.38<=C/model.natural_C<=1.03 and max(abs(model.gauge@y))<1e-8 and
                max(abs(off+A@y-[C,0.]))<1e-8,'Predictor leaves the original fixed section')
        label=side+'-'+name;folder=a.out/'points'/label
        a.initial_node=branch.nested.signature(dict(contract=sig,case=label,actual_center=m['x_sha256'],h_mm=h))
        incoming=dict(actual_center=m['x_sha256'],original_full_tangent=p['parent']['index_sha256'],prediction=a.initial_node)
        arr=points[side].setdefault(name,{})
        for order in (3,5):
            result=branch.point(a,folder,setup,sig,label,mode,order,h,C,y,incoming)
            val=branch.old_side.summary(a.out,result);arr['G'+str(order)]=val
            outcome=branch.old_side.qualify(side,points[side])
            radial.save(a.out/(side+'_wall_results.json'),dict(contract=sig,angle_deg=a.angle,target_K=a.K,M=5,
                native_grid=a.fold_plan['original_grid'],kind='bracket',side=side,actual_h_mm=h,center_h_mm=hc,
                points=points[side],conditional_side=outcome,new_center_computed=False,global_uniqueness_or_thin_limit_claimed=False))
            if val['status']!='solved' or (mode=='reaction_root' and val['observation']['radial_type']!=name):
                break
            xp,y,saved,_,_=result;C=saved['C_mm']
            incoming=dict(order=order,signed_field=saved['x_sha256'],state_sha256=radial.sha(xp))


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
