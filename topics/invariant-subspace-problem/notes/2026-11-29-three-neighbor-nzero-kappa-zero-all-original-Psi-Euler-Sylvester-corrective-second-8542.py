#!/usr/bin/env python3
"""CORRECTIVE SECOND: n=0, kappa=0, full originals and one Psi/Euler projection.

Mathematical invocation 1 failed at the original mean bridge (run46309587311).
The paper's +2*b*h^2 term was missing. This version is the authorized second
mathematical invocation, not a first attempt or a parse-only repair.
This corrective source has not been executed before registration. No pilot.
All fourteen rational source transports, including every coordinate of the
same-m node equation, the three original moments and the actual zero-node N,
are formed BEFORE the fixed Sylvester matrix is constructed. The true fourth
point is present throughout. The one pair is Psi and the numerator of the
actual Euler source. There is no replacement pair or field/fiber search.

Only QQ arithmetic (python-flint) is used. All rational source denominators
are supported on the published base units and the actual multiplication
determinant of N. Bareiss pivots are polynomial exact divisions, never new
geometric units. The first adjugate column is returned to all fourteen raw
numerators and then through their actual denominators. A nonconstant
unpaid projection is only a necessary curve; it does not exclude this face.

Absolute 120 s / 1 GiB begin before the flint import; outer driver 135 s.
Output is small metadata and hashes only; no coefficient data file is saved.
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
     dependency="python-flint", mathematicalInvocation=2,
     priorRun="46309587311", priorFailure="original mean missing +2*b*h^2",
     importedMathematicalInputs=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactBivariateProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "actualAlgebraInverseReturns": 0,
    "bareissExactProducts": 0,
    "adjugateCoordinatesReturned": 0,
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

# The only fixed target pair. Do not reduce the other sources modulo Psi.
Fpoly, Gpoly = PSI, EULER.n
if not Fpoly or not Gpoly:
    emit("ZERO_FIXED_PAIR_BOUNDARY",
         psiZero=not bool(Fpoly), eulerNumeratorZero=not bool(Gpoly),
         completeOriginalSourcesRetained=True, noReplacementPair=True,
         noExclusionClaim=True, statistics=dict(STAT))
    raise SystemExit(0)

def degree_t(p):
    return max((int(e[1]) for e in p.to_dict()), default=-1)

def t_coefficient(p, n):
    return CTX.from_dict({(int(e[0]), 0):c
                          for e, c in p.to_dict().items() if int(e[1]) == n})

UZ, UO = fmpq_poly([]), fmpq_poly([1])

def to_univariate(p):
    data = p.to_dict()
    assert all(int(e[1]) == 0 for e in data)
    d = max((int(e[0]) for e in data), default=-1)
    coeffs = [fmpq(0)]*(d+1)
    for e, value in data.items():
        coeffs[int(e[0])] = value
    result = fmpq_poly(coeffs)
    assert from_univariate(result) == p
    return result

def from_univariate(p):
    return CTX.from_dict({(i, 0):p[i] for i in range(int(p.degree())+1) if p[i]})

def uprofile(p):
    data = [(i, str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree":int(p.degree()), "terms":len(data),
            "sha256":hashlib.sha256(raw).hexdigest()}

df, dg = degree_t(Fpoly), degree_t(Gpoly)
size = df+dg
assert df >= 1 and dg >= 0 and size >= 1
fc = [to_univariate(t_coefficient(Fpoly, j)) for j in range(df+1)]
gc = [to_univariate(t_coefficient(Gpoly, j)) for j in range(dg+1)]
cols = []
for values, count in [(fc, dg), (gc, df)]:
    for shift in range(count):
        cols.append([values[i-shift] if 0 <= i-shift < len(values) else UZ
                     for i in range(size)])
SM = [[cols[j][i] for j in range(size)] for i in range(size)]
aug = [list(SM[i])+[UO if i == 0 else UZ] for i in range(size)]
emit("FIXED_GENUINE_SYLVESTER_READY",
     pair=["Psi", "numerator_of_actual_Euler"],
     tDegrees=[df, dg], size=size,
     columnOrder=["t^j Psi: 0<=j<deg_t Euler", "t^j Euler_num: 0<=j<deg_t Psi"],
     coefficientField="QQ[r], fraction-free exact divisions",
     noLeadingCoefficientInvertedAsUnit=True, statistics=dict(STAT))

def uexact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["bareissExactProducts"] += 1
    return q

prev, sign = UO, 1
singular = False
for k in range(size-1):
    tick()
    pivot = next((i for i in range(k, size) if aug[i][k]), None)
    if pivot is None:
        singular = True
        break
    if pivot != k:
        aug[k], aug[pivot] = aug[pivot], aug[k]
        sign = -sign
    pv = aug[k][k]
    for i in range(k+1, size):
        aik = aug[i][k]
        for j in range(k+1, size+1):
            aug[i][j] = uexact(pv*aug[i][j]-aik*aug[k][j], prev)
        aug[i][k] = UZ
    prev = pv
if singular or not aug[size-1][size-1]:
    emit("FIXED_RESULTANT_IDENTICALLY_ZERO",
         exactResultantZero=True, adjugateColumnReturned=False,
         completeOriginalSourcesRetained=True, noReplacementPair=True,
         noExclusionClaim=True, statistics=dict(STAT))
    raise SystemExit(0)

det_permuted = aug[size-1][size-1]
adjcol = [UZ for _ in range(size)]
for i in range(size-1, -1, -1):
    rhs = det_permuted*aug[i][size]-sum(
        (aug[i][j]*adjcol[j] for j in range(i+1, size)), UZ)
    adjcol[i] = uexact(rhs, aug[i][i])
RES = det_permuted*sign
adjcol = [v*sign for v in adjcol]
for i in range(size):
    assert sum((SM[i][j]*adjcol[j] for j in range(size)), UZ) == (RES if i == 0 else UZ)
    STAT["adjugateCoordinatesReturned"] += 1

AF = sum((from_univariate(adjcol[j])*tp**j for j in range(dg)), ZERO)
AG = sum((from_univariate(adjcol[dg+j])*tp**j for j in range(df)), ZERO)
RMP = from_univariate(RES)
assert AF*Fpoly+AG*Gpoly == RMP
STAT["ordinaryOriginalReturns"] += 1

# Exact ordinary projection to all original numerators, no auxiliary inverse.
psi_to_rawnum = exact(PSI_MULT.n, RAW[2].d)
assert psi_to_rawnum*RAW[2].n == PSI
NUM_TAG = [ZERO for _ in RAW]
NUM_TAG[2] = AF*psi_to_rawnum
NUM_TAG[9] = AG
assert sum((NUM_TAG[i]*RAW[i].n for i in range(len(RAW))), ZERO) == RMP
STAT["ordinaryOriginalReturns"] += 1
ACTUAL_TAG = [NUM_TAG[i]*RAW[i].d for i in range(len(RAW))]
assert sumr(Rat(ACTUAL_TAG[i])*RAW[i] for i in range(len(RAW))) == Rat(RMP)
STAT["ordinaryOriginalReturns"] += 1
emit("EXACT_SYLVESTER_ADJUGATE_ALL_ORIGINAL_RETURN",
     resultant=uprofile(RES),
     firstAdjugateColumn=[uprofile(v) for v in adjcol],
     pairMultipliers=[profile(AF), profile(AG)],
     ordinaryNumeratorMultipliers=[
         {"name":name, **profile(v)} for name, v in zip(RAW_NAMES, NUM_TAG)],
     actualOriginalMultipliers=[
         {"name":name, **profile(v)} for name, v in zip(RAW_NAMES, ACTUAL_TAG)],
     allAdjugateCoordinatesReturned=True, ordinaryFourteenNumeratorReturn=True,
     actualFourteenSourceReturn=True, psiReturnedToMeanE=True,
     allLeadingDegenerateFibersRetained=True, statistics=dict(STAT))

# Only remove already-paid support from this returned projection.
# This is one exact support decomposition, not another elimination pair.
left, removed = RMP, ONE
while int(left.total_degree()) > 0:
    tick()
    g = left.gcd(SUPPORT)
    if int(g.total_degree()) <= 0:
        break
    left = exact(left, g)
    removed *= g
assert removed*left == RMP
paid_den(removed)
assert all(int(e[1]) == 0 for e in left.to_dict())
closed = int(left.total_degree()) == 0
emit("FINAL",
     status="OLD_UNIT_ORDINARY_RETURN" if closed else "NECESSARY_PROJECTION_ONLY",
     excludedNamedKappaZeroFace=closed,
     excludedEntireNZeroFace=False,
     remainingPureRProjection=profile(left), removedPaidSupport=profile(removed),
     fixedPairCount=1, fieldOrFiberSearchCount=0,
     allOriginalSourcesFormed=True, completeOriginalReturn=True,
     ordinaryISPCompleted=False, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
