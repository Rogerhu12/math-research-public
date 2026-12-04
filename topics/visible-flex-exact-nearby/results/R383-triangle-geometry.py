"""Exact rational bounds for R383; no external inputs or libraries."""
from fractions import Fraction as F


def q(value):
    return F(str(value))


def sin_lower(x):
    return x - x**3 / 6


def cos_lower(x):
    return 1 - x*x/2 + x**4/24 - x**6/720


def inverse_two_thirds_upper(x):
    """Smallest 48-bit dyadic >= x^(-2/3), for 1 <= x <= 3."""
    scale = 1 << 48
    left, right = 0, scale + 1
    while right-left > 1:
        middle = (left+right)//2
        if middle**3 * x.numerator**2 >= scale**3 * x.denominator**2:
            right = middle
        else:
            left = middle
    return F(right, scale)


def upper_micro(x):
    return -(-x.numerator*10**6 // x.denominator)


def lower_micro(x):
    return x.numerator*10**6 // x.denominator


pilo, pihi = F(333, 106), F(22, 7)
width_lower = pilo * (F(1, 3)-F(200, 3**11))
assert width_lower > q('1.0436')
assert 100*pihi/3**11 < q('.0018')

upper_sum = F(0)
for j in range(1, 101):
    y = F(j, 100)
    upper_sum += inverse_two_thirds_upper(3-3*y**3+y**6)
beta_upper = F(3, 100)*upper_sum
assert beta_upper < q('1.775')
first_lower = 2*(1-q('.0036')**2/2)/q('1.775')
support_variation_upper = -first_lower/3+(2-first_lower)/63
assert support_variation_upper < -q('.361')

p, d, beta = F(25, 18), q('.520'), q('.438')
chord_slope_lower = 1+q('.28')*d/(pihi/2-d)
support_upper = p-(p-1/chord_slope_lower)*cos_lower(d/p)
assert support_upper < q('.914')
material_grip = 2*p*sin_lower((2*d-beta)/(2*p))
material_held = 2*(p-q('.914'))*sin_lower(beta/(2*p))
assert material_grip > q('.5972')
assert material_held > q('.1491')

assert F(9, 20)**3*F(2, 3)**5 < q('.229')**3
assert q('.30')**2 > (p*p-1)*q('.229')**2

print('beta_integral_upper_micro', upper_micro(beta_upper))
print('material_support_upper_micro', upper_micro(support_upper))
print('material_grip_lower_micro', lower_micro(material_grip))
print('material_held_lower_micro', lower_micro(material_held))
for lam, alpha, grip_gate, held_gate in [
    (q('.21'), q('.535'), q('.6087'), q('.1510')),
    (q('.22'), q('.53'), q('.6197'), q('.1568')),
]:
    radius = 1+lam
    grip = 2*radius*sin_lower((q('1.0436')-alpha)/2)
    held = 2*q('1.361')*lam*sin_lower(alpha/2)
    assert grip > grip_gate and held > held_gate
    print('normal_radius', str(lam), 'grip_lower_micro', lower_micro(grip),
          'held_lower_micro', lower_micro(held))
