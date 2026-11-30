#!/usr/bin/env python3
"""FIRST: complete C37 QQ constant fields and original multiplicities.

The actual fifteen-source Hline-nonzero model and its successful necessary
C37 cover are generated self-contained as required input inside this one
absolute budget. The new target is the complete C37 factor decomposition,
every full QQ[x]/f constant field, every original multiplicity, and ordinary
return to all fifteen actual numerators and denominators.

In each full field the sole target is S^8, S=z*num(Hline). All nonzero
actual original numerators have z degree at most eight. EB can drop degree
or vanish on a field; its generic degree-five bound is not used there.
All-zero gcd fields and fixed-target failures remain open with their full
multiplicities. No root, embedding, unregistered support or alternative
power is chosen. In particular 7*x-4 is never declared a physical unit.

Only after an actual expanded ordinary base return
sum Ai*NUMi+B*f=S^8 are original multiplicities and the global cofactor
combined by finite ordinary arithmetic DAGs. No huge expanded support
conversion is requested. The final literal target is
Kold*factor_constant*Fopen*S^(5+8*sum_closed_multiplicities).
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

PHASE = "KNOWN_NECESSARY_C37_INPUT"

def emit(stage, **values):
    if PHASE == "KNOWN_NECESSARY_C37_INPUT":
        stage = "INPUT_"+stage
    values.update(stage=stage, phase=PHASE, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START",
     face="ACTUAL_RANK_FIVE_FOUR_PLUS_ONE_HLINE_NONZERO",
     newGoal="COMPLETE_C37_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_AND_RAW_ORDINARY_RETURN",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     fixedOriginalSourceCount=15, fixedNewPerFieldTargetPower=8,
     requiredKnownPrefixTargetPower=5,
     newTargetInvocation=1, python=sys.version.split()[0],
     dependency="python-flint", mathematicalInputsImported=False,
     separateOldEntryPointInvoked=False, coefficientOutput=False,
     noPreExecutionOrPilot=True,
     HlineZeroCertificateIndependentlyCompletedAndNotReexecuted=True)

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


# ---------------------------------------------------------------------------
# The genuinely new FIRST target begins here. The preceding successful
# necessary-cover calculation is required input construction inside this same
# absolute budget; it is not a separate invocation or an old entry point.
# ---------------------------------------------------------------------------
PHASE = "NEW_ALL_C37_CONSTANT_FIELDS"
STAT.update({
    "newInputProfileReturns": 0, "completeQQFactorizations": 0,
    "fieldCoefficientReductions": 0, "fieldInverseReturns": 0,
    "fieldPolynomialDivisionReturns": 0, "fieldLabelReturns": 0,
    "fieldOriginalSourceScans": 0, "fieldInputModulusReturns": 0,
    "fieldFixedTargetReturns": 0, "fieldOrdinaryBaseReturns": 0,
    "originalMultiplicityReturns": 0, "wholeProductGlueReturns": 0,
    "finalOriginalRawDagReturns": 0,
})

C37 = COVER
OLD_ORDINARY = list(ORDINARY)
OLD_K_POLY = embed_x(REMOVED)
OLD_S5_POLY = TARGET_POLY
assert int(C37.degree()) == 37
assert uprofile(C37) == {
    "degree": 37, "terms": 38,
    "sha256": "cfaba8015d0a1caf4cc6f4fa6def252c9ed1ac257cfa8906905bce3d2dd35bab",
}
assert uprofile(DX) == {
    "degree": 95, "terms": 66,
    "sha256": "86277448a46707c79b8d351664259edc2e945f2de2bac9ce6428969793281372",
}
assert uprofile(REMOVED) == {
    "degree": 58, "terms": 29,
    "sha256": "94c1909b6ac48a33204805da4a3675d4eee94b4bfd95fbfe84237a18fc06b5c1",
}
assert sum((OLD_ORDINARY[i]*NUM[i] for i in range(15)), ZERO) == \
       OLD_K_POLY*embed_x(C37)*OLD_S5_POLY
STAT["newInputProfileReturns"] += 1

# All actual numerators, not merely the generic EB quintic, bound every
# nonzero specialized gcd. A specialized EB may drop degree or vanish.
ACTUAL_Z_DEGREES = [
    max((int(e[1]) for e in value.to_dict()), default=-1) for value in NUM
]
assert ACTUAL_Z_DEGREES == [-1]*8+[5, 6, 6, 6, 8, 7, 7]
assert max(ACTUAL_Z_DEGREES) == 8
FIELD_POWER = 8
FIELD_TARGET_POLY = S_LITERAL**FIELD_POWER
emit("NEW_C37_INPUT_AND_FIXED_ALL_SOURCE_EIGHTH_POWER_RETURNED",
     sourceCount=15, sourceOrder=LABELS,
     actualNumeratorZDegrees=ACTUAL_Z_DEGREES,
     oldNecessaryC37=uprofile(C37),
     oldPureXClearing=uprofile(DX),
     oldPaidRemovedPureX=uprofile(REMOVED),
     oldOrdinaryIdentity="sum Oi*NUMi = Kold*C37*S^5",
     newFixedFieldTargetPower=FIELD_POWER,
     newLiteralTarget=profile(FIELD_TARGET_POLY),
     allZeroSpecializedGcdMustRemainOpen=True,
     genericEBFiveBoundNotUsedOnFields=True,
     sevenXMinusFourNotPaid=True,
     previousSuccessfulPrefixIsInputConstructionOnly=True,
     statistics=dict(STAT))

# Exactly one complete QQ factorization, with all original multiplicities.
factor_constant, factor_data = C37.factor(monic=True)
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
assert factor_product == C37
assert sum(int(factor.degree())*multiplicity
           for factor, multiplicity in FACTORS) == 37
STAT["completeQQFactorizations"] += 1
emit("COMPLETE_C37_QQ_FACTORIZATION_RETURNED",
     necessaryC37=uprofile(C37), factorCount=len(FACTORS),
     factorConstant=str(FACTOR_CONSTANT),
     factors=[{"index": i, "multiplicity": multiplicity, **uprofile(factor)}
              for i, (factor, multiplicity) in enumerate(FACTORS)],
     completeProductMultipliedBack=True,
     allOriginalMultiplicitiesRetained=True,
     noComplexRootOrEmbeddingChosen=True, statistics=dict(STAT))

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
    """QQ[x,z] -> (QQ[x]/FMOD)[z], with no polynomial in z inverted."""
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
        "zDegree": len(value)-1,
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

# A finite ordinary arithmetic DAG. Polynomial leaves are stored exactly in
# memory; output contains their profiles, operation indices and proof rules.
# No expanded high multiplicity or global-glue polynomial is required.
PNODES = []
PCACHE = {}
PLEAVES = {}
PLEAF_CACHE = {}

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
        old_index = PLEAF_CACHE[key]
        assert PLEAVES[old_index] == value
        return old_index
    index = pnode({"op": "polynomial", "serial": len(PLEAVES),
                   "profile": profile(value)})
    PLEAVES[index] = value
    PLEAF_CACHE[key] = index
    return index

def padd(a0, b0):
    if a0 == PZERO:
        return b0
    if b0 == PZERO:
        return a0
    left, right = sorted((a0, b0))
    return pnode({"op": "add", "left": left, "right": right})

def ppow(a0, power):
    assert isinstance(power, int) and power >= 0
    if power == 0:
        return PONE
    if a0 == PZERO:
        return PZERO
    if a0 == PONE or power == 1:
        return a0
    if PNODES[a0]["op"] == "power":
        record = PNODES[a0]
        return ppow(record["base"], record["exponent"]*power)
    return pnode({"op": "power", "base": a0, "exponent": power})

def pmul(a0, b0):
    if a0 == PZERO or b0 == PZERO:
        return PZERO
    if a0 == PONE:
        return b0
    if b0 == PONE:
        return a0
    abase, aexp = ((PNODES[a0]["base"], PNODES[a0]["exponent"])
                  if PNODES[a0]["op"] == "power" else (a0, 1))
    bbase, bexp = ((PNODES[b0]["base"], PNODES[b0]["exponent"])
                  if PNODES[b0]["op"] == "power" else (b0, 1))
    if abase == bbase:
        return ppow(abase, aexp+bexp)
    left, right = sorted((a0, b0))
    return pnode({"op": "multiply", "left": left, "right": right})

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
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    return {"nodes": len(PNODES), "polynomialLeaves": len(PLEAVES),
            "rules": len(PROOF_RULES),
            "sha256": hashlib.sha256(encoded).hexdigest()}

SOURCE_NODES = [pleaf(value) for value in NUM]
DEN_NODES = [pleaf(value) for value in DEN]
S_NODE = pleaf(S_LITERAL)
S5_NODE = ppow(S_NODE, 5)
S8_NODE = ppow(S_NODE, FIELD_POWER)
K_NODE = pleaf(OLD_K_POLY)
C37_NODE = pleaf(embed_x(C37))
CONSTANT_NODE = pleaf(CTX.constant(FACTOR_CONSTANT))
OLD_TAG_NODES = [pleaf(value) for value in OLD_ORDINARY]
OLD_TARGET_NODE = pprod([K_NODE, C37_NODE, S5_NODE])
OLD_RULE = rule(
    "expanded_original_necessary_identity",
    tags=OLD_TAG_NODES, sources=SOURCE_NODES,
    target=OLD_TARGET_NODE,
    actualExpandedReturn=True, prefixCertificateSha256=certificate_sha,
    identity="sum Oi*NUMi = Kold*C37*S^5")

CLOSED_PRODUCT = UO
OPEN_PRODUCT = UO
CLOSED_INDICES = []
OPEN_INDICES = []
ACC_TAGS = [PZERO for _ in range(15)]
ACC_B = PONE
ACC_MODULUS = PONE
ACC_TARGET = PONE
ACC_SUPPORT_EXPONENT = 0
ACC_RULE = rule(
    "initial_exact_identity", tags=ACC_TAGS, sources=SOURCE_NODES,
    modulus=ACC_MODULUS, modulusCofactor=ACC_B, target=ACC_TARGET,
    identity="0 + 1*1 = 1")
FIELD_SUMMARIES = []

for factor_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FMOD = factor
    FIELD_INVERSE_CACHE = {}
    factor_embedded = embed_x(factor)
    factor_node = pleaf(factor_embedded)
    emit("NEXT_COMPLETE_CONSTANT_FIELD_STARTED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity, sourceCount=15,
         fixedFieldTargetPower=FIELD_POWER,
         precedingClosedDegree=int(CLOSED_PRODUCT.degree()),
         noRootOrEmbeddingChosen=True, statistics=dict(STAT))

    # All fifteen actual numerators and denominators, including all true
    # zero sources, are specialized and ordinarily returned before gcd.
    FIELD_NUM = []
    FIELD_DEN = []
    field_input_profiles = []
    for i in range(15):
        ni = fpfrom_poly(NUM[i])
        di = fpfrom_poly(DEN[i])
        n_lift, n_cofactor = modulus_return(NUM[i], ni, factor)
        d_lift, d_cofactor = modulus_return(DEN[i], di, factor)
        assert len(ni)-1 <= ACTUAL_Z_DEGREES[i]
        FIELD_NUM.append(ni)
        FIELD_DEN.append(di)
        field_input_profiles.append({
            "index": i, "label": LABELS[i],
            "actualOriginalNumerator": profile(NUM[i]),
            "actualOriginalDenominator": profile(DEN[i]),
            "fieldNumerator": fpprofile(ni),
            "fieldDenominator": fpprofile(di),
            "numeratorModulusCofactor": profile(n_cofactor),
            "denominatorModulusCofactor": profile(d_cofactor),
        })
    FIELD_SUPPORT = fpfrom_poly(S_LITERAL)
    support_lift, support_cofactor = modulus_return(
        S_LITERAL, FIELD_SUPPORT, factor)
    FIELD_TARGET = fpfrom_poly(FIELD_TARGET_POLY)
    target_lift, target_cofactor = modulus_return(
        FIELD_TARGET_POLY, FIELD_TARGET, factor)
    power_check = [CF(1)]
    for unused_power in range(FIELD_POWER):
        power_check = fpmul(power_check, FIELD_SUPPORT)
    assert FIELD_TARGET == power_check
    assert max((len(ni)-1 for ni in FIELD_NUM), default=-1) <= 8
    emit("WHOLE_FIELD_ALL_FIFTEEN_INPUTS_AND_MODULUS_COFACTORS_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceCount=15, sourceProfiles=field_input_profiles,
         literalSupport=profile(S_LITERAL),
         fieldSupport=fpprofile(FIELD_SUPPORT),
         supportModulusCofactor=profile(support_cofactor),
         fixedTargetPower=FIELD_POWER,
         fieldTarget=fpprofile(FIELD_TARGET),
         targetModulusCofactor=profile(target_cofactor),
         wholeKZNotASampledPoint=True,
         noActualDenominatorOrLeadingCoefficientInverted=True,
         statistics=dict(STAT))

    FGCD = []
    FTAGS = [[] for _ in range(15)]
    for i in range(15):
        tick()
        current = FIELD_NUM[i]
        if not current:
            pass
        elif not FGCD:
            inverse = CF(1)/current[-1]
            FGCD = fpscale(current, inverse)
            FTAGS[i] = [inverse]
        elif len(FGCD) == 1:
            assert FGCD == [CF(1)]
            quotient, remainder = fpdivmod(current, FGCD)
            assert not remainder
        else:
            next_gcd, left_multiplier, right_multiplier = fpegcd(FGCD, current)
            FTAGS = [fpmul(left_multiplier, value) for value in FTAGS]
            FTAGS[i] = fpadd(FTAGS[i], right_multiplier)
            FGCD = next_gcd
        assert fp_labelled_sum(FTAGS, FIELD_NUM) == FGCD
        STAT["fieldOriginalSourceScans"] += 1
        STAT["fieldLabelReturns"] += 1
        if current:
            emit("WHOLE_FIELD_FIXED_ORIGINAL_SOURCE_GCD_RETURNED",
                 factorIndex=factor_index, sourceIndex=i,
                 sourceLabel=LABELS[i], scannedOriginalSourceCount=i+1,
                 currentGcd=fpprofile(FGCD),
                 allFifteenTagsRetained=True, statistics=dict(STAT))

    if not FGCD:
        OPEN_PRODUCT *= factor**multiplicity
        OPEN_INDICES.append(factor_index)
        field_summary = {
            "factorIndex": factor_index, "factor": uprofile(factor),
            "originalMultiplicity": multiplicity, "closed": False,
            "reason": "ALL_FIFTEEN_SPECIALIZED_NUMERATORS_ZERO",
            "fieldTarget": fpprofile(FIELD_TARGET),
        }
        FIELD_SUMMARIES.append(field_summary)
        emit("WHOLE_FIELD_RETAINED_OPEN_WITH_ALL_ORIGINAL_MULTIPLICITY",
             **field_summary, scannedOriginalSourceCount=15,
             noExistenceClaim=True, noAlternativeTarget=True,
             statistics=dict(STAT))
        continue

    quotient, remainder = fpdivmod(FIELD_TARGET, FGCD)
    if remainder:
        OPEN_PRODUCT *= factor**multiplicity
        OPEN_INDICES.append(factor_index)
        field_summary = {
            "factorIndex": factor_index, "factor": uprofile(factor),
            "originalMultiplicity": multiplicity, "closed": False,
            "reason": "FIXED_S_EIGHT_NOT_IN_WHOLE_ORIGINAL_IDEAL",
            "gcd": fpprofile(FGCD), "targetRemainder": fpprofile(remainder),
        }
        FIELD_SUMMARIES.append(field_summary)
        emit("WHOLE_FIELD_RETAINED_OPEN_WITH_ALL_ORIGINAL_MULTIPLICITY",
             **field_summary, scannedOriginalSourceCount=15,
             noExistenceClaim=True, noAlternativeTarget=True,
             statistics=dict(STAT))
        continue

    FIELD_SOLUTION = [fpmul(quotient, value) for value in FTAGS]
    assert fp_labelled_sum(FIELD_SOLUTION, FIELD_NUM) == FIELD_TARGET
    STAT["fieldFixedTargetReturns"] += 1
    emit("WHOLE_FIELD_FIXED_S_EIGHT_RETURNED_WITH_ALL_FIFTEEN_TAGS",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity, fixedTargetPower=FIELD_POWER,
         sourceCount=15, gcd=fpprofile(FGCD),
         sourceMultiplierProfiles=[fpprofile(value)
                                   for value in FIELD_SOLUTION],
         ordinaryModulusReturnNotYetClaimed=True,
         statistics=dict(STAT))

    # Lift all coefficient-field multipliers to QQ[x,z], then form the
    # actual ordinary modulus cofactor. Nothing is inferred from gcd=1.
    BASE_TAGS = [fplift(value) for value in FIELD_SOLUTION]
    base_sum = sum((BASE_TAGS[i]*NUM[i] for i in range(15)), ZERO)
    BASE_B = exact(FIELD_TARGET_POLY-base_sum, factor_embedded)
    assert base_sum+BASE_B*factor_embedded == FIELD_TARGET_POLY
    BASE_RAW_TAGS = [BASE_TAGS[i]*DEN[i] for i in range(15)]
    for i in range(15):
        eqr(Rat(DEN[i])*RAW[i], Rat(NUM[i]))
    base_profiles = [{
        "index": i, "label": LABELS[i],
        "actualOriginalNumerator": profile(NUM[i]),
        "actualOriginalDenominator": profile(DEN[i]),
        "ordinaryNumeratorMultiplier": profile(BASE_TAGS[i]),
        "ordinaryRawMultiplier": profile(BASE_RAW_TAGS[i]),
        "nonzero": bool(BASE_TAGS[i]),
    } for i in range(15)]
    base_certificate = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity,
        "fixedSupport": profile(S_LITERAL), "targetPower": FIELD_POWER,
        "sourceProfiles": base_profiles,
        "ordinaryModulusCofactor": profile(BASE_B),
        "exactIdentity": "sum Ai*NUMi + B*factor = S^8",
    }
    base_sha = hashlib.sha256(json.dumps(
        base_certificate, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    BASE_TAG_NODES = [pleaf(value) for value in BASE_TAGS]
    BASE_B_NODE = pleaf(BASE_B)
    BASE_RULE = rule(
        "expanded_whole_field_original_base_identity",
        factorIndex=factor_index, factor=factor_node,
        tags=BASE_TAG_NODES, sources=SOURCE_NODES,
        modulusCofactor=BASE_B_NODE, target=S8_NODE,
        actualExpandedReturn=True, certificateSha256=base_sha,
        identity="sum Ai*NUMi + B*f = S^8")
    STAT["fieldOrdinaryBaseReturns"] += 1
    emit("WHOLE_FIELD_ORIGINAL_FIFTEEN_AND_ACTUAL_MODULUS_ORDINARY_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity, sourceCount=15,
         targetPower=FIELD_POWER, sourceProfiles=base_profiles,
         ordinaryModulusCofactor=profile(BASE_B),
         exactIdentity="sum Ai*NUMi + B*factor = S^8",
         ordinaryBaseCertificateSha256=base_sha,
         noExtraFieldClearingUnit=True,
         allActualOriginalDenominatorsReturned=True,
         statistics=dict(STAT))

    # Original multiplicity, with every error term retained by a finite
    # geometric-sum identity. This does not refactor or radicalize f^m.
    V_NODE = pmul(BASE_B_NODE, factor_node)
    GEO_NODE = psum([
        pmul(ppow(S8_NODE, multiplicity-1-j), ppow(V_NODE, j))
        for j in range(multiplicity)])
    THICK_TAGS = [pmul(value, GEO_NODE) for value in BASE_TAG_NODES]
    THICK_B = ppow(BASE_B_NODE, multiplicity)
    THICK_MODULUS = ppow(factor_node, multiplicity)
    THICK_TARGET = ppow(S8_NODE, multiplicity)
    assert THICK_TARGET == ppow(S_NODE, FIELD_POWER*multiplicity)
    THICK_RULE = rule(
        "ordinary_geometric_sum_original_multiplicity",
        inputRule=BASE_RULE, factorIndex=factor_index,
        originalMultiplicity=multiplicity,
        baseTarget=S8_NODE, baseFactor=factor_node,
        baseCofactor=BASE_B_NODE, baseTags=BASE_TAG_NODES,
        geometricSum=GEO_NODE, tags=THICK_TAGS,
        sources=SOURCE_NODES, modulus=THICK_MODULUS,
        modulusCofactor=THICK_B, target=THICK_TARGET,
        universalIdentity="T^m-(B*f)^m=(T-B*f)*sum(T^(m-1-j)*(B*f)^j)")
    STAT["originalMultiplicityReturns"] += 1
    emit("WHOLE_FIELD_ALL_ORIGINAL_MULTIPLICITY_ORDINARY_DAG_RETURNED",
         factorIndex=factor_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         targetSupportExponent=FIELD_POWER*multiplicity,
         exactIdentity="sum thickAi*NUMi + B^m*f^m = S^(8*m)",
         ordinaryBaseCertificateSha256=base_sha,
         proofRule=THICK_RULE, dag=dag_checkpoint(),
         statistics=dict(STAT))

    # Multiply the complete previous closed-factor identity and the new
    # thick identity; preserve all fifteen tags and the product cofactor.
    NEXT_TAGS = [
        padd(pmul(THICK_TARGET, ACC_TAGS[i]),
             pprod([ACC_B, ACC_MODULUS, THICK_TAGS[i]]))
        for i in range(15)]
    NEXT_B = pmul(ACC_B, THICK_B)
    NEXT_MODULUS = pmul(ACC_MODULUS, THICK_MODULUS)
    NEXT_TARGET = pmul(ACC_TARGET, THICK_TARGET)
    NEXT_EXPONENT = ACC_SUPPORT_EXPONENT+FIELD_POWER*multiplicity
    assert NEXT_TARGET == ppow(S_NODE, NEXT_EXPONENT)
    NEXT_RULE = rule(
        "ordinary_complete_closed_product_glue",
        previousRule=ACC_RULE, newThickRule=THICK_RULE,
        previousTags=ACC_TAGS, previousCofactor=ACC_B,
        previousModulus=ACC_MODULUS, previousTarget=ACC_TARGET,
        newTags=THICK_TAGS, newCofactor=THICK_B,
        newModulus=THICK_MODULUS, newTarget=THICK_TARGET,
        tags=NEXT_TAGS, sources=SOURCE_NODES,
        modulus=NEXT_MODULUS, modulusCofactor=NEXT_B,
        target=NEXT_TARGET,
        universalIdentity="nextAi=Tnew*oldAi+oldB*oldF*newAi; nextB=oldB*newB")
    CLOSED_PRODUCT *= factor**multiplicity
    CLOSED_INDICES.append(factor_index)
    ACC_TAGS, ACC_B = NEXT_TAGS, NEXT_B
    ACC_MODULUS, ACC_TARGET = NEXT_MODULUS, NEXT_TARGET
    ACC_SUPPORT_EXPONENT, ACC_RULE = NEXT_EXPONENT, NEXT_RULE
    STAT["wholeProductGlueReturns"] += 1
    field_summary = {
        "factorIndex": factor_index, "factor": uprofile(factor),
        "originalMultiplicity": multiplicity, "closed": True,
        "baseCertificateSha256": base_sha,
        "cumulativeClosedDegree": int(CLOSED_PRODUCT.degree()),
        "cumulativeSupportExponent": ACC_SUPPORT_EXPONENT,
        "cumulativeClosedProduct": uprofile(CLOSED_PRODUCT),
        "proofRule": ACC_RULE,
    }
    FIELD_SUMMARIES.append(field_summary)
    emit("WHOLE_FIELD_AND_CUMULATIVE_CLOSED_PRODUCT_ORDINARY_DAG_RETURNED",
         **field_summary, sourceCount=15,
         allOriginalMultiplicitiesRetained=True,
         completeActualModulusAndRawDenominatorsReturned=True,
         dag=dag_checkpoint(), statistics=dict(STAT))

# The complete factor partition is multiplied back over QQ[x], not sampled.
assert set(CLOSED_INDICES).isdisjoint(OPEN_INDICES)
assert sorted(CLOSED_INDICES+OPEN_INDICES) == list(range(len(FACTORS)))
assert FACTOR_CONSTANT*CLOSED_PRODUCT*OPEN_PRODUCT == C37
OPEN_NODE = pleaf(embed_x(OPEN_PRODUCT))
PARTITION_RULE = rule(
    "expanded_complete_QQ_factor_partition",
    originalC37=C37_NODE, factorConstant=CONSTANT_NODE,
    closedProduct=ACC_MODULUS, openProduct=OPEN_NODE,
    closedIndices=CLOSED_INDICES, openIndices=OPEN_INDICES,
    actualExpandedReturn=True,
    closedProductProfile=uprofile(CLOSED_PRODUCT),
    openProductProfile=uprofile(OPEN_PRODUCT),
    identity="C37 = constant*Fclosed*Fopen")

# Eliminate the COMPLETE closed-product cofactor against the old ordinary
# C37 identity. No literal-support expansion or replacement is requested.
FINAL_TAGS = [
    padd(pmul(ACC_B, OLD_TAG_NODES[i]),
         pprod([K_NODE, CONSTANT_NODE, OPEN_NODE, S5_NODE, ACC_TAGS[i]]))
    for i in range(15)]
FINAL_EXPONENT = 5+ACC_SUPPORT_EXPONENT
FINAL_TARGET = pprod([
    K_NODE, CONSTANT_NODE, OPEN_NODE, ppow(S_NODE, FINAL_EXPONENT)])
FINAL_RULE = rule(
    "ordinary_old_cover_times_new_complete_glue",
    oldOriginalRule=OLD_RULE, closedProductRule=ACC_RULE,
    factorPartitionRule=PARTITION_RULE,
    oldTags=OLD_TAG_NODES, closedTags=ACC_TAGS,
    closedCofactor=ACC_B, paidOldClearing=K_NODE,
    factorConstant=CONSTANT_NODE, openProduct=OPEN_NODE,
    oldSupportPower=S5_NODE,
    tags=FINAL_TAGS, sources=SOURCE_NODES, target=FINAL_TARGET,
    supportExponent=FINAL_EXPONENT,
    universalIdentity="Bacc*oldAi+Kold*c*Fopen*S^5*AccAi",
    exactTarget="Kold*c*Fopen*S^(5+8*sum_closed_multiplicities)")

# Every final raw label uses its own ACTUAL denominator, even for a zero tag.
FINAL_RAW_TAGS = [pmul(FINAL_TAGS[i], DEN_NODES[i]) for i in range(15)]
RAW_RULE = rule(
    "all_fifteen_actual_denominators_returned_to_original_values",
    numeratorRule=FINAL_RULE, numeratorTags=FINAL_TAGS,
    actualDenominators=DEN_NODES, rawTags=FINAL_RAW_TAGS,
    target=FINAL_TARGET, sourceOrder=LABELS,
    allDenominatorTimesOriginalEqualsNumeratorReturned=True,
    originalSevenRecoveryAndN1Errors="finite paid-denominator difference quotients")
STAT["finalOriginalRawDagReturns"] += 1
FINAL_DAG = dag_checkpoint()
FINAL_CERTIFICATE = {
    "sourceOrder": LABELS,
    "sourceProfiles": [{"index": i, "label": LABELS[i],
                        "numerator": profile(NUM[i]), "denominator": profile(DEN[i])}
                       for i in range(15)],
    "oldNecessaryC37": uprofile(C37),
    "paidOldClearing": uprofile(REMOVED),
    "factorConstant": str(FACTOR_CONSTANT),
    "closedProduct": uprofile(CLOSED_PRODUCT),
    "openProduct": uprofile(OPEN_PRODUCT),
    "support": profile(S_LITERAL),
    "fieldTargetPower": FIELD_POWER,
    "finalSupportExponent": FINAL_EXPONENT,
    "fieldSummaries": FIELD_SUMMARIES,
    "numeratorTagNodes": FINAL_TAGS, "rawTagNodes": FINAL_RAW_TAGS,
    "targetNode": FINAL_TARGET, "finalRule": RAW_RULE,
    "dag": FINAL_DAG,
}
FINAL_CERTIFICATE_SHA = hashlib.sha256(json.dumps(
    FINAL_CERTIFICATE, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("ALL_C37_FACTORS_ORIGINAL_MULTIPLICITIES_AND_FIFTEEN_RAW_LABELS_RETURNED",
     **FINAL_CERTIFICATE,
     ordinaryCertificateSha256=FINAL_CERTIFICATE_SHA,
     exactIdentity="sum finalLi*actualDENi*RAWi = Kold*c*Fopen*S^finalExponent",
     noUnknownPureXFactorPaid=True,
     sevenXMinusFourNotPaid=True,
     noRadicalOrSelectedRootReplacement=True,
     statistics=dict(STAT))

entire_open_chart_closed = int(OPEN_PRODUCT.degree()) == 0
emit("FINAL",
     status=("ENTIRE_HLINE_NONZERO_ORIGINAL_FOUR_PLUS_ONE_CHART_ORDINARY_UNIT"
             if entire_open_chart_closed else
             "NECESSARY_OPEN_C37_FACTOR_PRODUCT_ON_ORIGINAL_HLINE_NONZERO_CHART"),
     sourceCount=15, factorCount=len(FACTORS),
     closedFactorCount=len(CLOSED_INDICES), openFactorCount=len(OPEN_INDICES),
     closedProduct=uprofile(CLOSED_PRODUCT),
     necessaryOpenProduct=uprofile(OPEN_PRODUCT),
     paidOldClearing=uprofile(REMOVED),
     factorConstant=str(FACTOR_CONSTANT),
     fixedPerFieldTargetPower=FIELD_POWER,
     finalSupportExponent=FINAL_EXPONENT,
     literalTarget="Kold*c*Fopen*S^finalExponent",
     finalOrdinaryCertificateSha256=FINAL_CERTIFICATE_SHA,
     dag=FINAL_DAG,
     allActualOriginalDenominatorsReturned=True,
     allOriginalMultiplicitiesPreserved=True,
     allZeroGcdFieldsRetained=True,
     noAlternativePowerOrSource=True,
     noExistenceClaim=True,
     independentHlineZeroCertificateNotReexecuted=True,
     entireFourPlusOneClaim=False, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
