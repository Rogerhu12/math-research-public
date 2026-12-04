"""Reopen an actual H040 azimuthal-budget iterate together with its saved upper controls and native Koiter blocks."""
from hashlib import sha256
import json
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_H040_fixed_penalty_terminal_4f20805d import measured as load_fixed
from contact_soft_K24_M12_H040_signed_fine_grid_4f20805d import measured_M12 as load_soft
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def read_partial(q,folder):
    soft=q['gap']=='compliant'
    n,m,kp,theta,index=(2391,16,128.,270.,54) if soft else (1815,12,256.,75.,15)
    nf=2 if soft else 0; k=n-6; n0=n-576; k0=n0-6
    check(q['gap'] in ('fixed','compliant') and (q['h_mm'],q['theta_deg'],q['index'],q['direction'])==(.4,theta,index,'increasing'),
          'Different original H040 control or source history')
    before=(load_soft if soft else load_fixed)(q['stationary_parent'],folder/'accepted-parent')
    run,pack=branch_archive(q,folder/'partial-target')
    with pack as z:
        def file(key):return json.loads(member(z,run,key))
        plan=BASE/q['producer_plan']
        args=run['job']['args']
        s=file('ritz_summary.json');progress=file('progress.json');failure=file('failure_small.json')
        prior=q['stationary_parent']
        check(digest(plan)==q['producer_plan_sha256']==args[args.index('--plan-sha256')+1]==s['plan_sha256'] and
              args[args.index('--plan')+1]=='{task}/'+q['producer_plan'] and json.loads(plan.read_bytes())['anchor']==prior and
              run['script_sha256']==q['producer_sha256']==s['producer_sha256'] and s['parent']==progress['origin']==prior and
              failure['type']=='TimeoutError' and run['outputs']['ritz_summary.json']['sha256']==q['summary_sha256'] and
              run['outputs']['progress.json']['sha256']==q['pointer_sha256'] and
              run['outputs']['failure_small.json']['sha256']==q['failure_sha256'] and
              run['outputs']['ritz_result.json']['sha256']==s['detailed_sha256'],'Different actual budget endpoint')
        ep=progress['file'];item=raw_arrays(z,run,ep);x,d=item['x'],item['d'];md=json.loads(item['metadata'].item())
        obs=progress['observed'];c=progress['model_contract']
        check(ep==s['last_field']['file']==q['endpoint'] and run['outputs'][ep]['sha256']==progress['state_sha256']==q['endpoint_sha256'] and
              md['origin']==prior and md['observed']==obs and md['model_contract']==c and
              md['rule']==progress['rule']==s['last_field']['rule']=='g3t256' and obs['source_rule']=='g3t256' and
              raw(x)==md['x_sha256']==progress['x_sha256']==q['x_sha256']==obs['x_sha256'] and
              raw(d)==md['d_sha256']==progress['d_sha256']==q['d_sha256']==obs['d_sha256'] and
              x.shape==(n,) and d.shape==(2,) and np.array_equal(d,obs['finger_travel_mm']) and
              (soft or not np.any(d)) and obs['proper_pose'] and obs['constraint_residual']<1.e-7,
              'Different saved shell state, finger travel or polar control')
        model_sha=sha256(json.dumps(c,sort_keys=True).encode()).hexdigest()
        physical_key=dict(signed_model=model_sha,theta_radians=float(np.deg2rad(theta)).hex(),W=c['W_sha256'],A=c['A_sha256'],
                          gap=c['gap'],end=c['end'],penalty=c['penalty'],finger_stiffness=c['finger_stiffness'] if soft else None)
        operator=sha256(json.dumps(physical_key,separators=(',',':'),sort_keys=True).encode()).hexdigest()
        check((c['K'],c['M'],c['h_mm'],c['theta_deg'],c['gap'],c['end'],c['contact_radial'],c['contact_angular'],c['penalty'],c['finger_stiffness'])==
              (24,m,.4,theta,q['gap'],'free',96,3072,kp,1.) and c['source_rule']=='g5t512' and
              c['parent_contract']==before['contract'] and c['source_parent_sha256']==prior['summary_sha256'] and
              c['producer_sha256']==q['producer_sha256'] and operator==obs['operator_identity'],
              'Different target displacement or actuator operator')
        ident=s['target_frame_identity'];files=s['target_frame']['files']
        check(ident==q['target_frame_identity'] and s['fine_full_allowed']==k+nf and s['old_full_allowed']==k0+nf and
              s['inclusion']['old_columns_retained_exact'] and s['inclusion']['old_W_sha256']==raw(before['frame']['W']),
              'Different complete angular target space or measured older frame')
        def load(name,dims):
            r=files[name];p=r['path'];v=raw_arrays(z,run,p)['values']
            check(v.shape==dims and r['shape']==list(dims) and raw(v)==r['raw_sha256'] and
                  r['npz_sha256']==run['outputs'][p]['sha256'],'Different retained reference block '+name)
            return v
        frame={'A':load('A',(6,n))}
        for key,width in [('H0',n),('W',k)]:
            starts=list(range(0,n,256))
            check({t for t in files if t.startswith(key+'_rows_')}=={key+'_rows_'+str(i) for i in starts},
                  'Incomplete retained '+key+' row blocks')
            v=np.empty((n,width))
            for i in starts:v[i:i+256]=load(key+'_rows_'+str(i),(min(n-i,256),width))
            frame[key]=v
        check(all(raw(value)==ident[key+'_sha256'] for key,value in frame.items()) and
              ident['A_sha256']==c['A_sha256'] and ident['W_sha256']==c['W_sha256'],'Different original frame hashes')
        regular=n0-15;kept=np.r_[np.arange(regular),np.arange(n-15,n)]
        added=np.arange(regular,n-15)
        check(np.array_equal(frame['W'][kept,:k0],before['frame']['W']) and not np.any(frame['W'][added,:k0]) and
              max(np.linalg.norm(frame['A'][:,kept]-before['frame']['A'],axis=1)/np.linalg.norm(before['frame']['A'],axis=1))<2.e-10 and
              np.linalg.norm(frame['H0'][np.ix_(kept,kept)]-before['frame']['H0'])<=2.e-9*np.linalg.norm(before['frame']['H0']),
              'The saved larger chart no longer retains the real stationary parent space')
    return dict(x=x,d=d,frame=frame,physics=before['physics'],contract=c,observed=obs,
                original_rule='g3t256',no_fine_gradient_claim=True,stationary_ancestor=q['stationary_parent'])
