#!/usr/bin/env python3
"""Rational-interval proof of L(E_D,1)>0 for the eight surviving seven-neighbor curves.

Only Python's standard library is used. No decimal approximation determines
an assertion. N is the conductor justified in the accompanying proof.
"""
from fractions import Fraction as Q
from math import isqrt

M = 3500
B = 10**12
curves = [
    (96, 15552), (-12, 972),
    (-32928, 762048), (4116, 47628),
    (4704, 762048), (-588, 47628),
    (-1613472, 762048), (201684, 47628),
]

def atan_bounds(d):
    s = sum(((-1)**j * Q(1, (2*j+1)*d**(2*j+1)) for j in range(40)), Q(0))
    return s, s + Q(1, 81*d**81)

al, au = atan_bounds(5)
bl, bu = atan_bounds(239)
pi_lo, pi_hi = 16*al - 4*bu, 16*au - 4*bl

def expminus(x, n):
    t = s = Q(1)
    for k in range(1, n+1):
        t = -t*x/k
        s += t
    return s

def base(N, u):
    scale = 10**22
    rt = isqrt(N*scale*scale)
    xmin = 2*pi_lo*u*scale/(rt+1)
    xmax = 2*pi_hi*u*scale/rt
    assert 0 < xmin < xmax < 1
    lo, hi = expminus(xmax, 21), expminus(xmin, 20)
    v = int(B*lo + Q(1, 2))
    assert Q(v-1, B) < lo <= hi < Q(v+1, B)
    assert max(hi, Q(v, B)) < Q(497, 500)
    return v

def primes(n):
    p = [True]*(n+1)
    for i in range(2, n+1):
        if p[i]:
            yield i
            for j in range(i*i, n+1, i):
                p[j] = False

def coefficients(D, N):
    a = [0]*(M+1)
    a[1] = 1
    for p in primes(M):
        bad = N % p == 0
        if bad:
            ap = 0
        else:
            assert p > 3
            squares = {y*y % p for y in range(1, p)}
            ap = 0
            for x in range(p):
                z = (x*x*x + D) % p
                if z:
                    ap += -1 if z in squares else 1
        old, new, power = 0, 1, 1
        while power*p <= M:
            power *= p
            old, new = new, ap*new - (0 if bad else p*old)
            for i in range(1, M//power+1):
                if i % p:
                    a[i*power] = new*a[i]
    return a

def trunc(n, d):
    return n//d if n >= 0 else -((-n)//d)

def horner(a, v, divided):
    value = 0
    for n in range(M, 0, -1):
        value = trunc(B*a[n], n if divided else 1) + trunc(v*value, B)
    return trunc(v*value, B)

rho = Q(497, 500)
assert 497**(M+1)*10**9 < 500**(M+1)
width = 1-rho
rounding = Q(2*M+1, B)
err_S = rounding + 2/(B*width*width) + 2*Q(1, 10**9)/width
err_F = (rounding + 2*(1+rho)/(B*width**3)
         + 2*Q(1, 10**9)*((M+1)/width + rho/width**2))
assert err_S < Q(1, 100000)
assert err_F < Q(1, 500)
print("M =", M, "B =", B)
print("Exact error bounds:", err_S, err_F)
for D, N in curves:
    a = coefficients(D, N)
    S, F1, F2 = [horner(a, base(N, u), u == 1)
                  for u in [Q(1), Q(11, 10), Q(10, 11)]]
    assert Q(abs(F1), B) > err_F and Q(abs(F2), B) > err_F and F1*F2 > 0
    assert Q(S, B) > err_S
    print("D N half_L Fricke_1 Fricke_2 (last three scaled by B):", D, N, S, F1, F2)
print("PASS: eight positive central L-values, certified with rational intervals")
