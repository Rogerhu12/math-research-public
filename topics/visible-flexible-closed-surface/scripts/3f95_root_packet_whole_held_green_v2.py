"""Actual signed spectral Green updates on the entire true held complement.

The parent, exact complete metric, native six-jets and old correction are
unchanged. Every candidate is re-evaluated as a physical Cartesian field.
Finite observations in this producer do not constitute a continuous proof.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.sparse import bmat, csr_matrix, eye, kron
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
WHOLE_SHA = '678585a8f49913ab425ec3f69d952f29b3cfce47898f82297517fa8830bd876b'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


WPATH = HERE / '3f95_root_packet_whole_held_complement.py'
if sha(WPATH) != WHOLE_SHA:
    raise ValueError('different original held-complement producer')
W = module('whole_held', WPATH)
KP = HERE / '3f95_root_packet_signed_pricing.py'
if sha(KP) != 'c4fc4f0841ddd36587635d0d27cf469317e9bf1e6ec1b2d5e3b057d5a5dccc18':
    raise ValueError('different signed spectral and curvature search')
K = module('signed_true_packet_supports', KP)
RI0 = K.Riesz


def masses(t, BSpline):
    nodes, weights = np.polynomial.legendre.leggauss(6)
    edges = np.unique(t)
    widths = np.diff(edges)
    x = ((edges[:-1] + edges[1:])[:, None] + widths[:, None] * nodes) / 2
    w = (widths[:, None] * weights / 2).ravel()
    basis = BSpline(t, np.eye(len(t) - 6), 5, extrapolate=False)
    B = [csr_matrix(basis(x.ravel(), nu=d)[:, 3:-3]) for d in range(3)]
    return [[p.T @ q.multiply(w[:, None]) for q in B] for p in B]


class Elastic:
    """Positive physical elasticity inverses, restricted to the actual free set."""

    def __init__(self, b, project):
        self.old = RI0(b, project)
        self.b, self.project = b, project
        from scipy.interpolate import BSpline
        X, Y = masses(b.tx, BSpline), masses(b.ty, BSpline)
        self.n = b.shape[0] * b.shape[1]
        self.idx = np.flatnonzero(b.allowed.ravel())
        ii = np.r_[self.idx, self.n + self.idx]
        A, B = kron(X[1][1], Y[0][0]), kron(X[0][0], Y[1][1])
        cross = kron(X[0][1], Y[1][0])
        Hess = (kron(X[2][2], Y[0][0]) + 2 * kron(X[1][1], Y[1][1])
                + kron(X[0][0], Y[2][2]))
        self.lu, self.nz = [], []
        for smooth in (.0007, .003):
            h = smooth ** 2 * Hess + eye(self.n) * 1e-8
            mat = bmat([[4 * A + 2 * B + h, 2 * cross],
                        [2 * cross.T, 2 * A + 4 * B + h]], format='csc')
            self.lu.append(splu(mat[ii, :][:, ii]))
            z = (A + B + h).tocsc()
            self.nz.append(splu(z[self.idx, :][:, self.idx]))

    def make(self, row, weight):
        r = self.project(row * self.old.allowed)
        a = r.reshape(self.n, self.b.shape[2], 3)[self.idx]
        n = len(self.idx)
        raw = np.concatenate((a[:, :, 0], a[:, :, 1]), axis=0)
        d = np.zeros((self.n, self.b.shape[2], 3))
        for lu, nz in zip(self.lu, self.nz):
            v = lu.solve(raw)
            d[self.idx, :, 0] += v[:n] * self.old.tw
            d[self.idx, :, 1] += v[n:] * self.old.tw
            d[self.idx, :, 2] += nz.solve(a[:, :, 2]) * self.old.tw * 400
        d = self.project(d.reshape(r.shape) * self.old.allowed)
        product = float(np.sum(r * d))
        if product <= 1e-18:
            return self.old.make(row, weight)
        return d * (weight / product)


def run(o):
    root, np, BSpline, unused = W.scientific()
    b, allowed = W.make_basis(root, np, 24, 32, 6)
    b.allowed = allowed
    c = W.load_c(np, b, allowed, o.current)
    o.out.mkdir(exist_ok=False, parents=True)
    gs = [W.make_grid(root, np, BSpline, b, o.parent, j) for j in (0, 1)]
    mask = allowed[:, :, None, None] * b.mask[None, None, :, :]
    project = lambda q: q * mask
    K.Riesz = Elastic
    previous = sha(o.current)
    W.emit('whole-held-green-start', source=sha(__file__), pricing_source=sha(KP),
           base=W.PARENT, current=previous, seed=W.SEED,
           axes=[[len(g.x), len(g.y), len(g.t)] for g in gs],
           free=int(allowed.sum() * np.count_nonzero(b.mask)))
    for step in range(1, o.steps + 1):
        before = [float(g.residual(c)[3].max()) for g in gs]
        directions, reports = K.proposals(root, b, gs, c, project, o.sites, o.rounds)
        best = None
        for j, d in enumerate(directions):
            for alpha in (1., .7, .5, .25, .125, .0625, .03125):
                z = c + alpha * d
                bound = root.field_bound(z)
                if bound > 1.5e-5 or np.any(z[~allowed]):
                    continue
                peaks = [float(g.residual(z)[3].max()) for g in gs]
                if max(peaks) >= max(before) - 1e-13:
                    continue
                if best and max(peaks) >= best[0]:
                    continue
                geometry = [g.geometry(z) for g in gs]
                if any(q['K'] > 9.38 or q['min_projection'] < .998
                       or q['nx'] > .0026 or q['ny'] > .044 for q in geometry):
                    continue
                best = max(peaks), z.copy(), peaks, geometry, alpha, j, bound
        if best is None:
            W.emit('no-accepted-physical-green-step', step=step, before=before,
                   exchange=reports, source=sha(__file__))
            break
        _, c, peaks, geometry, alpha, j, bound = best
        path = o.out / f'position-{step:02}.npz'
        with path.open('xb') as f:
            np.savez_compressed(f, C=c, tx=b.tx, ty=b.ty, modes=b.m,
                allowed=allowed, base=W.PARENT, seed_sha=W.SEED,
                previous=previous, source=sha(__file__), pricing_source=sha(KP),
                g_spec='native exact arithmetic mean at j*pi/48, j=0..47',
                physical_support='full signed patch excluding only the true positive-y grip')
        previous = sha(path)
        W.emit('accepted-physical-green-step', step=step, path=str(path),
               field=previous, before=before, after=peaks, geometry=geometry,
               alpha=alpha, direction=j, C0=bound, exchange=reports,
               whole_continuous_proof=False)
    W.emit('whole-held-green-terminal', field=previous, source=sha(__file__))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--parent', type=Path, required=True)
    p.add_argument('--current', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--steps', type=int, default=6)
    p.add_argument('--sites', type=int, default=18)
    p.add_argument('--rounds', type=int, default=9)
    run(p.parse_args())
