"""Use the received horizontal mean in every physical quartic and curvature reading.

The inherited Works supplies circular linear response. Its quartic is quadratic
in P. This successor keeps P0=diag(sigma,sigma,1) and D=diag(1,-1,0) separately.
All numbers here are floating diagnostics, not continuum certificates.
"""
from fractions import Fraction
import numpy as np
from r935_recompute_the_quartic_and_two_secondary_works_on_four_mode_meridians import Works


class ActualMeanWorks(Works):
    def __init__(self, grid, angles, modes, indices, sigma):
        self.sigma_exact = str(Fraction(sigma))
        self.sigma = float(Fraction(sigma))
        if not np.isfinite(self.sigma) or self.sigma <= 0:
            raise ValueError("the received horizontal mean must be positive")
        super().__init__(grid, angles, modes, indices)

    def radius_check(self, q):
        g = self.g
        rho, rx, u, z = g.rho, g.rhox, g.u, g.z
        scales = (1 / np.sqrt(self.sigma + q), 1 / np.sqrt(self.sigma - q))
        peak = 0.
        for a, b in (scales, scales[::-1]):
            speed = np.hypot(a * rx, u * u)
            meridional = np.abs(a * rho * u**2 * (g.potential - 1) / speed**3)
            angular = a * u * u / (b * b * rho * speed)
            peak = max(peak, float(np.max(meridional)), float(np.max(angular)))
        diameter = 2 * max(1., float(np.sqrt(np.max(max(scales)**2 * rho**2 + z**2))))
        return dict(sampled_diameter=diameter, sampled_axis_curvature=peak,
                    sampled_tau_curvature=.1 * diameter * peak)

    def data(self, extra):
        p0 = np.array([self.sigma, self.sigma, 1.])
        traceless = np.array([1., -1., 0.])
        A, err1 = self.quartic(p0)
        B, err2 = self.quartic(traceless)
        test_q = self.sigma / 3.
        plus, errp = self.quartic(p0 + test_q * traceless)
        minus, errm = self.quartic(p0 - test_q * traceless)
        scale = max(1.e-20, float(np.max(np.abs(A))),
                    test_q**2 * float(np.max(np.abs(B))))
        identity_error = max(float(np.max(np.abs(plus - A - test_q**2 * B))),
                             float(np.max(np.abs(minus - A - test_q**2 * B)))) / scale
        forbidden = max(abs(A[1]), abs(A[3]), test_q**2 * abs(B[3])) / scale
        a0, _, b0, _, c0 = A
        a2, D, b2, _, c2 = B
        pol = np.array([-a0 * D, 2 * (b0 * a2 - a0 * b2), b0 * D,
                        4 * (c0 * a2 - a0 * c2), 3 * c0 * D,
                        2 * (c0 * b2 - b0 * c2)])
        roots = []
        for r in np.polynomial.polynomial.polyroots(pol):
            if abs(r.imag) > 1.e-7 * (1 + abs(r.real)):
                continue
            x = float(r.real)
            divisor = np.polynomial.polynomial.polyval(x, B)
            if abs(divisor) < 1.e-15:
                continue
            squared = float(-np.polynomial.polynomial.polyval(x, A) / divisor)
            if not 0 < squared < self.sigma**2:
                continue
            V = self.first[3] + x * self.first[13]
            axes = []
            for q in (np.sqrt(squared), -np.sqrt(squared)):
                P = np.array([self.sigma + q, self.sigma - q, 1.])
                W = self.second(self.strain(V, V, P, True))
                T = self.strain(V, W, P)
                pairs = {str(j): self.pair(T, j) for j in (3, 13, *extra)}
                axes.append(dict(q=float(q), actual_tensor=P.tolist(),
                                 pairings=pairs, **self.radius_check(q)))
            Pxx = 2 * (b0 + squared * b2) + 12 * (c0 + squared * c2) * x*x
            # First half-grid value is only an approximation to the equator.
            eqratio = x * self.y[13][0] / self.y[3][0]
            roots.append(dict(x=x, approximate_equatorial_ratio=float(eqratio),
                              s=squared, divisor=float(divisor), Pxx=float(Pxx), axes=axes))
        return dict(horizontal_mean=self.sigma_exact, mean=A.tolist(), traceless=B.tolist(),
                    quartic_reciprocity=[err1, err2, errp, errm],
                    quadratic_rotation_identity_relative_error=identity_error,
                    forbidden_angular_coefficients_relative_error=float(forbidden),
                    roots=roots,
                    scope="floating physical mean; sampled curvature; no continuum certificate")
