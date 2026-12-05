#!/usr/bin/env python3
"""Compare both exceptional valuations of the original R307 coefficient ratio."""
import argparse
from hashlib import sha256
import importlib.util
import json
from math import factorial
from pathlib import Path

from flint import ctx, fmpq, fmpq_series

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("abel", HERE / "check-entire-theta-toda.py")
abel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(abel)


def emit(row):
    print(json.dumps(row, separators=(",", ":"), sort_keys=True), flush=True)


def physical_series(last):
    # z^2*x, in the variable X=z^6. The recurrence is x''=6*x^2.
    ctx.cap = last + 1
    w = [fmpq(1), fmpq(-17, 7)]
    for n in range(2, last + 1):
        pair_sum = sum((w[i] * w[n-i] for i in range(1, (n+1)//2)), fmpq(0))
        total = 2 * pair_sum
        if n % 2 == 0:
            total += w[n//2]**2
        w.append(total / ((n-1) * (6*n+1)))
    sigma = fmpq_series([fmpq(0)] + [
        -34*w[i] / ((6*i)*(6*i-1)) for i in range(1, last+1)
    ]).exp()
    W = fmpq_series(w)
    X = fmpq_series([0, 1])
    # Each summand is X^(5-j)*W^(3j+2), with the same actual factor sigma.
    powers = [X**(5-j) * W**(3*j+2) for j in range(6)]
    return {
        name: sigma * sum((c*powers[j] for j, c in enumerate(abel.SOURCES[name])),
                          fmpq_series([0]))
        for name in ("S", "H3")
    }


def valuation(x, p):
    n = abs(int(x))
    if n == 0:
        raise ValueError("zero has no finite valuation")
    if p == 2:
        return (n & -n).bit_length()-1
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def digit_sum(n, base):
    s = 0
    while n:
        n, digit = divmod(n, base)
        s += digit
    return s


def binary_witness(m):
    bits = [i for i in range(m.bit_length()) if (m >> i) & 1]
    return (bool(bits) and len(bits) % 2 == 0
            and all(i % 2 == (j+1) % 2 for j, i in enumerate(bits)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sixth", type=int, default=768)
    args = ap.parse_args()
    if not 12 <= args.sixth <= 4096:
        ap.error("--sixth must be between 12 and 4096")
    forms = physical_series(args.sixth)
    for name, series in forms.items():
        control = abel.raw_jets(abel.SOURCES[name], 72)
        for n in range(13):
            if series[n] * factorial(6*n) != control[6*n]:
                raise ArithmeticError(f"independent small jet mismatch at {name}, {6*n}")
    digest = sha256()
    # n is the sixth-weight index: m=6*n. Both valuations use the same m.
    windows = [(d, r) for d in (1, 2, 4, 8, 16, 17, 32, 48)
               for r in range(d)]
    windows += [(d, 1) for d in (96, 192, 816)]
    records = {w: {"count": 0, "min2": None, "min17": None,
                   "records2": [], "records17": []} for w in windows}
    anchors = {2: 0, 17: 0}
    for n in range(1, args.sixth+1):
        if not forms["S"][n] or not forms["H3"][n]:
            raise ArithmeticError(f"zero physical coefficient at sixth index {n}")
        ratio = forms["S"][n] / forms["H3"][n]
        a, b = int(ratio.numerator), int(ratio.denominator)
        v2 = valuation(a, 2)-valuation(b, 2)
        v17 = valuation(a, 17)-valuation(b, 17)
        if binary_witness(6*n):
            if (6*n) & 2:
                if v2 != -1:
                    raise ArithmeticError(f"binary first-bit witness failed at n={n}")
            elif v2 < 0:
                raise ArithmeticError(f"binary no-first-bit witness failed at n={n}")
            anchors[2] += 1
        if digit_sum(6*n, 289) == 6:
            if v17 != -1 or (a - 4*(b//17)) % 17 != 0:
                raise ArithmeticError(f"charge-prime six-digit witness failed at n={n}")
            anchors[17] += 1
        digest.update(f"{n},{v2},{v17}\n".encode())
        for d, r in windows:
            if n % d != r:
                continue
            state = records[d, r]
            state["count"] += 1
            for p, v in ((2, v2), (17, v17)):
                key = f"min{p}"
                if state[key] is None or v < state[key]:
                    state[key] = v
                    state[f"records{p}"].append([n, v])
    for (d, r), row in records.items():
        if row["count"]:
            emit({"sixth_modulus": d, "residue": r, **row})
    emit({"sixth_limit": args.sixth, "valuation_sha256": digest.hexdigest(),
          "binary_witnesses": anchors[2], "charge_witnesses": anchors[17],
          "independent_raw_jets_through": 72})


if __name__ == "__main__":
    main()
