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


def wild_rows(p, weight):
    """Evaluate every vertex of the primitive radius-two sphere, in wild order."""
    n = p * p
    c = next(i for i in range(n) if (i * i + 1) % n == 0)
    # In End_Z/p²(O_K/p²), j(z) = c * bar(z).  The columns of q are
    # q(1), q(omega).  A primitive element of norm p² has cyclic image,
    # and either column which is a unit generates that image over Z/p².
    lines = {}
    for a, b in old.all_generators(n):
        if all(e % p == 0 for e in a + b):
            continue
        cb = old.mul((c, 0), old.conj(b))
        z = old.add(a, cb)
        if old.norm(z) % p == 0:
            z = old.add(old.mul(a, old.OMEGA), old.mul(cb, old.conj(old.OMEGA)))
        assert old.norm(z) % p
        pivot = z[0] if z[0] % p else z[1]
        line = old.red(old.mul((pow(pivot, -1, n), 0), z), n)
        val = weight(a, b)
        if line not in lines:
            lines[line] = [val, 0]
        assert lines[line][0] == val
        lines[line][1] += 1
    assert len(lines) == p * (p + 1)
    assert all(count == 12 for val, count in lines.values())

    counts, sums = [0] * p, [0] * p
    for z, (val, _) in lines.items():
        # Kill tame units, then project (1+p O_K)/(1+p Z_p) to the
        # coefficient of omega.  This is an additive wild coordinate.
        t, base, exp = old.ONE, z, n - 1
        while exp:
            if exp & 1:
                t = old.red(old.mul(t, base), n)
            base = old.red(old.mul(base, base), n)
            exp //= 2
        assert (t[0] - 1) % p == t[1] % p == 0
        k = t[1] // p
        sums[k] += val
        counts[k] += 1
    assert counts == [p + 1] * p
    assert all(s % 6 == 0 for s in sums)
    h = [s // 6 for s in sums]
    assert sum(h) == 0 and all(h[k] == h[-k] for k in range(p))
    moment = sum(k * k * h[k] for k in range(1, (p+1)//2))
    print("Full first wild row", p, h, "odd indices",
          [k for k in range(p) if h[k] % 2], "quadratic moment mod p", moment % p)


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

    def eisenstein_weight(a, b):
        i, s = where[a3.point(old.conj(a), old.neg(b)), a5.point(old.conj(a), old.neg(b))]
        return s * (1 if old.norm(a) % 2 else -1) * v[i] if s else 0

    def weight(x, y):
        return eisenstein_weight((x, 0), (y, 0))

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
    for p in (17, 29, 41):
        wild_rows(p, eisenstein_weight)


if __name__ == "__main__":
    main()
