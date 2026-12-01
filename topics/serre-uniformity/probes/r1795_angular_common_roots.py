"""Public Actions probe of the R1795 three angular conditions, with a direct check.

The default run uses five specified primes. The direct implementation evaluates
R1795 (6) at every residue for p=47 and compares each individual K_2k.
"""
import argparse
import json


POINTS = {19: 8, 43: 80, 67: 440, 163: 53360}
DEFAULT_PRIMES = (47, 59, 71, 83, 107)


def product(a, b, size, p):
    """Multiply modulo (p,t**size) using carry-free integer packing."""
    a, b = a[:size], b[:size]
    if not a or not b:
        return [0] * size
    bound = min(len(a), len(b)) * (p - 1) ** 2
    width = max(1, (bound.bit_length() + 7) // 8)

    def pack(coeffs):
        return int.from_bytes(b"".join(c.to_bytes(width, "little") for c in coeffs),
                              "little")

    count = len(a) + len(b) - 1
    raw = (pack(a) * pack(b)).to_bytes(count * width, "little")
    n = min(size, count)
    return [int.from_bytes(raw[i*width:(i+1)*width], "little") % p
            for i in range(n)] + [0] * (size - n)


def reciprocal(f, size, p):
    """f(0)=1. Newton lifting is over the truncated finite field ring."""
    g = [1]
    while len(g) < size:
        n = min(2 * len(g), size)
        fg = product(f[:n], g, n, p)
        corr = [(-v) % p for v in fg]
        corr[0] = (corr[0] + 2) % p
        g = product(g, corr, n, p)
    return g


def coefficients(p):
    m = (p*p - 1) // 6
    central, scale = 1, 1
    inv_neg_four = -pow(4, -1, p) % p
    result = []
    for i in range(m):
        if i:
            central = (central * (4*i - 2)) // i
            scale = scale * inv_neg_four % p
        den = 6*i + 1
        num = central
        if den % p == 0:
            assert den < p*p and num % p == 0
            num //= p
            den //= p
        result.append((num % p) * scale * pow(den, -1, p) % p)
    return result


def eval_poly(coeffs, x, p):
    value = 0
    for c in reversed(coeffs):
        value = (value*x + c) % p
    return value


def angular_rows(f, p):
    m = len(f)
    invf = reciprocal(f, m, p)
    g2 = product(invf, invf, m, p)
    g3 = product(g2, invf, m, p)
    g5 = product(g3, g2, m, p)
    log_deriv = product([(i*f[i]) % p for i in range(1, p)],
                        invf, p-1, p)
    logf = [0] + [log_deriv[i-1] * pow(i, -1, p) % p for i in range(1, p)]
    rows = [[0] * 3 for _ in range(p)]
    for k, high in enumerate((invf, g3, g5), start=1):
        limit = (k*p-1) // 3
        low = logf[:limit+1]
        den_inv = pow(2*k-1, -1, p)
        high_at_torsion = eval_poly(high, p-1, p)
        low_at_torsion = eval_poly(low, p-1, p)
        for a in range(1, p):
            x = pow(a, -3, p)
            delta_hi = eval_poly(high, x, p) - high_at_torsion
            delta_lo = eval_poly(low, x, p) - low_at_torsion
            b_k = 2 * (delta_hi*den_inv + delta_lo) % p
            rows[a][k-1] = -pow(a, k, p) * b_k % p
    return rows


def direct_rows(f, p):
    """Use Z(z)=z^2 h(z^6), computed by inverse composition, then (1795.6)."""
    m = len(f)
    f2 = product(f, f, m, p)
    invf2 = reciprocal(f2, m, p)
    f6 = product(product(f2, f2, m, p), f2, m, p)
    w = [0] + f6[:-1]  # u F(u)^6
    # h(w)=F(u)^(-2). w has leading coefficient 1 in degree 1.
    residual = invf2[:]
    wpow = [1] + [0] * (m-1)
    h = []
    for i in range(m):
        hi = residual[i]
        h.append(hi)
        if hi:
            for v in range(i, m):
                residual[v] = (residual[v] - hi*wpow[v]) % p
        if i+1 < m:
            wpow = product(wpow, w, m, p)
    assert not any(residual)
    derivative_factor = [(2+6*i)*hi % p for i, hi in enumerate(h)]
    e = p*p-1
    max_t = (e+6)//2
    polys = [[0] * (max_t+1) for _ in range(3)]
    power = [1] + [0] * (m-1)  # h^(t-1)
    for t in range(1, max_t+1):
        next_power = product(power, h, m, p)
        for k in range(1, 4):
            n, j = e+2*k, 2*k
            coeff = 0
            if k < t <= n//2 and (2*t-j) % 6 == 0:
                d = (n-2*t)//6
                conv = sum(power[i]*derivative_factor[d-i] for i in range(d+1))
                coeff -= conv * pow(n, -1, p)
            if t < k*p and (2*t-j*p) % 6 == 0:
                d = (j*p-2*t)//6
                assert t % p != 0
                coeff += next_power[d] * pow(t, -1, p)
            if coeff:
                pol = polys[k-1]
                pol[t] = (pol[t] + coeff) % p
                pol[k] = (pol[k] - (-1)**(k+t)*coeff) % p
        power = next_power
    return [[eval_poly(pol, a, p) for pol in polys] for a in range(p)]


def add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u:
        if (y+v) % p == 0:
            return None
        slope = 3*x*x * pow(2*y, -1, p) % p
    else:
        slope = (v-y)*pow(u-x, -1, p) % p
    xx = (slope*slope-x-u) % p
    return (xx, (slope*(x-xx)-y) % p)


def order_at_x(a, p):
    # The x-coordinate is on E over Fp or on its quadratic twist after x'=-x.
    rhs = (a**3+1) % p
    twist = rhs != 0 and pow(rhs, (p-1)//2, p) != 1
    xx, yy2 = ((-a) % p, (-rhs) % p) if twist else (a, rhs)
    yy = pow(yy2, (p+1)//4, p)
    assert yy*yy % p == yy2
    P = (xx, yy)
    Q = None
    for n in range(1, p+2):
        Q = add(Q, P, p)
        if Q is None:
            assert (p+1) % n == 0
            return {"x": a, "order": n, "quadratic_twist": twist}
    raise ValueError("supersingular point order check failed")


def qfermat(a, p):
    return ((pow(a, p-1, p*p)-1)//p) % p


def run(p, direct):
    if p <= 37 or p % 12 != 11 or any(p % d == 0 for d in range(2, int(p**0.5)+1)):
        raise ValueError("requires prime p>37 congruent to 11 mod 12")
    f = coefficients(p)
    rows = angular_rows(f, p)
    if direct:
        direct_result = direct_rows(f, p)
        for a in range(p):
            if rows[a] != direct_result[a]:
                raise AssertionError((p, a, rows[a], direct_result[a]))
    for a in (2, p-1):
        # For the second check, -1 (integer), not its positive residue representative.
        qa = qfermat(2 if a == 2 else -1, p)
        assert all((rows[a][k-1]+pow(a,k,p)*qa) % p == 0 for k in range(1,4))

    def geometric(a):
        k2, k4, k6 = rows[a]
        return [(k4-a*k2) % p, (k6-a*a*k2) % p]

    roots = [a for a in range(p) if geometric(a) == [0,0]]
    assert {0, 2, p-1}.issubset(roots)
    common = [order_at_x(a,p) for a in roots]
    fixed = {}
    for d, original in POINTS.items():
        a = original % p
        inert = (d % p != 0 and pow((-d) % p,(p-1)//2,p) == p-1)
        original_rows = None
        if a != 0:
            qa = qfermat(original, p)
            original_rows = [(rows[a][k-1]+pow(a,k,p)*qa) % p for k in range(1,4)]
        fixed[d] = {"x": a, "K": rows[a], "geometric": geometric(a),
                    "three_rows_with_integer_Fermat": original_rows,
                    "inert_in_K_d": inert}
    print(json.dumps({"p": p, "M": len(f), "direct_R1795_all_field": direct,
                      "common_roots": common, "fixed": fixed}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", default=list(DEFAULT_PRIMES))
    parser.add_argument("--direct-primes", type=int, nargs="*", default=[47])
    args = parser.parse_args()
    for prime in args.primes:
        run(prime, prime in args.direct_primes)
