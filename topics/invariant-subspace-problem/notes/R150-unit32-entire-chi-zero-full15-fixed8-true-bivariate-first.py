#!/usr/bin/env python3
"""NEW FIRST: the entire original chi-zero face, with real QQ[x,A] fractions.

All fifteen original P/N/mean values are formed in the complete original
epsilon^3 TIMES delta^2 algebra over the free quadratic t^2=Vchi.
The physical coefficient field is exact QQ(x,A); its actual bivariate
denominators are paid only by c*A*pstar*J*(x*c-2*A).
No leading A coefficient, x, 3*x-2 or Gamma is inverted in that model.

After all fifteen values and their actual NUM/DEN return, scan the fixed
eight whole numerators in QQ(x)[A]. The single target is S^degree(gcd),
where S=c*A*pstar*J*L*GammaStar*num(Vchi).
GammaStar is paid by the entire original Gamma-zero ordinary exclusion;
num(Vchi) is paid only by the original t unit and the genuine P2 relation.
All QQ(x) denominators from Euclid are actually cleared into a pure-x
necessary factor. Only the already-paid c=2*x-1 is removed from it.

Absolute 120 seconds / 1 GiB, outer 135 seconds, include every definition,
import and input construction. No source import, old entry, factorization,
field evaluation, chosen square root, AST, pilot or pre-execution.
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
     newGoal="ENTIRE_CHI_ZERO_FULL_FIFTEEN_REAL_BIVARIATE_ORIGINAL_FIXED_EIGHT_QQX_A",
     mathematicalInvocation=1,
     exactFace="chi=0 in the original all-unit rank-five 3+2 graph",
     physicalCoefficientField="QQ(x,A) WITH ACTUAL BIVARIATE NUM/DEN",
     freeQuadraticAlgebra="t^2=Vchi; both coefficients retained",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     originalSourceCount=15, fixedActiveSourceCount=8,
     baseParameter="x", polynomialParameter="A",
     literalTargetRule="S^degree(whole fixed-eight numerator gcd in QQ(x)[A])",
     pureXPaidRemoval="only c=2*x-1",
     python=sys.version.split()[0], dependency="python-flint",
     noOldMathematicalEntryInvoked=True, noPreExecutionOrPilot=True,
     coefficientPayloadPrinted=False)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
CTX = fmpq_mpoly_ctx.get(("x", "A"), "lex")
XV, AV = CTX.gens()
BONE, BZERO = CTX.constant(1), CTX.constant(0)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactBivariateProducts": 0, "exactPolynomialProducts": 0,
    "paidPhysicalDenominatorReturns": 0, "physicalDefinitionReturns": 0,
    "allOriginalValuesFormed": 0, "originalOddCoefficientReturns": 0,
    "restoredZeroReturns": 0, "actualNumeratorDenominatorReturns": 0,
    "ordinaryConversionReturns": 0, "originalSourceScans": 0,
    "labelledGcdReturns": 0, "ordinaryPolynomialDivisions": 0,
    "fixedTargetReturns": 0, "actualPureXClearingReturns": 0,
    "actualOriginalRawReturns": 0, "actualFreeQuadraticReturns": 0,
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

# BEGIN EXACT ARITHMETIC CLASS TEXT REUSE, IDENTIFIER RENAMING ONLY.
# Source blob 90eae73f81c42e6d44aae60e6c737d973e5f2cbb lines 102-167.
# Renamings: Rat->BRat, poly->bpoly, exact->bexact, ONE->BONE, ZERO->BZERO.
# No old physical definition, target, factorization or entry point is copied.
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

# END IDENTIFIER-RENAMED BIVARIATE ARITHMETIC CLASS.

def br_profile(value):
    value = BRat(value)
    return {"numerator": bprofile(value.n), "denominator": bprofile(value.d)}

def sumbr(values):
    return sum(values, BRat())

def eqb(left, right):
    assert BRat(left) == BRat(right)
    STAT["physicalDefinitionReturns"] += 1

# Entire chi-zero recovery: A is an actual second parameter, not a root.
xx, AA = BRat(XV), BRat(AV)
cc = 2*xx-1
JJ = cc*(1-xx)-AA
pp = xx*cc**2-2*(3*xx-2)*AA
vv = 2*xx**2*cc-2*(3*xx-1)*AA
bb = 2*xx**2*(3-4*xx)+6*cc*AA
aa = 1-bb
LL = xx*cc-2*AA
GAMMA = 2*pp*(3*xx-1)-AA
KK = pp/2-pp*xx*cc/AA
DD = -(AA*cc*(pp-3*xx)+2*pp*xx*cc**2+6*AA**2*xx)/(2*AA*JJ)
FF = (1-xx)*DD-KK+AA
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
CV = cc*(vv-pp)
EVEN_P2 = AA*ZG+(AA-cc/2)*WW+pp*AA*DD-3*xx*pp**2
VSTAR = -EVEN_P2/CV

eqb(pp, xx-bb-vv)
eqb(AA, xx**2-bb/2-vv)
eqb(LL, vv-pp)
eqb(pp-xx*cc**2+2*(3*xx-2)*AA, 0)
eqb(JJ, cc*(1-xx)-AA)
eqb(KK, (1-xx)*DD-FF+AA)
eqb(Ho, 0)
eqb(Lo, 0)
eqb(DELTA, 0)
eqb(EVEN_P2+CV*VSTAR, 0)
eqb(GAMMA, cc**2*(2*xx*(3*xx-1)-9*AA))

PHYSICAL_UNIT_FACTORS = [
    ("c", cc), ("A", AA), ("pstar", pp), ("J0_on_chi_zero", JJ),
    ("L_equals_v_minus_p", LL)]
PHYSICAL_SUPPORT = BONE
for label, value in PHYSICAL_UNIT_FACTORS:
    assert value and value.d == BONE, ("nonpolynomial purported unit", label)
    PHYSICAL_SUPPORT = PHYSICAL_SUPPORT*value.n
assert PHYSICAL_SUPPORT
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
        common = remaining.gcd(PHYSICAL_SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        next_remaining = bexact(remaining, common)
        assert common*next_remaining == remaining
        remaining = next_remaining
        returned_product = returned_product*common
    assert returned_product*remaining == denominator
    assert int(remaining.total_degree()) == 0, (
        "unpaid actual bivariate physical denominator", bprofile(remaining))
    PAID_CACHE.add(key)
    STAT["paidPhysicalDenominatorReturns"] += 1

def paid(value):
    value = BRat(value)
    paid_den_biv(value.d)
    return value

for value in [
    xx, AA, cc, JJ, pp, vv, bb, aa, LL, GAMMA, KK, DD, FF,
    hh, ee, kk, jj, MM, ss, WW, ZG, Ho, Lo, DELTA, CV, VSTAR]:
    paid(value)

V_NUM, V_DEN = VSTAR.n, VSTAR.d
assert V_NUM
paid_den_biv(V_DEN)
assert GAMMA and GAMMA.d == BONE
# Gamma is paid by 4039's entire original Gamma-zero ordinary exclusion.
# V_NUM is paid by the actual P2 relation and published original t unit.
# Neither is inverted in this physical model or in the free Quad formation.
SUPPORT = PHYSICAL_SUPPORT*GAMMA.n*V_NUM
assert SUPPORT
PURE_X_PAID_SUPPORT = 2*xp-1

class Quad:
    """Entire free QQ(x,A)[t]/(t^2-VSTAR), with both true coefficients."""
    def __init__(self, left=0, right=None):
        if isinstance(left, Quad) and right is None:
            self.c = left.c
        else:
            self.c = (BRat(left), BRat() if right is None else BRat(right))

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
        assert int(other.c[0].n.total_degree()) == 0
        assert int(other.c[0].d.total_degree()) == 0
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
    return {"constant": br_profile(value.c[0]),
            "tCoefficient": br_profile(value.c[1])}

tt = Quad(0, 1)
ww = Quad()
qq = Quad(0, cc-2*AA)
rr = Quad(0, 2*AA)
ll = Quad(0, cc)
eqq(tt*tt, Quad(VSTAR))
eqq(ww, Quad())
eqq(qq, tt*(cc-2*AA))
eqq(rr, tt*(2*AA))
eqq(ll, tt*cc)

# BEGIN BYTE-IDENTICAL COMPLETE Loc/ORIGINAL FIVE-ROW SOURCE BLOCK.
# Source blob 1ec2effdff563ae4b38207f34b6932251bf58d53 lines 455-582.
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
# END BYTE-IDENTICAL ORIGINAL SOURCE BLOCK.

emit("ALL_FIFTEEN_TRUE_CHI_ZERO_FREE_QUADRATIC_ORIGINAL_VALUES_FORMED",
     originalSourceCount=15, sourceOrder=LABELS,
     coefficientField="QQ(x,A) WITH REAL BIVARIATE DENOMINATORS",
     exactOriginalAlgebra="epsilon^3=0 TIMES delta^2=0",
     exactFreeQuadratic="t^2=Vchi; complete 1,t basis retained",
     allFifteenProfiles=[
         {"index": i, "label": LABELS[i], **qprofile(RAW_QUAD[i])}
         for i in range(15)],
     Vchi=br_profile(VSTAR), actualP2Head=br_profile(CV),
     physicalDenominatorSupport=bprofile(PHYSICAL_SUPPORT),
     physicalUnitFactors=[
         {"label": label, **br_profile(value)}
         for label, value in PHYSICAL_UNIT_FACTORS],
     originalGammaUnit=bprofile(GAMMA.n),
     actualVNumerator=bprofile(V_NUM), actualVDenominator=bprofile(V_DEN),
     literalPaidSupport=bprofile(SUPPORT),
     noGammaOrVNumeratorInvertedInPhysicalFormation=True,
     noXOrLeadingAHeadDeclaredUnit=True, statistics=dict(STAT))
STAT["allOriginalValuesFormed"] += 15

RAW, NUM, DEN = [], [], []
for i, value in enumerate(RAW_QUAD):
    eqb(value.c[1], 0)
    STAT["originalOddCoefficientReturns"] += 1
    raw = value.c[0]
    paid(raw)
    assert BRat(raw.n, raw.d) == raw
    assert raw*BRat(raw.d) == BRat(raw.n)
    RAW.append(raw)
    NUM.append(raw.n)
    DEN.append(raw.d)
    STAT["actualNumeratorDenominatorReturns"] += 1
ZERO_RECOVERY_INDICES = [0, 1, 2, 5, 6, 10, 11]
ACTIVE_INDICES = [3, 4, 7, 8, 9, 12, 13, 14]
assert sorted(ZERO_RECOVERY_INDICES+ACTIVE_INDICES) == list(range(15))
for i in ZERO_RECOVERY_INDICES:
    eqb(RAW[i], 0)
    STAT["restoredZeroReturns"] += 1
assert len(NUM) == len(DEN) == len(RAW) == 15
emit("ALL_FIFTEEN_REAL_BIVARIATE_NUM_DEN_ODD_ZERO_AND_SEVEN_ZERO_ROWS_RETURNED",
     sourceCount=15, oddCoefficientReturnCount=15,
     zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     fixedEightOrder=ACTIVE_INDICES,
     allFifteenActualPairs=[
         {"index": i, "label": LABELS[i],
          "actualNumerator": bprofile(NUM[i]),
          "actualDenominator": bprofile(DEN[i])}
         for i in range(15)],
     denominatorSupport=bprofile(PHYSICAL_SUPPORT),
     literalPaidSupport=bprofile(SUPPORT),
     bothVariablesRetainedInActualNUMandDEN=True,
     noLeadingACoefficientOrUnknownPureXUnit=True,
     fullOriginalT1SquareAndOddJetsRetained=True,
     statistics=dict(STAT))

# Only now convert whole numerators to QQ(x)[A]. Inverses introduced by
# this coefficient field are not physical units and must be cleared later.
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

# END BYTE-IDENTICAL QQ(x) Rat CLASS.

# BEGIN KP CLASS TEXT REUSE FROM 1ec2... lines 155-229.
# Only KP->AP and its two descriptive strings change; arithmetic is identical.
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

# END IDENTIFIER-RENAMED QQ(x)[A] ARITHMETIC CLASS.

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

ANUM = [a_from_bivar(value) for value in NUM]
ADEN = [a_from_bivar(value) for value in DEN]
ASUPPORT = a_from_bivar(SUPPORT)
for i in range(15):
    assert a_to_bivar(ANUM[i]) == NUM[i]
    assert a_to_bivar(ADEN[i]) == DEN[i]
    STAT["ordinaryConversionReturns"] += 2
assert a_to_bivar(ASUPPORT) == SUPPORT
STAT["ordinaryConversionReturns"] += 1
MAX_ACTIVE_A_DEGREE = max(ANUM[i].degree() for i in ACTIVE_INDICES)
emit("ALL_WHOLE_NUMERATORS_CONVERTED_TO_QQX_A_WITH_ACTUAL_BIVARIATE_DEN_RETAINED",
     allFifteenConversionReturns=15, allDenominatorConversionReturns=15,
     literalSupportConversionReturned=True,
     fixedEightOrder=ACTIVE_INDICES,
     maxActualActiveADegree=MAX_ACTIVE_A_DEGREE,
     allSourceProfiles=[
         {"index": i, "label": LABELS[i], "Adegree": ANUM[i].degree(),
          "actualNumerator": bprofile(NUM[i]),
          "actualDenominator": bprofile(DEN[i])}
         for i in range(15)],
     noAHeadZeroFibreRemoved=True,
     pureXCoefficientFieldDenominatorsNotDeclaredPaid=True,
     statistics=dict(STAT))

def labelled_sum(tags):
    assert len(tags) == 15
    return suma(tags[i]*ANUM[i] for i in range(15))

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

GCD, GCD_TAGS = AP(), [AP() for _ in range(15)]
for scan_position, original_index in enumerate(ACTIVE_INDICES):
    tick()
    current = ANUM[original_index]
    if not current:
        pass
    elif not GCD:
        leading = current[current.degree()]
        GCD = current/leading
        GCD_TAGS[original_index] = AP(Rat(1)/leading)
    elif GCD.degree() == 0:
        assert GCD == AP(1)
        quotient, remainder = adivrem(current, GCD)
        assert not remainder
    else:
        next_gcd, left_multiplier, right_multiplier = axgcd(GCD, current)
        GCD_TAGS = [left_multiplier*value for value in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = next_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_EIGHT_QQX_A_ALL_FIFTEEN_ORIGINAL_GCD_TAGS_RETURNED",
         scanPosition=scan_position, originalIndex=original_index,
         originalLabel=LABELS[original_index],
         currentWholeNumerator=bprofile(NUM[original_index]),
         wholeGcd=a_profile(GCD),
         allFifteenMultiplierProfiles=[
             {"index": i, "label": LABELS[i], **a_profile(GCD_TAGS[i])}
             for i in range(15)],
         physicalDenominatorsOnlyActualFiveBivariateUnits=True,
         noUnknownPureXOrLeadingAHeadDeclaredUnit=True,
         statistics=dict(STAT))

assert STAT["originalSourceScans"] == 8
if not GCD:
    emit("FINAL_UNRESOLVED_CHI_ZERO_ALL_EIGHT_ORIGINAL_SOURCES_ZERO",
         sourceCount=15, fixedEightOrder=ACTIVE_INDICES,
         allActualBivariateNUMandDENRetained=True,
         allUnknownXAndAZeroFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

TARGET_POWER = GCD.degree()
assert 0 <= TARGET_POWER <= MAX_ACTIVE_A_DEGREE
TARGET = ASUPPORT**TARGET_POWER
TARGET_QUOTIENT, TARGET_REMAINDER = adivrem(TARGET, GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
emit("ONE_FIXED_ACTUAL_BIVARIATE_SUPPORT_TO_WHOLE_GCD_DEGREE_TARGET",
     fixedExponent=TARGET_POWER, wholeGcd=a_profile(GCD),
     literalPaidSupport=bprofile(SUPPORT),
     actualTarget=bprofile(a_to_bivar(TARGET)),
     quotient=a_profile(TARGET_QUOTIENT),
     remainder=a_profile(TARGET_REMAINDER),
     singleTargetAttempt=True, noAlternativeSourceHeadPowerOrOrder=True,
     statistics=dict(STAT))
if TARGET_REMAINDER:
    emit("FINAL_UNRESOLVED_CHI_ZERO_FIXED_SUPPORT_TARGET",
         sourceCount=15, fixedEightOrder=ACTIVE_INDICES,
         necessaryWholeGcd=a_profile(GCD),
         allFifteenGcdMultiplierProfiles=[
             {"index": i, "label": LABELS[i], **a_profile(GCD_TAGS[i])}
             for i in range(15)],
         fixedExponent=TARGET_POWER,
         actualRemainder=a_profile(TARGET_REMAINDER),
         allUnknownXAndAZeroFibresRetained=True,
         allActualBivariateNUMandDENRetained=True,
         noExtraFactorOrPowerSearch=True, noExistenceOrEmptinessClaim=True,
         generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
         statistics=dict(STAT))
    sys.exit(0)

RATIONAL_TAGS = [TARGET_QUOTIENT*value for value in GCD_TAGS]
assert labelled_sum(RATIONAL_TAGS) == TARGET
STAT["fixedTargetReturns"] += 1

# Actual QQ(x) coefficients are cleared into one real pure-x polynomial.
# No factor of this clearing polynomial is declared paid from generic rank.
DCLEAR = UO
for value in RATIONAL_TAGS:
    for coefficient in value.c:
        DCLEAR = lcm_x(DCLEAR, coefficient.d)
assert DCLEAR
AORDINARY = [AP(DCLEAR)*value for value in RATIONAL_TAGS]
assert all(coefficient.d == UO
           for value in AORDINARY for coefficient in value.c)
assert labelled_sum(AORDINARY) == AP(DCLEAR)*TARGET
ORDINARY = [a_to_bivar(value) for value in AORDINARY]
LITERAL_TARGET = u_to_bivar(DCLEAR)*(SUPPORT**TARGET_POWER)
assert a_to_bivar(AP(DCLEAR)*TARGET) == LITERAL_TARGET
assert sum((ORDINARY[i]*NUM[i] for i in range(15)), BZERO) == LITERAL_TARGET
STAT["actualPureXClearingReturns"] += 1

RAW_ORDINARY = [ORDINARY[i]*DEN[i] for i in range(15)]
for i in range(15):
    assert BRat(DEN[i])*RAW[i] == BRat(NUM[i])
    assert BRat(RAW_ORDINARY[i])*RAW[i] == BRat(ORDINARY[i]*NUM[i])
assert sumbr(BRat(RAW_ORDINARY[i])*RAW[i] for i in range(15)) == BRat(LITERAL_TARGET)
STAT["actualOriginalRawReturns"] += 1
eqq(sumq(Quad(BRat(RAW_ORDINARY[i]))*RAW_QUAD[i] for i in range(15)),
    Quad(BRat(LITERAL_TARGET)))
STAT["actualFreeQuadraticReturns"] += 1

# Only c=2*x-1 is removed from the necessary pure-x polynomial.
# In particular, x and any leading-A factor such as 3*x-2 remain unpaid here.
COVER, KPAID = DCLEAR, UO
PAID_REMOVALS = []
while int(COVER.degree()) > 0:
    tick()
    common = COVER.gcd(PURE_X_PAID_SUPPORT)
    if int(common.degree()) <= 0:
        break
    old_cover = COVER
    COVER = exact(COVER, common)
    KPAID = KPAID*common
    assert old_cover == common*COVER
    PAID_REMOVALS.append(profile(common))
assert KPAID*COVER == DCLEAR
paid_den_biv(u_to_bivar(KPAID))

certificate = {
    "sourceCount": 15, "fixedEightOrder": ACTIVE_INDICES,
    "zeroRecoveryIndices": ZERO_RECOVERY_INDICES,
    "allOddCoefficientsReturnedZero": True,
    "actualPhysicalCoefficientField": "QQ(x,A)",
    "actualPhysicalDenominatorSupport": bprofile(PHYSICAL_SUPPORT),
    "originalGammaUnit": bprofile(GAMMA.n),
    "actualVNumerator": bprofile(V_NUM), "actualVDenominator": bprofile(V_DEN),
    "literalPaidSupport": bprofile(SUPPORT),
    "wholeGcd": a_profile(GCD), "fixedExponent": TARGET_POWER,
    "actualPureXClearingPolynomial": profile(DCLEAR),
    "onlyPaidCPartRemoved": profile(KPAID),
    "necessaryWholePureXCover": profile(COVER),
    "literalOrdinaryTarget": bprofile(LITERAL_TARGET),
    "allFifteenOriginalSourceTags": [
        {"index": i, "label": LABELS[i],
         "actualNumerator": bprofile(NUM[i]),
         "actualBivariateDenominator": bprofile(DEN[i]),
         "ordinaryNumeratorMultiplier": bprofile(ORDINARY[i]),
         "ordinaryRawMultiplier": bprofile(RAW_ORDINARY[i]),
         "nonzero": bool(ORDINARY[i])}
        for i in range(15)],
    "exactNumeratorIdentity": "sum Li(x,A)*NUMi(x,A)=DCLEAR(x)*S(x,A)^degree(gcd_A)",
    "exactActualDenominatorIdentity": "sum Li(x,A)*DENi(x,A)*RAWi=same literal target",
    "exactFreeQuadIdentity": "same identity in the whole original t^2=Vchi algebra",
    "actualClearingFactorIdentity": "DCLEAR=KPAID*COVER; only c removed",
    "completeOriginalModelErrors": "f,chi,Delta,P1,N1,E0,N0,P2 and actual J-unit cover",
    "allUnknownXAndLeadingAHeadFibresRetained": True,
    "noChosenRootOrUnpaidHead": True,
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_BIVARIATE_DEN_PURE_X_CLEARING_RAW_QUAD_RETURNED",
     certificate=certificate, certificateSha256=certificate_sha,
     paidCRemovalSteps=PAID_REMOVALS,
     noXGammaAHeadInvertedInPhysicalConstruction=True,
     genericQQXDenominatorsActuallyCleared=True,
     statistics=dict(STAT))

closed = int(COVER.degree()) == 0
assert COVER
emit("FINAL",
     status=("ENTIRE_CHI_ZERO_ORIGINAL_ORDINARY_UNIT" if closed else
             "ENTIRE_CHI_ZERO_NEW_NECESSARY_PURE_X_ORDINARY_COVER"),
     chiZeroExcluded=closed,
     sourceCount=15, fixedEightOrder=ACTIVE_INDICES,
     allFifteenActualNumeratorsBivariateDenominatorsRawQuadReturned=True,
     actualClearingPolynomial=profile(DCLEAR),
     removedOnlyPaidCPart=profile(KPAID),
     remainingWholePureXCover=profile(COVER),
     actualOrdinaryTarget=bprofile(LITERAL_TARGET),
     fixedExponent=TARGET_POWER, literalSupport=bprofile(SUPPORT),
     certificateSha256=certificate_sha,
     allOriginalRecoveryErrorsAndFreeScaleDescentRetained=True,
     allUnknownPureXFibresAndMultiplicitiesRetained=True,
     noFactorizationOrFieldEvaluation=True,
     noAlternativeTargetOrSource=True, noOldEntryInvoked=True,
     generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
