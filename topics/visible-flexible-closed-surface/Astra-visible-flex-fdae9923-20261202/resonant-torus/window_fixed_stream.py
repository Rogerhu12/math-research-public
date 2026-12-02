"""Nested physical B-spline/Fourier refinement of the fixed R9009 metric.

All first-stage grids remain.  Knot insertion and angular zero-padding embed
the actual previous position; the reference functions and phase stay fixed.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr
from window_fixed_fit import WindowField, FixedReference, Grid as DenseGrid, angular


class Grid(DenseGrid):
    """Same six physical jets and quadrature, generated eight radial rows at a time."""
    def __init__(self, reference, knots, modes, y, u, label):
        self.y, self.u, self.label = y, u, label
        n = len(knots)-6
        spline = BSpline(knots, np.eye(n), 5)
        self.B = [spline(y, nu=d)[:, 3:-3] for d in range(3)]
        self.desc, self.A = angular(u, modes)
        self.base = [np.empty((len(y), len(u), 3)) for _ in range(6)]
        self.e = np.empty((len(y), 1)); self.g = np.empty((len(y), 1))
        self.eu = np.empty((len(y), len(u))); self.t = np.empty_like(self.eu)
        for start in range(0, len(y), 8):
            sl = slice(start, min(start+8, len(y)))
            base, e, g, uu, t = reference.evaluate(y[sl], u)
            for target, value in zip(self.base, base): target[sl] = value
            self.e[sl], self.g[sl] = e, g
            self.eu[sl], self.t[sl] = uu*np.sqrt(g), t
        self.ev = np.sqrt(self.e)
        self.shape = self.B[0].shape[1], len(self.desc)
        self.npoints = len(y)*len(u)
        print(json.dumps(dict(prepared_grid=label, radial_rows=len(y), angular_nodes=len(u))), flush=True)


def embed(path, knots, modes):
    raw = np.load(path)
    old = BSpline(raw['knots'], np.pad(raw['coeff'], ((3, 3), (0, 0))), 5)
    old_desc = [tuple(v) for v in raw['desc']]
    desc = angular(np.array([0.]), modes)[0]
    if not set(old_desc).issubset(set(desc)):
        raise ValueError('angular space is not nested')
    desired, present = Counter(knots), Counter(old.t)
    if any(desired[k] < count for k, count in present.items()):
        raise ValueError('radial space is not nested')
    fine = old
    for knot in sorted(desired):
        count = desired[knot]-present[knot]
        if count:
            fine = fine.insert_knot(knot, count)
    assert np.array_equal(fine.t, knots)
    coeff = np.zeros((len(knots)-6, len(desc)))
    cols = [desc.index(v) for v in old_desc]
    coeff[:, cols] = fine.c
    refined = BSpline(knots, coeff, 5)
    y = np.r_[0., (np.arange(117)+.39)/117, 1.]
    errors = [float(np.max(abs(refined(y, nu=d)[:, cols]-old(y, nu=d)))) for d in range(3)]
    assert np.max(abs(coeff[:3])) == 0 and np.max(abs(coeff[-3:])) == 0
    print(json.dumps(dict(exact_space_embedding_numeric_differences=errors,
                          parent_coeff_sha=hashlib.sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest())), flush=True)
    return coeff[3:-3], int(raw['reference_order'])


def run(args):
    knots = np.r_[np.zeros(6), np.arange(1, args.spans)/args.spans, np.ones(6)]
    c, order = embed(args.parent, knots, args.modes)
    field = WindowField(args.source)
    reference = FixedReference(field, order)
    rules = [(73, 72, .37, .0), (101, 84, .61, .29),
             (129, 96, .37, .0), (197, 128, .61, .29),
             (271, 144, .19, .43), (383, 192, .53, .17)]
    grids = []
    for ny, nu, sy, su in rules:
        y = np.unique(np.r_[0., (np.arange(ny)+sy)/ny, .4, .5, 1.])
        u = 2*np.pi*(np.arange(nu)+su)/nu
        grids.append(Grid(reference, knots, args.modes, y, u, f'{ny}x{nu}-{sy}-{su}'))
    shape = grids[0].shape
    assert c.shape == shape
    diag = np.zeros(shape)
    for grid in grids:
        p = np.mean(grid.A[0]**2, axis=(0, 2))
        q = np.mean(grid.A[1]**2, axis=(0, 2))
        diag += ((grid.B[1]**2/grid.e).mean(axis=0)[:, None]*p[None, :]
                 +(grid.B[0]**2/grid.g).mean(axis=0)[:, None]*q[None, :])/len(grids)
    scale = 1/np.sqrt(np.maximum(diag, 1e-12))

    def observe(co):
        rows = [grid.state(co, True)[-1] for grid in grids]
        return rows, max(x['gram'] for x in rows), max(x['curvature'] for x in rows)

    rows, peak, curvature = observe(c)
    print(json.dumps(dict(initial=rows, variables=int(c.size), reference_order=order,
                          initial_coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest())), flush=True)
    for step in range(args.steps):
        states = [grid.state(c) for grid in grids]
        weights = [np.sqrt((1+(s[3]/max(.35*peak, 1e-10))**2)/(len(grids)*grid.npoints))[:, :, None]
                   for grid, s in zip(grids, states)]
        lengths = [3*grid.npoints for grid in grids]
        def mv(z):
            dc = z.reshape(shape)*scale
            return np.concatenate([(grid.forward(dc, s[1], s[2])*w).ravel()
                                   for grid, s, w in zip(grids, states, weights)])
        def rmv(z):
            ret = np.zeros(shape); start = 0
            for grid, s, w, n in zip(grids, states, weights, lengths):
                rr = z[start:start+n].reshape(len(grid.y), len(grid.u), 3)*w
                ret += grid.reverse(rr, s[1], s[2]); start += n
            return (ret*scale).ravel()
        op = LinearOperator((sum(lengths), c.size), matvec=mv, rmatvec=rmv)
        rhs = -np.concatenate([(s[0]*w).ravel() for s, w in zip(states, weights)])
        solve = lsmr(op, rhs, damp=args.ridge, atol=args.tol, btol=args.tol, maxiter=args.iterations)
        direction = solve[0].reshape(shape)*scale
        print(json.dumps(dict(linear_step=step+1, iterations=int(solve[2]), residual=float(solve[3]),
                              normal_residual=float(solve[4]), direction_norm=float(np.linalg.norm(direction)))), flush=True)
        accepted = False
        for alpha in (1., .5, .25, .125, .0625, .03125, .015625, .0078125):
            trial = c+alpha*direction
            report, p, k = observe(trial)
            area = min(row['area'] for row in report)
            D = max(row['diameter_observation'] for row in report)
            if p < peak*(1-1e-9) and k < args.curvature and area > .05 and D < 1.30:
                c, peak, curvature = trial, p, k
                path = args.output.with_name(args.output.stem+f'-{step+1}.npz')
                np.savez(path, coeff=c, knots=knots, desc=np.asarray(grids[0].desc), reference_order=order)
                print(json.dumps(dict(accepted=step+1, alpha=alpha, grids=report,
                                      coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),
                                      archive_sha=hashlib.sha256(path.read_bytes()).hexdigest())), flush=True)
                accepted = True; break
            print(json.dumps(dict(rejected=step+1, alpha=alpha, gram=p, curvature=k, area=area, diameter=D)), flush=True)
        if not accepted:
            break
    np.savez(args.output, coeff=c, knots=knots, desc=np.asarray(grids[0].desc), reference_order=order)
    print(json.dumps(dict(final_coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(), final=observe(c)[0])), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--parent', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--spans', type=int, default=48)
    p.add_argument('--modes', type=int, default=8)
    p.add_argument('--steps', type=int, default=5)
    p.add_argument('--iterations', type=int, default=240)
    p.add_argument('--tol', type=float, default=3e-8)
    p.add_argument('--ridge', type=float, default=.001)
    p.add_argument('--curvature', type=float, default=7.8)
    run(p.parse_args())
