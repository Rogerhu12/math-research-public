"""Compare the fixed anti-cubic K-products with the actual finite toric moment.

Parameters are p=11,17,23 and q=19,37. Run on the public repository Actions.
"""

from collections import Counter, defaultdict
from math import isqrt
import json
import verify_fermat_original_shell_and_first_sphere as sphere


def raw(p, q, m):
    """Enumerate the whole norm-qm lattice in raw coordinates, multiplying v."""
    modulus = p*p
    def multiply(u, v):
        a, b = u
        c, d = v
        return ((a*c-b*d) % modulus, (a*d+b*c-b*d) % modulus)

    def conjugate(u):
        return ((u[0]-u[1]) % modulus, -u[1] % modulus)

    def unit_power(u, k):
        if k < 0:
            # u has norm one.
            u = conjugate(u)
            k = -k
        result = (1, 0)
        for _ in range(k):
            result = multiply(result, u)
        return result

    target = q*m
    norms = defaultdict(list)
    bound = isqrt(4*target//3)
    for a in range(-bound, bound+1):
        for b in range(-bound, bound+1):
            n = a*a-a*b+b*b
            if n <= target:
                norms[n].append((a, b))
    w = {19: 7, 37: 10}[q]
    wb = (-1-w) % q
    phase = {1: 0, w: 1, wb: -1}
    product = (1, 0)
    imprimitive = 0
    for A, a_set in norms.items():
        B = target-A
        for a in a_set:
            a1 = (a[0]+w*a[1]) % q
            a2 = (a[0]+wb*a[1]) % q
            for b in norms.get(B, ()):
                if all(c % p == 0 for c in (*a, *b)):
                    imprimitive += 1
                    continue
                b1 = (b[0]+w*b[1]) % q
                b2 = (b[0]+wb*b[1]) % q
                if a1 or b1:
                    x, y = -b1 % q, a1
                else:
                    x, y = a2, b2
                assert (a1*x+b1*y) % q == (-b2*x+a2*y) % q == 0
                if not (x and y):
                    continue
                e = phase[pow(x*pow(y, -1, q) % q, (q-1)//3, q)]
                if not e:
                    continue
                old2 = 2 if 0 in (A%9, B%9) else -1
                a_bbar = multiply(a, conjugate(b))
                den_norm = multiply(a_bbar, conjugate(a_bbar))[0]
                inv = pow(den_norm, -1, modulus)
                v = multiply(multiply(conjugate(a_bbar), conjugate(a_bbar)), (inv, 0))
                assert multiply(v, conjugate(v)) == (1, 0)
                product = multiply(product, unit_power(v, old2*e))
    if m == p*p:
        assert imprimitive == 12*(q+1)
    elif m == 1:
        assert imprimitive == 0
    return product


def ring_class_moment(p, q):
    """First-sphere factorizations and genuine q slope, with a finite wild orbit."""
    P = p*p
    one = (1, 0)
    gamma = (1+p, 2*p)  # 1+p*sqrt(-3), norm 1 mod p^2
    assert sphere.norm(gamma) % P == 1
    choices = [(x, y) for x in range(p) for y in range(p)]
    seed = next(u for u in choices if sphere.norm(u) % p == p-1)
    # Teichmüller lift of a residue with norm -1.
    j = sphere.power(seed, P, P)
    assert sphere.norm(j) % P == P-1
    angular_index = {}
    for t in choices:
        if sphere.norm(t) % p != 1:
            continue
        z = sphere.power(t, P, P)
        for i in range(p):
            assert z not in angular_index
            angular_index[z] = i
            z = sphere.red(sphere.mul(z, gamma), P)
    assert len(angular_index) == p*(p+1)

    first = sphere.first_reps(p)
    seen_labels = set()
    depth_two = []
    for h in first:
        for l in first:
            parent = sphere.compose(l, h)
            a, b = parent
            if sphere.norm(a) % p == 0:
                assert sphere.norm(b) % p == 0
                continue
            key = sphere.divide(b, a, P)
            assert key not in seen_labels
            seen_labels.add(key)
            depth_two.append(parent)
    assert len(depth_two) == p*(p+1)

    roots = {19: (7, 11), 37: (10, 26)}
    w, wb = roots[q]
    phase = {1: (1, 0), w: (0, 1), wb: (-1, -1)}
    summed = (0, 0)
    seen = Counter()
    for g in sphere.first_reps(q):
        a, b = g
        def emb(z, r):
            return (z[0]+r*z[1]) % q
        # Find the kernel by testing the q-1 active projective coordinates.
        candidates = [t for t in range(1, q)
                      if (emb(a, w)*t+emb(b, w)) % q == 0
                      and (-emb(b, wb)*t+emb(a, wb)) % q == 0]
        if not candidates:
            continue
        t, = candidates
        nu = phase[pow(t, (q-1)//3, q)]
        for vertex in depth_two:
            beta = sphere.compose(vertex, g)
            T = sphere.divide(sphere.neg(sphere.mul(j, beta[1])), beta[0], P)
            idx = angular_index[T]
            seen[(t, T)] += 1
            term = sphere.times(idx*sphere.old_gram_twice(beta), nu)
            summed = sphere.add(summed, term)
    assert len(seen) == (q-1)*p*(p+1) and set(seen.values()) == {1}
    # Divide by 2 for doubled phi and by 3 for the actual diagonal old units.
    return sphere.red(sphere.times(pow(6, -1, p), summed), p)


if __name__ == "__main__":
    for p in (11, 17, 23):
        for q in (19, 37):
            P = p*p
            pi = (3, 1)
            common = sphere.divide(pi, sphere.bar(pi), P)
            if q == 37:
                common = sphere.bar(common)
            assert raw(p, q, 1) == sphere.power(common, 144, P)
            V = raw(p, q, P)
            assert sphere.red(V, p) == (1, 0)
            log_digit = ((V[0]-1)//p, V[1]//p)
            D = ring_class_moment(p, q)
            right = sphere.red(sphere.times(288, D), p)
            print(json.dumps({"p": p, "q": q, "first_wild_moment": D,
                              "direct_K_log_digit": log_digit, "288_times_moment": right},
                             sort_keys=True), flush=True)
            assert log_digit == right, (p, q, log_digit, right)
