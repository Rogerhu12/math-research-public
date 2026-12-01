"""Enclose the actual relative metric at fixed axial rays inside the fixed flat transition."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from mpmath import iv

CAP = Path(__file__).resolve().parents[2] / "resume_605683e0/q20"
sys.path.insert(0, str(CAP))
from regular_cap_darboux import R, W, digest, write
from regular_flat_poles import I
from regular_tensor_cap import polynomials
from regular_tensor_certificate import hi, lo


def accumulate(target, row, weight):
    if len(target) < len(row):
        target.extend([Q(0)] * (len(row) - len(target)))
    for j, val in enumerate(row):
        target[j] += weight * val


def ray(polys, direction):
    radial, azimuth, height = [], [], []
    for (axis, m), row in polys.items():
        if axis == 2:
            accumulate(height, row, 1 if not direction else (-1)**(m//2))
        else:
            sign = 1 if not direction else (-1)**((m-1)//2)
            if axis == direction:
                accumulate(radial, row, sign)
            else:
                accumulate(azimuth, row, sign * m)
    height[0] = Q(0)
    return radial, azimuth, height


def evaluate(poly, x):
    value = derivative = Q(0)
    for coeff in reversed(poly):
        derivative = derivative * x + value
        value = value * x + coeff
    return value, derivative / Q(R)


def sample(rows, r):
    x = r / Q(R)
    position, slope = evaluate(rows[0], x)
    tangent = evaluate(rows[1], x)[0] / r
    height, grad = evaluate(rows[2], x)
    L = iv.log(10000)
    z = iv.log(I(r * 10**9)) / L
    cut = z**3 * (10 - 15*z + 6*z**2)
    dc = 30*z**2*(1-z)**2 / (I(r) * L)
    H = Q(R) * Q(W) * (15*x*x - 5*x**4 + x**6) / 16
    w = Q(W) * x * (15 - 10*x*x + 3*x**4) / 8
    horizontal = 1 + cut*I(slope-1) + dc*I(position-r)
    vertical = cut*I(grad) + dc*I(height)
    target = 1 + (cut*I(w) + dc*I(H))**2
    E = (horizontal**2 + vertical**2)/target - 1
    G = (1 + cut*I(tangent-1))**2 - 1
    return dict(r=str(r), E=[lo(E), hi(E)], G=[lo(G), hi(G)],
                lower=lo(max((abs(E), abs(G)), key=lo)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("tensor", "field", "basis", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    args = p.parse_args()
    iv.dps = 70
    polys, info = polynomials(args.tensor, args.field, args.basis)
    assert info["exact_common_cartesian_twojet"]
    rows = []
    for direction in (0, 1):
        coefficients = ray(polys, direction)
        # Fixed material radii independent of spectral and spatial resolution.
        for j in (1, 2, 3, 4, 5, 6, 7, 8, 9):
            value = sample(coefficients, Q(j, 10**6))
            rows.append(dict(axis=direction, **value))
    result = dict(tensor=digest(args.tensor), field=digest(args.field), basis=digest(args.basis),
                  max_lower=max(row["lower"] for row in rows), points=rows)
    write(args.out, result)
    print(json.dumps(max(rows, key=lambda r: r["lower"])))


if __name__ == "__main__":
    main()
