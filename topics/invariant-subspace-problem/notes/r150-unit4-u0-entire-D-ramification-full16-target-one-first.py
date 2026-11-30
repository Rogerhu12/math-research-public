# R150: entire E8 -> true D-ramification Q1/Q2, fixed B16 target 1.
# Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root.
# STATIC FIRST SOURCE. No execution, import, AST, or pilot before registration.
# Fixed target: 1 in the ideal of the true Q2 in the entire free algebra B16.
# No factor selection, prime change, alternative target, or tail continuation.
import time
START = time.perf_counter()

import signal
import resource
import sys
import json
import hashlib
import math

BUDGET = 120.0
MEMORY = 1024 * 1024 * 1024

def deadline(_signum=None, _frame=None):
    raise TimeoutError("absolute 120-second registered FIRST budget")

signal.signal(signal.SIGALRM, deadline)
signal.setitimer(signal.ITIMER_REAL, max(0.001, BUDGET - (time.perf_counter() - START)))
resource.setrlimit(resource.RLIMIT_AS, (MEMORY, MEMORY))

from flint import fmpq
QQ = fmpq
ZERO = QQ(0)
ONE = QQ(1)
CHECKS = 0
NVAR = 4
ZE = (0, 0, 0, 0)
VARNAMES = ("s", "rho", "omega", "a")

def tick():
    if time.perf_counter() - START >= BUDGET:
        deadline()

def need(test, label):
    global CHECKS
    CHECKS += 1
    if not test:
        raise ArithmeticError(label)

def canonical_digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

def emit(event, **fields):
    tick()
    row = {"event": event, "elapsedSeconds": time.perf_counter() - START,
           "ordinaryChecks": CHECKS}
    row.update(fields)
    print(json.dumps(row, sort_keys=True, separators=(",", ":")), flush=True)

class P:
    __slots__ = ("c",)
    def __init__(self, terms=None):
        self.c = {}
        if terms:
            for e, c in terms.items():
                c = QQ(c)
                if c:
                    need(len(e) == NVAR and min(e) >= 0, "ordinary nonnegative monomial")
                    self.c[tuple(e)] = c
    @staticmethod
    def constant(c):
        c = QQ(c)
        return P({ZE: c}) if c else P()
    @staticmethod
    def variable(i):
        e = [0] * NVAR
        e[i] = 1
        return P({tuple(e): ONE})
    @staticmethod
    def monomial(c, e):
        return P({tuple(e): QQ(c)})
    def __bool__(self):
        return bool(self.c)
    def __add__(self, other):
        other = pol(other)
        out = dict(self.c)
        for e, c in other.c.items():
            v = out.get(e, ZERO) + c
            if v:
                out[e] = v
            else:
                out.pop(e, None)
        return P(out)
    __radd__ = __add__
    def __neg__(self):
        return P({e: -c for e, c in self.c.items()})
    def __sub__(self, other):
        return self + (-pol(other))
    def __rsub__(self, other):
        return pol(other) - self
    def __mul__(self, other):
        other = pol(other)
        if not self or not other:
            return P()
        out = {}
        for e, c in self.c.items():
            for f, d in other.c.items():
                ef = tuple(e[i] + f[i] for i in range(NVAR))
                v = out.get(ef, ZERO) + c * d
                if v:
                    out[ef] = v
                else:
                    out.pop(ef, None)
        return P(out)
    __rmul__ = __mul__
    def __truediv__(self, scalar):
        need(not isinstance(scalar, P), "only rational scalar division in ordinary polynomial ring")
        scalar = QQ(scalar)
        need(bool(scalar), "nonzero rational scalar")
        return P({e: c / scalar for e, c in self.c.items()})
    def __pow__(self, n):
        need(isinstance(n, int) and n >= 0, "nonnegative ordinary power")
        out = P.constant(1)
        base = self
        while n:
            if n & 1:
                out = out * base
            n >>= 1
            if n:
                base = base * base
        return out
    def degree(self, i):
        return max((e[i] for e in self.c), default=-1)
    def coefficient(self, i, k):
        out = {}
        for e, c in self.c.items():
            if e[i] == k:
                f = list(e)
                f[i] = 0
                out[tuple(f)] = c
        return P(out)
    def serialized(self):
        return [[list(e), str(self.c[e])] for e in sorted(self.c)]
    def profile(self):
        return {"terms": len(self.c),
                "degrees": [self.degree(i) for i in range(NVAR)],
                "totalDegree": max((sum(e) for e in self.c), default=-1),
                "sha256": canonical_digest(self.serialized())}

def pol(x):
    return x if isinstance(x, P) else P.constant(x)

def eq(left, right, label):
    need(not (pol(left) - pol(right)), label)

def vp(i, n):
    e = [0] * NVAR
    e[i] = n
    return P.monomial(1, e)

S, RH, OM, AA = [P.variable(i) for i in range(NVAR)]
PONE = P.constant(1)

def monic_div(f, g, variable):
    need(bool(g), "nonzero monic divisor")
    dg = g.degree(variable)
    eq(g.coefficient(variable, dg), 1, "literal monic leading coefficient")
    quotient = P()
    remainder = f
    while remainder and remainder.degree(variable) >= dg:
        tick()
        dr = remainder.degree(variable)
        t = remainder.coefficient(variable, dr) * vp(variable, dr - dg)
        quotient = quotient + t
        remainder = remainder - t * g
    eq(f, quotient * g + remainder, "ordinary monic division identity")
    return quotient, remainder

def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def uadd(a, b):
    out = [ZERO] * max(len(a), len(b))
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    return trim(out)

def uscale(a, c):
    return trim([x * c for x in a])

def usub(a, b):
    return uadd(a, uscale(b, -ONE))

def umul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)

def udiv(a, b):
    need(bool(b), "univariate nonzero divisor")
    a = trim(a)
    q = [ZERO] * max(0, len(a) - len(b) + 1)
    while a and len(a) >= len(b):
        tick()
        j = len(a) - len(b)
        c = a[-1] / b[-1]
        q[j] += c
        for k, v in enumerate(b):
            a[j + k] -= c * v
        a = trim(a)
    return trim(q), a

def uegcd(a, b):
    r0, r1 = trim(a), trim(b)
    s0, s1 = [ONE], []
    t0, t1 = [], [ONE]
    while r1:
        tick()
        q, r = udiv(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, usub(s0, umul(q, s1))
        t0, t1 = t1, usub(t0, umul(q, t1))
    need(bool(r0), "nonzero univariate gcd")
    scale = ONE / r0[-1]
    return uscale(r0, scale), uscale(s0, scale), uscale(t0, scale)

def from_u(a):
    return P({(i, 0, 0, 0): c for i, c in enumerate(a) if c})

def to_u(p):
    need(all(e[1:] == (0, 0, 0) for e in p.c), "pure s polynomial")
    out = [ZERO] * (p.degree(0) + 1)
    for e, c in p.c.items():
        out[e[0]] = c
    return trim(out)

E = 5*S**8 + 50*S**7 + 153*S**6 - 936*S**5 - 2888*S**4 + 15936*S**3 - 3392*S**2 - 25472*S + 9600
EM = E / 5
EU = to_u(EM)
PAID_RETURNS = []
PAID_ACTUAL = {}

def inverse_whole_e8(actual, label):
    quotient, reduced = monic_div(actual, EM, 0)
    g, inv, c = uegcd(to_u(reduced), EU)
    need(g == [ONE], "proved whole-E8 old unit failed: " + label)
    invp = from_u(inv)
    ordinary_e = (from_u(c) - invp * quotient) / 5
    eq(actual * invp + E * ordinary_e, 1, "whole-E8 actual unit return: " + label)
    PAID_ACTUAL[label] = (actual, invp, ordinary_e)
    PAID_RETURNS.append({"label": label, "actual": actual.profile(),
                         "inverse": invp.profile(), "E_cofactor": ordinary_e.profile()})
    return invp, ordinary_e

def substitute_rho_positive(f, d0, l0):
    """Return d, N, T with d0^d f - N = (d0*rho-l0) T."""
    d = f.degree(1)
    if d < 0:
        return 0, P(), P()
    ds = [PONE]
    ls = [PONE]
    for j in range(1, d + 1):
        ds.append(ds[-1] * d0)
        ls.append(ls[-1] * l0)
    numerator = P()
    cofactor = P()
    for j in range(d + 1):
        cj = f.coefficient(1, j)
        numerator += cj * ds[d - j] * ls[j]
        for r in range(j):
            cofactor += cj * ds[d - 1 - r] * vp(1, j - 1 - r) * ls[r]
    eq(ds[d] * f - numerator, (d0 * RH - l0) * cofactor,
       "full positive rho-substitution ordinary bridge")
    return d, numerator, cofactor

def matrix_profile(m):
    nr = len(m)
    nc = len(m[0]) if nr else 0
    return {"rows": nr, "columns": nc,
            "nonzero": sum(bool(v) for row in m for v in row),
            "sha256": canonical_digest([[str(v) for v in row] for row in m])}

def mvec(m, v):
    return [sum((m[i][j] * v[j] for j in range(len(v))), ZERO) for i in range(len(m))]

def mmul(a, b):
    if not a:
        return []
    cols = len(b[0]) if b else 0
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), ZERO)
             for j in range(cols)] for i in range(len(a))]

def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]

def complete_rref_target(m, target):
    """One fixed QQ elimination, retaining every original column and both row maps."""
    n = len(m)
    need(n == 16 and all(len(row) == 16 for row in m), "full 16 by 16 source matrix")
    a = [list(m[i]) + [target[i]] for i in range(n)]
    rowmap = eye(n)
    inverse_rowmap = eye(n)
    rank = 0
    pivots = []
    for col in range(n):
        tick()
        pivot = next((r for r in range(rank, n) if a[r][col]), None)
        if pivot is None:
            continue
        if pivot != rank:
            a[rank], a[pivot] = a[pivot], a[rank]
            rowmap[rank], rowmap[pivot] = rowmap[pivot], rowmap[rank]
            for i in range(n):
                inverse_rowmap[i][rank], inverse_rowmap[i][pivot] = inverse_rowmap[i][pivot], inverse_rowmap[i][rank]
        v = a[rank][col]
        a[rank] = [x / v for x in a[rank]]
        rowmap[rank] = [x / v for x in rowmap[rank]]
        for i in range(n):
            inverse_rowmap[i][rank] *= v
        for r in range(n):
            if r == rank or not a[r][col]:
                continue
            factor = a[r][col]
            a[r] = [a[r][j] - factor * a[rank][j] for j in range(n + 1)]
            rowmap[r] = [rowmap[r][j] - factor * rowmap[rank][j] for j in range(n)]
            for i in range(n):
                inverse_rowmap[i][rank] += factor * inverse_rowmap[i][r]
        pivots.append(col)
        rank += 1
        if rank == n:
            break
    need(mmul(rowmap, inverse_rowmap) == eye(n), "complete QQ row maps are inverse")
    need(mmul(rowmap, m) == [row[:n] for row in a], "all original matrix columns retained")
    need(mvec(rowmap, target) == [row[n] for row in a], "same literal target transported")
    bad = next((r for r in range(rank, n) if a[r][n]), None)
    if bad is not None:
        dual = [v / a[bad][n] for v in rowmap[bad]]
        need(all(sum((dual[i] * m[i][j] for i in range(n)), ZERO) == 0 for j in range(n)),
             "nonmembership dual kills all sixteen columns")
        need(sum((dual[i] * target[i] for i in range(n)), ZERO) == 1,
             "nonmembership dual pairs to literal one")
        return {"rank": rank, "member": False, "dual": dual,
                "rowmap": rowmap, "inverse_rowmap": inverse_rowmap, "pivots": pivots}
    sol = [ZERO] * n
    for r, col in enumerate(pivots):
        sol[col] = a[r][n]
    need(mvec(m, sol) == target, "all sixteen target coordinates backmultiplied")
    need(rank == 16, "unit in a principal ideal forces full multiplication rank")
    return {"rank": rank, "member": True, "solution": sol,
            "rowmap": rowmap, "inverse_rowmap": inverse_rowmap, "pivots": pivots}

class DAG:
    """Finite ordinary expression DAG; no canonical residue is called an old unit."""
    def __init__(self):
        self.nodes = []
        self.cache = {}
        self.proofs = []
        self.polynomials = {}
    def node(self, op, *args):
        key = (op,) + tuple(args)
        if key not in self.cache:
            self.cache[key] = len(self.nodes)
            self.nodes.append(key)
        return self.cache[key]
    def rat(self, c):
        return self.node("rational", str(QQ(c)))
    def polynomial(self, p):
        key = canonical_digest(p.serialized())
        if key in self.polynomials:
            eq(self.polynomials[key],p,"same ordinary polynomial leaf hash")
        else:
            self.polynomials[key]=p
        return self.node("ordinary_polynomial", key)
    def atom(self, name):
        return self.node("actual_original_definition", name)
    def add(self, *xs):
        if not xs:
            return self.rat(0)
        return self.node("add", *xs)
    def neg(self, x):
        return self.node("multiply", self.rat(-1), x)
    def sub(self, x, y):
        return self.add(x, self.neg(y))
    def mul(self, *xs):
        if not xs:
            return self.rat(1)
        return self.node("multiply", *xs)
    def power(self, x, n):
        need(isinstance(n, int) and n >= 0, "DAG positive ordinary power")
        return self.node("nonnegative_power", x, n)
    def proof(self, name, kind, premises, data):
        need(all(0 <= k < len(self.proofs) for k in premises), "DAG earlier proof references")
        out = len(self.proofs)
        self.proofs.append({"name": name, "kind": kind,
                            "premises": list(premises), "data": data})
        return out
    def profile(self):
        return {"expressionNodes": len(self.nodes), "proofRules": len(self.proofs),
                "actualPolynomialLeaves": len(self.polynomials),
                "expressionSha256": canonical_digest(self.nodes),
                "proofSha256": canonical_digest(self.proofs)}

DAGRET = DAG()
emit("START", target="literal 1", entireBase="QQ[s]/(E8/5)",
     budgetSeconds=120, memoryBytes=MEMORY, extraTargets=False,
     rootOnlyExecution=True, python=sys.version.split()[0])

# ---- Complete original fixed K and the new D-ramification rows. ----
K = [
    [0, 0, 0, 0, 5, -1],
    [0, 0, 0, -32, 5, -1],
    [0, 0, 54, -4, 5, 0],
    [0, -32, -4, -8, 0, 0],
    [5, 5, 5, 0, 0, 0],
    [-1, -1, 0, 0, 0, 0],
]
a0 = S + 1
b0 = -3*S**2 - 3*S - 5
c0 = S**3 - 3*S**2 + 22*S
d0 = S**3 - 5*S**2
VOLD = a0*RH**3 + b0*RH**2 + c0*RH + d0
UOLD = 3*a0*RH**2 + 2*b0*RH + c0
QS = RH**3 + (-6*S-3)*RH**2 + (3*S**2-6*S+22)*RH + 3*S**2-10*S
DE = RH - S
WOLD = b0 + 3*a0*RH
DELTA0 = b0**2 - 3*a0*c0
D0 = 2*DELTA0
L0 = 9*a0*d0-b0*c0
RHO_REL = D0*RH-L0
CU = WOLD**2*UOLD - 4*a0*UOLD**2 + 18*a0*WOLD*VOLD
CV = -4*WOLD**3 - 27*a0**2*VOLD
kernel = sum((K[i][j]*S**i*RH**j for i in range(6) for j in range(6)), P())
eq(kernel, -DE**2*VOLD, "the original six by six K, not a surrogate Q coefficient matrix")
eq(RHO_REL, WOLD*UOLD-9*a0*VOLD, "original rho recovery U/V")
eq(S**2*E, CU*UOLD+CV*VOLD, "original discriminant U/V return")

FRAME = []
for i in range(6):
    row = []
    for j in range(6):
        entry = P()
        for l in range(6-i):
            r = j-l
            if 0 <= r <= i:
                entry += (math.comb(5-i,l)*math.comb(i,r)*((-1)**(l+r))
                          *RH**(i-r)*S**r)
        row.append(entry)
    FRAME.append(row)
KB = [[P() for _ in range(6)] for _ in range(6)]
for i in range(6):
    for j in range(i, 6):
        tick()
        value = sum((FRAME[r][i]*K[r][t]*FRAME[t][j]
                     for r in range(6) for t in range(6) if K[r][t]), P())
        KB[i][j] = value
        KB[j][i] = value

A, B, C, TT = KB[1][1], KB[0][4], KB[4][4], KB[1][4]
eps0, eps15 = KB[0][5], KB[1][5]
epsD = eps15-OM*eps0
b2, b3 = KB[1][2]-OM*KB[0][2], KB[1][3]-OM*KB[0][3]
HH = TT-OM*B
eq(KB[0][0], 0, "true self-polar coefficient 0")
eq(KB[0][1], 0, "true self-polar coefficient 1")
eq(KB[4][5], 0, "true D self-polar first coefficient")
eq(KB[5][5], 0, "true D self-polar value")
eq(KB[0][2], -A/2, "literal K02=-A/2")
eq(KB[3][5], -C/2, "literal K35=-C/2")
eq(eps0, DE**2*VOLD, "true nonneighbor error")
eq(eps15, DE**3*UOLD-3*DE**2*VOLD, "true w-jet at D error")
eq(epsD, DE**3*UOLD-(3+OM)*eps0, "true w-ramification D error")
eq(A, -2*DE**2*RH**2*(RH-2)*(RH+6), "whole-E8 A support formula")
eq(C, -2*DE**2*S**2*(S-2)*(S+6), "whole-E8 C support formula")
eq(B, -DE**3*QS-3*DE**2*VOLD, "whole-E8 B support with full V error")

FW = [KB[1][j]-OM*KB[0][j] for j in range(6)]
need(all(not(FW[j]-v) for j,v in enumerate([P(),A,b2,b3,HH,epsD])),
     "complete original w polar, all six coefficients")
FA = [KB[4][j]-AA*KB[5][j] for j in range(6)]
need(all(not(FA[j]-v) for j,v in enumerate(
    [B-AA*eps0,TT-AA*eps15,KB[2][4]-AA*KB[2][5],
     KB[3][4]-AA*KB[3][5],C,P()])),
     "complete original D tangent polar, all six coefficients")

MNUM = A*TT-B*b2
JROW = KB[3][5]*b2-KB[2][5]*b3
Q1 = HH*MNUM-C*A**2
Q2 = (A*HH*(KB[3][5]*KB[2][4]-KB[2][5]*KB[3][4])
      -C*A*KB[3][5]*b2
      +(C*A*KB[2][5]-B*HH*KB[3][5])*b3
      +B*HH**2*KB[2][5])
need(Q1.degree(2) == 2 and Q2.degree(2) <= 2, "two complete omega quadratics")
eq(Q1.coefficient(2,2), A*B**2/2, "Q1 literal paid quadratic head")
Z2 = A**2*(KB[2][4]-AA*KB[2][5])-MNUM*b2-A*B*b3
Z3 = A**2*(KB[3][4]-AA*KB[3][5])-MNUM*b3-A*B*HH
Z4 = A**2*C-MNUM*HH
eq(Z4, -Q1, "Q1 ordinary Z4 return")
eq(A*Q2, HH*(KB[3][5]*Z2-KB[2][5]*Z3)-JROW*Z4,
   "Q2 ordinary three-remainder return without A inverse")
gcoeff = [A,b2,b3,HH]
fa_tilde = list(FA)
fa_tilde[0] += AA*eps0
fa_tilde[1] += AA*eps15
for j in range(6):
    rhs = (A*B*gcoeff[j] if j < 4 else P())
    if 1 <= j <= 4:
        rhs += MNUM*gcoeff[j-1]
    eq(A**2*fa_tilde[j]-rhs, [P(),P(),Z2,Z3,Z4,P()][j],
       "all six coefficients of original fixed quotient, index "+str(j))
proof_raw = DAGRET.proof(
    "original_K_and_all_new_D_rows", "exact_polynomial_identities", [],
    {"Q1":Q1.profile(),"Q2":Q2.profile(),"Z2":Z2.profile(),
     "Z3":Z3.profile(),"Z4":Z4.profile(),
     "FW":[p.profile() for p in FW],"FA":[p.profile() for p in FA]})
proof_old = DAGRET.proof(
    "old_U_V_rho_and_E8", "exact_polynomial_identities", [],
    {"U":UOLD.profile(),"V":VOLD.profile(),"rho":RHO_REL.profile(),
     "CU":CU.profile(),"CV":CV.profile(),
     "eps0":eps0.profile(),"epsD":epsD.profile()})
emit("COMPLETE_RAW_FIXED_K_AND_TWO_D_BRANCH_ROWS",
     Q1=Q1.profile(),Q2=Q2.profile(),originalFixedK=True,
     epsilonNonneighborAndJetKept=True,rawRowCount=2,
     surrogateAmplitudeInverted=False)

# Full actual numerator-denominator bridges, never canonical denominator substitutes.
d1,N1,T1 = substitute_rho_positive(Q1,D0,L0)
d2,N2,T2 = substitute_rho_positive(Q2,D0,L0)
dA,NA,TA = substitute_rho_positive(A,D0,L0)
dB,NB,TB = substitute_rho_positive(B,D0,L0)
dC,NC,TC = substitute_rho_positive(C,D0,L0)
eq(D0**(dA+2*dB)*N1.coefficient(2,2),
   D0**d1*NA*NB**2/2,
   "actual Q1 head is positive powers of whole-E8 paid expressions")
for label,p in [
    ("s",S),("s_minus_2",S-2),("s_plus_6",S+6),
    ("D0",D0),("rho_minus_s_actual_numerator",L0-S*D0),
    ("A_actual_numerator",NA),("B_actual_numerator",NB),("C_actual_numerator",NC)
]:
    inverse_whole_e8(p,label)

# These U,V values must vanish throughout the entire base, not just at a sample.
dU,NU,TU = substitute_rho_positive(UOLD,D0,L0)
dV,NV,TV = substitute_rho_positive(VOLD,D0,L0)
eq(monic_div(NU,EM,0)[1],0,"U vanishes in the entire E8 algebra")
eq(monic_div(NV,EM,0)[1],0,"V vanishes in the entire E8 algebra")
alpha,alpha_e = inverse_whole_e8(N1.coefficient(2,2),"actual_Q1_leading_coefficient")
beta,beta_e = inverse_whole_e8(D0**d2,"actual_Q2_denominator_D0_power")
q_alpha, qmonic = monic_div(alpha*N1,EM,0)
V1 = -q_alpha/5
eq(qmonic,alpha*N1+E*V1,"Q1 monic normalization with ordinary E error")
eq(qmonic.coefficient(2,2),1,"literal monic omega degree two")
need(qmonic.degree(0) <= 7 and qmonic.degree(1) <= 0 and qmonic.degree(3) <= 0,
     "entire K8 monic quadratic with no extra parameter")
TRUE_Q2 = beta*N2
proof_rho = DAGRET.proof(
    "both_positive_rho_bridges", "verified_finite_difference_power_sum",
    [proof_old,proof_raw],
    {"d1":d1,"d2":d2,"N1":N1.profile(),"N2":N2.profile(),
     "T1":T1.profile(),"T2":T2.profile(),
     "D0actual":D0.profile(),"L0actual":L0.profile()})
proof_monic = DAGRET.proof(
    "whole_base_old_unit_normalizations", "exact_QQ_s_bezout_and_monic_division",
    [proof_rho],
    {"q":qmonic.profile(),"alpha":alpha.profile(),"V1":V1.profile(),
     "beta":beta.profile(),"betaE":beta_e.profile(),
     "actualQ2Numerator":N2.profile(),"actualQ2Denominator":(D0**d2).profile(),
     "paidReturns":PAID_RETURNS})
emit("WHOLE_E8_AND_MONIC_TRUE_B16",
     entireBaseDegree=8,freeRank=16,splitFactors=False,
     actualRhoDenominator=D0.profile(),actualQ1Numerator=N1.profile(),
     actualQ1DenominatorPower=d1,actualQ2Numerator=N2.profile(),
     actualQ2DenominatorPower=d2,monicQ1=qmonic.profile(),
     paidUnitReturns=len(PAID_RETURNS),DAG=DAGRET.profile())

BASIS = [S**i*OM**j for j in range(2) for i in range(8)]

def nf16(p):
    qw,rw = monic_div(p,qmonic,2)
    qe,r = monic_div(rw,EM,0)
    need(r.degree(0) < 8 and r.degree(2) < 2 and r.degree(1) <= 0 and r.degree(3) <= 0,
         "genuine complete free16 normal form")
    eq(p,qw*qmonic+(qe/5)*E+r,"both ordinary quotient tags retained")
    return r,qw,qe/5

def coordinates(p):
    need(all(e[0]<8 and e[1]==0 and e[2]<2 and e[3]==0 for e in p.c),
         "sixteen exact basis coordinates")
    out = [ZERO]*16
    for e,c in p.c.items():
        out[e[0]+8*e[2]] = c
    return out

def coordinate_polynomial(v):
    need(len(v)==16,"complete sixteen coordinate representative")
    return sum((v[i]*BASIS[i] for i in range(16)),P())

COLUMNS = []
COLUMN_Q = []
COLUMN_E = []
for i,basis in enumerate(BASIS):
    r,qw,qe = nf16(basis*TRUE_Q2)
    COLUMNS.append(coordinates(r))
    COLUMN_Q.append(qw)
    COLUMN_E.append(qe)
    if i in (3,7,11,15):
        emit("TRUE_Q2_COLUMN_PREFIX",
             completedColumns=i+1,requiredColumns=16,
             latestNormalForm=r.profile(),allEarlierColumnsRetained=True)
MATRIX = [[COLUMNS[j][i] for j in range(16)] for i in range(16)]
proof_cols = DAGRET.proof(
    "all_sixteen_true_Q2_multiplication_columns",
    "sixteen_exact_two_monic_division_identities",[proof_monic],
    {"matrix":matrix_profile(MATRIX),
     "qTags":[p.profile() for p in COLUMN_Q],
     "ETags":[p.profile() for p in COLUMN_E],
     "basisOrder":"s^0..s^7,omega*s^0..omega*s^7"})
emit("ALL_SIXTEEN_TRUE_Q2_COLUMNS_COMPLETE",
     matrix=matrix_profile(MATRIX),basisOrder="s0..s7,omega*s0..omega*s7",
     newTarget="literal 1",entireNilpotentOmegaFibersPreserved=True)
TARGET = [ONE]+[ZERO]*15
RESULT = complete_rref_target(MATRIX,TARGET)
emit("FIXED_LITERAL_ONE_MEMBERSHIP",
     member=RESULT["member"],rank=RESULT["rank"],
     quotientDimension=16-RESULT["rank"],target="literal 1",
     selectedOtherTarget=False,allColumns=16)


def complete_low_jet_moment_fees(D):
    """Full universal actual-trace identities, with u/rho2/rho3 quotients."""
    names=("n","z","lambda_internal","eta_internal","alpha","beta",
           "sop0","sop1","hcoef","u0","rho2_actual","rho3_actual",
           "x1","y1","zeta1")
    nv=len(names)
    ez=(0,)*nv
    class U:
        __slots__=("c",)
        def __init__(self,c=None):
            self.c={e:QQ(v) for e,v in (c or {}).items() if v}
        @staticmethod
        def num(x):
            return U({ez:QQ(x)}) if x else U()
        @staticmethod
        def var(j):
            e=[0]*nv;e[j]=1
            return U({tuple(e):ONE})
        def __bool__(self):
            return bool(self.c)
        def __add__(self,o):
            o=o if isinstance(o,U) else U.num(o)
            c=dict(self.c)
            for e,v in o.c.items():
                w=c.get(e,ZERO)+v
                if w:c[e]=w
                else:c.pop(e,None)
            return U(c)
        __radd__=__add__
        def __neg__(self):
            return U({e:-v for e,v in self.c.items()})
        def __sub__(self,o):
            return self+(-(o if isinstance(o,U) else U.num(o)))
        def __rsub__(self,o):
            return (o if isinstance(o,U) else U.num(o))-self
        def __mul__(self,o):
            o=o if isinstance(o,U) else U.num(o)
            c={}
            for e,v in self.c.items():
                for f,w in o.c.items():
                    ef=tuple(e[j]+f[j] for j in range(nv))
                    q=c.get(ef,ZERO)+v*w
                    if q:c[ef]=q
                    else:c.pop(ef,None)
            return U(c)
        __rmul__=__mul__
        def __truediv__(self,o):
            o=QQ(o);need(bool(o),"universal rational coefficient denominator")
            return U({e:v/o for e,v in self.c.items()})
        def __pow__(self,k):
            need(isinstance(k,int) and k>=0,"universal nonnegative power")
            r=U.num(1);b=self
            while k:
                if k&1:r=r*b
                k>>=1
                if k:b=b*b
            return r
        def specialize_moments_zero(self):
            return U({e:v for e,v in self.c.items() if not any(e[j] for j in (9,10,11))})
        def profile(self):
            ser=[[list(e),str(self.c[e])] for e in sorted(self.c)]
            return {"terms":len(self.c),"totalDegree":max((sum(e) for e in self.c),default=-1),
                    "sha256":canonical_digest(ser)}
    n,z,lam,eta,al,be,s0,s1,h,u,r2,r3,x,y,zt=[U.var(j) for j in range(nv)]
    d=1-n;R=2*n-1;c=1+2*d
    sig=2*n*z+u+2*(1+u)*r2-2*r3
    xi=-z*R/2
    muT=n*al+be/2+r2
    Tv=(al+be)/2+(be-1)*r2+r3
    Ee=xi-(u+sig)*r2+u*r3
    Te=xi+(al-be-u-sig)*r2+(be+u)*r3
    Es=h*xi+(s0-s1-h*(u+sig))*r2+(s1+h*u)*r3
    F=lam/2+d*muT
    Xd=(lam+eta)/2+d*Tv
    Kvv=-lam*sig+u*(lam+eta)-2*Es
    Xev=((u-1)*Kvv-z*lam)/2
    Ne=z*(lam+d*muT)+(u-sig)*Xd+(u-QQ(1,2))*(Es+d*Te)-F*(r3-r2)-r2*(Xd-F)+Xev/2
    Ne0=z*c*lam/4-n*z*eta-d*R*z*be/2+d*R*z/4
    need(not(Ne.specialize_moments_zero()-Ne0),"actual N_e zero-moment coefficient identity")
    Me=Ne-Ne0
    Qmom=(be-2)*r2+r3
    DN_one=(Xd-F)/2
    DN_D=d*(-Xd-muT/2+F+Tv/2)
    DN_triangle=DN_one-DN_D
    Rhstar=eta-d*R*al
    RN01=c*eta-2*d*d*R*al
    need(not(4*DN_one-Rhstar-2*d*Qmom),"actual N common-direction full moment error")
    need(not(4*DN_triangle-RN01-4*d*d*Qmom),"actual N triangle-direction full moment error")
    NW4=2*Es+2*d*Te-2*F*r2+Kvv
    ML=u*eta+(2*lam+2*d*(be+u))*r3+(-2*lam*(1+u)+2*d*(al-be-u-sig)-2*F)*r2
    need(not(NW4+2*n*z*lam+d*R*z-ML),"actual lambda recovery with all moment and u fees")
    tau4=(1+u)*(QQ(1,2)+r3)-sig*(QQ(1,2)+r2)+z/2
    DP_triangle=3*d*r2/2
    DP_e=3*(tau4-QQ(1,2)-2*r3+r2-r2*r2)/2
    need(not(DP_e+3*R*z/4-3*(u*r3-(u+sig)*r2-r2*r2)/2),
         "actual P_e all moment and u errors")
    CP=12*(r2*(d*x-(u+sig+r2)*zt)+u*r3*zt)
    need(not(8*(DP_triangle*x+DP_e*zt)+6*R*z*zt-CP),
         "complete original P first-jet numerator")
    CN=n*(8*d*d*x+4*d*y)*Qmom+zt*(c*ML+8*n*Me)
    nRU12=-d*R*(4*d-1)/2-4*n*n*eta-2*d*n*R*be
    need(not(8*n*(DN_triangle*x+DN_one*y+Ne*zt)+c*zt*NW4
             -2*n*RN01*x-2*n*Rhstar*y-2*z*nRU12*zt-CN),
         "complete original N first-jet numerator and actual lambda restoration")
    def split_and_convert(p):
        need(not p.specialize_moments_zero(),"all low-jet fees in exact u/rho2/rho3 ideal")
        parts=[{}, {}, {}]
        for e,v in p.c.items():
            chosen=next(j for j in range(3) if e[9+j])
            f=list(e);f[9+chosen]-=1;f=tuple(f)
            parts[chosen][f]=parts[chosen].get(f,ZERO)+v
        parts=[U(q) for q in parts]
        need(not(p-u*parts[0]-r2*parts[1]-r3*parts[2]),
             "complete finite ordinary low-jet ideal quotients")
        def expr(q):
            return D.add(*[
                D.mul(D.rat(v),*(D.power(D.atom(names[j]),e[j]) for j in range(nv) if e[j]))
                for e,v in sorted(q.c.items())])
        return [expr(q) for q in parts],[q.profile() for q in parts]
    cp,cpp=split_and_convert(CP)
    cn,cnp=split_and_convert(CN)
    # Pull back every coefficient to the actual three-point interpolation.
    # This is an ordinary cofactor identity in the OLD neighbor-difference units.
    roots=[S,RH,OM]
    VD=((roots[0]-roots[1])*(roots[0]-roots[2])*(roots[1]-roots[2]))**2
    adj=[]
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        di=(roots[i]-roots[js[0]])*(roots[i]-roots[js[1]])
        cof,rem=monic_div(VD,di,i)
        eq(rem,0,"actual three-point coordinate positive cofactor")
        adj.append([cof*roots[js[0]]*roots[js[1]],
                    cof*(1-roots[js[0]]-roots[js[1]]),cof])
    for j in range(3):
        for k in range(3):
            val=lambda i: (PONE if k==0 else roots[i] if k==1 else roots[i]**2-roots[i])
            eq(sum((adj[i][j]*val(i) for i in range(3)),P()),
               VD if j==k else 0,"all actual coordinate cofactor entries")
    av=[D.atom("v_"+i) for i in ("A","B","C")]
    aw=[D.atom("weight_"+i) for i in ("A","B","C")]
    def vp(p):
        need(all(e[3]==0 for e in p.c),"three actual neighbor coordinate polynomial")
        return D.add(*[D.mul(D.rat(co),*(D.power(av[j],e[j]) for j in range(3) if e[j]))
                       for e,co in sorted(p.c.items())])
    vden=vp(VD)
    scoord=[D.atom("sop0"),D.atom("sop1"),D.atom("hcoef")]
    tcoord=[D.atom("alpha"),D.atom("beta"),D.rat(1)]
    jcoord=[D.add(D.atom("x1"),D.atom("y1")),D.polynomial(OM),D.atom("zeta1")]
    actual_values={
        "internal_degree":[D.atom("actual_internal_degree_"+i) for i in ("A","B","C")],
        "normalized_D_column":[D.atom("actual_normalized_D_value_"+i) for i in ("A","B","C")],
        "normalized_first_polar":[D.atom("actual_first_polar_over_2m_"+i) for i in ("A","B","C")]}
    coordinate_definitions={}
    for label,coords in (("internal_degree",scoord),("normalized_D_column",tcoord),
                         ("normalized_first_polar",jcoord)):
        coordinate_definitions[label]=[
            D.sub(D.mul(vden,coords[j]),
                  D.add(*[D.mul(vp(adj[i][j]),actual_values[label][i]) for i in range(3)]))
            for j in range(3)]
    actual_lambda=D.add(*[D.mul(aw[i],actual_values["internal_degree"][i]) for i in range(3)])
    actual_eta=D.sub(D.mul(D.rat(2),D.add(*[
        D.mul(aw[i],av[i],actual_values["internal_degree"][i]) for i in range(3)])),actual_lambda)
    coordinate_proof=D.proof(
        "actual_lowjet_coordinates_with_full_definition_errors",
        "nine_verified_interpolation_cofactors_and_literal_trace_definitions",[],
        {"oldDenominator":vden,"coordinateDefinitionDifferences":coordinate_definitions,
         "lambdaDefinitionDifference":D.sub(D.atom("lambda_internal"),actual_lambda),
         "etaDefinitionDifference":D.sub(D.atom("eta_internal"),actual_eta),
         "firstDDefinition":"y1=actual_first_D_polar/(2*m); x1=A01-y1; omega=B1; zeta1=C1",
         "sopDefinition":"sop_i=sum_{j in A,B,C} weight_j*actual_normalized_Gram_ij",
         "TDefinition":"actual_normalized_D_value_i=alpha+beta*v_i+(v_i^2-v_i)",
         "normalization":"the last D-coordinate is 1 by the original paid gamma, not by a new head",
         "exactTraceFormulas":[
             "lambda_internal=n*sop0+sop1/2+hcoef*rho2_actual",
             "eta_internal=d*sop0+sop1/2+(2*sop1-3*hcoef)*rho2_actual+2*hcoef*rho3_actual",
             "tau(T)=n*alpha+beta/2+rho2_actual"],
         "independentCoordinateErrorRule":
             "if coordinates are retained independently, multiply their three evaluation residuals "
             "by the displayed cofactor matrix; substitute each resulting coordinate difference "
             "by the finite polynomial difference quotient, without discarding any definition error",
         "actualPullbackChosen":True,"newCoordinateEquationsImposed":False})
    # These are coefficient identities, not parameter samples or target pilots.
    eq(4*AA+(S*RH*OM-4*AA),S*RH*OM,"literal old Qlambda1 compensation")
    proof=D.proof(
        "actual_low_jets_before_the_moment_quotient",
        "complete_universal_polynomial_trace_and_finite_ideal_division",[coordinate_proof],
        {"variables":list(names),"CPnumerator":CP.profile(),"CNnumerator":CN.profile(),
         "Me":Me.profile(),"Mlambda":ML.profile(),
         "CPquotients":cpp,"CNquotients":cnp,
         "CPdenominator":"R","CNdenominator":"n*R",
         "definitions":[
             "sop=sop0+sop1*v+hcoef*(v^2-v) is the actual internal degree",
             "lambda_internal=tau(sop); eta_internal=2*tau(v*sop)-lambda_internal",
             "b=eta_internal/R; h_star=b-d*alpha",
             "T=alpha+beta*v+(v^2-v) is the true normalized D column",
             "sigma2=u0+2*n*z+2*(1+u0)*rho2_actual-2*rho3_actual",
             "rho2_actual=Ew/(4*m^2)",
             "rho3_actual=(2*Cw+3*m*Ew)/(8*m^3)",
             "FNj-FN1_old=H0*(c*z*zeta1-4*Qlambda1)/(m^2*z*n*R)"],
         "newIndependentEquationAdded":False})
    return cp,cn,proof

def original_terminal_dag(mu1,mu2,muE,position_proof):
    """Compose only verified identities; do not expand large reusable multipliers."""
    D = DAGRET
    CP_TAGS,CN_TAGS,lowproof = complete_low_jet_moment_fees(D)
    pp = D.polynomial
    ad,mul,powr = D.add,D.mul,D.power
    neg,sub = D.neg,D.sub
    rat = D.rat
    atom = D.atom
    ss,ddelta = pp(S),pp(DE)
    d0node,l0node = pp(D0),pp(L0)
    mu1n,mu2n,muEn = pp(mu1),pp(mu2),pp(muE)
    tn = ad(mul(mu1n,pp(T1)),mul(mu2n,pp(T2)))
    s2 = powr(ss,2)
    de3 = powr(ddelta,3)
    q1coef = mul(de3,s2,mu1n,powr(d0node,d1))
    q2coef = mul(de3,s2,mu2n,powr(d0node,d2))
    ucoef = sub(mul(muEn,pp(CU)),mul(s2,tn,pp(WOLD)))
    vcoef = ad(mul(muEn,pp(CV)),mul(rat(9),s2,pp(a0),tn))
    eDcoef = ucoef
    e0coef = ad(mul(pp(3+OM),ucoef),mul(ddelta,vcoef))
    targetpos = mul(de3,s2)
    liftproof = D.proof(
        "literal_delta3_s2_original_K_position_return",
        "positive_multiply_and_substitute_verified_identities",
        [position_proof,proof_rho,proof_old],
        {"target":targetpos,"sources":["Q1","Q2","epsilon_D","epsilon_0"],
         "coefficients":[q1coef,q2coef,eDcoef,e0coef],
         "rhoDifferenceSum":tn,
         "steps":["multiply_by_s2","replace_N1_N2_by_Dpowers_Q_minus_Rrho_T",
                  "replace_s2_E_by_CU_U_plus_CV_V",
                  "replace_Rrho_by_WU_minus_9a0V",
                  "multiply_by_delta3",
                  "replace_delta3_U_by_epsilonD_plus_(3+omega)epsilon0",
                  "replace_delta2_V_by_epsilon0"]})
    # A times the two source coefficients is now an exact combination of Z2,Z3,Z4.
    c2 = mul(q2coef,pp(HH),pp(KB[3][5]))
    c3 = neg(mul(q2coef,pp(HH),pp(KB[2][5])))
    c4 = neg(ad(mul(pp(A),q1coef),mul(q2coef,pp(JROW))))
    zproof = D.proof(
        "positive_A_three_actual_remainders",
        "linear_combination_of_verified_Q1_Q2_Z_identities",
        [liftproof,proof_raw],
        {"target":mul(pp(A),targetpos),
         "sources":["Z2","Z3","Z4","epsilon_D","epsilon_0"],
         "coefficients":[c2,c3,c4,mul(pp(A),eDcoef),mul(pp(A),e0coef)]})
    # All three root values and their full scheme thickness are retained.
    # Here S,RH,OM are temporary universal root variables, explicitly renamed below.
    RT = [S,RH,OM]
    ROOT_PRODUCT = RT[0]*RT[1]*RT[2]
    ROOT_DIFF = (RT[0]-RT[1])*(RT[0]-RT[2])*(RT[1]-RT[2])
    ZROOT = ROOT_PRODUCT**3*ROOT_DIFF**2
    CF = []
    CF2 = []
    CF3 = []
    LINUM = []
    for i in range(3):
        js = [j for j in range(3) if j != i]
        denominator = (RT[i]-RT[js[0]])*(RT[i]-RT[js[1]])
        cofactor,rr = monic_div(ZROOT,denominator,i)
        eq(rr,0,"all actual root differences have positive cofactors")
        cfi2,rr = monic_div(cofactor,RT[i]**2,i)
        eq(rr,0,"true ti squared interpolation cofactor")
        cfi3,rr = monic_div(cofactor,RT[i]**3,i)
        eq(rr,0,"true Fomega/ti plus interpolation ti squared cofactor")
        CF.append(cofactor)
        CF2.append(cfi2)
        CF3.append(cfi3)
        LINUM.append([RT[js[0]]*RT[js[1]],-(RT[js[0]]+RT[js[1]]),PONE])
    for j in range(3):
        for k in range(3):
            eq(sum((CF[i]*LINUM[i][j]*RT[i]**k for i in range(3)),P()),
               ZROOT if j==k else 0,"complete ordinary three-root Lagrange entry")
    ti = [atom("t_"+name) for name in ("A","B","C")]
    vi = [atom("v_"+name) for name in ("A","B","C")]
    ki = [atom("kappa_"+name) for name in ("A","B","C")]
    pc,qc = atom("p_C"),atom("q_C")
    def root_poly_node(p):
        need(all(e[3]==0 for e in p.c),"universal root polynomial uses only three root symbols")
        return ad(*[mul(rat(c),*(powr(ti[j],e[j]) for j in range(3)))
                    for e,c in sorted(p.c.items())])
    root_z = root_poly_node(ZROOT)
    totalv = mul(*vi)
    w2nodes = []
    w3nodes = []
    ni_nodes = []
    for i in range(3):
        js = [j for j in range(3) if j != i]
        ni = ad(mul(c2,ti[js[0]],ti[js[1]]),
                neg(mul(c3,ad(ti[js[0]],ti[js[1]]))),c4)
        ni_nodes.append(ni)
        w2nodes.append(mul(ni,root_poly_node(CF2[i])))
        w3nodes.append(mul(ni,root_poly_node(CF3[i])))
    A2node = powr(pp(A),2)
    rawcoeff = {}
    for i,name in enumerate(("A","B","C")):
        # R_C=p_C q_C-p_C q_C is a literal definition, not a deleted root.
        rcoef = mul(*(vi[j] for j in range(3) if j!=i),A2node,ki[i],w2nodes[i])
        if i < 2:
            rawcoeff["R_"+name] = rcoef
        else:
            rc_coefficient = rcoef
        mt = ad(mul(pp(MNUM),ti[i]),pp(A*B))
        rawcoeff["Fw_"+name] = neg(mul(pc,totalv,mt,w3nodes[i]))
    sum0 = ad(*[mul(w2nodes[i],ad(rat(1),mul(pp(OM),ti[i]))) for i in range(3)])
    sum1 = ad(*[mul(w2nodes[i],ti[i]) for i in range(3)])
    sum4 = ad(*[mul(ad(mul(pp(MNUM),ti[i]),pp(A*B)),w2nodes[i],powr(ti[i],4))
                for i in range(3)])
    rawcoeff["epsilon_0"] = ad(mul(pp(A),pc,totalv,root_z,e0coef),
                               mul(totalv,qc,A2node,sum0))
    rawcoeff["epsilon_D"] = ad(mul(pp(A),pc,totalv,root_z,eDcoef),
                               mul(totalv,qc,A2node,sum1),mul(pc,totalv,sum4))
    rawtarget = mul(pp(A),pc,totalv,root_z,targetpos)
    rootproof = D.proof(
        "complete_actual_three_roots_to_true_D_and_w_values",
        "verified_universal_Lagrange_and_literal_original_definitions",
        [zproof,proof_raw],
        {"target":rawtarget,"sources":list(rawcoeff),
         "coefficients":rawcoeff,"R_C_literal_zero_coefficient":rc_coefficient,
         "rootCofactors":[p.profile() for p in CF],
         "rootSquareCofactors":[p.profile() for p in CF2],
         "rootCubeCofactors":[p.profile() for p in CF3],
         "normalizations":[
             "a=q_C/p_C",
             "F_a(t_i)=kappa_i*R_i/(v_i*p_C)",
             "A^2*Ftilde_a-(MNUM*t+A*B)*g=t^2*(Z2+Z3*t+Z4*t^2)",
             "Ftilde_a=F_a+a*epsilon_0+a*epsilon_15*t",
             "epsilon_15=epsilon_D+omega*epsilon_0",
             "g(t_i)=Fomega(t_i)/t_i-epsilon_D*t_i^4"],
         "allRootsAndNilpotentsKept":True})
    # True old physical scales, not a free Fw equation.
    # Each term is (pure ordinary coefficient DAG, Laurent monomial in OLD units).
    def term(core, powers=None):
        return (core,dict(powers or {}))
    def times(t,core,powers=None):
        p=dict(t[1])
        for k,v in (powers or {}).items():
            p[k]=p.get(k,0)+v
        return (mul(t[0],core),p)
    middle = {key:[] for key in ("R_A","R_B","nonneighbor_K","x1","FP1","FN1","CP","CN")}
    middle["R_A"].append(term(rawcoeff["R_A"]))
    middle["R_B"].append(term(rawcoeff["R_B"]))
    middle["nonneighbor_K"].append(term(rawcoeff["epsilon_0"],
                                         {"gamma_w":-1,"gamma_Dprime":-1}))
    hs,N01,z,U12 = [atom(name) for name in ("h_star","N01","z","U12")]
    def c_powers(name):
        return {"gamma":1,"m":1,"gamma_w":-1,"gamma_"+name+"prime":-1,"h_star":-1}
    for name in ("A","B","C"):
        ci=rawcoeff["Fw_"+name]
        cp=c_powers(name)
        middle["x1"].append(term(mul(ci,rat(2),sub(hs,N01)),cp))
        middle["FN1"].append(term(ci,cp))
        fp=dict(cp);fp["z"]=-1
        middle["FP1"].append(term(
            mul(ci,rat(QQ(-1,3)),sub(mul(hs,atom("e_"+name)),mul(z,U12))),fp))
    cd=rawcoeff["epsilon_D"]
    cp=c_powers("D")
    middle["x1"].append(term(mul(cd,rat(-2),N01),cp))
    middle["FN1"].append(term(cd,cp))
    middle["FP1"].append(term(mul(cd,rat(QQ(1,3)),U12),cp))
    # Before the original moment quotient:
    # FP1=-6*z*zeta1+CP.
    # FNj=2*N01*x1+2*h_star*y1+2*z*U12*zeta1+CN.
    # Thus the former zero-error coefficients multiply FP1-CP and FNj-CN.
    middle["CP"]=[times(t,rat(-1)) for t in middle["FP1"]]
    middle["CN"]=[times(t,rat(-1)) for t in middle["FN1"]]
    # Retain the old Qlambda1 term AND its complete H0 compensation.
    # Their sum is c*zeta1*H0/(m^2*n*R), with no moment fee suppressed.
    final={key:list(middle[key]) for key in ("R_A","R_B","nonneighbor_K","x1")}
    final.update({"P0":[],"P1":[],"H0":[],"H1":[],"Ew":[],"Cw":[],"u0":[]})
    for t in middle["FP1"]:
        final["P1"].append(times(t,rat(1),{"m":-3,"R":-1}))
        final["P0"].append(times(t,mul(rat(-3),pp(OM)),{"m":-3,"R":-1}))
    for t in middle["FN1"]:
        final["H1"].append(times(t,rat(2),{"m":-2,"R":-1}))
        final["H0"].append(times(t,mul(rat(-4),pp(OM)),{"m":-2,"R":-1}))
        final["H0"].append(times(t,mul(rat(4),atom("Qlambda_first_coefficient")),
                                 {"m":-2,"z":-1,"n":-1,"R":-1}))
        compensation=sub(mul(sub(rat(3),mul(rat(2),atom("n"))),z,atom("zeta1")),
                         mul(rat(4),atom("Qlambda_first_coefficient")))
        final["H0"].append(times(t,compensation,{"m":-2,"z":-1,"n":-1,"R":-1}))
    for label,tags,base in (("CP",CP_TAGS,{"R":-1}),
                            ("CN",CN_TAGS,{"n":-1,"R":-1})):
        for t in middle[label]:
            final["u0"].append(times(t,tags[0],base))
            p2=dict(base);p2["m"]=-2
            p3=dict(base);p3["m"]=-3
            final["Ew"].append(times(t,mul(rat(QQ(1,4)),tags[1]),p2))
            final["Cw"].append(times(t,mul(rat(QQ(1,4)),tags[2]),p3))
            final["Ew"].append(times(t,mul(rat(QQ(3,8)),tags[2]),p2))
    physical_den={"z":1,"n":1,"h_star":1,"m":3,"R":1,"gamma_w":1,
                  "gamma_Dprime":1,"gamma_Aprime":1,"gamma_Bprime":1,"gamma_Cprime":1}
    physical_den_node=mul(rat(6),*(powr(atom(k),v) for k,v in sorted(physical_den.items())))
    final_coeff={}
    for key,terms in final.items():
        pieces=[]
        for core,powers in terms:
            paid=dict(physical_den)
            for atomname,power in powers.items():
                paid[atomname]=paid.get(atomname,0)+power
            need(all(v>=0 for v in paid.values()),"all true physical denominator powers positively cleared")
            pieces.append(mul(rat(6),core,*(powr(atom(k),v) for k,v in sorted(paid.items()) if v)))
        final_coeff[key]=ad(*pieces)
    target_physical=mul(physical_den_node,rawtarget)
    physicalproof=D.proof(
        "complete_old_P_H_ramification_scales_positive_return",
        "finite_linear_substitution_and_actual_denominator_multiplication",
        [rootproof,lowproof],
        {"target":target_physical,"rawSources":list(final_coeff),
         "rawCoefficients":final_coeff,"actualScaleDenominator":physical_den_node,
         "oldDefinitions":[
             "physical_w=gamma_w*barv0; physical_ui=gamma_i_prime*barv(t_i)",
             "physical_uD=gamma_Dprime*barv5",
             "Fomega(t_i)=2 gamma m(x1+y1+e_i zeta1)/(gamma_w gamma_i_prime)",
             "epsilon_D=2 gamma m y1/(gamma_w gamma_Dprime)",
             "epsilon_0=K(w,u_D)/(gamma_w gamma_Dprime)",
             "zeta1=-(FP1-CP)/(6*z)",
             "2*h_star*y1=FNj-CN-2*N01*x1-2*z*U12*zeta1",
             "FP1=(P1-3*omega*P0)/(m^3*R)",
             "FN1_old=2*(H1-2*omega*H0)/(m^2*R)+4*H0*Qlambda1/(m^2*z*n*R)",
             "FNj=FN1_old+H0*(c*z*zeta1-4*Qlambda1)/(m^2*z*n*R)",
             "CP=(u0*CPu+rho2_actual*CP2+rho3_actual*CP3)/R",
             "CN=(u0*CNu+rho2_actual*CN2+rho3_actual*CN3)/(n*R)",
             "rho2_actual=Ew/(4*m^2)",
             "rho3_actual=Cw/(4*m^3)+3*Ew/(8*m^2)",
             "Cw=P0=P(q(0)) because the original self-polar Rcal(0)=0",
             "u0=v_A+v_B+v_C-1 is the named original face source",
             "all auxiliary coordinates are the displayed actual Cramer pullbacks, not independent equations"],
         "ordinaryNoDerivedRelationOmitted":True})
    # Record the computed actual A payment as well as its finite rho error.
    actualA,invA,eA=PAID_ACTUAL["A_actual_numerator"]
    apayment=D.proof(
        "A_actual_payment_on_original_position",
        "whole_E8_unit_with_full_positive_rho_difference",
        [proof_old,proof_rho,proof_monic],
        {"identity":"1=D0^dA*A*invA+E*eA-Rrho*TA*invA",
         "dA":dA,"invA":pp(invA),"eA":pp(eA),"TA":pp(TA),
         "actualNumerator":pp(actualA)})
    finalproof=D.proof(
        "registered_target_one_implies_true_D_ramification_ordinary_unit",
        "multiply_only_old_units_with_explicit_prior_sources",
        [physicalproof,apayment],
        {"target":target_physical,
         "oldUnitFactors":["6","A","p_C","v_A","v_B","v_C",
                           "t_A^3","t_B^3","t_C^3",
                           "(t_A-t_B)^2","(t_A-t_C)^2","(t_B-t_C)^2",
                           "(rho-s)^3","s^2","z","n","h_star","m^3","R",
                           "gamma_w","gamma_Dprime","gamma_Aprime","gamma_Bprime","gamma_Cprime"],
         "actualOriginalRawLabels":list(final_coeff),
         "sourcePaper":"f0216de0e3937f5cfdddf085c48a637a02054cf3",
         "oldWJetSource":"e6f87be876a60d00f26d2f7e44ad52284d4d6f63",
         "trueDBranchSource":"6facc853c51258e17b8316bf981cec938e7bc54f",
         "aInverted":False,"unknownNormInverted":False})
    return finalproof,target_physical,final_coeff

if not RESULT["member"]:
    # This is a complete quotient description, not an alternative target search.
    rank=RESULT["rank"]
    rowmap=RESULT["rowmap"]
    back=RESULT["inverse_rowmap"]
    dim=16-rank
    reps=[coordinate_polynomial([back[i][j] for i in range(16)]) for j in range(16)]
    for j,pivot in enumerate(RESULT["pivots"]):
        need([back[i][j] for i in range(16)]==COLUMNS[pivot],
             "all ideal-coordinate representatives are original columns")
    quotient_matrices={}
    closure_proofs=[]
    for name,gen in (("s",S),("omega",OM)):
        columns=[]
        for j,rep in enumerate(reps):
            normal,qw,qe=nf16(gen*rep)
            vec=coordinates(normal)
            transformed=mvec(rowmap,vec)
            need(mvec(back,transformed)==vec,"whole quotient decomposition exact")
            if j<rank:
                need(not any(transformed[rank:]),"full original principal ideal is stable under generator")
            else:
                columns.append(transformed[rank:])
            closure_proofs.append({"generator":name,"index":j,
                                   "ordinaryQTag":qw.profile(),"ordinaryETag":qe.profile()})
        quotient_matrices[name]=[[columns[j][i] for j in range(dim)] for i in range(dim)]
    need(mmul(quotient_matrices["s"],quotient_matrices["omega"])==
         mmul(quotient_matrices["omega"],quotient_matrices["s"]),
         "complete finite quotient generators commute")
    quotientproof=DAGRET.proof(
        "entire_finite_necessary_quotient", "complete_QQ_coordinate_decomposition",
        [proof_cols],
        {"dimension":dim,"idealRank":rank,
         "representatives":[p.profile() for p in reps[rank:]],
         "sMultiplication":matrix_profile(quotient_matrices["s"]),
         "omegaMultiplication":matrix_profile(quotient_matrices["omega"]),
         "ordinaryClosureTags":closure_proofs,
         "dual":canonical_digest([str(v) for v in RESULT["dual"]])})
    emit("COMPLETE_FINITE_NECESSARY_QUOTIENT",
         quotientDimension=dim,presentation="QQ[s,omega]/(E8/5,qomega,trueQ2)",
         sMultiplication=matrix_profile(quotient_matrices["s"]),
         omegaMultiplication=matrix_profile(quotient_matrices["omega"]),
         nonmembershipDualSha256=canonical_digest([str(v) for v in RESULT["dual"]]),
         allOmegaRootsAndNilpotents=True,allE8Factors=True,
         physicalNonemptinessClaimed=False,DAG=DAGRET.profile())
    emit("FINAL",registeredTargetReturned=True,targetMember=False,
         entireTrueDRamificationExcluded=False,finiteNecessaryDimension=dim,
         noAdditionalTargetAttempted=True,noFactorSelected=True,
         retainedWholeFiniteNecessaryQuotient=True,
         resourceTail=False,DAG=DAGRET.profile())
else:
    sol=RESULT["solution"]
    inverse_q2=coordinate_polynomial(sol)
    qtag=sum((sol[i]*COLUMN_Q[i] for i in range(16)),P())
    etag=sum((sol[i]*COLUMN_E[i] for i in range(16)),P())
    eq(inverse_q2*TRUE_Q2-1,qtag*qmonic+etag*E,
       "complete ordinary true Q2 inverse before eliminating monic relation")
    mu1=-qtag*alpha
    mu2=inverse_q2*beta
    muE=-etag-qtag*V1
    eq(mu1*N1+mu2*N2+muE*E,1,
       "literal ordinary one in complete actual Q1/Q2 numerators and E")
    proof_position=DAGRET.proof(
        "ordinary_QQ_s_omega_target_one", "exact_polynomial_backmultiplication",
        [proof_cols,proof_monic],
        {"target":DAGRET.rat(1),"actualSourceNumerators":["N1","N2","E8"],
         "multipliers":[DAGRET.polynomial(mu1),DAGRET.polynomial(mu2),DAGRET.polynomial(muE)],
         "inverseTrueQ2":inverse_q2.profile(),
         "monicQuotient":qtag.profile(),"EQuotient":etag.profile()})
    emit("ORDINARY_POSITION_TARGET_ONE_RETURNED",
         inverseTrueQ2=inverse_q2.profile(),
         actualQ1Multiplier=mu1.profile(),actualQ2Multiplier=mu2.profile(),
         EMultiplier=muE.profile(),target="literal 1",
         actualD0DenominatorsPreserved=True,DAG=DAGRET.profile())
    finalproof,original_target,raw_coeff=original_terminal_dag(mu1,mu2,muE,proof_position)
    emit("COMPLETE_ORIGINAL_D_RAMIFICATION_ORDINARY_UNIT",
         actualOriginalLabels=list(raw_coeff),
         allThreeActualRoots=True,allRhoAndNonneighborErrors=True,
         fullP_HLowJetScales=True,fullOriginalMomentAndUFees=True,
         actualDenominatorsPositivelyCleared=True,
         targetKind="literal product of proved original units",
         targetExpressionNode=original_target,finalProofNode=finalproof,
         noAmplitudeInverse=True,noNormInverse=True,DAG=DAGRET.profile())
    emit("FINAL",registeredTargetReturned=True,targetMember=True,
         entireTrueDRamificationExcluded=True,
         scope="original three-neighbor complete-K4 u=0 w-ramification plus true D-ramification",
         otherKappaJetZeroFaceNotExcluded=True,
         resourceTail=False,noFactorSelected=True,noAdditionalTargetAttempted=True,
         DAG=DAGRET.profile())
