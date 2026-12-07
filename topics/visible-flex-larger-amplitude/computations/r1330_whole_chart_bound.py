"""Exact global coefficient bounds for the literal R1330 radial-graph/chart state.
The state is a runtime artifact. The radial target factor bound uses only
the cubic B-spline convex hull, so it also applies to the stable variant
with nonuniform radial target knots and the same control count. Fractions interpret every binary64 coefficient and
knot as its exact dyadic value. No point sampling enters the conclusions below.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np


def literal(x):
    x = float(x)
    if not np.isfinite(x):
        raise ValueError("non-finite literal")
    return F.from_float(x)


def controls(p, free, harmonics):
    p = np.asarray(p)
    assert p.size == free * harmonics
    q = p.reshape(harmonics, free)
    return [[F(0)] * 3 + [literal(x) for x in row] + [F(0)] * 3
            for row in q]


def derivative(c, knots, degree=3):
    t = [literal(x) for x in knots]
    out = []
    for row in c:
        d = []
        for i in range(len(row) - 1):
            den = t[i + degree + 1] - t[i + 1]
            assert den > 0
            d.append(degree * (row[i + 1] - row[i]) / den)
        out.append(d)
    return out


def bound(c, angular_frequencies=None):
    if angular_frequencies is None:
        angular_frequencies = [1] * len(c)
    assert len(c) == len(angular_frequencies)
    return max(sum(abs(row[i]) * abs(int(k))
                   for row, k in zip(c, angular_frequencies))
               for i in range(len(c[0])))


def enclosure(q, places=15):
    scale = 10 ** places
    lo = q.numerator * scale // q.denominator
    hi = -((-q.numerator * scale) // q.denominator)
    def fmt(n):
        sign = "-" if n < 0 else ""
        n = abs(n)
        return sign + str(n // scale) + "." + str(n % scale).zfill(places)
    return dict(exact=str(q), lower_decimal=fmt(lo), upper_decimal=fmt(hi))


def certify(path):
    raw = Path(path).read_bytes()
    with np.load(path, allow_pickle=False) as z:
        nr, nm, L, M = [int(x) for x in z["design"]]
        p = np.asarray(z["p"], dtype=float)
    assert nr >= 5 and nm >= 5 and L >= 0 and M >= 1
    b = np.array([0, .0015, .004, .009, .018, .032, .05, .074, .1,
                  .129, .16, .2, .25, .31, .38, .46, .55, .65, .76,
                  .86, .94, .97])
    cuts = np.interp(np.linspace(0, 1, nr), np.linspace(0, 1, len(b)), b)
    knots = np.r_[np.repeat(cuts[0], 3), cuts, np.repeat(cuts[-1], 3)]
    free = len(knots) - 10
    metric_knots = np.r_[np.zeros(3), np.linspace(0, .97, nm),
                         np.full(3, .97)]
    ng = len(metric_knots) - 10
    sizes = [free * (L + 1), free * (M + 1), free * M, ng, ng]
    assert p.ndim == 1 and p.size == sum(sizes) and np.isfinite(p).all()
    fp, ap, bp, ep, gp = np.split(p, np.cumsum(sizes)[:-1])
    fc = controls(fp, free, L + 1)
    ac = controls(ap, free, M + 1)
    bc = controls(bp, free, M)
    av = bound(derivative(ac, knots))
    aq = bound(ac, 2 * np.arange(M + 1))
    bv = bound(derivative(bc, knots))
    bq = bound(bc, 2 * np.arange(1, M + 1))
    fmax = bound(fc)
    emin = 1 + min(controls(ep, ng, 1)[0])
    gmin = 1 + min(controls(gp, ng, 1)[0])
    v_lower = 1 - av
    q_lower = 1 - bq
    jac_lower = v_lower * q_lower - aq * bv
    radial_scale_lower = 1 - fmax
    assert v_lower > 0 and q_lower > 0 and jac_lower > 0
    assert emin > 0 and gmin > 0 and radial_scale_lower > 0
    # Every function and its first two derivatives is zero at each support
    # endpoint: its first and last three cubic B-spline coefficients vanish.
    for c in (fc, ac, bc, controls(ep, ng, 1), controls(gp, ng, 1)):
        assert all(row[:3] == [0]*3 and row[-3:] == [0]*3 for row in c)
    values = dict(abs_eta_v=av, abs_eta_q=aq, abs_zeta_v=bv, abs_zeta_q=bq,
                  one_plus_eta_v_lower=v_lower,
                  one_plus_zeta_q_lower=q_lower,
                  determinant_D_chi_lower=jac_lower,
                  one_plus_f_lower=radial_scale_lower,
                  radial_target_E_factor_lower=emin,
                  radial_target_G_factor_lower=gmin)
    return dict(state_sha256=hashlib.sha256(raw).hexdigest(),
                design=[nr, nm, L, M], variables=p.size,
                support_end=literal(.97).__str__(),
                exact_bounds={k:enclosure(v) for k,v in values.items()},
                vanishing_boundary_jets_through_order=2,
                whole_annulus_degree_one_diffeomorphism=True,
                whole_radial_target_positive_definite=True,
                positive_radial_graph_factor=True,
                original_world_origin_star_property_assumed_for_embedding=True,
                continuous_Gram_and_reach_certified=False)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("state")
    a = p.parse_args()
    print(json.dumps(certify(a.state), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
