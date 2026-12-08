"""Recover an explicit ambient map from saved complete two-jets without repeating the old Green solves."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import svd
from scipy.optimize import linprog

import complete_geometry_proposal as original
from all_soft_release import direction, envelope
from joined_material import member


def checkpoint(out, report):
    path = out / 'actual-coefficient-recovery-report.json'
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(report, indent=2))
    temporary.replace(path)


def restore_first_proposal(states, history, out, report):
    normals, selected, added_ids, weights = [], [], [[], []], []
    for state in states:
        normal, _, part, margins = original.evaluate_geometry(state, state['W6'])
        normals.append(normal)
        selected.append(original.selected_stations(state, part, margins))
        works, _ = original.objective_rows(state)
        weights.extend(works)
    stage = [entry for entry in history if entry.get('step') == 0 and 'actual_margins' in entry]
    audit = report['first_stage'] = []
    for attempt in sorted({entry['attempt'] for entry in stage}):
        rows, rhs = [], []
        for grid, state in enumerate(states):
            ids = np.union1d(selected[grid], np.asarray(added_ids[grid], dtype=int))
            a, b = original.geometry_rows(state, normals[grid], ids)
            rows.append(a)
            rhs.append(b)
        coeff, slope = original.common_step(np.vstack(rows), np.concatenate(rhs), np.asarray(weights), .32)
        del rows, a
        displacements = [direction(state['W6'], state['L'], coeff) for state in states]
        for entry in (entry for entry in stage if entry['attempt'] == attempt):
            alpha = entry['factor']
            expected = np.asarray(entry['actual_margins'])
            observed = []
            for grid, state in enumerate(states):
                trial = state['W6'] + alpha * displacements[grid]
                _, _, _, margins = original.evaluate_geometry(state, trial)
                observed.append(np.min(margins, axis=0))
                for column in range(3):
                    violated = np.flatnonzero(margins[:, column] < -2e-10)
                    if len(violated):
                        worst = violated[np.argsort(margins[violated, column])[:18]]
                        existing = np.union1d(selected[grid], added_ids[grid])
                        added_ids[grid].extend(map(int, np.setdiff1d(worst, existing)))
            error = float(np.max(np.abs(expected - observed)))
            audit.append(dict(attempt=int(attempt), factor=alpha, geometry_error=error, slope=slope))
            checkpoint(out, report)
            if error > 1e-7:
                raise ArithmeticError(('saved initial physical trial differs', audit[-1]))
            if entry.get('accepted'):
                restored = alpha * coeff
                np.savez_compressed(out / 'restored-first-ambient-map.npz', coefficients=restored)
                return restored
    raise ArithmeticError('the saved physical first-stage acceptance was absent')


def order_errors(actual, target):
    dif = np.max(np.abs(actual - target), axis=2)
    size = np.maximum(1., np.max(np.abs(target), axis=2))
    absolute = [np.max(dif[:, begin:end]) for begin, end in ((0, 1), (1, 3), (3, 6))]
    scaled = [np.max((dif / size)[:, begin:end]) for begin, end in ((0, 1), (1, 3), (3, 6))]
    return np.asarray(absolute), np.asarray(scaled)


def fit_middle_map(states, endpoints, c1, c3, out, report):
    matrix, target = [], []
    inverse = []
    for grid, (state, final) in enumerate(zip(states, endpoints)):
        mask = np.max(np.abs(final[:, 0] - state['W6'][:, 0]), axis=1) > 1e-9
        eligible = np.flatnonzero(mask)
        if len(eligible) < 1280:
            raise ArithmeticError(('insufficient active samples', grid, len(eligible)))
        rng = np.random.default_rng(832736 + grid)
        sample = np.sort(rng.choice(eligible, 1536 if len(eligible)>=1536 else len(eligible), replace=False))
        start = state['W6'][sample]
        first = start + direction(start, state['L'], c1)
        final_subset = final[sample]
        second = final_subset.copy()
        for iterations in range(64):
            residual = final_subset - (second + direction(second, state['L'], c3))
            error = np.max(np.abs(residual) / np.maximum(1., np.abs(final_subset)))
            if error < 4e-14:
                break
            second += residual
        if error > 3e-12:
            raise ArithmeticError(('third physical map inverse', grid, error))
        inverse.append(dict(grid=grid, vertices=len(sample), iterations=iterations, scaled_max=float(error)))
        fields = original.individual_fields(first, state['L'])
        scale = np.maximum(1., np.max(np.abs(second), axis=2))
        matrix.append((fields / scale[:, :, None]).reshape(-1, original.WIDTH))
        target.append(((second - first) / scale[:, :, None]).reshape(-1, 3))
    report['third_map_inverse_at_recorded_stations'] = inverse
    M, Y = np.vstack(matrix), np.vstack(target)
    result = np.zeros(original.WIDTH)
    fits = report['separate_axis_inversion'] = []
    for axis in range(3):
        which = np.flatnonzero(original.COMPONENT == axis)
        A, y = M[:, which], Y[:, axis]
        U, singular, vt = svd(A, full_matrices=False, check_finite=True)
        measured = U.T @ y
        candidates = []
        for cutoff in (1e-11, 5e-13, 2e-14):
            keep = singular > cutoff * singular[0]
            tested = vt[keep].T @ (measured[keep] / singular[keep])
            candidates.append((tested, 'minimum_l2', cutoff))
            # The old LP imposed a weighted l1 bound. Use its exact weights to remove
            # weakly determined coefficients. The expanded box only absorbs roundoff
            # in observations divided by small singular values.
            rhs = measured[keep] / singular[keep]
            eps = np.maximum(3e-12, 3e-13 / singular[keep])
            B = np.column_stack((vt[keep], -vt[keep]))
            costs = 8. + original.WAVENUMBER[which]
            lp = linprog(np.r_[costs, costs], A_ub=np.vstack((B, -B)),
                         b_ub=np.r_[rhs + eps, -rhs + eps], bounds=(0., None),
                         method='highs', options={'primal_feasibility_tolerance':1e-10,
                                                  'dual_feasibility_tolerance':1e-10})
            if lp.success:
                c = lp.x[:len(which)] - lp.x[len(which):]
                for threshold in (2e-9, 1e-10):
                    active = abs(c) > threshold
                    if not np.any(active):
                        continue
                    refined = np.zeros_like(c)
                    refined[active] = np.linalg.lstsq(A[:, active], y, rcond=2e-14)[0]
                    candidates.append((refined, 'weighted_l1_active_refit', cutoff))
        scores = [(float(np.max(abs(A @ c - y))), float(abs(c) @ (8.+original.WAVENUMBER[which])))
                  for c, _, _ in candidates]
        admissible = [j for j, (err, budget) in enumerate(scores) if err < 1e-11]
        best = min(admissible, key=lambda j:scores[j][1]) if admissible else min(range(len(candidates)), key=lambda j:scores[j][0])
        result[which] = candidates[best][0]
        fits.append(dict(axis=axis, fit=scores[best][0], budget=scores[best][1],
                         choice=candidates[best][1], relative_SVD_cut=candidates[best][2],
                         retained=int(np.count_nonzero(result[which])), largest=float(singular[0]),
                         smallest=float(singular[-1]), columns=len(which)))
    checkpoint(out, report)
    return result


def main():
    _, _, input_dir, output_dir = sys.argv
    root, out = Path(input_dir), Path(output_dir)
    out.mkdir(exist_ok=True)
    history = json.loads(member(root, 'actual-physical-steps-and-all-proposal-trials.json').read_text())
    states, endpoints = [], []
    c3 = None
    for grid in range(2):
        base = member(root, f'whole-free-transition-ambient-physical-trial-finite_screen-{grid}.npz')
        final = member(root, f'last-complete-focal-and-ray-guarded-global-surface-{grid}.npz')
        keys = ('W6','F','s','L','strip_shape','side_shape','cap_shape','u','G','T','I','levels','left','right')
        with np.load(base) as data:
            z = {key:data[key] for key in keys}
        for key in ('L','T','I'):
            z[key] = float(z[key])
        with np.load(final) as data:
            endpoints.append(data['W6'])
            increment = data['most_recent_mode_increment']
            if c3 is not None and not np.array_equal(c3, increment):
                raise ArithmeticError('third coefficient vectors differ between grids')
            c3 = increment
        states.append(z)
    report = {'saved_grid_sizes':[len(z['W6']) for z in states], 'new_shape_steps':0,
              'original_forward_Green_solves':0, 'base_coarea_adjoint_count':2}
    checkpoint(out, report)
    c1 = restore_first_proposal(states, history, out, report)
    c2 = fit_middle_map(states, endpoints, c1, c3, out, report)
    coeffs = np.stack((c1, c2, c3))
    report['envelopes'] = [list(envelope(c)) for c in coeffs]
    np.savez_compressed(out / 'three-recoverable-ambient-world-maps.npz',
                        coefficients=coeffs, modes=np.asarray(original.MODES), frequency=original.FREQ)
    report['two_independent_full_grid_checks'] = []
    for grid, (state, final) in enumerate(zip(states, endpoints)):
        absolute, scaled = np.zeros(3), np.zeros(3)
        for beg in range(0, len(final), 4096):
            sel = slice(beg, beg+4096)
            W = state['W6'][sel].copy()
            for coeff in coeffs:
                W += direction(W, state['L'], coeff)
            ab, sc = order_errors(W, final[sel])
            absolute = np.maximum(absolute, ab)
            scaled = np.maximum(scaled, sc)
        report['two_independent_full_grid_checks'].append(dict(grid=grid, count=len(final),
                                                               abs012=absolute.tolist(), scaled012=scaled.tolist()))
        checkpoint(out, report)
    print('WORLD_MAP_RECOVERY', json.dumps(report), flush=True)
    if envelope(c2)[1] > .1605 or any(np.max(np.asarray(item['scaled012'])/[8e-10,9e-9,8e-8])>1
                                      for item in report['two_independent_full_grid_checks']):
        raise ArithmeticError('numerical map recovery does not yet meet the advertised sampled tolerances')


if __name__ == '__main__':
    main()
