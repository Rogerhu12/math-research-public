"""Formal BV coefficient identity. Run only on the authorized public Actions runner."""
from collections import defaultdict
from functools import lru_cache
from math import comb
import hashlib
import json


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def check_prime(p):
    q = p * p
    b = q - 1
    inv3 = pow(3, -1, p)

    def primitive(a, k):
        index = a + k * b
        conjugated = 0
        while index % p == 0:
            index //= p
            conjugated ^= 1
        return index, conjugated

    # Each seed is an already known zero for the actual M. Their Cartier
    # consequences alone are identified. No zero from the claimed output is used.
    old = (0, 1, 2, 3, p + 1, p + 2, 2*p + 1, q + p + 1)
    zero_primitives = {primitive(1, k)[0] for k in old}

    def add_term(poly, a, k, a_other, i, coefficient, conjugated=0):
        ai, af = primitive(a, k)
        bi, bf = primitive(a_other, i)
        if ai not in zero_primitives:
            key = (ai, af ^ conjugated, bi, bf ^ conjugated)
            poly[key] = (poly[key] + coefficient) % p

    # Direct product of the degree <p polynomial H(V) to each power j.
    # The z variable in the original coefficient is V=z^p.
    h = [0] + [(comb(p, i) // p) % p for i in range(1, p)]
    h_power = [[1] + [0] * (p-1)]
    for j in range(1, p):
        prev = h_power[-1]
        h_power.append([sum(prev[d-i] * h[i] for i in range(1, d+1)) % p
                        for d in range(p)])

    @lru_cache(None)
    def choose(n, j):
        if j < 0 or j > n:
            return 0
        return comb(n, j) % p

    def direct(a, r):
        a_other = p + 1 - a
        total = p + r + 2
        m = q - 1 - r
        ell = m - 1
        prefactor = (-1)**m * pow(m, -1, p)
        result = defaultdict(int)
        for k in range(total + 1):
            u = a - 1 + k*b
            for j in range(min(ell//p, u, total-k) + 1):
                delta = choose(u, j)
                if not delta:
                    continue
                angular = sum(h_power[j][v] * choose(u-j, ell-p*v)
                              for v in range(ell//p + 1))
                add_term(result, a, k, a_other, total-k-j,
                         prefactor * delta * angular)
        return {key: value for key, value in result.items() if value % p}

    def short(a, r):
        out = defaultdict(int)
        o = p + 1 - a
        if (a, r) == (1, 2):
            terms = [(4,p,-inv3), (p+3,0,-1)]
        elif (a, r) == (1, 2*p):
            terms = [(2*p+2,p,-1), (3*p+1,0,-inv3)]
        elif (a, r) == (p, 2):
            terms = [(p+2,2,1), (p+3,1,-inv3)]
        else:
            check((a, r) == (p, 2*p), (a,r))
            terms = [(2*p+1,p+1,2), (3*p+1,1,-1)]
        for k,i,c in terms:
            add_term(out, a, k, o, i, c)
        return {key: value for key, value in out.items() if value % p}

    # Symbolic bilinear comparison for every free primitive A,B coefficient.
    # A free coefficient and its Frobenius image occupy distinct slots.
    matrices = {}
    for a in (1,p):
        for r in (2,2*p):
            actual, expected = direct(a,r), short(a,r)
            check(actual == expected, (p,a,r,actual,expected))
            matrices[a,r] = actual

    # Explicit non-prime-field coordinates exercise the conjugate embedding
    # as well as the two trace-zero factors in the external trace formula.
    nonsquare = next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)

    def mul(x,y):
        return ((x[0]*y[0]+nonsquare*x[1]*y[1])%p,
                (x[0]*y[1]+x[1]*y[0])%p)

    def plus(x,y):
        return ((x[0]+y[0])%p, (x[1]+y[1])%p)

    def scale(s,x):
        return (s*x[0]%p, s*x[1]%p)

    def sigma(x):
        return (x[0],-x[1]%p)

    def datum(kind, idx, conjugated):
        digest = hashlib.sha256(f'{kind}/{p}/{idx}'.encode()).digest()
        value = (int.from_bytes(digest[:12],'big')%p,
                 1+int.from_bytes(digest[12:24],'big')%(p-1))
        return sigma(value) if conjugated else value

    def value(polynomial):
        out = (0,0)
        for (ai,af,bi,bf),c in polynomial.items():
            out = plus(out, scale(c, mul(datum('A',ai,af),datum('B',bi,bf))))
        return out

    physical = {key: value(poly) for key,poly in matrices.items()}
    first = plus(physical[1,2],scale(-1,physical[1,2*p]))
    second = plus(physical[p,2],scale(-1,physical[p,2*p]))
    combined = plus(first,sigma(second))
    check(sigma(sigma(second)) == second, (p,'frobenius'))
    # Materialize the outer involution as a symbolic coefficient map; compare
    # to conjugating the result of evaluating the complete second embedding.
    joined = defaultdict(int)
    for a in (1,p):
        for r,sign in ((2,1),(2*p,-1)):
            for (ai,af,bi,bf),c in matrices[a,r].items():
                key = (ai, af^(a==p), bi, bf^(a==p))
                joined[key] = (joined[key]+sign*c)%p
    check(combined == value(joined), (p,'outer trace'))
    basis = ((1,0), (0,1))
    for x in basis:
        for y in basis:
            check(sigma(mul(x,y)) == mul(sigma(x),sigma(y)), (p,'basis product'))
    check(sigma((0,1)) != (0,1), (p,'nontrivial field involution'))
    return {'p':p,'quadratic_nonsquare':nonsquare,'old_zero_seeds':list(old),
            'bilinear_rows':{f'{a}_{r}':len(poly) for (a,r),poly in matrices.items()},
            'two_embeddings':[list(first),list(second)],'combined':list(combined)}


if __name__ == '__main__':
    result = {'kind':'formal_transverse_bv_coefficients_only',
              'checks':[check_prime(p) for p in (11,17,23)]}
    body = json.dumps(result,sort_keys=True,separators=(',',':'))
    print('RANK2_TRANSVERSE_BV_FORMAL_RESULT ' + body, flush=True)
    print('RANK2_TRANSVERSE_BV_FORMAL_SHA256 ' + hashlib.sha256(body.encode()).hexdigest(),flush=True)
