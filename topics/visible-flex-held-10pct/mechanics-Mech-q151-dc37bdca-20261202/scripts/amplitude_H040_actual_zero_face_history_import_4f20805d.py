"""Import the measured H150 0.4 mm boundary and read its actual phase controls.

The common field is reused only while both original one-sided KKT tests pass.
Its measured tangent can be reused because the field, material, natural tensor
and source rule are unchanged. Every control still has its own actual parent.
No equilibrium at another field, continuation tail or stability sign is assumed.
"""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event
import amplitude_H040_outgoing45_actual_zero_face_4f20805d as actual_event

radial, nested, require, save = event.radial, event.nested, event.require, event.save
LABELS = ('G3', 'G5')


def checked_boundary(a, spec, history, model, rules, temporary):
    """Read the actual event, its two gradients and its original physical witness."""
    manifest, mf = history.manifest_for(a, spec['producer'])
    require(radial.sha(manifest) == spec['manifest_sha256'] and
            mf['script_sha256'] == spec['entry_sha256'] == radial.sha(Path(actual_event.__file__)) and
            mf['source_sha'] == spec['source_commit'] and mf['solver_step'] == 'success',
            'Different actual boundary producer')
    heads = ['boundary_event.json', 'boundary_identity.json', 'event/progress.json']
    fetch = history.pilot.previous.spectrum.fetch_members
    root, proof = fetch(a, spec['producer'], heads, temporary)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            proof['members']['boundary_event.json'] == spec['document_sha256'],
            'Different boundary result')
    doc = json.loads((root / heads[0]).read_bytes())
    identity = json.loads((root / heads[1]).read_bytes())
    progress = json.loads((root / heads[2]).read_bytes())
    require(identity['parameter_sha256'] == spec['parameter_sha256'] and
            identity['entry_sha256'] == spec['entry_sha256'] and
            identity['natural_reference_sha256'] == radial.digest(model._reference) and
            identity['rules'] == [rule.meta for rule in rules] and
            nested.signature(identity) == doc['event_contract'] == progress['contract'],
            'Boundary event has different material coordinates or physical source rules')
    require(doc['schema'] == 'q151-canonical-boundary-event-v1' and
            doc['processing_complete'] and doc['both_source_sections_positive'] and
            doc['correction_status'] == progress['status'] == 'G3_assessed' and
            doc['body_size'] == 'H150' and doc['h_mm'] == model.h == .4 and
            doc['degree'] == 45. and doc['physical_coefficients'] == model.size == 3009 and
            doc['natural_C0_mm'] == model.natural_C and
            doc['material_ring_q'] == model.grid.q[model.rings].tolist() and
            doc['constraint'] == event.FIXED and doc['released_phase_constraint'] == event.PHASE and
            doc['corrected_field'] == progress['field'] and
            doc['corrected_witness'] == progress['sample_witness'] and
            all(doc['source'][label]['face_pass'] and
                doc['source'][label]['one_sided_KKT_pass'] and
                doc['tangents'][label]['classification'] == 'positive' for label in LABELS),
            'The measured event has not qualified on both original source sections')
    require(progress['actual_previous_parent'] == doc['source_ancestry']['accepted_previous'],
            'Boundary correction lost the actual preceding 40-degree state')
    names = [doc['corrected_field']['member'], doc['corrected_witness']['file']]
    names += [doc['source'][label]['gradient']['member'] for label in LABELS]
    names += [doc['tangents'][label]['document'] for label in LABELS]
    root, arrays_proof = fetch(a, spec['producer'], names, temporary)
    require(arrays_proof['receipt_sha256'] == spec['manifest_sha256'],
            'Different measured boundary arrays')
    field = doc['corrected_field']
    require(arrays_proof['members'][field['member']] == field['npz_sha256'] and
            arrays_proof['members'][doc['corrected_witness']['file']] ==
            doc['corrected_witness']['sha256'], 'Changed actual boundary field or witness')
    x = nested.checked_x(root / history.safe(field['member']), field['x_sha256'], doc['event_contract'])
    history.corrector.verify_witness(SimpleNamespace(out=root), progress, model, event.PHASE, x)
    gradients, tangents = {}, {}
    for label in LABELS:
        force, tangent = doc['source'][label]['gradient'], doc['tangents'][label]
        require(force['contract'] == doc['event_contract'] and force['x_sha256'] == radial.digest(x) and
                arrays_proof['members'][force['member']] == force['npz_sha256'] and
                arrays_proof['members'][tangent['document']] == tangent['sha256'],
                'Different actual source gradient or tangent')
        with np.load(root / history.safe(force['member']), allow_pickle=False) as payload:
            require(payload.files == ['g'], 'Unexpected source-gradient payload')
            g = payload['g'].copy()
        require(g.shape == x.shape and np.isfinite(g).all() and
                radial.digest(g) == force['g_payload_sha256'], 'Changed physical source gradient')
        gradients[label] = g
        td = json.loads((root / history.safe(tangent['document'])).read_bytes())
        require(td['complete'] and td['x_sha256'] == field['x_sha256'] and
                td['rule'] == rules[LABELS.index(label)].meta and
                td['inertia_class'] == 'positive' and td['lambda_min'] == tangent['lambda_min'] and
                td['dimension'] == tangent['dimension'], 'Incomplete actual boundary tangent')
        tangents[label] = td
    return doc, x, gradients, tangents, dict(producer=spec,
        six_jet_replay=progress['resume_six_jet_relative'],
        source_members={**proof['members'], **arrays_proof['members']},
        accepted_source_gradients_recomputed=0, accepted_tangents_recomputed=0)


def section_relation(model, degree):
    """Measure the equality-row relation; use no assumed rotational symmetry."""
    off0, J0 = model.projected_equator(np.deg2rad(45.))
    off, J = model.projected_equator(np.deg2rad(degree))
    mix = np.linalg.solve(J0 @ J0.T, J0 @ J.T).T
    error = np.linalg.norm(J - mix @ J0) / max(1., np.linalg.norm(J))
    offset_error = np.max(abs(off - mix @ off0))
    require(error < 1e-10 and offset_error < 1e-8 and
            abs(np.linalg.det(mix)) > 1e-8, 'The current zero face has different equality rows')
    # At opposite rays a reversed first-variation sign changes feasibility,
    # while the fixed-S linear span and its quadratic form remain identical.
    multiple = float((J[1] @ J0[1]) / (J0[1] @ J0[1]))
    s_error = np.linalg.norm(J[1] - multiple * J0[1]) / max(1., np.linalg.norm(J[1]))
    same_s = bool(abs(multiple) > 1e-8 and s_error < 1e-10 and
                  abs(off[1] - multiple * off0[1]) < 1e-8)
    return dict(CS_row_relation=mix.tolist(), CS_row_relative_error=float(error),
        CS_offset_error_mm=float(offset_error), same_fixed_S_linear_span=same_s,
        fixed_S_row_relative_error=float(s_error))


def evaluate_control(history, model, solver, lower, degree, x, doc, gradients, tangents):
    """Assess the actual stored field on this particular original phase control."""
    row = dict(degree=degree, target_mm=None)
    relation = section_relation(model, degree)
    source, evidence = {}, {}
    for label in LABELS:
        g = gradients[label]
        raw = event.raw_from_signed(doc['source'][label]['fixed'], g, x)
        reading, passed = history.shared.row_status(model, lower, solver, dict(row=row), x, raw)
        require(max(abs(reading['C_mm']), abs(reading['S_mm']), reading['pose_error']) < 1e-8,
                'Current zero-amplitude control is not satisfied by the actual field')
        radial_read = event.tangent.radial_slope(model, solver, row, x, g)
        old_D = lower.control(degree, False)[6]
        old_radial = float(old_D[:, 0] @ g[model.parent_indices])
        positive_slope = min(radial_read['normalized_radial_derivative'], old_radial) > radial.GATE
        td = tangents[label]
        fixed_cs_positive = td['inertia_class'] == 'positive' and td['dimension'] in (3001, 3002)
        free_s_positive = td['inertia_class'] == 'positive' and td['dimension'] == 3002
        stable = bool(fixed_cs_positive and (positive_slope or
            (relation['same_fixed_S_linear_span'] and free_s_positive)))
        source[label] = reading
        evidence[label] = dict(source_stationarity=bool(passed), radial=radial_read,
            retained_normalized_radial_derivative=old_radial,
            strictly_positive_normalized_inward_slope=positive_slope,
            unchanged_field_tangent_document=doc['tangents'][label],
            tangent_reuse_valid_on_measured_current_rows=stable,
            basis_for_local_classification=('positive_inward_slope_and_positive_fixed_CS' if positive_slope
                else 'same_fixed_S_linear_span_and_positive_measured_quadratic_form'),
            classification_resolution='the original finite stationarity and tangent-sign thresholds')
    return row, source, evidence, relation, all(
        v['source_stationarity'] and v['tangent_reuse_valid_on_measured_current_rows']
        for v in evidence.values())


def import_prefix(history, a, model, solver, lower, rules, temporary, spec):
    identity = json.loads((a.out / 'history_identity.json').read_bytes())
    require(identity['h_mm'] == model.h == .4 and identity['expected_degrees'] == history.schedule(5.),
            'This boundary producer is only for its actual 5-degree history')
    contract = identity['contract']
    doc, x, gradients, tangents, proof = checked_boundary(a, spec, history, model, rules, temporary)
    require(doc['old_path_contract'] == contract, 'Different original phase-history contract')
    prior_file = a.out / 'points/cycle_008/point_result.json'
    prior, _ = history.point_record(a, prior_file, contract)
    require(prior['index'] == 8 and prior['degree'] == 40. and prior['source_stationarity_both'],
            'The original accepted prefix is missing')
    parent = dict(index=8, degree=40., field=prior['field'], node_contract=prior['node_contract'],
                  document_sha256=radial.sha(prior_file))
    require(parent == doc['source_ancestry']['accepted_previous'],
            'The boundary event belongs to another actual 40-degree parent')
    receipt = dict(schema='q151-actual-zero-face-phase-prefix-v1', physical_history_contract=contract,
        source=proof, evaluated_controls=[], completed_boundary_points=[],
        complete_control_history_inferred=False, full_space_convergence_inferred=False,
        original_failed_event_rewritten_in_its_producer=False)
    for index, degree in enumerate(identity['expected_degrees'][9:], start=9):
        # Stop before the first changed equilibrium, and let the original
        # physical corrector continue with the actual preceding state.
        folder = a.out / 'points' / f'cycle_{index:03d}'
        destination = folder / 'point_result.json'
        if destination.exists():
            existing = json.loads(destination.read_bytes())
            if index > 9 and existing.get('actual_boundary_reuse', {}).get('event') != spec:
                receipt['stop'] = dict(index=index, degree=degree, reason='existing_other_actual_point_preserved')
                break
        row, source, evidence, relation, good = evaluate_control(
            history, model, solver, lower, degree, x, doc, gradients, tangents)
        receipt['evaluated_controls'].append(dict(index=index, degree=degree, sources=evidence,
                                                 equality_rows=relation, accepted=good))
        if not good:
            receipt['stop'] = dict(index=index, degree=degree,
                reason='original_one_sided_stationarity_or_same_field_stability_not_resolved')
            require(index != 9, 'The qualified event did not reproduce on its actual original phase control')
            break
        node = nested.signature(dict(task=contract, index=index, control=row, actual_parent=parent))
        if destination.exists() and existing.get('actual_boundary_reuse', {}).get('event') == spec:
            kept, kept_x = history.point_record(a, destination, contract)
            require(kept['node_contract'] == node and kept['actual_previous_parent'] == parent and
                    kept['source_stationarity_both'] and radial.digest(kept_x) == radial.digest(x),
                    'Changed already evaluated boundary-history parent')
            point = kept
        else:
            folder.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                require(index == 9 and not existing['source_stationarity_both'] and
                        existing['field'] == doc['incoming_stopped_field'] and
                        existing['actual_previous_parent'] == parent and existing['node_contract'] == node,
                        'The imported boundary would replace an unrelated or accepted state')
                for old_path in (destination, folder / 'progress.json'):
                    if old_path.is_file():
                        archived = a.out / 'boundary_replay/original_stopped_point' / old_path.name
                        archived.parent.mkdir(parents=True, exist_ok=True)
                        if archived.exists():
                            if radial.sha(archived) != radial.sha(old_path):
                                current = json.loads(old_path.read_bytes())
                                require(old_path.name == 'progress.json' and
                                        current.get('actual_source_event') == spec and
                                        current['contract'] == node and
                                        current['field']['x_sha256'] == radial.digest(x),
                                        'Different archived physical stop')
                        else:
                            archived.write_bytes(old_path.read_bytes())
            rec = dict(contract=node,
                original=dict(index=index, physical_degree=degree, parent=parent,
                              original_ring_q=model.grid.q[model.rings].tolist()),
                actual_previous_parent=parent, initial_projected_start_sha256=radial.digest(x),
                history=[], G3=source['G3'], G3_valid=True,
                actual_source_event=spec, nonlinear_correction_repeated=False,
                G3_numeric_layout=nested.signature(dict(rule=rules[0].meta,
                    layout=history.sweeps.bank.layout(model), h=model.h)))
            history.corrector.field(a, folder, rec, x, 0, 'G3_assessed', model, row)
            forces = {label: history.first.force_record(a, folder, label, x, gradients[label], node)
                      for label in LABELS}
            point = dict(schema='q151-canonical-F5-thickness-actual-phase-history-v1',
                contract=contract, node_contract=node, index=index, degree=degree, size='H150', scale=1.,
                h_mm=model.h, n_coeff=model.size, C0_mm=model.natural_C,
                material_ring_q=model.grid.q[model.rings].tolist(), control=row,
                actual_previous_parent=parent, field=rec['field'], G3=source['G3'], G5=source['G5'],
                G3_force=forces['G3'], G5_force=forces['G5'], G3_status='G3_assessed',
                source_stationarity_both=True,
                source_quadrature=history.paths.separate(source['G3'], source['G5'], row),
                same_fixed_material_dictionary_for_every_control=True, uncomputed_tail_reused=False,
                complete_deformed_stability_classification=True,
                full_space_convergence_complete=False,
                actual_boundary_reuse=dict(event=spec, event_contract=doc['event_contract'],
                    actual_source_coefficients_sha256=radial.digest(x), current_control=relation,
                    source_and_tangent_evidence=evidence, new_nonlinear_equilibria_solved=0,
                    repeated_accepted_source_integrals=0, current_original_KKT_evaluated=True,
                    independently_uncontrolled_direction_at_C_zero_not_identified_as_lobe_orientation=True))
            save(destination, point)
        receipt['completed_boundary_points'].append(dict(index=index, degree=degree,
            document=str(destination.relative_to(a.out)), sha256=radial.sha(destination),
            x_sha256=radial.digest(x)))
        parent = dict(index=index, degree=degree, field=point['field'], node_contract=node,
                      document_sha256=radial.sha(destination))
        save(a.out / 'boundary_replay/receipt.json', receipt)
    save(a.out / 'boundary_replay/receipt.json', receipt)
    return receipt


def prepared_wrapper(history, original_prepare, spec):
    def prepare(a, plan, docs, temporary, target_h):
        result = original_prepare(a, plan, docs, temporary, target_h)
        model, solver, lower, rules = result[:4]
        import_prefix(history, a, model, solver, lower, rules, temporary, spec)
        return result
    return prepare
