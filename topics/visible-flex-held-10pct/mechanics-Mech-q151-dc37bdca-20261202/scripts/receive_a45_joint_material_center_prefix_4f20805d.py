"""Receive the signed incomplete G3 center and its current first-derivative prefix."""
import argparse
import hashlib
import json
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, digest):
    raw = path.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == digest, 'Changed signed document ' + str(path))
    return json.loads(raw)


def receive(base, plan):
    run, attempt, name, _, _ = plan['first_producer'].split('/')
    folder = base/'results'/'runs'/run/f'extension-{attempt}-{name}'
    manifest = read(folder/'run.json', plan['first_manifest_sha256'])
    check((str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['source_sha'],
           manifest['script_sha256'], manifest['solver_step']) ==
          (run, attempt, name, plan['first_source_commit'], plan['original_entry_sha256'], 'success'),
          'Different original fold producer')
    outputs = manifest['outputs']

    def doc(name):
        return read(folder/'output'/name, outputs[name]['sha256'])

    progress = doc('G3/progress.json')
    observation = progress['latest_observation']
    identity = doc('continuation_identity.json')
    stop = doc('incomplete.json')
    registration = doc('material_registration.json')
    bank = doc('G3/source_block_receipts.json')['indexes']
    phases = doc('G3/source_phase_times.json')['completed']
    initial = doc('G3/initial_material_border.json')
    state = outputs['G3/'+progress['checkpoint_file']]
    check(progress['angular_extension_contract'] == identity['contract'] and
          identity['request_sha256'] == plan['original_request_sha256'] and
          stop['status'] == 'time_budget' and progress['status'] == 'assessed_source_section' and
          (progress['angle_deg'], progress['K'], progress['M'], progress['order']) == (45,65,9,3) and
          (observation['physical_coefficients'], observation['all_fixed_coefficients']) == (3744,3736) and
          (observation['h_mm'], observation['C_mm']) == (progress['h_mm'], progress['C_mm']) and
          progress['x_sha256'] == state['npy_raw_payload_sha256']['x.npy'] == observation['x_sha256'] and
          progress['checkpoint_sha256'] == state['sha256'] and not any(k.startswith('G5/') for k in outputs),
          'Changed physical state, source contract, stop, or G5 stage')
    coverage = {}
    for phase in ('full_section', 'directional_derivatives'):
        record = bank[phase]
        path = 'G3/'+record['path']
        index = doc(path)
        timing = next(t for t in reversed(phases) if t['phase'] == phase and t['field_sha256'] == progress['x_sha256'])
        check(outputs[path]['sha256'] == record['sha256'] and index['phase'] == phase and
              index['contract_sha256'] == record['contract_sha256'] == timing['contract_sha256'] and
              index['completed'] == record['completed'] == timing['new_completed_blocks']+timing['restored_blocks'] and
              index['total'] == record['total'] == 328, 'Changed source phase or field '+phase)
        dimensions = {}
        for key, parts in index['members'].items():
            cursor = 0
            for part in parts:
                member = str(Path(path).parent/part['file'])
                check(part['start'] == cursor and part['stop'] > cursor and
                      outputs[member]['sha256'] == part['sha256'], 'Changed source accumulator '+member)
                cursor = part['stop']
            dimensions[key] = cursor
        coverage[phase] = dict(completed=index['completed'], total=index['total'], index_sha256=record['sha256'],
                               field_sha256=timing['field_sha256'], source_contract=timing['contract_sha256'],
                               accumulator_elements=dimensions, timing=timing)
    section = coverage['full_section']
    derivatives = coverage['directional_derivatives']
    check(section['completed'] == 328 and section['accumulator_elements']['H'] == 3744**2 and
          section['accumulator_elements']['force'] == section['accumulator_elements']['force_bend'] == 3744 and
          0 < derivatives['completed'] < 328, 'Incomplete full tangent or unexpected derivative prefix')
    tolerances = progress['solver_tolerances']
    rows = [{k:r[k] for k in ('outer','inner','h_mm','C_mm','x_sha256','force_N','k_N_per_mm','projected_inf',
                               'fixed_section_lambda_min','predicted_correction_h_C_mm','damping','trial_to_h_C_mm') if k in r}
            for r in progress['trace']]
    for row in rows:
        h = row['h_mm']
        row['force_N_per_h_cubed'] = row['force_N']/h**3
        row['curvature_N_per_mm_per_h_cubed'] = row['k_N_per_mm']/h**3
    labels = registration['added_physical_labels']
    old_labels = registration['old_seed_labels']
    tests = registration['independent_true_35_reconstruction_by_jet']
    check(len(labels) == 24 and len(old_labels) == 11 and len(tests) == 35 and
          list(sorted(labels + old_labels)) == list(range(5,180,5)), 'Different true material labels')
    label_errors = {str(label):max(row) for label,row in zip(range(5,180,5),tests,strict=True)}
    return dict(physical_scope='Near-full 45 degree branch; K65, M9, original 48-point ring, F15 plus 24 physical directions.',
                producer=plan['first_producer'], producer_commit=manifest['source_sha'],
                run_manifest_sha256=plan['first_manifest_sha256'], physical_entry_sha256=manifest['script_sha256'],
                physical_request_sha256=identity['request_sha256'], physical_contract=identity['contract'],
                original_restricted_center=identity['original_center'],
                first_added_gradient_inf=initial['added_24_projected_inf'],
                trace=rows, current_G3_observation=observation, material_probe_max_by_label=label_errors,
                all_35_labels_pass_native_and_independent=registration['all_35_pass_on_native_and_independent_samples'],
                max_24_independent_probe_error=max(label_errors[str(l)] for l in labels),
                max_11_old_label_independent_probe_error=max(label_errors[str(l)] for l in old_labels),
                state_path='G3/'+progress['checkpoint_file'], state_sha256=state['sha256'], original_tolerances=tolerances,
                fixed_section_stationary=observation['projected_inf'] <= tolerances['inner'],
                normal_force_pass=abs(observation['force_N']) <= tolerances['force'],
                relaxed_radial_curvature_pass=abs(observation['k_N_per_mm']) <= tolerances['curvature'],
                G3_source_block_coverage=coverage, G5_started=False, converged_critical_h_mm=None,
                side_brackets_assessed=False, displacement_space_comparison_assessed=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('execution',type=Path)
    parser.add_argument('out',type=Path)
    a = parser.parse_args()
    a.out.write_text(json.dumps(receive(a.project,json.loads(a.execution.read_bytes())),indent=2,allow_nan=False)+'\n')
