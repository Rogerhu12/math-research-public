"""Read the accepted full-F5 first point and assemble its complete fixed-phase tangent.

The 3009 physical coefficients, both source gradients and the already qualified
natural references are restored literally. Only the two deformed source
tangents, their independent action checks and complete spectra are new work.
"""
import amplitude_exact_native_runtime_4f20805d as exact_runtime

if __name__ == '__main__':
    exact_runtime.ensure_runtime(__file__)

import argparse
import json
from pathlib import Path
import tempfile
import time
from types import FunctionType

import numpy as np

import amplitude_canonical_F5_recovered_history_4f20805d as history
import amplitude_actual_deformed_section_4f20805d as section
import amplitude_saved_section_coordinates_4f20805d as recovery

first, radial, geom = history.first, history.radial, history.geom
nested, pilot = history.nested, history.pilot
require = history.require


def bind(fn, **overrides):
    return FunctionType(fn.__code__, dict(fn.__globals__, **overrides),
                        fn.__name__, fn.__defaults__, fn.__closure__)


def json_scalars(value):
    """Convert scalar serialization types, preserving every numerical value."""
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {key: json_scalars(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_scalars(item) for item in value]
    return value


def scalar_atomic_json(path, value):
    section.atomic_json(path, json_scalars(value))


def restore_prefix(a, identity, tmp):
    """Restore completed or partial new tangents, never a different equilibrium."""
    if not a.resume:
        return None
    manifest, mf = history.manifest_for(a, a.resume)
    require(mf['script_sha256'] == radial.sha(Path(__file__)),
            'The tangent prefix was produced by another entry')
    require('tangent_identity.json' in mf['outputs'], 'No signed tangent identity in resume producer')
    root, proof = pilot.previous.spectrum.fetch_members(a, a.resume, ['tangent_identity.json'], tmp)
    old = json.loads((root / 'tangent_identity.json').read_bytes())
    require(old == identity and proof['receipt_sha256'] == radial.sha(manifest),
            'Tangent prefix belongs to another request, field, controls or operator')
    names = sorted(name for name in mf['outputs'] if name.startswith(('source_tangents/', 'native_coordinate_capture/'))
                   and name.endswith(('.json', '.npz', '.npy')))
    if names:
        root, proof = pilot.previous.spectrum.fetch_members(a, a.resume, names, tmp)
        for name in names:
            history.copy_member(root, a, name, proof['members'][name])
    return dict(producer=a.resume, manifest_sha256=radial.sha(manifest),
                restored_members={name: mf['outputs'][name]['sha256'] for name in names})


def accepted_forces(a, p, point, x, tmp):
    names = [point[label + '_force']['member'] for label in ('G3', 'G5')]
    root, proof = pilot.previous.spectrum.fetch_members(a, p['first_point']['producer'], names, tmp)
    require(proof['receipt_sha256'] == p['first_point']['manifest_sha256'],
            'Different producer of the accepted two source gradients')
    answer = {}
    for label in ('G3', 'G5'):
        record = point[label + '_force']
        require(record['contract'] == point['node_contract'] and
                record['x_sha256'] == radial.digest(x) and
                proof['members'][record['member']] == record['npz_sha256'],
                'Accepted source force belongs to another physical point')
        path = root / history.safe(record['member'])
        with np.load(path, allow_pickle=False) as z:
            require(z.files == ['g'], 'Unexpected accepted force payload')
            g = z['g'].copy()
        require(g.shape == x.shape and np.isfinite(g).all() and
                radial.digest(g) == record['g_payload_sha256'],
                'Accepted force values differ')
        answer[label] = g
    return answer, proof


def capture_native_coordinates(a, plan, docs, model, identity):
    """Archive the observed accepted frame, without another geometry evaluation.

    These arrays are Actions-only recovery material. The old thirteen grid
    identities and all thirty-nine natural-coordinate identities remain exact.
    Nothing is substituted for a failed identity check.
    """
    spec = plan['explicit_native_frame']
    frozen = geom.load_signed(a.base, spec['path'], spec['sha256'])
    natural = docs['canonical_natural_components.json']
    arrays = {'grid_' + name: getattr(model.grid, name)
              for name in frozen['native_grid_payload_sha256']}
    arrays.update({'extra_' + str(i).zfill(2): value
                   for i, value in enumerate(model.basis.extra)})
    arrays['gauge'] = model.gauge
    expected = {'grid_' + k: v for k, v in frozen['native_grid_payload_sha256'].items()}
    expected.update({'extra_' + str(i).zfill(2): v for i, v in
                     enumerate(natural['identity']['canonical_extras_sha256'])})
    expected['gauge'] = natural['identity']['gauge_sha256']
    require(set(arrays) == set(expected) and len(model.basis.extra) == 39 and
            all(radial.digest(v) == expected[k] for k, v in arrays.items()),
            'Only the exact accepted coordinate arrays may be captured')
    folder = a.out / 'native_coordinate_capture'
    data, receipt = folder / 'accepted_arrays.npz', folder / 'accepted_arrays.json'
    payload = {k: dict(shape=list(v.shape), dtype=v.dtype.str, sha256=expected[k])
               for k, v in arrays.items()}
    reused = receipt.is_file()
    if reused:
        old = json.loads(receipt.read_bytes())
        require(old['identity'] == identity and old['arrays'] == payload and
                old['npz_sha256'] == radial.sha(data), 'Different archived native frame')
    else:
        section.atomic_npz(data, **arrays)
        old = dict(schema='q151-accepted-native-coordinate-capture-v1', identity=identity,
            arrays=payload, npz_sha256=radial.sha(data), npz_bytes=data.stat().st_size,
            member=str(data.relative_to(a.out)), new_geometry_evaluations=0,
            natural_tensor_integrations=0, equilibrium_solves=0,
            storage='Large arrays are retained only in the signed Actions artifact.')
        radial.save(receipt, old)
    return dict(document=str(receipt.relative_to(a.out)),
                document_sha256=radial.sha(receipt), npz_sha256=old['npz_sha256'],
                array_count=len(payload), reused=reused)


def summary(a, identity, point, records):
    complete = len(records) == 2 and all(r.get('complete') for r in records.values())
    out = dict(schema='q151-canonical-first5-complete-phase-tangent-summary-v1',
        identity=identity, complete=complete, physical_coefficients=3009,
        all_allowed_coordinates=3002, size='H150', h_mm=.6, degree=5.,
        C0_mm=point['C0_mm'], C_mm=point['G5']['C_mm'],
        fixed_phase_S_mm=0., amplitude_is_free_and_strictly_positive=True,
        pointwise_displacement_constraints=False, new_equilibrium_solves=0,
        accepted_natural_tensors_recomputed=0, accepted_natural_eigendecompositions_recomputed=0,
        reference_equilibrium_document=identity['accepted_point'],
        accepted_source_observables={k: point[k] for k in ('G3', 'G5')},
        source_tangents={k: dict(document='source_tangents/' + k + '/tangent.json',
            document_sha256=radial.sha(a.out / 'source_tangents' / k / 'tangent.json'),
            complete=r.get('complete', False), status=r.get('status'),
            classification=r.get('classification')) for k, r in records.items()},
        adjacent_eigenvalue_2pct_gate_added=False,
        continuum_stability_or_later_phase_history_claimed=False)
    if complete:
        lo, hi = (records[k] for k in ('G3', 'G5'))
        same = lo['classification'] == hi['classification']
        out['two_source_rule_classification'] = lo['classification'] if same else 'source_rule_sign_unresolved'
        out['full_spectra'] = {k: records[k]['generalized'] for k in ('G3', 'G5')}
        comparisons = {}
        for key in ('lambda_min', 'lambda_max'):
            left, right = lo['generalized'][key], hi['generalized'][key]
            comparisons[key] = dict(G3=left, G5=right, absolute_difference=abs(left-right),
                relative_to_abs_G5=abs(left-right)/abs(right) if right else None,
                diagnostic_only=True)
        out['spectral_source_comparison'] = comparisons
        out['both_positive_in_this_complete_fixed_phase_space'] = bool(same and
            hi['classification'] == 'positive_on_full_tangent')
        out['negative_direction_seen_on_both_source_rules'] = bool(same and
            hi['classification'] == 'negative_feasible_direction')
    radial.save(a.out / 'tangent_summary.json', out)
    return out


def work(a, p, tmp):
    require(p['size'] == 'H150' and p['h_mm'] == .6 and p['degree'] == 5. and
            p['orders'] == [3, 5] and p['stationarity_gate'] == radial.GATE and
            p['spectral_sign_gate'] == section.SIGN_GATE and
            p['fixed_material_dictionary'] == 'canonical_F5' and
            not p['pointwise_displacement_constraints'] and p['amplitude_is_free'],
            'Different first-point stability problem')
    for name, checksum in p['operators'].items():
        require(radial.sha(a.base / 'scripts' / name) == checksum, 'Changed signed operator ' + name)
    plan, docs, point, x, source = history.incoming(a, p, tmp)
    require(point['control'] == dict(degree=5., target_mm=None) and
            not point['complete_deformed_stability_classification'] and
            all(point[k]['C_mm'] > 1e-7 and not point[k]['active_C_nonnegative'] and
                point[k]['stationarity_pass'] for k in ('G3', 'G5')),
            'This is not the accepted positive-amplitude interior first point')
    identity = dict(parameter_sha256=a.plan_sha, entry_sha256=radial.sha(Path(__file__)),
        operators=p['operators'], accepted_point=p['first_point'],
        physical_field_sha256=radial.digest(x), control=point['control'],
        physical_rules=docs['source.json']['physical_rules'],
        physical_natural_component_contract=point['natural_component_contract'],
        fixed_material_chart=docs['source.json']['fixed_dictionary_chart'])
    resumed = restore_prefix(a, identity, tmp)
    radial.save(a.out / 'tangent_identity.json', identity)
    model, solver, _, rules, chart, geometry_proof, replay = history.prepared_model(
        a, plan, docs, tmp, .6)
    require(model.size == 3009 and model.h == .6 and model.scale == 1. and
            model.natural_C == point['C0_mm'] and
            model.grid.q[model.rings].tolist() == point['material_ring_q'] and
            chart == identity['fixed_material_chart'], 'Different material point or phase definition')
    capture = capture_native_coordinates(a, plan, docs, model, identity)
    gradients, force_proof = accepted_forces(a, p, point, x, tmp)
    for label in ('G3', 'G5'):
        state = radial.assess(model, solver, point['control'], x, gradients[label])
        require(state['stationarity_pass'] and state['constraint_pose_pass'] and
                not state['active_C_nonnegative'], 'Accepted point did not restore on its phase section')
    runtime = a.out / 'native_runtime_selection.json'
    radial.save(a.out / 'source.json', dict(identity=identity, source_restoration=source,
        accepted_gradient_restoration=force_proof, resume=resumed,
        geometry_restoration=geometry_proof, dictionary_replay_diagnostics=replay,
        accepted_native_coordinate_capture=capture,
        native_runtime_selection_sha256=radial.sha(runtime),
        physical_natural_reference_sha256=radial.digest(model._reference),
        physical_coordinate_recovery_sha256=radial.sha(Path(recovery.__file__)),
        numpy_scalar_types_normalized_only_for_JSON=True,
        original_physical_reconstruction_and_spectral_gates_unchanged=True,
        accepted_natural_tensors_recomputed=0, accepted_natural_eigendecompositions_recomputed=0,
        new_equilibrium_solves=0,
        new_work='Complete deformed G3/G5 tangents, independent action checks and full fixed-S spectra.'))
    lowest = bind(section.lowest_specific, physical_coefficients=recovery.coefficients)
    inspect = bind(section.inspect, lowest_specific=lowest, atomic_json=scalar_atomic_json)
    records = {}
    for label, rule in zip(('G3', 'G5'), rules, strict=True):
        node = nested.signature(dict(task=identity, label=label, rule=rule.meta,
            physical_reference_sha256=radial.digest(model._reference)))
        recovery.begin(a.out / 'source_tangents' / label)
        record = json_scalars(inspect(a, a.out / 'source_tangents' / label, model, solver,
            point['control'], x, point[label], rule, node, 'canonical_first5_phase_only',
            expected_gradient=gradients[label]))
        records[label] = record
        summary(a, identity, point, records)
        if not record.get('complete'):
            return
    summary(a, identity, point, records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    for name in ('cache', 'grid-dir', 'out', 'plan'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--resume')
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    require(a.minutes > 0 and radial.sha(a.plan) == a.plan_sha, 'Changed tangent parameters or invalid budget')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + 60*a.minutes
    try:
        with tempfile.TemporaryDirectory(prefix='canonical-first5-tangent-', dir=a.grid_dir) as tmp:
            work(a, json.loads(a.plan.read_bytes()), Path(tmp))
    except Exception as exc:
        radial.save(a.out / 'incomplete.json', dict(status='failed', exception=type(exc).__name__,
            reason=str(exc), parameter_sha256=a.plan_sha, new_equilibrium_solves=0,
            accepted_natural_tensors_recomputed=0))
        raise


if __name__ == '__main__':
    main()
