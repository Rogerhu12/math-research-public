"""Compare the measured 0.005 mm saddle and minimum on the same 64 rings at angular orders 5 and 7."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_actual_common_wall_K65_to_K81_4f20805d as spatial
import fold_K65_source_M5_to_M7_center_4f20805d as angular_center
import fold_K65_angular_deformed_border_4f20805d as coupling

branch, fold, cp, radial, require = spatial.branch, spatial.fold, spatial.cp, spatial.radial, spatial.require


def actual_reference(a, model, spec, tmp):
    run, attempt, case, _, _ = spec['producer'].split('/')
    file = a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json'
    require(radial.sha(file) == spec['manifest_sha256'], 'Different natural metric manifest')
    mf = json.loads(file.read_bytes())
    require(mf['source_sha'] == spec['source_sha'] and mf['script_sha256'] == spec['entry_sha256']
            and mf['case'] == case and str(mf['run_id']) == run, 'Different source of natural metric')
    prefix = 'reference_matrices/'+spec['identity']+'/'
    indices = [k for k in mf['outputs'] if k.startswith(prefix)]
    names = ['continuation_identity.json', 'actual_M5_to_M7_transfer.json']
    require(prefix+'index.json' in indices and all(mf['outputs'][k]['sha256'] == v
            for k,v in spec['signed_members'].items()), 'Incomplete original natural metric')
    root, proof = branch.inputs.fetch.fetch_members(a,spec['producer'],indices+names,tmp)
    t = json.loads((root/names[1]).read_bytes())
    identity = json.loads((root/names[0]).read_bytes())
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and t['contract'] == identity['contract']
            and t['natural_identity'] == spec['identity'] and t['natural_metric_sha256'] == spec['matrix_sha256']
            and t['independent_added_columns']['cartesian_coordinates'] == 780
            and t['native_metric_three_current_HVP_relative'] <= 1e-8, 'Wrong 64-ring angular metric receipt')
    stored, info = angular_center.sweeps.take_metric(root,spec['identity'],model.size)
    H = stored.pop('direct')
    require(not stored and H.shape == (2940,2940) and radial.digest(H) == spec['matrix_sha256']
            and info['reference_h_mm'] == a.fold_plan['seed_h_mm'] == model.h
            and len(model.grid.q)==616 and np.array_equal(H,H.T) and np.isfinite(H).all(),
            'Different natural state, dimension, or coordinates')
    v = cp.reference_probes(model.size)
    hv = model.hessian_action(np.zeros(model.size))
    discrepancy=cp.max_relative(H@v,np.column_stack([hv(col) for col in v.T]))
    require(np.isfinite(discrepancy) and discrepancy<=1e-8, 'Recovered metric fails physical actions')
    return H,dict(producer=spec['producer'], matrix_sha256=radial.digest(H), native_h_mm=model.h,
                  reference_grid=cp.grid_identity(model), three_HVP_relative=discrepancy, new_native_matrix_rows=0)


def models(a,p,roots,tmp):
    setup,_,_=spatial.inputs.setup(a,p,roots,tmp)
    old=setup[1]
    new,structure=angular_center.angular.build(old,7)
    H,source=actual_reference(a,new,p['actual_M7_reference'],tmp)
    new._reference=H
    inds=new.angular_parent_indices
    require(len(inds)==old.size==2160 and new.size==2940 and len(set(inds))==2160,
            'Lost retained coordinates')
    probes=cp.reference_probes(old.size)
    relative=cp.max_relative(H[np.ix_(inds,inds)]@probes,old._reference@probes)
    require(relative<=1e-8,'Retained K65/M5 native metric failed physical replay')
    audit=angular_center.angular.audit_new_jets(new,5)
    require(audit['cartesian_coordinates']==780,'Not all new spherical components were examined')
    solver=fold.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_=solver.control(90.,True)
    require(D.shape==(2940,2932),'Wrong M7 physical fixed section')
    embeds={}
    evidence={}
    for role,src in roots.items():
        y,proof=angular_center.angular.embed(old,new,src['x'],90.)
        require(np.array_equal(y[inds],src['x']) and
                np.count_nonzero(y[np.setdiff1d(np.arange(new.size),inds)])==0 and
                np.max(abs(off+rows@y-[src['m']['C_mm'],0.]))<1e-8 and max(abs(new.gauge@y))<1e-8,
                'Original physical coefficients, amplitude, or rigid frame changed')
        embeds[role]=y
        evidence[role]=dict(observed=proof, true_M5_x_sha256=src['m']['x_sha256'], embedded_M7_x_sha256=radial.digest(y))
    radial.save(a.out/'common_wall_M7_embedding.json',dict(structure=structure,source=source,
        retained_native_actions_relative=relative,independent_new_jets=audit,actual_fields=evidence))
    return (old,new,off,rows,lift,D,cp.grid_identity(new),setup[-1]),embeds


def point(a,root,setup,sig,role,order,h,C,x,pred,original,embedded):
    old, model, off, A, lift, D, raw, rules = setup
    folder=root/('G'+str(order));folder.mkdir(parents=True,exist_ok=True)
    runid=branch.nested.signature(dict(origin=sig,role=role,mode='reaction_root',order=order,h_mm=h,M=7))
    ptr=folder/'progress.json'
    def current():
        d=json.loads(ptr.read_bytes());xp=folder/d['checkpoint_file']
        y,m,e=cp.load_state(xp,d['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(m['run_identity']==runid and m['wall_contract']==sig and m['mode']=='reaction_root'
                and (m['K'],m['M'],m['angle_deg'],m['order'])==(65,7,90,order)
                and m['h_mm']==h and m['parent']['stage_predecessor']==pred
                and d['status']==m['status'] and d['x_sha256']==m['x_sha256'],'Different saved M7 reaction root')
        term=folder/'physical_stop.json'
        return xp,y,m,e,dict(termination=json.loads(term.read_bytes()) if term.exists() else {})
    if ptr.exists():
        saved=current();record=saved[2]
        branch.inputs.physical_witness(model,saved[1],dict(m=record,e=saved[3]),model._reference@cp.reference_probes(model.size))
        if record['status']=='solved':
            fold.trusted_parent(record)
            return saved
        if saved[4]['termination'] or record['status'] not in ('assembling_source_section','assessed_source_section',
                'outer_iteration_budget','pre_relaxing_source_section','pre_relaxed_source_section'):
            return saved
        x,C=saved[1],record['C_mm']
    q=radial.SplitQuadrature(model,rules[order],False)
    q.original_source=original;q.angular_embedding=radial.digest(embedded)
    q.fold_output=folder;q.fold_external={};q.fold_coverage={};q.fold_skipped_indices=[];q.fold_cost_log=[]
    q.fold_source_contract=dict(wall_contract=sig,K=65,M=7,source=a.source_kernels,physical_grid=raw,
                                  fixed_section_D=radial.digest(D),lift=radial.digest(lift[:,0]))
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=a.source_kernels,wall_contract=sig,
        run_identity=runid,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        native_grid=raw,reference_seed_h_mm=a.fold_plan['seed_h_mm'],mode='reaction_root',order=order,K=65,M=7,angle_deg=90,
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(lift[:,0]),axes=q.rule.meta,
        initial_x_sha256=radial.digest(x),solver_tolerances=dict(inner=a.inner_target,curvature=a.curvature_target,force=a.force_target_N),
        parent=dict(wall=sig,initial_actual_source=a.initial_node,stage_predecessor=pred))
    child=copy(a);child.out=folder;child.mode='reaction_root'
    if radial.digest(x)==q.angular_embedding:
        child.fast_inner_steps=0
    def prepared(unused,plan):
        return model,q,off,A,lift,D,x,h,C,meta
    try:
        branch.bound(branch.enhanced.run,prepare=prepared,full_section=coupling.conditional_section)(child,a.fold_plan)
    except ValueError as err:
        msg=str(err)
        if 'Requested section Newton budget exhausted' in msg:
            radial.save(folder/'numeric_budget.json',dict(kind='inner_iteration_budget',reason=msg))
        elif 'Section descent failed' in msg:
            radial.save(folder/'physical_stop.json',dict(kind='line_search_stalled',reason=msg))
        else:
            raise
    finally:
        fold.save_block_manifest(folder)
    val=current()
    if val[2]['status']=='solved':
        fold.trusted_parent(val[2])
    return val


def compare_pair(roots,points,h,barrier):
    if not barrier['real_pair_both_rules']:
        return None
    def diff(M5,M7):
        absdiff=abs(M7-M5)
        ratio=absdiff/abs(M7) if M7 else None
        return dict(M5=M5,M7=M7,absolute_difference=absdiff,relative_to_abs_M7=ratio,
                    passes_2pct=ratio<=.02 if ratio is not None else None)
    result={}
    for order in (3,5):
        s='G'+str(order)
        rows={}
        for role in ('saddle','minimum'):
            low=roots[role]['levels'][order]['m'];high=points[role][s];o=high['observation']
            require(low['h_mm']==high['h_mm']==h and low['latest_observation']['radial_type']==o['radial_type']==role
                    and o['all_fixed_coefficients']==2932,'Different wall or physical branch')
            old=low['latest_observation']
            rows[role]={k:diff(old[k],o[k]) for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
            rows[role]['maximum_surface_abs']=diff(max(old['exterior_abs'],old['interior_abs']),max(o['exterior_abs'],o['interior_abs']))
            rows[role]['C_mm']=diff(low['C_mm'],high['C_mm'])
        value=lambda typ:roots[typ]['levels'][order]['m']['latest_observation']['energy_J']
        a=value('saddle')-value('minimum');b=barrier[s]['saddle_minus_well_J'];reference=barrier['prescribed_bending_J']
        rows['saddle_minus_well_J']=diff(a,b)
        rows['ratio_to_prescribed']=diff(a/reference,b/reference)
        result[s]=rows
    return result


def run(a,p,tmp):
    a.K,a.angle=65,90
    plan=a.base/p['model_plan'];a.plan_sha=p['model_plan_sha256']
    require(radial.sha(plan)==a.plan_sha,'Different original model plan')
    a.fold_plan=json.loads(plan.read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==90 and
            p['K']==65 and p['M']==[5,7] and p['old_h_mm']==p['target_h_mm']==.005,
            'Different physical geometry, fixed wall, or angular space')
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Different signed source')
    a.source_kernels=fold.source_id(a,a.fold_plan)
    sig=branch.nested.signature(dict(request=a.request_sha,source=a.source_kernels,entry=radial.sha(Path(__file__))))
    branch.bound(branch.restore,__file__=__file__)(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,h_mm=p['target_h_mm'],K=65,M=7,angle_deg=90,
                targets=['saddle','minimum'],registered_original_grid=a.fold_plan['original_grid']))
    roots=spatial.load_parents(a,p,tmp);setup,embeds=models(a,p,roots,tmp);points={}
    h=p['target_h_mm']
    for role in ('saddle','minimum'):
        src=roots[role]
        embed=embeds[role];x=embed;C=src['m']['C_mm']
        a.initial_node=branch.nested.signature(dict(contract=sig,role=role,h=h,M=[5,7],true_x=src['m']['x_sha256']))
        pred=dict(initial_prediction=a.initial_node,signed_M5=src['m']['x_sha256'])
        points[role]={}
        for order in (3,5):
            val=point(a,a.out/'points'/role,setup,sig,role,order,h,C,x,pred,src['levels'][order],embed)
            item=branch.old_side.summary(a.out,val);points[role]['G'+str(order)]=item
            b=branch.barrier(points,h)
            radial.save(a.out/'wall_results.json',dict(contract=sig,native_grid=a.fold_plan['original_grid'],angle_deg=90,
                side='lower',kind='common_thin_wall',actual_h_mm=h,target_K=65,M=7,points=points,
                common_wall_barrier=b,same_wall_M5_M7=compare_pair(roots,points,h,b),new_center_computed=False,
                source_128_to_256_stationarity_verified=False,thin_limit_established=False))
            if item['status']!='solved' or (item['observation'] or {}).get('radial_type')!=role:
                break
            xp,x,record,_,_=val;C=record['C_mm']
            pred=dict(order=order,signed_field=record['x_sha256'],state_sha256=radial.sha(xp))


if __name__=='__main__':
    branch.bound(spatial.main,__file__=__file__,run=run)()
