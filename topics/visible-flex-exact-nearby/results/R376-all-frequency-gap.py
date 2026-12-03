#!/usr/bin/env python3
"""Exact all-frequency signed divisor certificate, including the finite arithmetic head."""
import argparse
import json
from math import isqrt

P = 5831714953207175
Q = 21212218271020390
A = Q // 2
PREFIX = [0, 3, 1, 1, 1, 3, 7, 1, 3, 1, 1, 1, 2, 2, 1, 15, 5, 4, 8]


def ceil_div(x, y):
    return -((-x) // y)


def convergents(limit):
    old_p, p, old_q, q = 1, 0, 0, 1
    index = 1
    while True:
        digit = PREFIX[index] if index < len(PREFIX) else 1
        new_p, new_q = digit * p + old_p, digit * q + old_q
        if new_q > limit:
            return (old_p, old_q), (p, q), new_q
        old_p, p, old_q, q = p, new_p, q, new_q
        index += 1


def certify(B):
    if B < 1:
        raise ValueError("B must be a positive integer")
    scale = 1 << (180 + 2 * B.bit_length())
    sqrt5 = isqrt(5 * scale * scale)
    alpha_numerator = P * scale + sqrt5
    denominator = 80 * Q * scale
    field_denominator = Q * scale
    N = 24 * (B + 1) * (isqrt(A) + 1)
    left, right = -2 * B * denominator, -B * denominator
    near_left, near_right = left - denominator, right + denominator
    low = []

    def add(j, t):
        middle = 20 * j * t * field_denominator - 80 * j * j * alpha_numerator
        lower = middle - 80 * j * j
        if middle >= near_left and lower <= near_right:
            low.append((lower, middle))

    for j in range(1, B + 1):
        lo = ceil_div(4 * j * j * alpha_numerator - 4 * (2 * B + 1) * field_denominator,
                      j * field_denominator)
        hi = (4 * j * j * (alpha_numerator + 1) - 4 * (B - 1) * field_denominator) // (
            j * field_denominator)
        for t in range(lo, hi + 1):
            add(j, t)

    block_start = B
    while block_start <= N:
        last = min(2 * block_start - 1, N)
        first = max(B + 1, block_start)
        (pp, qp), (pc, qc), q_next = convergents(4 * block_start)
        assert abs(qc * pp - qp * pc) == 1 and qc <= 4 * block_start < q_next
        bound = ceil_div(qc * 4 * (2 * B + 1), block_start) + ceil_div(8 * block_start, q_next)
        for w in range(-bound, bound + 1):
            u_min = ceil_div(4 * first - w * qp, qc)
            u_max = (4 * last - w * qp) // qc
            for u in range(u_min, u_max + 1):
                v = u * qc + w * qp
                if v % 4 == 0:
                    add(v // 4, u * pc + w * pp)
        block_start *= 2

    # If |b + j(j alpha-t/4)| < delta <= 1 and j > N, the center b
    # is within delta + E of a lattice point k/(16 sqrt(5)).
    # E uses the rational underestimate 2 < sqrt(5).
    E = ceil_div(A * (2 * B + 1) ** 2 * denominator, 2 * N * N)
    lattice = []
    # 1/(16 sqrt(5)) = sqrt(5)/80 > 1/80.
    for k in range(-80 * (2 * B + 2), 1):
        lo = k * (sqrt5 + 1) * Q - E
        hi = k * sqrt5 * Q + E
        if hi >= near_left and lo <= near_right:
            lattice.append((lo, hi))

    forbidden = sorted(low + lattice)
    grid = 1 << 22

    def widest(tick):
        fee = ceil_div(tick * denominator, grid)
        cursor = left
        best = (0, left, left)
        for lo, hi in forbidden:
            lo, hi = lo - fee, hi + fee
            if hi <= cursor:
                continue
            if lo >= right:
                break
            if lo > cursor:
                best = max(best, (lo - cursor, cursor, lo))
            cursor = max(cursor, hi)
            if cursor >= right:
                break
        if cursor < right:
            best = max(best, (right - cursor, cursor, right))
        return best

    low_tick, high_tick = 0, grid
    while high_tick - low_tick > 1:
        mid = (low_tick + high_tick) // 2
        if widest(mid)[0] > denominator // (1 << 26):
            low_tick = mid
        else:
            high_tick = mid
    width, lo, hi = widest(low_tick)
    b_scale = 1 << 29
    b_num = ((lo + hi) * b_scale) // (2 * denominator)
    assert lo * b_scale < b_num * denominator < hi * b_scale
    assert width > 0 and low_tick > 0
    return dict(B=B, N=N, b_numerator=b_num, b_denominator=b_scale,
                gap_numerator=4 * low_tick, gap_denominator=grid,
                low_pairs=len(low), lattice_intervals=len(lattice))


if __name__ == "__main__":
    (pp, qp), (p, q), q_next = convergents(110802924)
    assert (p, q) == (30462211, 110802924)
    aa = qp * qp + qp * q - q * q
    bb = -2 * pp * qp - pp * q - p * qp + 2 * p * q
    cc = pp * pp + pp * p - p * p
    sign = 1 if aa > 0 else -1
    assert (sign * aa, sign * bb, sign * cc) == (A, -P, 801634672549129)
    assert P * P - 4 * A * 801634672549129 == 5
    parser = argparse.ArgumentParser()
    parser.add_argument("B", type=int, nargs="*", default=[1, 16, 256])
    arguments = parser.parse_args()
    for lower in arguments.B:
        print(json.dumps(certify(lower), sort_keys=True, separators=(",", ":")))
