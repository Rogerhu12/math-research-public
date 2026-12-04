"""Read the measured H080 shoulder-pressure field after G5 x 4096, including both independent finger coordinates."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_H080_pressure36_measured_2048_4f20805d import measured as measured_before
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def measured(q,folder):
    file=BASE/q['producer_plan']
    check(digest(file)==q['producer_plan_sha256'],'Wrong 4096-source producer plan')
    plan=json.loads(file.read_bytes());before=measured_before(plan['anchor'],folder)
    rr,pack=branch_archive(q,folder)
    with pack as z:
        owner=q['members']
        check(all(rr['outputs'][name]['sha256']==v for name,v in owner.items()),'Different registered member')
        def text(name):return json.loads(member(z,rr,name))
        s=text('angular_summary.json');p=text('progress.json')
        a=raw_arrays(z,rr,q['endpoint']);x,d=a['x'],a['d'];meta=json.loads(a['metadata'].item())
        obs=s['final'];c=p['model_contract'];spring_ids=[2997,2998]
        check(rr['source_fields_sha256']==before['root']['geometry'] and rr['script_sha256']==s['producer_sha256']==q['producer_sha256']
              and rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==q['producer_plan_sha256']==s['plan_sha256']
              and s['parent']==p['origin']==meta['origin']==plan['anchor'] and s['old']==before['summary']['final']
              and c==meta['model_contract'] and c['parent']==before['source_contract'] and c['source_plan']==s['plan_sha256']
              and c['spring_indices']==spring_ids and c['physical_W']==before['source_contract']['physical_W']
              and c['producer']==rr['script_sha256'] and c['endpoint']==plan['anchor']['endpoint_sha256'],
              'Wrong compliant/free continuation, source coordinates or reference frame')
        check(q['endpoint']==s['endpoint']==p['file'] and rr['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256']==s['endpoint_sha256']==p['state_sha256']
              and raw(x)==q['x_sha256']==obs['x_sha256']==meta['x_sha256']==p['x_sha256'] and x.shape==(3003,)
              and raw(d)==q['d_sha256']==obs['d_sha256']==meta['d_sha256']==p['d_sha256'] and d.shape==(2,)
              and (d>0).all() and np.array_equal(d,obs['finger_travel_mm']) and obs==meta['observed']==p['observed']
              and c['source']==meta['rule']==p['rule']==obs['source_rule']=='g5t4096' and obs['proper_pose'] and
              obs['constraint_residual']<1e-7 and obs['projected_inf']<=2e-5,'Wrong actual source equilibrium')
        def vector(spec,size,prefix=''):
            name=prefix+spec['path'];y=raw_arrays(z,rr,name)['values']
            check(y.shape==(size,) and spec['shape']==[size] and raw(y)==spec['raw_sha256']
                  and rr['outputs'][name]['sha256']==spec['npz_sha256'],'Different stored physical derivative')
            return y
        sizes=dict(shell_gradient=3003,contact_gradient=3003,contact_travel_gradient=2,spring_gradient=2,projected_total=2999)
        fields={k:vector(s['state_arrays'][k],dim) for k,dim in sizes.items()}
        independent={}
        for name,rec in s.get('independent',{}).items():
            ob=rec['observed']
            check(name in ('g3t4096','g5t8192') and ob['source_rule']==name and ob['x_sha256']==raw(x) and ob['d_sha256']==raw(d)
                  and ob['operator_identity']==obs['operator_identity'],'Independent rule belongs to another equilibrium')
            independent[name]=dict(observed=ob,stationary=rec['stationary'],source_gradient=vector(rec['shell_gradient'],3003,'independent_work/'+name+'/'))
        spectrum=None
        if s.get('spectrum_sha256'):
            spectrum=text('spectrum4096.json')
            sp=spectrum['spectrum'];v=np.asarray(sp['sorted_eigenvalues'])
            check(spectrum['owner']==[raw(x),raw(d),obs['operator_identity']] and rr['outputs']['spectrum4096.json']['sha256']==s['spectrum_sha256']
                  and v.shape==(2999,) and sp['dimension']==2999 and v[0]==sp['active_side_lowest'] and np.all(np.diff(v)>=0)
                  and all(s['spectrum_head'][k]==sp[k] for k in s['spectrum_head']) and abs(obs['projected_inf']-sp['projected_inf'])<2e-8,
                  'Registered 4096 spectrum belongs to another field or operator')
    Wbulk=before['bulk_frame']['W'];L=before['added'];cross=before['coordinate_cross']
    W=np.zeros((3003,2997));W[:2967,:2961]=Wbulk;W[:2967,2961:]=cross;W[2967:,2961:]=L
    A=np.column_stack((before['bulk_frame']['A'],np.zeros((6,36))))
    g=np.r_[W.T@(fields['shell_gradient']+fields['contact_gradient']),fields['contact_travel_gradient']+d]
    check(raw(W)==c['physical_W'] and raw(A)==before['contract']['A_sha256'] and np.array_equal(d,fields['spring_gradient'])
          and np.allclose(g,fields['projected_total'],rtol=2e-7,atol=2e-8) and np.isclose(max(abs(g)),obs['projected_inf'],rtol=2e-7,atol=2e-8)
          and np.allclose(-fields['contact_travel_gradient'],obs['finger_N'],rtol=2e-7,atol=2e-8),
          'The two actual spring and complete 2997 shell works failed replay')
    return dict(parent=before,summary=s,x=x,d=d,fields=fields,old_A=A,old_W=W,source_contract=c,
                independent=independent,spectrum=spectrum,stage=s['stage'],original_4096_inf=float(np.max(abs(g))))
