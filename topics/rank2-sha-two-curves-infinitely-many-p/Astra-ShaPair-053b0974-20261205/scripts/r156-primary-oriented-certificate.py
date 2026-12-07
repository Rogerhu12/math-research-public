"""Exact primary four-lift test on the original two 137 comparison points.

Run with Python 3.8+ next to the published scripts directory. An optional argument
selects the R43 polynomial certificate. Only the Python standard library is used.
"""
from ast import literal_eval
from fractions import Fraction
from functools import lru_cache
from math import isqrt, gcd
from pathlib import Path
import re
import sys

Q, FIELD, I, SQRT_D = 17, 69149, 588, 8987
M, DEGREE = 8585, 135
GENERATOR = (23164, 36560)
BAR_PI, I_Q = (1, 4), 4
old_file = Path(sys.argv[1]) if len(sys.argv) == 2 else (
    Path(__file__).resolve().parent.parent / "results" /
    "R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md"
)
A137 = literal_eval(re.search(r"^A137=(\[[^\n]+\])", old_file.read_text(), re.M)[1])
assert len(A137) == 35 and A137[1] == 1360 and sum(A137) == -2**36
assert all(FIELD % q for q in range(2, isqrt(FIELD) + 1))
assert I * I % FIELD == FIELD - 1 and SQRT_D**2 % FIELD == 137
assert gcd(M, FIELD - 1) == 1 and M == 5 * 17 * 101
assert (BAR_PI[0] + BAR_PI[1] * I_Q) % Q == 0

def inv(a):
    return pow(a % FIELD, -1, FIELD)

def add(P, R):
    if P is None:
        return R
    if R is None:
        return P
    x, y = P
    z, t = R
    if x == z and (y + t) % FIELD == 0:
        return None
    if x == z:
        slope = (3*x*x - 1) * inv(2*y)
    else:
        slope = (t-y) * inv(z-x)
    xx = (slope*slope-x-z) % FIELD
    return (xx, (slope*(x-xx)-y) % FIELD)

def times_i(P):
    return (-P[0] % FIELD, I * P[1] % FIELD) if P is not None else None

def old_image(x, y, rotate=False):
    x = Fraction(x) / 137
    y = Fraction(y) / (137 * SQRT_D)
    point = (x.numerator*inv(x.denominator) % FIELD,
             y.numerator*inv(y.denominator) % FIELD)
    assert (point[1]**2 - point[0]**3 + point[0]) % FIELD == 0
    return times_i(point) if rotate else point

P = old_image("-3136/25", "77112/125")
T = old_image("-38025/289", "2151240/4913", rotate=True)
assert (P, T) == ((68926, 5977), (45333, 17878))

def fourier_pairs():
    pairs = {4: [], 13: [], 16: []}
    bound = isqrt(2 * Q)
    primary = [(a, b) for a in range(-bound, bound + 1)
               for b in range(-bound, bound + 1)
               if a % 2 and b % 2 == 0 and (a+b) % 4 == 1]
    for a, b in primary:
        for c, d in primary:
            if a*a + b*b + c*c + d*d != 2 * Q:
                continue
            alpha, beta = (a+b*I_Q) % Q, (c+d*I_Q) % Q
            if not alpha or not beta:
                continue
            ray = pow(beta * pow(alpha, -1, Q), 4, Q)
            if ray != 1:
                pairs[ray].append(((a, b), (c, d)))
    assert all(len(lifts) == 4 for lifts in pairs.values())
    return pairs

def arithmetic_U(point):
    if point is None:
        return 1
    x, y = add((0, 0), point)
    base = (0, 1, 2*y, 3*x**4-6*x*x-1, 4*y*(x**6-5*x**4-5*x*x+1))
    @lru_cache(maxsize=None)
    def psi(h):
        if h < 5:
            return base[h] % FIELD
        k = h // 2
        if h % 2:
            return (psi(k+2)*psi(k)**3-psi(k-1)*psi(k+1)**3) % FIELD
        return (psi(k)*inv(2*y) *
                (psi(k+2)*psi(k-1)**2-psi(k-2)*psi(k+1)**2)) % FIELD
    b = psi(M) * (-1)**((M-1)//2) % FIELD
    assert b
    return pow(b, -pow(M*M, -1, FIELD-1) % (FIELD-1), FIELD)

points = [None]
for j in range(1, M):
    points.append(add(points[-1], GENERATOR))
assert add(points[-1], GENERATOR) is None and len(set(points)) == M
i_on_group = points.index(times_i(GENERATOR))
assert i_on_group == 293 and i_on_group**2 % M == M-1

def scalar(a, b):
    return (a + b*i_on_group) % M

pi_on_group = scalar(*BAR_PI)
assert gcd(pi_on_group, M) == Q
delta_on_group = scalar(11, 4)
U = [arithmetic_U(S) for S in points]
def p137(j):
    if j == 0:
        return 0
    X = inv(points[j][0]**2)
    out = 0
    for a in reversed(A137):
        out = (out*X+a) % FIELD
    return out * pow(U[j],137,FIELD) % FIELD
theta = [p137(j) for j in range(M)]
count = DEGREE + 1
marked_grid = [points[pi_on_group*j % M] for j in range(1, count+1)]
nodes = [inv(S[0]) for S in marked_grid]
assert len(set(nodes)) == count

def vertical(S):
    return S[1] * inv(S[0]**2) % FIELD

def interpolation(mark):
    x = inv(mark[0])
    weights = []
    for j, node in enumerate(nodes):
        top, bot = 1, 1
        for k, other in enumerate(nodes):
            if j != k:
                top = top * (x-other) % FIELD
                bot = bot * (node-other) % FIELD
        scale = pow(U[pi_on_group*(j+1) % M],274,FIELD)
        weights.append(top * inv(bot*vertical(marked_grid[j])*scale) % FIELD)
    return weights

def double_point(S):
    return add(S,S)

def eightfold(S):
    return double_point(double_point(double_point(S)))

marks = [(P,T), (eightfold(P),eightfold(T))]
weights = [(interpolation(p), interpolation(t), vertical(p)*vertical(t) % FIELD)
           for p,t in marks]
roots = range(0, M, M//Q)
norm = inv(BAR_PI[0]+I*BAR_PI[1])
official = {4:-4,13:4,16:-4*I}
expected = {4:(52577,66163), 13:(45911,61770), 16:(19820,67591)}
for ray,lifts in sorted(fourier_pairs().items()):
    totals = [0,0]
    for (a,b),(c,d) in lifts:
        aa,bb,ac,bc = scalar(a,b),scalar(c,d),scalar(a,-b),scalar(c,-d)
        origin = sum(theta[aa*r % M]*U[delta_on_group*bb*r % M] for r in roots)
        assert (origin*norm-official[ray]) % FIELD == 0
        for j in range(1,count+1):
            for k in range(1,count+1):
                value = 0
                for r in roots:
                    v1, v2 = aa*(j+r), bb*(j+r)
                    value += (theta[(v1-bc*k) % M] *
                              U[delta_on_group*(v2+ac*k) % M] -
                              theta[(v1+bc*k) % M] *
                              U[delta_on_group*(v2-ac*k) % M])
                for tail, (wp,wt,scale) in enumerate(weights):
                    totals[tail] += wp[j-1]*wt[k-1]*scale*(value % FIELD)
    residues = tuple(v*norm % FIELD for v in totals)
    assert residues == expected[ray]
    print(ray, official[ray] % FIELD, *residues)
assert (expected[4][0]+expected[13][0]) % FIELD == 29339
