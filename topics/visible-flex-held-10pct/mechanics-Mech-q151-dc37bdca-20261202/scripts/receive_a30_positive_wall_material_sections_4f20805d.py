"""Read the first K81/M9+24 continuation and its unfinished same-wall physical section."""
import argparse
import hashlib
import json
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, digest):
    raw = path.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == digest, 'Changed signed file ' + str(path))
    return json.loads(raw)


def receive(base, p):
    a = p['actual']
    run, attempt, case, _, _ = a['producer'].split('/')
    parent = base/'results'/'runs'/run/f'extension-{attempt}-{case}'
    manifest = read(parent/'run.json', a['manifest_sha256'])
    check((str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['source_sha'],
           manifest['script_sha256'], manifest['solver_step']) ==
          (run, attempt, case, a['source_sha'], a['entry_sha256'], 'success'), 'Different 30-degree producer')
    outputs = manifest['outputs']

    def doc(path):
        return read(parent/'output'/path, outputs[path]['sha256'])

    identity = doc('continuation_identity.json')
    progress = doc('G3/progress.json')
    initial = doc('G3/initial_material_border.json')
    registration = doc('material_registration.json')
    index_path = 'G3/states/blocks/full_section/index.json'
    index = doc(index_path)
    phase = doc('G3/source_block_receipts.json')['indexes']['full_section']
    timings = doc('G3/source_phase_times.json')['completed']
    stop = doc('incomplete.json')
    x = progress['x_sha256']
    saved = outputs['G3/' + progress['checkpoint_file']]
    check((progress['angle_deg'], progress['K'], progress['M'], progress['order'], progress['mode'],
           progress['status'], stop['status']) == (30,81,9,3,'fold','assembling_source_section','time_budget') and
          not any(k.startswith('G5/') for k in outputs) and
          identity['request_sha256'] == p['physical_request'][1] and
          identity['contract'] == progress['angular_extension_contract'] == a['physical_contract'] and
          progress['checkpoint_sha256'] == saved['sha256'] == a['checkpoint_sha256'] and
          saved['npy_raw_payload_sha256']['x.npy'] == x == a['x_sha256'] and
          (progress['h_mm'], progress['C_mm']) == (a['h_mm'], a['C_mm']), 'Different saved physical section')
    last = next(t for t in reversed(timings) if t['phase']=='full_section')
    check(last['status']=='time_budget' and last['field_sha256']==x and
          last['contract_sha256']==index['contract_sha256']==phase['contract_sha256'] and
          phase['sha256']==outputs[index_path]['sha256']==a['full_section_index_sha256'] and
          last['restored_blocks']+last['new_completed_blocks']==index['completed']==phase['completed']==88 and
          index['total']==328 and progress['latest_observation'] is None,
          'Changed field, source-rule layout or number of new physical tangent blocks')
    dimensions = {'H':4656**2, 'force':4656, 'force_bend':4656, 'probe_fd':4656*2, 'strain':3, 'totals':4}
    check(set(index['members'])==set(dimensions), 'Unexpected source accumulator')
    for key, rows in index['members'].items():
        cursor = 0
        for row in rows:
            name = 'G3/states/blocks/full_section/' + row['file']
            check(row['start']==cursor and row['stop']>cursor and outputs[name]['sha256']==row['sha256'],
                  'Incomplete source accumulator or different shard identity')
            cursor = row['stop']
        check(cursor==dimensions[key], 'Unexpected accumulator dimension '+key)
    pre = progress['source_gradient_pre_relaxations'][-1]
    check(pre['final_x_sha256']==x and pre['final_projected_inf']<=progress['solver_tolerances']['inner'],
          'Missing actual final pre-relaxation gradient')
    rows = []
    for t in progress['trace']:
        check((t['physical_coefficients'],t['all_fixed_coefficients'],t['source_blocks'])==(4656,4648,328),
              'A previous trace row has different physical coordinates')
        record = {k:t[k] for k in ('outer','inner','h_mm','C_mm','x_sha256','force_N','relaxed_radial_force_N',
                   'projected_inf','projected_l2','k_N_per_mm','direct_schur_N_per_mm','fixed_section_lambda_min',
                   'fixed_section_minimum_resolved','predicted_correction_h_C_mm','damping','trial_to_h_C_mm') if k in t}
        record.update(projected_inf_pass=t['projected_inf']<=progress['solver_tolerances']['inner'],
                      force_per_h_cubed=t['force_N']/t['h_mm']**3,
                      curvature_per_h_cubed=t['k_N_per_mm']/t['h_mm']**3)
        rows.append(record)
    observed = [r for r in rows if r['projected_inf_pass']]
    check(len(observed)==3 and len({r['h_mm'] for r in observed})==3 and
          all(r['fixed_section_minimum_resolved'] for r in observed), 'Unexpected resolved section sequence')
    tests = registration['independent_true_35_reconstruction_by_jet']
    labels = registration['added_physical_labels']
    old = registration['old_seed_labels']
    errors = {n:max(t) for n,t in zip(range(5,180,5),tests,strict=True)}
    check(len(labels)==24 and len(old)==11 and sorted(labels+old)==list(errors),'Different material directions')
    return dict(physical_scope='Near-full high-amplitude branch at 30 degrees on the original 48-point ring.',
                original_center=identity['original_center'], producer=a['producer'], producer_commit=a['source_sha'],
                run_manifest_sha256=a['manifest_sha256'], original_request_sha256=identity['request_sha256'],
                source_contract=identity['contract'], original_K81_M9_material_dimension=4632,added_true_directions=24,
                physical_dimension=4656,fixed_section_dimension=4648,original_source_rule='G3, 128 angular positions',
                first_added_gradient_inf=initial['added_24_projected_inf'],original_tolerances=progress['solver_tolerances'],
                measured_G3_section_trace=rows,
                complete_G3_sections_passing_inner_tolerance=len(observed),
                h_mm_at_latest_unfinished_section=a['h_mm'], C_mm_at_latest_unfinished_section=a['C_mm'],
                unfinished_field_x_sha256=x, unfinished_field_npz_sha256=saved['sha256'],
                final_pre_relax_g_inf=pre['final_projected_inf'], final_pre_relax_energy_J=pre['final_energy_J'],
                incomplete_full_section=dict(index_sha256=phase['sha256'],count=index['completed'],total=index['total'],
                                             contract=index['contract_sha256'],timing=last),
                max_24_independent_probe_jet_error=max(errors[n] for n in labels),
                max_11_old_label_independent_probe_jet_error=max(errors[n] for n in old),
                all_35_labels_meet_original_independent_reconstruction=registration['all_35_pass_on_native_and_independent_samples'],
                G5_started=False, measured_critical_h_mm=None, positive_wall_root_pair_measured=False,
                latest_unfinished_section_inertia_and_radial_stiffness=None)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('plan',type=Path)
    parser.add_argument('out',type=Path)
    arguments=parser.parse_args()
    result=receive(arguments.project,json.loads(arguments.plan.read_bytes()))
    arguments.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
