#!/usr/bin/env python3
"""NEW FIRST: all C39 constant fields of the complete original 3+2 t=0 face.

The successful 4009 projection is regenerated solely as required input
inside this SAME 120 second / 1 GiB invocation. The whole QQ factorization
of its necessary C39 is retained, with every original multiplicity.
In each whole constant field QQ[x]/phi, all fifteen actual numerator and
denominator columns and the literal paid support are returned before
the fixed seven-source scan. The only field target is S^degree(g).
A zero whole gcd or a nonzero target remainder retains the whole factor.

Every successful field receives an expanded ordinary modulus certificate,
its full original multiplicity by a finite geometric identity, complete
product glue, and the final original fifteen-tag/raw-denominator return.
No D root, extra source, support exponent search, or pre-execution is used.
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
     face="ORIGINAL_RANK_FIVE_ALL_UNIT_THREE_PLUS_TWO_EXACT_TZERO",
     newGoal="WHOLE_C39_ALL_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_ALL_FIFTEEN_ORDINARY",
     requiredSuccessfulInputRun="46392990404/job141759812920/attempt1",
     successfulPrefixRegeneratedOnlyInsideThisBudget=True,
     mathematicalInvocation=1, sourceCount=15, activeSourceCount=7,
     target="all QQ[x]/phi fields; fixed literal S^degree(whole seven gcd) per field",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint",
     noPreExecutionOrPilot=True, coefficientOutput=False,
     selectedRoots=False, olderMathematicalEntryInvoked=False,
     noUnknownXOrDHeadRemoved=True)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactPhysicalProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "exactUnivariateProducts": 0,
    "zPolynomialDivisionReturns": 0, "labelledGcdReturns": 0,
    "originalSourceScans": 0, "actualTargetReturns": 0,
    "ordinaryOriginalReturns": 0, "paidPureXDivisions": 0,
}
CTX = fmpq_mpoly_ctx.get(("x", "D"), "lex")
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




# The literal original coordinates are x and D. No x root is chosen.
xx, DD = Rat(xp), Rat(zp)
cc, gg = 2*xx-1, 3*DD-2
bb = 2*(DD-1)**3/gg
aa = 1-bb
vv = (2*xx**3-bb*(3*xx-1))/(3*cc)
pp = xx-bb-vv
AA = xx**2-bb/2-vv
ZZ = DD**2-DD+aa/2
FF = (1-DD)*xx+ZZ+pp/2
hh = DD-aa
ee = 2*xx*FF-xx*pp-(bb+vv)*DD-AA
kk = -4*AA*(FF-pp)-4*(xx*pp-AA)*DD+2*cc*ee
jj = ee-aa*vv-kk
MM = 2*FF-aa*xx-bb*DD-ee
ss = MM-aa*pp-bb*hh-jj
WW = jj-vv*hh
ZG = ss-2*pp*hh
RB = (1-DD)*xx-FF+ZZ+pp/2

# Both factors are actual paid units on the original t=0 face:
# c is paid on the general original graph; 3D-2 is paid by the
# original PB identity. No other factor is used to certify a denominator.
PAID_SUPPORT = (2*xp-1)*(3*zp-2)
PAID_CACHE = set()

def paid_den(denominator):
    denominator = poly(denominator)
    assert denominator
    key0 = str(denominator)
    if key0 in PAID_CACHE:
        return
    left = denominator
    while int(left.total_degree()) > 0:
        tick()
        common = left.gcd(PAID_SUPPORT)
        if int(common.total_degree()) <= 0:
            break
        left = exact(left, common)
    assert int(left.total_degree()) == 0, (
        "unpaid actual physical denominator", profile(left))
    PAID_CACHE.add(key0)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

class Loc:
    """The entire epsilon^3=0 times delta^2=0 algebra over QQ(x,D)."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            value = Rat(values[0])
            self.c = (value, Rat(), Rat(), value, Rat())
        elif len(values) == 5:
            self.c = tuple(Rat(value) for value in values)
        else:
            assert not values
            self.c = tuple(Rat() for _ in range(5))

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
        out = [Rat() for _ in range(5)]
        for j in range(3):
            out[j] = sumr(self.c[i]*other.c[j-i] for i in range(j+1))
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

# t=0 kills q,r,w,ell. The genuine -2p*epsilon row remains.
T0 = Loc(0, 0, pp, 1, vv)
T1 = Loc(0, -2*pp, 0, 0, 0)
T2 = Loc(pp, 0, ss, hh, jj)
TB = Loc(1, 0, hh, 0, 0)
TB1 = Loc(vv, 0, jj, 0, kk)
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
            -sumr(tr[i]*tau(square[j-i]) for i in range(j+1))*Rat(3)/2
            +sumr(tr[i]*tr[k]*tr[j-i-k]
                  for i in range(j+1) for k in range(j-i+1)))
        nj = (
            tau((d0-Loc(FF))*square[j])/2
            -sumr(tr[i]*dtr[j-i] for i in range(j+1))
            +sumr(tr[i]*tr[j-i] for i in range(j+1))*FF
            +sumr(tau(gamma[i]*Dop(gamma[j-i]))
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

# All fifteen actual values exist before any recovery or projection.
for value in [xx, DD, cc, gg, bb, aa, vv, pp, AA, ZZ, FF,
              hh, ee, kk, jj, MM, ss, WW, ZG, RB]:
    paid(value)
for row in ROWS:
    for entry in row.c:
        paid(entry)
for source in RAW:
    paid(source)
assert d0 == Loc(xx, 0, MM, DD, ee)
eqr(tau(d0), 2*FF)
eqr(xx, pp+bb+vv)
eqr(AA, xx**2-bb/2-vv)
eqr(RB, 0)
eqr(WW, ee-vv*DD-kk)

# There are SEVEN identically recovered zero values, not eight.
# NB_first is kept and returned as the displayed dependent original row.
ZERO_RECOVERY_INDICES = [0, 1, 3, 5, 6, 10, 11]
ACTIVE_INDICES = [2, 4, 7, 8, 12, 13, 14]
DEPENDENT_INDEX = 9
for index in ZERO_RECOVERY_INDICES:
    eqr(RAW[index], 0)
eqr(RAW[DEPENDENT_INDEX],
    2*vv*RAW[8]+RAW[13]*(WW+kk)/2)
eqr(RAW[4]-3*vv*RAW[3],
    3*((ZZ-DD+Rat(1)/2)*WW+ZZ*kk))
eqr((RAW[14]-vv*RAW[13])/2,
    (1-xx+2*FF-2*DD)*WW+(2*FF-3*DD)*kk-vv*ZZ)

NUM = [source.n for source in RAW]
DEN = [source.d for source in RAW]
for j in range(15):
    paid_den(DEN[j])
    eqr(RAW[j]*DEN[j], Rat(NUM[j]))

# A fixed complete physical support, before the generic gcd.
# These are exactly the already paid original values. No additional
# pure-x factor, Schur head, or generic row coefficient is included.
SUPPORT_VALUES = [
    ("c", cc), ("3D_minus_2", gg), ("D", DD),
    ("2D_minus_1", 2*DD-1), ("T", xx+DD-1),
    ("p", pp), ("A", AA), ("Z", ZZ), ("W", WW)]
SUPPORT = ONE
for label, value in SUPPORT_VALUES:
    paid(value)
    assert value, ("zero purported paid support", label)
    SUPPORT *= value.n
assert SUPPORT
SUPPORT_PROFILES = [
    {"label": label, "actualNumerator": profile(value.n),
     "actualDenominator": profile(value.d)}
    for label, value in SUPPORT_VALUES]
MAX_SOURCE_D_DEGREE = max(
    max((int(e[1]) for e in NUM[j].to_dict()), default=-1)
    for j in ACTIVE_INDICES)

emit("ALL_FIFTEEN_ACTUAL_SOURCES_AND_FIXED_SEVEN_ROWS_RETURNED",
     sourceCount=15, sourceOrder=LABELS,
     recoveredZeroIndices=ZERO_RECOVERY_INDICES,
     dependentOriginalIndex=DEPENDENT_INDEX,
     dependentIdentity="NB1=2*v*NB+EB*(W+k)/2",
     activeOrder=ACTIVE_INDICES, activeCount=7,
     actualPhysicalAlgebra="epsilon^3=0 TIMES delta^2=0",
     trueT1Minus2pEpsilonRetained=True,
     originalN2IncludesTrueT1Square=True,
     actualMeanAndTraceReturned=True,
     paidDenominatorSupport=profile(PAID_SUPPORT),
     fixedActualPhysicalSupport=profile(SUPPORT),
     supportFactorProfiles=SUPPORT_PROFILES,
     maxNonzeroSourceDDegree=MAX_SOURCE_D_DEGREE,
     sourceProfiles=[
         {"index": j, "label": LABELS[j],
          "actualNumerator": profile(NUM[j]),
          "actualDenominator": profile(DEN[j])}
         for j in range(15)],
     originalRestorationRB="RB=(NB1-2vNB-EB(W+k)/2)/W; W already paid",
     noIndividualUnknownXOrDHeadInverted=True,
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
    """QQ(x) only for D projection; every unknown denominator is later cleared."""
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
        "maxNumeratorXDegree": max(
            (int(c0.n.degree()) for c0 in value if c0), default=-1),
        "maxDenominatorXDegree": max(
            (int(c0.d.degree()) for c0 in value if c0), default=-1),
        "sha256": hashlib.sha256(encoded).hexdigest(),
    }


ORIGINAL = [zfrom_poly(value) for value in NUM]
for value in ORIGINAL:
    assert all(coefficient.d == UO for coefficient in value)

def labelled_sum(tags):
    value = []
    for j in range(15):
        value = zadd(value, zmul(tags[j], ORIGINAL[j]))
    return value

def zpow(value, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    result, power = [QR(1)], zclean(value)
    while exponent:
        tick()
        if exponent & 1:
            result = zmul(result, power)
        exponent //= 2
        if exponent:
            power = zmul(power, power)
    return result

GCD = []
GCD_TAGS = [[] for _ in range(15)]
for position, index in enumerate(ACTIVE_INDICES):
    tick()
    current = ORIGINAL[index]
    current_tags = [[] for _ in range(15)]
    current_tags[index] = [QR(1)]
    assert labelled_sum(current_tags) == current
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
            zadd(zmul(left_multiplier, GCD_TAGS[j]),
                 zmul(right_multiplier, current_tags[j]))
            for j in range(15)]
        GCD = new_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_SEVEN_ORIGINAL_SOURCE_GCD_WITH_ALL_FIFTEEN_TAGS_RETURNED",
         scanPosition=position, originalIndex=index,
         currentSource=zprofile(current), currentGcd=zprofile(GCD),
         scannedSourceCount=position+1, allFifteenTagsRetained=True,
         fixedTargetRule="S^degree(whole fixed gcd)",
         statistics=dict(STAT))

assert STAT["originalSourceScans"] == 7
if not GCD:
    emit("FINAL_UNRESOLVED_EXACT_TZERO_ALL_SEVEN_GENERIC_SOURCES_ZERO",
         originalSourceCount=15, activeCount=7,
         activeOrder=ACTIVE_INDICES, fullGenericGcd=zprofile(GCD),
         allUnknownXAndDFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         exactTZeroFaceOnly=True, generalThreePlusTwoStillOpen=True,
         noFactorizationOrFieldsEntered=True,
         statistics=dict(STAT))
    sys.exit(0)

# One fixed support target; no exponent search or alternate source.
# If g is constant, this is 1. If all irreducible factors of g are in S,
# degree(g) already dominates every multiplicity, so this fixed power
# suffices without factoring g or increasing a budget.
TARGET_POWER = len(GCD)-1
assert 0 <= TARGET_POWER <= MAX_SOURCE_D_DEGREE
SUPPORT_Z = zfrom_poly(SUPPORT)
GENERIC_TARGET = zpow(SUPPORT_Z, TARGET_POWER)
TARGET_QUOTIENT, TARGET_REMAINDER = zdivmod(GENERIC_TARGET, GCD)
if TARGET_REMAINDER:
    emit("FINAL_UNRESOLVED_EXACT_TZERO_FIXED_SUPPORT_TARGET",
         originalSourceCount=15, activeCount=7,
         activeOrder=ACTIVE_INDICES,
         fullGenericGcd=zprofile(GCD),
         fixedSupport=profile(SUPPORT), targetPower=TARGET_POWER,
         actualTarget=zprofile(GENERIC_TARGET),
         actualRemainder=zprofile(TARGET_REMAINDER),
         noAlternativeSourcePowerOrTarget=True,
         allUnknownXAndDFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         exactTZeroFaceOnly=True, generalThreePlusTwoStillOpen=True,
         noFactorizationOrFieldsEntered=True,
         statistics=dict(STAT))
    sys.exit(0)

TARGET_TAGS = [zmul(TARGET_QUOTIENT, value) for value in GCD_TAGS]
assert labelled_sum(TARGET_TAGS) == GENERIC_TARGET
assert GENERIC_TARGET == zfrom_poly(SUPPORT**TARGET_POWER)
STAT["actualTargetReturns"] += 1
emit("FIXED_SUPPORT_TARGET_WITH_ALL_FIFTEEN_ORIGINAL_LABELS_RETURNED",
     activeCount=7, originalSourceCount=15,
     target="literal S^degree(gcd) over QQ(x)[D]",
     targetPower=TARGET_POWER, fixedSupport=profile(SUPPORT),
     actualTarget=zprofile(GENERIC_TARGET),
     completeMultiplierProfiles=[zprofile(value) for value in TARGET_TAGS],
     unknownPureXDenominatorsStillUnpaid=True,
     statistics=dict(STAT))

DX = UO
for value in TARGET_TAGS:
    for coefficient in value:
        common = DX.gcd(coefficient.d)
        DX = uexact(DX, common)*coefficient.d
assert DX
ORDINARY = []
for value in TARGET_TAGS:
    out = ZERO
    for exponent, coefficient in enumerate(value):
        numerator = coefficient.n*uexact(DX, coefficient.d)
        assert numerator*coefficient.d == DX*coefficient.n
        out += embed_x(numerator)*zp**exponent
    ORDINARY.append(out)
assert len(ORDINARY) == 15
TARGET = embed_x(DX)*(SUPPORT**TARGET_POWER)
assert sum((ORDINARY[j]*NUM[j] for j in range(15)), ZERO) == TARGET

# Each actual original denominator is returned separately, then all raw
# original sources are returned as one exact rational identity.
RAW_ORDINARY_TAGS = [ORDINARY[j]*DEN[j] for j in range(15)]
for j in range(15):
    eqr(RAW[j]*DEN[j], Rat(NUM[j]))
eqr(sumr(Rat(RAW_ORDINARY_TAGS[j])*RAW[j] for j in range(15)),
    Rat(TARGET))
STAT["ordinaryOriginalReturns"] += 1

# Only the already paid original c=2x-1 is a pure-x removal factor.
# x, x-1, 3x-1, and all other unknown pure-x factors remain in COVER.
PAID_PURE_X = fmpq_poly([-1, 2])
COVER, REMOVED = DX, UO
while int(COVER.degree()) > 0:
    common = COVER.gcd(PAID_PURE_X)
    if int(common.degree()) <= 0:
        break
    COVER = uexact(COVER, common)
    REMOVED = REMOVED*common
    STAT["paidPureXDivisions"] += 1
assert REMOVED*COVER == DX
paid_den(embed_x(REMOVED))

source_profiles = [{
    "index": j, "label": LABELS[j],
    "actualOriginalNumerator": profile(NUM[j]),
    "actualOriginalDenominator": profile(DEN[j]),
    "ordinaryNumeratorMultiplier": profile(ORDINARY[j]),
    "ordinaryRawMultiplier": profile(RAW_ORDINARY_TAGS[j]),
    "nonzero": bool(ORDINARY[j]),
} for j in range(15)]
certificate = {
    "sourceProfiles": source_profiles,
    "actualPureXClearing": uprofile(DX),
    "paidRemovedPureX": uprofile(REMOVED),
    "necessaryPureX": uprofile(COVER),
    "fixedSupport": profile(SUPPORT),
    "targetPower": TARGET_POWER,
    "literalOrdinaryTarget": profile(TARGET),
    "exactIdentity": "sum Li*NUMi=DX(x)*S^degree(gcd)",
    "rawIdentity": "sum (Li*DENi)*RAWi=DX(x)*S^degree(gcd)",
    "exactModel": "entire original t=0, with true p nonzero and true T1",
    "originalRestoration": "F-F_R=(2vNB+EB(W+k)/2-NB1)/W; W already paid",
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_RAW_ORIGINAL_DENOMINATORS_ORDINARY_RETURNED",
     originalSourceCount=15, activeCount=7,
     sourceProfiles=source_profiles,
     exactOrdinaryIdentity=certificate["exactIdentity"],
     exactRawIdentity=certificate["rawIdentity"],
     actualPureXClearing=uprofile(DX),
     paidRemovedPureX=uprofile(REMOVED),
     necessaryPureX=uprofile(COVER),
     fixedSupport=profile(SUPPORT), targetPower=TARGET_POWER,
     literalOrdinaryTarget=profile(TARGET),
     ordinaryCertificateSha256=certificate_sha,
     allUnknownXFibresRetained=True,
     noFactorizationOrConstantFieldsEntered=True,
     exactTZeroModelRestorationErrorsRetained=True,
     statistics=dict(STAT))

closed_exact_model = int(COVER.degree()) == 0
emit("SUCCESSFUL_NECESSARY_INPUT_UNEXPECTED_CONSTANT" if closed_exact_model else
     "SUCCESSFUL_NECESSARY_C39_INPUT_RETURNED_INSIDE_NEW_GOAL",
     exactModel="all-unit rank-five 3+2, complete original t=0 face",
     originalSourceCount=15, activeCount=7,
     activeOrder=ACTIVE_INDICES,
     actualPureXClearing=uprofile(DX),
     necessaryPureX=uprofile(COVER),
     paidRemovedPureX=uprofile(REMOVED),
     fixedSupport=profile(SUPPORT), targetPower=TARGET_POWER,
     literalOrdinaryTarget=profile(TARGET),
     ordinaryCertificateSha256=certificate_sha,
     exactTZeroOrdinaryUnit=closed_exact_model,
     ifNonconstantOnlyNecessaryPureX=True,
     originalFreeRhoExtensionAndPaidScaleDescentRetained=True,
     generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
     noUnpaidHeadOrSelectedRoot=True, noOldMathematicalEntryInvoked=True,
     statistics=dict(STAT))



# ---------------------------------------------------------------------------
# New target: every C39 constant field and every original multiplicity.
# The successful prefix is required input construction under this same timer.
# ---------------------------------------------------------------------------
STAT.update({
    "newInputProfileReturns": 0, "completeQQFactorizations": 0,
    "fieldCoefficientReductions": 0, "fieldInverseReturns": 0,
    "fieldPolynomialDivisionReturns": 0, "fieldLabelReturns": 0,
    "fieldOriginalSourceScans": 0, "fieldInputModulusReturns": 0,
    "fieldFixedTargetReturns": 0, "fieldOrdinaryBaseReturns": 0,
    "originalMultiplicityReturns": 0, "wholeProductGlueReturns": 0,
    "finalOriginalRawDagReturns": 0,
})
C39 = COVER
OLD_ORDINARY = list(ORDINARY)
OLD_K_POLY = embed_x(REMOVED)
OLD_TARGET_POWER = TARGET_POWER
assert uprofile(C39) == {
    "degree": 39, "terms": 39,
    "sha256": "82cc0f92b9f06b0cd2b45c5a886b48824e80102e28a0dd5642985bfdcb8d32b0",
}
assert int(DX.degree()) == 48
assert uprofile(DX)["sha256"] == \
       "7af8d117dc41ce15e79abf350aa0a2e566dd0d91983373cfab35a7504bfb755d"
assert int(REMOVED.degree()) == 9 and OLD_TARGET_POWER == 0
assert certificate_sha == \
       "a276b06ae5838b6a01526a782d6ec329ac9f96598ed8b6c07c9d500958fc6bbc"
assert sum((OLD_ORDINARY[i]*NUM[i] for i in range(15)), ZERO) == \
       OLD_K_POLY*embed_x(C39)*SUPPORT**OLD_TARGET_POWER
assert int(C39.gcd(PAID_PURE_X).degree()) == 0
STAT["newInputProfileReturns"] += 1
emit("NEW_C39_SUCCESSFUL_INPUT_RETURNED_INSIDE_CURRENT_BUDGET",
     exactNecessaryC39=uprofile(C39), actualClearing=uprofile(DX),
     oldPaidFactor=uprofile(REMOVED), oldSupportPower=OLD_TARGET_POWER,
     sourceCount=15, activeOrder=ACTIVE_INDICES,
     oldIdentity="sum Oi*NUMi=Kold*C39*S^e0",
     newFieldTarget="S^degree(whole fixed seven-source gcd) in (QQ[x]/phi)[D]",
     literalPaidSupport=profile(SUPPORT),
     allUnknownXAndDFibresRetained=True,
     previousSuccessfulPrefixIsRequiredInputOnly=True,
     noIndependentOldEntryPoint=True, statistics=dict(STAT))

factor_constant, factor_data = C39.factor(monic=True)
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
assert factor_product == C39
assert sum(int(f.degree())*m for f, m in FACTORS) == 39
STAT["completeQQFactorizations"] += 1
emit("COMPLETE_C39_ALL_QQ_FACTORS_AND_ORIGINAL_MULTIPLICITIES_RETURNED",
     necessaryC39=uprofile(C39), factorCount=len(FACTORS),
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
    """The entire exact constant field QQ[x]/(FMOD), never a chosen root."""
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
    """QQ[x,D] -> (QQ[x]/FMOD)[D], with no polynomial in D inverted."""
    value = poly(value)
    degree_z = max((int(e[1]) for e in value.to_dict()), default=-1)
    coefficients = [ZERO for _ in range(degree_z+1)]
    for exponent, coefficient in value.to_dict().items():
        coefficients[int(exponent[1])] += coefficient*xp**int(exponent[0])
    return fpclean([CF(pure_x(coefficient)) for coefficient in coefficients])

def fplift(value):
    """Canonical degree-x < deg(FMOD) polynomial representative."""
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


def fppow(value, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    result, power = [CF(1)], fpclean(value)
    while exponent:
        tick()
        if exponent & 1:
            result = fpmul(result, power)
        exponent //= 2
        if exponent:
            power = fpmul(power, power)
    return result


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
    value = poly(value)
    if not value:
        return PZERO
    if value == ONE:
        return PONE
    key = str(value)
    if key in PLEAF_CACHE:
        old = PLEAF_CACHE[key]
        assert PLEAVES[old] == value
        return old
    index = pnode({"op": "polynomial", "serial": len(PLEAVES),
                   "profile": profile(value)})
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


SOURCE_NODES = [pleaf(value) for value in NUM]
DEN_NODES = [pleaf(value) for value in DEN]
OLD_TAG_NODES = [pleaf(value) for value in OLD_ORDINARY]
KOLD_NODE, C39_NODE = pleaf(OLD_K_POLY), pleaf(embed_x(C39))
SUPPORT_NODE = pleaf(SUPPORT)
OLD_RULE = rule(
    "expanded_actual_old_C39_ordinary_identity",
    sources=SOURCE_NODES, tags=OLD_TAG_NODES,
    paidFactor=KOLD_NODE, C39=C39_NODE,
    support=SUPPORT_NODE, supportPower=OLD_TARGET_POWER,
    target=pprod([KOLD_NODE, C39_NODE,
                  ppow(SUPPORT_NODE, OLD_TARGET_POWER)]),
    actualExpandedReturn=True,
    identity="sum Oi*NUMi=Kold*C39*S^e0")
ACC_TAGS = [PZERO]*15
ACC_B, ACC_MODULUS, ACC_TARGET = PONE, PONE, PONE
ACC_EXPONENT = 0
ACC_RULE = rule(
    "initial_closed_product_identity",
    tags=ACC_TAGS, sources=SOURCE_NODES, cofactor=ACC_B,
    modulus=ACC_MODULUS, target=ACC_TARGET, identity="0+1*1=1")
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
    emit("WHOLE_C39_FIELD_RETAINED_WITH_ALL_ORIGINAL_MULTIPLICITY",
         **result,
         fixedTargetRule="S^degree(whole fixed seven-source gcd)",
         noAlternativeTargetPowerOrSource=True,
         noExistenceClaim=True, statistics=dict(STAT))


for factor_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FMOD = factor
    FIELD_INVERSE_CACHE.clear()
    factor_embedded = embed_x(factor)
    factor_node = pleaf(factor_embedded)

    # All fifteen actual numerator and denominator columns are formed first.
    # Actual denominators are NOT inverted as polynomials in D.
    # Constant-field inverses used by Euclid carry their phi cofactors.
    FNUM = [fpfrom_poly(value) for value in NUM]
    FDEN = [fpfrom_poly(value) for value in DEN]
    FSUPPORT = fpfrom_poly(SUPPORT)
    field_inputs = []
    for i in range(15):
        lift_n, cof_n = modulus_return(NUM[i], FNUM[i], factor)
        lift_d, cof_d = modulus_return(DEN[i], FDEN[i], factor)
        assert FDEN[i], ("actual denominator identically zero modulo phi", i)
        eqr(RAW[i]*DEN[i], Rat(NUM[i]))
        field_inputs.append({
            "index": i, "label": LABELS[i],
            "actualNumerator": fpprofile(FNUM[i]),
            "actualDenominator": fpprofile(FDEN[i]),
            "numeratorLift": profile(lift_n),
            "numeratorModulusCofactor": profile(cof_n),
            "denominatorLift": profile(lift_d),
            "denominatorModulusCofactor": profile(cof_d),
        })
    lift_s, cof_s = modulus_return(SUPPORT, FSUPPORT, factor)
    field_max_degree = max((len(FNUM[i])-1 for i in ACTIVE_INDICES),
                           default=-1)
    assert field_max_degree <= MAX_SOURCE_D_DEGREE
    emit("WHOLE_C39_FIELD_ALL_FIFTEEN_ACTUAL_SOURCES_DEN_AND_SUPPORT_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceCount=15, activeOrder=ACTIVE_INDICES,
         actualModulusReturnCount=31,
         sourceProfiles=field_inputs,
         literalSupport=fpprofile(FSUPPORT),
         supportLift=profile(lift_s),
         supportModulusCofactor=profile(cof_s),
         maxNonzeroSourceDDegree=field_max_degree,
         exactField="QQ[x]/phi", selectedRoot=False,
         noPolynomialInDInverted=True,
         allActualDenominatorsReturned=True,
         statistics=dict(STAT))

    FGCD = []
    FTAGS = [[] for _ in range(15)]
    scan_profiles = []
    for scan_position, original_index in enumerate(ACTIVE_INDICES):
        tick()
        current = FNUM[original_index]
        current_tags = [[] for _ in range(15)]
        current_tags[original_index] = [CF(1)]
        assert fp_labelled_sum(current_tags, FNUM) == current
        if not current:
            pass
        elif not FGCD:
            inverse = CF(1)/current[-1]
            FGCD = fpscale(current, inverse)
            FTAGS = [fpscale(value, inverse) for value in current_tags]
        elif len(FGCD) == 1:
            assert FGCD == [CF(1)]
            quotient, remainder = fpdivmod(current, FGCD)
            assert not remainder
        else:
            new_gcd, left_multiplier, right_multiplier = fpegcd(FGCD, current)
            FTAGS = [
                fpadd(fpmul(left_multiplier, FTAGS[i]),
                      fpmul(right_multiplier, current_tags[i]))
                for i in range(15)]
            FGCD = new_gcd
        assert fp_labelled_sum(FTAGS, FNUM) == FGCD
        STAT["fieldOriginalSourceScans"] += 1
        STAT["fieldLabelReturns"] += 1
        scan_profiles.append({
            "scanPosition": scan_position, "originalIndex": original_index,
            "sourceDDegree": len(current)-1, "gcdDDegree": len(FGCD)-1})
    assert len(scan_profiles) == 7
    emit("WHOLE_C39_FIELD_FIXED_ALL_SEVEN_ORIGINAL_GCD_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         fullGcd=fpprofile(FGCD), scanCount=7,
         fixedScans=scan_profiles, sourceCount=15,
         completeFifteenTags=[fpprofile(value) for value in FTAGS],
         exactIdentity="sum mui*NUMi=g(D) modulo phi",
         noBaseOrMultiplicityClosureYet=True, statistics=dict(STAT))

    if not FGCD:
        record_open(
            factor_index, factor, multiplicity,
            "ALL_SEVEN_ORIGINAL_NUMERATORS_ZERO_IN_WHOLE_FIELD",
            fullGcd=fpprofile(FGCD),
            allFifteenInputsAndSevenScansReturned=True)
        continue

    # The only target exponent is determined by the complete fixed gcd.
    # This is not a search over powers, rows, factors, or roots.
    FIELD_EXPONENT = len(FGCD)-1
    assert 0 <= FIELD_EXPONENT <= field_max_degree
    FIELD_TARGET = fppow(FSUPPORT, FIELD_EXPONENT)
    FIELD_QUOTIENT, FIELD_REMAINDER = fpdivmod(FIELD_TARGET, FGCD)
    emit("WHOLE_C39_FIELD_ONE_FIXED_SUPPORT_TARGET_DIVISION_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         fullGcd=fpprofile(FGCD), support=fpprofile(FSUPPORT),
         fixedExponent=FIELD_EXPONENT,
         actualTarget=fpprofile(FIELD_TARGET),
         actualQuotient=fpprofile(FIELD_QUOTIENT),
         actualRemainder=fpprofile(FIELD_REMAINDER),
         noAlternativePowerOrSource=True, statistics=dict(STAT))
    if FIELD_REMAINDER:
        record_open(
            factor_index, factor, multiplicity,
            "FIXED_S_TO_DEGREE_G_NOT_DIVISIBLE_BY_COMPLETE_GCD",
            fullGcd=fpprofile(FGCD), fixedExponent=FIELD_EXPONENT,
            actualRemainder=fpprofile(FIELD_REMAINDER))
        continue

    FIELD_SOLUTION = [
        fpmul(FIELD_QUOTIENT, value) for value in FTAGS]
    assert fp_labelled_sum(FIELD_SOLUTION, FNUM) == FIELD_TARGET
    STAT["fieldFixedTargetReturns"] += 1
    emit("WHOLE_C39_FIELD_COMPLETE_FIXED_TARGET_FIFTEEN_LABELS_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         originalSourceCount=15, activeSourceCount=7,
         fullGcd=fpprofile(FGCD), fixedExponent=FIELD_EXPONENT,
         actualTarget=fpprofile(FIELD_TARGET),
         completeFifteenMultipliers=[
             fpprofile(value) for value in FIELD_SOLUTION],
         noDRootChosen=True, noPhysicalConstantFieldUnitGuessed=True,
         ordinaryModulusAndThicknessNotYetClaimed=True,
         statistics=dict(STAT))

    BASE_TAGS = [fplift(value) for value in FIELD_SOLUTION]
    BASE_TARGET = SUPPORT**FIELD_EXPONENT
    base_sum = sum((BASE_TAGS[i]*NUM[i] for i in range(15)), ZERO)
    BASE_B = exact(BASE_TARGET-base_sum, factor_embedded)
    assert base_sum+BASE_B*factor_embedded == BASE_TARGET
    BASE_RAW_TAGS = [BASE_TAGS[i]*DEN[i] for i in range(15)]
    for i in range(15):
        eqr(RAW[i]*DEN[i], Rat(NUM[i]))
    base_profiles = [{
        "index": i, "label": LABELS[i],
        "actualOriginalNumerator": profile(NUM[i]),
        "actualWholeOriginalDenominator": profile(DEN[i]),
        "ordinaryNumeratorMultiplier": profile(BASE_TAGS[i]),
        "ordinaryRawMultiplier": profile(BASE_RAW_TAGS[i]),
        "nonzero": bool(BASE_TAGS[i]),
    } for i in range(15)]
    base_certificate = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity,
        "fixedExponent": FIELD_EXPONENT,
        "literalTarget": profile(BASE_TARGET),
        "sourceProfiles": base_profiles,
        "ordinaryModulusCofactor": profile(BASE_B),
        "exactIdentity": "sum Ai*NUMi + B*phi = S^e",
        "rawIdentity": "sum (Ai*DENi)*RAWi+B*phi=S^e",
    }
    base_sha = hashlib.sha256(json.dumps(
        base_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    BASE_TAG_NODES = [pleaf(value) for value in BASE_TAGS]
    BASE_B_NODE = pleaf(BASE_B)
    BASE_TARGET_NODE = ppow(SUPPORT_NODE, FIELD_EXPONENT)
    BASE_RULE = rule(
        "expanded_whole_field_original_base_identity",
        factorIndex=factor_index, factor=factor_node,
        tags=BASE_TAG_NODES, sources=SOURCE_NODES,
        actualRawTags=[pleaf(value) for value in BASE_RAW_TAGS],
        actualDenominators=DEN_NODES,
        modulusCofactor=BASE_B_NODE, target=BASE_TARGET_NODE,
        support=SUPPORT_NODE, exponent=FIELD_EXPONENT,
        actualExpandedReturn=True, allActualDenominatorIdentitiesReturned=True,
        certificateSha256=base_sha,
        identity="sum Ai*NUMi+B*phi=S^e; NUMi=DENi*RAWi")
    STAT["fieldOrdinaryBaseReturns"] += 1
    emit("WHOLE_C39_FIELD_ORIGINAL_ACTUAL_DEN_MODULUS_TARGET_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         fixedExponent=FIELD_EXPONENT, sourceCount=15,
         sourceProfiles=base_profiles,
         ordinaryModulusCofactor=profile(BASE_B),
         literalTarget=profile(BASE_TARGET),
         exactIdentity="sum Ai*NUMi+B*phi=S^e",
         exactRawIdentity="sum (Ai*DENi)*RAWi+B*phi=S^e",
         ordinaryBaseCertificateSha256=base_sha,
         noExtraPhysicalClearingUnit=True,
         allActualOriginalDenominatorsReturned=True,
         statistics=dict(STAT))

    BF_NODE = pmul(BASE_B_NODE, factor_node)
    GEO_NODE = psum([
        pmul(ppow(BASE_TARGET_NODE, multiplicity-1-j),
             ppow(BF_NODE, j))
        for j in range(multiplicity)])
    THICK_TAGS = [pmul(value, GEO_NODE) for value in BASE_TAG_NODES]
    THICK_B = ppow(BASE_B_NODE, multiplicity)
    THICK_MODULUS = ppow(factor_node, multiplicity)
    THICK_EXPONENT = FIELD_EXPONENT*multiplicity
    THICK_TARGET = ppow(SUPPORT_NODE, THICK_EXPONENT)
    assert THICK_TARGET == ppow(BASE_TARGET_NODE, multiplicity)
    THICK_RULE = rule(
        "ordinary_difference_of_powers_full_original_multiplicity",
        inputRule=BASE_RULE, factorIndex=factor_index,
        originalMultiplicity=multiplicity,
        baseTags=BASE_TAG_NODES, baseCofactor=BASE_B_NODE,
        baseFactor=factor_node, baseTarget=BASE_TARGET_NODE,
        geometricSum=GEO_NODE,
        tags=THICK_TAGS, sources=SOURCE_NODES,
        modulus=THICK_MODULUS, modulusCofactor=THICK_B,
        target=THICK_TARGET, support=SUPPORT_NODE,
        supportExponent=THICK_EXPONENT,
        universalIdentity=(
            "T^m-(B*phi)^m=(T-B*phi)*"
            "sum(T^(m-1-j)*(B*phi)^j,j=0..m-1)"))
    STAT["originalMultiplicityReturns"] += 1
    emit("WHOLE_C39_FIELD_ALL_ORIGINAL_MULTIPLICITY_ORDINARY_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         fixedBaseExponent=FIELD_EXPONENT,
         thickSupportExponent=THICK_EXPONENT,
         exactIdentity="sum thickAi*NUMi+B^m*phi^m=S^(e*m)",
         ordinaryBaseCertificateSha256=base_sha,
         proofRule=THICK_RULE, dag=dag_checkpoint(),
         statistics=dict(STAT))

    NEXT_TAGS = [
        padd(pmul(THICK_TARGET, ACC_TAGS[i]),
             pprod([ACC_B, ACC_MODULUS, THICK_TAGS[i]]))
        for i in range(15)]
    NEXT_B = pmul(ACC_B, THICK_B)
    NEXT_MODULUS = pmul(ACC_MODULUS, THICK_MODULUS)
    NEXT_EXPONENT = ACC_EXPONENT+THICK_EXPONENT
    NEXT_TARGET = ppow(SUPPORT_NODE, NEXT_EXPONENT)
    assert NEXT_TARGET == pmul(ACC_TARGET, THICK_TARGET)
    NEXT_RULE = rule(
        "ordinary_complete_closed_product_glue_with_literal_support",
        previousRule=ACC_RULE, newThickRule=THICK_RULE,
        previousTags=ACC_TAGS, previousCofactor=ACC_B,
        previousModulus=ACC_MODULUS, previousTarget=ACC_TARGET,
        newTags=THICK_TAGS, newCofactor=THICK_B,
        newModulus=THICK_MODULUS, newTarget=THICK_TARGET,
        tags=NEXT_TAGS, sources=SOURCE_NODES,
        modulus=NEXT_MODULUS, modulusCofactor=NEXT_B,
        target=NEXT_TARGET, support=SUPPORT_NODE,
        supportExponent=NEXT_EXPONENT,
        universalIdentity=(
            "nextAi=Tnew*oldAi+oldB*oldF*newAi; "
            "nextB=oldB*newB; nextF=oldF*newF; nextT=oldT*newT"))
    CLOSED_PRODUCT *= factor**multiplicity
    CLOSED_INDICES.append(factor_index)
    ACC_TAGS, ACC_B, ACC_MODULUS = NEXT_TAGS, NEXT_B, NEXT_MODULUS
    ACC_TARGET, ACC_EXPONENT, ACC_RULE = NEXT_TARGET, NEXT_EXPONENT, NEXT_RULE
    STAT["wholeProductGlueReturns"] += 1
    result = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity, "closed": True,
        "method": "fixed_whole_gcd_S_to_degree_g_ordinary_return",
        "baseExponent": FIELD_EXPONENT,
        "baseCertificateSha256": base_sha,
        "cumulativeClosedDegree": int(CLOSED_PRODUCT.degree()),
        "cumulativeClosedProduct": uprofile(CLOSED_PRODUCT),
        "cumulativeSupportExponent": ACC_EXPONENT,
        "proofRule": ACC_RULE,
    }
    FIELD_SUMMARIES.append(result)
    emit("WHOLE_C39_FIELD_AND_CUMULATIVE_PRODUCT_ORDINARY_RETURNED",
         **result, sourceCount=15,
         exactIdentity="sum AccAi*NUMi+AccB*Fclosed=S^E",
         allOriginalMultiplicitiesRetained=True,
         allActualRawDenominatorsRetained=True,
         dag=dag_checkpoint(), statistics=dict(STAT))



# The complete partition keeps every unresolved factor with its original power.
assert set(CLOSED_INDICES).isdisjoint(OPEN_INDICES)
assert sorted(CLOSED_INDICES+OPEN_INDICES) == list(range(len(FACTORS)))
assert fmpq_poly([FACTOR_CONSTANT])*CLOSED_PRODUCT*OPEN_PRODUCT == C39
emit("COMPLETE_C39_ORIGINAL_FACTOR_PARTITION_RETURNED",
     necessaryC39=uprofile(C39), factorConstant=str(FACTOR_CONSTANT),
     closedIndices=CLOSED_INDICES, openIndices=OPEN_INDICES,
     closedProduct=uprofile(CLOSED_PRODUCT),
     openProduct=uprofile(OPEN_PRODUCT), fields=FIELD_SUMMARIES,
     cumulativeSupportExponent=ACC_EXPONENT,
     allOriginalMultiplicitiesRetained=True,
     allClosedFactorsHaveActualOrdinaryBaseThicknessAndGlue=True,
     statistics=dict(STAT))

# Combine the actual old C39 identity and the complete accumulated product.
# No conversion of Kold into a larger power of S is attempted or needed.
OPEN_SCALE = embed_x(OPEN_PRODUCT)*FACTOR_CONSTANT
OPEN_SCALE_NODE = pleaf(OPEN_SCALE)
OLD_SUPPORT_NODE = ppow(SUPPORT_NODE, OLD_TARGET_POWER)
CLOSED_ELIMINATION_SCALE = pprod([
    KOLD_NODE, OPEN_SCALE_NODE, OLD_SUPPORT_NODE])
FINAL_EXPONENT = ACC_EXPONENT+OLD_TARGET_POWER
FINAL_TARGET_NODE = pprod([
    KOLD_NODE, OPEN_SCALE_NODE, ppow(SUPPORT_NODE, FINAL_EXPONENT)])
FINAL_TAGS = [
    padd(pmul(CLOSED_ELIMINATION_SCALE, ACC_TAGS[i]),
         pmul(ACC_B, OLD_TAG_NODES[i]))
    for i in range(15)]
FINAL_RULE = rule(
    "eliminate_complete_closed_product_against_actual_C39",
    oldRule=OLD_RULE, accumulatedRule=ACC_RULE,
    originalC39=C39_NODE, paidFactor=KOLD_NODE,
    factorConstant=str(FACTOR_CONSTANT),
    closedProduct=ACC_MODULUS,
    openProductWithFactorConstant=OPEN_SCALE_NODE,
    actualFactorProductReturned=True,
    oldTags=OLD_TAG_NODES, accumulatedTags=ACC_TAGS,
    accumulatedCofactor=ACC_B, sources=SOURCE_NODES,
    support=SUPPORT_NODE, oldSupportExponent=OLD_TARGET_POWER,
    accumulatedSupportExponent=ACC_EXPONENT,
    finalSupportExponent=FINAL_EXPONENT,
    tags=FINAL_TAGS, target=FINAL_TARGET_NODE,
    universalIdentity=(
        "C39=kappa*Fclosed*Fopen; sum Oi*Ni=Kold*C39*S^e0; "
        "sum Ai*Ni+B*Fclosed=S^E; "
        "sum (Kold*kappa*Fopen*S^e0*Ai+B*Oi)*Ni="
        "Kold*kappa*Fopen*S^(E+e0)"))

FINAL_RAW_TAGS = [
    pmul(FINAL_TAGS[i], DEN_NODES[i]) for i in range(15)]
for i in range(15):
    eqr(RAW[i]*DEN[i], Rat(NUM[i]))
RAW_RULE = rule(
    "all_fifteen_actual_raw_denominators_back_to_original_values",
    inputRule=FINAL_RULE, originalNumerators=SOURCE_NODES,
    actualOriginalDenominators=DEN_NODES,
    numeratorTags=FINAL_TAGS, rawTags=FINAL_RAW_TAGS,
    target=FINAL_TARGET_NODE,
    actualDenominatorIdentitiesReturned=True,
    identity=(
        "NUMi=DENi*RAWi; sum (Li*DENi)*RAWi="
        "Kold*kappa*Fopen*S^(E+e0)"))
STAT["finalOriginalRawDagReturns"] += 1
final_certificate = {
    "oldNecessaryC39": uprofile(C39),
    "oldPaidFactor": uprofile(REMOVED),
    "factorConstant": str(FACTOR_CONSTANT),
    "closedProduct": uprofile(CLOSED_PRODUCT),
    "openProduct": uprofile(OPEN_PRODUCT),
    "closedIndices": CLOSED_INDICES,
    "openIndices": OPEN_INDICES,
    "literalPhysicalSupport": profile(SUPPORT),
    "oldSupportExponent": OLD_TARGET_POWER,
    "accumulatedSupportExponent": ACC_EXPONENT,
    "finalSupportExponent": FINAL_EXPONENT,
    "originalNumeratorNodes": SOURCE_NODES,
    "actualDenominatorNodes": DEN_NODES,
    "finalNumeratorTags": FINAL_TAGS,
    "finalOriginalRawTags": FINAL_RAW_TAGS,
    "targetNode": FINAL_TARGET_NODE,
    "rawRule": RAW_RULE,
    "exactIdentity": "sum Li*NUMi=Kold*kappa*Fopen*S^(E+e0)",
    "exactRawIdentity": "sum (Li*DENi)*RAWi=Kold*kappa*Fopen*S^(E+e0)",
    "dag": dag_checkpoint(),
}
final_sha = hashlib.sha256(json.dumps(
    final_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_C39_FIELDS_ORIGINAL_MULTIPLICITIES_COMPLETE_ORDINARY_DAG_RETURNED",
     certificate=final_certificate, certificateSha256=final_sha,
     fieldSummaries=FIELD_SUMMARIES,
     completeDagNodes=PNODES, completeDagRules=PROOF_RULES,
     noFullCoefficientPayload=True,
     noExtraSupportPowerOrUnknownPureXFactorRemoved=True,
     statistics=dict(STAT))

all_fields_closed = int(OPEN_PRODUCT.degree()) == 0
assert not all_fields_closed or OPEN_PRODUCT == UO
emit("FINAL_ENTIRE_TZERO_ORIGINAL_ORDINARY_UNIT" if all_fields_closed
     else "FINAL_ORIGINAL_TZERO_REMAINING_C39_FACTOR_COVER",
     exactModel="all-unit rank-five 3+2, complete original t=0 face",
     originalSourceCount=15, activeSourceCount=7,
     fixedActiveOrder=ACTIVE_INDICES,
     totalQQFactorCount=len(FACTORS),
     ordinaryClosedFactorCount=len(CLOSED_INDICES),
     remainingFactorCount=len(OPEN_INDICES),
     openProduct=uprofile(OPEN_PRODUCT),
     literalTarget="Kold*kappa*Fopen*S^(E+e0)",
     paidFactor=uprofile(REMOVED), support=profile(SUPPORT),
     finalSupportExponent=FINAL_EXPONENT,
     exactTZeroOriginalOrdinaryUnit=all_fields_closed,
     originalModelRestorationAndPaidScaleDescentRetained=True,
     allOriginalMultiplicitiesAndActualDenominatorsComplete=True,
     ifNonconstantOnlyNecessaryRemainingPureX=True,
     generalThreePlusTwoStillOpen=True, ordinaryISPStillOpen=True,
     noSelectedRootsNoUnpaidHeadsNoAlternativeTarget=True,
     certificateSha256=final_sha, dag=dag_checkpoint(),
     statistics=dict(STAT))
