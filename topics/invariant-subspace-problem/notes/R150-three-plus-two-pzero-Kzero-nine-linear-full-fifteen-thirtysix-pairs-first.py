#!/usr/bin/env python3
"""FIRST: original all-unit rank-five 3+2, p=0, exact K=0 model.

The original proof already gives K^2 in I+(p), not K=0.
This one new mathematical target forms all fifteen actual sources,
then all nine complete affine-in-V sources with V=U^2, then all
36 ordinary two-row combinations. Fixed lexicographic order is used.
The only projection target over QQ(c)[D] is 1. All unknown pure-c
denominators are cleared and retained as the necessary c cover.

No physical row head, c-1, U, V, D, or a/b/v is inverted.
Only c(c+1)(3c-1) and rational constants are paid on this exact model.
A base ordinary unit, if returned, is lifted by the separately proved
K^2 identity; no resource tail or older mathematical entry is rerun.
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
     face="ORIGINAL_RANK_FIVE_ALL_UNIT_THREE_PLUS_TWO_PZERO_EXACT_KZERO",
     newGoal="WHOLE_NINE_LINEAR_V_SOURCES_36_ORDINARY_PAIRS_PURE_C_COVER",
     mathematicalInvocation=1, sourceCount=15, remainingLinearSources=9,
     pairCount=36, target="1 over QQ(c)[D]",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint",
     noPreExecutionOrPilot=True, selectedRoots=False,
     completeKSquareThicknessRetainedByProof=True,
     coefficientOutput=False, olderMathematicalEntryInvoked=False)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactPhysicalProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "exactUnivariateProducts": 0,
    "zPolynomialDivisionReturns": 0, "labelledGcdReturns": 0,
    "originalSourceScans": 0, "actualTargetReturns": 0,
    "ordinaryOriginalReturns": 0, "paidPureXDivisions": 0,
}
CTX = fmpq_mpoly_ctx.get(("c", "D"), "lex")
xp, zp = CTX.gens()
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



# xp is the original scalar c; zp is the independent B mean coordinate D.
# The generic-field helpers below retain their internal x/z function names
# only as implementation names. No x/z source from an older model is used.
cc, DD = Rat(xp), Rat(zp)
gg = 3*cc-1
xx = (cc+1)/2
AA = cc**2*(cc+1)/(2*gg)
aa = (cc-1)**3/(2*gg)
bb = 1-aa
vv = cc*(cc**2-1)/(2*gg)
pp = Rat()
FF = (1-xx)*DD+AA
hh = DD-aa
ee = cc*(AA-xx*DD)
kk = 2*(cc**2-2*AA)*(AA-xx*DD)
jj = ee-aa*vv-kk
MM = 2*FF-aa*xx-bb*DD-ee
ss = MM-bb*hh-jj
CHI = (
    2*(-4*cc**2+3*cc-1)*DD+3*(cc-1)**2*(cc+1)
    )/(cc**2*(cc+1))
PAID_C_FACTORS = [xp, xp+1, 3*xp-1]
OLD_SUPPORT = ONE
for factor in PAID_C_FACTORS:
    OLD_SUPPORT *= factor
PAID_CACHE = set()

def paid_den(denominator):
    denominator = poly(denominator)
    assert denominator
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
        "unpaid original denominator", profile(left))
    assert all(int(e[1]) == 0 for e in denominator.to_dict())
    PAID_CACHE.add(key0)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

class Up:
    """Entire polynomial in the original odd parameter U, never truncated."""
    def __init__(self, value=0):
        if isinstance(value, Up):
            self.c = value.c
            return
        if isinstance(value, (list, tuple)):
            values = [Rat(item) for item in value]
        else:
            values = [Rat(value)]
        while values and not values[-1]:
            values.pop()
        self.c = tuple(values)

    def __bool__(self):
        return bool(self.c)

    def __neg__(self):
        return Up([-value for value in self.c])

    def __add__(self, other):
        other = Up(other)
        length = max(len(self.c), len(other.c))
        return Up([
            (self.c[j] if j < len(self.c) else Rat())+
            (other.c[j] if j < len(other.c) else Rat())
            for j in range(length)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Up(other))

    def __rsub__(self, other):
        return Up(other)+(-self)

    def __mul__(self, other):
        other = Up(other)
        if not self or not other:
            return Up()
        values = [Rat() for _ in range(len(self.c)+len(other.c)-1)]
        for i, ai in enumerate(self.c):
            for j, bj in enumerate(other.c):
                values[i+j] = values[i+j]+ai*bj
        return Up(values)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        scalar = Rat(scalar)
        assert scalar
        return Up([value/scalar for value in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out = Up(1)
        for _ in range(power):
            out = out*self
        return out

    def __eq__(self, other):
        other = Up(other)
        if len(self.c) != len(other.c):
            return False
        return all(self.c[j] == other.c[j] for j in range(len(self.c)))

    def coefficient(self, index):
        return self.c[index] if index < len(self.c) else Rat()

def sumu(values):
    return sum(values, Up())

def eq_u(left, right):
    assert Up(left) == Up(right)
    STAT["physicalDefinitionReturns"] += 1

def u_full_profile(value):
    value = Up(value)
    return {
        "Udegree": len(value.c)-1,
        "coefficients": [
            {"Uexponent": j, **rprofile(coefficient)}
            for j, coefficient in enumerate(value.c) if coefficient],
    }

UU = Up([0, 1])
ww = UU*CHI
qq = UU*(-(cc-1)**2/gg)
rr = ww*vv+UU*(2*AA/cc)
LL = ww*xx+UU

class Loc:
    """Complete epsilon^3=0 times delta^2=0 algebra over Rat[U]."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            value = Up(values[0])
            self.c = (value, Up(), Up(), value, Up())
        elif len(values) == 5:
            self.c = tuple(Up(value) for value in values)
        else:
            assert not values
            self.c = tuple(Up() for _ in range(5))

    def __bool__(self):
        return any(bool(value) for value in self.c)

    def __neg__(self):
        return Loc(*[-value for value in self.c])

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
        out = [Up() for _ in range(5)]
        for j in range(3):
            out[j] = sumu(self.c[i]*other.c[j-i] for i in range(j+1))
        out[3] = self.c[3]*other.c[3]
        out[4] = self.c[3]*other.c[4]+self.c[4]*other.c[3]
        return Loc(*out)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return Loc(*[value/scalar for value in self.c])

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

T0 = Loc(0, 0, 0, 1, vv)
T1 = Loc(0, 0, qq, ww, rr)
T2 = Loc(0, qq, ss, hh, jj)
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
            -sumu(tr[i]*tau(square[j-i]) for i in range(j+1))*Rat(3)/2
            +sumu(tr[i]*tr[k]*tr[j-i-k]
                  for i in range(j+1) for k in range(j-i+1)))
        nj = (
            tau((d0-Loc(FF))*square[j])/2
            -sumu(tr[i]*dtr[j-i] for i in range(j+1))
            +sumu(tr[i]*tr[j-i] for i in range(j+1))*FF
            +sumu(tau(gamma[i]*Dop(gamma[j-i]))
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
RAW = PA+PB+NA+NB+list(Eraw.c)
assert len(RAW) == len(LABELS) == 15

# All fifteen actual values already exist before every return below.
for value in [xx, AA, aa, bb, vv, FF, hh, ee, kk, jj, MM, ss, CHI]:
    paid(value)
for row in ROWS:
    for entry in row.c:
        for coefficient in entry.c:
            paid(coefficient)
for source in RAW:
    for coefficient in source.c:
        paid(coefficient)

assert d0 == Loc(xx, LL, MM, DD, ee)
eq_u(tau(d0), 2*FF)
eqr(xx-bb-vv, 0)
eqr(AA-xx**2+bb/2+vv, 0)
eqr((1-xx)*DD-FF+AA, 0)
eq_u(qq+ww*bb+rr, LL)

ZERO_RECOVERY_INDICES = [0, 1, 5, 6, 10, 11]
ACTIVE_INDICES = [2, 3, 4, 7, 8, 9, 12, 13, 14]
for index in ZERO_RECOVERY_INDICES:
    eq_u(RAW[index], 0)
for index in ACTIVE_INDICES:
    assert len(RAW[index].c) <= 3
    eqr(RAW[index].coefficient(1), 0)

# Actual denominator of the entire affine V source, with common
# numerator/denominator content cancelled. Zero sources retain DEN=1.
def original_affine_row(source):
    source = Up(source)
    assert len(source.c) <= 3
    eqr(source.coefficient(1), 0)
    left, right = source.coefficient(0), source.coefficient(2)
    common_den = exact(left.d, left.d.gcd(right.d))*right.d
    n0 = left.n*exact(common_den, left.d)
    n1 = right.n*exact(common_den, right.d)
    content = common_den.gcd(n0).gcd(n1)
    common_den = exact(common_den, content)
    n0, n1 = exact(n0, content), exact(n1, content)
    scalar = common_den.coefficient(0)
    common_den, n0, n1 = common_den/scalar, n0/scalar, n1/scalar
    paid_den(common_den)
    eq_u(source*common_den, Up([Rat(n0), Rat(), Rat(n1)]))
    return n0, n1, common_den

AFFINE = [original_affine_row(source) for source in RAW]
NUM_A = [row[0] for row in AFFINE]
NUM_B = [row[1] for row in AFFINE]
DEN = [row[2] for row in AFFINE]
emit("ALL_FIFTEEN_ACTUAL_SOURCES_AND_NINE_COMPLETE_LINEAR_V_ROWS_RETURNED",
     sourceCount=15, sourceOrder=LABELS,
     recoveredZeroIndices=ZERO_RECOVERY_INDICES,
     activeOrder=ACTIVE_INDICES, fullOddPolynomialRetained=True,
     completeFreeQuadraticExtension="U^2=V; basis 1,U; no selected root",
     actualPhysicalAlgebra="epsilon^3=0 TIMES delta^2=0",
     physicalMeanReturned=True,
     paidPureCSupport=profile(OLD_SUPPORT),
     sourceProfiles=[
         {"index": i, "label": LABELS[i],
          "numeratorConstantV": profile(NUM_A[i]),
          "numeratorLinearV": profile(NUM_B[i]),
          "actualWholeDenominator": profile(DEN[i]),
          "completeSource": u_full_profile(RAW[i])}
         for i in range(15)],
     noCminusOneOrRowHeadInverted=True,
     originalKSquareThicknessNotDiscarded=True,
     statistics=dict(STAT))

PAIR_DATA = []
for a_position in range(9):
    for b_position in range(a_position+1, 9):
        i, j = ACTIVE_INDICES[a_position], ACTIVE_INDICES[b_position]
        minor = NUM_B[i]*NUM_A[j]-NUM_B[j]*NUM_A[i]
        tags = [ZERO for _ in range(15)]
        tags[i], tags[j] = -NUM_B[j], NUM_B[i]
        assert sum((tags[k]*NUM_A[k] for k in range(15)), ZERO) == minor
        assert sum((tags[k]*NUM_B[k] for k in range(15)), ZERO) == ZERO
        PAIR_DATA.append((i, j, minor, tags))
assert len(PAIR_DATA) == 36
emit("ALL_36_FIXED_ORDINARY_TWO_ROW_COMBINATIONS_RETURNED",
     pairCount=36, allFifteenOriginalTagsRetained=True,
     pairs=[{"pairIndex": k, "originalIndices": [row[0], row[1]],
             "ordinaryMinor": profile(row[2])}
            for k, row in enumerate(PAIR_DATA)],
     everyLinearVTermCancelledOrdinarily=True,
     fixedTarget="1", noRowHeadOrVLocalisation=True,
     statistics=dict(STAT))

UZ, UO = fmpq_poly([]), fmpq_poly([1])

def upoly(value):
    return value if hasattr(value, "degree") else fmpq_poly([fmpq(value)])

def uexact(a0, b0):
    tick()
    assert b0
    quotient, rem = divmod(a0, b0)
    assert not rem and quotient*b0 == a0
    STAT["exactUnivariateProducts"] += 1
    return quotient

def uprofile(p0):
    data = [[j, str(p0[j])] for j in range(int(p0.degree())+1) if p0[j]]
    encoded = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": int(p0.degree()), "terms": len(data),
            "sha256": hashlib.sha256(encoded).hexdigest()}

def embed_x(p0):
    out = ZERO
    for j in range(int(p0.degree())+1):
        if p0[j]:
            out += p0[j]*xp**j
    return out

def pure_x(p0):
    p0 = poly(p0)
    assert all(int(e[1]) == 0 for e in p0.to_dict())
    degree = max((int(e[0]) for e in p0.to_dict()), default=-1)
    coefficients = [fmpq(0) for _ in range(degree+1)]
    for e, c0 in p0.to_dict().items():
        coefficients[int(e[0])] += c0
    return fmpq_poly(coefficients)

class QR:
    """QQ(c) only for D projection; every unknown denominator is later cleared."""
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, QR):
            self.n, self.d = n.n, n.d
            return
        n = upoly(n)
        d = UO if d is None else upoly(d)
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        if reduce:
            common = n.gcd(d)
            n, d = uexact(n, common), uexact(d, common)
        leading = d[int(d.degree())]
        self.n, self.d = n/leading, d/leading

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
        common = self.d.gcd(other.d)
        a0, b0 = uexact(self.d, common), uexact(other.d, common)
        return QR(self.n*b0+other.n*a0, a0*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-QR(other))

    def __rsub__(self, other):
        return QR(other)+(-self)

    def __mul__(self, other):
        other = QR(other)
        if not self or not other:
            return QR()
        g0, h0 = self.n.gcd(other.d), other.n.gcd(self.d)
        return QR(uexact(self.n, g0)*uexact(other.n, h0),
                  uexact(self.d, h0)*uexact(other.d, g0), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = QR(other)
        assert other
        return self*QR(other.d, other.n, False)

    def __rtruediv__(self, other):
        return QR(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return QR(self.n**power, self.d**power, False)

    def __eq__(self, other):
        other = QR(other)
        return self.n*other.d == other.n*self.d

def zclean(values):
    out = list(values)
    while out and not out[-1]:
        out.pop()
    return out

def zfrom_poly(p0):
    p0 = poly(p0)
    degree = max((int(e[1]) for e in p0.to_dict()), default=-1)
    numerators = [ZERO for _ in range(degree+1)]
    for e, c0 in p0.to_dict().items():
        numerators[int(e[1])] += c0*xp**int(e[0])
    return zclean([QR(pure_x(value)) for value in numerators])

def zadd(a0, b0):
    length = max(len(a0), len(b0))
    return zclean([
        (a0[j] if j < len(a0) else QR())+
        (b0[j] if j < len(b0) else QR()) for j in range(length)])

def zscale(value, coefficient):
    coefficient = QR(coefficient)
    return zclean([q0*coefficient for q0 in value])

def zsub(a0, b0):
    return zadd(a0, zscale(b0, -1))

def zmul(a0, b0):
    if not a0 or not b0:
        return []
    out = [QR() for _ in range(len(a0)+len(b0)-1)]
    for i, ai in enumerate(a0):
        for j, bj in enumerate(b0):
            out[i+j] = out[i+j]+ai*bj
    return zclean(out)

def zdivmod(a0, b0):
    tick()
    assert b0
    work = zclean(a0)
    quotient = [QR() for _ in range(max(0, len(work)-len(b0)+1))]
    while work and len(work) >= len(b0):
        tick()
        shift = len(work)-len(b0)
        leading = work[-1]/b0[-1]
        quotient[shift] = quotient[shift]+leading
        for j, value in enumerate(b0):
            work[shift+j] = work[shift+j]-leading*value
        work = zclean(work)
    quotient = zclean(quotient)
    assert zadd(zmul(quotient, b0), work) == zclean(a0)
    STAT["zPolynomialDivisionReturns"] += 1
    return quotient, work

def zegcd(a0, b0):
    old_r, rr0 = zclean(a0), zclean(b0)
    old_s, ss0 = [QR(1)], []
    old_t, tt0 = [], [QR(1)]
    while rr0:
        quotient, rem = zdivmod(old_r, rr0)
        old_r, rr0 = rr0, rem
        old_s, ss0 = ss0, zsub(old_s, zmul(quotient, ss0))
        old_t, tt0 = tt0, zsub(old_t, zmul(quotient, tt0))
    assert old_r
    leading_inverse = QR(1)/old_r[-1]
    old_r = zscale(old_r, leading_inverse)
    old_s = zscale(old_s, leading_inverse)
    old_t = zscale(old_t, leading_inverse)
    assert zadd(zmul(old_s, a0), zmul(old_t, b0)) == old_r
    return old_r, old_s, old_t

def zprofile(value):
    data = []
    for j, coefficient in enumerate(value):
        if coefficient:
            data.append([j, uprofile(coefficient.n), uprofile(coefficient.d)])
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    return {
        "DDegree": len(value)-1,
        "nonzeroCoefficients": len(data),
        "maxNumeratorCDegree": max(
            (int(c0.n.degree()) for c0 in value if c0), default=-1),
        "maxDenominatorCDegree": max(
            (int(c0.d.degree()) for c0 in value if c0), default=-1),
        "sha256": hashlib.sha256(encoded).hexdigest(),
    }


ORIGINAL_A = [zfrom_poly(value) for value in NUM_A]
ORIGINAL_B = [zfrom_poly(value) for value in NUM_B]
for value in ORIGINAL_A+ORIGINAL_B:
    assert all(coefficient.d == UO for coefficient in value)

def labelled_sum(tags):
    constant, linear = [], []
    for j in range(15):
        constant = zadd(constant, zmul(tags[j], ORIGINAL_A[j]))
        linear = zadd(linear, zmul(tags[j], ORIGINAL_B[j]))
    return constant, linear

GCD = []
GCD_TAGS = [[] for _ in range(15)]
for pair_index, (i, j, minor, pair_tags) in enumerate(PAIR_DATA):
    tick()
    current = zfrom_poly(minor)
    current_tags = [zfrom_poly(value) for value in pair_tags]
    assert labelled_sum(current_tags) == (current, [])
    if not current:
        pass
    elif not GCD:
        inverse = QR(1)/current[-1]
        GCD = zscale(current, inverse)
        GCD_TAGS = [zscale(value, inverse) for value in current_tags]
    elif len(GCD) == 1:
        assert GCD == [QR(1)]
        quotient, remainder = zdivmod(current, GCD)
        assert not remainder
    else:
        new_gcd, left_multiplier, right_multiplier = zegcd(GCD, current)
        GCD_TAGS = [
            zadd(zmul(left_multiplier, GCD_TAGS[k]),
                 zmul(right_multiplier, current_tags[k]))
            for k in range(15)]
        GCD = new_gcd
    assert labelled_sum(GCD_TAGS) == (GCD, [])
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_TWO_ROW_GCD_AND_ALL_ORIGINAL_TAGS_RETURNED",
         pairIndex=pair_index, originalIndices=[i, j],
         currentPair=zprofile(current), currentGcd=zprofile(GCD),
         scannedPairCount=pair_index+1, allFifteenTagsRetained=True,
         targetStillExactlyOne=True, statistics=dict(STAT))

if not GCD or len(GCD) != 1:
    emit("FINAL_UNRESOLVED_ORIGINAL_36_PAIR_FIXED_ONE_TARGET",
         pairCount=36, originalSourceCount=15,
         fullGenericGcd=zprofile(GCD), target="1",
         noAlternativeSourceOrTarget=True,
         allUnknownCandDFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         exactKZeroFaceOnly=True, originalKSquareThicknessRetained=True,
         statistics=dict(STAT))
    sys.exit(0)

assert GCD == [QR(1)]
assert labelled_sum(GCD_TAGS) == ([QR(1)], [])
STAT["actualTargetReturns"] += 1
emit("FIXED_ONE_TARGET_RETURNED_WITH_ALL_FIFTEEN_ORIGINAL_LABELS",
     pairCount=36, originalSourceCount=15, target="1 over QQ(c)[D]",
     completeMultiplierProfiles=[zprofile(value) for value in GCD_TAGS],
     unknownPureCDenominatorsStillUnpaid=True,
     statistics=dict(STAT))

DC = UO
for value in GCD_TAGS:
    for coefficient in value:
        common = DC.gcd(coefficient.d)
        DC = uexact(DC, common)*coefficient.d
assert DC
ORDINARY = []
for value in GCD_TAGS:
    out = ZERO
    for exponent, coefficient in enumerate(value):
        numerator = coefficient.n*uexact(DC, coefficient.d)
        assert numerator*coefficient.d == DC*coefficient.n
        out += embed_x(numerator)*zp**exponent
    ORDINARY.append(out)
assert len(ORDINARY) == 15
TARGET = embed_x(DC)
assert sum((ORDINARY[j]*NUM_A[j] for j in range(15)), ZERO) == TARGET
assert sum((ORDINARY[j]*NUM_B[j] for j in range(15)), ZERO) == ZERO
RAW_ORDINARY_TAGS = [ORDINARY[j]*DEN[j] for j in range(15)]
for j in range(15):
    eq_u(RAW[j]*DEN[j],
         Up([Rat(NUM_A[j]), Rat(), Rat(NUM_B[j])]))
STAT["ordinaryOriginalReturns"] += 1

PAID_PURE_C = pure_x(OLD_SUPPORT)
COVER, REMOVED = DC, UO
while int(COVER.degree()) > 0:
    common = COVER.gcd(PAID_PURE_C)
    if int(common.degree()) <= 0:
        break
    COVER = uexact(COVER, common)
    REMOVED = REMOVED*common
    STAT["paidPureXDivisions"] += 1
assert REMOVED*COVER == DC
paid_den(embed_x(REMOVED))

source_profiles = [{
    "index": j, "label": LABELS[j],
    "actualOriginalNumeratorConstantV": profile(NUM_A[j]),
    "actualOriginalNumeratorLinearV": profile(NUM_B[j]),
    "actualWholeOriginalDenominator": profile(DEN[j]),
    "ordinaryNumeratorMultiplier": profile(ORDINARY[j]),
    "ordinaryRawMultiplier": profile(RAW_ORDINARY_TAGS[j]),
    "nonzero": bool(ORDINARY[j]),
} for j in range(15)]
certificate = {
    "sourceProfiles": source_profiles,
    "actualPureCClearing": uprofile(DC),
    "paidRemovedPureC": uprofile(REMOVED),
    "necessaryPureC": uprofile(COVER),
    "exactIdentity": "sum Li*(Ai+Bi*V)=DC(c); sum Li*Bi=0",
    "rawIdentity": "sum (Li*DENi)*RAWi=DC(c)",
    "exactModel": "p=0,K=0; original proof retains K^2 in I+(p)",
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_RAW_ORIGINAL_DENOMINATORS_ORDINARY_RETURNED",
     originalSourceCount=15, sourceProfiles=source_profiles,
     exactOrdinaryIdentity=certificate["exactIdentity"],
     exactRawIdentity=certificate["rawIdentity"],
     actualPureCClearing=uprofile(DC),
     paidRemovedPureC=uprofile(REMOVED),
     necessaryPureC=uprofile(COVER),
     ordinaryCertificateSha256=certificate_sha,
     allUnknownCFibresRetained=True,
     noFactorizationOrConstantFieldsEntered=True,
     modelRestorationErrorsRetainedByProof=True,
     statistics=dict(STAT))

closed_exact_model = int(COVER.degree()) == 0
emit("FINAL_EXACT_KZERO_ORIGINAL_ORDINARY_UNIT" if closed_exact_model else
     "FINAL_EXACT_KZERO_ORIGINAL_NECESSARY_PURE_C_COVER",
     exactModel="all-unit rank-five 3+2, p=0,K=0",
     originalSourceCount=15, pairCount=36,
     actualPureCClearing=uprofile(DC),
     necessaryPureC=uprofile(COVER),
     paidRemovedPureC=uprofile(REMOVED),
     ordinaryCertificateSha256=certificate_sha,
     exactModelOrdinaryUnit=closed_exact_model,
     wholePZeroLift="Only via the proved original K^2 identity and finite square lift",
     ifNonconstantWholePZeroNecessaryPower=2,
     generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
     noUnpaidHeadOrSelectedRoot=True, noOldMathematicalEntryInvoked=True,
     statistics=dict(STAT))
