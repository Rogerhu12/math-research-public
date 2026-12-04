"""Replay the complete original D150 material controls before its 45-degree event.

No historical digest is replaced. Two independently signed historical S rows
identify both full 3009-column controls. A separate long-double contraction,
the 2985-column retained view, all original 37 examples and the actual D150
40/45-degree fields are checked before the unchanged boundary correction.
"""
import ast
import hashlib
import inspect
import json
from pathlib import Path
import textwrap

import numpy as np

import amplitude_D150_outgoing45_actual_zero_face_4f20805d as original

physical, event = original.physical, original.event
radial, require, save = original.radial, original.require, original.save
ROW_GATE = 1.e-9
PROBE_ATOL, PROBE_RTOL = 2.e-13, 2.e-12


def direct_material_rows(shell):
    """Contract only the two actual rings, without position_adjoint or BLAS."""
    ld = np.longdouble
    rings = np.asarray(shell.rings)
    u = np.asarray(shell.grid.u, dtype=ld)
    H = np.asarray(shell.basis.H[0], dtype=ld)
    B = np.asarray(shell.basis.B[0][rings], dtype=ld)
    require(len(rings) == 2 and len(np.unique(rings)) == 2 and
            shell.size == shell.basis.size + len(shell.basis.extra),
            'Different two-ring material control or Cartesian layout')
    er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
    rows, offsets = [], []
    for trig in (np.cos, np.sin):
        force = er*(2*trig(2*u)/(len(u)*len(rings)))[:, None]
        angular = np.einsum('uc,um->mc', force, H, optimize=False)
        bulk = np.einsum('rmk,mc->mkc', B, angular, optimize=False).ravel()
        extras = [np.einsum('uc,ruc->', force, np.asarray(v[0, rings], dtype=ld),
                            optimize=False) for v in shell.basis.extra]
        rows.append(np.r_[bulk, np.asarray(extras, dtype=ld)])
        offsets.append(np.einsum('uc,ruc->', force,
            np.asarray(shell.grid.y0[0, rings], dtype=ld), optimize=False))
    return np.asarray(rows, dtype=float), np.asarray(offsets, dtype=float)


def differences(old, new, prefix=''):
    require(isinstance(old, dict) and isinstance(new, dict) and old.keys() == new.keys(),
            'Different physical mapping fields at '+prefix)
    found = []
    for key in old:
        name = prefix+key
        if isinstance(old[key], dict):
            found.extend(differences(old[key], new[key], name+'.'))
        elif old[key] != new[key]:
            found.append(dict(field=name, original=old[key], current=new[key]))
    return found


def signed_S_row(a, spec, source_H, tmp):
    path, mf = physical.manifest_for(a, spec['producer'])
    require(radial.sha(path) == spec['manifest_sha256'] and
            mf['source_sha'] == spec['source_commit'] and
            mf['script_sha256'] == spec['entry_sha256'] and
            mf['solver_step'] == 'success', 'Different original material-row producer')
    require(all(mf['outputs'][n]['sha256'] == h for n,h in spec['members'].items()),
            'Different signed material-row members')
    root, proof = physical.pilot.previous.spectrum.fetch_members(
        a, spec['producer'], list(spec['members']), tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            proof['members'] == spec['members'], 'Different restored material rows')
    doc = json.loads((root/spec['receipt']).read_bytes())
    require(doc['npz_sha256'] == spec['members'][spec['array']],
            'Different original tangent probe receipt')
    with np.load(root/spec['array'], allow_pickle=False) as z:
        require(set(z.files) == {'probes','gauge','harmonic','x_sha256'},
                'Incomplete original physical probe arrays')
        require(str(z['x_sha256'].item()) == spec['x_sha256'],
                'A signed control row belongs to another equilibrium')
        row, gauge = z['harmonic'].copy(), z['gauge'].copy()
        require(z['probes'].shape == (3009, 2) and
                radial.digest(z['probes']) == doc['physical_sha256'],
                'Different original full physical probes')
    require(row.shape == (1, 3009) and gauge.shape == (6, 3009) and
            np.isfinite(row).all() and np.isfinite(gauge).all() and
            radial.digest(row) == spec['harmonic_payload_sha256'] and
            radial.digest(gauge) == spec['gauge_payload_sha256'] and
            np.array_equal(gauge, source_H.gauge),
            'The historical rows do not use the complete original coordinate frame')
    current = source_H.projected_equator(np.deg2rad(spec['degree']))[1][1:]
    delta = float(np.max(np.abs(current-row)))
    require(np.allclose(current, row, atol=PROBE_ATOL, rtol=PROBE_RTOL),
            'A complete current material row differs from the original signed S row')
    return row[0], dict(degree=spec['degree'], producer=spec['producer'],
        manifest_sha256=spec['manifest_sha256'], members=spec['members'],
        original_x_sha256=spec['x_sha256'], historical_row_sha256=radial.digest(row),
        current_row_sha256=radial.digest(current), maximum_abs_difference=delta,
        original_saved_probe_atol=PROBE_ATOL, original_saved_probe_rtol=PROBE_RTOL)


def complete_mapping_replay(a, tmp, old, current, source_H, target_D):
    p = a.D150_control_replay
    audit_path = a.out/'D150_homothety.json'
    require(p['physical_control_row_gate'] == ROW_GATE and
            p['allowed_metadata_difference'] ==
            ['observables_sha256','parent.observables_sha256'],
            'The physical row gate or permitted metadata scope changed')
    require(radial.sha(audit_path) == p['historical_homothety_sha256'] and
            old['mapping']['observables_sha256'] == p['historical_full_rows_sha256'] and
            old['mapping']['parent']['observables_sha256'] ==
            p['historical_retained_rows_sha256'], 'Different historical D150 mapping')
    changed = differences(physical.mapping_identity(old['mapping']),
                          physical.mapping_identity(current))
    evidence = dict(schema='q151-D150-complete-original-control-replay-v2',
        script_sha256=radial.sha(Path(__file__)), parameter_sha256=a.plan_sha,
        historical_mapping_sha256=p['historical_homothety_sha256'],
        historical_full_rows_sha256=p['historical_full_rows_sha256'],
        historical_retained_rows_sha256=p['historical_retained_rows_sha256'],
        metadata_differences=changed, complete_control_replay_passed=False,
        original_historical_mapping_overwritten=False)
    save(a.out/'D150_complete_control_replay.json', evidence)
    require({v['field'] for v in changed}.issubset(p['allowed_metadata_difference']),
            'A geometry, gauge, natural frame or basis identity changed')
    require(source_H.size == target_D.size == 3009 and
            source_H.parent.size == target_D.parent.size == 2985 and
            np.array_equal(source_H.observables, target_D.observables) and
            np.array_equal(source_H.parent.observables, target_D.parent.observables) and
            np.array_equal(source_H.observables[:, :2985], source_H.parent.observables),
            'Different full or retained material columns')
    contractions = {}
    measured = {}
    for label, shell in [('H_full',source_H), ('H_retained',source_H.parent),
                         ('D_full',target_D), ('D_retained',target_D.parent)]:
        rows, offsets = direct_material_rows(shell)
        error = float(np.max(abs(rows-shell.observables)))
        offset_error = float(np.max(abs(offsets-shell.natural_observables)))
        require(rows.shape == (2, shell.size) and error <= ROW_GATE and
                offset_error <= ROW_GATE, 'Independent full material contraction differs: '+label)
        measured[label] = rows
        contractions[label] = dict(columns=shell.size,
            current_control_sha256=radial.digest(shell.observables),
            independently_contracted_sha256=radial.digest(rows),
            maximum_abs_column_difference=error, natural_offsets_mm=offsets.tolist(),
            maximum_abs_offset_difference_mm=offset_error)
    require([s['degree'] for s in p['signed_S_rows']] == [5.,45.],
            'The two original independent signed phases changed')
    old_rows, receipts = [], []
    for spec in p['signed_S_rows']:
        row, receipt = signed_S_row(a, spec, source_H, tmp)
        old_rows.append(row)
        receipts.append(receipt)
    phases = np.deg2rad([s['degree'] for s in p['signed_S_rows']])
    transform = np.column_stack((-np.sin(2*phases), np.cos(2*phases)))
    reconstructed = np.linalg.solve(transform, np.asarray(old_rows))
    residual = float(np.max(abs(reconstructed-source_H.observables)))
    require(residual <= ROW_GATE, 'Original two-phase rows do not recover all full controls')
    historical = json.loads((a.out/'archived_harmonic_control_replay.json').read_bytes())
    require(len(historical['raw_material_examples']) == 37 and
            historical['coordinate_capture'] == a.archived_material[2]['capture_sha256'] and
            historical['max_abs_control_difference_mm'] <= 1.e-8 and
            historical['max_abs_gauge_row_difference'] <= 1.e-8,
            'The original 37 material examples do not replay')
    for values in historical['first_loaded_field'].values():
        require(max(map(abs, values['difference_mm'])) <= 1.e-8,
                'The actual first loaded field changed its material controls')
    array_path = a.out/'D150_complete_control_rows.npz'
    np.savez_compressed(array_path, current_full=source_H.observables,
        current_retained=source_H.parent.observables,
        independent_full=measured['H_full'], independent_retained=measured['H_retained'],
        historical_S=np.asarray(old_rows), historical_reconstruction=reconstructed)
    require(radial.sha(audit_path) == p['historical_homothety_sha256'],
            'The original D150 mapping was modified')
    evidence.update(complete_control_replay_passed=True, contractions=contractions,
        signed_historical_rows=receipts, full_columns=3009, retained_columns=2985,
        reconstruction_condition=float(np.linalg.cond(transform)),
        reconstruction_maximum_abs_column_difference=residual,
        reconstruction_sha256=radial.digest(reconstructed),
        historical_full_binary_identity_claimed=False,
        physical_control_row_gate=ROW_GATE,
        historical_examples_sha256=radial.sha(a.out/'archived_harmonic_control_replay.json'),
        array_member=array_path.name, array_sha256=radial.sha(array_path),
        current_mapping=current, new_source_integrations=0, new_natural_factorizations=0)
    save(a.out/'D150_complete_control_replay.json', evidence)
    return True


def actual_original_fields(a, model, solver, lower, tmp):
    p = a.D150_control_replay['actual_D150_states']
    path, mf = physical.manifest_for(a, p['producer'])
    require(radial.sha(path) == p['manifest_sha256'] and
            mf['source_sha'] == p['source_commit'] and mf['solver_step'] == 'success',
            'Different D150 40/45-degree history')
    receipts = []
    for spec in p['states']:
        doc_path = a.base/'results'/'runs'/str(mf['run_id'])/(
            'extension-'+str(mf['attempt'])+'-'+mf['case'])/'output'/spec['document']
        require(radial.sha(doc_path) == spec['document_sha256'] ==
                mf['outputs'][spec['document']]['sha256'], 'Different original D150 point record')
        doc = json.loads(doc_path.read_bytes())
        require(doc['degree'] == spec['degree'] and doc['size'] == 'D150' and
                doc['h_mm'] == model.h and doc['scale'] == model.scale and
                doc['n_coeff'] == model.size and doc['material_ring_q'] ==
                model.grid.q[model.rings].tolist(), 'Different original D150 material field')
        field = doc['field']
        root, proof = physical.pilot.previous.spectrum.fetch_members(
            a, p['producer'], [field['member']], tmp)
        require(proof['receipt_sha256'] == p['manifest_sha256'] and
                proof['members'][field['member']] == field['npz_sha256'],
                'Different actual D150 state coefficients')
        x = original.nested.checked_x(root/field['member'], field['x_sha256'], doc['node_contract'])
        gradients, force_proof = event.original.accepted_forces(
            a, dict(first_point=p), doc, x, tmp)
        readings = {}
        for label in event.LABELS:
            old = doc[label]
            observed, stationary = event.readings(model, solver, lower, doc['control'], x,
                event.raw_from_signed(old, gradients[label], x))
            comparison = {}
            for key in ('C_mm','S_mm','pose_error','projected_inf',
                        'old_L1_reference_projected_inf','C_reaction_N','S_constraint_reaction_N'):
                left, right = old[key], observed[key]
                if left is None or right is None:
                    require(left is None and right is None, 'Different inactive reaction '+key)
                    comparison[key] = dict(original=left, current=right, not_applicable=True)
                else:
                    delta = abs(float(left)-float(right))
                    gate = 1.e-7 if key == 'S_constraint_reaction_N' else 1.e-8
                    require(delta <= gate, 'Actual D150 field control replay differs: '+key)
                    comparison[key] = dict(original=left, current=right,
                                           absolute_difference=delta, original_absolute_gate=gate)
            require(stationary == bool(doc['source_stationarity_both']),
                    'The original accepted/stopped D150 stationarity classification changed')
            readings[label] = dict(values=comparison, stationarity_pass=stationary,
                                    gradient_sha256=radial.digest(gradients[label]))
        receipts.append(dict(degree=spec['degree'], document=spec['document'],
            document_sha256=spec['document_sha256'], field=field,
            source_gradients=force_proof['members'], readings=readings))
    save(a.out/'D150_original_40_45_control_replay.json',
        dict(schema='q151-D150-original-fields-controls-readback-v2',
             entry_sha256=radial.sha(Path(__file__)), parameter_sha256=a.plan_sha,
             producer=p['producer'], manifest_sha256=p['manifest_sha256'], states=receipts,
             original_stationarity_gate=radial.GATE, new_source_integrations=0,
             new_equilibrium_steps=0, original_point_records_unchanged=True))


def prepare(a, plan, docs, tmp, target_h, module, implementation):
    before = textwrap.dedent(inspect.getsource(implementation))
    needle = "mapping_identity(audit['mapping']) == mapping_identity(mapping)"
    replacement = 'complete_mapping_replay(a, tmp, audit, mapping, source_H, model)'
    require(before.count(needle) == 1, 'The original D150 guard changed')
    after = before.replace(needle, replacement, 1)
    require(after.count(replacement) == 1 and after.replace(replacement, needle, 1) == before,
            'An unrelated D150 source byte changed')
    namespace = dict(implementation.__globals__, inherited=module.inherited,
                     complete_mapping_replay=complete_mapping_replay)
    exec(compile(after, implementation.__code__.co_filename, 'exec'), namespace)
    ast_sha = lambda s: hashlib.sha256(ast.dump(ast.parse(s),
        include_attributes=False).encode()).hexdigest()
    save(a.out/'D150_mapping_guard_binding.json',
        dict(original_ast_sha256=ast_sha(before), adapted_ast_sha256=ast_sha(after),
             exact_original_source_recovered=True, original_predicate=needle,
             replay_predicate=replacement, historical_identity_rewritten=False))
    answer = namespace[implementation.__name__](a, plan, docs, tmp, target_h)
    actual_original_fields(a, answer[0], answer[1], answer[2], tmp)
    return answer
