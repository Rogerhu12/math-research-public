#!/usr/bin/env python3
"""Independent two-level survey of the prescribed q151 surface strain and stress.

Sample all pairs of material angles at each radial station, then polish high
shoulder values in the three independent coordinates (s, u, u-alpha). The two
polar caps have identical invariant fields. Fourier phase energies are not used.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from koiter import forms, surface_fields
from q151_geometry import Q151Geometry


def scaled_jets(geometry, chart, q, u, alpha=0.0):
    scale = 150 / geometry.height
    return tuple(x*scale for x in geometry.jets(chart, q, u, alpha=alpha))


def all_pairs(a, b):
    """Return the largest face response at each (radius, material angle, shifted angle)."""
    ai = np.linalg.inv(a)[:, :, None]
    membrane = (a[:, None] - a[:, :, None]) / 2
    bending = .3 * (b[:, None] - b[:, :, None])
    strain_faces, vm_faces = [], []
    for sign in (-1, 1):
        m = ai @ (membrane + sign*bending)
        tr = m[..., 0, 0] + m[..., 1, 1]
        disc = (m[..., 0, 0]-m[..., 1, 1])**2 + 4*m[..., 1, 0]*m[..., 0, 1]
        gap = np.sqrt(np.maximum(0, disc))
        e1, e2 = (tr-gap)/2, (tr+gap)/2
        strain_faces.append(np.maximum(abs(e1), abs(e2)))
        s1 = 1300*(e1+.38*e2)/(1-.38**2)
        s2 = 1300*(e2+.38*e1)/(1-.38**2)
        vm_faces.append(np.sqrt(s1*s1-s1*s2+s2*s2))
    return np.maximum(*strain_faces), np.maximum(*vm_faces)


def point(geometry, params):
    s, u, v = params
    a, b, _, _ = forms(scaled_jets(geometry, 'shoulder', [s], [u, v]))
    ep, vm = surface_fields(a[:, 1], b[:, 1], a[:, 0], b[:, 0])
    return ep[0], vm[0]


def scalar(geometry, params, field):
    eps, vm = point(geometry, params)
    return float(np.max(abs(eps) if field == 'strain' else vm))


def survey(geometry, n_angle, stride):
    angles = np.arange(n_angle) * np.pi / n_angle
    knots = geometry.data['knots']
    shoulder = np.unique(np.r_[knots[::stride], knots[-1], ((knots[1:]+knots[:-1])/2)[::stride]])
    cap = np.r_[np.geomspace(1e-9, 1e-5, 65), np.linspace(1.1e-5, geometry.R, 129)]
    limits = np.zeros(2)
    candidates = [[], []]
    for chart, nodes in [('cap', cap), ('shoulder', shoulder)]:
        for start in range(0, len(nodes), 8):
            q = nodes[start:start+8]
            a, b, _, _ = forms(scaled_jets(geometry, chart, q, angles))
            for field, values in enumerate(all_pairs(a, b)):
                if chart == 'cap':
                    limits[field] = max(limits[field], float(values.max()))
                    continue
                for s, row in zip(q, values):
                    j, k = np.unravel_index(np.argmax(row), row.shape)
                    candidates[field].append((float(row[j,k]), float(s), float(angles[j]), float(angles[k])))
    return candidates, len(shoulder), limits


def select_seeds(candidates):
    seeds = []
    for row in sorted(candidates, reverse=True):
        if all(abs(row[1]-seed[1]) > .004 for seed in seeds):
            seeds.append(row)
        if len(seeds) == 9:
            break
    seeds.append(max((row for row in candidates if row[1] == 0), key=lambda row: row[0]))
    return seeds


def polish(geometry, candidates, field):
    records = []
    for value, s, u, v in select_seeds(candidates):
        widths = [s+.05 if s+.05 <= geometry.L else s-.05, u+.025, v+.025]
        simplex = [[s,u,v], [widths[0],u,v], [s,widths[1],v], [s,u,widths[2]]]
        objective = lambda x: -scalar(geometry, x, field)
        res = minimize(objective, [s,u,v], method='Nelder-Mead',
                       bounds=[(0,geometry.L),(u-.18,u+.18),(v-.18,v+.18)],
                       options=dict(initial_simplex=simplex, maxiter=240, xatol=1e-8, fatol=1e-10))
        records.append((float(-res.fun), res.x, bool(res.success)))
    value, params, converged = max(records, key=lambda row: row[0])
    params = np.array(params)
    k = int(np.argmin(abs(geometry.data['knots']-params[0])))
    knot = geometry.data['knots'][k]
    on_join = abs(knot-params[0]) < 1e-8
    if on_join:
        # Curvature is C0 across the native C2 geometry join; its radial derivative need not agree.
        angular = minimize(lambda a: -scalar(geometry, [knot,*a], field), params[1:],
                           method='Nelder-Mead', options=dict(xatol=1e-11, fatol=1e-13, maxiter=220))
        params = np.array([knot,*angular.x])
    s, u, v = params
    eps, vm = point(geometry, params)
    value = scalar(geometry, params, field)
    alpha = (u-v) % np.pi
    canonical_u = u % np.pi
    current = scaled_jets(geometry, 'shoulder', [s], [canonical_u], alpha=alpha)[0][0,0]
    natural = scaled_jets(geometry, 'shoulder', [s], [canonical_u])[0][0,0]
    slopes = []
    for j, step in enumerate([2e-7, 2e-6, 2e-6]):
        d = np.eye(3)[j]*step
        left = None if j == 0 and s-step < 0 else (value-scalar(geometry, params-d, field))/step
        right = None if j == 0 and s+step > geometry.L else (scalar(geometry,params+d,field)-value)/step
        slopes.append(dict(coordinate=('s','u','v')[j], step=step, left=left, right=right))
    mirror = np.array([s, -u, -v])
    return dict(grid_peak=float(max(row[0] for row in candidates)), polished_peak=value,
                s_model=float(s), u_rad=float(u % np.pi), shifted_angle_rad=float(v % np.pi),
                alpha_deg=float(np.rad2deg(alpha)), nearest_native_knot=k, at_knot=bool(on_join),
                reference_xyz_mm=natural.tolist(), current_xyz_mm=current.tolist(),
                both_faces_principal=eps.tolist(), both_faces_vm_MPa=vm.tolist(),
                reflected_alpha_deg=float(np.rad2deg((-alpha) % np.pi)),
                reflected_peak_difference=scalar(geometry,mirror,field)-value,
                radial_and_angle_one_sided_slopes=slopes,
                top_simplex_success=converged, successful_simplexes=sum(r[2] for r in records),
                seed_count=len(records))


def run(geometry, n_angle, stride):
    candidates, n_radial, cap_limits = survey(geometry, n_angle, stride)
    result = dict(angles_per_half_turn=n_angle, radial_stride=stride,
                  shoulder_radial_stations=n_radial, cap_radial_stations=194,
                  cap_sampled_peak_strain=float(cap_limits[0]), cap_sampled_peak_vm_MPa=float(cap_limits[1]))
    for j, field in enumerate(('strain','vm')):
        result[field] = polish(geometry, candidates[j], field)
    return result


def packing_screen(geometry, n_angle, order):
    """Enclosed air+shell volume screens fit in a convex printer chamber."""
    from phase_mechanics import quadrature
    u = np.arange(n_angle)*2*np.pi/n_angle
    volume = 0.
    xy_min, xy_max = np.full(2, np.inf), np.full(2, -np.inf)
    for chart in ('shoulder','cap'):
        q, w = quadrature(geometry, chart, order)
        for start in range(0, len(q), 24):
            jets = geometry.jets(chart, q[start:start+24], u)
            _, _, jac, normals = forms(jets)
            support = np.sum(jets[0]*normals, axis=-1)
            volume += 2*np.sum(w[start:start+24,None]*(2*np.pi/n_angle)*jac*support)/3
            xy_min = np.minimum(xy_min, np.min(jets[0][...,:2], axis=(0,1)))
            xy_max = np.maximum(xy_max, np.max(jets[0][...,:2], axis=(0,1)))
    heights = np.array([150.,300.,500.])
    scale = heights/geometry.height
    spans = np.r_[xy_max-xy_min, geometry.height]
    return dict(n_angle=n_angle, native_gauss_order=order, enclosed_model_volume=volume,
                heights_mm=heights.tolist(), enclosed_liters=(volume*scale**3*1e-6).tolist(),
                sampled_upright_extent_mm=(scale[:,None]*spans).tolist())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    geometry = Q151Geometry.from_cache(args.cache)
    levels = []
    for n, stride in [(72,2),(112,1)]:
        levels.append(run(geometry, n, stride))
        print(json.dumps(dict(level=n, strain=levels[-1]['strain']['polished_peak'],
                              vm_MPa=levels[-1]['vm']['polished_peak'])), flush=True)
    result = dict(method='All material/shifted angle pairs on each ring, followed by a deterministic local 3D search. Sampled numerical evidence, no interval extremum proof.',
                  height_mm=150.0, wall_mm=.6, E_MPa=1300., nu=.38, levels=levels)
    result['packing'] = [packing_screen(geometry, n, order) for n, order in [(48,1),(80,2)]]
    result['polished_fine_minus_coarse']={k: levels[1][k]['polished_peak']-levels[0][k]['polished_peak']
                                         for k in ('strain','vm')}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
