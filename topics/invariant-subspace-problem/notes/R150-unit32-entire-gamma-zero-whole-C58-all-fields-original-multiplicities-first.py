#!/usr/bin/env python3
"""NEW FIRST: all whole QQ fields and original multiplicities of C58.

The complete, byte-identical mathematical body of the successful 4031
Gamma-zero first source is embedded below as necessary input generation.
Its printed local descriptions refer to that input phase, not a second
invocation. No old file, entry point, stored coefficients, chosen root,
factor subset, or pre-execution is used. The one absolute 120 second
clock and 1 GiB address-space limit begin before all imports/definitions.

After that input, perform one full QQ factorization of its exact C58.
For every factor, first return all fifteen actual numerator/denominator
reductions and the literal support reduction, with all 31 ordinary
modulus cofactors. Then scan all eight original sources in the fixed
order. For nonzero support and nonzero gcd, attempt exactly S^degree(gcd).
Retain every unsupported factor with its entire original multiplicity.
A support-zero factor has its direct ordinary S=f*(S/f) certificate.

Every successful field base is expanded and returned against all fifteen
NUM and actual DEN/RAW/Quad sources. Original multiplicities and the full
closed product use explicit finite polynomial DAGs of integer difference
of powers and products. Finally substitute the successful C58 identity.
Only profiles and the complete finite DAG metadata are printed.
"""
# BEGIN BYTE-IDENTICAL SUCCESSFUL 4031 MATHEMATICAL INPUT BODY.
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
     face="ORIGINAL_RANK_FIVE_ALL_UNIT_THREE_PLUS_TWO_GAMMA_ZERO",
     exactDeltaSource="published original Delta*t source plus entire t-zero closure",
     newGoal="FULL_FIFTEEN_FREE_QUADRATIC_VALUES_FIXED_EIGHT_QQX_K_ORDINARY_COVER",
     mathematicalInvocation=1, originalSourceCount=15,
     activeSourceCount=8, baseParameter="x", polynomialParameter="K",
     exactQuadraticAlgebra="QQ(x)[K,t]/(t^2-VGamma(x,K))",
     target="literal S^degree(whole fixed eight-source gcd in QQ(x)[K])",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint",
     noPreExecutionOrPilot=True, coefficientOutput=False,
     noChosenSquareRoot=True, noOldMathematicalEntryInvoked=True)

from flint import fmpq, fmpq_poly

UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactPolynomialProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "originalOddCoefficientReturns": 0,
    "restoredZeroReturns": 0, "originalSourceScans": 0,
    "labelledGcdReturns": 0, "ordinaryPolynomialDivisions": 0,
    "fixedTargetReturns": 0, "originalRawReturns": 0,
    "actualPureXClearingReturns": 0, "ordinaryNumeratorReturns": 0,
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

# BEGIN BYTE-IDENTICAL Rat CLASS FROM THE SUCCESSFUL 4019 SOURCE.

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


# END BYTE-IDENTICAL Rat CLASS.

class KP:
    """Polynomials in K over exact QQ(x); physical division is scalar only."""
    def __init__(self, value=0):
        if isinstance(value, KP):
            self.c = value.c
            return
        entries = list(value) if isinstance(value, (list, tuple)) else [value]
        entries = [Rat(entry) for entry in entries]
        while entries and not entries[-1]:
            entries.pop()
        self.c = tuple(entries)

    def __bool__(self):
        return bool(self.c)

    def degree(self):
        return len(self.c)-1

    def __getitem__(self, index):
        return self.c[index] if 0 <= index < len(self.c) else Rat()

    def __neg__(self):
        return KP([-entry for entry in self.c])

    def __add__(self, other):
        other = KP(other)
        return KP([self[i]+other[i]
                   for i in range(max(len(self.c), len(other.c)))])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-KP(other))

    def __rsub__(self, other):
        return KP(other)+(-self)

    def __mul__(self, other):
        other = KP(other)
        if not self or not other:
            return KP()
        result = [Rat() for _ in range(len(self.c)+len(other.c)-1)]
        for i, left in enumerate(self.c):
            for j, right in enumerate(other.c):
                tick()
                result[i+j] = result[i+j]+left*right
        return KP(result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = KP(other)
        assert other and other.degree() == 0, (
            "physical construction must not invert a K polynomial")
        return KP([entry/other[0] for entry in self.c])

    def __rtruediv__(self, other):
        return KP(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = KP(1), self
        while power:
            tick()
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        other = KP(other)
        return len(self.c) == len(other.c) and all(
            self.c[i] == other.c[i] for i in range(len(self.c)))

def sumk(values):
    return sum(values, KP())

def eqk(left, right):
    assert KP(left) == KP(right)
    STAT["physicalDefinitionReturns"] += 1

def lcm_x(left, right):
    left, right = poly(left), poly(right)
    assert left and right
    return exact(left, left.gcd(right))*right

def ordinary_fraction(value):
    """Actual canonical NUM(x,K)/DEN(x), never a K denominator."""
    value = KP(value)
    if not value:
        return KP(), UO
    denominator = UO
    for coefficient in value.c:
        denominator = lcm_x(denominator, coefficient.d)
    entries = [
        coefficient.n*exact(denominator, coefficient.d)
        for coefficient in value.c]
    common = denominator
    for entry in entries:
        common = common.gcd(entry)
    denominator = exact(denominator, common)
    entries = [exact(entry, common) for entry in entries]
    numerator = KP([Rat(entry) for entry in entries])
    assert numerator == value*KP(denominator)
    assert all(entry.d == UO for entry in numerator.c)
    STAT["ordinaryNumeratorReturns"] += 1
    return numerator, denominator

def ordinary_profile(value):
    value = KP(value)
    assert all(entry.d == UO for entry in value.c)
    data = []
    xdegree = -1
    for j, coefficient in enumerate(value.c):
        for i in range(int(coefficient.n.degree())+1):
            if coefficient.n[i]:
                data.append([[i, j], str(coefficient.n[i])])
                xdegree = max(xdegree, i)
    encoded = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": [xdegree, value.degree()], "terms": len(data),
            "sha256": hashlib.sha256(encoded).hexdigest()}

def kprofile(value):
    numerator, denominator = ordinary_fraction(value)
    return {"numerator": ordinary_profile(numerator),
            "denominator": profile(denominator)}

def pure_x(value):
    value = KP(value)
    assert value.degree() <= 0
    return value[0]

# Exact entire Gamma=0 recovery. K is the free even parameter.
xx = KP(Rat(xp))
cc, gg = 2*xx-1, 3*xx-1
RR2 = 24*xx**2-29*xx+9
NN3 = 108*xx**3-192*xx**2+106*xx-17
yy = 1-xx
pp = xx/9
AA = 2*xx*gg/9
vv = 2*xx*(3*xx-2)/9
bb = 2*xx*(2-xx)/3
aa = 1-bb
DD = xx*NN3/(2*gg*RR2)
KK = KP([0, 1])
FF = yy*DD-KK+AA
hh = DD-aa
ee = 2*xx*FF-xx*pp-(bb+vv)*DD-AA
kk = -4*AA*(FF-pp)-4*(xx*pp-AA)*DD+2*cc*ee
jj = ee-aa*vv-kk
MM = 2*FF-aa*xx-bb*DD-ee
ss = MM-aa*pp-bb*hh-jj
WW, ZG = jj-vv*hh, ss-2*pp*hh
Ho = pp*xx*cc+AA*(KK-pp/2)
Lo = cc*(2*pp-3*xx+2*FF)+2*AA*(1+xx-DD)
DELTA = pp*AA*Lo-(2*pp*xx-AA)*Ho
GAMMA = 2*pp*gg-AA
CHI = (8-15*xx)/(2*gg)-9*KK/xx
CV = cc*(vv-pp)
EVEN_P2 = AA*ZG+(AA-cc/2)*WW+pp*AA*DD-3*xx*pp**2
VSTAR = -EVEN_P2/CV

eqk(pp, xx-bb-vv)
eqk(AA, xx**2-bb/2-vv)
eqk(pp-xx*cc**2+2*(3*xx-2)*AA, 0)
eqk(GAMMA, 0)
eqk(KK, (1-xx)*DD-FF+AA)
eqk(CHI, -Ho/(pp*AA))
eqk(DELTA, 0)
eqk(2*gg*RR2*DD-xx*NN3, 0)
eqk(EVEN_P2+CV*VSTAR, 0)
assert VSTAR.degree() <= 1

X_SUPPORT_VALUES = [
    ("x", xx), ("c", cc), ("three_x_minus_one", gg),
    ("R2", RR2), ("six_x_minus_five", 6*xx-5)]
X_SUPPORT = UO
for label, value in X_SUPPORT_VALUES:
    actual = pure_x(value)
    assert actual, ("zero purported physical x unit", label)
    assert actual.d == UO
    X_SUPPORT = X_SUPPORT*actual.n
assert X_SUPPORT
PAID_CACHE = set()

def paid_den(denominator):
    denominator = poly(denominator)
    assert denominator
    key = str(denominator)
    if key in PAID_CACHE:
        return
    left = denominator
    while int(left.degree()) > 0:
        tick()
        common = left.gcd(X_SUPPORT)
        if int(common.degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.degree()) == 0, (
        "unpaid actual physical denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = KP(value)
    for coefficient in value.c:
        paid_den(coefficient.d)
    return value

for value in [
    xx, cc, gg, RR2, NN3, yy, pp, AA, vv, bb, aa, DD, KK, FF,
    hh, ee, kk, jj, MM, ss, WW, ZG, Ho, Lo, CHI, CV, VSTAR]:
    paid(value)

V_NUM, V_DEN = ordinary_fraction(VSTAR)
paid_den(V_DEN)
assert V_NUM
# The literal numerator is paid only by t^2=VSTAR plus the published t unit.
# It is not inverted in the following free quadratic physical formation.
SUPPORT = KP(X_SUPPORT)*V_NUM
assert SUPPORT
assert all(coefficient.d == UO for coefficient in SUPPORT.c)

class Quad:
    """Entire free QQ(x)[K,t]/(t^2-VSTAR), with both basis coefficients."""
    def __init__(self, a=0, b=None):
        if isinstance(a, Quad) and b is None:
            self.c = a.c
        else:
            self.c = (KP(a), KP() if b is None else KP(b))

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
        assert not other.c[1] and other.c[0].degree() == 0 and other.c[0]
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
    return {"constant": kprofile(value.c[0]),
            "tCoefficient": kprofile(value.c[1])}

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

# BEGIN BYTE-IDENTICAL Loc AND ORIGINAL PHYSICAL SOURCE BLOCK FROM 4019.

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


# END BYTE-IDENTICAL Loc AND ORIGINAL PHYSICAL SOURCE BLOCK.

emit("ALL_FIFTEEN_ACTUAL_FREE_QUADRATIC_ORIGINAL_VALUES_FORMED",
     sourceCount=15, sourceOrder=LABELS,
     exactPhysicalAlgebra="epsilon^3=0 TIMES delta^2=0",
     exactCoefficientAlgebra="QQ(x)[K,t]/(t^2-VGamma(x,K))",
     sourceProfiles=[
         {"index": i, "label": LABELS[i], **qprofile(RAW_QUAD[i])}
         for i in range(15)],
     VGamma=kprofile(VSTAR), actualP2OverThreeLeadingCoefficient=kprofile(CV),
     noChosenRootOrTInverseInPhysicalFormation=True,
     allTrueOddJetsAndT1SquareRetained=True,
     statistics=dict(STAT))

RAW = []
for index, value in enumerate(RAW_QUAD):
    eqk(value.c[1], 0)
    STAT["originalOddCoefficientReturns"] += 1
    RAW.append(value.c[0])

ZERO_RECOVERY_INDICES = [0, 1, 2, 5, 6, 10, 11]
ACTIVE_INDICES = [3, 4, 7, 8, 9, 12, 13, 14]
assert len(ZERO_RECOVERY_INDICES) == 7 and len(ACTIVE_INDICES) == 8
assert sorted(ZERO_RECOVERY_INDICES+ACTIVE_INDICES) == list(range(15))
for index in ZERO_RECOVERY_INDICES:
    eqk(RAW[index], 0)
    STAT["restoredZeroReturns"] += 1
NUM, DEN = [], []
for i in range(15):
    numerator, denominator = ordinary_fraction(RAW[i])
    paid_den(denominator)
    assert numerator == RAW[i]*KP(denominator)
    assert all(coefficient.d == UO for coefficient in numerator.c)
    NUM.append(numerator)
    DEN.append(denominator)
MAX_SOURCE_DEGREE = max(NUM[i].degree() for i in ACTIVE_INDICES)
assert MAX_SOURCE_DEGREE <= 4
assert all(NUM[i].degree() <= 3 for i in [12, 13, 14])

emit("ALL_FIFTEEN_ODD_ZERO_SEVEN_RECOVERY_ROWS_EIGHT_TRUE_K_SOURCES_RETURNED",
     sourceCount=15, oddCoefficientReturnCount=15,
     recoveredZeroIndices=ZERO_RECOVERY_INDICES,
     activeOrder=ACTIVE_INDICES, activeCount=8,
     literalPaidSupport=ordinary_profile(SUPPORT),
     actualVNumerator=ordinary_profile(V_NUM),
     actualVDenominator=profile(V_DEN),
     pureXPaidSupport=profile(X_SUPPORT),
     supportFactorProfiles=[
         {"label": label, **kprofile(value)}
         for label, value in X_SUPPORT_VALUES],
     physicalDenominatorSupportOnlyPaidFiveXFactors=True,
     VNumeratorPaidOnlyByOriginalTUnitAndP2Restoration=True,
     maxActiveKDegree=MAX_SOURCE_DEGREE,
     sourceProfiles=[
         {"index": i, "label": LABELS[i],
          "actualNumerator": ordinary_profile(NUM[i]),
          "actualDenominator": profile(DEN[i])}
         for i in range(15)],
     noExtraSourceOrHead=True, statistics=dict(STAT))

def labelled_sum(tags):
    assert len(tags) == 15
    return sumk(tags[i]*NUM[i] for i in range(15))

def kdivrem(dividend, divisor):
    dividend, divisor = KP(dividend), KP(divisor)
    assert divisor
    remainder, quotient = dividend, KP()
    while remainder and remainder.degree() >= divisor.degree():
        tick()
        shift = remainder.degree()-divisor.degree()
        factor = remainder[remainder.degree()]/divisor[divisor.degree()]
        term = KP([Rat() for _ in range(shift)]+[factor])
        quotient = quotient+term
        remainder = remainder-term*divisor
    assert quotient*divisor+remainder == dividend
    STAT["ordinaryPolynomialDivisions"] += 1
    return quotient, remainder

def egcd_k(left, right):
    old_r, current_r = KP(left), KP(right)
    old_s, current_s = KP(1), KP()
    old_t, current_t = KP(), KP(1)
    while current_r:
        quotient, remainder = kdivrem(old_r, current_r)
        old_r, current_r = current_r, remainder
        old_s, current_s = current_s, old_s-quotient*current_s
        old_t, current_t = current_t, old_t-quotient*current_t
    assert old_r
    leading = old_r[old_r.degree()]
    old_r, old_s, old_t = old_r/leading, old_s/leading, old_t/leading
    assert old_s*KP(left)+old_t*KP(right) == old_r
    return old_r, old_s, old_t

GCD, GCD_TAGS = KP(), [KP() for _ in range(15)]
for scan_position, original_index in enumerate(ACTIVE_INDICES):
    tick()
    current = NUM[original_index]
    if not current:
        pass
    elif not GCD:
        leading = current[current.degree()]
        GCD = current/leading
        GCD_TAGS[original_index] = KP(Rat(1)/leading)
    elif GCD.degree() == 0:
        assert GCD == KP(1)
        quotient, remainder = kdivrem(current, GCD)
        assert not remainder
    else:
        next_gcd, left_multiplier, right_multiplier = egcd_k(GCD, current)
        GCD_TAGS = [left_multiplier*value for value in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = next_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_EIGHT_QQX_K_GCD_ALL_FIFTEEN_ORIGINAL_TAGS_RETURNED",
         scanPosition=scan_position, originalIndex=original_index,
         currentSource=ordinary_profile(current), wholeGcd=kprofile(GCD),
         completeMultiplierProfiles=[kprofile(value) for value in GCD_TAGS],
         allFifteenOriginalLabelsRetained=True,
         noFactorizationOrSelectedXOrK=True, statistics=dict(STAT))

assert STAT["originalSourceScans"] == 8
if not GCD:
    emit("FINAL_UNRESOLVED_GAMMA_ZERO_ALL_EIGHT_SOURCES_ZERO",
         sourceCount=15, activeCount=8, activeOrder=ACTIVE_INDICES,
         entireXKAndFreeQuadraticFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

TARGET_POWER = GCD.degree()
assert 0 <= TARGET_POWER <= MAX_SOURCE_DEGREE
TARGET = SUPPORT**TARGET_POWER
TARGET_QUOTIENT, TARGET_REMAINDER = kdivrem(TARGET, GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
emit("ONE_FIXED_LITERAL_PAID_SUPPORT_TO_GCD_DEGREE_TARGET_RETURNED",
     wholeGcd=kprofile(GCD), literalSupport=ordinary_profile(SUPPORT),
     fixedExponent=TARGET_POWER, actualTarget=ordinary_profile(TARGET),
     quotient=kprofile(TARGET_QUOTIENT), remainder=kprofile(TARGET_REMAINDER),
     noAlternativeExponentHeadOrSource=True, statistics=dict(STAT))
if TARGET_REMAINDER:
    emit("FINAL_UNRESOLVED_GAMMA_ZERO_FIXED_SUPPORT_TARGET",
         sourceCount=15, activeOrder=ACTIVE_INDICES,
         necessaryWholeGcd=kprofile(GCD),
         completeGcdMultiplierProfiles=[kprofile(value) for value in GCD_TAGS],
         fixedExponent=TARGET_POWER,
         actualRemainder=kprofile(TARGET_REMAINDER),
         allUnknownXKZeroFibresRetained=True,
         noExtraFactorOrPowerSearch=True, noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

RATIONAL_ORDINARY = [TARGET_QUOTIENT*value for value in GCD_TAGS]
assert labelled_sum(RATIONAL_ORDINARY) == TARGET
STAT["fixedTargetReturns"] += 1

# The real QQ(x) denominator is not declared paid or discarded.
# Its complete polynomial factor survives the final ordinary identity.
DCLEAR = UO
for value in RATIONAL_ORDINARY:
    for coefficient in value.c:
        DCLEAR = lcm_x(DCLEAR, coefficient.d)
assert DCLEAR
ORDINARY = [KP(DCLEAR)*value for value in RATIONAL_ORDINARY]
assert all(coefficient.d == UO
           for value in ORDINARY for coefficient in value.c)
LITERAL_TARGET = KP(DCLEAR)*TARGET
assert labelled_sum(ORDINARY) == LITERAL_TARGET
STAT["actualPureXClearingReturns"] += 1

RAW_ORDINARY = [ORDINARY[i]*KP(DEN[i]) for i in range(15)]
for i in range(15):
    assert RAW[i]*KP(DEN[i]) == NUM[i]
assert sumk(RAW_ORDINARY[i]*RAW[i] for i in range(15)) == LITERAL_TARGET
eqq(sumq(Quad(RAW_ORDINARY[i])*RAW_QUAD[i] for i in range(15)),
    Quad(LITERAL_TARGET))
STAT["originalRawReturns"] += 1

source_profiles = [{
    "index": i, "label": LABELS[i],
    "actualOriginalNumerator": ordinary_profile(NUM[i]),
    "actualOriginalDenominator": profile(DEN[i]),
    "ordinaryNumeratorMultiplier": ordinary_profile(ORDINARY[i]),
    "ordinaryRawMultiplier": ordinary_profile(RAW_ORDINARY[i]),
    "nonzero": bool(ORDINARY[i]),
} for i in range(15)]

COVER, KPAID = DCLEAR, UO
REMOVED_STEPS = []
while int(COVER.degree()) > 0:
    tick()
    common = COVER.gcd(X_SUPPORT)
    if int(common.degree()) <= 0:
        break
    old_cover = COVER
    COVER = exact(COVER, common)
    KPAID = KPAID*common
    assert old_cover == common*COVER
    REMOVED_STEPS.append(profile(common))
assert KPAID*COVER == DCLEAR
paid_den(KPAID)

certificate = {
    "sourceCount": 15, "activeOrder": ACTIVE_INDICES,
    "recoveredZeroIndices": ZERO_RECOVERY_INDICES,
    "allOddTCoefficientsReturnedZero": True,
    "VGamma": kprofile(VSTAR),
    "actualP2OverThreeLeadingCoefficient": kprofile(CV),
    "wholeGcd": kprofile(GCD),
    "literalPaidSupport": ordinary_profile(SUPPORT),
    "pureXPaidSupport": profile(X_SUPPORT),
    "fixedExponent": TARGET_POWER,
    "actualClearingPolynomial": profile(DCLEAR),
    "removedOnlyPaidPureXFactor": profile(KPAID),
    "necessaryPureXCover": profile(COVER),
    "literalOrdinaryTarget": ordinary_profile(LITERAL_TARGET),
    "sourceProfiles": source_profiles,
    "exactIdentity": "sum Li*NUMi=DCLEAR(x)*S(x,K)^degree(gcd_K)",
    "exactRawIdentity": "sum (Li*DENi)*RAWi=same literal target",
    "exactFreeQuadraticIdentity": "same identity in QQ(x)[K,t]/(t^2-VGamma)",
    "clearingFactorIdentity": "DCLEAR=KPAID*COVER; only five paid x factors removed",
    "modelRestoration": "full original f/Gamma/Delta/odd/even/P2 errors retained",
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_DEN_PURE_X_CLEARING_AND_QUADRATIC_RAW_RETURNED",
     certificate=certificate, certificateSha256=certificate_sha,
     paidPureXRemovalSteps=REMOVED_STEPS,
     fullUnknownPureXFactorRetained=True,
     physicalDenominatorsPaidBeforeQQXGcd=True,
     noChiDMinusOneUnknownKHeadInvertedInPhysicalModel=True,
     statistics=dict(STAT))

if int(COVER.degree()) == 0:
    assert COVER
    emit("FINAL_ENTIRE_GAMMA_ZERO_ORIGINAL_ORDINARY_UNIT",
         exactFace="Gamma=0 in the original all-unit rank-five 3+2 graph",
         sourceCount=15, activeSourceCount=8, activeOrder=ACTIVE_INDICES,
         literalSupport=ordinary_profile(SUPPORT), fixedExponent=TARGET_POWER,
         actualClearingPolynomial=profile(DCLEAR),
         removedPaidFactor=profile(KPAID), constantCover=profile(COVER),
         actualOrdinaryTarget=ordinary_profile(LITERAL_TARGET),
         certificateSha256=certificate_sha,
         allActualDenominatorsAndFifteenTagsReturned=True,
         allOriginalRecoveryErrorsAndFreeRhoDescentRetained=True,
         originalTUnitUsedOnlyToPayActualVGammaNumerator=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         noSelectedRootsOrUnpaidHeads=True, statistics=dict(STAT))
else:
    emit("FINAL_NEW_GAMMA_ZERO_NECESSARY_PURE_X_ORDINARY_COVER",
         exactFace="Gamma=0 in the original all-unit rank-five 3+2 graph",
         sourceCount=15, activeSourceCount=8, activeOrder=ACTIVE_INDICES,
         literalSupport=ordinary_profile(SUPPORT), fixedExponent=TARGET_POWER,
         actualClearingPolynomial=profile(DCLEAR),
         removedOnlyPaidFactor=profile(KPAID),
         necessaryWholePureXCover=profile(COVER),
         actualOrdinaryTarget=ordinary_profile(LITERAL_TARGET),
         certificateSha256=certificate_sha,
         allUnknownXFibresAndMultiplicitiesRetained=True,
         noFactorizationOrFieldEvaluation=True,
         allActualDenominatorsAndFifteenTagsReturned=True,
         allOriginalRecoveryErrorsAndFreeRhoDescentRetained=True,
         generalGammaZeroNotDeclaredEmpty=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))

# END BYTE-IDENTICAL SUCCESSFUL 4031 MATHEMATICAL INPUT BODY.
# BEGIN NEW WHOLE-C58 TARGET. This is within the same absolute budget.
tick()
assert int(COVER.degree()) == 58
assert profile(COVER)["sha256"] == \
    "70dfc1579799c44eb90699cecc618906dd933398e5701d522048efdb53f5e1ee"
assert TARGET_POWER == 0
C58 = COVER
OLD_UNIT = KPAID
OLD_EXPONENT = TARGET_POWER
OLD_TAGS = list(ORDINARY)
OLD_LITERAL = LITERAL_TARGET
OLD_CERTIFICATE_SHA256 = certificate_sha
assert KP(OLD_UNIT*C58)*(SUPPORT**OLD_EXPONENT) == OLD_LITERAL
assert labelled_sum(OLD_TAGS) == OLD_LITERAL
paid_den(OLD_UNIT)
assert ACTIVE_INDICES == [3, 4, 7, 8, 9, 12, 13, 14]
assert len(NUM) == len(DEN) == len(RAW) == len(RAW_QUAD) == 15

STAT.update(
    fullQQFactorBackProducts=0, fieldXDivisions=0, fieldXInverses=0,
    fieldKDivisions=0, fieldLabelledGcdReturns=0, wholeFieldInputReturns=0,
    inputModulusCofactorReturns=0, fieldOriginalScans=0,
    fieldFixedTargetAttempts=0, fieldExpandedBaseReturns=0,
    fieldActualDenominatorReturns=0, fieldQuadRawReturns=0,
    fieldOriginalMultiplicityReturns=0, wholeProductDAGReturns=0)

emit("NEW_WHOLE_C58_FIRST_INPUT_READY",
     newGoal="ALL_C58_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_FULL_FIFTEEN_ORDINARY_RETURN",
     newMathematicalInvocation=1, inputCover=profile(C58),
     successfulInputCertificateSha256=OLD_CERTIFICATE_SHA256,
     oldActualPaidUnit=profile(OLD_UNIT), oldSupportExponent=OLD_EXPONENT,
     allFifteenOriginalLabels=LABELS, fixedEightOrder=ACTIVE_INDICES,
     literalPaidSupport=ordinary_profile(SUPPORT),
     actualVGammaNumerator=ordinary_profile(V_NUM),
     sameAbsoluteBudgetFromFirstImport=True,
     successfulNecessaryPrefixIsInputOnly=True,
     separateOldEntryInvoked=False, preFactorizationOrPilot=False,
     allUnknownXKAndFreeQuadraticFibresRetained=True,
     statistics=dict(STAT))

# The one complete QQ factorization; no root or embedding is chosen.
factor_content, factor_pairs = C58.factor(monic=True)
assert factor_content
FACTORS = [(factor, int(multiplicity))
           for factor, multiplicity in factor_pairs]
FACTORS.sort(key=lambda item: (
    int(item[0].degree()),
    tuple(str(item[0][i]) for i in range(int(item[0].degree())+1))))
factor_product = poly(factor_content)
for factor, multiplicity in FACTORS:
    tick()
    assert int(factor.degree()) >= 1 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_product = factor_product*(factor**multiplicity)
assert factor_product == C58
STAT["fullQQFactorBackProducts"] += 1
emit("ENTIRE_C58_QQ_FACTORIZATION_AND_ALL_ORIGINAL_MULTIPLICITIES_RETURNED",
     completeCover=profile(C58), content=str(factor_content),
     factors=[{"index": i, "originalMultiplicity": multiplicity,
               **profile(factor)}
              for i, (factor, multiplicity) in enumerate(FACTORS)],
     completeQQFactorization=True, completeFactorProductReturned=True,
     noSelectedFactorOrComplexRoot=True, statistics=dict(STAT))

# Exact coefficient fields QQ[x]/phi. No K-polynomial is inverted here.
FIELD_MODULUS = None
FIELD_INV_CACHE = {}

def field_x_divrem(left, right):
    tick()
    left, right = poly(left), poly(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert quotient*right+remainder == left
    assert not remainder or int(remainder.degree()) < int(right.degree())
    STAT["fieldXDivisions"] += 1
    return quotient, remainder

def field_x_reduce(value):
    assert FIELD_MODULUS is not None
    return field_x_divrem(value, FIELD_MODULUS)[1]

def field_x_inverse(value):
    value = field_x_reduce(value)
    assert value
    key = str(value)
    if key in FIELD_INV_CACHE:
        return FIELD_INV_CACHE[key]
    r0, r1 = value, FIELD_MODULUS
    s0, s1 = UO, UZ
    t0, t1 = UZ, UO
    while r1:
        quotient, remainder = field_x_divrem(r0, r1)
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
        t0, t1 = t1, t0-quotient*t1
    assert int(r0.degree()) == 0 and r0[0]
    scale = fmpq(1)/r0[0]
    s0, t0 = s0*scale, t0*scale
    assert s0*value+t0*FIELD_MODULUS == UO
    inverse = field_x_reduce(s0)
    assert field_x_reduce(inverse*value) == UO
    if len(FIELD_INV_CACHE) < 1024:
        FIELD_INV_CACHE[key] = inverse
    STAT["fieldXInverses"] += 1
    return inverse

class CF:
    """One whole exact QQ[x]/phi, retaining every conjugate."""
    def __init__(self, value=0):
        if isinstance(value, CF):
            self.v = value.v
        else:
            self.v = field_x_reduce(poly(value))

    def __bool__(self):
        return bool(self.v)

    def __neg__(self):
        return CF(-self.v)

    def __add__(self, other):
        return CF(self.v+CF(other).v)

    __radd__ = __add__

    def __sub__(self, other):
        return CF(self.v-CF(other).v)

    def __rsub__(self, other):
        return CF(other)-self

    def __mul__(self, other):
        return CF(self.v*CF(other).v)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = CF(other)
        assert other
        return CF(self.v*field_x_inverse(other.v))

    def __eq__(self, other):
        return self.v == CF(other).v

def fp_trim(value):
    value = list(value)
    while value and not value[-1]:
        value.pop()
    return value

def fp_add(left, right):
    return fp_trim([
        (left[i] if i < len(left) else CF())+
        (right[i] if i < len(right) else CF())
        for i in range(max(len(left), len(right)))])

def fp_sum(values):
    result = []
    for value in values:
        result = fp_add(result, value)
    return result

def fp_sub(left, right):
    return fp_add(left, [-coefficient for coefficient in right])

def fp_scale(value, scalar):
    scalar = CF(scalar)
    return fp_trim([coefficient*scalar for coefficient in value])

def fp_mul(left, right):
    tick()
    if not left or not right:
        return []
    result = [CF() for _ in range(len(left)+len(right)-1)]
    for i, a0 in enumerate(left):
        if a0:
            for j, b0 in enumerate(right):
                if b0:
                    result[i+j] = result[i+j]+a0*b0
    return fp_trim(result)

def fp_power(value, power):
    assert isinstance(power, int) and power >= 0
    result, base = [CF(1)], list(value)
    while power:
        tick()
        if power & 1:
            result = fp_mul(result, base)
        power //= 2
        if power:
            base = fp_mul(base, base)
    return result

def fp_equal(left, right):
    left, right = fp_trim(left), fp_trim(right)
    return len(left) == len(right) and all(
        a0 == b0 for a0, b0 in zip(left, right))

def fp_divrem(dividend, divisor):
    tick()
    dividend, divisor = fp_trim(dividend), fp_trim(divisor)
    assert divisor
    remainder = list(dividend)
    quotient = [CF() for _ in range(max(0, len(dividend)-len(divisor)+1))]
    while remainder and len(remainder) >= len(divisor):
        tick()
        shift = len(remainder)-len(divisor)
        coefficient = remainder[-1]/divisor[-1]
        quotient[shift] = quotient[shift]+coefficient
        for j, value in enumerate(divisor):
            remainder[shift+j] = remainder[shift+j]-coefficient*value
        remainder = fp_trim(remainder)
    quotient = fp_trim(quotient)
    assert fp_equal(fp_add(fp_mul(quotient, divisor), remainder), dividend)
    STAT["fieldKDivisions"] += 1
    return quotient, remainder

def fp_xgcd(left, right):
    left, right = fp_trim(left), fp_trim(right)
    r0, r1 = list(left), list(right)
    s0, s1 = [CF(1)], []
    t0, t1 = [], [CF(1)]
    while r1:
        quotient, remainder = fp_divrem(r0, r1)
        r0, r1 = r1, remainder
        s0, s1 = s1, fp_sub(s0, fp_mul(quotient, s1))
        t0, t1 = t1, fp_sub(t0, fp_mul(quotient, t1))
    assert r0
    scale = CF(1)/r0[-1]
    r0, s0, t0 = (
        fp_scale(r0, scale), fp_scale(s0, scale), fp_scale(t0, scale))
    assert fp_equal(fp_add(fp_mul(s0, left), fp_mul(t0, right)), r0)
    return r0, s0, t0

def fp_from_ordinary(value):
    value = KP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    return fp_trim([CF(coefficient.n) for coefficient in value.c])

def fp_lift(value):
    return KP([Rat(coefficient.v) for coefficient in fp_trim(value)])

def fp_profile(value):
    value = fp_trim(value)
    data = [
        [j, [[i, str(coefficient.v[i])]
             for i in range(int(coefficient.v.degree())+1)
             if coefficient.v[i]]]
        for j, coefficient in enumerate(value) if coefficient]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {
        "KDegree": len(value)-1, "nonzeroKCoefficients": len(data),
        "maxReducedXDegree": max(
            (int(coefficient.v.degree()) for coefficient in value if coefficient),
            default=-1),
        "sha256": hashlib.sha256(raw).hexdigest()}

def ordinary_modulus_division(value, factor):
    """Actual QQ[x,K] quotient by the pure-x factor, not by a K head."""
    value = KP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    quotient = KP([Rat(exact(coefficient.n, factor))
                   for coefficient in value.c])
    assert quotient*KP(factor) == value
    return quotient

def full_modulus_reduction(value):
    """Return the entire residue and its actual ordinary modulus cofactor."""
    value = KP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    quotient_coefficients, remainder_coefficients = [], []
    for coefficient in value.c:
        quotient, remainder = field_x_divrem(coefficient.n, FIELD_MODULUS)
        quotient_coefficients.append(Rat(quotient))
        remainder_coefficients.append(Rat(remainder))
    quotient = KP(quotient_coefficients)
    remainder = KP(remainder_coefficients)
    assert quotient*KP(FIELD_MODULUS)+remainder == value
    reduced = fp_from_ordinary(remainder)
    assert fp_lift(reduced) == remainder
    STAT["inputModulusCofactorReturns"] += 1
    return reduced, quotient

def fp_labelled_sum(tags, sources):
    assert len(tags) == len(sources) == 15
    return fp_sum(fp_mul(tags[i], sources[i]) for i in range(15))

# Full finite polynomial DAG; only expanded base leaves contain coefficients.
# No expanded thick or global multiplier is required or asserted.
DAG = []
DAG_RULES = []

def ordinary_node(value):
    value = KP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    DAG.append(("polynomial", value))
    return len(DAG)-1

def add_node(ids):
    ids = tuple(ids)
    assert all(isinstance(i, int) and 0 <= i < len(DAG) for i in ids)
    if not ids:
        return ordinary_node(KP())
    DAG.append(("add", ids))
    return len(DAG)-1

def multiply_node(left, right):
    assert 0 <= left < len(DAG) and 0 <= right < len(DAG)
    DAG.append(("mul", int(left), int(right)))
    return len(DAG)-1

def power_node(value, power):
    assert 0 <= value < len(DAG)
    assert isinstance(power, int) and power >= 0
    DAG.append(("pow", int(value), int(power)))
    return len(DAG)-1

ZERO_NODE = ordinary_node(KP())
ONE_NODE = ordinary_node(KP(1))
SUPPORT_NODE = ordinary_node(SUPPORT)
SOURCE_NODES = [ordinary_node(value) for value in NUM]
DEN_NODES = [ordinary_node(KP(value)) for value in DEN]
ACC_TAGS = [ZERO_NODE for _ in range(15)]
ACC_COFACTOR = ONE_NODE
ACC_TARGET = ONE_NODE
ACC_EXPONENT = 0
CLOSED_PRODUCT = UO
OPEN_PRODUCT = UO
FIELD_RESULTS = []
BASE_CERTIFICATE_HASHES = []


def dag_node_metadata(index, node):
    if node[0] == "polynomial":
        return {"id": index, "op": "polynomial",
                "ordinaryProfile": ordinary_profile(node[1])}
    if node[0] == "add":
        return {"id": index, "op": "add", "inputs": list(node[1])}
    if node[0] == "mul":
        return {"id": index, "op": "mul", "left": node[1], "right": node[2]}
    assert node[0] == "pow"
    return {"id": index, "op": "pow", "base": node[1], "power": node[2]}

DAG_OUTPUT_NODE_CURSOR = 0
DAG_OUTPUT_RULE_CURSOR = 0

for field_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_MODULUS = factor
    FIELD_INV_CACHE = {}
    field_factor = KP(factor)
    field_factor_power = factor**multiplicity
    cofactor_count_before = STAT["inputModulusCofactorReturns"]

    # All original numerator/denominator pairs, including zero rows, and
    # S are reduced before any field source scan. None is a rational K head.
    FN, FN_COFACTORS = [], []
    FD, FD_COFACTORS = [], []
    for i in range(15):
        reduced, cofactor = full_modulus_reduction(NUM[i])
        FN.append(reduced)
        FN_COFACTORS.append(cofactor)
        reduced, cofactor = full_modulus_reduction(KP(DEN[i]))
        FD.append(reduced)
        FD_COFACTORS.append(cofactor)
    FS, FS_COFACTOR = full_modulus_reduction(SUPPORT)
    assert STAT["inputModulusCofactorReturns"]-cofactor_count_before == 31
    for i in range(15):
        assert fp_lift(FN[i])+FN_COFACTORS[i]*field_factor == NUM[i]
        assert fp_lift(FD[i])+FD_COFACTORS[i]*field_factor == KP(DEN[i])
    assert fp_lift(FS)+FS_COFACTOR*field_factor == SUPPORT
    if FS:
        assert all(value and len(value) == 1 for value in FD)
    STAT["wholeFieldInputReturns"] += 1
    emit("WHOLE_C58_FIELD_ALL_FIFTEEN_ACTUAL_PAIRS_AND_31_MODULUS_COFACTORS",
         fieldIndex=field_index, factor=profile(factor),
         originalMultiplicity=multiplicity,
         allActualOriginalInputs=[
             {"index": i, "label": LABELS[i],
              "originalNumerator": ordinary_profile(NUM[i]),
              "originalDenominator": profile(DEN[i]),
              "fullFieldNumerator": fp_profile(FN[i]),
              "fullFieldDenominator": fp_profile(FD[i]),
              "numeratorModulusCofactor": ordinary_profile(FN_COFACTORS[i]),
              "denominatorModulusCofactor": ordinary_profile(FD_COFACTORS[i])}
             for i in range(15)],
         literalSupport=ordinary_profile(SUPPORT),
         fullFieldSupport=fp_profile(FS),
         supportModulusCofactor=ordinary_profile(FS_COFACTOR),
         actualModulusCofactorCount=31,
         allEightSourcesNotYetScanned=True,
         everyKCoefficientRetained=True, noChosenRootOrFactorSubset=True,
         zeroDenominatorFibresRetainedInOriginalPairs=True,
         noKDenominatorInversion=True, statistics=dict(STAT))

    field_gcd = []
    field_tags = [[] for _ in range(15)]
    scan_count_before = STAT["fieldOriginalScans"]
    for scan_position, original_index in enumerate(ACTIVE_INDICES):
        tick()
        current = FN[original_index]
        if not current:
            pass
        elif not field_gcd:
            scale = CF(1)/current[-1]
            field_gcd = fp_scale(current, scale)
            field_tags[original_index] = [scale]
        elif len(field_gcd) == 1:
            assert fp_equal(field_gcd, [CF(1)])
            quotient, remainder = fp_divrem(current, field_gcd)
            assert not remainder
        else:
            next_gcd, left_multiplier, right_multiplier = fp_xgcd(
                field_gcd, current)
            field_tags = [fp_mul(left_multiplier, value) for value in field_tags]
            field_tags[original_index] = fp_add(
                field_tags[original_index], right_multiplier)
            field_gcd = next_gcd
        assert fp_equal(fp_labelled_sum(field_tags, FN), field_gcd)
        STAT["fieldOriginalScans"] += 1
        STAT["fieldLabelledGcdReturns"] += 1
        emit("WHOLE_C58_FIELD_FIXED_EIGHT_ALL_FIFTEEN_LABELS_GCD_RETURNED",
             fieldIndex=field_index, scanPosition=scan_position,
             originalIndex=original_index, sourceLabel=LABELS[original_index],
             source=fp_profile(current), wholeGcd=fp_profile(field_gcd),
             allFifteenFieldMultiplierProfiles=[
                 {"index": i, "label": LABELS[i], **fp_profile(field_tags[i])}
                 for i in range(15)],
             allFifteenActualPairsAnd31CofactorsAlreadyReturned=True,
             allKHeadsRetainedInOrdinaryTags=True, statistics=dict(STAT))
    assert STAT["fieldOriginalScans"]-scan_count_before == 8

    field_status = None
    field_power = None
    base_tags = None
    base_cofactor = None
    base_target = None
    fixed_quotient = []
    fixed_remainder = []

    if not FS:
        # The physical support itself vanishes throughout this entire
        # constant field. Its already-returned modulus cofactor is an
        # ordinary whole-component exclusion; no zero denominator is inverted.
        field_power = 1
        base_tags = [KP() for _ in range(15)]
        base_cofactor = FS_COFACTOR
        base_target = SUPPORT
        assert base_cofactor*field_factor == base_target
        field_status = "ENTIRE_FIELD_PAID_SUPPORT_ZERO_ORDINARY_BASE"
    elif not field_gcd:
        OPEN_PRODUCT = OPEN_PRODUCT*field_factor_power
        FIELD_RESULTS.append({
            "index": field_index, "closed": False,
            "status": "ALL_EIGHT_ORIGINAL_SOURCES_ZERO",
            "originalMultiplicity": multiplicity, "factor": profile(factor)})
        emit("WHOLE_C58_FIELD_ALL_EIGHT_ZERO_RETAINED_WITH_FULL_MULTIPLICITY",
             fieldIndex=field_index, factor=profile(factor),
             originalMultiplicityRetained=multiplicity,
             fixedEightScansCompleted=True,
             allFifteenInputsAnd31ModulusCofactorsReturned=True,
             noOrdinaryUnitOrExistenceClaim=True,
             noAlternateSourceOrExponent=True, statistics=dict(STAT))
        continue
    else:
        field_power = len(field_gcd)-1
        assert 0 <= field_power <= MAX_SOURCE_DEGREE
        field_target = fp_power(FS, field_power)
        fixed_quotient, fixed_remainder = fp_divrem(field_target, field_gcd)
        assert fp_equal(
            fp_add(fp_mul(fixed_quotient, field_gcd), fixed_remainder),
            field_target)
        STAT["fieldFixedTargetAttempts"] += 1
        emit("WHOLE_C58_FIELD_ONE_FIXED_SUPPORT_TO_GCD_DEGREE_TARGET",
             fieldIndex=field_index, factor=profile(factor),
             originalMultiplicity=multiplicity, fixedExponent=field_power,
             wholeGcd=fp_profile(field_gcd), literalFieldSupport=fp_profile(FS),
             actualTarget=fp_profile(field_target),
             quotient=fp_profile(fixed_quotient),
             remainder=fp_profile(fixed_remainder),
             singleTargetAttempt=True,
             noSupportFactorSelectionOrAlternatePower=True,
             statistics=dict(STAT))
        if fixed_remainder:
            OPEN_PRODUCT = OPEN_PRODUCT*field_factor_power
            FIELD_RESULTS.append({
                "index": field_index, "closed": False,
                "status": "FIXED_SUPPORT_TARGET_HAS_REMAINDER",
                "originalMultiplicity": multiplicity,
                "fixedSupportExponent": field_power,
                "factor": profile(factor)})
            emit("WHOLE_C58_FIELD_UNPAID_PART_RETAINED_WITH_FULL_MULTIPLICITY",
                 fieldIndex=field_index, factor=profile(factor),
                 originalMultiplicityRetained=multiplicity,
                 wholeGcd=fp_profile(field_gcd),
                 actualFixedRemainder=fp_profile(fixed_remainder),
                 allFifteenFieldMultiplierProfiles=[
                     {"index": i, "label": LABELS[i], **fp_profile(field_tags[i])}
                     for i in range(15)],
                 allFifteenInputsAnd31ModulusCofactorsReturned=True,
                 noOrdinaryUnitOrExistenceClaim=True,
                 noExtraFactorizationHeadOrPower=True, statistics=dict(STAT))
            continue

        fixed_tags = [fp_mul(fixed_quotient, value) for value in field_tags]
        assert fp_equal(fp_labelled_sum(fixed_tags, FN), field_target)
        base_tags = [fp_lift(value) for value in fixed_tags]
        base_target = SUPPORT**field_power
        base_sum = labelled_sum(base_tags)
        base_cofactor = ordinary_modulus_division(
            base_target-base_sum, factor)
        assert base_sum+base_cofactor*field_factor == base_target
        field_status = "ENTIRE_FIELD_FULL_FIFTEEN_ORDINARY_BASE"

    assert field_status is not None
    assert base_target == SUPPORT**field_power
    assert len(base_tags) == 15
    assert all(coefficient.d == UO
               for value in base_tags+[base_cofactor, base_target]
               for coefficient in value.c)
    assert labelled_sum(base_tags)+base_cofactor*field_factor == base_target
    STAT["fieldExpandedBaseReturns"] += 1

    # Restore every actual denominator, then the original free quadratic
    # values. These are actual expanded base returns, not a field-only check.
    base_raw_tags = [base_tags[i]*KP(DEN[i]) for i in range(15)]
    for i in range(15):
        assert KP(DEN[i])*RAW[i] == NUM[i]
        assert base_raw_tags[i]*RAW[i] == base_tags[i]*NUM[i]
    raw_base_sum = sumk(base_raw_tags[i]*RAW[i] for i in range(15))
    assert raw_base_sum+base_cofactor*field_factor == base_target
    STAT["fieldActualDenominatorReturns"] += 1
    eqq(sumq(Quad(base_raw_tags[i])*RAW_QUAD[i] for i in range(15))+
        Quad(base_cofactor*field_factor), Quad(base_target))
    STAT["fieldQuadRawReturns"] += 1

    base_certificate = {
        "fieldIndex": field_index, "factor": profile(factor),
        "originalMultiplicity": multiplicity, "status": field_status,
        "fixedOrder": ACTIVE_INDICES, "wholeGcd": fp_profile(field_gcd),
        "fixedSupportExponent": field_power,
        "literalTarget": ordinary_profile(base_target),
        "actualModulusCofactor": ordinary_profile(base_cofactor),
        "allFifteenOriginalTags": [
            {"index": i, "label": LABELS[i],
             "actualNumerator": ordinary_profile(NUM[i]),
             "actualDenominator": profile(DEN[i]),
             "ordinaryNumeratorMultiplier": ordinary_profile(base_tags[i]),
             "ordinaryRawMultiplier": ordinary_profile(base_raw_tags[i]),
             "nonzero": bool(base_tags[i])}
            for i in range(15)],
        "exactNumeratorIdentity": "sum Li*NUMi+B*phi=S^e",
        "exactActualDenominatorIdentity": "sum (Li*DENi)*RAWi+B*phi=S^e",
        "exactFreeQuadraticIdentity": "same identity in the complete original Quad algebra",
        "all31InputModulusCofactorsReturned": True,
        "allEightSourceScansCompleted": True,
        "fullPhysicalModelAndAllOriginalErrorsRetained": True,
    }
    base_sha = hashlib.sha256(json.dumps(
        base_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    BASE_CERTIFICATE_HASHES.append(base_sha)
    emit("WHOLE_C58_FIELD_EXPANDED_BASE_ALL_FIFTEEN_NUM_DEN_RAW_QUAD_RETURNED",
         certificate=base_certificate, certificateSha256=base_sha,
         entireConstantFieldReturned=True, originalMultiplicityNotYetDropped=True,
         statistics=dict(STAT))

    # The base identity was fully expanded. Define every higher multiplier
    # as an explicit finite polynomial DAG by a difference of powers.
    base_tag_nodes = [ordinary_node(value) for value in base_tags]
    base_raw_tag_nodes = [
        multiply_node(base_tag_nodes[i], DEN_NODES[i]) for i in range(15)]
    base_cofactor_node = ordinary_node(base_cofactor)
    factor_node = ordinary_node(field_factor)
    factor_power_node = ordinary_node(KP(field_factor_power))
    base_target_node = ordinary_node(base_target)
    bf_node = multiply_node(base_cofactor_node, factor_node)
    DAG_RULES.append({
        "kind": "expanded-base-all-fifteen-original-sources",
        "fieldIndex": field_index, "certificateSha256": base_sha,
        "sourceNodes": SOURCE_NODES, "numeratorTags": base_tag_nodes,
        "actualDenominatorNodes": DEN_NODES,
        "actualRawTags": base_raw_tag_nodes,
        "cofactor": base_cofactor_node, "factor": factor_node,
        "target": base_target_node, "supportExponent": field_power,
        "expandedNumeratorAndActualRawQuadReturn": True})

    geometric_sum = add_node([
        multiply_node(power_node(base_target_node, multiplicity-1-j),
                      power_node(bf_node, j))
        for j in range(multiplicity)])
    thick_tags = [
        multiply_node(value, geometric_sum) for value in base_tag_nodes]
    thick_cofactor = power_node(base_cofactor_node, multiplicity)
    thick_target = power_node(base_target_node, multiplicity)
    thick_exponent = field_power*multiplicity
    DAG_RULES.append({
        "kind": "ordinary-original-multiplicity-difference-of-powers",
        "fieldIndex": field_index, "baseCertificateSha256": base_sha,
        "multiplicity": multiplicity, "baseTarget": base_target_node,
        "baseModulusProduct": bf_node, "geometricSum": geometric_sum,
        "numeratorTags": thick_tags, "cofactor": thick_cofactor,
        "factorPower": factor_power_node, "target": thick_target,
        "supportExponent": thick_exponent,
        "identity": "T^m-(B*phi)^m=(T-B*phi)*sum(T^(m-1-j)*(B*phi)^j)"})
    STAT["fieldOriginalMultiplicityReturns"] += 1

    # (sum A_i n_i+Bacc*Fclosed)=S^E, times the next full component.
    old_product_node = ordinary_node(KP(CLOSED_PRODUCT))
    old_target_node = ACC_TARGET
    old_cofactor_node = ACC_COFACTOR
    old_tag_nodes = list(ACC_TAGS)
    next_tags = [
        add_node([
            multiply_node(thick_target, old_tag_nodes[i]),
            multiply_node(
                multiply_node(old_cofactor_node, old_product_node),
                thick_tags[i])])
        for i in range(15)]
    next_cofactor = multiply_node(old_cofactor_node, thick_cofactor)
    next_exponent = ACC_EXPONENT+thick_exponent
    next_target = power_node(SUPPORT_NODE, next_exponent)
    CLOSED_PRODUCT = CLOSED_PRODUCT*field_factor_power
    next_product_node = ordinary_node(KP(CLOSED_PRODUCT))
    DAG_RULES.append({
        "kind": "ordinary-full-original-product-gluing",
        "fieldIndex": field_index, "previousNumeratorTags": old_tag_nodes,
        "previousCofactor": old_cofactor_node, "previousProduct": old_product_node,
        "previousTarget": old_target_node, "componentTags": thick_tags,
        "componentCofactor": thick_cofactor, "componentFactorPower": factor_power_node,
        "componentTarget": thick_target, "numeratorTags": next_tags,
        "cofactor": next_cofactor, "closedProduct": next_product_node,
        "target": next_target, "supportExponent": next_exponent,
        "identity": "Tnew*sum(A_i*n_i)+Bacc*Fclosed*sum(L_i*n_i)+Bacc*Bnew*Fclosed*phi^m=Tnew*Told",
        "targetPowersCombinedByExactExponentAddition": True})
    ACC_TAGS, ACC_COFACTOR = next_tags, next_cofactor
    ACC_TARGET, ACC_EXPONENT = next_target, next_exponent
    STAT["wholeProductDAGReturns"] += 1
    FIELD_RESULTS.append({
        "index": field_index, "closed": True, "status": field_status,
        "originalMultiplicity": multiplicity, "factor": profile(factor),
        "baseSupportExponent": field_power,
        "baseCertificateSha256": base_sha})

    emit("WHOLE_C58_FIELD_ORIGINAL_MULTIPLICITY_AND_FULL_ACCUMULATED_DAG_RETURNED",
         fieldIndex=field_index, factor=profile(factor),
         originalMultiplicity=multiplicity,
         baseSupportExponent=field_power,
         cumulativeSupportExponent=ACC_EXPONENT,
         completeClosedProduct=profile(CLOSED_PRODUCT),
         completeCurrentOpenProduct=profile(OPEN_PRODUCT),
         baseCertificateSha256=base_sha,
         appendedDAGNodes=[
             dag_node_metadata(i, DAG[i])
             for i in range(DAG_OUTPUT_NODE_CURSOR, len(DAG))],
         appendedOrdinaryDAGRules=DAG_RULES[DAG_OUTPUT_RULE_CURSOR:],
         dagNodeCount=len(DAG), dagRuleCount=len(DAG_RULES),
         allFifteenActualOriginalSourcesRetained=True,
         allActualDenominatorsAndFreeQuadReturned=True,
         exactFiniteMultiplicityAndProductDAG=True,
         expandedThickOrGlobalMultipliersComputed=False,
         statistics=dict(STAT))
    DAG_OUTPUT_NODE_CURSOR = len(DAG)
    DAG_OUTPUT_RULE_CURSOR = len(DAG_RULES)

# No component or multiplicity is lost, including unresolved fields.
assert CLOSED_PRODUCT*OPEN_PRODUCT*factor_content == C58
assert len(FIELD_RESULTS) == len(FACTORS)
assert STAT["wholeFieldInputReturns"] == len(FACTORS)
assert STAT["inputModulusCofactorReturns"] == 31*len(FACTORS)
assert STAT["fieldOriginalScans"] == 8*len(FACTORS)
assert all(result["originalMultiplicity"] == FACTORS[i][1]
           for i, result in enumerate(FIELD_RESULTS))

# Substitute only the actual successful ordinary C58 identity.
# C58=content*Fclosed*Fopen, and sum O_i*n_i=Kold*C58*S^eold.
old_tags_div_content = [value/KP(factor_content) for value in OLD_TAGS]
assert labelled_sum(old_tags_div_content) == \
    KP(OLD_UNIT*CLOSED_PRODUCT*OPEN_PRODUCT)*(SUPPORT**OLD_EXPONENT)
old_tag_nodes = [ordinary_node(value) for value in old_tags_div_content]
old_open_node = ordinary_node(
    KP(OLD_UNIT*OPEN_PRODUCT)*(SUPPORT**OLD_EXPONENT))
FINAL_TAGS = [
    add_node([
        multiply_node(old_open_node, ACC_TAGS[i]),
        multiply_node(ACC_COFACTOR, old_tag_nodes[i])])
    for i in range(15)]
FINAL_RAW_TAGS = [
    multiply_node(FINAL_TAGS[i], DEN_NODES[i]) for i in range(15)]
FINAL_EXPONENT = OLD_EXPONENT+ACC_EXPONENT
FINAL_TARGET = multiply_node(
    ordinary_node(KP(OLD_UNIT*OPEN_PRODUCT)),
    power_node(SUPPORT_NODE, FINAL_EXPONENT))
DAG_RULES.append({
    "kind": "successful-C58-input-ordinary-final-substitution",
    "successfulInputCertificateSha256": OLD_CERTIFICATE_SHA256,
    "content": str(factor_content), "oldTagsDividedByRationalContent": old_tag_nodes,
    "oldOpenMultiplier": old_open_node,
    "accumulatedNumeratorTags": ACC_TAGS, "accumulatedCofactor": ACC_COFACTOR,
    "closedProduct": ordinary_node(KP(CLOSED_PRODUCT)),
    "openProduct": ordinary_node(KP(OPEN_PRODUCT)),
    "oldPaidUnit": ordinary_node(KP(OLD_UNIT)),
    "oldSupportExponent": OLD_EXPONENT,
    "accumulatedSupportExponent": ACC_EXPONENT,
    "finalNumeratorTags": FINAL_TAGS, "finalActualRawTags": FINAL_RAW_TAGS,
    "allFifteenSourceNodes": SOURCE_NODES, "actualDenominatorNodes": DEN_NODES,
    "literalFinalTarget": FINAL_TARGET, "finalSupportExponent": FINAL_EXPONENT,
    "identity": "sum[(Kold*Fopen*S^eold)*A_i+Bacc*O_i/content]*NUMi=Kold*Fopen*S^(E+eold)",
    "allOriginalActualDenominatorsAndQuadValuesReturned": True,
    "noUnpaidFactorRemovedOrConvertedIntoAUnit": True})
STAT["wholeProductDAGReturns"] += 1

# Topological verification is on the complete finite polynomial presentation;
# this does not expand, estimate or claim any absent high-degree coefficients.
for i, node in enumerate(DAG):
    if node[0] == "polynomial":
        assert all(coefficient.d == UO for coefficient in node[1].c)
    elif node[0] == "add":
        assert all(0 <= j < i for j in node[1])
    elif node[0] == "mul":
        assert 0 <= node[1] < i and 0 <= node[2] < i
    else:
        assert node[0] == "pow"
        assert 0 <= node[1] < i and isinstance(node[2], int) and node[2] >= 0
assert len(FINAL_TAGS) == len(FINAL_RAW_TAGS) == 15
dag_metadata = {
    "nodes": [dag_node_metadata(i, node) for i, node in enumerate(DAG)],
    "ordinaryRules": DAG_RULES,
    "sourceOrder": LABELS,
    "finalNumeratorTags": FINAL_TAGS, "finalActualRawTags": FINAL_RAW_TAGS,
    "literalFinalTarget": FINAL_TARGET}
dag_sha = hashlib.sha256(json.dumps(
    dag_metadata, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
all_closed = int(OPEN_PRODUCT.degree()) == 0
final_certificate = {
    "status": ("ENTIRE_GAMMA_ZERO_ORIGINAL_ALL_FIELDS_ORDINARY_UNIT"
               if all_closed else
               "REMAINING_C58_FIELDS_WITH_ALL_ORIGINAL_MULTIPLICITIES"),
    "sourceCount": 15, "fixedEightOrder": ACTIVE_INDICES,
    "allQQFactorsAccountedFor": True,
    "allWholeConstantFieldsProcessed": True,
    "factorCount": len(FACTORS), "fieldResults": FIELD_RESULTS,
    "fullInputCover": profile(C58), "closedProduct": profile(CLOSED_PRODUCT),
    "remainingOriginalMultiplicityCover": profile(OPEN_PRODUCT),
    "literalOldPaidUnit": profile(OLD_UNIT),
    "literalSupport": ordinary_profile(SUPPORT),
    "oldSupportExponent": OLD_EXPONENT,
    "finalSupportExponent": FINAL_EXPONENT,
    "literalTargetFactors": "Kold(x)*Fopen(x)*S(x,K)^(oldExponent+accumulatedExponent)",
    "successfulInputCertificateSha256": OLD_CERTIFICATE_SHA256,
    "fieldBaseCertificateSha256": BASE_CERTIFICATE_HASHES,
    "dagNodeCount": len(DAG), "dagRuleCount": len(DAG_RULES),
    "dagStructureAndOrdinaryLeafProfilesSha256": dag_sha,
    "allFifteenActualDenominatorsRawAndFreeQuadraticReturned": True,
    "allOriginalRecoveryErrorsAndOriginalScaleDescentRetained": True,
    "originalTUnitPaysOnlyActualVGammaNumerator": True,
    "noSelectedRootOrUnpaidHead": True,
    "noOldEntryOrBudgetExternalInputGeneration": True,
    "noAlternativeExponentOrTarget": True,
    "gammaZeroExcluded": all_closed,
    "generalThreePlusTwoStillOpen": True, "ordinaryISPStillOpen": True}
final_sha = hashlib.sha256(json.dumps(
    final_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("FINAL",
     certificate=final_certificate, certificateSha256=final_sha,
     completeFiniteOrdinaryDAG=dag_metadata,
     appendedDAGNodes=[
         dag_node_metadata(i, DAG[i])
         for i in range(DAG_OUTPUT_NODE_CURSOR, len(DAG))],
     appendedOrdinaryDAGRules=DAG_RULES[DAG_OUTPUT_RULE_CURSOR:],
     mathematicalInvocation=1, newWholeC58Target=True,
     coefficientPayloadPrinted=False,
     actualAllFifteenOrdinaryReturn=True,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
