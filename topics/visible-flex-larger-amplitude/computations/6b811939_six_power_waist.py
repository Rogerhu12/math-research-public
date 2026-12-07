"""Directed fixed-point bounds for the six-power waist. Run with Python 3."""
from fractions import Fraction
from functools import lru_cache

S = 10**20
N = 512

def rational(p, q=1):
    return (S*p//q, -(-S*p//q))

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def neg(x):
    return (-x[1], -x[0])

def scale(x, p, q=1):
    if p < 0:
        return neg(scale(x, -p, q))
    return (p*x[0]//q, -(-p*x[1]//q))

def mul(x, y):
    products = [u*v for u in x for v in y]
    return (min(products)//S, -(-max(products)//S))

def arctan_inv_bounds(q):
    terms = [Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(20)]
    lower = sum(terms)
    upper = lower + Fraction(1, 41*q**41)
    return lower, upper

a, b = arctan_inv_bounds(5), arctan_inv_bounds(239)
pl, ph = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
pi = (S*pl.numerator//pl.denominator, -(-S*ph.numerator//ph.denominator))

def trig(x, cosine=False):
    # Taylor terms through index j=32; Taylor-Lagrange through degree
    # 64 (cos) or 65 (sin). The next power / factorial is < 1/S at |x|<=5.
    from math import factorial
    assert max(abs(x[0]), abs(x[1])) <= 5*S
    d = 64 if cosine else 65
    assert 5**(d+1)*S < factorial(d+1)
    term = rational(1) if cosine else x
    total = term
    y = neg(mul(x, x))
    for j in range(1, 33):
        n = 2*j if cosine else 2*j+1
        term = scale(mul(term, y), 1, (n-1)*n)
        total = add(total, term)
    return (total[0]-1, total[1]+1)

@lru_cache(None)
def grid_sin(k):
    k %= 4*N
    if k > 2*N:
        return neg(grid_sin(k-2*N))
    if k > N:
        return grid_sin(2*N-k)
    return trig(scale(pi, k, 2*N))

def integral_sixth(x):
    value = scale(x, 10)
    for k, p, q in [(2,15,2), (4,3,2), (6,1,6)]:
        value = add(value, scale(trig(scale(x,k)),p,q))
    return scale(value,1,32)

iw = integral_sixth(rational(72,100))
full_cut = integral_sixth(rational(75,100))
assert iw[0] > rational(46468,100000)[1]
# A = (2*pi/5)/I_w and I_w >= iw.
assert 2*pi[1]*1000 < 5*2705*iw[0]

total = rational(0)
cut_total = rational(0)
cut_sin_sum = rational(0)
cut_cos_sum = rational(0)
for j in range(N):  # left sums: sin(phi)-cos(phi) increases on this quadrant
    phase = scale(pi, j, 2*N)
    for k, p, q in [(2,3,5), (4,3,25), (6,1,75)]:
        phase = add(phase, scale(grid_sin(k*j),p,q))
    total = add(total, add(trig(phase),neg(trig(phase,True))))
    q = scale(pi,j,2*N)
    if q[1] <= 75*S//100:
        numerator = integral_sixth(q)
        # The exact integral is nonnegative, including at q=0.
        ratio = (S*max(0,numerator[0])//full_cut[1],
                 -(-S*numerator[1]//full_cut[0]))
    else:
        assert q[0] >= 75*S//100
        ratio = rational(1)
    cut_phase = add(scale(q,1,5),mul(scale(pi,2,5),ratio))
    sine, cosine = trig(cut_phase), trig(cut_phase, True)
    cut_total = add(cut_total, add(sine, neg(cosine)))
    cut_sin_sum = add(cut_sin_sum, sine)
    cut_cos_sum = add(cut_cos_sum, cosine)
gap_sum = mul(scale(pi,1,2*N), total)
assert gap_sum[0] > 0
gap_lower = scale(gap_sum,859,1000)[0]  # r0 > .859
assert gap_lower > rational(67,100)[1]
cut_lower = scale(mul(scale(pi,1,2*N),cut_total),859,1000)[0]
assert cut_lower > rational(71,100)[1]

curvature = Fraction(2905,859)
length = Fraction(859,1000)*Fraction(88,100)
schur = scale(trig(rational((curvature*length).numerator,
                            2*(curvature*length).denominator)),
              2*curvature.denominator,curvature.numerator)
assert schur[0] > rational(565,1000)[1]
print("scale",S,"subintervals",N)
print("integral_0_to_.72_lower_scaled",iw[0])
print("uncut_semiaxis_gap_lower_scaled",gap_lower)
print("truncated_semiaxis_gap_lower_scaled",cut_lower)
print("one_.88_waist_chord_lower_scaled",schur[0])

a_lower = scale(mul(scale(pi,1,2*N),cut_sin_sum),859,1000)[0]
b_upper = scale(mul(scale(pi,1,2*N),cut_cos_sum),8591,10000)[1]
assert a_lower > rational(1151,1000)[1]
assert b_upper < rational(44,100)[0]
assert 5*b_upper < 2*a_lower
print("truncated_long_semiaxis_lower_scaled", a_lower)
print("truncated_short_semiaxis_upper_scaled", b_upper)
