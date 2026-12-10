"""Release the two measured M9 folds using their retained reference in the signed M11 archive."""
from copy import copy
from io import BytesIO
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import fold_a60_M9_release_the_original_chord_at_the_two_measured_fold_states_4f20805d as release

wall, branch, radial, require = release.wall, release.branch, release.radial, release.require


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def member(z, name, sha):
    data = z.read(name)
    require(hash_bytes(data) == sha, 'Changed original donor member ' + name)
    return data


def matrix_views(z, p):
    index = json.loads(member(z, p['index'], p['index_sha256']))
    identity = p['index'].split('/')[1]
    record = index['matrices']['direct']
    require(index['identity'] == identity and set(index['matrices']) == {'direct'} and
            record['dimension'] == 4525 and len(record['upper_parts']) == 142 and
            index['audit']['reference_h_mm'] == .028 and index['audit']['retained'] == 3745
            and index['audit']['added'] == 780, 'Different original natural registration')
    matrix = np.empty((4525, 4525))
    row = 0
    for part in record['upper_parts']:
        stop = part['last']
        require(part['first'] == row and stop == min(row + 32, 4525) and
                part['file'] == 'direct-%d.npz' % row, 'Different original upper triangle layout')
        name = str(Path(p['index']).parent / part['file'])
        with np.load(BytesIO(member(z, name, part['sha256'])), allow_pickle=False) as store:
            require(store.files == ['upper'], 'Different natural matrix payload')
            upper = store['upper']
        require(upper.ndim == 1 and upper.dtype == np.float64 and np.isfinite(upper).all(),
                'Invalid original upper triangle')
        k = 0
        for i in range(row, stop):
            matrix[i,i:] = upper[k:k+4525-i]
            matrix[i:,i] = matrix[i,i:]
            k += 4525 - i
        require(k == len(upper), 'Different original packed triangle length')
        row = stop
    require(row == 4525 and radial.digest(matrix) == record['matrix_sha256'] ==
            p['full_H'] == index['audit']['new_sha256'], 'Different original M11 reference')
    # The original angular.build retains the 19 old angular functions, then the
    # 15 old displacements, the 24 phase displacements and the affine chord.
    modes = np.arange(23*65*3).reshape(23, 65, 3)
    keep = np.r_[modes[:19].ravel(), np.arange(modes.size,4525)]
    added = modes[19:].ravel()
    H = matrix[np.ix_(keep,keep)]
    require(radial.digest(H) == p['old_H'] == index['audit']['old_sha256'],
            'Different retained natural M9 block')
    del matrix
    meta = json.loads(member(z, p['coordinate_meta'], p['coordinate_meta_sha256']))
    require(meta['contract'] == Path(p['coordinate_meta']).parent.name and
            meta['natural_sha256'] == p['full_H'] and meta['sha256'] == p['coordinate_npz_sha256'],
            'Different original M11 coordinate registration')
    path = str(Path(p['coordinate_meta']).with_suffix('.npz'))
    with np.load(BytesIO(member(z, path, meta['sha256'])), allow_pickle=False) as store:
        require(set(store.files) == {'D','L'}, 'Different original coordinate members')
        D11, L11 = store['D'], store['L']
    require(D11.dtype == L11.dtype == np.float64 and D11.shape == (4525,4516) and
            L11.shape == (4525,2) and radial.digest(D11) == p['full_D'] and
            radial.digest(L11) == p['full_L'] and not np.any(D11[added,:3736]),
            'Different embedding of the 3736 old directions')
    D = D11[keep,:3736].copy()
    require(radial.digest(D) == p['old_D'] and not np.any(D[-1]), 'Changed original M9 directions')
    # In native_border.build the incoming lift embedded in the larger space
    # was reduced by the final 780 columns of D11. Invert the observed update
    # on the added rows. The original reader checks the physical control and
    # both original total-force/Hessian responses for the reconstructed lift.
    added_basis = D11[:,3736:]
    coeff = np.linalg.solve(added_basis[added], L11[added])
    embedded = L11 - added_basis @ coeff
    L = embedded[keep].copy()
    error = float(np.max(np.abs(embedded[added])))
    require(error < 1.e-8 and np.isfinite(L).all() and not np.any(L[-1]),
            'The old affine lift was not recovered at the original zero rows')
    return H, D, L, error


def present_grid(a, z, p):
    name = p['grid']
    cap = json.loads(member(z, p['capture'], p['capture_sha256']))
    record, = cap['cases']
    require(cap['producing_run'] == str(p['archive']['run_id']) and
            cap['source_sha'] == p['archive']['source_commit'] and
            record['relative_path'] == 'native/' + Path(name).name and
            record['cache_sha256'] == p['grid_sha256'] and len(record['charts']) == 4 and
            all(v['material_exact'] and v['q_exact'] for v in record['charts'].values()),
            'Different measured source grid')
    body = member(z, name, p['grid_sha256'])
    require(len(body) == record['bytes'], 'Different original grid size')
    dest = a.grid_dir/record['relative_path']
    dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.exists():
        require(radial.sha(dest) == p['grid_sha256'], 'Conflicting local native grid')
    else:
        staged = dest.with_suffix('.receiving')
        staged.write_bytes(body)
        staged.replace(dest)


def build_shell(a, registration, H9, x_hint):
    """Build the measured M9 material functions at .028 mm around the supplied Cartesian reference."""
    from copy import copy
    import hashlib
    import inspect
    import json
    from pathlib import Path

    import numpy as np
    import fold_a60_preserve_actual_chord_frame_4f20805d as original_frame

    original = original_frame.original
    material = original_frame.material
    fold = original.fold
    prior = original.prior
    cp = original.cp
    radial = original.radial
    require = original.require

    def evidence(path, sha):
        body = (a.base / path).read_bytes()
        require(hashlib.sha256(body).hexdigest() == sha, 'Different M9 frame source ' + path)
        return json.loads(body)

    material_dir = ('results/runs/47335814193/'
                    'extension-1-fold-a45-original48-K65-M9-center-true35-material-virtual-work/output/')
    material_sha = '6cb41ef66aea7c7118b7546d0c1baa4401d9abc24a29dac0d91022d9e6d24309'
    measured_sha = '2b14649387c8ec472b486d99d95d60cb295a44cf4384ce9d83bcb82941ed806f'
    chord_sha = '5ea97e6ee65de5c35cd4f25e10174bc8289e6176aaa10470529f8245345481a5'
    chart = evidence(material_dir + 'material_coordinate_replay.json', material_sha)
    declared = evidence(material_dir + 'G5_measured_material_work.json', measured_sha)['actual_work']
    chord_work = evidence('results/runs/47271945242/extension-1-fold-a60-actual-K65-M9-G3-one-true-phase-direction/'
                          'output/one_phase_virtual_work.json', chord_sha)
    require(chart['native_reference_h_mm'] == .034 and chart['source_snapshot_sha256'] == radial.sha(Path(material.phase.__file__))
            and [row['angle'] for row in declared] == list(material.phase.DEGREES)
            and np.array_equal([row['natural_normalized'] for row in declared], np.isin(np.arange(35), material.SELECT)),
            'Different orientation of the 24 resolved material functions')
    require(a.fold_plan['original_grid'] == [48,128,21,5] and a.fold_plan['angle_deg'] == 60 and
            a.fold_plan['seed_h_mm'] == .028 and H9.shape == (3745,3745) and x_hint.shape == (3745,)
            and radial.digest(H9) == 'b927a81a56dc69d5af8b2eed0d244a0174cd2728cf10462223f2d519e41725d2',
            'Different natural M9 metric or physical parent layout')

    # Use the original shell constructor and the old angular enlargement on each side.
    base = fold.FreeShell(a.cache, *a.fold_plan['original_grid'], .028, grid_dir=a.grid_dir/'native')
    k65 = fold.nested_shell(base, 65)
    k65._geom = fold.Q151Geometry.from_cache(a.cache)
    m7, _ = prior.angular.build(k65, 7)
    old, _ = prior.angular.build(m7, 9)
    old._reference = H9[:3720, :3720]
    require(old.size == 3720 and (old.K, old.M) == (65,9), 'Different ordinary M9 frame')
    chord, chord_probe = prior.probe.extend(old, x_hint[:old.size])
    saved_norm = chord_work['material_jets']['raw_native_jet_norm']
    ratio = chord.chord_norm / saved_norm
    require(abs(ratio - 1.) <= 1.e-12, 'Different original affine chord unit')
    if ratio != 1.:
        chord.basis.extra[-1] *= ratio
        chord.chord_norm = saved_norm
        chord.gauge = chord.pose_rows(chord.registration_weights, chord.grid.yr[0])
        chord.observables = prior.angular.material_rows(chord)
    positions = np.r_[np.arange(old.size), 3744]
    chord._reference = H9[np.ix_(positions, positions)]

    native, phase_probes = material.phase.extend(old)
    saved_units = np.asarray(chart['geometry']['coordinate_units'])
    require(np.max(abs(native.phase_units[material.SELECT] / saved_units[material.SELECT] - 1.)) < 1.e-10,
            'Different original units on the 24 physical phases')

    # Execute the original physical model construction and its independent marker tests;
    # the natural matrices and allowable chart are supplied by the archived M11 embedding.
    require(radial.sha(Path(material.__file__)) == 'bfcb0f4097baf13f0a4719fe0829209f5339cb7053c553c144950eabde129e2e',
            'Changed physical phase registration')
    full_source = inspect.getsource(material.full_space)
    marker = '    model=copy(native)\n'
    stop = '    H=np.empty((model.size,model.size))\n'
    replay = '    actual=np.zeros((35,6))\n'
    end = '    report=dict(natural_h_mm=old.h,'
    require(all(full_source.count(anchor) == 1 for anchor in (marker, stop, replay, end)),
            'Changed M9 geometry or marker boundary')
    prefix = full_source[full_source.index(marker):full_source.index(stop)]
    probes = full_source[full_source.index(replay):full_source.index(end)]
    scope = dict(material.full_space.__globals__)
    body = ('def recovered_geometry(old,native,units,degree):\n    n=old.size\n' + prefix + probes +
            '    return model,float(np.max(actual)),float(np.max(native_old_errors))\n')
    exec(compile(body, str(material.__file__)+'::M9_measured_material_geometry', 'exec'), scope)
    common, independent_error, old_error = scope['recovered_geometry'](old, native, saved_units, 60)
    require(common.size == 3744 and common.phase_parent is old, 'Different original 24-direction material shell')
    common._reference = H9[:-1, :-1]
    del native

    require(radial.sha(Path(original_frame.__file__)) == 'f5b50b7d888b24fcd688e5be4e891e4149fa5ad23c62aa847268df1d861436e1',
            'Changed original M9 affine chord frame')
    src = inspect.getsource(original_frame.prepare)
    start = '    model = copy(common)\n'
    stop = '    off, rows = model.projected_equator(np.pi / 3)\n'
    ps = "    probes = [('native', model, chord)]\n"
    pe = '    del probes\n'
    require(all(src.count(anchor) == 1 for anchor in (start, stop, ps, pe)), 'Changed original chord geometry')
    # This reduced vector only witnesses the exact inclusion of the single-chord shell.
    # Full accepted G3 and G5 fields are read and checked separately by tracked.field.
    x_chord = np.r_[x_hint[:old.size], x_hint[-1]]
    scope = dict(original_frame.prepare.__globals__)
    body = ('def recovered_chord(common,chord,x):\n' + src[src.index(start):src.index(stop)] +
            src[src.index(ps):src.index(pe)] + '    return model,measurements,float(coord_err)\n')
    exec(compile(body, str(original_frame.__file__)+'::M9_measured_physical_chord', 'exec'), scope)
    model, marker_checks, control_error = scope['recovered_chord'](common, chord, x_chord)
    model._reference = H9
    require(type(model) is original_frame.ExactChordFrame and len(model.basis.extra) == 40
            and model.chord_parent.legacy_parent is model.common.phase_parent and model.h == .028,
            'Different M9 affine parent or phase layout')
    v = cp.reference_probes(model.size)
    action = model.hessian_action(np.zeros(model.size))
    hvp = [float(cp.max_relative(H9 @ col, action(col))) for col in v.T]
    require(max(hvp) < 2.e-8, 'Measured reference fails the original three physical HVPs')
    return model, dict(chord_norm=saved_norm, chord_norm_ratio=float(ratio),
                       chord_witness_input_raw=radial.digest(x_chord), native_control_row_error=control_error,
                       raw_chord_witness=chord_probe, phase_chart_sha256=material_sha, material_work_sha256=measured_sha,
                       original_chord_work_sha256=chord_sha, independent_material_error=independent_error,
                       old_label_error=old_error, affine_six_jet_witness=marker_checks, original_hvp_relative=hvp)


def run(a, p, tmp):
    old = wall.read(a, p['release_request'])
    checked = dict(old['operators'], **p['operators'])
    require(all(radial.sha(a.base/f) == sha for f,sha in checked.items()) and
            Path(release.__file__).resolve() == a.base/'scripts'/Path(release.__file__).name,
            'Changed release or coordinate recovery operator')
    donor = wall.read(a, p['donor_request'])
    expected = p['frame']

    def frame(args, frame_request, temp):
        require(args is a and temp == tmp and frame_request == wall.read(a,old['frame_request']) and
                expected['archive'] == donor['archive'] and
                expected['index'] == donor['native_index'] and expected['coordinate_meta'] == donor['coordinates']
                and (expected['full_D'],expected['full_L']) == (donor['physical_D'],donor['physical_L']),
                'Changed fold or natural donor')
        saved = wall.read(a,frame_request['source_read'])
        original = wall.read(a,old['fold_registration'])
        # This is the same complete archive that release.run has just downloaded
        # and verified. The original M9 state/index/physical checks run again
        # through release.read_field directly before true chord work.
        rootfile = tmp/'two_actual_M9_fold_fields.zip'
        low = wall.read(a,p['native_plan'])
        a.fold_plan, a.plan_sha, a.K, a.angle = low, p['native_plan'][1], 65, 60
        a.source_kernels = branch.enhanced.source_id(a,low)
        cp = wall.center.cp
        states = {}
        with ZipFile(rootfile) as z:
            center_report = json.loads(member(z, 'connected_fold.json', original['old_relation_sha256']))
            require(center_report['contract'] == saved['archive_contract'] and
                    saved['actual_archive']['archive_sha256'] == original['fold_archive']['archive_sha256'],
                    'Different M9 center archive')
            for tag in ('G3','G5'):
                row = saved['centers'][tag]
                target = original['old_centers'][tag]
                require((row['state'],row['npz_sha256'],row['x_sha256']) == (
                    center_report['measured_centers'][tag]['state'],target['state'],target['x']) and
                    row['fixed_section_D_sha256'] == expected['old_D'] and
                    row['radial_lift_sha256'] == expected['registered_old_radial_lift'], 'Different original M9 state or chart')
                body = member(z, row['state'], target['state'])
                with np.load(BytesIO(body),allow_pickle=False) as obj:
                    state = obj['x']
                    m = json.loads(str(obj['metadata']))
                require(m['schema'] == wall.center.fold.SCHEMA and m['plan_sha256'] == a.plan_sha and
                        radial.digest(state) == m['x_sha256'] == target['x'] and state.shape == (3745,) and
                        m['one_mm_radial_lift_sha256'] == row['radial_lift_sha256'] and
                        m['fixed_section_D_sha256'] == expected['old_D'] and
                        m['source_sha256'] == a.source_kernels and m['order'] == int(tag[1:]),
                        'Different original checkpoint')
                states[tag] = (state,m)
        archive_path = tmp/'retained_M11_natural.zip'
        wall.tracked.archive.archive_download(donor['archive'],archive_path)
        shell_args = copy(a)
        shell_args.grid_dir = tmp/'original_M11_captured_grid'
        with ZipFile(archive_path) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate M11 archive member')
            present_grid(shell_args,z,expected)
            H, D, L, error = matrix_views(z,expected)
        archive_path.unlink()
        model, detail = build_shell(shell_args,original,H,states['G3'][0])
        off, A = model.projected_equator(np.pi/3)
        R = np.vstack((model.gauge,A))
        target = np.vstack((np.zeros((6,2)),np.eye(2)))
        whitening = float(np.linalg.norm(D.T@(H@D)-np.eye(3736),ord=np.inf))
        constraints = float(max(np.max(abs(R@D)),np.max(abs(R@L-target))))
        require(whitening < 1.e-5 and constraints < 1.e-8, 'Different original physical constraints or reference chart')
        a.reference_whitening_error = whitening
        a.chord_coordinate = saved['fixed_chord_coordinate']
        require(a.chord_coordinate == original['original_affine_chord'] == frame_request['affine_chord'] and
                all(state[-1] == a.chord_coordinate for state,m in states.values()),
                'Different original chord coefficient')
        rules = {}
        for tag,(state,m) in states.items():
            order = m['order']
            live = radial.RadialRule(model.common.phase_parent._geom,order,128,16 if order==3 else 32)
            rules[order], _ = branch.polynomial(live, model.common.phase_parent._geom, m['axes'])
            require(rules[order].meta == m['axes'], 'Different original integration rule')
        a.target_h_mm = original['old_h_mm']
        # This identity labels only this execution's mapped material samples.
        # It includes the reconstructed lift and the actual donor.
        a.coordinates = branch.nested.signature(dict(reference=expected['old_H'], D=expected['old_D'],
            lift=radial.digest(L), donor=donor['archive']['archive_sha256'],
            original=original['fold_archive']['archive_sha256']))
        audit = dict(donor=donor['archive'], reference=radial.digest(H), allowed=radial.digest(D),
                     radial_lift_reconstructed=radial.digest(L[:,0]), radial_lift_registered=expected['registered_old_radial_lift'],
                     radial_lift_byte_exact=radial.digest(L[:,0]) == expected['registered_old_radial_lift'],
                     added_row_residual=error, whitening_inf=whitening, maximum_constraint_error=constraints,
                     material=detail, rule_owners={key:val.meta for key,val in rules.items()})
        radial.save(a.out/'M9_retained_natural_material_frame.json',audit)
        return (model,off,A,L,D,cp.grid_identity(model),rules),dict(old_reference_h_mm=.028)

    scope = SimpleNamespace(**dict(vars(wall),frame=frame))
    execute = branch.bound(release.run, wall=scope, __file__=__file__)
    return execute(a, old, tmp)


if __name__ == '__main__':
    branch.bound(branch.main, __file__=__file__, run=run)()
