"""Recover the measured direct-phase K16 state with its two physical finger travels at the 96 by 3072 pad rule."""
import argparse
import json
from pathlib import Path

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_measured_finer_pad_field_4f20805d import load_field
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def measured_parent(q,folder):
    old_file=BASE/q['producer_plan']
    check(digest(old_file)==q['producer_plan_sha256'],'Wrong actual finer-pad plan')
    old_plan=json.loads(old_file.read_bytes())
    source,old,root,old_contract,physical,x0,d0,frame,_,_=load_field(old_plan,folder)
    check((q['h_mm'],q['index'],q['direction'],q['theta_deg'])==(.2,59,'increasing',295.)
          and all(q[k]==old[k] for k in ('h_mm','index','direction','theta_deg'))
          and old_plan['coordinates']==[843,837,2] and old_plan['space']=='K16_M8_direct_midpoints',
          'Wrong measured field or direct-phase coordinates')
    run,pack=archive(q,folder)
    with pack as z:
        s=json.loads(member(z,run,'finer_pad_summary.json'));ptr=json.loads(member(z,run,'progress.json'))
        sp=json.loads(member(z,run,'finer_pad_spectrum.json'))['spectrum']
        names={'summary_sha256':'finer_pad_summary.json','spectrum_sha256':'finer_pad_spectrum.json','progress_sha256':'progress.json'}
        check(all(run['outputs'][f]['sha256']==q[k] for k,f in names.items()) and
              s['producer_sha256']==run['script_sha256']==q['producer_sha256'] and s['plan_sha256']==digest(old_file) and
              s['stage']=='complete' and s['parent']==s['frame_parent']['anchor']==ptr['origin']==old and
              s['old_pad']==[48,1536] and s['new_pad']==[96,3072] and s['coordinates']==[843,837,2] and s['kp']==128.
              and s['prior_actual']==source['final'] and s['space']==old_plan['space'],'Wrong measured field ancestry')
        f=s['final'];cf=ptr['model_contract'];ep=raw_arrays(z,run,q['endpoint'])
        x,d=ep['x'],ep['d'];meta=json.loads(ep['metadata'].item())
        check(cf['parent_contract']==old_contract and cf['x']==raw(x0) and cf['d']==raw(d0)
              and cf['G5_shell_gradient']==raw(frame['shell_gradient']) and cf['parent_result']==old['summary_sha256']
              and cf['fine_pad']==[96,3072,128.,1.] and cf['fixture']==['compliant','free']
              and all(raw(frame[k])==s['frame_parent']['raw_'+k]==cf[k] for k in ('A','W','H0')),'Wrong inherited control/stiffness')
        check(s['endpoint']==ptr['file']==q['endpoint'] and ptr['state_sha256']==q['endpoint_sha256']==run['outputs'][q['endpoint']]['sha256']
              and cf==meta['model_contract'] and meta['origin']==old and ptr['observed']==meta['observed']==f and
              ptr['rule']==s['source']==meta['rule']==f['source_rule']=='g5t512' and x.shape==(843,) and d.shape==(2,)
              and raw(x)==q['x_sha256']==f['x_sha256']==ptr['x_sha256'] and raw(d)==q['d_sha256']==f['d_sha256']==ptr['d_sha256']
              and np.array_equal(d,f['finger_travel_mm']) and f['proper_pose'] and f['projected_inf']<=2e-5,
              'Different fine-pad equilibrium or endpoint')
        for k,sz in [('shell_gradient',843),('contact_gradient',843),('contact_travel_gradient',2),('spring_gradient',2),('projected_total',839)]:
            a=s['terminal_arrays'][k];v=raw_arrays(z,run,a['path'])['values']
            check(v.shape==(sz,) and raw(v)==a['raw_sha256'] and run['outputs'][a['path']]['sha256']==a['npz_sha256'],
                  'Wrong measured fine-pad derivative '+k)
            frame[k]=v
        replay=np.r_[frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+frame['spring_gradient']]
        err=float(max(abs(replay-frame['projected_total'])))
        check(np.array_equal(frame['spring_gradient'],d) and err<2e-8 and abs(max(abs(replay))-f['projected_inf'])<2e-8,
              'Complete G5 loaded-shell and spring residual failed replay')
        check(q['spectrum_head']==s['spectrum_head'] and all(sp[k]==v for k,v in s['spectrum_head'].items())
              and len(sp['sorted_eigenvalues'])==sp['dimension']==839 and sp['sorted_eigenvalues'][0]==sp['active_side_lowest']
              and np.all(np.diff(sp['sorted_eigenvalues'])>=0) and sp['classification']=='resolved_positive'
              and abs(sp['projected_inf']-f['projected_inf'])<2.e-8 and sp['projected_inf']<=2.e-5 and s['spectrum_sha256']==q['spectrum_sha256']
              and all(n['stationary'] for n in s['source_axes'].values()) and s['common_face_grid']==[48,512],
              'Wrong terminal spectrum, independent source or face sampling')
    return dict(source=source,old_plan=old_plan,x=x,d=d,frame=frame,contract=cf,root=root,parameters=physical,
                final=f,spectrum=s['spectrum_head'],hand=s['hand'],surface={k:v['fine'] for k,v in s['face_adjacent'].items()},
                surface_axes=s['face_sampling'],peak_coordinates=s['peak_coordinates'],replay_error=err,summary=s)


def receive(q,folder):
    s=measured_parent(q,folder);m=s['summary']
    return dict(registered_parent=q,native_frame=m['frame_parent'],coordinates=m['coordinates'],spectrum=s['spectrum'],
                projected_gradient_replay_error=s['replay_error'],parent_pad=m['old_pad'],current_pad=m['new_pad'],
                signed_source_axes=m['source_axes'],common_face_grid=m['common_face_grid'],final=s['final'],
                face_adjacent=m['face_adjacent'],quantities_adjacent=m['quantities_adjacent'],hand_adjacent=m['hand_adjacent'],
                doubled_penalty_same_field=m['same_field_doubled_penalty'],
                scope='One actual compliant/free outgoing 295-degree equilibrium at 0.2 mm; compare two pad integration rules in the same K16/M8 space with twelve appended material directions.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('anchor','archives','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();save(a.out,receive(json.loads(a.anchor.read_bytes()),a.archives))
