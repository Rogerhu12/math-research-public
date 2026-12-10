"""Release the physical chord at the two measured M9 fold centers and compare like controls."""
from copy import copy
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a60_M11_equilibrium_after_a_finite_release_of_the_original_chord_4f20805d as equilibrium
import fold_a60_original_affine_neighbor_walls_from_measured_local_center_4f20805d as wall
from fold_theta256_saved_arrays_4f20805d import unpack

direct = equilibrium.direct
finite = equilibrium.finite
branch, radial, require = wall.branch, wall.radial, wall.require
TAGS = ('G3', 'G5')


def read_field(a, archive, folder, setup, report, measured, registration, order):
    tag = 'G' + str(order)
    n = {3: 328, 5: 556}[order]
    row = report['measured_centers'][tag]
    summary = measured['centers'][tag]
    registered = registration['old_centers'][tag]
    state = Path(row['state'])
    require(state.as_posix() == summary['state'] and row['npz_sha256'] == registered['state'] == summary['npz_sha256']
            and row['x_sha256'] == registered['x'] == summary['x_sha256'] and state.name == registered['state'] + '.npz',
            'Different original M9 field, position vector or state path')
    direct.archive.extract(archive, folder, state, registered['state'])
    point = copy(a)
    point.out = folder
    saved, witness = wall.tracked.field(point, str(state), registered['state'], setup)
    x, m = saved['x'], saved['m']
    wall.center.fold.trusted_parent(m)
    require((m['h_mm'], m['C_mm']) == (registration['old_h_mm'], registration['old_C_mm'])
            and (row['h_mm'], row['C_mm']) == (m['h_mm'], m['C_mm'])
            and m['order'] == order and m['status'] == 'solved' and m['mode'] == 'section'
            and m['profile_contract'] == report['contract'] and radial.digest(x) == registered['x']
            and m['fixed_section_D_sha256'] == summary['fixed_section_D_sha256']
            and m['one_mm_radial_lift_sha256'] == summary['radial_lift_sha256']
            and row['physical_rank']['fold_rank_resolved'] and m['latest_observation']['fixed_section_minimum_resolved']
            and all(row['physical_observables'][k] == m['latest_observation'][k]
                    for k in ('energy_J', 'membrane_J', 'bending_J', 'mid_abs', 'exterior_abs', 'interior_abs')),
            'Different physical source, controls, fold or affine energy')
    if order == 5:
        require(m['parent']['state_sha256'] == registration['old_centers']['G3']['state'],
                'Different paired G3 predecessor')

    member = state.parent / 'blocks/full_section/index.json'
    index = direct.archive.extract(archive, folder, member, registered['index'])
    head = json.loads(index.read_bytes())
    cover = m['source_block_coverage']['full_section']
    require(head['phase'] == 'full_section' and head['completed'] == head['total'] == cover['completed_blocks'] == n
            and cover['index_sha256'] == registered['index'] == summary['source']
            and head['contract_sha256'] == cover['contract_sha256'], 'Incomplete original M9 material tangent')
    for parts in head['members'].values():
        for part in parts:
            name = part['file']
            require(name == part['sha256'] + '.npz' and Path(name).name == name, 'Invalid material member')
            if not (index.parent / name).is_file():
                direct.archive.extract(archive, folder, member.parent / name, part['sha256'])
    arrays = unpack(index, len(x))
    tangent = row['full_tangent']
    require(radial.digest(arrays['H']) == tangent['H_sha256'], 'Different physical M9 Hessian')
    _, _, recovered = branch.inputs.sensitivities(dict(x=x, m=m, arrays=arrays), setup[4], setup[3][:, 0])
    require(all(abs(recovered['replay'][key] - tangent['replay'][key]) <= 1.e-9 for key in
                ('force_N', 'relaxed_radial_force_N', 'k_N_per_mm', 'dr_dh_N_per_mm')),
            'The archived deformed tangent fails the original response replay')
    spec = dict(member=str(state), sha=registered['state'], x=registered['x'], index=registered['index'],
                h=m['h_mm'], C=m['C_mm'], observed=row['physical_observables'],
                k=row['k_N_per_mm'], reaction=row['relaxed_r_N'])
    return x, m, arrays, cover, spec, witness


def direct_chord(a, setup, field, d, order, identity):
    x, meta, arrays, coverage, spec, _ = field
    action = []

    def retained_tiles(q, phase, x0, vectors, initial, guard, update):
        data, n = direct.tiles(q, phase, x0, vectors, initial, guard, update)
        if phase == 'direct_original_chord':
            action.append(data['action'].copy())
        return data, n

    source = branch.bound(direct.actions, tiles=retained_tiles)(
        a, 'fold', setup, spec, x, meta, arrays, coverage, d, order, identity)
    require(len(action) == 1 and action[0].shape == x.shape and np.isfinite(action[0]).all(),
            'Incomplete direct action on the original M9 chord')
    return source, action[0]


def spatial_comparison(records, benchmark):
    keys = ('h_mm', 'C_mm', 'membrane_J', 'bending_J', 'energy_J')
    by_rule = {}
    for tag in TAGS:
        a, b = records[tag]['accepted'], benchmark['by_rule'][tag]
        require(a['local_fold_transverse'] and a['fixed_section_stationary'] and a['radial_tangent_resolved']
                and b['local_fold_transverse'] and b['fixed_section_stationary'] and b['radial_tangent_resolved'],
                'Comparison requires two released stationary transverse folds')
        by_rule[tag] = {key: dict(M9=a[key], M11=b[key], relative_to_M11=abs(a[key]-b[key])/abs(b[key]))
                        for key in keys}
        by_rule[tag]['local_h_resolution_mm'] = dict(M9=records[tag]['local_h_resolution_mm'],
                                                     M11=b['local_h_resolution_mm'])
    h3, h5 = (records[tag]['accepted']['h_mm'] for tag in TAGS)
    return dict(by_rule=by_rule, M9_relative_source_h=abs(h3-h5)/h5,
                within_two_percent=dict(M9_G3_G5=abs(h3-h5) <= .02*h5,
                    released_M9_M11={tag: row['h_mm']['relative_to_M11'] <= .02 for tag, row in by_rule.items()}))


def run(a, p, tmp):
    require(all(radial.sha(a.base / name) == value for name, value in p['operators'].items()),
            'Changed original M9 frame or finite-release operator')
    definitions = wall.read(a, p['fold_registration'])
    old_request = wall.read(a, p['frame_request'])
    measured = wall.read(a, old_request['source_read'])
    benchmark = wall.read(a, p['released_M11'])
    require(benchmark['role'] == 'fold' and benchmark['angle_deg'] == measured['degree'] == 60
            and benchmark['size'] == 'H150' and measured['physical_coordinates'] == 3745
            and measured['fixed_section_dimension'] == 3736 and measured['source_G3_G5_at_same_h_C']
            and old_request['affine_chord'] == definitions['original_affine_chord'] == measured['fixed_chord_coordinate']
            and definitions['old_h_mm'] == benchmark['verified_comparisons']['h9_fixed_mm'],
            'Different measured M9 center or M11 comparison')
    source_archive = definitions['fold_archive']
    require(all(source_archive[k] == v for k, v in measured['actual_archive'].items()),
            'M9 registration and independent archive readback disagree')
    ident = branch.nested.signature([a.request_sha, radial.sha(Path(__file__)), source_archive['archive_sha256']])
    branch.bound(branch.restore, __file__=__file__)(a, ident, tmp)
    radial.save(a.out/'identity.json', dict(contract=ident, request_sha256=a.request_sha))
    out = a.out/'M9_released_chord_fold_and_same_boundary_M11.json'
    records = {}
    result = dict(angle_deg=60, physical_coordinates=3745, affine_fixed_CS=3736, controls=[
        'translation_x', 'translation_y', 'translation_z', 'rotation_x', 'rotation_y', 'rotation_z', 'C', 'S'],
        M9_parent=source_archive, comparison_source=p['released_M11'], by_rule={}, comparison=None)

    def save():
        for tag, rec in records.items():
            key = 'M9_released_' + tag + '_history.json'
            radial.save(a.out/key, rec)
            result['by_rule'][tag] = dict(stage=rec.get('stage'), history=key, history_sha256=radial.sha(a.out/key),
                                          accepted=rec.get('accepted') is not None)
        radial.save(out, result)

    result['stage'] = 'original M9 fold archive'
    save()
    archive_path = tmp/'two_actual_M9_fold_fields.zip'
    wall.tracked.archive.archive_download(source_archive, archive_path)
    with ZipFile(archive_path) as data:
        require(len(data.infolist()) == len(data.NameToInfo), 'Duplicate original archive member')
        raw = data.read('connected_fold.json')
        require(hashlib.sha256(raw).hexdigest() == definitions['old_relation_sha256'] == measured['actual_report']['sha256'],
                'Different original coupled-fold source')
        old = json.loads(raw)
        require(old['status'] == 'two_source_local_fold_candidates' and old['source_G3_G5_at_same_h_C']
                and old['contract'] == measured['archive_contract'] and set(old['measured_centers']) == set(TAGS),
                'Different fold producer or unfinished source')

        result['stage'] = 'original material frame'
        save()
        setup, info = wall.frame(a, old_request, tmp)
        model, _, A, L, D, _, _ = setup
        require((model.M, model.size, D.shape, L.shape) == (9, 3745, (3745,3736), (3745,2))
                and not np.any(D[-1]) and not np.any(L[-1]) and model.common.phase_parent is model.chord_parent.legacy_parent,
                'Different retained physical or affine section')
        d, recipe = direct.rank.residual_direction(model, A)
        rows = np.vstack((model.gauge, A))
        require(d.shape == (3745,) and d[-1] == 1. and np.max(abs(rows@d)) < 1.e-8,
                'Original coefficient is outside the eight physical rows')
        result['original_chord'] = dict(coefficient=a.chord_coordinate, raw=radial.digest(d),
            formula=recipe, natural_reference_h_mm=info['old_reference_h_mm'])
        result['stage'] = 'direct material work at the measured M9 folds'
        save()
        sources, first_actions, fields = {}, {}, {}
        for order in (3, 5):
            tag = 'G' + str(order)
            a.target_h_mm = definitions['old_h_mm']
            with wall.physical.at_wall(a, model, a.target_h_mm, ident):
                with TemporaryDirectory(dir=tmp) as folder:
                    field = read_field(a, data, Path(folder), setup, old, measured, definitions, order)
                sources[tag], first_actions[tag] = direct_chord(a, setup, field, d, order, ident)
                x, _, arrays, _, spec, witness = field
                fields[tag] = (x, arrays['H'], spec)
                records[tag] = dict(stage='measured direct chord', source=sources[tag], original_field=witness)
                save()
    archive_path.unlink()
    r3, r5 = (sources[tag]['relaxed_unit_coefficient'] for tag in TAGS)
    k3, k5 = r3['quadratic_Nmm'], r5['quadratic_Nmm']
    spread = abs(k3-k5) + max(r3['local_quadratic_spread_Nmm'], r5['local_quadratic_spread_Nmm'])
    result['direct_quadratic_Nmm'] = dict(G3=k3, G5=k5, spread=spread, positive_above_spread=min(k3,k5)>spread)
    if min(k3,k5) <= spread:
        result['stage'] = 'unresolved two-source local chord stiffness'
        save()
        return
    result['stage'] = 'finite released folds'
    save()
    for order in (3, 5):
        tag = 'G' + str(order)
        x, H, spec = fields.pop(tag)
        a.target_h_mm = spec['h']
        with wall.physical.at_wall(a, model, spec['h'], ident):
            section = finite.MaterialRelease(a, setup, x, H, spec, sources[tag], first_actions[tag], d, order, ident)
            section.marker_parent = model.common.phase_parent
            equilibrium.equilibrate(a, 'fold', tag, records[tag], {'a60': {'centers': old['measured_centers']}},
                                    section, save)
        del H, section
    if all('accepted' in records[tag] for tag in TAGS):
        result['comparison'] = spatial_comparison(records, benchmark)
        result['stage'] = 'both released folds measured'
    else:
        result['stage'] = 'finite correction unresolved'
    save()


if __name__ == '__main__':
    branch.bound(branch.main, __file__=__file__, run=run)()
