"""Exact rational Bernstein checks for the free-curvature polar cap in R1378."""
from fractions import Fraction as F
from math import comb


def add(*terms):
    degree = max(map(len, terms))
    coefficients = [F(0)] * degree
    for term in terms:
        for i, x in enumerate(term):
            coefficients[i] += x
    while len(coefficients) > 1 and not coefficients[-1]:
        coefficients.pop()
    return coefficients


def scale(a, coefficient):
    return [coefficient * x for x in a]


def mul(a, b):
    coefficients = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coefficients[i + j] += x * y
    return add(coefficients)


def deriv(a):
    return [i * x for i, x in enumerate(a) if i] or [F(0)]


def compose(a, b):
    answer = [F(0)]
    for x in reversed(a):
        answer = add(mul(answer, b), [x])
    return answer


def bernstein(a, left=F(0), right=F(1)):
    power = compose(a, [left, right - left])
    n = len(power) - 1
    return [
        sum(power[j] * F(comb(i, j), comb(n, j)) for j in range(i + 1))
        for i in range(n + 1)
    ]


def value(poly, t):
    return compose(poly, [F(t)])[0]


def verify():
    p = F(".610284844633622")
    radius = F(".9502569345206172")
    beta = list(map(F, [".004719097399851495", ".009625000000000002",
                        ".013750000000000002"]))
    a = (1 - p) / (1 + p)
    ell = radius * (1 + a)
    assert 0 < ell < F("1.181")
    one_minus = [1, -1]
    factor = [1, a]
    square = mul(factor, factor)
    base = mul(mul(mul(one_minus, one_minus), one_minus), beta)
    assert all(x < 0 for x in [beta[1] - 3 * beta[0],
                                2 * beta[2] - 4 * beta[1], -5 * beta[2]])
    assert beta[0] + F(".11") < F(".11472")

    P0 = add([1, -a], mul([0, 2], mul(factor, deriv(base))))
    dP = mul([0, -4], mul(one_minus, factor))
    Q0 = add([a], scale(mul(square, add(deriv(base),
                                         mul([0, 1], deriv(deriv(base))))), -1))
    dQ = mul(square, [2, -4])
    bstar = (1 - p * p) / 8
    assert bstar == a / (2 * (1 + a)**2)
    assert F(".07844405") < bstar < F(".07844406")
    P11 = add(P0, scale(dP, F(".11")))
    Q11 = add(Q0, scale(dQ, F(".11")))
    Qstar = add(Q0, scale(dQ, bstar))
    assert min(bernstein(P11)) > F(".68606")
    assert min(bernstein(Q0)) > F(".19867")
    assert value(Qstar, 1) == 0
    assert max(bernstein(deriv(Qstar), F("0.5"), F(1))) < F("-.31832")
    assert max(bernstein(deriv(dQ), F("0.5"), F(1))) < 0

    cut = F(".842")
    q_lower = F(".00597109")
    assert min(min(bernstein(B, F(0), cut)) for B in (Q0, Q11)) > q_lower
    assert F(".917")**2 < cut
    k_lower = 4 * (1 - 2 * F(".11472")) * q_lower / F("1.181")**2
    assert k_lower > F(".013")
    print("0 <= b <= .11, P > .68606, Q0 > .19867, 0 < ell < 1.181")
    print("t <= .842, Q > .00597109, K > .013; v_c = .917")
    print(".07844405 < b* < .07844406; t >= 1/2, Q'_bstar < -.31832")

    for b, lo, hi in [
        (".08", ".9860094840", ".9860094844"),
        (".09", ".9235764670", ".9235764673"),
        (".10", ".8820736881", ".8820736892"),
        (".11", ".8502977378", ".8502977385"),
    ]:
        Q = add(Q0, scale(dQ, F(b)))
        assert value(Q, lo) > 0 > value(Q, hi)
        print(f"b={b}, unique zero in ({lo}, {hi})")


if __name__ == "__main__":
    verify()
