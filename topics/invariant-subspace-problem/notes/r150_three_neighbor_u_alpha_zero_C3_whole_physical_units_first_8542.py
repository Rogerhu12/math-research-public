#!/usr/bin/env python3
"""FIRST whole C3 constant fields with actual original physical units.

The already successful u=alpha=0 twelve-source construction is needed input:
it is generated once inside this same 120 s / 1 GiB invocation, including
imports, and matched to its known degree-3 profile. It is not a separate
repeat target or a new mathematical result. All twelve actual originals
precede every new field operation.

New target: one full QQ factorization of that C3, every irreducible factor
and original multiplicity, and the entire beta polynomial ring over each
whole exact constant field. Fixed source order is 0,...,11. The new actual
unit support adds Nv=-4*m^3, det(A), det(M_T), and the physical v
discriminant; no beta-conjugate norm is inverted. Every field base,
actual denominator, modulus cofactor, original multiplicity, and final
ordinary twelve-source combination is retained.

No old frozen target or field tail is called. No pilot, sampling, complex
embedding, source selection, alternate target, coefficient output or
artifact. All timing includes required input generation. Outer driver135.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120
import signal
signal.setitimer(signal.ITIMER_REAL, max(0.001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import hashlib
import json
import sys

PHASE = "KNOWN_C3_NECESSARY_INPUT_GENERATION"

def emit(stage, **values):
    if PHASE == "KNOWN_C3_NECESSARY_INPUT_GENERATION":
        if stage == "FIXED_TWO_ROW_PREFIX":
            return
        if stage == "ALL_TWENTY_FOUR_COLUMNS_ORDINARY_RETURNED":
            values = {"columnCount":len(values["columns"]),
                      "actualOriginalTagCount":12,
                      "allColumnsActuallyReturned":True,
                      "noConjugateNormDenominator":True,
                      "statistics":dict(STAT)}
        if stage == "ALL_TWELVE_ORIGINALS_ORDINARY_RETURNED":
            values = {k:values[k] for k in
                      ("literalOrdinaryTarget","pureNGcd","actualTagClearing",
                       "actualSourceCommonDenominator","actualOrdinarySourceCount",
                       "allZeroMultipliersRetained","visitedFixedPairs",
                       "completeOrdinaryReturn","statistics")}
    values.update(stage=stage, phase=PHASE,
                  seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", innerSeconds=120, addressSpaceBytes=1024**3,
     outerSeconds=135, python=sys.version.split()[0],
     dependency="python-flint", newWholeC3PhysicalUnitTargetInvocation=1,
     knownC3GeneratedOnlyAsNecessaryInput=True,
     mathematicalInputsImported=False, oldFrozenTargetsReplayed=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactBivariateProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "exactNPolynomialProducts": 0,
    "taggedEuclideanDivisions": 0,
    "taggedPairReturns": 0,
    "quadraticColumnReturns": 0,
    "fixedModuleMinorCount": 0,
    "supportedPureNDivisions": 0,
    "ordinaryOriginalReturns": 0,
}
CTX = fmpq_mpoly_ctx.get(("n", "beta"), "lex")
np, bp = CTX.gens()
ONE = CTX.constant(1)
ZERO = CTX.constant(0)

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second mathematical budget")

def poly(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def exact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactBivariateProducts"] += 1
    return q

def profile(p):
    p = poly(p)
    terms = [(list(map(int, e)), str(c))
             for e, c in sorted(p.to_dict().items())]
    raw = json.dumps(terms, separators=(",", ":")).encode()
    return {
        "degrees": list(map(int, p.degrees())) if p else [-1, -1],
        "totalDegree": int(p.total_degree()) if p else -1,
        "terms": len(terms),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }

class Rat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n = poly(n)
        d = ONE if d is None else poly(d)
        assert d
        if not n:
            self.n, self.d = ZERO, ONE
            return
        if reduce:
            g = n.gcd(d)
            n, d = exact(n, g), exact(d, g)
        lc = d.coefficient(0)
        self.n, self.d = n/lc, d/lc

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return Rat(-self.n, self.d, False)

    def __add__(self, other):
        other = Rat(other)
        if not self:
            return other
        if not other:
            return self
        g = self.d.gcd(other.d)
        a, b = exact(self.d, g), exact(other.d, g)
        return Rat(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-Rat(other))

    def __rsub__(self, other):
        return Rat(other) + (-self)

    def __mul__(self, other):
        other = Rat(other)
        if not self or not other:
            return Rat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return Rat(exact(self.n, g)*exact(other.n, h),
                   exact(self.d, h)*exact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        assert other
        return self * Rat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return Rat(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return Rat(self.n**n, self.d**n, False)

    def __eq__(self, other):
        other = Rat(other)
        return self.n*other.d == other.n*self.d

def rprofile(x):
    x = Rat(x)
    return {"numerator": profile(x.n), "denominator": profile(x.d)}

def sumr(values):
    return sum(values, Rat())

def eqr(a, b):
    assert Rat(a) == Rat(b)
    STAT["physicalDefinitionReturns"] += 1


# Complete whole-face coordinates. No beta conjugate is used.
nn, be = Rat(np), Rat(bp)
dd, RR = 1-nn, 2*nn-1
cc, kk = 3-2*nn, 2*nn+1
aa = -dd/(2*nn)
tt = 2*be-1
KN = 5*nn**2-5*nn+3

# This z is the original z, recovered by the published true D-node identity.
zz = 3*dd*(6*dd*be-cc)/(8*nn**2*kk)
ELL = 2*RR*(2*nn*tt+1)*zz+dd*cc*(tt-1)*(1-2*dd*tt)/(2*nn)
ELL0 = zz*(4*nn*zz+2*dd*RR*tt/nn
           +dd*(2*nn*tt-1)*(2*nn**2*(tt+1)-RR**2-2)/(2*nn**2))
assert zz and ELL
bb = -ELL0/ELL
JJ = be*bb+zz/2
LAM = RR*aa
MU = be/2
FF = LAM/2+dd*MU

BASE_UNITS = [
    ("n", nn.n),
    ("d=1-n", dd.n),
    ("R=2n-1", RR.n),
    ("2n+1: paid only on this u=alpha=0 face", kk.n),
    ("actual recovered z numerator", zz.n),
    ("actual linear head ell numerator", ELL.n),
]
SUPPORT = ONE
for _, value in BASE_UNITS:
    assert value
    SUPPORT *= value
PAID_CACHE = set()

def paid_den(d):
    d = poly(d)
    assert d
    key = str(d)
    if key in PAID_CACHE:
        return
    left = d
    while int(left.total_degree()) > 0:
        tick()
        common = left.gcd(SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.total_degree()) == 0, (
        "unpaid actual source denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

for value in [nn, dd, RR, kk, zz, ELL]:
    paid(value)
    paid(1/value)
for value in [be, tt, aa, bb, JJ, LAM, MU, FF, ELL0]:
    paid(value)
eqr(ELL*bb+ELL0, 0)

class K:
    """The true three-point algebra in (1,v,e), u=0."""
    def __init__(self, a0=0, a1=0, a2=0):
        if isinstance(a0, K):
            self.c = a0.c
        else:
            self.c = (Rat(a0), Rat(a1), Rat(a2))

    def __bool__(self):
        return any(bool(x) for x in self.c)

    def __neg__(self):
        return K(*[-x for x in self.c])

    def __add__(self, other):
        other = K(other)
        return K(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-K(other))

    def __rsub__(self, other):
        return K(other)+(-self)

    def __mul__(self, other):
        other = K(other)
        a0, a1, a2 = self.c
        b0, b1, b2 = other.c
        cross = a1*b2+a2*b1
        return K(
            a0*b0+zz*cross-zz*a2*b2,
            a0*b1+a1*b0+a1*b1-2*zz*nn*cross+zz*a2*b2,
            a0*b2+a2*b0+a1*b1-2*zz*nn*a2*b2,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return K(*[x/other for x in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out, base = K(1), self
        while power:
            if power & 1:
                out = out*base
            power //= 2
            if power:
                base = base*base
        return out

    def __eq__(self, other):
        other = K(other)
        return all(self.c[i] == other.c[i] for i in range(3))

def sumk(values):
    return sum(values, K())

def scalar(value):
    value = K(value)
    assert not value.c[1] and not value.c[2]
    return value.c[0]

def tau_tri(value):
    value = K(value)
    return value.c[0]*nn+value.c[1]/2

BASIS = [K(1), K(0, 1), K(0, 0, 1)]
kv, ke = BASIS[1], BASIS[2]
assert kv*kv == kv+ke
assert kv*ke == K(zz)-kv*(2*zz*nn)
assert ke*ke == K(-zz)+kv*zz-ke*(2*zz*nn)

H = [
    [nn, Rat(1)/2, Rat(0)],
    [Rat(1)/2, Rat(1)/2, Rat(0)],
    [Rat(0), Rat(0), -zz*RR/2],
]
HINV = [
    [2/RR, -2/RR, Rat(0)],
    [-2/RR, 4*nn/RR, Rat(0)],
    [Rat(0), Rat(0), -2/(zz*RR)],
]
AM = [
    [aa-bb, aa+bb-2*JJ, -zz*RR*aa],
    [2*nn*bb-2*dd*aa, -aa-bb+4*nn*JJ, -RR*JJ],
    [JJ/zz-dd, aa+JJ/zz, 2*bb-4*nn*JJ],
]
for i in range(3):
    for j in range(3):
        eqr(sumr(H[i][k]*HINV[k][j] for k in range(3)), int(i == j))
KM = [
    [sumr(AM[i][k]*HINV[k][j] for k in range(3)) for j in range(3)]
    for i in range(3)
]
for i in range(3):
    for j in range(3):
        eqr(KM[i][j], KM[j][i])

TPARAM = [Rat(0), be, Rat(1)]
DM = [list(AM[i])+[dd*TPARAM[i]] for i in range(3)]
DM.append([MU, be/2, -zz*RR/2, Rat(0)])
for row in DM:
    for value in row:
        paid(value)
for row in KM:
    for value in row:
        paid(value)

# Four-point functions in the true y basis (1,v(y),e(y),D).
# Coefficients may themselves depend on the original row-node v(x).
def full(values):
    assert len(values) == 4
    return [K(x) for x in values]

def fadd(v, w):
    return [v[i]+w[i] for i in range(4)]

def fscale(v, c0):
    return [x*c0 for x in v]

def fmul(v, w):
    a0, a1, a2, aD = v
    b0, b1, b2, bD = w
    cross = a1*b2+a2*b1
    return [
        a0*b0+cross*zz-(a2*b2)*zz,
        a0*b1+a1*b0+a1*b1-cross*(2*zz*nn)+(a2*b2)*zz,
        a0*b2+a2*b0+a1*b1-(a2*b2)*(2*zz*nn),
        aD*bD,
    ]

def dact(v):
    return [sumk(v[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ftau(v):
    return v[0]*nn+v[1]/2+v[3]*dd

FONE = full([1, 0, 0, 1])
DVEC = dact(FONE)
assert DVEC == full([aa-bb, 2*nn*bb-2*dd*aa+dd*be, JJ/zz, MU])
eqr(scalar(ftau(DVEC))/2, FF)

def node_N(v):
    v2 = fmul(v, v)
    dminusF = fadd(DVEC, fscale(FONE, -FF))
    tx = ftau(v)
    return (ftau(fmul(dminusF, v2))/2
            -tx*ftau(fmul(DVEC, v))
            +(tx*tx)*FF
            +ftau(fmul(v, dact(v)))/4)

def node_P(v):
    tx = ftau(v)
    v2 = fmul(v, v)
    return ftau(fmul(v2, v))/2-(tx*ftau(v2))*Rat(3)/2+tx**3

ROW = [sumk(BASIS[i]*KM[i][j] for i in range(3)) for j in range(3)]
ROW.append(kv*be+ke)
assert sumk(ROW[j]*BASIS[j] for j in range(3)) == K()
DROW = full([0, be, 1, 0])
NU = node_N(ROW)
PU = node_P(ROW)
RAW_PD = scalar(node_P(DROW))
RAW_ND = scalar(node_N(DROW))
RAW_NW = scalar(node_N(full([0, 1, 0, 0])))

# Complete original means are formed from the actual row-square and D.
ETRI = ftau(fmul(ROW, ROW))
ED_SQUARE = scalar(ftau(fmul(DROW, DROW)))
EVEC = full(list(ETRI.c)+[ED_SQUARE])
EFULL = fadd(fadd(EVEC, fscale(dact(DVEC), -2)),
             fadd(fscale(fmul(DVEC, DVEC), -2), fscale(DVEC, 4*FF)))
ECOEFF = [scalar(value) for value in EFULL]
EK = K(*ECOEFF[:3])
RAW_ED = ECOEFF[3]
RAW_E0 = tau_tri(EK)
RAW_EV = tau_tri(kv*EK)
RAW_EW = tau_tri((ke+K(2*zz*nn))*EK)
N0, NV, NE = NU.c
P0, PV, PE = PU.c

RAW_NAMES = [
    "Nw_original_zero_node",
    "ED_original_fourth_mean",
    "PD_original_D_cubic",
    "ND_original_D_quadratic",
    "E0_original_internal_mean",
    "Ev_original_internal_mean",
    "Ew_original_internal_mean",
    "N0_same_m",
    "Nv_minus_Ne_same_m",
    "P0_minus_2zNv_same_m",
    "Pv_minus_2(1-2zn)Nv_same_m",
    "Pe_minus_2Nv_same_m",
]
RAW = [
    RAW_NW, RAW_ED, RAW_PD, RAW_ND, RAW_E0, RAW_EV, RAW_EW,
    N0, NV-NE, P0-2*zz*NV,
    PV-2*(1-2*zz*nn)*NV, PE-2*NV,
]
assert len(RAW) == 12
for value in RAW:
    paid(value)
NUM = [value.n for value in RAW]
DEN = [value.d for value in RAW]
emit("ALL_TWELVE_ACTUAL_ORIGINAL_SOURCES_FORMED",
     sources=[{"index":i, "name":name, **rprofile(value)}
              for i, (name, value) in enumerate(zip(RAW_NAMES, RAW))],
     flintVersion=getattr(flint, "__version__", "unknown"),
     fullFourthPoint=True, commonMRelation="M+Nv=0, M=4*m^3",
     allSameMNodesFormed=True, projectionStarted=False,
     originalSupport=profile(SUPPORT), statistics=dict(STAT))

# Fixed exact physical bridges, within this one complete invocation.
eqr(RAW_NW, 0)
eqr(RAW_ED, 0)
CX = 2*RR*dd*cc/nn
M0 = (2*(4-RR**2)*bb**2-32*nn*bb*JJ+32*nn**2*JJ**2
      +CX*(JJ-bb)+RR**2*dd*zz/nn)
M1 = (cc*bb**2-6*bb*JJ+8*nn*JJ**2
      +(cc*aa-dd*be+2*dd*zz)*bb-3*aa*JJ
      +zz*(dd**2*(dd-Rat(1)/4)/nn**2-dd*be))
ASTAR = RR**2-RR+1
M2 = (cc*JJ*(JJ-bb)
      +zz*(-2*nn*RR*bb**2+dd*ASTAR*(bb+be/2)/nn
           -2*dd*(RR+2)*JJ-dd**2*cc/(2*nn)-dd*RR*be**2/2)
      +RR*dd*zz**2)
eqr(RAW_E0, M0)
eqr(RAW_EV, RR*M1)
eqr(RAW_EW, RR*M2)
eqr((2*be-1)*M0-2*(4*nn*be-2*nn-1)*M1, ELL*bb+ELL0)
QMONIC = be**2-KN*be/(2*nn*kk)+dd*cc/(4*nn*kk)
QCOEF = 4/(RR*zz*kk)
eqr(QMONIC, QCOEF*(RAW_ND-RAW_PD))
eqr(zz-3*dd*(6*dd*be-cc)/(8*nn**2*kk),
    2*(3*RAW_ND-2*dd*RAW_PD)/(nn*RR*zz*kk))
paid(QMONIC)
paid(QCOEF)
emit("TRUE_QUADRATIC_AND_MEAN_BRIDGES_RETURNED",
     monicBetaQuadratic=rprofile(QMONIC),
     actualDNodeMultiplier=rprofile(QCOEF),
     actualEll=rprofile(ELL), actualZ=rprofile(zz),
     noConjugateNormDenominator=True,
     allTwelveOriginalSourcesAlreadyFormed=True,
     statistics=dict(STAT))

UZ, UO = fmpq_poly([]), fmpq_poly([1])

def uexact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactNPolynomialProducts"] += 1
    return q

def to_univariate(p):
    data = p.to_dict()
    assert all(int(e[1]) == 0 for e in data)
    d = max((int(e[0]) for e in data), default=-1)
    coeffs = [fmpq(0)]*(d+1)
    for e, value in data.items():
        coeffs[int(e[0])] = value
    out = fmpq_poly(coeffs)
    assert from_univariate(out) == p
    return out

def from_univariate(p):
    return CTX.from_dict({(i, 0):p[i]
                         for i in range(int(p.degree())+1) if p[i]})

def uprofile(p):
    data = [(i, str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree":int(p.degree()), "terms":len(data),
            "sha256":hashlib.sha256(raw).hexdigest()}

class QR:
    """Exact QQ(n), with every polynomial division multiplied back."""
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, QR):
            self.n, self.d = n.n, n.d
            return
        if not hasattr(n, "degree"):
            n = fmpq_poly([fmpq(n)])
        d = UO if d is None else d
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        if reduce:
            g = n.gcd(d)
            n, d = uexact(n, g), uexact(d, g)
        lc = d[int(d.degree())]
        self.n = n*(fmpq(1)/lc)
        self.d = d*(fmpq(1)/lc)

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return QR(-self.n, self.d, False)

    def __add__(self, other):
        other = QR(other)
        if not self:
            return other
        if not other:
            return self
        g = self.d.gcd(other.d)
        a, b = uexact(self.d, g), uexact(other.d, g)
        return QR(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-QR(other))

    def __rsub__(self, other):
        return QR(other) + (-self)

    def __mul__(self, other):
        other = QR(other)
        if not self or not other:
            return QR()
        g = self.n.gcd(other.d)
        h = other.n.gcd(self.d)
        return QR(uexact(self.n, g)*uexact(other.n, h),
                  uexact(self.d, h)*uexact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = QR(other)
        assert other
        return self*QR(other.d, other.n, False)

    def __eq__(self, other):
        other = QR(other)
        return self.n*other.d == other.n*self.d

def tr(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def qconst(x):
    x = QR(x)
    return [x] if x else []

QZERO, QONE = [], [QR(1)]

def qadd(a, b):
    n = max(len(a), len(b))
    return tr([(a[i] if i < len(a) else QR())+
               (b[i] if i < len(b) else QR()) for i in range(n)])

def qadd_all(values):
    out = []
    for value in values:
        out = qadd(out, value)
    return out

def qneg(a):
    return [-x for x in a]

def qsub(a, b):
    return qadd(a, qneg(b))

def qscale(a, c):
    c = QR(c)
    return tr([x*c for x in a])

def qmul(a, b):
    tick()
    if not a or not b:
        return []
    out = [QR() for _ in range(len(a)+len(b)-1)]
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i+j] = out[i+j]+x*y
    return tr(out)

def qeq(a, b):
    a, b = tr(a), tr(b)
    return len(a) == len(b) and all(x == y for x, y in zip(a, b))

def qdivrem(a, b):
    tick()
    a, b = tr(a), tr(b)
    assert b
    original = list(a)
    out = [QR() for _ in range(max(0, len(a)-len(b)+1))]
    while a and len(a) >= len(b):
        tick()
        shift = len(a)-len(b)
        c = a[-1]/b[-1]
        out[shift] = out[shift]+c
        for j, value in enumerate(b):
            a[shift+j] = a[shift+j]-c*value
        a = tr(a)
    out = tr(out)
    assert qeq(qadd(qmul(out, b), a), original)
    STAT["taggedEuclideanDivisions"] += 1
    return out, a

def qexact(a, b):
    q, rem = qdivrem(a, b)
    assert not rem
    return q

def qmonic(a):
    a = tr(a)
    return qscale(a, QR(1)/a[-1]) if a else []

def qxgcd(a, b):
    a, b = tr(a), tr(b)
    r0, r1 = list(a), list(b)
    s0, s1 = list(QONE), []
    t0, t1 = [], list(QONE)
    while r1:
        tick()
        quo, rem = qdivrem(r0, r1)
        r0, r1 = r1, rem
        s0, s1 = s1, qsub(s0, qmul(quo, s1))
        t0, t1 = t1, qsub(t0, qmul(quo, t1))
    if r0:
        scale = QR(1)/r0[-1]
        r0, s0, t0 = qscale(r0, scale), qscale(s0, scale), qscale(t0, scale)
    assert qeq(qadd(qmul(s0, a), qmul(t0, b)), r0)
    STAT["taggedPairReturns"] += 1
    return r0, s0, t0

def qgcd(a, b):
    a, b = tr(a), tr(b)
    while b:
        _, rem = qdivrem(a, b)
        a, b = b, rem
    return qmonic(a)

def qfrom_mpoly(p):
    data = p.to_dict()
    dt = max((int(e[1]) for e in data), default=-1)
    out = []
    for j in range(dt+1):
        coeff = CTX.from_dict({(int(e[0]), 0):c
                              for e, c in data.items() if int(e[1]) == j})
        out.append(QR(to_univariate(coeff)))
    return tr(out)

def qprofile(a):
    data = []
    for j, c in enumerate(a):
        if c:
            data.append([j,
                [[i, str(c.n[i])] for i in range(int(c.n.degree())+1) if c.n[i]],
                [[i, str(c.d[i])] for i in range(int(c.d.degree())+1) if c.d[i]]])
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"betaDegree":len(tr(a))-1, "nonzeroCoefficients":len(data),
            "maxNumeratorNDegree":max((int(c.n.degree()) for c in a if c), default=-1),
            "maxDenominatorNDegree":max((int(c.d.degree()) for c in a if c), default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}

def qden_lcm(polys):
    den = UO
    for a in polys:
        for c in a:
            if c:
                den = uexact(den, den.gcd(c.d))*c.d
    if den:
        den = den*(fmpq(1)/den[int(den.degree())])
    return den

def qscaled_mpoly(a, den):
    out = ZERO
    for j, c in enumerate(a):
        if c:
            out += from_univariate(c.n*uexact(den, c.d))*bp**j
    return out

# Every division below uses only the fixed monic beta quadratic.
assert all(int(e[1]) == 0 for e in QMONIC.d.to_dict())
QQUAD = qscale(qfrom_mpoly(QMONIC.n), QR(UO, to_univariate(QMONIC.d)))
assert len(QQUAD) == 3 and QQUAD[-1] == QR(1)

COLS = []
COL_TAGS = []
COL_NAMES = []
COL_DEN = []
for i in range(12):
    for power in (0, 1):
        tick()
        numerator = NUM[i]*(bp**power)
        quotient, remainder = qdivrem(qfrom_mpoly(numerator), QQUAD)
        assert len(remainder) <= 2
        den_n = qden_lcm([quotient, remainder])
        den_poly = from_univariate(den_n)
        paid_den(den_poly)
        qclear = qscaled_mpoly(quotient, den_n)
        rclear = qscaled_mpoly(remainder, den_n)
        r0 = remainder[0] if remainder else QR()
        r1 = remainder[1] if len(remainder) > 1 else QR()
        a0 = r0.n*uexact(den_n, r0.d) if r0 else UZ
        a1 = r1.n*uexact(den_n, r1.d) if r1 else UZ
        assert rclear == from_univariate(a0)+bp*from_univariate(a1)
        tags = [Rat() for _ in range(12)]
        tags[i] = Rat(den_poly*(bp**power)*DEN[i])
        tags[2] = tags[2]+Rat(qclear)*QCOEF
        tags[3] = tags[3]-Rat(qclear)*QCOEF
        assert sumr(tags[j]*RAW[j] for j in range(12)) == Rat(rclear)
        for tag in tags:
            paid(tag)
        COLS.append((a0, a1))
        COL_TAGS.append(tags)
        COL_NAMES.append(RAW_NAMES[i]+("*beta" if power else ""))
        COL_DEN.append(den_n)
        STAT["quadraticColumnReturns"] += 1
assert len(COLS) == 24
emit("ALL_TWENTY_FOUR_COLUMNS_ORDINARY_RETURNED",
     columns=[{"index":i, "name":COL_NAMES[i],
               "constant":uprofile(COLS[i][0]),
               "linear":uprofile(COLS[i][1]),
               "paidPureNClearing":uprofile(COL_DEN[i])}
              for i in range(24)],
     allTwelveOriginalSourcesAlreadyFormed=True,
     eachColumnOriginalTagCount=12,
     noConjugateNormDenominator=True, statistics=dict(STAT))

def uxgcd(a, b):
    """One exact tagged QQ[n] Euclidean chain, with actual multiplication."""
    r0, r1 = a, b
    s0, s1 = UO, UZ
    t0, t1 = UZ, UO
    while r1:
        tick()
        quotient, remainder = divmod(r0, r1)
        assert quotient*r1+remainder == r0
        STAT["taggedEuclideanDivisions"] += 1
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
        t0, t1 = t1, t0-quotient*t1
    if r0:
        scale = fmpq(1)/r0[int(r0.degree())]
        r0, s0, t0 = r0*scale, s0*scale, t0*scale
    assert s0*a+t0*b == r0
    STAT["taggedPairReturns"] += 1
    return r0, s0, t0

def strip_supported_pure_n(g):
    """Only gcd with the already-paid literal actual support; no factor."""
    assert g
    current = from_univariate(g)
    removed = ONE
    while int(current.total_degree()) > 0:
        tick()
        common = current.gcd(SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        current = exact(current, common)
        removed *= common
        STAT["supportedPureNDivisions"] += 1
    assert current*removed == from_univariate(g)
    assert all(int(e[1]) == 0 for e in current.to_dict())
    assert all(int(e[1]) == 0 for e in removed.to_dict())
    paid_den(removed)
    return to_univariate(current), to_univariate(removed)

GEN = UZ
MINORS = []
PAIRS = []
WEIGHTS = []
COVER, REMOVED = UZ, UO
finished_paid_unit = False
for i in range(24):
    for j in range(i+1, 24):
        tick()
        ai, bi = COLS[i]
        aj, bj = COLS[j]
        determinant = ai*bj-aj*bi
        MINORS.append(determinant)
        PAIRS.append((i, j))
        WEIGHTS.append(UZ)
        STAT["fixedModuleMinorCount"] += 1
        if determinant:
            GEN, left, right = uxgcd(GEN, determinant)
            WEIGHTS = [left*weight for weight in WEIGHTS]
            WEIGHTS[-1] += right
            COVER, REMOVED = strip_supported_pure_n(GEN)
            finished_paid_unit = int(COVER.degree()) <= 0
        if len(PAIRS) % 32 == 0 or finished_paid_unit:
            emit("FIXED_TWO_ROW_PREFIX",
                 visitedPairs=len(PAIRS),
                 nonzeroVisitedMinors=sum(bool(x) for x in MINORS),
                 gcd=uprofile(GEN), residualPureNCover=uprofile(COVER),
                 removedOnlyAlreadyPaidFactors=uprofile(REMOVED),
                 allTwentyFourColumnsAlreadyReturned=True,
                 statistics=dict(STAT))
        if finished_paid_unit:
            break
    if finished_paid_unit:
        break

if not GEN:
    emit("FINAL", status="ALL_FIXED_TWO_ROW_MINORS_ZERO",
         allTwelveOriginalSourcesFormed=True, allTwentyFourColumnsReturned=True,
         visitedPairs=len(PAIRS), noPureNCoverClaim=True,
         excludedUAlphaZeroFace=False, ordinaryISPCompleted=False,
         oldFrozenTargetsReplayed=False, statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL, 0)
    raise SystemExit(0)

assert sum((WEIGHTS[i]*MINORS[i] for i in range(len(MINORS))), UZ) == GEN
COVER, REMOVED = strip_supported_pure_n(GEN)
assert COVER*REMOVED == GEN

# The scalar-row cofactor of every fixed minor returns to the same 12 sources.
TAGS = [Rat() for _ in range(12)]
for k, (i, j) in enumerate(PAIRS):
    tick()
    if not WEIGHTS[k]:
        continue
    bi = from_univariate(COLS[i][1])
    bj = from_univariate(COLS[j][1])
    weight = Rat(from_univariate(WEIGHTS[k]))
    for h in range(12):
        cofactor = COL_TAGS[i][h]*Rat(bj)-COL_TAGS[j][h]*Rat(bi)
        TAGS[h] = TAGS[h]+weight*cofactor
TARGET = from_univariate(GEN)
assert sumr(TAGS[i]*RAW[i] for i in range(12)) == Rat(TARGET)
for tag in TAGS:
    paid(tag)

TAG_DEN = ONE
SOURCE_DEN = ONE
for tag in TAGS:
    TAG_DEN = exact(TAG_DEN, TAG_DEN.gcd(tag.d))*tag.d
for den in DEN:
    SOURCE_DEN = exact(SOURCE_DEN, SOURCE_DEN.gcd(den))*den
paid_den(TAG_DEN)
paid_den(SOURCE_DEN)
TAG_POLYS = []
for tag in TAGS:
    value = tag*Rat(TAG_DEN)
    assert value.d == ONE
    TAG_POLYS.append(value.n)

NUM_TAGS = [TAG_POLYS[i]*exact(SOURCE_DEN, DEN[i]) for i in range(12)]
ACTUAL_TAGS = [tag*SOURCE_DEN for tag in TAG_POLYS]
ORDINARY_TARGET = TAG_DEN*SOURCE_DEN*TARGET
assert sum((NUM_TAGS[i]*NUM[i] for i in range(12)), ZERO) == ORDINARY_TARGET
assert sumr(Rat(ACTUAL_TAGS[i])*RAW[i] for i in range(12)) == Rat(ORDINARY_TARGET)
STAT["ordinaryOriginalReturns"] += 3

emit("ALL_TWELVE_ORIGINALS_ORDINARY_RETURNED",
     literalOrdinaryTarget=profile(ORDINARY_TARGET),
     pureNGcd=uprofile(GEN), actualTagClearing=profile(TAG_DEN),
     actualSourceCommonDenominator=profile(SOURCE_DEN),
     numeratorMultipliers=[{"index":i, "name":RAW_NAMES[i], **profile(NUM_TAGS[i])}
                           for i in range(12)],
     actualOriginalMultipliers=[
         {"index":i, "name":RAW_NAMES[i], **profile(ACTUAL_TAGS[i])}
         for i in range(12)],
     actualOrdinarySourceCount=12, allZeroMultipliersRetained=True,
     visitedFixedPairs=len(PAIRS),
     completeOrdinaryReturn=True, statistics=dict(STAT))


# New target. Everything above is the already completed necessary input
# generated inside this same budget, never a separate mathematical test.
tick()
assert int(COVER.degree()) == 3
assert uprofile(COVER)["sha256"] == "db452112821154166e8b17c5908d9304cd3543c1a8b93855d12479e278f528a6"
C3 = COVER
C3_MP = from_univariate(C3)
OLD_NUM_TAGS = list(NUM_TAGS)
OLD_UNIT = TAG_DEN*SOURCE_DEN*from_univariate(REMOVED)
assert ORDINARY_TARGET == OLD_UNIT*C3_MP
assert sum((OLD_NUM_TAGS[i]*NUM[i] for i in range(12)), ZERO) == OLD_UNIT*C3_MP
paid_den(OLD_UNIT)
OLD_SUPPORT = SUPPORT
PHASE = "NEW_WHOLE_C3_PHYSICAL_UNIT_FIELDS"

STAT.update(
    newPhysicalUnitDefinitions=0, factorBackProducts=0,
    constantFieldNDivisions=0, constantFieldInverses=0,
    constantFieldBetaDivisions=0, constantFieldPairReturns=0,
    wholeFieldInputsReturned=0, fieldOriginalReturns=0,
    fieldActualDenominatorReturns=0, fieldModulusReturns=0,
    newPhysicalSupportDivisions=0, multiplicityDAGReturns=0,
    productDAGReturns=0)

def det3(matrix):
    assert len(matrix) == 3 and all(len(row) == 3 for row in matrix)
    return (matrix[0][0]*(matrix[1][1]*matrix[2][2]-matrix[1][2]*matrix[2][1])
            -matrix[0][1]*(matrix[1][0]*matrix[2][2]-matrix[1][2]*matrix[2][0])
            +matrix[0][2]*(matrix[1][0]*matrix[2][1]-matrix[1][1]*matrix[2][0]))

# All these are actual values on the original K4, not beta-conjugate norms.
DET_A = det3(AM)
T_VALUE = kv*be+ke
T_COLUMNS = [(T_VALUE*base).c for base in BASIS]
T_MATRIX = [[T_COLUMNS[j][i] for j in range(3)] for i in range(3)]
DET_MT = det3(T_MATRIX)
eqr(DET_MT, zz*(be*(1-be)**2+zz*(2*nn*be-RR)))
DISC_V = zz*(-4+zz*(4*nn**2+36*nn-27)-32*nn**3*zz**2)
NEW_UNITS = [
    ("actual Nv=-4*m^3, same original m", NV),
    ("det(A)=2*a1*a2*a3*G12*G13*G23", DET_A),
    ("det(M_T)=T1*T2*T3, three actual D edges", DET_MT),
    ("disc(F3)=product of squared actual neighbor differences", DISC_V),
]
for name,value in NEW_UNITS:
    paid(value)
    STAT["newPhysicalUnitDefinitions"] += 1
emit("ALL_NEW_ACTUAL_PHYSICAL_UNIT_SOURCES_FORMED",
     sameOriginalMRelation="Nv+4*m^3=0; original m is a unit",
     units=[{"name":name, **rprofile(value)} for name,value in NEW_UNITS],
     noBetaConjugateNormInverted=True,
     allTwelveActualSourcesAlreadyFormed=True,
     knownNecessaryC3=uprofile(C3), oldOrdinaryPaidUnit=profile(OLD_UNIT),
     oldNecessaryInputNotANewConclusion=True, statistics=dict(STAT))

zero_units = [(name,value) for name,value in NEW_UNITS if not value]
if zero_units:
    # A computed identically-zero actual paid numerator closes the original
    # localized face directly. Keep the real unit relation explicit.
    XCTX = fmpq_mpoly_ctx.get(("n","beta","actual_unit_inverse"),"lex")
    inverse_variable = XCTX.gens()[2]
    zero_name,zero_value = zero_units[0]
    lifted_unit = XCTX.from_dict({(int(e[0]),int(e[1]),0):c
                                 for e,c in zero_value.n.to_dict().items()})
    localization_relation = XCTX.constant(1)-inverse_variable*lifted_unit
    assert localization_relation == XCTX.constant(1)
    emit("FINAL", status="ACTUAL_PAID_PHYSICAL_UNIT_ZERO_ORDINARY_LOCALIZATION_ONE",
         actualUnitName=zero_name, actualUnitNumerator=profile(zero_value.n),
         actualUnitDenominator=profile(zero_value.d),
         literalOrdinaryScalar="1",
         localizationRelation="1-iota*actual_paid_unit_numerator",
         localizationRelationMultiplier=1,
         actualTwelveOriginalMultipliersAllZero=True,
         physicalUnitPayerExplicit=True, excludedUAlphaZeroFace=True,
         excludedEntireUZeroFace=False, excludedGeneralThreeNeighborK4=False,
         ordinaryISPCompleted=False, mathematicalPilotPerformed=False,
         statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

SUPPORT = OLD_SUPPORT
for name,value in NEW_UNITS:
    SUPPORT *= value.n
assert SUPPORT
for name,value in NEW_UNITS:
    paid(1/value)

# Preserve the literal actual unit; never enlarge it to pay a conjugate.
emit("NEW_WHOLE_C3_INPUT_READY",
     necessaryC3=uprofile(C3), oldNecessaryOrdinaryUnit=profile(OLD_UNIT),
     oldSupport=profile(OLD_SUPPORT), newActualPhysicalSupport=profile(SUPPORT),
     allTwelveOriginalLabels=RAW_NAMES,
     fixedFieldSourceOrder=list(range(12)),
     betaRingNotASelectedRoot=True,
     knownC3InputGenerationIncludedInBudget=True,
     statistics=dict(STAT))

factor_content,factor_pairs = C3.factor(monic=True)
assert factor_content
FACTORS = [(f,int(m)) for f,m in factor_pairs]
FACTORS.sort(key=lambda fm: (int(fm[0].degree()),
    tuple(str(fm[0][i]) for i in range(int(fm[0].degree())+1))))
factor_product = fmpq_poly([factor_content])
for factor,multiplicity in FACTORS:
    assert int(factor.degree()) >= 1 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_product *= factor**multiplicity
assert factor_product == C3
STAT["factorBackProducts"] += 1
emit("ENTIRE_C3_QQ_FACTORIZATION_RETURNED",
     content=str(factor_content), cover=uprofile(C3),
     factors=[{"index":i,"multiplicity":m,**uprofile(f)}
              for i,(f,m) in enumerate(FACTORS)],
     completeFactorProductReturned=True, allOriginalMultiplicitiesRetained=True,
     selectedComplexRoots=False, statistics=dict(STAT))

# Only unused necessary-input Euclid temporaries are released.
del TAGS, COL_TAGS, WEIGHTS, MINORS, PAIRS, COLS
del TAG_POLYS, NUM_TAGS, ACTUAL_TAGS
MOD = None
INV_CACHE = {}

def udivrem_field(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert q*b+rem == a
    assert not rem or int(rem.degree()) < int(b.degree())
    STAT["constantFieldNDivisions"] += 1
    return q, rem

def ureduce(a):
    return udivrem_field(a, MOD)[1]

def uinverse_field(a):
    a = ureduce(a)
    assert a
    key = str(a)
    if key in INV_CACHE:
        return INV_CACHE[key]
    r0, r1 = a, MOD
    s0, s1 = UO, UZ
    t0, t1 = UZ, UO
    while r1:
        quo, rem = udivrem_field(r0, r1)
        r0, r1 = r1, rem
        s0, s1 = s1, s0-quo*s1
        t0, t1 = t1, t0-quo*t1
    assert int(r0.degree()) == 0 and r0[0]
    scale = fmpq(1)/r0[0]
    s0, t0 = s0*scale, t0*scale
    assert s0*a+t0*MOD == UO
    inv = ureduce(s0)
    assert ureduce(a*inv) == UO
    if len(INV_CACHE) < 2048:
        INV_CACHE[key] = inv
    STAT["constantFieldInverses"] += 1
    return inv

class KF:
    """Whole exact constant field QQ[n]/MOD, without any embedding."""
    def __init__(self, value=0):
        if isinstance(value, KF):
            self.v = value.v
            return
        if not hasattr(value, "degree"):
            value = fmpq_poly([fmpq(value)])
        self.v = ureduce(value)

    def __bool__(self):
        return bool(self.v)

    def __neg__(self):
        return KF(-self.v)

    def __add__(self, other):
        return KF(self.v+KF(other).v)

    __radd__ = __add__

    def __sub__(self, other):
        return KF(self.v-KF(other).v)

    def __rsub__(self, other):
        return KF(other)-self

    def __mul__(self, other):
        return KF(self.v*KF(other).v)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = KF(other)
        assert other
        return KF(self.v*uinverse_field(other.v))

    def __eq__(self, other):
        return self.v == KF(other).v

def ktrim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def kadd(a, b):
    return ktrim([(a[i] if i < len(a) else KF())+
                  (b[i] if i < len(b) else KF())
                  for i in range(max(len(a), len(b)))])

def ksum(values):
    out = []
    for value in values:
        out = kadd(out, value)
    return out

def ksub(a, b):
    return kadd(a, [-x for x in b])

def kscale(a, c):
    c = KF(c)
    return ktrim([x*c for x in a])

def kmul(a, b):
    tick()
    if not a or not b:
        return []
    out = [KF() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    out[i+j] = out[i+j]+x*y
    return ktrim(out)

def keq(a, b):
    a, b = ktrim(a), ktrim(b)
    return len(a) == len(b) and all(x == y for x,y in zip(a,b))

def kdivrem(a, b):
    tick()
    a, b = ktrim(a), ktrim(b)
    assert b
    original = list(a)
    quo = [KF() for _ in range(max(0,len(a)-len(b)+1))]
    while a and len(a) >= len(b):
        shift = len(a)-len(b)
        c = a[-1]/b[-1]
        quo[shift] = quo[shift]+c
        for j,x in enumerate(b):
            a[shift+j] = a[shift+j]-c*x
        a = ktrim(a)
    quo = ktrim(quo)
    assert keq(kadd(kmul(quo,b),a),original)
    STAT["constantFieldBetaDivisions"] += 1
    return quo,a

def kexact(a, b):
    quo,rem = kdivrem(a,b)
    assert not rem
    return quo

def kmonic(a):
    a = ktrim(a)
    return kscale(a,KF(1)/a[-1]) if a else []

def kxgcd(a, b):
    a,b = ktrim(a),ktrim(b)
    r0,r1 = list(a),list(b)
    s0,s1 = [KF(1)],[]
    t0,t1 = [],[KF(1)]
    while r1:
        quo,rem = kdivrem(r0,r1)
        r0,r1 = r1,rem
        s0,s1 = s1,ksub(s0,kmul(quo,s1))
        t0,t1 = t1,ksub(t0,kmul(quo,t1))
    if r0:
        c = KF(1)/r0[-1]
        r0,s0,t0 = kscale(r0,c),kscale(s0,c),kscale(t0,c)
    assert keq(kadd(kmul(s0,a),kmul(t0,b)),r0)
    STAT["constantFieldPairReturns"] += 1
    return r0,s0,t0

def kgcd(a,b):
    a,b = ktrim(a),ktrim(b)
    while b:
        _,rem = kdivrem(a,b)
        a,b = b,rem
    return kmonic(a)



def kfrom_mpoly(p):
    data = p.to_dict()
    degree = max((int(e[1]) for e in data), default=-1)
    out = []
    for j in range(degree+1):
        coeff = CTX.from_dict({(int(e[0]), 0):c
                              for e,c in data.items() if int(e[1]) == j})
        out.append(KF(to_univariate(coeff)))
    return ktrim(out)

def kto_mpoly(a):
    return sum((from_univariate(c.v)*bp**j
                for j,c in enumerate(a) if c), ZERO)

def kprofile(a):
    data = [[j, [[i,str(c.v[i])] for i in range(int(c.v.degree())+1) if c.v[i]]]
            for j,c in enumerate(a) if c]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"betaDegree":len(ktrim(a))-1, "nonzeroCoefficients":len(data),
            "maxReducedNDegree":max((int(c.v.degree()) for c in a if c), default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}



def field_source_transport(weights, projected_target, factor_mp):
    """Expanded original twelve-source identity plus the exact modulus."""
    assert len(weights) == 12
    field_target = kfrom_mpoly(projected_target)
    assert keq(ksum(kmul(weights[i], FIELD_N[i]) for i in range(12)),
               field_target)
    lifted = [kto_mpoly(value) for value in weights]
    total = sum((lifted[i]*NUM[i] for i in range(12)), ZERO)
    cofactor = exact(projected_target-total, factor_mp)
    assert total+cofactor*factor_mp == projected_target
    actual_tags = [lifted[i]*DEN[i] for i in range(12)]
    for i in range(12):
        assert Rat(actual_tags[i])*RAW[i] == Rat(lifted[i]*NUM[i])
        STAT["fieldActualDenominatorReturns"] += 1
    assert (sumr(Rat(actual_tags[i])*RAW[i] for i in range(12))
            +Rat(cofactor*factor_mp)) == Rat(projected_target)
    STAT["fieldOriginalReturns"] += 2
    STAT["fieldModulusReturns"] += 1
    return lifted,cofactor,actual_tags

# Finite polynomial DAG. Each base identity is expanded and actually
# returned. Only integer power and ordinary product identities are used
# for original factor multiplicity and the complete final combination.
DAG = []
DAG_IDENTITIES = []

def leaf(value):
    value = poly(value)
    DAG.append(("polynomial",value))
    return len(DAG)-1

def addids(ids):
    ids = tuple(ids)
    if not ids:
        return leaf(ZERO)
    DAG.append(("add",ids))
    return len(DAG)-1

def mulid(a,b):
    assert 0 <= a < len(DAG) and 0 <= b < len(DAG)
    DAG.append(("mul",int(a),int(b)))
    return len(DAG)-1

def powid(a,n):
    assert 0 <= a < len(DAG) and isinstance(n,int) and n >= 0
    DAG.append(("pow",int(a),n))
    return len(DAG)-1

S_ID = leaf(SUPPORT)
ACC_TAGS = [leaf(ZERO) for _ in range(12)]
ACC_COFACTOR = leaf(ONE)
ACC_TARGET_ID = leaf(ONE)
ACC_SUPPORT_EXPONENT = 0
RESOLVED_PRODUCT = ONE
OPEN_PRODUCT = ONE
COMPONENTS = []

for field_index,(factor,multiplicity) in enumerate(FACTORS):
    tick()
    MOD = factor
    INV_CACHE = {}
    factor_mp = from_univariate(factor)
    factor_power = factor_mp**multiplicity

    # Every actual numerator and denominator is retained before any gcd.
    # No beta polynomial is inverted, and no root is selected.
    FIELD_N = [kfrom_mpoly(value) for value in NUM]
    FIELD_D = [kfrom_mpoly(value) for value in DEN]
    FIELD_UNITS = [(name,kfrom_mpoly(value.n),kfrom_mpoly(value.d))
                   for name,value in NEW_UNITS]
    FS = kfrom_mpoly(SUPPORT)
    FIELD_Q_N = kfrom_mpoly(QMONIC.n)
    FIELD_Q_D = kfrom_mpoly(QMONIC.d)
    STAT["wholeFieldInputsReturned"] += 1
    emit("WHOLE_C3_FIELD_ALL_TWELVE_ORIGINALS_AND_PHYSICAL_UNITS_READY",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         allTwelveActualSourcePairs=[
             {"index":i,"name":RAW_NAMES[i],
              "numerator":kprofile(FIELD_N[i]),"denominator":kprofile(FIELD_D[i])}
             for i in range(12)],
         sameOriginalMAndGramUnitPairs=[
             {"name":name,"numerator":kprofile(num),"denominator":kprofile(den)}
             for name,num,den in FIELD_UNITS],
         wholeOriginalBetaQuadraticNumerator=kprofile(FIELD_Q_N),
         wholeOriginalBetaQuadraticDenominator=kprofile(FIELD_Q_D),
         actualPaidSupport=kprofile(FS),
         wholeRationalConstantField=True,selectedComplexRoot=False,
         betaDiscriminantNotInverted=True, betaConjugateNormNotInverted=True,
         originalFactorMultiplicityRetained=True, statistics=dict(STAT))

    visited_sources = []
    final_gcd = []
    field_exp = 0
    if not FS:
        # A whole constant field is on an actual paid support zero face.
        # All its original inputs above are still formed; no beta inverse.
        ntags = [ZERO for _ in range(12)]
        actual_tags = [ZERO for _ in range(12)]
        base_target = SUPPORT
        cofactor = exact(SUPPORT,factor_mp)
        assert cofactor*factor_mp == base_target
        assert sum((ntags[i]*NUM[i] for i in range(12)),ZERO)+cofactor*factor_mp == base_target
        assert sumr(Rat(actual_tags[i])*RAW[i] for i in range(12))+Rat(cofactor*factor_mp) == Rat(base_target)
        field_exp = 1
        field_status = "WHOLE_FIELD_ACTUAL_PAID_SUPPORT_ZERO_ORDINARY_RETURN"
        STAT["fieldOriginalReturns"] += 2
        STAT["fieldActualDenominatorReturns"] += 12
        STAT["fieldModulusReturns"] += 1
    else:
        # A zero denominator polynomial would force the paid support zero.
        assert all(FIELD_D)
        assert all(num and den for _,num,den in FIELD_UNITS)
        gen = []
        weights = [[] for _ in range(12)]
        for i in range(12):
            tick()
            visited_sources.append(i)
            if FIELD_N[i]:
                gen,left,right = kxgcd(gen,FIELD_N[i])
                weights = [kmul(left,value) for value in weights]
                weights[i] = kadd(weights[i],right)
                assert keq(ksum(kmul(weights[j],FIELD_N[j]) for j in range(12)),gen)
                emit("WHOLE_C3_FIELD_FIXED_ORIGINAL_SOURCE_GCD_STAGE",
                     fieldIndex=field_index,appendedSourceIndex=i,
                     appendedSourceName=RAW_NAMES[i],
                     gcd=kprofile(gen),visitedSourceCount=len(visited_sources),
                     allTwelveOriginalSourcesAndPhysicalUnitsAlreadyFormed=True,
                     statistics=dict(STAT))
            if len(gen) == 1:
                break
        final_gcd = list(gen)
        if not gen:
            OPEN_PRODUCT *= factor_power
            COMPONENTS.append({
                "index":field_index,"closed":False,
                "status":"ALL_TWELVE_ORIGINAL_NUMERATORS_ZERO",
                "multiplicity":multiplicity,**uprofile(factor)})
            emit("WHOLE_C3_FIELD_ALL_ORIGINAL_NUMERATORS_ZERO",
                 fieldIndex=field_index,factor=uprofile(factor),
                 originalMultiplicityRetained=multiplicity,
                 allActualDenominatorsAndPhysicalUnitsFormed=True,
                 noOrdinaryUnitClaim=True,noReplacementTarget=True,
                 statistics=dict(STAT))
            continue

        assert keq(ksum(kmul(weights[i],FIELD_N[i]) for i in range(12)),gen)
        remain = list(gen)
        to_support = [KF(1)]
        supported = True
        while len(remain) > 1:
            tick()
            common = kgcd(remain,FS)
            if len(common) <= 1:
                supported = False
                break
            remain = kexact(remain,common)
            to_support = kmul(to_support,kexact(FS,common))
            field_exp += 1
            STAT["newPhysicalSupportDivisions"] += 1

        if not supported:
            # This is still an expanded ordinary necessary beta condition;
            # it does not close the entire constant field.
            base_target = kto_mpoly(gen)
            ntags,cofactor,actual_tags = field_source_transport(
                weights,base_target,factor_mp)
            OPEN_PRODUCT *= factor_power
            COMPONENTS.append({
                "index":field_index,"closed":False,
                "status":"UNPAID_WHOLE_BETA_GCD_REMAINS",
                "multiplicity":multiplicity,**uprofile(factor)})
            emit("WHOLE_C3_FIELD_ORDINARY_BETA_CONDITION_REMAINS",
                 fieldIndex=field_index,factor=uprofile(factor),
                 originalMultiplicityRetained=multiplicity,
                 fixedVisitedSourceOrder=visited_sources,
                 genericGcd=kprofile(gen),unpaidBetaRemainder=kprofile(remain),
                 literalNecessaryTarget=profile(base_target),
                 actualModulusCofactor=profile(cofactor),
                 allTwelveNumeratorMultipliers=[
                     {"index":i,"name":RAW_NAMES[i],**profile(ntags[i])}
                     for i in range(12)],
                 allTwelveActualOriginalMultipliers=[
                     {"index":i,"name":RAW_NAMES[i],**profile(actual_tags[i])}
                     for i in range(12)],
                 allActualDenominatorsReturned=True,
                 noFieldExclusionClaim=True,noReplacementTarget=True,
                 statistics=dict(STAT))
            continue

        assert keq(remain,[KF(1)])
        target_field = [KF(1)]
        for _ in range(field_exp):
            target_field = kmul(target_field,FS)
        assert keq(kmul(gen,to_support),target_field)
        weights = [kmul(value,to_support) for value in weights]
        assert keq(ksum(kmul(weights[i],FIELD_N[i]) for i in range(12)),
                   target_field)
        base_target = SUPPORT**field_exp
        ntags,cofactor,actual_tags = field_source_transport(
            weights,base_target,factor_mp)
        field_status = "WHOLE_FIELD_TWELVE_ORIGINALS_PHYSICAL_UNIT_ORDINARY_RETURN"

    assert base_target == SUPPORT**field_exp
    emit("WHOLE_C3_FIELD_ORDINARY_TWELVE_ORIGINAL_RETURN",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,status=field_status,
         fixedVisitedSourceOrder=visited_sources,
         genericGcd=kprofile(final_gcd),
         literalActualPhysicalSupportExponent=field_exp,
         literalBaseTarget=profile(base_target),
         actualModulusCofactor=profile(cofactor),
         allTwelveNumeratorMultipliers=[
             {"index":i,"name":RAW_NAMES[i],**profile(ntags[i])}
             for i in range(12)],
         allTwelveActualOriginalMultipliers=[
             {"index":i,"name":RAW_NAMES[i],**profile(actual_tags[i])}
             for i in range(12)],
         entireRationalConstantFieldReturned=True,
         betaPolynomialMultiplicityNotRadicalized=True,
         allActualDenominatorsReturned=True,
         betaConjugateNormNotInverted=True,statistics=dict(STAT))

    # Expanded base: sum(ntags_i*NUM_i)+cofactor*f=SUPPORT^field_exp.
    # Keep the original f multiplicity, not its square-free reduction.
    bt_id = leaf(base_target)
    bc_id = leaf(cofactor)
    f_id = leaf(factor_mp)
    bf_id = mulid(bc_id,f_id)
    geom_id = addids(
        mulid(powid(bt_id,multiplicity-1-j),powid(bf_id,j))
        for j in range(multiplicity))
    thick_tags = [mulid(leaf(value),geom_id) for value in ntags]
    thick_cofactor = powid(bc_id,multiplicity)
    thick_target = powid(bt_id,multiplicity)
    thick_support_exp = field_exp*multiplicity
    DAG_IDENTITIES.append({
        "kind":"exact-original-factor-multiplicity",
        "baseExpandedTwelveSourceIdentityReturned":True,
        "baseActualDenominatorsReturned":True,
        "multiplicity":multiplicity,"factorPower":leaf(factor_power),
        "numeratorTags":list(thick_tags),"cofactor":thick_cofactor,
        "target":thick_target,"supportExponent":thick_support_exp,
        "geometricSum":geom_id,
    })
    STAT["multiplicityDAGReturns"] += 1

    old_product_id = leaf(RESOLVED_PRODUCT)
    old_target_id = ACC_TARGET_ID
    next_tags = [
        addids((mulid(thick_target,ACC_TAGS[i]),
                mulid(mulid(ACC_COFACTOR,old_product_id),thick_tags[i])))
        for i in range(12)]
    next_cofactor = mulid(ACC_COFACTOR,thick_cofactor)
    next_support_exp = ACC_SUPPORT_EXPONENT+thick_support_exp
    next_target = powid(S_ID,next_support_exp)
    RESOLVED_PRODUCT *= factor_power
    ACC_TAGS,ACC_COFACTOR,ACC_TARGET_ID = next_tags,next_cofactor,next_target
    ACC_SUPPORT_EXPONENT = next_support_exp
    DAG_IDENTITIES.append({
        "kind":"exact-complete-closed-product",
        "previousTarget":old_target_id,"newComponentTarget":thick_target,
        "closedProduct":leaf(RESOLVED_PRODUCT),
        "numeratorTags":list(ACC_TAGS),"cofactor":ACC_COFACTOR,
        "target":ACC_TARGET_ID,"supportExponent":ACC_SUPPORT_EXPONENT,
        "ordinaryIntegerPowerAndProductRulesOnly":True,
    })
    STAT["productDAGReturns"] += 1
    COMPONENTS.append({
        "index":field_index,"closed":True,"status":field_status,
        "multiplicity":multiplicity,"baseSupportExponent":field_exp,
        **uprofile(factor)})
    emit("WHOLE_C3_FIELD_ORIGINAL_MULTIPLICITY_AND_FULL_GLUE_RETURNED",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         cumulativeClosedProduct=profile(RESOLVED_PRODUCT),
         cumulativeSupportExponent=ACC_SUPPORT_EXPONENT,
         actualBaseIdentityExpandedAndReturned=True,
         allTwelveOriginalLabelsAndDenominatorsRetained=True,
         completeFinitePolynomialDAG=True,
         expandedThickOrGlobalMultipliersComputed=False,
         dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
         statistics=dict(STAT))

assert RESOLVED_PRODUCT*OPEN_PRODUCT*factor_content == C3_MP
old_open_id = leaf(OLD_UNIT*OPEN_PRODUCT)
FINAL_NUMERATOR_TAGS = [
    addids((mulid(old_open_id,ACC_TAGS[i]),
            mulid(ACC_COFACTOR,leaf(OLD_NUM_TAGS[i]/factor_content))))
    for i in range(12)]
FINAL_ACTUAL_TAGS = [
    mulid(FINAL_NUMERATOR_TAGS[i],leaf(DEN[i])) for i in range(12)]
FINAL_TARGET = mulid(old_open_id,ACC_TARGET_ID)
DAG_IDENTITIES.append({
    "kind":"known-C3-ordinary-input-substitution",
    "oldExpandedTwelveSourceIdentityReturned":True,
    "completeC3FactorProductReturned":True,
    "numeratorTags":list(FINAL_NUMERATOR_TAGS),
    "actualOriginalTags":list(FINAL_ACTUAL_TAGS),
    "literalTarget":FINAL_TARGET,
    "oldActualUnit":leaf(OLD_UNIT),"openProduct":leaf(OPEN_PRODUCT),
    "supportExponent":ACC_SUPPORT_EXPONENT,
    "allActualOriginalDenominatorsReturned":True,
    "noExtraExpansionOfOldUnitIntoSupportPower":True,
})
STAT["productDAGReturns"] += 1

dag_meta = []
for node in DAG:
    if node[0] == "polynomial":
        dag_meta.append(["polynomial",profile(node[1])["sha256"]])
    else:
        dag_meta.append(list(node))
dag_raw = json.dumps({"nodes":dag_meta,"identities":DAG_IDENTITIES},
                    sort_keys=True,separators=(",", ":")).encode()
dag_sha = hashlib.sha256(dag_raw).hexdigest()
all_closed = int(OPEN_PRODUCT.total_degree()) == 0
emit("FINAL",
     status=("ENTIRE_U_ALPHA_ZERO_ORIGINAL_K4_FACE_ORDINARY_UNIT"
             if all_closed else
             "REMAINING_C3_WHOLE_FIELDS_WITH_ORIGINAL_MULTIPLICITY"),
     excludedUAlphaZeroFace=all_closed,excludedEntireUZeroFace=False,
     excludedGeneralThreeNeighborK4=False,ordinaryISPCompleted=False,
     allQQFactorsAccountedFor=True,allWholeConstantFieldsProcessed=True,
     factorCount=len(FACTORS),components=COMPONENTS,
     remainingOriginalMultiplicityPureNCover=profile(OPEN_PRODUCT),
     oldActualPaidUnit=profile(OLD_UNIT),
     newActualPhysicalSupport=profile(SUPPORT),
     literalTargetFactors="OLD_UNIT*OPEN_PRODUCT*Sphysical^E",
     cumulativeSupportExponent=ACC_SUPPORT_EXPONENT,
     ordinaryTwelveNumeratorTagCount=len(FINAL_NUMERATOR_TAGS),
     actualTwelveOriginalTagCount=len(FINAL_ACTUAL_TAGS),
     allActualOriginalDenominatorsReturned=True,
     completeOriginalMultiplicityAndGlobalOrdinaryDAG=True,
     dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
     dagStructureAndLeafProfilesSha256=dag_sha,
     expandedThickOrGlobalMultipliersComputed=False,
     sameOriginalMRetained=True,betaDiscriminantNotInverted=True,
     noBetaConjugateNormInverse=True,selectedComplexRoots=False,
     knownC3InputGenerationIncludedInBudget=True,
     oldFrozenTargetsReplayed=False,alternateTargetCount=0,
     allCoefficientDataKeptInMemoryOnly=True,statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
