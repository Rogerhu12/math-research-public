"""Check the inverse-character elliptic-unit trace at the first admissible split primes."""

import hashlib
import json
from math import gcd, isqrt

from flint import fq_default_ctx

from verify_original_225_p89_traces import old_orbit, trace_over_fp


def eisenstein_product(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c - b*d


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    z, w = right
    if x == z:
        if y == -w:
            return None
        slope = 3*x*x/(2*y)
    else:
        slope = (y-w)/(x-z)
    out = slope*slope-x-z
    return out, slope*(x-out)-y


def multiple(point, n):
    if n < 0:
        answer = multiple(point, -n)
        return None if answer is None else (answer[0], -answer[1])
    result = None
    while n:
        if n & 1:
            result = add(result, point)
        point = add(point, point)
        n //= 2
    return result


def omega_point(point, omega):
    return None if point is None else (omega*point[0], point[1])


def cm_action(point, z, omega):
    return add(multiple(point, z[0]), multiple(omega_point(point, omega), z[1]))


def primitive_old_mark(p, trace):
    # Select the CM Frobenius via its zero tangent at this embedding.
    omega = next(x for x in range(p) if (x*x+x+1) % p == 0)
    bound = 2*isqrt(p)+3
    candidates = [(a, b) for a in range(-bound, bound+1)
                  for b in range(-bound, bound+1)
                  if a*a-a*b+b*b == p and 2*a-b == trace and (a+omega*b) % p == 0]
    assert len(candidates) == 1
    pi = candidates[0]
    power = (1, 0)
    for degree in range(1, 649):
        power = eisenstein_product(power, pi)
        if (power[0] % 90, power[1] % 90) == (1, 0):
            break
    else:
        raise AssertionError("The old Frobenius is outside the established old group")
    field = fq_default_ctx(p, degree)
    omega = field(omega)
    cofactor = ((power[0]-1)//90, power[1]//90)
    for attempt in range(256):
        coordinates = [int.from_bytes(hashlib.sha256(f"{p}/{attempt}/{i}".encode()).digest(),"big") % p
                       for i in range(degree)]
        x = field(coordinates)
        rhs = x**3 + 225
        if not rhs.is_square():
            continue
        point = (x, rhs.sqrt())
        assert (x.frobenius(), point[1].frobenius()) == cm_action(point, pi, omega)
        mark = cm_action(point, cofactor, omega)
        assert multiple(mark, 90) is None
        # The primes of O_K above 2, 3, 5 are (2), (1+2 omega), (5).
        # 90/(1+2 omega)=-30(1+2 omega).
        if (multiple(mark, 45) is not None and multiple(mark, 18) is not None
                and cm_action(mark, (-30, -60), omega) is not None):
            return field, omega, mark, degree, pi
    raise AssertionError("No primitive point found in the deterministic candidates")


def differential_polynomial(p):
    # For even j, D^j x=P(x), and D^2P=4(x^3+225)P''+6x^2P'.
    coefficients = [0, 1]
    for _ in range((p-5)//2):
        next_row = [0]*(len(coefficients)+1)
        for i, c in enumerate(coefficients):
            next_row[i+1] += (4*i*(i-1)+6*i)*c
            if i >= 2:
                next_row[i-2] += 900*i*(i-1)*c
        coefficients = [c % p for c in next_row]
    # D^(p-4)x=y P_odd(x).
    return [(2*i*coefficients[i]) % p for i in range(1, len(coefficients))]


def evaluate(p, group):
    trace = trace_over_fp(p)
    assert trace % p != 1
    field, omega, mark, degree, pi = primitive_old_mark(p, trace)
    multiples = [multiple(mark, a) for a in range(90)]
    multiples_w = [omega_point(point, omega) for point in multiples]
    terms = differential_polynomial(p)
    total = field(0)
    cubes = set()
    for a, b in group:
        x, y = add(multiples[a], multiples_w[b])
        cubes.add(tuple(int(c) for c in (x**3).to_list()))
        value = field(0)
        for coefficient in reversed(terms):
            value = value*x + coefficient
        total += y*value
    assert len(cubes) == 648
    assert total.frobenius() == total
    # Changing the primitive O/90-mark multiplies this raw sum by a sixth root.
    return {"p": p, "a_p": trace, "cm_frobenius_O_coordinates": pi,
            "old_field_degree": degree, "distinct_old_x_cubes": len(cubes),
            "sixth_power_of_inverse_trace": int((total**6).to_list()[0]),
            "inverse_trace_is_unit": not total.is_zero()}


def main():
    group, _ = old_orbit()
    # Select by splitting and tame hypotheses alone, before reading any moment.
    admissible = [p for p in range(11, 500) if p % 3 == 1
                  and all(p % k for k in range(2, isqrt(p)+1))
                  and gcd(p, 91*(91**3-1)*(91**2-1)) == 1
                  and pow(225, (p-1)//3, p) == 1
                  and pow(10, (p-1)//3, p) != 1]
    assert len(admissible) >= 2
    print(json.dumps({"curve": "y^2=x^3+225", "study_primes": [evaluate(p, group)
                      for p in admissible[:2]]}, sort_keys=True))


if __name__ == "__main__":
    main()
