#!/usr/bin/env python3
"""NEW FIRST: entire C54, every QQ factor and original multiplicity.

This target belongs to the entire original chi-zero 3+2 graph.
Within ONE absolute 120-second / 1-GiB budget, first regenerate the
successful whole chi-zero necessary input, then factor the whole C54
once and process every whole constant field, including x-zero factors.
No factor is preselected. No old entry is imported or invoked.

Source 48394a1ae8f25d873349c4f74cbd46edab287a5c lines 22-1007 below are
byte-identical. Its line 1008, which would disable SIGALRM, is NOT copied.
Thus the same START, DEADLINE and active alarm cover the complete field
tail. There is no timer reset or budget-external input generation.

All fifteen actual QQ[x,A] numerator/denominator pairs and S are reduced
with 31 complete ordinary modulus cofactors in every field. Denominators
may have arbitrary A degree; none is inverted in the constant field.
All eight sources are scanned, even in a support-zero field. If Sbar=0,
the fixed direct base is S=phi*(S/phi), exponent one. Otherwise the only
attempt is Sbar^degree(gcd); unresolved fields retain full multiplicity.

Every successful base is ACTUALLY expanded and returned through all
fifteen NUM, actual bivariate DEN, BRat RAW and free Quad values.
Only after that return are higher multiplicity and full-product
multipliers retained as complete finite ordinary polynomial DAGs.
The final literal target is K26*Fopen*S^(E+eold); K26 is not inflated.
The independent chi-zero x-unit proof is not used anywhere.

No import/AST/pilot or mathematical execution occurred during preparation.
Outer wrapper 135 seconds. No full high-degree coefficient payload.
"""
# BEGIN EXACT SUCCESSFUL INPUT: 48394a1... ORIGINAL LINES 22-1007.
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

# END EXACT SUCCESSFUL INPUT. Original line 1008 timer-disarm is omitted.
# BEGIN NEW WHOLE-C54 TARGET, under the SAME START/DEADLINE/active alarm.
tick()
assert int(COVER.degree()) == 54
assert profile(COVER)["sha256"] == \
    "e3cabdcda179c57e52ffad9af6405d903446d00c31099f18a3f0f42ad4be5109"
assert int(DCLEAR.degree()) == 80
assert int(KPAID.degree()) == 26
assert TARGET_POWER == 0
C54 = COVER
OLD_UNIT = KPAID
OLD_EXPONENT = TARGET_POWER
OLD_TAGS = list(AORDINARY)
OLD_LITERAL = AP(DCLEAR)*(ASUPPORT**OLD_EXPONENT)
OLD_CERTIFICATE_SHA256 = certificate_sha
assert AP(OLD_UNIT*C54)*(ASUPPORT**OLD_EXPONENT) == OLD_LITERAL
assert labelled_sum(OLD_TAGS) == OLD_LITERAL
assert a_to_bivar(OLD_LITERAL) == LITERAL_TARGET
paid_den_biv(u_to_bivar(OLD_UNIT))
assert ACTIVE_INDICES == [3, 4, 7, 8, 9, 12, 13, 14]
assert len(NUM) == len(DEN) == len(ANUM) == len(ADEN) == len(RAW) == len(RAW_QUAD) == 15
assert all(a_to_bivar(ANUM[i]) == NUM[i] for i in range(15))
assert all(a_to_bivar(ADEN[i]) == DEN[i] for i in range(15))

def ordinary_profile(value):
    """One actual polynomial in QQ[x,A], not a rational A coefficient."""
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    return bprofile(a_to_bivar(value))

STAT.update(
    fullQQFactorBackProducts=0, fieldXDivisions=0, fieldXInverses=0,
    fieldADivisions=0, fieldLabelledGcdReturns=0, wholeFieldInputReturns=0,
    inputModulusCofactorReturns=0, fieldOriginalScans=0,
    fieldFixedTargetAttempts=0, fieldExpandedBaseReturns=0,
    fieldActualDenominatorReturns=0, fieldQuadRawReturns=0,
    fieldOriginalMultiplicityReturns=0, wholeProductDAGReturns=0)

emit("NEW_WHOLE_C54_FIRST_ACTUAL_BIVARIATE_INPUT_READY",
     newGoal="ALL_C54_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_FULL_FIFTEEN_BIVARIATE_ORDINARY_RETURN",
     newMathematicalInvocation=1, inputCover=profile(C54),
     successfulInputCertificateSha256=OLD_CERTIFICATE_SHA256,
     oldActualPaidUnit=profile(OLD_UNIT), oldSupportExponent=OLD_EXPONENT,
     allFifteenOriginalLabels=LABELS, fixedEightOrder=ACTIVE_INDICES,
     literalPaidSupport=ordinary_profile(ASUPPORT),
     actualVChiNumerator=bprofile(V_NUM),
     actualVChiDenominator=bprofile(V_DEN),
     completeActualBivariateDenominators=[bprofile(value) for value in DEN],
     actualDenominatorAHeadsNotInverted=True,
     maximumWholeActiveADegree=MAX_ACTIVE_A_DEGREE,
     sameAbsoluteBudgetAndActiveAlarmFromFirstImport=True,
     copiedSuccessfulInputLines="48394a1ae8f25d873349c4f74cbd46edab287a5c:22-1007",
     omittedOriginalTimerDisarmLine=1008,
     successfulNecessaryPrefixIsInputOnly=True,
     separateOldEntryInvoked=False, preFactorizationOrPilot=False,
     independentChiZeroXUnitUsed=False,
     allUnknownXAAndFreeQuadraticFibresRetained=True,
     statistics=dict(STAT))

# Exactly one complete QQ factorization; no root, embedding or subset.
factor_content, factor_pairs = C54.factor(monic=True)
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
assert factor_product == C54
STAT["fullQQFactorBackProducts"] += 1
emit("ENTIRE_C54_QQ_FACTORIZATION_AND_ALL_ORIGINAL_MULTIPLICITIES_RETURNED",
     completeCover=profile(C54), content=str(factor_content),
     factors=[{"index": i, "originalMultiplicity": multiplicity,
               **profile(factor)}
              for i, (factor, multiplicity) in enumerate(FACTORS)],
     completeQQFactorization=True, completeFactorProductReturned=True,
     includesEveryXZeroFactor=True, independentChiZeroXUnitUsed=False,
     noSelectedFactorOrComplexRoot=True, statistics=dict(STAT))

# Exact fields QQ[x]/phi. Common arithmetic and finite-DAG definitions
# are statically adapted from source 10661b2... lines 932-1638.
# Changes are documented in the input; no old mathematical entry is called.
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
    STAT["fieldADivisions"] += 1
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
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    return fp_trim([CF(coefficient.n) for coefficient in value.c])

def fp_lift(value):
    return AP([Rat(coefficient.v) for coefficient in fp_trim(value)])

def fp_profile(value):
    value = fp_trim(value)
    data = [
        [j, [[i, str(coefficient.v[i])]
             for i in range(int(coefficient.v.degree())+1)
             if coefficient.v[i]]]
        for j, coefficient in enumerate(value) if coefficient]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {
        "ADegree": len(value)-1, "nonzeroACoefficients": len(data),
        "maxReducedXDegree": max(
            (int(coefficient.v.degree()) for coefficient in value if coefficient),
            default=-1),
        "sha256": hashlib.sha256(raw).hexdigest()}

def ordinary_modulus_division(value, factor):
    """Actual QQ[x,A] quotient by the pure-x factor, not by a A head."""
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    quotient = AP([Rat(exact(coefficient.n, factor))
                   for coefficient in value.c])
    assert quotient*AP(factor) == value
    return quotient

def full_modulus_reduction(value):
    """Return the entire residue and its actual ordinary modulus cofactor."""
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    quotient_coefficients, remainder_coefficients = [], []
    for coefficient in value.c:
        quotient, remainder = field_x_divrem(coefficient.n, FIELD_MODULUS)
        quotient_coefficients.append(Rat(quotient))
        remainder_coefficients.append(Rat(remainder))
    quotient = AP(quotient_coefficients)
    remainder = AP(remainder_coefficients)
    assert quotient*AP(FIELD_MODULUS)+remainder == value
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
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    DAG.append(("polynomial", value))
    return len(DAG)-1

def add_node(ids):
    ids = tuple(ids)
    assert all(isinstance(i, int) and 0 <= i < len(DAG) for i in ids)
    if not ids:
        return ordinary_node(AP())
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


ZERO_NODE = ordinary_node(AP())
ONE_NODE = ordinary_node(AP(1))
SUPPORT_NODE = ordinary_node(ASUPPORT)
SOURCE_NODES = [ordinary_node(value) for value in ANUM]
DEN_NODES = [ordinary_node(AP(value)) for value in ADEN]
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
    field_factor = AP(factor)
    field_factor_power = factor**multiplicity
    cofactor_count_before = STAT["inputModulusCofactorReturns"]

    # All original numerator/denominator pairs, including zero rows, and
    # S are reduced before any field source scan. None is a rational A head.
    FN, FN_COFACTORS = [], []
    FD, FD_COFACTORS = [], []
    for i in range(15):
        reduced, cofactor = full_modulus_reduction(ANUM[i])
        FN.append(reduced)
        FN_COFACTORS.append(cofactor)
        reduced, cofactor = full_modulus_reduction(AP(ADEN[i]))
        FD.append(reduced)
        FD_COFACTORS.append(cofactor)
    FS, FS_COFACTOR = full_modulus_reduction(ASUPPORT)
    assert STAT["inputModulusCofactorReturns"]-cofactor_count_before == 31
    for i in range(15):
        assert fp_lift(FN[i])+FN_COFACTORS[i]*field_factor == ANUM[i]
        assert fp_lift(FD[i])+FD_COFACTORS[i]*field_factor == AP(ADEN[i])
    assert fp_lift(FS)+FS_COFACTOR*field_factor == ASUPPORT
    if FS:
        # Actual denominators may have any A degree. Do not invert them.
        # Nonzero support forbids an identically zero actual denominator,
        # but it does NOT turn an A-polynomial into a coefficient-field unit.
        assert all(bool(value) for value in FD)
    STAT["wholeFieldInputReturns"] += 1
    emit("WHOLE_C54_FIELD_ALL_FIFTEEN_ACTUAL_PAIRS_AND_31_MODULUS_COFACTORS",
         fieldIndex=field_index, factor=profile(factor),
         originalMultiplicity=multiplicity,
         allActualOriginalInputs=[
             {"index": i, "label": LABELS[i],
              "originalNumerator": ordinary_profile(ANUM[i]),
              "originalDenominator": ordinary_profile(ADEN[i]),
              "fullFieldNumerator": fp_profile(FN[i]),
              "fullFieldDenominator": fp_profile(FD[i]),
              "numeratorModulusCofactor": ordinary_profile(FN_COFACTORS[i]),
              "denominatorModulusCofactor": ordinary_profile(FD_COFACTORS[i])}
             for i in range(15)],
         literalSupport=ordinary_profile(ASUPPORT),
         fullFieldSupport=fp_profile(FS),
         supportModulusCofactor=ordinary_profile(FS_COFACTOR),
         actualModulusCofactorCount=31,
         allEightSourcesNotYetScanned=True,
         everyACoefficientRetained=True, noChosenRootOrFactorSubset=True,
         zeroDenominatorFibresRetainedInOriginalPairs=True,
         noADenominatorInversion=True, statistics=dict(STAT))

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
        emit("WHOLE_C54_FIELD_FIXED_EIGHT_ALL_FIFTEEN_LABELS_GCD_RETURNED",
             fieldIndex=field_index, scanPosition=scan_position,
             originalIndex=original_index, sourceLabel=LABELS[original_index],
             source=fp_profile(current), wholeGcd=fp_profile(field_gcd),
             allFifteenFieldMultiplierProfiles=[
                 {"index": i, "label": LABELS[i], **fp_profile(field_tags[i])}
                 for i in range(15)],
             allFifteenActualPairsAnd31CofactorsAlreadyReturned=True,
             allAHeadsRetainedInOrdinaryTags=True, statistics=dict(STAT))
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
        base_tags = [AP() for _ in range(15)]
        base_cofactor = FS_COFACTOR
        base_target = ASUPPORT
        assert base_cofactor*field_factor == base_target
        field_status = "ENTIRE_FIELD_PAID_SUPPORT_ZERO_ORDINARY_BASE"
    elif not field_gcd:
        OPEN_PRODUCT = OPEN_PRODUCT*field_factor_power
        FIELD_RESULTS.append({
            "index": field_index, "closed": False,
            "status": "ALL_EIGHT_ORIGINAL_SOURCES_ZERO",
            "originalMultiplicity": multiplicity, "factor": profile(factor)})
        emit("WHOLE_C54_FIELD_ALL_EIGHT_ZERO_RETAINED_WITH_FULL_MULTIPLICITY",
             fieldIndex=field_index, factor=profile(factor),
             originalMultiplicityRetained=multiplicity,
             fixedEightScansCompleted=True,
             allFifteenInputsAnd31ModulusCofactorsReturned=True,
             noOrdinaryUnitOrExistenceClaim=True,
             noAlternateSourceOrExponent=True, statistics=dict(STAT))
        continue
    else:
        field_power = len(field_gcd)-1
        assert 0 <= field_power <= MAX_ACTIVE_A_DEGREE
        field_target = fp_power(FS, field_power)
        fixed_quotient, fixed_remainder = fp_divrem(field_target, field_gcd)
        assert fp_equal(
            fp_add(fp_mul(fixed_quotient, field_gcd), fixed_remainder),
            field_target)
        STAT["fieldFixedTargetAttempts"] += 1
        emit("WHOLE_C54_FIELD_ONE_FIXED_SUPPORT_TO_GCD_DEGREE_TARGET",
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
            emit("WHOLE_C54_FIELD_UNPAID_PART_RETAINED_WITH_FULL_MULTIPLICITY",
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
        base_target = ASUPPORT**field_power
        base_sum = labelled_sum(base_tags)
        base_cofactor = ordinary_modulus_division(
            base_target-base_sum, factor)
        assert base_sum+base_cofactor*field_factor == base_target
        field_status = "ENTIRE_FIELD_FULL_FIFTEEN_ORDINARY_BASE"

    assert field_status is not None
    assert base_target == ASUPPORT**field_power
    assert len(base_tags) == 15
    assert all(coefficient.d == UO
               for value in base_tags+[base_cofactor, base_target]
               for coefficient in value.c)
    assert labelled_sum(base_tags)+base_cofactor*field_factor == base_target
    STAT["fieldExpandedBaseReturns"] += 1

    # Restore the actual QQ[x,A] denominators without inverting any of
    # their A-polynomials in the constant field. The complete BRat and
    # free Quad values are those formed by the successful input prefix.
    base_raw_tags = [base_tags[i]*ADEN[i] for i in range(15)]
    base_biv_tags = [a_to_bivar(value) for value in base_tags]
    base_raw_biv_tags = [a_to_bivar(value) for value in base_raw_tags]
    base_biv_cofactor = a_to_bivar(base_cofactor)
    base_biv_factor = u_to_bivar(factor)
    base_biv_target = a_to_bivar(base_target)
    for i in range(15):
        assert a_to_bivar(ANUM[i]) == NUM[i]
        assert a_to_bivar(ADEN[i]) == DEN[i]
        assert base_raw_biv_tags[i] == base_biv_tags[i]*DEN[i]
        assert BRat(DEN[i])*RAW[i] == BRat(NUM[i])
        assert BRat(base_raw_biv_tags[i])*RAW[i] == BRat(base_biv_tags[i]*NUM[i])
    assert sum((base_biv_tags[i]*NUM[i] for i in range(15)), BZERO) \
        +base_biv_cofactor*base_biv_factor == base_biv_target
    raw_base_sum = sumbr(
        BRat(base_raw_biv_tags[i])*RAW[i] for i in range(15))
    assert raw_base_sum+BRat(base_biv_cofactor*base_biv_factor) \
        == BRat(base_biv_target)
    STAT["fieldActualDenominatorReturns"] += 1
    eqq(sumq(Quad(BRat(base_raw_biv_tags[i]))*RAW_QUAD[i] for i in range(15))+
        Quad(BRat(base_biv_cofactor*base_biv_factor)), Quad(BRat(base_biv_target)))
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
             "actualNumerator": ordinary_profile(ANUM[i]),
             "actualDenominator": ordinary_profile(ADEN[i]),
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
    emit("WHOLE_C54_FIELD_EXPANDED_BASE_ALL_FIFTEEN_NUM_DEN_RAW_QUAD_RETURNED",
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
    factor_power_node = ordinary_node(AP(field_factor_power))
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
    old_product_node = ordinary_node(AP(CLOSED_PRODUCT))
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
    next_product_node = ordinary_node(AP(CLOSED_PRODUCT))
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

    emit("WHOLE_C54_FIELD_ORIGINAL_MULTIPLICITY_AND_FULL_ACCUMULATED_DAG_RETURNED",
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
assert CLOSED_PRODUCT*OPEN_PRODUCT*factor_content == C54
assert len(FIELD_RESULTS) == len(FACTORS)
assert STAT["wholeFieldInputReturns"] == len(FACTORS)
assert STAT["inputModulusCofactorReturns"] == 31*len(FACTORS)
assert STAT["fieldOriginalScans"] == 8*len(FACTORS)
assert all(result["originalMultiplicity"] == FACTORS[i][1]
           for i, result in enumerate(FIELD_RESULTS))

# Substitute only the actual successful ordinary C54 identity.
# C54=content*Fclosed*Fopen, and sum O_i*n_i=Kold*C54*S^eold.
old_tags_div_content = [value/AP(factor_content) for value in OLD_TAGS]
assert labelled_sum(old_tags_div_content) == \
    AP(OLD_UNIT*CLOSED_PRODUCT*OPEN_PRODUCT)*(ASUPPORT**OLD_EXPONENT)
old_tag_nodes = [ordinary_node(value) for value in old_tags_div_content]
old_open_node = ordinary_node(
    AP(OLD_UNIT*OPEN_PRODUCT)*(ASUPPORT**OLD_EXPONENT))
FINAL_TAGS = [
    add_node([
        multiply_node(old_open_node, ACC_TAGS[i]),
        multiply_node(ACC_COFACTOR, old_tag_nodes[i])])
    for i in range(15)]
FINAL_RAW_TAGS = [
    multiply_node(FINAL_TAGS[i], DEN_NODES[i]) for i in range(15)]
FINAL_EXPONENT = OLD_EXPONENT+ACC_EXPONENT
FINAL_TARGET = multiply_node(
    ordinary_node(AP(OLD_UNIT*OPEN_PRODUCT)),
    power_node(SUPPORT_NODE, FINAL_EXPONENT))
DAG_RULES.append({
    "kind": "successful-C54-input-ordinary-final-substitution",
    "successfulInputCertificateSha256": OLD_CERTIFICATE_SHA256,
    "content": str(factor_content), "oldTagsDividedByRationalContent": old_tag_nodes,
    "oldOpenMultiplier": old_open_node,
    "accumulatedNumeratorTags": ACC_TAGS, "accumulatedCofactor": ACC_COFACTOR,
    "closedProduct": ordinary_node(AP(CLOSED_PRODUCT)),
    "openProduct": ordinary_node(AP(OPEN_PRODUCT)),
    "oldPaidUnit": ordinary_node(AP(OLD_UNIT)),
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
    "status": ("ENTIRE_CHI_ZERO_ORIGINAL_ALL_FIELDS_ORDINARY_UNIT"
               if all_closed else
               "REMAINING_C54_FIELDS_WITH_ALL_ORIGINAL_MULTIPLICITIES"),
    "sourceCount": 15, "fixedEightOrder": ACTIVE_INDICES,
    "allQQFactorsAccountedFor": True,
    "allWholeConstantFieldsProcessed": True,
    "factorCount": len(FACTORS), "fieldResults": FIELD_RESULTS,
    "fullInputCover": profile(C54), "closedProduct": profile(CLOSED_PRODUCT),
    "remainingOriginalMultiplicityCover": profile(OPEN_PRODUCT),
    "literalOldPaidUnit": profile(OLD_UNIT),
    "literalSupport": ordinary_profile(ASUPPORT),
    "oldSupportExponent": OLD_EXPONENT,
    "finalSupportExponent": FINAL_EXPONENT,
    "literalTargetFactors": "Kold(x)*Fopen(x)*S(x,A)^(oldExponent+accumulatedExponent)",
    "successfulInputCertificateSha256": OLD_CERTIFICATE_SHA256,
    "fieldBaseCertificateSha256": BASE_CERTIFICATE_HASHES,
    "dagNodeCount": len(DAG), "dagRuleCount": len(DAG_RULES),
    "dagStructureAndOrdinaryLeafProfilesSha256": dag_sha,
    "allFifteenActualBivariateDenominatorsRawAndFreeQuadraticReturned": True,
    "actualDenominatorAHeadsNeverInverted": True,
    "newChiZeroXUnitNotUsed": True,
    "allOriginalRecoveryErrorsAndOriginalScaleDescentRetained": True,
    "originalTUnitPaysOnlyActualVChiNumerator": True,
    "noSelectedRootOrUnpaidHead": True,
    "noOldEntryOrBudgetExternalInputGeneration": True,
    "noAlternativeExponentOrTarget": True,
    "chiZeroExcluded": all_closed,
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
     mathematicalInvocation=1, newWholeC54Target=True,
     coefficientPayloadPrinted=False,
     actualAllFifteenOrdinaryReturn=True,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
