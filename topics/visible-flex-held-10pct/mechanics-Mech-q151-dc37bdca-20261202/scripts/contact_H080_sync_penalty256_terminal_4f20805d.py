"""Read the actual fixed/synchronous M12 return-310 state at kp=256.

The seven control rows, H0 and W are inherited from their signed M12 source.
Only archived arrays and complete spectra are read; no shell is constructed.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw, save
from contact_source_path_inputs_4f20805d import archive, member, raw_arrays
from contact_H080_fixed_sync_measured_fine_pad_parent_4f20805d import measured as fine_pad_parent
from contact_source_path_signed_terminal_4f20805d import stability


def measured_parent(q, folder):
    check(q['kind'] == 'measured-H080-fixed-sync-return310-K24-M12-fine-pad-kp256' and
          (q['h_mm'], q['index'], q['direction'], q['theta_deg']) == (.8, 82, 'decreasing', 310.),
          'Different registered physical control and actual return history')
    plan_file = BASE / q['producer_plan']
    check(digest(plan_file) == q['producer_plan_sha256'], 'Different actual penalty producer parameters')
    plan = json.loads(plan_file.read_bytes())
    check(digest(fine_pad_parent.__code__.co_filename) == plan['loader_sha256'] and
          plan['fixed_pad'] == [96, 3072] and plan['penalties'] == [128., 256.],
          'Different unchanged fine contact grid or inherited frame reader')
    run, pack = archive(q, folder)
    with pack as z:
        s = json.loads(member(z, run, 'penalty_summary.json'))
        detail = json.loads(member(z, run, 'penalty_result.json'))
        ptr = json.loads(member(z, run, 'progress.json'))
        spec = json.loads(member(z, run, 'current_fixed_spectrum.json'))['spectrum']
        v = raw_arrays(z, run, q['endpoint'])
        x, d = v['x'], v['d']
        meta = json.loads(v['metadata'].item())
        c, f = meta['model_contract'], s['final']
        check(run['script_sha256'] == s['producer_sha256'] == q['producer_sha256'] == c['producer_sha256'] and
              s['schema'] == 'q151-held-080-fixed-sync-K24-M12-penalty-axis-v1' and
              s['stage'] == 'complete' and s['plan_sha256'] == q['producer_plan_sha256'] and
              s['parent'] == plan['anchor'] == meta['origin'] == ptr['origin'] and
              s['old'] == detail['old'] and f == detail['final'] == meta['observed'] == ptr['observed'] and
              c == ptr['model_contract'], 'Different accepted source, state or actual parent')
        for name, key in [('penalty_summary.json', 'summary_sha256'), ('penalty_result.json', 'detailed_sha256'),
                          ('progress.json', 'progress_sha256'), ('current_fixed_spectrum.json', 'spectrum_sha256')]:
            check(run['outputs'][name]['sha256'] == q[key], 'Changed signed member ' + name)
        check(s['detailed_sha256'] == q['detailed_sha256'] and s['spectrum_sha256'] == q['spectrum_sha256'] and
              s['endpoint'] == q['endpoint'] and s['last_field']['file'] == ptr['file'] and
              Path(q['endpoint']).name == Path(ptr['file']).name and
              run['outputs'][q['endpoint']]['sha256'] == run['outputs'][ptr['file']]['sha256'] ==
              s['last_field']['state_sha256'] == ptr['state_sha256'] == q['endpoint_sha256'],
              'Different completed and checkpoint coefficient archive')
        check(x.shape == (1815,) and d.shape == (2,) and np.array_equal(d, np.zeros(2)) and
              raw(x) == q['x_sha256'] == meta['x_sha256'] == ptr['x_sha256'] == f['x_sha256'] and
              raw(d) == q['d_sha256'] == meta['d_sha256'] == ptr['d_sha256'] == f['d_sha256'] and
              np.array_equal(d, f['finger_travel_mm']) and f['proper_pose'] and
              f['constraint_residual'] < 1.e-7 and f['projected_inf'] <= 2.e-5 and
              meta['rule'] == ptr['rule'] == f['source_rule'] == c['source_rule'] == 'g5t512',
              'Wrong field, fixed finger spacing or source stationarity')
        check((c['K'], c['M'], c['h_mm'], c['theta_deg'], c['contact_radial'], c['contact_angular'],
               c['penalty'], c['finger_stiffness'], c['gap'], c['end']) ==
              (24, 12, .8, 310., 96, 3072, 256., 1., 'fixed', 'sync') and
              s['fixed_pad'] == [96, 3072] and s['penalties'] == [128., 256.] and s['complete_dimension'] == 1808 and
              c['source_parent_sha256'] == s['parent']['summary_sha256'], 'Different measured contact operator')
        head = s['spectrum_head']
        eigenvalues = np.asarray(spec['sorted_eigenvalues'])
        check(head == q['declared_spectrum'] and all(spec[k] == value for k, value in head.items()) and
              head['dimension'] == len(eigenvalues) == 1808 and np.isfinite(eigenvalues).all() and
              np.all(np.diff(eigenvalues) >= 0) and eigenvalues[0] == head['active_side_lowest'] and
              stability(head, s.get('spectrum_switch_refinement')) == q['effective_classification'],
              'Different complete measured stability record')
        vectors = {}
        for name, shape in [('shell_gradient', (1815,)), ('contact_gradient', (1815,)),
                            ('contact_travel_gradient', (2,)), ('fixed_gap_travel', (2,)),
                            ('projected_total', (1808,))]:
            rec = s['terminal_arrays'][name]
            array = raw_arrays(z, run, rec['path'])['values']
            check(array.shape == tuple(rec['shape']) == shape and raw(array) == rec['raw_sha256'] and
                  run['outputs'][rec['path']]['sha256'] == rec['npz_sha256'], 'Different actual derivative ' + name)
            vectors[name] = array
        check(set(s['source_axes']) == {'g3t512', 'g5t256'} and
              all(item['stationary'] and item['projected_inf'] <= 2.e-5 for item in s['source_axes'].values()),
              'The accepted point lacks its two independent source checks')
    previous = fine_pad_parent(plan['anchor'], folder)
    frame = dict(previous['frame'])
    check(previous['contract'] == c['parent_contract'] and previous['final'] == s['old'] and
          previous['original_spectrum'] == s['old_spectrum'] and
          s['frame_parent']['artifact'] == s['parent']['artifact_id'] and
          s['frame_parent']['zip_sha256'] == s['parent']['zip_sha256'] and
          s['frame_parent']['summary_sha256'] == s['parent']['summary_sha256'] and
          s['frame_parent']['retained_full_allowed'] == 1808,
          'Different source reference or predecessor')
    for key, shape in [('A', (7, 1815)), ('W', (1815, 1808)), ('H0', (1815, 1815))]:
        check(frame[key].shape == shape and raw(frame[key]) == s['frame'][key] == s['frame_parent'][key+'_sha256'],
              'Different inherited full physical array ' + key)
    check(raw(frame['A']) == c['A_sha256'] and raw(frame['W']) == c['W_sha256'],
          'The actual field uses another seven-row held chart')
    frame.update(vectors)
    projected = frame['W'].T @ (frame['shell_gradient'] + frame['contact_gradient'])
    force_difference = float(np.max(abs(projected-frame['projected_total'])))
    check(np.array_equal(frame['fixed_gap_travel'], d) and
          np.allclose(projected, frame['projected_total'], rtol=2.e-7, atol=2.e-9) and
          np.isclose(np.max(abs(projected)), f['projected_inf'], rtol=2.e-7, atol=2.e-9) and
          np.allclose(-frame['contact_travel_gradient'], f['finger_N'], rtol=2.e-7, atol=2.e-8),
          'The actual source derivatives do not reconstruct the full equilibrium or finger reactions')
    root = c
    while 'parent_contract' in root:
        root = root['parent_contract']
    physics = previous['physics']
    check(root['geometry'] == run['source_fields_sha256'] == physics['geometry'] and root['model'] == physics['model'],
          'Different underlying geometry or material implementation')
    read = dict(fine_envelope={k: value['fine'] for k, value in s['face_adjacent'].items()},
        face_sampling=s['face_sampling'], peak_coordinates=s['peak_coordinates'], physical_fingers=s['hand'],
        grid=s['face_comparison_grid'])
    check(read['grid'] == [96, 512], 'Different accepted common face-reading grid')
    return dict(x=x, d=d, final=f, frame=frame, contract=c, root_contract=root, parameters=physics['parameters'],
        physics=physics, spectrum=head, original_spectrum=head, effective_classification=q['effective_classification'],
        stability_role='Actual kp256 stationary field with its signed complete 1808-direction spectrum',
        surface=read['fine_envelope'], surface_axes=read['face_sampling'], peak_coordinates=read['peak_coordinates'],
        hand=read['physical_fingers'], face_grid=tuple(read['grid']), signed_read=read,
        control=dict(radial=96, angular=3072, penalty=256., K=24, M=12, held_rows=7),
        source_readback=dict(full_gradient_difference_inf=force_difference,
            source_axes=s['source_axes'], accepted_natural_tensors_recomputed=0,
            new_equilibrium_solves=0, complete_spectra_recomputed=0))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--registry', type=Path, required=True)
    p.add_argument('--registry-sha256', required=True)
    p.add_argument('--archive-dir', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    check(digest(a.registry) == a.registry_sha256, 'Changed actual parent registration')
    q = json.loads(a.registry.read_bytes())
    result = measured_parent(q, a.archive_dir)
    a.out.mkdir(parents=True, exist_ok=True)
    save(a.out/'contact_H080_sync_penalty256_readback_4f20805d.json', dict(
        registry_sha256=a.registry_sha256, script_sha256=digest(__file__), source=q,
        physical_coefficients=len(result['x']), full_allowed_coordinates=result['frame']['W'].shape[1],
        fixed_control_rows=result['frame']['A'].shape[0],
        x_sha256=raw(result['x']), d_sha256=raw(result['d']),
        reference_arrays={k: dict(shape=list(result['frame'][k].shape), sha256=raw(result['frame'][k]))
                          for k in ('A', 'W', 'H0')},
        final=result['final'], spectrum=result['spectrum'], control=result['control'],
        readback=result['source_readback'], new_source_integrals=0))
    print(json.dumps(dict(physical_coefficients=len(result['x']), allowed=result['frame']['W'].shape[1],
        held_rows=result['frame']['A'].shape[0], penalty=result['contract']['penalty'],
        projected_inf=result['final']['projected_inf'], force_difference_inf=result['source_readback']['full_gradient_difference_inf'])))


if __name__ == '__main__':
    main()
