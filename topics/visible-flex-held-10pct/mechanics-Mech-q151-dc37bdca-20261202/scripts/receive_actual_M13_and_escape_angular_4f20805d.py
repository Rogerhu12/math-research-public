"""Read signed observations from the M13 full-amplitude state and the thin-wall angular check."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked(path, signature):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == signature, 'Changed file ' + str(path))
    return json.loads(data)


def difference(row, coarse, fine, relative, flag):
    delta = abs(row[coarse] - row[fine])
    require(math.isclose(delta, row['absolute_difference'], rel_tol=1e-13, abs_tol=1e-30),
            'Changed absolute difference')
    value = None if row[fine] == 0 else delta / abs(row[fine])
    require((value is None and row[relative] is None) or
            (value is not None and math.isclose(value, row[relative], rel_tol=1e-13, abs_tol=1e-30)),
            'Changed fine-normalized difference')
    if value is not None:
        require(row[flag] == (value <= .02), 'Changed adjacent 2% result')


def read_inputs(base, plan):
    run, attempt, case, _, _ = plan['producer'].split('/')
    folder = base / 'results' / 'runs' / run / ('extension-' + attempt + '-' + case)
    m = checked(folder / 'run.json', plan['manifest_sha256'])
    require(str(m['run_id']) == run and str(m['attempt']) == attempt and m['case'] == case
            and m['solver_step'] == 'success' and m['source_sha'] == plan['source_sha']
            and m['script_sha256'] == plan['entry_sha256'], 'Different producer')
    docs = {}
    for name, signature in plan['documents'].items():
        require(m['outputs'][name]['sha256'] == signature, 'Changed official member')
        docs[name] = checked(folder / 'output' / name, signature)
    return m, docs


def full_amplitude(m, docs):
    d = docs['points/full90/result.json']
    peaks = docs['points/full90/peaks.json']
    source = docs['source.json']
    summary = docs['summary.json']
    cursor = docs['points/full90/fine_bank.json']
    field = d['field']
    item = m['outputs'][field['member']]
    raw = m['outputs']['points/full90/states/fine_response.npz']
    require(item['sha256'] == field['npz_sha256'] and item['npy_raw_payload_sha256']['x.npy'] == field['x_sha256']
            and peaks['field'] == field['x_sha256'] and d['field'] == summary['points']['full90']['field']
            and d['contract'] == peaks['contract'] == source['contract'] == summary['contract']
            and cursor['total'] == cursor['blocks'] == 556 and cursor['sha256'] == raw['sha256']
            and summary['complete'] and d['complete'], 'Incomplete original state or field identity')
    require((d['M11_raw'], d['M13_raw']) == (7743, 9087) and d['G3_source_pass'] and d['G5_source_pass']
            and not d['actual_deformed_spectrum_computed'], 'Wrong physical scope')
    for rule in ('G3', 'G5'):
        state = d[rule]
        require(state['projected_inf'] <= 2e-5 and state['retained_angular_projected_inf'] <= 2e-5
                and state['constraint_pose_pass'] and state['min_area_ratio'] > 0
                and math.isclose(state['total_J'], state['membrane_J'] + state['bending_J'],
                                 rel_tol=1e-12), 'Invalid retained or full first variation')
    for record in (d['G3_G5'], d['M11_M13_G5']):
        for row in record['all_observables'].values():
            difference(row, 'coarse', 'fine', 'relative_to_abs_fine', 'passes_fine_2pct')
    for record in (peaks['M11_M13'], peaks['target']['adjacent']):
        for row in record.values():
            difference(row, 'coarse', 'fine', 'relative_to_fine', 'passes_2pct')
    require(d['physical_pass'] and d['M11_M13_G5']['energy_force_amplitude_2pct'] and
            all(v['passes_2pct'] for v in peaks['M11_M13'].values()) and peaks['target']['passed'],
            'Angular displacement comparison remained unresolved')
    return dict(held_control='C=C0 and S=0, original 48-ring reference at 90 degrees', field=field,
                original_source_contract=d['contract'], name=d['name'], raw_dimensions=[7743, 9087],
                M13_fixed_section_dimension=9079, parent=d['source_parent'], G3=d['G3'], G5=d['G5'],
                source_G3_G5=d['G3_G5'], M11_M13_G5=d['M11_M13_G5'],
                measured_material_peaks=peaks['target'], M11_M13_material_peaks=peaks['M11_M13'],
                signed_even_G5_gradient_npz=raw['sha256'], signed_even_G5_gradient=raw['npy_raw_payload_sha256']['gradient.npy'],
                M5_to_M13_source_angular_convergence_at_other_states_assumed=False,
                M11_to_M13_engineering_comparison_passed=d['physical_pass'],
                source_angular_128_to_256_first_variation_checked=False, complete_deformed_spectrum_computed=False)


def thin_wall(m, docs):
    d = docs['common_wall_angular_readback.json']
    require(d['K'] == 65 and d['M'] == 5 and d['h_mm'] == .010 and d['angle_deg'] == 90 and
            not d['new_equilibria'] and not d['new_spectra'], 'Different thin-wall case')
    parts = {}
    for role in ('saddle', 'minimum'):
        value = d['points'][role]
        even, full = value['even128'], value['composite256']
        source = value['odd_numerical_receipt']
        require(source['completed_blocks'] == 556 and source['dimension'] == 2160 and
                value['actual_x_sha256'] == source['physical_field_sha256'] and
                m['outputs'][source['index']]['sha256'] == source['index_sha256'], 'Different odd-orbit field')
        for record in (even, full):
            require(record['min_area_ratio'] > 0 and record['fixed_section_and_released_C_first_order'] and
                    record['section_inf'] <= 1e-8 and abs(record['signed_C_force_N']) <= 1e-7 and
                    math.isclose(record['energy_J'], record['membrane_J'] + record['bending_J'],
                                 rel_tol=1e-11), 'Invalid released or fixed-section equilibrium')
        for row in value['observable_changes'].values():
            difference(row, 'original_128', 'composite_256', 'relative_to_abs_256', 'adjacent_2pct')
        parts[role] = dict(x_sha256=value['actual_x_sha256'], original_128=even, composite_256=full,
                           comparison=value['observable_changes'], original_128_inertia_status=value['source_section_status_128'],
                           number_new_odd_blocks=source['completed_blocks'], odd_index_sha256=source['index_sha256'])
    barrier = d['held_pair_difference']
    for key in ('energy_difference_J', 'ratio_to_prescribed'):
        difference(barrier[key], 'original_128', 'composite_256', 'relative_to_abs_256', 'adjacent_2pct')
    for name in ('original_128', 'composite_256'):
        expected = parts['saddle'][name]['energy_J'] - parts['minimum'][name]['energy_J']
        require(math.isclose(barrier['energy_difference_J'][name], expected, rel_tol=1e-12),
                'Different barrier at the common physical thickness')
    return dict(K=65, M=5, degree=90, h_mm=.010, source_parent=d['original'], original_source_manifest=d['source_manifest'],
                fixed_fields=parts, held_pair_difference=barrier, all_first_variations_passed=barrier['both_registered_fields_first_order_256'],
                sampled_midplane_2pct={k:v['comparison']['mid_abs']['adjacent_2pct'] for k,v in parts.items()},
                composite256_stability_or_fold_rank_checked=d['composite256_radial_stability_or_fold_rank_measured'],
                new_equilibria=0, new_deformed_spectra=0)


def main():
    q = argparse.ArgumentParser(description=__doc__)
    q.add_argument('--plan', type=Path, required=True)
    q.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    q.add_argument('--out', type=Path, required=True)
    a = q.parse_args()
    plans = json.loads(a.plan.read_bytes())
    a.out.mkdir(exist_ok=True, parents=True)
    for name, function in (('full90_M13', full_amplitude), ('common_h010', thin_wall)):
        p = plans[name]
        result = function(*read_inputs(a.base, p))
        result['official_source'] = p
        result['binary_arrays_reopened_by_this_receiver'] = False
        (a.out / p['result_file']).write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    main()
