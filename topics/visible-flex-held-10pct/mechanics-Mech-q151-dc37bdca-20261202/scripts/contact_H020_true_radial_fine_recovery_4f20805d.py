"""Recover the exact true-phase K20 geometry frame and last accepted G5 shell with both finger travels."""
import json
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def recover(a,parent,prior,frame,kept,fine,registered):
    q=registered['checkpoint']
    run,pack=branch_archive(q,a.grid_dir/'actual-K20-budget')
    with pack as z:
        def get(k):return json.loads(member(z,run,k))
        summary=get('ritz_summary.json');detail=get('ritz_result.json');ptr=get('progress.json')
        owner=registered['original_producer_sha256'];manifest=run['outputs']
        check(digest(BASE/q['producer_plan'])==q['producer_plan_sha256']==summary['plan_sha256'] and
              parent==summary['parent']==ptr['origin'] and run['script_sha256']==q['producer_sha256']==summary['producer_sha256'] and
              summary['detailed_sha256']==manifest['ritz_result.json']['sha256'] and
              manifest['ritz_summary.json']['sha256']==q['summary_sha256'] and manifest['progress.json']['sha256']==q['pointer_sha256'] and
              detail['initial']==summary['initial'] and detail['initial']['added_shell_residual_inf']>2.e-5 and
              (summary['old_full_allowed'],summary['fine_full_allowed'],summary['old_K'],summary['target_K'],summary['fixed_M'])==
              (839,1043,16,20,8),'Different radial state or prior virtual-work experiment')
        c=ptr['model_contract'];n,k=1047,1041
        check(c['producer_sha256']==owner and c['parent_contract']==prior and c['source_parent_sha256']==parent['summary_sha256']
              and (c['K'],c['M'],c['h_mm'],c['theta_deg'],c['source_rule'],c['phase_columns'],c['contact_radial'],c['contact_angular'],
                   c['penalty'],c['finger_stiffness'],c['gap'],c['end'])==(20,8,.2,295.,'g5t512',27,96,3072,128.,1.,'compliant','free'),
              'Different signed materials, polar controls or historical reference')
        last=ptr['file'];v=raw_arrays(z,run,last);x=v['x'];d=v['d'];meta=json.loads(v['metadata'].item())
        shown=summary['last_field']
        same_pointer=(last==shown['file'] and ptr['state_sha256']==shown['state_sha256'])
        direct_child=(ptr.get('previous')==shown['state_sha256'] and shown['file'] in manifest and
                      manifest[shown['file']]['sha256']==shown['state_sha256'])
        check((same_pointer or direct_child) and manifest[last]['sha256']==ptr['state_sha256']==q['endpoint_sha256'] and
              last=='states/'+q['endpoint_sha256']+'.npz' and meta['model_contract']==c and meta['origin']==parent and
              meta['observed']==ptr['observed'] and meta['rule']==ptr['rule']=='g5t512' and
              raw(x)==ptr['x_sha256']==q['x_sha256']==meta['x_sha256'] and
              raw(d)==ptr['d_sha256']==q['d_sha256']==meta['d_sha256'] and x.shape==(n,) and d.shape==(2,) and
              np.array_equal(d,ptr['observed']['finger_travel_mm']),'Different last accepted 1043-coordinate field')
        ref=detail['target_frame'];ident=summary['target_frame_identity']
        check(ident==q['target_frame_identity'] and all(ref[k]==val for k,val in ident.items()) and
              ident['A_sha256']==c['A_sha256'] and ident['W_sha256']==c['W_sha256'] and
              detail['inclusion']['old_columns_retained_exact'],'Different signed radial frame')
        def restore(key):
            rel=Path(key);check(not rel.is_absolute() and '..' not in rel.parts,'Unsafe archive member')
            path=a.out/rel;path.parent.mkdir(exist_ok=True,parents=True)
            if not path.is_file() or digest(path)!=manifest[key]['sha256']:path.write_bytes(member(z,run,key))
            return path
        def value(key,shape):
            reg=ref['files'][key];path=reg['path'];ar=raw_arrays(z,run,path)['values']
            check(ar.shape==shape and list(ar.shape)==reg['shape'] and raw(ar)==reg['raw_sha256'] and
                  reg['npz_sha256']==manifest[path]['sha256'],'Different actual reference block '+key)
            restore(path);return ar
        A=value('A',(6,n));bank={}
        for name,width in [('W',k),('H0',n)]:
            out=np.empty((n,width));starts=range(0,n,256)
            check({name+'_rows_'+str(i) for i in starts}=={key for key in ref['files'] if key.startswith(name+'_rows_')},
                  'Incomplete physical reference matrix '+name)
            for i in starts:out[i:i+256]=value(name+'_rows_'+str(i),(min(256,n-i),width))
            check(raw(out)==ident[name+'_sha256'],'Different complete '+name+' array')
            bank[name]=out
        W,H0=bank['W'],bank['H0']
        added=np.setdiff1d(np.arange(n),kept);orig=frame['H0'];sc=np.linalg.norm(frame['A'],axis=1)
        check(raw(A)==ident['A_sha256'] and np.array_equal(W[kept,:837],frame['W']) and not W[added,:837].any() and
              np.linalg.norm(H0[np.ix_(kept,kept)]-orig)<=2.e-8*np.linalg.norm(orig) and
              max(np.linalg.norm(A[:,kept]-frame['A'],axis=1)/sc)<2.e-10,'The common physical subspace changed')
        # The signed H0 and W are reused. Two inexpensive physical HVPs check the reconstructed functions.
        hv=fine.hessian_action(np.zeros(n));probes=[]
        for freq in (.619,1.117):
            a0=np.sin(freq*(1+np.arange(n)));a0/=np.linalg.norm(a0)
            expected=hv(a0);err=np.linalg.norm(H0@a0-expected)/np.linalg.norm(expected);probes.append(float(err))
            check(err<2.e-8,'Different natural action on this chart')
        fine._reference=H0
        restore(last);restore('progress.json')
        previous_gradient=None
        if 'latest_accepted_shell_g.npz' in manifest:
            v=raw_arrays(z,run,'latest_accepted_shell_g.npz');md=json.loads(v['metadata'].item())
            if md['state_sha256']==ptr['state_sha256']:
                check(md['x_sha256']==raw(x) and md['d_sha256']==raw(d) and md['operator']==ptr['observed']['operator_identity'] and
                      raw(v['shell_gradient'])==md['raw_sha256'] and v['shell_gradient'].shape==(n,),'Different stored G5 derivative')
                previous_gradient=v['shell_gradient'].copy();restore('latest_accepted_shell_g.npz')
        completed=detail.get('stage')=='stationary field and source axes saved' and detail.get('endpoint','').endswith(ptr['state_sha256']+'.npz')
        if completed:
            check(detail['final']==ptr['observed'] and detail['terminal_arrays']['x_sha256']==raw(x) and
                  detail['terminal_arrays']['d_sha256']==raw(d),'Post-solve summary belongs to another state')
            for record in detail['terminal_arrays']['files'].values():restore(record['path'])
            restore(detail['endpoint'])
    return dict(A=A,W=W,H0=H0,ref=ref,contract=c,pointer=ptr,x=x,d=d,detail=detail,raw_gradient=previous_gradient,
                postprocessing_only=completed,probe_errors=probes)
