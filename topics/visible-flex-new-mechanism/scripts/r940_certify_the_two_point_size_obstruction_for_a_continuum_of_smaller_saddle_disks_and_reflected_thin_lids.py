"""Prove a two-point size obstruction over an entire range of thin lids.

All input endpoints, interval bounds and final sign tests are rational.
The reflected rolling meridian and the two ordinary points of one hard
Enneper rim enter the derivation in the accompanying result.
"""
from fractions import Fraction as F
import json
from pathlib import Path


def x(q):
    return q - q**3 / 3


def h(q):
    return 2*q / (1 + q*q)


def check():
    cells = 40
    delta = F(1, 500)
    low_q, low_w, step = F(4, 5), F(43, 100), F(1, 1000)
    rows = []
    margin = None
    for i in range(cells):
        q = low_q + i*step
        Q = q + step
        for j in range(cells):
            w = low_w + j*step
            W = w + step
            target = min(F(49, 5)*W, F(20, 3)*Q*Q) + delta
            top_lo = x(q) - W*h(Q) + F(1, 250)
            top_hi = x(Q) - w*h(q) + F(1, 250)
            assert top_hi >= top_lo >= 0
            for end in (0, 1):
                # The endpoints of a larger interval containing every
                # admissible physical aperture excess, for fixed q and w.
                bump_lo, bump_hi = end*top_lo, end*top_hi
                abscissa = max(0, 2*W + bump_hi - F(3, 5)*(q + q**3/3))
                radicand = 4*w*w - abscissa**2
                linear = (2*w + F(3, 5)*(2*w + bump_lo + x(q) + w*h(q))
                          + F(4, 5)*(2*w + F(9, 5)*q*q))
                assert radicand > 0
                difference = F(16, 25)*radicand - max(0, target - linear)**2
                assert difference > 0, (i, j, end, difference)
                rows.append((i, j, end, str(difference)))
                if margin is None or difference < margin[0]:
                    margin = difference, i, j, end
    assert len(rows) == 2*cells*cells
    print("RATIONAL_SHORT_RIM_DIAMETER", json.dumps({
        "parameter_cells": cells*cells, "endpoint_inequalities": len(rows),
        "unresolved": 0, "positive_squared_minimum": str(margin[0]),
        "minimum_address": margin[1:], "strict_additive_gap": str(delta),
        "q": ["4/5", "21/25"], "w": ["43/100", "47/100"],
        "meaning": "D > min((49/5)w,(20/3)q^2) + 1/500"
    }), flush=True)
    out = Path("new-smaller-rim-rational-certificate.json")
    out.write_text(json.dumps({"evaluated": rows, "count": len(rows)},
                              separators=(",", ":")) + "\n")


if __name__ == "__main__":
    check()
