#!/usr/bin/env python3
"""FIRST C51 WHOLE-CONSTANT-FIELD TARGET: original n=0, kappa=0.

Family invocation 1 failed at a missing original +2*b*h^2 mean term.
Invocation 2 formed all fourteen originals; its fixed Sylvester was zero.
Invocation 3 gave the necessary degree-51 pure-r cover C51 by tagged
QQ(r)[t] generation. This is invocation 4 of the family and invocation 1
of the new complete QQ-factorization/all-constant-fields target.

The necessary C51 input is reconstructed from its original definitions and
ordinary tags, not imported as coefficient data or recomputed as an audit.
No old Sylvester matrix is formed. All fourteen original numerators,
actual denominators, and the complete paid support remain present.
Every irreducible rational factor of C51 is processed as QQ[r]/(factor),
not as selected complex roots. Each field return is lifted to QQ[r,t],
then to the original multiplicity. The complete product is glued back to
all fourteen original numerators and their actual rational sources.

The unexecuted pre-registration draft 82b8c0655c45 was revised only to keep
its already-paid K_old in the final ordinary target; no extra support-power
expansion is performed. No mathematical invocation occurred for that draft.

Only exact QQ arithmetic (python-flint). No pilot, parameter samples,
new source pair, budget increase, or factor/fiber selection.
Absolute 120 s / 1 GiB before flint import; outer driver 135 s.
Small metadata and hashes only; no coefficient data file is written.
"""
import hashlib
import json
import resource
import signal
import sys
import time

START = time.perf_counter()
DEADLINE = START + 120
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
signal.setitimer(signal.ITIMER_REAL, 120)

def emit(stage, **values):
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", innerSeconds=120, addressSpaceBytes=1024**3,
     outerSeconds=135, python=sys.version.split()[0],
     dependency="python-flint", mathematicalInvocation=4,
     newC51ConstantFieldsTargetInvocation=1,
     priorRuns=["46309587311", "46311154501", "46312905743"],
     priorOutcomes=["missing original +2*b*h^2", "full fourteen ready, fixed resultant zero",
                    "ordinary degree-51 necessary cover, no field processed"],
     importedMathematicalInputs=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactBivariateProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "actualAlgebraInverseReturns": 0,
    "exactRPolynomialProducts": 0,
    "taggedEuclideanDivisions": 0,
    "taggedPairReturns": 0,
    "supportDivisions": 0,
    "ordinaryOriginalReturns": 0,
}
CTX = fmpq_mpoly_ctx.get(("r", "t"), "lex")
rp, tp = CTX.gens()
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

# Published whole-mean coordinates; no r or t is inverted.
rr, tt = Rat(rp), Rat(tp)
ss = 1-rr
RR = -rr**2-4*tt
AA = (rr+tt)*(rr**2+tt)
HH = 4*AA-RR*ss**2
GG = 3*AA-RR*ss**2
cc = 4*GG/(3*HH)
aa = 2-3*cc
bb = 3*cc*(1-cc)
MM = 1/ss
ll = rr/ss
hh = tt/(cc*ss)
om = 3*cc**2*(1-cc)/RR
WW = om*(1-RR/3)
pp = (2*cc-1)*ll+cc/2
FF = 1+ll/2

BASE_UNITS = [
    ("s=1-r", ss.n),
    ("R=-r^2-4t", RR.n),
    ("H0", HH.n),
    ("G0", GG.n),
    ("3-R", (3-RR).n),
]
BASE_SUPPORT = ONE
for _, p0 in BASE_UNITS:
    assert p0
    BASE_SUPPORT *= p0
SUPPORT = BASE_SUPPORT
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
        g = left.gcd(SUPPORT)
        if int(g.total_degree()) <= 0:
            break
        left = exact(left, g)
    assert int(left.total_degree()) == 0, (
        "unpaid source denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(x):
    x = Rat(x)
    paid_den(x.d)
    return x

for x0 in [cc, 1-cc, bb, om, WW, MM, ss, RR, HH, GG, 3-RR]:
    paid(x0)
    paid(1/x0)
for x0 in [aa, ll, hh, pp, FF]:
    paid(x0)
eqr(3*(1-cc)*HH, RR*ss**2)
eqr(3*cc*HH, 4*GG)
eqr(om*ll**2+bb*cc*MM**2+4*cc*om*MM*hh, 0)

# K=QQ(r,t)[x]/(x^3-a*x^2-b*x-omega), in the true basis (1,x,e).
# e=x^2-a*x-b; x*e=omega; e^2=omega*(x-a)-b*e.
class K:
    def __init__(self, a0=0, a1=0, a2=0):
        if isinstance(a0, K):
            self.c = a0.c
        else:
            self.c = (Rat(a0), Rat(a1), Rat(a2))

    def __bool__(self):
        return any(bool(z) for z in self.c)

    def __neg__(self):
        return K(*[-z for z in self.c])

    def __add__(self, other):
        other = K(other)
        return K(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-K(other))

    def __rsub__(self, other):
        return K(other) + (-self)

    def __mul__(self, other):
        other = K(other)
        a0, a1, a2 = self.c
        b0, b1, b2 = other.c
        return K(a0*b0+bb*a1*b1+om*(a1*b2+a2*b1)-aa*om*a2*b2,
                 a0*b1+a1*b0+aa*a1*b1+om*a2*b2,
                 a0*b2+a2*b0+a1*b1-bb*a2*b2)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return K(*[z/other for z in self.c])

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out, base = K(1), self
        while n:
            if n & 1:
                out = out*base
            n //= 2
            if n:
                base = base*base
        return out

    def __eq__(self, other):
        other = K(other)
        return all(self.c[i] == other.c[i] for i in range(3))

def sumk(values):
    return sum(values, K())

def kprofile(x):
    return [rprofile(z) for z in K(x).c]

def scalar(x):
    x = K(x)
    assert not x.c[1] and not x.c[2]
    return x.c[0]

def tau_tri(x):
    return K(x).c[1]

BASIS = [K(1), K(0, 1), K(0, 0, 1)]
kx, ke = BASIS[1], BASIS[2]
assert kx*kx == ke+kx*aa+bb
assert kx*ke == K(om)
assert ke*ke == (kx-aa)*om-ke*bb

H = [[Rat(0), Rat(1), Rat(0)],
     [Rat(1), aa, Rat(0)],
     [Rat(0), Rat(0), om]]
Hinv = [[-aa, Rat(1), Rat(0)],
        [Rat(1), Rat(0), Rat(0)],
        [Rat(0), Rat(0), 1/om]]
AM = [
    [pp, -aa*pp-(aa**2+bb)*ll-2*om*hh,
     -bb*pp-(om+aa*bb)*ll/2],
    [ll, pp+aa*ll, om*hh],
    [hh, aa*hh-bb*pp/om-(om+aa*bb)*ll/(2*om), -2*pp-aa*ll],
]
for i in range(3):
    for j in range(3):
        eqr(sumr(H[i][k]*Hinv[k][j] for k in range(3)), int(i == j))
KM = [[sumr(AM[i][k]*Hinv[k][j] for k in range(3))
       for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        eqr(KM[i][j], KM[j][i])

DM = [list(AM[i])+[z] for i, z in enumerate([cc, Rat(1), Rat(0)])]
DM.append([Rat(1), aa+cc, Rat(0), Rat(0)])
for row in DM:
    for value in row:
        paid(value)

# Four-point vectors are coefficient vectors in (1,y,e(y),D).
# Their coefficients may themselves be in K (the row-node x).
def full(v):
    assert len(v) == 4
    return [K(z) for z in v]

def fadd(v, w):
    return [v[i]+w[i] for i in range(4)]

def fscale(v, c0):
    return [z*c0 for z in v]

def fmul(v, w):
    a0, a1, a2, aD = v
    b0, b1, b2, bD = w
    return [
        a0*b0+(a1*b1)*bb+(a1*b2+a2*b1)*om-(a2*b2)*(aa*om),
        a0*b1+a1*b0+(a1*b1)*aa+(a2*b2)*om,
        a0*b2+a2*b0+a1*b1-(a2*b2)*bb,
        aD*bD,
    ]

def dact(v):
    return [sumk(v[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ftau(v):
    return v[1]+v[3]

fONE = full([1, 0, 0, 1])
dvec = dact(fONE)
dPARAM = [pp+cc, ll+1, hh, Rat(1)]
assert dvec == full(dPARAM)
assert scalar(ftau(dvec))/2 == FF

def node_N(v):
    v2 = fmul(v, v)
    dminusF = fadd(dvec, fscale(fONE, -FF))
    tx = ftau(v)
    return (ftau(fmul(dminusF, v2))/2
            -tx*ftau(fmul(dvec, v))
            +(tx*tx)*FF
            +ftau(fmul(v, dact(v)))/4)

def node_P(v):
    tx = ftau(v)
    v2 = fmul(v, v)
    return ftau(fmul(v2, v))/2-(tx*ftau(v2))*Rat(3)/2+tx**3

ROW = [sumk(BASIS[i]*KM[i][j] for i in range(3)) for j in range(3)]
ROW.append(kx+cc)
assert sumk(ROW[j]*BASIS[j] for j in range(3)) == K()
DROW = full([cc, 1, 0, 0])
NU = node_N(ROW)
PU = node_P(ROW)
ND = scalar(node_N(DROW))
PD = scalar(node_P(DROW))

# Every original mean is built from the same raw row and full D.
eTRI = ftau(fmul(ROW, ROW))
eD = scalar(ftau(fmul(DROW, DROW)))
evec = full(list(eTRI.c)+[eD])
Efull = fadd(fadd(evec, fscale(dact(dvec), -2)),
             fadd(fscale(fmul(dvec, dvec), -2), fscale(dvec, 4*FF)))
Eraw = [scalar(z) for z in Efull]
J0 = -3*rr**3+2*rr**2-3*rr-6*rr**2*tt-10*tt-6*tt**2
# The corrected original mean includes +2*b*h^2 from -2*d^2.
# Psi is the corrected Phi divided only by the already-paid unit G0.
PSI_R = 3*HH*(RR-rr-2)+ss*(RR*J0-18*tt**2)
assert PSI_R.d == ONE
PSI = PSI_R.n
PSI_MULT = 6*HH*ss
assert PSI_MULT.d == ONE
eqr(PSI_R, PSI_MULT*Eraw[2])
eqr(Eraw[0], 0)
eqr(Eraw[1], 0)
eqr(Eraw[3], 0)
eqr(ND, 0)
eqr(PD, 0)
for value in list(NU.c)+list(PU.c)+Eraw+[ND, PD]:
    paid(value)
emit("TRUE_FOUR_POINT_NP_AND_MEANS_READY",
     flintVersion=getattr(flint, "__version__", "unknown"),
     originalMean=[rprofile(z) for z in Eraw],
     originalN=kprofile(NU), originalP=kprofile(PU),
     originalDNodes=[rprofile(ND), rprofile(PD)],
     psi=profile(PSI), psiActualMeanMultiplier=rprofile(PSI_MULT),
     fullFourthPoint=True, statistics=dict(STAT))

# One true algebra inverse. Its only extra denominator is the old unit det M_N.
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))

NCOLS = [(NU*z).c for z in BASIS]
NM = [[NCOLS[j][i] for j in range(3)] for i in range(3)]
NDET = det3(NM)
paid(NDET)
if not NDET:
    emit("FORMATION_BOUNDARY_ZERO_OLD_N_UNIT",
         allOriginalSourcesFormed=False, projectionStarted=False,
         noExclusionClaim=True, statistics=dict(STAT))
    raise SystemExit(0)
SUPPORT = BASE_SUPPORT*NDET.n
NINV = K((NM[1][1]*NM[2][2]-NM[1][2]*NM[2][1])/NDET,
         (NM[1][2]*NM[2][0]-NM[1][0]*NM[2][2])/NDET,
         (NM[1][0]*NM[2][1]-NM[1][1]*NM[2][0])/NDET)
assert NU*NINV == K(1)
for value in NINV.c:
    paid(value)
STAT["actualAlgebraInverseReturns"] += 1

M3 = -tau_tri(NU)/2
VV = (PU*NINV)/2
FFnodes = NU**3+(PU**2)*M3
EULER = tau_tri(PU-NU*2)
VMOM = [tau_tri(VV**j)-Rat(1)/2 for j in (1, 2, 3)]
NZERO = scalar(node_N(full(list(VV.c)+[0])))
RAW_NAMES = [
    "mean_constant", "mean_x", "mean_e", "mean_D", "node_N_D", "node_P_D",
    "same_m_cubic_constant", "same_m_cubic_x", "same_m_cubic_e",
    "Euler_same_m", "moment_one", "moment_two", "moment_three", "N_zero_node",
]
RAW = Eraw+[ND, PD]+list(FFnodes.c)+[EULER]+VMOM+[NZERO]
assert len(RAW) == len(RAW_NAMES) == 14
for value in RAW:
    paid(value)
PCOLS = [(PU*z).c for z in BASIS]
PDET = det3([[PCOLS[j][i] for j in range(3)] for i in range(3)])
paid(PDET)
paid(M3)
emit("ALL_FOURTEEN_ORIGINAL_SOURCES_READY",
     allOriginalSourcesFormed=True,
     sources=[{"name":name, **rprofile(value)} for name, value in zip(RAW_NAMES, RAW)],
     originalNMultiplicationDeterminant=rprofile(NDET),
     originalPMultiplicationDeterminant=rprofile(PDET),
     actualCommonMCube=rprofile(M3),
     baseUnits=[{"name":name, **profile(value)} for name, value in BASE_UNITS],
     extraDenominatorUnit="det(M_original_N)",
     vConstructedByOneTrueAlgebraInverse=True,
     projectionStarted=False, statistics=dict(STAT))

# New target only. r was paid by the separate whole n=0 lambda-unit proof.
# No old Sylvester matrix, no old adjugate, and no replacement pair is formed.
SUPPORT *= rp
BASE_UNITS.append(("r: whole-nzero lambda-unit result 3832", rp))
ORDER = [2, 6, 7, 8, 9, 10, 11, 12, 13]
assert len(set(ORDER)) == len(ORDER)
NPOLYS = [value.n for value in RAW]
UZ, UO = fmpq_poly([]), fmpq_poly([1])

def uexact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactRPolynomialProducts"] += 1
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
    """Exact QQ(r), with every polynomial division multiplied back."""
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
    return {"tDegree":len(tr(a))-1, "nonzeroCoefficients":len(data),
            "maxNumeratorRDegree":max((int(c.n.degree()) for c in a if c), default=-1),
            "maxDenominatorRDegree":max((int(c.d.degree()) for c in a if c), default=-1),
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
            out += from_univariate(c.n*uexact(den, c.d))*tp**j
    return out

QN = [qfrom_mpoly(p) for p in NPOLYS]
GEN = []
TAGS = [[] for _ in RAW]
processed = []
for idx in ORDER:
    tick()
    if len(GEN) == 1:
        # Target 1 has already been reached; all fourteen sources were formed.
        # No alternate target is sought to alter its denominator cover.
        break
    GEN, left, right = qxgcd(GEN, QN[idx])
    TAGS = [qmul(left, tag) for tag in TAGS]
    TAGS[idx] = qadd(TAGS[idx], right)
    processed.append(idx)
    assert qeq(qadd_all(qmul(TAGS[i], QN[i]) for i in range(14)), GEN)
    emit("FIXED_ORDER_TAGGED_GENERATION_STAGE",
         appendedIndex=idx, appendedName=RAW_NAMES[idx],
         gcd=qprofile(GEN), processedIndices=list(processed),
         allFourteenSourcesAlreadyFormed=True, statistics=dict(STAT))

if not GEN:
    emit("NECESSARY_INPUT_BOUNDARY", status="ALL_SELECTED_GENERATORS_ZERO",
         noExclusionClaim=True, allFourteenSourcesFormed=True,
         fixedOrder=ORDER, processedIndices=processed,
         ordinaryISPCompleted=False, statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL, 0)
    raise SystemExit(0)

QS = qfrom_mpoly(SUPPORT)
REMAIN = list(GEN)
FACTOR_TO_SUPPORT_POWER = list(QONE)
SUPPORT_EXPONENT = 0
supported = True
while len(REMAIN) > 1:
    tick()
    common = qgcd(REMAIN, QS)
    if len(common) <= 1:
        supported = False
        break
    REMAIN = qexact(REMAIN, common)
    FACTOR_TO_SUPPORT_POWER = qmul(FACTOR_TO_SUPPORT_POWER, qexact(QS, common))
    SUPPORT_EXPONENT += 1
    STAT["supportDivisions"] += 1
    emit("PAID_SUPPORT_DIVISION",
         step=SUPPORT_EXPONENT, removed=qprofile(common),
         remaining=qprofile(REMAIN), statistics=dict(STAT))

if not supported:
    # Exact generic gcd certificate, with no change of source or target.
    # Clearing QQ(r) coefficients retains every denominator-zero fiber.
    DEN = qden_lcm(TAGS+[GEN])
    NUM_TAG = [qscaled_mpoly(tag, DEN) for tag in TAGS]
    TARGET = qscaled_mpoly(GEN, DEN)
    assert sum((NUM_TAG[i]*NPOLYS[i] for i in range(14)), ZERO) == TARGET
    ACTUAL_TAG = [NUM_TAG[i]*RAW[i].d for i in range(14)]
    assert sum((exact(ACTUAL_TAG[i]*RAW[i].n, RAW[i].d)
                for i in range(14)), ZERO) == TARGET
    STAT["ordinaryOriginalReturns"] += 2
    emit("NECESSARY_INPUT_BOUNDARY", status="UNPAID_GENERIC_GCD_REMAINS",
         excludedNamedKappaZeroFace=False, excludedEntireNZeroFace=False,
         genericGcd=qprofile(GEN), unsupportedRemainder=qprofile(REMAIN),
         ordinaryNecessaryTarget=profile(TARGET),
         clearingRDenominator=uprofile(DEN),
         ordinaryNumeratorMultipliers=[
             {"name":name, **profile(v)} for name,v in zip(RAW_NAMES,NUM_TAG)],
         actualOriginalMultipliers=[
             {"name":name, **profile(v)} for name,v in zip(RAW_NAMES,ACTUAL_TAG)],
         allFourteenSourcesFormed=True, completeOrdinaryOriginalReturn=True,
         noReplacementTarget=True, allDenominatorZeroFibersRetained=True,
         ordinaryISPCompleted=False, statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL, 0)
    raise SystemExit(0)

assert qeq(REMAIN, QONE)
TARGET_Q = list(QONE)
for _ in range(SUPPORT_EXPONENT):
    TARGET_Q = qmul(TARGET_Q, QS)
assert qeq(qmul(GEN, FACTOR_TO_SUPPORT_POWER), TARGET_Q)
TAGS = [qmul(tag, FACTOR_TO_SUPPORT_POWER) for tag in TAGS]
assert qeq(qadd_all(qmul(TAGS[i], QN[i]) for i in range(14)), TARGET_Q)

DEN = qden_lcm(TAGS)
DEN_MP = from_univariate(DEN)
NUM_TAG = [qscaled_mpoly(tag, DEN) for tag in TAGS]
TARGET = DEN_MP*SUPPORT**SUPPORT_EXPONENT
assert sum((NUM_TAG[i]*NPOLYS[i] for i in range(14)), ZERO) == TARGET
STAT["ordinaryOriginalReturns"] += 1
ACTUAL_TAG = [NUM_TAG[i]*RAW[i].d for i in range(14)]
assert sum((exact(ACTUAL_TAG[i]*RAW[i].n, RAW[i].d)
            for i in range(14)), ZERO) == TARGET
STAT["ordinaryOriginalReturns"] += 1

emit("LITERAL_PAID_SUPPORT_POWER_ALL_FOURTEEN_ORDINARY_RETURN",
     support=profile(SUPPORT), supportExponent=SUPPORT_EXPONENT,
     clearingRDenominator=uprofile(DEN), literalTarget=profile(TARGET),
     ordinaryNumeratorMultipliers=[
         {"name":name, **profile(v)} for name,v in zip(RAW_NAMES,NUM_TAG)],
     actualOriginalMultipliers=[
         {"name":name, **profile(v)} for name,v in zip(RAW_NAMES,ACTUAL_TAG)],
     fixedOrder=ORDER, processedIndices=processed,
     genericGcd=qprofile(GEN), completeOrdinaryOriginalReturn=True,
     allDenominatorZeroFibersRetained=True, statistics=dict(STAT))

# Remove only paid factors from the actual returned pure-r cover.
# A remaining factor is preserved as a closed fiber, never inverted.
COVER, REMOVED = DEN_MP, ONE
while int(COVER.total_degree()) > 0:
    tick()
    common = COVER.gcd(SUPPORT)
    if int(common.total_degree()) <= 0:
        break
    COVER = exact(COVER, common)
    REMOVED *= common
assert COVER*REMOVED == DEN_MP
assert all(int(e[1]) == 0 for e in COVER.to_dict())
paid_den(REMOVED)
closed = int(COVER.total_degree()) == 0
# The old source ends here. What follows is the genuinely new fixed target.
# Preserve its original ordinary necessary-input identity for final gluing.
assert not closed
assert profile(COVER)["sha256"] == "eaf9d830c59e3ff5bbb93e63f65b2a04ec877825ae87e72177ffe19f7b276929"
assert uprofile(DEN)["sha256"] == "33bec76155378cabed0d8715b398466bdb23d3650c7285dde69e9f8e77832f2d"
assert int(COVER.total_degree()) == 51
OLD_TAGS = list(NUM_TAG)
OLD_SUPPORT_EXPONENT = SUPPORT_EXPONENT
OLD_UNIT = REMOVED*SUPPORT**OLD_SUPPORT_EXPONENT
assert TARGET == OLD_UNIT*COVER
assert sum((OLD_TAGS[i]*NPOLYS[i] for i in range(14)), ZERO) == OLD_UNIT*COVER
emit("C51_NECESSARY_INPUT_READY",
     sourceRun="46312905743", sourceJob="141503141079",
     pureRCover=profile(COVER), originalUnit=profile(OLD_UNIT),
     allFourteenOriginalsRetained=True, oldSylvesterReplayed=False,
     auditExecution=False, statistics=dict(STAT))

STAT.update({
    "factorBackProducts":0, "constantFieldRDivisions":0,
    "constantFieldInverses":0, "constantFieldTDivisions":0,
    "constantFieldPairReturns":0, "modulusOrdinaryReturns":0,
    "multiplicityOrdinaryReturns":0, "allFieldGlueReturns":0,
})
C51 = to_univariate(COVER)
content, factor_pairs = C51.factor(monic=True)
assert content
FACTORS = [(f, int(m)) for f,m in factor_pairs]
FACTORS.sort(key=lambda fm: (int(fm[0].degree()),
                 tuple(str(fm[0][i]) for i in range(int(fm[0].degree())+1))))
factor_product = fmpq_poly([content])
for f, multiplicity in FACTORS:
    assert int(f.degree()) >= 1 and multiplicity >= 1
    assert f[int(f.degree())] == 1
    factor_product *= f**multiplicity
assert factor_product == C51
STAT["factorBackProducts"] += 1
emit("COMPLETE_QQ_C51_FACTORIZATION_READY",
     content=str(content), cover=uprofile(C51),
     factors=[{"index":i, "multiplicity":m, **uprofile(f)}
              for i,(f,m) in enumerate(FACTORS)],
     completeFactorProductReturned=True, selectedComplexRoots=False,
     statistics=dict(STAT))

MOD = None
INV_CACHE = {}

def udivrem_field(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert q*b+rem == a
    assert not rem or int(rem.degree()) < int(b.degree())
    STAT["constantFieldRDivisions"] += 1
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
    INV_CACHE[key] = inv
    STAT["constantFieldInverses"] += 1
    return inv

class KF:
    """Whole exact constant field QQ[r]/MOD, without any embedding."""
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
    STAT["constantFieldTDivisions"] += 1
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
    data=p.to_dict()
    degree=max((int(e[1]) for e in data),default=-1)
    out=[]
    for j in range(degree+1):
        coeff=CTX.from_dict({(int(e[0]),0):c
                             for e,c in data.items() if int(e[1])==j})
        out.append(KF(to_univariate(coeff)))
    return ktrim(out)

def kto_mpoly(a):
    return sum((from_univariate(c.v)*tp**j
                for j,c in enumerate(a) if c), ZERO)

def kprofile(a):
    data=[[j,[[i,str(c.v[i])] for i in range(int(c.v.degree())+1) if c.v[i]]]
          for j,c in enumerate(a) if c]
    raw=json.dumps(data,separators=(",",":")).encode()
    return {"tDegree":len(ktrim(a))-1,
            "nonzeroCoefficients":len(data),
            "maxReducedRDegree":max((int(c.v.degree()) for c in a if c),default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}

def lifted_ordinary(tags, target, factor_mp):
    lifted=[kto_mpoly(x) for x in tags]
    total=sum((lifted[i]*NPOLYS[i] for i in range(14)),ZERO)
    cofactor=exact(target-total,factor_mp)
    assert total+cofactor*factor_mp == target
    actual=[lifted[i]*RAW[i].d for i in range(14)]
    assert sum((exact(actual[i]*RAW[i].n,RAW[i].d)
                for i in range(14)),ZERO)+cofactor*factor_mp == target
    STAT["modulusOrdinaryReturns"] += 2
    return lifted,cofactor

ACC_TAGS=[ZERO for _ in RAW]
ACC_COFACTOR=ONE
CLOSED_PRODUCT=ONE
OPEN_PRODUCT=ONE
ACC_EXPONENT=0
COMPONENTS=[]

for field_index,(factor,multiplicity) in enumerate(FACTORS):
    tick()
    MOD=factor
    INV_CACHE={}
    factor_mp=from_univariate(factor)
    factor_power=factor_mp**multiplicity
    FN=[kfrom_mpoly(p) for p in NPOLYS]
    FD=[kfrom_mpoly(value.d) for value in RAW]
    FS=kfrom_mpoly(SUPPORT)
    emit("WHOLE_CONSTANT_FIELD_ORIGINALS_READY",
         fieldIndex=field_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         allFourteenNumerators=[{"name":name,**kprofile(p)}
                               for name,p in zip(RAW_NAMES,FN)],
         allFourteenDenominators=[{"name":name,**kprofile(p)}
                                 for name,p in zip(RAW_NAMES,FD)],
         paidSupport=kprofile(FS),
         wholeRationalConstantField=True, embeddingSelected=False,
         statistics=dict(STAT))
    if not FS:
        # The already-paid original S belongs to (factor); the whole field is empty.
        tags=[[] for _ in RAW]
        field_exp=1
        lifted,cofactor=lifted_ordinary(tags,SUPPORT,factor_mp)
        processed_field=[]
        final_gcd=[]
        source_status="PAID_SUPPORT_ZERO_IN_WHOLE_FIELD"
    else:
        assert all(bool(x) for x in FD)
        gen=[]
        tags=[[] for _ in RAW]
        processed_field=[]
        for idx in ORDER:
            tick()
            if len(gen)==1:
                break
            gen,left,right=kxgcd(gen,FN[idx])
            tags=[kmul(left,x) for x in tags]
            tags[idx]=kadd(tags[idx],right)
            processed_field.append(idx)
            assert keq(ksum(kmul(tags[i],FN[i]) for i in range(14)),gen)
            emit("WHOLE_CONSTANT_FIELD_TAGGED_STAGE",
                 fieldIndex=field_index, appendedIndex=idx,
                 appendedName=RAW_NAMES[idx], gcd=kprofile(gen),
                 processedIndices=list(processed_field),
                 statistics=dict(STAT))
        final_gcd=list(gen)
        remain=list(gen)
        to_support=[KF(1)]
        field_exp=0
        field_closed=bool(gen)
        while field_closed and len(remain)>1:
            common=kgcd(remain,FS)
            if len(common)<=1:
                field_closed=False
                break
            remain=kexact(remain,common)
            to_support=kmul(to_support,kexact(FS,common))
            field_exp+=1
        if not field_closed:
            necessary=kto_mpoly(gen)
            lifted,cofactor=lifted_ordinary(tags,necessary,factor_mp)
            OPEN_PRODUCT*=factor_power
            COMPONENTS.append({"index":field_index,"closed":False,
                               "multiplicity":multiplicity,
                               "factor":uprofile(factor)})
            emit("WHOLE_CONSTANT_FIELD_REMAINS_OPEN",
                 fieldIndex=field_index, factor=uprofile(factor),
                 fullMultiplicityRetained=multiplicity,
                 allSelectedGeneratorsZero=not bool(gen),
                 genericGcd=kprofile(gen), unpaidRemainder=kprofile(remain),
                 originalNecessaryTarget=profile(necessary),
                 modulusCofactor=profile(cofactor),
                 ordinaryFourteenNumeratorMultipliers=[
                     {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,lifted)],
                 originalDenominatorsFullyReturned=True,
                 noExclusionClaim=True, noReplacementTarget=True,
                 statistics=dict(STAT))
            continue
        assert keq(remain,[KF(1)])
        target_field=[KF(1)]
        for _ in range(field_exp):
            target_field=kmul(target_field,FS)
        assert keq(kmul(gen,to_support),target_field)
        tags=[kmul(x,to_support) for x in tags]
        assert keq(ksum(kmul(tags[i],FN[i]) for i in range(14)),target_field)
        lifted,cofactor=lifted_ordinary(tags,SUPPORT**field_exp,factor_mp)
        source_status="FOURTEEN_SOURCE_FIELD_UNIT_RETURN"

    # Exact thickening: S^(e*m) = sum lifted_numerator_tags*n_i + B^m*f^m.
    unit_target=SUPPORT**field_exp
    bf=cofactor*factor_mp
    geom=ZERO
    bf_power=ONE
    for j in range(multiplicity):
        geom+=unit_target**(multiplicity-1-j)*bf_power
        bf_power*=bf
    thick_tags=[x*geom for x in lifted]
    thick_cofactor=cofactor**multiplicity
    thick_exp=field_exp*multiplicity
    thick_target=SUPPORT**thick_exp
    assert sum((thick_tags[i]*NPOLYS[i] for i in range(14)),ZERO)+thick_cofactor*factor_power == thick_target
    STAT["multiplicityOrdinaryReturns"] += 1

    # Product gluing retains a literal ordinary certificate at every stage.
    next_tags=[thick_target*ACC_TAGS[i]+
               ACC_COFACTOR*CLOSED_PRODUCT*thick_tags[i] for i in range(14)]
    next_cofactor=ACC_COFACTOR*thick_cofactor
    CLOSED_PRODUCT*=factor_power
    ACC_EXPONENT+=thick_exp
    ACC_TAGS,ACC_COFACTOR=next_tags,next_cofactor
    assert sum((ACC_TAGS[i]*NPOLYS[i] for i in range(14)),ZERO)+ACC_COFACTOR*CLOSED_PRODUCT == SUPPORT**ACC_EXPONENT
    STAT["allFieldGlueReturns"] += 1
    COMPONENTS.append({"index":field_index,"closed":True,
                       "multiplicity":multiplicity,
                       "factor":uprofile(factor)})
    emit("WHOLE_CONSTANT_FIELD_FULL_MULTIPLICITY_CLOSED",
         fieldIndex=field_index, factor=uprofile(factor),
         multiplicity=multiplicity, sourceStatus=source_status,
         processedIndices=processed_field, genericGcd=kprofile(final_gcd),
         reducedSupportExponent=field_exp,
         thickSupportExponent=thick_exp,
         ordinaryFourteenNumeratorMultipliers=[
             {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,lifted)],
         ordinaryModulusCofactor=profile(cofactor),
         thickMultiplierProfiles=[profile(p) for p in thick_tags],
         thickModulusCofactor=profile(thick_cofactor),
         originalDenominatorsFullyReturned=True,
         fullOriginalMultiplicityReturned=True,
         statistics=dict(STAT))

assert CLOSED_PRODUCT*OPEN_PRODUCT*content == COVER
# Substitute the old ordinary C51 input, keeping all original fourteen tags.
FINAL_TAGS=[
    OLD_UNIT*OPEN_PRODUCT*ACC_TAGS[i]+(ACC_COFACTOR*(fmpq(1)/content))*OLD_TAGS[i]
    for i in range(14)
]
FINAL_TARGET=OLD_UNIT*OPEN_PRODUCT*SUPPORT**ACC_EXPONENT
assert sum((FINAL_TAGS[i]*NPOLYS[i] for i in range(14)),ZERO) == FINAL_TARGET
STAT["allFieldGlueReturns"] += 1

# OLD_UNIT already has an ordinary paid-support return from the necessary
# C51 input. Keep that actual polynomial factor in the final target rather
# than expanding it to a further power of the large bivariate support.
paid_den(OLD_UNIT)
FINAL_ACTUAL=[FINAL_TAGS[i]*RAW[i].d for i in range(14)]
assert sum((exact(FINAL_ACTUAL[i]*RAW[i].n,RAW[i].d)
            for i in range(14)),ZERO) == FINAL_TARGET
STAT["ordinaryOriginalReturns"] += 2

all_closed=int(OPEN_PRODUCT.total_degree())==0
emit("FINAL",
     status="ENTIRE_KAPPA_ZERO_FACE_ORDINARY_UNIT" if all_closed else "REFINED_FULL_MULTIPLICITY_PURE_R_COVER",
     excludedNamedKappaZeroFace=all_closed, excludedEntireNZeroFace=False,
     allQQConstantFieldsProcessed=True, factorCount=len(FACTORS),
     components=COMPONENTS, remainingOriginalMultiplicityCover=profile(OPEN_PRODUCT),
     literalPaidSupportExponent=ACC_EXPONENT, oldPaidUnit=profile(OLD_UNIT),
     literalOrdinaryTarget=profile(FINAL_TARGET),
     ordinaryFourteenNumeratorMultipliers=[
         {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,FINAL_TAGS)],
     actualFourteenSourceMultipliers=[
         {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,FINAL_ACTUAL)],
     wholeOriginalDenominatorReturn=True, fullMultiplicityLiftAndGlue=True,
     selectedComplexRoots=False, alternateTargetCount=0,
     ordinaryISPCompleted=False, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
