"""Continue the full C1 torus equations with a resolved derivative check.

The spatial model, analytic Jacobian, orbit weights and physical targets are
unchanged. A single finite-difference step can cross a narrow geometric
transition even when its base point has zero geometric derivative. We require
agreement at two consecutive smaller steps, and print every attempted error.
This remains a free-metric design calculation, not a frozen-metric proof.
"""
from __future__ import annotations
import json, sys
import numpy as np
import larger_torus_exact_step as exact
from larger_torus_smooth_step import SmoothChord


class CheckedRows(exact.OrbitRows):
    def check(self, x, anchor, lam):
        rng = np.random.default_rng(136701)
        x = x + rng.normal(size=self.m.count)*1e-7
        full = self.m.residual(x, anchor, lam)
        reduced = self.residual(x, anchor, lam)
        norm_error = abs(full@full-reduced@reduced)/max(full@full, 1e-30)
        op = self.m.operator(x, anchor, lam)
        expanded = np.zeros(len(full))
        expanded[self.indices] = reduced*self.weights
        a, b = op.rmatvec(full), op.rmatvec(expanded)
        gradient_error = np.linalg.norm(a-b)/max(np.linalg.norm(a), 1e-30)
        v = rng.normal(size=self.m.count)
        v /= np.linalg.norm(v)
        av = op.matvec(v)
        analytic = av[self.indices]*self.weights
        w = rng.normal(size=len(full))
        left, right = float(w@av), float(v@op.rmatvec(w))
        adjoint_error = abs(left-right)/max(abs(left), abs(right), 1.)
        prefix = 3*self.m.size+1+self.m.count
        traces = []
        consecutive = 0
        for h in (1e-7, 1e-8, 1e-9, 1e-10, 1e-11):
            numerical_full = (self.m.residual(x+h*v, anchor, lam)
                              - self.m.residual(x-h*v, anchor, lam))/(2*h)
            numerical = numerical_full[self.indices]*self.weights
            error = np.linalg.norm(analytic-numerical)/max(np.linalg.norm(numerical), 1e-30)
            traces.append(dict(step=h, relativeError=float(error),
                               metricAbsoluteError=float(np.linalg.norm(
                                   av[:3*self.m.size]-numerical_full[:3*self.m.size])),
                               geometricAbsoluteError=float(np.linalg.norm(
                                   av[prefix:]-numerical_full[prefix:]))))
            consecutive = consecutive+1 if error <= 1e-5 else 0
            if consecutive == 2:
                break
        report = dict(orbitSquaredNormRelativeError=float(norm_error),
                      orbitGradientRelativeError=float(gradient_error),
                      fullAdjointRelativeError=adjoint_error,
                      directionalSteps=traces,
                      twoConsecutiveStepsPassed=consecutive == 2,
                      fullRows=len(full), reducedRows=len(reduced),
                      coefficients=self.m.count)
        print(json.dumps(report), flush=True)
        if (norm_error > 1e-10 or gradient_error > 1e-9
                or adjoint_error > 1e-10 or consecutive != 2):
            raise ArithmeticError("Full torus operator validation failed")


if __name__ == "__main__":
    exact.SpectralChord = SmoothChord
    exact.OrbitRows = CheckedRows
    if any(a == "--load" or a.startswith("--load=") for a in sys.argv[1:]):
        # Higher-resolution warm starts are the identical finite polynomial:
        # newly available modes are zero, not filled from a different seed.
        exact.project = lambda model, grid, amplitude: (
            np.zeros(grid.count),
            dict(amplitude=amplitude, warmStartOnly=True,
                 newModes="zero exact prolongation"))
    exact.main()
