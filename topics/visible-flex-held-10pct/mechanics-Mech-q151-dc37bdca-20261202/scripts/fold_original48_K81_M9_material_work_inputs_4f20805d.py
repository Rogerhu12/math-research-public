"""Restore the direct 4632-coordinate native metric and signed source gradients of the original 30-degree fold."""
import json
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_center_original48_material_inputs_4f20805d as measured

angular, fetch, center, signed = measured.angular, measured.fetch, measured.center, measured.signed
reference, material, work = measured.reference, measured.material, measured.work
fold, cp, radial, require = measured.fold, measured.cp, measured.radial, measured.require
directions = measured.directions


def read_center(a, p, tmp):
    source = p['actual']
    mf, digest = signed.header(a, source)
    names = p['members']
    root, proof = fetch.fetch_members(a, source['producer'], list(names), tmp)
    require(proof['receipt_sha256'] == digest and all(proof['members'][k] == v for k,v in names.items()),
            'Incorrect source state or gradient member')
    pair = json.loads((root/'rule_pair.json').read_bytes())
    plan = json.loads((a.base/p['fold_plan']).read_bytes())
    degree = p['degree']
    require(pair['angle_deg'] == degree == plan['angle_deg'] and pair['native_grid'] == plan['original_grid'] == [48,128,21,5]
            and pair['reference_seed_h_mm'] == plan['seed_h_mm'] and pair['both_center_equations_solved'],
            'Incorrect control or source-center family')
    levels = {}
    for order in (3,5):
        label = 'G'+str(order)
        item = pair['centers'][label]
        path = item['checkpoint_file']
        x, m, e = cp.load_state(root/path, item['checkpoint_sha256'], fold.SCHEMA, p['fold_plan_sha256'])
        progress = json.loads((root/label/'progress.json').read_bytes())
        fold.trusted_parent(m)
        require(progress['checkpoint_sha256'] == item['checkpoint_sha256'] and m['status'] == item['status'] == 'solved'
                and m['angle_deg'] == degree and m['K'] == p['K'] == 81 and m['M'] == 9 and m['order'] == order
                and m['angular_extension_contract'] == pair['contract'] and
                all(m[k] == item[k] == p[k] for k in ('x_sha256','h_mm','C_mm'))
                and mf['outputs'][path]['npy_raw_payload_sha256']['x.npy'] == m['x_sha256'],
                'Wrong signed fold checkpoint')
        index = label+'/states/blocks/full_section/index.json'
        ix = json.loads((root/index).read_bytes())
        cov = m['source_block_coverage']['full_section']
        require(names[index] == cov['index_sha256'] and ix['contract_sha256'] == cov['contract_sha256']
                and ix['completed'] == ix['total'] == cov['completed_blocks'] == (328 if order == 3 else 556),
                'Incomplete signed source gradient')
        part, = ix['members']['force']
        filename = str(Path(index).parent/part['file'])
        require((part['start'],part['stop']) == (0,len(x)) and names[filename] == part['sha256'],
                'Incomplete gradient member')
        with np.load(root/filename, allow_pickle=False) as z:
            g = z['values'].copy()
        require(g.shape == (4632,) and g.dtype == np.float64 and np.isfinite(g).all(),'Invalid measured gradient')
        levels[order] = (x,m,e,g)
    require(np.array_equal(levels[3][0],levels[5][0]),'Two rule centers have different physical fields')
    return plan, levels, digest


def prior_material_borders(a, p, tmp):
    source = p['prior_material_borders']
    names = source['members']
    root, receipt = fetch.fetch_members(a, source['producer'], list(names), tmp)
    require(receipt['receipt_sha256'] == source['manifest_sha256'] and
            all(receipt['members'][k] == v for k, v in names.items()), 'Different K65 material work archive')
    replay = json.loads((root/'material_coordinate_replay.json').read_bytes())
    require(replay['source_snapshot_sha256'] == p['material_source'] and
            replay['geometry']['degrees'] == list(material.DEGREES), 'Different original material directions')
    values = {}
    for key, item in replay['measured_native_borders'].items():
        path = item['index_file']
        require(item['completed'] == 35 and names[path] == item['index_sha256'] and
                item['HVP_relative'] < 1e-8, 'Incomplete original K65 material columns')
        with np.load(root/path, allow_pickle=False) as z:
            arr = z['columns']
            require(str(z['contract']) == item['contract'] and int(z['done']) == 35 and
                    arr.shape == (3755, 35) and radial.digest(arr) == item['columns_sha256'],
                    'Different directional stiffness array')
            values[key] = arr
    require(set(values) == {'membrane_per_h', 'bending_per_h3'}, 'Two physical components required')
    return values, np.array(replay['geometry']['coordinate_units'])


def old_model(a, p, plan, levels, tmp):
    spec = p['native_reference']
    parts, audit, transfer = reference.load_metric(a, p['actual'], spec, 4632, tmp)
    ref = transfer['shared_native_reference']
    H = parts.pop('direct')
    require(not parts and radial.digest(H) == spec['matrix_sha256'] == ref['H0_sha256'] and
            audit['reference_h_mm'] == ref['reference_h_mm'] == plan['seed_h_mm'] and
            audit['completed_rows'] == ref['completed_rows'] == 464 and
            audit['common_intersection'] == 2940 and audit['intersection_exact'] and
            audit['K65_M9_block_used'] and audit['K81_M7_block_used'],
            'Different archived K81/M9 reference metric')
    base = fold.FreeShell(a.cache, *plan['original_grid'], plan['seed_h_mm'], grid_dir=a.grid_dir/'native')
    m5 = fold.nested_shell(base, 81)
    m5._geom = fold.Q151Geometry.from_cache(a.cache)
    m7, _ = angular.build(m5, 7)
    old, _ = angular.build(m7, 9)
    require(old.size == len(H) == 4632 and old.basis.shape == (19, 81, 3), 'Incorrect original 48-ring space')
    old._reference = H
    probes = cp.reference_probes(old.size)
    action = old.hessian_action(np.zeros(old.size))
    hv_error = cp.max_relative(H@probes, np.column_stack([action(v) for v in probes.T]))
    require(hv_error < 1e-8, 'Direct K81 matrix differs from its three complete native actions')
    solver = fold.PathSolver(old, SimpleNamespace(maxiter=0, stationarity=radial.GATE))
    off, rows, _, _, _, lift, D, _ = solver.control(p['degree'], True)
    require(D.shape == (4632, 4624), 'Different fixed section')
    rules, records = {}, {}
    raw = cp.grid_identity(old)
    for order,(x,m,e,g) in levels.items():
        evidence = center.evidence(old,x,off,rows,e,m,raw,plan)
        residual = D.T@g
        require(np.max(abs(residual)) <= m['solver_tolerances']['inner'] and
                abs(lift[:,0]@g-m['latest_observation']['force_N']) < 1e-9,
                'Old reaction or fixed-section projected residual failed')
        rule = radial.RadialRule(old._geom,order,128,16 if order == 3 else 32)
        rules[order], evidence['source_axes'] = center.original.polynomial(rule,old._geom,m['axes'])
        records[order] = dict(evidence=evidence,stored_gradient_sha256=radial.digest(g),
                              projected_inf=float(np.max(abs(residual))),projected_l2=float(np.linalg.norm(residual)))
    for record in records.values():
        record['direct_K81_reference_probe_error'] = hv_error
    return old, D, prior_material_borders(a, p, tmp), rules, records


def native_borders(a, p, old, new, previous):
    """The published K65 unit cross terms span a literal subset of the K81 coordinates."""
    parts, units = previous
    Q = cp.indices_for_parent(old, 65)
    overlap = np.r_[Q, np.arange(old.size, new.size)]
    require(len(Q) == 3720 and len(np.unique(overlap)) == 3755 and new.size == 4667,
            'Different K65/K81 material-row overlap')
    low = old.h*parts['membrane_per_h'] + old.h**3*parts['bending_per_h3']
    units_equal = np.array_equal(units, new.phase_units)
    action = new.hessian_action(np.zeros(new.size))
    contract = center.nested.signature([p['native_reference']['matrix_sha256'],
                p['prior_material_borders']['manifest_sha256'], cp.grid_identity(old),
                radial.digest(new.phase_units), radial.digest(new.gauge), radial.digest(new.observables),
                radial.digest(overlap), old.h, p['material_source']])
    folder = a.out/'native_material_borders'/contract
    folder.mkdir(parents=True, exist_ok=True)
    path = folder/'columns.npz'
    border = np.zeros((new.size,35))
    first = 0
    if path.exists():
        with np.load(path, allow_pickle=False) as z:
            first = int(z['done'])
            require(str(z['contract']) == contract and 0 <= first <= 35 and z['columns'].shape == border.shape and
                    np.isfinite(z['columns']).all(), 'Invalid direct K81 material border prefix')
            border[:] = z['columns']
    axis = np.zeros(new.size)
    # Each action supplies the 912 additional K81 rows. Also retain the overlap as a numerical replay.
    for j in range(first, 35):
        if time.monotonic() >= a.deadline:
            raise TimeoutError('Saved K81 native material-border prefix')
        axis[old.size+j] = 1.
        border[:,j] = action(axis)
        axis[old.size+j] = 0.
        work.checkpoint(path, contract=contract, columns=border, done=j+1)
    errors = [cp.max_relative(border[overlap,j], low[:,j]) for j in range(35)]
    reuse = units_equal and max(errors) < 1e-8
    probes = cp.reference_probes(new.size)
    exact = np.column_stack([action(v) for v in probes.T])
    n = old.size
    H = old.reference_stiffness()

    def combined_error(columns):
        product = np.vstack((H@probes[:n] + columns[:n]@probes[n:],
                             columns[:n].T@probes[:n] + columns[n:]@probes[n:]))
        return cp.max_relative(product, exact)

    direct_error = combined_error(border)
    require(direct_error < 1e-8, 'The complete K81 material tangent fails its physical native probes')
    reused_error = None
    if reuse:
        original = border[overlap].copy()
        border[overlap] = low
        reused_error = combined_error(border)
        reuse = reused_error < 1e-8
        if not reuse:
            border[overlap] = original
    # Keep the directly measured prefix separate from the final (possibly shared) coordinates.
    completed = folder/'accepted_reference_columns.npz'
    work.checkpoint(completed, contract=contract, columns=border, done=35)
    proof = dict(contract=contract, completed=35, restored=first, reference_h_mm=old.h,
                 direct_K81_metric_sha256=p['native_reference']['matrix_sha256'],
                 prior_K65_reference= p['prior_material_borders']['producer'], shared_raw_coordinate_units=units_equal,
                 max_K65_column_difference=max(errors), K65_column_errors=errors, prior_overlap_used=bool(reuse),
                 old_K65_rows=3720, new_K81_rows=912, material_rows=35, physical_HVP_relative=direct_error,
                 physical_HVP_relative_with_shared_rows=reused_error,
                 direct_prefix_file=str(path.relative_to(a.out)), direct_prefix_sha256=radial.sha(path),
                 index_file=str(completed.relative_to(a.out)), index_sha256=radial.sha(completed),
                 columns_sha256=radial.digest(border))
    return border, proof
