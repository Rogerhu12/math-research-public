"""Check square Gaussian axes on the primitive integral B3 eigentable for E225."""
from fractions import Fraction
from math import gcd, lcm
from functools import reduce
from collections import Counter

import verify_original_225_definite_small_shells as old


def hecke_rows(l3, l5, reps, where, ell):
    rows = [[0] * len(reps) for _ in reps]
    for i in range(len(reps)):
        rows[i][i] = -old.trace(ell)
    for a, b in old.right_unit_reps(ell):
        g3 = l3.perm(old.red(old.conj(a), 9), old.red(old.neg(b), 9))
        g5 = l5.perm(old.red(old.conj(a), 5), old.red(old.neg(b), 5))
        sg2 = 1 if old.norm(a) % 2 else -1
        for i, (u, v) in enumerate(reps):
            j, s = where[g3[u], g5[v]]
            if s:
                rows[i][j] += sg2 * s
    return rows


def primitive(v):
    den = reduce(lcm, (x.denominator for x in v), 1)
    values = [int(x * den) for x in v]
    g = reduce(gcd, values, 0)
    return [n // g for n in values]


def exact_line(selected, free):
    # Fraction-free elimination on the minor already known to be nonzero modulo 1009.
    sz = len(selected)
    cols = [i for i in range(sz + 1) if i != free] + [free]
    m = [[row[i] for i in cols] for row in selected]
    prev = 1
    for t in range(sz):
        i0 = next(i for i in range(t, sz) if m[i][t])
        m[t], m[i0] = m[i0], m[t]
        pivot = m[t][t]
        for i in range(t + 1, sz):
            for j in range(t + 1, sz + 1):
                m[i][j], rem = divmod(pivot * m[i][j] - m[i][t] * m[t][j], prev)
                assert rem == 0
            m[i][t] = 0
        prev = pivot
    v = [Fraction(0) for _ in cols]
    v[sz] = Fraction(1)
    for i in reversed(range(sz)):
        v[i] = -sum(m[i][j] * v[j] for j in range(i + 1, sz + 1)) / m[i][i]
    vals = primitive(v)
    result = [0] * (sz + 1)
    for c, val in zip(cols, vals):
        result[c] = val
    return result


def main():
    a3, a5 = old.ProjectiveLines(9, 3), old.ProjectiveLines(5, 5)
    reps, where = old.signed_orbits(a3, a5)
    modker = old.Kernel(len(reps))
    selected, allrows = [], []
    for ell in (7, 11, 13, 17, 19):
        for row in hecke_rows(a3, a5, reps, where, ell):
            before = len(modker.rows)
            modker.impose(row)
            if len(modker.rows) > before:
                selected.append(row)
            allrows.append(row)
        print("Hecke remaining", ell, len(reps) - len(modker.rows))
    free, = [i for i in range(len(reps)) if i not in modker.rows]
    v = exact_line(selected, free)
    assert reduce(gcd, v, 0) == 1
    assert all(sum(x*y for x, y in zip(row, v)) == 0 for row in allrows)
    print("Primitive compact multiplicities:", sorted(Counter(v).items()))

    def weight(x, y):
        a, b = (x, 0), (y, 0)
        i, s = where[a3.point(old.conj(a), old.neg(b)), a5.point(old.conj(a), old.neg(b))]
        return s * (1 if x % 2 else -1) * v[i] if s else 0

    assert weight(1, 0) == 0
    print("Known integer W(2,3):", weight(2, 3))
    counts, witnesses = Counter(), {}
    # 180 includes mod 9,5,2, plus the norm ray modulo 12.
    for a in range(180):
        for b in range(180):
            n = a*a + b*b
            if n % 12 != 5 or gcd(n, 30) != 1:
                continue
            x, y = a*a - b*b, 2*a*b
            val = weight(x, y)
            counts[val] += 1
            rep = (n, a, b, x, y)
            if val not in witnesses or rep < witnesses[val]:
                witnesses[val] = rep
    def gaussian(a, b, x, y):
        return a*x-b*y, b*x+a*y

    def signature(x, y):
        aa, bb = (x, 0), (y, 0)
        return (a3.point(aa, bb), a5.point(aa, bb), x % 2)

    squares, aux = {}, {}
    for a in range(90):
        for b in range(90):
            n = a*a+b*b
            if gcd(n,30) != 1:
                continue
            if n % 3 == 2:
                x, y = gaussian(a,b,a,b)
                k = signature(x,y)
                squares[k] = min(squares.get(k,(float("inf"),)), (n,a,b,x,y))
            if n % 3 == 1:
                k = signature(a,b)
                aux[k] = min(aux.get(k,(float("inf"),)), (n,a,b))
    def study_pair(x,y,a,b):
        return weight(*gaussian(x,y,a,b)),weight(*gaussian(x,y,a,-b))

    for tag, ts in [("aux norm 13",[(13,2,3)]),("all auxiliary Gaussian rays",list(aux.values()))]:
        found = []
        for n,a,b,x,y in squares.values():
            for ell,c,d0 in ts:
                u,v0 = study_pair(x,y,c,d0)
                if (u+v0)%2:
                    found.append((n,ell,a,b,c,d0,u,v0))
        print(tag, "number of odd ray signatures",len(found),"first",min(found,default=None))
    print("Weights for Gaussian (2,3) at residue T3 toric and other T5 cliques:")
    for a,b in ((1,0),(9,2),(2,3),(2,-3),(3,2)):
        if gcd(a*a+b*b,30)==1:
            print(a,b,weight(a,b))
    assert counts
    print("Gaussian square on norm-5-mod-12 ray: weight, multiplicity, first (norm,a,b,x,y)")
    for val in sorted(counts):
        print(val, counts[val], witnesses[val])
    print("Odd Gaussian square classes:", sum(c for v0, c in counts.items() if v0 % 2))


if __name__ == "__main__":
    main()
