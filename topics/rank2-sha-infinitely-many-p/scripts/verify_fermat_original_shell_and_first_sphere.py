"""Compare the original integral zonal shell and first-sphere formula (4).

Run only on the public repository Actions runner. No external packages.
"""

from collections import Counter, defaultdict
from functools import cache
from math import comb, isqrt
import json


def full_shell(p, q):
    """R4191: all signed raw quaternions; evaluate the full Legendre polynomial."""
    degree = p - 1
    total_norm = q * p**2
    modulus = p**3
    # N(u+v*w)=(u-v/2)^2+3v^2/4 also bounds |u| by sqrt(4H/3).
    radius = isqrt(4 * total_norm // 3)
    by_norm = defaultdict(list)
    for u in range(-radius, radius + 1):
        for v in range(-radius, radius + 1):
            norm = u*u - u*v + v*v
            if norm <= total_norm:
                by_norm[norm].append((u, v))

    roots = [r for r in range(q) if (r*r + r + 1) % q == 0]
    assert len(roots) == 2
    cubes = {pow(t, 3, q) for t in range(1, q)}
    # Identify the actual kernel by multiplying the split matrix by a vector.
    line_color = {}
    for r1 in range(q):
        for r2 in range(q):
            if not (r1 or r2):
                continue
            x, y = -r2 % q, r1
            if not (x and y):
                weight = 0
            else:
                weight = 2 if x * pow(y, -1, q) % q in cubes else -1
            line_color[r1, r2] = (x, y, weight)

    homogeneous = [
        (-1)**i * comb(degree, i) * comb(degree+i, i)
        * pow(total_norm, degree-i, modulus) % modulus
        for i in range(degree+1)
    ]
    signed = Counter()
    counts = Counter()
    masses = Counter()
    for na, a_list in by_norm.items():
        nb = total_norm - na
        b_list = by_norm.get(nb, ())
        if not b_list:
            continue
        power = sum(c * pow(na, i, modulus) for i, c in enumerate(homogeneous)) % modulus
        old = 2 if na % 9 == 0 or nb % 9 == 0 else -1
        for a0, a1 in a_list:
            A = (a0 + roots[0]*a1) % q
            Abar = (a0 + roots[1]*a1) % q
            for b0, b1 in b_list:
                B = (b0 + roots[0]*b1) % q
                Bbar = (b0 + roots[1]*b1) % q
                row = (A, B) if A or B else (-Bbar % q, Abar)
                x, y, color = line_color[row]
                assert (A*x + B*y) % q == (-Bbar*x + Abar*y) % q == 0
                primitive = any(c % p for c in (a0, a1, b0, b1))
                counts["total"] += 1
                counts["imprimitive"] += int(not primitive)
                counts["horizontal"] += int(color == 0)
                masses[primitive] += color*old
                signed[primitive] += color*old*power

    assert counts["total"] == 12*(q+1)*(p*p+p+1)
    assert counts["imprimitive"] == 12*(q+1)
    assert counts["horizontal"] == 24*(p*p+p+1)
    assert masses[True] == masses[False] == 0
    # original H = q^-degree times raw homogeneous polynomial / (4*36).
    h = sum(signed.values()) * pow(144 * pow(q, degree, modulus), -1, modulus) % modulus
    assert h % (p*p) == 0 and signed[False] % modulus == 0
    return h // (p*p), dict(counts)


# First-sphere implementation. Integers are coordinates in 1,w, w^2=-1-w.
def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def neg(a):
    return (-a[0], -a[1])


def sub(a, b):
    return add(a, neg(b))


def times(k, a):
    return (k*a[0], k*a[1])


def mul(a, b):
    x, y = a
    u, v = b
    return (x*u-y*v, x*v+y*u-y*v)


def bar(a):
    return (a[0]-a[1], -a[1])


def norm(a):
    return mul(a, bar(a))[0]


def red(a, m):
    return (a[0] % m, a[1] % m)


def divide(a, b, m):
    return red(times(pow(norm(b), -1, m), mul(a, bar(b))), m)


def power(a, n, m):
    z = (1, 0)
    while n:
        if n % 2:
            z = red(mul(z, a), m)
        a = red(mul(a, a), m)
        n //= 2
    return z


def compose(h, g):
    a, b = h
    c, d = g
    return (sub(mul(a, c), mul(b, bar(d))), add(mul(a, d), mul(b, bar(c))))


@cache
def exact_norm(n):
    # Solve the discriminant equation, independently of the full lattice box.
    result = set()
    radius = isqrt(4*n // 3)
    for y in range(-radius, radius+1):
        disc = 4*n - 3*y*y
        root = isqrt(disc)
        if root*root != disc:
            continue
        for s in {root, -root}:
            if (s+y) % 2 == 0:
                result.add(((s+y)//2, y))
    return sorted(result)


@cache
def first_reps(n):
    units = exact_norm(1)
    reps = set()
    for A in range(n+1):
        for a in exact_norm(A):
            for b in exact_norm(n-A):
                forbit = [(mul(u, a), mul(u, b)) for u in units]
                forbit += [(mul(u, neg(bar(b))), mul(u, bar(a))) for u in units]
                assert len(set(forbit)) == 12
                reps.add(min(forbit))
    assert len(reps) == n+1
    return sorted(reps)


def old_gram_twice(h):
    # Here all assembled inputs have norm 1 mod 3. Detect the normalizer
    # modulo 3O directly in the quaternion, without reduced norm shapes.
    a, b = h
    assert (norm(a)+norm(b)) % 3 == 1
    return 2 if (0, 0) in (red(a, 3), red(b, 3)) else -1


def conductor_weight_twice(g, q):
    # Real marked cubic orbit (R4191's fixed first-coefficient computation).
    # Independently use the proven shape list, without a split kernel lookup.
    shape = tuple(sorted(map(norm, g)))
    if shape[0] == 0:
        return 0
    weights = {
        19: {(3, 16): 2, (7, 12): -1},
        37: {(1, 36): 2, (12, 25): 2, (9, 28): -1, (16, 21): -1},
    }
    return weights[q][shape]


def first_sphere(p, q):
    fixed_logs = {19: {2: -40, 3: 9, 7: 7},
                  37: {2: 72, 3: 117, 5: -50, 7: -35}}
    def fq(n):
        return (pow(n, p-1, p*p) - 1) // p
    constant = -sum(c*fq(n) for n, c in fixed_logs[q].items()) * pow(q, -1, p) % p
    sphere = first_reps(p)
    labels = {h: divide(h[1], h[0], p) for h in sphere}
    assert len(set(labels.values())) == p+1
    correction = (0, 0)
    count_g = Counter()
    inv2 = pow(2, -1, p)
    for g in first_reps(q):
        twice_chi = conductor_weight_twice(g, q)
        count_g[twice_chi] += 1
        if not twice_chi:
            continue
        ga, gb = g
        assert norm(ga) % p and norm(gb) % p
        for h, y in labels.items():
            a, b = h
            lift = divide(b, a, p*p)
            teich = power(lift, p*p, p*p)
            assert power(teich, p+1, p*p) == (p*p-1, 0)
            difference = sub(divide(lift, teich, p*p), (1, 0))
            assert all(coord % p == 0 for coord in difference)
            delta = tuple(coord // p for coord in difference)
            x = divide(a, bar(b), p)
            assert x == divide(neg(b), bar(a), p)
            weighted = (0, 0)
            hg = compose(h, g)
            for l, yy in labels.items():
                if yy == x:
                    assert old_gram_twice(compose(l, hg)) == old_gram_twice(g)
                    continue
                kernel = divide(yy, sub(x, yy), p)
                weighted = add(weighted, times(old_gram_twice(compose(l, hg)), kernel))
            # M(h) evaluated in the actual g-row; all old_gram_twice carry 2.
            moment2 = sub(times(pow(norm(b), -1, p), weighted),
                          times(old_gram_twice(g), delta))
            assert red(add(moment2, bar(moment2)), p) == (0, 0)
            logder = sub(neg(divide(mul(y, bar(gb)), sub(ga, mul(y, bar(gb))), p)),
                         divide(gb, add(mul(y, bar(ga)), gb), p))
            correction = add(correction, times(twice_chi, mul(logder, moment2)))
    assert count_g == Counter({0: 2, 2: (q-1)//3, -1: 2*(q-1)//3})
    # c_g = chi/3 and M above was doubled.
    correction = red(times(pow(3, -1, p)*inv2*inv2, correction), p)
    assert correction[1] == 0
    return (constant+correction[0]) % p, constant, correction[0]


if __name__ == "__main__":
    for p in (11, 17, 23):
        for q in (19, 37):
            lhs, counts = full_shell(p, q)
            rhs, constant, correction = first_sphere(p, q)
            print(json.dumps(dict(p=p, q=q, full=lhs, sphere=rhs, constant=constant,
                                  transverse=correction, **counts), sort_keys=True), flush=True)
            assert lhs == rhs, (p, q, lhs, rhs)
