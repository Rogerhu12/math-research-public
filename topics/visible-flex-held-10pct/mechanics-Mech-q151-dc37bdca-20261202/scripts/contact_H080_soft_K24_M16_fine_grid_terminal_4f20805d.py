"""Read the signed H.8 K24/M16 shell and both compliant finger travels on the fine pad grid."""
import json

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_measured_guarded_fine_pad_terminal_4f20805d import measured_fine_pad
from contact_source_path_signed_terminal_4f20805d import stability


def measured_M16(q, folder):
    check(q['kind']=='measured-H080-K24-M16-on-fine-moving-pads','Wrong shell-space source')
    run,pack=archive(q,folder)
    with pack as z:
        s=json.loads(member(z,run,'ritz_summary.json'));detail=json.loads(member(z,run,'ritz_result.json'))
        spec=json.loads(member(z,run,'current_soft_spectrum.json'))['spectrum']
        ep=raw_arrays(z,run,q['endpoint']);x,d=ep['x'],ep['d'];m=json.loads(ep['metadata'].item());c=m['model_contract']
        previous=s['parent'];f=s['final'];refs=s['terminal_arrays'];files=refs['files']
        parent_plan=BASE/q['producer_plan']
        args=run['job']['args']
        check(args[args.index('--plan')+1]=='{task}/'+q['producer_plan'] and digest(parent_plan)==
              q['producer_plan_sha256']==args[args.index('--plan-sha256')+1]==s['plan_sha256']
              and json.loads(parent_plan.read_bytes())['anchor']==previous,'Different measured M12 origin')
        check(q['producer_sha256']==run['script_sha256']==s['producer_sha256']==c['producer_sha256']
              and s['schema']=='q151-loaded-compliant-angular-Ritz-actual-source-v1' and s['stage']=='complete'
              and s['detailed_sha256']==q['detailed_sha256']==run['outputs']['ritz_result.json']['sha256'] and
              q['summary_sha256']==run['outputs']['ritz_summary.json']['sha256'] and s['last_field']['state_sha256']==
              q['endpoint_sha256']==run['outputs'][q['endpoint']]['sha256'] and q['endpoint']==s['endpoint'],
              'Different producer or signed terminal member')
        check(m['origin']==previous and m['rule']==c['source_rule']=='g5t512' and m['observed']==detail['final']==f and
              raw(x)==q['x_sha256']==m['x_sha256']==f['x_sha256']==refs['x_sha256'] and
              raw(d)==q['d_sha256']==m['d_sha256']==f['d_sha256']==refs['d_sha256'] and x.shape==(2391,) and d.shape==(2,)
              and np.array_equal(d,f['finger_travel_mm']) and f['proper_pose'] and f['projected_inf']<=2.e-5 and
              f['constraint_residual']<1.e-7,'Wrong shell, spring state or constraint')
        check((c['h_mm'],c['theta_deg'],previous['index'],previous['direction'])==
              (q['h_mm'],q['theta_deg'],q['index'],q['direction']) and
              (c['K'],c['M'],c['contact_radial'],c['contact_angular'],c['penalty'],c['finger_stiffness'],c['gap'],c['end'])==
              (24,16,96,3072,128.,1.,'compliant','free') and c['source_parent_sha256']==previous['summary_sha256'],
              'Wrong measured physical history')
        head=s['spectrum_head'];v=spec['sorted_eigenvalues']
        check(head==q['declared_spectrum'] and all(spec[k]==w for k,w in head.items()) and head['dimension']==len(v)==2387
              and np.all(np.diff(v)>=0) and np.isfinite(v).all() and v[0]==head['active_side_lowest']
              and s['spectrum_sha256']==q['spectrum_sha256']==run['outputs']['current_soft_spectrum.json']['sha256']
              and stability(head,s.get('spectrum_switch_refinement'))==q['effective_classification'],'Different measured full spectrum')
        def array(key, shape):
            r=files[key];value=raw_arrays(z,run,r['path'])['values']
            check(list(shape)==r['shape'] and value.shape==shape and raw(value)==r['raw_sha256'] and
                  run['outputs'][r['path']]['sha256']==r['npz_sha256'],'Different physical array '+key)
            return value
        frame={k:array(k,dim) for k,dim in [('A',(6,2391)),('shell_gradient',(2391,)),('contact_gradient',(2391,)),
                    ('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(2387,))]}
        for key,width in [('W',2385),('H0',2391)]:
            out=np.empty((2391,width));starts=list(range(0,2391,256))
            check({k for k in files if k.startswith(key+'_rows_')}=={key+'_rows_'+str(i) for i in starts},
                  'Wrong signed natural or allowed-coordinate frame blocks')
            for i in starts:
                out[i:i+256]=array(key+'_rows_'+str(i),(min(2391-i,256),width))
            frame[key]=out
        check(all(raw(frame[k])==s['target_frame_identity'][k+'_sha256'] for k in ('A','W','H0')) and
              raw(frame['W'])==c['W_sha256']==refs['W_sha256'] and raw(frame['H0'])==refs['H0_sha256'] and raw(frame['A'])==c['A_sha256']
              and np.array_equal(frame['spring_gradient'],d),'Wrong shell reference or actual two springs')
        g=np.r_[frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+frame['spring_gradient']]
        check(np.allclose(frame['projected_total'],g,rtol=2.e-7,atol=2.e-9) and
              np.allclose(-frame['contact_travel_gradient'],f['finger_N'],rtol=2.e-7,atol=2.e-8),'Wrong full 2387 force or pad reactions')
        read=dict(fine_envelope={k:v['fine'] for k,v in s['face_adjacent'].items()},face_sampling=s['face_sampling'],
                  peak_coordinates=s['current_peak_coordinates'],physical_fingers=s['current_hand'],grid=s['face_comparison_grid'])
        check(read['grid']==[48,512],'The original M16 field uses the 48 by 512 face rule')
    # This measured ancestor in turn checks the earlier K16 pad quadrature change.
    before=measured_fine_pad(previous,folder)
    check(before['contract']==c['parent_contract'] and before['original_spectrum']==s['old_spectrum'] and
          raw(before['frame']['W'])==s['inclusion']['old_W_sha256'],'Different guarded K24/M12 predecessor')
    return dict(x=x,d=d,final=f,frame=frame,contract=c,original_spectrum=head,physics=before['physics'],signed_read=read,native_outer_band=before['native_outer_band'],full_spectrum=spec,effective_classification=q['effective_classification'])
