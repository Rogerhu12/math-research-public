#!/usr/bin/env python3
"""FIRST: the entire original all-unit rank-five 3+2 t=0 face.

All fifteen actual P/N/mean values are formed in the complete
epsilon^3 times delta^2 algebra before projection. The fixed seven
remaining original rows are scanned over QQ(x)[D], with all fifteen
ordinary tags retained. After the entire fixed gcd g, the one target is the literal S^deg(g),
where S is the product of displayed actual paid numerators. A single
ordinary division is attempted, without changing the power or source.
Every QQ(x) denominator is cleared to an actual pure-x polynomial; only
the already paid 2*x-1 may then be removed.

This is a new exact t=0 input. No earlier mathematical entry point
or factorization, root selection, alternate source, or pilot is run.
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
     newGoal="ALL_FIFTEEN_ORIGINAL_VALUES_FIXED_SEVEN_QQX_D_ORDINARY_PROJECTION",
     mathematicalInvocation=1, sourceCount=15, activeSourceCount=7,
     target="literal S^degree(gcd) in QQ(x)[D], then actual pure-x clearing",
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
emit("FINAL_ENTIRE_TZERO_ORIGINAL_ORDINARY_UNIT" if closed_exact_model else
     "FINAL_ENTIRE_TZERO_NECESSARY_PURE_X_ORDINARY_COVER",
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
