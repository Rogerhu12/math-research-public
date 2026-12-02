"""Return a newly authenticated full-45 direction to the original annulus and fixed shoulder equations."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

from fresh_spectral_step import verify_center
from spectral_trace_step import BASE, REF, digest, read, write

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'resume_a1252693'
sys.path.insert(0, str(OLD / 'twofold'))
sys.path.insert(0, str(OLD / 'geometry'))
from e459_feedback import current_field, run
from affine_macro_model import install_background, metric_key, specification
from annulus_lobatto import Annulus, Q, R, W, fl, assemble
from radial977_joint_return import actual_shape
from radial977_joint_design import magnitudes


def center(root, target):
    ring = root / 'spectral-strong-return'
    row = read(ring / 'final.json')
    args = SimpleNamespace(field=ring / row['field'], geometry=ring / row['geometry'],
        columns=root / 'strong-columns', native=root / 'strong-quad-native',
        shoulder=root / 'spectral-strong-shoulder/shoulder/dirichlet-001',
        shoulder_dn=root / 'strong-shoulder-bound/shoulder-dn.npz')
    receipt = read(args.columns / 'receipt.json')
    geometry, accepted, shoulder, cut, outer = verify_center(args, receipt)
    assert row == accepted and row['fraction'] == 1
    for filename, key in [('macro-columns.npz', 'guard_and_column_packet'),
                          ('all-node-tangents.npz', 'nodal_tangent_file'),
                          ('all-sampled-shape.npz', 'archived_sampled_shape')]:
        assert digest(args.columns / filename) == receipt[key]
    spec = read(target)
    assert spec['base_field_sha256'] == REF and spec['base_metric'] == BASE
    assert spec['current_field'] == receipt['field'] and spec['current_metric'] == receipt['metric']
    assert spec['source_shoulder'] == receipt['actual_shoulder']
    assert spec['source_tangent'] == receipt['shoulder_jacobian']
    assert spec['source_tail'] == receipt['actual_outer']
    assert spec['source_macro_columns'] == receipt['guard_and_column_packet']
    assert spec['fixed_peak_hex'] == float(shoulder['peak']).hex()
    assert spec['fixed_turn_caps_hex'] == [float(v).hex() for v in shoulder['turn_caps']]
    assert digest(args.shoulder.parent / 'regular-port-48.json') == shoulder['port_file_sha256']
    return args, receipt, cut, shoulder


def original_trace(field, geometry, cut, anchor, receipt):
    row = next(x for x in read(field.parent / 'history.json')
               if x.get('accepted') and x['field_sha256'] == digest(field))
    with ExitStack() as files:
        z, bb, old = [files.enter_context(np.load(p)) for p in (field, cut, anchor)]
        H, c, t, y, v = z['Hphysical'], z['coefficients'], z['x'], z['y'].T, z['dy'].T
        g = read(geometry); key = metric_key(g); m = len(H)
        assert m == 32 and z['base_field'].item() == REF and g == specification(g['log_bernstein'], c)
        assert key == z['geometry'].item() == row['metric'] and row['geometry_file_sha256'] == digest(geometry)
        assert row['native_boundary_sha256'] == receipt['true_cut'] == digest(cut)
        assert row['anchor_field_sha256'] == receipt['field'] == digest(anchor)
        assert bb['source_field'].item() == receipt['field'] and bb['geometry'].item() == receipt['metric']
        assert np.array_equal(bb['U'], old['y'][:m, 0])
        assert np.array_equal(t, old['x']) and len(t) == row['radial_nodes'] == 977 and row['angles'] == 264
        assert row['target_height_hex'] == [float(a).hex() for a in H]
        assert row['coefficients_hex'] == [float(a).hex() for a in c]
        fl.RO = Q(1, 100000)
        grid = fl.numerical([(Q(lo), Q(hi), list(map(Q, b))) for lo, hi, b in g['log_bernstein']])
        model = Annulus(grid, H.copy(), np.zeros(m), 264); install_background(model, c)
        model.U0, model.P0, model.J0 = bb['U'], bb['P'], bb['J']
        residual, domain = assemble(model, t, np.c_[y, v], 1.)
        error = float(np.max(abs(residual))); assert error < 3e-9 and domain > 0
        full = Annulus(grid, H.copy(), np.zeros(m), 528); install_background(full, c)
        shape = actual_shape(full, t, y, v)
        A = model.background(t[-1:])[2][0]
        slope = W*y[-1, m:]; second = (W/R)*(v[-1, m:]+A*y[-1, m:])
        assert abs(W*A/R) < 1e-13 and np.array_equal(slope, z['slope'])
        assert np.max(abs(second-z['second'])) < 1e-13
        trace = dict(physical_H=H.copy(), metric=np.array(key), field=np.array(digest(field)),
                     slope=slope.copy(), second=second.copy(), angles=2*np.arange(1, m+1))
        record = dict(field=digest(field), geometry=digest(geometry), metric=key,
            source_cut=digest(cut), source_anchor=digest(anchor),
            normalized_U_difference=float(np.max(abs(y[0, :m]-model.U0))),
            actual_original_rows=error, actual_domain=float(domain), sampled_shape=shape,
            changed_U_is_fresh_native=False,
            scope='Actual returned annulus at the original affine native boundary; its new nonlinear deep root is a separate obligation.')
    return trace, record


def shoulder_return(args, old, receipt, cut, seed_summary, *, accepted=None):
    import shoulder_dirichlet
    from shoulder_rim import read_rim, measure
    _, field, geometry = current_field(args.out / 'annulus', args.target) if accepted is None else accepted
    trace, record = original_trace(field, geometry, cut, old.field, receipt)
    def verified(f, g, h):
        assert (f, g, h) == (field, geometry, field.parent / 'history.json')
        return trace
    shoulder_dirichlet.read_design = verified
    output = args.out / 'shoulder'; packet = output / 'dirichlet-001'
    source = args.center / 'native-shoulder/bundle/topics/visible-flexible-closed-surface'
    if not (packet / 'summary.json').is_file():
        if output.exists():
            raise FileExistsError('Preserve the interrupted shoulder and use an explicit recovery directory')
        sys.argv = ['shoulder_dirichlet.py', '--source', str(source), '--packet', str(old.shoulder),
            '--design-field', str(field), '--design-geometry', str(geometry),
            '--design-history', str(field.parent / 'history.json'), '--out', str(output),
            '--steps', '1', '--tol', '2e-8', '--warm-stride', '3', '--max-nodes', '4000',
            '--paged-storage', str(args.out / 'shoulder-factors')]
        shoulder_dirichlet.main()
    result = read(packet / 'summary.json')
    assert result['solver_success'] and result['fixed'] and result['parent'] == receipt['actual_shoulder']
    for key in ('peak', 'turn_caps', 'meridian_length'):
        assert result[key] == seed_summary[key]
    assert result['annular_metric'] == trace['metric'].item() and result['specification_sha256'] == digest(field)
    assert np.array_equal(result['imposed_height'], trace['physical_H'])
    assert result['raw_sha256'] == digest(packet / 'state.npz')
    assert result['quintic_sha256'] == digest(packet / 'physical.npz')
    result.update(angular_source_field=digest(field), angular_geometry_file=digest(geometry))
    write(packet / 'summary.json', result)
    _, rim = read_rim(source, packet, trace, 4096)
    measured = measure(trace, rim)
    ds = np.asarray(result['physical_slope'])-trace['slope']
    db = np.asarray(result['physical_second'])-trace['second']
    values = np.r_[ds[1:], db[1:], ds[0], db[0], np.zeros(32)]
    angles = np.cos(np.linspace(0, np.pi/2, 513)[:, None]*2*np.arange(1, 33))
    record.update(raw=result['raw_sha256'], physical=result['quintic_sha256'], G=result['axis_support_gap'],
        actual_coefficients=magnitudes(values, angles, 32), slope_coefficient_gap=ds.tolist(),
        second_coefficient_gap=db.tolist(), actual_4096=measured,
        fixed_peak=result['peak'], turn_caps=result['turn_caps'], meridian_length=result['meridian_length'],
        source_center_receipt=digest(old.columns / 'receipt.json'), target=digest(args.target))
    write(args.out / 'measured.json', record)
    print('ACTUAL_FRESH_JOINT_PAIR', json.dumps(record), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('center', 'work', 'target', 'out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--phase', choices=('check', 'ring', 'shoulder'), required=True)
    parser.add_argument('--line-search', choices=('one', 'two', 'two-scaled'), default='one',
                        help='Use the original quartic line or its validated two-direction extension')
    args = parser.parse_args()
    for key in ('center', 'work', 'target', 'out'):
        setattr(args, key, getattr(args, key).resolve())
    old, receipt, cut, sh = center(args.center, args.target)
    if args.phase == 'check':
        print('VERIFIED_FRESH_CENTER', receipt['field'], digest(args.target), flush=True); return
    args.out.mkdir(exist_ok=True, parents=True)
    if args.phase == 'ring':
        base = args.work / 'reference/replay/field-021.npz'
        assert digest(base) == REF
        run(args.out / 'commands.jsonl', 'return the fresh physical direction to every original annular row',
            HERE / {'one':'quartic_macro_solve.py','two':'plane_quartic_step.py',
                    'two-scaled':'scaled_plane_quartic_step.py'}[args.line_search],
            '--field', base,
            '--geometry', args.work / 'reference/replay/geometry-021.json',
            '--port', args.work / 'reference/port32/linear-port.json', '--restart', old.field,
            '--anchor-field', old.field, '--boundary', cut, '--target', args.target,
            '--out', args.out / 'annulus', '--quartic-log', args.out / 'quartic.jsonl',
            '--node-nullspace', '--check-linear', '--angles', 264, '--tol', 2e-9,
            '--step', 1, '--min-step', .0625, '--iterations', 15, '--max-attempts', 12)
        current_field(args.out / 'annulus', args.target)
    else:
        shoulder_return(args, old, receipt, cut, sh)


if __name__ == '__main__':
    main()
