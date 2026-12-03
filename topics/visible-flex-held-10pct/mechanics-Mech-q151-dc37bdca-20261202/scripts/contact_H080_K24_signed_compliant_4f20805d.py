"""Restore the measured K24/M8 270-degree compliant branch, both spring coordinates and its actual target chart."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def measured_parent(q,folder):
    run,pack=archive(q,folder)
    with pack as z:
        sm=json.loads(member(z,run,q['summary_member']));detail=json.loads(member(z,run,q['detailed_member']))
        sp=json.loads(member(z,run,q['spectrum_member']))['spectrum']
        arr=raw_arrays(z,run,q['endpoint']);x,d=arr['x'],arr['d'];md=json.loads(arr['metadata'].item())
        model=md['model_contract'];k20=model['parent_contract'];k16=k20['parent_contract'];original=k16['parent_contract'];obs=sm['final']
        check(q['kind']=='H080-compliant-source-K24' and (q['index'],q['theta_deg'],q['direction'])==(54,270,'increasing')
              and md['origin']==sm['parent'] and sm['parent']['kind']=='H080-compliant-source-K20' and
              sm['parent']['target_frame_identity']['W_sha256']==k20['W_sha256'] and
              (k20['K'],k20['M'],k20['source_rule'],k20['producer_sha256'])==(20,8,'g5t512',sm['parent']['worker_sha256'])
              and (k16['K'],k16['M'],k16['h_mm'],k16['gap'],k16['end'])==(16,8,.8,'compliant','free')
              and k20['source_parent_sha256']==q['K16_summary_sha256'] and
              model['source_parent_sha256']==sm['parent']['summary_sha256'] and
              sm['parent']['x_sha256']==q['registered_source_x_sha256'] and original['source']==q['original_source']
              and (original['K'],original['M'],original['h_mm'],original['gap'],original['end'],original['contact'])==
              (12,8,.8,'compliant','free',[48,1536,128.,1.]),'Different signed radial lineage')
        check(sm['stage']=='complete' and (sm['old_K'],sm['target_K'],sm['fixed_M'],sm['old_full_allowed'],sm['fine_full_allowed'])==(20,24,8,1031,1235)
              and (model['K'],model['M'],model['h_mm'],model['theta_deg'],model['gap'],model['end'],model['contact_radial'],
                   model['contact_angular'],model['penalty'],model['finger_stiffness'],model['source_rule'])==
                       (24,8,.8,270.,'compliant','free',48,1536,128.,1.,'g5t512')
              and sm['producer_sha256']==model['producer_sha256']==q['worker_sha256']==run['script_sha256']
              and detail['final']==obs==md['observed'] and md['rule']=='g5t512' and sm['endpoint']==q['endpoint']
              and run['outputs'][q['summary_member']]['sha256']==q['summary_sha256']
              and run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256']==sm['detailed_sha256']
              and run['outputs'][q['spectrum_member']]['sha256']==q['spectrum_sha256']==sm['spectrum_sha256']
              and run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256'],'Different candidate, physics or signed member')
        check(x.shape==(1239,) and d.shape==(2,) and raw(x)==q['x_sha256']==obs['x_sha256']==md['x_sha256']
              and raw(d)==q['d_sha256']==obs['d_sha256']==md['d_sha256'] and np.array_equal(d,obs['finger_travel_mm'])
              and min(d)>0 and obs['projected_inf']<=2.e-5 and obs['proper_pose'] and obs['constraint_residual']<1.e-7,'Wrong physical source field')
        head=sm['spectrum_head']
        check(head==q['declared_source_spectrum'] and all(sp[k]==v for k,v in head.items()) and head['dimension']==1235 and
              head['classification']=='resolved_positive' and head['active_side_lowest']>head['tolerance'],'Different true 1235-dimensional spectrum')
        values=np.asarray(sp['sorted_eigenvalues'])
        check(values.shape==(1235,) and values[0]==head['active_side_lowest'] and np.isfinite(values).all()
              and np.all(np.diff(values)>=0),'Wrong archived K24 spectrum')
        data=sm['terminal_arrays'];refs=data['files']
        check(data['x_sha256']==raw(x) and data['d_sha256']==raw(d) and sm['target_frame_identity']==q['target_frame_identity'],
              'Different terminal source derivative or frame')
        def read(name,shape):
            s=refs[name]
            check(s['path']=='reference_arrays/'+name+'.npz' and run['outputs'][s['path']]['sha256']==s['npz_sha256'],'Unsigned member '+name)
            v=raw_arrays(z,run,s['path'])['values']
            check(v.shape==shape and list(shape)==s['shape'] and raw(v)==s['raw_sha256'],'Different actual array '+name)
            return v
        fs={k:read(k,shape) for k,shape in [('A',(6,1239)),('shell_gradient',(1239,)),('contact_gradient',(1239,)),
                                 ('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(1235,))]}
        for k,width in [('W',1233),('H0',1239)]:
            starts=list(range(0,1239,256));names=[k+'_rows_'+str(j) for j in starts]
            check({n for n in refs if n.startswith(k+'_rows_')}==set(names),'Incomplete signed matrix '+k)
            fs[k]=np.concatenate([read(n,(min(256,1239-j),width)) for j,n in zip(starts,names)])
        check(all(raw(fs[k])==sm['target_frame_identity'][k+'_sha256'] for k in ('A','W','H0'))
              and raw(fs['A'])==model['A_sha256'] and raw(fs['W'])==model['W_sha256']
              and np.array_equal(fs['spring_gradient'],d)
              and np.allclose(np.r_[fs['W'].T@(fs['shell_gradient']+fs['contact_gradient']),fs['contact_travel_gradient']+d],
                              fs['projected_total'],rtol=2.e-8,atol=2.e-9),'Wrong complete K24 plus both springs')
    native,pack=archive(original['source'],folder)
    with pack as z:cycle=json.loads(member(z,native,'cycle.json'))
    check(cycle['model_source_sha256']==original['model'] and native['source_fields_sha256']==original['geometry']
          and cycle['states'][54]['theta_deg']==270.,'Different frozen model')
    return dict(x=x,d=d,final=obs,frame=fs,contract=model,root_model=original,parameters=cycle['parameters'],spectrum=head,
                surface={k:v['fine'] for k,v in sm['face_adjacent'].items()},surface_axes=sm['face_sampling'],
                peak_coordinates=detail['current_peak_coordinates'],hand=detail['current_hand'])
