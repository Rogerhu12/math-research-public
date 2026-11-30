#!/usr/bin/env python3
"""FIRST: all QQ factors and original multiplicities of the actual C43.

The successful full fifteen-source/nine-linear-V/36-pair calculation is
required input construction inside this same absolute 120-second budget.
Its C43 is not separately regenerated or tested by an older entry point.

For every whole exact QQ[c]/(phi), keep all actual numerator/denominator
rows Ai(D)+Bi(D)*V and all 36 ordinary pair minors. The only field goal
is an actual ordinary 1 in the entire polynomial ring K[D,V]. No D or
V root, physical row head, extra support, or alternate power is selected.
A finite geometric-sum test is used after the complete pair gcd; every
ordinary modulus cofactor, actual denominator, original multiplicity,
and closed-product glue is returned before any closure is claimed.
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
     newGoal="WHOLE_C43_ALL_QQ_FIELDS_NINE_LINEAR_V_ORDINARY_ONE",
     mathematicalInvocation=1, sourceCount=15, remainingLinearSources=9,
     pairCount=36, target="all whole C43 fields: 1 in K[D,V]",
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
emit("SUCCESSFUL_NECESSARY_INPUT_UNEXPECTED_CONSTANT" if closed_exact_model else
     "SUCCESSFUL_NECESSARY_C43_INPUT_RETURNED",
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



# ---------------------------------------------------------------------------
# New target: all C43 fields. The successful prefix above is input construction
# under this SAME timer. No older mathematical entry point is invoked.
# ---------------------------------------------------------------------------
STAT.update({
    "newInputProfileReturns": 0, "completeQQFactorizations": 0,
    "fieldCoefficientReductions": 0, "fieldInverseReturns": 0,
    "fieldPolynomialDivisionReturns": 0, "fieldLabelReturns": 0,
    "fieldPairScans": 0, "fieldConstantColumnScans": 0,
    "fieldInputModulusReturns": 0, "fieldFixedOneReturns": 0,
    "fieldOrdinaryBaseReturns": 0, "originalMultiplicityReturns": 0,
    "wholeProductGlueReturns": 0, "finalOriginalRawDagReturns": 0,
})
C43 = COVER
OLD_ORDINARY = list(ORDINARY)
OLD_K_POLY = embed_x(REMOVED)
assert uprofile(C43) == {
    "degree": 43, "terms": 44,
    "sha256": "a8cba3f92982574dbe7229a7837a96521aedb64b97dd4d33fb0accfa4cd93b80",
}
assert uprofile(DC) == {
    "degree": 52, "terms": 47,
    "sha256": "b908367934e61bda31e77b773e868f9ee3720f9b33a1ff3761555926e46e1b7e",
}
assert uprofile(REMOVED) == {
    "degree": 9, "terms": 4,
    "sha256": "c54f8f8e27f8b7bd306032ff1f67a86fbe417b5c2ef66f9fcb1c6ae6f02a7bf3",
}
assert sum((OLD_ORDINARY[i]*NUM_A[i] for i in range(15)), ZERO) == \
       OLD_K_POLY*embed_x(C43)
assert sum((OLD_ORDINARY[i]*NUM_B[i] for i in range(15)), ZERO) == ZERO
assert int(C43.gcd(PAID_PURE_C).degree()) == 0
STAT["newInputProfileReturns"] += 1
emit("NEW_C43_FULL_SUCCESSFUL_INPUT_RETURNED_INSIDE_CURRENT_BUDGET",
     exactNecessaryC43=uprofile(C43), actualClearing=uprofile(DC),
     oldPaidFactor=uprofile(REMOVED), sourceCount=15, activeOrder=ACTIVE_INDICES,
     pairCount=36, oldIdentity="sum Oi*(Ai+Bi*V)=Kold*C43",
     newFieldTarget="1 in the complete K[D,V]",
     noRowHeadDOrVLocalisation=True,
     noExtraSupportPowerSearch=True,
     previousSuccessfulPrefixIsRequiredInputOnly=True,
     statistics=dict(STAT))

factor_constant, factor_data = C43.factor(monic=True)
FACTORS = [(factor, int(multiplicity))
           for factor, multiplicity in factor_data]
FACTORS.sort(key=lambda item: (
    int(item[0].degree()),
    tuple(str(item[0][i]) for i in range(int(item[0].degree())+1))))
FACTOR_CONSTANT = fmpq(factor_constant)
assert FACTOR_CONSTANT
factor_product = fmpq_poly([FACTOR_CONSTANT])
for factor, multiplicity in FACTORS:
    assert int(factor.degree()) >= 1 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_product *= factor**multiplicity
assert factor_product == C43
assert sum(int(f.degree())*m for f, m in FACTORS) == 43
STAT["completeQQFactorizations"] += 1
emit("COMPLETE_C43_ALL_QQ_FACTORS_AND_ORIGINAL_MULTIPLICITIES_RETURNED",
     necessaryC43=uprofile(C43), factorCount=len(FACTORS),
     factorConstant=str(FACTOR_CONSTANT),
     factors=[{"index": i, "multiplicity": m, **uprofile(f)}
              for i, (f, m) in enumerate(FACTORS)],
     completeProductMultipliedBack=True,
     noChosenEmbeddingOrSelectedFactor=True,
     statistics=dict(STAT))

FMOD = None
FIELD_INVERSE_CACHE = {}

def cf_reduce(value):
    tick()
    quotient, remainder = divmod(value, FMOD)
    assert quotient*FMOD+remainder == value
    assert not remainder or int(remainder.degree()) < int(FMOD.degree())
    STAT["fieldCoefficientReductions"] += 1
    return remainder

def cf_inverse_poly(value):
    value = cf_reduce(value)
    assert value
    key = str(value)
    if key in FIELD_INVERSE_CACHE:
        return FIELD_INVERSE_CACHE[key]
    r0, r1 = FMOD, value
    s0, s1 = UZ, UO
    while r1:
        tick()
        quotient, remainder = divmod(r0, r1)
        assert quotient*r1+remainder == r0
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
    assert int(r0.degree()) == 0 and r0[0]
    inverse = cf_reduce(s0*(fmpq(1)/r0[0]))
    modulus_cofactor = uexact(value*inverse-UO, FMOD)
    assert value*inverse-modulus_cofactor*FMOD == UO
    FIELD_INVERSE_CACHE[key] = inverse
    STAT["fieldInverseReturns"] += 1
    return inverse

class CF:
    """The entire exact constant field QQ[c]/(FMOD), never a chosen root."""
    def __init__(self, value=0):
        if isinstance(value, CF):
            self.p = value.p
            return
        if not hasattr(value, "degree"):
            value = fmpq_poly([fmpq(value)])
        self.p = cf_reduce(value)

    def __bool__(self):
        return bool(self.p)

    def __neg__(self):
        return CF(-self.p)

    def __add__(self, other):
        other = CF(other)
        return CF(self.p+other.p)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-CF(other))

    def __rsub__(self, other):
        return CF(other)+(-self)

    def __mul__(self, other):
        other = CF(other)
        return CF(self.p*other.p)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = CF(other)
        assert other
        return CF(self.p*cf_inverse_poly(other.p))

    def __eq__(self, other):
        other = CF(other)
        return self.p == other.p

def fpclean(values):
    result = list(values)
    while result and not result[-1]:
        result.pop()
    return result

def fpfrom_poly(value):
    """QQ[c,D] -> (QQ[c]/FMOD)[D], with no polynomial in D inverted."""
    value = poly(value)
    degree_z = max((int(e[1]) for e in value.to_dict()), default=-1)
    coefficients = [ZERO for _ in range(degree_z+1)]
    for exponent, coefficient in value.to_dict().items():
        coefficients[int(exponent[1])] += coefficient*xp**int(exponent[0])
    return fpclean([CF(pure_x(coefficient)) for coefficient in coefficients])

def fplift(value):
    """Canonical degree-c < deg(FMOD) polynomial representative."""
    result = ZERO
    for j, coefficient in enumerate(value):
        if coefficient:
            result += embed_x(coefficient.p)*zp**j
    return result

def fpadd(a0, b0):
    length = max(len(a0), len(b0))
    return fpclean([
        (a0[j] if j < len(a0) else CF())+
        (b0[j] if j < len(b0) else CF()) for j in range(length)])

def fpscale(value, coefficient):
    coefficient = CF(coefficient)
    return fpclean([term*coefficient for term in value])

def fpsub(a0, b0):
    return fpadd(a0, fpscale(b0, -1))

def fpmul(a0, b0):
    if not a0 or not b0:
        return []
    result = [CF() for _ in range(len(a0)+len(b0)-1)]
    for i, ai in enumerate(a0):
        for j, bj in enumerate(b0):
            result[i+j] = result[i+j]+ai*bj
    return fpclean(result)

def fpdivmod(a0, b0):
    tick()
    a0, b0 = fpclean(a0), fpclean(b0)
    assert b0
    work = list(a0)
    quotient = [CF() for _ in range(max(0, len(work)-len(b0)+1))]
    leading_inverse = CF(1)/b0[-1]
    while work and len(work) >= len(b0):
        tick()
        shift = len(work)-len(b0)
        leading = work[-1]*leading_inverse
        quotient[shift] = quotient[shift]+leading
        for j, value in enumerate(b0):
            work[shift+j] = work[shift+j]-leading*value
        work = fpclean(work)
    quotient = fpclean(quotient)
    assert fpadd(fpmul(quotient, b0), work) == a0
    STAT["fieldPolynomialDivisionReturns"] += 1
    return quotient, work

def fpegcd(a0, b0):
    old_r, rr0 = fpclean(a0), fpclean(b0)
    old_s, ss0 = [CF(1)], []
    old_t, tt0 = [], [CF(1)]
    while rr0:
        quotient, remainder = fpdivmod(old_r, rr0)
        old_r, rr0 = rr0, remainder
        old_s, ss0 = ss0, fpsub(old_s, fpmul(quotient, ss0))
        old_t, tt0 = tt0, fpsub(old_t, fpmul(quotient, tt0))
    assert old_r
    leading_inverse = CF(1)/old_r[-1]
    old_r = fpscale(old_r, leading_inverse)
    old_s = fpscale(old_s, leading_inverse)
    old_t = fpscale(old_t, leading_inverse)
    assert fpadd(fpmul(old_s, a0), fpmul(old_t, b0)) == old_r
    return old_r, old_s, old_t

def fpprofile(value):
    data = [[j, uprofile(coefficient.p)]
            for j, coefficient in enumerate(value) if coefficient]
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    return {
        "DDegree": len(value)-1,
        "nonzeroCoefficients": len(data),
        "maxConstantFieldDegree": max(
            (int(coefficient.p.degree()) for coefficient in value
             if coefficient), default=-1),
        "sha256": hashlib.sha256(encoded).hexdigest(),
    }

def fp_labelled_sum(tags, sources):
    assert len(tags) == len(sources) == 15
    result = []
    for i in range(15):
        result = fpadd(result, fpmul(tags[i], sources[i]))
    return result

def modulus_return(original, specialized, factor):
    """The complete ordinary original = lift + factor*cofactor identity."""
    lifted = fplift(specialized)
    cofactor = exact(original-lifted, embed_x(factor))
    assert lifted+embed_x(factor)*cofactor == original
    STAT["fieldInputModulusReturns"] += 1
    return lifted, cofactor



# Full V-polynomials over K[D]. No quotient, truncation, or V inverse.
def fvclean(values):
    result = [fpclean(value) for value in values]
    while result and not result[-1]:
        result.pop()
    return result

def fvadd(left, right):
    length = max(len(left), len(right))
    return fvclean([
        fpadd(left[i] if i < len(left) else [],
              right[i] if i < len(right) else [])
        for i in range(length)])

def fvmul(left, right):
    if not left or not right:
        return []
    result = [[] for _ in range(len(left)+len(right)-1)]
    for i, aa in enumerate(left):
        for j, bb in enumerate(right):
            result[i+j] = fpadd(result[i+j], fpmul(aa, bb))
    return fvclean(result)

def fvprofile(value):
    rows = [[j, fpprofile(coefficient)]
            for j, coefficient in enumerate(value) if coefficient]
    return {
        "VDegree": len(value)-1,
        "nonzeroVCoefficients": len(rows),
        "sha256": hashlib.sha256(json.dumps(
            rows, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
    }

def fv_original_sum(tags, aa, bb):
    assert len(tags) == len(aa) == len(bb) == 15
    result = []
    for i in range(15):
        result = fvadd(result, fvmul(tags[i], fvclean([aa[i], bb[i]])))
    return result

# Expanded ordinary base certificates live in QQ[c,D,V].
# The prefix retains its separate QQ[c,D] context unchanged.
BCTX = fmpq_mpoly_ctx.get(("c", "D", "V"), "lex")
bcvar, bdvar, bvvar = BCTX.gens()
BZERO, BONE = BCTX.constant(0), BCTX.constant(1)

def bembed(value):
    value = poly(value)
    result = BZERO
    for exponent, coefficient in value.to_dict().items():
        result += coefficient*bcvar**int(exponent[0])*bdvar**int(exponent[1])
    return result

def bconstant(value):
    return value if hasattr(value, "to_dict") else BCTX.constant(value)

def bprofile(value):
    value = bconstant(value)
    terms = [(list(map(int, exponent)), str(coefficient))
             for exponent, coefficient in sorted(value.to_dict().items())]
    return {
        "degrees": list(map(int, value.degrees())) if value else [-1, -1, -1],
        "totalDegree": int(value.total_degree()) if value else -1,
        "terms": len(terms),
        "sha256": hashlib.sha256(json.dumps(
            terms, separators=(",", ":")).encode()).hexdigest(),
    }

def bexact(value, divisor):
    tick()
    assert divisor
    quotient, remainder = divmod(value, divisor)
    assert not remainder and quotient*divisor == value
    return quotient

def fvlift(value):
    result = BZERO
    for j, coefficient in enumerate(value):
        result += bembed(fplift(coefficient))*bvvar**j
    return result

BNUM = [bembed(NUM_A[i])+bembed(NUM_B[i])*bvvar for i in range(15)]
BDEN = [bembed(value) for value in DEN]
BOLD = [bembed(value) for value in OLD_ORDINARY]
BKOLD = bembed(OLD_K_POLY)
BC43 = bembed(embed_x(C43))
assert sum((BOLD[i]*BNUM[i] for i in range(15)), BZERO) == BKOLD*BC43

# Finite ordinary arithmetic DAG: all expanded leaves are held in memory.
# Only exact profiles and complete operation/rule indices are emitted.
PNODES, PCACHE, PLEAVES, PLEAF_CACHE = [], {}, {}, {}

def pnode(record):
    key = json.dumps(record, sort_keys=True, separators=(",", ":"))
    if key in PCACHE:
        return PCACHE[key]
    index = len(PNODES)
    PNODES.append(record)
    PCACHE[key] = index
    return index

PZERO = pnode({"op": "constant", "value": 0})
PONE = pnode({"op": "constant", "value": 1})

def pleaf(value):
    value = bconstant(value)
    if not value:
        return PZERO
    if value == BONE:
        return PONE
    key = str(value)
    if key in PLEAF_CACHE:
        old = PLEAF_CACHE[key]
        assert PLEAVES[old] == value
        return old
    index = pnode({"op": "polynomial", "serial": len(PLEAVES),
                   "profile": bprofile(value)})
    PLEAVES[index] = value
    PLEAF_CACHE[key] = index
    return index

def padd(left, right):
    if left == PZERO:
        return right
    if right == PZERO:
        return left
    aa, bb = sorted((left, right))
    return pnode({"op": "add", "left": aa, "right": bb})

def ppow(base, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    if exponent == 0:
        return PONE
    if base == PZERO:
        return PZERO
    if base == PONE or exponent == 1:
        return base
    if PNODES[base]["op"] == "power":
        record = PNODES[base]
        return ppow(record["base"], record["exponent"]*exponent)
    return pnode({"op": "power", "base": base, "exponent": exponent})

def pmul(left, right):
    if left == PZERO or right == PZERO:
        return PZERO
    if left == PONE:
        return right
    if right == PONE:
        return left
    abase, apower = ((PNODES[left]["base"], PNODES[left]["exponent"])
                    if PNODES[left]["op"] == "power" else (left, 1))
    bbase, bpower = ((PNODES[right]["base"], PNODES[right]["exponent"])
                    if PNODES[right]["op"] == "power" else (right, 1))
    if abase == bbase:
        return ppow(abase, apower+bpower)
    aa, bb = sorted((left, right))
    return pnode({"op": "multiply", "left": aa, "right": bb})

def pprod(values):
    result = PONE
    for value in values:
        result = pmul(result, value)
    return result

def psum(values):
    result = PZERO
    for value in values:
        result = padd(result, value)
    return result

PROOF_RULES = []

def rule(kind, **data):
    index = len(PROOF_RULES)
    PROOF_RULES.append({"kind": kind, **data})
    return index

def dag_checkpoint():
    for index, record in enumerate(PNODES):
        op = record["op"]
        if op in ("add", "multiply"):
            assert 0 <= record["left"] < index
            assert 0 <= record["right"] < index
        elif op == "power":
            assert 0 <= record["base"] < index and record["exponent"] >= 2
        elif op == "polynomial":
            assert index in PLEAVES
        else:
            assert op == "constant" and record["value"] in (0, 1)
    data = {"nodes": PNODES, "rules": PROOF_RULES}
    return {
        "nodes": len(PNODES), "polynomialLeaves": len(PLEAVES),
        "proofRules": len(PROOF_RULES),
        "sha256": hashlib.sha256(json.dumps(
            data, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
    }

SOURCE_NODES = [pleaf(value) for value in BNUM]
DEN_NODES = [pleaf(value) for value in BDEN]
OLD_TAG_NODES = [pleaf(value) for value in BOLD]
KOLD_NODE, C43_NODE = pleaf(BKOLD), pleaf(BC43)
OLD_RULE = rule(
    "expanded_actual_old_C43_ordinary_identity",
    sources=SOURCE_NODES, tags=OLD_TAG_NODES,
    paidFactor=KOLD_NODE, C43=C43_NODE,
    target=pmul(KOLD_NODE, C43_NODE),
    actualExpandedReturn=True,
    identity="sum Oi*NUMi=Kold*C43")
ACC_TAGS = [PZERO]*15
ACC_B, ACC_MODULUS = PONE, PONE
ACC_RULE = rule(
    "initial_closed_product_identity",
    tags=ACC_TAGS, sources=SOURCE_NODES, cofactor=ACC_B,
    modulus=ACC_MODULUS, target=PONE, identity="0+1*1=1")
CLOSED_PRODUCT, OPEN_PRODUCT = UO, UO
CLOSED_INDICES, OPEN_INDICES, FIELD_SUMMARIES = [], [], []

def record_open(factor_index, factor, multiplicity, reason, **details):
    global OPEN_PRODUCT
    OPEN_PRODUCT *= factor**multiplicity
    OPEN_INDICES.append(factor_index)
    result = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity, "closed": False,
        "reason": reason, **details,
    }
    FIELD_SUMMARIES.append(result)
    emit("WHOLE_C43_FIELD_RETAINED_WITH_ALL_ORIGINAL_MULTIPLICITY",
         **result, fixedTarget="1", noAlternativeTargetOrSource=True,
         noExistenceClaim=True, statistics=dict(STAT))


for factor_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FMOD = factor
    FIELD_INVERSE_CACHE.clear()
    factor_embedded = embed_x(factor)
    factor_b = bembed(factor_embedded)
    factor_node = pleaf(factor_b)

    # All fifteen ORIGINAL numerator columns and denominators are specialized
    # before a field target is attempted. Inverses in the constant field are
    # lifted modulo phi and never declared physical units.
    FAA = [fpfrom_poly(value) for value in NUM_A]
    FBB = [fpfrom_poly(value) for value in NUM_B]
    FDD = [fpfrom_poly(value) for value in DEN]
    field_inputs = []
    for i in range(15):
        lift_a, cof_a = modulus_return(NUM_A[i], FAA[i], factor)
        lift_b, cof_b = modulus_return(NUM_B[i], FBB[i], factor)
        lift_d, cof_d = modulus_return(DEN[i], FDD[i], factor)
        assert len(FDD[i]) == 1 and FDD[i][0]
        denominator_inverse = CF(1)/FDD[i][0]
        assert FDD[i][0]*denominator_inverse == CF(1)
        eq_u(RAW[i]*DEN[i],
             Up([Rat(NUM_A[i]), Rat(), Rat(NUM_B[i])]))
        field_inputs.append({
            "index": i, "label": LABELS[i],
            "constantColumn": fpprofile(FAA[i]),
            "linearVColumn": fpprofile(FBB[i]),
            "actualDenominator": fpprofile(FDD[i]),
            "constantLift": profile(lift_a),
            "constantModulusCofactor": profile(cof_a),
            "linearLift": profile(lift_b),
            "linearModulusCofactor": profile(cof_b),
            "denominatorLift": profile(lift_d),
            "denominatorModulusCofactor": profile(cof_d),
        })
    emit("WHOLE_C43_FIELD_ALL_FIFTEEN_ORIGINAL_ROWS_AND_ACTUAL_DEN_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceCount=15, activeOrder=ACTIVE_INDICES,
         allActualModulusReturnCount=45,
         sourceProfiles=field_inputs, exactField="QQ[c]/phi",
         selectedRoot=False, allDandVValuesRetained=True,
         physicalSupport=profile(OLD_SUPPORT), statistics=dict(STAT))

    def field_pair_labelled_sum(tags):
        return (fp_labelled_sum(tags, FAA),
                fp_labelled_sum(tags, FBB))

    FIELD_PAIRS = []
    pair_profiles = []
    for a_position in range(9):
        for b_position in range(a_position+1, 9):
            i = ACTIVE_INDICES[a_position]
            j = ACTIVE_INDICES[b_position]
            minor = fpsub(fpmul(FBB[i], FAA[j]),
                          fpmul(FBB[j], FAA[i]))
            tags = [[] for _ in range(15)]
            tags[i] = fpscale(FBB[j], -1)
            tags[j] = list(FBB[i])
            assert field_pair_labelled_sum(tags) == (minor, [])
            FIELD_PAIRS.append((i, j, minor, tags))
            pair_profiles.append({
                "pairIndex": len(FIELD_PAIRS)-1,
                "originalIndices": [i, j],
                "minor": fpprofile(minor)})
    assert len(FIELD_PAIRS) == 36
    emit("WHOLE_C43_FIELD_ALL_36_ORIGINAL_TWO_ROW_COMBINATIONS_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity, pairCount=36,
         pairs=pair_profiles, allFifteenLabelsRetained=True,
         noLinearVHeadInverted=True, statistics=dict(STAT))

    FGCD = []
    FTAGS = [[] for _ in range(15)]
    scan_profiles = []
    for pair_index, (i, j, minor, tags) in enumerate(FIELD_PAIRS):
        tick()
        if not minor:
            pass
        elif not FGCD:
            inv = CF(1)/minor[-1]
            FGCD = fpscale(minor, inv)
            FTAGS = [fpscale(value, inv) for value in tags]
        elif len(FGCD) == 1:
            assert FGCD == [CF(1)]
            quotient, remainder = fpdivmod(minor, FGCD)
            assert not remainder
        else:
            next_gcd, left_multiplier, right_multiplier = fpegcd(FGCD, minor)
            FTAGS = [
                fpadd(fpmul(left_multiplier, FTAGS[k]),
                      fpmul(right_multiplier, tags[k]))
                for k in range(15)]
            FGCD = next_gcd
        assert field_pair_labelled_sum(FTAGS) == (FGCD, [])
        STAT["fieldPairScans"] += 1
        STAT["fieldLabelReturns"] += 1
        scan_profiles.append({
            "pairIndex": pair_index, "originalIndices": [i, j],
            "minorDDegree": len(minor)-1, "gcdDDegree": len(FGCD)-1})
    emit("WHOLE_C43_FIELD_FIXED_ALL_36_PAIR_GCD_ORDINARY_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         fullPairGcd=fpprofile(FGCD), scanCount=36,
         fixedScans=scan_profiles,
         completeFifteenTags=[fpprofile(value) for value in FTAGS],
         exactIdentity="sum mui*(Ai+Bi*V)=g(D)",
         noBaseOrMultiplicityClosureYet=True, statistics=dict(STAT))

    FIELD_SOLUTION = None
    method = None
    geometric_degree = None
    geometric_profile = None

    if len(FGCD) == 1:
        assert FGCD == [CF(1)]
        FIELD_SOLUTION = [fvclean([value]) for value in FTAGS]
        method = "complete_pair_gcd_is_one"
    elif not FGCD and any(FBB[i] for i in range(15)):
        record_open(
            factor_index, factor, multiplicity,
            "ALL_PAIR_MINORS_ZERO_AND_A_NONZERO_V_COLUMN_REMAINS",
            pairGcd=fpprofile(FGCD),
            allFifteenInputsAndPairsReturned=True)
        continue
    else:
        # This includes g=0 only if all Bi=0, and includes every nonconstant g.
        # Fixed full fifteen-column Bezout: a_g*g + sum a_i*Ai = g_A.
        AGCD = list(FGCD)
        AG = [CF(1)] if FGCD else []
        ATAGS = [[] for _ in range(15)]
        constant_scans = []
        for i in range(15):
            tick()
            current = FAA[i]
            if not current:
                pass
            elif not AGCD:
                inv = CF(1)/current[-1]
                AGCD = fpscale(current, inv)
                ATAGS[i] = [inv]
            elif len(AGCD) == 1:
                assert AGCD == [CF(1)]
                quotient, remainder = fpdivmod(current, AGCD)
                assert not remainder
            else:
                next_gcd, left_multiplier, right_multiplier = fpegcd(
                    AGCD, current)
                AG = fpmul(left_multiplier, AG)
                ATAGS = [fpmul(left_multiplier, value) for value in ATAGS]
                ATAGS[i] = fpadd(ATAGS[i], right_multiplier)
                AGCD = next_gcd
            assert fpadd(fpmul(AG, FGCD),
                         fp_labelled_sum(ATAGS, FAA)) == AGCD
            STAT["fieldConstantColumnScans"] += 1
            STAT["fieldLabelReturns"] += 1
            constant_scans.append({
                "sourceIndex": i, "originalDDegree": len(current)-1,
                "gcdDDegree": len(AGCD)-1})
        emit("WHOLE_C43_FIELD_FIXED_ALL_CONSTANT_COLUMNS_BEZOUT_RETURNED",
             factorIndex=factor_index, factor=uprofile(factor),
             originalMultiplicity=multiplicity,
             pairGcd=fpprofile(FGCD), constantGcd=fpprofile(AGCD),
             sourceScans=constant_scans, constantSourceCount=15,
             exactIdentity="a_g*g + sum a_i*Ai = g_A",
             noConstantColumnHeadPaid=True, statistics=dict(STAT))

        if not AGCD or len(AGCD) != 1:
            record_open(
                factor_index, factor, multiplicity,
                "FIXED_CONSTANT_COLUMN_BEZOUT_NOT_ONE",
                pairGcd=fpprofile(FGCD), constantGcd=fpprofile(AGCD))
            continue
        assert AGCD == [CF(1)]
        if not FGCD:
            assert not any(FBB[i] for i in range(15))
            FIELD_SOLUTION = [fvclean([value]) for value in ATAGS]
            method = "all_linear_columns_zero_and_all_constant_gcd_one"
        else:
            geometric_degree = len(FGCD)-1
            assert geometric_degree >= 1
            HH = fp_labelled_sum(ATAGS, FBB)
            HP = [CF(1)]
            for _ in range(geometric_degree):
                HP = fpmul(HP, HH)
            HQ, HR = fpdivmod(HP, FGCD)
            geometric_profile = {
                "degreeBound": geometric_degree,
                "H": fpprofile(HH), "Hpower": fpprofile(HP),
                "quotient": fpprofile(HQ), "remainder": fpprofile(HR)}
            emit("WHOLE_C43_FIELD_FIXED_DEGREE_GEOMETRIC_TEST_RETURNED",
                 factorIndex=factor_index, factor=uprofile(factor),
                 originalMultiplicity=multiplicity,
                 pairGcd=fpprofile(FGCD),
                 geometric=geometric_profile,
                 fixedExponentExactlyDegreeG=True,
                 noAlternativeExponentOrSupport=True,
                 statistics=dict(STAT))
            if HR:
                record_open(
                    factor_index, factor, multiplicity,
                    "FIXED_H_TO_DEGREE_G_NOT_DIVISIBLE_BY_G",
                    pairGcd=fpprofile(FGCD),
                    geometric=geometric_profile)
                continue

            # sum (a_i+a_g*mu_i)*Ri = 1+H*V.
            leading_tags = [
                fpadd(ATAGS[i], fpmul(AG, FTAGS[i])) for i in range(15)]
            assert field_pair_labelled_sum(leading_tags) == ([CF(1)], HH)
            geom = []
            term = [CF(1)]
            for _ in range(geometric_degree):
                geom.append(term)
                term = fpscale(fpmul(term, HH), -1)
            FIELD_SOLUTION = []
            for i in range(15):
                coefficients = [
                    fpmul(leading_tags[i], value) for value in geom]
                coefficients.append(fpscale(
                    fpmul(HQ, FTAGS[i]), (-1)**geometric_degree))
                FIELD_SOLUTION.append(fvclean(coefficients))
            method = "whole_pair_gcd_constant_Bezout_finite_geometric_identity"

    assert FIELD_SOLUTION is not None and len(FIELD_SOLUTION) == 15
    assert fv_original_sum(FIELD_SOLUTION, FAA, FBB) == [[CF(1)]]
    STAT["fieldFixedOneReturns"] += 1
    emit("WHOLE_C43_FIELD_COMPLETE_NINE_LINEAR_ORIGINAL_ONE_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         originalSourceCount=15, activeSourceCount=9,
         method=method, fixedTarget="1 in K[D,V]",
         pairGcd=fpprofile(FGCD),
         geometricDegree=geometric_degree,
         completeFifteenMultipliers=[
             fvprofile(value) for value in FIELD_SOLUTION],
         noDOrVRootChosen=True,
         ordinaryModulusAndThicknessNotYetClaimed=True,
         statistics=dict(STAT))

    BASE_TAGS = [fvlift(value) for value in FIELD_SOLUTION]
    base_sum = sum((BASE_TAGS[i]*BNUM[i] for i in range(15)), BZERO)
    BASE_B = bexact(BONE-base_sum, factor_b)
    assert base_sum+BASE_B*factor_b == BONE
    BASE_RAW_TAGS = [BASE_TAGS[i]*BDEN[i] for i in range(15)]
    for i in range(15):
        eq_u(RAW[i]*DEN[i],
             Up([Rat(NUM_A[i]), Rat(), Rat(NUM_B[i])]))
    base_profiles = [{
        "index": i, "label": LABELS[i],
        "actualOriginalNumerator": bprofile(BNUM[i]),
        "actualWholeOriginalDenominator": bprofile(BDEN[i]),
        "ordinaryNumeratorMultiplier": bprofile(BASE_TAGS[i]),
        "ordinaryRawMultiplier": bprofile(BASE_RAW_TAGS[i]),
        "nonzero": bool(BASE_TAGS[i]),
    } for i in range(15)]
    base_certificate = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity, "method": method,
        "sourceProfiles": base_profiles,
        "ordinaryModulusCofactor": bprofile(BASE_B),
        "exactIdentity": "sum Ai*NUMi + B*phi = 1",
    }
    base_sha = hashlib.sha256(json.dumps(
        base_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    BASE_TAG_NODES = [pleaf(value) for value in BASE_TAGS]
    BASE_B_NODE = pleaf(BASE_B)
    BASE_RULE = rule(
        "expanded_whole_field_original_base_identity",
        factorIndex=factor_index, factor=factor_node,
        tags=BASE_TAG_NODES, sources=SOURCE_NODES,
        modulusCofactor=BASE_B_NODE, target=PONE,
        actualExpandedReturn=True, certificateSha256=base_sha,
        identity="sum Ai*NUMi + B*phi = 1")
    STAT["fieldOrdinaryBaseReturns"] += 1
    emit("WHOLE_C43_FIELD_FIFTEEN_ORIGINAL_ACTUAL_DEN_MODULUS_ONE_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceCount=15, sourceProfiles=base_profiles,
         ordinaryModulusCofactor=bprofile(BASE_B),
         exactIdentity="sum Ai*NUMi+B*phi=1",
         ordinaryBaseCertificateSha256=base_sha,
         noExtraPhysicalClearingUnit=True,
         allActualOriginalDenominatorsReturned=True,
         statistics=dict(STAT))

    BF_NODE = pmul(BASE_B_NODE, factor_node)
    GEO_NODE = psum([ppow(BF_NODE, j) for j in range(multiplicity)])
    THICK_TAGS = [pmul(value, GEO_NODE) for value in BASE_TAG_NODES]
    THICK_B = ppow(BASE_B_NODE, multiplicity)
    THICK_MODULUS = ppow(factor_node, multiplicity)
    THICK_RULE = rule(
        "ordinary_geometric_sum_full_original_multiplicity",
        inputRule=BASE_RULE, factorIndex=factor_index,
        originalMultiplicity=multiplicity,
        baseTags=BASE_TAG_NODES, baseCofactor=BASE_B_NODE,
        baseFactor=factor_node, geometricSum=GEO_NODE,
        tags=THICK_TAGS, sources=SOURCE_NODES,
        modulus=THICK_MODULUS, modulusCofactor=THICK_B, target=PONE,
        universalIdentity="1-(B*phi)^m=(1-B*phi)*sum((B*phi)^j,j=0..m-1)")
    STAT["originalMultiplicityReturns"] += 1
    emit("WHOLE_C43_FIELD_ALL_ORIGINAL_MULTIPLICITY_ORDINARY_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         exactIdentity="sum thickAi*NUMi+B^m*phi^m=1",
         ordinaryBaseCertificateSha256=base_sha,
         proofRule=THICK_RULE, dag=dag_checkpoint(), statistics=dict(STAT))

    NEXT_TAGS = [
        padd(ACC_TAGS[i],
             pprod([ACC_B, ACC_MODULUS, THICK_TAGS[i]]))
        for i in range(15)]
    NEXT_B = pmul(ACC_B, THICK_B)
    NEXT_MODULUS = pmul(ACC_MODULUS, THICK_MODULUS)
    NEXT_RULE = rule(
        "ordinary_complete_closed_product_glue",
        previousRule=ACC_RULE, newThickRule=THICK_RULE,
        previousTags=ACC_TAGS, previousCofactor=ACC_B,
        previousModulus=ACC_MODULUS,
        newTags=THICK_TAGS, newCofactor=THICK_B,
        newModulus=THICK_MODULUS,
        tags=NEXT_TAGS, sources=SOURCE_NODES,
        modulus=NEXT_MODULUS, modulusCofactor=NEXT_B, target=PONE,
        universalIdentity="nextAi=oldAi+oldB*oldF*newAi; nextB=oldB*newB")
    CLOSED_PRODUCT *= factor**multiplicity
    CLOSED_INDICES.append(factor_index)
    ACC_TAGS, ACC_B, ACC_MODULUS = NEXT_TAGS, NEXT_B, NEXT_MODULUS
    ACC_RULE = NEXT_RULE
    STAT["wholeProductGlueReturns"] += 1
    result = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity, "closed": True,
        "method": method, "baseCertificateSha256": base_sha,
        "cumulativeClosedDegree": int(CLOSED_PRODUCT.degree()),
        "cumulativeClosedProduct": uprofile(CLOSED_PRODUCT),
        "proofRule": ACC_RULE,
    }
    FIELD_SUMMARIES.append(result)
    emit("WHOLE_C43_FIELD_AND_CUMULATIVE_PRODUCT_ORDINARY_RETURNED",
         **result, sourceCount=15, originalTarget="1",
         allOriginalMultiplicitiesRetained=True,
         allActualRawDenominatorsRetained=True,
         dag=dag_checkpoint(), statistics=dict(STAT))


# Complete factor partition, including every unresolved original multiplicity.
assert set(CLOSED_INDICES).isdisjoint(OPEN_INDICES)
assert sorted(CLOSED_INDICES+OPEN_INDICES) == list(range(len(FACTORS)))
assert fmpq_poly([FACTOR_CONSTANT])*CLOSED_PRODUCT*OPEN_PRODUCT == C43
emit("COMPLETE_C43_ORIGINAL_FACTOR_PARTITION_RETURNED",
     necessaryC43=uprofile(C43), factorConstant=str(FACTOR_CONSTANT),
     closedIndices=CLOSED_INDICES, openIndices=OPEN_INDICES,
     closedProduct=uprofile(CLOSED_PRODUCT),
     openProduct=uprofile(OPEN_PRODUCT),
     fields=FIELD_SUMMARIES,
     allOriginalMultiplicitiesRetained=True,
     allReturnedClosedFactorsHaveOrdinaryBaseThicknessAndGlue=True,
     statistics=dict(STAT))

# Eliminate the COMPLETE closed-factor cofactor with the actual old C43
# identity. There is no unnecessary conversion into a larger support power.
OPEN_SCALE = bembed(embed_x(OPEN_PRODUCT))*FACTOR_CONSTANT
FINAL_TARGET = BKOLD*OPEN_SCALE
OPEN_SCALE_NODE = pleaf(OPEN_SCALE)
FINAL_TARGET_NODE = pmul(KOLD_NODE, OPEN_SCALE_NODE)
FINAL_TAGS = [
    padd(pprod([KOLD_NODE, OPEN_SCALE_NODE, ACC_TAGS[i]]),
         pmul(ACC_B, OLD_TAG_NODES[i]))
    for i in range(15)]
FINAL_RULE = rule(
    "eliminate_complete_closed_product_against_actual_C43",
    oldRule=OLD_RULE, accumulatedRule=ACC_RULE,
    originalC43=C43_NODE, paidFactor=KOLD_NODE,
    factorConstant=str(FACTOR_CONSTANT),
    closedProduct=ACC_MODULUS,
    openProductWithFactorConstant=OPEN_SCALE_NODE,
    actualFactorProductReturned=True,
    oldTags=OLD_TAG_NODES, accumulatedTags=ACC_TAGS,
    accumulatedCofactor=ACC_B, sources=SOURCE_NODES,
    tags=FINAL_TAGS, target=FINAL_TARGET_NODE,
    universalIdentity=(
        "C43=kappa*Fclosed*Fopen; sum Oi*Ni=Kold*C43; "
        "sum Ai*Ni+B*Fclosed=1; "
        "sum (Kold*kappa*Fopen*Ai+B*Oi)*Ni=Kold*kappa*Fopen"))

FINAL_RAW_TAGS = [
    pmul(FINAL_TAGS[i], DEN_NODES[i]) for i in range(15)]
for i in range(15):
    eq_u(RAW[i]*DEN[i],
         Up([Rat(NUM_A[i]), Rat(), Rat(NUM_B[i])]))
RAW_RULE = rule(
    "all_fifteen_actual_raw_denominators_back_to_original_values",
    inputRule=FINAL_RULE, originalNumerators=SOURCE_NODES,
    actualOriginalDenominators=DEN_NODES,
    numeratorTags=FINAL_TAGS, rawTags=FINAL_RAW_TAGS,
    target=FINAL_TARGET_NODE,
    actualDenominatorIdentitiesReturned=True,
    identity="NUMi=DENi*RAWi; sum (Li*DENi)*RAWi=Kold*kappa*Fopen")
STAT["finalOriginalRawDagReturns"] += 1
final_certificate = {
    "oldNecessaryC43": uprofile(C43),
    "oldPaidFactor": uprofile(REMOVED),
    "factorConstant": str(FACTOR_CONSTANT),
    "closedProduct": uprofile(CLOSED_PRODUCT),
    "openProduct": uprofile(OPEN_PRODUCT),
    "closedIndices": CLOSED_INDICES,
    "openIndices": OPEN_INDICES,
    "originalNumeratorNodes": SOURCE_NODES,
    "actualDenominatorNodes": DEN_NODES,
    "finalNumeratorTags": FINAL_TAGS,
    "finalOriginalRawTags": FINAL_RAW_TAGS,
    "targetNode": FINAL_TARGET_NODE,
    "targetProfile": bprofile(FINAL_TARGET),
    "rawRule": RAW_RULE,
    "exactIdentity": "sum Li*NUMi=Kold*kappa*Fopen",
    "exactRawIdentity": "sum (Li*DENi)*RAWi=Kold*kappa*Fopen",
    "dag": dag_checkpoint(),
}
final_sha = hashlib.sha256(json.dumps(
    final_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_C43_FIELDS_ORIGINAL_MULTIPLICITIES_COMPLETE_ORDINARY_DAG_RETURNED",
     certificate=final_certificate, certificateSha256=final_sha,
     fieldSummaries=FIELD_SUMMARIES,
     completeDagNodes=PNODES, completeDagRules=PROOF_RULES,
     noFullCoefficientPayload=True,
     noExtraSupportOrUnpaidPureCFactorRemoved=True,
     statistics=dict(STAT))

all_fields_closed = int(OPEN_PRODUCT.degree()) == 0
assert not all_fields_closed or OPEN_PRODUCT == UO
emit("FINAL_ENTIRE_PZERO_EXACT_KZERO_ORIGINAL_ORDINARY_UNIT" if all_fields_closed
     else "FINAL_ORIGINAL_PZERO_EXACT_KZERO_REMAINING_C43_FACTOR_COVER",
     exactModel="all-unit rank-five 3+2, p=0,K=0",
     originalSourceCount=15, activeSourceCount=9,
     totalQQFactorCount=len(FACTORS),
     ordinaryClosedFactorCount=len(CLOSED_INDICES),
     remainingFactorCount=len(OPEN_INDICES),
     openProduct=uprofile(OPEN_PRODUCT),
     actualLiteralTarget=bprofile(FINAL_TARGET),
     exactModelOrdinaryUnit=all_fields_closed,
     wholePZeroFollowsOnlyByPublishedOriginalKSquareFiniteLift=all_fields_closed,
     ifNonconstantWholePZeroNecessaryPower=2,
     generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
     originalMultiplicityAndActualDenominatorsComplete=True,
     noSelectedRootsNoUnpaidHeadsNoExtraTarget=True,
     certificateSha256=final_sha, dag=dag_checkpoint(),
     statistics=dict(STAT))
