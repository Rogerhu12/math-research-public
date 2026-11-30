#!/usr/bin/env python3
"""NEW FIRST: whole u=0 single-base-edge 3+1+1, full fifteen true sources.

Static source only until the root's unique registered invocation.
The model is the published two-parameter actual Gram/trace recovery.
All fifteen actual QQ[m,d] rational values are formed before any zero
return, source scan, or target attempt. Eight restored sources are
returned as zero. The remaining seven original numerators are scanned
in the fixed order P2, PC, N2, NB, NC, E2, EC, retaining all fifteen tags.

The sole target is the literal S^degree(gcd_d), including S^0=1, where
S=m(3m-1)(2m-1)(m-1)(m+1)d(1-d)H2 T2.
Only paid physical denominators are used in the real model. Generic
QQ(m) coefficient inverses are all cleared positively into DCLEAR(m).
The only factors removed from that necessary polynomial are supported
on m(3m-1)(2m-1)(m-1)(m+1). Unknown m fibres and their full powers remain.

No F, U2, JP, leading coefficient, root, Norm, or unproved unit is
inverted physically. FN and FP do not replace the seven true sources.
This file does not import or invoke any old mathematical entry.
No import, AST, pilot, factorization, or mathematical execution occurred
during preparation. One 120-second / 1-GiB budget includes all imports,
definitions, original input construction, arithmetic, and output.
The external wrapper is 135 seconds.

Text-only arithmetic reuse:
755084002d7cde8baa12e652c74f4507baec361c lines 80-104, 110-175,
179-188, 239-264, 546-564, 567-633, 639-713, 717-778, 804-836.
These are arithmetic/helper definitions only; no old model, input
generation, factorization, runtime loop, or target is copied.
Internal AP/AV and a_* helper names denote the new polynomial variable d;
internal x_* helper names denote the new coefficient parameter m.
Only descriptive strings are updated in the copied Rat/AP/a_profile
definitions. The precise static reuse manifest accompanies the input.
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
     newGoal="ENTIRE_U_ZERO_311_FULL_FIFTEEN_FIXED_SEVEN_NECESSARY_PURE_M",
     mathematicalInvocation=1,
     exactFace="u=0 in the original all-unit rank-five 3+1+1 graph",
     actualCoefficientRing="QQ[m,d] with actual bivariate NUM/DEN",
     baseParameter="m", polynomialParameter="d",
     originalSourceCount=15, fixedActiveSourceCount=7,
     fixedOrder=[2,4,7,8,9,12,14],
     literalTargetRule="S^degree(whole fixed-seven gcd in QQ(m)[d])",
     paidPureMRemoval="only m*(3*m-1)*(2*m-1)*(m-1)*(m+1)",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     python=sys.version.split()[0], dependency="python-flint==0.9.0",
     noOldEntryInvoked=True, noPilotOrPreExecution=True,
     coefficientPayloadPrinted=False)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
CTX = fmpq_mpoly_ctx.get(("m", "d"), "lex")
XV, AV = CTX.gens()
BONE, BZERO = CTX.constant(1), CTX.constant(0)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactBivariateProducts": 0, "exactPolynomialProducts": 0,
    "paidPhysicalDenominatorReturns": 0, "physicalDefinitionReturns": 0,
    "allOriginalValuesFormed": 0, "restoredZeroReturns": 0,
    "actualNumeratorDenominatorReturns": 0,
    "ordinaryConversionReturns": 0, "originalSourceScans": 0,
    "labelledGcdReturns": 0, "ordinaryPolynomialDivisions": 0,
    "fixedTargetReturns": 0, "actualPureMClearingReturns": 0,
    "actualOriginalRawReturns": 0, "actualFrobeniusCoefficientReturns": 0,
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

def br_profile(value):
    value = BRat(value)
    return {"numerator": bprofile(value.n), "denominator": bprofile(value.d)}

def sumbr(values):
    return sum(values, BRat())

def eqb(left, right):
    assert BRat(left) == BRat(right)
    STAT["physicalDefinitionReturns"] += 1


# NEW actual two-parameter model. No parameter is chosen as a root.
mm, dd = BRat(XV), BRat(AV)
gg = 3*mm-1
hm = 2*mm-1
cc = 2*mm**3/gg
zz = -mm*hm*(mm-1)/gg
VV = mm**2*hm/gg
CC = mm/2
F_EXPECTED = zz+mm**2/2
BB = mm*(1-dd)
ELL = 1-(mm+1)*dd/mm
H2 = 3*mm**2*hm-3*mm*(4*mm**2-mm-1)*dd+(6*mm**3-3*mm-1)*dd**2
J1 = mm*(mm-3)+(-2*mm**2+3*mm+1)*dd
T2POLY = H2+3*mm**2*(1-dd)*J1
KAPPA = 2*dd*H2/(3*gg*mm*(1-dd))
RR = T2POLY/(2*mm*H2)
bb = hm**2*T2POLY/(2*gg*dd*H2)
aa = 1-bb-cc
NU_EXPECTED = mm*RR
pp = zz/KAPPA
qq = (zz*RR-bb)/KAPPA
HH = (BB-cc*ELL)/KAPPA
JJ = (CC-aa-bb*ELL)/KAPPA
D2_EXPECTED = (2*F_EXPECTED-aa*mm-bb*BB-cc*CC)/KAPPA
ss = (D2_EXPECTED-aa*pp-bb*HH-cc*JJ)/KAPPA

# Actual, already paid polynomial factors only. H2 and T2 are paid by
# PB/EB recovery and old kappa,w,b; m+1 is paid by the full PC/EC identity.
PHYSICAL_UNIT_FACTORS = [
    ("m", mm), ("3m-1", gg), ("2m-1", hm),
    ("m-1", mm-1), ("m+1", mm+1),
    ("d", dd), ("1-d", 1-dd), ("H2", H2), ("T2", T2POLY)]
PHYSICAL_SUPPORT = BONE
for label, value in PHYSICAL_UNIT_FACTORS:
    assert value and value.d == BONE, ("nonpolynomial paid factor", label)
    PHYSICAL_SUPPORT = PHYSICAL_SUPPORT*value.n
assert PHYSICAL_SUPPORT
SUPPORT = PHYSICAL_SUPPORT
PURE_M_PAID_SUPPORT = xp*(3*xp-1)*(2*xp-1)*(xp-1)*(xp+1)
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


MODEL_VALUES = {
    "m":mm, "d":dd, "g":gg, "hm":hm, "c":cc, "z":zz, "V":VV,
    "B":BB, "C":CC, "F":F_EXPECTED, "ell":ELL, "H2":H2,
    "J1":J1, "T2":T2POLY, "kappa":KAPPA, "R":RR, "b":bb, "a":aa,
    "nu":NU_EXPECTED, "p":pp, "q":qq, "hGram":HH, "j":JJ,
    "d2":D2_EXPECTED, "s":ss}
for value in MODEL_VALUES.values():
    paid(value)

eqb(aa+bb+cc, 1)
eqb(KAPPA*pp+cc, mm)
eqb(mm-cc, zz)
eqb(mm**2-cc/2, VV)
eqb(KAPPA*qq+bb+cc*RR, NU_EXPECTED)
eqb(RR, bb*(mm-BB)/(hm*VV))
eqb(mm**2*ELL-(mm+1)*BB+mm, 0)
eqb(KAPPA, (2*BB**3-3*cc*BB*ELL**2+cc*ELL**3)/(3*BB))
EB0_EXPECTED = cc*ELL**2+cc*mm*ELL+(4*F_EXPECTED-2*mm)*BB-2*BB**2
eqb(EB0_EXPECTED, 2*mm*dd*J1/gg)
eqb(KAPPA*(1-2*mm*RR)+EB0_EXPECTED, 0)

# Frobenius algebra QQ(m,d)[xi]/(xi^3) x QQ(m,d) x QQ(m,d).
# Coordinate order is (A0,A1,A2;B;C). All five coordinates are retained.
def vec(value):
    assert len(value) == 5
    return tuple(BRat(entry) for entry in value)

VZERO = vec([0,0,0,0,0])
VONE = vec([1,0,0,1,1])

def vadd(left, right):
    return tuple(left[i]+right[i] for i in range(5))

def vneg(value):
    return tuple(-entry for entry in value)

def vsub(left, right):
    return vadd(left, vneg(right))

def vscale(coefficient, value):
    coefficient = BRat(coefficient)
    return tuple(coefficient*entry for entry in value)

def vsum(values):
    result = VZERO
    for value in values:
        result = vadd(result, value)
    return result

def vmul(left, right):
    tick()
    return vec([
        left[0]*right[0],
        left[0]*right[1]+left[1]*right[0],
        left[0]*right[2]+left[1]*right[1]+left[2]*right[0],
        left[3]*right[3], left[4]*right[4]])

def trace(value):
    return aa*value[0]+KAPPA*value[2]+bb*value[3]+cc*value[4]

T0 = vec([0,0,pp,0,1])
T1 = vec([0,-2*pp,qq,1,RR])
T2 = vec([pp,qq,ss,HH,JJ])
TB = vec([0,1,HH,0,ELL])
TC = vec([1,RR,JJ,ELL,0])
ROWS = [T0,T1,T2,TB,TC]

def actD(value):
    return vsum([
        vscale(aa*value[0], T0),
        vscale(KAPPA*value[0], T2),
        vscale(KAPPA*value[1], T1),
        vscale(KAPPA*value[2], T0),
        vscale(bb*value[3], TB),
        vscale(cc*value[4], TC)])

DV = actD(VONE)
FF = trace(DV)/2
D_MINUS_F = vsub(DV, vscale(FF, VONE))
for left, right in zip(DV, vec([mm,NU_EXPECTED,D2_EXPECTED,BB,CC])):
    eqb(left,right)
eqb(FF,F_EXPECTED)
eqb(trace(T0),mm)
eqb(trace(T1),NU_EXPECTED)
eqb(trace(TB),BB)
eqb(trace(TC),CC)
eqb(trace(VONE),1)

def P(value):
    square = vmul(value,value)
    cube = vmul(square,value)
    tv = trace(value)
    return trace(cube)/2-3*tv*trace(square)/2+tv**3

def N(value):
    square = vmul(value,value)
    tv = trace(value)
    return (trace(vmul(D_MINUS_F,square))/2
            -tv*trace(vmul(DV,value))+FF*tv**2
            +trace(vmul(value,actD(value)))/4)

# External Taylor variable is unrelated to nilpotent xi or parameter d.
# Keep every coefficient through external order two, including N(T1).
def vector_convolution(left, right):
    return [
        vsum(vmul(left[i],right[j])
             for i in range(len(left)) for j in range(len(right))
             if i+j == k)
        for k in range(3)]

def scalar_convolution(left, right):
    return [
        sumbr(left[i]*right[j]
              for i in range(len(left)) for j in range(len(right))
              if i+j == k)
        for k in range(3)]

JETS = [T0,T1,T2]
JETS_SQUARE = vector_convolution(JETS,JETS)
JETS_CUBE = vector_convolution(JETS_SQUARE,JETS)
TAU_JETS = [trace(value) for value in JETS]
TAU_SQUARE = [trace(value) for value in JETS_SQUARE]
TAU_PRODUCT = scalar_convolution(TAU_JETS,TAU_SQUARE)
TAU_SQ = scalar_convolution(TAU_JETS,TAU_JETS)
TAU_CUBE = scalar_convolution(TAU_SQ,TAU_JETS)
PJET = [
    trace(JETS_CUBE[i])/2-3*TAU_PRODUCT[i]/2+TAU_CUBE[i]
    for i in range(3)]
TAU_DJETS = [trace(vmul(DV,value)) for value in JETS]
TAU_CROSS = scalar_convolution(TAU_JETS,TAU_DJETS)
D_JETS = [actD(value) for value in JETS]
QUADRATIC_D_JETS = vector_convolution(JETS,D_JETS)
NJET = [
    trace(vmul(D_MINUS_F,JETS_SQUARE[i]))/2
    -TAU_CROSS[i]+FF*TAU_SQ[i]+trace(QUADRATIC_D_JETS[i])/4
    for i in range(3)]

EVEC = vsum([
    vscale(aa,vmul(T0,T0)),
    vscale(2*KAPPA,vmul(T0,T2)),
    vscale(KAPPA,vmul(T1,T1)),
    vscale(bb,vmul(TB,TB)),
    vscale(cc,vmul(TC,TC))])
MEAN = vsum([
    EVEC, vscale(-2,actD(DV)), vscale(-2,vmul(DV,DV)),
    vscale(4*FF,DV)])

LABELS = ["P0","P1","P2","PB","PC","N0","N1","N2",
          "NB","NC","E0","E1","E2","EB","EC"]
RAW = PJET+[P(TB),P(TC)]+NJET+[N(TB),N(TC)]+list(MEAN)
assert len(RAW) == 15 and len(LABELS) == 15
STAT["allOriginalValuesFormed"] = 15
ACTIVE_INDICES = [2,4,7,8,9,12,14]
ZERO_RECOVERY_INDICES = [0,1,3,5,6,10,11,13]
assert sorted(ACTIVE_INDICES+ZERO_RECOVERY_INDICES) == list(range(15))

emit("ALL_FIFTEEN_TRUE_FROBENIUS_ORIGINAL_VALUES_FORMED",
     sourceCount=15, fixedSevenOrder=ACTIVE_INDICES,
     allFifteenProfiles=[
         {"index":i,"label":LABELS[i],**br_profile(RAW[i])}
         for i in range(15)],
     actualModelProfiles={key:br_profile(value)
                          for key,value in MODEL_VALUES.items()},
     realLocalAlgebra="QQ(m,d)[xi]/(xi^3) plus two real simple points",
     completeN2IncludesBothBN_T0_T2AndN_T1=True,
     samePhysicalKAndPositionRelationsRetainedByProof=True,
     noFreePhysicalCurveClaim=True,
     statistics=dict(STAT))

# These are coefficient identities in the whole rational-function model,
# not evaluations, selected roots, or numerical tests.
eqb(PJET[0],P(T0))
eqb(NJET[0],N(T0))
eqb(NJET[2],N(vadd(T0,T2))-N(T0)-N(T2)+N(T1))
STAT["actualFrobeniusCoefficientReturns"] += 3
for i in ZERO_RECOVERY_INDICES:
    eqb(RAW[i],0)
    STAT["restoredZeroReturns"] += 1

NUM, DEN = [], []
for i, value in enumerate(RAW):
    paid(value)
    NUM.append(value.n)
    DEN.append(value.d)
    assert BRat(NUM[i]) == BRat(DEN[i])*RAW[i]
    STAT["actualNumeratorDenominatorReturns"] += 1
assert len(NUM) == len(DEN) == 15
emit("ALL_FIFTEEN_ACTUAL_BIVARIATE_NUM_DEN_AND_EIGHT_RECOVERY_ZEROS_RETURNED",
     sourceCount=15, zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     fixedSevenOrder=ACTIVE_INDICES,
     actualPhysicalDenominatorSupport=bprofile(PHYSICAL_SUPPORT),
     literalTargetSupport=bprofile(SUPPORT),
     eachPhysicalDenominatorPaidByExactPolynomialDivision=True,
     allFifteenActualNUMDENReturned=True,
     physicalF_U2_JPAndUnknownHeadsNotInverted=True,
     noFNOrFPSubstitutionForOriginalSources=True,
     statistics=dict(STAT))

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

class Rat:
    """Exact QQ(m), with every actual denominator subsequently returned."""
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
    """Polynomials in d over exact QQ(m); division here is scalar only."""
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
            "AP scalar division must not invert a d polynomial")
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
            "pureMDenominator": profile(denominator)}


ANUM = [a_from_bivar(value) for value in NUM]
ADEN = [a_from_bivar(value) for value in DEN]
ASUPPORT = a_from_bivar(SUPPORT)
for i in range(15):
    assert a_to_bivar(ANUM[i]) == NUM[i]
    assert a_to_bivar(ADEN[i]) == DEN[i]
    STAT["ordinaryConversionReturns"] += 2
assert a_to_bivar(ASUPPORT) == SUPPORT
STAT["ordinaryConversionReturns"] += 1
MAX_ACTIVE_D_DEGREE = max(ANUM[i].degree() for i in ACTIVE_INDICES)
emit("ALL_WHOLE_NUMERATORS_CONVERTED_TO_QQM_D_WITH_ACTUAL_DEN_RETAINED",
     allFifteenNumeratorConversionReturns=15,
     allFifteenDenominatorConversionReturns=15,
     literalSupportConversionReturned=True,
     fixedSevenOrder=ACTIVE_INDICES,
     maxActualActiveDDegree=MAX_ACTIVE_D_DEGREE,
     allSourceProfiles=[
         {"index":i,"label":LABELS[i],"dDegree":ANUM[i].degree(),
          "actualNumerator":bprofile(NUM[i]),
          "actualDenominator":bprofile(DEN[i])}
         for i in range(15)],
     noDHeadZeroFibreRemoved=True,
     pureMCoefficientFieldDenominatorsNotDeclaredPaid=True,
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
        quotient, remainder = adivrem(current,GCD)
        assert not remainder
    else:
        next_gcd, left_multiplier, right_multiplier = axgcd(GCD,current)
        GCD_TAGS = [left_multiplier*value for value in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = next_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_SEVEN_QQM_D_ALL_FIFTEEN_ORIGINAL_GCD_TAGS_RETURNED",
         scanPosition=scan_position, originalIndex=original_index,
         originalLabel=LABELS[original_index],
         currentWholeNumerator=bprofile(NUM[original_index]),
         wholeGcd=a_profile(GCD),
         allFifteenMultiplierProfiles=[
             {"index":i,"label":LABELS[i],**a_profile(GCD_TAGS[i])}
             for i in range(15)],
         allGenericCoefficientInversesToBeCleared=True,
         noUnknownMOrLeadingDHeadDeclaredUnit=True,
         statistics=dict(STAT))

assert STAT["originalSourceScans"] == 7
if not GCD:
    emit("FINAL",
         status="UNRESOLVED_U_ZERO_ALL_SEVEN_ORIGINAL_SOURCES_ZERO",
         sourceCount=15, fixedSevenOrder=ACTIVE_INDICES,
         allActualBivariateNUMandDENRetained=True,
         allUnknownMAndDZeroFibresRetained=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusOnePlusOneStillOpen=True,
         ordinaryISPStillOpen=True, statistics=dict(STAT))
    sys.exit(0)

TARGET_POWER = GCD.degree()
assert 0 <= TARGET_POWER <= MAX_ACTIVE_D_DEGREE
TARGET = ASUPPORT**TARGET_POWER
TARGET_QUOTIENT, TARGET_REMAINDER = adivrem(TARGET,GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
emit("ONE_FIXED_LITERAL_SUPPORT_TO_WHOLE_GCD_DEGREE_TARGET",
     fixedExponent=TARGET_POWER, wholeGcd=a_profile(GCD),
     literalPaidSupport=bprofile(SUPPORT),
     actualTarget=bprofile(a_to_bivar(TARGET)),
     quotient=a_profile(TARGET_QUOTIENT),
     remainder=a_profile(TARGET_REMAINDER),
     singleTargetAttempt=True,
     degZeroTargetIsLiteralOne=True,
     noAlternativeSourceHeadPowerOrOrder=True,
     statistics=dict(STAT))
if TARGET_REMAINDER:
    emit("FINAL",
         status="UNRESOLVED_U_ZERO_FIXED_LITERAL_SUPPORT_TARGET",
         sourceCount=15, fixedSevenOrder=ACTIVE_INDICES,
         necessaryWholeGcd=a_profile(GCD),
         allFifteenGcdMultiplierProfiles=[
             {"index":i,"label":LABELS[i],**a_profile(GCD_TAGS[i])}
             for i in range(15)],
         fixedExponent=TARGET_POWER,
         actualRemainder=a_profile(TARGET_REMAINDER),
         allUnknownMAndDZeroFibresRetained=True,
         allActualBivariateNUMandDENRetained=True,
         noExtraFactorOrPowerSearch=True,
         noExistenceOrEmptinessClaim=True,
         generalThreePlusOnePlusOneStillOpen=True,
         ordinaryISPStillOpen=True, statistics=dict(STAT))
    sys.exit(0)

RATIONAL_TAGS = [TARGET_QUOTIENT*value for value in GCD_TAGS]
assert labelled_sum(RATIONAL_TAGS) == TARGET
STAT["fixedTargetReturns"] += 1

# All inverses introduced by QQ(m) Euclid are actually cleared.
# This does not make their zeros into physical units.
DCLEAR = UO
for value in RATIONAL_TAGS:
    for coefficient in value.c:
        DCLEAR = lcm_x(DCLEAR,coefficient.d)
assert DCLEAR
AORDINARY = [AP(DCLEAR)*value for value in RATIONAL_TAGS]
assert all(coefficient.d == UO
           for value in AORDINARY for coefficient in value.c)
assert labelled_sum(AORDINARY) == AP(DCLEAR)*TARGET
ORDINARY = [a_to_bivar(value) for value in AORDINARY]
LITERAL_TARGET = u_to_bivar(DCLEAR)*(SUPPORT**TARGET_POWER)
assert a_to_bivar(AP(DCLEAR)*TARGET) == LITERAL_TARGET
assert sum((ORDINARY[i]*NUM[i] for i in range(15)),BZERO) == LITERAL_TARGET
STAT["actualPureMClearingReturns"] += 1

# Actual denominator return to ALL fifteen Frobenius P/N/mean values.
# Complete multipliers remain live as polynomial/BRat objects in this run;
# printed profiles are not a replacement for their actual identities.
RAW_ORDINARY = [ORDINARY[i]*DEN[i] for i in range(15)]
for i in range(15):
    assert BRat(DEN[i])*RAW[i] == BRat(NUM[i])
    assert BRat(RAW_ORDINARY[i])*RAW[i] == BRat(ORDINARY[i]*NUM[i])
assert sumbr(BRat(RAW_ORDINARY[i])*RAW[i]
             for i in range(15)) == BRat(LITERAL_TARGET)
STAT["actualOriginalRawReturns"] += 1

# Fixed pure-m stripping only. No content of H2/T2, no F, no U2 or JP,
# no unknown pure-m factor, and no d-leading coefficient is stripped.
COVER, KPAID = DCLEAR, UO
PAID_REMOVALS = []
while int(COVER.degree()) > 0:
    tick()
    common = COVER.gcd(PURE_M_PAID_SUPPORT)
    if int(common.degree()) <= 0:
        break
    old_cover = COVER
    COVER = exact(COVER,common)
    KPAID = KPAID*common
    assert old_cover == common*COVER
    PAID_REMOVALS.append(profile(common))
assert KPAID*COVER == DCLEAR
paid_den_biv(u_to_bivar(KPAID))

RESTORATION_RULES = {
    "proofArtifact":"e007d9a24923f6bd091dd51e45236dcc842f8c02",
    "sixLowSourceArtifact":"68235610a28fa1e0283d3f04c9239192a1ac61c4",
    "zeroBaseEdgeOrdinarySource":"u=0; retain the original u error",
    "eightSourceDifferenceIdeal":[
        "delta_c","delta_C","delta_F","delta_nu","delta_r","L",
        "delta_S","delta_b"],
    "fixedUnitScaleFactors":[
        "1","w","w^2","1","1","1","w","w^2",
        "1","1","1","w","w^2","1","1"],
    "uniformOriginalVFactors":[
        "v^3","v^3","v^3","v^3","v^3","v^3","v^3","v^3",
        "v^3","v^3","v^2","v^2","v^2","v^2","v^2"],
    "finiteDifferenceRule":"H-Hstar=sum(delta_i * divided_difference_i)",
    "inverseDifferenceRule":"U^-1-Ustar^-1=-(U-Ustar)/(U*Ustar)",
    "localParameterRule":"xi=w*epsilon_old; trace_new=trace_old o phi^-1",
    "originalOperatorRule":"Dhat=phi o D o phi^-1",
    "localizationDescent":"replace each paid inverse by its original ideal inverse and clear finite powers",
    "proofLevelOnly":"finite original-ring restoration rules; not claimed as expanded machine evaluations of unnormalized physical coordinates",
}
assert len(RESTORATION_RULES["fixedUnitScaleFactors"]) == 15
assert len(RESTORATION_RULES["uniformOriginalVFactors"]) == 15

certificate = {
    "sourceCount":15, "fixedSevenOrder":ACTIVE_INDICES,
    "zeroRecoveryIndices":ZERO_RECOVERY_INDICES,
    "actualCoefficientRing":"QQ[m,d]",
    "actualPhysicalDenominatorSupport":bprofile(PHYSICAL_SUPPORT),
    "paidFactorNames":[label for label,value in PHYSICAL_UNIT_FACTORS],
    "literalPaidSupport":bprofile(SUPPORT),
    "wholeGcd":a_profile(GCD), "fixedExponent":TARGET_POWER,
    "actualPureMClearingPolynomial":profile(DCLEAR),
    "onlyFixedPaidPureMPartRemoved":profile(KPAID),
    "necessaryWholePureMCover":profile(COVER),
    "literalOrdinaryTarget":bprofile(LITERAL_TARGET),
    "allFifteenOriginalSourceTags":[
        {"index":i,"label":LABELS[i],
         "actualNumerator":bprofile(NUM[i]),
         "actualBivariateDenominator":bprofile(DEN[i]),
         "ordinaryNumeratorMultiplier":bprofile(ORDINARY[i]),
         "ordinaryRawMultiplier":bprofile(RAW_ORDINARY[i]),
         "nonzero":bool(ORDINARY[i])}
        for i in range(15)],
    "exactNumeratorIdentity":"sum Li(m,d)*NUMi(m,d)=DCLEAR(m)*S(m,d)^degree(gcd_d)",
    "exactActualDenominatorIdentity":"sum Li(m,d)*DENi(m,d)*RAWi=same literal target",
    "actualClearingFactorIdentity":"DCLEAR=KPAID*COVER; only the fixed five pure-m factors removed",
    "completeOriginalRestorationRules":RESTORATION_RULES,
    "allUnknownMAndLeadingDHeadFibresRetained":True,
    "allUnknownPureMMultiplicitiesRetained":True,
    "noPhysicalF_U2_JPOrUnpaidHeadInverse":True,
}
certificate_sha = hashlib.sha256(json.dumps(
    certificate,sort_keys=True,separators=(",",":")).encode()).hexdigest()
emit("ALL_FIFTEEN_ACTUAL_NUM_DEN_PURE_M_CLEARING_AND_RAW_RETURNED",
     certificate=certificate, certificateSha256=certificate_sha,
     paidPureMRemovalSteps=PAID_REMOVALS,
     genericQQMDenominatorsActuallyCleared=True,
     rawIdentitiesMachineReturnedInWholeNormalizedFrobeniusModel=True,
     unnormalizedPhysicalRestorationIsFiniteProofRule=True,
     statistics=dict(STAT))

closed = int(COVER.degree()) == 0
assert COVER
emit("FINAL",
     status=("ENTIRE_U_ZERO_ORIGINAL_311_ORDINARY_UNIT" if closed else
             "ENTIRE_U_ZERO_NEW_NECESSARY_PURE_M_ORDINARY_COVER"),
     entireUZeroExcluded=closed,
     sourceCount=15, fixedSevenOrder=ACTIVE_INDICES,
     allFifteenActualNumeratorsBivariateDenominatorsAndRawReturned=True,
     actualClearingPolynomial=profile(DCLEAR),
     removedOnlyFixedPaidPureMPart=profile(KPAID),
     remainingWholePureMCover=profile(COVER),
     actualOrdinaryTarget=bprofile(LITERAL_TARGET),
     fixedExponent=TARGET_POWER,
     literalSupport=bprofile(SUPPORT),
     certificateSha256=certificate_sha,
     allActualOriginalModelValuesAndWholeNilpotentAlgebraRetained=True,
     originalEightDifferenceAndUnitScaleDescentSpecified=True,
     allUnknownPureMFibresAndMultiplicitiesRetained=True,
     noFactorizationOrFieldEvaluation=True,
     noAlternativeTargetOrSource=True, noOldEntryInvoked=True,
     generalThreePlusOnePlusOneStillOpen=True,
     ordinaryISPStillOpen=True, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
