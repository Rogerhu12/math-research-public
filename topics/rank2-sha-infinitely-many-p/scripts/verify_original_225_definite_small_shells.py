"""Certify values of the weight-two E225 vector on the class-number-one B3 model.

All computations use exact integer arithmetic. The eigenspace rank is certified
over a finite field independent of the study prime. No p-adic logarithm is evaluated.
"""

from collections import defaultdict, deque
from functools import lru_cache
from itertools import product
from math import isqrt

CHECK_FIELD = 1009
OLD_PRIMES = (2, 3, 5)
GOOD_PRIMES = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def norm(x):
    a, b = x
    return a * a - a * b + b * b


def conj(x):
    a, b = x
    return (a - b, -b)


def neg(x):
    return (-x[0], -x[1])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def red(x, m):
    return (x[0] % m, x[1] % m)


ZERO, ONE, OMEGA, DELTA = (0, 0), (1, 0), (0, 1), (1, 2)


class ProjectiveLines:
    def __init__(self, modulus, residue_characteristic):
        self.m = modulus
        self.char = residue_characteristic
        elements = list(product(range(modulus), repeat=2))
        self.inverse = {}
        for z in elements:
            if norm(z) % self.char:
                invnorm = pow(norm(z), -1, modulus)
                self.inverse[z] = red(mul((invnorm, 0), conj(z)), modulus)
        self.points = []
        for x in elements:
            if (norm(x) + 1) % self.char:
                self.points.append((x, ONE))
        for x in elements:
            if x not in self.inverse:
                self.points.append((ONE, x))
        self.index = {point: i for i, point in enumerate(self.points)}

    def point(self, a, b):
        a, b = red(a, self.m), red(b, self.m)
        if b in self.inverse:
            line = (red(mul(a, self.inverse[b]), self.m), ONE)
        else:
            line = (ONE, red(mul(b, self.inverse[a]), self.m))
        return self.index[line]

    @lru_cache(None)
    def perm(self, a, b):
        # Left multiplication by a+j b.
        ans = []
        for u, v in self.points:
            x = add(mul(a, u), neg(mul(conj(b), v)))
            y = add(mul(b, u), mul(conj(a), v))
            ans.append(self.point(x, y))
        assert len(set(ans)) == len(self.points)
        return tuple(ans)


def signed_orbits(lines3, lines5):
    actions = []
    for a, b, sign in [(OMEGA, ZERO, 1), (ZERO, ONE, -1)]:
        actions.append((lines3.perm(a, b), lines5.perm(a, b), sign))
    # The ramified torus uniformizer on the right at three becomes the
    # simultaneous map (u,v)->(u,-v) after rational left multiplication.
    flip3 = [lines3.point(u, neg(v)) for u, v in lines3.points]
    flip5 = [lines5.point(u, neg(v)) for u, v in lines5.points]
    actions.append((flip3, flip5, 1))
    representatives = []
    where = {}
    for state in product(range(len(lines3.points)), range(len(lines5.points))):
        if state in where:
            continue
        values = {state: 1}
        queue = deque([state])
        compatible = True
        while queue:
            a, b = queue.popleft()
            for g3, g5, sg in actions:
                dest = (g3[a], g5[b])
                value = values[a, b] * sg
                if dest not in values:
                    values[dest] = value
                    queue.append(dest)
                elif values[dest] != value:
                    compatible = False
        number = len(representatives) if compatible else None
        if compatible:
            representatives.append(state)
        for dest, sg in values.items():
            where[dest] = (number, sg if compatible else 0)
    return representatives, where


def all_generators(n):
    bound = isqrt(4 * n // 3) + 2
    bynorm = defaultdict(list)
    for x in product(range(-bound, bound + 1), repeat=2):
        if norm(x) <= n:
            bynorm[norm(x)].append(x)
    return [(a, b) for a_norm in range(n + 1) for a in bynorm[a_norm]
            for b in bynorm[n - a_norm]]


def right_unit_reps(n):
    all_q = set(all_generators(n))
    result = []
    while all_q:
        a, b = min(all_q)
        orbit = set()
        for _ in range(6):
            orbit.add((a, b))
            orbit.add((neg(conj(b)), conj(a)))  # right multiplication by j
            a, b = mul(a, neg(OMEGA)), mul(b, neg(OMEGA))
        assert len(orbit) == 12 and orbit <= all_q
        all_q -= orbit
        result.append(min(orbit))
    assert len(result) == n + 1
    return result


def trace(ell):
    # a_ell(E)= -sum_x Legendre(x^3+225).
    squares = {y * y % ell for y in range(1, ell)}
    xs = [(x**3 + 225) % ell for x in range(ell)]
    return sum(0 if z == 0 else (-1 if z in squares else 1) for z in xs)


class Kernel:
    def __init__(self, d):
        self.d = d
        self.rows = {}

    def impose(self, row):
        p = CHECK_FIELD
        r = [v % p for v in row]
        for i in sorted(self.rows):
            if r[i]:
                a, old = r[i], self.rows[i]
                r = [(x - a * y) % p for x, y in zip(r, old)]
        pivot = next((i for i, x in enumerate(r) if x), None)
        if pivot is not None:
            inv = pow(r[pivot], -1, p)
            self.rows[pivot] = [(x * inv) % p for x in r]

    def line(self):
        free = [i for i in range(self.d) if i not in self.rows]
        if len(free) != 1:
            return None
        v = [0] * self.d
        v[free[0]] = 1
        for i in sorted(self.rows, reverse=True):
            v[i] = -sum(a * b for a, b in zip(self.rows[i], v)) % CHECK_FIELD
        assert all(sum(a * b for a, b in zip(row, v)) % CHECK_FIELD == 0
                   for row in self.rows.values())
        return v


def main():
    l3, l5 = ProjectiveLines(9, 3), ProjectiveLines(5, 5)
    assert (len(l3.points), len(l5.points)) == (108, 20)
    reps, where = signed_orbits(l3, l5)
    d = len(reps)
    ker = Kernel(d)
    print("Projective states at 3 and 5:", len(l3.points), len(l5.points))
    print("Signed orbit variables:", d, "check prime:", CHECK_FIELD)
    for ell in GOOD_PRIMES:
        a_ell = trace(ell)
        rows = [[0] * d for _ in reps]
        for i in range(d):
            rows[i][i] = -a_ell
        for a, b in right_unit_reps(ell):
            # q inverse up to rational center is bar(a)-j b.
            g3 = l3.perm(red(conj(a), 9), red(neg(b), 9))
            g5 = l5.perm(red(conj(a), 5), red(neg(b), 5))
            sg2 = 1 if norm(a) % 2 else -1
            for i, (u, v) in enumerate(reps):
                target, sg = where[g3[u], g5[v]]
                if sg:
                    rows[i][target] += sg2 * sg
        for row in rows:
            ker.impose(row)
        print("Hecke", ell, "trace", a_ell, "remaining dimension", d-len(ker.rows))
        assert len(ker.rows) < d, "the actual original eigenspace must survive"
        solution = ker.line()
        if solution is not None:
            break
    assert solution is not None, "the prescribed primes did not isolate the line"

    def W(a, b):
        u = l3.point(conj(a), neg(b))
        v = l5.point(conj(a), neg(b))
        i, sg = where[u, v]
        return (sg * (1 if norm(a) % 2 else -1) * solution[i]) % CHECK_FIELD if sg else 0

    assert W(ONE, ZERO) == 0
    w = W(ONE, mul((2, 0), DELTA))
    w2 = W((2, 0), (3, 0))
    assert (w + w2) % CHECK_FIELD == 0
    print("W(1,2*delta), W(2,3) on the primitive check line:", w, w2)
    # Additional finite classes, printed whether or not the first family survives.
    for n in (13, 17, 19, 31, 37, 43, 49, 61, 67, 73, 79, 91, 97):
        groups = defaultdict(int)
        for a, b in all_generators(n):
            if a != ZERO and b != ZERO:
                groups[tuple(sorted((norm(a), norm(b))))] += W(a, b)
        print("Norm", n, "unordered coordinate-norm weight sums mod", CHECK_FIELD,
              sorted((k, v % CHECK_FIELD) for k, v in groups.items()))


if __name__ == "__main__":
    main()
