"""Refine the complete physical clock against one immutable Fourier metric.

The metric is supplied once as all signed material frequencies and literal
coefficients. Every checkpoint retains that same complete pair of arrays.
Changing spatial/time resolution evaluates the same continuous tensor.
The former mean-radius anchor is released: a mean cylindrical radius is a
shape variable, not an ambient Euclidean gauge. All physical Gram, curvature,
diameter, immersion, material-witness and exchanged chord rows are retained.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.sparse.linalg import LinearOperator
import larger_torus_finite_clock as clock
from larger_torus_clock_fast import FastClock


def validate_metric(frequency, coefficient):
    f, c = np.asarray(frequency), np.asarray(coefficient)
    if (f.ndim != 2 or f.shape[1] != 2 or not len(f)
            or not np.issubdtype(f.dtype, np.integer)
            or c.shape != (3, len(f)) or not np.isfinite(c).all()):
        raise ValueError('Expected the complete finite signed material tensor')
    f, c = f.astype(np.int64), c.astype(np.complex128)
    rows = {tuple(map(int, k)): c[:, i] for i, k in enumerate(f)}
    if len(rows) != len(f) or np.any(f[:, 1] % 4):
        raise ValueError('Repeated frequency or incompatible material clock')
    for (n, m), z in rows.items():
        if (-n, -m) not in rows or not np.array_equal(rows[-n, -m], z.conj()):
            raise ValueError('The literal full metric must be real')
    digest = hashlib.sha256(f.astype('<i8').tobytes()
                            + c.astype('<c16').tobytes()).hexdigest()
    return f, c, digest


class FrozenMetricClock(FastClock):
    def install_pin(self, frequency, coefficient):
        f, c, digest = validate_metric(frequency, coefficient)
        if (2 * max(abs(f[:, 0])) >= len(self.s)
                or 2 * max(abs(f[:, 1])) >= len(self.q)
                or 2 * max(abs(f[:, 1] // 4)) >= len(self.u)):
            raise ValueError('The full frozen metric is unresolved on this grid')
        self.pin_frequency, self.pin_coefficient = f.copy(), c.copy()
        self.frozen_metric_digest = digest
        self.pinned = np.zeros((3, *self.shape))
        for m in np.unique(f[:, 1]):
            take = f[:, 1] == m
            radial = c[:, take] @ np.exp(1j * f[take, 0, None] * self.s[None, :])
            phase = np.exp(1j * m * (self.q[:, None] - self.u[None, :] / 4))
            self.pinned += np.real(radial[:, :, None, None] * phase[None, None, :, :])
        self.pin_frequency.flags.writeable = False
        self.pin_coefficient.flags.writeable = False
        self.last = None

    def pin_initial_metric(self, x):
        raise ValueError('Supply a frozen checkpoint; an evolving world cannot redefine this metric')

    def project_free(self, a):
        return np.zeros_like(a)

    def metric(self, gram):
        return self.pinned

    def residual(self, x, anchor, lam):
        out = super().residual(x, anchor, lam)
        out[3 * self.size] = 0.
        return out

    def operator(self, x, anchor, lam):
        op = super().operator(x, anchor, lam)
        row = 3 * self.size

        def forward(v):
            out = op.matvec(v)
            out[row] = 0.
            return out

        def adjoint(v):
            v = np.asarray(v).reshape(-1).copy()
            v[row] = 0.
            return op.rmatvec(v)

        return LinearOperator(op.shape, matvec=forward, rmatvec=adjoint, dtype=float)

    def assess(self, x):
        result = super().assess(x)
        result['wholeFrozenMetricCoefficientSHA256'] = self.frozen_metric_digest
        result['wholeFrozenMetricSignedFrequencies'] = len(self.pin_frequency)
        result['meanRadiusAnchorReleased'] = True
        return result


def freeze(state, metric, output):
    with np.load(state, allow_pickle=False) as data:
        copied = {k: data[k].copy() for k in data.files}
    with np.load(metric, allow_pickle=False) as data:
        f, c, digest = validate_metric(data['frequency'], data['coefficient'])
    copied['pin_frequency'], copied['pin_coefficient'] = f, c
    copied['frozen_metric_file_sha256'] = np.array(hashlib.sha256(metric.read_bytes()).hexdigest())
    copied['frozen_metric_content_sha256'] = np.array(digest)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('xb') as stream:
        np.savez_compressed(stream, **copied)
    with np.load(output, allow_pickle=False) as result, np.load(state, allow_pickle=False) as before:
        if not np.array_equal(result['x'], before['x']) or not np.array_equal(result['modes'], before['modes']):
            raise ArithmeticError('Freezing changed the physical world')
    print(json.dumps(dict(stateSHA256=hashlib.sha256(state.read_bytes()).hexdigest(),
                          metricSHA256=str(copied['frozen_metric_file_sha256']),
                          coefficientSHA256=digest,
                          frozenCheckpointSHA256=hashlib.sha256(output.read_bytes()).hexdigest(),
                          physicalWorldUnchanged=True)), flush=True)


def evaluation_check():
    # A literal polynomial, evaluated directly in material coordinates on
    # two different space/time grids. No FFT fit or recomputed reference.
    f = np.array([(0, 0), (2, 4), (-2, -4), (3, 0), (-3, 0)])
    c = np.array([[2., .03, .03, 0., 0.],
                  [0., .004j, -.004j, 0., 0.],
                  [1., 0., 0., .02, .02]], dtype=complex)
    errors, digests = [], []
    for ns, nq, nt, over in ((8, 4, 1, 2), (11, 6, 3, 3)):
        g = FrozenMetricClock(ns, nq, nt, over=over)
        g.install_pin(f, c)
        phase = 2*g.s[:, None, None] + 4*g.q[None, :, None] - g.u[None, None, :]
        actual = np.array([2+.06*np.cos(phase), -.008*np.sin(phase),
                           np.broadcast_to(1+.04*np.cos(3*g.s[:, None, None]), g.shape)])
        errors.append(float(np.max(abs(g.pinned-actual))))
        digests.append(g.frozen_metric_digest)
    if max(errors) > 1e-12 or len(set(digests)) != 1:
        raise ArithmeticError('Whole frozen metric evaluation changed across grids')
    print(json.dumps(dict(frozenMetricEvaluationCheck=errors,
                          sameCoefficientSHA256=digests[0])), flush=True)


def main():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument('--freeze-state', type=Path)
    p.add_argument('--metric', type=Path)
    p.add_argument('--frozen-out', type=Path)
    p.add_argument('--evaluation-check-only', action='store_true')
    args, remaining = p.parse_known_args()
    evaluation_check()
    if args.evaluation_check_only:
        return
    if args.freeze_state or args.metric or args.frozen_out:
        if not all((args.freeze_state, args.metric, args.frozen_out)) or remaining:
            raise ValueError('Use --freeze-state, --metric and --frozen-out together')
        freeze(args.freeze_state, args.metric, args.frozen_out)
        return
    clock.ClockChord = FrozenMetricClock
    sys.argv = [sys.argv[0], *remaining]
    clock.main()


if __name__ == '__main__':
    main()
