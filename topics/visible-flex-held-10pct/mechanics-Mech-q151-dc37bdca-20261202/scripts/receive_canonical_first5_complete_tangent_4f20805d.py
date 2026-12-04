"""Receive two complete tangent spectra and already captured native arrays.

No geometry, shell integration, equilibrium solve or eigendecomposition is run.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import tempfile
import zipfile

import numpy as np


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def raw(array):
    return sha(np.ascontiguousarray(array).tobytes())


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)+'\n')


def receive(plan, base, archive_path):
    registration = plan['source']
    manifest_path = base / registration['receipt_path']
    check(file_sha(manifest_path) == registration['receipt_sha256'], 'Changed official producer receipt')
    manifest = json.loads(manifest_path.read_bytes())
    check(manifest['run_id'] == registration['run'] and manifest['case'] == registration['case'] and
          manifest['source_sha'] == registration['source_sha'] and
          manifest['script_sha256'] == registration['entry_sha256'] and
          manifest['solver_step'] == manifest['source_recovery'] == 'success', 'Different actual producer')
    check(archive_path.stat().st_size == registration['zip_bytes'] and
          file_sha(archive_path) == registration['zip_sha256'], 'Changed complete Actions archive')
    old_bytes = (base / plan['historical_material_carrier']).read_bytes()
    check(sha(old_bytes) == plan['historical_material_carrier_sha256'], 'Changed historical material identities')
    historical = json.loads(old_bytes)
    documents = {}

    with zipfile.ZipFile(archive_path) as pack:
        def member(name):
            b = pack.read(name)
            rec = manifest['outputs'][name]
            check(len(b) == rec['bytes'] and sha(b) == rec['sha256'], 'Changed actual member '+name)
            return b

        def document(name):
            b = member(name)
            documents[name] = dict(bytes=len(b), sha256=sha(b))
            return json.loads(b)

        def arrays(name):
            b = member(name)
            rec = manifest['outputs'][name]
            with np.load(io.BytesIO(b), allow_pickle=False) as source:
                data = {key:source[key] for key in source.files}
            check(set(key+'.npy' for key in data) == set(rec['npy_raw_payload_sha256']),
                  'Changed actual array set '+name)
            for key, value in data.items():
                check(raw(value) == rec['npy_raw_payload_sha256'][key+'.npy'], 'Changed actual array '+name+'/'+key)
            return data

        summary = document('tangent_summary.json')
        source = document('source.json')
        point = document('initial/point_result.json')
        identity = summary['identity']
        accepted = identity['accepted_point']
        check(identity == source['identity'] and identity['entry_sha256'] == registration['entry_sha256'] and
              identity['parameter_sha256'] == registration['parameter_sha256'] and
              accepted == plan['accepted_point'] and
              documents['initial/point_result.json']['sha256'] == accepted['document_sha256'] and
              identity['physical_field_sha256'] == accepted['field']['x_sha256'], 'Changed accepted equilibrium')
        check(summary['schema'] == 'q151-canonical-first5-complete-phase-tangent-summary-v1' and
              summary['complete'] and summary['physical_coefficients'] == 3009 and
              summary['all_allowed_coordinates'] == 3002 and summary['h_mm'] == .6 and
              summary['size'] == 'H150' and summary['degree'] == 5. and
              identity['control'] == dict(degree=5., target_mm=None) and
              summary['amplitude_is_free_and_strictly_positive'] and
              not summary['pointwise_displacement_constraints'] and summary['C_mm'] > 0 and
              summary['C_mm'] == point['G5']['C_mm'] and
              summary['C0_mm'] == point['C0_mm'], 'Different physical control or amplitude status')
        for key in ('new_equilibrium_solves', 'accepted_natural_tensors_recomputed',
                    'accepted_natural_eigendecompositions_recomputed'):
            check(summary[key] == source[key] == 0, 'Accepted work was recalculated')

        spectra = {}
        table = []
        common_gauge = common_control = None
        for label, order, blocks in [('G3', 3, 328), ('G5', 5, 556)]:
            name = 'source_tangents/'+label+'/tangent.json'
            tangent = document(name)
            recovery = document('source_tangents/'+label+'/physical_coordinate_recovery.json')
            spectrum_path = 'source_tangents/'+label+'/complete_spectrum.npz'
            spectrum = arrays(spectrum_path)
            eigenvalues = spectrum['eigenvalues']
            general = tangent['generalized']
            binding = tangent['completed_spectral_cache']
            check(documents[name]['sha256'] == summary['source_tangents'][label]['document_sha256'] and
                  tangent['complete'] and tangent['status'] == 'assembled' and
                  tangent['x_sha256'] == identity['physical_field_sha256'] and
                  tangent['control'] == identity['control'] and
                  tangent['physical_coordinates'] == 3009 and tangent['all_feasible_coordinates'] == 3002 and
                  tangent['source_rule']['order'] == order and tangent['source_rule']['nt'] == 128 and
                  tangent['assembly']['source_blocks'] == blocks, 'Different complete source tangent '+label)
            check(binding['all_modes'] and binding['binding']['x_sha256'] == identity['physical_field_sha256'] and
                  binding['binding']['dimension'] == general['n'] == len(eigenvalues) == 3002 and
                  binding['npz_sha256'] == manifest['outputs'][spectrum_path]['sha256'] and
                  binding['eigenvalues_sha256'] == general['eigenvalues_sha256'] == raw(eigenvalues) and
                  general == summary['full_spectra'][label] and np.isfinite(eigenvalues).all() and
                  np.all(np.diff(eigenvalues) >= 0) and eigenvalues[0] == general['lambda_min'] and
                  eigenvalues[-1] == general['lambda_max'] and
                  eigenvalues[:10].tolist() == general['lowest_ten'], 'Changed actual complete eigenvalue array '+label)
            sign_gate = general['sign_gate']
            check(sign_gate == 1.e-7 and np.count_nonzero(eigenvalues < -sign_gate) == general['negative'] == 0 and
                  np.count_nonzero(abs(eigenvalues) <= sign_gate) == general['near_zero'] == 0 and
                  tangent['classification'] == 'positive_on_full_tangent' and
                  not tangent['natural_metric_used_as_stability'] and
                  not tangent['adjacent_eigenvalue_2pct_gate_added'], 'Different original stability classification '+label)
            assembly = tangent['assembly']
            check(assembly['local_HVP_relative_max'] <= 2.e-8 and assembly['skew_relative'] <= 1.e-7 and
                  max(assembly['original_projected_centered_gradient_relative']) <= 2.e-5 and
                  tangent['archived_gradient_relative_replay'] <= 2.e-8,
                  'The recorded source failed its original derivative checks '+label)
            stationary = tangent['source_stationarity']
            check(stationary['stationarity_pass'] and stationary['constraint_pose_pass'] and
                  stationary['stationarity_gate'] == 2.e-5 and stationary['projected_inf'] <= 2.e-5 and
                  tangent['phase_only_interior']['amplitude_is_free'] and
                  tangent['phase_only_interior']['whole_fixed_S_tangent'] == 3002,
                  'Different original fixed-phase equilibrium qualification '+label)
            gauge, control, mode = (spectrum[k] for k in ('gauge', 'control', 'lowest_physical_dx'))
            check(gauge.shape == (6, 3009) and control.shape == (1, 3009) and mode.shape == (3009,) and
                  raw(mode) == binding['physical_mode_sha256'] and
                  max(abs(gauge@mode)) < 1.e-8 and max(abs(control@mode)) < 1.e-8,
                  'Saved lowest physical mode violates the original feasible-section gate '+label)
            if common_gauge is not None:
                check(np.array_equal(gauge, common_gauge) and np.array_equal(control, common_control),
                      'Source rules use different feasible directions')
            common_gauge, common_control = gauge, control
            for event in recovery['events']:
                check(event['columns'] == event['retained_columns'] == 3002 and event['columns_truncated'] == 0 and
                      event['physical_sha256'] == raw(mode) and
                      event['recovered_absolute_error'] <= event['original_absolute_gate'],
                      'Saved physical mode was not restored in the complete coordinates '+label)
            spectra[label] = dict(actual_eigenvalues_read=len(eigenvalues), generalized=general,
                source_stationarity=stationary, assembly=assembly,
                lowest_specific_test=tangent['lowest_specific_test'], coordinate_recovery=recovery,
                mode_gauge_inf=float(np.max(abs(gauge@mode))), mode_control_inf=float(np.max(abs(control@mode))),
                complete_spectrum_npz_sha256=manifest['outputs'][spectrum_path]['sha256'],
                gauge_sha256=raw(gauge), control_sha256=raw(control), lowest_mode_sha256=raw(mode),
                classification=tangent['classification'])
            table.append(dict(source_rule=label, allowed_dimension=3002, lambda_min=float(eigenvalues[0]),
                lambda_max=float(eigenvalues[-1]), negative_count=0, unresolved_count=0,
                eigenpair_residual=general['lowest_eigenpair_residual'], projected_inf=stationary['projected_inf'],
                C_mm=stationary['C_mm'], C_over_C0=stationary['C_over_C0'],
                total_J=summary['accepted_source_observables'][label]['total_J'],
                membrane_J=summary['accepted_source_observables'][label]['membrane_J'],
                bending_J=summary['accepted_source_observables'][label]['bending_J'], torque_Nm=stationary['torque_Nm']))

        captured = document('native_coordinate_capture/accepted_arrays.json')
        check(captured['identity'] == identity and captured['new_geometry_evaluations'] ==
              captured['natural_tensor_integrations'] == captured['equilibrium_solves'] == 0,
              'Captured coordinates have another source')
        # The 39 extra arrays are large. Read each from a temporary seekable
        # archive and discard it after its hash check; retain only the grid.
        native = {}
        capture_member = captured['member']
        capture_receipt = manifest['outputs'][capture_member]
        check(captured['npz_sha256'] == capture_receipt['sha256'], 'Changed physical coordinate archive')
        with tempfile.TemporaryFile() as temporary:
            total = 0
            digest = hashlib.sha256()
            with pack.open(capture_member) as stream:
                while True:
                    block = stream.read(4*1024*1024)
                    if not block:
                        break
                    temporary.write(block); digest.update(block); total += len(block)
            check(total == captured['npz_bytes'] == capture_receipt['bytes'] and
                  digest.hexdigest() == captured['npz_sha256'], 'Changed captured coordinate archive bytes')
            temporary.seek(0)
            with np.load(temporary, allow_pickle=False) as stored:
                check(set(stored.files) == set(captured['arrays']) and len(stored.files) == 53 and
                      set(k+'.npy' for k in stored.files) == set(capture_receipt['npy_raw_payload_sha256']),
                      'Changed captured physical coordinate array set')
                for key in stored.files:
                    array = stored[key]
                    meta = captured['arrays'][key]
                    check(list(array.shape) == meta['shape'] and array.dtype.str == meta['dtype'] and
                          raw(array) == meta['sha256'] == capture_receipt['npy_raw_payload_sha256'][key+'.npy'],
                          'Changed captured coordinate '+key)
                    if key.startswith('grid_') or key == 'gauge':
                        native[key] = array
                    del array
        check(np.array_equal(native['gauge'], common_gauge), 'The captured gauge differs from the actual full spectra')

        w1 = document('W1_native_material_capture/capture.json')
        check(w1['captured'] and w1['new_equilibria'] == w1['new_integrations'] == 0 and
              w1['original_carrier_sha256'] == plan['historical_material_carrier_sha256'],
              'No accepted original material cache was captured')
        item = next(x for x in w1['cases'] if 'archive_member' in x)
        grid_path = 'W1_native_material_capture/'+item['archive_member']
        grid = arrays(grid_path)
        check(item['archive_sha256'] == manifest['outputs'][grid_path]['sha256'] and len(grid) == 12,
              'Changed original material cache')
        for key, array in grid.items():
            check(raw(array) == item['candidate_native_13_sha256'][key] and
                  np.array_equal(array, native['grid_'+key]), 'Captured grid and complete-coordinate dictionary disagree '+key)
        check(raw(native['grid_u']) == item['candidate_native_13_sha256']['u'], 'Different captured angular coordinate')
        groups = {}
        for group, expected in item['charts'].items():
            chart, side = group.split('/')
            ids = np.flatnonzero((grid['side'] == int(side)) & ((grid['dq'] < 0) == (chart == 'shoulder')))
            fields = raw(grid['samples'][:, ids])
            q = raw(grid['q'][ids])
            original = historical['rebuilt_native_source'][group]
            meridian = historical['representation']['exact_material_q_groups'][group]
            check(fields == expected['material'] == original['original_sha256'] == original['recomputed_sha256'] and
                  q == expected['q'] == meridian['native'] and
                  len(ids) == expected['rows'] == meridian['native_rows'], 'Different original material group '+group)
            groups[group] = dict(rows=len(ids), material_sha256=fields, q_sha256=q,
                                 original_material_and_q_equal=True)

    return dict(schema='q151-received-canonical-first5-complete-tangent-v1', source=registration,
        documents=documents, accepted_point=accepted,
        physical_coefficients=3009, all_allowed_coordinates=3002, h_mm=.6, size='H150', degree=5.,
        fixed_S_mm=0., C_free=True, C_mm=summary['C_mm'], C0_mm=summary['C0_mm'],
        accepted_observables=summary['accepted_source_observables'], spectra=spectra,
        two_source_rule_classification=summary['two_source_rule_classification'],
        native_coordinate_capture=dict(arrays_read=53, document_sha256=documents['native_coordinate_capture/accepted_arrays.json']['sha256'],
            npz_sha256=captured['npz_sha256'], arrays=captured['arrays']),
        recovered_W1_grid=dict(member=grid_path, bytes=manifest['outputs'][grid_path]['bytes'],
            sha256=manifest['outputs'][grid_path]['sha256'], groups=groups,
            twelve_raw_arrays_match_official_receipt=True, thirteen_arrays_equal_captured_canonical_grid=True,
            historical_scope='The four material fields and their radial node arrays match the historical source; other grid identities are measured here.'),
        work=dict(new_geometry=0, new_integrals=0, new_equilibria=0, new_spectra=0),
        scope='Local minimum classification at the accepted alpha=5 degree field in this complete finite fixed-phase space. No later branch, thickness threshold or continuum proof.'), table


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plan', type=Path, required=True)
    p.add_argument('--plan-sha256', required=True)
    p.add_argument('--base', type=Path, required=True)
    p.add_argument('--archive', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    check(file_sha(a.plan) == a.plan_sha256, 'Changed receiving parameters')
    report, table = receive(json.loads(a.plan.read_bytes()), a.base, a.archive)
    report['receipt_script_sha256'] = file_sha(__file__)
    report['receipt_parameter_sha256'] = a.plan_sha256
    a.out.mkdir(parents=True, exist_ok=True)
    stem = 'amplitude_H060_canonical_first5_complete_tangent_received_4f20805d'
    write(a.out/(stem+'.json'), report)
    with (a.out/(stem+'.csv')).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(table[0]))
        writer.writeheader(); writer.writerows(table)
    print(json.dumps(dict(classification=report['two_source_rule_classification'],
        eigenvalues_read=sum(v['actual_eigenvalues_read'] for v in report['spectra'].values()),
        native_arrays_read=report['native_coordinate_capture']['arrays_read'],
        actual_W1_material_groups=len(report['recovered_W1_grid']['groups']))))


if __name__ == '__main__':
    main()
