"""Exact one-variable Bernstein certificates for the true lower-fan rim."""
import json
import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path


def plus(*terms):
    n = max(map(len, terms))
    return [sum((p[i] for p in terms if i < len(p)), F(0)) for i in range(n)]


def scaled(p, scale):
    return [scale * c for c in p]


def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def square(p):
    return mul(p, p)


def bernstein(power):
    n = len(power) - 1
    return [sum((power[j] * F(comb(i, j), comb(n, j)) for j in range(i + 1)), F(0))
            for i in range(n + 1)]


def halves(control):
    left, right = [], []
    while control:
        left.append(control[0])
        right.append(control[-1])
        control = [(a + b) / 2 for a, b in zip(control, control[1:])]
    return left, right[::-1]


def rim_polynomials(q, R):
    a_q = 2 * R * q / (1 + q*q)
    b = q**3 / 3
    a, f = q + a_q + 3*b, q - a_q - b
    v, complement = [0, 1], [1, -1]
    x, y = [a, -4*b], [f, 4*b]
    minus_x_prime, y_prime = [a, -12*b], [f - 8*b, 12*b]
    radius = plus(mul(v, square(x)), mul(complement, square(y)))
    speed = plus(mul(v, square(y_prime)), mul(complement, square(minus_x_prime)))
    orient = plus(mul(v, mul(x, y_prime)), mul(complement, mul(y, minus_x_prime)))
    return radius, speed, orient


def prove(cfg):
    q, R, r, rs, a, tau = (F(cfg[k]) for k in ("q", "R", "r", "rs", "a", "tau"))
    S = R + r
    radius, speed, orient = rim_polynomials(q, R)
    low, high, nu_limit = (F(cfg[key]) for key in ("low_radius", "high_radius", "nu_limit"))
    constraints = [orient, plus(radius, [-low**2]), plus([high**2], scaled(radius, -1)),
                   plus(scaled(mul(radius, speed), nu_limit**2), scaled(square(orient), -1))]
    boxes = [(F(0), F(1), [bernstein(p) for p in constraints], 0)]
    leaves = []
    visited = 0
    while boxes:
        lo, hi, controls, level = boxes.pop()
        visited += 1
        mins = [min(c) for c in controls]
        if mins[0] >= 0 or min(mins[1:]) > 0:
            leaves.append({"lo": str(lo), "hi": str(hi),
                           "case": "outward" if mins[0] >= 0 else "negative-case-bounds",
                           "lower_controls": [str(x) for x in mins]})
            continue
        if level >= 32:
            raise ArithmeticError(f"Unresolved cell {lo}..{hi}: {mins}")
        mid = (lo + hi) / 2
        divided = [halves(c) for c in controls]
        boxes.append((mid, hi, [p[1] for p in divided], level + 1))
        boxes.append((lo, mid, [p[0] for p in divided], level + 1))
    area = sum((F(row["hi"]) - F(row["lo"]) for row in leaves), F(0))
    assert area == 1 and len(leaves) >= 2
    y0_max = (a-low)/(rs+R)
    y_max = y0_max + F(".16")
    assert low > F(".55") + F(".6")/2 and y0_max < F(".17") and y_max < F(".33")
    assert (1 - nu_limit**2) * (y0_max + F(".08"))**2 > y0_max**2
    assert 1 - nu_limit**2 > F(".99")
    assert rs - r + 2*tau <= F(".002")
    quadratic = S*S*(1 - F(".33")**2) - 2*S*high*F(".33")
    support = a - F(".002") + S*(F(".99")*F(".08") - F(".01")*F(".17"))
    assert quadratic > F(".09") and support > F("1.115")
    radius_sq = F("1.115")**2 - (high*nu_limit)**2 / F(".09")
    assert radius_sq > a*a
    return {"visited": visited, "leaves": len(leaves), "covered": str(area),
            "outward_only": sum(row["case"] == "outward" for row in leaves),
            "negative_bounds": sum(row["case"] != "outward" for row in leaves),
            "radial_quadratic_lower": str(quadratic), "radial_linear_support": str(support),
            "center_radius_squared_lower": str(radius_sq), "partition": leaves}


if __name__ == "__main__":
    cfg = json.loads(Path(sys.argv[1]).read_text())
    verified = prove(cfg)
    Path(sys.argv[2]).write_text(json.dumps(verified, indent=2) + "\n")
    print("RATIONAL_FAN", json.dumps({k: v for k, v in verified.items() if k != "partition"}))
