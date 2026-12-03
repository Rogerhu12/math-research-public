"""Exact scalar comparisons for R345; no original field is recomputed."""
from fractions import Fraction as F
from math import isqrt
import json

def q(x):
    return F(str(x))

def sqrt_bounds(x):
    scale = 10**15
    lo = isqrt(x.numerator * scale**2 // x.denominator)
    return F(lo, scale), F(lo + 1, scale)

def exp_upper(x, terms=64):
    assert 0 <= x < terms + 2
    total = term = F(1)
    for n in range(1, terms + 1):
        term *= x / n
        total += term
    following = term * x / (terms + 1)
    return total + following / (1 - x / (terms + 2))

pi_u = F(22, 7)
rt2 = sqrt_bounds(F(2))[1]
t, tau, c = q('.005'), q('.000011'), q('.2333968743003')
rt, rtau = sqrt_bounds(t)[1], sqrt_bounds(tau)[1]
qmin = sqrt_bounds(q('49.16'))[0]
q_tau = sqrt_bounds(q('49.16') * tau)[0]
ex = exp_upper(q('.85'))
A, B, F0, F1 = map(q, ['.000007141', '.000000003424', '.0000000485', '.0000187'])
I0 = 2 * q('.724') * rt * ex / qmin
Is = q('.724') * t * ex / qmin
source = q('1.724') * rt * F0 + q('1.724') * Is * (170 * F0 + 30 * F1)
raw_source = rt * F0 + q('1.724') * t * ex / qmin * (170 * F0 + 30 * F1)
bracket = A / q_tau + 340 * A * rtau / qmin + q('1.30') * tau * 7
H = A + q('.724') * ex * bracket + q('1.695') * B + source
even = ex * bracket + ex * B + raw_source
rate = q('1.18') + c * (q('.423') / 2 + q('.800') + pi_u / 2 * rt2 * q('.509') + rt2 * q('3.844') + 19 * q('.019'))
checks = {
    'joint_shell_rate': 2 * (1 + 3 * q('3.12')**2) + rt2 * q('6.181') * (pi_u / 4 * 2 * q('3.12') + 7) < 170,
    'shell_kernel': I0 < q('.03417'),
    'source_fee': source < q('.0000013'),
    'released_q': q_tau > q('.023254'),
    'mean_short_interval': q('1.141') * exp_upper(2 * (1 + q('3.12')**2) * tau) < q('1.15'),
    'optical_slope_fee': q('1.12') * q('1.15') * exp_upper(4 * q('3.12')**2 * tau) < q('1.30'),
    'released_shell': H < q('.000701'),
    'released_even': even < q('.0010'),
    'strict_reverse': q('1.164') * exp_upper(rate) < 25,
    'whole_negative': 25 * (q('.000701') + q('1.44') * sqrt_bounds(c)[1] * F0) < q('.019'),
    'waist_cosine': q('1.04')**2 * (pi_u / 2)**2 * q('.0191')**2 / 2 < q('.0005'),
}
assert all(checks.values()), checks
print(json.dumps(checks, sort_keys=True, separators=(',', ':')))
