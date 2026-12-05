"""Physical coordinates for the measured 60-degree chord field and the 24 material tests."""
from copy import copy
from pathlib import Path
import json

import numpy as np

import fold_a60_joint_material_source_bridge_4f20805d as bridge

original, material = bridge.original, bridge.material
radial, require, DEGREES = bridge.radial, bridge.require, bridge.DEGREES


def registered_common_frame(a, spec, state, tmp):
    """Use measured unit borders from the same material grid at the current reference h."""
    chord = state['model']
    old = chord.legacy_parent
    require(old.h == chord.h == .028 and old.size == 3720 and chord.size == 3721,
            'Different original 48-ring M9 material frame')
    family, evidence = material.phase.extend(old)
    folder, proof = original.prior.fetch.fetch_members(a, spec['producer'], list(spec['members']), tmp)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and proof['members'] == spec['members'],
            'Wrong original unit-border producer')
    chart = json.loads((folder/'material_coordinate_replay.json').read_bytes())
    declared = json.loads((folder/'G5_measured_material_work.json').read_bytes())['actual_work']
    require(chart['native_reference_h_mm'] == .034 and chart['source_snapshot_sha256'] == radial.sha(Path(material.phase.__file__))
            and [v['angle'] for v in declared] == list(DEGREES), 'Different material registrations')
    total = np.zeros((3755, 35))
    for name, power in [('membrane_per_h',1), ('bending_per_h3',3)]:
        row = chart['measured_native_borders'][name]
        require(row['completed'] == 35 and row['index_sha256'] == spec['members'][row['index_file']]
                and row['HVP_relative'] < 2.e-8, 'Incomplete registered natural border')
        with np.load(folder/row['index_file'], allow_pickle=False) as z:
            b = z['columns']
            require(b.shape == total.shape and int(z['done']) == 35 and str(z['contract']) == row['contract']
                    and radial.digest(b) == row['columns_sha256'], 'Changed material border')
            total += old.h**power * b
    saved = dict(units=np.asarray(chart['geometry']['coordinate_units']), native_border=total,
                 resolved=np.array([v['natural_normalized'] for v in declared]))
    result = dict(columns=[dict(native_reference_resolved=v['natural_normalized']) for v in declared])
    # Undo only the original chord correction of the two affine lifts. It had zero old-mode tail.
    v, lifts = state['D'][:,-1], state['L']
    require(v[-1] != 0. and np.all(state['D'][-1,:-1] == 0.), 'Missing retained eight-constraint splitting')
    oldlift = lifts[:-1] - np.outer(v[:-1]/v[-1], lifts[-1])
    oldD = state['D'][:-1,:-1]
    old._reference = chord._reference[:-1,:-1]
    model, off, rows, L, D, _, audit = material.full_space(old, family, oldD, oldlift, saved, result, 60)
    audit.update(native_border_source=proof, measured_unit_border_h_mm=.034,
                 recombined_reference_h_mm=old.h, independent_material_markers=evidence['true_snapshot_replay_max_by_jet'])
    return model, L, D, audit


class ExactChordFrame(material.phase.FreeShell):
    def sample(self, chart, q, u, side):
        view = self.common.sample(chart, q, u, side)
        chord = original.prior.probe.chord(self.common.phase_parent, chart, q, u, side)
        view.basis = copy(view.basis)
        view.basis.extra = [*view.basis.extra, chord / self.chord_parent.chord_norm]
        view.size = self.size
        return view


def six_errors(value, reference):
    return np.max(abs(value - reference), axis=(1, 2, 3)) / np.maximum(
        1., np.max(abs(reference), axis=(1, 2, 3)))


def prepare(a, spec, state, tmp):
    common, lift, allowed, audit = registered_common_frame(a, spec, state, tmp)
    chord = state['model']
    x = state['x']
    require(chord.size == 3721 and common.size == 3744 and x.shape == (3721,),
            'Unexpected physical coefficient layout')
    require(common.phase_parent is chord.legacy_parent, 'Different retained physical shell')
    model = copy(common)
    model.__class__ = ExactChordFrame
    model.common, model.chord_parent = common, chord
    model.size = common.size + 1
    model.basis = copy(common.basis)
    model.basis.extra = [*common.basis.extra, chord.basis.extra[-1]]
    model.s = copy(common.s)
    model.s.basis, model.s.size = model.basis, model.size + 2
    model.s.xrest = np.zeros(model.s.size)
    model.s._last = model._reference = None
    y = np.r_[x[:-1], np.zeros(24), x[-1]]
    model.gauge = model.pose_rows(model.registration_weights, model.grid.yr[0])
    model.observables = material.phase.angular.material_rows(model)
    coord_err = max(np.max(abs(model.gauge[:, :-1] - common.gauge)),
                    np.max(abs(model.observables[:, :-1] - common.observables)),
                    np.max(abs(model.gauge[:, -1] - chord.gauge[:, -1])),
                    np.max(abs(model.observables[:, -1] - chord.observables[:, -1])))
    require(coord_err < 1.e-9, 'Native pose or harmonic rows disagree with the two measured frames')
    off, rows = model.projected_equator(np.pi / 3)
    ctrl = max(np.max(abs(off + rows @ y - [state['C'], 0.])), np.max(abs(model.gauge @ y)),
               np.max(abs(model.gauge[:, :-1] @ allowed)), np.max(abs(rows[:, :-1] @ allowed)),
               np.max(abs(model.gauge[:, :-1] @ lift)), np.max(abs(rows[:, :-1] @ lift - np.eye(2))))
    require(ctrl < 1.e-8, 'Six pose or two harmonic constraints changed')
    probes = [('native', model, chord)]
    for chart, side, q, u, name in material.phase.single.probe_sets(common.phase_parent):
        probes.append((str((chart, side, name)), model.sample(chart, q, u, side),
                       chord.sample(chart, q, u, side)))
    measurements = {}
    for name, new_view, old_view in probes:
        field_error = six_errors(new_view.jets(y), old_view.jets(x))
        direction_error = six_errors(new_view.basis.extra[-1], old_view.basis.extra[-1])
        require(max(np.max(field_error), np.max(direction_error)) < 1.e-7,
                'The original field or original chord failed the native/independent six-jet replay')
        measurements[name] = dict(field=field_error.tolist(), chord=direction_error.tolist())
    del probes
    unit = np.zeros(model.size)
    unit[-1] = 1.
    natural_action = model.hessian_action(np.zeros(model.size))
    border = natural_action(unit)
    H = np.empty((model.size, model.size))
    H[:-1, :-1] = common._reference
    H[:, -1] = H[-1, :] = border
    action_errors = [original.cp.max_relative(H @ v, natural_action(v))
                     for v in original.cp.reference_probes(model.size).T]
    positions = np.r_[np.arange(3720), 3744]
    chord_errors = []
    for v in original.cp.reference_probes(chord.size).T:
        test = np.zeros(model.size)
        test[positions] = v
        chord_errors.append(original.cp.max_relative((H @ test)[positions], chord._reference @ v))
    require(max(action_errors + chord_errors) < 2.e-8, 'The one new natural border failed physical replay')
    model._reference = H
    audit.update(reference_h_mm=.028, joint_coordinates=3745, retained_single_chord_section=3713,
                 tested_common_section=3736, joint_rank_assessed=False, chord_source=state['coordinates'],
                 exact_chord_is_final_coordinate=True, field_sha256=radial.digest(y),
                 natural_border_sha256=radial.digest(border), completed_HVP_errors=action_errors,
                 original_chord_HVP_errors=chord_errors, independent_six_jet_replay=measurements,
                 measured_native_control_row_error=float(coord_err), fixed_controls_max_error=float(ctrl))
    return model, y, lift, allowed, audit
