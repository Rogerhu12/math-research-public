#!/usr/bin/env python3
"""Verify exact 17-adic Toda content witnesses on the original three b=1 sections."""
import argparse
import hashlib
import json
from math import comb

P = 17
POLY = {
    "S": (7, -53, -12, -80, -128),
    "H3": tuple(7 * c for c in (1, -208, 400, 8128, 12032, -2048)),
    "H5": tuple(7 * c for c in (1, 272, -272, -14912, -6784, 1024)),
}


def weight(n):
    total, d = 0, P
    while d <= n:
        total += n // d
        d *= P**2
    return total


def raw_jets(x0, y0, source, maximum, mod, binom):
    def product(left, right):
        return [sum(b * left[i] * right[k-i] for i, b in enumerate(binom[k])) % mod
                for k in range(maximum+1)]

    x = [x0, 2*y0 % mod]
    for k in range(maximum-1):
        x.append(6 * sum(b*x[i]*x[k-i] for i, b in enumerate(binom[k])) % mod)
    x2 = product(x, x)
    x3 = product(x2, x)
    f = [POLY[source][0]] + [0] * maximum
    for c in POLY[source][1:]:
        f = product(f, x3)
        f[0] = (f[0] + c) % mod
    f = product(f, x2)
    zeta = [0] + [(-a) % mod for a in x[:-1]]
    gauge = [1]
    for k in range(maximum):
        gauge.append(34 * sum(b*zeta[i]*gauge[k-i] for i, b in enumerate(binom[k])) % mod)
    return product(gauge, f)


def independent_mod_p(matrix):
    a = [row[:] for row in matrix]
    for k in range(len(a)):
        idx = next((i for i in range(k, len(a)) if a[i][k]), None)
        if idx is None:
            return False
        a[idx], a[k] = a[k], a[idx]
        inv = pow(a[k][k], -1, P)
        for i in range(k+1, len(a)):
            factor = a[i][k]*inv % P
            for j in range(k+1, len(a)):
                a[i][j] = (a[i][j] - factor*a[k][j]) % P
    return True


def smith_comparison(raw, size, target, precision):
    """Exact finite-ring Smith elimination, with a precision retry if needed."""
    a = [[raw[i+j] for j in range(size)] for i in range(size)]
    mod = P**precision
    valuation, k = 0, 0
    while k < size:
        if mod == 1:
            return "more"
        pivot = next(((i, j) for i in range(k, size) for j in range(k, size)
                      if a[i][j] % P), None)
        if pivot is None:
            valuation += size-k
            if valuation > target:
                return "above"
            for i in range(k, size):
                for j in range(k, size):
                    a[i][j] //= P
            mod //= P
            continue
        i, j = pivot
        a[i], a[k] = a[k], a[i]
        if j != k:
            for row in a[k:]:
                row[j], row[k] = row[k], row[j]
        pivot_row = a[k]
        inv = pow(pivot_row[k], -1, mod)
        for row in a[k+1:]:
            if row[k]:
                factor = row[k]*inv % mod
                for j in range(k+1, size):
                    row[j] = (row[j] - factor*pivot_row[j]) % mod
                row[k] = 0
        k += 1
    if valuation < target:
        raise ArithmeticError((valuation, target, "below proved bound"))
    return "equal" if valuation == target else "above"


def test_point(x0, root, source, max_m, precision, verify):
    maximum = 2*P*max_m-2
    binom = [[comb(n, i) for i in range(n+1)] for n in range(maximum+1)]
    divisors = [P**weight(n) for n in range(maximum+1)]
    precision = max(precision, weight(maximum)+2)
    while True:
        mod = P**precision
        y0 = root
        for _ in range(precision.bit_length()):
            y0 = (y0 - (y0*y0-x0**3-1)*pow(2*y0, -1, mod)) % mod
        assert (y0*y0-x0**3-1) % mod == 0
        raw = raw_jets(x0, y0, source, maximum, mod, binom)
        if raw[0] % P == 0:
            return None
        beta = -raw[P]*pow(raw[0], -1, P) % P
        shifted = raw
        if beta:
            powers = [pow(beta, i, mod) for i in range(maximum+1)]
            shifted = [sum(b*powers[n-i]*raw[i] for i, b in enumerate(binom[n])) % mod
                       for n in range(maximum+1)]
        fast = all(h % d == 0 for h, d in zip(shifted, divisors))
        if fast:
            reduced = [h//d % P for h, d in zip(shifted, divisors)]
        equal = []
        witness, more = None, False
        for m in range(1, max_m+1):
            size = P*m
            target = 2*sum(weight(i) for i in range(size))
            if fast:
                # Lowest-digit carries force zero. The 17 antidiagonal blocks coincide.
                sub = [[reduced[P*(b+e)+P-1] for e in range(m)] for b in range(m)]
                hit = independent_mod_p(sub)
                if hit and verify and witness is None:
                    direct = smith_comparison(raw, size, target, precision)
                    if direct == "more":
                        more = True
                        break
                    assert direct == "equal", (x0, source, size)
                    witness = size
            else:
                direct = smith_comparison(raw, size, target, precision)
                if direct == "more":
                    more = True
                    break
                hit = direct == "equal"
                if hit and witness is None:
                    witness = size
            if hit:
                equal.append(size)
        if not more:
            return {"source": source, "x": x0, "y_mod17": root, "precision": precision,
                    "all_raw_divisibilities_checked": fast, "linear_gauge_mod17": beta,
                    "saturated_sizes": equal, "first_direct_smith_witness": witness}
        precision *= 2
        if precision > 4096:
            raise ArithmeticError("finite-ring precision remained inconclusive")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, choices=POLY)
    ap.add_argument("--max-m", type=int, default=17, choices=range(1, 18))
    ap.add_argument("--precision", type=int, default=48)
    ap.add_argument("--x", nargs="+", type=int, default=list(range(P)))
    ap.add_argument("--verify-witness", action="store_true")
    args = ap.parse_args()
    if args.precision < 2:
        ap.error("--precision must be at least two")
    rows = []
    for x in args.x:
        root = next((y for y in range(1, P) if (y*y-x**3-1) % P == 0), None)
        if root is None:
            continue
        row = test_point(x, root, args.source, args.max_m, args.precision,
                         args.verify_witness)
        if row is not None:
            print(json.dumps(row, sort_keys=True), flush=True)
            rows.append(row)
    if not rows:
        raise ValueError("no tested smooth affine fiber has a unit source value")
    if args.verify_witness and not any(row["first_direct_smith_witness"] is not None for row in rows):
        raise AssertionError("no independent Smith witness was found")
    data = json.dumps(rows, separators=(",", ":"), sort_keys=True).encode()
    print(json.dumps({"rows": len(rows), "sha256": hashlib.sha256(data).hexdigest()},
                     sort_keys=True))


if __name__ == "__main__":
    main()
