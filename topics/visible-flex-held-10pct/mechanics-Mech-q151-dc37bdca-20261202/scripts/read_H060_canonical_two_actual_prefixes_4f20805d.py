"""Audit two real phase-history prefixes without repeating a shell calculation.

The two official archive bytes, every archived file and every NPY payload are
checked against the original workflow receipts. Actual parent edges and the
unfinished iterates remain distinct. A common 5-degree comparison is a local
step-size check, not a claim about an uncomputed cycle or tangent stability.
"""
import argparse
import ast
import csv
import hashlib
import io
import json
from pathlib import Path
import struct
import zipfile

import numpy as np


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def file_digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def npy_payloads(raw):
    """Read raw stored bytes in bounded pieces; do not load large matrices."""
    result = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        require(len(set(archive.namelist())) == len(archive.namelist()), 'Duplicate NPY name')
        for name in archive.namelist():
            require(name.endswith('.npy'), 'Unexpected NPZ member')
            with archive.open(name) as stream:
                require(stream.read(6) == b'\x93NUMPY', 'Invalid NPY magic')
                version = tuple(stream.read(2))
                require(version in ((1, 0), (2, 0), (3, 0)), 'Unsupported NPY header')
                n = struct.unpack('<H' if version == (1, 0) else '<I',
                                  stream.read(2 if version == (1, 0) else 4))[0]
                header = ast.literal_eval(stream.read(n).decode('utf-8' if version == (3, 0) else 'latin1'))
                require(not np.dtype(header['descr']).hasobject, 'Object array is not a numerical receipt')
                h, total = hashlib.sha256(), 0
                for block in iter(lambda: stream.read(2**20), b''):
                    h.update(block)
                    total += len(block)
                require(total == int(np.prod(header['shape'], dtype=np.int64)) * np.dtype(header['descr']).itemsize,
                        'NPY payload size differs from its original shape')
                result[name] = h.hexdigest()
    return result


def parent(row):
    return {k: row[k] for k in ('index', 'degree', 'field', 'node_contract', 'document_sha256')}


def state(archive, field, contract, n_coeff):
    raw = archive.read(field['member'])
    require(digest(raw) == field['npz_sha256'], 'Changed actual state archive')
    with np.load(io.BytesIO(raw), allow_pickle=False) as arrays:
        x = arrays['x']
        require(x.shape == (n_coeff,) and np.isfinite(x).all(), 'Invalid actual physical coefficient vector')
        require(digest(x.tobytes(order='C')) == field['x_sha256'], 'Changed actual physical coefficient payload')
        require(str(arrays['contract'].item()) == contract and int(arrays['iteration'].item()) == field['iteration'],
                'Actual state has a different parent contract or iteration')


def one(a, p, spec):
    manifest_path = (a.manifests / spec['label'] / 'run.json') if a.manifests else a.base / spec['manifest']
    manifest_raw = manifest_path.read_bytes()
    require(digest(manifest_raw) == spec['manifest_sha256'], 'Changed original workflow receipt')
    mf = json.loads(manifest_raw)
    require(mf['run_id'] == str(spec['run_id']) and mf['script_sha256'] == spec['script_sha256'] and
            mf['source_sha'] == spec['source_commit'] and mf['solver_step'] == 'success', 'Different producer')
    old_plan = (a.base / spec['underlying_parameter']).read_bytes()
    require(digest(old_plan) == spec['underlying_parameter_sha256'], 'Changed original physical plan')
    plan = json.loads(old_plan)
    archive_path = a.archive_dir / ('q151-canonical-81-step' + spec['label'] + '-4f20805d.zip')
    require(archive_path.stat().st_size == spec['artifact_bytes'] and
            file_digest(archive_path) == spec['artifact_sha256'], 'Changed official artifact ZIP')
    with zipfile.ZipFile(archive_path) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate archive member')
        require(set(z.namelist()) == set(mf['outputs']), 'Archive and original output manifest differ')
        npy_count = 0
        for name, proof in mf['outputs'].items():
            raw = z.read(name)
            require(len(raw) == proof['bytes'] and digest(raw) == proof['sha256'], 'Changed original member: ' + name)
            if name.endswith('.npz'):
                actual = npy_payloads(raw)
                require(actual == proof['npy_raw_payload_sha256'], 'Changed numerical array payload: ' + name)
                npy_count += len(actual)
        identity = json.loads(z.read('history_identity.json'))
        summary = json.loads(z.read('path_summary.json'))
        source = json.loads(z.read('source.json'))
        require(identity['contract'] == summary['contract'] == source['contract'], 'Different physical history')
        require(identity['parameter_sha256'] == spec['underlying_parameter_sha256'] and
                identity['entry_sha256'] == spec['script_sha256'] and identity['h_mm'] == .6 and
                identity['expected_degrees'] == plan['degrees'] == summary['expected_degrees'], 'Changed signed schedule')
        require(source['n_coeff'] == p['n_coeff'] and source['accepted_natural_tensors_recomputed'] == 0 and
                source['accepted_natural_eigendecompositions_recomputed'] == 0, 'Changed model or repeated accepted reference')
        require(not summary['full_control_history_complete'] and not summary['phase_step_convergence_complete'] and
                not summary['complete_deformed_stability_classification'] and not summary['full_space_convergence_complete'],
                'This receipt applies only to these actual unfinished prefixes')
        rows = summary['actual_rows']
        require(len(rows) == summary['completed_points'] == p['expected_prefix_points'], 'Different actual prefix')
        require(rows[0]['field']['analytic_undeformed_A'] is True and rows[0]['total_J'] == 0 and
                rows[0]['field']['x_sha256'] == digest(np.zeros(p['n_coeff']).tobytes()), 'Changed analytic natural A')
        checked, edges, inherited_forces = [], [], []
        mapping = dict(C_mm='C_mm', C_over_C0='C_over_C0', total_J='total_J', membrane_J='membrane_J',
                       bending_J='bending_J', torque_Nm='torque_Nm', membrane_peak_abs='quadrature_mid_abs',
                       exterior_peak_abs='quadrature_exterior_abs', interior_peak_abs='quadrature_interior_abs',
                       maximum_surface_abs='maximum_surface_abs')
        for i, row in enumerate(rows):
            require(row['index'] == i and row['degree'] == plan['degrees'][i] and row['leg'] == 'out', 'Changed control order')
            if i == 0:
                checked.append({k: row[k] for k in ('index', 'degree', *mapping)})
                continue
            raw = z.read(row['document'])
            require(digest(raw) == row['document_sha256'], 'Changed accepted point record')
            point = json.loads(raw)
            require(point['field'] == row['field'] and point['node_contract'] == row['node_contract'], 'Wrong accepted state')
            state(z, row['field'], row['node_contract'], p['n_coeff'])
            if i == 1 and spec['phase_step_degrees'] == 5:
                require(row['document'] == 'initial/point_result.json' and
                        row['document_sha256'] == plan['first_point']['document_sha256'] and
                        row['field'] == plan['first_point']['field'], 'Changed previously accepted first 5-degree state')
                ancestry = 'previously accepted natural-A first-point producer retained'
            else:
                require(point['contract'] == identity['contract'] and point['actual_previous_parent'] == parent(rows[i - 1]),
                        'Changed actual previous parent')
                edges.append(dict(index=i, actual_parent=point['actual_previous_parent'], node_contract=point['node_contract']))
                ancestry = 'own actual previous point'
            require(point['source_stationarity_both'] and row['source_stationarity_both'], 'Unqualified point in accepted prefix')
            for rule in ('G3', 'G5'):
                require(point[rule]['stationarity_gate'] == p['stationarity_gate'] and
                        point[rule]['projected_inf'] <= p['stationarity_gate'] and
                        point[rule]['stationarity_pass'] and point[rule]['constraint_pose_pass'], 'Original stationarity gate failed')
            for observable, check in point['source_quadrature']['all_observables'].items():
                require(check['passes_fine_2pct'], 'An original observable did not pass the adjacent source comparison')
                lo, hi = check['coarse'], check['fine']
                require(check['absolute_difference'] == abs(lo - hi), 'Changed adjacent source difference')
                if hi != 0:
                    require(abs(lo - hi) / abs(hi) <= p['relative_difference_gate'], 'Original 2% gate failed')
            for key, origin in mapping.items():
                require(row[key] == point['G5'][origin], 'CSV/summary value is not from this actual fine-source point')
            for rule in ('G3', 'G5'):
                force = point.get(rule + '_force')
                if force:
                    require(force['x_sha256'] == row['field']['x_sha256'] and force['contract'] == row['node_contract'],
                            'Force belongs to another physical field')
                    if force['member'] not in mf['outputs']:
                        require(i == 1 and spec['phase_step_degrees'] == 5 and
                                row['document_sha256'] == plan['first_point']['document_sha256'],
                                'Missing force is not the unchanged previously accepted first point')
                        inherited_forces.append(dict(rule=rule, original_producer=plan['first_point']['producer'],
                            original_manifest_sha256=plan['first_point']['manifest_sha256'], force=force,
                            inherited_from_accepted_original_point=True, raw_force_not_archived_again_in_this_prefix=True,
                            raw_force_reverified_by_this_reader=False))
                        continue
                    require(mf['outputs'][force['member']]['sha256'] == force['npz_sha256'] and
                            mf['outputs'][force['member']]['npy_raw_payload_sha256']['g.npy'] == force['g_payload_sha256'],
                            'Changed complete force payload')
            checked.append(dict(**{k: row[k] for k in ('index', 'degree', *mapping)}, field=row['field'],
                                document=row['document'], document_sha256=row['document_sha256'], ancestry=ancestry,
                                G3_projected_inf=point['G3']['projected_inf'], G5_projected_inf=point['G5']['projected_inf'],
                                both_original_source_gates_pass=True))
        csv_rows = list(csv.DictReader(io.StringIO(z.read('phase_history.csv').decode())))
        require(len(csv_rows) == len(rows), 'Different actual CSV length')
        for line, row in zip(csv_rows, rows):
            for key in ('index', 'degree', *mapping):
                require(float(line[key]) == row[key], 'CSV does not reproduce actual point value')
        stop = summary['stop']
        require(stop == dict(status='point_in_progress', index=4), 'Different actual budget stopping point')
        incomplete = json.loads(z.read('incomplete.json'))
        require(incomplete['status'] == 'time_budget', 'The producer did not stop at its recorded time budget')
        progress_name = 'points/cycle_004/progress.json'
        progress = json.loads(z.read(progress_name))
        require(progress['status'] == 'correcting' and progress['actual_previous_parent'] == parent(rows[-1]),
                'Changed unfinished iterate ancestry')
        require(progress['original']['physical_degree'] == plan['degrees'][4], 'Different unfinished target angle')
        state(z, progress['field'], progress['contract'], p['n_coeff'])
        require('points/cycle_004/point_result.json' not in mf['outputs'], 'Unexpected completed next point')
        return dict(producer=spec, history_contract=identity['contract'], all_archive_members_verified=len(mf['outputs']),
                    all_npy_raw_payloads_verified=npy_count, accepted_rows=checked, exact_parent_edges=edges,
                    unchanged_accepted_first_point_force_references=inherited_forces,
                    unfinished=dict(degree=plan['degrees'][4], progress=progress_name,
                                    progress_sha256=mf['outputs'][progress_name]['sha256'], field=progress['field'],
                                    node_contract=progress['contract'], actual_previous_parent=progress['actual_previous_parent'],
                                    last_recorded_iteration=progress['history'][-1], accepted_equilibrium=False),
                    full_cycle_complete=False, full_cycle_step_convergence=False, complete_tangent_classification=False,
                    full_space_convergence=False, original_accepted_equilibria_recomputed=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--archive-dir', type=Path, required=True)
    parser.add_argument('--manifests', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    a = parser.parse_args()
    p = json.loads(a.plan.read_bytes())
    require(p['stationarity_gate'] == 2e-5 and p['relative_difference_gate'] == .02, 'Changed original gates')
    records = [one(a, p, spec) for spec in p['inputs']]
    common = []
    coarse = {r['degree']: r for r in records[0]['accepted_rows'] if r['degree'] > 0}
    for fine in records[1]['accepted_rows']:
        degree = fine['degree']
        if degree not in coarse:
            continue
        low = coarse[degree]
        values = {}
        for key in ('C_mm', 'C_over_C0', 'total_J', 'membrane_J', 'bending_J', 'torque_Nm',
                    'membrane_peak_abs', 'exterior_peak_abs', 'interior_peak_abs', 'maximum_surface_abs'):
            relative = abs(low[key] - fine[key]) / abs(fine[key]) if fine[key] != 0 else None
            values[key] = dict(step5=low[key], step2p5=fine[key], absolute_difference=abs(low[key] - fine[key]),
                               relative_to_abs_fine=relative, passes_2pct=relative <= .02 if relative is not None else None)
        common.append(dict(degree=degree, observables=values, coarse_field=low['field'], fine_field=fine['field']))
    result = dict(schema=p['schema'], reader_sha256=file_digest(__file__), parameter_sha256=file_digest(a.plan),
                  histories=records, actual_common_nonzero_angles=common,
                  comparison_scope='Only the actual common 5-degree control; no uncomputed cycle, stability, or displacement-space claim.',
                  new_physical_equilibria_computed=0, accepted_natural_operator_recomputations=0)
    a.out.mkdir(parents=True, exist_ok=True)
    target = a.out / 'H060_canonical_two_actual_prefixes_received_4f20805d.json'
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    columns = ['phase_step_degrees', 'run_id', 'artifact_id', 'index', 'degree', 'C_mm', 'C_over_C0', 'total_J',
               'membrane_J', 'bending_J', 'torque_Nm', 'membrane_peak_abs', 'exterior_peak_abs', 'interior_peak_abs',
               'maximum_surface_abs', 'document_sha256', 'x_sha256']
    table = a.out / 'H060_canonical_two_actual_prefixes_received_4f20805d.csv'
    with table.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator='\n', extrasaction='ignore')
        writer.writeheader()
        for history in records:
            for row in history['accepted_rows']:
                writer.writerow(dict(**row, phase_step_degrees=history['producer']['phase_step_degrees'],
                                     run_id=history['producer']['run_id'], artifact_id=history['producer']['artifact_id'],
                                     x_sha256=row.get('field', {}).get('x_sha256')))
    print(json.dumps(dict(result=str(target), result_sha256=file_digest(target),
                          verified_points=[len(r['accepted_rows']) for r in records],
                          common_angles=[x['degree'] for x in common], physical_calculations=0)))


if __name__ == '__main__':
    main()
