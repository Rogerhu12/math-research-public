"""Recover an actual finer-pad equilibrium with its own two spring travels and its inherited shell frame."""
import json

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_source_path_signed_terminal_4f20805d import stability
from contact_source_higher_angular_terminal_4f20805d import endpoint as angular_endpoint
from contact_source_path_measured_space_4f20805d import endpoint as radial_endpoint


def measured_fine_pad(anchor, folder):
    """Load the signed 96×3072 equilibrium and 48×1536 reference frame, keeping both operator identities."""
    plan_path=BASE/anchor['producer_plan']
    check(digest(plan_path)==anchor['producer_plan_sha256'],'Different finer-pad producer plan')
    plan=json.loads(plan_path.read_bytes())
    coarse=plan['anchor']
    original=plan['original']
    check((plan['original_pad'],plan['target_pad'])==([48,1536],[96,3072]),'Different contact quadratures')
    native_run,native_zip=archive(original,folder)
    with native_zip as z:
        history=json.loads(member(z,native_run,'cycle.json'))
    if coarse['kind']=='registered-angular-peak':
        loader=angular_endpoint
    else:
        check(coarse['kind']=='registered-radial-peak','Unsupported registered source')
        loader=radial_endpoint
    check(digest(loader.__code__.co_filename)==plan['loader_sha256'],'Different parent chart loader')
    previous=loader(coarse,history,dict(source=original),folder)
    run,pack=archive(anchor,folder)
    with pack as z:
        args=run['job']['args']
        check(run['script_sha256']==anchor['producer_sha256'] and
              args[args.index('--plan-sha256')+1]==anchor['producer_plan_sha256'] and
              args[args.index('--plan')+1]=='{task}/'+anchor['producer_plan'],'Wrong producing script or plan')
        summary=json.loads(member(z,run,'fine_pad_summary.json'))
        detail=json.loads(member(z,run,'fine_pad_result.json'))
        check(summary['stage']==detail['stage']=='complete' and summary['parent']==coarse and
              summary['producer_sha256']==run['script_sha256'] and
              run['outputs']['fine_pad_summary.json']['sha256']==anchor['summary_sha256'] and
              run['outputs']['fine_pad_result.json']['sha256']==summary['detailed_sha256']==anchor['detailed_sha256'] and
              summary['old']==previous['final'] and summary['old_spectrum']==previous['original_spectrum'],
              'Inconsistent finer-pad result or old source parent')
        replay=summary['pad_gradient_replay']
        check(replay['failed']==[] and replay['registered_sha256']==run['outputs']['pad_replay_components.json']['sha256'],
              'Parent contact reproduction did not pass')
        replay_data=json.loads(member(z,run,'pad_replay_components.json'))
        check(replay_data['failed']==[] and replay_data['original_pad_read_sha256']==plan['pad_same_field_sha256']
              and set(replay_data['raw_checks'])=={'contact_shell','contact_travel','full_projected','centers','reference_weight_hashes'}
              and all(v['matches'] for v in replay_data['raw_checks'].values()),'Different actual finer-pad replay')
        stop=summary['endpoint'];ep=raw_arrays(z,run,stop)
        x,d=ep['x'],ep['d'];meta=json.loads(ep['metadata'].item());model=meta['model_contract']
        final=summary['final'];W=previous['frame']['W'];n=previous['x'].size;allowed=W.shape[1]+2
        check(meta['origin']==coarse and model['parent_contract']==previous['contract'] and model['axis']=='finger-pad quadrature' and
              model['source_parent_sha256']==coarse['summary_sha256'] and model['producer_sha256']==run['script_sha256'] and
              (model['K'],model['M'],model['source_rule'],model['gap'],model['end'],model['finger_stiffness'])==
              (coarse['registered_control']['K'],coarse['registered_control']['M'],'g5t512','compliant','free',1.) and
              [model['contact_radial'],model['contact_angular']]==plan['target_pad'] and model['penalty']==coarse['registered_control']['penalty']
              and model['theta_deg']==coarse['theta_deg'] and model['h_mm']==coarse['h_mm'],
              'Different physical control, shell, pad or spring operator')
        check(x.shape==(n,) and d.shape==(2,) and meta['rule']=='g5t512' and meta['observed']==detail['final']==final
              and raw(x)==meta['x_sha256']==final['x_sha256']==anchor['x_sha256']
              and raw(d)==meta['d_sha256']==final['d_sha256']==anchor['d_sha256'] and np.array_equal(d,final['finger_travel_mm'])
              and stop==anchor['endpoint'] and run['outputs'][stop]['sha256']==anchor['endpoint_sha256']==summary['last_field']['state_sha256']
              and final['proper_pose'] and final['constraint_residual']<1.e-7 and final['projected_inf']<=2.e-5,
              'Different terminal shell field, travel or stationarity')
        check(anchor['index']==coarse['index'] and anchor['direction']==coarse['direction'] and
              (anchor['h_mm'],anchor['theta_deg'])==(model['h_mm'],model['theta_deg']),
              'Different original history')
        frame={key:previous['frame'][key] for key in ('A','W','H0')}
        origin=summary['frame_parent']
        check((origin['artifact'],origin['zip_sha256'],origin['summary_sha256'],origin['retained_full_allowed'])==
              (coarse['artifact_id'],coarse['zip_sha256'],coarse['summary_sha256'],allowed)
              and all(origin[key+'_sha256']==raw(v)==summary['frame'][key] for key,v in frame.items())
              and model['A_sha256']==raw(frame['A']) and model['W_sha256']==raw(W),
              'Finer-pad equilibrium has a different displacement frame')
        for key,dims in [('shell_gradient',(n,)),('contact_gradient',(n,)),('contact_travel_gradient',(2,)),
                         ('spring_gradient',(2,)),('projected_total',(allowed,))]:
            spec=summary['terminal_arrays'][key];name=spec['path']
            values=raw_arrays(z,run,name)['values']
            check(name=='reference_arrays/'+key+'.npz' and run['outputs'][name]['sha256']==spec['npz_sha256']
                  and values.shape==dims and list(dims)==spec['shape'] and raw(values)==spec['raw_sha256'],
                  'Wrong current gradient array '+key)
            frame[key]=values
        force=np.r_[W.T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+d]
        check(np.array_equal(frame['spring_gradient'],d) and
              np.allclose(force,frame['projected_total'],rtol=2.e-7,atol=2.e-9) and
              np.isclose(np.max(abs(force)),final['projected_inf'],rtol=2.e-7,atol=2.e-9),
              'Signed fine-pad full gradient differs')
        spec_name='current_soft_spectrum.json';spec=json.loads(member(z,run,spec_name))['spectrum']
        h=summary['spectrum_head'];values=np.asarray(spec['sorted_eigenvalues'])
        check(h==anchor['declared_spectrum'] and run['outputs'][spec_name]['sha256']==anchor['spectrum_sha256']==summary['spectrum_sha256'] and
              all(spec[k]==v for k,v in h.items()) and h['dimension']==allowed==values.size and
              np.isfinite(values).all() and np.all(np.diff(values)>=0) and values[0]==h['active_side_lowest'],
              'Current full spectrum differs')
        moment_name='shoulder_moment_actual.json';moment=json.loads(member(z,run,moment_name))
        check(moment['x_sha256']==raw(x) and moment['W_sha256']==raw(W) and moment['source_rule']=='g5t512'
              and moment['implementation_sha256']==plan['material_moment_sha256']
              and run['outputs'][moment_name]['sha256']==summary['shoulder_moment_actual_sha256'],
              'Terminal material-tangent owner differs')
        label=stability(h,summary.get('spectrum_refinement'))
        check(label==anchor['effective_classification'],'Different stability role given to the current state')
        contact=previous['control'].copy()
        contact.update(radial=model['contact_radial'],angular=model['contact_angular'])
        face=dict(fine_envelope={k:v['fine'] for k,v in summary['face_adjacent'].items()},
                  face_sampling=summary['face_sampling'],peak_coordinates=summary['peak_coordinates'],
                  physical_fingers=summary['hand'],grid=[48,512],separate_source_axes=summary['source_axes'],
                  x_sha256=raw(x),d_sha256=raw(d),source_equilibrium=final)
        return dict(x=x,d=d,final=final,control=contact,contract=model,frame=frame,physics=previous['physics'],
                    original_spectrum=h,effective_classification=label,refinement=summary.get('spectrum_refinement'),
                    face_grid=[48,512],signed_read=face,actual_pad_comparison=summary['quantities_adjacent'],
                    spectrum_archive=dict(member=spec_name,sha256=summary['spectrum_sha256'],actual_eigenvalue_count=allowed))
