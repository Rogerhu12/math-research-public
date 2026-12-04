"""Read the missing 128 angles of the actual H150, h=.1, five-degree canonical field."""
import argparse
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

from amplitude_canonical_first5_complete_phase_tangent_4f20805d import scalar_atomic_json
import amplitude_archived_native_harmonic_replay_4f20805d as frame
import compare_H010_first_phase_two_measured_spaces_4f20805d as comparison
import free_shell_source_angular_half_4f20805d as angular

history = frame.native.history
radial, require = history.radial, history.require
PEAKS = dict(mid_abs='quadrature_mid_abs', exterior_abs='quadrature_exterior_abs',
             interior_abs='quadrature_interior_abs')


def parent(a, p, tmp):
    spec = history.geom.load_signed(a.base, *p['comparison_plan'])
    old = comparison.compare(a.base, spec)
    signed = spec['sources']['canonical']
    folder = a.base / signed['folder']
    manifest = comparison.read(folder, 'run.json', signed['manifest_sha256'])
    points = folder / 'output'
    point = comparison.read(points, p['point_document'], signed['documents'][p['point_document']])
    source = comparison.read(points, 'source.json', signed['documents']['source.json'])
    names = [point['field']['member'], point['G5_force']['member'], p['progress_document'],
             p['witness_member']]
    refs = ['thickness_reference_cache/' + label + '/' + file
            for label in ('full_F5', 'retained_canonical_F15')
            for file in ('reference.json', 'whitening.npz')]
    archive, proof = angular.archive.fetch_members(a, p['canonical_producer'], names + refs, tmp)
    require(proof['receipt_sha256'] == signed['manifest_sha256'] and
            proof['members'] == {n: manifest['outputs'][n]['sha256'] for n in names + refs},
            'Different canonical history or archived members')
    progress = comparison.read(archive, p['progress_document'], p['progress_sha256'])
    field, force = point['field'], point['G5_force']
    require(progress['field'] == field and progress['contract'] == point['node_contract'] == force['contract']
            and field['x_sha256'] == force['x_sha256'] == progress['sample_witness']['x_sha256']
            and proof['members'][field['member']] == field['npz_sha256']
            and proof['members'][force['member']] == force['npz_sha256']
            and progress['sample_witness']['file'] == p['witness_member']
            and proof['members'][p['witness_member']] == progress['sample_witness']['sha256'],
            'Different physical field, six-jet witness or even gradient')
    return old, point, source, progress, archive, proof, refs


def assessed(model, lower, solver, point, x, g, obs):
    raw = dict(identity=radial.digest(x), gradient=g, observables=obs)
    values, qualified = history.shared.row_status(model, lower, solver, dict(row=point['control']), x, raw)
    return values, bool(qualified)


def work(a, p, tmp):
    old, point, source, progress, files, proof, refs = parent(a, p, tmp)
    setup = SimpleNamespace(**vars(a))
    setup.out = tmp / 'model'
    setup.out.mkdir()
    hist = history.geom.load_signed(a.base, *p['history_plan'])
    frame.native.install(setup, p['archived_frame'], tmp, hist['first_point'])
    base, docs, _, _, _ = history.incoming(setup, hist, tmp)
    for name in refs:
        history.copy_member(files, setup, name, proof['members'][name])
    for name in refs:
        require(radial.sha(setup.out / name) == proof['members'][name],
                'Missing measured target natural-reference map: ' + name)
    model, solver, lower, rules, _, _, _ = frame.prepare(setup, base, docs, tmp, .1)
    rule = rules[1]
    require(rule.meta == source['physical_rules'][1] and
            model.target_thickness_references == source['target_thickness_references'] and
            model.grid.q[model.rings].tolist() == point['material_ring_q'] and model.size == 3009,
            'Different original material frame or G5 source')
    x = history.nested.checked_x(files / point['field']['member'], point['field']['x_sha256'], point['node_contract'])
    history.corrector.verify_witness(SimpleNamespace(out=files), progress, model, point['control'], x)
    with np.load(files / point['G5_force']['member'], allow_pickle=False) as data:
        require(data.files == ['g'], 'Unexpected original force archive')
        g = data['g'].copy()
    require(g.shape == x.shape and np.isfinite(g).all() and
            radial.digest(g) == point['G5_force']['g_payload_sha256'], 'Changed even source gradient')
    ev = point['G5']
    original, ok = assessed(model, lower, solver, point, x, g, dict(min_area_ratio=ev['min_area_ratio']))
    require(ok and abs(original['C_mm'] - ev['C_mm']) < 1e-8 and
            abs(original['S_mm'] - ev['S_mm']) < 1e-8 and
            abs(original['S_constraint_reaction_N'] - ev['S_constraint_reaction_N']) < 1e-7 and
            abs(original['torque_Nm'] - ev['torque_Nm']) < 1e-8,
            'Original signed source controls, force or stationarity did not replay')
    identity = dict(parameter_sha256=a.plan_sha, point=point['node_contract'], x=radial.digest(x),
                    original_force=radial.digest(g), producer=p['canonical_producer'],
                    h_mm=model.h, control=point['control'], registration=point['material_ring_q'])
    out = a.out / 'odd_orbit'
    restored = angular.restore_half(a, out, a.resume, tmp)
    odd = angular.read_half(a, out, model, x, rule, identity)
    obs = dict(energy_J=ev['total_J'], membrane_J=ev['membrane_J'], bending_J=ev['bending_J'],
               min_area_ratio=ev['min_area_ratio'], **{k: ev[v] for k, v in PEAKS.items()})
    union = angular.combine(dict(gradient=g, observables=obs), odd)
    new = union['observables']
    values, ok = assessed(model, lower, solver, point, x, union['gradient'], dict(min_area_ratio=new['min_area_ratio']))
    require(values['constraint_pose_pass'] and abs(values['C_mm'] - ev['C_mm']) < 1e-8,
            'The common read changed the fixed material phase control')
    measured = {k: values[k] for k in ('C_mm', 'torque_Nm', 'S_constraint_reaction_N')}
    measured.update(total_J=new['energy_J'], membrane_J=new['membrane_J'], bending_J=new['bending_J'],
                    maximum_surface_abs=new['surface_abs'], **{v: new[k] for k, v in PEAKS.items()})
    rows = {}
    for key, value in measured.items():
        old_value = old['values'][key]['canonical_G5_128']
        w2_value = old['values'][key]['W2_G5_256']
        rows[key] = dict(canonical_even128=old_value, canonical_256=value, W2_256=w2_value,
                         angular_absolute=abs(value-old_value),
                         angular_relative=abs(value-old_value)/abs(value) if value != 0 else None,
                         common_grid_space_relative=abs(value-w2_value)/abs(w2_value))
        rows[key]['canonical_angular_2pct'] = bool(abs(value-old_value) <= .02*abs(value))
        rows[key]['common_grid_space_2pct'] = bool(rows[key]['common_grid_space_relative'] <= .02)
    target = a.out / 'measured_gradients.npz'
    np.savez_compressed(target, odd=odd['gradient'], combined=union['gradient'])
    scalar_atomic_json(a.out/'common_angular_read.json', dict(identity=identity, original_force=point['G5_force'],
        target_references=source['target_thickness_references'], witness=progress['sample_witness'],
        even_measurement=ev, even_replay=original, odd=odd['observables'], union_observables=new,
        combined_phase_projection=values, G5_256_complete_and_retained_stationarity=ok,
        retained_space='2985-coordinate canonical F15 principal subspace', source_integration_blocks=odd['block_receipt'],
        recovered_prefix=restored, rule=rule.meta, crossed_quantities=rows,
        gradient_archive=dict(member=target.name, sha256=radial.sha(target), odd=radial.digest(odd['gradient']),
                              combined=radial.digest(union['gradient'])),
        peak_scope='G5 quadrature nodes, before adding exact traces', W2_field=old['W2_field'],
        original_field=point['field'], extra_equilibrium_solves=0, recomputed_natural_integrals=0,
        deformed_stability_reassessed=False, displacement_spaces_verified_nested=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    for key in ('cache','grid-dir','plan','out'):
        parser.add_argument('--'+key, required=True, type=Path)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--minutes', default=264., type=float)
    parser.add_argument('--resume')
    a = parser.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + a.minutes*60
    try:
        request = history.geom.load_signed(a.base, str(a.plan), a.plan_sha)
        require(all(radial.sha(a.base / name) == sha for name, sha in request['operators'].items()),
                'Different registered material or first-variation operator')
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            work(a, request, Path(temp))
    except TimeoutError as exc:
        radial.save(a.out/'angular_budget.json', dict(reason=str(exc), parameter_sha256=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json', dict(exception=type(exc).__name__, reason=str(exc)))
        raise


if __name__ == '__main__':
    main()
