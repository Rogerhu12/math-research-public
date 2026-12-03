"""Continue the actual 0.005-mm K65 saddle and minimum in K81, using the signed native K81 metric."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_actual_common_wall_K65_to_K81_4f20805d as previous

radial, fold, branch, require = previous.radial, previous.fold, previous.branch, previous.require


def take_reference(a, model, spec, tmp):
    run, attempt, case, _, _ = spec['producer'].split('/')
    path = a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json'
    raw = path.read_bytes()
    mf = json.loads(raw)
    require(hashlib.sha256(raw).hexdigest()==spec['manifest_sha256'] and str(mf['run_id'])==run and
            str(mf['attempt'])==attempt and mf['case']==case and mf['source_sha']==spec['source_commit'] and
            mf['script_sha256']==radial.sha(Path(previous.__file__)) and mf['solver_step']=='success',
            'Different completed K81 reference producer')
    prefix = 'reference_matrices/'+spec['identity']+'/'
    files = [n for n in mf['outputs'] if n.startswith(prefix)]
    docs = ['K81_natural_reference.json','source_restore.json','wall_results.json']
    root, proof = branch.inputs.fetch.fetch_members(a,spec['producer'],files+docs,tmp)
    require(all(proof['members'][k]==h for k,h in spec['members'].items()), 'Different original K81 metric records')
    parent = json.loads((root/docs[0]).read_bytes())
    original64 = json.loads((root/docs[1]).read_bytes())
    pair = json.loads((root/docs[2]).read_bytes())
    matrices, audit = previous.natural.saved.take_metric(root,spec['identity'],model.size)
    H = matrices.pop('direct')
    require(not matrices and H.shape==(2688,2688) and np.isfinite(H).all() and np.array_equal(H,H.T) and
            parent['identity']==spec['identity'] and parent['matrix_sha256']==spec['matrix_sha256']==radial.digest(H) and
            audit['native_rows']==parent['native_rows']==len(model.grid.q)==616 and
            audit['retained_dimension']==2160 and audit['new_dimension']==528 and parent['current_full_probe_relative']<=1e-8 and
            pair['actual_h_mm']==.010 and pair['target_K']==81 and pair['native_grid']==[64,128,25,5] and
            pair['common_wall_barrier']['real_pair_both_rules'] and
            original64['reference_thickness_mm']==model.h==a.fold_plan['seed_h_mm'],
            'Wrong native metric, reference thickness, or K81 model')
    probes = previous.cp.reference_probes(model.size)
    action = model.hessian_action(np.zeros(model.size))
    now = previous.cp.max_relative(H@probes,np.column_stack([action(v) for v in probes.T]))
    require(np.isfinite(now) and now<=1e-8,'The actual K81 metric failed its current three physical HVPs')
    return H,dict(actual_producer=spec['producer'],identity=spec['identity'],matrix_sha256=spec['matrix_sha256'],
                  native_rows=616,current_full_probe_relative=now,source_receipt=proof['receipt_sha256'],
                  original_0p010_reference=parent,new_reference_matrix_rows=0)


def run(a,p,tmp):
    a.K,a.angle=81,90
    a.plan_sha=p['model_plan_sha256']
    model_plan=a.base/p['model_plan']
    require(radial.sha(model_plan)==a.plan_sha, 'Changed physical model')
    a.fold_plan=json.loads(model_plan.read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==90 and
            p['old_h_mm']==p['target_h_mm']==.005 and p['K']==[65,81] and p['M']==5,
            'Wrong fixed wall, material rings or continuation axis')
    a.source_kernels=fold.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==h for k,h in p['operators'].items()), 'Changed signed source implementation')
    sig=branch.nested.signature(dict(request=a.request_sha,source=a.source_kernels,entry=radial.sha(Path(__file__))))
    branch.bound(branch.restore,__file__=__file__)(a,sig,tmp)
    roots=previous.load_parents(a,p,tmp)
    def existing(arg,model,H65,parent,record,old_indices,temp):
        require(radial.digest(H65)==record['matrix_sha256']==p['existing_H0']['matrix_sha256'] and
                len(old_indices)==2160,'Wrong retained native model')
        return take_reference(arg,model,p['existing_K81_metric'],temp)
    models=branch.bound(previous.models,natural=SimpleNamespace(metric=existing))
    setup,embeds=models(a,p,roots,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,model_plan_sha256=a.plan_sha,angle_deg=90,M=5,
        role='same absolute .005 wall K65 to K81',actual_parent=p['actual_pair']['producer'],
        previously_recovered_K81_natural_metric=p['existing_K81_metric']['producer']))
    points={}
    for role in ('saddle','minimum'):
        original=roots[role]
        x=embed=embeds[role]
        C=original['m']['C_mm']
        h=p['target_h_mm']
        a.initial_node=branch.nested.signature(dict(contract=sig,role=role,h=h,actual_parent=original['m']['x_sha256'],K=[65,81]))
        pred=dict(initial_prediction=a.initial_node,true_K65_x_sha256=original['m']['x_sha256'])
        points[role]={}
        for order in (3,5):
            value=previous.spatial_point(a,a.out/'points'/role,setup,sig,role,order,h,C,x,pred,original['levels'][order],embed)
            item=branch.old_side.summary(a.out,value)
            points[role]['G'+str(order)]=item
            barrier=branch.barrier(points,h)
            comparison=previous.spatial(roots,points,h,barrier)
            radial.save(a.out/'wall_results.json',dict(contract=sig,angle_deg=90,target_K=81,M=5,
                native_grid=a.fold_plan['original_grid'],kind='common_thin_wall',side='lower',actual_h_mm=h,
                center_h_mm=p['reported_original_center_h_mm'],points=points,common_wall_barrier=barrier,
                same_wall_K65_K81_comparison=comparison,new_center_computed=False,thin_limit_established=False,
                angular_128_256_stationarity_verified=False,global_uniqueness_or_thin_limit_claimed=False))
            if item['status']!='solved' or (item['observation'] or {}).get('radial_type')!=role:
                break
            xp,x,m,_,_=value
            C=m['C_mm']
            pred=dict(order=order,signed_field=m['x_sha256'],state_sha256=radial.sha(xp))


if __name__=='__main__':
    branch.bound(previous.main,__file__=__file__,run=run)()
