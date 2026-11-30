"""Run152: full finite geometry and position-envelope restoration on a frozen independent metric.

The entire R1193 field has an independent fixed target, including movable t=0
positions, a sparse whole Cartesian correction, and three actual Gram rows.
After all original line trials an extra direction solves
a convex local model of the maximum curvature and both signed normal-ball
violations. Every extra trial is accepted only by the original TRUE finite
geometry filter. The affine normal-ball model contains each current nearest
distinct point, not all unvisited pairs; fresh true queries still cover all
pairs at every physical trial. No continuum tube follows from this solver.
"""
import numpy as np
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

import r1193_sparse_physical_inverse as previous

original = previous.original


def symmetric(values):
    a, b, c = values.T
    return np.stack((np.stack((a, b), -1), np.stack((b, c), -1)), -2)


def scaled_coordinates(blocks, physical):
    """The inverse of S=L^{-T}; the original physical damping is unchanged."""
    right = np.asarray(physical).reshape(blocks.shape).transpose(1, 2, 0)
    answer = (blocks.lower.swapaxes(-1, -2) @ right[..., None])[..., 0]
    return answer.transpose(2, 0, 1).reshape(-1)


class GeometryModel:
    """One convex affine-matrix model on EVERY current material/time node.

    Curvature uses a full symmetric 2-by-2 shape variation, so repeated
    eigenvalues are handled by their complete Rayleigh circle, not by two
    selected eigenvectors. The separation terms use both actual signed
    centers and their present nearest distinct material points.
    """
    def __init__(self, problem, coefficients):
        self.problem = problem
        self.shape = problem.w.shape
        self.required = float(problem.cfg['inverse_radius'])
        self.radius = 1. / self.required
        self.features = problem.tab.b
        self.position_envelope = float(problem.cfg['position_envelope'])
        current = problem.raw + problem.apply(coefficients)
        self.states = []
        self.curvature_points = 0
        self.ball_rows = 0
        for phase_index, phase in enumerate(problem.ph):
            jets = current[:, :, phase_index]
            f, second, metric, inv, normal, area, eigen, vectors = original.geometry(
                jets, np.ones(len(jets)))
            ii = symmetric(np.sum(second * normal[:, None, :], axis=-1))
            shape = inv @ ii @ inv.transpose(0, 2, 1)
            shape = .5 * (shape + shape.transpose(0, 2, 1))
            points = jets[:, 0]
            balls = original.signed_ball_queries(
                cKDTree(points), points, normal, self.radius)
            origins, ends, signs = balls['origin'], balls['target'], balls['signs']
            displacement = (points[ends] - points[origins]
                            - self.radius * signs[:, None] * normal[origins])
            distance = np.linalg.norm(displacement, axis=-1)
            if np.any(distance <= 1.e-14):
                raise ArithmeticError('A true signed ball center coincides with a training vertex')
            directions = displacement / distance[:, None]
            self.states.append(dict(
                phase_index=phase_index, phase=float(phase), f=f, second=second,
                inv=inv, normal=normal, area=area, shape=shape,
                origins=origins, ends=ends, signs=signs, directions=directions,
                ball_values=1. - distance / self.radius,
                position_delta=points-problem.raw[:,0,phase_index]))
            self.curvature_points += len(jets)
            self.ball_rows += len(origins)

    def coefficient_row(self, state, first, row, second=None, other=None):
        spatial = np.asarray(self.features[6*first:6*(first+1)].T @ row)
        if second is not None:
            spatial += np.asarray(self.features[6*second:6*(second+1)].T @ other)
        time = self.problem.tau[state['phase_index']]
        return (time[:, None, None] * spatial[None, :, :]).reshape(-1)

    def oracle(self, physical):
        """Max over all affine spectral directions and current ball rows."""
        physical = np.asarray(physical).reshape(self.shape)
        delta = None if not np.any(physical) else self.problem.apply(physical)
        best = dict(value=0., kind='zero', row=None)
        for state in self.states:
            index = state['phase_index']
            f, inv, shape = state['f'], state['inv'], state['shape']
            normal, area = state['normal'], state['area']
            if delta is None:
                varied_shape = shape
                ball_values = state['ball_values']
            else:
                dj = delta[:, :, index]
                df = dj[:, 1:3]
                crossed = np.cross(df[:, 0], f[:, 1]) + np.cross(f[:, 0], df[:, 1])
                dn = (crossed - normal * np.sum(normal * crossed, axis=-1)[:, None]) / area[:, None]
                dmetric = df @ f.transpose(0, 2, 1) + f @ df.transpose(0, 2, 1)
                normalized = inv @ dmetric @ inv.transpose(0, 2, 1)
                dii = symmetric(np.sum(
                    dj[:, 3:6] * normal[:, None, :] + state['second'] * dn[:, None, :],
                    axis=-1))
                differential = (inv @ dii @ inv.transpose(0, 2, 1)
                                - .5 * (normalized @ shape + shape @ normalized))
                differential = .5 * (differential + differential.transpose(0, 2, 1))
                varied_shape = shape + differential
                i, q = state['origins'], state['ends']
                movement = (dj[q, 0] - dj[i, 0]
                            - self.radius * state['signs'][:, None] * dn[i])
                ball_values = (state['ball_values']
                               - np.sum(state['directions'] * movement, axis=-1) / self.radius)
            values, vectors = np.linalg.eigh(varied_shape)
            at = int(np.argmax(np.abs(values)))
            vertex, component = divmod(at, 2)
            value = float(abs(values[vertex, component]) / self.required - 1.)
            if value > best['value']:
                best = dict(value=value, kind='curvature', state=state, vertex=vertex,
                            direction=vectors[vertex, :, component].copy(),
                            sign=1. if values[vertex, component] >= 0. else -1.)
            at = int(np.argmax(ball_values))
            value = float(ball_values[at])
            if value > best['value']:
                best = dict(value=value, kind='signed_ball', state=state, entry=at)
            departure = state['position_delta'] if delta is None else state['position_delta']+dj[:,0]
            lengths = np.linalg.norm(departure,axis=-1)
            at = int(np.argmax(lengths))
            value = float(lengths[at]/self.position_envelope-1.)
            if value > best['value']:
                best = dict(value=value,kind='position_envelope',state=state,vertex=at,
                            direction=departure[at]/lengths[at])
        if best['kind'] == 'zero':
            return 0., np.zeros(np.prod(self.shape), dtype=float), 0., dict(kind='zero')
        state = best['state']
        if best['kind'] == 'curvature':
            i, v, sign = best['vertex'], best['direction'], best['sign']
            inv, shape = state['inv'][i], state['shape'][i]
            normal, f, second = state['normal'][i], state['f'][i], state['second'][i]
            material = inv.T @ v
            weighted = inv.T @ (shape @ v)
            h = np.outer(material, material)
            mixed = np.outer(material, weighted) + np.outer(weighted, material)
            weights = np.array((h[0, 0], 2. * h[0, 1], h[1, 1]))
            normal_gradient = np.sum(weights[:, None] * second, axis=0)
            first = -mixed @ f + original.normal_adj(
                f[None], normal[None], np.array([state['area'][i]]),
                normal_gradient[None])[0]
            row = np.zeros((6, 3))
            row[1:3] = first
            row[3:6] = weights[:, None] * normal
            row *= sign / self.required
            coefficients = self.coefficient_row(state, i, row)
            intercept = float(sign * (v @ shape @ v) / self.required - 1.)
            witness = dict(kind='curvature', phase=state['phase'],
                           point=self.problem.mesh.address(i), sign=int(sign),
                           current_frame_direction=v.tolist())
        elif best['kind'] == 'signed_ball':
            entry = best['entry']
            i, q = int(state['origins'][entry]), int(state['ends'][entry])
            sign = float(state['signs'][entry])
            direction = state['directions'][entry]
            row, end = np.zeros((6, 3)), np.zeros((6, 3))
            row[0], end[0] = direction / self.radius, -direction / self.radius
            row[1:3] = original.normal_adj(
                state['f'][i:i+1], state['normal'][i:i+1], state['area'][i:i+1],
                (sign * direction)[None])[0]
            coefficients = self.coefficient_row(state, i, row, q, end)
            intercept = float(state['ball_values'][entry])
            witness = dict(kind='signed_ball', phase=state['phase'], sign=int(sign),
                           first=self.problem.mesh.address(i), second=self.problem.mesh.address(q))
        else:
            i,direction=best['vertex'],best['direction']
            row=np.zeros((6,3));row[0]=direction/self.position_envelope
            coefficients=self.coefficient_row(state,i,row)
            intercept=float(direction@state['position_delta'][i]/self.position_envelope-1.)
            witness=dict(kind='position_envelope',phase=state['phase'],
                         point=self.problem.mesh.address(i),direction=direction.tolist())
        affine = intercept + float(coefficients @ physical.reshape(-1))
        witness['affine_identity_discrepancy'] = float(affine - best['value'])
        return best['value'], coefficients, intercept, witness


def simplex_dual(matrix, intercept, preferred, mu, weights, cfg):
    """Frank-Wolfe on a genuine finite simplex; return its actual dual gap."""
    gram = matrix @ matrix.T
    h = intercept + matrix @ preferred
    product = gram @ weights
    gap = np.inf
    used = 0
    for used in range(1, cfg['geometry_dual_iterations'] + 1):
        gradient = mu * product - h
        vertex = int(np.argmin(gradient))
        gap = max(0., float(weights @ gradient - gradient[vertex]))
        if gap <= cfg['geometry_dual_tolerance']:
            break
        denominator = mu * float(gram[vertex, vertex] - 2.*product[vertex] + weights @ product)
        fraction = min(1., gap / max(denominator, 1.e-300))
        weights *= 1. - fraction
        weights[vertex] += fraction
        product = (1. - fraction) * product + fraction * gram[:, vertex]
    # Recompute after the last real update, including an iteration-budget end.
    gradient = mu * (gram @ weights) - h
    gap = max(0., float(weights @ gradient - gradient.min()))
    return weights, gap, used


def minimax_step(model, blocks, preferred_physical, cfg, multiplier):
    """Return a direction and its full-model primal/dual evidence, not a tube."""
    preferred = scaled_coordinates(blocks, preferred_physical)
    value, physical_row, intercept, witness = model.oracle(preferred_physical)
    row = blocks.transpose(physical_row)
    squared = float(row @ row)
    if value == 0. or squared <= 1.e-28:
        return np.asarray(preferred_physical).copy(), dict(
            oracle_calls=1, bundle_size=1, value_at_preferred=value,
            zero_gradient=bool(squared <= 1.e-28), no_extra_direction=True,
            witness=witness)
    mu = float(np.clip(
        multiplier * cfg['geometry_proximal_factor']
        * max(value, cfg['geometry_target_margin']) / squared, 1.e-12, 1.e12))
    atoms, offsets = [row], [intercept]
    weights = np.ones(1)
    best_primal, best_dual = np.inf, -np.inf
    best_step = np.asarray(preferred_physical).copy()
    best_value = value
    best_witness = witness
    total_dual, final_simplex_gap, gap = 0, None, np.inf
    oracle_calls = 1
    for iteration in range(cfg['geometry_bundle_iterations']):
        matrix = np.asarray(atoms)
        offsets_array = np.asarray(offsets)
        weights, local_gap, used = simplex_dual(
            matrix, offsets_array, preferred, mu, weights, cfg)
        total_dual += used
        final_simplex_gap = local_gap
        combination = matrix.T @ weights
        scaled = preferred - mu * combination
        physical = blocks.forward(scaled).reshape(model.shape)
        value, physical_row, intercept, witness = model.oracle(physical)
        oracle_calls += 1
        norm2 = float(combination @ combination)
        primal = float(value + .5 * mu * norm2)
        dual = float(weights @ (offsets_array + matrix @ preferred) - .5 * mu * norm2)
        if primal < best_primal:
            best_primal, best_step, best_value, best_witness = primal, physical.copy(), value, witness
        best_dual = max(best_dual, dual)
        gap = max(0., best_primal - best_dual)
        if gap <= cfg['geometry_bundle_tolerance']:
            break
        row = blocks.transpose(physical_row)
        duplicate = any(
            abs(intercept - old_b) <= 1.e-13 and
            np.max(np.abs(row - old_a)) <= 1.e-12 * max(1., np.max(np.abs(row)))
            for old_a, old_b in zip(atoms, offsets))
        if not duplicate:
            atoms.append(row)
            offsets.append(intercept)
            weights = np.r_[weights, 0.]
        # When the same atom returns, spend the next declared inner iteration
        # block on the same simplex rather than claiming convergence.
    report = dict(
        algorithm='full finite spectral, current signed-ball, and exact convex position-envelope minimax bundle',
        value_at_preferred=float(model.oracle(preferred_physical)[0]),
        affine_model_value=float(best_value), scaled_proximal_parameter=mu,
        full_model_primal=float(best_primal), full_model_dual=float(best_dual),
        full_model_gap=float(gap), simplex_gap=final_simplex_gap,
        bundle_converged=bool(gap <= cfg['geometry_bundle_tolerance']),
        bundle_size=len(atoms), oracle_calls=oracle_calls + 1,
        dual_iterations=int(total_dual), curvature_material_phase_points=model.curvature_points,
        signed_ball_rows=model.ball_rows, witness=best_witness,
        position_envelope=model.position_envelope,
        scope='Current finite spectral/ball affine model and exact convex nodal position norm only. Every real trial uses fresh complete finite geometry.')
    return best_step, report


def train(w, cfg, seed, jitter, progress=None):
    p = previous.Problem(w, cfg)
    z = w.z.copy()
    history = []
    rng = np.random.default_rng(seed)
    if jitter:
        z += rng.normal(size=z.shape) * cfg['jitter'] / (
            1 + p.reg / cfg['regularization']) / np.sqrt(z.size)
    rows, residual = p.eval(z)
    cost = float(residual @ residual)
    violation = max(r.finite_geometry_violation for r in rows)
    tolerance = cfg['geometry_relative_tolerance']
    stalls = 0
    for iteration in range(cfg['iterations']):
        operator, blocks = p.block_operator(rows, len(residual))
        rhs = np.r_[-residual, np.zeros(w.z.size)]
        ans = lsmr(operator, rhs, damp=0., atol=cfg['linear_atol'],
                   btol=cfg['linear_btol'], maxiter=cfg['krylov'])
        gn_step = blocks.forward(ans[0]).reshape(w.shape)
        before, before_violation = cost, violation
        restoring = violation > tolerance
        errors, trials, bundles = [], [], []
        used, accepted_direction = 0., 'none'
        original_position = None
        position_trial = 0.

        def candidate(direction, label):
            nonlocal z, rows, residual, cost, violation, used, accepted_direction, position_trial
            moved = p.apply(direction)[:, 0]
            maxmove = float(np.linalg.norm(moved, axis=-1).max())
            position_trial = maxmove
            scale = min(1., cfg['position_trust'] / max(1.e-30, maxmove))
            for factor in (1., .5, .25, .125, .0625, .03125, .015625, .0078125):
                weight = scale * factor
                try:
                    next_rows, next_residual = p.eval(z + weight * direction)
                    objective = float(next_residual @ next_residual)
                    next_violation = max(r.finite_geometry_violation for r in next_rows)
                except (ArithmeticError, ValueError, np.linalg.LinAlgError) as exc:
                    errors.append(dict(direction=label, type=type(exc).__name__, message=str(exc)))
                    continue
                trials.append(dict(direction=label, scale=float(weight), objective=objective,
                                   geometry_relative_violation=float(next_violation)))
                if restoring:
                    allowed = (next_violation <= tolerance or
                               next_violation < violation - max(1.e-14, 1.e-6 * violation))
                else:
                    allowed = next_violation <= tolerance and objective < cost
                if np.isfinite(objective) and allowed:
                    z, rows, residual, cost = z + weight * direction, next_rows, next_residual, objective
                    violation, used, accepted_direction = next_violation, weight, label
                    return True
            return False

        accepted = candidate(gn_step, 'original_gauss_newton')
        original_position = position_trial
        if not accepted:
            try:
                model = GeometryModel(p, z)
                preferred = np.zeros_like(z) if restoring else gn_step
                for factor in cfg['geometry_proximal_multipliers']:
                    multiplier = float(factor) * (1. + stalls)
                    step, report = minimax_step(model, blocks, preferred, cfg, multiplier)
                    report['declared_multiplier'] = float(factor)
                    report['stall_multiplier'] = 1. + stalls
                    bundles.append(report)
                    if candidate(step, 'geometry_bundle_' + str(factor)):
                        accepted = True
                        break
            except (ArithmeticError, ValueError, np.linalg.LinAlgError) as exc:
                errors.append(dict(direction='geometry_bundle', type=type(exc).__name__, message=str(exc)))
        stalls = 0 if accepted else stalls + 1
        row = dict(
            iteration=iteration, objective_before=before, objective_after=cost,
            accepted_scale=used, accepted_direction=accepted_direction,
            training_vertices=int(p.mesh.facts['vertices']),
            training_material_sha256=p.mesh.facts['material_address_sha256'],
            peak_gram=max(r.peak for r in rows),
            principal_absmax=max(r.curvature for r in rows),
            ordered_training_inverse=max(r.chord for r in rows),
            position_departure=max(r.position_departure for r in rows),
            position_witness=max(rows,key=lambda r:r.position_departure).position_witness,
            lsmr_iterations=int(ans[2]), lsmr_stop=int(ans[1]),
            lsmr_augmented_residual=float(ans[3]),
            lsmr_augmented_normal_residual=float(ans[4]),
            lsmr_operator_norm=float(ans[5]), lsmr_condition_estimate=float(ans[6]),
            temporal_preconditioner=blocks.report,
            position_trial=position_trial, original_gauss_newton_position_trial=original_position,
            trial_errors=errors, geometry_bundle=bundles,
            geometry_relative_violation_before=float(before_violation),
            geometry_relative_violation_after=float(violation),
            finite_geometry_feasible=bool(violation <= tolerance),
            restoring_geometry=bool(restoring),
            signed_ball_shortfall=max(r.ball_shortfall for r in rows),
            signed_ball_worst=max(rows, key=lambda r: r.ball_shortfall).ball_witness,
            geometry_trials=trials)
        if iteration == 0:
            row['training_topology'] = p.mesh.facts
        history.append(row)
        if progress:
            progress(dict(optimization=row))
    return z, history
