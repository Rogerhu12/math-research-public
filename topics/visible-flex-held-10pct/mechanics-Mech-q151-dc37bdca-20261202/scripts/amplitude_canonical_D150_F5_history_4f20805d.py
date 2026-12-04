"""Continue D150/.6 from its own natural A in the fixed canonical F5 space.

The accepted H150 producer supplies geometry and natural unit tensors. An
explicit homothety defines D150 coordinates and its own physical natural maps;
no H150 equilibrium is relabelled as a D150 equilibrium.
"""
import amplitude_exact_native_runtime_4f20805d as exact_runtime
if __name__ == "__main__":
    exact_runtime.ensure_runtime(__file__)

import argparse
from copy import copy
import csv
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_actual_canonical_F5_first_point_4f20805d as first
import amplitude_canonical_thickness_reference_4f20805d as thickness
import amplitude_canonical_F5_thickness_history_4f20805d as inherited
import amplitude_canonical_D150_homothety_4f20805d as homothety

pilot, canonical, full, border = first.pilot, first.canonical, first.full, first.border
radial, geom, nested, sweeps = first.radial, first.geom, first.nested, first.sweeps
fields, shared, paths, corrector = first.fields, first.shared, first.paths, first.corrector
require, safe = first.require, first.safe_member


def manifest_for(a, producer):
    run, attempt, case, _, _ = producer.split('/')
    path = a.base / 'results' / 'runs' / run / f'extension-{attempt}-{case}' / 'run.json'
    return path, json.loads(path.read_bytes())


def copy_member(root, a, name, expected):
    source, target = root / safe(name), a.out / safe(name)
    require(radial.sha(source) == expected, 'Changed incoming member ' + name)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        require(radial.sha(target) == expected, 'Conflicting saved member ' + name)
    else:
        shutil.copy2(source, target)


def incoming(a, p, tmp):
    spec = p['first_point']
    plan = geom.load_signed(a.base, p['first_point_plan'], p['first_point_plan_sha256'])
    for name, checksum in plan['operators'].items():
        require(radial.sha(a.base / 'scripts' / name) == checksum,
                'Changed first-point dependency ' + name)
    mf_path, mf = manifest_for(a, spec['producer'])
    require(radial.sha(mf_path) == spec['manifest_sha256'] and
            mf['source_sha'] == spec['source_commit'] and
            mf['script_sha256'] == spec['entry_sha256'] == radial.sha(Path(first.__file__)),
            'Different completed first-point producer')
    heads = ['source.json', 'finished.json', 'natural_references.json',
             'canonical_natural_components.json', spec['document']]
    root, proof = pilot.previous.spectrum.fetch_members(a, spec['producer'], heads, tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            proof['members'][spec['document']] == spec['document_sha256'],
            'Changed actual first-point documents')
    docs = {name: json.loads((root / safe(name)).read_bytes()) for name in heads}
    source, done, point = docs['source.json'], docs['finished.json'], docs[spec['document']]
    require(source['contract'] == done['contract'] == point['contract'] == spec['contract'] and
            source['parameter_sha256'] == p['first_point_plan_sha256'] and
            source['operators'] == plan['operators'] and
            source['qualified_geometry'] == plan['qualified_geometry'] and
            done['status'] == 'actual_first_point_assessed' and done['source_stationarity_both'] and
            done['result'] == spec['document'] and done['result_sha256'] == spec['document_sha256'] and
            done['field'] == point['field'] == spec['field'] and
            point['h_mm'] == .6 and point['size'] == 'H150' and point['scale'] == 1. and
            point['degree'] == 5. and point['n_coeff'] == 3009 and point['source_stationarity_both'] and
            point['actual_previous_parent']['actual_natural_A_ancestry_preserved'],
            'The signed first point has not reached both physical source stationarity checks')
    natural = docs['canonical_natural_components.json']
    require(natural['source_blocks'] == 328 and natural['new_physical_columns'] == 39 and
            natural['reused_bulk_columns'] == 2970 and natural['physical_natural_reference_constructed'] and
            point['natural_component_contract'] == natural['contract'],
            'Incomplete actual canonical natural components')
    refs = docs['natural_references.json']
    require(refs['contract'] == source['contract'] and
            refs['physical_component_receipt_sha256'] == proof['members']['canonical_natural_components.json'] and
            refs['full']['assessment']['identified'] and refs['retained']['assessment']['identified'],
            'The first-point physical natural references are not qualified')
    names = [name for name in mf['outputs'] if
             name.startswith(('canonical_natural_border/', 'reference_cache/')) and
             name.endswith(('.json', '.npz'))]
    names += [spec['field']['member'], 'canonical_natural_components.json', 'natural_references.json']
    root, arrays = pilot.previous.spectrum.fetch_members(a, spec['producer'], sorted(set(names)), tmp)
    require(arrays['receipt_sha256'] == spec['manifest_sha256'] and
            arrays['members'][spec['field']['member']] == spec['field']['npz_sha256'],
            'Changed actual first-point state or natural arrays')
    for name in sorted(set(names)):
        copy_member(root, a, name, arrays['members'][name])
    initial = a.out / 'initial'
    initial.mkdir(exist_ok=True)
    for name, doc in [('source.json', source), ('finished.json', done), ('point_result.json', point)]:
        radial.save(initial / name, doc)
    x = nested.checked_x(a.out / safe(spec['field']['member']), spec['field']['x_sha256'], point['node_contract'])
    require(x.shape == (3009,) and np.isfinite(x).all(), 'Invalid first-point coefficients')
    return plan, docs, point, x, dict(producer=spec['producer'], manifest_sha256=spec['manifest_sha256'],
                                    source_contract=source['contract'], restored_members=arrays['members'])


def inherit_target_reference(a, p, temporary, physical_contract):
    spec = p.get('target_reference')
    if spec is None:
        return None
    path, mf = inherited.manifest_for(a, spec['producer'])
    require(radial.sha(path) == spec['manifest_sha256'] and
            mf['source_sha'] == spec['source_commit'] and
            mf['script_sha256'] == spec['entry_sha256'] == radial.sha(Path(__file__)),
            'Different accepted D150 target-reference producer')
    names = [n for n in mf['outputs'] if n in ('source.json', 'D150_homothety.json') or
             (n.startswith(('thickness_reference_cache/', 'D150_native/')) and n.endswith(('.json', '.npz')))]
    root, proof = pilot.previous.spectrum.fetch_members(a, spec['producer'], names, temporary)
    source = json.loads((root/'source.json').read_bytes())
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and source['size'] == 'D150' and
            source['scale'] == p['scale'] and source['h_mm'] == p['h_mm'] and
            source['target_reference_contract'] == physical_contract and
            source['target_thickness_references']['full']['assessment']['identified'] and
            source['target_thickness_references']['retained']['assessment']['identified'],
            'The accepted D150 natural maps belong to a different physical coordinate system')
    for name in names:
        if name != 'source.json':
            copy_member(root, a, name, proof['members'][name])
    return dict(producer=spec['producer'], manifest_sha256=spec['manifest_sha256'],
                restored_reference_members={n: proof['members'][n] for n in names if n != 'source.json'},
                equilibrium_fields_imported=0)


def mapping_identity(record):
    # Fresh rounding diagnostics are checked against the existing physical
    # tolerances by scaled_geometry. They are not the coordinate identity.
    diagnostics = {'registration_weight_error', 'physical_gauge_row_error',
                   'physical_control_row_error', 'natural_control_offset_error_mm'}
    return {k: (mapping_identity(v) if k == 'parent' and v is not None else v)
            for k, v in record.items() if k not in diagnostics}


def prepared_model(a, plan, docs, tmp, target_h):
    p = a.D150_parameters
    source_H, _, _, rules, chart, geometry_proof, replay = inherited.prepared_model(
        a, plan, docs, tmp, .6)
    ratio = p['scale']
    model, mapping = homothety.scaled_geometry(source_H, ratio, target_h)
    reference_contract = nested.signature(dict(source_contract=docs['source.json']['contract'],
        size='D150', scale=ratio, h_mm=target_h,
        displacement_coordinates='B_D=B_H; x_D=s*x_H',
        homothety_operator=radial.sha(Path(homothety.__file__)),
        reference_operator=radial.sha(Path(thickness.__file__)),
        source_component_contract=docs['canonical_natural_components.json']['contract'],
        fixed_H_chart=chart))
    restored = inherit_target_reference(a, p, tmp, reference_contract)
    audit_path = a.out/'D150_homothety.json'
    if audit_path.exists():
        audit = json.loads(audit_path.read_bytes())
        require(audit['reference_contract'] == reference_contract and
                mapping_identity(audit['mapping']) == mapping_identity(mapping) and
                audit['helper_sha256'] == radial.sha(Path(homothety.__file__)),
                'Different saved physical D150 homothety')
    else:
        audit = dict(reference_contract=reference_contract, mapping=mapping,
                     helper_sha256=radial.sha(Path(homothety.__file__)),
                     physical_observations=homothety.physics_probe(source_H, model, rules))
        radial.save(audit_path, audit)
    cm_H, cb_H = homothety.accepted_H_units(a, docs, tmp)
    cm_D, cb_D = cm_H, cb_H/ratio**2
    W, full_reference = thickness.reference(a, model, cm_D, cb_D, source_H.whitening,
        docs['natural_references.json']['full'], 'full_F5_D150', reference_contract)
    retained = model.parent
    lower_W, lower_reference = thickness.reference(a, retained, cm_D[:2985, :2985],
        cb_D[:2985, :2985], source_H.parent.whitening,
        docs['natural_references.json']['retained'], 'retained_canonical_F15_D150', reference_contract)
    require(W is not None and lower_W is not None,
            'D150 physical natural reference did not pass its existing full-rank gates')
    model.target_thickness_references = dict(full=full_reference, retained=lower_reference)
    model.target_reference_contract = reference_contract
    model.D150_homothety = dict(document='D150_homothety.json', sha256=radial.sha(audit_path),
                               inherited_target_reference=restored)
    model.D150_phase_coordinate_map = dict(
        H_chart=chart, coefficient_scale=ratio,
        marker_projection_sha256=radial.digest(model.phase_marker_projection),
        phase_transform_sha256=radial.digest(model.phase_transform),
        phase_inverse_sha256=radial.digest(model.phase_inverse))
    options = SimpleNamespace(stationarity=radial.GATE, maxiter=0)
    return model, radial.PathSolver(model, options), radial.PathSolver(retained, options), rules, chart, geometry_proof, replay


def previous_D150_point(a, p):
    spec = p['previous_one_F5_point']
    doc = geom.load_signed(a.base, spec['path'], spec['sha256'])
    require(doc['size'] == 'D150' and doc['h_mm'] == .6 and doc['scale'] == p['scale'] and
            doc['degree'] == 5 and doc['n_coeff'] == 2986 and doc['source_stationarity_both'] and
            doc['new_control_step_started_at_A'],
            'Different accepted D150 one-F5 comparison point')
    return doc


def restore(a, contract, tmp, identity):
    if not a.resume:
        return
    _, mf = manifest_for(a, a.resume)
    require(mf['script_sha256'] == radial.sha(Path(__file__)), 'Different phase-history entry on resume')
    require('history_identity.json' in mf['outputs'], 'No signed target work exists in this resume producer')
    names = [n for n in mf['outputs'] if n in ('history_identity.json', 'source.json', 'path_summary.json', 'phase_history.csv', 'D150_homothety.json') or
             (n.startswith(('points/cycle_', 'source_fields/', 'reference_cache/native_preconditioner/',
                            'thickness_reference_cache/', 'D150_native/'))
              and n.endswith(('.json', '.npz')))]
    root, proof = pilot.previous.spectrum.fetch_members(a, a.resume, names, tmp)
    require(json.loads((root / 'history_identity.json').read_bytes()) == identity and
            identity['contract'] == contract, 'Different actual material phase history on resume')
    for name in names:
        copy_member(root, a, name, proof['members'][name])
    radial.save(a.out / 'restoration.json', dict(contract=contract, producer=a.resume,
                manifest_sha256=proof['receipt_sha256'], restored_members=proof['members']))


def schedule(step):
    require(step in (5., 2.5), 'Use the recorded adjacent phase increments')
    n = int(round(180. / step))
    return [i * step for i in range(n + 1)] + [i * step for i in range(n - 1, -1, -1)]


def point_record(a, path, expected_contract):
    doc = json.loads(path.read_bytes())
    require(doc['contract'] == expected_contract, 'Different completed history point')
    field = doc['field']
    require(radial.sha(a.out / safe(field['member'])) == field['npz_sha256'], 'Changed completed history state')
    x = nested.checked_x(a.out / safe(field['member']), field['x_sha256'], doc['node_contract'])
    return doc, x


def table_row(index, degree, nout, doc, document, digest):
    q = doc['G5']
    return dict(index=index, degree=degree, leg='out' if index <= nout else 'return',
        document=document, document_sha256=digest, field=doc['field'],
        node_contract=doc['node_contract'], source_stationarity_both=doc['source_stationarity_both'],
        C_mm=q['C_mm'], C_over_C0=q['C_over_C0'], total_J=q['total_J'], membrane_J=q['membrane_J'],
        bending_J=q['bending_J'], torque_Nm=q['torque_Nm'], membrane_peak_abs=q['quadrature_mid_abs'],
        exterior_peak_abs=q['quadrature_exterior_abs'], interior_peak_abs=q['quadrature_interior_abs'],
        maximum_surface_abs=q['maximum_surface_abs'], source_quadrature=doc['source_quadrature'])


def save_summary(a, contract, rows, degrees, stop=None):
    complete = len(rows) == len(degrees) and all(r['source_stationarity_both'] for r in rows)
    result = dict(contract=contract, status='source_stationary_history_complete' if complete else 'incomplete',
        expected_degrees=degrees, actual_rows=rows, completed_points=len(rows), stop=stop,
        full_control_history_complete=complete, phase_step_convergence_complete=False,
        complete_deformed_stability_classification=False, full_space_convergence_complete=False,
        no_uncomputed_tail_reused=True)
    radial.save(a.out / 'path_summary.json', result)
    columns = ['index', 'degree', 'leg', 'C_mm', 'C_over_C0', 'total_J', 'membrane_J', 'bending_J', 'torque_Nm',
               'membrane_peak_abs', 'exterior_peak_abs', 'interior_peak_abs', 'maximum_surface_abs',
               'source_stationarity_both', 'document', 'document_sha256']
    with (a.out / 'phase_history.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def work(a, p, tmp):
    target_h = float(p['h_mm'])
    require(p['size'] == 'D150' and target_h == .6 and p['stationarity_gate'] == radial.GATE and
            p['fixed_material_dictionary'] == 'canonical_F5' and not p['pointwise_displacement_constraints'],
            'Different physical phase-history request')
    geometry_parameters = geom.load_signed(a.base, p['geometry_parameters'], p['geometry_parameters_sha256'])
    require(p['scale'] == geometry_parameters['D150_over_H150'] and
            geometry_parameters['material'] == dict(E_MPa=1300, nu=.38),
            'Different physical D150 dimension or material')
    a.D150_parameters = p
    comparator = previous_D150_point(a, p)
    for name, checksum in p['operators'].items():
        require(radial.sha(a.base / 'scripts' / name) == checksum, 'Changed phase-history operator ' + name)
    require(p['operators'].get(Path(thickness.__file__).name) == radial.sha(Path(thickness.__file__)),
            'The target-thickness reference operator must be signed in this request')
    step = float(p['phase_step_degrees'])
    degrees = schedule(step)
    require(p['degrees'] == degrees, 'Changed loading and unloading order')
    plan, docs, initial_point, first_x, proof = incoming(a, p, tmp)
    # The accepted producer supplies the physical geometry and natural tensor.
    # Restore this job's signed prefix before looking for its thickness-specific
    # reference so a resumed run does not repeat an accepted factorization.
    contract = nested.signature(dict(plan=a.plan_sha, entry=radial.sha(Path(__file__)), operators=p['operators'],
        natural_reference_producer=p['first_point'],
        fixed_chart=docs['source.json']['fixed_dictionary_chart'], degrees=degrees,
        physical_rules=docs['source.json']['physical_rules']))
    identity = dict(contract=contract, parameter_sha256=a.plan_sha,
        entry_sha256=radial.sha(Path(__file__)), natural_reference_producer=p['first_point'],
        size='D150', scale=p['scale'], h_mm=target_h, expected_degrees=degrees)
    restore(a, contract, tmp, identity)
    # Save the minimal signed identity before either target factorization. It
    # remains sufficient to resume a completed full map while the retained map
    # is unfinished; a complete source.json is not needed for that recovery.
    radial.save(a.out / 'history_identity.json', identity)
    model, solver, lower_solver, rules, chart, geometry_proof, replay = prepared_model(
        a, plan, docs, tmp, target_h)
    require(initial_point['material_ring_q'] == model.grid.q[model.rings].tolist() and
            abs(initial_point['C0_mm']*p['scale']-model.natural_C) <= 1.e-12 and model.h == target_h and
            abs(comparator['C0_mm']-model.natural_C) <= 1.e-9 and
            comparator['material_ring_q'] == model.grid.q[model.rings].tolist(),
            'Different physical amplitude definition or target thickness')
    require(contract == nested.signature(dict(plan=a.plan_sha, entry=radial.sha(Path(__file__)),
        operators=p['operators'], natural_reference_producer=p['first_point'], fixed_chart=chart,
        degrees=degrees, physical_rules=[r.meta for r in rules])),
        'The restored history has different material coordinates or source rules')
    radial.save(a.out / 'source.json', dict(contract=contract, parameter_sha256=a.plan_sha,
        operators=p['operators'], natural_reference_producer=p['first_point'], source_restoration=proof,
        geometry_producer=plan['qualified_geometry'], geometry_restoration=geometry_proof,
        fixed_dictionary_chart=chart, dictionary_replay_diagnostics=replay,
        explicit_native_frame=plan.get('explicit_native_frame'),
        n_coeff=model.size, size='D150', scale=p['scale'], h_mm=target_h,
        source_equilibrium_h_mm=.6, first_equilibrium_reused=False,
        own_D150_natural_A_ancestry=True, previous_one_F5_comparison=p['previous_one_F5_point'],
        D150_homothety=model.D150_homothety, D150_phase_coordinate_map=model.D150_phase_coordinate_map,
        target_reference_contract=model.target_reference_contract,
        target_thickness_references=model.target_thickness_references,
        degrees=degrees, physical_rules=[r.meta for r in rules], native_whitening_reused_only_for_same_size_and_h=True,
        exact_runtime_selection=json.loads((a.out/'native_runtime_selection.json').read_bytes()),
        accepted_natural_tensors_recomputed=0, accepted_natural_eigendecompositions_recomputed=0,
        accepted_geometry_audits_repeated=0, fine_history_has_own_actual_parents=step == 2.5))
    nout = int(180. / step)
    zero = np.zeros(model.size)
    rows = [dict(index=0, degree=0., leg='out', C_mm=model.natural_C, C_over_C0=1.,
        total_J=0., membrane_J=0., bending_J=0., torque_Nm=0., membrane_peak_abs=0., exterior_peak_abs=0.,
        interior_peak_abs=0., maximum_surface_abs=0., source_stationarity_both=True,
        field=dict(analytic_undeformed_A=True, x_sha256=radial.digest(zero)), node_contract='analytic_X_equals_A',
        document=None, document_sha256=None, exact_model_identity='X=A')]
    parent_x = zero
    start_index = 1
    a.current_G3_layout = nested.signature(dict(rule=rules[0].meta, layout=sweeps.bank.layout(model), h=target_h))
    q = pilot.RememberedMaterialRule(radial.SplitQuadrature(model, rules[0], False), model)
    native_zero = None
    native_args = copy(a)
    native_args.out = a.out / 'D150_native'
    native_contract = model.target_reference_contract
    for index in range(start_index, len(degrees)):
        degree = degrees[index]
        row = dict(degree=degree, target_mm=None)
        parent = dict(index=index - 1, degree=degrees[index - 1], field=rows[-1]['field'],
                      node_contract=rows[-1]['node_contract'], document_sha256=rows[-1]['document_sha256'])
        node = nested.signature(dict(task=contract, index=index, control=row, actual_parent=parent))
        folder = a.out / 'points' / f'cycle_{index:03d}'
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / 'point_result.json'
        if destination.exists():
            point = json.loads(destination.read_bytes())
            require(point['contract'] == contract and point['node_contract'] == node and
                    point['actual_previous_parent'] == parent and
                    point['index'] == index and point['degree'] == degree, 'Changed accepted path ancestry')
            if point['source_stationarity_both']:
                point, x = point_record(a, destination, contract)
                rows.append(table_row(index, degree, nout, point, str(destination.relative_to(a.out)),
                                      radial.sha(destination)))
                parent_x = x
                continue
            terminal = point['G3_status'] in (
                'G3_line_search_stalled', 'G3_physical_check_failed', 'G3_assessed')
            if terminal:
                point_record(a, destination, contract)
                save_summary(a, contract, rows, degrees, dict(status='unchanged_physical_stop_preserved',
                    index=index, document=str(destination.relative_to(a.out)),
                    document_sha256=radial.sha(destination), G3_status=point['G3_status'],
                    same_state_source_checks_repeated=0))
                return
            # A resumed iterate may supersede the old unresolved point's array.
            # Its signed result remains in the previous artifact, not as a stale new result.
            destination.unlink()
        save_summary(a, contract, rows, degrees, dict(status='point_in_progress', index=index))
        if time.monotonic() >= a.deadline:
            save_summary(a, contract, rows, degrees, dict(status='time_budget_before_point', index=index))
            raise TimeoutError('Saved the actual phase-history prefix before the next control')
        predictor = model.phase_seed(degree) if index == 1 and step == 5. else parent_x
        start = corrector.seed(model, solver, row, predictor)
        rec = dict(contract=node, original=dict(index=index, physical_degree=degree, parent=parent,
                   original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
                   initial_projected_start_sha256=radial.digest(start), history=[])
        item = dict(model=model, solver=solver, old=lower_solver, row=row, h=target_h, x=start)
        pre, valid = None, False
        progress = folder / 'progress.json'
        if not progress.exists():
            pre = fields.physical(a, a.out / 'source_fields' / 'G3', model, rules[0], contract,
                                  dict(point=item))['point']
            observation, valid = shared.row_status(model, lower_solver, solver, item, start, pre)
            rec.update(projected_predictor_G3=observation, projected_predictor_G3_valid=valid)
        settled = progress.exists() and json.loads(progress.read_bytes())['status'] in (
            'G3_assessed', 'G3_line_search_stalled', 'G3_physical_check_failed')
        if not valid and not settled and native_zero is None:
            native_zero = first.native_preconditioner(native_args, model, native_contract)
        x, rec = corrector.correct(a, folder, rec, start, row, solver, lower_solver, q, native_zero, pre)
        low_force = first.saved_force(a, folder, 'G3', x, node)
        if low_force is None:
            if pre is not None and radial.digest(x) == pre['identity']:
                low_force = pre['gradient']
            elif getattr(q, 'last', (None, None))[0] == radial.digest(x):
                low_force = q.last[1]
            else:
                _, low_force, _ = q.evaluate(x)
        low = first.force_record(a, folder, 'G3', x, low_force, node)
        fine = fields.physical(a, a.out / 'source_fields' / 'G5', model, rules[1], contract,
                               dict(point=dict(x=x, h=target_h)))['point']
        high, good = shared.row_status(model, lower_solver, solver, item, x, fine)
        high_force = first.force_record(a, folder, 'G5', x, fine['gradient'], node)
        point = dict(schema='q151-D150-canonical-F5-actual-phase-history-v1', contract=contract, node_contract=node,
            index=index, degree=degree, size='D150', scale=p['scale'], h_mm=target_h, n_coeff=model.size,
            C0_mm=model.natural_C, material_ring_q=model.grid.q[model.rings].tolist(), control=row,
            actual_previous_parent=parent, field=rec['field'], G3=rec['G3'], G5=high,
            G3_force=low, G5_force=high_force, G3_status=rec['status'],
            source_stationarity_both=bool(rec['G3_valid'] and good),
            source_quadrature=paths.separate(rec['G3'], high, row),
            same_fixed_material_dictionary_for_every_control=True, uncomputed_tail_reused=False,
            complete_deformed_stability_classification=False)
        if index == 1 and degree == 5.:
            point['previous_one_F5_comparison'] = paths.separate(comparator['G5'], high, row)
        radial.save(destination, point)
        if not point['source_stationarity_both']:
            save_summary(a, contract, rows, degrees, dict(status='physical_source_point_unresolved', index=index,
                         document=str(destination.relative_to(a.out)), document_sha256=radial.sha(destination),
                         G3_status=rec['status'], G3_valid=rec['G3_valid'], G5_valid=good))
            return
        rows.append(table_row(index, degree, nout, point, str(destination.relative_to(a.out)), radial.sha(destination)))
        parent_x = x
        save_summary(a, contract, rows, degrees)
    save_summary(a, contract, rows, degrees)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache', 'grid-dir', 'out', 'plan'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--max-steps', type=int, default=65)
    parser.add_argument('--resume')
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    require(radial.sha(a.plan) == a.plan_sha and np.isfinite(a.minutes) and a.minutes > 0 and a.max_steps > 0,
            'Invalid signed phase-history request')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + 60. * a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            work(a, json.loads(a.plan.read_bytes()), Path(temporary))
    except TimeoutError as exc:
        radial.save(a.out / 'incomplete.json', dict(status='time_budget', reason=str(exc)))
    except Exception as exc:
        radial.save(a.out / 'incomplete.json', dict(status='failed', exception=type(exc).__name__, reason=str(exc)))
        raise


if __name__ == '__main__':
    main()
