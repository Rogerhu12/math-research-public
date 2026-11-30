#!/usr/bin/env python3
"""NEW FIRST: the whole original J0=0 face, all fifteen actual sources.

The real coefficient ring is QQ[x,1/Sphys][D] with
Sphys=c*(1-x)*B*R2*(3*x-2). No D polynomial is inverted.
All fifteen original free-Quad P/N/mean values and actual NUM/DEN
are formed before the fixed eight QQ(x)[D] source scans.
Literal S=Sphys*J3*num(VJ); J3 is paid by the published (J0,chi)
ordinary cover, and num(VJ) only by the original t unit plus P2.
Neither J3 nor num(VJ) is inverted in physical formation.

The single target is S^degree(whole fixed-eight gcd_D).
All new QQ(x) coefficient denominators are actually cleared;
pure-x removal is fixed to Sphys*J3 only. No conditional x unit
or new pure-x content of num(VJ) is used.
PB1's original leading-coefficient identity and EB's old c head
are returned as identities, without changing the eight source order.

All definitions, imports, original source construction, scans, ordinary
returns and output share one absolute 120 seconds / 1 GiB budget.
Outer 135 seconds. No factorization, field search, pilot or pre-execution.
Only static arithmetic/source text is reused; no old entry is invoked.
"""
import time
START = time.perf_counter()
DEADLINE = START+120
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
     newGoal="ENTIRE_JZERO_FULL_FIFTEEN_FIXED_EIGHT_QQX_D_ORDINARY_PURE_X_COVER",
     mathematicalInvocation=1,
     exactFace="J0=0 in the original all-unit rank-five 3+2 graph",
     physicalCoefficientRing="QQ[x,1/Sphys][D], all D coefficients retained",
     freeQuadraticAlgebra="t^2=VJ(x,D), complete 1,t basis",
     originalSourceCount=15, fixedActiveSourceCount=8,
     baseParameter="x", polynomialParameter="D",
     physicalDenominatorSupport="c*y*B*R2*(3*x-2)",
     literalPaidSupport="Sphys*J3*actual_num_VJ",
     pureXPaidRemoval="Sphys*J3 only",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     noConditionalXUnitUsed=True, noOldEntryInvoked=True,
     noImportASTPilotOrMathematicalPreExecutionDuringPreparation=True,
     python=sys.version.split()[0], dependency="python-flint",
     coefficientPayloadPrinted=False)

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
    "originalPB1EBHeadIdentityReturns": 0, "fixedPaidPureXReturns": 0,
}

# Static arithmetic reuse: 1ec2eff... original lines 59-287.
# Only KP/K -> DP/D identifiers and descriptions are renamed.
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

class DP:
    """Polynomials in D over exact QQ(x); physical division is scalar only."""
    def __init__(self, value=0):
        if isinstance(value, DP):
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
        return DP([-entry for entry in self.c])

    def __add__(self, other):
        other = DP(other)
        return DP([self[i]+other[i]
                   for i in range(max(len(self.c), len(other.c)))])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-DP(other))

    def __rsub__(self, other):
        return DP(other)+(-self)

    def __mul__(self, other):
        other = DP(other)
        if not self or not other:
            return DP()
        result = [Rat() for _ in range(len(self.c)+len(other.c)-1)]
        for i, left in enumerate(self.c):
            for j, right in enumerate(other.c):
                tick()
                result[i+j] = result[i+j]+left*right
        return DP(result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = DP(other)
        assert other and other.degree() == 0, (
            "physical construction must not invert a D polynomial")
        return DP([entry/other[0] for entry in self.c])

    def __rtruediv__(self, other):
        return DP(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = DP(1), self
        while power:
            tick()
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        other = DP(other)
        return len(self.c) == len(other.c) and all(
            self.c[i] == other.c[i] for i in range(len(self.c)))

def sumd(values):
    return sum(values, DP())

def eqd(left, right):
    assert DP(left) == DP(right)
    STAT["physicalDefinitionReturns"] += 1

def lcm_x(left, right):
    left, right = poly(left), poly(right)
    assert left and right
    return exact(left, left.gcd(right))*right

def ordinary_fraction(value):
    """Actual canonical NUM(x,D)/DEN(x), never a D denominator."""
    value = DP(value)
    if not value:
        return DP(), UO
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
    numerator = DP([Rat(entry) for entry in entries])
    assert numerator == value*DP(denominator)
    assert all(entry.d == UO for entry in numerator.c)
    STAT["ordinaryNumeratorReturns"] += 1
    return numerator, denominator

def ordinary_profile(value):
    value = DP(value)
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

def dprofile(value):
    numerator, denominator = ordinary_fraction(value)
    return {"numerator": ordinary_profile(numerator),
            "denominator": profile(denominator)}

def pure_x(value):
    value = DP(value)
    assert value.degree() <= 0
    return value[0]


# Entire J0=0 source model from the original identities; D is free.
xx = DP(Rat(xp))
cc, yy, gg = 2*xx-1, 1-xx, 3*xx-1
BB = 8*xx**2-11*xx+4
RR2 = 24*xx**2-29*xx+9
HH4 = -112*xx**4+278*xx**3-263*xx**2+110*xx-17
JJ3 = 4*xx**3-5*xx+2
QQ3 = 8*xx**3-3*xx**2-9*xx+5
PP5 = (-192*xx**5+472*xx**4-420*xx**3
       +(305*xx**2)/2-(29*xx)/2-DP(3)/2)
AA = cc*yy
pp = cc*BB
vv = 2*cc**3
bb = xx-pp-vv
aa = 1-bb
DD = DP([0, 1])
KK = BB*HH4/(2*yy*RR2)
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
JZERO = cc*yy-AA
CHI = -2*JJ3/(yy*RR2)
CV = cc*(vv-pp)
EVEN_P2 = AA*ZG+(AA-cc/2)*WW+pp*AA*DD-3*xx*pp**2
VSTAR = -EVEN_P2/CV
V_AFFINE = (QQ3*DD+(5*xx-4)*KK-PP5)/(3*xx-2)

eqd(pp, xx-bb-vv)
eqd(AA, xx**2-bb/2-vv)
eqd(pp-xx*cc**2+2*(3*xx-2)*AA, 0)
eqd(JZERO, 0)
eqd(GAMMA, cc**2*RR2)
eqd(vv-pp, cc*(3*xx-2))
eqd(bb, -32*xx**3+54*xx**2-30*xx+6)
eqd(HH4, 2*BB*(-7*xx**2+7*xx-2)-yy*(12*xx**2-9*xx+1))
eqd(HH4+cc*gg*RR2, 4*cc*JJ3)
eqd(KK, yy*DD-FF+AA)
eqd(CHI, -Ho/(pp*AA))
eqd(DELTA, 0)
eqd(EVEN_P2+CV*VSTAR, 0)
eqd(VSTAR, V_AFFINE)
eqd(PP5, yy**2*(5-6*xx)+(4*xx-3)*(cc*yy-xx*BB)/2
    +yy*BB*(5*xx-2)-3*xx*BB**2)
eqd(pp-xx*cc+4*cc*AA, 0)
assert DD.degree() == 1
assert KK.degree() == CHI.degree() == 0
assert VSTAR.degree() <= 1

X_SUPPORT_VALUES = [
    ("c", cc), ("y_equals_one_minus_x", yy), ("B", BB),
    ("R2", RR2), ("three_x_minus_two", 3*xx-2)]
X_SUPPORT = UO
for label, value in X_SUPPORT_VALUES:
    actual = pure_x(value)
    assert actual and actual.d == UO, ("invalid physical x unit", label)
    X_SUPPORT = X_SUPPORT*actual.n
assert X_SUPPORT
PAID_CACHE = set()

def exact_support_return(denominator, support):
    denominator, support = poly(denominator), poly(support)
    assert denominator and support
    remaining, returned_product = denominator, UO
    while int(remaining.degree()) > 0:
        tick()
        common = remaining.gcd(support)
        if int(common.degree()) <= 0:
            break
        next_remaining = exact(remaining, common)
        assert common*next_remaining == remaining
        returned_product = returned_product*common
        remaining = next_remaining
    assert returned_product*remaining == denominator
    assert int(remaining.degree()) == 0, (
        "unpaid actual factor", profile(remaining))
    return returned_product, remaining

def paid_den(denominator):
    denominator = poly(denominator)
    assert denominator
    key = str(denominator)
    if key in PAID_CACHE:
        return
    exact_support_return(denominator, X_SUPPORT)
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = DP(value)
    for coefficient in value.c:
        paid_den(coefficient.d)
    return value

for value in [
    xx, cc, yy, gg, BB, RR2, HH4, JJ3, QQ3, PP5, AA, pp, vv, bb, aa,
    DD, KK, FF, hh, ee, kk, jj, MM, ss, WW, ZG, Ho, Lo, DELTA, GAMMA,
    JZERO, CHI, CV, EVEN_P2, VSTAR, V_AFFINE]:
    paid(value)

V_NUM, V_DEN = ordinary_fraction(VSTAR)
assert V_NUM
paid_den(V_DEN)
J3_ACTUAL = pure_x(JJ3)
assert J3_ACTUAL and J3_ACTUAL.d == UO
J3_POLY = J3_ACTUAL.n
# Only this fixed pure-x product may later be removed from DCLEAR.
# J3 is paid by the original (J0,chi) cover and the exact CHI relation.
PURE_X_PAID_SUPPORT = X_SUPPORT*J3_POLY
SUPPORT = DP(PURE_X_PAID_SUPPORT)*V_NUM
assert SUPPORT and all(coefficient.d == UO for coefficient in SUPPORT.c)

def paid_pure_x_factor(value):
    exact_support_return(value, PURE_X_PAID_SUPPORT)
    STAT["fixedPaidPureXReturns"] += 1

# Static free-Quad reuse: 1ec2eff... original lines 380-451,
# KP->DP and K->D in descriptions; all odd jets are retained.
class Quad:
    """Entire free QQ(x)[D,t]/(t^2-VSTAR), with both basis coefficients."""
    def __init__(self, a=0, b=None):
        if isinstance(a, Quad) and b is None:
            self.c = a.c
        else:
            self.c = (DP(a), DP() if b is None else DP(b))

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
    return {"constant": dprofile(value.c[0]),
            "tCoefficient": dprofile(value.c[1])}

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


# BEGIN BYTE-IDENTICAL ORIGINAL Loc/FIVE-ROW/P-N-MEAN SOURCE BLOCK.
# Source 1ec2effdff563ae4b38207f34b6932251bf58d53 lines 455-582.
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

# END BYTE-IDENTICAL COMPLETE ORIGINAL SOURCE BLOCK.

emit("ALL_FIFTEEN_JZERO_ACTUAL_FREE_QUADRATIC_ORIGINAL_VALUES_FORMED",
     sourceCount=15, sourceOrder=LABELS,
     exactPhysicalAlgebra="epsilon^3=0 TIMES delta^2=0",
     exactCoefficientAlgebra="QQ(x)[D,t]/(t^2-VJ(x,D))",
     sourceProfiles=[
         {"index": i, "label": LABELS[i], **qprofile(RAW_QUAD[i])}
         for i in range(15)],
     VJzero=dprofile(VSTAR), actualP2OverThreeLeadingCoefficient=dprofile(CV),
     originalJzero=dprofile(JZERO), originalChi=dprofile(CHI),
     noChosenRootOrTInverseInPhysicalFormation=True,
     noJ3OrVNumeratorInvertedInPhysicalFormation=True,
     allTrueOddJetsAndT1SquareRetained=True, statistics=dict(STAT))

RAW = []
for index, value in enumerate(RAW_QUAD):
    eqd(value.c[1], 0)
    STAT["originalOddCoefficientReturns"] += 1
    RAW.append(value.c[0])
ZERO_RECOVERY_INDICES = [0, 1, 2, 5, 6, 10, 11]
ACTIVE_INDICES = [3, 4, 7, 8, 9, 12, 13, 14]
assert sorted(ZERO_RECOVERY_INDICES+ACTIVE_INDICES) == list(range(15))
for index in ZERO_RECOVERY_INDICES:
    eqd(RAW[index], 0)
    STAT["restoredZeroReturns"] += 1
NUM, DEN = [], []
for i in range(15):
    numerator, denominator = ordinary_fraction(RAW[i])
    paid_den(denominator)
    assert numerator == RAW[i]*DP(denominator)
    assert all(coefficient.d == UO for coefficient in numerator.c)
    NUM.append(numerator)
    DEN.append(denominator)
MAX_SOURCE_DEGREE = max(NUM[i].degree() for i in ACTIVE_INDICES)
assert MAX_SOURCE_DEGREE <= 3
assert all(NUM[i].degree() <= 2 for i in [7, 12, 13, 14])

# True original B first-jet identity, not a replacement source.
PB1_EXPECTED = (
    Quad((1-2*DD)*jj)+(ww*rr)*(2*(1-DD))
    +Quad(ee-vv)*(Quad(2*DD**2-2*DD+aa)-ww*ww))*3/2
eqq(RAW_QUAD[4], PB1_EXPECTED)
assert ee[1] == pure_x(pp-xx*cc)
assert RAW[3].degree() == 3 and RAW[3][3] == Rat(1)
assert RAW[4].degree() == 3 and RAW[4][3] == pure_x(-12*cc*AA)
PB1_LOWERED = RAW[4]+12*cc*AA*RAW[3]
assert PB1_LOWERED.degree() <= 2
assert RAW[13].degree() == 2 and RAW[13][2] == pure_x(-2*cc)
STAT["originalPB1EBHeadIdentityReturns"] += 4

emit("JZERO_ALL_FIFTEEN_ACTUAL_PAIRS_AND_TRUE_PB1_EB_HEAD_IDENTITIES_RETURNED",
     sourceCount=15, oddCoefficientReturnCount=15,
     zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     fixedEightOrder=ACTIVE_INDICES,
     literalPaidSupport=ordinary_profile(SUPPORT),
     actualVNumerator=ordinary_profile(V_NUM),
     actualVDenominator=profile(V_DEN),
     physicalDenominatorSupport=profile(X_SUPPORT),
     onlyPaidPureXRemovalSupport=profile(PURE_X_PAID_SUPPORT),
     supportFactorProfiles=[
         {"label": label, **dprofile(value)}
         for label, value in X_SUPPORT_VALUES],
     originalChiNumeratorJ3=profile(J3_POLY),
     J3PaidOnlyByPublishedOriginalJzeroChiCover=True,
     VNumeratorPaidOnlyByOriginalTUnitAndActualP2=True,
     physicalDenominatorsOnlyTheFiveDeclaredXFactors=True,
     PBMonicDCubic=True,
     PB1DCubicHead=dprofile(-12*cc*AA),
     PB1Plus12cATimesPB=dprofile(PB1_LOWERED),
     EBDQuadraticHead=dprofile(-2*cc),
     originalHeadIdentitiesDoNotChangeFixedEightSources=True,
     maximumActiveDDegree=MAX_SOURCE_DEGREE,
     allSourceProfiles=[
         {"index": i, "label": LABELS[i],
          "actualNumerator": ordinary_profile(NUM[i]),
          "actualDenominator": profile(DEN[i])}
         for i in range(15)],
     noConditionalXUnitUsed=True,
     noExtraSourceOrUnpaidHead=True, statistics=dict(STAT))

# Only now the whole fixed-eight QQ(x)[D] labelled Euclid target begins.
# Source 1ec2eff... lines 645-854 is statically adapted:
# KP/K->DP/D; Gamma-zero labels -> Jzero; paid removal -> Sphys*J3.
def labelled_sum(tags):
    assert len(tags) == 15
    return sumd(tags[i]*NUM[i] for i in range(15))

def ddivrem(dividend, divisor):
    dividend, divisor = DP(dividend), DP(divisor)
    assert divisor
    remainder, quotient = dividend, DP()
    while remainder and remainder.degree() >= divisor.degree():
        tick()
        shift = remainder.degree()-divisor.degree()
        factor = remainder[remainder.degree()]/divisor[divisor.degree()]
        term = DP([Rat() for _ in range(shift)]+[factor])
        quotient = quotient+term
        remainder = remainder-term*divisor
    assert quotient*divisor+remainder == dividend
    STAT["ordinaryPolynomialDivisions"] += 1
    return quotient, remainder

def egcd_d(left, right):
    old_r, current_r = DP(left), DP(right)
    old_s, current_s = DP(1), DP()
    old_t, current_t = DP(), DP(1)
    while current_r:
        quotient, remainder = ddivrem(old_r, current_r)
        old_r, current_r = current_r, remainder
        old_s, current_s = current_s, old_s-quotient*current_s
        old_t, current_t = current_t, old_t-quotient*current_t
    assert old_r
    leading = old_r[old_r.degree()]
    old_r, old_s, old_t = old_r/leading, old_s/leading, old_t/leading
    assert old_s*DP(left)+old_t*DP(right) == old_r
    return old_r, old_s, old_t

GCD, GCD_TAGS = DP(), [DP() for _ in range(15)]
for scan_position, original_index in enumerate(ACTIVE_INDICES):
    tick()
    current = NUM[original_index]
    if not current:
        pass
    elif not GCD:
        leading = current[current.degree()]
        GCD = current/leading
        GCD_TAGS[original_index] = DP(Rat(1)/leading)
    elif GCD.degree() == 0:
        assert GCD == DP(1)
        quotient, remainder = ddivrem(current, GCD)
        assert not remainder
    else:
        next_gcd, left_multiplier, right_multiplier = egcd_d(GCD, current)
        GCD_TAGS = [left_multiplier*value for value in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = next_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_EIGHT_QQX_D_GCD_ALL_FIFTEEN_ORIGINAL_TAGS_RETURNED",
         scanPosition=scan_position, originalIndex=original_index,
         currentSource=ordinary_profile(current), wholeGcd=dprofile(GCD),
         completeMultiplierProfiles=[dprofile(value) for value in GCD_TAGS],
         allFifteenOriginalLabelsRetained=True,
         noFactorizationOrSelectedXOrD=True, statistics=dict(STAT))

assert STAT["originalSourceScans"] == 8
if not GCD:
    emit("FINAL_UNRESOLVED_JZERO_ALL_EIGHT_SOURCES_ZERO",
         sourceCount=15, activeCount=8, activeOrder=ACTIVE_INDICES,
         entireXDAndFreeQuadraticFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

TARGET_POWER = GCD.degree()
assert 0 <= TARGET_POWER <= MAX_SOURCE_DEGREE
TARGET = SUPPORT**TARGET_POWER
TARGET_QUOTIENT, TARGET_REMAINDER = ddivrem(TARGET, GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
emit("ONE_FIXED_LITERAL_PAID_SUPPORT_TO_GCD_DEGREE_TARGET_RETURNED",
     wholeGcd=dprofile(GCD), literalSupport=ordinary_profile(SUPPORT),
     fixedExponent=TARGET_POWER, actualTarget=ordinary_profile(TARGET),
     quotient=dprofile(TARGET_QUOTIENT), remainder=dprofile(TARGET_REMAINDER),
     noAlternativeExponentHeadOrSource=True, statistics=dict(STAT))
if TARGET_REMAINDER:
    emit("FINAL_UNRESOLVED_JZERO_FIXED_SUPPORT_TARGET",
         sourceCount=15, activeOrder=ACTIVE_INDICES,
         necessaryWholeGcd=dprofile(GCD),
         completeGcdMultiplierProfiles=[dprofile(value) for value in GCD_TAGS],
         fixedExponent=TARGET_POWER,
         actualRemainder=dprofile(TARGET_REMAINDER),
         allUnknownXDZeroFibresRetained=True,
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
ORDINARY = [DP(DCLEAR)*value for value in RATIONAL_ORDINARY]
assert all(coefficient.d == UO
           for value in ORDINARY for coefficient in value.c)
LITERAL_TARGET = DP(DCLEAR)*TARGET
assert labelled_sum(ORDINARY) == LITERAL_TARGET
STAT["actualPureXClearingReturns"] += 1

RAW_ORDINARY = [ORDINARY[i]*DP(DEN[i]) for i in range(15)]
for i in range(15):
    assert RAW[i]*DP(DEN[i]) == NUM[i]
assert sumd(RAW_ORDINARY[i]*RAW[i] for i in range(15)) == LITERAL_TARGET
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
    common = COVER.gcd(PURE_X_PAID_SUPPORT)
    if int(common.degree()) <= 0:
        break
    old_cover = COVER
    COVER = exact(COVER, common)
    KPAID = KPAID*common
    assert old_cover == common*COVER
    REMOVED_STEPS.append(profile(common))
assert KPAID*COVER == DCLEAR
paid_pure_x_factor(KPAID)

certificate = {
    "sourceCount": 15, "activeOrder": ACTIVE_INDICES,
    "recoveredZeroIndices": ZERO_RECOVERY_INDICES,
    "allOddTCoefficientsReturnedZero": True,
    "VJzero": dprofile(VSTAR),
    "actualP2OverThreeLeadingCoefficient": dprofile(CV),
    "wholeGcd": dprofile(GCD),
    "literalPaidSupport": ordinary_profile(SUPPORT),
    "pureXPaidSupport": profile(PURE_X_PAID_SUPPORT),
    "physicalDenominatorSupport": profile(X_SUPPORT),
    "fixedExponent": TARGET_POWER,
    "actualClearingPolynomial": profile(DCLEAR),
    "removedOnlyPaidPureXFactor": profile(KPAID),
    "necessaryPureXCover": profile(COVER),
    "literalOrdinaryTarget": ordinary_profile(LITERAL_TARGET),
    "sourceProfiles": source_profiles,
    "exactIdentity": "sum Li*NUMi=DCLEAR(x)*S(x,D)^degree(gcd_D)",
    "exactRawIdentity": "sum (Li*DENi)*RAWi=same literal target",
    "exactFreeQuadraticIdentity": "same identity in QQ(x)[D,t]/(t^2-VJzero)",
    "clearingFactorIdentity": "DCLEAR=KPAID*COVER; only Sphys and J3 removed",
    "modelRestoration": "full original f/J0/Delta/odd/even/P2 errors retained",
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_DEN_PURE_X_CLEARING_AND_QUADRATIC_RAW_RETURNED",
     certificate=certificate, certificateSha256=certificate_sha,
     paidPureXRemovalSteps=REMOVED_STEPS,
     fullUnknownPureXFactorRetained=True,
     physicalDenominatorsPaidBeforeQQXGcd=True,
     noChiDMinusOneOrUnknownDHeadInvertedInPhysicalModel=True,
     noConditionalXUnitUsed=True,
     statistics=dict(STAT))

if int(COVER.degree()) == 0:
    assert COVER
    emit("FINAL_ENTIRE_JZERO_ORIGINAL_ORDINARY_UNIT",
         exactFace="J0=0 in the original all-unit rank-five 3+2 graph",
         sourceCount=15, activeSourceCount=8, activeOrder=ACTIVE_INDICES,
         literalSupport=ordinary_profile(SUPPORT), fixedExponent=TARGET_POWER,
         actualClearingPolynomial=profile(DCLEAR),
         removedPaidFactor=profile(KPAID), constantCover=profile(COVER),
         actualOrdinaryTarget=ordinary_profile(LITERAL_TARGET),
         certificateSha256=certificate_sha,
         allActualDenominatorsAndFifteenTagsReturned=True,
         allOriginalRecoveryErrorsAndFreeRhoDescentRetained=True,
         originalTUnitUsedOnlyToPayActualVJzeroNumerator=True,
         originalJzeroChiCoverPaysOnlyJ3=True,
         noConditionalXUnitUsed=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         noSelectedRootsOrUnpaidHeads=True, statistics=dict(STAT))
else:
    emit("FINAL_NEW_JZERO_NECESSARY_PURE_X_ORDINARY_COVER",
         exactFace="J0=0 in the original all-unit rank-five 3+2 graph",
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
         generalJzeroNotDeclaredEmpty=True,
         noConditionalXUnitUsed=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))

signal.setitimer(signal.ITIMER_REAL, 0)
