"""Read the actual fixed/synchronous 310-degree M16 field and its complete physical frame on the fine pads."""
import argparse
import json
from pathlib import Path

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,raw_arrays,member
from contact_H080_sync_penalty256_terminal_4f20805d import measured_parent as measured_M12
from contact_source_path_signed_terminal_4f20805d import stability


def measured_parent(q,folder):
    previous_file=BASE/q['producer_plan']
    check((q['h_mm'],q['index'],q['direction'],q['theta_deg'])==(.8,82,'decreasing',310.) and
          q['kind']=='measured-H080-fixed-sync-return310-K24-M16-fine-pad-kp256' and digest(previous_file)==q['producer_plan_sha256'],
          'Different synchronous held source point or M12 to M16 production plan')
    previous=json.loads(previous_file.read_bytes())
    check(digest(measured_M12.__code__.co_filename)==previous['loader_sha256'],'Different signed M12 parent reader')
    run,pack=archive(q,folder)
    with pack as z:
        def doc(n):return json.loads(member(z,run,n))
        s=doc('ritz_summary.json');detail=doc('ritz_result.json');p=doc('progress.json');spec=doc('current_fixed_spectrum.json')['spectrum']
        a=raw_arrays(z,run,q['endpoint']);x,d=a['x'],a['d'];m=json.loads(a['metadata'].item())
        c=m['model_contract'];f=m['observed'];t=s['terminal_arrays'];head=s['spectrum_head']
        check(run['script_sha256']==s['producer_sha256']==c['producer_sha256']==q['producer_sha256'] and
              s['stage']==detail['stage']=='complete' and s['plan_sha256']==q['producer_plan_sha256'] and
              s['parent']==m['origin']==p['origin']==previous['anchor'] and
              s['final']==detail['final']==p['observed']==f and c==p['model_contract'] and
              s['old_M']==12 and s['target_M']==16 and s['fixed_K']==24 and
              (s['old_full_allowed'],s['fine_full_allowed'])==(1808,2384) and
              s['detailed_sha256']==run['outputs']['ritz_result.json']['sha256']==q['detailed_sha256'] and
              run['outputs']['ritz_summary.json']['sha256']==q['summary_sha256'] and
              run['outputs']['progress.json']['sha256']==q['progress_sha256'],'Different measured synchronous H.8 source result')
        check(s['endpoint']==q['endpoint'] and s['last_field']['state_sha256']==p['state_sha256']==run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256']
              and x.shape==(2391,) and d.shape==(2,) and raw(x)==f['x_sha256']==m['x_sha256']==t['x_sha256']==q['x_sha256']
              and raw(d)==f['d_sha256']==m['d_sha256']==t['d_sha256']==q['d_sha256'] and np.array_equal(d,np.zeros(2))
              and (c['h_mm'],c['theta_deg'],c['K'],c['M'],c['gap'],c['end'],c['contact_radial'],c['contact_angular'],c['penalty'])==
              (.8,310.,24,16,'fixed','sync',96,3072,256.) and c['source_parent_sha256']==previous['anchor']['summary_sha256']
              and f['proper_pose'] and f['constraint_residual']<1e-7 and f['projected_inf']<=2e-5 and
              c['source_rule']==m['rule']==p['rule']=='g5t512','Different measured displacement, pad travel, pose or contact rule')
        eig=np.asarray(spec['sorted_eigenvalues'])
        check(run['outputs']['current_fixed_spectrum.json']['sha256']==s['spectrum_sha256']==q['spectrum_sha256']
              and head==q['declared_spectrum']=={k:spec[k] for k in head} and eig.shape==(2384,)
              and (np.diff(eig)>=0).all() and eig[0]==head['active_side_lowest'] and
              stability(head,s['spectrum_switch_refinement'])==q['effective_classification'],'Different measured 2384-direction spectrum')
        def arr(k,shape):
            info=t['files'][k];v=raw_arrays(z,run,info['path'])['values']
            check(v.shape==shape and list(shape)==info['shape'] and raw(v)==info['raw_sha256'] and
                  run['outputs'][info['path']]['sha256']==info['npz_sha256'],'Different physical frame or gradient '+k)
            return v
        frame={k:arr(k,dims) for k,dims in [('A',(7,2391)),('shell_gradient',(2391,)),('contact_gradient',(2391,)),
                  ('contact_travel_gradient',(2,)),('fixed_gap_travel',(2,)),('projected_total',(2384,))]}
        for k,width in [('H0',2391),('W',2384)]:
            starts=range(0,2391,256);prefix=k+'_rows_'
            check({v for v in t['files'] if v.startswith(prefix)}=={prefix+str(i) for i in starts},'Different matrix strips '+k)
            full=np.empty((2391,width))
            for i in starts:full[i:i+256]=arr(prefix+str(i),(min(256,2391-i),width))
            frame[k]=full
        check(all(raw(frame[k])==s['target_frame_identity'][k+'_sha256'] for k in ['A','W','H0']) and
              raw(frame['W'])==c['W_sha256']==t['W_sha256'] and raw(frame['H0'])==t['H0_sha256'] and
              raw(frame['A'])==c['A_sha256'] and np.array_equal(frame['fixed_gap_travel'],d),'Different seven-row control or signed frame')
        g=frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']);err=float(np.max(abs(g-frame['projected_total'])))
        check(np.allclose(g,frame['projected_total'],rtol=2e-7,atol=2e-9) and np.isclose(max(abs(g)),f['projected_inf'],rtol=2e-7,atol=2e-9)
              and np.allclose(-frame['contact_travel_gradient'],f['finger_N'],rtol=2e-7,atol=2e-8)
              and np.isclose(f['upper_drive_torque_Nm']+f['lower_drive_torque_Nm'],f['drive_torque_Nm'],atol=2e-12),
              'Different full tangent residual or hand reactions')
        read=dict(grid=s['face_comparison_grid'],fine_envelope={k:v['fine'] for k,v in s['face_adjacent'].items()},
                  peak_coordinates=s['current_peak_coordinates'],face_sampling=s['face_sampling'],physical_fingers=s['current_hand'])
        check(read['grid']==[96,512] and all(v['projected_inf']<=2.e-5 and v['stationary'] for v in s['source_axes'].values())
              and set(s['source_axes'])=={'g3t512','g5t256'},'Different independent shell or peak rules')
    old=measured_M12(previous['anchor'],folder)
    check(old['contract']==c['parent_contract'] and old['spectrum']==s['old_spectrum'] and
          raw(old['frame']['W'])==s['inclusion']['old_W_sha256'] and old['root_contract']['geometry']==run['source_fields_sha256'] and
          np.allclose([old['final']['upper_drive_torque_Nm'],old['final']['lower_drive_torque_Nm']],
                      s['zero_extension_control_torques_Nm']['original_replayed'],atol=2.e-8,rtol=2.e-7),'Different actual M12 predecessor or two-end handoff')
    return dict(x=x,d=d,final=f,frame=frame,contract=c,root_contract=old['root_contract'],physics=old['physics'],parameters=old['parameters'],
           spectrum=head,original_spectrum=head,effective_classification=q['effective_classification'],stability_role='Measured 2384-direction M16 spectrum',
           surface=read['fine_envelope'],surface_axes=read['face_sampling'],peak_coordinates=read['peak_coordinates'],
           hand=read['physical_fingers'],face_grid=tuple(read['grid']),signed_read=read,control=dict(radial=96,angular=3072,penalty=256.,K=24,M=16,held_rows=7),
           full_gradient_replay_inf=err,source=s)


def received(q,folder):
    v=measured_parent(q,folder);s=v['source'];f=s['final'];m=s['current_material_locations']
    quantities=['membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm',
                'lower_drive_torque_Nm','finger_N_0','finger_N_1','C_over_C0','amplitude_ratio']
    return dict(source=q,old_M=s['old_M'],new_M=s['target_M'],fixed_K=s['fixed_K'],return_angle_deg=q['theta_deg'],
                pose_rows=7,actual_travel_mm=v['d'].tolist(),fine_contact=[96,3072,256],rule='g5t512',old_source=s['old_spectrum'],
                initial_added_ginf=s['initial']['new_shell_576_inf'],true_source=f,measured_spectrum=v['spectrum'],
                frame=s['target_frame_identity'],physical_coordinates=list(v['frame']['W'].shape),full_gradient_replay_inf=v['full_gradient_replay_inf'],
                common_source_adjacent={k:s['quantities_adjacent'][k] for k in quantities},common_faces96x512=s['face_adjacent'],
                face_sampling_same_state=s['face_sampling'],independent_source={k:dict(projected_inf=a['projected_inf'],stationary=a['stationary']) for k,a in s['source_axes'].items()},
                controlling_peak_nearest_pressure_midsurface_chord_mm={k:{e:min(m['signed_principal_extrema'][e]['current_midsurface_chord_to_pressure_peak_mm'].values()) for e in labels} for k,labels in m['controlling'].items()},
                wall_seconds=s['timing_s'],new_source_integrals=0,new_equilibria=0)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--archives',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();check(digest(a.plan)==a.plan_sha256,'Different actual M16 registration')
    save(a.out,received(json.loads(a.plan.read_bytes())['anchor'],a.archives))
