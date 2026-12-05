"""Continue the finite 30-degree branch at a fresh amplitude selected from its measured force and slopes."""
from pathlib import Path
import hashlib
import inspect
import json

import fold_a30_h00365_connected_fixed_wall_root_4f20805d as original

core,inputs,branch,section=original.core,original.inputs,original.branch,original.section
require=inputs.require


def first_control(a,p):
    seg=p['previous_segment']
    root=a.base/seg['path']
    body=(root/'run.json').read_bytes()
    oid=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
    mf=json.loads(body)
    require((len(body),oid)==(seg['registered_manifest']['bytes'],seg['registered_manifest']['git_blob_sha1'])
            and mf['source_sha']==seg['source_commit'] and mf['case']=='a30-h00365-connected-minimum-from-actual-middle-negative-reaction'
            and mf['script_sha256']==inputs.radial.sha(Path(original.__file__))
            and p['original_root_plan'][1] in mf['job']['args'],'Different original high-amplitude continuation')
    data={}
    for n,v in seg['member_sha256'].items():
        path=root/'output'/n
        require(inputs.radial.sha(path)==v==mf['outputs'][n]['sha256'],'Changed measured source '+n)
        data[n]=json.loads(path.read_bytes())
    history=data['connected_root.json']
    first=data['points/section-001/G5/progress.json']
    second=data['points/section-002/G3/progress.json']
    stopped=data['points/section-002/G5/progress.json']
    idx=data['points/section-002/G5/states/blocks/full_section/index.json']
    require(history['h_mm']==first['h_mm']==second['h_mm']==stopped['h_mm']==.00365 and history['role']=='minimum' and
            history['qualified_root'] is None,'Different initial wall or parent')
    trial=history['measured_neighbor_steps'][0]
    measured=trial['measurement']
    observed=second['latest_observation']
    require(first['status']==second['status']=='solved' and second['order']==3 and first['order']==5 and
            stopped['status']=='assembling_source_section' and stopped['x_sha256']==second['x_sha256']
            and second['parent']['x_sha256']==first['x_sha256']
            and stopped['parent']['state_sha256']==second['checkpoint_sha256']
            and idx['phase']=='full_section' and (idx['completed'],idx['total'])==(384,556)
            and measured['by_rule']['G5']['x_sha256']==first['x_sha256']
            and measured['measured_force_interval_N'][1]<0 and
            trial['local_continuation']['parent_x']==history['starting_x'] and
            0<trial['local_continuation']['oriented_actual_increment'] and
            trial['local_continuation']['correction_to_predictor_ratio']<=1.,'Changed connected branch records')
    registered=inputs.checked(a,p['bracket_receipt'])
    high=next(v for v in registered['sections'] if v['label']=='upper')
    middle=next(v for v in registered['sections'] if v['label']=='middle')
    require(middle['by_rule']['G5']['field']==history['starting_x'] and
            high['force_interval_N'][0]>0 and middle['C_mm']<first['C_mm']<second['C_mm']<high['C_mm'],
            'Changed high-amplitude bracket')
    C0,C1=second['C_mm'],high['C_mm']
    f0,f1=observed['relaxed_radial_force_N'],high['by_rule']['G5']['relaxed_force_N']
    k0,k1=observed['k_N_per_mm'],high['by_rule']['G5']['k_N_per_mm']
    require(f0<0<f1 and min(k0,k1)>0,'Changed high-amplitude observations')
    d=C1-C0
    def estimate(s):
        return ((2*s**3-3*s*s+1)*f0+(s**3-2*s*s+s)*d*k0+
                (-2*s**3+3*s*s)*f1+(s**3-s*s)*d*k1)
    lo,hi=0.,1.
    for _ in range(54):
        s=(lo+hi)/2
        if estimate(s)>0:hi=s
        else:lo=s
    predicted=C0+d*(lo+hi)/2
    candidate=(predicted+C1)/2
    require(C0<candidate<C1,'Predictor outside registered high-side interval')
    inputs.radial.save(a.out/'first_trial_choice.json',dict(previous=seg,
        original_middle_checkpoint=trial['local_continuation']['parent_checkpoint'],
        previously_read_fixed_controls_mm=[first['C_mm'],second['C_mm']],
        predictor_only=True,partial_G3=dict(C_mm=C0,r_N=f0,k_N_per_mm=k0),
        registered_high_G5=dict(C_mm=C1,r_N=f1,k_N_per_mm=k1),
        interpolated_C_mm=predicted,first_trial_C_mm=candidate,
        previous_job_array_preservation_status="failure"))
    return candidate


def run(a,p,tmp):
    original_plan=inputs.checked(a,p['original_root_plan'])
    require(original_plan['role']==p['role']=='minimum' and all(original_plan.get(k)==p.get(k) for k in
            ('bracket_receipt','source_request','inner_force_read_target','root_force_read_target_N',
             'original_material_registration')),'Different source branch, rule, or target')
    a.initial_trial_mm=first_control(a,p)
    solver=branch.bound(core.make_section_solver,section=section,branch=branch)
    follow=branch.bound(core.travel,inputs=inputs,section=section)
    def travel(args,setup,seed,source,contract,target,index):
        current=dict(source,material='retained_4632_plus_24',K=args.K)
        return follow(args,setup,seed,current,contract,target,index)
    # The previously measured higher control guides only the first step from the actual
    # shared middle. Every subsequent retry, bracket and physical acceptance uses the
    # original oriented continuation, source stationarity and root-position tests.
    marker='target=current[\'m\'][\'C_mm\']+direction*min(.03*C0,.68*distance)'
    code=inspect.getsource(core.run)
    require(code.count(marker)==1,'Different registered branch advancement')
    code=code.replace(marker,"target=a.initial_trial_mm if index==1 else current['m']['C_mm']+direction*min(.03*C0,.68*distance)")
    namespace=dict(core.run.__globals__,__file__=__file__,inputs=inputs,section=section,branch=branch,
                   make_section_solver=solver,travel=travel)
    exec(compile(code,core.__file__+'::first_measured_high_trial','exec'),namespace)
    namespace['run'](a,p,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
