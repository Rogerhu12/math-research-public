"""Follow the two near-full roots at one common absolute thickness from the measured M7 center."""
import argparse
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import fold_common_h005_actual_K65_M5_to_M7_4f20805d as wall
import fold_original64_actual_M7_center_inputs_4f20805d as measured

branch, fold, cp, radial, require = wall.branch, wall.fold, wall.cp, wall.radial, wall.require


def run(a, p, tmp):
    center_file = a.base / p['center_plan']
    require(radial.sha(center_file) == p['center_plan_sha256'] and
            all(radial.sha(a.base / path) == value for path, value in p['source_sha256'].items()),
            'Changed M7 center inputs or physical continuation code')
    center_plan = json.loads(center_file.read_bytes())
    a.K, a.angle = center_plan['K'], center_plan['degree']
    a.plan_sha = center_plan['fold_plan_sha256']
    original = a.base / center_plan['fold_plan']
    require(radial.sha(original) == a.plan_sha, 'Different physical source plan')
    a.fold_plan = json.loads(original.read_bytes())
    require((a.K, a.angle, center_plan['M']) == (65, 90, [7, 9]) and
            a.fold_plan['original_grid'] == [64, 128, 25, 5] and a.fold_plan['seed_h_mm'] == .024,
            'Different geometry, material ring, or reference thickness')
    a.source_kernels = fold.source_id(a, a.fold_plan)
    sig = branch.nested.signature(dict(request=a.request_sha, source=a.source_kernels,
        solver=radial.sha(Path(__file__)), actual_center=center_plan['parent']['contract']))
    branch.bound(branch.restore, __file__=__file__)(a, sig, tmp)
    radial.save(a.out / 'identity.json', dict(contract=sig, request_sha256=a.request_sha,
        original=center_plan['parent'], target_h_mm=p['h_mm']))
    parents = measured.recover(a, center_plan, tmp)
    cached = fold.FreeShell(a.cache, *a.fold_plan['original_grid'], a.fold_plan['seed_h_mm'],
                            grid_dir=a.grid_dir / 'native')
    meridian = fold.nested_shell(cached, a.K)
    meridian._geom = fold.Q151Geometry.from_cache(a.cache)
    model, structure = wall.angular_center.angular.build(meridian, 7)
    H, _, error = measured.natural(a, center_plan, tmp, model)
    model._reference = H
    require(model.size == 2940 and len(model.angular_parent_indices) == 2160, 'Different physical M7 dictionary')
    probes = H @ cp.reference_probes(model.size)
    solver = fold.PathSolver(model, SimpleNamespace(maxiter=0, stationarity=radial.GATE))
    off, rows, _, _, _, lift, D, _ = solver.control(a.angle, True)
    require(D.shape == (2940, 2932), 'Incomplete fixed-amplitude section')
    rules, evidence = {}, {}
    for order, parent in parents.items():
        info = parent['m']
        q = radial.RadialRule(model._geom, order, 128, 16 if order == 3 else 32)
        rules[order], axes = branch.polynomial(q, model._geom, info['axes'])
        evidence[order] = dict(axes=axes, field=branch.inputs.physical_witness(model, parent['x'], parent, probes))
    src = parents[5]
    m, x0 = src['m'], src['x']
    require(np.array_equal(parents[3]['x'], x0) and m['h_mm'] == parents[3]['m']['h_mm'] and
            m['C_mm'] == parents[3]['m']['C_mm'], 'The two recorded center fields differ')
    h = p['h_mm']
    dh = h - m['h_mm']
    require(h == .010 and -.02 * m['h_mm'] < dh < 0, 'The requested wall is outside the local lower branch')
    w, vh, schur = branch.inputs.sensitivities(src, D, lift[:, 0])
    obs = m['latest_observation']
    k_C, k_h = obs['directional_hessian_derivatives']['richardson']
    r_h = obs['dr_dh_N_per_mm']
    require(k_C > 0 and r_h > 0, 'Unresolved fold orientation')
    radial.save(a.out / 'source_restore.json', dict(contract=sig, witnesses=evidence, structure=structure,
        natural_matrix_sha256=radial.digest(H), native_HVP_relative=error,
        original_center_sensitivities=schur, parent_center_h_mm=m['h_mm'], target_h_mm=h,
        target_source_integrated_before_solve=False))
    setup = (meridian, model, off, rows, lift, D, cp.grid_identity(model), rules)
    # The field is evaluated at another thickness. Its full deformed Hessian must use the target h.
    point = branch.bound(wall.point, coupling=SimpleNamespace(conditional_section=branch.enhanced.full_section))
    del parents[3]['arrays'], src['arrays']
    points = {}
    for role, sign in (('saddle', -1.), ('minimum', 1.)):
        delta_C = -dh * k_h / k_C + sign * np.sqrt(-2. * r_h * dh / k_C)
        C = m['C_mm'] + delta_C
        y = x0 + dh * vh + delta_C * w
        if np.max(abs(model.gauge @ y)) > 1e-10:
            centered = model.gauge / np.linalg.norm(model.gauge, axis=1)[:, None]
            y -= centered.T @ np.linalg.solve(centered @ centered.T, centered @ y)
        y += lift @ ([C, 0.] - off - rows @ y)
        require(.38 <= C / model.natural_C <= 1.03 and max(abs(model.gauge @ y)) < 1e-8 and
                max(abs(off + rows @ y - [C, 0.])) < 1e-8, 'Initial prediction violates original controls')
        a.initial_node = branch.nested.signature(dict(contract=sig, role=role, center=m['x_sha256'], h_mm=h))
        parent = dict(center=m['x_sha256'], G5_source=src['receipt']['full_H_index'], predictor=a.initial_node)
        levels = points.setdefault(role, {})
        for order in (3, 5):
            result = point(a, a.out / 'points' / role, setup, sig, role, order, h, C, y, parent, None, x0)
            levels['G'+str(order)] = branch.old_side.summary(a.out, result)
            xp, y, state, _, _ = result
            if state['status'] == 'solved':
                require(state['latest_observation']['all_fixed_coefficients'] == 2932, 'Missing a source direction')
            radial.save(a.out / 'wall_results.json', dict(contract=sig, center=center_plan['parent'],
                K=65, M=7, degree=90, original_native=[64,128,25,5], target_h_mm=h, points=points,
                barrier=branch.barrier(points,h), newly_solved_center=False, angular_or_meridian_space_verified=False))
            if state['status'] != 'solved' or state['latest_observation']['radial_type'] != role:
                break
            C = state['C_mm']
            parent = dict(order=order, signed_field=state['x_sha256'], state_sha256=radial.sha(xp))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','request'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--request-sha', required=True)
    parser.add_argument('--resume')
    parser.add_argument('--minutes', type=float, default=274.)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    a = parser.parse_args()
    if not a.request.is_absolute():
        a.request = a.base / a.request
    require(radial.sha(a.request) == a.request_sha and np.isfinite(a.minutes) and a.minutes > 0,
            'Invalid physical request or budget')
    a.inner_target, a.force_target_N, a.curvature_target = 1e-8, 1e-7, 3e-6
    a.outer_steps, a.inner_steps, a.fast_inner_steps = 16, 8, 12
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + 60 * a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
            run(a, json.loads(a.request.read_bytes()), Path(folder))
    except TimeoutError as e:
        radial.save(a.out / 'incomplete.json', dict(status='time_budget', reason=str(e)))
    except Exception as e:
        radial.save(a.out / 'incomplete.json', dict(status='failed', exception=type(e).__name__, reason=str(e)))
        raise


if __name__ == '__main__':
    main()
