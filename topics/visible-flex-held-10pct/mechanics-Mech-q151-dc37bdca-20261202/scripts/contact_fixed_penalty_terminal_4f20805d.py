"""Restore one signed fixed-hand K24 equilibrium obtained on 96×3072 pads at penalty 256."""
import json

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw
from contact_source_path_inputs_4f20805d import archive, member, raw_arrays
from contact_source_path_signed_terminal_4f20805d import stability


def measured(q, folder):
    origin = (q['h_mm'], q['index'], q['direction'])
    if origin == (.2, 18, 'increasing'):
        from contact_thin_fixed_fine_pad_terminal_4f20805d import measured as previous_field
        schema, m = 'q151-held-thin-fixed-free-K24-M8-penalty-axis-v1', 8
    elif origin == (.6, 6, 'increasing'):
        from contact_fixed_M28_fine_pad_terminal_4f20805d import measured as previous_field
        schema, m = 'q151-held-fixed-free-H060-out30-K24-M28-penalty-axis-v1', 28
    else:
        raise ValueError('Unregistered physical history')
    path = BASE / q['producer_plan']
    check(digest(path) == q['producer_plan_sha256'], 'Different penalty-axis plan')
    plan = json.loads(path.read_bytes())
    prev = plan['anchor']
    check(digest(previous_field.__code__.co_filename) == plan['loader_sha256'] and
          plan['penalties'] == [128., 256.] and plan['fixed_pad'] == [96, 3072],
          'Different pad model or originating field reader')
    old = previous_field(prev, folder)
    n = old['frame']['W'].shape[0]
    k = n - 6
    check(k == 3 * 24 * (2*m+1) + 15 - 6, 'Different shell size')
    run, pack = archive(q, folder)
    with pack as z:
        s = json.loads(member(z, run, 'penalty_summary.json'))
        detail = json.loads(member(z, run, 'penalty_result.json'))
        h = s['spectrum_head']
        entry = raw_arrays(z, run, q['endpoint'])
        x, d = entry['x'], entry['d']
        md = json.loads(entry['metadata'].item())
        c, obs = md['model_contract'], s['final']
        args = run['job']['args']
        check(s['stage'] == 'complete' and s['schema'] == schema and
              run['outputs']['penalty_summary.json']['sha256'] == q['summary_sha256'] and
              s['detailed_sha256'] == q['detailed_sha256'] == run['outputs']['penalty_result.json']['sha256'] and
              args[args.index('--plan')+1] == '{task}/' + q['producer_plan'] and
              args[args.index('--plan-sha256')+1] == s['plan_sha256'] == q['producer_plan_sha256'] and
              q['producer_sha256'] == c['producer_sha256'] == run['script_sha256'] == s['producer_sha256'],
              'Different penalty-axis producer or summary')
        check(s['parent'] == md['origin'] == prev and c['parent_contract'] == old['contract'] and
              c['source_parent_sha256'] == prev['summary_sha256'] and s['old'] == old['final'] and
              (q['h_mm'], q['index'], q['direction'], q['theta_deg']) ==
              (prev['h_mm'], prev['index'], prev['direction'], prev['theta_deg']) and
              (c['K'], c['M'], c['h_mm'], c['theta_deg'], c['gap'], c['end'], c['contact_radial'],
               c['contact_angular'], c['penalty'], c['finger_stiffness']) ==
              (24, m, q['h_mm'], q['theta_deg'], 'fixed', 'free', 96, 3072, 256., 1.),
              'Different three-dimensional shell, pad or actuator history')
        check(x.shape == (n,) and d.shape == (2,) and np.array_equal(d, np.zeros(2)) and
              q['endpoint'] == s['endpoint'] and
              run['outputs'][q['endpoint']]['sha256'] == q['endpoint_sha256'] == s['last_field']['state_sha256'] and
              raw(x) == q['x_sha256'] == md['x_sha256'] == obs['x_sha256'] and
              raw(d) == q['d_sha256'] == md['d_sha256'] == obs['d_sha256'] and
              md['observed'] == obs == detail['final'] and md['rule'] == c['source_rule'] == 'g5t512' and
              np.array_equal(d, obs['finger_travel_mm']) and obs['proper_pose'] and
              obs['projected_inf'] <= 2e-5 and obs['constraint_residual'] < 1e-7,
              'Different physical terminal field')
        spec = json.loads(member(z, run, 'current_fixed_spectrum.json'))['spectrum']
        values = np.asarray(spec['sorted_eigenvalues'])
        ref = s.get('spectrum_refinement') or s.get('spectrum_switch_refinement')
        check(h == q['declared_spectrum'] and all(spec[key] == value for key,value in h.items()) and
              values.shape == (k,) and h['dimension'] == k == s['complete_dimension'] and np.isfinite(values).all() and
              np.all(np.diff(values) >= 0) and values[0] == h['active_side_lowest'] and
              stability(h, ref) == q['effective_classification'] and
              q['spectrum_sha256'] == s['spectrum_sha256'] == run['outputs']['current_fixed_spectrum.json']['sha256'],
              'Different measured full admissible spectrum')
        frame = {key:old['frame'][key] for key in ('A','W','H0')}
        owner = s['frame_parent']
        check((owner['artifact'], owner['zip_sha256'], owner['summary_sha256'], owner['retained_full_allowed']) ==
              (prev['artifact_id'], prev['zip_sha256'], prev['summary_sha256'], k) and
              all(raw(value) == s['frame'][key] == owner[key+'_sha256'] for key,value in frame.items()) and
              c['A_sha256'] == raw(frame['A']) and c['W_sha256'] == raw(frame['W']), 'Different signed reference frame')
        for key, dim in [('shell_gradient', n), ('contact_gradient', n), ('contact_travel_gradient', 2),
                         ('fixed_gap_travel', 2), ('projected_total', k)]:
            a = s['terminal_arrays'][key]
            value = raw_arrays(z, run, a['path'])['values']
            check(a['shape'] == [dim] and value.shape == (dim,) and raw(value) == a['raw_sha256'] and
                  run['outputs'][a['path']]['sha256'] == a['npz_sha256'], 'Different terminal derivative '+key)
            frame[key] = value
        check(np.array_equal(d, frame['fixed_gap_travel']) and
              np.allclose(frame['W'].T @ (frame['shell_gradient'] + frame['contact_gradient']),
                          frame['projected_total'], rtol=2e-7, atol=2e-9) and
              np.allclose(-frame['contact_travel_gradient'], obs['finger_N'], rtol=2e-7, atol=2e-8),
              'Different terminal force or projected derivative')
        log = json.loads(member(z, run, 'material_operator_log.json'))
        check(s['material_operator_log_sha256'] == run['outputs']['material_operator_log.json']['sha256'] and
              log['implementation_sha256'] == plan['material_moment_sha256'] == old['shoulder_moment_sha256'] and
              any(item['rule']=='g5t512' and item['x_sha256']==raw(x) and
                  item['W_sha256']==c['W_sha256'] and item['event']['status']=='complete' for item in log['events']),
              'Different calibrated fine material operator')
        if 'source_role_replay' in old:
            check(s['source_role_replay'] == old['source_role_replay'], 'Different source-file roles')
        read = dict(fine_envelope={key:v['fine'] for key,v in s['face_adjacent'].items()},
                    face_sampling=s['face_sampling'], peak_coordinates=s['peak_coordinates'],
                    physical_fingers=s['hand'], grid=s['face_comparison_grid'], separate_source_axes=s['source_axes'],
                    x_sha256=raw(x), d_sha256=raw(d), source_equilibrium=obs,
                    signed_physical_read=dict(run=q['run'],summary=q['summary_sha256'],detail=q['detailed_sha256']))
        step = dict(old['control'], penalty=256.)
        return dict(x=x, d=d, frame=frame, final=obs, physics=old['physics'], contract=c, control=step,
                    original_spectrum=h, refinement=ref, spectrum_archive=dict(
                        artifact=q['artifact_id'], member='current_fixed_spectrum.json', sha256=q['spectrum_sha256']),
                    material_assembly='shoulder-moment', shoulder_moment_sha256=log['implementation_sha256'],
                    signed_read=read, face_grid=read['grid'])
