#!/usr/bin/env python3
"""FIRST u=beta=0: whole monic quartic times quadratic, 96 original columns.

Fixed target is the actual paid support S to the eighth power, in the
entire eight-dimensional QQ(n) algebra. All twelve true physical sources
are formed first. All 12*8 monomial columns return to those same twelve
sources before any target solve. The monic quartic and monic b quadratic
have explicit original D/mean tags. No k, b, root, conjugate norm,
discriminant of a defining equation, or unknown n head is inverted in
the physical algebra.

A fixed column-order exact QQ(n) solve is used once for S^8. Its actual
pure-n denominators are multiplied back and kept as a necessary n cover.
The target, all intermediate normal-form products and the final ordinary
twelve-source certificate use a finite DAG with expanded base identities.
No alternate power, source order, target, factorization, field, sample,
pilot, old frozen target or coefficient artifact.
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

def emit(stage, **values):
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", target="ACTUAL_SUPPORT_POWER_EIGHT",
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
signal.setitimer(signal.ITIMER_REAL,0)
