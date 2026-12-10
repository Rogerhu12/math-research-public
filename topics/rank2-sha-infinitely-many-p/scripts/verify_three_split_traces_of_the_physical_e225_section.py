"""Calibrate the split isogeny trace of the two original scalar-five sections."""

import json
from itertools import product
from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def unity(r):
    for k in range(2, r):
        u = pow(k, (r - 1) // 3, r)
        if u != 1:
            return u
    raise AssertionError("missing primitive cube root")


def points(r):
    # Tonelli-Shanks, with a fixed deterministic choice of all roots.
    t, h = r-1, 0
    while t % 2 == 0:
        t //= 2
        h += 1
    z = next(z for z in range(2,r) if pow(z,(r-1)//2,r) != 1)
    c0 = pow(z,t,r)
    for x in range(r):
        w = (x**3+1) % r
        if w == 0:
            yield x, 0
            continue
        if pow(w,(r-1)//2,r) != 1:
            continue
        v, y, c, n = pow(w,t,r), pow(w,(t+1)//2,r), c0, h
        while v != 1:
            k, u = 0, v
            while u != 1:
                k += 1
                u = u*u % r
            b = pow(c, 1 << (n-k-1), r)
            y, c = y*b % r, b*b % r
            v, n = v*c % r, k
        yield x, min(y,r-y)


def plus(P, Q, r):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    z, t = Q
    if z == x and (y + t) % r == 0:
        return None
    if z == x:
        slope = 3*x*x * pow(2*y, -1, r) % r
    else:
        slope = (t-y) * pow(z-x, -1, r) % r
    X = (slope*slope - x-z) % r
    return X, (slope*(x-X)-y) % r


def mul(n, P, r):
    result = None
    while n:
        if n % 2:
            result = plus(result, P, r)
        P = plus(P, P, r)
        n //= 2
    return result


def cm(a, b, omega, P, r):
    if P is None:
        return None
    return plus(mul(a, P, r), mul(b, (omega*P[0] % r, P[1]), r), r)


def polyC(X):
    L = X**3-96*X**2+48*X+64
    B = 32*(X+1)**2*(X**2+20*X-8)-27*X*(X+4)**3
    return X*(X+1)*(X-8)**2*(X+4)*L*B*(7*X**2-4*X+16)


def poly25(X):
    return (X**2+20*X-8)*(X**3-96*X**2+48*X+64)


def ell_data(a, b):
    ell = a*a-a*b+b*b
    assert prime(ell)
    # Frobenius generates (1+6m ell omega). The two conjugate choices
    # both give full E[6m ell], since all E[2 delta] are rational.
    for m in range(1, 100):
        d = 6*m*ell
        r = 1-d+d*d
        if prime(r):
            break
    else:
        raise AssertionError("no split testing characteristic")
    assert r > 90 and r % 3 == 1
    omega = unity(r)
    wb = omega*omega % r
    lam = (a+b*omega) % r
    lb = (a+b*wb) % r
    gens = [None, None]
    for P in points(r):
        T = mul(6*m, P, r)
        assert mul(ell, T, r) is None
        for i, root in enumerate((omega, wb)):
            if gens[i] is None:
                Q = cm(a, b, root*root % r, T, r)
                if Q is not None:
                    assert cm(a, b, root, Q, r) is None
                    gens[i] = Q
        if all(gens):
            break
    assert all(gens)
    kernels = [[mul(k, Q, r) for k in range(ell)] for Q in gens]
    assert all(len(set(K)) == ell for K in kernels)
    assert set(kernels[0]).intersection(kernels[1]) == {None}
    # psi_alpha = alpha times the monic polynomial of nonzero x's.
    roots = [sorted({P[0] for P in K[1:]}) for K in kernels]
    assert [len(R) for R in roots] == [(ell-1)//2]*2
    chars = []
    seen = set()
    for Z in points(r):
        target = cm(a, b, wb, Z, r)
        if target is None or target[0] in seen:
            continue
        X = pow(target[0], 3, r)
        pc, pg = polyC(X) % r, poly25(X) % r
        if not pc or not pg:
            continue
        ac, ag = 0, 0
        for T in kernels[1]:
            ZT = plus(Z, T, r)
            moved = cm(a, b, omega, ZT, r)
            if ZT is None or moved is None:
                break
            x = ZT[0]
            left = lam * prod(x-z for z in roots[0]) % r
            right = lb * prod(x-z for z in roots[1]) % r
            ratio = left * pow(right, -1, r) % r
            Y = pow(moved[0], 3, r)
            ac += pow(ratio, 90, r) * polyC(Y)
            ag += pow(ratio, 30, r) * poly25(Y)
        else:
            wc = ac * pow(lb*pc, -1, r) % r
            wg = ag * pow(lb*pg, -1, r) % r
            chars.append((wc, wg))
            seen.add(target[0])
        if len(chars) == 4:
            break
    assert len(chars) == 4 and len(set(chars)) == 1
    # The sixth roots in K are distinct modulo the split certificate prime.
    units = [(s, k) for s in (1, -1) for k in range(3)]
    def decode(z):
        return next((s, k) for s, k in units if (s*omega**k-z) % r == 0)
    wc, wg = map(decode, chars[0])
    return ell, a, b, wc, wg, {'test_prime':r,'omega':omega,'kernels':roots,'fibre_count':len(chars)}


def mult(x, y):
    return x[0]*y[0], (x[1]+y[1]) % 3


def pw(x, e):
    return x[0]**(e % 2), (x[1]*e) % 3


def hecke_phase(B, ell, a, b):
    # The image of Frobenius in O_K generates (a+b omega).
    # Its trace is computed independently, directly on the curve over F_ell.
    A = -sum((0 if z == 0 else (1 if pow(z,(ell-1)//2,ell)==1 else -1))
             for t in range(ell) for z in [(t**3+B) % ell])
    x, y = a, b
    phases = []
    for k in range(3):
        phases.extend((s,k) for s in (1,-1) if s*(2*x-y) == A)
        x, y = -y, x-y
    assert len(phases) == 1, (B, ell, A, phases)
    return phases[0]


def main():
    data = [ell_data(a, b) for a, b in [(3,1),(4,1),(5,2)]]
    def phase(B, row):
        return hecke_phase(B, *row[:3])
    def relative(B, row):
        return mult(phase(B,row),pw(phase(25,row),-1))
    # The dual is fixed uniformly for the physical torus action; the E25
    # section is on the same scalar-five model, and pullback by delta commutes.
    signs = [e for e in [-1,1] if all(row[3] == mult(row[4],pw(relative(225,row),e))
                                       for row in data)]
    assert len(signs) == 1, signs
    sign = signs[0]
    answer = []
    for row in data:
        wr = mult(row[4],pw(relative(5625,row),sign))
        answer.append(pw(mult(wr,row[3]),-1))
    got = []
    for i,j,k in product(range(3),repeat=3):
        B = 225*(2**i*3**j*5**k)**2
        if [pw(phase(B,row),2) for row in data] == answer:
            got.append((i,j,k,B))
    report = {'tests':data, 'relative_orientation':sign, 'target_traces':answer,
              'matching_cubic_character':got, 'E9_matches':[pw(phase(9,row),2) for row in data] == answer}
    assert len(got) == 1, report
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
