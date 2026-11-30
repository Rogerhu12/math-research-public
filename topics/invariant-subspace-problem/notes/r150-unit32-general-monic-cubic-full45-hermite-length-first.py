#!/usr/bin/env python3
"""NEW FIRST: general original 3+2, all fifteen sources and all 45 columns.

The exact monic chi cubic is the published actual PB/PB1/EB combination.
An actual old-support denominator H gives Z=H*chi and a MONIC polynomial
Mbar=H^3*M3(Z/H) over QQ[x,A]. Every Fi uses ONE actual denominator di;
all three columns Z^j*fi mod Mbar (j=0,1,2) use that SAME fi.
All fifteen genuine free-Quad values are formed first, including N(T1),
and all seven zero labels remain among the fixed 45 columns.

Fixed column Hermite over QQ(x)[A] inverts only QQ(x) leading coefficients,
never an A polynomial. All unimodular two-column operations and all
45 original column tags are retained. DeltaLength is the actual sum of
the three monic Hermite diagonal degrees, hence the finite QQ(x) length.
The SINGLE target is (S*Vbar)^DeltaLength, with power zero meaning ONE.
Vbar=dV*V(Z/H) uses an actual old-support denominator. No norm of V,
unpaid A head, chi head, x factor, root or component is inverted.

Actual target remainder and its complete monic-division cofactor DAG
are returned. A successful member is expanded through all 45 columns,
Mbar's actual fifteen-source multiplier, every di, raw free Quad,
and all new QQ(x) denominators. Only c=2*x-1 may be removed from the
necessary pure-x clearing polynomial. All other x fibres remain.

ONE absolute 120 seconds / 1 GiB, outer 135, including imports,
definitions, every physical value, denominator proof and output.
No factorization, field search, old entry, import/AST/pilot/pre-run.
The target, power rule, column order and algorithm never change.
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
     newGoal="GENERAL_ORIGINAL_THREE_PLUS_TWO_FULL15_MONIC3_ALL45_COLUMN_HERMITE",
     mathematicalInvocation=1,
     physicalCoefficientRing="QQ[x,A,1/(c*A*p*Gamma*J*L)][chi]",
     freeQuadraticAlgebra="t^2=V(chi), both actual coefficients retained",
     originalSourceCount=15, zeroRecoveryCount=7, fixedColumnCount=45,
     fixedColumnOrder="i=0..14, then j=0,1,2",
     hermiteRing="QQ(x)[A], no A polynomial inverted",
     singleTargetRule="(S*Vbar)^actual_finite_length; length_zero_means_one",
     pureXPaidRemoval="only c=2*x-1",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     noOldEntryInvoked=True, noFactorizationOrFieldSearch=True,
     noImportASTPilotOrMathematicalPreExecutionDuringPreparation=True,
     coefficientPayloadPrinted=False, python=sys.version.split()[0],
     dependency="python-flint")

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
CTX = fmpq_mpoly_ctx.get(("x", "A"), "lex")
XV, AV = CTX.gens()
BONE, BZERO = CTX.constant(1), CTX.constant(0)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactBivariateProducts": 0, "exactPolynomialProducts": 0,
    "physicalDefinitionReturns": 0, "paidPhysicalDenominatorReturns": 0,
    "fixedDenominatorBoundReturns": 0, "allOriginalValuesFormed": 0,
    "originalOddCoefficientReturns": 0, "restoredZeroReturns": 0,
    "actualNumeratorDenominatorReturns": 0, "monicCubicSourceReturns": 0,
    "ordinaryMonicDivisions": 0, "ordinaryPolynomialDivisions": 0,
    "all45OriginalColumnReturns": 0, "unimodularColumnReturns": 0,
    "hermiteCompletedRows": 0, "hermiteOriginalBasisReturns": 0,
    "targetPowerDAGReturns": 0, "singleMemberDivisionReturns": 0,
    "fixedTargetReturns": 0, "expandedOriginalBaseReturns": 0,
    "actualPureXClearingReturns": 0, "actualOriginalRawReturns": 0,
    "actualFreeQuadraticReturns": 0, "finalOrdinaryDAGReturns": 0,
}

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second mathematical budget")

def bpoly(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def bexact(left, right):
    tick()
    left, right = bpoly(left), bpoly(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert not remainder and quotient*right == left
    STAT["exactBivariateProducts"] += 1
    return quotient

def bprofile(value):
    value = bpoly(value)
    data = [(list(map(int, exponent)), str(coefficient))
            for exponent, coefficient in sorted(value.to_dict().items())]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {
        "degrees": list(map(int, value.degrees())) if value else [-1, -1],
        "totalDegree": int(value.total_degree()) if value else -1,
        "terms": len(data), "sha256": hashlib.sha256(raw).hexdigest()}

# BYTE-IDENTICAL BRat arithmetic class from successful source
# 755084002d7cde8baa12e652c74f4507baec361c, lines 110-176.
class BRat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, BRat):
            self.n, self.d = n.n, n.d
            return
        n = bpoly(n)
        d = BONE if d is None else bpoly(d)
        assert d
        if not n:
            self.n, self.d = BZERO, BONE
            return
        if reduce:
            g = n.gcd(d)
            n, d = bexact(n, g), bexact(d, g)
        lc = d.coefficient(0)
        self.n, self.d = n/lc, d/lc

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return BRat(-self.n, self.d, False)

    def __add__(self, other):
        other = BRat(other)
        if not self:
            return other
        if not other:
            return self
        g = self.d.gcd(other.d)
        a, b = bexact(self.d, g), bexact(other.d, g)
        return BRat(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-BRat(other))

    def __rsub__(self, other):
        return BRat(other) + (-self)

    def __mul__(self, other):
        other = BRat(other)
        if not self or not other:
            return BRat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return BRat(bexact(self.n, g)*bexact(other.n, h),
                   bexact(self.d, h)*bexact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = BRat(other)
        assert other
        return self * BRat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return BRat(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return BRat(self.n**n, self.d**n, False)

    def __eq__(self, other):
        other = BRat(other)
        return self.n*other.d == other.n*self.d


# CP reuses 755084002d7cde8baa12e652c74f4507baec361c lines 639-714:
# only AP->CP, Rat->BRat and its description/error string change.
# No old physical model, mathematical target or entry is invoked.
class CP:
    """Polynomials in chi or Z over QQ(x,A); only coefficient division."""
    def __init__(self, value=0):
        if isinstance(value, CP):
            self.c = value.c
            return
        entries = list(value) if isinstance(value, (list, tuple)) else [value]
        entries = [BRat(entry) for entry in entries]
        while entries and not entries[-1]:
            entries.pop()
        self.c = tuple(entries)

    def __bool__(self):
        return bool(self.c)

    def degree(self):
        return len(self.c)-1

    def __getitem__(self, index):
        return self.c[index] if 0 <= index < len(self.c) else BRat()

    def __neg__(self):
        return CP([-entry for entry in self.c])

    def __add__(self, other):
        other = CP(other)
        return CP([self[i]+other[i]
                   for i in range(max(len(self.c), len(other.c)))])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-CP(other))

    def __rsub__(self, other):
        return CP(other)+(-self)

    def __mul__(self, other):
        other = CP(other)
        if not self or not other:
            return CP()
        result = [BRat() for _ in range(len(self.c)+len(other.c)-1)]
        for i, left in enumerate(self.c):
            for j, right in enumerate(other.c):
                tick()
                result[i+j] = result[i+j]+left*right
        return CP(result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = CP(other)
        assert other and other.degree() == 0, (
            "CP division must not invert a chi or Z polynomial")
        return CP([entry/other[0] for entry in self.c])

    def __rtruediv__(self, other):
        return CP(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = CP(1), self
        while power:
            tick()
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        other = CP(other)
        return len(self.c) == len(other.c) and all(
            self.c[i] == other.c[i] for i in range(len(self.c)))


def sumc(values):
    return sum(values, CP())

def eqc(left, right):
    assert CP(left) == CP(right)
    STAT["physicalDefinitionReturns"] += 1

def blcm(left, right):
    left, right = bpoly(left), bpoly(right)
    assert left and right
    return bexact(left, left.gcd(right))*right

def cp_fraction(value):
    """Actual common bivariate DEN, exact common cancellation, full chi/Z NUM."""
    value = CP(value)
    if not value:
        return CP(), BONE
    denominator = BONE
    for coefficient in value.c:
        denominator = blcm(denominator, coefficient.d)
    entries = [
        coefficient.n*bexact(denominator, coefficient.d)
        for coefficient in value.c]
    common = denominator
    for entry in entries:
        common = common.gcd(entry)
    denominator = bexact(denominator, common)
    numerator = CP([BRat(bexact(entry, common)) for entry in entries])
    assert numerator == value*CP(denominator)
    assert all(coefficient.d == BONE for coefficient in numerator.c)
    STAT["actualNumeratorDenominatorReturns"] += 1
    return numerator, denominator

def cp_poly_profile(value):
    value = CP(value)
    assert all(coefficient.d == BONE for coefficient in value.c)
    data = []
    xdegree, adegree = -1, -1
    for k, coefficient in enumerate(value.c):
        for exponent, entry in sorted(coefficient.n.to_dict().items()):
            i, j = map(int, exponent)
            data.append([[i, j, k], str(entry)])
            xdegree, adegree = max(xdegree, i), max(adegree, j)
    encoded = json.dumps(data, separators=(",", ":")).encode()
    return {"degrees": [xdegree, adegree, value.degree()],
            "terms": len(data), "sha256": hashlib.sha256(encoded).hexdigest()}

def cp_profile(value):
    numerator, denominator = cp_fraction(value)
    return {"actualNumerator": cp_poly_profile(numerator),
            "actualBivariateDenominator": bprofile(denominator)}

def cpoly_constant(value):
    value = CP(value)
    assert value.degree() <= 0 and value[0].d == BONE
    return value[0].n

def cp_scale_variable(value, factor):
    """Only a literal scalar variable substitution; no root selection."""
    value, factor = CP(value), BRat(factor)
    power, entries = BRat(1), []
    for coefficient in value.c:
        entries.append(coefficient*power)
        power = power*factor
    return CP(entries)

def cp_div_monic(dividend, divisor):
    dividend, divisor = CP(dividend), CP(divisor)
    assert divisor and divisor[divisor.degree()] == BRat(1)
    quotient, remainder = CP(), dividend
    while remainder and remainder.degree() >= divisor.degree():
        tick()
        shift = remainder.degree()-divisor.degree()
        term = CP([BRat() for _ in range(shift)]+[
            remainder[remainder.degree()]])
        quotient = quotient+term
        remainder = remainder-term*divisor
    assert quotient*divisor+remainder == dividend
    STAT["ordinaryMonicDivisions"] += 1
    return quotient, remainder

# Complete GENERAL original recovery. Both x and A remain free.
xx, AA = CP(BRat(XV)), CP(BRat(AV))
CHI = CP([0, 1])
cc, yy, gg = 2*xx-1, 1-xx, 3*xx-1
JJ = cc*yy-AA
pp = xx*cc**2-2*(3*xx-2)*AA
vv = 2*xx**2*cc-2*gg*AA
bb = 2*xx**2*(3-4*xx)+6*cc*AA
aa = 1-bb
LL = xx*cc-2*AA
GAMMA = 2*pp*gg-AA
KK = pp/2-pp*xx*cc/AA-pp*CHI
CCAL = cc*(pp-3*xx+2*AA+2*pp*xx*cc/AA)+2*AA*(1+xx)
DD = -(CCAL+GAMMA*CHI)/(2*JJ)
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
CV = cc*LL
EVEN_P2 = AA*ZG+(AA-cc/2)*WW+pp*AA*DD-3*xx*pp**2
VSTAR = -EVEN_P2/CV

eqc(pp, xx-bb-vv)
eqc(AA, xx**2-bb/2-vv)
eqc(LL, vv-pp)
eqc(pp-xx*cc**2+2*(3*xx-2)*AA, 0)
eqc(JJ, cc*yy-AA)
eqc(GAMMA, cc**2*(2*xx*gg-9*AA))
eqc(KK, yy*DD-FF+AA)
eqc(CHI, -Ho/(pp*AA))
eqc(DELTA, 0)
eqc(EVEN_P2+CV*VSTAR, 0)
assert all(value.degree() <= 1 for value in
           [DD, KK, FF, hh, ee, kk, jj, MM, ss, WW, ZG, VSTAR])

UNIT_FACTORS = [
    ("c", cc), ("A", AA), ("pstar", pp), ("Gamma", GAMMA),
    ("J", JJ), ("L_equals_v_minus_p", LL)]
SUPPORT = BONE
for name, value in UNIT_FACTORS:
    factor = cpoly_constant(value)
    assert factor
    SUPPORT = SUPPORT*factor
assert SUPPORT
PHYS_BOUND = cpoly_constant(cc*AA**4*JJ**4*LL)
H_BOUND = cpoly_constant(AA**5*pp**2*GAMMA**2*JJ**3*LL)
PAID_CACHE = set()

def paid_den_biv(denominator):
    denominator = bpoly(denominator)
    assert denominator
    key = str(denominator)
    if key in PAID_CACHE:
        return
    remaining, returned_product = denominator, BONE
    while int(remaining.total_degree()) > 0:
        tick()
        common = remaining.gcd(SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        next_remaining = bexact(remaining, common)
        returned_product = returned_product*common
        remaining = next_remaining
    assert returned_product*remaining == denominator
    assert int(remaining.total_degree()) == 0, (
        "unpaid physical bivariate factor", bprofile(remaining))
    PAID_CACHE.add(key)
    STAT["paidPhysicalDenominatorReturns"] += 1

def paid(value):
    value = CP(value)
    for coefficient in value.c:
        paid_den_biv(coefficient.d)
    return value

def denominator_bound(value, bound):
    value, bound = CP(value), bpoly(bound)
    for coefficient in value.c:
        quotient = bexact(bound, coefficient.d)
        assert quotient*coefficient.d == bound
        STAT["fixedDenominatorBoundReturns"] += 1
    paid(value)

for value in [
    xx, AA, CHI, cc, yy, gg, JJ, pp, vv, bb, aa, LL, GAMMA,
    KK, CCAL, DD, FF, hh, ee, kk, jj, MM, ss, WW, ZG,
    Ho, Lo, DELTA, CV, EVEN_P2, VSTAR]:
    paid(value)
paid_den_biv(PHYS_BOUND)
paid_den_biv(H_BOUND)

class Quad:
    """Entire free QQ(x,A)[chi,t]/(t^2-VSTAR), both basis coefficients."""
    def __init__(self, left=0, right=None):
        if isinstance(left, Quad) and right is None:
            self.c = left.c
        else:
            self.c = (CP(left), CP() if right is None else CP(right))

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
    return {"constant": cp_profile(value.c[0]),
            "tCoefficient": cp_profile(value.c[1])}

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

# BYTE-IDENTICAL Loc and complete original five-row/P-N-mean block from
# 755084002d7cde8baa12e652c74f4507baec361c, lines 359-486.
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

emit("ALL_FIFTEEN_GENERAL_ACTUAL_FREE_QUADRATIC_ORIGINAL_VALUES_FORMED",
     originalSourceCount=15, sourceOrder=LABELS,
     originalAlgebra="epsilon^3=0 TIMES delta^2=0",
     coefficientAlgebra="QQ(x,A)[chi,t]/(t^2-V(chi))",
     sourceProfiles=[
         {"index": i, "label": LABELS[i], **qprofile(RAW_QUAD[i])}
         for i in range(15)],
     Vchi=cp_profile(VSTAR), actualP2Head=cp_profile(CV),
     oldUnitSupport=bprofile(SUPPORT),
     physicalCoefficientDenominatorBound=bprofile(PHYS_BOUND),
     noXOrAOrChiHeadDeclaredUnit=True,
     allTrueOddJetsAndNofT1Retained=True, statistics=dict(STAT))
STAT["allOriginalValuesFormed"] += 15

RAW, ORIGINAL_NUM, ORIGINAL_DEN = [], [], []
for i, value in enumerate(RAW_QUAD):
    for coefficient in value.c:
        assert coefficient.degree() <= 4
        denominator_bound(coefficient, PHYS_BOUND)
    eqc(value.c[1], 0)
    STAT["originalOddCoefficientReturns"] += 1
    raw = value.c[0]
    numerator, denominator = cp_fraction(raw)
    denominator_bound(raw, PHYS_BOUND)
    assert numerator == raw*CP(denominator)
    assert bexact(PHYS_BOUND, denominator)*denominator == PHYS_BOUND
    RAW.append(raw)
    ORIGINAL_NUM.append(numerator)
    ORIGINAL_DEN.append(denominator)
ZERO_RECOVERY_INDICES = [0, 1, 2, 5, 6, 10, 11]
ACTIVE_INDICES = [3, 4, 7, 8, 9, 12, 13, 14]
assert sorted(ZERO_RECOVERY_INDICES+ACTIVE_INDICES) == list(range(15))
for i in ZERO_RECOVERY_INDICES:
    eqc(RAW[i], 0)
    STAT["restoredZeroReturns"] += 1
assert len(RAW) == len(ORIGINAL_NUM) == len(ORIGINAL_DEN) == 15

emit("ALL_FIFTEEN_REAL_NUM_DEN_AND_SEVEN_ZERO_ROWS_RETURNED",
     originalSourceCount=15, oddZeroCount=15,
     zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     actualPairs=[
         {"index": i, "label": LABELS[i],
          "numerator": cp_poly_profile(ORIGINAL_NUM[i]),
          "actualBivariateDenominator": bprofile(ORIGINAL_DEN[i])}
         for i in range(15)],
     commonProvedCoefficientBound=bprofile(PHYS_BOUND),
     allThreePhysicalVariablesRetained=True,
     statistics=dict(STAT))

# The ACTUAL published monic cubic; no root or factor is selected.
DCHI0, DCHI1 = CP(DD[0]), CP(DD[1])
ECOEFF0, ECOEFF1 = CP(ee[0]), CP(ee[1])
TCHI1 = 2*vv*DCHI1+ECOEFF1
ALPHA3, BETA3 = 3*DCHI1/(2*cc), 3*TCHI1/(2*cc)
G0 = RAW[3]-ALPHA3*CHI*RAW[13]
G1 = RAW[4]-BETA3*CHI*RAW[13]
assert G0.degree() <= 3 and G1.degree() <= 3 and RAW[13].degree() <= 3
TC = cc*(3*xx+1)-3*AA
BC = 3*AA+cc*TC
LAM0 = (pp*JJ+BC*(xx*cc+AA))/(6*AA**2*pp*JJ)
LAM1 = -cc*BC/(6*AA**2*pp*JJ)
NU0, NU1 = -JJ**3/GAMMA**2, JJ**2/(pp*GAMMA)
UU0 = LAM0*NU0-(pp-AA)*LAM1*NU1
UU1 = LAM1*NU1
DBCOEFF = (
    3*(1-DCHI0+2*DCHI1)*UU0
    +(vv*(3-2*DCHI0)-ECOEFF0-4*AA*DCHI1+2*TCHI1)*UU1)
M3_TAGS = [CP() for _ in range(15)]
M3_TAGS[3] = 2*cc*UU0
M3_TAGS[4] = (2*cc*UU1)/3
M3_TAGS[13] = DBCOEFF-CHI*(
    2*cc*UU0*ALPHA3+(2*cc*UU1*BETA3)/3)
M3 = 2*cc*UU0*G0+(2*cc*UU1*G1)/3+DBCOEFF*RAW[13]
eqc(M3, sumc(M3_TAGS[i]*RAW[i] for i in range(15)))
assert M3.degree() == 3 and M3[3] == BRat(1)
for value in [
    DCHI0, DCHI1, ECOEFF0, ECOEFF1, TCHI1, ALPHA3, BETA3,
    TC, BC, LAM0, LAM1, NU0, NU1, UU0, UU1, DBCOEFF, G0, G1, M3
] + M3_TAGS:
    paid(value)
denominator_bound(M3, H_BOUND)
STAT["monicCubicSourceReturns"] += 1

# H is the actual denominator lcm, with a fixed OLD-factor divisibility bound.
H = BONE
for coefficient in M3.c:
    H = blcm(H, coefficient.d)
assert H
H_BOUND_QUOTIENT = bexact(H_BOUND, H)
assert H_BOUND_QUOTIENT*H == H_BOUND
paid_den_biv(H)
H_INVERSE = BRat(1, H)
MBAR = cp_scale_variable(M3, H_INVERSE)*CP(H**3)
assert MBAR.degree() == 3 and MBAR[3] == BRat(1)
assert all(coefficient.d == BONE for coefficient in MBAR.c)
eqc(cp_scale_variable(MBAR, BRat(H)), M3*CP(H**3))

# Z is represented by the same CP class but is a NEW polynomial variable.
ZZ = CP([0, 1])
SCALED_RAW, FNUM, FDEN = [], [], []
SOURCE_BOUND = PHYS_BOUND*(H**4)
SOURCE_BOUND_PROFILES = []
for i in range(15):
    scaled = cp_scale_variable(RAW[i], H_INVERSE)
    numerator, denominator = cp_fraction(scaled)
    bound_quotient = bexact(SOURCE_BOUND, denominator)
    assert bound_quotient*denominator == SOURCE_BOUND
    paid_den_biv(denominator)
    assert numerator == scaled*CP(denominator)
    assert all(coefficient.d == BONE for coefficient in numerator.c)
    assert cp_scale_variable(scaled, BRat(H)) == RAW[i]
    SCALED_RAW.append(scaled)
    FNUM.append(numerator)
    FDEN.append(denominator)
    SOURCE_BOUND_PROFILES.append({
        "index": i, "label": LABELS[i],
        "actualZPolynomial": cp_poly_profile(numerator),
        "actualBivariateDenominator": bprofile(denominator),
        "fixedBoundQuotient": bprofile(bound_quotient)})
    STAT["fixedDenominatorBoundReturns"] += 1

V_SCALED = cp_scale_variable(VSTAR, H_INVERSE)
VBAR, VDEN = cp_fraction(V_SCALED)
assert VBAR and VBAR.degree() <= 1
assert all(coefficient.d == BONE for coefficient in VBAR.c)
V_BOUND = cpoly_constant(cc*AA*JJ*LL)*H
V_BOUND_QUOTIENT = bexact(V_BOUND, VDEN)
assert V_BOUND_QUOTIENT*VDEN == V_BOUND
paid_den_biv(VDEN)
eqc(cp_scale_variable(VBAR, BRat(H)), VSTAR*CP(VDEN))
STAT["fixedDenominatorBoundReturns"] += 1

# Complete ordinary Mbar source through the SAME cleared f_i.
MBAR_RATIONAL_TAGS = [
    cp_scale_variable(M3_TAGS[i], H_INVERSE)*CP(H**3)/CP(FDEN[i])
    for i in range(15)]
JM = BONE
for multiplier in MBAR_RATIONAL_TAGS:
    for coefficient in multiplier.c:
        JM = blcm(JM, coefficient.d)
assert JM
JM_BOUND = cpoly_constant(AA**3*pp**2*GAMMA**2*JJ)
JM_BOUND = JM_BOUND*FDEN[3]*FDEN[4]*FDEN[13]
JM_BOUND_QUOTIENT = bexact(JM_BOUND, JM)
assert JM_BOUND_QUOTIENT*JM == JM_BOUND
paid_den_biv(JM)
MBAR_ORDINARY_TAGS = [
    multiplier*CP(JM) for multiplier in MBAR_RATIONAL_TAGS]
assert all(coefficient.d == BONE
           for multiplier in MBAR_ORDINARY_TAGS for coefficient in multiplier.c)
eqc(sumc(MBAR_ORDINARY_TAGS[i]*FNUM[i] for i in range(15)), MBAR*CP(JM))
eqc(sumc(
    MBAR_ORDINARY_TAGS[i]*CP(FDEN[i])*SCALED_RAW[i] for i in range(15)),
    MBAR*CP(JM))
STAT["monicCubicSourceReturns"] += 2

emit("ACTUAL_MONIC_CUBIC_OLD_H_ALL_FIFTEEN_SCALINGS_AND_VBAR_RETURNED",
     exactM3=cp_profile(M3),
     actualFifteenM3Multipliers=[
         {"index": i, "label": LABELS[i], **cp_profile(M3_TAGS[i])}
         for i in range(15)],
     literalH=bprofile(H), fixedHBound=bprofile(H_BOUND),
     exactHBoundQuotient=bprofile(H_BOUND_QUOTIENT),
     exactMonicMbar=cp_poly_profile(MBAR),
     fixedAllSourceDenominatorBound=bprofile(SOURCE_BOUND),
     allFifteenActualScaledPairs=SOURCE_BOUND_PROFILES,
     exactVbar=cp_poly_profile(VBAR), actualVden=bprofile(VDEN),
     fixedVdenBound=bprofile(V_BOUND), exactVBoundQuotient=bprofile(V_BOUND_QUOTIENT),
     MbarActualOldClearing=bprofile(JM),
     fixedMbarClearingBound=bprofile(JM_BOUND),
     exactMbarBoundQuotient=bprofile(JM_BOUND_QUOTIENT),
     actualFifteenOrdinaryMbarTags=[
         {"index": i, "label": LABELS[i], "multiplier": cp_poly_profile(
             MBAR_ORDINARY_TAGS[i]), "nonzero": bool(MBAR_ORDINARY_TAGS[i])}
         for i in range(15)],
     literalMbarIdentity="JM*Mbar=sum Bi*fi=sum Bi*di*RAWi(Z/H)",
     noNormVOrUnknownAHeadInverted=True,
     statistics=dict(STAT))


# Exact QQ(x) and QQ(x)[A] arithmetic reused from 755084, lines 546-714.
def poly(value):
    return value if hasattr(value, "degree") else fmpq_poly([fmpq(value)])

def exact(left, right):
    tick()
    left, right = poly(left), poly(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert not remainder and quotient*right == left
    STAT["exactPolynomialProducts"] += 1
    return quotient

def profile(value):
    value = poly(value)
    data = [[j, str(value[j])]
            for j in range(int(value.degree())+1) if value[j]]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": int(value.degree()), "terms": len(data),
            "sha256": hashlib.sha256(raw).hexdigest()}

# BEGIN BYTE-IDENTICAL QQ(x) Rat CLASS FROM 1ec2... lines 84-150.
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


class AP:
    """Polynomials in A over exact QQ(x); division here is scalar only."""
    def __init__(self, value=0):
        if isinstance(value, AP):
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
        return AP([-entry for entry in self.c])

    def __add__(self, other):
        other = AP(other)
        return AP([self[i]+other[i]
                   for i in range(max(len(self.c), len(other.c)))])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-AP(other))

    def __rsub__(self, other):
        return AP(other)+(-self)

    def __mul__(self, other):
        other = AP(other)
        if not self or not other:
            return AP()
        result = [Rat() for _ in range(len(self.c)+len(other.c)-1)]
        for i, left in enumerate(self.c):
            for j, right in enumerate(other.c):
                tick()
                result[i+j] = result[i+j]+left*right
        return AP(result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = AP(other)
        assert other and other.degree() == 0, (
            "AP scalar division must not invert an A polynomial")
        return AP([entry/other[0] for entry in self.c])

    def __rtruediv__(self, other):
        return AP(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = AP(1), self
        while power:
            tick()
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        other = AP(other)
        return len(self.c) == len(other.c) and all(
            self.c[i] == other.c[i] for i in range(len(self.c)))


def suma(values):
    return sum(values, AP())

def u_to_bivar(value):
    value = poly(value)
    return CTX.from_dict({
        (i, 0): value[i]
        for i in range(int(value.degree())+1) if value[i]})

def a_from_bivar(value):
    value = bpoly(value)
    data = value.to_dict()
    degree_a = max((int(exponent[1]) for exponent in data), default=-1)
    coefficients = []
    for j in range(degree_a+1):
        row = {int(exponent[0]): coefficient
               for exponent, coefficient in data.items()
               if int(exponent[1]) == j}
        degree_x = max(row, default=-1)
        coefficients.append(Rat(fmpq_poly(
            [row.get(i, fmpq(0)) for i in range(degree_x+1)])))
    result = AP(coefficients)
    return result

def a_to_bivar(value):
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    data = {}
    for j, coefficient in enumerate(value.c):
        for i in range(int(coefficient.n.degree())+1):
            if coefficient.n[i]:
                data[(i, j)] = coefficient.n[i]
    return CTX.from_dict(data)

def lcm_x(left, right):
    left, right = poly(left), poly(right)
    assert left and right
    return exact(left, left.gcd(right))*right

def a_fraction(value):
    value = AP(value)
    if not value:
        return BZERO, UO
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
    numerator = a_to_bivar(AP([
        Rat(exact(entry, common)) for entry in entries]))
    assert a_from_bivar(numerator) == AP(denominator)*value
    return numerator, denominator

def a_profile(value):
    numerator, denominator = a_fraction(value)
    return {"actualNumerator": bprofile(numerator),
            "pureXDenominator": profile(denominator)}

def adivrem(dividend, divisor):
    dividend, divisor = AP(dividend), AP(divisor)
    assert divisor
    remainder, quotient = dividend, AP()
    while remainder and remainder.degree() >= divisor.degree():
        tick()
        shift = remainder.degree()-divisor.degree()
        factor = remainder[remainder.degree()]/divisor[divisor.degree()]
        term = AP([Rat() for _ in range(shift)]+[factor])
        quotient = quotient+term
        remainder = remainder-term*divisor
    assert quotient*divisor+remainder == dividend
    STAT["ordinaryPolynomialDivisions"] += 1
    return quotient, remainder

def axgcd(left, right):
    r0, r1 = AP(left), AP(right)
    s0, s1 = AP(1), AP()
    t0, t1 = AP(), AP(1)
    while r1:
        quotient, remainder = adivrem(r0, r1)
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
        t0, t1 = t1, t0-quotient*t1
    assert r0
    leading = r0[r0.degree()]
    r0, s0, t0 = r0/leading, s0/leading, t0/leading
    assert s0*AP(left)+t0*AP(right) == r0
    return r0, s0, t0


# New full-45 module routines. No old eight-source scan is copied.
def aexact(left, right):
    quotient, remainder = adivrem(left, right)
    assert not remainder
    assert quotient*AP(right) == AP(left)
    return quotient

def a_to_brat(value):
    numerator, denominator = a_fraction(value)
    return BRat(numerator, u_to_bivar(denominator))

def cp_from_a_entries(entries):
    return CP([a_to_brat(entry) for entry in entries])

def cp_remainder_vector(value):
    value = CP(value)
    assert value.degree() < 3
    assert all(coefficient.d == BONE for coefficient in value.c)
    return tuple(a_from_bivar(value[i].n) for i in range(3))

def vector_add(left, right):
    return tuple(left[i]+right[i] for i in range(3))

def vector_scale(scalar, value):
    scalar = AP(scalar)
    return tuple(scalar*value[i] for i in range(3))

def vector_linear(a0, left, b0, right):
    return vector_add(vector_scale(a0, left), vector_scale(b0, right))

def vector_zero(value):
    return all(not entry for entry in value)

def vector_profile(value):
    return [a_profile(entry) for entry in value]

def tag_linear(a0, left, b0, right):
    a0, b0 = AP(a0), AP(b0)
    result = {}
    for index in sorted(set(left)|set(right)):
        value = a0*left.get(index, AP())+b0*right.get(index, AP())
        if value:
            result[index] = value
    return result

def tag_profile(tags):
    return [
        {"originalColumn": index, "sourceIndex": index//3,
         "sourceLabel": LABELS[index//3], "Zpower": index%3,
         "multiplier": a_profile(value)}
        for index, value in sorted(tags.items())]

COLUMN_IDS, COLUMN_INPUTS, COLUMN_QUOTIENTS, ORIGINAL_COLUMNS = [], [], [], []
COLUMNS = []
COLUMN_DAG = []
# Actual immutable AP/CP values stay live; output below contains profiles only.
COLUMN_VALUES = {}
for source_index in range(15):
    for zpower in range(3):
        tick()
        column_index = 3*source_index+zpower
        actual_input = (ZZ**zpower)*FNUM[source_index]
        quotient, remainder = cp_div_monic(actual_input, MBAR)
        assert actual_input == quotient*MBAR+remainder
        assert all(coefficient.d == BONE
                   for value in [quotient, remainder] for coefficient in value.c)
        vector = cp_remainder_vector(remainder)
        eqc(cp_from_a_entries(vector), remainder)
        COLUMN_IDS.append((source_index, zpower))
        COLUMN_INPUTS.append(actual_input)
        COLUMN_QUOTIENTS.append(quotient)
        ORIGINAL_COLUMNS.append(vector)
        node = len(COLUMN_DAG)
        COLUMN_DAG.append({
            "id": node, "kind": "original_column", "originalColumn": column_index,
            "sourceIndex": source_index, "Zpower": zpower,
            "actualInput": cp_poly_profile(actual_input),
            "actualMonicQuotient": cp_poly_profile(quotient),
            "actualRemainder": cp_poly_profile(remainder)})
        COLUMN_VALUES[node] = {
            "input": actual_input, "monicQuotient": quotient,
            "remainder": remainder, "vector": vector, "coefficients": ()}
        COLUMNS.append({"vector": vector, "tags": {column_index: AP(1)}, "node": node})
        STAT["all45OriginalColumnReturns"] += 1
assert len(COLUMNS) == STAT["all45OriginalColumnReturns"] == 45
assert all(vector_zero(ORIGINAL_COLUMNS[3*i+j])
           for i in ZERO_RECOVERY_INDICES for j in range(3))

emit("ALL_FORTY_FIVE_SAME_FIFTEEN_SOURCE_MONIC_COLUMNS_RETURNED",
     columnCount=45, rowCount=3, originalSourceCount=15,
     columnOrder=[{"column": 3*i+j, "sourceIndex": i,
                   "sourceLabel": LABELS[i], "Zpower": j}
                  for i in range(15) for j in range(3)],
     zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     allActualMonicColumnReturns=COLUMN_DAG,
     sameDenominatorUsedForEachThreeColumnGroup=True,
     coefficientRing="QQ(x)[A], entire A polynomial retained",
     exactIdealProperty="Z multiplication returns within each triple by monic Mbar",
     statistics=dict(STAT))

def evaluate_original_column_tags(tags):
    result = (AP(), AP(), AP())
    for index, coefficient in sorted(tags.items()):
        result = vector_add(result, vector_scale(coefficient, ORIGINAL_COLUMNS[index]))
    return result

HERMITE_OPERATIONS = []
HERMITE_SCANS = 0

for row in range(3):
    tick()
    pivot = next(
        (j for j in range(row, 45) if COLUMNS[j]["vector"][row]), None)
    if pivot is None:
        emit("FINAL_UNRESOLVED_GENERAL_FULL45_RANK_DEFICIENT",
             completedHermiteRows=row, allOriginalColumnsReturned=45,
             currentVectors=[vector_profile(column["vector"]) for column in COLUMNS],
             noFiniteLengthOrTargetClaim=True,
             noAlternativeColumnOrderOrAlgorithm=True,
             originalGeneralGraphNotDeclaredEmptyOrNonempty=True,
             statistics=dict(STAT))
        sys.exit(0)
    if pivot != row:
        COLUMNS[row], COLUMNS[pivot] = COLUMNS[pivot], COLUMNS[row]
        HERMITE_OPERATIONS.append({
            "kind": "swap", "positions": [row, pivot],
            "determinant": "-1, a unit of QQ(x)"})
        STAT["unimodularColumnReturns"] += 1

    for j in range(row+1, 45):
        tick()
        HERMITE_SCANS += 1
        left, right = COLUMNS[row], COLUMNS[j]
        a0, b0 = left["vector"][row], right["vector"][row]
        assert a0
        assert all(not left["vector"][k] and not right["vector"][k]
                   for k in range(row))
        if not b0:
            HERMITE_OPERATIONS.append({
                "kind": "zero_entry_kept", "row": row, "column": j,
                "node": right["node"]})
            continue
        gcd0, s0, t0 = axgcd(a0, b0)
        adiv, bdiv = aexact(a0, gcd0), aexact(b0, gcd0)
        assert s0*a0+t0*b0 == gcd0
        assert s0*adiv+t0*bdiv == AP(1)
        new_left = vector_linear(s0, left["vector"], t0, right["vector"])
        new_right = vector_linear(-bdiv, left["vector"], adiv, right["vector"])
        assert new_left[row] == gcd0 and not new_right[row]
        assert all(not new_left[k] and not new_right[k] for k in range(row))
        left_tags = tag_linear(s0, left["tags"], t0, right["tags"])
        right_tags = tag_linear(-bdiv, left["tags"], adiv, right["tags"])
        left_node = len(COLUMN_DAG)
        COLUMN_DAG.append({
            "id": left_node, "kind": "linear_column",
            "parents": [left["node"], right["node"]],
            "coefficients": [a_profile(s0), a_profile(t0)],
            "actualVector": vector_profile(new_left)})
        COLUMN_VALUES[left_node] = {
            "parents": (left["node"], right["node"]),
            "coefficients": (s0, t0), "vector": new_left,
            "actualGcd": gcd0, "originalEntries": (a0, b0)}
        right_node = len(COLUMN_DAG)
        COLUMN_DAG.append({
            "id": right_node, "kind": "linear_column",
            "parents": [left["node"], right["node"]],
            "coefficients": [a_profile(-bdiv), a_profile(adiv)],
            "actualVector": vector_profile(new_right)})
        COLUMN_VALUES[right_node] = {
            "parents": (left["node"], right["node"]),
            "coefficients": (-bdiv, adiv), "vector": new_right,
            "exactQuotients": (adiv, bdiv)}
        HERMITE_OPERATIONS.append({
            "kind": "two_column_gcd", "row": row, "otherColumn": j,
            "oldNodes": [left["node"], right["node"]],
            "newNodes": [left_node, right_node],
            "actualGcd": a_profile(gcd0),
            "gcdRelationReturned": True, "bothExactDivisionsReturned": True,
            "twoByTwoDeterminantReturnedOne": True})
        COLUMNS[row] = {"vector": new_left, "tags": left_tags, "node": left_node}
        COLUMNS[j] = {"vector": new_right, "tags": right_tags, "node": right_node}
        STAT["unimodularColumnReturns"] += 1

    column = COLUMNS[row]
    diagonal = column["vector"][row]
    leading = diagonal[diagonal.degree()]
    assert leading
    if leading != Rat(1):
        inverse_leading = Rat(1)/leading
        assert leading*inverse_leading == Rat(1)
        vector = vector_scale(AP(inverse_leading), column["vector"])
        tags = tag_linear(AP(inverse_leading), column["tags"], AP(), {})
        node = len(COLUMN_DAG)
        COLUMN_DAG.append({
            "id": node, "kind": "QQx_unit_column_scale",
            "parent": column["node"], "scalar": a_profile(AP(inverse_leading)),
            "actualVector": vector_profile(vector)})
        COLUMN_VALUES[node] = {
            "parent": column["node"], "scalar": inverse_leading,
            "inverseScalar": leading, "coefficients": (AP(inverse_leading),),
            "vector": vector}
        HERMITE_OPERATIONS.append({
            "kind": "QQx_unit_scale", "row": row,
            "oldNode": column["node"], "newNode": node,
            "scalar": a_profile(AP(inverse_leading)),
            "inverse": a_profile(AP(leading)),
            "scalarTimesInverseReturnedOne": True})
        COLUMNS[row] = {"vector": vector, "tags": tags, "node": node}
        STAT["unimodularColumnReturns"] += 1
    assert COLUMNS[row]["vector"][row][COLUMNS[row]["vector"][row].degree()] == Rat(1)
    STAT["hermiteCompletedRows"] += 1
    emit("FIXED_GENERAL_FULL45_COLUMN_HERMITE_ROW_COMPLETE",
         completedRow=row, allColumnsScannedThrough=44,
         pivotVector=vector_profile(COLUMNS[row]["vector"]),
         pivotOriginalTags=tag_profile(COLUMNS[row]["tags"]),
         pivotNode=COLUMNS[row]["node"],
         noAPolynomialInverted=True,
         statistics=dict(STAT))

assert HERMITE_SCANS == 44+43+42
assert all(vector_zero(COLUMNS[j]["vector"]) for j in range(3, 45))
BASIS = COLUMNS[:3]
for j, column in enumerate(BASIS):
    assert all(not column["vector"][i] for i in range(j))
    assert evaluate_original_column_tags(column["tags"]) == column["vector"]
    STAT["hermiteOriginalBasisReturns"] += 1
DIAGONALS = [BASIS[j]["vector"][j] for j in range(3)]
DELTA_LENGTH = sum(value.degree() for value in DIAGONALS)
HERMITE_DETERMINANT = DIAGONALS[0]*DIAGONALS[1]*DIAGONALS[2]
assert DELTA_LENGTH >= 0 and HERMITE_DETERMINANT.degree() == DELTA_LENGTH
assert all(value[value.degree()] == Rat(1) for value in DIAGONALS)
assert set(COLUMN_VALUES) == set(range(len(COLUMN_DAG)))
COLUMN_DAG_SHA = hashlib.sha256(json.dumps(
    {"nodes": COLUMN_DAG, "operations": HERMITE_OPERATIONS},
    sort_keys=True, separators=(",", ":")).encode()).hexdigest()

emit("COMPLETE_ORIGINAL45_HERMITE_BASIS_AND_ACTUAL_FINITE_LENGTH_RETURNED",
     rank=3, completeColumnCount=45, zeroRemainingColumnCount=42,
     fixedHermiteScanCount=HERMITE_SCANS,
     actualDiagonals=[a_profile(value) for value in DIAGONALS],
     actualTriangularDeterminant=a_profile(HERMITE_DETERMINANT),
     actualFiniteQQLength=DELTA_LENGTH,
     exactLengthMeaning="dim_QQ(x) QQ(x)[A,Z]/(Mbar,all15_fi)",
     allThreeBasisOriginalTagIdentitiesReturned=True,
     completeColumnOperationDAG={"nodes": COLUMN_DAG,
                                 "operations": HERMITE_OPERATIONS},
     columnOperationDAGSha256=COLUMN_DAG_SHA,
     completeRuntimeColumnValueCount=len(COLUMN_VALUES),
     fullAPCoefficientsAndQQxScalesRetainedInMemory=True,
     runtimeCoefficientValuesPrinted=False,
     noLeadingAHeadOrUnknownPureXUnitDeclared=True,
     singleTargetNotAttemptedBeforeLengthReturned=True,
     statistics=dict(STAT))


# One literal length target. Its unreduced ordinary power is retained as a
# complete finite polynomial DAG, not replaced by its residue.
TARGET_BASE = CP(SUPPORT)*VBAR
assert TARGET_BASE.degree() <= 1
assert all(coefficient.d == BONE for coefficient in TARGET_BASE.c)

EXPRESSION_NODES = []
# Keep every full immutable CP leaf until exit; a hash is not a leaf value.
# Internal add/multiply nodes refer to these values through their actual ids.
EXPRESSION_VALUES = {}
def expression_leaf(value, label):
    value = CP(value)
    assert all(coefficient.d == BONE for coefficient in value.c)
    node = len(EXPRESSION_NODES)
    EXPRESSION_NODES.append({
        "id": node, "kind": "ordinary_polynomial_leaf", "label": label,
        "actualPolynomial": cp_poly_profile(value)})
    EXPRESSION_VALUES[node] = value
    return node

def expression_binary(kind, left, right):
    assert kind in ("add", "multiply")
    assert 0 <= left < len(EXPRESSION_NODES)
    assert 0 <= right < len(EXPRESSION_NODES)
    node = len(EXPRESSION_NODES)
    EXPRESSION_NODES.append({"id": node, "kind": kind, "args": [left, right]})
    return node

ZERO_EXPRESSION = expression_leaf(CP(), "ordinary_zero")
ONE_EXPRESSION = expression_leaf(CP(1), "ordinary_one")
BASE_EXPRESSION = expression_leaf(TARGET_BASE, "literal_S_times_actual_Vbar")
MBAR_EXPRESSION = expression_leaf(MBAR, "actual_monic_Mbar")
POWER_NODES = []
POWER_RESIDUES = []

def power_leaf(exponent, residue, expression):
    quotient, actual_residue = cp_div_monic(residue, MBAR)
    assert not quotient and actual_residue == residue
    residue_leaf = expression_leaf(residue, "initial_power_residue")
    index = len(POWER_NODES)
    POWER_NODES.append({
        "id": index, "kind": "power_leaf", "exponent": exponent,
        "expression": expression, "residueLeaf": residue_leaf,
        "cofactorExpression": ZERO_EXPRESSION,
        "actualResidue": cp_poly_profile(residue),
        "exactIdentity": "expression=residue+Mbar*0"})
    POWER_RESIDUES.append(residue)
    return index

power_one = power_leaf(0, CP(1), ONE_EXPRESSION)
power_base = power_leaf(1, TARGET_BASE, BASE_EXPRESSION)

def multiply_power_nodes(left_index, right_index):
    tick()
    left, right = POWER_NODES[left_index], POWER_NODES[right_index]
    rleft, rright = POWER_RESIDUES[left_index], POWER_RESIDUES[right_index]
    quotient, residue = cp_div_monic(rleft*rright, MBAR)
    assert rleft*rright == quotient*MBAR+residue
    assert all(coefficient.d == BONE
               for value in [quotient, residue] for coefficient in value.c)
    product_expression = expression_binary(
        "multiply", left["expression"], right["expression"])
    quotient_leaf = expression_leaf(quotient, "actual_monic_product_quotient")
    residue_leaf = expression_leaf(residue, "actual_monic_product_residue")
    first_term = expression_binary(
        "multiply", left["cofactorExpression"], right["expression"])
    second_term = expression_binary(
        "multiply", left["residueLeaf"], right["cofactorExpression"])
    cofactor_expression = expression_binary(
        "add", expression_binary("add", first_term, second_term), quotient_leaf)
    index = len(POWER_NODES)
    POWER_NODES.append({
        "id": index, "kind": "multiply_powers",
        "parents": [left_index, right_index],
        "exponent": left["exponent"]+right["exponent"],
        "expression": product_expression,
        "residueLeaf": residue_leaf, "cofactorExpression": cofactor_expression,
        "actualMonicQuotient": cp_poly_profile(quotient),
        "actualResidue": cp_poly_profile(residue),
        "localOrdinaryDivisionReturned": True,
        "cofactorRule": "Qnew=Qleft*Eright+Rleft*Qright+q",
        "proofRule": "Enew-Rnew=Mbar*Qnew"})
    POWER_RESIDUES.append(residue)
    STAT["targetPowerDAGReturns"] += 1
    return index

remaining_power = DELTA_LENGTH
target_index, current_base = power_one, power_base
while remaining_power:
    tick()
    if remaining_power & 1:
        target_index = multiply_power_nodes(target_index, current_base)
    remaining_power //= 2
    if remaining_power:
        current_base = multiply_power_nodes(current_base, current_base)
assert POWER_NODES[target_index]["exponent"] == DELTA_LENGTH
TARGET_REMAINDER = POWER_RESIDUES[target_index]
TARGET_VECTOR = cp_remainder_vector(TARGET_REMAINDER)
assert cp_from_a_entries(TARGET_VECTOR) == TARGET_REMAINDER
TARGET_EXPRESSION = POWER_NODES[target_index]["expression"]
TARGET_COFACTOR_EXPRESSION = POWER_NODES[target_index]["cofactorExpression"]

emit("ONE_FIXED_ACTUAL_LENGTH_SUPPORT_VBAR_TARGET_AND_FULL_COFACTOR_DAG_RETURNED",
     fixedActualLength=DELTA_LENGTH,
     literalTargetRule="(S*Vbar)^actualFiniteLength; zero_length_means_one",
     literalBase=cp_poly_profile(TARGET_BASE),
     actualOldSupport=bprofile(SUPPORT),
     actualVbar=cp_poly_profile(VBAR), actualVden=bprofile(VDEN),
     actualTargetRemainder=cp_poly_profile(TARGET_REMAINDER),
     targetPowerNode=target_index,
     targetExpressionNode=TARGET_EXPRESSION,
     targetCofactorExpressionNode=TARGET_COFACTOR_EXPRESSION,
     completePowerDAG=POWER_NODES,
     allExpressionNodesSoFar=EXPRESSION_NODES,
     noPreliminaryOneAttemptOrAlternativePower=True,
     noNormOfVInverted=True,
     allMonicCofactorIdentitiesRetained=True,
     actualRuntimePolynomialLeafCount=len(EXPRESSION_VALUES),
     completePolynomialLeavesRetainedInMemory=True,
     runtimeCoefficientValuesPrinted=False,
     statistics=dict(STAT))

# Exactly one triangular member solve. A nonzero remainder ends this target.
SOLUTION = []
MEMBER_DIVISIONS = []
for row in range(3):
    residual = TARGET_VECTOR[row]
    for j in range(row):
        residual = residual-BASIS[j]["vector"][row]*SOLUTION[j]
    quotient, remainder = adivrem(residual, DIAGONALS[row])
    assert quotient*DIAGONALS[row]+remainder == residual
    record = {
        "row": row, "actualDividend": a_profile(residual),
        "actualDivisor": a_profile(DIAGONALS[row]),
        "actualQuotient": a_profile(quotient),
        "actualRemainder": a_profile(remainder)}
    MEMBER_DIVISIONS.append(record)
    STAT["singleMemberDivisionReturns"] += 1
    if remainder:
        emit("FINAL_UNRESOLVED_GENERAL_ORIGINAL45_SINGLE_LENGTH_TARGET_NOT_MEMBER",
             originalSourceCount=15, originalColumnCount=45,
             actualFiniteLength=DELTA_LENGTH,
             uniqueTargetRule="(S*Vbar)^actualFiniteLength",
             completeTargetPowerDAG=POWER_NODES,
             fullExpressionDAG=EXPRESSION_NODES,
             completedMemberDivisions=MEMBER_DIVISIONS,
             firstNonzeroMemberRemainder=record,
             hermiteColumnOperationDAGSha256=COLUMN_DAG_SHA,
             noAlternativePowerSourceOrderOrAlgorithm=True,
             noClaimThatOriginalPhysicalGraphHasASolution=True,
             originalGeneralGraphNotDeclaredEmpty=True,
             allUnknownXandAChiAndTZeroFibresRetained=True,
             ordinaryISPStillOpen=True,
             statistics=dict(STAT))
        sys.exit(0)
    SOLUTION.append(quotient)

SOLVED_VECTOR = (AP(), AP(), AP())
FINAL_COLUMN_TAGS = {}
for j in range(3):
    SOLVED_VECTOR = vector_add(
        SOLVED_VECTOR, vector_scale(SOLUTION[j], BASIS[j]["vector"]))
    FINAL_COLUMN_TAGS = tag_linear(
        AP(1), FINAL_COLUMN_TAGS, SOLUTION[j], BASIS[j]["tags"])
assert SOLVED_VECTOR == TARGET_VECTOR
assert evaluate_original_column_tags(FINAL_COLUMN_TAGS) == TARGET_VECTOR
STAT["fixedTargetReturns"] += 1

# Expanded ordinary base before any potentially large target power is unfolded.
A_TAGS = [CP() for _ in range(15)]
Q_HERMITE = CP()
for column_index, multiplier in sorted(FINAL_COLUMN_TAGS.items()):
    source_index, zpower = COLUMN_IDS[column_index]
    scalar = CP(a_to_brat(multiplier))
    A_TAGS[source_index] = A_TAGS[source_index]+scalar*(ZZ**zpower)
    Q_HERMITE = Q_HERMITE-scalar*COLUMN_QUOTIENTS[column_index]
eqc(sumc(A_TAGS[i]*FNUM[i] for i in range(15))+Q_HERMITE*MBAR,
    TARGET_REMAINDER)
STAT["expandedOriginalBaseReturns"] += 1

RATIONAL_TAGS = [
    A_TAGS[i]*CP(JM)+Q_HERMITE*MBAR_ORDINARY_TAGS[i]
    for i in range(15)]
eqc(sumc(RATIONAL_TAGS[i]*FNUM[i] for i in range(15)),
    TARGET_REMAINDER*CP(JM))
STAT["expandedOriginalBaseReturns"] += 1

def bivariate_pure_x(value):
    value = bpoly(value)
    data = value.to_dict()
    assert all(int(exponent[1]) == 0 for exponent in data), (
        "an A denominator survived actual ordinary base formation",
        bprofile(value))
    degree_x = max((int(exponent[0]) for exponent in data), default=-1)
    row = {int(exponent[0]): coefficient for exponent, coefficient in data.items()}
    result = fmpq_poly([row.get(i, fmpq(0)) for i in range(degree_x+1)])
    assert u_to_bivar(result) == value
    return result

DCLEAR = UO
for multiplier in RATIONAL_TAGS:
    for coefficient in multiplier.c:
        actual_x_denominator = bivariate_pure_x(coefficient.d)
        assert actual_x_denominator
        DCLEAR = lcm_x(DCLEAR, actual_x_denominator)
assert DCLEAR
DCLEAR_BIV = u_to_bivar(DCLEAR)
ORDINARY_TAGS = [multiplier*CP(DCLEAR_BIV) for multiplier in RATIONAL_TAGS]
assert all(coefficient.d == BONE
           for multiplier in ORDINARY_TAGS for coefficient in multiplier.c)
ACTUAL_BASE_TARGET = TARGET_REMAINDER*CP(DCLEAR_BIV*JM)
eqc(sumc(ORDINARY_TAGS[i]*FNUM[i] for i in range(15)), ACTUAL_BASE_TARGET)
STAT["actualPureXClearingReturns"] += 1

# Return the complete expanded base through ACTUAL original NUM and DEN.
# Variable substitution adds denominator powers, hence each original DEN
# must divide the SAME group's actual scaled DEN; this is returned literally.
DEN_QUOTIENTS = []
NUM_MULTIPLIERS, RAW_MULTIPLIERS = [], []
for i in range(15):
    quotient = bexact(FDEN[i], ORIGINAL_DEN[i])
    assert quotient*ORIGINAL_DEN[i] == FDEN[i]
    DEN_QUOTIENTS.append(quotient)
    back_multiplier = cp_scale_variable(ORDINARY_TAGS[i], BRat(H))
    numerator_multiplier = back_multiplier*CP(quotient)
    raw_multiplier = numerator_multiplier*CP(ORIGINAL_DEN[i])
    assert raw_multiplier == back_multiplier*CP(FDEN[i])
    eqc(RAW[i]*CP(ORIGINAL_DEN[i]), ORIGINAL_NUM[i])
    eqc(raw_multiplier*RAW[i], numerator_multiplier*ORIGINAL_NUM[i])
    NUM_MULTIPLIERS.append(numerator_multiplier)
    RAW_MULTIPLIERS.append(raw_multiplier)
BACK_BASE_TARGET = cp_scale_variable(ACTUAL_BASE_TARGET, BRat(H))
eqc(sumc(NUM_MULTIPLIERS[i]*ORIGINAL_NUM[i] for i in range(15)),
    BACK_BASE_TARGET)
eqc(sumc(RAW_MULTIPLIERS[i]*RAW[i] for i in range(15)),
    BACK_BASE_TARGET)
STAT["actualOriginalRawReturns"] += 2
eqq(sumq(Quad(RAW_MULTIPLIERS[i])*RAW_QUAD[i] for i in range(15)),
    Quad(BACK_BASE_TARGET))
STAT["actualFreeQuadraticReturns"] += 1

# The actual monic source is also returned through the original fifteen RAW.
MONIC_RAW_TAGS = [
    cp_scale_variable(MBAR_ORDINARY_TAGS[i]*CP(FDEN[i]), BRat(H))
    for i in range(15)]
eqc(sumc(MONIC_RAW_TAGS[i]*RAW[i] for i in range(15)),
    M3*CP(JM*(H**3)))
eqq(sumq(Quad(MONIC_RAW_TAGS[i])*RAW_QUAD[i] for i in range(15)),
    Quad(M3*CP(JM*(H**3))))
STAT["actualOriginalRawReturns"] += 1
STAT["actualFreeQuadraticReturns"] += 1

BASE_CERTIFICATE = {
    "sourceCount": 15, "originalColumnCount": 45,
    "zeroRecoveryIndices": ZERO_RECOVERY_INDICES,
    "actualH": bprofile(H), "actualJM": bprofile(JM),
    "actualFiniteLength": DELTA_LENGTH,
    "actualQQxClearingPolynomial": profile(DCLEAR),
    "actualTargetRemainder": cp_poly_profile(TARGET_REMAINDER),
    "expandedOrdinaryBaseTarget": cp_poly_profile(ACTUAL_BASE_TARGET),
    "backSubstitutedActualRawTarget": cp_poly_profile(BACK_BASE_TARGET),
    "allThreeMemberDivisions": MEMBER_DIVISIONS,
    "original45ColumnMultipliers": tag_profile(FINAL_COLUMN_TAGS),
    "monicCofactorBeforeJM": cp_profile(Q_HERMITE),
    "actualFifteenTags": [
        {"index": i, "label": LABELS[i],
         "actualScaledNumerator": cp_poly_profile(FNUM[i]),
         "actualScaledDenominator": bprofile(FDEN[i]),
         "actualOriginalNumerator": cp_poly_profile(ORIGINAL_NUM[i]),
         "actualOriginalDenominator": bprofile(ORIGINAL_DEN[i]),
         "exactDenominatorRatio": bprofile(DEN_QUOTIENTS[i]),
         "ordinaryZMultiplier": cp_poly_profile(ORDINARY_TAGS[i]),
         "ordinaryOriginalNUMMultiplier": cp_poly_profile(NUM_MULTIPLIERS[i]),
         "ordinaryOriginalRAWMultiplier": cp_poly_profile(RAW_MULTIPLIERS[i]),
         "nonzero": bool(ORDINARY_TAGS[i])}
        for i in range(15)],
    "expandedIdentity": "sum Li*fi=DCLEAR*JM*actual_target_remainder",
    "actualNUMIdentity": "sum NUMmult_i*original_NUMi=same_back_target",
    "actualDENRAWIdentity": "sum RAWmult_i*RAWi=same_back_target",
    "actualFreeQuadIdentityReturned": True,
    "monicActualRAWIdentity": "sum monic_RAWtags_i*RAWi=JM*H^3*M3",
}
BASE_CERTIFICATE_SHA = hashlib.sha256(json.dumps(
    BASE_CERTIFICATE, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("EXPANDED_ORIGINAL45_BASE_ALL_FIFTEEN_NUM_DEN_RAW_FREE_QUAD_RETURNED",
     certificate=BASE_CERTIFICATE, certificateSha256=BASE_CERTIFICATE_SHA,
     actualGenericQQxDenominatorsAllCleared=True,
     noUnknownPureXFactorDeclaredUnit=True,
     statistics=dict(STAT))

# Build all FINAL ordinary fifteen-source multiplier expressions.
# The only unexpanded object is the complete polynomial cofactor Q_T DAG.
DX_EXPRESSION = expression_leaf(CP(DCLEAR_BIV), "actual_Dclear_x")
JM_EXPRESSION = expression_leaf(CP(JM), "actual_old_unit_JM")
REMAINDER_EXPRESSION = POWER_NODES[target_index]["residueLeaf"]
FINAL_TARGET_EXPRESSION = expression_binary(
    "multiply", expression_binary("multiply", DX_EXPRESSION, JM_EXPRESSION),
    TARGET_EXPRESSION)
FINAL_MULTIPLIER_EXPRESSIONS = []
ORIGINAL_NUM_DEN_DAG = []
for i in range(15):
    li = expression_leaf(ORDINARY_TAGS[i], "expanded_L_"+str(i))
    bi = expression_leaf(MBAR_ORDINARY_TAGS[i], "actual_Mbar_B_"+str(i))
    ordinary_multiplier = expression_binary(
        "add", li, expression_binary(
            "multiply", expression_binary(
                "multiply", DX_EXPRESSION, TARGET_COFACTOR_EXPRESSION), bi))
    FINAL_MULTIPLIER_EXPRESSIONS.append(ordinary_multiplier)
    di_leaf = expression_leaf(CP(FDEN[i]), "actual_scaled_den_"+str(i))
    ratio_leaf = expression_leaf(
        CP(DEN_QUOTIENTS[i]), "actual_scaled_den_over_original_den_"+str(i))
    ORIGINAL_NUM_DEN_DAG.append({
        "sourceIndex": i, "sourceLabel": LABELS[i],
        "scaledNUMMultiplierExpression": ordinary_multiplier,
        "scaledRAWMultiplierExpression": expression_binary(
            "multiply", ordinary_multiplier, di_leaf),
        "originalNUMMultiplierBeforeZequalsHchi": expression_binary(
            "multiply", ordinary_multiplier, ratio_leaf),
        "backSubstitution": "Z=H*chi",
        "actualOriginalDEN": bprofile(ORIGINAL_DEN[i]),
        "actualScaledDEN": bprofile(FDEN[i]),
        "actualRatioReturned": bprofile(DEN_QUOTIENTS[i])})
FINAL_RULES = [
    {
        "id": "all_power_cofactors",
        "assertedByActualLocalMonicDivisions": True,
        "powerNodes": list(range(len(POWER_NODES))),
        "identity": "T=R_T+Mbar*Q_T",
        "targetExpression": TARGET_EXPRESSION,
        "remainderExpression": REMAINDER_EXPRESSION,
        "cofactorExpression": TARGET_COFACTOR_EXPRESSION,
    },
    {
        "id": "actual_expanded_base",
        "actualExpandedReturnSha256": BASE_CERTIFICATE_SHA,
        "identity": "sum Li*fi=DCLEAR*JM*R_T",
    },
    {
        "id": "actual_monic_original_source",
        "actualExpandedIdentityReturned": True,
        "identity": "sum Bi*fi=JM*Mbar",
        "actualOldClearing": bprofile(JM),
    },
    {
        "id": "full_target_original_fifteen",
        "uses": ["all_power_cofactors", "actual_expanded_base",
                 "actual_monic_original_source"],
        "identity": "sum (Li+DCLEAR*Q_T*Bi)*fi=DCLEAR*JM*T",
        "sourceCount": 15,
        "multiplierExpressions": FINAL_MULTIPLIER_EXPRESSIONS,
        "targetExpression": FINAL_TARGET_EXPRESSION,
    },
    {
        "id": "all_actual_NUM_DEN_RAW_Quad_and_original_scale",
        "uses": ["full_target_original_fifteen"],
        "actualSourceMappings": ORIGINAL_NUM_DEN_DAG,
        "variableChange": "Z=H*chi",
        "actualVIdentity": "Vbar(H*chi)=dV*V(chi)=dV*t^2",
        "literalOriginalTarget": "DCLEAR*JM*(S*dV*t^2)^DeltaLength",
        "ruleType": "actual restored RAW return plus formal ordinary recovery",
        "unnormalizedRecoveryProof":
            "input section 12, explicit finite telescoping rules, "
            "622039513400e6f72bcdce7779da3676eecdbf98 equations (26)-(30)",
        "lowSourceErrors":
            "f,epsilon,zeta,Delta,E0,N0,E1,P2 with their full source multipliers",
        "finiteDAGTransport":
            "Delta(UV)=U Delta(V)+Vstar Delta(U); "
            "each actual polynomial leaf uses the finite monomial difference",
        "rhoScaleDescent":
            "c8549ba463f751b48af46820099720e0000ec91a: "
            "free basis (1,rho), rho^2=kappa; take the constant coefficient",
        "unnormalizedGramErrorsReexpandedByThisProgram": False,
        "noSelectedRhoOrTRoot": True,
    },
]
STAT["finalOrdinaryDAGReturns"] += len(FINAL_RULES)

# Only the already globally paid pure-x c factor is removed.
COVER, KPAID = DCLEAR, UO
PAID_REMOVALS = []
while int(COVER.degree()) > 0:
    tick()
    common = COVER.gcd(2*xp-1)
    if int(common.degree()) <= 0:
        break
    previous = COVER
    COVER = exact(COVER, common)
    KPAID = KPAID*common
    assert previous == common*COVER
    PAID_REMOVALS.append(profile(common))
assert COVER and KPAID*COVER == DCLEAR
paid_den_biv(u_to_bivar(KPAID))
assert set(EXPRESSION_VALUES) == {
    entry["id"] for entry in EXPRESSION_NODES
    if entry["kind"] == "ordinary_polynomial_leaf"}
FULL_CERTIFICATE = {
    "actualRuntimePolynomialLeafCount": len(EXPRESSION_VALUES),
    "completeRuntimeColumnValueCount": len(COLUMN_VALUES),
    "allActualPolynomialAndColumnLeavesRetainedInMemory": True,
    "runtimeCoefficientValuesPrinted": False,
    "actualSourceCount": 15, "completeColumnCount": 45,
    "allSevenZeroLabelsRetained": ZERO_RECOVERY_INDICES,
    "actualOldSupport": bprofile(SUPPORT),
    "actualH": bprofile(H), "actualJM": bprofile(JM),
    "actualVbar": cp_poly_profile(VBAR), "actualVden": bprofile(VDEN),
    "actualFiniteLength": DELTA_LENGTH,
    "singleLiteralTarget": "(S*Vbar)^DeltaLength",
    "columnOperationDAGSha256": COLUMN_DAG_SHA,
    "actualExpandedBaseSha256": BASE_CERTIFICATE_SHA,
    "allExpressionNodes": EXPRESSION_NODES,
    "allPowerNodes": POWER_NODES,
    "allOrdinaryCompositionRules": FINAL_RULES,
    "actualPureXClearing": profile(DCLEAR),
    "onlyOldCRemoved": profile(KPAID),
    "remainingNecessaryPureXCover": profile(COVER),
    "exactClearingIdentity": "DCLEAR=KPAID*COVER",
    "literalFinalOriginalTarget": "KPAID*COVER*JM*(S*dV*t^2)^DeltaLength",
    "unexpandedHighPowerMultipliersClaimedExpanded": False,
    "allAChiTNilpotentThicknessRetained": True,
    "allUnknownPureXFibresRetained": True,
}
FULL_CERTIFICATE_SHA = hashlib.sha256(json.dumps(
    FULL_CERTIFICATE, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("FULL_FIXED_LENGTH_TARGET_ALL_FIFTEEN_ORDINARY_DAG_RAW_RETURNED",
     certificate=FULL_CERTIFICATE, certificateSha256=FULL_CERTIFICATE_SHA,
     paidCRemovalSteps=PAID_REMOVALS,
     exactMemberTargetReturned=True,
     expandedBaseAndCompleteFiniteOrdinaryPowerDAG=True,
     statistics=dict(STAT))

closed = int(COVER.degree()) == 0
emit("FINAL",
     status=("GENERAL_ORIGINAL_THREE_PLUS_TWO_FIFTEEN_SOURCE_ORDINARY_UNIT"
             if closed else
             "GENERAL_ORIGINAL_THREE_PLUS_TWO_NEW_NECESSARY_PURE_X_COVER"),
     originalGeneralFifteenSourceGraphExcluded=closed,
     sourceCount=15, all45ColumnsReturned=True,
     actualFiniteLength=DELTA_LENGTH,
     oneTargetRule="(S*Vbar)^actualFiniteLength",
     actualClearingPolynomial=profile(DCLEAR),
     removedOnlyOldC=profile(KPAID),
     completeNecessaryPureXCover=profile(COVER),
     literalFinalOrdinaryTarget="KPAID*COVER*JM*(S*dV*t^2)^DeltaLength",
     allActualNUMDENRAWFreeQuadAndMonicCofactorsReturned=True,
     columnOperationDAGSha256=COLUMN_DAG_SHA,
     expandedBaseSha256=BASE_CERTIFICATE_SHA,
     finalOrdinaryCertificateSha256=FULL_CERTIFICATE_SHA,
     noFactorizationOrFieldSelection=True,
     noNormVOrUnknownAChiHeadInverted=True,
     noAlternativeTargetPowerSourceOrAlgorithm=True,
     originalRecoveryMode="formal finite telescoping of every actual DAG leaf",
     originalRecoveryProof="input section 12 and cited complete low-source identities",
     rhoDescentMode="free (1,rho) constant coefficient; no chosen root",
     unnormalizedGramErrorsReexpandedByThisProgram=False,
     ordinaryISPStillOpen=True,
     statistics=dict(STAT))
