"""Evaluate the etale CM component of the fixed 648-mark elliptic-unit moment."""

import hashlib
import json
from functools import lru_cache
from math import gcd, isqrt

from flint import fq_default_ctx, nmod_poly

from verify_inverse_character_robert_unit import add, cm_action, eisenstein_product, multiple, omega_point
from verify_original_225_p89_traces import mul_old, old_orbit, trace_over_fp


def conjugate(pair):
    a, b = pair
    return a-b, -b


def joint_generators(p, trace):
    omega_int = next(x for x in range(p) if (x*x+x+1) % p == 0)
    bound = 2*isqrt(p) + 3
    frobenii = [(a, b) for a in range(-bound, bound+1) for b in range(-bound, bound+1)
                if 2*a-b == trace and a*a-a*b+b*b == p and (a+omega_int*b) % p == 0]
    assert len(frobenii) == 1
    frob = frobenii[0]
    etale = conjugate(frob)
    # The conductor is the O_K-ideal (90 * bar(F)); the endomorphism F
    # acts as arithmetic Frobenius at the selected reduction.
    power = (1, 0)
    for degree in range(1, 648*(p-1)+1):
        power = eisenstein_product(power, frob)
        a, b = eisenstein_product((power[0]-1, power[1]), frob)
        if a % (90*p) == b % (90*p) == 0:
            break
    else:
        raise ArithmeticError("No common etale field found")
    assert gcd(p, degree) == 1
    cofactor = (a//(90*p), b//(90*p))
    field = fq_default_ctx(p, degree)
    omega = field(omega_int)
    for trial in range(256):
        coeffs = [int.from_bytes(hashlib.sha256(f"{p}/{trial}/{i}".encode()).digest(), "big") % p
                  for i in range(degree)]
        x = field(coeffs)
        square = x**3+225
        if not square.is_square():
            continue
        candidate = x, square.sqrt()
        assert cm_action(candidate, frob, omega) == tuple(z.frobenius() for z in candidate)
        point = cm_action(candidate, cofactor, omega)
        mark = cm_action(point, etale, omega)
        generator = multiple(point, 90)
        if (generator is None or multiple(mark, 45) is None or multiple(mark, 18) is None
                or cm_action(mark, (-30, -60), omega) is None):
            continue
        assert cm_action(generator, etale, omega) is None
        assert multiple(mark, 90) is None and multiple(generator, p) is None
        assert multiple(generator, trace % p) == tuple(z.frobenius() for z in generator)
        return field, degree, frob, omega, mark, generator
    raise ArithmeticError("No simultaneous primitive generators found")


def unramified_ring(p, field, degree):
    """Lift the finite-field power basis and its monic relation modulo p^2."""
    relation = [(-int(c)) % p for c in (field.gen()**degree).to_list()] + [1]
    modulus = nmod_poly(relation, p*p)

    class Ring:
        def __init__(self, value):
            self.poly = value if isinstance(value, nmod_poly) else nmod_poly(value, p*p)

        @classmethod
        def lift(cls, value):
            return cls([int(c) for c in value.to_list()])

        def residue(self):
            return field([int(c) % p for c in self.poly])

        def second_digit(self):
            coeffs = [int(c) for c in self.poly]
            assert all(c % p == 0 for c in coeffs)
            return field([c//p for c in coeffs])

        def __add__(self, other):
            return Ring(self.poly + (other.poly if isinstance(other, Ring) else other))

        __radd__ = __add__

        def __neg__(self):
            return Ring(-self.poly)

        def __sub__(self, other):
            return self + (-other)

        def __rsub__(self, other):
            return (-self) + other

        def __mul__(self, other):
            product = self.poly * (other.poly if isinstance(other, Ring) else other)
            return Ring(product % modulus) if product.degree() >= degree else Ring(product)

        __rmul__ = __mul__

        def __pow__(self, power):
            assert power >= 0
            return Ring(self.poly.pow_mod(power, modulus))

        def inverse(self):
            residue = self.residue()
            assert not residue.is_zero()
            guess = Ring.lift(residue.inverse())
            return guess * (2 - self*guess)

        def __truediv__(self, other):
            return self * other.inverse()

        def __eq__(self, other):
            return self.poly == (other.poly if isinstance(other, Ring) else other)

    return Ring


def division_91(point):
    """The usual unscaled division polynomial on y^2=x^3+b."""
    x, y = point
    b = 225
    two_y = 2*y
    inverse = two_y.inverse()
    seeds = {0: 0, 1: 1, 2: two_y, 3: 3*x**4 + 12*b*x,
             4: 4*y*(x**6+20*b*x**3-8*b*b)}

    @lru_cache(maxsize=None)
    def psi(n):
        if n in seeds:
            return seeds[n]
        m = n//2
        if n % 2:
            return psi(m+2)*psi(m)**3 - psi(m-1)*psi(m+1)**3
        return psi(m)*inverse*(psi(m+2)*psi(m-1)**2 - psi(m-2)*psi(m+1)**2)

    return psi(91)


def frobenius_digit(point, frob, omega, ring, p, offset=0):
    x = ring.lift(point[0])+p*offset
    y = ring.lift(point[1])
    y += (x**3+225-y*y)/(2*y)
    assert y*y == x**3+225
    lift = (x, y)
    image = cm_action(lift, frob, omega)
    assert tuple(z.residue() for z in image) == tuple(z.frobenius() for z in point)
    ratio = division_91(lift)**p / division_91(image)
    return (ratio-1).second_digit()


def evaluate(p):
    trace = trace_over_fp(p)
    assert p > 7 and gcd(p, 90*91*(91**2-1)*(91**3-1)) == 1
    assert pow(225, (p-1)//3, p) == 1 and pow(10, (p-1)//3, p) != 1
    field, degree, frob, omega, mark, generator = joint_generators(p, trace)
    ring = unramified_ring(p, field, degree)
    omega_lift = ring.lift(omega)
    omega_lift -= (omega_lift**2+omega_lift+1)/(2*omega_lift+1)
    assert omega_lift**2+omega_lift+1 == 0
    old, _ = old_orbit()
    marks = [multiple(mark, a) for a in range(90)]
    rotated = [omega_point(point, omega) for point in marks]
    points = {u: add(marks[u[0]], rotated[u[1]]) for u in old}
    kernel = [multiple(generator, i) for i in range(p)]
    unused = {(u, i) for u in old for i in range(1, p)}
    total = field(0)
    orbits = 0
    while unused:
        u, i = min(unused)
        start = (u, i)
        point = add(points[u], kernel[i])
        digit = frobenius_digit(point, frob, omega_lift, ring, p)
        if orbits < 3:
            assert digit == frobenius_digit(point, frob, omega_lift, ring, p, offset=1)
        orbits += 1
        while (u, i) in unused:
            unused.remove((u, i))
            total += i*digit
            u, i = mul_old(u, frob), (i*trace) % p
            digit = digit.frobenius()
        assert (u, i) == start
    assert orbits*degree == 648*(p-1)
    assert trace*total.frobenius() == total
    return {"p": p, "frobenius": frob, "trace": trace, "old_marks": len(old),
            "etale_nonzero_kernel": p-1, "common_unramified_degree": degree,
            "frobenius_orbits": orbits, "unscaled_weighted_digit": [int(c) for c in total.to_list()],
            "opposite_localization_is_nonzero_mod_p": not total.is_zero()}


if __name__ == "__main__":
    print(json.dumps(evaluate(31), sort_keys=True))
