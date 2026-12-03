"""Correct the two measured 0.010-mm roots at the same wall in the nested K81 space."""
import argparse
from copy import copy
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import fold_true_common_wall_root_inputs_4f20805d as inputs
import fold_wall_meridian_tangent_border_4f20805d as border
import fold_wall_K81_native_reference_border_4f20805d as natural

branch,fold,radial,cp=inputs.branch,inputs.fold,inputs.radial,inputs.cp
require=fold.require


def load_parents(a,p,tmp):
    old=copy(a)
    old.K=65
    roots=inputs.load_roots(old,p,tmp)
    source=p['actual_pair']['producer']
    want=[entry['index'] for entry in p['additional_G3'].values()]
    root,proof=branch.inputs.fetch.fetch_members(a,source,want,tmp)
    shards=[]
    for role,entry in p['additional_G3'].items():
        src=roots[role]
        field=src['x']
        m=src['g3']
        require(radial.digest(field)==m['x_sha256']==src['m']['x_sha256'] and
            m['h_mm']==src['m']['h_mm'] and m['C_mm']==src['m']['C_mm'] and
            entry['index_sha256']==proof['members'][entry['index']]==m['source_block_coverage']['full_section']['index_sha256'],
            'The signed G3 and G5 source are not the same physical field on their own rules')
        index=root/entry['index']
        for parts in json.loads(index.read_bytes())['members'].values():
            shards.extend(str(Path(entry['index']).parent/part['file']) for part in parts)
    branch.inputs.fetch.fetch_members(a,source,sorted(set(shards)),tmp)
    for role,src in roots.items():
        m=src['g3'];entry=p['additional_G3'][role]
        src['levels']={3:dict(m=m,arrays=inputs.matrix(root/entry['index'],src['x'],m),
                      receipt=dict(full_H_index=entry['index_sha256'],x_sha256=m['x_sha256'])),
                      5:dict(m=src['m'],arrays=src['arrays'],receipt=dict(full_H_index=src['source']['full_H_index'],
                      x_sha256=src['m']['x_sha256']))}
    return roots


def models(a,p,roots,tmp):
    oldargs=copy(a);oldargs.K=65
    old_setup,_,record=inputs.setup(oldargs,p,roots,tmp)
    old=old_setup[1]
    new=fold.nested_shell(old,81)
    new._geom=old._geom
    old_ids=np.r_[np.arange(new.basis.size).reshape(new.basis.shape)[:,:65,:].ravel(),
                  np.arange(new.basis.size,new.size)]
    new.radial_parent_indices=old_ids
    require(len(old_ids)==old.size==2160 and new.size==2688 and len(set(old_ids))==len(old_ids),
            'Different nesting of K65 in K81')
    projected={}
    for role,src in roots.items():
        y,proof=branch.nested.transfer(old,new,src['x'],dict(degree=90))
        require(np.array_equal(y[old_ids],src['x']) and len(y)==new.size,'Old physical coordinates changed')
        projected[role]=y
        radial.save(a.out/(role+'_spatial_transfer.json'),dict(actual=src['source'],registration=proof))
    H,audit=natural.metric(a,new,old._reference,p['existing_H0'],record,old_ids,tmp)
    new._reference=H
    rad=old_setup[-1]
    solver=fold.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_=solver.control(90.,True)
    require(D.shape==(2688,2680),'Wrong K81 fixed section')
    radial.save(a.out/'K81_natural_reference.json',audit)
    return (old,new,off,rows,lift,D,cp.grid_identity(new),rad),projected


def spatial_point(a,root,setup,sig,role,order,h,C,x,pred,parent,embed):
    def make_quad(model,rule,arg):
        q=radial.SplitQuadrature(model,rule,arg)
        q.original_source=parent
        q.radial_embedding=radial.digest(embed)
        return q
    local_radial=SimpleNamespace(SplitQuadrature=make_quad,save=radial.save,digest=radial.digest,sha=radial.sha)
    kernel=branch.bound(branch.enhanced.run,full_section=border.conditional_section)
    # At the identical inherited field the actual stored operator is extended before any pre-relaxation can move it.
    # A subsequent outer iteration can still use the original complete inner Newton steps.
    child=copy(a)
    child.fast_inner_steps=0 if radial.digest(x)==radial.digest(embed) else a.fast_inner_steps
    step=branch.bound(branch.point,radial=local_radial,enhanced=SimpleNamespace(run=kernel))
    return step(child,root,setup,sig,role,'reaction_root',order,h,C,x,pred)


def difference(lo,hi):
    delta=abs(hi-lo)
    ratio=delta/abs(hi) if hi else None
    return dict(K65=lo,K81=hi,absolute_difference=delta,relative_to_abs_K81=ratio,
        adjacent_2pct=ratio<=.02 if ratio is not None else None)


def spatial(roots,points,h,barrier):
    if not barrier['real_pair_both_rules']:
        return None
    out={}
    for level in (3,5):
        key='G'+str(level)
        pair={}
        for role in ('minimum','saddle'):
            low=roots[role]['levels'][level]['m']
            hi=points[role][key]
            require(low['h_mm']==hi['h_mm']==h and hi['observation']['radial_type']==role,
                    'Different absolute wall or reaction-root branch')
            old,new=low['latest_observation'],hi['observation']
            compare={k:difference(old[k],new[k]) for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
            compare['maximum_both_faces']=difference(max(old['exterior_abs'],old['interior_abs']),
                                                     max(new['exterior_abs'],new['interior_abs']))
            compare['C_mm']=difference(low['C_mm'],hi['C_mm'])
            pair[role]=dict(actual_K65_x_sha256=low['x_sha256'],actual_K81_x_sha256=hi['x_sha256'],observations=compare)
        oldbar=roots['saddle']['levels'][level]['m']['latest_observation']['energy_J']-roots['minimum']['levels'][level]['m']['latest_observation']['energy_J']
        newbar=barrier[key]['saddle_minus_well_J']
        ref=barrier['prescribed_bending_J']
        pair.update(saddle_minus_well_J=difference(oldbar,newbar),ratio_to_prescribed=difference(oldbar/ref,newbar/ref))
        out[key]=pair
    return out


def run(a,p,tmp):
    a.K,a.angle=81,90
    a.plan_sha=p['model_plan_sha256']
    plan=a.base/p['model_plan']
    require(radial.sha(plan)==a.plan_sha,'Changed physical model')
    a.fold_plan=json.loads(plan.read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==90 and
        p['old_h_mm']==p['target_h_mm']==.010 and p['K']==[65,81] and p['M']==5,'Wrong fixed wall or continuation axis')
    a.source_kernels=fold.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==s for k,s in p['operators'].items()),'Changed signed source equation')
    sig=branch.nested.signature(dict(request=a.request_sha,source=a.source_kernels,entry=radial.sha(Path(__file__))))
    branch.bound(branch.restore,__file__=__file__)(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,model_plan_sha256=a.plan_sha,role='fixed absolute wall K65 to K81',
        actual_parent=p['actual_pair']['producer'],angle_deg=90,M=5))
    roots=load_parents(a,p,tmp)
    setup,embeds=models(a,p,roots,tmp)
    points={}
    for role in ('saddle','minimum'):
        original=roots[role]
        embed=embeds[role]
        x=embed
        C=original['m']['C_mm']
        h=p['target_h_mm']
        a.initial_node=branch.nested.signature(dict(contract=sig,role=role,h=h,
            actual_parent=original['m']['x_sha256'],K=[65,81]))
        pred=dict(initial_prediction=a.initial_node,true_K65_x_sha256=original['m']['x_sha256'])
        points[role]={}
        for order in (3,5):
            val=spatial_point(a,a.out/'points'/role,setup,sig,role,order,h,C,x,pred,original['levels'][order],embed)
            item=branch.old_side.summary(a.out,val)
            points[role]['G'+str(order)]=item
            actual=branch.barrier(points,h)
            compared=spatial(roots,points,h,actual)
            radial.save(a.out/'wall_results.json',dict(contract=sig,angle_deg=90,target_K=81,M=5,
                native_grid=a.fold_plan['original_grid'],kind='common_thin_wall',side='lower',actual_h_mm=h,
                center_h_mm=p['reported_original_center_h_mm'],points=points,common_wall_barrier=actual,
                same_wall_K65_K81_comparison=compared,new_center_computed=False,thin_limit_established=False,
                angular_128_256_stationarity_verified=False,global_uniqueness_or_thin_limit_claimed=False))
            if item['status']!='solved' or (item['observation'] or {}).get('radial_type')!=role:
                break
            xp,x,m,_,_=val
            C=m['C_mm']
            pred=dict(order=order,signed_field=m['x_sha256'],state_sha256=radial.sha(xp))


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
