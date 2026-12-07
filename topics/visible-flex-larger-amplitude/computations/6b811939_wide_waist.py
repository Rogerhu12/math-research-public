"""Directed 512-cell waist bounds for three wider R1384 cutoffs. Python 3."""
from math import isqrt
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).with_name("6b811939_six_power_waist.py")))
S, N, pi = (base[name] for name in ("S", "N", "pi"))
rational, add, neg, scale, mul, trig = (base[name] for name in
    ("rational", "add", "neg", "scale", "mul", "trig"))


def integral(q):
    # sin(6q) by doubling: every Taylor argument remains below 5, even at 1.02.
    value = scale(q, 10)
    for k, numerator, denominator in ((2, 15, 2), (4, 3, 2)):
        value = add(value, scale(trig(scale(q, k)), numerator, denominator))
    p = scale(q, 3)
    value = add(value, scale(mul(trig(p), trig(p, True)), 1, 3))
    return scale(value, 1, 32)


def radius_bounds(B, ql, delta):
    end = rational(B, 100)
    norm = integral(end)
    a_sum = b_sum = rational(0)
    for j in range(N):
        q = scale(pi, j, 2*N)
        if q[1] <= end[0]:
            iv = integral(q)
            F = (S*max(0, iv[0])//norm[1], -(-S*iv[1]//norm[0]))
        else:
            assert q[0] >= end[1]
            F = rational(1)
        phase = add(scale(q, 1, 5), mul(scale(pi, 2, 5), F))
        a_sum = add(a_sum, trig(phase))
        b_sum = add(b_sum, trig(phase, True))
    dq = scale(pi, 1, 2*N)
    a = scale(mul(dq, a_sum), 859, 1000)[0]
    b = scale(mul(dq, b_sum), 8591, 10000)[1]
    # Integrate long-tip turning bound |phi'|/r0 < C=3.382.
    length_hi = rational(8591*ql, 10000*100)
    length_lo = rational(859*ql, 1000*100)
    c = rational(3382, 1000)
    loss = scale(add(rational(1), neg(trig(mul(c, length_hi), True))), 1000, 3382)[1]
    y = scale(trig(mul(c, length_lo)), 1000, 3382)[0]
    assert a-loss > 0 and y > 0
    rl = isqrt((a-loss)**2+y*y)
    # A true circular sector at the short tip; 2(1-cos t) <= t^2.
    dr = rational(8591*delta, 10000*100)[1]
    rs = 1+isqrt(b*b+dr*dr)
    half = scale(pi, 1, 2)
    # h=pi/2-(ql+delta)/100.  Window half-clearance = (pi-2B-h)/2.
    margin = scale(add(add(half, rational(ql+delta, 100)), neg(scale(end, 2))), 1, 2)[0]
    assert margin > S//100 and rl-rs > rational(2*10, 36)[1]
    print("B q_long short_offset hundredths", B, ql, delta,
          "a_lo b_hi radius1_lo radius2_hi gap_lo window_half_clearance_lo",
          a, b, rl, rs, rl-rs, margin)
    return rl-rs


for row in ((90, 12, 14), (96, 17, 21), (102, 22, 27)):
    last_gap = radius_bounds(*row)

# Independent smooth turn-speed controls on the fixed hard metric:
# arbitrary quadrant-mean-zero e supported in [0,.72], |e| <= .05.
Cw = rational(3441, 1000)
assert scale(rational(2955, 1000), 1000, 859)[1] < Cw[0]
assert scale(trig(rational(72, 100), True), 1)[0] > rational(74, 100)[1]
assert (4*74**6)*20 > 5*100**6   # .8 cos(.72)^6 > .05
d = add(rational(1000, 3441), neg(rational(301, 50000)))
assert d[0] > rational(5, 18)[1]
arc = rational(859*88, 100000)
schur = scale(trig(scale(mul(Cw, arc), 1, 2)), 2000, 3441)
after_drift = add(schur, neg(rational(36, 25000)))
assert after_drift[0] > rational(5, 9)[1]
two_mark_loss = rational(8591*72**2, 10000*20*100**2*2)[1]
assert last_gap-two_mark_loss > rational(5, 9)[1]
print("variable_waist_scale d_lo chord_after_drift_lo two_mark_loss_hi gap_lo",
      S, d[0], after_drift[0], two_mark_loss, last_gap-two_mark_loss)
