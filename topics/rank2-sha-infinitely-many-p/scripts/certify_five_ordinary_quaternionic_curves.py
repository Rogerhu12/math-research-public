#!/usr/bin/env python3
"""Verify exact ranks and primitive central values in the five new good-five slots."""
import ast
import hashlib
import json
import math
import pathlib
import subprocess
from fractions import Fraction

from certify_a102_actual_conductor import SCALE, enclose_text
from certify_fixed_sixteen_cubic_packet import GP, central_interval, certify_two_points


CURVES = (-160, 180, 25000, 20000, 200)
PINS = {
    "certify_fixed_sixteen_cubic_packet.py": "f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab",
    "certify_a102_actual_conductor.py": "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    script = pathlib.Path(__file__)
    for name, pin in PINS.items():
        assert digest(script.with_name(name).read_bytes()) == pin, name
    print("program SHA256", digest(script.read_bytes()))
    print("library SHA256", json.dumps(PINS, sort_keys=True))
    params = "ds=" + str(list(CURVES)) + ";\n"
    print("PARI input SHA256", digest((params + GP).encode()))
    proc = subprocess.run(["gp", "-f", "-q", "-s", "256M"], input=params + GP,
                          text=True, capture_output=True, check=True)
    if proc.stderr.strip() or "GP-COMPLETE" not in proc.stdout.splitlines():
        raise RuntimeError(proc.stderr or "incomplete PARI output")
    curves, series = {}, {}
    for line in proc.stdout.splitlines():
        if line.startswith("ROW|"):
            _, d, n, sign, label, low, high, tors, coords = line.split("|")
            assert int(d) not in curves
            curves[int(d)] = (int(n), int(sign), label, int(low), int(high),
                              int(tors), ast.literal_eval(coords))
        elif line.startswith("AN|"):
            _, d, coeffs = line.split("|")
            assert int(d) not in series
            series[int(d)] = ast.literal_eval(coeffs)
    assert set(curves) == set(CURVES)
    assert set(series) == {d for d, row in curves.items() if row[1] == 1}
    records = []
    for d in CURVES:
        n, sign, label, low, high, tors, points = curves[d]
        assert sign in (-1, 1) and 0 <= low == high
        assert all(Fraction(y, dy)**2 == Fraction(x, dx)**3 + d
                   for x, dx, y, dy in points)
        row = dict(d=d, conductor=n, sign=sign, label=label, descent=[low, high],
                   torsion=tors, points=points)
        if low >= 2:
            assert len(points) >= 2
            prime, witnesses = certify_two_points(d, points, tors)
            row["independence_prime"] = prime
            row["independence_witnesses"] = [
                [a, b, *witnesses[a, b]] for a, b in sorted(witnesses)
            ]
        if sign == -1:
            row["central"] = "zero by functional equation"
        else:
            coeffs = series[d]
            assert len(coeffs) == 8 * (math.isqrt(n) + 1) and coeffs[0] == 1
            lo, hi = central_interval(n, coeffs)
            row["coefficients_sha256"] = digest(json.dumps(coeffs, separators=(",", ":")).encode())
            row["cutoff"] = len(coeffs)
            row["scaled_interval"] = [lo, hi]
            row["scale"] = SCALE
            row["interval"] = enclose_text((lo, hi))
            if low:
                assert lo <= 0 <= hi
                row["central"] = "zero by positive algebraic rank and the analytic rank-zero theorem"
            else:
                assert lo > 0
                row["central"] = "strictly positive"
        records.append(row)
    payload = json.dumps(records, sort_keys=True, separators=(",", ":"))
    print("CERTIFICATE", payload)
    print("JSON SHA256", digest(payload.encode()))


if __name__ == "__main__":
    main()
