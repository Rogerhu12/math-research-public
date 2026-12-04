"""Read the actual K24/M28 finer-pad equilibrium, its intact field frame and separately archived final derivatives."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_H060_30_M28_fixed_fine_pad_4f20805d import parent as old_parent
from contact_source_path_signed_terminal_4f20805d import stability


def measured(q,folder):
    path=BASE/q['producer_plan'];check(digest(path)==q['producer_plan_sha256'],'Different original finer-pad plan')
    plan=json.loads(path.read_bytes());old=old_parent(plan,folder)
    run,pack=archive(q,folder)
    with pack as z:
        sm=json.loads(member(z,run,'fine_pad_summary.json'));detail=json.loads(member(z,run,'fine_pad_result.json'))
        state=raw_arrays(z,run,q['endpoint']);x,d=state['x'],state['d'];md=json.loads(state['metadata'].item())
        final=sm['final'];contract=md['model_contract'];previous=plan['anchor'];head=sm['spectrum_head']
        check(run['job']['args'][run['job']['args'].index('--plan')+1]=='{task}/'+q['producer_plan'] and
              run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==sm['plan_sha256']==q['producer_plan_sha256'] and
              sm['schema']=='q151-held-fixed-free-H060-out30-K24-M28-finer-pads-v1' and sm['stage']=='complete' and
              sm['parent']==md['origin']==previous and old['contract']==contract['parent_contract'] and
              old['final']==sm['old'] and sm['source_role_replay']==old['source_role_replay'] and
              q['producer_sha256']==run['script_sha256']==sm['producer_sha256']==contract['producer_sha256'] and
              run['outputs']['fine_pad_summary.json']['sha256']==q['summary_sha256'] and
              run['outputs']['fine_pad_result.json']['sha256']==sm['detailed_sha256']==q['detailed_sha256'],
              'Different fine-pad source or six coefficient / two auxiliary role provenance')
        check(md['rule']==contract['source_rule']=='g5t512' and contract['source_parent_sha256']==previous['summary_sha256']
              and (contract['K'],contract['M'],contract['h_mm'],contract['theta_deg'],contract['gap'],contract['end'])==
                  (24,28,.6,previous['theta_deg'],'fixed','free') and
              (contract['contact_radial'],contract['contact_angular'],contract['penalty'])==(96,3072,128.) and
              q['index']==previous['index']==6 and q['direction']==previous['direction']=='increasing' and
              q['theta_deg']==previous['theta_deg'] and np.isclose(q['theta_deg'],30.,rtol=0,atol=1.e-12) and
              q['endpoint']==sm['endpoint'] and q['endpoint_sha256']==sm['last_field']['state_sha256']==run['outputs'][q['endpoint']]['sha256'] and
              raw(x)==q['x_sha256']==md['x_sha256']==final['x_sha256'] and
              raw(d)==q['d_sha256']==md['d_sha256']==final['d_sha256'] and final==md['observed']==detail['final'] and
              x.shape==(4119,) and np.array_equal(d,np.zeros(2)) and final['proper_pose'] and final['projected_inf']<=2.e-5 and
              final['constraint_residual']<1.e-7,'Different measured terminal or actual physical control')
        spec=json.loads(member(z,run,'current_fixed_spectrum.json'))['spectrum'];v=np.asarray(spec['sorted_eigenvalues'])
        check(head==q['declared_spectrum'] and all(spec[k]==w for k,w in head.items()) and head['dimension']==4113 and
              v.shape==(4113,) and np.isfinite(v).all() and np.all(np.diff(v)>=0) and v[0]==head['active_side_lowest'] and
              stability(head,sm.get('spectrum_refinement'))==q['effective_classification'] and
              run['outputs']['current_fixed_spectrum.json']['sha256']==sm['spectrum_sha256']==q['spectrum_sha256'],'Different full spectrum')
        fr={k:old['frame'][k] for k in ('A','W','H0')};owner=sm['frame_parent']
        check((owner['artifact'],owner['zip_sha256'],owner['summary_sha256'],owner['retained_full_allowed'])==
              (previous['artifact_id'],previous['zip_sha256'],previous['summary_sha256'],4113) and
              all(sm['frame'][k]==raw(fr[k])==owner[k+'_sha256'] for k in fr) and
              contract['A_sha256']==raw(fr['A']) and contract['W_sha256']==raw(fr['W']),'Different original chart')
        for k,n in [('shell_gradient',4119),('contact_gradient',4119),('contact_travel_gradient',2),('fixed_gap_travel',2),('projected_total',4113)]:
            ref=sm['terminal_arrays'][k];value=raw_arrays(z,run,ref['path'])['values']
            check(value.shape==(n,) and ref['shape']==[n] and ref['raw_sha256']==raw(value) and
                  run['outputs'][ref['path']]['sha256']==ref['npz_sha256'],'Different actual derivative '+k);fr[k]=value
        check(np.array_equal(fr['fixed_gap_travel'],d) and np.allclose(fr['W'].T@(fr['shell_gradient']+fr['contact_gradient']),
              fr['projected_total'],rtol=2.e-7,atol=2.e-9) and np.allclose(-fr['contact_travel_gradient'],final['finger_N'],rtol=2.e-7,atol=2.e-8),
              'Different fixed-finger reaction or projected derivative')
        log=json.loads(member(z,run,'material_operator_log.json'))
        check(run['outputs']['material_operator_log.json']['sha256']==sm['material_operator_log_sha256'] and
              log['implementation_sha256']==plan['material_moment_sha256'] and
              any(e['x_sha256']==raw(x) and e['W_sha256']==raw(fr['W']) and e['rule']=='g5t512' and
                  e['event']['status']=='complete' for e in log['events']),'Different actual source material operator')
        read=dict(fine_envelope={k:a['fine'] for k,a in sm['face_adjacent'].items()},face_sampling=sm['face_sampling'],
                  peak_coordinates=sm['peak_coordinates'],grid=sm['face_comparison_grid'],physical_fingers=sm['hand'])
        step=dict(old['control'],radial=96,angular=3072)
        return dict(x=x,d=d,frame=fr,final=final,physics=old['physics'],contract=contract,control=step,original_spectrum=head,
                    material_assembly='shoulder-moment',shoulder_moment_sha256=log['implementation_sha256'],
                    source_role_replay=sm['source_role_replay'],signed_read=read,penalty_test=sm['twice_penalty_same_field'])
