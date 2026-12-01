"""All-phase transversality on the genuinely reparametrized f105 equator."""
import argparse
from fractions import Fraction as F
from importlib import import_module
from pathlib import Path
import json

import numpy as np

B = import_module('3f95_strong_waist_equator_scale_bounds')


def half_derivative(controls, spans, multiplicity):
    """Evaluate the normalized knot derivative with rational de Boor differences."""
    knots = sorted([F(0)] * 5 + [F(i, spans) for i in range(spans + 1)] +
                   [F(1)] * 5 + [F(1, 2)] * (multiplicity - 1))
    u = F(1, 2)
    i = max(k for k, t in enumerate(knots) if t <= u)
    p = np.zeros((6, *controls.shape[1:]), dtype=object)
    for j in range(6):
        idx = i - 5 + j - 3
        if 0 <= idx < len(controls):
            p[j] = np.vectorize(lambda x: F(float(x)), otypes=[object])(controls[idx])
    d = p * 0
    for level in range(1, 6):
        for j in range(5, level - 1, -1):
            k = i - 5 + j
            width = knots[k + 6 - level] - knots[k]
            a = (u - knots[k]) / width
            d[j] = (1 - a) * d[j - 1] + a * d[j] + (p[j] - p[j - 1]) / width
            p[j] = (1 - a) * p[j - 1] + a * p[j]
    if not np.array_equal(p[5], B.W.half_controls(controls, spans, multiplicity)):
        raise ArithmeticError('midpoint controls do not match')
    return d[5]


def check(ext, paths):
    first = B.A.compute(ext, paths)
    if len(paths) != 2:
        raise ValueError('both real return overlays are required')
    with np.load(ext, allow_pickle=False) as z:
        n, m, mult = int(z['spans']), len(z['ks']), int(z['equator_multiplicity'])
        rows = z['c'].reshape(n + mult - 2, 2*m + 1, 3)
        meridian = B.major(half_derivative(rows, n, mult))[0]
        longitude = B.major(B.W.half_controls(rows, n, mult))[1]
    for path in paths:
        with np.load(path, allow_pickle=False) as z:
            n, m = int(z['spans']), int(z['modes'])
            rows = z['c'].reshape(-1, n - 1, 2*m + 1, 3)
        bounds = np.array([[B.major(half_derivative(q, n, 1))[0],
                            B.major(B.W.half_controls(q, n, 1))[1]]
                           for q in rows])
        a, b = np.max(abs(B.cardinal(len(rows))) @ bounds, axis=0)
        meridian += a
        longitude += b
    # The fitted coordinate is normalized full-band arclength. Each full
    # band crosses the outer equator and contains two copies of the
    # original meridian from the flat-wall join to the equator. Both
    # Euclidean reference arclength and the b11c metric arclength dominate
    # the absolute change in the unperturbed surface's vertical coordinate.
    # This is .955+.045^2*(2/7), times 1.25, on each half. L>2 follows.
    # In units of the original meridian speed the bare equatorial tangent is
    # vertical. The bare longitude is horizontal and has length >=r.
    meridian /= 2
    radius = F('1.4816970305')
    # For the 3-by-2 Jacobian in units (bare meridian speed, r), compare
    # with the two perpendicular bare tangents whose singular values >=1.
    perturb = B.W.sqrtbox(B.W.Box(meridian**2 + (longitude/radius)**2)).h
    if perturb >= 1:
        raise ArithmeticError('insufficient transversality bound')
    return dict(parent=first['physical'], full_g=B.A.G,
                meridian_derivative_perturb_upper=float(meridian)+1.e-12,
                longitude_derivative_perturb_upper=float(longitude)+1.e-12,
                dimensionless_min_singular_lower=float(1-perturb)-1.e-12)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('exterior', type=Path)
    a.add_argument('overlays', nargs=2, type=Path)
    args = a.parse_args()
    print(json.dumps(check(args.exterior,args.overlays)), flush=True)
