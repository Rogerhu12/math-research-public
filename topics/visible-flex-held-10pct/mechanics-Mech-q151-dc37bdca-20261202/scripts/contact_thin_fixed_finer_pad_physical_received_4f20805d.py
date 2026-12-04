"""Register the thin K24/M8 fixed-finger fine-pad equilibrium and its source, torque, and surface checks."""
import argparse
import json
from pathlib import Path
from contact_fixed_sync_source_reception_4f20805d import checked,require,relative_checks,ENERGY,HELD,FACE


def rebuild(root,plan):
    q=plan['anchor'];path=root/q['receipt_path'];run=checked(path,q['receipt_sha256'])
    producer=checked((Path(__file__).resolve().parents[1]/q['producer_plan']),q['producer_plan_sha256'])
    old=producer['anchor'];args=run['job']['args'];outputs=run['outputs']
    def member(name):
        return checked(path.parent/'output'/name,outputs[name]['sha256'])
    s=member('fine_pad_summary.json');p=member('progress.json');initial=member('initial_same_field_pad.json')
    log=member('material_operator_log.json');f=s['final'];head=s['spectrum_head'];owner=s['frame_parent']
    require((run['source_sha'],run['run_id'],run['case'],run['solver_step'])==(q['source_sha'],q['run'],q['case'],'success')
            and args[args.index('--plan')+1]=='{task}/'+q['producer_plan'] and args[args.index('--plan-sha256')+1]==s['plan_sha256']==q['producer_plan_sha256']
            and s['producer_sha256']==run['script_sha256']==q['producer_sha256'] and s['stage']=='complete'
            and s['parent']==p['origin']==old and old['registered_control']['M']==8 and old['registered_control']['K']==24 and old['index']==q['index'] and old['theta_deg']==q['theta_deg'] and old['direction']==q['direction']=='increasing' and (q['h_mm'],q['index'],q['theta_deg']) in ((.2,18,90.),(.4,15,75.)),
            'Different fine-pad producer or actual thin fixed-gap source')
    ep=outputs[s['endpoint']]
    require(s['endpoint']==q['endpoint'] and ep['sha256']==q['endpoint_sha256']==s['last_field']['state_sha256'] and f==p['observed']
            and all(ep['npy_raw_payload_sha256'][k+'.npy']==f[k+'_sha256']==q[k+'_sha256'] for k in ('x','d'))
            and f['finger_travel_mm']==[0.,0.] and f['proper_pose'] and f['constraint_residual']<1.e-7 and f['projected_inf']<=2.e-5,
            'Different physical terminal, force or fixed control')
    require(s['old_spectrum']['dimension']==s['complete_dimension']==head['dimension']==1233 and head==q['declared_spectrum']
            and s['spectrum_sha256']==q['spectrum_sha256']==outputs['current_fixed_spectrum.json']['sha256']
            and s['detailed_sha256']==q['detailed_sha256']==outputs['fine_pad_result.json']['sha256']
            and q['summary_sha256']==outputs['fine_pad_summary.json']['sha256'] and s['material_operator_log_sha256']==outputs['material_operator_log.json']['sha256']
            and any(e['x_sha256']==f['x_sha256'] and e['W_sha256']==owner['W_sha256'] and e['rule']=='g5t512'
                    and e['event']['status']=='complete' for e in log['events']),'Different original complete tangent')
    require((s['original_pad'],s['target_pad'])==([48,1536],[96,3072]) and s['same_field_pad']['sha256']==outputs['initial_same_field_pad.json']['sha256']
            and s['initial']['shell_source_traversals']==0 and s['same_field_pad']['fine_projected_inf']==initial['new_full_projected_inf']
            and owner['summary_sha256']==old['summary_sha256'] and owner['zip_sha256']==old['zip_sha256']
            and all(s['frame'][k]==owner[k+'_sha256'] for k in ('A','W','H0')),'Different finer-pad replay or inherited shell frame')
    for k,n in [('shell_gradient',1239),('contact_gradient',1239),('contact_travel_gradient',2),('fixed_gap_travel',2),('projected_total',1233)]:
        v=s['terminal_arrays'][k];reg=outputs[v['path']]
        require(v['shape']==[n] and v['npz_sha256']==reg['sha256'] and v['raw_sha256']==reg['npy_raw_payload_sha256']['values.npy'],'Different terminal derivative '+k)
    archived=member('current_fixed_spectrum.json')['spectrum'];eigen=archived['sorted_eigenvalues']
    import math
    require(all(archived[k]==v for k,v in head.items()) and len(eigen)==1233
            and all(math.isfinite(x) for x in eigen) and all(a<=b for a,b in zip(eigen,eigen[1:]))
            and eigen[0]==head['active_side_lowest'],'Incomplete actual fixed-pad tangent spectrum')
    qty=tuple(k for k in HELD if k not in ('upper_drive_torque_Nm','lower_drive_torque_Nm'))
    data={k:s[k] for k in ('old','final','original_pad','target_pad','frame_parent','initial','last_field','terminal_arrays','hand',
                             'hand_adjacent','twice_penalty_same_field','timing_seconds','face_comparison_grid','spectrum_head')}
    return dict(schema='q151-thin-fixed-K24-M8-true-finer-pad-reception-v1',source=q,**data,
        adjacent_hand_and_shell=relative_checks(s['quantities_adjacent'],qty),
        source_checks={k:dict(projected_inf=v['projected_inf'],stationary=v['stationary'],measured=relative_checks(v['physics'],qty+FACE)) for k,v in s['source_axes'].items()},
        adjacent_face_values=relative_checks(s['face_adjacent'],ENERGY+FACE),
        face_axes={k:relative_checks(a['items'],ENERGY+FACE) for k,a in s['face_sampling'].items()},
        spectrum_member=outputs['current_fixed_spectrum.json'],complete_eigenvalues_read_in_this_small_reception=True,actual_eigenvalue_count=len(eigen),last_eigenvalue=eigen[-1],
        scope='The signed complete spectrum of this single loaded equilibrium was read. Displacement order and penalty have separate comparisons.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('root','plan','output'):p.add_argument(key,type=Path)
    a=p.parse_args();a.output.write_text(json.dumps(rebuild(a.root,json.loads(a.plan.read_bytes())),indent=2,allow_nan=False)+'\n')
