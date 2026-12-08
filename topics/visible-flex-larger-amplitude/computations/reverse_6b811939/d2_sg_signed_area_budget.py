"""Exact lower bounds for the signed-area budget of the three-moment waist."""
from fractions import Fraction as F
from math import factorial

def atan_bounds(q, terms):
    total = sum(F((-1)**j, (2*j + 1)*q**(2*j + 1)) for j in range(terms))
    other = total + F((-1)**terms, (2*terms + 1)*q**(2*terms + 1))
    return min(total, other), max(total, other)

def sine_below(x, terms=4):
    assert terms % 2 == 0 and 0 < x < 1
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(terms))

def report(label, value):
    print(label, value.numerator * 10**9 // value.denominator, "in units 1e-9")

a, b = atan_bounds(5, 12)
c, d = atan_bounds(239, 4)
pl, ph = F(314159,100000), F(314160,100000)
assert pl < 16*a-4*d <= 16*b-4*c < ph
r, rate = F(11,4), F(8,25)
d = F(9,100)
E = 1 + rate**2*r**2
a2 = 77/(16*ph)*sine_below(3*pl/11) - 8/pl*(
    7*d*d/(2*r) + F(2,100)*F(8,10)**2/(4*r))
deficit = pl*a2*a2/6
lo, hi = (3*pl/8-d)/r, 8*(pl/8-d)/r
I = 4*sine_below(lo)*sine_below(hi)*(8/F(102,100)+F(102,100)/8-2)
transport = pl*(E-1)*a2*a2/(3+E)
assert a2 > F(11284,10000)
assert deficit > F(6667,10000)
assert I > 7
assert rate**2*E*I > F(127,100)
assert transport > F(648,1000)
for name, val in (("alpha2",a2), ("deficit",deficit), ("initial_I",I),
                  ("Omega_second", rate**2*E*I), ("transition_work",transport)):
    report(name,val)
