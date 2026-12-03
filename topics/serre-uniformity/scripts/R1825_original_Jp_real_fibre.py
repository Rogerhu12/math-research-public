#!/usr/bin/env python3
"""Evaluate the R1825 three-row polynomial on the four original marks, by two formulas."""
import argparse
import hashlib
import json
import sys
from array import array
from math import isqrt

try:
    from gmpy2 import mpz as PackedInteger
except ImportError:
    PackedInteger = int


def packed_product(first, second, size, modulus):
    first = first[:size]
    second = second[:size]
    assert min(len(first), len(second)) * (modulus - 1) ** 2 < 1 << 64

    def pack(coeffs):
        words = array("Q", coeffs)
        assert words.itemsize == 8
        if sys.byteorder != "little":
            words.byteswap()
        return PackedInteger.from_bytes(words.tobytes(), "little")

    product = pack(first) * pack(second)
    used = min(size, len(first) + len(second) - 1)
    # Only the low limbs of this exact ordinary integer are needed.
    product &= (PackedInteger(1) << (64 * used)) - 1
    words = array("Q")
    words.frombytes(product.to_bytes(8 * used, "little"))
    if sys.byteorder != "little":
        words.byteswap()
    return [x % modulus for x in words] + [0] * (size - used)


def inverse_series(series, size, modulus):
    inverse = [pow(series[0], -1, modulus)]
    while len(inverse) < size:
        bound = min(2 * len(inverse), size)
        correction = [(-x) % modulus for x in packed_product(series, inverse, bound, modulus)]
        correction[0] = (2 + correction[0]) % modulus
        inverse = packed_product(inverse, correction, bound, modulus)
    return inverse


def inverse_sqrt_quartic(size, modulus):
    # In variable T=Y^2 the quartic is 1-3T+3T^2.
    series = [1]
    inv2 = pow(2, -1, modulus)
    while len(series) < size:
        bound = min(2 * len(series), size)
        square = packed_product(series, series, bound, modulus)
        correction = []
        for j, value in enumerate(square):
            if j >= 1:
                value -= 3 * square[j - 1]
            if j >= 2:
                value += 3 * square[j - 2]
            correction.append(((3 if j == 0 else 0) - value) * inv2 % modulus)
        series = packed_product(series, correction, bound, modulus)
    return series


def power_series(series, exponent, size, modulus):
    result = [1]
    base = series[:size]
    while exponent:
        if exponent & 1:
            result = packed_product(result, base, size, modulus)
        exponent //= 2
        if exponent:
            base = packed_product(base, base, size, modulus)
    return result


def geometric_coefficient(even_series, degree, mark, modulus):
    value = 0
    square = mark * mark % modulus
    for k in range(degree // 2 + 1):
        value = (value * square + even_series[k]) % modulus
    return value * (mark if degree % 2 else 1) % modulus


def calibration(i, c):
    return {2: c*c, 3: 3*c-2*c**3, 4: 2*c*c-c**4}[i]


def evaluate(p):
    assert p > 37 and p % 12 == 11 and all(p % n for n in range(2, isqrt(p) + 1))
    marks = (3, 9, 21, 231)
    for c, d in zip(marks, (19, 43, 67, 163)):
        assert pow(d, (p-1)//2, p) == 1 and c*(c*c-1)*d % p
        assert pow(c**4-3*c*c+3, (p-1)//2, p) == 1
    q = p*p
    size = (q+2)//2+1
    h = inverse_sqrt_quartic(size, q)
    u = []
    for j, coeff in enumerate(h):
        n = 2*j+1
        if n == q:
            u.append(0)
        elif n % p:
            u.append(coeff * pow(n, -1, p) % p)
        else:
            assert coeff % p == 0
            u.append((coeff//p) * pow(n//p, -1, p) % p)
    del h
    inverse = inverse_series(u, size, p)

    # J=Y^(p-1) {u(T^p)(u(T)+2Tu'(T))/u(T) -(u(T)+2Tu'(T))^p}.
    short = 2*p+3
    derivative = [(2*j+1)*u[j] % p for j in range(short)]
    lifted = [u[j//p] if j % p == 0 else 0 for j in range(short)]
    source = packed_product(packed_product(lifted, derivative, short, p),
                            inverse[:short], short, p)
    for j in range(0, short, p):
        source[j] = (source[j]-derivative[j//p]) % p

    angular = {}
    for c in (1,) + marks:
        w = pow(c, -1, p)
        numerator = [0]*4
        for k in range(1, p):
            weight = pow(w, k, p)*pow(k, -1, p) % p
            for m in range(1, 5):
                degree = p*(m-1)+k
                if degree % 2 == 0:
                    numerator[m-1] += weight*source[degree//2]
        angular[c] = {}
        for i in (2, 3, 4):
            vals = [0]*i
            for j in range(i):
                vals[j] = numerator[j]
                if j >= 2:
                    vals[j] -= (i+1)*u[1]*numerator[j-2]
            angular[c][i] = -c*sum(vals[j]*pow(c, i-1-j, p) for j in range(i)) % p

    rows = {c: {} for c in marks}
    inverse_power = inverse
    for i in (2, 3, 4):
        if i > 2:
            inverse_power = packed_product(inverse_power, inverse, size, p)
        high_degree = q+i-2
        low_degree = p*i-1
        low_size = low_degree//2+1
        # The exponent ip implies that any mod-p coefficient lift gives this
        # inverse power mod p^2. This is a direct check from l_{ip} in R1797.
        low = power_series(inverse_series(u[:low_size], low_size, q), i*p, low_size, q)
        for c in marks:
            r = calibration(i, c)
            calibrated_high = -(c*geometric_coefficient(inverse_power, high_degree, c, p)
                                -r*geometric_coefficient(inverse_power, high_degree, 1, p)) * pow(i-1, -1, p) % p
            low_numerator = (-c*geometric_coefficient(low, low_degree, c, q)
                             +r*geometric_coefficient(low, low_degree, 1, q)) % q
            assert low_numerator % p == 0
            actual_row = (calibrated_high-(low_numerator//p)*pow(i, -1, p)) % p
            pure_row = (calibrated_high+angular[c][i]-r*angular[1][i]) % p
            rows[c][i] = (actual_row, pure_row)
    answer = []
    for c in marks:
        def combine(column):
            return (rows[c][4][column]-c*pow(2, -1, p)*rows[c][3][column]
                    +(3-2*c*c)*pow(4, -1, p)*rows[c][2][column]) % p
        value = combine(0)
        assert value == combine(1)
        answer.append(dict(c=c, O=[rows[c][i][0] for i in (2, 3, 4)],
                           K=[rows[c][i][1] for i in (2, 3, 4)],
                           D=value, J=value*pow(c*c*(c*c-1), -1, p) % p))
    return dict(p=p, rows=answer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", required=True, type=int)
    result = evaluate(parser.parse_args().prime)
    output = json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n"
    print(output, end="")
    print("output_sha256", hashlib.sha256(output.encode()).hexdigest())

