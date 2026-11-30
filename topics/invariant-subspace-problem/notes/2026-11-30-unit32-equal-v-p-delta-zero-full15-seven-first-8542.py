#!/usr/bin/env python3
"""NEW FIRST: original v=p, Delta=0 face with the actual PB square recovery.

Every one of the fifteen original P/N/mean values is formed from the
five original rows in the full epsilon^3 times delta^2 algebra, over
the free quadratic algebra QQ(x)[t]/(t^2-Vstar(x)). No t root or t
inverse is selected. The odd t coefficients and all eight restored
zero values are actually returned before the seven remaining original
scalar numerator sources are scanned in their fixed order.

The only target is the literal Sx^degree(whole gcd). Sx contains only
the actual already paid x,1-x,c,H,num(D-1),num(chi) factors. Every
actual denominator and all original fifteen labels are returned.
No factorization, extra head, alternative source, or exponent search.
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

emit("START",
     face="ORIGINAL_RANK_FIVE_ALL_UNIT_THREE_PLUS_TWO_V_EQUALS_P_DELTA_ZERO",
     newGoal="FULL_FIFTEEN_FREE_QUADRATIC_VALUES_FIXED_SEVEN_SINGLE_X_ORDINARY",
     mathematicalInvocation=1, originalSourceCount=15,
     activeSourceCount=7, parameter="x",
     exactQuadraticAlgebra="QQ(x)[t]/(t^2-Vstar(x))",
     target="literal Sx^degree(whole fixed seven-source gcd)",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint",
     noPreExecutionOrPilot=True, coefficientOutput=False,
     noChosenSquareRoot=True, tAndVZeroFibresRetained=True,
     noOldMathematicalEntryInvoked=True)

from flint import fmpq, fmpq_poly

UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactPolynomialProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "originalOddCoefficientReturns": 0,
    "restoredZeroReturns": 0, "originalSourceScans": 0,
    "labelledGcdReturns": 0, "ordinaryPolynomialDivisions": 0,
    "fixedTargetReturns": 0, "originalRawReturns": 0,
}

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second mathematical budget")

def poly(value):
    return value if hasattr(value, "degree") else fmpq_poly([fmpq(value)])

def exact(a0, b0):
    tick()
    assert b0
    quotient, remainder = divmod(a0, b0)
    assert not remainder and quotient*b0 == a0
    STAT["exactPolynomialProducts"] += 1
    return quotient

def profile(value):
    value = poly(value)
    data = [[j, str(value[j])]
            for j in range(int(value.degree())+1) if value[j]]
    encoded = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": int(value.degree()), "terms": len(data),
            "sha256": hashlib.sha256(encoded).hexdigest()}

class Rat:
    """Exact QQ(x), with every actual denominator subsequently returned."""
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n = poly(n)
        d = UO if d is None else poly(d)
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        if reduce:
            common = n.gcd(d)
            n, d = exact(n, common), exact(d, common)
        leading = d[int(d.degree())]
        self.n, self.d = n/leading, d/leading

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
        common = self.d.gcd(other.d)
        a0, b0 = exact(self.d, common), exact(other.d, common)
        return Rat(self.n*b0+other.n*a0, a0*other.d)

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

def eqr(left, right):
    assert Rat(left) == Rat(right)
    STAT["physicalDefinitionReturns"] += 1

def rprofile(value):
    value = Rat(value)
    return {"numerator": profile(value.n), "denominator": profile(value.d)}

def sumr(values):
    return sum(values, Rat())


# The same x used by the proved exact v=p,Delta=0 recovery.
xx = Rat(xp)
yy, cc = 1-xx, 2*xx-1
AA = xx*cc/2
pp = vv = xx*cc*yy
bb = xx*(4*xx**2-6*xx+3)
aa = 1-bb
QQ = 12*xx**3-10*xx**2+3
HH = 12*xx**2-28*xx+13
JJ = -144*xx**5+320*xx**4-276*xx**3+96*xx**2+14*xx-15
DD = -JJ/(2*yy*HH)
KK = cc*(2*yy*DD-QQ)/4
FF = yy*DD-KK+AA
CHI = -KK/pp-Rat(3)/2

# D-1 and chi are paid by the two entire original closed-face proofs.
# The numerator may vanish: Vstar is NEVER declared to be a unit.
VSTAR = (2*(DD-1)**3-(3*DD-2)*bb)/(3*(DD-1)*CHI**2)
CV = Rat(3)*(1-DD)*CHI**2/2
hh = DD-aa
ee = 2*xx*FF-xx*pp-(bb+vv)*DD-AA
kk = -4*AA*(FF-pp)-4*(xx*pp-AA)*DD+2*cc*ee
jj = ee-aa*vv-kk
MM = 2*FF-aa*xx-bb*DD-ee
ss = MM-aa*pp-bb*hh-jj
WW, ZG = jj-vv*hh, ss-2*pp*hh
ZZ = DD**2-DD+aa/2
Ho = pp*xx*cc+AA*(KK-pp/2)
Lo = cc*(2*pp-3*xx+2*FF)+2*AA*(1+xx-DD)
DELTA = pp*AA*Lo-(2*pp*xx-AA)*Ho

eqr(pp, xx-bb-vv)
eqr(AA, xx**2-bb/2-vv)
eqr(AA, xx*cc/2)
eqr(KK, (1-xx)*DD-FF+AA)
eqr(CHI, -Ho/(pp*AA))
eqr(DELTA, 0)
eqr(2*yy*HH*DD+JJ, 0)
eqr((DD-1)**3-(3*DD-2)*bb/2+CV*VSTAR, 0)

BASE_SUPPORT = xp*(1-xp)*(2*xp-1)*HH.n
SUPPORT_VALUES = [
    ("x", xx), ("1_minus_x", yy), ("c", cc), ("H", HH),
    ("D_minus_1", DD-1), ("chi", CHI)]
SUPPORT = UO
for label, value in SUPPORT_VALUES:
    assert value, ("zero purported physical unit", label)
    SUPPORT = SUPPORT*value.n
assert SUPPORT
PAID_CACHE = set()

def paid_den(denominator, support=None):
    denominator = poly(denominator)
    assert denominator
    support = SUPPORT if support is None else poly(support)
    key = (str(denominator), str(support))
    if key in PAID_CACHE:
        return
    left = denominator
    while int(left.degree()) > 0:
        tick()
        common = left.gcd(support)
        if int(common.degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.degree()) == 0, (
        "unpaid actual rational denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

# Actual denominator payment for the newly adjoined D-1/chi numerators
# uses only the previously paid x,y,c,H support, before the new numerators.
for label, value in SUPPORT_VALUES:
    paid_den(value.d, BASE_SUPPORT)
for value in [xx, yy, cc, AA, pp, vv, bb, aa, QQ, HH, JJ, DD, KK, FF,
              CHI, VSTAR, CV, hh, ee, kk, jj, MM, ss, WW, ZG, ZZ, Ho, Lo]:
    paid(value)


class Quad:
    """The entire free algebra QQ(x)[t]/(t^2-VSTAR), including VSTAR=0."""
    def __init__(self, a=0, b=None):
        if isinstance(a, Quad) and b is None:
            self.c = a.c
        else:
            self.c = (Rat(a), Rat() if b is None else Rat(b))

    def __bool__(self):
        return bool(self.c[0]) or bool(self.c[1])

    def __neg__(self):
        return Quad(-self.c[0], -self.c[1])

    def __add__(self, other):
        other = Quad(other)
        return Quad(self.c[0]+other.c[0], self.c[1]+other.c[1])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Quad(other))

    def __rsub__(self, other):
        return Quad(other)+(-self)

    def __mul__(self, other):
        other = Quad(other)
        return Quad(
            self.c[0]*other.c[0]+self.c[1]*other.c[1]*VSTAR,
            self.c[0]*other.c[1]+self.c[1]*other.c[0])

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Quad(other)
        assert not other.c[1] and other.c[0]
        return Quad(self.c[0]/other.c[0], self.c[1]/other.c[0])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result = Quad(1)
        for _ in range(power):
            result = result*self
        return result

    def __eq__(self, other):
        other = Quad(other)
        return self.c[0] == other.c[0] and self.c[1] == other.c[1]

def sumq(values):
    return sum(values, Quad())

def eqq(left, right):
    assert Quad(left) == Quad(right)
    STAT["physicalDefinitionReturns"] += 1

def qprofile(value):
    value = Quad(value)
    return {"constant": rprofile(value.c[0]), "tCoefficient": rprofile(value.c[1])}

tt = Quad(0, 1)
ww = Quad(0, CHI)
qq = Quad(0, pp*CHI+cc-2*AA)
rr = Quad(0, vv*CHI+2*AA)
ll = Quad(0, xx*CHI+cc)
eqq(tt*tt, Quad(VSTAR))
eqq(ww, tt*CHI)
eqq(qq, ww*pp+tt*(cc-2*AA))
eqq(rr, ww*vv+tt*(2*AA))
eqq(ll, ww*xx+tt*cc)

class Loc:
    """Full epsilon^3=0 times delta^2=0, with Quad coefficients."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            value = Quad(values[0])
            self.c = (value, Quad(), Quad(), value, Quad())
        elif len(values) == 5:
            self.c = tuple(Quad(value) for value in values)
        else:
            assert not values
            self.c = tuple(Quad() for _ in range(5))

    def __bool__(self):
        return any(bool(value) for value in self.c)

    def __neg__(self):
        return Loc(*[-value for value in self.c])

    def __add__(self, other):
        other = Loc(other)
        return Loc(*[self.c[i]+other.c[i] for i in range(5)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Loc(other))

    def __rsub__(self, other):
        return Loc(other)+(-self)

    def __mul__(self, other):
        other = Loc(other)
        result = [Quad() for _ in range(5)]
        for j in range(3):
            result[j] = sumq(self.c[i]*other.c[j-i] for i in range(j+1))
        result[3] = self.c[3]*other.c[3]
        result[4] = self.c[3]*other.c[4]+self.c[4]*other.c[3]
        return Loc(*result)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return Loc(*[value/scalar for value in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result = Loc(1)
        for _ in range(power):
            result = result*self
        return result

    def __eq__(self, other):
        other = Loc(other)
        return all(self.c[i] == other.c[i] for i in range(5))

def sumloc(values):
    return sum(values, Loc())

# None of the genuine odd jets q,r,w,ell is deleted.
T0 = Loc(0, 0, pp, 1, vv)
T1 = Loc(0, -2*pp, qq, ww, rr)
T2 = Loc(pp, qq, ss, hh, jj)
TB = Loc(1, ww, hh, 0, 0)
TB1 = Loc(vv, rr, jj, 0, kk)
ROWS = [T0, T1, T2, TB, TB1]

def tau(value):
    value = Loc(value)
    return value.c[0]*aa+value.c[2]+value.c[3]*bb+value.c[4]

def Dop(value):
    value = Loc(value)
    z0, z1, z2, y0, y1 = value.c
    return (
        T0*(z0*aa+z2)+T2*z0+T1*z1
        +TB*(y0*bb+y1)+TB1*y0)

d0 = Dop(Loc(1))
e0 = T0**2*aa+(T0*T2)*2+T1**2+TB**2*bb+(TB*TB1)*2
Eraw = e0-Dop(d0)*2-d0**2*2+d0*(4*FF)

def original_jet_sources(gamma):
    length = len(gamma)
    square = [
        sumloc(gamma[i]*gamma[j-i] for i in range(j+1))
        for j in range(length)]
    cube = [
        sumloc(gamma[i]*gamma[k]*gamma[j-i-k]
               for i in range(j+1) for k in range(j-i+1))
        for j in range(length)]
    tr = [tau(value) for value in gamma]
    dtr = [tau(d0*value) for value in gamma]
    high, low = [], []
    for j in range(length):
        pj = (
            tau(cube[j])/2
            -sumq(tr[i]*tau(square[j-i]) for i in range(j+1))*Quad(3)/2
            +sumq(tr[i]*tr[k]*tr[j-i-k]
                  for i in range(j+1) for k in range(j-i+1)))
        nj = (
            tau((d0-Loc(FF))*square[j])/2
            -sumq(tr[i]*dtr[j-i] for i in range(j+1))
            +sumq(tr[i]*tr[j-i] for i in range(j+1))*FF
            +sumq(tau(gamma[i]*Dop(gamma[j-i]))
                  for i in range(j+1))/4)
        high.append(pj)
        low.append(nj)
    return high, low

PA, NA = original_jet_sources([T0, T1, T2])
PB, NB = original_jet_sources([TB, TB1])
LABELS = [
    "P0", "P1", "P2", "P_at_B", "P_B_first",
    "N0", "N1", "N2", "N_at_B", "N_B_first",
    "E0", "E1", "E2", "E_at_B", "E_B_first"]
RAW_QUAD = PA+PB+NA+NB+list(Eraw.c)
assert len(RAW_QUAD) == len(LABELS) == 15
for row in ROWS:
    for entry in row.c:
        for coefficient in entry.c:
            paid(coefficient)
for source in RAW_QUAD:
    for coefficient in source.c:
        paid(coefficient)
assert d0 == Loc(xx, ll, MM, DD, ee)
eqq(tau(d0), Quad(2*FF))

emit("ALL_FIFTEEN_ACTUAL_FREE_QUADRATIC_ORIGINAL_VALUES_FORMED",
     sourceCount=15, sourceOrder=LABELS,
     exactPhysicalAlgebra="epsilon^3=0 TIMES delta^2=0",
     exactCoefficientAlgebra="QQ(x)[t]/(t^2-Vstar(x))",
     sourceProfiles=[
         {"index": i, "label": LABELS[i], **qprofile(RAW_QUAD[i])}
         for i in range(15)],
     Vstar=rprofile(VSTAR), actualPBLeadingCoefficient=rprofile(CV),
     noChosenRootOrTInverse=True,
     allTrueOddJetsAndT1SquareRetained=True,
     statistics=dict(STAT))

RAW = []
for index, value in enumerate(RAW_QUAD):
    eqr(value.c[1], 0)
    STAT["originalOddCoefficientReturns"] += 1
    RAW.append(value.c[0])

ZERO_RECOVERY_INDICES = [0, 1, 2, 3, 5, 6, 10, 11]
ACTIVE_INDICES = [4, 7, 8, 9, 12, 13, 14]
assert len(ZERO_RECOVERY_INDICES) == 8 and len(ACTIVE_INDICES) == 7
assert sorted(ZERO_RECOVERY_INDICES+ACTIVE_INDICES) == list(range(15))
for index in ZERO_RECOVERY_INDICES:
    eqr(RAW[index], 0)
    STAT["restoredZeroReturns"] += 1
NUM = [value.n for value in RAW]
DEN = [value.d for value in RAW]
for i in range(15):
    paid_den(DEN[i])
    eqr(RAW[i]*DEN[i], Rat(NUM[i]))
MAX_SOURCE_DEGREE = max(int(NUM[i].degree()) for i in ACTIVE_INDICES)

emit("ALL_FIFTEEN_T_ODD_COEFFICIENTS_EIGHT_ZERO_ROWS_AND_SEVEN_TRUE_X_SOURCES_RETURNED",
     sourceCount=15, oddCoefficientReturnCount=15,
     recoveredZeroIndices=ZERO_RECOVERY_INDICES,
     activeOrder=ACTIVE_INDICES, activeCount=7,
     literalPaidSupport=profile(SUPPORT),
     supportFactorProfiles=[
         {"label": label, **rprofile(value)}
         for label, value in SUPPORT_VALUES],
     actualDenominatorSupportOnlyPaidSixFactors=True,
     maxActiveNumeratorDegree=MAX_SOURCE_DEGREE,
     sourceProfiles=[
         {"index": i, "label": LABELS[i],
          "actualNumerator": profile(NUM[i]),
          "actualDenominator": profile(DEN[i])}
         for i in range(15)],
     noExtraSourceOrHead=True,
     noNeedForTZeroClosure=True, statistics=dict(STAT))

def labelled_sum(tags):
    assert len(tags) == 15
    return sum((tags[i]*NUM[i] for i in range(15)), UZ)

def egcd(a0, b0):
    old_r, current_r = a0, b0
    old_s, current_s = UO, UZ
    old_t, current_t = UZ, UO
    while current_r:
        tick()
        quotient, remainder = divmod(old_r, current_r)
        assert quotient*current_r+remainder == old_r
        old_r, current_r = current_r, remainder
        old_s, current_s = current_s, old_s-quotient*current_s
        old_t, current_t = current_t, old_t-quotient*current_t
        STAT["ordinaryPolynomialDivisions"] += 1
    assert old_r
    inverse = fmpq(1)/old_r[int(old_r.degree())]
    old_r, old_s, old_t = old_r*inverse, old_s*inverse, old_t*inverse
    assert old_s*a0+old_t*b0 == old_r
    return old_r, old_s, old_t

GCD, GCD_TAGS = UZ, [UZ]*15
for scan_position, original_index in enumerate(ACTIVE_INDICES):
    tick()
    current = NUM[original_index]
    if not current:
        pass
    elif not GCD:
        inverse = fmpq(1)/current[int(current.degree())]
        GCD = current*inverse
        GCD_TAGS[original_index] = fmpq_poly([inverse])
    elif int(GCD.degree()) == 0:
        assert GCD == UO
        quotient, remainder = divmod(current, GCD)
        assert quotient*GCD+remainder == current and not remainder
        STAT["ordinaryPolynomialDivisions"] += 1
    else:
        next_gcd, left_multiplier, right_multiplier = egcd(GCD, current)
        GCD_TAGS = [left_multiplier*value for value in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = next_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_SEVEN_TRUE_SINGLE_X_GCD_ALL_FIFTEEN_TAGS_RETURNED",
         scanPosition=scan_position, originalIndex=original_index,
         currentSource=profile(current), wholeGcd=profile(GCD),
         completeMultiplierProfiles=[profile(value) for value in GCD_TAGS],
         allFifteenOriginalLabelsRetained=True,
         noFactorizationOrSelectedX=True, statistics=dict(STAT))

assert STAT["originalSourceScans"] == 7
if not GCD:
    emit("FINAL_UNRESOLVED_V_EQUALS_P_DELTA_ZERO_ALL_SEVEN_SINGLE_X_SOURCES_ZERO",
         sourceCount=15, activeCount=7, activeOrder=ACTIVE_INDICES,
         entireXAndFreeQuadraticFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

TARGET_POWER = int(GCD.degree())
assert 0 <= TARGET_POWER <= MAX_SOURCE_DEGREE
TARGET = SUPPORT**TARGET_POWER
TARGET_QUOTIENT, TARGET_REMAINDER = divmod(TARGET, GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
STAT["ordinaryPolynomialDivisions"] += 1
emit("ONE_FIXED_PAID_SUPPORT_TO_WHOLE_GCD_DEGREE_TARGET_DIVISION_RETURNED",
     wholeGcd=profile(GCD), literalSupport=profile(SUPPORT),
     fixedExponent=TARGET_POWER, actualTarget=profile(TARGET),
     quotient=profile(TARGET_QUOTIENT), remainder=profile(TARGET_REMAINDER),
     noAlternativeExponentHeadOrSource=True, statistics=dict(STAT))
if TARGET_REMAINDER:
    emit("FINAL_UNRESOLVED_V_EQUALS_P_DELTA_ZERO_FIXED_SUPPORT_TARGET",
         sourceCount=15, activeOrder=ACTIVE_INDICES,
         necessaryWholeGcd=profile(GCD),
         completeGcdMultiplierProfiles=[profile(value) for value in GCD_TAGS],
         fixedExponent=TARGET_POWER,
         actualRemainder=profile(TARGET_REMAINDER),
         allUnknownXFibresRetained=True, noExtraFactorOrPowerSearch=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

ORDINARY = [TARGET_QUOTIENT*value for value in GCD_TAGS]
assert labelled_sum(ORDINARY) == TARGET
STAT["fixedTargetReturns"] += 1
RAW_ORDINARY = [ORDINARY[i]*DEN[i] for i in range(15)]
for i in range(15):
    eqr(RAW[i]*DEN[i], Rat(NUM[i]))
eqr(sumr(Rat(RAW_ORDINARY[i])*RAW[i] for i in range(15)), Rat(TARGET))
eqq(sumq(Quad(RAW_ORDINARY[i])*RAW_QUAD[i] for i in range(15)), Quad(TARGET))
STAT["originalRawReturns"] += 1

source_profiles = [{
    "index": i, "label": LABELS[i],
    "actualOriginalNumerator": profile(NUM[i]),
    "actualOriginalDenominator": profile(DEN[i]),
    "ordinaryNumeratorMultiplier": profile(ORDINARY[i]),
    "ordinaryRawMultiplier": profile(RAW_ORDINARY[i]),
    "nonzero": bool(ORDINARY[i]),
} for i in range(15)]
certificate = {
    "sourceCount": 15, "activeOrder": ACTIVE_INDICES,
    "recoveredZeroIndices": ZERO_RECOVERY_INDICES,
    "allOddTCoefficientsReturnedZero": True,
    "Vstar": rprofile(VSTAR),
    "actualPBLeadingCoefficient": rprofile(CV),
    "wholeGcd": profile(GCD), "literalPaidSupport": profile(SUPPORT),
    "fixedExponent": TARGET_POWER, "literalOrdinaryTarget": profile(TARGET),
    "sourceProfiles": source_profiles,
    "exactIdentity": "sum Li*NUMi=Sx^degree(gcd)",
    "exactRawIdentity": "sum (Li*DENi)*RAWi=Sx^degree(gcd)",
    "exactFreeQuadraticIdentity": "same identity in QQ(x)[t]/(t^2-Vstar)",
    "modelRestoration": "original P2/Delta and PB/w recovery errors retained",
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_DEN_AND_FREE_QUADRATIC_ORDINARY_TARGET_RETURNED",
     certificate=certificate, certificateSha256=certificate_sha,
     exactOriginalPBRestoration=(
         "V-Vstar=(PB-(3/2)(1-D)(w-chi*t)(w+chi*t))/CV"),
     noVOrTUnitAssumed=True, statistics=dict(STAT))
emit("FINAL_ENTIRE_V_EQUALS_P_DELTA_ZERO_ORIGINAL_ORDINARY_UNIT",
     exactFace="v=p AND Delta=0 in the original all-unit rank-five 3+2 graph",
     sourceCount=15, activeSourceCount=7, activeOrder=ACTIVE_INDICES,
     literalSupport=profile(SUPPORT), fixedExponent=TARGET_POWER,
     actualOrdinaryTarget=profile(TARGET),
     certificateSha256=certificate_sha,
     allActualDenominatorsAndFifteenTagsReturned=True,
     originalP2DeltaPBAndOddRecoveryErrorsRetained=True,
     originalFreeRhoExtensionAndPaidScaleDescentRetained=True,
     tAndVZeroFibresIncluded=True, generalThreePlusTwoStillOpen=True,
     ordinaryISPStillOpen=True, noSelectedRootsOrUnpaidHeads=True,
     statistics=dict(STAT))
