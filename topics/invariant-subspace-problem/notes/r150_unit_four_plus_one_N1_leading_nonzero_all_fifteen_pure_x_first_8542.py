#!/usr/bin/env python3
"""FIRST: original all-unit 4+1, N1-leading-nonzero open chart.

The original seven-source recovery is retained, and the actual N1
linearly restores w only on the explicitly declared Hline unit
chart. All fifteen original values and actual denominators are
formed before projection. The true EB gives a polynomial in z of
degree at most five, without inverting its x-dependent leading
coefficient as a physical unit.

The sole target is (z * num(Hline))^5 in the QQ(x)[z] ideal of the
fifteen actual numerators. All fifteen sources are scanned in their
fixed order, all labels are retained, and every x-dependent solve
denominator is cleared into a necessary pure-x cover. Only already
paid pure-x factors may then be removed. No root, factor, field,
unknown x fibre, alternative power, or frozen tail is selected.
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

emit("START", face="ACTUAL_RANK_FIVE_FOUR_PLUS_ONE_HLINE_NONZERO",
     target="FIFTH_POWER_OF_LITERAL_z_TIMES_num_HLINE",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     fixedOriginalSourceCount=15, fixedTargetPower=5,
     newTargetInvocation=1, python=sys.version.split()[0],
     dependency="python-flint", mathematicalInputsImported=False,
     oldTargetsReplayed=False, coefficientOutput=False,
     HlineZeroIndependentlyRetained=True)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactPhysicalProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "exactUnivariateProducts": 0,
    "zPolynomialDivisionReturns": 0, "labelledGcdReturns": 0,
    "originalSourceScans": 0, "actualTargetReturns": 0,
    "ordinaryOriginalReturns": 0, "paidPureXDivisions": 0,
}
CTX = fmpq_mpoly_ctx.get(("x", "z"), "lex")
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


# The only extra physical localization is the displayed Hline chart.
# Neither 7*x-4 nor any later x leading coefficient is declared a unit.
x, zz = Rat(xp), Rat(zp)
bb = 2*x**3/(3*x-1)
aa = 1-bb
QQ = x-bb
AA = x**2*(2*x-1)/(3*x-1)
HH = x/AA
gg = x*HH
HLINE = AA**2/x+(5-gg)*zz
K0 = x*(7*x**2+1)/(3*x-1)
K2 = (4*gg**2-5*gg-5)/AA
w = zz*(K0-K2*zz)/HLINE
OLD_X_FACTORS = [xp, xp-1, 2*xp-1, 3*xp-1]
OLD_X_SUPPORT = ONE
for value in OLD_X_FACTORS:
    OLD_X_SUPPORT *= value
S_LITERAL = zp*HLINE.n
OLD_SUPPORT = OLD_X_SUPPORT*S_LITERAL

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
        "unpaid actual denominator", profile(left))
    PAID_CACHE.add(key0)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

RC = 2*HH**2-Rat(1)/(2*AA)
DD = x/2-HH*w/2+zz*(HH/AA)*(2*gg-Rat(3)/2)
FF = QQ+x*DD+w-zz*RC
LL = x*w-2*HH*zz
CC = aa+(HH-1)*QQ+2*HH*w-4*(HH/AA)*(gg-1)*zz
UU = (1-CC)/x - (
    2*bb*(1+x-DD)*w+(4*FF-4*x-2*bb)*LL)/(4*x*zz)
MM = x*UU+CC
TT = MM-aa-bb*UU
VV = 2*(QQ*(bb+DD)+w-zz*RC)
JJ = 2*FF-aa*x-bb*DD
RR = QQ*w/zz-2*HH

KCAL = (
    3/zz*(
        AA*(JJ-QQ)+bb*(Rat(1)/2-x)*(DD-aa-QQ)
        +(2*x*LL-bb*w)*(MM-1)
        +bb*((1-x)*w-LL)*(UU-1)-x*QQ**2-QQ*LL)
    +(LL**3-Rat(3)*bb*LL*w**2/2+bb*w**3/2)/zz**2
    -3*x*RR+6*MM-10)
SS = -KCAL/(6*x)

for value in [bb, aa, QQ, AA, HH, gg, zz, RC, DD, FF, LL, CC,
              UU, MM, TT, VV, JJ, RR, KCAL, SS, 1/zz]:
    paid(value)

class Loc:
    """The entire local algebra QQ(x,z)[e]/e^4 times QQ(x,z)."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            q0 = Rat(values[0])
            self.c = (q0, Rat(), Rat(), Rat(), q0)
        elif len(values) == 5:
            self.c = tuple(Rat(t0) for t0 in values)
        else:
            assert not values
            self.c = tuple(Rat() for _ in range(5))

    def __bool__(self):
        return any(bool(v0) for v0 in self.c)

    def __neg__(self):
        return Loc(*[-v0 for v0 in self.c])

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
        for j in range(4):
            out[j] = sumr(self.c[i]*other.c[j-i] for i in range(j+1))
        out[4] = self.c[4]*other.c[4]
        return Loc(*out)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return Loc(*[v0/other for v0 in self.c])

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

T0 = Loc(0, 0, zz, zz*QQ, 1)
T1 = Loc(0, -2*zz, -zz*QQ, zz**2*RR, w)
T2 = Loc(zz, -zz*QQ, zz**2*SS, zz**2*TT, zz*UU)
T3 = Loc(zz*QQ, zz**2*RR, zz**2*TT, zz**2*VV, zz*(DD-aa))
TB = Loc(1, w, zz*UU, zz*(DD-aa), 0)
ROWS = [T0, T1, T2, T3, TB]

def tau(value):
    value = Loc(value)
    return aa*value.c[0]+value.c[3]/zz+bb*value.c[4]

def Dop(value):
    value = Loc(value)
    v0, v1, v2, v3, vb = value.c
    return (
        T0*(aa*v0)
        +(T3*v0+T2*v1+T1*v2+T0*v3)/zz
        +TB*(bb*vb))

d0 = Dop(Loc(1))
e0 = T0**2*aa+(T0*T3+T1*T2)*(2/zz)+TB**2*bb
Eraw = e0-Dop(d0)*2-d0**2*2+d0*(4*FF)

def Pvalue(value):
    value = Loc(value)
    tr = tau(value)
    return tau(value**3)/2-Rat(3)*tr*tau(value**2)/2+tr**3

def Nvalue(value):
    value = Loc(value)
    tr = tau(value)
    return (
        tau((d0-Loc(FF))*value**2)/2
        -tr*tau(d0*value)+FF*tr**2
        +tau(value*Dop(value))/4)

GAMMA = [T0, T1, T2, T3]
G2 = [
    sumloc(GAMMA[i]*GAMMA[j-i] for i in range(j+1))
    for j in range(4)]
G3 = [
    sumloc(GAMMA[i]*GAMMA[k]*GAMMA[j-i-k]
           for i in range(j+1) for k in range(j-i+1))
    for j in range(4)]
TR = [tau(v0) for v0 in GAMMA]
DTR = [tau(d0*v0) for v0 in GAMMA]
PRAW = []
NRAW = []
for j in range(4):
    p0 = (
        tau(G3[j])/2
        -Rat(3)*sumr(TR[i]*tau(G2[j-i]) for i in range(j+1))/2
        +sumr(TR[i]*TR[k]*TR[j-i-k]
              for i in range(j+1) for k in range(j-i+1)))
    n0 = (
        tau((d0-Loc(FF))*G2[j])/2
        -sumr(TR[i]*DTR[j-i] for i in range(j+1))
        +FF*sumr(TR[i]*TR[j-i] for i in range(j+1))
        +sumr(tau(GAMMA[i]*Dop(GAMMA[j-i]))
               for i in range(j+1))/4)
    PRAW.append(p0)
    NRAW.append(n0)

LABELS = [
    "P0", "P1", "N0", "E0", "P2", "E1", "P3", "N1",
    "EB", "E2", "E3", "N2", "N3", "P_at_B", "N_at_B"]
RAW = [
    PRAW[0], PRAW[1], NRAW[0], Eraw.c[0], PRAW[2], Eraw.c[1],
    PRAW[3], NRAW[1], Eraw.c[4], Eraw.c[2], Eraw.c[3],
    NRAW[2], NRAW[3], Pvalue(TB), Nvalue(TB)]
assert len(RAW) == len(LABELS) == 15
for value in RAW:
    paid(value)
NUM = [value.n for value in RAW]
DEN = [value.d for value in RAW]


# Every complete physical source already exists before these identities.
assert d0 == Loc(x, LL, zz*MM, zz*JJ, DD)
eqr(tau(d0), 2*FF)
for source_index in list(range(7))+[7]:
    eqr(RAW[source_index], 0)
paid(HLINE)
paid(1/HLINE)
paid(K0)
paid(K2)
paid(w)
eqr(HLINE*w-zz*(K0-K2*zz), 0)

# The same full EB, not a substituted proxy or a selected coefficient.
FZ = HLINE**3*RAW[8]/(2*x-1)
assert all(int(e[1]) == 0 for e in FZ.d.to_dict())
assert FZ and max(int(e[1]) for e in FZ.n.to_dict()) <= 5
assert NUM[8] and max(int(e[1]) for e in NUM[8].to_dict()) <= 5
paid(FZ)

for row in ROWS:
    for entry in row.c:
        paid(entry)
emit("ALL_FIFTEEN_ORIGINAL_SOURCES_AND_ACTUAL_DENOMINATORS_FORMED",
     sourceCount=15, sourceProfiles=[
         {"index": j, "label": LABELS[j], **rprofile(RAW[j])}
         for j in range(15)],
     originalAlgebra="DUAL_NUMBERS_ORDER_FOUR_TIMES_SINGLE_POINT",
     physicalJetOrders=[0, 1, 2, 3], selectedRoots=False,
     sevenRecoveryAndTrueN1SourcesRetained=True,
     actualHline=rprofile(HLINE), literalSupport=profile(S_LITERAL),
     genuineEBQuintic=rprofile(FZ),
     originalEBQuinticTag=rprofile(HLINE**3/(2*x-1)),
     noNewLeadingCoefficientPaid=True,
     HlineZeroIndependentlyRetained=True, statistics=dict(STAT))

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
    """QQ(x) only for projection; every unknown denominator is later cleared."""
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
        "zDegree": len(value)-1,
        "nonzeroCoefficients": len(data),
        "maxNumeratorXDegree": max(
            (int(c0.n.degree()) for c0 in value if c0), default=-1),
        "maxDenominatorXDegree": max(
            (int(c0.d.degree()) for c0 in value if c0), default=-1),
        "sha256": hashlib.sha256(encoded).hexdigest(),
    }

ORIGINAL_Z = [zfrom_poly(value) for value in NUM]
assert len(ORIGINAL_Z) == 15
assert 0 <= len(ORIGINAL_Z[8])-1 <= 5
for p0 in ORIGINAL_Z:
    assert all(c0.d == UO for c0 in p0)
TARGET_POLY = S_LITERAL**5
TARGET_Z = zfrom_poly(TARGET_POLY)
emit("FIXED_FIFTH_POWER_TARGET_AND_ALL_ORIGINAL_Z_POLYNOMIALS_READY",
     targetPower=5, literalSupport=profile(S_LITERAL),
     actualTarget=profile(TARGET_POLY),
     sourceCount=15, sourceOrder=LABELS,
     originalNumeratorProfiles=[zprofile(p0) for p0 in ORIGINAL_Z],
     noTargetSearch=True, noFactorization=True, statistics=dict(STAT))

def labelled_sum(tags):
    out = []
    for j in range(15):
        out = zadd(out, zmul(tags[j], ORIGINAL_Z[j]))
    return out

GCD = []
GCD_TAGS = [[] for _ in range(15)]
for source_index in range(15):
    tick()
    current = ORIGINAL_Z[source_index]
    if not current:
        pass
    elif not GCD:
        inverse = QR(1)/current[-1]
        GCD = zscale(current, inverse)
        GCD_TAGS[source_index] = [inverse]
    elif len(GCD) == 1:
        assert GCD == [QR(1)]
        quotient, remainder = zdivmod(current, GCD)
        assert not remainder
    else:
        new_gcd, left_multiplier, right_multiplier = zegcd(GCD, current)
        GCD_TAGS = [zmul(left_multiplier, value) for value in GCD_TAGS]
        GCD_TAGS[source_index] = zadd(
            GCD_TAGS[source_index], right_multiplier)
        GCD = new_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    if current:
        emit("FIXED_ORIGINAL_SOURCE_LABELLED_GCD_RETURNED",
             sourceIndex=source_index, sourceLabel=LABELS[source_index],
             scannedOriginalSourceCount=source_index+1,
             currentGcd=zprofile(GCD),
             allFifteenTagsRetained=True, statistics=dict(STAT))

assert GCD
target_quotient, target_remainder = zdivmod(TARGET_Z, GCD)
if target_remainder:
    emit("FINAL_UNRESOLVED_FIXED_SUPPORT_FIVE_TARGET",
         sourceCount=15, scannedOriginalSourceCount=15,
         fixedTargetPower=5, fullGcd=zprofile(GCD),
         exactTargetRemainder=zprofile(target_remainder),
         noAlternativePowerOrSource=True, noExistenceClaim=True,
         unknownXAndZFibresRetained=True,
         HlineZeroIndependentlyRetained=True, statistics=dict(STAT))
    sys.exit(0)

SOLUTION = [zmul(target_quotient, value) for value in GCD_TAGS]
assert labelled_sum(SOLUTION) == TARGET_Z
STAT["actualTargetReturns"] += 1
emit("FIXED_TARGET_RETURNED_OVER_QQ_X_WITH_ALL_FIFTEEN_LABELS",
     sourceCount=15, targetPower=5, fullGcd=zprofile(GCD),
     exactTargetQuotient=zprofile(target_quotient),
     sourceMultiplierProfiles=[zprofile(value) for value in SOLUTION],
     unknownPureXDenominatorsStillUnpaid=True, statistics=dict(STAT))

DX = UO
for value in SOLUTION:
    for coefficient in value:
        common = DX.gcd(coefficient.d)
        DX = uexact(DX, common)*coefficient.d
assert DX
ORDINARY = []
for value in SOLUTION:
    out = ZERO
    for j, coefficient in enumerate(value):
        numerator = coefficient.n*uexact(DX, coefficient.d)
        assert numerator*coefficient.d == DX*coefficient.n
        out += embed_x(numerator)*zp**j
    ORDINARY.append(out)
assert len(ORDINARY) == 15
ORDINARY_TARGET = embed_x(DX)*TARGET_POLY
assert sum((ORDINARY[j]*NUM[j] for j in range(15)), ZERO) == ORDINARY_TARGET
for j in range(15):
    eqr(Rat(DEN[j])*RAW[j], Rat(NUM[j]))
RAW_ORDINARY_TAGS = [ORDINARY[j]*DEN[j] for j in range(15)]
STAT["ordinaryOriginalReturns"] += 1

# Only previously paid pure-x factors may be removed from the necessary cover.
PURE_X_PAID = pure_x(OLD_X_SUPPORT)
COVER = DX
REMOVED = UO
while int(COVER.degree()) > 0:
    common = COVER.gcd(PURE_X_PAID)
    if int(common.degree()) <= 0:
        break
    COVER = uexact(COVER, common)
    REMOVED = REMOVED*common
    STAT["paidPureXDivisions"] += 1
assert REMOVED*COVER == DX
paid_den(embed_x(REMOVED))

ordinary_profiles = [{
    "index": j, "label": LABELS[j],
    "actualOriginalNumerator": profile(NUM[j]),
    "actualOriginalDenominator": profile(DEN[j]),
    "ordinaryNumeratorMultiplier": profile(ORDINARY[j]),
    "ordinaryRawMultiplier": profile(RAW_ORDINARY_TAGS[j]),
    "nonzero": bool(ORDINARY[j]),
} for j in range(15)]
certificate = {
    "sourceProfiles": ordinary_profiles,
    "literalSupport": profile(S_LITERAL), "targetPower": 5,
    "actualPureXClearing": uprofile(DX),
    "paidRemovedPureX": uprofile(REMOVED),
    "necessaryPureX": uprofile(COVER),
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ORIGINAL_NUMERATORS_AND_ACTUAL_DENOMINATORS_ORDINARY_RETURNED",
     sourceCount=15, ordinarySourceProfiles=ordinary_profiles,
     exactIdentity="sum Li*NUMi = DX*(z*num(Hline))^5",
     actualPureXClearing=uprofile(DX),
     paidRemovedPureX=uprofile(REMOVED), necessaryPureX=uprofile(COVER),
     allUnknownPureXFibresRetained=True,
     ordinaryCertificateSha256=certificate_sha,
     oldSevenSourceErrorsAndN1RestorationErrorRetainedByProof=True,
     statistics=dict(STAT))

is_unit = int(COVER.degree()) == 0
emit("FINAL",
     status=("ENTIRE_HLINE_NONZERO_ORIGINAL_FOUR_PLUS_ONE_OPEN_CHART_ORDINARY_UNIT"
             if is_unit else
             "NECESSARY_PURE_X_COVER_ON_HLINE_NONZERO_ORIGINAL_FOUR_PLUS_ONE_OPEN_CHART"),
     sourceCount=15, fixedTargetPower=5,
     ordinaryCertificateSha256=certificate_sha,
     actualPureXClearing=uprofile(DX),
     paidRemovedPureX=uprofile(REMOVED), necessaryPureX=uprofile(COVER),
     literalTarget="paidRemovedPureX * necessaryPureX * (z*num(Hline))^5",
     HlineZeroIndependentlyRetained=True,
     entireFourPlusOneClaim=False, factorizationStarted=False,
     rootOrFieldSelected=False, noAlternativePowerOrTarget=True,
     statistics=dict(STAT))
