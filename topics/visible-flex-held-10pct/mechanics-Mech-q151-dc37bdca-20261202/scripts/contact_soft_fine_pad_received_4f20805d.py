"""Register an actual fixed-space moving-pad correction, its two spring travels and its measured spectrum."""
import argparse
from pathlib import Path
import json
import math

from contact_fixed_sync_source_reception_4f20805d import checked, require, relative_checks, ENERGY, HELD, FACE


def rebuild(root,plan):
    parent=plan['anchor'];path=root/parent['receipt_path'];r=checked(path,parent['receipt_sha256'])
    inputs=checked(root/parent['producer_plan'],parent['producer_plan_sha256']);args=r['job']['args'];old=inputs['anchor']
    require(r['source_sha']==parent['source_sha'] and r['run_id']==parent['run'] and r['case']==parent['case'] and
            args[args.index('--plan')+1]=='{task}/'+parent['producer_plan'] and args[args.index('--plan-sha256')+1]==parent['producer_plan_sha256']
            and r['solver_step']=='success' and r['script_sha256']==parent['producer_sha256'],'Wrong moving-pad job')
    def member(name):
        return checked(path.parent/'output'/name,r['outputs'][name]['sha256'])
    s=member('fine_pad_summary.json');p=member('progress.json');replay=member('pad_replay_components.json')
    sp=member('current_soft_spectrum.json')['spectrum'];moment=member('shoulder_moment_actual.json')
    old_dim=plan['old_full_allowed'];n=old_dim+4;f=s['final'];head=s['spectrum_head'];t=s['terminal_arrays'];ref=s['frame_parent']
    require(s['stage']=='complete' and s['parent']==old and s['producer_sha256']==parent['producer_sha256'] and
            s['plan_sha256']==parent['producer_plan_sha256'] and parent['summary_sha256']==r['outputs']['fine_pad_summary.json']['sha256']
            and parent['detailed_sha256']==s['detailed_sha256']==r['outputs']['fine_pad_result.json']['sha256']
            and parent['spectrum_sha256']==s['spectrum_sha256']==r['outputs']['current_soft_spectrum.json']['sha256']
            and parent['declared_spectrum']==head and f==p['observed'] and s['complete_dimension']==old_dim
            and old_dim in (827,1811),'Different state or complete spectrum dimensions')
    require(s['original_pad']==inputs['original_pad']==[48,1536] and s['target_pad']==inputs['target_pad']==[96,3072] and
            ref['retained_full_allowed']==old_dim and ref['summary_sha256']==old['summary_sha256'] and
            ref['artifact']==old['artifact_id'] and ref['zip_sha256']==old['zip_sha256']
            and all(ref[k+'_sha256']==s['frame'][k] for k in ('W','A','H0')),'Different pad pair or inherited frame')
    state=s['last_field'];ep=r['outputs'][s['endpoint']]
    require(s['endpoint']==parent['endpoint'] and ep['sha256']==parent['endpoint_sha256']==state['state_sha256'] and
            state['rule']==p['rule']==f['source_rule']=='g5t512' and
            all(p[k+'_sha256']==ep['npy_raw_payload_sha256'][k+'.npy']==parent[k+'_sha256']==f[k+'_sha256'] for k in ('x','d')),
            'Wrong measured terminal and travel')
    for k,shape in [('shell_gradient',[n]),('contact_gradient',[n]),('contact_travel_gradient',[2]),('spring_gradient',[2]),('projected_total',[old_dim])]:
        item=t[k];reg=r['outputs'][item['path']]
        require(item['path']=='reference_arrays/'+k+'.npz' and item['shape']==shape and
                reg['sha256']==item['npz_sha256'] and reg['npy_raw_payload_sha256']['values.npy']==item['raw_sha256'],
                'Wrong archived terminal derivative '+k)
    require(replay['failed']==s['pad_gradient_replay']['failed']==[] and
            set(replay['raw_checks'])=={'contact_shell','contact_travel','full_projected','centers','reference_weight_hashes'} and
            all(v['matches'] for v in replay['raw_checks'].values()) and s['pad_gradient_replay']['registered_sha256']==r['outputs']['pad_replay_components.json']['sha256']
            and replay['original_pad_read_sha256']==inputs['pad_same_field_sha256'],'Different registered fine-pad replay')
    ev=sp['sorted_eigenvalues']
    require(all(head[k]==sp[k] for k in head) and ev==sorted(ev) and all(map(math.isfinite,ev)) and
            len(ev)==head['dimension']==old_dim and ev[0]==head['active_side_lowest'] and
            moment['x_sha256']==f['x_sha256'] and moment['W_sha256']==ref['W_sha256'] and
            moment['source_rule']=='g5t512' and moment['implementation_sha256']==inputs['material_moment_sha256'] and
            s['shoulder_moment_actual_sha256']==r['outputs']['shoulder_moment_actual.json']['sha256'],
            'Wrong terminal material tangent or spectrum')
    hold=tuple(k for k in HELD if k not in ('upper_drive_torque_Nm','lower_drive_torque_Nm'))+('finger_J','plus_travel_mm','minus_travel_mm')
    # The separately signed readback reports the loaded actuator torque and both spring displacements.
    require(s['initial']['shell_source_traversals']==0 and len(f['finger_travel_mm'])==len(s['spring_force_balance_N'])==2,
            'Missing current moving-finger controls')
    axes={k:dict(projected_inf=v['projected_inf'],stationary=v['stationary'],comparisons=relative_checks(v['physics'],hold+FACE))
          for k,v in s['source_axes'].items()}
    require(set(axes)=={'g3t512','g5t256'},'Missing independent source read')
    return dict(schema='q151-actual-moving-pad-quadrature-source-receipt-v1',source=parent,old_rule=s['original_pad'],new_rule=s['target_pad'],
            old=s['old'],final=f,original_spectrum=s['old_spectrum'],replay_summary=s['pad_gradient_replay'],initial=s['initial'],terminal=s['last_field'],
            references=ref,full_gradient_arrays=t,source_axes=axes,adjacent_hand_shell_and_travel=relative_checks(s['quantities_adjacent'],hold),
            matched_surface=relative_checks(s['face_adjacent'],ENERGY+FACE),matched_pad_observables=s['hand_adjacent'],
            same_field_peak_grid={k:relative_checks(v['items'],ENERGY+FACE) for k,v in s['face_sampling'].items()},
            finger_and_shape_read=s['hand'],spring_residual=s['spring_force_balance_N'],twice_penalty_same_field=s['twice_penalty_same_field'],
            actual_full_spectrum=dict(head=head,eigenvalue_count=len(ev),last_eigenvalue=ev[-1],
              refinement=s.get('spectrum_refinement'),source_sha256=s['spectrum_sha256']),timing_seconds=s['timing_seconds'],
            scope='Single matched field pair on the stated shell space and physical contact penalty. The reported force and the two spring travels come from the two-finger equilibrium. Relative differences use the fine reading; the absolute difference is also retained for nearly zero actuator torques.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('plan',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();a.out.write_text(json.dumps(rebuild(a.root,json.loads(a.plan.read_bytes())),indent=2,allow_nan=False)+'\n')
