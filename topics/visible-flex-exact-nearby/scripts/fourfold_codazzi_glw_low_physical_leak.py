"""Outward integer arithmetic for the complete low physical leakage in the two original GLW bands."""
from fractions import Fraction as F


def ceil_div(x, y):
    return (x + y - 1) // y


SCALE = 1 << 128


def up(r):
    q = F(r)
    return ceil_div(q.numerator * SCALE, q.denominator)


def mul(x, y):
    return ceil_div(x * y, SCALE)


def power(x, n):
    v = SCALE
    while n:
        if n % 2:
            v = mul(v, x)
        n //= 2
        if n:
            x = mul(x, x)
    return v


def root_int(x, n):
    lo, hi = 0, 1
    while hi ** n < x:
        hi *= 2
    while hi - lo > 1:
        m = (hi + lo) // 2
        if m ** n >= x:
            hi = m
        else:
            lo = m
    return hi


def root(x, n):
    return root_int(x * SCALE ** (n - 1), n)


def main():
    # Taylor inequalities on exp(1/64); the geometric bound starts at term ten.
    term = tot = F(1)
    for k in range(1, 10):
        term /= 64 * k
        tot += term
    tail = term / 640 / (1 - F(1, 704))
    assert F("1.01574770") < tot < tot + tail < F("1.01575")
    em = up(1/F("1.01574770"))
    ep = up(F("1.01575"))
    e_k, s = SCALE, 0
    for k in range(1, 896):
        e_k = mul(e_k, ep)
        rad = root_int(ceil_div(SCALE ** 3, (1 + 16*k*k) ** 5), 3)
        s += 2 * mul(e_k, rad)
    w = mul(s, mul(root(up(4 ** 10), 3), up(F(7, 20))))
    assert F(s, SCALE) < F(".021347536") and F(w, SCALE) < F(".759072")
    ratios = []
    for first in (1024, 4097):
        base = root(up((4 * first) ** 2 * (1 + 16*first*first) ** 4), 3)
        rate = F(1, 64) - F(10, 3 * first)
        # 1/(1-exp(-rate)) <= (1+rate)/rate.
        z = mul(mul(base, power(em, first)), up((1+rate)/rate))
        a = ceil_div(root(2 * mul(z, s), 2), 256)
        row = []
        for t in (F(1, 8), F(1, 4), F(1, 2), F(3, 4)):
            n = mul(a, root(power(up(t), 5), 3))
            f = root(mul(w, power(em, int(first*t))), 2)
            row.append(F(ceil_div(n*f, n+f), SCALE))
        ratios.append(max(row))
        print(first, [str(x) for x in row])
    bounds = [F(".080612"), F("2.79e-10")]
    assert all(x < b for x, b in zip(ratios, bounds))
    center = F("4.028027")
    general = F("8.553825")
    fees = [F(x) * (center + general*b) / F("80.58") for x, b in
            zip(("34.1896886074491", "12.3478272048024"), bounds)]
    assert fees[0] < F("2.001640345") and fees[1] < F(".617242262")
    assert sum(fees, F(".015")) < F("2.633882607")
    assert F("5.19356")*general/F("15.50") + sum(fees, F(".015")) < F("5.5")


if __name__ == "__main__":
    main()
