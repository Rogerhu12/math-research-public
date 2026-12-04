"""Load the actual returning 310 degree equilibrium, original seven held rows and signed derivatives."""
import json
from pathlib import Path
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_measured_finer_pad_field_4f20805d import load_field


def measured(reg,folder):
    plan_file=BASE/reg['producer_plan']
    check(digest(plan_file)==reg['producer_plan_sha256'],'Wrong prior fine-pad plan')
    plan=json.loads(plan_file.read_bytes())
    rr,pack=archive(reg,folder)
    with pack as z:
        s=json.loads(member(z,rr,'finer_pad_summary.json'));ptr=json.loads(member(z,rr,'progress.json'))
        sp=json.loads(member(z,rr,'finer_pad_spectrum.json'))['spectrum'];v=raw_arrays(z,rr,reg['endpoint'])
        x,d=v['x'],v['d'];m=json.loads(v['metadata'].item());c=m['model_contract'];f=s['final']
        check(rr['script_sha256']==s['producer_sha256']==reg['producer_sha256']==c['producer_sha256'] and
              s['stage']=='complete' and s['space']==plan['space']=='K24_M12_F15_sync' and s['coordinates']==[1815,1808,0] and
              s['plan_sha256']==reg['producer_plan_sha256'] and s['parent']==m['origin']==ptr['origin']==plan['anchor']
              and s['frame_parent']['anchor']==s['parent'] and f==m['observed']==ptr['observed'] and c==ptr['model_contract']
              and ptr['state_sha256']==reg['endpoint_sha256']==rr['outputs'][reg['endpoint']]['sha256'] and
              s['endpoint']==ptr['file']==reg['endpoint'] and s['source']==m['rule']=='g5t512' and
              x.shape==(1815,) and d.shape==(2,) and raw(x)==f['x_sha256']==reg['x_sha256']==ptr['x_sha256']
              and raw(d)==f['d_sha256']==reg['d_sha256']==ptr['d_sha256'] and np.array_equal(d,np.zeros(2))
              and c['fixture']==['fixed','sync'] and c['fine_pad']==[96,3072,128.,1.],
              'Different actual fixed/synchronous endpoint')
        for name,key in [('finer_pad_summary.json','summary_sha256'),('finer_pad_spectrum.json','spectrum_sha256'),('progress.json','progress_sha256')]:
            check(rr['outputs'][name]['sha256']==reg[key],'Different original member '+name)
        lam=np.asarray(sp['sorted_eigenvalues']);test=s['same_field_doubled_penalty']
        check(sp['dimension']==len(lam)==1808 and np.all(np.diff(lam)>=0) and lam[0]==sp['active_side_lowest'] and
              s['spectrum_head']==reg['spectrum'] and all(sp[k]==v for k,v in reg['spectrum'].items()) and
              f['projected_inf']<=2.e-5 and f['proper_pose'] and test['projected_inf']==reg['measured_kp256_inf'] and test['penalty']==256.,
              'Different measured stability or doubled pad derivative')
        vec={}
        for name,n in [('shell_gradient',1815),('contact_gradient',1815),('contact_travel_gradient',2),('projected_total',1808),('fixed_gap_travel',2)]:
            info=s['terminal_arrays'][name];a=raw_arrays(z,rr,info['path'])['values']
            check(a.shape==(n,) and raw(a)==info['raw_sha256'] and rr['outputs'][info['path']]['sha256']==info['npz_sha256'],'Different actual '+name)
            vec[name]=a
    old,anchor,root,prior,physical,old_x,old_d,frame,_,_=load_field(plan,folder)
    check(c['parent_contract']==prior and s['prior_actual']==old['final'] and
          s['frame_parent']['raw_A']==c['A']==raw(frame['A']) and s['frame_parent']['raw_W']==c['W']==raw(frame['W']) and
          s['frame_parent']['raw_H0']==c['H0']==raw(frame['H0']) and c['x']==raw(old_x) and c['d']==raw(old_d) and
          c['parent_result']==anchor['summary_sha256'],'Wrong inherited seven-row pose and natural frame')
    frame.update(vec);W=frame['W'];gs,gc=vec['shell_gradient'],vec['contact_gradient']
    check(np.array_equal(vec['fixed_gap_travel'],d) and np.allclose(W.T@(gs+gc),vec['projected_total'],rtol=2.e-7,atol=2.e-9) and
          np.isclose(np.max(abs(W.T@(gs+2*gc))),test['projected_inf'],rtol=2.e-7,atol=2.e-9),'Different full actual forces')
    return dict(x=x,d=d,frame=frame,final=f,contract=c,physics=dict(root,parameters=physical),original_spectrum=s['spectrum_head'],
                control=dict(radial=96,angular=3072,penalty=128.,K=24,M=12),penalty_test=dict(penalty=256.,full_projected_inf=test['projected_inf']),
                signed_read=dict(fine_envelope={k:v['fine'] for k,v in s['face_adjacent'].items()},face_sampling=s['face_sampling'],peak_coordinates=s['peak_coordinates'],grid=s['common_face_grid']))
