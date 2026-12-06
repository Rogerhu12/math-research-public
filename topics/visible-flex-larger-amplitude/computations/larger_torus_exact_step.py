"""Exact S4 orbit compression and dense linear substeps for the full torus.

This is still a free-mean-metric design, not a fixed-metric convergence proof.
All seven physical grid residuals retain exactly their full-grid squared norm.
Actual normal-chord exchange and independent fine-grid diagnostics are kept.
"""
from __future__ import annotations
import argparse, gc, importlib.util, json, os, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
from larger_torus_spectral_chord import SpectralChord, project


class OrbitRows:
    def __init__(self, model):
        self.m = model
        nq = len(model.q)
        if nq % 8:
            raise ValueError("The exact pi/4 grid boundary must be present")
        qids = np.arange(nq // 8 + 1)
        flat = (np.arange(len(model.s))[:, None] * nq + qids).ravel()
        multiplicity = np.full(len(qids), 8.)
        multiplicity[[0, -1]] = 4.
        grid_weights = np.tile(np.sqrt(multiplicity), len(model.s))
        indices, weights = [], []
        offset = 0
        for _ in range(3):
            indices.append(offset + flat); weights.append(grid_weights)
            offset += model.size
        indices.append(np.arange(offset, offset + 1 + model.count))
        weights.append(np.ones(1 + model.count)); offset += 1 + model.count
        for _ in range(4):
            indices.append(offset + flat); weights.append(grid_weights)
            offset += model.size
        indices.append(np.arange(offset, offset + 2 + len(model.pairs)))
        weights.append(np.ones(2 + len(model.pairs)))
        self.indices = np.concatenate(indices)
        self.weights = np.concatenate(weights)
        self.nfull = offset + 2 + len(model.pairs)

    def residual(self, x, anchor, lam):
        return self.m.residual(x, anchor, lam)[self.indices] * self.weights

    def jacobian(self, x, anchor, lam):
        op = self.m.operator(x, anchor, lam)
        out = np.empty((len(self.indices), self.m.count), order="F")
        unit = np.zeros(self.m.count)
        for j in range(self.m.count):
            unit[j] = 1.
            out[:, j] = op.matvec(unit)[self.indices] * self.weights
            unit[j] = 0.
        return out

    def check(self, x, anchor, lam):
        rng = np.random.default_rng(136701)
        x = x + rng.normal(size=self.m.count) * 1e-7
        full = self.m.residual(x, anchor, lam)
        reduced = self.residual(x, anchor, lam)
        norm_error = abs(np.dot(full, full) - np.dot(reduced, reduced)) / max(np.dot(full, full), 1e-30)
        op = self.m.operator(x, anchor, lam)
        expanded = np.zeros(len(full))
        expanded[self.indices] = reduced * self.weights
        a, b = op.rmatvec(full), op.rmatvec(expanded)
        gradient_error = np.linalg.norm(a - b) / max(np.linalg.norm(a), 1e-30)
        v = rng.normal(size=self.m.count); v /= np.linalg.norm(v)
        h = 1e-7
        numerical = (self.residual(x + h*v, anchor, lam) - self.residual(x - h*v, anchor, lam)) / (2*h)
        analytic = op.matvec(v)[self.indices] * self.weights
        derivative_error = np.linalg.norm(analytic - numerical) / max(np.linalg.norm(numerical), 1e-30)
        print(json.dumps(dict(orbitSquaredNormRelativeError=float(norm_error),
                              orbitGradientRelativeError=float(gradient_error),
                              reducedDirectionalRelativeError=float(derivative_error),
                              fullRows=len(full), reducedRows=len(reduced),
                              coefficients=self.m.count)), flush=True)
        if norm_error > 1e-10 or gradient_error > 1e-9 or derivative_error > 1e-5:
            raise ArithmeticError("Exact S4 row compression validation failed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("--ns", type=int, default=48)
    parser.add_argument("--nq", type=int, default=5)
    parser.add_argument("--amplitude", type=float, default=.01)
    parser.add_argument("--mark-floor", type=float)
    parser.add_argument("--max", type=int, default=40)
    parser.add_argument("--passes", type=int, default=2)
    parser.add_argument("--regularization", type=float, default=0.)
    parser.add_argument("--load")
    parser.add_argument("--out", required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("torus_input", args.input)
    inp = importlib.util.module_from_spec(spec); spec.loader.exec_module(inp)
    m = SpectralChord(args.ns, args.nq)
    x, identity = project(inp.model(), m, args.amplitude)
    if args.load:
        prior = np.load(args.load)
        for mode, value in zip(prior["modes"], prior["x"]):
            if tuple(mode) in m.index: x[m.index[tuple(mode)]] = value
        if "mark_s" in prior: m.mark_s = float(prior["mark_s"])
    else:
        m.choose_mark(x)
    m.targets(x)
    m.mark_floor = args.mark_floor or .98*m.assess(x)["fourOrbitLower"]
    m.last = None
    anchor = x.copy(); pairs = m.exchange(x)
    print(json.dumps(dict(input=identity, mark_s=m.mark_s, mark_floor=m.mark_floor,
                          initial=m.assess(x), pairScreen=pairs)), flush=True)
    rows = OrbitRows(m)
    rows.check(x, anchor, args.regularization)
    if args.check: return
    for outer in range(args.passes):
        rows = OrbitRows(m); begin = time.monotonic(); count = [0]
        def callback(intermediate_result):
            count[0] += 1
            np.savez_compressed(args.out, x=intermediate_result.x, modes=m.modes, mark_s=m.mark_s)
            print(json.dumps(dict(passIndex=outer, iteration=count[0],
                                  cost=float(intermediate_result.cost),
                                  elapsed=time.monotonic()-begin)), flush=True)
        sol = least_squares(rows.residual, x, jac=rows.jacobian,
                            args=(anchor, args.regularization), tr_solver="exact",
                            x_scale="jac", max_nfev=args.max,
                            ftol=2e-12, xtol=2e-12, gtol=1e-11, callback=callback)
        x = sol.x.copy(); pairs = m.exchange(x)
        np.savez_compressed(args.out, x=x, modes=m.modes, mark_s=m.mark_s)
        print(json.dumps(dict(passIndex=outer, cost=float(sol.cost),
                              optimality=float(sol.optimality), status=int(sol.status),
                              evaluations=sol.nfev, grid=m.assess(x), pairScreen=pairs)), flush=True)
        del sol
    mark_s=m.mark_s;del m,rows;gc.collect()
    fine=SpectralChord(args.ns,args.nq,3,mark_s=mark_s)
    print(json.dumps(dict(fine=fine.assess(x),finePairScreen=fine.exchange(x,800))),flush=True)


if __name__ == "__main__":
    main()
