"""Receive the signed legacy virtual work at three genuine canonical phase states."""
import argparse
import hashlib
import json
from pathlib import Path


def signed(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('Changed signed record ' + str(path))
    return json.loads(raw)


def receive(base, p):
    folder = base / p['folder']
    mf = signed(folder / 'run.json', p['manifest_sha256'])
    if (str(mf['run_id']), mf['source_sha'], mf['script_sha256'], mf['solver_step']) != (
            p['run_id'], p['source_commit'], p['entry_sha256'], 'success'):
        raise ValueError('Different virtual-work producer')
    docs = {}
    for name, digest in p['documents'].items():
        if mf['outputs'][name]['sha256'] != digest:
            raise ValueError('Different manifest member ' + name)
        docs[Path(name).name] = signed(folder / 'output' / name, digest)
    summary = docs['reverse_phase_work_summary.json']
    if summary['contract'] != p['contract'] or not (len(summary['fields']) == len(p['fields']) == 3):
        raise ValueError('Different phase-history request')
    rows = []
    for i, (degree, x) in enumerate(zip(p['degrees'], p['fields'], strict=True)):
        field = summary['fields'][i]
        source = summary['source_fields'][i]
        if any((v['degree'], v['x_sha256']) != (degree, x) for v in (field, source)):
            raise ValueError('Different actual historical state')
        row = dict(degree=degree, field=source)
        for level, count in (('G3',328), ('G5',556)):
            registered = summary['genuine_source_rules'][level]
            measured = docs[level + '_measured.json']
            t = measured['fields'][i]
            if not (registered == measured['source'] and registered['blocks'] == count and
                    registered['directly_accumulated_legacy_columns'] == len(t['true_legacy_covector_tail']) == 15 and
                    t['signed_bulk_entries_reused'] == 2970 and (t['degree'], t['x_sha256']) == (degree, x) and
                    t['tested_work'] == field[level + '_normalized_legacy_work'] and
                    t['C_mm'] > 0 and t['registration_min_eigen_mm2'] > 0 and
                    t['constraint_error'] < 1e-8 and abs(t['direction_norm'] - 1) < 1e-6):
                raise ValueError('Different source field, normalization, constraints or measured force')
            keys = ('C_mm', 'source_gradient_sha256', 'original_canonical_projected_inf',
                    'replayed_canonical_projected_inf', 'canonical_unit_tangent_work_bound',
                    'largest_legacy_projected_magnitude', 'tested_direction_sha256', 'tested_work',
                    'independent_same_direction_direct_work', 'estimated_arithmetic_error',
                    'absolute_work_above_canonical_bound', 'direction_norm', 'constraint_error')
            row[level] = {k: t[k] for k in keys}
        g5 = row['G5']
        if (row['G3']['tested_direction_sha256'] != g5['tested_direction_sha256'] or
                abs(g5['tested_work'] - g5['independent_same_direction_direct_work']) > g5['estimated_arithmetic_error']):
            raise ValueError('The direct G5 work did not replay on the G3-selected direction')
        row['both_rules_detect_nonstationary_legacy_direction'] = field['both_rules_detect_nonstationary_legacy_direction']
        row['finite_displacement_energy_difference_measured'] = field['finite_displacement_energy_difference_measured']
        rows.append(row)
    return dict(producer=p, phase_control=summary['phase_control'], results=rows, projected_force_gate=2e-5,
                directly_integrated_legacy_columns=15, reused_signed_bulk_force_entries=2970,
                entire_combined_space_stationarity_established=summary['legacy_joint_stationarity_established'],
                new_equilibrium_solves=summary['new_equilibrium_solves'],
                complete_deformed_stability_computed=summary['complete_deformed_stability_computed'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','plan','out'):
        parser.add_argument(name, type=Path)
    a = parser.parse_args()
    result = receive(a.base, json.loads(a.plan.read_bytes()))
    a.out.write_text(json.dumps(result, indent=2, allow_nan=False) + '\n', encoding='utf-8')
