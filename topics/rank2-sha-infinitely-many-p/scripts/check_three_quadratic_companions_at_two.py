"""Certify both the Fricke sign and the central value for three fixed Mordell curves."""
import json
from math import isqrt

from flint import arb, ctx

# Good-model coefficients for E_d: y^2 = x^3 + d.  All primes dividing
# these conductors are additive, since j=0 and the displayed minimal
# conductor support is the support of potential-good bad reduction.
CASES = [
    (648, 15552, (6, 7), (28, 29)),
    (200, 43200, (15, 16), (34, 35)),
    (45000, 388800, (72, 73), (56, 57)),
]
CUTOFF = 4200


def least_factors(limit):
    spf = list(range(limit + 1))
    for prime in range(2, isqrt(limit) + 1):
        if spf[prime] == prime:
            for mult in range(prime * prime, limit + 1, prime):
                if spf[mult] == mult:
                    spf[mult] = prime
    return spf


def coefficients(d, conductor, spf):
    limit = len(spf) - 1
    ap = {}
    for prime in range(2, limit + 1):
        if spf[prime] != prime:
            continue
        if conductor % prime == 0 or prime % 3 == 2:
            ap[prime] = 0
            continue
        residues = {x * x % prime for x in range(1, (prime + 1) // 2)}
        trace = 0
        for x in range(prime):
            value = (x * x * x + d) % prime
            if value:
                trace += 1 if value not in residues else -1
        ap[prime] = trace

    a = [0] * (limit + 1)
    a[1] = 1
    for n in range(2, limit + 1):
        prime = spf[n]
        rest = n // prime
        a[n] = ap[prime] * a[rest]
        if rest % prime == 0 and conductor % prime:
            a[n] -= prime * a[rest // prime]
    return a


def verify(d, conductor, fixed, central, spf):
    a = coefficients(d, conductor, spf)
    q = (-2 * arb.pi() / arb(conductor).sqrt()).exp()
    fourier = arb(0)
    half_integral = arb(0)
    power = arb(1)
    for n in range(1, CUTOFF + 1):
        power *= q
        fourier += a[n] * power
        half_integral += a[n] * power / n

    # Deligne here follows already from the CM local roots and
    # multiplicativity: |a_n| <= d(n) sqrt(n) <= 2n.
    geometric = q ** (CUTOFF + 1) / (1 - q)
    fourier_tail = 2 * geometric * (CUTOFF + 1 + q / (1 - q))
    central_tail = 4 * geometric
    assert fourier - fourier_tail > fixed[0]
    assert fourier + fourier_tail < fixed[1]
    # At z=i/sqrt(N), f(z)=w f(z), with w the weight-two functional
    # equation sign.  The preceding strictly positive interval forces +.
    assert 10 * (2 * half_integral - central_tail) > central[0]
    assert 10 * (2 * half_integral + central_tail) < central[1]
    return {"d": d, "N": conductor, "f_fixed_between": fixed,
            "ten_L1_between": central, "root_number": 1}


if __name__ == "__main__":
    ctx.prec = 160
    spf = least_factors(CUTOFF)
    print(json.dumps({"terms": CUTOFF,
                      "curves": [verify(*case, spf) for case in CASES]},
                     sort_keys=True))
