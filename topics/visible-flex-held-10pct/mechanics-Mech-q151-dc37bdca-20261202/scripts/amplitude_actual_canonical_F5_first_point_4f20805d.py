"""Correct the actual first five-degree state in one qualified canonical F5 space.

The signed geometry producer identifies the analytic material span. Its literal
frame is restored, or a distinct frozen frame is checked on the required source
traversal. The 39 physical extra columns are new; only the literal 2970-column
Cartesian bulk block is reused. Large arrays remain in artifacts.
"""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import MethodType, SimpleNamespace

import numpy as np

import amplitude_actual_canonical_F5_geometry_4f20805d as geometry
import amplitude_canonical_natural_border_4f20805d as border
import amplitude_canonical_native_replay_4f20805d as native_replay
import amplitude_canonical_explicit_frame_4f20805d as explicit_frame

pilot, canonical, full = geometry.pilot, geometry.canonical, geometry.full
radial, geom, nested, sweeps = geometry.radial, geometry.geom, geometry.nested, geometry.sweeps
fields, shared, paths, corrector = pilot.fields, pilot.shared, pilot.paths, pilot.corrector
require = geom.require


def safe_member(name):
    path = Path(name)
    require(not path.is_absolute() and '..' not in path.parts, 'Unsafe artifact member')
    return path


def saved_one_F5_document(a, geometry_plan, tmp):
    spec = geometry_plan['actual_one_F5']
    name = spec['document']
    root, proof = pilot.previous.spectrum.fetch_members(a, spec['producer'], [name], tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            proof['members'][name] == spec['document_sha256'], 'Changed actual one-F5 comparison record')
    record = json.loads((root / safe_member(name)).read_bytes())
    require(record['contract'] == spec['source_contract'] and record['node_contract'] == spec['node_contract'] and
            record['field'] == spec['field'] and record['size'] == 'H150' and record['h_mm'] == .6 and
            record['degree'] == 5 and record['n_coeff'] == 2986 and record['source_stationarity_both'],
            'Wrong actual first-state comparison')
    return record


def force_folder(folder, label, x):
    return folder / 'forces' / label / radial.digest(x)


def saved_force(a, folder, label, x, contract):
    path = force_folder(folder, label, x) / (label + '_force.json')
    if not path.exists():
        return None
    record = json.loads(path.read_bytes())
    require(record['contract'] == contract and record['x_sha256'] == radial.digest(x),
            'A saved physical force belongs to another state')
    numeric = a.out / safe_member(record['member'])
    require(radial.sha(numeric) == record['npz_sha256'], 'Changed saved physical force archive')
    with np.load(numeric, allow_pickle=False) as archive:
        require(archive.files == ['g'], 'Incomplete saved physical force')
        g = archive['g'].copy()
    require(g.shape == x.shape and np.isfinite(g).all() and radial.digest(g) == record['g_payload_sha256'],
            'Changed accepted physical force payload')
    return g


def force_record(a, folder, label, x, g, contract):
    destination = force_folder(folder, label, x)
    previous = saved_force(a, folder, label, x, contract)
    if previous is not None:
        require(radial.digest(previous) == radial.digest(g), 'Changed force at the same signed physical state')
        return json.loads((destination / (label + '_force.json')).read_bytes())
    destination.mkdir(parents=True, exist_ok=True)
    return pilot.gradient_record(a, destination, label, x, g, contract)


def native_preconditioner(a, model, contract):
    folder = a.out / 'reference_cache' / 'native_preconditioner'
    folder.mkdir(parents=True, exist_ok=True)
    path, numeric = folder/'reference.json', folder/'natural_native.npz'
    if path.exists():
        record = json.loads(path.read_bytes())
        require(record['contract'] == contract and radial.sha(numeric) == record['npz_sha256'],
                'Changed native preconditioner checkpoint')
        with np.load(numeric, allow_pickle=False) as archive:
            require(archive.files == ['H'], 'Incomplete native preconditioner archive')
            H = archive['H'].copy()
        require(H.shape == (model.size, model.size) and np.isfinite(H).all() and
                radial.digest(H) == record['H_sha256'], 'Changed native preconditioner payload')
        return H
    H = pilot.cartesian_tangent(model, np.zeros(model.size))
    H = (H + H.T) * .5
    sweeps.write_npz(numeric, H=H)
    radial.save(path, dict(contract=contract, npz_sha256=radial.sha(numeric), H_sha256=radial.digest(H),
                role='Correction preconditioner only; never a source Hessian or a stability classification.'))
    return H


def qualified_geometry(a, p, tmp):
    spec = p['qualified_geometry']
    run, attempt, case, _, _ = spec['producer'].split('/')
    receipt = a.base / 'results' / 'runs' / run / f'extension-{attempt}-{case}' / 'run.json'
    require(radial.sha(receipt) == spec['manifest_sha256'], 'Changed material geometry manifest')
    manifest = json.loads(receipt.read_bytes())
    require(int(manifest['run_id']) == int(run) and manifest['source_sha'] == spec['source_commit'] and
            manifest['script_sha256'] == spec['entry_sha256'] == radial.sha(Path(geometry.__file__)),
            'Different actual geometry producer')
    names = set(spec['members'])
    required = {'source.json', 'finished.json', 'fixed_phase_chart.json', 'fixed_phase_chart.npz',
                'canonical_F15_geometry.json', 'fixed_F5_geometry.json',
                'source_column_audit_progress.json', 'actual_candidate_fields.json',
                'actual_candidate_fields.npz', 'polar_comparison.json'}
    require(names == required, 'Incomplete or unexpected geometry handoff')
    root, proof = pilot.previous.spectrum.fetch_members(a, spec['producer'], sorted(names), tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            all(proof['members'][name] == checksum for name, checksum in spec['members'].items()),
            'Changed qualified geometry member')
    docs = {name: json.loads((root / safe_member(name)).read_bytes()) for name in names if name.endswith('.json')}
    source, done = docs['source.json'], docs['finished.json']
    require(source['contract'] == done['contract'] == spec['contract'] and
            source['parameter_sha256'] == p['geometry_plan_sha256'] and
            source['geometry_only'] and source['new_equilibria'] == 0 and
            done['status'] == 'fixed_material_geometry_qualified' and
            done['all_material_geometry_pass'] and not done['physical_natural_reference_ready'] and
            done['canonical_material_dimension'] == 3009 and not done['equilibrium_assessed'],
            'Geometry has not qualified this actual material space')
    geometry_plan = geom.load_signed(a.base, p['geometry_plan'], p['geometry_plan_sha256'])
    require(source['operators'] == geometry_plan['operators'] and
            docs['canonical_F15_geometry.json']['material_geometry_identified'] and
            docs['fixed_F5_geometry.json']['audit']['passed'] and
            done['source_column_receipt_sha256'] == spec['members']['source_column_audit_progress.json'],
            'Different material columns or incomplete geometry audit')
    chart_meta = docs['fixed_phase_chart.json']
    require(chart_meta['contract'] == spec['contract'] and
            chart_meta['npz_sha256'] == spec['members']['fixed_phase_chart.npz'],
            'Different signed fixed phase chart')
    with np.load(root / 'fixed_phase_chart.npz', allow_pickle=False) as archive:
        require(set(archive.files) == set(chart_meta['arrays']), 'Incomplete phase chart archive')
        chart = {name: archive[name].copy() for name in archive.files}
        for name, value in chart.items():
            require(list(value.shape) == chart_meta['arrays'][name]['shape'] and
                    radial.digest(value) == chart_meta['arrays'][name]['sha256'] and np.isfinite(value).all(),
                    'Changed phase coordinate array ' + name)
    meta = docs['actual_candidate_fields.json']
    require(meta['contract'] == spec['contract'] and
            meta['npz_sha256'] == spec['members']['actual_candidate_fields.npz'] and
            not meta['candidate_is_new_equilibrium'] and not meta['candidate_is_exact_embedding'],
            'A transfer candidate was incorrectly promoted')
    with np.load(root / 'actual_candidate_fields.npz', allow_pickle=False) as archive:
        require(set(archive.files) == {'legacy_one_F5', 'canonical_retained', 'candidate_full_F5'},
                'Incomplete actual candidate archive')
        candidate = archive['candidate_full_F5'].copy()
        require(candidate.shape == (3009,) and np.isfinite(candidate).all() and
                radial.digest(candidate) == meta['candidate_full_F5_sha256'] and
                radial.digest(archive['legacy_one_F5']) == meta['legacy_one_F5_sha256'] ==
                    geometry_plan['actual_one_F5']['field']['x_sha256'] and
                radial.digest(archive['canonical_retained']) == meta['canonical_retained_sha256'],
                'Different actual transferred physical state')
    return geometry_plan, docs, chart, candidate, proof


def verify_source_identity(model, rules, docs, chart, current_frame=None):
    audit = docs['source_column_audit_progress.json']
    identity = audit['identity']
    require(audit['all_source_nodes_complete'] and audit['all_normalized_columns_pass'] and
            audit['geometry_gate'] == canonical.SAMPLER_GATE and
            identity['contract'] == docs['source.json']['contract'] and
            identity['source_code_sha256'] == radial.sha(Path(full.__file__)) and
            identity['rules'] == [rule.meta for rule in rules],
            'The actual q/w/u source rules differ from the qualified geometry')
    expected = {f'G{rule.meta["order"]}/{name}/{side}/angular_half{half}': len(rule.axes[name][0])
                for rule in rules for name in ('shoulder', 'cap') for side in (1, -1) for half in (0, 1)}
    require(audit['expected_group_rows'] == expected and set(audit['groups']) == set(expected),
            'Not all sixteen source node groups were qualified')
    for rule in rules:
        for name in ('shoulder', 'cap'):
            q, _ = rule.axes[name]
            for side in (1, -1):
                for half in (0, 1):
                    key = f'G{rule.meta["order"]}/{name}/{side}/angular_half{half}'
                    group = audit['groups'][key]
                    require(group['passed'] and group['completed_rows'] == expected[key] and
                            'first_failed_latitude_range' not in group and
                            group['q_sha256'] == radial.digest(q) and
                            group['u_sha256'] == radial.digest(rule.u + half * np.pi / len(rule.u)),
                            'Different or incomplete actual source group ' + key)
    mapping = dict(transform=model.phase_transform, inverse=model.phase_inverse,
                   marker_projection=model.phase_marker_projection, old_projection=model.phase_old_projection,
                   marker_indices=model.phase_marker_indices)
    require(identity['phase_coordinate_sha256'] == {k: radial.digest(v) for k, v in mapping.items()},
            'The fixed 24-coordinate phase chart differs from its signed array payload')
    actual = [radial.digest(v) for v in model.parent.basis.extra]
    if current_frame is None:
        require(identity['canonical_extra_sha256'] == actual,
                'The restored physical columns differ from the qualified dictionary')
    else:
        require(current_frame['same_analytic_raw_material_span'] and
                not current_frame['original_byte_coordinate_identity'] and
                current_frame['geometry_contract'] == docs['source.json']['contract'] and
                current_frame['native_canonical_extra_sha256'] == actual and
                current_frame['original_geometry_native_columns'] == identity['canonical_extra_sha256'],
                'The explicit frame was incorrectly identified with the initial geometry coordinates')
    require(all(np.array_equal(chart[k], v) for k, v in
                dict(transform=model.phase_transform, inverse=model.phase_inverse,
                     marker_projection=model.phase_marker_projection, marker_indices=model.phase_marker_indices).items()),
            'The fixed coordinate chart changed on restoration')


def restore(a, contract, tmp):
    if not a.resume:
        return
    run, attempt, case, _, _ = a.resume.split('/')
    receipt = a.base / 'results' / 'runs' / run / f'extension-{attempt}-{case}' / 'run.json'
    manifest = json.loads(receipt.read_bytes())
    require(manifest['script_sha256'] == radial.sha(Path(__file__)), 'Different canonical point entry on resume')
    names = [name for name in manifest['outputs'] if name in
             ('source.json', 'canonical_natural_components.json', 'natural_references.json', 'finished.json') or
             (name.startswith(('canonical_natural_border/', 'reference_cache/', 'points/', 'G3_predictor/', 'G5_corrected/'))
              and name.endswith(('.json', '.npz')))]
    root, proof = pilot.previous.spectrum.fetch_members(a, a.resume, names, tmp)
    require(json.loads((root / 'source.json').read_bytes())['contract'] == contract, 'Different signed canonical first point')
    for name in names:
        target = a.out / safe_member(name)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / name, target)
    radial.save(a.out / 'restoration.json', dict(contract=contract, producer=a.resume,
                manifest_sha256=proof['receipt_sha256'], members=proof['members']))


def reference(a, model, membrane, bending, label, contract):
    """Cache a qualified physical reference without repeating an accepted EVD."""
    folder = a.out / 'reference_cache' / label
    folder.mkdir(parents=True, exist_ok=True)
    H = model.h * membrane + model.h**3 * bending
    identity = dict(task=contract, label=label, dimension=model.size, h_mm=model.h,
                    H_sha256=radial.digest(H), gauge_sha256=radial.digest(model.gauge),
                    border_operator_sha256=radial.sha(Path(border.__file__)))
    signature = nested.signature(identity)
    path, arrays = folder / 'reference.json', folder / 'whitening.npz'
    if path.exists():
        receipt = json.loads(path.read_bytes())
        require(receipt['contract'] == signature and receipt['identity'] == identity, 'Changed natural reference cache')
        record = receipt['assessment']
        if not record['identified']:
            return None, receipt
        require(radial.sha(arrays) == receipt['npz_sha256'], 'Changed accepted physical whitening archive')
        with np.load(arrays, allow_pickle=False) as archive:
            require(archive.files == ['W'], 'Unexpected physical whitening archive')
            W = archive['W'].copy()
        require(W.shape == (model.size, model.size - 6) and np.isfinite(W).all() and
                radial.digest(W) == record['actual_whitening_sha256'] and
                record['complete_natural_reference_sha256'] == identity['H_sha256'] and
                record['all_natural_eigenvalues_positive'] and not record['eigenvalues_clipped'] and
                record['maximum_entry_whitening_error'] < record['whitening_error_gate'] == 1.e-5 and
                record['whitened_rigid_gauge_inf'] < record['rigid_gauge_gate'] == 1.e-8 and
                record['actual_whitened_natural_eigenvalue_range'][0] > 0,
                'Incomplete accepted physical reference qualification')
        model._reference, model.whitening = H, W
        model.whitening_min = model.last_whitened_min = record['actual_whitened_natural_eigenvalue_range'][0]
    else:
        W, record = border.install_reference(model, membrane, bending)
        receipt = dict(contract=signature, identity=identity, assessment=record, accepted_EVD_recomputed=False)
        if W is not None:
            sweeps.write_npz(arrays, W=W)
            receipt.update(npz_sha256=radial.sha(arrays))
        radial.save(path, receipt)
    # The retained canonical class normally computes its own Cholesky chart.
    # Use the exact hash-bound chart just assessed above in both control solvers.
    if W is not None:
        model.whitener = MethodType(full.FixedMaterialPhaseGrid.whitener, model)
    return W, receipt


def work(a, p, tmp):
    require(p['size'] == 'H150' and p['h_mm'] == .6 and p['degree'] == 5 and
            p['stationarity_gate'] == radial.GATE and p['phase_history_step'] == 1,
            'Different physical first-point request')
    for name, checksum in p['operators'].items():
        require(radial.sha(a.base / 'scripts' / name) == checksum, 'Changed canonical point operator ' + name)
    gp, docs, chart, candidate, proof = qualified_geometry(a, p, tmp)
    original = geom.load_signed(a.base, gp['original_pilot_plan'], gp['original_pilot_plan_sha256'])
    anchor = geom.load_signed(a.base, original['original_anchor_plan'], original['original_anchor_plan_sha256'])
    explicit = p.get('explicit_native_frame')
    if explicit is None:
        old0, basis, old, retained, native_identity = native_replay.restore_hierarchy(a, anchor, docs)
    else:
        require(p['initial_state'] == 'natural_A_to_direct_material_F5',
                'An old coefficient candidate cannot be imported into distinct explicit coordinates')
        old0, basis, old, retained, native_identity = explicit_frame.restore_hierarchy(a, anchor, docs, explicit)
    model, chart_proof, restored_chart = full.build(retained, saved=chart)
    require(model is not None and model.size == 3009 and model.h == .6 and model.scale == 1 and
            chart_proof['identified'] and np.array_equal(model.parent_indices, np.arange(2985)),
            'Different canonical fixed material model')
    rules = [radial.RadialRule(old._geom, *rule) for rule in radial.RULES]
    if explicit is not None:
        explicit_frame.attach_chart(a, model, chart_proof, native_identity)
        candidate = model.phase_seed(5.)
    verify_source_identity(model, rules, docs, chart, native_identity if explicit is not None else None)
    contract = nested.signature(dict(plan=a.plan_sha, entry=radial.sha(Path(__file__)),
        operators=p['operators'], geometry_producer=p['qualified_geometry'],
        physical_rules=[r.meta for r in rules], actual_candidate=radial.digest(candidate),
        original_metric=original['actual_natural_metric'], chart=chart_proof['chart_sha256'],
        explicit_native_frame=explicit))
    restore(a, contract, tmp)
    finished = a.out / 'finished.json'
    if finished.exists():
        done = json.loads(finished.read_bytes())
        require(done['contract'] == contract, 'Different completed first-point contract')
        if done.get('source_stationarity_both'):
            point = a.out / safe_member(done['result'])
            require(radial.sha(point) == done['result_sha256'], 'Changed completed canonical point')
            result = json.loads(point.read_bytes())
            require(radial.sha(a.out / safe_member(result['field']['member'])) == result['field']['npz_sha256'],
                    'Changed completed canonical coefficient archive')
            return
    radial.save(a.out / 'source.json', dict(contract=contract, parameter_sha256=a.plan_sha,
        operators=p['operators'], qualified_geometry=p['qualified_geometry'], restored_geometry_members=proof['members'],
        fixed_dictionary_chart=chart_proof, native_coordinate_replay=native_identity,
        physical_rules=[r.meta for r in rules],
        n_coeff=model.size, retained_canonical_dimension=retained.size, original_bulk_dimension=old.basis.size,
        actual_candidate_sha256=radial.digest(candidate), candidate_is_exact_legacy_embedding=False,
        candidate_origin=('analytic_F5_from_natural_A' if explicit is not None else 'saved_geometry_candidate'),
        explicit_native_frame=explicit,
        old_legacy_natural_extra_blocks_reused=False, fixed_dictionary_for_all_phases=True,
        geometry_energy_integrals_repeated=0, complete_deformed_stability_classification=False))
    numeric, outline = pilot.previous.axes(old0, basis, rules)
    hs = sorted(case['h_mm'] for case in anchor['cases'])
    if explicit is None:
        cm, cb, metric = pilot.inputs.saved_metric(a, original, original['original_anchor_plan_sha256'], old0,
            radial.SplitQuadrature(old0, rules[0], False), numeric, outline, hs, tmp)
    else:
        cm, cb, metric = explicit_frame.accepted_bulk_components(a, original,
            original['original_anchor_plan_sha256'], old0, numeric, outline, tmp)
    origin = dict(original_pilot_plan_sha256=gp['original_pilot_plan_sha256'],
                  original_anchor_plan_sha256=original['original_anchor_plan_sha256'], metric=metric,
                  qualified_geometry=p['qualified_geometry'], full_physical_source_rule=rules[0].meta)
    cm_new, cb_new, natural = border.source_components(a, model, cm, cb, rules[0], origin, docs['finished.json'],
        coordinate_frame=native_identity if explicit is not None else None)
    del cm, cb
    W, new_reference = reference(a, model, cm_new, cb_new, 'full_F5', contract)
    retained_W, retained_reference = reference(a, retained, cm_new[:2985, :2985], cb_new[:2985, :2985],
                                               'retained_canonical_F15', contract)
    radial.save(a.out / 'natural_references.json', dict(contract=contract, full=new_reference,
                retained=retained_reference, physical_component_receipt_sha256=radial.sha(a.out/'canonical_natural_components.json'),
                deformed_stability_assessed=False))
    del cm_new, cb_new
    if W is None or retained_W is None:
        radial.save(finished, dict(contract=contract, status='physical_natural_reference_unresolved',
                    source_stationarity_both=False, equilibrium_assessed=False, deformed_stability_assessed=False))
        return
    opts = SimpleNamespace(stationarity=radial.GATE, maxiter=0)
    solver, retained_solver = radial.PathSolver(model, opts), radial.PathSolver(retained, opts)
    row = dict(degree=5., target_mm=None)
    start = corrector.seed(model, solver, row, candidate)
    parent = dict(kind='qualified_canonical_transfer_of_actual_one_F5', geometry=p['qualified_geometry'],
                  actual_original_field=gp['actual_one_F5']['field'], candidate_sha256=radial.digest(candidate),
                  actual_natural_A_ancestry_preserved=True, exact_displacement_embedding=False)
    if explicit is not None:
        parent = dict(kind='natural_A_to_direct_material_F5', natural_A_degree=0., target_degree=5.,
            natural_A_x_sha256=radial.digest(np.zeros(model.size)),
            analytic_F5_seed_sha256=radial.digest(candidate), explicit_native_frame=explicit,
            actual_natural_A_ancestry_preserved=True, old_coefficient_candidate_imported=False)
    node = nested.signature(dict(task=contract, degree=5., actual_parent=parent))
    folder = a.out / 'points' / 'H150_h060_first5_canonical_F5'
    folder.mkdir(parents=True, exist_ok=True)
    rec = dict(contract=node, original=dict(physical_degree=5., parent=parent,
                original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
               initial_projected_start_sha256=radial.digest(start), history=[])
    q = pilot.RememberedMaterialRule(radial.SplitQuadrature(model, rules[0], False), model)
    v = dict(model=model, solver=solver, old=retained_solver, row=row, h=.6, x=start)
    a.current_G3_layout = nested.signature(dict(rule=rules[0].meta, layout=sweeps.bank.layout(model), h=.6))
    pre = None
    valid = False
    progress = folder / 'progress.json'
    if not progress.exists():
        pre = fields.physical(a, a.out/'G3_predictor', model, rules[0], contract, dict(point=v))['point']
        observation, valid = shared.row_status(model, retained_solver, solver, v, start, pre)
        rec.update(projected_predictor_G3=observation, projected_predictor_G3_valid=valid)
    settled = progress.exists() and json.loads(progress.read_bytes())['status'] in (
        'G3_assessed', 'G3_line_search_stalled', 'G3_physical_check_failed')
    native_zero = None
    if not valid and not settled:
        native_zero = native_preconditioner(a, model, contract)
    x, rec = corrector.correct(a, folder, rec, start, row, solver, retained_solver, q, native_zero, pre)
    low_force = saved_force(a, folder, 'G3', x, node)
    if low_force is not None:
        pass
    elif pre is not None and radial.digest(x) == pre['identity']:
        low_force = pre['gradient']
    elif getattr(q, 'last', (None, None))[0] == radial.digest(x):
        low_force = q.last[1]
    else:
        _, low_force, _ = q.evaluate(x)
    low = force_record(a, folder, 'G3', x, low_force, node)
    fine = fields.physical(a, a.out/'G5_corrected', model, rules[1], contract,
                           dict(point=dict(x=x, h=.6)))['point']
    high, good = shared.row_status(model, retained_solver, solver, v, x, fine)
    high_force = force_record(a, folder, 'G5', x, fine['gradient'], node)
    original_point = saved_one_F5_document(a, gp, tmp)
    result = dict(schema='q151-actual-canonical-F5-first-point-v1', contract=contract, node_contract=node,
        label='H150_h060_first5_canonical_F5', size='H150', scale=1., h_mm=.6, degree=5., control=row,
        n_coeff=model.size, C0_mm=model.natural_C, material_ring_q=model.grid.q[model.rings].tolist(),
        actual_previous_parent=parent, field=rec['field'], G3=rec['G3'], G5=high, G3_force=low, G5_force=high_force,
        G3_status=rec['status'], source_stationarity_both=bool(rec['G3_valid'] and good),
        source_quadrature=paths.separate(rec['G3'], high, row), natural_component_contract=natural['contract'],
        actual_one_F5_to_canonical_F5=paths.separate(original_point['G5'], high, row),
        comparison_preserves_original_point_document=gp['actual_one_F5']['document_sha256'],
        comparison_is_between_distinct_physical_dictionaries=True,
        retained_force_space='The genuine retained canonical F15 columns; the original helper calls these old_L1.',
        full_phase_cycle_complete=False, phase_density_convergence_complete=False,
        complete_deformed_stability_classification=False, old_legacy_field_exactly_embedded=False)
    target = folder / 'point_result.json'
    radial.save(target, result)
    radial.save(finished, dict(contract=contract, status='actual_first_point_assessed',
        source_stationarity_both=result['source_stationarity_both'], result=str(target.relative_to(a.out)),
        result_sha256=radial.sha(target), field=rec['field'], full_phase_history_complete=False,
        phase_density_convergence_complete=False, deformed_stability_assessed=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache', 'grid-dir', 'out', 'plan'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--max-steps', type=int, default=65)
    parser.add_argument('--resume')
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base/a.plan
    require(radial.sha(a.plan) == a.plan_sha and np.isfinite(a.minutes) and a.minutes > 0 and a.max_steps > 0,
            'Invalid signed canonical physical request')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            work(a, json.loads(a.plan.read_bytes()), Path(temporary))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json', dict(status='time_budget', reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json', dict(status='failed', exception=type(exc).__name__, reason=str(exc)))
        raise


if __name__ == '__main__':
    main()
