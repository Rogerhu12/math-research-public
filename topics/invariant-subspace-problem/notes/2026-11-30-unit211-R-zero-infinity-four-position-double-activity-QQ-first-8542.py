#!/usr/bin/env python3
"""Unique FIRST: true R=infinity / R=0 position equations plus the actual
double-activity quartic discriminant.  No pilot, no external coefficient input.
Fixed terminal target in each case: q^2 * S^20.  All outputs are small metadata.
"""
import time
START = time.monotonic()
import signal
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024 ** 3, 1024 ** 3))
signal.setitimer(signal.ITIMER_REAL, max(0.001, 120.0 - (time.monotonic() - START)))
import hashlib
import heapq
import itertools
import json
import sys
from fractions import Fraction

COUNTS = {
    "basis_insertions": 0, "spairs_processed": 0, "coprime_pairs_skipped": 0,
    "polynomial_reduction_steps": 0, "five_source_returns": 0,
    "ordinary_nine_plus_phase_returns": 0, "fixed_power_edges": 0,
}
NSEEDS = 5
POWER = 20

def emit(event, **data):
    out = {"event": event, "elapsedSeconds": time.monotonic() - START}
    out.update(data)
    print(json.dumps(out, sort_keys=True, separators=(",", ":")), flush=True)

def kc(a=0, b=0):
    return (Fraction(a), Fraction(b))

CZ = kc()
CO = kc(1)
CE = kc(0, 1)

def ca(a, b):
    return (a[0] + b[0], a[1] + b[1])

def cn(a):
    return (-a[0], -a[1])

def cm(a, b):
    # eta^2 = 3 eta - 3; the whole QQ quadratic field is retained.
    return (a[0] * b[0] - 3 * a[1] * b[1],
            a[0] * b[1] + a[1] * b[0] + 3 * a[1] * b[1])

def ci(a):
    if a == CZ:
        raise ZeroDivisionError("zero quadratic-field scalar")
    norm = a[0] * a[0] + 3 * a[0] * a[1] + 3 * a[1] * a[1]
    if not norm:
        raise ArithmeticError("quadratic-field constant norm vanished")
    return ((a[0] + 3 * a[1]) / norm, -a[1] / norm)

def cc(a):
    if isinstance(a, tuple) and len(a) == 2:
        return kc(a[0], a[1])
    return kc(a)

class Poly:
    __slots__ = ("n", "d")

    def __init__(self, n=2, data=None):
        self.n = n
        self.d = {}
        if data:
            for exponent, coefficient in data.items():
                exponent = tuple(exponent)
                if len(exponent) != n:
                    raise ValueError("polynomial dimension mismatch")
                coefficient = cc(coefficient)
                if coefficient != CZ:
                    self.d[exponent] = coefficient

    @staticmethod
    def const(value=0, n=2):
        value = cc(value)
        return Poly(n, {} if value == CZ else {(0,) * n: value})

    @staticmethod
    def mono(exponent, coefficient=CO):
        return Poly(len(exponent), {tuple(exponent): cc(coefficient)})

    def promote(self, other):
        if isinstance(other, Poly):
            if self.n != other.n:
                raise ValueError("polynomial dimensions differ")
            return other
        return Poly.const(other, self.n)

    def __bool__(self):
        return bool(self.d)

    def __eq__(self, other):
        other = self.promote(other)
        return self.d == other.d

    def __add__(self, other):
        other = self.promote(other)
        result = dict(self.d)
        for exponent, coefficient in other.d.items():
            value = ca(result.get(exponent, CZ), coefficient)
            if value == CZ:
                result.pop(exponent, None)
            else:
                result[exponent] = value
        return Poly(self.n, result)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.n, {e: cn(c) for e, c in self.d.items()})

    def __sub__(self, other):
        return self + (-self.promote(other))

    def __rsub__(self, other):
        return self.promote(other) - self

    def __mul__(self, other):
        other = self.promote(other)
        result = {}
        for e, c in self.d.items():
            for f, a in other.d.items():
                ef = tuple(x + y for x, y in zip(e, f))
                value = ca(result.get(ef, CZ), cm(c, a))
                if value == CZ:
                    result.pop(ef, None)
                else:
                    result[ef] = value
        return Poly(self.n, result)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        if isinstance(scalar, Poly):
            raise TypeError("only constant field division is authorized")
        return self * ci(cc(scalar))

    def __pow__(self, power):
        if not isinstance(power, int) or power < 0:
            raise ValueError("only nonnegative polynomial powers")
        result = Poly.const(1, self.n)
        base = self
        while power:
            if power & 1:
                result = result * base
            power //= 2
            if power:
                base = base * base
        return result

    def shift(self, exponent, coefficient=CO):
        exponent = tuple(exponent)
        if len(exponent) != self.n:
            raise ValueError("shift dimension mismatch")
        coefficient = cc(coefficient)
        if coefficient == CZ:
            return Poly(self.n)
        return Poly(self.n, {
            tuple(x + y for x, y in zip(e, exponent)): cm(c, coefficient)
            for e, c in self.d.items()
        })

    def extend(self, n):
        if n < self.n:
            raise ValueError("cannot truncate variables")
        return Poly(n, {e + (0,) * (n - self.n): c for e, c in self.d.items()})

    def part(self, index):
        return Poly(self.n, {e: kc(c[index]) for e, c in self.d.items() if c[index]})

    def ordinary(self):
        if any(min(e) < 0 for e in self.d):
            raise ArithmeticError("unpaid Laurent pole in ordinary object")
        return self

    def lead(self):
        if self.n != 2 or not self.d:
            raise ValueError("leading term requires a nonzero bivariate polynomial")
        # Fixed graded reverse lexicographic order, s > w.
        exponent = max(self.d, key=lambda e: (e[0] + e[1], e[0]))
        return exponent, self.d[exponent]

def zp(n=2):
    return Poly(n)

def one(n=2):
    return Poly.const(1, n)

def profile(p):
    digest = hashlib.sha256()
    digest.update(b"unit211-rends-qqeta-sparse-v1\n")
    digest.update((str(p.n) + "\n").encode())
    maxbits = 0
    for exponent in sorted(p.d):
        coefficient = p.d[exponent]
        row = list(exponent)
        for value in coefficient:
            row.extend((value.numerator, value.denominator))
            maxbits = max(maxbits, abs(value.numerator).bit_length(),
                          value.denominator.bit_length())
        digest.update((",".join(map(str, row)) + "\n").encode())
    return {
        "variables": p.n, "terms": len(p.d),
        "axisDegrees": [max((e[j] for e in p.d), default=-1) for j in range(p.n)],
        "totalDegree": max((sum(e) for e in p.d), default=-1),
        "maximumCoefficientBits": maxbits, "sha256": digest.hexdigest(),
    }

def profiles_hash(polynomials):
    small = [profile(p) for p in polynomials]
    digest = hashlib.sha256(
        json.dumps(small, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    return {"count": len(polynomials), "profilesSha256": digest, "profiles": small}

def exact_zero(p, message):
    if p:
        raise ArithmeticError(message)

def det(matrix):
    size = len(matrix)
    n = matrix[0][0].n
    result = zp(n)
    for permutation in itertools.permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i + 1, size))
        term = one(n)
        for i, j in enumerate(permutation):
            term = term * matrix[i][j]
        result = result - term if inversions & 1 else result + term
    return result

def adj_first_row(matrix):
    size = len(matrix)
    row = []
    for excluded_row in range(size):
        minor = [
            [matrix[i][j] for j in range(1, size)]
            for i in range(size) if i != excluded_row
        ]
        value = det(minor)
        row.append(-value if excluded_row & 1 else value)
    return row

def evaluate(coefficients, value):
    result = zp(value.n) if isinstance(value, Poly) else zp(coefficients[0].n)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result

def derivative(coefficients):
    return [coefficients[j] * j for j in range(1, len(coefficients))]

def uproduct(a, b):
    result = [zp(a[0].n) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] = result[i + j] + x * y
    return result

K_FIXED = [
    [0, 0, 0, 0, 5, -1],
    [0, 0, 0, -32, 5, -1],
    [0, 0, 54, -4, 5, 0],
    [0, -32, -4, -8, 0, 0],
    [5, 5, 5, 0, 0, 0],
    [-1, -1, 0, 0, 0, 0],
]

def mv(matrix, vector):
    return [sum((a * b for a, b in zip(row, vector)), zp(vector[0].n))
            for row in matrix]

def pairing(center, coefficients, shift=0):
    return sum((center[j + shift] * c for j, c in enumerate(coefficients)), zp())

def bezout_matrix(coefficients):
    gp = derivative(coefficients)
    matrix = [[zp() for _ in range(4)] for _ in range(4)]
    # Anti-symmetric numerator; only i > j is needed.
    for i in range(5):
        for j in range(i):
            first = coefficients[i] * gp[j] if j < len(gp) else zp()
            second = gp[i] * coefficients[j] if i < len(gp) else zp()
            coefficient = first - second
            for h in range(i - j):
                a, b = i - 1 - h, j + h
                matrix[a][b] = matrix[a][b] + coefficient
    return matrix

def resultant_monic_H_V(H, V):
    remainder = list(V)
    for degree in range(4, 1, -1):
        leading = remainder[degree]
        for j in range(3):
            remainder[degree - 2 + j] = remainder[degree - 2 + j] - leading * H[j]
    for degree in (2, 3, 4):
        exact_zero(remainder[degree], "monic H division failed")
    a, b = remainder[0], remainder[1]
    return a * a - H[1] * a * b + H[0] * b * b

def build_case(name):
    s = Poly.mono((1, 0))
    w = Poly.mono((0, 1))
    wi = Poly.mono((0, -1))
    eta = Poly.const(CE)
    q = w * w
    u = [zp() for _ in range(6)]
    n = [zp() for _ in range(6)]

    if name == "R_infinity":
        t = s + w
        auxiliary = s * (w + 1) + w
        u[0], u[1], u[2] = -wi / 5, wi / 5, one() / 5
        u[3] = -auxiliary * wi / 5
        n[0] = (17 * (s - 2) * w - 8 * (s - 4)) * wi ** 2 / 25
        n[1] = -1 - n[0]
        n[2] = s - w * n[0]
        n[3] = t - s * s + auxiliary * n[0]
        g3 = 5 * n[2] - 6
        g1 = -32 * n[3]
        g0 = g1 + 32 * u[3]
        g2 = 32 * n[0] - 9 * g3 / 5 + Fraction(136, 5) - 8 * n[3]
        g = [g0, g1, g2, g3, one()]
        n[4] = (32 * n[0] - 36 * n[3] - 63 * n[2] + 38) / 5
        n[5] = 5 * n[4] + 32 * n[3] - 32 * u[3]
        u[4] = (32 * n[0] - 9 * n[2] - 8 * n[3] + 4 * u[3]) / 5 + Fraction(136, 25)
        u[5] = 5 * u[4] + 32 * n[3] - 32 * u[3]
        V = [Poly.const(x) for x in (6, 38, 63, 36, 5)]
        matrix = K_FIXED
        factor = [one(), one()]
        zvalue = Fraction(-1)
        label = "d"
    elif name == "R_zero":
        t = (w - s) / 5
        auxiliary = s * w - t
        u[1] = wi / 32
        u[0], u[2], u[3] = 5 * u[1], -one() / 32, auxiliary * wi / 32
        n[1] = ((172 - 270 * s - 5120 * t) * w + 270 * t - 25) * wi ** 2 / 1024
        n[0] = 5 * n[1] + 5
        n[2] = -w * n[1] - 5 * t
        n[3] = auxiliary * n[1] + 5 * s * t
        old1 = 5 * u[1] + 54 * u[3] + Fraction(1, 8)
        old3 = 5 * n[3]
        old4 = u[3] - n[3]
        old2 = u[1] + 54 * old4 / 5 - (1 - old1) / 8 - n[1]
        g = [old4, old3, old2, old1, one()]
        u[4] = -old2 / 32 - old3 / 40 - old4 / 8 + Fraction(1, 128)
        u[5] = -old4 - u[4]
        n[4] = (5 * old3 - old2) / 32 - old3 / 40 + (6 - 5 * old1) / 128
        n[5] = -old4 - n[4]
        V = [Poly.const(x) for x in (-6, 155, -1260, 3975, -4000)]
        matrix = [list(reversed(row)) for row in reversed(K_FIXED)]
        factor = [one(), Poly.const(-5)]
        zvalue = Fraction(1, 5)
        label = "D"
    else:
        raise ValueError("unregistered endpoint")

    H = [t, s, one()]
    v0, v1 = V[4], V[3]
    canonical_correction = uproduct(H, [zp(), v1 - v0 * s, v0])
    Fcan = [V[j] - eta * canonical_correction[j] for j in range(5)]
    E0 = t * n[2] + s * n[3] + n[4]
    du = t * u[2] + s * u[3] + u[4]
    eu = t * u[3] + s * u[4] + u[5]
    dn = t * n[3] + s * n[4] + n[5]
    su, tu, tn = pairing(u, V), pairing(u, V, 1), pairing(n, V, 1)
    errors = [
        E0, su - eta * v0 * du, tn - eta * v0 * dn,
        tu - eta * (v0 * eu + (v1 - v0 * s) * du),
    ]

    actual_u = mv(matrix, u)
    actual_n = mv(matrix, n)
    wanted_u = g + [zp()]
    wanted_n = uproduct(g, factor)
    for x, y in zip(actual_u, wanted_u):
        exact_zero(x - y, "fixed K first-center identity failed")
    for x, y in zip(actual_n, wanted_n):
        exact_zero(x - y, "fixed K second-center identity failed")
    for center in (u, n):
        for shift in (0, 1):
            exact_zero(pairing(center, H, shift), "actual H kernel source failed")

    raw_rows = [
        E0, pairing(u, Fcan), pairing(n, Fcan, 1), pairing(u, Fcan, 1)
    ]
    correction = eta * (v1 - v0 * s)
    exact_zero(errors[0] - raw_rows[0], "E0 source mismatch")
    exact_zero(errors[1] - raw_rows[1], "E1 source mismatch")
    exact_zero(errors[2] - raw_rows[2] - correction * raw_rows[0],
               "E2 actual row correction failed")
    exact_zero(errors[3] - raw_rows[3], "E3 source mismatch")
    exact_zero(pairing(n, Fcan) + eta * v0 * E0, "second YF row failed")
    exact_zero(Fcan[4] - v0 * (1 - eta), "actual pencil head failed")

    G = [(q * a).ordinary() for a in g]
    matrix_B = bezout_matrix(G)
    determinant_B = det(matrix_B)
    disc_G = determinant_B.shift((0, -4)).ordinary()
    exact_zero(determinant_B - q * q * disc_G, "Bezout discriminant scaling failed")
    adjrow = adj_first_row(matrix_B)
    for j in range(4):
        value = sum((adjrow[i] * matrix_B[i][j] for i in range(4)), zp())
        exact_zero(value - (determinant_B if j == 0 else zp()),
                   "actual Bezout adjugate row failed")

    J = resultant_monic_H_V(H, V).ordinary()
    GZ = evaluate(G, zvalue).ordinary()
    support = (w * GZ * J).ordinary()
    if not support:
        raise ArithmeticError("literal old support is identically zero before quotient")

    seeds = [(q * e).ordinary() for e in errors] + [disc_G]
    rows = [(q * e).ordinary() for e in raw_rows]
    for p in seeds + rows + G + [J, GZ, support]:
        p.ordinary()

    # Actual five defining coefficients of G=q(T-A)^2(T-B)(T-C).
    NN = 5  # s,w,A,B,C; eta is kept as the coefficient-field generator.
    AA = Poly.mono((0, 0, 1, 0, 0))
    BB = Poly.mono((0, 0, 0, 1, 0))
    CC = Poly.mono((0, 0, 0, 0, 1))
    factor_coeff = [
        AA * AA * BB * CC,
        -(AA * AA * (BB + CC) + 2 * AA * BB * CC),
        AA * AA + 2 * AA * (BB + CC) + BB * CC,
        -(2 * AA + BB + CC),
        one(NN),
    ]
    definitions = [G[j].extend(NN) - q.extend(NN) * factor_coeff[j] for j in range(5)]
    Gp = derivative(G)
    dvector, evector = [], []
    for j in range(4):
        dvector.append(sum(
            (G[i].extend(NN) * AA ** (i - j - 1) for i in range(j + 1, 5)), zp(NN)))
        evector.append(sum(
            (Gp[i].extend(NN) * AA ** (i - j - 1) for i in range(j + 1, 4)), zp(NN)))
    alpha = sum((adjrow[j].extend(NN) * evector[j] for j in range(4)), zp(NN))
    beta = sum((adjrow[j].extend(NN) * dvector[j] for j in range(4)), zp(NN))
    GA = evaluate([x.extend(NN) for x in G], AA)
    GPA = evaluate([x.extend(NN) for x in Gp], AA)
    exact_zero(determinant_B.extend(NN) - beta * GPA + alpha * GA,
               "ordinary discriminant-to-double-activity return failed")
    exact_zero(GA - sum((definitions[j] * AA ** j for j in range(5)), zp(NN)),
               "double-factor value definition return failed")
    exact_zero(GPA - sum((j * definitions[j] * AA ** (j - 1) for j in range(1, 5)), zp(NN)),
               "double-factor derivative definition return failed")

    data = dict(name=name, wlabel=label, q=q, seeds=seeds, rows=rows,
                correction=correction, G=G, definitions=definitions,
                alpha=alpha, beta=beta, A=AA, support=support)
    emit("all_five_original_inputs_and_support_complete", case=name,
         coefficientAlgebra="QQ[eta]/(eta^2-3eta+3)", variables=["s", label],
         seedOrder=["E0", "E1", "E2", "E3", "Disc(G)"],
         seeds=profiles_hash(seeds), actualQuartic=profiles_hash(G),
         discriminant=profile(disc_G), bezoutAdjugate=profiles_hash(adjrow),
         supportAtoms={"w": profile(w), "G_at_Z": profile(GZ), "Res_H_V": profile(J)},
         support=profile(support), fixedKRows=12, originalKernelRows=4,
         originalDefinitionCoefficients=5, target="q^2*S^20",
         maximumAllowedOrdinaryQuotientLengthOverKeta=20)
    return data

def empty_labels():
    return [zp() for _ in range(NSEEDS)]

def labels_add(a, b):
    return [x + y for x, y in zip(a, b)]

def labels_sub(a, b):
    return [x - y for x, y in zip(a, b)]

def labels_mul(a, p):
    return [x * p for x in a]

def verify_five(target, labels, seeds):
    exact_zero(target - sum((a * f for a, f in zip(labels, seeds)), zp()),
               "ordinary five-source representation failed")
    COUNTS["five_source_returns"] += 1

def mon_divides(a, b):
    return a[0] <= b[0] and a[1] <= b[1]

def divide_by_basis(polynomial, basis):
    work = polynomial
    remainder = zp()
    used = empty_labels()
    while work:
        exponent, coefficient = work.lead()
        chosen = None
        for entry in basis:
            lm = entry["lm"]
            if mon_divides(lm, exponent):
                chosen = entry
                break
        if chosen is None:
            term = Poly.mono(exponent, coefficient)
            remainder = remainder + term
            work = work - term
            continue
        difference = (exponent[0] - chosen["lm"][0],
                      exponent[1] - chosen["lm"][1])
        multiplier = Poly.mono(difference, coefficient)
        work = work - multiplier * chosen["poly"]
        used = labels_add(used, labels_mul(chosen["labels"], multiplier))
        COUNTS["polynomial_reduction_steps"] += 1
    return remainder, used

def buchberger(data):
    seeds = data["seeds"]
    basis = []
    queue = []

    def add(polynomial, labels):
        remainder, used = divide_by_basis(polynomial, basis)
        newlabels = labels_sub(labels, used)
        if not remainder:
            verify_five(zp(), newlabels, seeds)
            return False
        lm, lc = remainder.lead()
        scale = ci(lc)
        remainder = remainder * scale
        newlabels = labels_mul(newlabels, Poly.const(scale))
        verify_five(remainder, newlabels, seeds)
        index = len(basis)
        entry = {"poly": remainder, "labels": newlabels, "lm": lm}
        basis.append(entry)
        for i in range(index):
            old = basis[i]["lm"]
            lcm = (max(old[0], lm[0]), max(old[1], lm[1]))
            heapq.heappush(queue, (sum(lcm), -lcm[0], i, index))
        COUNTS["basis_insertions"] += 1
        emit("fixed_buchberger_basis_insert", case=data["name"], index=index,
             polynomial=profile(remainder), pendingPairs=len(queue))
        return lm == (0, 0)

    # All five seeds in both endpoints have already been constructed.
    for i, polynomial in enumerate(seeds):
        labels = empty_labels()
        labels[i] = one()
        if add(polynomial, labels):
            emit("stronger_intermediate_one_obtained", case=data["name"],
                 fixedTerminalTargetUnchanged="q^2*S^20", basisCount=len(basis))
            return basis

    while queue:
        _, _, i, j = heapq.heappop(queue)
        left, right = basis[i], basis[j]
        a, b = left["lm"], right["lm"]
        if min(a[0], b[0]) == 0 and min(a[1], b[1]) == 0:
            COUNTS["coprime_pairs_skipped"] += 1
            continue
        lcm = (max(a[0], b[0]), max(a[1], b[1]))
        x = Poly.mono((lcm[0] - a[0], lcm[1] - a[1]))
        y = Poly.mono((lcm[0] - b[0], lcm[1] - b[1]))
        polynomial = x * left["poly"] - y * right["poly"]
        labels = labels_sub(labels_mul(left["labels"], x),
                            labels_mul(right["labels"], y))
        COUNTS["spairs_processed"] += 1
        if add(polynomial, labels):
            emit("stronger_intermediate_one_obtained", case=data["name"],
                 fixedTerminalTargetUnchanged="q^2*S^20", basisCount=len(basis))
            return basis
    return basis

def quotient_basis(basis):
    if any(entry["lm"] == (0, 0) for entry in basis):
        return []
    s_heads = [entry["lm"][0] for entry in basis if entry["lm"][1] == 0]
    w_heads = [entry["lm"][1] for entry in basis if entry["lm"][0] == 0]
    if not s_heads or not w_heads:
        raise ArithmeticError("whole bivariate quotient is not verified finite")
    a, b = min(s_heads), min(w_heads)
    if a > 20 or b > 20:
        raise ArithmeticError("whole quotient exceeds proved position bound")
    standard = [
        (i, j) for i in range(a) for j in range(b)
        if not any(mon_divides(entry["lm"], (i, j)) for entry in basis)
    ]
    standard.sort(key=lambda e: (sum(e), e[0]))
    if len(standard) > 20:
        raise ArithmeticError("whole quotient length exceeds twenty")
    return standard

def ordinary_return(data, target, labels, stage):
    """Actual polynomial identity in QQ[eta,s,w,A,B,C], with nine original
    rows plus Phi.  Eta inverses have already been reduced in the whole field;
    the final Phi remainder is nevertheless explicitly verified over QQ.
    """
    verify_five(target, labels, data["seeds"])
    q2 = data["q"] * data["q"]
    c = data["correction"]
    rowtags = [
        q2 * (labels[0] + c * labels[2]),
        q2 * labels[1], q2 * labels[2], q2 * labels[3],
    ]
    A = data["A"]
    ld = labels[4].extend(5)
    definitiontags = []
    for j in range(5):
        tag = -ld * data["alpha"] * A ** j
        if j:
            tag = tag + j * ld * data["beta"] * A ** (j - 1)
        definitiontags.append(tag)
    tags = [p.extend(5) for p in rowtags] + definitiontags
    sources = [p.extend(5) for p in data["rows"]] + data["definitions"]
    whole_target = (q2 * target).extend(5)
    exact_zero(whole_target - sum((a * f for a, f in zip(tags, sources)), zp(5)),
               "nine original rows failed before ordinary eta lift")

    rhs0, rhs1, rhs2 = zp(5), zp(5), zp(5)
    for tag, source in zip(tags, sources):
        a, b = tag.part(0), tag.part(1)
        c0, d0 = source.part(0), source.part(1)
        rhs0 = rhs0 + a * c0
        rhs1 = rhs1 + a * d0 + b * c0
        rhs2 = rhs2 + b * d0
    diff0 = whole_target.part(0) - rhs0
    diff1 = whole_target.part(1) - rhs1
    phase_multiplier = -rhs2
    exact_zero(diff0 - 3 * phase_multiplier, "ordinary eta constant remainder failed")
    exact_zero(diff1 + 3 * phase_multiplier, "ordinary eta linear remainder failed")
    for p in tags + sources + [whole_target, phase_multiplier]:
        p.ordinary()
    COUNTS["ordinary_nine_plus_phase_returns"] += 1
    certificate = {
        "stage": stage, "target": profile(whole_target),
        "ordinaryNineMultipliers": profiles_hash(tags),
        "ordinaryPhiMultiplier": profile(phase_multiplier),
        "sources": "four_actual_position_rows_and_five_G_minus_q_double_factor_coefficients",
        "ordinaryQQReturn": True,
    }
    emit("ordinary_nine_plus_phase_return", case=data["name"], **certificate)
    return {
        "stage": stage, "targetSha256": certificate["target"]["sha256"],
        "multiplierProfilesSha256": certificate["ordinaryNineMultipliers"]["profilesSha256"],
        "phiMultiplierSha256": certificate["ordinaryPhiMultiplier"]["sha256"],
    }

def run_case(data):
    basis = buchberger(data)
    # Original generators must reduce to zero in the completed whole ideal.
    for original in data["seeds"]:
        remainder, labels = divide_by_basis(original, basis)
        exact_zero(remainder, "an original seed survived the completed basis")
        verify_five(original, labels, data["seeds"])
    standard = quotient_basis(basis)
    emit("whole_bivariate_ideal_complete", case=data["name"],
         basis=profiles_hash([entry["poly"] for entry in basis]),
         quotientLengthOverKeta=len(standard),
         etaDegree=2, rootSelection=False, parameterHeadInversions=0,
         fixedTarget="q^2*S^20")

    remainder_one, labels_one = divide_by_basis(one(), basis)
    support_profile = profile(data["support"])
    edges = []
    if not remainder_one:
        edge = ordinary_return(data, one(), labels_one, "intermediate_one")
        edges.append(edge)
        dag = {
            "protocol": "ordinary-common-positive-multiplier-v1",
            "terminalTarget": "q^2*S^20", "commonMultiplier": {
                "basePolynomialSha256": support_profile["sha256"], "power": POWER
            },
            "verifiedBaseIdentity": edge,
        }
        closed = True
        last_remainder = zp()
    else:
        previous = one()
        for i in range(1, POWER + 1):
            multiplied = data["support"] * previous
            next_remainder, labels = divide_by_basis(multiplied, basis)
            edge_target = multiplied - next_remainder
            edge = ordinary_return(data, edge_target, labels, "fixed_power_edge_" + str(i))
            edges.append(edge)
            COUNTS["fixed_power_edges"] += 1
            previous = next_remainder
        last_remainder = previous
        closed = not last_remainder
        dag = {
            "protocol": "ordinary-fixed-twenty-step-telescope-v1",
            "terminalTarget": "q^2*S^20",
            "actualCertifiedDifference": "q^2*(S^20-r20)",
            "supportPolynomialSha256": support_profile["sha256"],
            "edgeOrder": list(range(1, POWER + 1)),
            "edgeCommonMultipliers": ["S^" + str(POWER - i) for i in range(1, POWER + 1)],
            "verifiedEdges": edges,
            "lastRemainder": profile(last_remainder),
        }
    dag_bytes = json.dumps(dag, sort_keys=True, separators=(",", ":")).encode()
    emit("endpoint_terminal", case=data["name"],
         fixedTarget="q^2*S^20", targetIsLiteralOldUnit=True,
         fixedTargetReturned=closed, ordinarySourceCount=9,
         extraOrdinaryPhaseSource=True,
         certificateDagSha256=hashlib.sha256(dag_bytes).hexdigest(),
         certificateDagProtocol=dag["protocol"],
         actualVerifiedEdgeCount=len(edges),
         support=support_profile, lastRemainder=profile(last_remainder),
         quotientLengthOverKeta=len(standard),
         wholeEtaAlgebraRetained=True, allPositionMultiplicityRetained=True,
         retainedWholeQuotient=not closed)
    return closed

def main():
    emit("first_start", sourceProtocol="unit211-rends-position-discriminant-first-v1",
         innerBudgetSeconds=120, memoryBytes=1024 ** 3,
         caseOrder=["R_infinity", "R_zero"],
         mathematicalPreflights=0, fixedPower=POWER,
         externalCoefficientDependencies=0)
    # Both complete sets of new inputs precede any ideal computation.
    cases = [build_case("R_infinity"), build_case("R_zero")]
    results = {}
    for data in cases:
        results[data["name"]] = run_case(data)
    emit("final", closedEndpoints=results,
         bothOriginalEndpointFacesExcluded=all(results.values()),
         stillOpenBeyondTheseEndpoints=True,
         allUnreturnedWorkFrozen=True, counts=COUNTS)

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        emit("stopped_without_retry", errorType=type(exc).__name__,
             detail=str(exc)[:180], allUnreturnedWorkFrozen=True, counts=COUNTS)
        raise
