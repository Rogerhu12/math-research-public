"""Check the two conductor-90 traces for E_225 at the single inert prime 89."""

import hashlib
import json
import math
import os


P = 89
C = 225
CONDUCTOR = 90

# Both chains avoid a zero denominator modulo 89 at every point of order 90.
COMMON_CHAIN = [(1, 1), (2, 2), (4, 4), (8, 8), (16, 16), (32, 32)]
CHAIN_91 = COMMON_CHAIN + [(64, 16), (80, 8), (88, 1), (89, 2)]
CHAIN_181 = COMMON_CHAIN + [(64, 64), (128, 32), (160, 16),
                            (176, 1), (177, 4)]


class Modulus:
    """Pairs give a+b*omega, with omega^2+omega+1=0."""

    def __init__(self, exponent):
        self.m = P**exponent
        self.exponent = exponent
        self.zero = (0, 0)
        self.one = (1, 0)

    def pair(self, a, b=0):
        return a % self.m, b % self.m

    def add(self, v, w):
        return self.pair(v[0] + w[0], v[1] + w[1])

    def scale(self, v, n):
        return self.pair(n * v[0], n * v[1])

    def sub(self, v, w):
        return self.pair(v[0] - w[0], v[1] - w[1])

    def mul(self, v, w):
        a, b = v
        x, y = w
        return self.pair(a*x - b*y, a*y + b*x - b*y)

    def inv(self, v):
        a, b = v
        norm = a*a - a*b + b*b
        return self.scale(self.pair(a-b, -b), pow(norm, -1, self.m))

    def div_int(self, v, n):
        return self.scale(v, pow(n, -1, self.m))

    def valuation(self, v):
        depth = 0
        while depth < self.exponent and all(x % P**(depth+1) == 0 for x in v):
            depth += 1
        return depth


def rhs(r, x):
    return r.add(r.mul(x, r.mul(x, x)), r.pair(C))


def point_sum(r, a, b, require_slope=False):
    """Affine short Weierstrass addition, also returning its chord slope."""
    if a is None or b is None:
        assert not require_slope
        return (b if a is None else a), None
    x, y = a
    u, v = b
    if x == u:
        if r.add(y, v) == r.zero:
            assert not require_slope
            return None, None
        assert a == b
        slope = r.mul(r.scale(r.mul(x, x), 3), r.inv(r.scale(y, 2)))
    else:
        slope = r.mul(r.sub(v, y), r.inv(r.sub(u, x)))
    x3 = r.sub(r.sub(r.mul(slope, slope), x), u)
    y3 = r.sub(r.mul(slope, r.sub(x, x3)), y)
    return (x3, y3), slope


def multiple(r, a, n):
    out = None
    while n:
        if n & 1:
            out, _ = point_sum(r, out, a)
        n //= 2
        if n:
            a, _ = point_sum(r, a, a)
    return out


def omega(r, point):
    if point is None:
        return None
    x, y = point
    return r.mul((0, 1), x), y


def marked_reduction():
    r = Modulus(1)
    roots = {}
    for i in range(P):
        for j in range(P):
            y = (i, j)
            roots.setdefault(r.mul(y, y), y)
    for i in range(P):
        for j in range(P):
            x = (i, j)
            y = roots.get(rhs(r, x))
            if y is None or y == r.zero:
                continue
            a = (x, y)
            if multiple(r, a, 90) is not None:
                continue
            if multiple(r, a, 45) is None or multiple(r, a, 18) is None:
                continue
            b = multiple(r, a, 30)
            delta_b, _ = point_sum(r, b, multiple(r, omega(r, b), 2))
            if delta_b is not None:
                return a
    raise ValueError("No primitive conductor-90 marking found")


def chain_value(r, point, chain):
    nodes = {1: (point, r.zero)}
    for i, j in chain:
        a, za = nodes[i]
        b, zb = nodes[j]
        c, slope = point_sum(r, a, b, require_slope=True)
        # zeta((i+j)z)-(i+j)zeta(z) is the sum of the two old values and slope.
        nodes[i+j] = c, r.add(r.add(za, zb), slope)
    return nodes[sum(chain[-1])]


def curve_lift_y(r, x, y):
    for _ in range(r.exponent):
        residual = r.sub(r.mul(y, y), rhs(r, x))
        y = r.sub(y, r.mul(residual, r.inv(r.scale(y, 2))))
    assert r.mul(y, y) == rhs(r, x)
    return y


def lift_mark(r, reduction):
    x, y = reduction
    y = curve_lift_y(r, x, y)
    for _ in range(r.exponent):
        point_91, _ = chain_value(r, (x, y), CHAIN_91)
        # In this etale x-chart the derivative of x([91]Q)-x(Q) is 90 mod p.
        x = r.sub(x, r.div_int(r.sub(point_91[0], x), 90))
        y = curve_lift_y(r, x, y)
    point = (x, y)
    assert chain_value(r, point, CHAIN_91)[0] == point
    assert all(v % P == a for xy, ab in zip(point, reduction)
               for v, a in zip(xy, ab))
    return point


def trace_over_fp(prime):
    roots = [0] * prime
    for y in range(prime):
        roots[y*y % prime] += 1
    return prime - sum(roots[(x**3 + C) % prime] for x in range(prime))


def mul_old(v, w):
    a, b = v
    x, y = w
    return (a*x-b*y) % CONDUCTOR, (a*y+b*x-b*y) % CONDUCTOR


def old_orbit():
    """Use actual Frobenius pairs, then certify that they exhaust ker eta."""
    group = {(1, 0)}
    record = []
    for prime in (7, 13, 19):
        tr = trace_over_fp(prime)
        bound = 2 * math.isqrt(prime) + 3
        pair = [(a, b) for a in range(-bound, bound+1)
                for b in range(-bound, bound+1)
                if a*a-a*b+b*b == prime and 2*a-b == tr]
        assert len(pair) == 2
        for generator in pair:
            for start in tuple(group):
                item = mul_old(start, generator)
                while item not in group:
                    group.add(item)
                    item = mul_old(item, generator)
        record.append({"prime": prime, "arithmetic_trace": tr,
                       "eisenstein_generators": pair, "size": len(group)})
    all_units = {(a, b) for a in range(CONDUCTOR) for b in range(CONDUCTOR)
                 if math.gcd(a*a-a*b+b*b, CONDUCTOR) == 1}
    mu6 = {(1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1)}
    cosets = [{mul_old(x, u) for x in group} for u in mu6]
    assert len(group) == 648 and len(all_units) == 6*648
    assert set.union(*cosets) == all_units and sum(map(len, cosets)) == len(all_units)
    return sorted(group), record


def poly_derivative(poly):
    """D=2y d/dx + 3x^2 d/dy - x d/dZ, reduced by y^2=x^3+C."""
    out = {}

    def term(i, j, k, value):
        if value:
            out[i, j, k] = out.get((i, j, k), 0) + value

    for (i, j, k), coefficient in poly.items():
        if j == 0 and i:
            term(i-1, 1, k, 2*i*coefficient)
        if j == 1:
            term(i+2, 0, k, (2*i+3)*coefficient)
            if i:
                term(i-1, 0, k, 2*i*C*coefficient)
        if k:
            term(i+1, j, k-1, -k*coefficient)
    return {m: c for m, c in out.items() if c}


def derivative_polynomials():
    w_poly = {(1, 0, 0): 1}
    v_poly = {(0, 0, 2): 1, (1, 0, 0): -1}
    for _ in range(P-2):
        w_poly = poly_derivative(w_poly)
    for _ in range(P):
        v_poly = poly_derivative(v_poly)
    return w_poly, v_poly


def polynomial_at(r, poly, x_powers, y, z):
    z_powers = [r.one, z, r.mul(z, z)]
    out = r.zero
    for (i, j, k), coefficient in poly.items():
        value = r.mul(x_powers[i], z_powers[k])
        if j:
            value = r.mul(value, y)
        out = r.add(out, r.scale(value, coefficient % r.m))
    return out


def convolution(a, b, size, modulus):
    out = [0] * size
    for i, x in enumerate(a):
        for j, y in enumerate(b[:size-i]):
            out[i+j] = (out[i+j] + x*y) % modulus
    return out


def inverse_series(a, modulus):
    assert a[0] == 1
    out = [1]
    for i in range(1, len(a)):
        out.append(-sum(a[j]*out[i-j] for j in range(1, i+1)) % modulus)
    return out


def series_power(a, n, size, modulus):
    answer = [1]
    while n:
        if n & 1:
            answer = convolution(answer, a, size, modulus)
        n //= 2
        if n:
            a = convolution(a, a, size, modulus)
    return answer


def trace_calculation(exponent, reduction, group, polynomials):
    # The full D^p expression is divided by p!, so work one digit deeper.
    r = Modulus(exponent+1)
    target = Modulus(exponent)
    point = lift_mark(r, reduction)
    multiples = [None]
    for _ in range(1, CONDUCTOR):
        multiples.append(point_sum(r, multiples[-1], point)[0])
    omega_multiples = [omega(r, a) for a in multiples]

    k = (P+1)//6
    z_traces = [r.zero] * (k+1)
    h_traces = [r.zero] * k
    xy_traces = [r.zero] * k
    d_w = d_v = r.zero
    w_poly, v_poly = polynomials
    max_x = max(i for poly in polynomials for i, _, _ in poly)
    coords = []
    residues = set()
    for a, b in group:
        mark, _ = point_sum(r, multiples[a], omega_multiples[b])
        x, y = mark
        assert r.mul(y, y) == rhs(r, x)
        z91, s91 = chain_value(r, mark, CHAIN_91)
        z181, s181 = chain_value(r, mark, CHAIN_181)
        assert z91 == z181 == mark
        z = r.div_int(r.scale(s91, -1), 90)
        assert z == r.div_int(r.scale(s181, -1), 180)
        xp = [r.one]
        for _ in range(max_x):
            xp.append(r.mul(xp[-1], x))
        s = xp[3]
        h = r.mul(xp[2], y)
        xy = r.mul(x, y)
        residues.add((s[0] % P, s[1] % P))
        coords.append([a, b, [*x], [*y], [*z]])
        d_w = r.add(d_w, polynomial_at(r, w_poly, xp, y, z))
        d_v = r.add(d_v, polynomial_at(r, v_poly, xp, y, z))
        power = r.one
        for j in range(k+1):
            z_traces[j] = r.add(z_traces[j], r.mul(z, power))
            if j < k:
                h_traces[j] = r.add(h_traces[j], r.mul(h, power))
                xy_traces[j] = r.add(xy_traces[j], r.mul(xy, power))
            power = r.mul(power, s)
    assert len(residues) == len(coords) == 648 and z_traces[0] == r.zero

    # D=(1+C t)^(-1/2), V=sum d_i t^i/(6i+1), U=-sum d_i t^i/(6i-1).
    # The t*D*U*H term in V_1 never uses the nonintegral coefficient U_k.
    size = k+1
    ds = [1]
    for i in range(1, size):
        ds.append(ds[-1]*(1-2*i)*C*pow(2*i, -1, r.m) % r.m)
    vs = [value*pow(6*i+1, -1, r.m) % r.m for i, value in enumerate(ds)]
    us = [-value*pow(6*i-1, -1, r.m) % r.m for i, value in enumerate(ds[:k])]
    vi = inverse_series(vs, r.m)
    p1 = series_power(vi, P+1, size, r.m)
    p2 = convolution(convolution(ds, us, size, r.m), p1, size, r.m)
    p3 = convolution(ds, series_power(vi, P, size, r.m), size, r.m)
    residual = raw = r.zero
    for j in range(k+1):
        residual = r.add(residual, r.scale(z_traces[j], p1[k-j]))
        if j < k:
            residual = r.add(residual, r.scale(h_traces[j], p2[k-j-1]))
            raw = r.sub(raw, r.scale(xy_traces[j], p3[k-j-1]))

    residual = target.pair(*residual)
    raw = target.pair(*raw)
    assert all(coefficient % P == 0 for coefficient in d_v)
    d_v_div_p = target.pair(*(coefficient//P for coefficient in d_v))
    derivative_r = target.div_int(d_v_div_p, -2*(math.factorial(P)//P))
    derivative_w = target.div_int(target.pair(*d_w), -math.factorial(P-1))
    assert derivative_r == residual and derivative_w == raw

    a_p = math.comb((P-1)//2, k)*C**k
    # u=-a_p/(p+1); V_{p,1}=-(p/u)*residual.
    v1 = target.div_int(target.scale(residual, P*(P+1)), a_p)
    digest = hashlib.sha256(json.dumps(coords, separators=(",", ":")).encode()).hexdigest()
    return {
        "exponent": exponent, "modulus": target.m, "guard_modulus": r.m,
        "torsion_lift_mod_guard": point, "distinct_x_cubes": len(residues),
        "sorted_a_b_x_y_z_guard_sha256": digest, "sum_Z_mod_guard": z_traces[0],
        "R_coefficient": residual, "R_independent_derivative": derivative_r,
        "V_89_1": v1, "v89_V_89_1_truncated": target.valuation(v1),
        "raw_W1_coefficient": raw, "raw_W1_independent_derivative": derivative_w,
        "v89_raw_W1_truncated": target.valuation(raw),
    }


def main():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Run this arithmetic verification in GitHub Actions.")
    group, old_record = old_orbit()
    reduction = marked_reduction()
    polynomials = derivative_polynomials()
    runs = [trace_calculation(e, reduction, group, polynomials) for e in (3, 4)]
    for name in ("R_coefficient", "V_89_1", "raw_W1_coefficient"):
        assert all(b % (P**3) == a for a, b in zip(runs[0][name], runs[1][name]))
    print(json.dumps({
        "prime": P, "curve_coefficient": C, "omega_relation": "omega^2+omega+1=0",
        "primitive_mark_mod_89": reduction, "old_Frobenius_generation": old_record,
        "traces": runs,
        "checks": "90-mark; both zeta chains; 648 distinct x-cubes; direct D-polynomial; precision reduction",
    }, indent=2))


if __name__ == "__main__":
    main()
