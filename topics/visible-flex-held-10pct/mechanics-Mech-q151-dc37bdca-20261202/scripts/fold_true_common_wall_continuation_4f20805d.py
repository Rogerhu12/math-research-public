"""Continue the two measured reaction roots on one original material-control ring and common absolute wall."""
import argparse
import json
from pathlib import Path
import tempfile
import time
import numpy as np

import fold_true_common_wall_root_inputs_4f20805d as inputs

branch,fold,radial,cp=inputs.branch,inputs.fold,inputs.radial,inputs.cp
require=fold.require


def ring_observation(a,p,setup,solver,origin,tmp):
    if 'ring_observation' not in p:
        return None
    aux=inputs.ring_source
    req=p['ring_observation']
    cfg=aux.signed(a.base,req)
    out=a.out/'ring_comparison'/'same_field_two_original_material_rings.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    if a.resume:
        run,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
        name=str(out.relative_to(a.out))
        if name in mf['outputs']:
            root,_=branch.inputs.fetch.fetch_members(a,a.resume,[name],tmp)
            old=json.loads((root/name).read_bytes())
            require(old['request_sha256']==req['sha256'] and old['continuation_request']==a.request_sha,'Incompatible ring comparison')
            radial.save(out,old)
            return dict(status='reused',sha256=radial.sha(out))
    require(all(radial.sha(a.base/k)==v for k,v in cfg['operators'].items()) and a.K==65 and
            cfg['existing_H0']==p['existing_H0'],'Ring readback and the continued wall use different retained spaces')
    angular=aux.signed(a.base,cfg['physical_64_source'])
    require(angular['fold_plan_sha256']==a.plan_sha,'Different 90-degree original fold plan')
    other=aux.signed(a.base,cfg['other_original_measurement'])
    signed=aux.inputs.recover(a,angular,tmp)
    require(other['original_ring_q']==cfg['q48'] and signed[5]['m']['original_ring_q']==cfg['q64'],'Wrong measured latitudes')
    report=aux.ring.evaluate(setup[1],solver,signed,other,cfg['other_original_measurement'],origin)
    report.update(request_sha256=req['sha256'],continuation_request=a.request_sha,source_control_reference=cfg['physical_64_source'])
    radial.save(out,report)
    return dict(status='observed',sha256=radial.sha(out))


def pass_root(summary,role):
    return summary['status']=='solved' and summary['observation']['radial_type']==role


def retry_budget(item):
    return not item.get('termination') and item['status'] in (
        'outer_iteration_budget','assembling_source_section','assessed_source_section',
        'pre_relaxing_source_section','pre_relaxed_source_section')


def follow(a,role,src,target,depth,setup,sig,notes,both):
    h0=src['m']['h_mm']
    srcx=src['m']['x_sha256']
    key=f'{role}-h{target:.12f}-from-{srcx}'
    folder=a.out/'points'/key
    folder.mkdir(parents=True,exist_ok=True)
    a.initial_node=branch.nested.signature(dict(contract=sig,role=role,target=target,
        original_field=srcx,actual_parent_h_mm=h0,parent_order=src['m']['order']))
    C,x,predict=inputs.prediction(a,src,setup,target)
    radial.save(folder/'predictor.json',predict)
    pred=dict(initial_prediction=a.initial_node,actual_parent_x_sha256=srcx)
    results={}
    for order in ((3,5) if both else (3,)):
        val=branch.point(a,folder,setup,sig,key,'reaction_root',order,target,C,x,pred)
        summary=branch.old_side.summary(a.out,val)
        results['G'+str(order)]=summary
        notes[key]=dict(h_mm=target,from_h_mm=h0,actual_parent_x_sha256=srcx,
                        target_role=role,levels={k:dict(status=s['status'],stop=s['termination'],
                        x_sha256=s['x_sha256'],actual_radial_type=(s['observation'] or {}).get('radial_type'))
                        for k,s in results.items()})
        radial.save(a.out/'continuation_attempts.json',notes)
        if not pass_root(summary,role):
            if retry_budget(summary) or depth>=a.max_bridges:
                return results,None
            middle=(h0+target)/2
            _,bridge=follow(a,role,src,middle,depth+1,setup,sig,notes,False)
            if bridge is None:
                return results,None
            return follow(a,role,bridge,target,depth+1,setup,sig,notes,both)
        xp,x,m,e,_=val
        C=m['C_mm']
        pred=dict(order=order,signed_field=m['x_sha256'],state_sha256=radial.sha(xp))
    if both:
        return results,None
    index=folder/'G3'/'states'/'blocks'/'full_section'/'index.json'
    return results,dict(x=x,m=m,e=e,arrays=inputs.matrix(index,x,m),source=dict(
        field=str(xp.relative_to(a.out)),x_sha256=m['x_sha256'],npz_sha256=radial.sha(xp),
        original_parent_x_sha256=srcx,order=3,h_mm=target,bridge_only=True))


def run(a,p,tmp):
    a.plan_sha=p['model_plan_sha256']
    orig=a.base/p['model_plan']
    require(radial.sha(orig)==a.plan_sha,'Different physical model plan')
    a.fold_plan=json.loads(orig.read_bytes())
    a.K,a.angle=p['target_K'],90
    require(a.K in (49,65) and a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==90
            and 0.001<=p['new_h_mm']<p['old_h_mm'] and 0<=p['max_bridge_depth']<=3,'Wrong registered common-wall problem')
    a.max_bridges=p['max_bridge_depth']
    a.source_kernels=fold.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed signed continuation kernels')
    sig=branch.nested.signature(dict(request=a.request_sha,source=a.source_kernels,entry=radial.sha(Path(__file__))))
    branch.bound(branch.restore,__file__=__file__)(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,request=a.request_sha,source=p['actual_pair']['producer'],
        model_plan_sha256=a.plan_sha,physical_target_h_mm=p['new_h_mm']))
    roots=inputs.load_roots(a,p,tmp)
    setup,solver,provenance=inputs.setup(a,p,roots,tmp)
    try:
        ring=ring_observation(a,p,setup,solver,provenance,tmp)
    except Exception as ex:
        ring=dict(status='failed',exception=type(ex).__name__,reason=str(ex))
    radial.save(a.out/'ring_stage.json',dict(result=ring))
    points,notes={},{}
    for role in ('saddle','minimum'):
        results,_=follow(a,role,roots[role],p['new_h_mm'],0,setup,sig,notes,True)
        points[role]=results
        h=p['new_h_mm']
        measured=branch.barrier(points,h)
        if measured['real_pair_both_rules']:
            for level in ('G3','G5'):
                b=measured[level]
                b['stationary_branch_local_barrier_derivative_J_per_mm']=(b['membrane_difference_J']+3*b['bending_difference_J'])/h
                b['stationary_local_ratio_derivative_per_mm']=-2*b['membrane_difference_J']/(h*measured['prescribed_bending_J'])
        radial.save(a.out/'wall_results.json',dict(contract=sig,angle_deg=90,target_K=a.K,M=5,
            native_grid=a.fold_plan['original_grid'],kind='common_thin_wall',side='lower',actual_h_mm=h,
            center_h_mm=p['reported_original_center_h_mm'],previous_common_h_mm=p['old_h_mm'],
            actual_parent=p['actual_pair']['producer'],points=points,common_wall_barrier=measured,
            new_center_computed=False,global_uniqueness_or_thin_limit_claimed=False))
    radial.save(a.out/'stage_completion.json',dict(common_wall_pair_both_rules=measured['real_pair_both_rules'],
        ring_observation=ring,all_requested_stages_complete=bool(measured['real_pair_both_rules'] and
            (ring is None or ring['status'] in ('observed','reused')))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for option in ('cache','grid-dir','out','request'):
        parser.add_argument('--'+option,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--minutes',type=float,default=274)
    parser.add_argument('--resume')
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Different physical request')
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps,a.fast_inner_steps=12,8,12
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            run(a,json.loads(a.request.read_bytes()),Path(temp))
    except TimeoutError as ex:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(ex)))
    except Exception as ex:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(ex).__name__,reason=str(ex)))
        raise


if __name__=='__main__':
    main()
