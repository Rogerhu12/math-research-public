"""Evaluate the measured closed-cycle coordinates against natural A on the original material grid."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline

import amplitude_archived_canonical_material_frame_4f20805d as native
import amplitude_local_meridian_basis_4f20805d as local
import amplitude_nested_spectrum_4f20805d as archive
import amplitude_radial_equilibrium_4f20805d as radial
from q151_ritz import Basis, HALF


def require(condition, message):
    if not condition:
        raise ValueError(message)


def signed(base, path, sha):
    data = (base / path).read_bytes()
    require(hashlib.sha256(data).hexdigest() == sha, 'Source changed: ' + path)
    return json.loads(data)


def cubics(knots, selected):
    return [BSpline.basis_element(knots[i:i + 5], extrapolate=False) for i in selected]


def native_field(values, x, coarse_knots, hierarchy):
    names = ('q', 'u', 'w', 'd', 'dq', 'dqq', 'side', 'polar', 'polq', 'polqq')
    grid = SimpleNamespace(**{k: values['grid_' + k] for k in names})
    require(grid.q.shape == (464,) and grid.u.shape == (128,) and x.shape == (3009,),
            'Unexpected native material grid or actual field')
    mask = (np.ones_like(grid.q), np.zeros_like(grid.q), np.zeros_like(grid.q))
    basis = Basis(grid, mask, 57, 5)
    coarse = np.r_[-np.asarray(coarse_knots[:0:-1]), coarse_knots]
    basis = local.augmented_basis(basis, grid, cubics(coarse, range(len(coarse) - 4)))
    fine = hierarchy['fine_knots']
    selected = hierarchy['indices']
    basis = local.augmented_basis(basis, grid, cubics(fine, selected))
    require(basis.shape == (11, 90, 3) and basis.size == 2970, 'Different original bulk layout')
    coeff = x[:basis.size].reshape(basis.shape)
    mer = np.einsum('rmk,mkc->rmc', basis.B[0], coeff)
    delta = np.einsum('rmc,um->ruc', mer, basis.H[0], optimize=True)
    for i, coefficient in enumerate(x[basis.size:]):
        delta += coefficient * values[f'extra_{i:02d}'][0]
    y0 = values['grid_y0']
    weights = (np.linalg.norm(np.cross(y0[1], y0[2]), axis=-1) *
               grid.w[:, None] * (2 * np.pi / len(grid.u)))
    require(np.all(np.isfinite(delta)) and np.all(weights > 0), 'Invalid native displacement or area')
    rings = np.argsort(np.abs(grid.d - HALF))[:2]
    require(set(grid.side[rings]) == {-1, 1}, 'Material rings changed')
    er = np.column_stack((np.cos(grid.u), np.sin(grid.u), np.zeros_like(grid.u)))
    radius = np.einsum('ruc,uc->ru', y0[0, rings] + delta[rings], er)
    control = [float(2 * np.mean(radius * trig(2 * grid.u))) for trig in (np.cos, np.sin)]
    return y0[0], delta, weights, control


def compare(points, delta, weights):
    w = weights.ravel()
    area = float(w.sum())
    w = w / area
    A = points.reshape(-1, 3)
    d = delta.reshape(-1, 3)
    center = w @ A
    shift = w @ d
    A0 = A - center
    d0 = d - shift
    Y0 = A0 + d0
    u, singular, vh = np.linalg.svd((Y0 * w[:, None]).T @ A0)
    sign = np.sign(np.linalg.det(u @ vh))
    R = (u * np.array([1., 1., sign])) @ vh
    require(np.linalg.det(R) > 0 and singular[-1] > 0, 'Degenerate proper rigid fit')
    residual = d0 + Y0 @ (R - np.eye(3))
    raw = np.einsum('uc,uc->u', d, d)
    fitted = np.einsum('uc,uc->u', residual, residual)
    return dict(area_A_mm2=area, material_points=len(w),
                unaligned_rms_mm=float(np.sqrt(w @ raw)),
                aligned_rms_mm=float(np.sqrt(w @ fitted)),
                max_unaligned_material_point_difference_mm=float(np.sqrt(raw.max())),
                max_aligned_material_point_difference_mm=float(np.sqrt(fitted.max())),
                final_minus_A_centroid_mm=shift.tolist(),
                actual_to_A_rotation=R.tolist(), determinant=float(np.linalg.det(R)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--plan', required=True)
    parser.add_argument('--plan-sha', required=True)
    a = parser.parse_args()
    plan = signed(a.base, a.plan, a.plan_sha)
    for name, checksum in plan['operators'].items():
        require(radial.sha(a.base / 'scripts' / name) == checksum, 'Geometry operator changed: ' + name)
    run, attempt, case, _, _ = plan['case'].split('/')
    root = a.base / 'results' / 'runs' / run / f'extension-{attempt}-{case}'
    manifest = (root / 'run.json').read_bytes()
    oid = hashlib.sha1(f'blob {len(manifest)}\0'.encode() + manifest).hexdigest()
    require(len(manifest) == plan['run_manifest_bytes'] and oid == plan['run_manifest_git_sha1']
            and json.loads(manifest)['source_sha'] == plan['input_head'], 'Different closed-cycle run')
    point = signed(root, plan['path'], plan['point_sha256'])
    require(point['node_contract'] == plan['actual_node_contract'] and point['index'] == 72
            and point['degree'] == 0 and point['field'] == plan['field']
            and point['source_stationarity_both'] and point['actual_previous_parent']['index'] == 71,
            'Different final zero-control field')
    transport = signed(root, 'output/native_runtime_selection.json', plan['runtime_sha256'])
    spec = signed(a.base, *plan['native_frame'])
    require(transport['producer'] == spec['producer'] and transport['npz_sha256'] == spec['archive_member_sha256']
            and transport['capture_sha256'] == spec['document_sha256'] and transport['archive_raw_members_checked'] == 53,
            'Final field belongs to a different native coordinate owner')
    meridian = signed(a.base, *plan['meridian_plan'])
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        inputs = SimpleNamespace(base=a.base, out=work, grid_dir=work / 'grid')
        native.install(inputs, plan['native_frame'], work, spec['accepted_point'])
        coordinates, capture, _ = inputs.archived_material
        chosen = point['field']
        restored, proof = archive.fetch_members(inputs, plan['case'], [chosen['member']], work)
        require(proof['members'][chosen['member']] == chosen['npz_sha256'], 'Different terminal NPZ')
        with np.load(restored / chosen['member'], allow_pickle=False) as fields:
            x = fields['x']
        require(radial.digest(x) == chosen['x_sha256'], 'Different terminal coefficients')
        with np.load(coordinates, allow_pickle=False) as values:
            Y, delta, w, cs = native_field(values, x, meridian['parent_knots'], plan['original_L2_basis'])
        check = np.asarray(cs) - [point['G5']['C_mm'], point['G5']['S_mm']]
        require(np.max(abs(check)) <= 1e-8, 'Terminal material-ring controls differ from the same field')
        result = dict(schema='q151-canonical-closed-cycle-end-to-natural-A-material-RMS',
                      measured_field=chosen, natural_A_coefficients='all 3009 zero',
                      original_spline_source=plan['original_L2_basis']['path'],
                      source_grid=transport['grid_sha256'], source_frame=transport['npz_sha256'],
                      material_lanes='two shoulders and two caps, original 464 by 128 material points',
                      normalization='natural A area; original meridian weights and full periodic azimuth',
                      native_final_controls_mm=cs, minus_original_G5_controls_mm=check.tolist(),
                      original_G5_B_registered_rms_mm=point['G5']['B_registered_rms_mm'],
                      **compare(Y, delta, w))
        a.out.mkdir(parents=True, exist_ok=True)
        radial.save(a.out / 'closed_cycle_geometric_distance_to_A.json', result)


if __name__ == '__main__':
    main()
