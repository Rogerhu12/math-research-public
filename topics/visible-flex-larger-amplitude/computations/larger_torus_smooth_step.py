"""Full torus correction with a C1 positive part for geometric inequalities.

The metric equations are unchanged. The geometric penalty vanishes only when
each original dimensionless inequality has a strict margin at least EPS.
All printed physical checks use the original unmodified inequalities.
"""
from __future__ import annotations
import numpy as np
from scipy.sparse.linalg import LinearOperator
import larger_torus_exact_step as exact
from larger_torus_spectral_chord import SpectralChord

EPS = 1e-6


def positive(value):
    value = np.asarray(value)
    return np.where(value <= -EPS, 0.,
                    np.where(value >= EPS, value, (value + EPS)**2 / (4*EPS)))


def positive_prime(value):
    return np.clip((np.asarray(value) + EPS) / (2*EPS), 0., 1.)


class SmoothChord(SpectralChord):
    def residual(self, x, anchor, lam):
        full = super().residual(x, anchor, lam)
        at = 3*self.size + self.count + 1
        z = self.build(x)
        geometry = [self.geometry_weight*positive(v).ravel() for v in z["values"]]
        geometry += [self.geometry_weight*positive(z["marks"]),
                     self.geometry_weight*positive(z["pairvals"])]
        return np.concatenate([full[:at], *geometry])

    def operator(self, x, anchor, lam):
        z = self.build(x)
        old = (z["values"], z["marks"], z["pairvals"])
        # The original chain rule supplies every raw constraint derivative.
        # Only the active masks change temporarily. Physical states, eigenvalue
        # derivatives, positions, normals and pairs retain their original values.
        z["values"] = [np.ones_like(v) for v in old[0]]
        z["marks"] = np.ones_like(old[1])
        z["pairvals"] = np.ones_like(old[2])
        try:
            raw = super().operator(x, anchor, lam)
        finally:
            z["values"], z["marks"], z["pairvals"] = old
        slopes = np.concatenate([
            np.ones(3*self.size + self.count + 1),
            *(positive_prime(v).ravel() for v in old[0]),
            positive_prime(old[1]), positive_prime(old[2])])
        return LinearOperator(raw.shape,
                matvec=lambda v: slopes*raw.matvec(np.asarray(v).reshape(-1)),
                rmatvec=lambda v: raw.rmatvec(slopes*np.asarray(v).reshape(-1)),
                dtype=float)


if __name__ == "__main__":
    print('{"geometricPositivePartWidth":1e-6,"metricEquationsUnchanged":true}', flush=True)
    exact.SpectralChord = SmoothChord
    exact.main()

