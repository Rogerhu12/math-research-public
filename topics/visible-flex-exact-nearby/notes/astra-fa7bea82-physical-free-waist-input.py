"""Signed terminal-Ai moments and the R265 two-phase input coefficients."""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import inf, nextafter
from pathlib import Path
from types import SimpleNamespace
import json
import sys

from flint import acb, arb, ctx

TOPIC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOPIC / "scripts"))

ctx.prec = 256
ctx.cap = 12


def exact(q):
    q = Fraction(q)
    return arb(q.numerator) / q.denominator


def box(mid, rad):
    return exact(mid) + arb(0, exact(rad).upper())


# Outward decimal hulls of the authenticated R265 intermediate printf, from
# exactly the finite represented radial constants used by that receipt.
c = box("4.55443616", ".000000007")
m = acb(box("-243.61488", ".000008"), box(0, ".0000009"))
u = acb(box("29.054588", ".0000006"), box(0, ".00000004"))
v = acb(box(0, ".0000002"), box(0, ".0000001"))
z = acb(box(-40153, ".31"), box(0, ".00031"))
V, V1 = box("243.6149", ".000046"), box("21786.40", ".008")
if len(sys.argv) == 2:
    receipt = Path(sys.argv[1]).read_bytes()
    assert sha256(receipt).hexdigest() == "9cc40a45fc36744b700b4bd0f61532e4f19dd69be367b59d89af67c9a8c3e0e7"
L = exact(Fraction(1, 2000))
M = arb(276)
D2 = arb(3830956)
assert V - 26431 * L > 0
A = arb(0).airy_ai()
B = arb(0).airy_bi()
Ap = arb(0).airy_ai(derivative=1)
Bp = arb(0).airy_bi(derivative=1)
pi = arb.pi()
q0 = -Ap / A
I0_inf = Ap**2
I1_inf = -A * Ap / 3
I2_max = A**2 / (4 * q0**3)


def pos(upper):
    return arb(0).union(arb(upper).upper())


@lru_cache(None)
def endpoint(j):
    if j is None:
        return arb(0), I0_inf, I1_inf, arb(0), arb(0)
    k = arb(4 * j) ** exact(Fraction(-2, 3))
    h = L / k
    ai = h.airy_ai()
    aip = h.airy_ai(derivative=1)
    energy = aip**2 - h * ai**2
    i1 = (ai * aip - h * energy - A * Ap) / 3
    return k, I0_inf - energy, i1, energy, h


def pair_interval(x, y):
    return arb(x).union(y)


def short_coefficients(j, last):
    k_hi, i0_a, i1_a, energy_a, h_a = endpoint(j)
    k_lo, i0_b, i1_b, energy_b, h_b = endpoint(last)
    k = pair_interval(k_lo, k_hi)
    i0, i1 = pair_interval(i0_a, i0_b), pair_interval(i1_a, i1_b)
    i2_hi = I2_max if last is None else min(I2_max.upper(), (h_b * i1).upper())
    a = k**2
    x = pair_interval(0 if last is None else arb(1) / (4 * last), arb(1) / (4 * j))
    x2 = x**2
    an_loss_scaled = pos(4 * M * L)
    an = 1 - k * an_loss_scaled
    assert an > 0
    short_loss = min((M * L**2 / 2).upper(), (4 * M * L * k_hi).upper())
    integrand_remainder = arb(0, (D2 * k * i2_hi / 2).abs_upper())
    slope = V1 * i1 + integrand_remainder
    first_integral = V * i0 + k * slope
    assert first_integral > 0
    beta4 = pi * first_integral * (1 - pos(short_loss)) / an
    # For h >= 1, h E(h) decreases: E(h) <= Ai(h)^2/(2 sqrt(h)).
    if last is None or h_a >= 1:
        assert h_a >= 1
        scaled_energy = pair_interval(0 if last is None else energy_b / k_lo, energy_a / k_hi)
    else:
        scaled_energy = pair_interval(energy_b, energy_a) / k
    loss_scaled_hi = (4 * M * L).upper()
    if last is not None:
        loss_scaled_hi = min(loss_scaled_hi, (M * L**2 / (2 * k_lo)).upper())
    relative_loss = -pos(loss_scaled_hi)
    beta6_defect = pi * (-V * scaled_energy + slope +
                         first_integral * (relative_loss + an_loss_scaled) / an)
    beta4 = beta4.intersection(pi * V * I0_inf + k * beta6_defect)
    true_beta = a * beta4
    Y, Yt = A + true_beta * B, Ap + true_beta * Bp
    den = c + x2 * (z - m * (u + x * v))
    assert abs(den) > 4
    e = (-c * k * V * (m + V) * Y + (c * V1 / 3 - x * V * v) * Yt) / den
    tA4 = pi * (Bp * V * Yt - e * (Bp * m * x2 + B * k))
    tB4 = beta4 + pi * (-Ap * V * Yt + e * (Ap * m * x2 + A * k))
    tB6 = beta6_defect + pi * (-Ap * V * Bp * k * beta4 + e * (Ap * m * a + A))
    tB4 = acb(tB4.real.intersection((k * tB6).real),
                 tB4.imag.intersection((k * tB6).imag))
    tA = 1 + a * tA4
    tB = a * tB4
    assert abs(tA) > exact(Fraction(4, 5))
    d = [tA + acb(0, sign) * tB for sign in (-1, 1)]
    assert min(abs(d[0]).lower(), abs(d[1]).lower()) > exact(Fraction(4, 5))
    numbers = [abs(tA-1), abs(tB/tA), abs(tA4), abs(tB4/tA), abs(tB6/tA),
               max((1/abs(y)).upper() for y in d), abs(1/tA), abs(true_beta), abs(beta4)]
    return [arb(n).upper() for n in numbers], (true_beta, tA, tB, tB/tA)


def upper(x):
    return nextafter(float(arb(x).upper()), inf)


def signed(z):
    z = acb(z)
    return [[nextafter(float(y.lower()), -inf), upper(y)] for y in (z.real, z.imag)]


thresholds = [97, 99, 190, 1024, 16384, 1048576]
maxima = {j: [arb(0)] * 9 for j in thresholds}
special = {97, 98, 99, 100, 190, 886, 1024, 2048, 16384, 1048576}
signed_rows = {}
j, bands = 97, 0
last_finite = 2**22
while j <= last_finite + 1:
    if j == last_finite + 1:
        last = None
    elif j <= 2048 or j in special:
        last = j
    else:
        next_split = min(k for k in special | set(thresholds) | {last_finite + 1} if k > j)
        last = min(j + max(1, j // 64) - 1, next_split-1, last_finite)
    vals, signed_values = short_coefficients(j, last)
    for threshold in thresholds:
        if j >= threshold:
            maxima[threshold] = [max(x,y) for x,y in zip(maxima[threshold], vals)]
    if j in special:
        assert last == j
        signed_rows[j] = [signed(y) for y in signed_values]
    bands += 1
    if last is None:
        break
    j = last + 1
print(json.dumps(dict(bands=bands, infinite_tail_from=last_finite+1,
                      keys=["abs_tA_minus_1","abs_tB_over_tA","n4_3_abs_tA_minus_1",
                            "n4_3_abs_tB_over_tA","n2_abs_tB_over_tA","inverse_phase",
                            "inverse_tA","abs_beta","n4_3_abs_beta"],
                      bounds={k:list(map(upper,v)) for k,v in maxima.items()},
                      signed_keys=["beta","tA","tB","tB_over_tA"],signed=signed_rows),
                 sort_keys=True, separators=(",",":"), allow_nan=False))

