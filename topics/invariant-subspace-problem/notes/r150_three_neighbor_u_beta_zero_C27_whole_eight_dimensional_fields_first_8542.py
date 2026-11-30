#!/usr/bin/env python3
"""FIRST whole C27 fields on u=beta=0, with the entire 8D algebra.

The already returned twelve-source, 96-column, fixed-S^8 construction is
generated once as necessary input inside this same 120 s / 1 GiB budget.
Its known degree-27 profile is checked before the new target starts.
No old execution entry or external coefficient input is used.

New target: one complete QQ factorization of C27; every full constant
field, every original multiplicity, all twelve actual numerators and
denominators, the whole monic quartic times quadratic algebra, all 96
ordinary columns, and the same fixed S^8. Coefficient specialization is
returned with its actual factor cofactor. No k/b root, norm inverse,
generic-n pivot reuse, alternate support power or selected field tail.

Each closed field has a full ordinary twelve-source plus factor base,
original-multiplicity geometric identity, and accumulated finite DAG.
The final target combines the old C27 ordinary certificate with the
actual closed product. Unresolved factors remain in the necessary cover.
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

PHASE = "KNOWN_C27_NECESSARY_INPUT_GENERATION"

def emit(stage, **values):
    if PHASE == "KNOWN_C27_NECESSARY_INPUT_GENERATION":
        if stage in ("EIGHT_COLUMN_SOURCE_BLOCK_RETURNED",
                     "FIXED_COLUMN_PIVOT_RETURNED"):
            return
        if stage == "ORDINARY_TWELVE_SOURCE_FINITE_DAG_RETURNED":
            for name in ("rawSourceNumeratorProfiles",
                         "rawSourceDenominatorProfiles"):
                values.pop(name,None)
        if stage == "FINAL":
            stage = "KNOWN_C27_NECESSARY_INPUT_COMPLETE"
            values = {
                "knownInputStatus":values["status"],
                "necessaryPureN":values.get("necessaryPureN"),
                "ordinaryCertificateSha256":values.get("ordinaryCertificateSha256"),
                "sourceCount":12,"columnCount":96,"fixedTargetPower":8,
                "notANewMathematicalConclusion":True,
                "statistics":dict(STAT),
            }
    values.update(stage=stage, phase=PHASE,
                  seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", target="WHOLE_C27_FIELDS_AND_ORIGINAL_MULTIPLICITIES",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint",
     fixedSourceCount=12, fixedColumnCount=96, fixedAlgebraDimension=8,
     newTargetInvocation=1, mathematicalInputsImported=False,
     oldFrozenTargetsReplayed=False, coefficientOutput=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactPhysicalPolynomialProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "exactNPolynomialProducts": 0,
    "monicDivisionReturns": 0,
    "originalColumnReturns": 0,
    "moduleColumnReturns": 0,
    "targetProductReturns": 0,
    "ordinaryOriginalReturns": 0,
    "paidPureNDivisions": 0,
}
CTX = fmpq_mpoly_ctx.get(("n", "k", "b"), "lex")
np, kp, bp = CTX.gens()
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
    STAT["exactPhysicalPolynomialProducts"] += 1
    return q

def profile(p):
    p = poly(p)
    terms = [(list(map(int, e)), str(c))
             for e, c in sorted(p.to_dict().items())]
    raw = json.dumps(terms, separators=(",", ":")).encode()
    return {
        "degrees": list(map(int, p.degrees())) if p else [-1, -1, -1],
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



# Entire beta=0 coordinates. c is paid only on this beta=0 face.
nn, rk, bb = Rat(np), Rat(kp), Rat(bp)
dd, RR, cc = 1-nn, 2*nn-1, 3-2*nn
ss = rk+3*dd
aa = -dd/(2*nn)
al = rk*ss/(4*dd*nn**2)
zz = rk*ss**2/(8*dd*nn**3)
JJ = zz/2+al*(RR*nn*al-dd**2/nn)
LAM = RR*aa
MU = nn*al
FF = LAM/2+dd*MU

BASE_UNITS = [
    ("n", nn.n),
    ("d=1-n", dd.n),
    ("R=2n-1", RR.n),
    ("c=3-2n: paid only on u=beta=0", cc.n),
    ("k: original PD restoration and alpha unit", rk.n),
    ("s=k+3d: original z/alpha", ss.n),
    ("k+d: original Q", (rk+dd).n),
    ("1-4d-2k: original kappa", (1-4*dd-2*rk).n),
]
OLD_SUPPORT = ONE
for _, value in BASE_UNITS:
    assert value
    OLD_SUPPORT *= value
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
        common = left.gcd(OLD_SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.total_degree()) == 0, (
        "unpaid actual physical denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

for _, value in BASE_UNITS:
    paid(1/Rat(value))
for value in [nn, dd, RR, cc, ss, aa, al, zz, JJ, LAM, MU, FF]:
    paid(value)
paid(1/al)
paid(1/zz)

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

TPARAM = [al, Rat(0), Rat(1)]
DM = [list(AM[i])+[dd*TPARAM[i]] for i in range(3)]
DM.append([MU, al/2, -zz*RR/2, Rat(0)])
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
assert DVEC == full([aa-bb+dd*al, 2*nn*bb-2*dd*aa, JJ/zz, MU])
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
ROW.append(K(al)+ke)
assert sumk(ROW[j]*BASIS[j] for j in range(3)) == K()
DROW = full([al, 0, 1, 0])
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
     originalSupport=profile(OLD_SUPPORT), statistics=dict(STAT))


# Original D/mean bridges, with all twelve raw sources already formed.
eqr(RAW_NW, 0)
eqr(RAW_ED, 0)
eqr(RAW_PD, 0)
PD_TRUE = (-2*nn*zz**2+3*dd*al*zz+2*dd*nn*al**3)
eqr(PD_TRUE, -4*RAW_PD/RR)
QACT = RR*(zz+2*nn*al**2)/4
KAPPA = cc*al-4*nn*zz
DELTA = (dd*cc*al**2-8*dd*nn*zz*al+cc*zz/2+4*nn**2*zz**2)
eqr(QACT, RR*zz*(rk+dd)/(4*dd))
eqr(KAPPA, al*(1-4*dd-2*rk))
eqr(dd*DELTA-4*nn*QACT*KAPPA,
    8*nn*(RAW_ND-dd*RAW_PD)/RR)

CX = 2*RR*dd*cc/nn
M0 = (2*(4-RR**2)*bb**2-(32*nn*JJ+CX)*bb
      +32*nn**2*JJ**2+CX*JJ+RR**2*dd*zz/nn
      +2*dd*nn*RR**2*al**2)
B1 = -6*JJ+cc*aa-dd*cc*al+2*dd*zz
C1 = (8*nn*JJ**2-3*aa*JJ+dd**3*al/nn-dd*RR*al**2/2
      +zz*dd**2*(dd-Rat(1)/4)/nn**2)
M1 = cc*bb**2+B1*bb+C1
ASTAR = RR**2-RR+1
B2 = -cc*JJ+zz*dd*ASTAR/nn
C2 = (cc*JJ**2+cc*dd*al*JJ
      +zz*(-2*dd*(RR+2)*JJ-dd**2*cc/(2*nn)-2*dd**2*RR*al)
      +RR*dd*zz**2)
M2 = -2*nn*RR*zz*bb**2+B2*bb+C2
eqr(RAW_E0, M0)
eqr(RAW_EV, RR*M1)
eqr(RAW_EW, RR*M2)

K4 = (2*dd**2*rk*(rk**2+2*dd*rk+dd*nn)+2*dd**3*cc*nn
      -RR*rk*(rk+3*dd)*(rk+dd)*(1-4*dd-2*rk))
QK_RAT = K4/(2*RR)
QB_RAT = bb**2+(B1/cc)*bb+C1/cc
GK = 8*dd*nn*rk/(RR**2*al**2)
GB = 1/(RR*cc)
eqr(K4, (2*dd*rk/al**2)*(dd*DELTA-4*nn*QACT*KAPPA))
eqr(QK_RAT, GK*(RAW_ND-dd*RAW_PD))
eqr(QB_RAT, GB*RAW_EV)
for value in [QACT, KAPPA, DELTA, QK_RAT, QB_RAT, GK, GB]:
    paid(value)

def det3(matrix):
    return (matrix[0][0]*(matrix[1][1]*matrix[2][2]-matrix[1][2]*matrix[2][1])
            -matrix[0][1]*(matrix[1][0]*matrix[2][2]-matrix[1][2]*matrix[2][0])
            +matrix[0][2]*(matrix[1][0]*matrix[2][1]-matrix[1][1]*matrix[2][0]))

TACT = K(al)+ke
MT_COLUMNS = [(TACT*v).c for v in BASIS]
MT = [[MT_COLUMNS[j][i] for j in range(3)] for i in range(3)]
DET_A = det3(AM)
DET_MT = det3(MT)
DISC_V = zz*(-4+zz*(4*nn**2+36*nn-27)-32*nn**3*zz**2)
PHYSICAL_UNITS = [
    ("Nv=-4*m^3: actual same-m H nodes, m unit", NV),
    ("det(A)=2*a1*a2*a3*G12*G13*G23: actual K4 edges", DET_A),
    ("det(M_T)=T(v1)*T(v2)*T(v3): actual D edges", DET_MT),
    ("disc(v cubic)=product (vi-vj)^2: original distinct neighbors", DISC_V),
]
for _, value in PHYSICAL_UNITS:
    paid(value)
SUPPORT_FACTORS = [value for _, value in BASE_UNITS]
SUPPORT_FACTOR_NAMES = [name for name, _ in BASE_UNITS]
for name, value in PHYSICAL_UNITS:
    SUPPORT_FACTORS.append(value.n)
    SUPPORT_FACTOR_NAMES.append(name+"; actual numerator")
ZERO_PAID_UNITS = [name for name, value in PHYSICAL_UNITS if not value]

emit("TRUE_MONIC_BRIDGES_AND_ACTUAL_PHYSICAL_SUPPORT_FORMED",
     quartic=rprofile(QK_RAT), bQuadratic=rprofile(QB_RAT),
     originalQuarticMultiplier=rprofile(GK),
     originalMeanMultiplier=rprofile(GB),
     actualPhysicalUnits=[{"name":name, **rprofile(value)}
                          for name,value in PHYSICAL_UNITS],
     literalSupportFactorCount=len(SUPPORT_FACTORS),
     zeroActualPaidUnitNames=ZERO_PAID_UNITS,
     allTwelveOriginalSourcesAlreadyFormed=True,
     noConjugateNormDenominator=True, targetPowerFixedBeforeExecution=8,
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
    assert all(int(e[1]) == 0 and int(e[2]) == 0 for e in data)
    deg = max((int(e[0]) for e in data), default=-1)
    coeffs = [fmpq(0)]*(deg+1)
    for e, value in data.items():
        coeffs[int(e[0])] = value
    out = fmpq_poly(coeffs)
    assert from_univariate(out) == p
    return out

def from_univariate(p):
    return CTX.from_dict({(i, 0, 0):p[i]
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


def ulcm(a, b):
    assert a and b
    out = uexact(a, a.gcd(b))*b
    lc = out[int(out.degree())]
    out = out*(fmpq(1)/lc)
    assert not divmod(out, a)[1] and not divmod(out, b)[1]
    return out

def mclean(a):
    return {e:c for e,c in a.items() if c}

def madd(a, b):
    out = dict(a)
    for e,c in b.items():
        out[e] = out.get(e, QR())+c
    return mclean(out)

def mneg(a):
    return {e:-c for e,c in a.items()}

def msub(a, b):
    return madd(a, mneg(b))

def mscale(a, scalar0):
    scalar0 = QR(scalar0)
    return mclean({e:c*scalar0 for e,c in a.items()}) if scalar0 else {}

def mmul(a, b):
    tick()
    out = {}
    for (i,j),x in a.items():
        for (r,s),y in b.items():
            e = (i+r,j+s)
            out[e] = out.get(e, QR())+x*y
    return mclean(out)

def meq(a,b):
    return not msub(a,b)

def mfrom_poly(p):
    groups = {}
    for e,c0 in p.to_dict().items():
        ne,ke,be0 = map(int,e)
        groups.setdefault((ke,be0), {})[ne] = c0
    out = {}
    for e,terms in groups.items():
        deg = max(terms,default=-1)
        co = [fmpq(0)]*(deg+1)
        for j,c0 in terms.items():
            co[j] = c0
        out[e] = QR(fmpq_poly(co))
    return mclean(out)

def mfrom_rat_pure_n(value):
    value = Rat(value)
    den_n = to_univariate(value.d)
    paid_den(value.d)
    return mscale(mfrom_poly(value.n), QR(UO, den_n))

def mcommon_den(a):
    den = UO
    for c0 in a.values():
        den = ulcm(den, c0.d)
    return den

def mclear_poly(a, den_n):
    data = {}
    for (ki,bi),c0 in a.items():
        p = c0.n*uexact(den_n,c0.d)
        for ni in range(int(p.degree())+1):
            if p[ni]:
                data[(ni,ki,bi)] = p[ni]
    return CTX.from_dict(data)

def mto_rat(a):
    den = mcommon_den(a)
    out = Rat(mclear_poly(a,den),from_univariate(den))
    assert meq(mfrom_rat_pure_n(out),a)
    return out

def mprofile(a):
    data = []
    for (ki,bi),c0 in sorted(a.items()):
        data.append([ki,bi,
                     [[j,str(c0.n[j])] for j in range(int(c0.n.degree())+1)
                      if c0.n[j]],
                     [[j,str(c0.d[j])] for j in range(int(c0.d.degree())+1)
                      if c0.d[j]]])
    raw = json.dumps(data,separators=(",",":")).encode()
    return {
        "kDegree":max((e[0] for e in a),default=-1),
        "bDegree":max((e[1] for e in a),default=-1),
        "nonzeroCoordinates":len(a),
        "maxNumeratorNDegree":max((int(c0.n.degree()) for c0 in a.values()),
                                  default=-1),
        "maxDenominatorNDegree":max((int(c0.d.degree()) for c0 in a.values()),
                                    default=-1),
        "sha256":hashlib.sha256(raw).hexdigest(),
    }

QK = mfrom_rat_pure_n(QK_RAT)
QB = mfrom_rat_pure_n(QB_RAT)
assert QK.get((4,0),QR()) == QR(1)
assert all(j == 0 and i <= 4 for i,j in QK)
assert QB.get((0,2),QR()) == QR(1)
assert all(j <= 2 and (j < 2 or i == 0) for i,j in QB)
MONE = {(0,0):QR(1)}
BASIS_EXP = [(i,j) for j in (0,1) for i in range(4)]
assert len(BASIS_EXP) == 8

def mreduce(original):
    """b first, then k. Both divisors are fixed monic original sources."""
    rem, qb_quo, qk_quo = dict(original), {}, {}
    while any(j >= 2 for i,j in rem):
        tick()
        e = max((e for e in rem if e[1] >= 2),key=lambda e:(e[1],e[0]))
        factor = {(e[0],e[1]-2):rem[e]}
        qb_quo = madd(qb_quo,factor)
        rem = msub(rem,mmul(factor,QB))
    while any(i >= 4 for i,j in rem):
        tick()
        e = max((e for e in rem if e[0] >= 4),key=lambda e:(e[0],e[1]))
        factor = {(e[0]-4,e[1]):rem[e]}
        qk_quo = madd(qk_quo,factor)
        rem = msub(rem,mmul(factor,QK))
    assert all(i < 4 and j < 2 for i,j in rem)
    assert meq(madd(madd(mmul(qk_quo,QK),mmul(qb_quo,QB)),rem),original)
    # Only the fixed pure-n monic denominators can occur here.
    for value in (qk_quo,qb_quo,rem):
        paid_den(from_univariate(mcommon_den(value)))
    STAT["monicDivisionReturns"] += 1
    return qk_quo,qb_quo,rem

def mcoords(a):
    assert all(e in BASIS_EXP for e in a)
    return [a.get(e,QR()) for e in BASIS_EXP]

COLS, COL_TAGS, COL_REMS, COL_META = [], [], [], []
for source_index in range(12):
    for basis_index,(ke0,be0) in enumerate(BASIS_EXP):
        tick()
        monomial = kp**ke0*bp**be0
        original_poly = NUM[source_index]*monomial
        qk_quo,qb_quo,rem = mreduce(mfrom_poly(original_poly))
        qk_rat,qb_rat,rem_rat = mto_rat(qk_quo),mto_rat(qb_quo),mto_rat(rem)
        tags = [Rat() for _ in range(12)]
        tags[source_index] = Rat(monomial*DEN[source_index])
        tags[2] = tags[2]+dd*GK*qk_rat
        tags[3] = tags[3]-GK*qk_rat
        tags[5] = tags[5]-GB*qb_rat
        for tag in tags:
            paid(tag)
        eqr(sumr(tags[i]*RAW[i] for i in range(12)),rem_rat)
        COLS.append(mcoords(rem))
        COL_TAGS.append(tags)
        COL_REMS.append(rem)
        COL_META.append({
            "index":len(COLS)-1,
            "sourceIndex":source_index,
            "basisIndex":basis_index,
            "normalForm":mprofile(rem),
            "kQuotient":mprofile(qk_quo),
            "bQuotient":mprofile(qb_quo),
            "actualOriginalTagCount":12,
            "nonzeroOriginalTags":[i for i,tag in enumerate(tags) if tag],
        })
        STAT["originalColumnReturns"] += 1
    emit("EIGHT_COLUMN_SOURCE_BLOCK_RETURNED",
         sourceIndex=source_index, totalReturnedColumns=len(COLS),
         completeOriginalTagCount=12, allTwelveSourcesAlreadyFormed=True)
assert len(COLS) == 96 and len(COL_TAGS) == 96
column_digest = hashlib.sha256(json.dumps(
    COL_META,sort_keys=True,separators=(",",":")).encode()).hexdigest()
emit("ALL_NINETY_SIX_COLUMNS_ORDINARY_RETURNED",
     columnCount=96, basisOrder=[[i,j] for i,j in BASIS_EXP],
     sourceOrder=RAW_NAMES, allColumnProfilesSha256=column_digest,
     allColumnIdentitiesActuallyExpandedAndMultipliedBack=True,
     eachOriginalTagCount=12, allZeroMultipliersRetained=True,
     noTargetSolveStarted=True, noConjugateNormInverse=True,
     statistics=dict(STAT))


# Polynomial DAG. All leaves are actual QQ[n,k,b] polynomials. Every
# nonlinear target reduction below has an expanded monic base identity.
P_DAG = [
    {"op":"leaf","value":ZERO},
    {"op":"leaf","value":ONE},
]
DERIVATIONS = []

def pleaf(value):
    value = poly(value)
    if not value:
        return 0
    if value == ONE:
        return 1
    P_DAG.append({"op":"leaf","value":value})
    return len(P_DAG)-1

def padd(ids):
    ids = [i for i in ids if i != 0]
    if not ids:
        return 0
    if len(ids) == 1:
        return ids[0]
    P_DAG.append({"op":"add","args":tuple(ids)})
    return len(P_DAG)-1

def pmul(a,b):
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    P_DAG.append({"op":"mul","args":(a,b)})
    return len(P_DAG)-1

class RN:
    """Rational polynomial DAG, with one explicit actual denominator."""
    def __init__(self, node=0, den=None):
        self.node = int(node)
        self.den = ONE if den is None or node == 0 else poly(den)
        assert self.den

    def __neg__(self):
        return RN(pmul(pleaf(-ONE),self.node),self.den)

    def __add__(self, other):
        assert isinstance(other,RN)
        if self.node == 0:
            return other
        if other.node == 0:
            return self
        g = self.den.gcd(other.den)
        a,b = exact(self.den,g),exact(other.den,g)
        node = padd([pmul(self.node,pleaf(b)),pmul(other.node,pleaf(a))])
        return RN(node,a*other.den)

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        assert isinstance(other,RN)
        return RN(pmul(self.node,other.node),self.den*other.den)

def rn_rat(value):
    value = Rat(value)
    paid(value)
    return RN(pleaf(value.n),value.d)

def rn_poly(value):
    return RN(pleaf(value))

def rn_mpoly(value):
    return rn_rat(mto_rat(value))

def rn_sum(values):
    out = RN()
    for value in values:
        out = out+value
    return out

def rn_meta(value):
    return {"numeratorNode":value.node,
            "actualDenominatorNode":pleaf(value.den),
            "actualDenominator":profile(value.den)}

# Representation invariant:
# literal input = normal form + QK * CK + QB * CB.
# The displayed update is an ordinary ring identity; the only new
# base equations are checked by mreduce, not guessed from a normal form.
TARGET_NORMAL = dict(MONE)
TARGET_CK, TARGET_CB = RN(), RN()
TARGET_INPUT = RN(1)
for factor_index,factor in enumerate(SUPPORT_FACTORS):
    tick()
    fk,fb,fr = mreduce(mfrom_poly(factor))
    pk,pb,pr = mreduce(mmul(TARGET_NORMAL,fr))
    old_normal = rn_mpoly(TARGET_NORMAL)
    factor_node = rn_poly(factor)
    new_ck = TARGET_CK*factor_node+old_normal*rn_mpoly(fk)+rn_mpoly(pk)
    new_cb = TARGET_CB*factor_node+old_normal*rn_mpoly(fb)+rn_mpoly(pb)
    new_input = TARGET_INPUT*factor_node
    DERIVATIONS.append({
        "rule":"REPRESENTATION_TIMES_PAID_POLYNOMIAL_FACTOR",
        "factorIndex":factor_index,
        "factorName":SUPPORT_FACTOR_NAMES[factor_index],
        "inputBefore":TARGET_INPUT.node,
        "inputAfter":new_input.node,
        "factorNode":factor_node.node,
        "factorDivisionReturned":True,
        "normalProductDivisionReturned":True,
        "kCertificateAfter":rn_meta(new_ck),
        "bCertificateAfter":rn_meta(new_cb),
        "normalAfter":mprofile(pr),
    })
    TARGET_INPUT,TARGET_NORMAL = new_input,pr
    TARGET_CK,TARGET_CB = new_ck,new_cb
    STAT["targetProductReturns"] += 1
SUPPORT_NODE = TARGET_INPUT.node
TARGET_POWER = 1
for fixed_square_index in range(3):
    tick()
    pk,pb,pr = mreduce(mmul(TARGET_NORMAL,TARGET_NORMAL))
    # X^2-r^2 = (X-r)(X+r). No inverse of the represented element.
    multiplier = TARGET_INPUT+rn_mpoly(TARGET_NORMAL)
    new_ck = TARGET_CK*multiplier+rn_mpoly(pk)
    new_cb = TARGET_CB*multiplier+rn_mpoly(pb)
    new_input = TARGET_INPUT*TARGET_INPUT
    TARGET_POWER *= 2
    DERIVATIONS.append({
        "rule":"REPRESENTATION_SQUARED_WITH_FULL_INPUT_PLUS_NORMAL",
        "squareIndex":fixed_square_index,
        "powerAfter":TARGET_POWER,
        "inputBefore":TARGET_INPUT.node,
        "inputAfter":new_input.node,
        "normalProductDivisionReturned":True,
        "kCertificateAfter":rn_meta(new_ck),
        "bCertificateAfter":rn_meta(new_cb),
        "normalAfter":mprofile(pr),
    })
    TARGET_INPUT,TARGET_NORMAL = new_input,pr
    TARGET_CK,TARGET_CB = new_ck,new_cb
    STAT["targetProductReturns"] += 1
assert TARGET_POWER == 8 and TARGET_INPUT.den == ONE
paid_den(TARGET_CK.den)
paid_den(TARGET_CB.den)
TARGET_COORDS = mcoords(TARGET_NORMAL)
emit("FIXED_SUPPORT_EIGHT_WHOLE_ALGEBRA_TARGET_FORMED",
     supportFactorCount=len(SUPPORT_FACTORS),
     supportNode=SUPPORT_NODE, targetNode=TARGET_INPUT.node,
     fixedPower=8, normalForm=mprofile(TARGET_NORMAL),
     targetRepresentationBaseReturns=len(SUPPORT_FACTORS)+3,
     targetQuotientsHaveOnlyActualPaidDenominators=True,
     allNinetySixColumnsAlreadyReturned=True,
     statistics=dict(STAT))

def vsub(a,b):
    assert len(a) == len(b) == 8
    return [a[i]-b[i] for i in range(8)]

def vscale(a,c0):
    return [x*c0 for x in a]

def veq(a,b):
    return all(x == y for x,y in zip(a,b))

def cadd(a,b):
    out = dict(a)
    for j,c0 in b.items():
        out[j] = out.get(j,QR())+c0
    return {j:c0 for j,c0 in out.items() if c0}

def cscale(a,c0):
    return {j:x*c0 for j,x in a.items() if x*c0}

def csub(a,b):
    return cadd(a,cscale(b,QR(-1)))

def combine_columns(combination):
    out = [QR() for _ in range(8)]
    for j,c0 in combination.items():
        for row in range(8):
            out[row] = out[row]+c0*COLS[j][row]
    return out

def qr_meta(value):
    return {"numerator":uprofile(value.n),"denominator":uprofile(value.d)}

# One predetermined column scan, always the first surviving coordinate.
# These QQ(n) divisions are generic linear algebra only. Their actual
# denominators are cleared later; they never become original units.
PIVOTS = {}
for column_index,column in enumerate(COLS):
    tick()
    work = list(column)
    combination = {column_index:QR(1)}
    for row in sorted(PIVOTS):
        pv,pc = PIVOTS[row]
        scalar0 = work[row]
        if scalar0:
            work = vsub(work,vscale(pv,scalar0))
            combination = csub(combination,cscale(pc,scalar0))
    if any(bool(value) for value in work):
        row = next(i for i,value in enumerate(work) if value)
        leading = work[row]
        work = vscale(work,QR(1)/leading)
        combination = cscale(combination,QR(1)/leading)
        assert work[row] == QR(1)
        assert row not in PIVOTS
        assert all(not work[r] for r in PIVOTS if r < row)
        assert veq(combine_columns(combination),work)
        PIVOTS[row] = (work,combination)
        emit("FIXED_COLUMN_PIVOT_RETURNED",
             columnIndex=column_index, row=row, rank=len(PIVOTS),
             genericPivot=qr_meta(leading),
             genericPivotNotDeclaredOriginalUnit=True)
    else:
        assert veq(combine_columns(combination),[QR() for _ in range(8)])
    STAT["moduleColumnReturns"] += 1
assert STAT["moduleColumnReturns"] == 96

RESIDUAL = list(TARGET_COORDS)
SOLUTION = {}
for row in sorted(PIVOTS):
    pv,pc = PIVOTS[row]
    scalar0 = RESIDUAL[row]
    if scalar0:
        RESIDUAL = vsub(RESIDUAL,vscale(pv,scalar0))
        SOLUTION = cadd(SOLUTION,cscale(pc,scalar0))
assert veq(combine_columns(SOLUTION),vsub(TARGET_COORDS,RESIDUAL))
if any(bool(value) for value in RESIDUAL):
    residual_form = {BASIS_EXP[i]:x for i,x in enumerate(RESIDUAL) if x}
    emit("FINAL",
         status="INCONCLUSIVE_FIXED_SUPPORT_EIGHT_NOT_IN_THE_QQN_SPAN",
         rank=len(PIVOTS), sourceCount=12, originalColumnCount=96,
         moduleColumnCount=96, fixedTargetPower=8,
         target=mprofile(TARGET_NORMAL), residual=mprofile(residual_form),
         targetWasNotChanged=True, additionalFactorOrFieldStarted=False,
         unknownNHeadFibresNotRemoved=True, statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

# Clear precisely the actual QQ(n) solution denominators before using
# the ordinary source tags. No generic pivot is paid by assertion.
SOLVE_DEN = UO
for value in SOLUTION.values():
    SOLVE_DEN = ulcm(SOLVE_DEN,value.d)
YS = [UZ for _ in range(96)]
for j,value in SOLUTION.items():
    YS[j] = value.n*uexact(SOLVE_DEN,value.d)
assert veq(combine_columns({j:QR(value) for j,value in enumerate(YS) if value}),
           vscale(TARGET_COORDS,QR(SOLVE_DEN)))
SOLVE_DEN_POLY = from_univariate(SOLVE_DEN)
emit("FIXED_TARGET_SOLVED_WITH_ACTUAL_PURE_N_DENOMINATORS",
     rank=len(PIVOTS), fixedTargetPower=8,
     sourceCount=12, originalColumnCount=96,
     nonzeroColumnMultipliers=[j for j,value in enumerate(YS) if value],
     actualPureNClearing=uprofile(SOLVE_DEN),
     allUnknownPureNFactorsRetained=True,
     exactClearedEightRowIdentityReturned=True,
     statistics=dict(STAT))

# Assemble the same original twelve tags as a finite rational DAG.
# Sum Y_j * column_j = SOLVE_DEN * TARGET_NORMAL was actually checked.
# Adding the two checked target quotients returns SOLVE_DEN * S^8.
FINAL_RAT_TAGS = []
for source_index in range(12):
    pieces = []
    for j,value in enumerate(YS):
        if value and COL_TAGS[j][source_index]:
            pieces.append(rn_poly(from_univariate(value))*
                          rn_rat(COL_TAGS[j][source_index]))
    FINAL_RAT_TAGS.append(rn_sum(pieces))
scaled_ck = rn_poly(SOLVE_DEN_POLY)*TARGET_CK
scaled_cb = rn_poly(SOLVE_DEN_POLY)*TARGET_CB
FINAL_RAT_TAGS[2] = FINAL_RAT_TAGS[2]-scaled_ck*rn_rat(dd*GK)
FINAL_RAT_TAGS[3] = FINAL_RAT_TAGS[3]+scaled_ck*rn_rat(GK)
FINAL_RAT_TAGS[5] = FINAL_RAT_TAGS[5]+scaled_cb*rn_rat(GB)
for value in FINAL_RAT_TAGS:
    paid_den(value.den)
DERIVATIONS.append({
    "rule":"EXACT_CLEARED_EIGHT_ROWS_PLUS_TWO_ORIGINAL_MONIC_BRIDGES",
    "columnCount":96, "sourceCount":12,
    "allColumnBaseIdentitiesExpanded":True,
    "actualPureNClearing":uprofile(SOLVE_DEN),
    "quarticBridgeOriginalIndices":[2,3],
    "meanBridgeOriginalIndex":5,
    "originalTagNumerators":[x.node for x in FINAL_RAT_TAGS],
    "originalTagDenominators":[profile(x.den) for x in FINAL_RAT_TAGS],
    "targetNode":TARGET_INPUT.node,
})

# The final ordinary polynomial identity uses the twelve original
# numerators and their actual original denominators, not conjugate norms.
ACTUAL_CLEAR = ONE
for i,value in enumerate(FINAL_RAT_TAGS):
    if value.node == 0:
        continue
    total_den = value.den*DEN[i]
    paid_den(total_den)
    common = ACTUAL_CLEAR.gcd(total_den)
    ACTUAL_CLEAR = exact(ACTUAL_CLEAR,common)*total_den
    lc = ACTUAL_CLEAR.coefficient(0)
    ACTUAL_CLEAR = ACTUAL_CLEAR/lc
paid_den(ACTUAL_CLEAR)
FINAL_POLY_TAGS = []
for i,value in enumerate(FINAL_RAT_TAGS):
    if value.node == 0:
        FINAL_POLY_TAGS.append(0)
        continue
    clearing_multiplier = exact(ACTUAL_CLEAR,value.den*DEN[i])
    FINAL_POLY_TAGS.append(pmul(value.node,pleaf(clearing_multiplier)))
FINAL_TARGET_NODE = pmul(pleaf(ACTUAL_CLEAR*SOLVE_DEN_POLY),TARGET_INPUT.node)
FINAL_SUM_NODE = padd([pmul(FINAL_POLY_TAGS[i],pleaf(NUM[i]))
                      for i in range(12)])
DERIVATIONS.append({
    "rule":"MULTIPLY_BACK_EVERY_ACTUAL_ORIGINAL_DENOMINATOR",
    "sourceCount":12,
    "ordinaryTagNodes":FINAL_POLY_TAGS,
    "ordinarySumNode":FINAL_SUM_NODE,
    "ordinaryTargetNode":FINAL_TARGET_NODE,
    "literalTarget":"ACTUAL_CLEAR(n,k,b) * SOLVE_DEN(n) * S(n,k,b)^8",
    "actualClearing":profile(ACTUAL_CLEAR),
    "allActualClearingQuotientsMultipliedBack":True,
    "allZeroMultipliersRetained":True,
})
STAT["ordinaryOriginalReturns"] += 1

# Only the four explicitly paid pure-n factors are removed from the
# necessary pure-n clearing. Every other n factor, including every
# unknown Gaussian head, remains in C_open. No factorization occurs.
PURE_N_PAID = to_univariate(np*(ONE-np)*(2*np-ONE)*(3*ONE-2*np))
C_OPEN = SOLVE_DEN
while int(C_OPEN.degree()) > 0:
    common = C_OPEN.gcd(PURE_N_PAID)
    if int(common.degree()) <= 0:
        break
    C_OPEN = uexact(C_OPEN,common)
    STAT["paidPureNDivisions"] += 1
REMOVED_N = uexact(SOLVE_DEN,C_OPEN)
assert REMOVED_N*C_OPEN == SOLVE_DEN
paid_den(from_univariate(REMOVED_N))

dag_meta = []
for index,node in enumerate(P_DAG):
    if node["op"] == "leaf":
        dag_meta.append({"index":index,"op":"leaf",
                         "polynomial":profile(node["value"])})
    else:
        assert all(0 <= parent < index for parent in node["args"])
        dag_meta.append({"index":index,"op":node["op"],
                         "args":list(node["args"])})
dag_digest = hashlib.sha256(json.dumps(
    {"nodes":dag_meta,"proofRules":DERIVATIONS},
    sort_keys=True,separators=(",",":")).encode()).hexdigest()
emit("ORDINARY_TWELVE_SOURCE_FINITE_DAG_RETURNED",
     sourceCount=12, allZeroTagsRetained=True,
     dagNodeCount=len(P_DAG), proofRuleCount=len(DERIVATIONS),
     certificateSha256=dag_digest,
     target="ACTUAL_CLEAR * SOLVE_DEN * S^8",
     actualClearing=profile(ACTUAL_CLEAR),
     actualPureNClearing=uprofile(SOLVE_DEN),
     paidRemovedN=uprofile(REMOVED_N), necessaryPureN=uprofile(C_OPEN),
     rawSourceNumeratorProfiles=[profile(p) for p in NUM],
     rawSourceDenominatorProfiles=[profile(p) for p in DEN],
     allBaseDivisionsAndNinetySixOriginalReturnsExpanded=True,
     targetAndGlobalTagsRepresentedByFiniteOrdinaryDag=True,
     targetPolynomialExpanded=False, noConjugateNormInverted=True,
     statistics=dict(STAT))
closed = int(C_OPEN.degree()) == 0
emit("FINAL",
     status=("ENTIRE_U_BETA_ZERO_ORIGINAL_K4_FACE_CLOSED"
             if closed else "NECESSARY_PURE_N_COVER_ON_ENTIRE_U_BETA_ZERO_FACE"),
     wholeBetaZeroFaceClosed=closed, broaderUzeroNotClaimed=True,
     necessaryPureN=uprofile(C_OPEN),
     fixedTargetPower=8, originalSourceCount=12,
     originalColumnCount=96, moduleColumnCount=96, algebraDimension=8,
     allQQNLinearAlgebraDenominatorsActuallyCleared=True,
     allUnknownNHeadFibresRetainedInNecessaryCover=True,
     actualPhysicalUnitSupportPreserved=True,
     zeroActualPaidUnitNames=ZERO_PAID_UNITS,
     sameOriginalM=True, ordinaryCertificateSha256=dag_digest,
     noFactorizationOrConstantFieldStarted=True,
     noAlternateTargetOrPower=True, statistics=dict(STAT))


# New target starts only after the entire known ordinary input is present.
PHASE = "NEW_WHOLE_C27_CONSTANT_FIELDS"
C27 = C_OPEN
C27_PROFILE = uprofile(C27)
assert C27_PROFILE["degree"] == 27
assert C27_PROFILE["terms"] == 28
assert C27_PROFILE["sha256"] == (
    "d719851db6c80808bd8a35fef0f8ad3124d335bb5d34516eaaf0693a22c3e4e0")
OLD_C27_TAGS = list(FINAL_POLY_TAGS)
OLD_C27_TARGET_NODE = FINAL_TARGET_NODE
OLD_C27_CLEAR = ACTUAL_CLEAR
OLD_C27_REMOVED = REMOVED_N
OLD_C27_K = OLD_C27_CLEAR*from_univariate(OLD_C27_REMOVED)
paid_den(OLD_C27_K)
assert SOLVE_DEN == OLD_C27_REMOVED*C27
assert len(COL_REMS) == len(COL_TAGS) == len(COLS) == 96
OLD_FIXED_SUPPORT_EIGHT_NODE = TARGET_INPUT.node
OLD_NORMAL_TARGET = dict(TARGET_NORMAL)
OLD_TARGET_CK, OLD_TARGET_CB = TARGET_CK,TARGET_CB
STAT.update({
    "fieldCoefficientReductions":0,
    "fieldInverseReturns":0,
    "fieldColumnConstantReturns":0,
    "fieldModuleColumnReturns":0,
    "fieldBaseOrdinaryReturns":0,
    "fieldThickOrdinaryReturns":0,
    "fieldCumulativeOrdinaryReturns":0,
})
emit("KNOWN_C27_ORDINARY_INPUT_MATCHED_NEW_TARGET_READY",
     knownC27=C27_PROFILE,
     oldOrdinaryK=profile(OLD_C27_K),
     originalSourceCount=12, originalColumnCount=96,
     wholeAlgebraDimension=8, fixedSupportPower=8,
     originalOrdinaryInputReusedWithinSameBudget=True,
     oldFrozenTargetOrExecutionEntryCalled=False,
     statistics=dict(STAT))

# Complete factorization, exactly once; no factor or embedding is chosen.
factor_constant,factor_data = C27.factor(monic=True)
FACTORS = [(f,int(m)) for f,m in factor_data]
FACTORS.sort(key=lambda item:(int(item[0].degree()),
              tuple(str(item[0][i]) for i in range(int(item[0].degree())+1))))
product = fmpq_poly([fmpq(factor_constant)])
for factor,multiplicity in FACTORS:
    assert int(factor.degree()) >= 1 and multiplicity >= 1
    product *= factor**multiplicity
assert product == C27
assert sum(int(f.degree())*m for f,m in FACTORS) == 27
FACTOR_CONSTANT = fmpq(factor_constant)
assert FACTOR_CONSTANT
emit("COMPLETE_C27_QQ_FACTORIZATION_RETURNED",
     originalC27=C27_PROFILE, factorCount=len(FACTORS),
     factors=[{"index":i,"multiplicity":m,**uprofile(f)}
              for i,(f,m) in enumerate(FACTORS)],
     fullProductMultipliedBack=True, fullOriginalDegree=27,
     complexRootOrEmbeddingChosen=False,
     statistics=dict(STAT))

FMOD = None
FIELD_INVERSE_CACHE = {}

def cf_reduce(value):
    tick()
    q,rem = divmod(value,FMOD)
    assert q*FMOD+rem == value
    assert not rem or int(rem.degree()) < int(FMOD.degree())
    STAT["fieldCoefficientReductions"] += 1
    return rem

def cf_inverse_poly(value):
    value = cf_reduce(value)
    assert value
    key = str(value)
    if key in FIELD_INVERSE_CACHE:
        return FIELD_INVERSE_CACHE[key]
    r0,r1 = FMOD,value
    s0,s1 = UZ,UO
    while r1:
        tick()
        quotient,remainder = divmod(r0,r1)
        assert quotient*r1+remainder == r0
        r0,r1 = r1,remainder
        s0,s1 = s1,s0-quotient*s1
    assert int(r0.degree()) == 0 and r0[0]
    inv = cf_reduce(s0*(fmpq(1)/r0[0]))
    cofactor = uexact(value*inv-UO,FMOD)
    assert value*inv-cofactor*FMOD == UO
    FIELD_INVERSE_CACHE[key] = inv
    STAT["fieldInverseReturns"] += 1
    return inv

class CF:
    """The entire exact constant field QQ[n]/(FMOD), no selected root."""
    def __init__(self,value=0):
        if isinstance(value,CF):
            self.p = value.p
            return
        if not hasattr(value,"degree"):
            value = fmpq_poly([fmpq(value)])
        self.p = cf_reduce(value)

    def __bool__(self):
        return bool(self.p)

    def __neg__(self):
        return CF(-self.p)

    def __add__(self,other):
        other = CF(other)
        return CF(self.p+other.p)

    __radd__ = __add__

    def __sub__(self,other):
        return self+(-CF(other))

    def __rsub__(self,other):
        return CF(other)+(-self)

    def __mul__(self,other):
        other = CF(other)
        return CF(self.p*other.p)

    __rmul__ = __mul__

    def __truediv__(self,other):
        other = CF(other)
        assert other
        return CF(self.p*cf_inverse_poly(other.p))

    def __eq__(self,other):
        other = CF(other)
        return self.p == other.p

def cf_from_qr(value):
    value = QR(value)
    denominator = CF(value.d)
    assert denominator, "a paid pure-n coefficient denominator vanished"
    return CF(value.n)/denominator

def cf_form(value):
    out = {}
    for e,x in value.items():
        c0 = cf_from_qr(x)
        if c0:
            out[e] = c0
    return out

def cf_form_from_poly(value):
    return cf_form(mfrom_poly(value))

def cf_lift_form(value):
    return {e:QR(c0.p) for e,c0 in value.items() if c0}

def cf_form_profile(value):
    data = []
    for (ki,bi),c0 in sorted(value.items()):
        data.append([ki,bi,[[j,str(c0.p[j])]
                           for j in range(int(c0.p.degree())+1) if c0.p[j]]])
    raw = json.dumps(data,separators=(",",":")).encode()
    return {
        "kDegree":max((e[0] for e in value),default=-1),
        "bDegree":max((e[1] for e in value),default=-1),
        "nonzeroCoordinates":len(value),
        "maxConstantFieldDegree":max((int(c0.p.degree()) for c0 in value.values()),
                                     default=-1),
        "sha256":hashlib.sha256(raw).hexdigest(),
    }

def exact_modulus_difference(original,lifted,factor):
    """Return (original-lifted)/factor over QQ(n)[k,b], actually."""
    difference = msub(original,lifted)
    quotient = {}
    for e,c0 in difference.items():
        quotient[e] = QR(uexact(c0.n,factor),c0.d)
    quotient = mclean(quotient)
    assert meq(madd(lifted,mscale(quotient,QR(factor))),original)
    paid_den(from_univariate(mcommon_den(quotient)))
    return quotient

def cv_sub(a,b):
    assert len(a) == len(b) == 8
    return [a[i]-b[i] for i in range(8)]

def cv_scale(a,c0):
    return [x*c0 for x in a]

def cv_eq(a,b):
    return len(a) == len(b) and all(x == y for x,y in zip(a,b))

def cc_add(a,b):
    out = dict(a)
    for j,c0 in b.items():
        out[j] = out.get(j,CF())+c0
    return {j:c0 for j,c0 in out.items() if c0}

def cc_scale(a,c0):
    out = {j:x*c0 for j,x in a.items()}
    return {j:x for j,x in out.items() if x}

def cc_sub(a,b):
    return cc_add(a,cc_scale(b,CF(-1)))

def cf_combine(combination,columns):
    out = [CF() for _ in range(8)]
    for j,c0 in combination.items():
        for row in range(8):
            out[row] = out[row]+c0*columns[j][row]
    return out

def ppow(base,exponent):
    assert isinstance(exponent,int) and exponent >= 0
    out = 1
    while exponent:
        if exponent & 1:
            out = pmul(out,base)
        exponent //= 2
        if exponent:
            base = pmul(base,base)
    return out

CLOSED_PRODUCT = UO
OPEN_PRODUCT = UO
ACC_TAGS = [0 for _ in range(12)]
ACC_COFACTOR = 1
ACC_TARGET = 1
ACC_UNIT = 1
ACC_SUPPORT_EXPONENT = 0
CLOSED_INDICES,OPEN_INDICES = [],[]
FIELD_SUMMARIES = []

for field_index,(factor,multiplicity) in enumerate(FACTORS):
    tick()
    FMOD = factor
    FIELD_INVERSE_CACHE = {}
    # The known input already removed only these four paid pure-n factors.
    assert int(factor.gcd(PURE_N_PAID).degree()) == 0
    factor_mp = from_univariate(factor)
    factor_node = pleaf(factor_mp)

    # All twelve actual numerator/denominator polynomials and all support
    # factors are formed in the whole field before any field module solve.
    FIELD_NUM = [cf_form_from_poly(p) for p in NUM]
    FIELD_DEN = [cf_form_from_poly(p) for p in DEN]
    FIELD_SUPPORT = [cf_form_from_poly(p) for p in SUPPORT_FACTORS]
    FIELD_QK,FIELD_QB = cf_form(QK),cf_form(QB)
    assert len(FIELD_NUM) == len(FIELD_DEN) == 12
    assert FIELD_QK.get((4,0),CF()) == CF(1)
    assert FIELD_QB.get((0,2),CF()) == CF(1)
    for denominator in FIELD_DEN:
        assert denominator, "an actual denominator vanished as a polynomial"
    field_input_profiles = {
        "numerators":[cf_form_profile(p) for p in FIELD_NUM],
        "denominators":[cf_form_profile(p) for p in FIELD_DEN],
        "actualSupport":[cf_form_profile(p) for p in FIELD_SUPPORT],
        "quartic":cf_form_profile(FIELD_QK),
        "bQuadratic":cf_form_profile(FIELD_QB),
    }
    field_input_digest = hashlib.sha256(json.dumps(
        field_input_profiles,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    emit("WHOLE_CONSTANT_FIELD_ALL_TWELVE_ORIGINALS_AND_SUPPORT_FORMED",
         fieldIndex=field_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceCount=12, actualDenominatorCount=12,
         actualSupportFactorCount=len(FIELD_SUPPORT),
         wholeKDimension=8, actualInputProfilesSha256=field_input_digest,
         noKOrBPolynomialInverse=True, noConjugateNormInverse=True,
         statistics=dict(STAT))

    # Monic base change is exact: the paid coefficient denominators are
    # coprime to factor. The old ordinary 96 bases are retained verbatim.
    FIELD_COLUMNS,FIELD_COLUMN_PROFILES = [],[]
    for column_index,original_rem in enumerate(COL_REMS):
        field_rem = cf_form(original_rem)
        lifted = cf_lift_form(field_rem)
        factor_cofactor = exact_modulus_difference(original_rem,lifted,factor)
        FIELD_COLUMNS.append([field_rem.get(e,CF()) for e in BASIS_EXP])
        FIELD_COLUMN_PROFILES.append({
            "columnIndex":column_index,
            "fieldNormalForm":cf_form_profile(field_rem),
            "actualModulusCofactor":mprofile(factor_cofactor),
            "oldOriginalTagCount":12,
        })
        STAT["fieldColumnConstantReturns"] += 1
    assert len(FIELD_COLUMNS) == 96
    field_columns_digest = hashlib.sha256(json.dumps(
        FIELD_COLUMN_PROFILES,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    FIELD_TARGET_FORM = cf_form(OLD_NORMAL_TARGET)
    FIELD_TARGET = [FIELD_TARGET_FORM.get(e,CF()) for e in BASIS_EXP]
    target_lift = cf_lift_form(FIELD_TARGET_FORM)
    target_const_cofactor = exact_modulus_difference(
        OLD_NORMAL_TARGET,target_lift,factor)
    emit("WHOLE_FIELD_ALL_NINETY_SIX_ORDINARY_BASE_CHANGES_RETURNED",
         fieldIndex=field_index, originalColumnCount=96,
         columnProfilesSha256=field_columns_digest,
         allOldTwelveSourceColumnIdentitiesRetained=True,
         eachActualFactorCofactorMultipliedBack=True,
         targetPower=8, target=cf_form_profile(FIELD_TARGET_FORM),
         targetActualFactorCofactor=mprofile(target_const_cofactor),
         allAlgebraicMultiplicitiesInKAndBRetained=True,
         statistics=dict(STAT))

    FIELD_PIVOTS = {}
    for column_index,column in enumerate(FIELD_COLUMNS):
        work = list(column)
        combination = {column_index:CF(1)}
        for row in sorted(FIELD_PIVOTS):
            pv,pc = FIELD_PIVOTS[row]
            scalar0 = work[row]
            if scalar0:
                work = cv_sub(work,cv_scale(pv,scalar0))
                combination = cc_sub(combination,cc_scale(pc,scalar0))
        if any(bool(x) for x in work):
            row = next(i for i,x in enumerate(work) if x)
            leading = work[row]
            work = cv_scale(work,CF(1)/leading)
            combination = cc_scale(combination,CF(1)/leading)
            assert row not in FIELD_PIVOTS and work[row] == CF(1)
            assert cv_eq(cf_combine(combination,FIELD_COLUMNS),work)
            FIELD_PIVOTS[row] = (work,combination)
        else:
            assert cv_eq(cf_combine(combination,FIELD_COLUMNS),
                         [CF() for _ in range(8)])
        STAT["fieldModuleColumnReturns"] += 1
    field_residual = list(FIELD_TARGET)
    field_solution = {}
    for row in sorted(FIELD_PIVOTS):
        pv,pc = FIELD_PIVOTS[row]
        scalar0 = field_residual[row]
        if scalar0:
            field_residual = cv_sub(field_residual,cv_scale(pv,scalar0))
            field_solution = cc_add(field_solution,cc_scale(pc,scalar0))
    assert cv_eq(cf_combine(field_solution,FIELD_COLUMNS),
                 cv_sub(FIELD_TARGET,field_residual))
    if any(bool(x) for x in field_residual):
        OPEN_PRODUCT *= factor**multiplicity
        OPEN_INDICES.append(field_index)
        summary = {
            "fieldIndex":field_index,"status":"OPEN_FIXED_SUPPORT_EIGHT_NOT_IN_SPAN",
            "factor":uprofile(factor),"multiplicity":multiplicity,
            "rank":len(FIELD_PIVOTS),
            "residual":cf_form_profile(
                {BASIS_EXP[i]:x for i,x in enumerate(field_residual) if x}),
        }
        FIELD_SUMMARIES.append(summary)
        emit("WHOLE_FIELD_FIXED_TARGET_UNRESOLVED",
             **summary, sourceCount=12, originalColumnCount=96,
             noAlternativeTargetSourceOrPower=True,
             physicalExistenceNotClaimed=True, statistics=dict(STAT))
        continue

    # Lift the entire field coefficient solution to actual QQ[n].
    # Its eight-coordinate error is divided by the actual full factor.
    lift_sum = {}
    X_POLY = {}
    for column_index,value in field_solution.items():
        X_POLY[column_index] = value.p
        lift_sum = madd(lift_sum,mscale(COL_REMS[column_index],QR(value.p)))
    MODULE_FACTOR_COFACTOR = exact_modulus_difference(
        OLD_NORMAL_TARGET,lift_sum,factor)
    MODULE_B_RAT = mto_rat(MODULE_FACTOR_COFACTOR)
    paid(MODULE_B_RAT)

    # S^8 = sum field-lifted columns + QK*CK + QB*CB + factor*moduleB.
    # All old CK/CB and every old column are complete ordinary originals.
    BASE_RAW_TAGS = []
    for source_index in range(12):
        pieces = []
        for column_index,xpoly in X_POLY.items():
            if xpoly and COL_TAGS[column_index][source_index]:
                pieces.append(rn_poly(from_univariate(xpoly))*
                              rn_rat(COL_TAGS[column_index][source_index]))
        BASE_RAW_TAGS.append(rn_sum(pieces))
    BASE_RAW_TAGS[2] = BASE_RAW_TAGS[2]-OLD_TARGET_CK*rn_rat(dd*GK)
    BASE_RAW_TAGS[3] = BASE_RAW_TAGS[3]+OLD_TARGET_CK*rn_rat(GK)
    BASE_RAW_TAGS[5] = BASE_RAW_TAGS[5]+OLD_TARGET_CB*rn_rat(GB)
    for value in BASE_RAW_TAGS:
        paid_den(value.den)
    BASE_CLEAR = MODULE_B_RAT.d
    for source_index,value in enumerate(BASE_RAW_TAGS):
        if value.node == 0:
            continue
        total_den = value.den*DEN[source_index]
        paid_den(total_den)
        BASE_CLEAR = exact(BASE_CLEAR,BASE_CLEAR.gcd(total_den))*total_den
        BASE_CLEAR = BASE_CLEAR/BASE_CLEAR.coefficient(0)
    paid_den(BASE_CLEAR)
    BASE_NUM_TAGS = []
    for source_index,value in enumerate(BASE_RAW_TAGS):
        if value.node == 0:
            BASE_NUM_TAGS.append(0)
        else:
            multiplier = exact(BASE_CLEAR,value.den*DEN[source_index])
            BASE_NUM_TAGS.append(pmul(value.node,pleaf(multiplier)))
    BASE_FACTOR_COFACTOR = MODULE_B_RAT.n*exact(BASE_CLEAR,MODULE_B_RAT.d)
    BASE_B_NODE = pleaf(BASE_FACTOR_COFACTOR)
    BASE_T_NODE = pmul(pleaf(BASE_CLEAR),OLD_FIXED_SUPPORT_EIGHT_NODE)
    base_sum_node = padd(
        [pmul(BASE_NUM_TAGS[i],pleaf(NUM[i])) for i in range(12)]
        +[pmul(BASE_B_NODE,factor_node)])
    DERIVATIONS.append({
        "rule":"WHOLE_FIELD_FIXED_EIGHT_TARGET_ORDINARY_BASE",
        "fieldIndex":field_index,
        "factor":uprofile(factor),
        "actualEightCoordinateModulusDivisionReturned":True,
        "all96OrdinaryColumnBasesRetained":True,
        "ordinarySourceTagNodes":BASE_NUM_TAGS,
        "actualFactorCofactor":profile(BASE_FACTOR_COFACTOR),
        "factorCofactorNode":BASE_B_NODE,
        "ordinarySumNode":base_sum_node,
        "ordinaryTargetNode":BASE_T_NODE,
        "literalTarget":"BASE_CLEAR * S^8",
        "actualClearing":profile(BASE_CLEAR),
        "allActualOriginalDenominatorQuotientsMultipliedBack":True,
    })
    STAT["fieldBaseOrdinaryReturns"] += 1
    emit("WHOLE_FIELD_ORDINARY_TWELVE_SOURCE_AND_MODULUS_BASE_RETURNED",
         fieldIndex=field_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity, rank=len(FIELD_PIVOTS),
         nonzeroColumnCoefficients=sorted(X_POLY),
         sourceCount=12, allZeroOriginalMultipliersRetained=True,
         actualClearing=profile(BASE_CLEAR),
         actualFactorCofactor=profile(BASE_FACTOR_COFACTOR),
         fixedTargetPower=8, target="BASE_CLEAR * S^8",
         sourceTagCount=12, ordinaryTargetNode=BASE_T_NODE,
         statistics=dict(STAT))

    # Original multiplicity, with the whole ordinary modulus error.
    bf_node = pmul(BASE_B_NODE,factor_node)
    geometric_node = padd([
        pmul(ppow(BASE_T_NODE,multiplicity-1-j),ppow(bf_node,j))
        for j in range(multiplicity)])
    THICK_TAGS = [pmul(tag,geometric_node) for tag in BASE_NUM_TAGS]
    THICK_B_NODE = ppow(BASE_B_NODE,multiplicity)
    THICK_T_NODE = ppow(BASE_T_NODE,multiplicity)
    thick_factor = factor**multiplicity
    DERIVATIONS.append({
        "rule":"EXACT_ORIGINAL_MULTIPLICITY_GEOMETRIC_IDENTITY",
        "fieldIndex":field_index,"multiplicity":multiplicity,
        "baseTargetNode":BASE_T_NODE,"baseBfNode":bf_node,
        "geometricSumNode":geometric_node,
        "sourceTagNodes":THICK_TAGS,"cofactorNode":THICK_B_NODE,
        "targetNode":THICK_T_NODE,"wholeFactorPower":uprofile(thick_factor),
        "identity":"T^m-(B*f)^m=(T-B*f)*sum(T^(m-1-j)*(B*f)^j)",
    })
    STAT["fieldThickOrdinaryReturns"] += 1

    old_closed_node = pleaf(from_univariate(CLOSED_PRODUCT))
    NEW_ACC_TAGS = [
        padd([pmul(THICK_T_NODE,ACC_TAGS[i]),
              pmul(pmul(ACC_COFACTOR,old_closed_node),THICK_TAGS[i])])
        for i in range(12)]
    NEW_ACC_COFACTOR = pmul(ACC_COFACTOR,THICK_B_NODE)
    NEW_ACC_TARGET = pmul(ACC_TARGET,THICK_T_NODE)
    NEW_ACC_UNIT = pmul(ACC_UNIT,ppow(pleaf(BASE_CLEAR),multiplicity))
    CLOSED_PRODUCT *= thick_factor
    ACC_SUPPORT_EXPONENT += 8*multiplicity
    DERIVATIONS.append({
        "rule":"ORDINARY_ALL_CLOSED_FIELD_PRODUCT_ACCUMULATION",
        "fieldIndex":field_index,
        "closedProductAfter":uprofile(CLOSED_PRODUCT),
        "oldCofactorNode":ACC_COFACTOR,
        "oldClosedProductNode":old_closed_node,
        "newSourceTagNodes":NEW_ACC_TAGS,
        "newCofactorNode":NEW_ACC_COFACTOR,
        "newTargetNode":NEW_ACC_TARGET,
        "actualPaidUnitProductNode":NEW_ACC_UNIT,
        "fixedSupportExponentAccumulated":ACC_SUPPORT_EXPONENT,
    })
    ACC_TAGS,ACC_COFACTOR,ACC_TARGET,ACC_UNIT = (
        NEW_ACC_TAGS,NEW_ACC_COFACTOR,NEW_ACC_TARGET,NEW_ACC_UNIT)
    CLOSED_INDICES.append(field_index)
    STAT["fieldCumulativeOrdinaryReturns"] += 1
    summary = {
        "fieldIndex":field_index,"status":"ENTIRE_FIELD_AND_ORIGINAL_MULTIPLICITY_CLOSED",
        "factor":uprofile(factor),"multiplicity":multiplicity,
        "rank":len(FIELD_PIVOTS),"closedProduct":uprofile(CLOSED_PRODUCT),
        "actualSupportExponentAccumulated":ACC_SUPPORT_EXPONENT,
        "baseClearing":profile(BASE_CLEAR),
    }
    FIELD_SUMMARIES.append(summary)
    emit("WHOLE_FIELD_ORIGINAL_MULTIPLICITY_AND_ALL_CLOSED_GLUE_RETURNED",
         **summary, originalSourceCount=12,
         ordinaryDagNodeCount=len(P_DAG), statistics=dict(STAT))

# Every original factor, including every unresolved multiplicity, is retained.
assert (fmpq_poly([FACTOR_CONSTANT])*CLOSED_PRODUCT*OPEN_PRODUCT) == C27
FINAL_COPEN = OPEN_PRODUCT
old_multiplier = OLD_C27_K*from_univariate(OPEN_PRODUCT)*FACTOR_CONSTANT
# Old identity: sum O_i*N_i = Kold*cfac*Fclosed*Fopen*S^8.
# New identity: sum A_i*N_i+B*Fclosed = AccTarget.
# The next two terms cancel the complete Fclosed cofactor exactly.
outer_old_node = pmul(pleaf(old_multiplier),OLD_FIXED_SUPPORT_EIGHT_NODE)
FINAL_C27_TAGS = [
    padd([pmul(ACC_COFACTOR,OLD_C27_TAGS[i]),
          pmul(outer_old_node,ACC_TAGS[i])])
    for i in range(12)]
FINAL_C27_TARGET_NODE = pmul(outer_old_node,ACC_TARGET)
FINAL_C27_SUM_NODE = padd(
    [pmul(FINAL_C27_TAGS[i],pleaf(NUM[i])) for i in range(12)])
DERIVATIONS.append({
    "rule":"OLD_C27_ORDINARY_IDENTITY_PLUS_ALL_COMPLETED_FIELD_GLUE",
    "oldTagNodes":OLD_C27_TAGS,
    "oldTargetNode":OLD_C27_TARGET_NODE,
    "closedProduct":uprofile(CLOSED_PRODUCT),
    "openProduct":uprofile(OPEN_PRODUCT),
    "fullFactorProductReturned":True,
    "newTagNodes":FINAL_C27_TAGS,
    "newOrdinarySumNode":FINAL_C27_SUM_NODE,
    "newOrdinaryTargetNode":FINAL_C27_TARGET_NODE,
    "literalTarget":"Kold * factorConstant * Copen * Uacc * S^(8+8*sum closed multiplicities)",
    "actualSupportExponent":8+ACC_SUPPORT_EXPONENT,
    "noInflationToAnotherSupportPower":True,
})
final_dag_meta = []
for node_index,node in enumerate(P_DAG):
    if node["op"] == "leaf":
        final_dag_meta.append({"index":node_index,"op":"leaf",
                               "polynomial":profile(node["value"])})
    else:
        assert all(0 <= parent < node_index for parent in node["args"])
        final_dag_meta.append({"index":node_index,"op":node["op"],
                               "args":list(node["args"])})
final_digest = hashlib.sha256(json.dumps(
    {"nodes":final_dag_meta,"proofRules":DERIVATIONS},
    sort_keys=True,separators=(",",":")).encode()).hexdigest()
closed = int(FINAL_COPEN.degree()) == 0
emit("FINAL",
     status=("ENTIRE_U_BETA_ZERO_ORIGINAL_K4_FACE_ORDINARY_UNIT"
             if closed else "NECESSARY_OPEN_C27_FACTOR_PRODUCT_ON_U_BETA_ZERO"),
     wholeBetaZeroFaceClosed=closed, broaderUzeroNotClaimed=True,
     sourceCount=12, originalColumnCount=96, wholeAlgebraDimension=8,
     factorCount=len(FACTORS), allOriginalFactorsAndMultiplicitiesProcessed=True,
     closedFieldIndices=CLOSED_INDICES, unresolvedFieldIndices=OPEN_INDICES,
     closedProduct=uprofile(CLOSED_PRODUCT), necessaryOpenProduct=uprofile(FINAL_COPEN),
     fixedPerFieldSupportPower=8,
     finalActualSupportExponent=8+ACC_SUPPORT_EXPONENT,
     literalTarget="Kold * factorConstant * Copen * Uacc * S^(8+8*sum closed multiplicities)",
     originalPaidK=profile(OLD_C27_K), paidAccumulatedUnitNode=ACC_UNIT,
     ordinaryTagCount=12, allZeroMultipliersRetained=True,
     ordinaryCertificateSha256=final_digest,
     dagNodeCount=len(P_DAG), proofRuleCount=len(DERIVATIONS),
     actualOriginalDenominatorsAndAllFactorCofactorsReturned=True,
     noKOrBPolynomialInverse=True, noConjugateNormInverse=True,
     noAlternativeTargetOrSelectedFieldTail=True,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
