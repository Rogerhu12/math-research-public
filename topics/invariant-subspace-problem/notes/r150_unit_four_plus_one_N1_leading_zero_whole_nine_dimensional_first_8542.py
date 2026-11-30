#!/usr/bin/env python3
"""FIRST: actual 4+1 N1-leading-zero face, entire 3 x 3 presentation.

All fifteen original mean / P / N sources are formed before any
finite-algebra target solve. The complete x cubic and the complete
monic w cubic retain all roots and all w multiplicities. Every one
of the fixed fifteen times nine columns is returned over QQ(x)[w]
to its actual qX / qW cofactors. The sole target is 1.

The final certificate returns all fifteen actual numerators and
denominators. Only the already paid five linear x factors occur
in denominators. No physical source is replaced by its highest
coefficient, and no w polynomial, field norm, new leading
coefficient, root, or parameter value is inverted.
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

emit("START", face="ACTUAL_RANK_FIVE_FOUR_PLUS_ONE_N1_LEADING_ZERO",
     target="ONE_IN_ENTIRE_NINE_DIMENSIONAL_ORIGINAL_SOURCE_IDEAL",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     fixedOriginalSourceCount=15, fixedAlgebraDimension=9,
     fixedOriginalColumnCount=135, newTargetInvocation=1,
     python=sys.version.split()[0], dependency="python-flint",
     mathematicalInputsImported=False, oldTargetsReplayed=False,
     coefficientOutput=False)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactPhysicalProducts": 0,
    "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0,
    "exactUnivariateProducts": 0,
    "coefficientInverseReturns": 0,
    "monicWCofactorReturns": 0,
    "fullQXQWColumnReturns": 0,
    "originalColumnScans": 0,
    "pivotCombinationReturns": 0,
    "ordinaryOriginalReturns": 0,
}
CTX = fmpq_mpoly_ctx.get(("x", "w"), "lex")
xp, wp = CTX.gens()
ONE, ZERO = CTX.constant(1), CTX.constant(0)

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
    STAT["exactPhysicalProducts"] += 1
    return q

def profile(p):
    p = poly(p)
    terms = [(list(map(int, e)), str(c))
             for e, c in sorted(p.to_dict().items())]
    encoded = json.dumps(terms, separators=(",", ":")).encode()
    return {
        "degrees": list(map(int, p.degrees())) if p else [-1, -1],
        "totalDegree": int(p.total_degree()) if p else -1,
        "terms": len(terms),
        "sha256": hashlib.sha256(encoded).hexdigest(),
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
            g0 = n.gcd(d)
            n, d = exact(n, g0), exact(d, g0)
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
        g0 = self.d.gcd(other.d)
        aa, bb = exact(self.d, g0), exact(other.d, g0)
        return Rat(self.n*bb+other.n*aa, aa*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Rat(other))

    def __rsub__(self, other):
        return Rat(other)+(-self)

    def __mul__(self, other):
        other = Rat(other)
        if not self or not other:
            return Rat()
        g0, h0 = self.n.gcd(other.d), other.n.gcd(self.d)
        return Rat(exact(self.n, g0)*exact(other.n, h0),
                   exact(self.d, h0)*exact(other.d, g0), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        assert other
        return self*Rat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return Rat(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return Rat(self.n**power, self.d**power, False)

    def __eq__(self, other):
        other = Rat(other)
        return self.n*other.d == other.n*self.d

def eqr(a0, b0):
    assert Rat(a0) == Rat(b0)
    STAT["physicalDefinitionReturns"] += 1

def sumr(values):
    return sum(values, Rat())

def rprofile(value):
    value = Rat(value)
    return {"numerator": profile(value.n), "denominator": profile(value.d)}

OLD_LINEAR_FACTORS = [xp, xp-1, 2*xp-1, 3*xp-1, 7*xp-4]
OLD_SUPPORT = ONE
for value in OLD_LINEAR_FACTORS:
    OLD_SUPPORT *= value
PAID_CACHE = set()

def paid_den(denominator):
    denominator = poly(denominator)
    assert denominator
    assert all(int(e[1]) == 0 for e in denominator.to_dict())
    key0 = str(denominator)
    if key0 in PAID_CACHE:
        return
    left = denominator
    while int(left.total_degree()) > 0:
        common = left.gcd(OLD_SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.total_degree()) == 0, (
        "unpaid actual denominator", profile(left))
    PAID_CACHE.add(key0)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

# Exact leading-zero restoration, preserving the full x cubic.
x, w = Rat(xp), Rat(wp)
bb = 2*x**3/(3*x-1)
aa = 1-bb
QQ = x-bb
AA = x**2*(2*x-1)/(3*x-1)
HH = x/AA
gg = x*HH
zz = -x**3*(2*x-1)**3/((3*x-1)**2*(7*x-4))
RC = 2*HH**2-Rat(1)/(2*AA)
DD = x/2-HH*w/2+zz*(HH/AA)*(2*gg-Rat(3)/2)
FF = QQ+x*DD+w-zz*RC
LL = x*w-2*HH*zz
CC = aa+(HH-1)*QQ+2*HH*w-4*(HH/AA)*(gg-1)*zz
UU = (1-CC)/x - (
    2*bb*(1+x-DD)*w+(4*FF-4*x-2*bb)*LL)/(4*x*zz)
MM = x*UU+CC
TT = MM-aa-bb*UU
VV = 2*(QQ*(bb+DD)+w-zz*RC)
JJ = 2*FF-aa*x-bb*DD
RR = QQ*w/zz-2*HH

KCAL = (
    3/zz*(
        AA*(JJ-QQ)+bb*(Rat(1)/2-x)*(DD-aa-QQ)
        +(2*x*LL-bb*w)*(MM-1)
        +bb*((1-x)*w-LL)*(UU-1)-x*QQ**2-QQ*LL)
    +(LL**3-Rat(3)*bb*LL*w**2/2+bb*w**3/2)/zz**2
    -3*x*RR+6*MM-10)
SS = -KCAL/(6*x)

for value in [bb, aa, QQ, AA, HH, gg, zz, RC, DD, FF, LL, CC,
              UU, MM, TT, VV, JJ, RR, KCAL, SS, 1/zz]:
    paid(value)

class Loc:
    """The entire local algebra QQ(x,w)[e]/e^4 times QQ(x,w)."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            q0 = Rat(values[0])
            self.c = (q0, Rat(), Rat(), Rat(), q0)
        elif len(values) == 5:
            self.c = tuple(Rat(t0) for t0 in values)
        else:
            assert not values
            self.c = tuple(Rat() for _ in range(5))

    def __bool__(self):
        return any(bool(v0) for v0 in self.c)

    def __neg__(self):
        return Loc(*[-v0 for v0 in self.c])

    def __add__(self, other):
        other = Loc(other)
        return Loc(*[self.c[j]+other.c[j] for j in range(5)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Loc(other))

    def __rsub__(self, other):
        return Loc(other)+(-self)

    def __mul__(self, other):
        other = Loc(other)
        out = [Rat() for _ in range(5)]
        for j in range(4):
            out[j] = sumr(self.c[i]*other.c[j-i] for i in range(j+1))
        out[4] = self.c[4]*other.c[4]
        return Loc(*out)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return Loc(*[v0/other for v0 in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out = Loc(1)
        for _ in range(power):
            out = out*self
        return out

    def __eq__(self, other):
        other = Loc(other)
        return all(self.c[j] == other.c[j] for j in range(5))

def sumloc(values):
    return sum(values, Loc())

T0 = Loc(0, 0, zz, zz*QQ, 1)
T1 = Loc(0, -2*zz, -zz*QQ, zz**2*RR, w)
T2 = Loc(zz, -zz*QQ, zz**2*SS, zz**2*TT, zz*UU)
T3 = Loc(zz*QQ, zz**2*RR, zz**2*TT, zz**2*VV, zz*(DD-aa))
TB = Loc(1, w, zz*UU, zz*(DD-aa), 0)
ROWS = [T0, T1, T2, T3, TB]

def tau(value):
    value = Loc(value)
    return aa*value.c[0]+value.c[3]/zz+bb*value.c[4]

def Dop(value):
    value = Loc(value)
    v0, v1, v2, v3, vb = value.c
    return (
        T0*(aa*v0)
        +(T3*v0+T2*v1+T1*v2+T0*v3)/zz
        +TB*(bb*vb))

d0 = Dop(Loc(1))
e0 = T0**2*aa+(T0*T3+T1*T2)*(2/zz)+TB**2*bb
Eraw = e0-Dop(d0)*2-d0**2*2+d0*(4*FF)

def Pvalue(value):
    value = Loc(value)
    tr = tau(value)
    return tau(value**3)/2-Rat(3)*tr*tau(value**2)/2+tr**3

def Nvalue(value):
    value = Loc(value)
    tr = tau(value)
    return (
        tau((d0-Loc(FF))*value**2)/2
        -tr*tau(d0*value)+FF*tr**2
        +tau(value*Dop(value))/4)

GAMMA = [T0, T1, T2, T3]
G2 = [
    sumloc(GAMMA[i]*GAMMA[j-i] for i in range(j+1))
    for j in range(4)]
G3 = [
    sumloc(GAMMA[i]*GAMMA[k]*GAMMA[j-i-k]
           for i in range(j+1) for k in range(j-i+1))
    for j in range(4)]
TR = [tau(v0) for v0 in GAMMA]
DTR = [tau(d0*v0) for v0 in GAMMA]
PRAW = []
NRAW = []
for j in range(4):
    p0 = (
        tau(G3[j])/2
        -Rat(3)*sumr(TR[i]*tau(G2[j-i]) for i in range(j+1))/2
        +sumr(TR[i]*TR[k]*TR[j-i-k]
              for i in range(j+1) for k in range(j-i+1)))
    n0 = (
        tau((d0-Loc(FF))*G2[j])/2
        -sumr(TR[i]*DTR[j-i] for i in range(j+1))
        +FF*sumr(TR[i]*TR[j-i] for i in range(j+1))
        +sumr(tau(GAMMA[i]*Dop(GAMMA[j-i]))
               for i in range(j+1))/4)
    PRAW.append(p0)
    NRAW.append(n0)

LABELS = [
    "P0", "P1", "N0", "E0", "P2", "E1", "P3", "N1",
    "EB", "E2", "E3", "N2", "N3", "P_at_B", "N_at_B"]
RAW = [
    PRAW[0], PRAW[1], NRAW[0], Eraw.c[0], PRAW[2], Eraw.c[1],
    PRAW[3], NRAW[1], Eraw.c[4], Eraw.c[2], Eraw.c[3],
    NRAW[2], NRAW[3], Pvalue(TB), Nvalue(TB)]
assert len(RAW) == len(LABELS) == 15
for value in RAW:
    paid(value)
NUM = [value.n for value in RAW]
DEN = [value.d for value in RAW]

# These checks only occur after all fifteen complete physical sources exist.
assert d0 == Loc(x, LL, zz*MM, zz*JJ, DD)
eqr(tau(d0), 2*FF)
eqr(UU, -w**2/(2*zz)
    +(AA/(2*zz)+(1-gg)/AA)*w
    +5-HH-3*gg+zz*(4*gg**2-3*gg-3)/AA**2)
for source_index in range(7):
    eqr(RAW[source_index], 0)

HLINE = AA**2/x+(5-gg)*zz
eqr(HLINE, 0)
QX = (49*x**3-42*x**2+28*x-10)/49
QX_TAG = -(5-gg)*(3*x-1)*(2*x-1)/(49*zz*x)
eqr(QX, QX_TAG*RAW[7])
QW_TAG = zz/(2*x-1)
QW = QW_TAG*RAW[8]
paid(QX_TAG)
paid(QW_TAG)
paid(QW)

for row in ROWS:
    for entry in row.c:
        paid(entry)
original_profiles = [
    {"index": j, "label": LABELS[j], **rprofile(RAW[j])}
    for j in range(15)]
emit("ALL_FIFTEEN_ORIGINAL_PHYSICAL_SOURCES_FORMED",
     sourceCount=15, actualNumeratorCount=15, actualDenominatorCount=15,
     sourceProfiles=original_profiles,
     originalAlgebra="DUAL_NUMBERS_ORDER_FOUR_TIMES_SINGLE_POINT",
     physicalJetOrders=[0, 1, 2, 3], selectedRoots=False,
     sevenRecoverySourcesRetained=True, allRemainingMeansAndPAndNRetained=True,
     actualQXSourceTag=7, actualQWSourceTag=8,
     statistics=dict(STAT))

UZ, UO = fmpq_poly([]), fmpq_poly([1])
QU = fmpq_poly([fmpq(-10,49), fmpq(28,49), fmpq(-42,49), 1])

def univar(p0):
    p0 = poly(p0)
    assert all(int(e[1]) == 0 for e in p0.to_dict())
    degree = max((int(e[0]) for e in p0.to_dict()), default=-1)
    coefficients = [fmpq(0) for _ in range(degree+1)]
    for e, c0 in p0.to_dict().items():
        coefficients[int(e[0])] += c0
    return fmpq_poly(coefficients)

def embed(p0):
    out = ZERO
    for j in range(int(p0.degree())+1):
        if p0[j]:
            out += p0[j]*xp**j
    return out

def uexact(a0, b0):
    tick()
    assert b0
    q0, r0 = divmod(a0, b0)
    assert not r0 and q0*b0 == a0
    STAT["exactUnivariateProducts"] += 1
    return q0

def uegcd(a0, b0):
    old_r, rr0 = a0, b0
    old_s, ss0 = UO, UZ
    old_t, tt0 = UZ, UO
    while rr0:
        tick()
        quotient, rem = divmod(old_r, rr0)
        old_r, rr0 = rr0, rem
        old_s, ss0 = ss0, old_s-quotient*ss0
        old_t, tt0 = tt0, old_t-quotient*tt0
    assert old_r
    leading = old_r[int(old_r.degree())]
    old_r, old_s, old_t = old_r/leading, old_s/leading, old_t/leading
    assert old_s*a0+old_t*b0 == old_r
    return old_r, old_s, old_t

INVERSE_CACHE = {}
def inverse_mod_qx(denominator):
    assert denominator
    key0 = str(denominator)
    if key0 not in INVERSE_CACHE:
        gcd0, inv0, cof0 = uegcd(denominator, QU)
        assert gcd0 == UO, "paid x coefficient denominator not a unit modulo qX"
        assert inv0*denominator+cof0*QU == UO
        INVERSE_CACHE[key0] = inv0 % QU
        STAT["coefficientInverseReturns"] += 1
    return INVERSE_CACHE[key0]

eqr(QX, Rat(embed(QU)))
for support_factor in OLD_LINEAR_FACTORS:
    inverse_mod_qx(univar(support_factor))

def wcoeffs(value):
    value = Rat(value)
    paid_den(value.d)
    degree = max((int(e[1]) for e in value.n.to_dict()), default=-1)
    numerators = [ZERO for _ in range(degree+1)]
    for e, c0 in value.n.to_dict().items():
        numerators[int(e[1])] += c0*xp**int(e[0])
    out = [Rat(p0, value.d) for p0 in numerators]
    while out and not out[-1]:
        out.pop()
    return out

def from_wcoeffs(values):
    return sumr(Rat(v0)*Rat(wp**j) for j, v0 in enumerate(values))

WC = wcoeffs(QW)
assert len(WC) == 4 and WC[3] == Rat(1)
for value in WC:
    paid(value)
emit("WHOLE_CUBIC_TIMES_CUBIC_PRESENTATION_RETURNED",
     xCubic=rprofile(QX), wCubic=rprofile(QW),
     xDegree=3, wDegree=3, wholeDimension=9,
     qXOrdinaryTag=7, qWOrdinaryTag=8,
     paidLinearFactorCount=5, noWPolynomialInverse=True,
     allWMultiplicitiesRetained=True, statistics=dict(STAT))

def monic_w_division(value):
    """Actual QQ(x)[w] identity value = remainder + quotient*qW."""
    value = Rat(value)
    work = wcoeffs(value)
    quotient = [Rat() for _ in range(max(0, len(work)-3))]
    while len(work) >= 4:
        tick()
        shift = len(work)-4
        leading = work[-1]
        quotient[shift] = quotient[shift]+leading
        for j in range(4):
            work[shift+j] = work[shift+j]-leading*WC[j]
        while work and not work[-1]:
            work.pop()
    rem, quot = from_wcoeffs(work), from_wcoeffs(quotient)
    assert value == rem+quot*QW
    STAT["monicWCofactorReturns"] += 1
    return work, quot

def normal(value):
    """Return actual qX and qW cofactors, not just nine coordinates."""
    value = Rat(value)
    remaining, qw_cofactor = monic_w_division(value)
    normal_poly = ZERO
    qx_cofactor = Rat()
    for j, coefficient in enumerate(remaining):
        tick()
        nx, dx = univar(coefficient.n), univar(coefficient.d)
        inverse = inverse_mod_qx(dx)
        cx = (nx*inverse) % QU
        bx = uexact(nx-dx*cx, QU)
        normal_poly += embed(cx)*wp**j
        qx_cofactor += Rat(embed(bx), embed(dx))*Rat(wp**j)
    assert all(0 <= int(e[0]) < 3 and 0 <= int(e[1]) < 3
               for e in normal_poly.to_dict())
    paid(qx_cofactor)
    paid(qw_cofactor)
    assert value == Rat(normal_poly)+qx_cofactor*QX+qw_cofactor*QW
    STAT["fullQXQWColumnReturns"] += 1
    return normal_poly, qx_cofactor, qw_cofactor

BASIS_EXP = [(i, j) for j in range(3) for i in range(3)]
BASIS = [xp**i*wp**j for i, j in BASIS_EXP]

def vector(p0):
    dictionary = p0.to_dict()
    return [fmpq(dictionary.get(e, 0)) for e in BASIS_EXP]

COLUMN_NORMALS = []
COLUMN_X_COFACTORS = []
COLUMN_W_COFACTORS = []
COLUMN_SOURCE = []
COLUMN_BASIS = []
COLUMN_PROFILES = []
for source_index in range(15):
    for basis_index in range(9):
        column_index = 9*source_index+basis_index
        rem, bx, bw = normal(RAW[source_index]*Rat(BASIS[basis_index]))
        COLUMN_NORMALS.append(vector(rem))
        COLUMN_X_COFACTORS.append(bx)
        COLUMN_W_COFACTORS.append(bw)
        COLUMN_SOURCE.append(source_index)
        COLUMN_BASIS.append(basis_index)
        COLUMN_PROFILES.append({
            "columnIndex": column_index, "sourceIndex": source_index,
            "basisIndex": basis_index, "normalForm": profile(rem),
            "actualQXCofactor": rprofile(bx),
            "actualQWCofactor": rprofile(bw),
        })
assert len(COLUMN_NORMALS) == 135
columns_digest = hashlib.sha256(json.dumps(
    COLUMN_PROFILES, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_ONE_HUNDRED_THIRTY_FIVE_ORIGINAL_COLUMNS_ORDINARILY_RETURNED",
     columnCount=135, sourceCount=15, wholeDimension=9,
     profilesSha256=columns_digest,
     actualQXCofactorsMultipliedBack=True,
     actualQWCofactorsMultipliedBack=True,
     actualPhysicalDenominatorsPaid=True,
     target="ONE", statistics=dict(STAT))

def vsub(left, right):
    return [left[j]-right[j] for j in range(9)]

def vscale(value, scalar0):
    return [v0*scalar0 for v0 in value]

def cadd(left, right):
    out = dict(left)
    for j, value in right.items():
        out[j] = out.get(j, fmpq(0))+value
    return {j: value for j, value in out.items() if value}

def cscale(value, scalar0):
    return {j: v0*scalar0 for j, v0 in value.items() if v0*scalar0}

def csub(left, right):
    return cadd(left, cscale(right, fmpq(-1)))

def combine(combination):
    out = [fmpq(0) for _ in range(9)]
    for column_index, scalar0 in combination.items():
        out = [out[j]+scalar0*COLUMN_NORMALS[column_index][j]
               for j in range(9)]
    return out

PIVOTS = {}
for column_index, column in enumerate(COLUMN_NORMALS):
    tick()
    work = list(column)
    combination = {column_index: fmpq(1)}
    for row in sorted(PIVOTS):
        pivot_vector, pivot_combination = PIVOTS[row]
        scalar0 = work[row]
        if scalar0:
            work = vsub(work, vscale(pivot_vector, scalar0))
            combination = csub(combination, cscale(pivot_combination, scalar0))
    if any(work):
        row = next(j for j, value in enumerate(work) if value)
        leading = work[row]
        work = vscale(work, fmpq(1)/leading)
        combination = cscale(combination, fmpq(1)/leading)
        assert combine(combination) == work
        PIVOTS[row] = (work, combination)
        STAT["pivotCombinationReturns"] += 1
    else:
        assert combine(combination) == work
    STAT["originalColumnScans"] += 1

TARGET = [fmpq(1)]+[fmpq(0) for _ in range(8)]
target_work = list(TARGET)
solution = {}
for row in sorted(PIVOTS):
    pivot_vector, pivot_combination = PIVOTS[row]
    scalar0 = target_work[row]
    if scalar0:
        target_work = vsub(target_work, vscale(pivot_vector, scalar0))
        solution = cadd(solution, cscale(pivot_combination, scalar0))
emit("FIXED_ONE_TARGET_FULL_COLUMN_SCAN_FINISHED",
     rank=len(PIVOTS), scannedColumnCount=135,
     nonzeroSolutionColumns=sorted(solution),
     targetResidualZero=not any(target_work),
     statistics=dict(STAT))
if any(target_work):
    emit("FINAL_UNRESOLVED_COMPLETE_NINE_DIMENSIONAL_ORIGINAL_TARGET",
         sourceCount=15, columnCount=135, rank=len(PIVOTS),
         ordinaryUnitReturned=False, noExistenceClaim=True,
         noAlternativePowerOrTarget=True, statistics=dict(STAT))
    sys.exit(0)

assert combine(solution) == TARGET
TAGS = [Rat() for _ in range(15)]
BX, BW = Rat(), Rat()
for column_index, scalar0 in sorted(solution.items()):
    source_index = COLUMN_SOURCE[column_index]
    basis_index = COLUMN_BASIS[column_index]
    TAGS[source_index] += Rat(scalar0)*Rat(BASIS[basis_index])
    BX += Rat(scalar0)*COLUMN_X_COFACTORS[column_index]
    BW += Rat(scalar0)*COLUMN_W_COFACTORS[column_index]
assert sumr(TAGS[j]*RAW[j] for j in range(15))-BX*QX-BW*QW == Rat(1)
TAGS[7] -= BX*QX_TAG
TAGS[8] -= BW*QW_TAG
assert sumr(TAGS[j]*RAW[j] for j in range(15)) == Rat(1)
for value in TAGS:
    paid(value)

# Ordinary return to all actual original numerators, not just field vectors.
COEFFICIENTS = [TAGS[j]/Rat(DEN[j]) for j in range(15)]
CLEAR = ONE
for value in COEFFICIENTS:
    paid(value)
    common = CLEAR.gcd(value.d)
    CLEAR = exact(CLEAR, common)*value.d
paid_den(CLEAR)
ORDINARY_TAGS = [
    value.n*exact(CLEAR, value.d) for value in COEFFICIENTS]
assert sum((ORDINARY_TAGS[j]*NUM[j] for j in range(15)), ZERO) == CLEAR
STAT["ordinaryOriginalReturns"] += 1

ordinary_profiles = [{
    "index": j, "label": LABELS[j],
    "originalNumerator": profile(NUM[j]),
    "actualOriginalDenominator": profile(DEN[j]),
    "ordinaryMultiplier": profile(ORDINARY_TAGS[j]),
    "nonzero": bool(ORDINARY_TAGS[j]),
} for j in range(15)]
ordinary_digest = hashlib.sha256(json.dumps(
    ordinary_profiles, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_ORIGINAL_NUMERATORS_AND_DENOMINATORS_RETURNED",
     sourceCount=15, actualNumeratorCount=15, actualDenominatorCount=15,
     fixedTarget="ONE_BEFORE_ACTUAL_PAID_DENOMINATOR_CLEARING",
     actualOrdinaryTarget=profile(CLEAR),
     ordinarySourceProfiles=ordinary_profiles,
     fullOrdinaryIdentitySha256=ordinary_digest,
     zeroOriginalTagsRetained=True,
     qXAndqWReplacedByTrueN1AndEB=True,
     noWPolynomialInverse=True, noConjugateNormInverse=True,
     statistics=dict(STAT))
emit("FINAL_ENTIRE_FOUR_PLUS_ONE_N1_LEADING_ZERO_FACE_ORDINARY_UNIT",
     sourceCount=15, originalColumnCount=135, wholeDimension=9,
     originalTarget="ONE", actualClearingTarget=profile(CLEAR),
     actualClearingFactors="ONLY_x_xminus1_2xminus1_3xminus1_7xminus4",
     fullOrdinaryIdentitySha256=ordinary_digest,
     sevenSourceRestorationErrorsRetainedByOriginalProof=True,
     leadingZeroRestorationErrorRetainedByOriginalProof=True,
     entireFourPlusOneClaim=False,
     statistics=dict(STAT))
