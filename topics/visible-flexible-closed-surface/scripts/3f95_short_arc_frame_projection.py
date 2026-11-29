#!/usr/bin/env python3
"""Frozen two-grid metric refinement by local tangent-frame clipping and global spline projection."""
import json
import os

from copy import copy

import numpy as np
from scipy.linalg import LinAlgError, cholesky_banded, cho_solve_banded
from scipy.sparse import csr_matrix


def frame_residual(v, w, goal):
    """Return A minus its Frobenius-nearest 3x2 frame with prescribed singular-value bounds."""
    if not np.isfinite(goal) or goal < 0:
        raise ValueError('Stretch defect goal must be finite and nonnegative')
    dot = lambda a, b: np.einsum('...c,...c->...', a, b)
    gram = np.empty((*v.shape[:-1], 2, 2))
    gram[..., 0, 0] = dot(v, v)
    gram[..., 1, 1] = dot(w, w)
    gram[..., 0, 1] = gram[..., 1, 0] = dot(v, w)
    values, axes = np.linalg.eigh(gram)
    if not np.isfinite(values).all() or np.min(values[..., 0]) <= 0:
        raise ValueError('Degenerate physical tangent pair in frozen field')
    sigma = np.sqrt(values)
    clipped = np.clip(sigma, np.sqrt(max(0.,1-goal)), np.sqrt(1+goal))
    # A V diag(1-clipped/sigma) V^T. No 3x3 singular frame is needed.
    change = (axes * (1-clipped/sigma)[..., None, :]) @ axes.swapaxes(-2, -1)
    rv = v*change[..., 0, 0, None] + w*change[..., 1, 0, None]
    rw = v*change[..., 0, 1, None] + w*change[..., 1, 1, None]
    defect = np.max(np.abs(values-1.), axis=-1)
    return rv, rw, defect


def add_factor(H, gradient, radial, angular, scale, residual, boost, floor, weight):
    """Accumulate normalized J^T W J and J^T W(A-Aclip) in true radial-major lower-band order."""
    nt, rc = radial.shape
    nu, components, ch = angular.shape
    if nt != boost.shape[0] or (nu, components) != residual.shape[1:] or H.shape[1] != rc*ch:
        raise ValueError('Inconsistent physical jet basis')
    # Each quintic radial row has six consecutive supports, including derivative rows at a knot.
    for r in radial:
        ids = np.flatnonzero(r)
        if ids.size and (ids[-1]-ids[0]+1)*ch > H.shape[0]:
            raise ArithmeticError('Physical radial basis exceeds the assembled lower band')
    Z = angular.reshape(nu*components, ch)
    gram0 = Z.T @ Z
    angular_grams = np.empty((nt, ch, ch))
    angular_rhs = np.empty((nt, ch))
    for t in range(nt):
        active = boost[t] > 0
        angular_grams[t] = floor*gram0
        if np.any(active):
            angular_rows = (angular[active]*np.sqrt(boost[t, active])[:, None, None]).reshape(-1, ch)
            angular_grams[t] += angular_rows.T @ angular_rows
        angular_rhs[t] = Z.T @ (residual[t]*(floor+boost[t])[:, None]).reshape(-1)
    rows = radial/scale[:, None]
    gradient += (weight*(rows.T @ angular_rhs)).ravel()
    grams = angular_grams.reshape(nt, ch*ch)
    ci, cj = np.indices((ch, ch))
    for gap in range(min(rc, H.shape[0]//ch)):
        count = rc-gap
        products = csr_matrix((rows[:, :count]*rows[:, gap:]).T)
        blocks = (weight*(products @ grams)).reshape(count, ch, ch)
        i, j = (np.triu_indices(ch) if gap == 0 else (ci.ravel(), cj.ravel()))
        band_offset = gap*ch+j-i
        first_index = np.arange(count)[:, None]*ch+i
        H[band_offset[None, :], first_index] += blocks[:, i, j]


def normal_system(models, metrics, x, goals, floor=.025):
    rc = models[0].factors[1, 0][0].shape[1]
    ch = models[0].factors[1, 0][1].shape[2]
    H = np.zeros((min(6, rc)*ch, rc*ch))
    gradient = np.zeros(rc*ch)
    info = []
    for m, g, goal in zip(models, metrics, goals):
        e, w = np.sqrt(g).T
        V, U = [p.reshape(*m.shape, 3) for p in m.jets(x, [(1, 0), (0, 1)])]
        rv, rw, defect = frame_residual(V/e[:, None, None], U/w[:, None, None], goal)
        boost = np.maximum(0., (defect/max(float(defect.max()), 1e-20)-.65)/.35)**2
        # Averaging each grid once prevents a finer observer from changing the target priorities.
        weight = 1./boost.size
        for key, scale, residual in (((1, 0), e, rv), ((0, 1), w, rw)):
            add_factor(H, gradient, *m.factors[key], scale, residual, boost, floor, weight)
        info.append(dict(peak=float(defect.max()), target=float(goal),
                         clipped=int(np.count_nonzero(defect > goal)),
                         above_weight_floor=int(np.count_nonzero(boost))))
    return H, gradient, info


def refine(proj, stage, x, steps, top):
    """Optional continuation of one actual fixed stage with unchanged target, placement and five gates."""
    if stage.frozen is None or steps < 1 or top < 1:
        raise ValueError('Require an actual frozen stage, positive steps and positive active count')
    # The incoming spectral stage has already recorded step zero.  Share its
    # actual models, cap and frozen target, but own every frame checkpoint.
    stage = copy(stage)
    parent = stage.work
    index = 1
    while True:
        stage.work = parent / ('same-g-frame-%02d' % index)
        try:
            stage.work.mkdir()
            break
        except FileExistsError:
            index += 1
    stage.records = stage.work / 'steps.jsonl'
    geo, design = proj.geo, proj.design
    models = (stage.train, stage.common)
    gt, gc = stage.fixed
    obs = tuple(design.observe(m, x, g, stage.cap) for m, g in zip(models, (gt, gc)))
    row = stage.record(0, x, gt, gc, obs, 'fixed_frame_input', {})
    if not row['feasible']:
        raise ValueError('Require two-grid feasibility at entry')
    line = proj.module('3f95_short_arc_stretch_line')
    proj.emit('fixed_frame_ray_fixture', **line.self_test())
    rounds = int(os.environ.get('ASTRA_FIXED_ROTATED_STRETCH','0'))
    if not 0 <= rounds <= 4:
        raise ValueError('ASTRA_FIXED_ROTATED_STRETCH must lie between zero and four')
    if rounds:
        rotated = proj.module('3f95_short_arc_rotating_stretch')
        spectral = proj.module('3f95_short_arc_frozen_spectral')
        proj.emit('fixed_rotated_stretch_fixture', **rotated.self_test(spectral))
    mu = .0001
    for it in range(1, steps+1):
        old = max(o['gram'] for o in obs)
        geometry = geo.prepare(proj.band, models, x)
        accepted = False
        attempts = []
        for rate in (.18, .08, .035, .012):
            goals = tuple((1-rate)*o['gram'] for o in obs)
            H, grad, info = normal_system(models, (gt, gc), x, goals)
            if any(abs(i['peak']-o['gram']) > max(2e-12*old, 3e-13) for i, o in zip(info, obs)):
                raise ArithmeticError('Local physical tangent frames disagree with frozen Gram observer')
            sc = 1/np.sqrt(np.maximum(H[0], 1e-14))
            for k in range(len(H)):
                H[k, :len(x)-k] *= sc[k:]*sc[:len(x)-k]
            H[0] += mu
            try:
                chol = cholesky_banded(H, lower=True, check_finite=False)
                del H
                y0 = cho_solve_banded((chol, True), -sc*grad, check_finite=False)
                guide = (geometry if rate in (.18, .035) else proj.buffered(geometry))
                dx = sc*y0
                pool = {}
                for _ in range(2):
                    A, b, sites = geo.cuts(guide, dx, top)
                    pool.update({tuple(key): (a, h) for key, a, h in zip(sites, A, b)})
                    A = np.stack([pair[0] for pair in pool.values()])
                    b = np.array([pair[1] for pair in pool.values()])
                    dx, rep = geo.linear_projection(chol, sc, grad, A, b, y0=y0, tol=1e-7)
                directions = [(dx, dict(exchange=0, cuts=len(pool), **rep))]
                if rounds:
                    try:
                        directions.extend(rotated.exchange(proj, spectral, models, (gt,gc), x, goals, dx,
                                                           chol, sc, grad, y0, guide, top, rounds))
                    except (ValueError, LinAlgError, ArithmeticError) as error:
                        attempts.append(dict(rate=rate, rotated_error=str(error)))
                del chol
            except (ValueError, LinAlgError, ArithmeticError) as error:
                attempts.append(dict(rate=rate, error=str(error)))
                mu = min(1e3, mu*4)
                continue
            best = None
            rays = []
            for direction, proposal in directions:
                if not np.isfinite(direction).all():
                    raise ArithmeticError('Nonfinite frame-projection direction')
                ranks, ray = line.proposals(models, x, direction, (gt,gc), [o['gram'] for o in obs])
                rays.append(dict(ray=ray, **proposal))
                for alpha in ranks:
                    y = x+alpha*direction
                    trial = []
                    for m, g in zip(models, (gt,gc)):
                        observed = design.observe(m, y, g, stage.cap)
                        if not geo.sample_feasible(observed) or not np.isfinite(observed['gram']) or observed['gram'] >= old:
                            break
                        trial.append(observed)
                    if len(trial) != 2 or trial[1]['gram'] >= obs[1]['gram']:
                        continue
                    peak = max(o['gram'] for o in trial)
                    if best is None or (peak,trial[1]['gram']) < (best[0],best[1][1]['gram']):
                        best = (peak,trial,y,alpha,proposal)
                    break
            evidence = dict(rate=rate, grids=info, mu=mu, directions=rays)
            attempts.append(evidence)
            if best is not None:
                peak, trial, x, alpha, proposal = best
                obs = tuple(trial)
                row = stage.record(it, x, gt, gc, obs, 'fixed_frame_descent',
                                   dict(**evidence, alpha=alpha, selected_exchange=proposal['exchange'],
                                        old_union_peak=old, new_union_peak=peak))
                mu = max(1e-7, mu*.7)
                accepted = True
                break
            mu = min(1e3, mu*3)
        if not accepted:
            proj.emit('fixed_frame_stall', space=stage.space, step=it, attempts=attempts,
                      target=row['target_sha'], common_target=row['common_target_sha'])
            break
    proj.emit('fixed_frame_selected', selected=row, steps_sha=proj.arc.hashfile(stage.records))
    return x, row


def self_test():
    rng = np.random.default_rng(356)
    nt, nu, rc, ch = 9, 5, 7, 4
    v, w = rng.normal(size=(2, nt, nu, 3))
    r, s, _ = frame_residual(v, w, .03)
    A = np.stack([v, w], axis=-1)
    U, sigma, vh = np.linalg.svd(A, full_matrices=False)
    nearest = (U*np.clip(sigma, np.sqrt(.97), np.sqrt(1.03))[..., None, :]) @ vh
    projection_error = float(np.max(abs(A-nearest-np.stack([r, s], axis=-1))))
    for goal in (0.,1.,2.6):
        rv, rw, _ = frame_residual(v,w,goal)
        wanted = (U*np.clip(sigma,np.sqrt(max(0.,1-goal)),np.sqrt(1+goal))[...,None,:]) @ vh
        projection_error = max(projection_error,float(np.max(abs(A-wanted-np.stack([rv,rw],axis=-1)))))
    radial = np.zeros((nt, rc))
    for t in range(nt):
        i = t % (rc-4)
        radial[t, i:i+5] = rng.normal(size=5)
    angular = rng.normal(size=(nu, 3, ch))
    scale = 1.+rng.random(nt)
    boost = rng.random((nt, nu));boost[boost < .4] = 0.
    floor, weight = .03, .057
    H = np.zeros((6*ch, rc*ch));g = np.zeros(rc*ch)
    add_factor(H, g, radial, angular, scale, r, boost, floor, weight)
    J = np.einsum('tn,jck->tjcnk', radial/scale[:, None], angular).reshape(-1, rc*ch)
    W = np.repeat(weight*(floor+boost).ravel(), 3)
    expected = J.T @ (W[:, None]*J)
    dense = np.zeros_like(expected)
    for k in range(H.shape[0]):
        indices = np.arange(H.shape[1]-k)
        dense[indices+k, indices] = dense[indices, indices+k] = H[k, :len(indices)]
    band_error = float(np.max(abs(dense-expected)))
    rhs_error = float(np.max(abs(g-J.T @ (W*r.ravel()))))
    if projection_error > 5e-13 or max(band_error, rhs_error) > 2e-11:
        raise ArithmeticError(('Dense SVD/clipped band fixture failed', projection_error, band_error, rhs_error))
    return dict(nearest_frame=projection_error, full_banded_hessian=band_error, physical_rhs=rhs_error)


if __name__ == '__main__':
    print(json.dumps(self_test(), allow_nan=False))
