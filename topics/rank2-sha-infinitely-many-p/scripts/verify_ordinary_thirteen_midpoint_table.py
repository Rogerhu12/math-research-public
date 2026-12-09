"""Exact class-number-one model. Run the arithmetic certificate in Actions."""

from functools import lru_cache
from math import isqrt

Z = (0, 0)
ONE = (1, 0)
W = (0, 1)
DELTA = (1, 2)
W2 = (-1, -1)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def scale(c, a):
    return (c * a[0], c * a[1])


def mul(a, b):
    x, y = a
    z, w = b
    return (x * z - y * w, x * w + y * z - y * w)


def bar(a):
    return (a[0] - a[1], -a[1])


def norm(a):
    return mul(a, bar(a))[0]


def wp(i):
    return (ONE, W, W2)[i % 3]


QI = (ONE, Z)
QJ = (Z, ONE)
QD = (DELTA, Z)


def qm(a, b):
    x, y = a
    z, w = b
    return (add(mul(x, z), scale(-1, mul(bar(y), w))),
            add(mul(y, z), mul(bar(x), w)))


def adj(a):
    return (bar(a[0]), scale(-1, a[1]))


def qn(a):
    return norm(a[0]) + norm(a[1])


def qp(a, n):
    b = QI
    for _ in range(n):
        b = qm(b, a)
    return b


def line(v, prime, modulus):
    x, y = v
    if x % prime:
        return (1, y * pow(x, -1, modulus) % modulus)
    if y % prime:
        return (x * pow(y, -1, modulus) % modulus, 1)
    return None


def mat(q, prime):
    x, y = q
    if prime == 13:
        ev = lambda a: (a[0] + 3 * a[1]) % 13
        return ((ev(x), ev(y)), (-ev(bar(y)), ev(bar(x))))
    r = (1, 6) if prime == 2 else (2, 0)
    def col(z):
        return add(mul(x, z), mul(mul(r, bar(y)), bar(z)))
    return (col(ONE), col(W))


def image(q, prime, modulus):
    for v in mat(q, prime):
        label = line(v, prime, modulus)
        if label is not None:
            return label
    return None


def act(q, v):
    a, b = mat(q, 13)
    return line(add(scale(v[0], a), scale(v[1], b)), 13, 13)


KROT = (ONE, ONE)
G = (ONE, DELTA)
REPS = {(u, b): qm(qp(KROT, u), qp(G, b)) for u in range(4) for b in range(3)}
PHASE = {}
for i in range(3):
    for j in range(3):
        a = wp(i)
        for _ in range(j):
            a = mul(a, add(ONE, scale(3, DELTA)))
        for t in (1, 2, 4, 5, 7, 8):
            key = tuple(v * t % 9 for v in a)
            assert PHASE.setdefault(key, wp(-i-j)) == wp(-i-j)
assert len(PHASE) == 54


@lru_cache(None)
def coeff(q):
    """Read the unique invariant functional on R(q)e0."""
    found = []
    for (u, b), rep in REPS.items():
        v = qm(adj(rep), q)
        valuation = 0
        n = qn(v)
        while n % 3 == 0:
            n //= 3
            valuation += 1
        v = qm(qp(adj(QD), valuation), v)
        den = 3 ** valuation
        assert all(t % den == 0 for a in v for t in a)
        x, y = [tuple(t // den for t in a) for a in v]
        if any(t % 3 for t in y):
            continue
        phase = PHASE[tuple(t % 9 for t in x)]
        sign = (1 if b == 1 else -1 if b == 2 else 0) if u % 2 == 0 else 0
        found.append(scale(sign * (-1)**valuation, phase))
    assert len(found) == 1, (q, found)
    return found[0]


def ternary(q):
    return add(coeff(qm(q, G)), scale(-1, coeff(qm(q, qp(G, 2)))))


for rep in REPS.values():
    for unit in ((W, Z), QJ, QD):
        assert coeff(qm(unit, rep)) == coeff(rep)


@lru_cache(None)
def ring_shells(n):
    out = [[] for _ in range(n+1)]
    bound = 2*isqrt(n)+3
    for a in range(-bound, bound+1):
        for b in range(-bound, bound+1):
            d = norm((a,b))
            if d <= n:
                out[d].append((a,b))
    return out


def generators(n):
    shells = ring_shells(n)
    for a in range(n+1):
        for x in shells[a]:
            for y in shells[n-a]:
                yield (x, y)


directions5 = {}
for i in range(3):
    for b in range(2):
        x = ONE
        for _ in range(i):
            x = mul(x, add(ONE, DELTA))
        if b:
            x = mul(x, DELTA)
        directions5[line(x, 5, 5)] = wp(-i)
assert len(directions5) == 6
side = line(mul((10,1), add(ONE, scale(4,W))), 2, 8)
front = line((10,1),2,8)
back = line((10,1),2,2)
assert front != side
directions13 = [(1,i) for i in range(13)] + [(0,1)]
h = (DELTA, add((4,0),W))
n0 = (Z,mul(DELTA,add((4,0),W)))
n = (Z,mul(DELTA,W))
assert qn(h) == 16 and qn(n0) == 39 and qn(n) == 3
G13 = {tuple(directions13): 1}
todo = list(G13)
while todo:
    v = todo.pop()
    for g, sign in ((h,1), (n,-1)):
        nxt = tuple(act(g,t) for t in v)
        val = G13[v]*sign
        if nxt in G13:
            assert G13[nxt] == val
        else:
            G13[nxt] = val
            todo.append(nxt)
assert len(G13) == 12


def original_table(at13):
    directions = directions13 if at13 else ["root"]
    out = {t: [Z,Z] for t in directions}
    for e, slots in ((1,{back:(0,-1)}), (3,{front:(1,1),side:(1,-1)})):
        N = 2**e * 5 * (13 if at13 else 1)
        rows = {}
        counts = {}
        for q in generators(N):
            label = image(q,2,2**e)
            if label not in slots:
                continue
            v5 = image(q,5,5)
            v13 = image(q,13,13) if at13 else "root"
            if v5 is None or v13 is None:
                continue
            coord = label, v5, v13
            val = ternary(adj(q))
            assert rows.setdefault(coord,val) == val, (q,coord,val)
            counts[coord] = counts.get(coord,0)+1
        assert len(rows) == len(slots)*6*len(directions)
        assert set(counts.values()) == {12}
        for (d2,d5,d13),val in rows.items():
            which,sgn = slots[d2]
            out[d13][which] = add(out[d13][which],scale(sgn,mul(directions5[d5],val)))
    return out


T0 = original_table(False)["root"]
T = original_table(True)
assert T0[0] != Z and T0[1] == Z, T0
for j in range(2):
    total = Z
    for row in T.values():
        total = add(total,row[j])
    assert total == scale(-7,T0[j]), (total,T0)
print("Normalized native positive/zero root", T0)
print("All pairs are coefficients of 1,omega, in the common scale.")
print("direction | unprojected a,b | (12 times lambda-projected a,b)")
for i,t in enumerate(directions13):
    projection = [Z,Z]
    for g,sign in G13.items():
        for j in range(2):
            projection[j] = add(projection[j],scale(sign,T[g[i]][j]))
    print(t,T[t],projection)
edge = image(n0,13,13)
print("Calibrated norm-39 edge (direction)",edge)
