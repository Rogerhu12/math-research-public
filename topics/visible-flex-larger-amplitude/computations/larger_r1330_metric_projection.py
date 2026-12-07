"""Eliminate the entire linear common-metric design block on an open time interval.

This is variable projection during metric design, not refinement at fixed g.
Every physical world, curvature and radius row of the supplied Open model is
retained. Orthogonal projection acts only on the three material Gram blocks.
The returned coefficients define one spatial metric used at every phase.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import time
from fractions import Fraction

import numpy as np
from scipy import linalg, sparse
from scipy.sparse.linalg import LinearOperator, lsmr

from larger_r1330_open_world import Open


class MetricFactor:
    def __init__(self, matrix):
        self.matrix = sparse.csr_matrix(matrix)
        scale = np.sqrt(np.asarray(self.matrix.power(2).sum(axis=0)).ravel())
        self.active = np.flatnonzero(scale > 0)
        self.scale = scale
        if not len(self.active):
            self.Q = np.zeros((matrix.shape[0], 0))
            self.R = np.empty((0, 0))
            self.columns = self.active
            self.condition = 1.
            return
        normalized = self.matrix[:, self.active].multiply(1 / scale[self.active]).toarray()
        Q, R, pivot = linalg.qr(normalized, mode="economic", pivoting=True,
                                check_finite=False)
        diagonal = abs(np.diag(R))
        if diagonal.min() <= 2e-13 * diagonal.max():
            raise ArithmeticError("Metric basis is unresolved: increase the actual training grid")
        self.Q, self.R = Q, R
        self.columns = self.active[pivot]
        self.condition = float(np.linalg.cond(R))

    def coefficients(self, values):
        result = np.zeros(self.matrix.shape[1])
        if len(self.columns):
            normalized = linalg.solve_triangular(self.R, self.Q.T @ values,
                                                 check_finite=False)
            result[self.columns] = normalized / self.scale[self.columns]
        return result

    def remainder(self, values):
        return values - self.Q @ (self.Q.T @ values)


class ReducedDesign:
    def whole_metric_lower(self, coefficients):
        # Every retained clamped B-spline is nonnegative and their sum is at most
        # one. These exact dyadic row sums bound the whole symmetric tensor.
        E,F,G=coefficients
        nr=self.model.vc.shape[1]
        E=E.reshape(self.model.ms+1,nr)
        F=F.reshape(self.model.ms,nr)
        G=G.reshape(self.model.ms+1,nr)
        maximum=Fraction(0)
        for r in range(nr):
            e=sum((abs(Fraction(float(x))) for x in E[:,r]),Fraction(0))
            f=sum((abs(Fraction(float(x))) for x in F[:,r]),Fraction(0))
            g=sum((abs(Fraction(float(x))) for x in G[:,r]),Fraction(0))
            maximum=max(maximum,e+f,g+f)
        exact=1-maximum
        result=float(exact)
        if Fraction(result)>exact:result=np.nextafter(result,-np.inf)
        return result

    def __init__(self, model, weights=None, geometry=(.075, 1.5, 3.89, 1.286)):
        self.model = model
        self.world_size = 3 * model.nx
        self.geometry = geometry
        self.weights = (np.ones((len(model.hs), model.n)) if weights is None
                        else np.asarray(weights, dtype=float).copy())
        if self.weights.shape != (len(model.hs), model.n) or np.any(self.weights <= 0):
            raise ValueError("Expected positive frozen phase-point least-squares weights")
        even = sparse.vstack([ca.multiply(w[:, None])
                              for (ca, ss), w in zip(model.c, self.weights)], format="csr")
        odd = sparse.vstack([ss.multiply((np.sqrt(2) * w)[:, None])
                             for (ca, ss), w in zip(model.c, self.weights)], format="csr")
        self.even, self.odd = MetricFactor(even), MetricFactor(odd)
        offset = np.arange(len(model.hs))[:, None] * (6 * model.n)
        self.rows = [np.ravel(offset + j * model.n + np.arange(model.n))
                     for j in range(3)]
        self.factors = (self.even, self.odd, self.even)
        self.last = None

    def project(self, values):
        result = np.asarray(values).copy()
        for rows, factor in zip(self.rows, self.factors):
            result[rows] = factor.remainder(result[rows])
        return result

    def fit(self, world, jacobian=False):
        parameters = np.zeros(self.model.size)
        parameters[:self.world_size] = world
        raw, _, _, J = self.model.evaluate(parameters, jacobian,
                                           self.weights, self.geometry)
        coefficients = [factor.coefficients(raw[rows])
                        for rows, factor in zip(self.rows, self.factors)]
        parameters[self.world_size:] = np.concatenate(coefficients)
        minimum = self.whole_metric_lower(coefficients)
        E, F, G = coefficients
        for ca, ss in self.model.c:
            e, f, g = 1 + ca @ E, ss @ F, 1 + ca @ G
            minimum = min(minimum, float(np.min(.5 * (e + g)
                                               - np.hypot(.5 * (e - g), f))))
        if not np.isfinite(minimum) or minimum <= 0:
            raise ArithmeticError("The fitted common metric is not positive")
        reduced = self.project(raw)
        if not jacobian:
            return reduced, parameters, minimum, None, None
        J = J[:, :self.world_size].tocsr()
        operator = LinearOperator(J.shape, matvec=lambda v: self.project(J @ v),
                                  rmatvec=lambda v: J.T @ self.project(v), dtype=float)
        diagonal = np.asarray(J.power(2).sum(axis=0)).ravel()
        for rows, factor in zip(self.rows, self.factors):
            correction = J[rows].T @ factor.Q
            diagonal -= np.sum(correction * correction, axis=1)
        floor = max(1e-14, 1e-13 * float(diagonal.max()))
        scale = 1 / np.sqrt(np.maximum(diagonal, floor))
        return reduced, parameters, minimum, operator, scale

    def diagnostics(self):
        return dict(evenRank=len(self.even.columns), oddRank=len(self.odd.columns),
                    evenColumns=self.even.matrix.shape[1],
                    oddColumns=self.odd.matrix.shape[1],
                    evenCondition=self.even.condition, oddCondition=self.odd.condition)


def check(reduced, world):
    residual, full, minimum, op, scale = reduced.fit(world, True)
    rng = np.random.default_rng(1377)
    v = rng.normal(size=len(world)) * scale
    v /= max(1., np.linalg.norm(op @ v))
    z = rng.normal(size=len(residual))
    analytic = op @ v
    derivative = []
    for h in (1e-4, 3e-5, 1e-5):
        plus = reduced.fit(world + h*v)[0]
        minus = reduced.fit(world - h*v)[0]
        numeric = (plus - minus) / (2*h)
        derivative.append(float(np.linalg.norm(numeric - analytic)
                                / max(1., np.linalg.norm(analytic))))
    left, right = float(z @ analytic), float(v @ op.rmatvec(z))
    adjoint = abs(left-right) / max(1., abs(left), abs(right))
    direct = reduced.model.evaluate(full, False, reduced.weights, reduced.geometry)[0]
    consistency = float(np.max(abs(direct-residual)))
    projected = max(float(np.linalg.norm(f.Q.T @ residual[rows]))
                    for rows, f in zip(reduced.rows, reduced.factors))
    result = dict(fullResidualConsistency=consistency, variableProjectionDerivative=derivative,
                  adjoint=adjoint, metricNormalEquation=projected,
                  metricPositiveLower=minimum, **reduced.diagnostics())
    print(json.dumps(dict(variableProjectionCheck=result)), flush=True)
    if consistency > 2e-10 or adjoint > 2e-10 or min(derivative) > 2e-6:
        raise ArithmeticError("Actual full variable-projection check failed")
    return full


def assess(model, parameters, geometry):
    _, report, error, _ = model.evaluate(parameters, False, None, geometry)
    # Joint reflection supplies the other angular quadrant at the reflected time.
    # Both end phases must therefore contribute to the initial full centered bound.
    radii = []
    for _, X, *_ in model.states(parameters):
        radii.append(2 * float(np.max(np.linalg.norm(X[0], axis=-1))))
    report["D0"] = max(radii[0], radii[-1])
    report["CD0"] = report["Cmax"] * report["D0"]
    return report, error


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("grid", type=Path)
    p.add_argument("--test", type=Path)
    p.add_argument("--modes", type=int, default=4)
    p.add_argument("--metric", type=int, default=22)
    p.add_argument("--harm", type=int, default=2)
    p.add_argument("--T", type=int, default=7)
    p.add_argument("--skip", type=int, default=3)
    p.add_argument("--qskip", type=int, default=2)
    p.add_argument("--steps", type=int, default=0)
    p.add_argument("--lsmr", type=int, default=300)
    p.add_argument("--prior", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    design = (args.modes, 0, args.metric, args.harm)
    model = Open(args.grid, *design, args.T, args.skip, args.qskip, True)
    audit = Open(args.test or args.grid, *design, max(9, args.T+2), 2, 1)
    world = np.zeros(3*model.nx)
    if args.prior:
        with np.load(args.prior, allow_pickle=False) as state:
            world[:] = state["controls"][:len(world)]
    geometry = (.075, 1.5, 3.89, 1.286)
    reduced = ReducedDesign(model, geometry=geometry)
    initial = check(reduced, world)
    baseline, _ = assess(audit, initial, geometry)
    print(json.dumps(dict(initialMetricEliminated=baseline)), flush=True)
    records = []
    damping = .003
    for iteration in range(args.steps):
        start = time.monotonic()
        residual, full, minimum, op, scale = reduced.fit(world, True)
        scaled = LinearOperator(op.shape, matvec=lambda y: op @ (scale*y),
                                rmatvec=lambda y: scale*op.rmatvec(y), dtype=float)
        objective = float(residual @ residual)
        accepted = False
        for attempt in range(6):
            solve = lsmr(scaled, -residual, damp=np.sqrt(damping),
                         atol=2e-10, btol=2e-10, maxiter=args.lsmr)
            step = scale*solve[0]
            trial = world+step
            try:
                rr, ff, mm, _, _ = reduced.fit(trial)
                new_objective = float(rr@rr)
                report, _ = assess(audit, ff, geometry)
                safe = (report["Cmax"] <= max(3.892, baseline["Cmax"]+1e-5)
                        and report["Dmax"] <= max(2.572, baseline["Dmax"]+1e-5)
                        and report["peak"] <= baseline["peak"]*1.001)
            except (ArithmeticError, ValueError, np.linalg.LinAlgError):
                safe = False
            if safe and new_objective < objective:
                world, full, minimum = trial, ff, mm
                baseline = report
                damping = max(1e-8, damping*.6)
                accepted = True
                break
            damping *= 4
        records.append(dict(iteration=iteration, accepted=accepted,
                            elapsed=time.monotonic()-start, damping=damping,
                            lsmrStop=int(solve[1]), lsmrIterations=int(solve[2]),
                            metricPositiveLower=minimum, audit=baseline))
        print(json.dumps(records[-1]), flush=True)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(args.out, controls=full, design=design,
                            audit=json.dumps(records),
                            metric_design_not_fixed_metric_refinement=True)
        if not accepted:
            break


if __name__ == "__main__":
    main()
