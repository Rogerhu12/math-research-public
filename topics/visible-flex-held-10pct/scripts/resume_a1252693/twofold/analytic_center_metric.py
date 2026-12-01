"""Certify the complete center correction by Fourier sampling on an analytic strip.

For N shifted equispaced samples of a periodic f bounded by H on |Im z|<=d,
each cardinal kernel has size <=1 and <=1/(2v) at circular distance v
in mesh steps, since sin(pi*v/N)>=2v/N. The two nearest nodes cost at most
2, and each remaining shell [j,j+1] costs at most 1/j for its two nodes.
Fourier coefficient decay bounds the aliasing error by
4 H exp(-N d/2)/(1-exp(-d)). All source evaluations at the real sample nodes
and the strip proof below use outward intervals.
"""
import argparse
import json
import math
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(SCRIPTS), str(SCRIPTS / "resume_605683e0/regular_prefix")]
from tensor_interval_center import CoreLiftIntervals, upper, lower
import interval_metric


class AnalyticCenter(CoreLiftIntervals):
    def certify(self):
        iv = self.iv
        def cosh(v):
            return (iv.exp(v) + iv.exp(-v)) / 2

        d, r = iv.mpf(45)/1000, iv.mpf(1)/5
        assert self.Epp == 0
        # For each real psi take the real phi with u(phi)=theta(psi). On the
        # circle |w|=r around phi, compare u(phi+w)-theta(psi+z) to u'(phi)w.
        # Rouché gives one simple root throughout |z|<=d. Real uniqueness
        # glues these local inverses on overlapping disks.
        hp = h = iv.mpf(0)
        m2 = iv.mpf(0)
        rho = iv.mpf(1)
        for val, k in zip(self.coeff, self.freq):
            a = abs(iv.mpf(val))
            h += a*cosh(k*r)
            hp += k*a*cosh(k*r)
            rho -= (k*k-1)*a
            m2 += k*(k*k-1)*a*cosh(k*r)
        velocity = 1 + abs(iv.mpf(self.E0))*cosh(2*d)
        margin = rho*r - r*r*m2/2 - velocity*d
        assert lower(margin) > 0
        target = (1 + h + hp + velocity)*cosh(r) + 1
        frequencies = self.odd + self.odd + [0] + self.even
        H = upper(target)
        for coefficients in self.jets:
            raw = sum((abs(iv.mpf(val))*(k+1)*cosh(k*d)
                       for val, k in zip(coefficients, frequencies)), iv.mpf(0))
            H = max(H, upper(target + raw))
        # The three components have fixed reflection/half-turn parity.
        # A midpoint grid on one quadrant generates all N=4*n nodes.
        n = self.N
        N = 4*n
        sampled = np.full((2, 3, 3), mp.mpf(0), dtype=object)
        for j in range(n):
            psi = iv.pi*(2*j+1)/(4*n)
            phi = self.phi_point(psi)
            for order in (0, 1):
                values = self.delta(psi, phi, order)
                for i, vector in enumerate(values):
                    for ax, v in enumerate(vector):
                        sampled[order, i, ax] = max(sampled[order, i, ax], upper(abs(v)))
        tail = 4*iv.mpf(H)*iv.exp(-N*d/2)/(1-iv.exp(-d))
        lebesgue = 2 + sum(iv.mpf(1)/j for j in range(1, N//2 + 1))
        norms = []
        for block in sampled:
            bounds = []
            for vector in block:
                component = [lebesgue*iv.mpf(v) + tail for v in vector]
                bounds.append(math.nextafter(float(upper(iv.sqrt(sum(v*v for v in component)))), math.inf))
            norms.append(bounds)
        return dict(quarter_boxes=n, validated_inverse_brackets=self.bracket_checks,
                    complex_strip_width="45/1000", inverse_circle_radius="1/5",
                    inverse_rouche_margin_lower=math.nextafter(float(lower(margin)), -math.inf),
                    complex_function_upper=math.nextafter(float(H), math.inf),
                    real_interpolation_norm_upper=math.nextafter(float(upper(lebesgue)), math.inf),
                    fourier_aliasing_upper=math.nextafter(float(upper(tail)), math.inf),
                    full_circle_norms=norms)


def main():
    if "--center-only" not in sys.argv:
        interval_metric.CenterFirstJet = AnalyticCenter
        interval_metric.main()
        return
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--center-only", action="store_true")
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--center-boxes", type=int, default=512)
    args = p.parse_args()
    with np.load(args.data) as z:
        certificate = AnalyticCenter(z, args.center_boxes).certify()
    args.out.write_text(json.dumps(certificate, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
