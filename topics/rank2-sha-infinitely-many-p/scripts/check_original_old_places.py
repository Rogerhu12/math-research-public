#!/usr/bin/env python3
"""Exact old-place certificates for the original ordered E24/E-3 Wigner test."""
from functools import lru_cache

ZERO = (0,) * 32
ONE = (1,) + (0,) * 31
powers = [ONE]
for _ in range(95):
    old = powers[-1]
    nxt = [0, *old[:-1]]
    nxt[0] -= old[-1]
    nxt[16] += old[-1]
    powers.append(tuple(nxt))

def z(k):
    return powers[k % 96]
def add(a, b):
    return tuple(x + y for x, y in zip(a, b))
def sc(n, a):
    return tuple(n * x for x in a)

@lru_cache(maxsize=8192)
def mul(a, b):
    out = [0] * 63
    for i, v in enumerate(a):
        if v:
            for j, w in enumerate(b):
                if w:
                    out[i + j] += v * w
    for k in range(62, 31, -1):
        c = out[k]
        out[k - 16] += c
        out[k - 32] -= c
    return tuple(out[:32])

def total(xs):
    return tuple(map(sum, zip(*xs)))

s2 = add(z(12), z(-12))
s3 = add(z(8), z(-8))
omega = z(32)

# Both original columns are multiplied by sqrt(2).
def A(k):
    k %= 16
    if k % 4 == 0:
        return s2
    if k % 2 == 0:
        return ZERO
    return sc(-1, add(z(64 + 3*k*k), z(32 - 3*k*k)))

def B(k):
    if k % 2:
        return ZERO
    return (s2, add(ONE, s3), sc(-1, s2), add(ONE, s3))[(k // 2) % 4]

d2 = mul(s2, add(ONE, sc(-1, s3)))
D = [ZERO if k % 2 else (sc(2, ONE), d2, sc(-2, ONE), d2)[(k // 2) % 4]
     for k in range(16)]

@lru_cache(maxsize=None)
def wigner(t, j):
    return total(mul(mul(B(k), A(k+t)), z(27*j*(2*k+t)))
                 for k in range(16))

def coefficient(n, m, orientation=1):
    t = n-m
    return total(mul(wigner((2*t-3*orientation*j) % 32,
                            (orientation*t+2*j) % 32),
                     z(-27*j*(2*m+t))) for j in range(16))

C = [[coefficient(n, m) for m in range(16)] for n in range(16)]
assert C[0][0] == sc(-32, add(z(20), z(28)))
for n in range(16):
    for m in range(16):
        assert sc(2, C[n][m]) == mul(D[n], C[0][m])
        assert coefficient(n, m, -1) == sc(-1, C[n][m])
for n in range(16):
    torus = total(mul(D[m], z(-9*(n*n+4*n*m+m*m))) for m in range(16))
    assert mul(sc(-1, z(76)), torus) == mul(mul(omega, sc(4, s2)), D[n])
    assert D[(-n) % 16] == D[n]
assert all(wigner((5*t) % 32, (5*j) % 32) == wigner(t, j)
           for t in range(32) for j in range(32))
print("7: tensor rank one, conjugate sign, torus character, parity and rational units PASS")

delta = add(ONE, sc(2, omega))
s6 = mul(s2, s3)
for n in range(16):
    for m in range(16):
        t = n-m
        c37 = total(mul(wigner((5*t-6*j) % 32, (2*t+5*j) % 32),
                        z(-27*j*(2*m+t))) for j in range(16))
        rhs = add(sc(-16, mul(delta, mul(A(n), B(m)))),
                  sc(-1, mul(s6, C[m][n])))
        assert sc(3, c37) == rhs
for n in range(16):
    torus = total(mul(C[0][k], z(-9*(n*n+4*n*k+k*k))) for k in range(16))
    assert mul(sc(-1, z(76)), torus) == mul(mul(omega, sc(4, s2)), C[0][n])
print("37: native/transposed-seven decomposition and second torus character PASS")

def mul9(x, y):
    out = [0] * 11
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    for k in range(10, 5, -1):
        out[k-3] -= out[k]
        out[k-6] -= out[k]
    return out[:6]

f1 = (3, 1, -1, 0, 2, 1)
f2 = (0, -2, 2, 0, -1, 1)
f4 = (0, 1, -1, 0, 2, 1)
assert [sum(t) for t in zip(mul9(f1, f2), mul9(f2, f4), mul9(f4, f1))] == [0]*6
print("3: exact native cyclic overlap in Q(zeta_9) vanishes PASS")
