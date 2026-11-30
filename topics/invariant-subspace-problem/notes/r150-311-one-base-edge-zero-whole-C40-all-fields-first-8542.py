#!/usr/bin/env python3
"""NEW FIRST: whole C40, every QQ field and original multiplicity.

This is a new all-field ordinary-exclusion goal on the whole u=0
rank-five 3+1+1 graph. Preparation is static only. No import, AST,
pilot, factorization or mathematical execution is authorized here.

All fifteen actual QQ[m,d] Frobenius P/N/mean values and their actual
bivariate denominators are formed first. Only the known labelled
P2-then-PC Euclid construction is used to form the necessary C40 input
and its ordinary source identity. There is no old generic seven-source
scan, no old S-target attempt, and no call to an old program entry.

One complete QQ factorization of C40 retains all irreducible factors
and original multiplicities. Every whole field forms all 31 ordinary
modulus cofactors for 15 NUM, 15 actual DEN and S before the fixed seven
original scans. The one literal target in EVERY field is S^5, including
zero S and zero gcd cases. No second power, selected root or field is
tried. Every coefficient inverse has an exact QQ[m] Bezout return.

Expanded bases return all fifteen actual NUM/DEN/RAW values. Higher
multiplicity and full-product identities are finite polynomial DAGs
whose polynomial leaves retain actual complete AP values in memory.
Only bounded profiles and exact finite DAG structure are printed.
The final literal target is K13*factor_content*Fopen*S^E. Unknown
remaining factors keep their original multiplicities.

The single 120-second/1-GiB budget includes imports, original input
formation, P2/PC input construction, factorization, all fields,
all ordinary identities, all finite DAG construction and output.
The external wrapper is 135 seconds. No old timer-disarm is copied.

Static text reuse:
73fd30f5dd07945fdf0a19e12b7a55ad0aacca00 lines 83-740: arithmetic
definitions, actual two-parameter model, all fifteen values, actual
NUM/DEN conversion and labelled Euclid helpers; no lines 742-954.
755084002d7cde8baa12e652c74f4507baec361c lines 1110-1328:
whole-field arithmetic and exact ordinary modulus helpers only.
Descriptive x/A strings become m/d where indicated in the input.
The inverse cache additionally retains its checked complete Bezout witness.
No old model, factorization, runtime field loop or entry is invoked.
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
     newGoal="WHOLE_U_ZERO_311_C40_ALL_QQ_FIELDS_ORIGINAL_MULTIPLICITIES",
     mathematicalInvocation=1,
     exactFace="u=0 in the original all-unit rank-five 3+1+1 graph",
     actualCoefficientRing="QQ[m,d] with actual bivariate NUM/DEN",
     originalSourceCount=15, fixedActiveSourceCount=7,
     fixedOrder=[2,4,7,8,9,12,14],
     fixedEveryFieldLiteralTarget="S^5",
     successfulInputConstruction="only labelled P2 then PC Euclid",
     noOldGenericSevenScanOrOldSupportTarget=True,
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
    "successfulInputPairReturns": 0,
    "fullQQFactorBackProducts": 0,
    "fieldXDivisions": 0, "fieldXInverses": 0,
    "fieldADivisions": 0, "fieldLabelledGcdReturns": 0,
    "wholeFieldInputReturns": 0, "inputModulusCofactorReturns": 0,
    "fieldOriginalScans": 0, "fieldFixedTargetAttempts": 0,
    "fieldExpandedBaseReturns": 0, "fieldActualDenominatorReturns": 0,
    "fieldOriginalMultiplicityReturns": 0, "wholeProductDAGReturns": 0,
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


# NEW input formation only: the known P2/PC pair, not the old seven scan.
assert MAX_ACTIVE_D_DEGREE <= 5
assert ANUM[2] and ANUM[2].degree() == 4
PAIR_FIRST_LEADING = ANUM[2][ANUM[2].degree()]
PAIR_FIRST = ANUM[2]/PAIR_FIRST_LEADING
PAIR_TAGS = [AP() for _ in range(15)]
PAIR_TAGS[2] = AP(Rat(1)/PAIR_FIRST_LEADING)
assert labelled_sum(PAIR_TAGS) == PAIR_FIRST
PAIR_GCD, PAIR_LEFT, PAIR_RIGHT = axgcd(PAIR_FIRST, ANUM[4])
PAIR_TAGS = [PAIR_LEFT*value for value in PAIR_TAGS]
PAIR_TAGS[4] = PAIR_TAGS[4]+PAIR_RIGHT
assert PAIR_GCD == AP(1)
assert labelled_sum(PAIR_TAGS) == AP(1)
assert all(not PAIR_TAGS[i] for i in range(15) if i not in (2,4))
STAT["successfulInputPairReturns"] = 1

# Clear precisely the actual QQ(m) coefficient denominators of this pair.
# No generic S-target is formed here; the pair already returns literal 1.
DCLEAR = UO
for value in PAIR_TAGS:
    for coefficient in value.c:
        DCLEAR = lcm_x(DCLEAR, coefficient.d)
assert DCLEAR
OLD_TAGS = [AP(DCLEAR)*value for value in PAIR_TAGS]
assert all(coefficient.d == UO
           for value in OLD_TAGS for coefficient in value.c)
assert labelled_sum(OLD_TAGS) == AP(DCLEAR)
OLD_BIV_TAGS = [a_to_bivar(value) for value in OLD_TAGS]
OLD_RAW_TAGS = [OLD_TAGS[i]*ADEN[i] for i in range(15)]
OLD_RAW_BIV_TAGS = [a_to_bivar(value) for value in OLD_RAW_TAGS]
for i in range(15):
    assert OLD_RAW_BIV_TAGS[i] == OLD_BIV_TAGS[i]*DEN[i]
    assert BRat(DEN[i])*RAW[i] == BRat(NUM[i])
    assert BRat(OLD_RAW_BIV_TAGS[i])*RAW[i] == BRat(OLD_BIV_TAGS[i]*NUM[i])
assert sum((OLD_BIV_TAGS[i]*NUM[i] for i in range(15)), BZERO) \
    == u_to_bivar(DCLEAR)
assert sumbr(BRat(OLD_RAW_BIV_TAGS[i])*RAW[i] for i in range(15)) \
    == BRat(u_to_bivar(DCLEAR))
STAT["actualPureMClearingReturns"] += 1
STAT["actualOriginalRawReturns"] += 1

C40, OLD_UNIT = DCLEAR, UO
INPUT_PAID_REMOVALS = []
while int(C40.degree()) > 0:
    tick()
    common = C40.gcd(PURE_M_PAID_SUPPORT)
    if int(common.degree()) <= 0:
        break
    previous = C40
    C40 = exact(C40, common)
    OLD_UNIT = OLD_UNIT*common
    assert previous == common*C40
    INPUT_PAID_REMOVALS.append(profile(common))
assert OLD_UNIT*C40 == DCLEAR
paid_den_biv(u_to_bivar(OLD_UNIT))
assert int(DCLEAR.degree()) == 53 and int(OLD_UNIT.degree()) == 13
assert profile(DCLEAR) == {
    "degree":53, "terms":44,
    "sha256":"b4e8567d8a965d62d331e77746bc91444ed81245609ee6f05e25166df442fca7"}
assert profile(C40) == {
    "degree":40, "terms":41,
    "sha256":"b12c8bc8a5cef88ee327b66ff93cdf671df9b4cf6af69a978e2f8cec959aea24"}
assert labelled_sum(OLD_TAGS) == AP(OLD_UNIT*C40)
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

INPUT_CERTIFICATE = {
    "purpose":"necessary input for the new whole-C40 field goal only",
    "successfulSourceBlob":"73fd30f5dd07945fdf0a19e12b7a55ad0aacca00",
    "successfulActualRun":"46516845938",
    "successfulActualJob":"142194634858",
    "sourceCount":15, "inputPairOrder":[2,4],
    "pairLabels":[LABELS[2],LABELS[4]],
    "actualPairGcdIsOne":True,
    "oldSevenGenericScanInvoked":False,
    "oldSupportTargetInvoked":False,
    "actualClearingPolynomial":profile(DCLEAR),
    "oldPaidPureMPart":profile(OLD_UNIT),
    "wholeC40Input":profile(C40),
    "allFifteenOriginalTags":[
        {"index":i, "label":LABELS[i],
         "actualNumerator":bprofile(NUM[i]),
         "actualDenominator":bprofile(DEN[i]),
         "ordinaryNumeratorMultiplier":bprofile(OLD_BIV_TAGS[i]),
         "ordinaryRawMultiplier":bprofile(OLD_RAW_BIV_TAGS[i]),
         "nonzero":bool(OLD_TAGS[i])}
        for i in range(15)],
    "exactOrdinaryIdentity":"sum O_i*NUM_i=K13*C40",
    "exactActualRawIdentity":"sum O_i*DEN_i*RAW_i=K13*C40",
    "completeOriginalRestorationRules":RESTORATION_RULES,
    "sameInvocationBudgetIncludesThisInputFormation":True,
}
OLD_CERTIFICATE_SHA256 = hashlib.sha256(json.dumps(
    INPUT_CERTIFICATE, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("NEW_WHOLE_C40_P2_PC_INPUT_AND_ALL_FIFTEEN_ACTUAL_RAW_RETURNED",
     certificate=INPUT_CERTIFICATE,
     certificateSha256=OLD_CERTIFICATE_SHA256,
     paidPureMRemovalSteps=INPUT_PAID_REMOVALS,
     noOldEntryOrGenericSevenSourceTarget=True,
     profileComparisonIsInputIdentityNotANewResult=True,
     maxActualActiveDDegree=MAX_ACTIVE_D_DEGREE,
     statistics=dict(STAT))

def ordinary_profile(value):
    """An actual polynomial in QQ[m,d], with no rational coefficient left."""
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    return bprofile(a_to_bivar(value))

# Exactly one full QQ factorization, with every original multiplicity.
tick()
factor_content, factor_pairs = C40.factor(monic=True)
FACTORS = sorted(
    [(poly(factor), int(multiplicity))
     for factor, multiplicity in factor_pairs],
    key=lambda item:(
        int(item[0].degree()),
        tuple(str(item[0][j])
              for j in range(int(item[0].degree())+1))))
factor_product = poly(factor_content)
assert factor_content
for factor, multiplicity in FACTORS:
    assert int(factor.degree()) >= 1 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_product = factor_product*(factor**multiplicity)
assert factor_product == C40
assert sum(int(factor.degree())*multiplicity
           for factor,multiplicity in FACTORS) == 40
STAT["fullQQFactorBackProducts"] = 1
emit("WHOLE_C40_COMPLETE_QQ_FACTORIZATION_AND_ORIGINAL_PRODUCT_RETURNED",
     wholeInput=profile(C40), rationalContent=str(factor_content),
     factorCount=len(FACTORS),
     allFactors=[
         {"index":i, "factor":profile(factor),
          "originalMultiplicity":multiplicity}
         for i,(factor,multiplicity) in enumerate(FACTORS)],
     exactCompleteProductReturned=True,
     noSelectedRootOrField=True, noUnpaidFactorDiscarded=True,
     fixedEveryFieldTarget="literal S^5, including zero-S fields",
     statistics=dict(STAT))

FIELD_MODULUS = None
FIELD_INV_CACHE = {}
FIELD_INVERSE_CERTIFICATES = {}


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
        FIELD_INVERSE_CERTIFICATES[key] = (value, s0, t0, inverse)
    STAT["fieldXInverses"] += 1
    return inverse

class CF:
    """One whole exact QQ[m]/phi, retaining every conjugate."""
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
        "dDegree": len(value)-1, "nonzeroDCoefficients": len(data),
        "maxReducedMDegree": max(
            (int(coefficient.v.degree()) for coefficient in value if coefficient),
            default=-1),
        "sha256": hashlib.sha256(raw).hexdigest()}

def ordinary_modulus_division(value, factor):
    """Actual QQ[m,d] quotient by pure m; no polynomial d head is inverted."""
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


# All complete polynomial leaves remain stored as AP values, not profiles.
DAG, DAG_RULES = [], []

def ordinary_node(value):
    value = AP(value)
    assert all(coefficient.d == UO for coefficient in value.c)
    node = len(DAG)
    DAG.append(("polynomial", value))
    return node

def add_node(values):
    values = tuple(values)
    assert all(isinstance(value,int) and 0 <= value < len(DAG) for value in values)
    node = len(DAG)
    DAG.append(("add", values))
    return node

def multiply_node(left, right):
    assert 0 <= left < len(DAG) and 0 <= right < len(DAG)
    node = len(DAG)
    DAG.append(("mul", left, right))
    return node

def power_node(value, power):
    assert 0 <= value < len(DAG) and isinstance(power,int) and power >= 0
    node = len(DAG)
    DAG.append(("pow", value, power))
    return node

def dag_node_metadata(index, node):
    kind = node[0]
    if kind == "polynomial":
        return {"id":index,"kind":kind,"actualPolynomial":ordinary_profile(node[1])}
    if kind == "add":
        return {"id":index,"kind":kind,"operands":list(node[1])}
    if kind == "mul":
        return {"id":index,"kind":kind,"left":node[1],"right":node[2]}
    assert kind == "pow"
    return {"id":index,"kind":kind,"operand":node[1],"exponent":node[2]}

ZERO_NODE = ordinary_node(AP())
ONE_NODE = ordinary_node(AP(1))
SUPPORT_NODE = ordinary_node(ASUPPORT)
SOURCE_NODES = [ordinary_node(value) for value in ANUM]
DEN_NODES = [ordinary_node(value) for value in ADEN]
ACC_TAGS = [ZERO_NODE for _ in range(15)]
ACC_COFACTOR = ONE_NODE
ACC_TARGET = ONE_NODE
ACC_EXPONENT = 0
CLOSED_PRODUCT, OPEN_PRODUCT = UO, UO
FIELD_RESULTS, BASE_CERTIFICATE_HASHES = [], []
DAG_OUTPUT_NODE_CURSOR = 0
DAG_OUTPUT_RULE_CURSOR = 0
FIXED_FIELD_POWER = 5

for field_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_MODULUS = factor
    FIELD_INV_CACHE = {}
    FIELD_INVERSE_CERTIFICATES = {}
    field_factor = AP(factor)
    field_factor_power = factor**multiplicity

    # No ordinary modulus cofactor is omitted, even when S becomes zero.
    FN, FD, NCOF, DCOF = [], [], [], []
    for i in range(15):
        residue, cofactor = full_modulus_reduction(ANUM[i])
        FN.append(residue)
        NCOF.append(cofactor)
    for i in range(15):
        residue, cofactor = full_modulus_reduction(ADEN[i])
        FD.append(residue)
        DCOF.append(cofactor)
    FS, SCOF = full_modulus_reduction(ASUPPORT)
    assert len(FN) == len(FD) == len(NCOF) == len(DCOF) == 15
    for i in range(15):
        assert field_factor*NCOF[i]+fp_lift(FN[i]) == ANUM[i]
        assert field_factor*DCOF[i]+fp_lift(FD[i]) == ADEN[i]
    assert field_factor*SCOF+fp_lift(FS) == ASUPPORT
    if FS:
        assert all(bool(value) for value in FD)
    STAT["wholeFieldInputReturns"] += 1
    emit("WHOLE_C40_FIELD_ALL_FIFTEEN_NUM_DEN_AND_SUPPORT_MODULUS_RETURNED",
         fieldIndex=field_index, factor=profile(factor),
         originalMultiplicity=multiplicity,
         supportResidue=fp_profile(FS),
         supportModulusCofactor=ordinary_profile(SCOF),
         all31OrdinaryModulusCofactorsReturned=True,
         allFifteen=[
             {"index":i,"label":LABELS[i],
              "numeratorResidue":fp_profile(FN[i]),
              "numeratorModulusCofactor":ordinary_profile(NCOF[i]),
              "actualDenominatorResidue":fp_profile(FD[i]),
              "actualDenominatorModulusCofactor":ordinary_profile(DCOF[i])}
             for i in range(15)],
         actualDenominatorDPolynomialsNeverInverted=True,
         everyConjugateAndZeroSupportFieldRetained=True,
         statistics=dict(STAT))

    # Fixed full seven-source sequence; no stop after an early gcd 1.
    field_gcd = []
    field_tags = [[] for _ in range(15)]
    field_scan_records = []
    for scan_position, original_index in enumerate(ACTIVE_INDICES):
        tick()
        current = FN[original_index]
        if not current:
            pass
        elif not field_gcd:
            scale = CF(1)/current[-1]
            field_gcd = fp_scale(current,scale)
            field_tags[original_index] = [scale]
        elif len(field_gcd) == 1:
            assert fp_equal(field_gcd,[CF(1)])
            quotient, remainder = fp_divrem(current,field_gcd)
            assert not remainder
        else:
            next_gcd, left_multiplier, right_multiplier = fp_xgcd(
                field_gcd,current)
            field_tags = [
                fp_mul(left_multiplier,value) for value in field_tags]
            field_tags[original_index] = fp_add(
                field_tags[original_index],right_multiplier)
            field_gcd = next_gcd
        assert fp_equal(fp_labelled_sum(field_tags,FN),field_gcd)
        STAT["fieldOriginalScans"] += 1
        STAT["fieldLabelledGcdReturns"] += 1
        field_scan_records.append({
            "scanPosition":scan_position,"originalIndex":original_index,
            "originalLabel":LABELS[original_index],
            "currentNumerator":fp_profile(current),
            "wholeGcd":fp_profile(field_gcd),
            "allFifteenTags":[fp_profile(value) for value in field_tags]})
    assert len(field_scan_records) == 7
    assert not field_gcd or len(field_gcd)-1 <= 5
    emit("WHOLE_C40_FIELD_ALL_SEVEN_ORIGINAL_SCANS_RETURNED",
         fieldIndex=field_index, factor=profile(factor),
         originalMultiplicity=multiplicity, fixedOrder=ACTIVE_INDICES,
         scans=field_scan_records, wholeGcd=fp_profile(field_gcd),
         fixedNextTarget="literal S^5 only",
         inverseBezoutWitnessesReturned=STAT["fieldXInverses"],
         cachedFullInverseWitnessCount=len(FIELD_INVERSE_CERTIFICATES),
         allDenominatorDHeadsAndAllDZeroFibresRetained=True,
         statistics=dict(STAT))

    # Exactly the same target S^5 in every field, not a gcd-degree choice.
    field_power = FIXED_FIELD_POWER
    base_target = ASUPPORT**field_power
    field_target = fp_power(FS,field_power)
    assert fp_equal(fp_from_ordinary(base_target),field_target)
    STAT["fieldFixedTargetAttempts"] += 1
    base_tags, base_cofactor, field_status = None, None, None
    if not FS:
        # ASUPPORT=phi*SCOF, so the predetermined S^5 has cofactor SCOF*S^4.
        assert not field_target
        assert field_factor*SCOF == ASUPPORT
        base_tags = [AP() for _ in range(15)]
        base_cofactor = SCOF*(ASUPPORT**(field_power-1))
        assert base_cofactor*field_factor == base_target
        field_status = "whole_support_zero_field_fixed_S5_ordinary_return"
        emit("WHOLE_C40_FIELD_ONE_FIXED_S5_TARGET_RETURNED",
             fieldIndex=field_index, fixedExponent=field_power,
             target=fp_profile(field_target), wholeGcd=fp_profile(field_gcd),
             zeroSupportHandledOnlyAfterAllSevenScans=True,
             exactOrdinarySupportCofactor=ordinary_profile(base_cofactor),
             targetMember=True, alternativePowerTried=False,
             statistics=dict(STAT))
    elif not field_gcd:
        OPEN_PRODUCT = OPEN_PRODUCT*field_factor_power
        FIELD_RESULTS.append({
            "index":field_index,"closed":False,
            "status":"all_seven_field_numerators_zero_with_nonzero_fixed_S5",
            "factor":profile(factor),"originalMultiplicity":multiplicity,
            "fixedSupportExponent":field_power})
        emit("WHOLE_C40_FIELD_FIXED_S5_NOT_MEMBER_RETAINED",
             fieldIndex=field_index, factor=profile(factor),
             originalMultiplicity=multiplicity,
             fixedExponent=field_power,
             target=fp_profile(field_target), wholeGcd=fp_profile(field_gcd),
             remainder=fp_profile(field_target),
             entireOriginalMultiplicityRetained=True,
             noNewTargetPowerOrSource=True, noPhysicalExistenceClaim=True,
             statistics=dict(STAT))
        continue
    else:
        field_quotient, field_remainder = fp_divrem(field_target,field_gcd)
        assert fp_equal(fp_add(fp_mul(field_quotient,field_gcd),
                               field_remainder),field_target)
        emit("WHOLE_C40_FIELD_ONE_FIXED_S5_TARGET_RETURNED",
             fieldIndex=field_index, factor=profile(factor),
             originalMultiplicity=multiplicity,
             fixedExponent=field_power, wholeGcd=fp_profile(field_gcd),
             target=fp_profile(field_target),
             quotient=fp_profile(field_quotient),
             remainder=fp_profile(field_remainder),
             targetMember=not bool(field_remainder),
             alternativePowerTried=False, statistics=dict(STAT))
        if field_remainder:
            OPEN_PRODUCT = OPEN_PRODUCT*field_factor_power
            FIELD_RESULTS.append({
                "index":field_index,"closed":False,
                "status":"single_literal_S5_not_member_in_whole_field",
                "factor":profile(factor),"originalMultiplicity":multiplicity,
                "fixedSupportExponent":field_power,
                "remainder":fp_profile(field_remainder)})
            continue
        member_tags = [fp_mul(field_quotient,value) for value in field_tags]
        assert fp_equal(fp_labelled_sum(member_tags,FN),field_target)
        base_tags = [fp_lift(value) for value in member_tags]
        base_cofactor = ordinary_modulus_division(
            base_target-labelled_sum(base_tags),factor)
        field_status = "whole_field_fixed_S5_member_all_original_tags"

    assert field_status is not None
    assert field_power == 5 and base_target == ASUPPORT**5
    assert len(base_tags) == 15
    assert all(coefficient.d == UO
               for value in base_tags+[base_cofactor,base_target]
               for coefficient in value.c)
    assert labelled_sum(base_tags)+base_cofactor*field_factor == base_target
    STAT["fieldExpandedBaseReturns"] += 1

    # Expanded return to every actual bivariate denominator and real RAW.
    # No rational function is evaluated by inverting a field d-polynomial.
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
    assert sum((base_biv_tags[i]*NUM[i] for i in range(15)),BZERO) \
        +base_biv_cofactor*base_biv_factor == base_biv_target
    assert sumbr(BRat(base_raw_biv_tags[i])*RAW[i] for i in range(15)) \
        +BRat(base_biv_cofactor*base_biv_factor) == BRat(base_biv_target)
    STAT["fieldActualDenominatorReturns"] += 1
    base_certificate = {
        "fieldIndex":field_index,"factor":profile(factor),
        "originalMultiplicity":multiplicity,"status":field_status,
        "fixedSevenOrder":ACTIVE_INDICES,"wholeGcd":fp_profile(field_gcd),
        "fixedSupportExponent":field_power,
        "literalTarget":ordinary_profile(base_target),
        "actualModulusCofactor":ordinary_profile(base_cofactor),
        "allFifteenOriginalTags":[
            {"index":i,"label":LABELS[i],
             "actualNumerator":ordinary_profile(ANUM[i]),
             "actualDenominator":ordinary_profile(ADEN[i]),
             "ordinaryNumeratorMultiplier":ordinary_profile(base_tags[i]),
             "ordinaryRawMultiplier":ordinary_profile(base_raw_tags[i]),
             "nonzero":bool(base_tags[i])}
            for i in range(15)],
        "exactNumeratorIdentity":"sum Li*NUMi+B*phi=S^5",
        "exactActualRawIdentity":"sum (Li*DENi)*RAWi+B*phi=S^5",
        "all31InputModulusCofactorsReturned":True,
        "allSevenSourceScansCompleted":True,
        "normalizedWholeFrobeniusModelMachineReturned":True,
        "unnormalizedOriginalRestoration":"finite source differences and paid scales specified in the mathematical input",
        "noSelectedRootOrPhysicalDenominatorDInverse":True}
    base_sha = hashlib.sha256(json.dumps(
        base_certificate,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    BASE_CERTIFICATE_HASHES.append(base_sha)
    emit("WHOLE_C40_FIELD_EXPANDED_BASE_ALL_FIFTEEN_NUM_DEN_RAW_RETURNED",
         certificate=base_certificate,certificateSha256=base_sha,
         entireConstantFieldReturned=True,
         originalMultiplicityNotDiscarded=True,
         statistics=dict(STAT))



    # Every base above is expanded. Higher powers retain their complete
    # finite polynomial expressions; they are not replaced by hashes.
    base_tag_nodes = [ordinary_node(value) for value in base_tags]
    base_raw_tag_nodes = [
        multiply_node(base_tag_nodes[i],DEN_NODES[i]) for i in range(15)]
    base_cofactor_node = ordinary_node(base_cofactor)
    factor_node = ordinary_node(field_factor)
    factor_power_node = ordinary_node(AP(field_factor_power))
    base_target_node = ordinary_node(base_target)
    bf_node = multiply_node(base_cofactor_node,factor_node)
    DAG_RULES.append({
        "kind":"expanded-base-all-fifteen-actual-original-sources",
        "fieldIndex":field_index,"certificateSha256":base_sha,
        "sourceNodes":SOURCE_NODES,"numeratorTags":base_tag_nodes,
        "actualDenominatorNodes":DEN_NODES,
        "actualRawTags":base_raw_tag_nodes,
        "cofactor":base_cofactor_node,"factor":factor_node,
        "target":base_target_node,"supportExponent":5,
        "expandedNumeratorAndActualRawReturn":True})

    geometric_sum = add_node([
        multiply_node(power_node(base_target_node,multiplicity-1-j),
                      power_node(bf_node,j))
        for j in range(multiplicity)])
    thick_tags = [
        multiply_node(value,geometric_sum) for value in base_tag_nodes]
    thick_cofactor = power_node(base_cofactor_node,multiplicity)
    thick_target = power_node(base_target_node,multiplicity)
    thick_exponent = 5*multiplicity
    DAG_RULES.append({
        "kind":"ordinary-original-multiplicity-difference-of-powers",
        "fieldIndex":field_index,"baseCertificateSha256":base_sha,
        "originalMultiplicity":multiplicity,
        "baseTarget":base_target_node,"baseModulusProduct":bf_node,
        "geometricSum":geometric_sum,"numeratorTags":thick_tags,
        "cofactor":thick_cofactor,"factorPower":factor_power_node,
        "target":thick_target,"supportExponent":thick_exponent,
        "identity":"T^a-(B*phi)^a=(T-B*phi)*sum(T^(a-1-j)*(B*phi)^j)"})
    STAT["fieldOriginalMultiplicityReturns"] += 1

    old_product_node = ordinary_node(AP(CLOSED_PRODUCT))
    old_target_node, old_cofactor_node = ACC_TARGET, ACC_COFACTOR
    old_tag_nodes = list(ACC_TAGS)
    next_tags = [
        add_node([
            multiply_node(thick_target,old_tag_nodes[i]),
            multiply_node(
                multiply_node(old_cofactor_node,old_product_node),
                thick_tags[i])])
        for i in range(15)]
    next_cofactor = multiply_node(old_cofactor_node,thick_cofactor)
    next_exponent = ACC_EXPONENT+thick_exponent
    next_target = power_node(SUPPORT_NODE,next_exponent)
    CLOSED_PRODUCT = CLOSED_PRODUCT*field_factor_power
    next_product_node = ordinary_node(AP(CLOSED_PRODUCT))
    DAG_RULES.append({
        "kind":"ordinary-full-original-product-gluing",
        "fieldIndex":field_index,
        "previousNumeratorTags":old_tag_nodes,
        "previousCofactor":old_cofactor_node,
        "previousProduct":old_product_node,
        "previousTarget":old_target_node,
        "componentTags":thick_tags,
        "componentCofactor":thick_cofactor,
        "componentFactorPower":factor_power_node,
        "componentTarget":thick_target,
        "numeratorTags":next_tags,"cofactor":next_cofactor,
        "closedProduct":next_product_node,
        "target":next_target,"supportExponent":next_exponent,
        "identity":"Tnew*sum(Ai*ni)+Bacc*Fclosed*sum(Li*ni)+Bacc*Bnew*Fclosed*phi^a=Tnew*Told",
        "targetPowersCombinedByExactExponentAddition":True})
    ACC_TAGS, ACC_COFACTOR = next_tags, next_cofactor
    ACC_TARGET, ACC_EXPONENT = next_target,next_exponent
    STAT["wholeProductDAGReturns"] += 1
    FIELD_RESULTS.append({
        "index":field_index,"closed":True,"status":field_status,
        "factor":profile(factor),"originalMultiplicity":multiplicity,
        "fixedSupportExponent":5,
        "baseCertificateSha256":base_sha})
    emit("WHOLE_C40_FIELD_ORIGINAL_MULTIPLICITY_AND_CUMULATIVE_DAG_RETURNED",
         fieldIndex=field_index,factor=profile(factor),
         originalMultiplicity=multiplicity,
         fixedBaseSupportExponent=5,
         cumulativeSupportExponent=ACC_EXPONENT,
         completeClosedProduct=profile(CLOSED_PRODUCT),
         completeCurrentOpenProduct=profile(OPEN_PRODUCT),
         baseCertificateSha256=base_sha,
         appendedDAGNodes=[
             dag_node_metadata(i,DAG[i])
             for i in range(DAG_OUTPUT_NODE_CURSOR,len(DAG))],
         appendedOrdinaryDAGRules=DAG_RULES[DAG_OUTPUT_RULE_CURSOR:],
         dagNodeCount=len(DAG),dagRuleCount=len(DAG_RULES),
         allFifteenActualOriginalSourcesRetained=True,
         allActualDenominatorsAndNormalizedRawReturned=True,
         exactFiniteMultiplicityAndProductDAG=True,
         expandedThickOrGlobalMultipliersComputed=False,
         statistics=dict(STAT))
    DAG_OUTPUT_NODE_CURSOR = len(DAG)
    DAG_OUTPUT_RULE_CURSOR = len(DAG_RULES)

# Preserve the complete product, including every unresolved multiplicity.
assert CLOSED_PRODUCT*OPEN_PRODUCT*factor_content == C40
assert len(FIELD_RESULTS) == len(FACTORS)
assert STAT["wholeFieldInputReturns"] == len(FACTORS)
assert STAT["inputModulusCofactorReturns"] == 31*len(FACTORS)
assert STAT["fieldOriginalScans"] == 7*len(FACTORS)
assert STAT["fieldFixedTargetAttempts"] == len(FACTORS)
assert all(result["originalMultiplicity"] == FACTORS[i][1]
           for i,result in enumerate(FIELD_RESULTS))
assert ACC_EXPONENT == 5*sum(
    result["originalMultiplicity"] for result in FIELD_RESULTS
    if result["closed"])

# Exact final substitution:
# old sum O_i*n_i=K13*C40,
# accumulated sum A_i*n_i+Bacc*Fclosed=S^E,
# C40=content*Fclosed*Fopen.
assert labelled_sum(OLD_TAGS) == AP(OLD_UNIT*C40)
old_tag_nodes = [ordinary_node(value) for value in OLD_TAGS]
old_open_multiplier = AP(OLD_UNIT*poly(factor_content)*OPEN_PRODUCT)
old_open_node = ordinary_node(old_open_multiplier)
FINAL_TAGS = [
    add_node([
        multiply_node(old_open_node,ACC_TAGS[i]),
        multiply_node(ACC_COFACTOR,old_tag_nodes[i])])
    for i in range(15)]
FINAL_RAW_TAGS = [
    multiply_node(FINAL_TAGS[i],DEN_NODES[i]) for i in range(15)]
FINAL_TARGET = multiply_node(
    old_open_node,power_node(SUPPORT_NODE,ACC_EXPONENT))
DAG_RULES.append({
    "kind":"successful-P2-PC-C40-input-final-ordinary-substitution",
    "successfulInputCertificateSha256":OLD_CERTIFICATE_SHA256,
    "factorContent":str(factor_content),
    "oldNumeratorTags":old_tag_nodes,
    "oldTarget":ordinary_node(AP(OLD_UNIT*C40)),
    "oldOpenMultiplier":old_open_node,
    "accumulatedNumeratorTags":ACC_TAGS,
    "accumulatedCofactor":ACC_COFACTOR,
    "closedProduct":ordinary_node(AP(CLOSED_PRODUCT)),
    "openProduct":ordinary_node(AP(OPEN_PRODUCT)),
    "oldPaidUnit":ordinary_node(AP(OLD_UNIT)),
    "accumulatedSupportExponent":ACC_EXPONENT,
    "finalNumeratorTags":FINAL_TAGS,
    "finalActualRawTags":FINAL_RAW_TAGS,
    "allFifteenSourceNodes":SOURCE_NODES,
    "actualDenominatorNodes":DEN_NODES,
    "literalFinalTarget":FINAL_TARGET,
    "identity":"sum[(K13*content*Fopen)*Ai+Bacc*Oi]*NUMi=K13*content*Fopen*S^E",
    "allActualDenominatorMultipliersRetained":True,
    "noUnpaidFactorRemovedOrConvertedIntoAUnit":True})
STAT["wholeProductDAGReturns"] += 1

# Verify the exact finite presentation, without claiming an expansion
# of the high-degree multiplicity or global multiplier polynomials.
for i,node in enumerate(DAG):
    if node[0] == "polynomial":
        assert isinstance(node[1],AP)
        assert all(coefficient.d == UO for coefficient in node[1].c)
    elif node[0] == "add":
        assert all(0 <= j < i for j in node[1])
    elif node[0] == "mul":
        assert 0 <= node[1] < i and 0 <= node[2] < i
    else:
        assert node[0] == "pow"
        assert 0 <= node[1] < i and isinstance(node[2],int) and node[2] >= 0
assert len(FINAL_TAGS) == len(FINAL_RAW_TAGS) == 15
dag_metadata = {
    "nodes":[dag_node_metadata(i,node) for i,node in enumerate(DAG)],
    "ordinaryRules":DAG_RULES,
    "sourceOrder":LABELS,
    "finalNumeratorTags":FINAL_TAGS,
    "finalActualRawTags":FINAL_RAW_TAGS,
    "literalFinalTarget":FINAL_TARGET}
dag_sha = hashlib.sha256(json.dumps(
    dag_metadata,sort_keys=True,separators=(",",":")).encode()).hexdigest()
all_closed = int(OPEN_PRODUCT.degree()) == 0
final_certificate = {
    "status":("ENTIRE_U_ZERO_ORIGINAL_311_C40_ALL_FIELDS_ORDINARY_UNIT"
              if all_closed else
              "REMAINING_C40_FIELDS_WITH_ALL_ORIGINAL_MULTIPLICITIES"),
    "sourceCount":15,"fixedSevenOrder":ACTIVE_INDICES,
    "allQQFactorsAccountedFor":True,
    "allWholeConstantFieldsProcessed":True,
    "factorCount":len(FACTORS),"fieldResults":FIELD_RESULTS,
    "wholeC40Input":profile(C40),
    "factorContent":str(factor_content),
    "closedProduct":profile(CLOSED_PRODUCT),
    "remainingOriginalMultiplicityCover":profile(OPEN_PRODUCT),
    "literalOldPaidUnit":profile(OLD_UNIT),
    "literalSupport":ordinary_profile(ASUPPORT),
    "fixedEveryFieldExponent":5,
    "finalSupportExponent":ACC_EXPONENT,
    "literalTargetFactors":"K13(m)*factor_content*Fopen(m)*S(m,d)^E",
    "successfulP2PCInputCertificateSha256":OLD_CERTIFICATE_SHA256,
    "fieldBaseCertificateSha256":BASE_CERTIFICATE_HASHES,
    "dagNodeCount":len(DAG),"dagRuleCount":len(DAG_RULES),
    "dagStructureAndOrdinaryLeafProfilesSha256":dag_sha,
    "completePolynomialLeavesRetainedInRuntime":True,
    "expandedMultiplicityOrGlobalPolynomialsClaimed":False,
    "allFifteenActualBivariateDenominatorsAndRawReturned":True,
    "actualDenominatorDHeadsNeverInverted":True,
    "coefficientInversesHaveExactPhiBezoutReturns":True,
    "wholeNormalizedNilpotentFrobeniusAlgebraRetained":True,
    "originalRestorationRules":RESTORATION_RULES,
    "unnormalizedOriginalRestorationIsProofLevelFiniteDifference":True,
    "noSelectedRootOrUnknownUnit":True,
    "noOldGenericSevenScanOrOldSupportTarget":True,
    "noOldEntryOrBudgetExternalInputGeneration":True,
    "noAlternativeExponentOrTarget":True,
    "entireUZeroExcluded":all_closed,
    "generalThreePlusOnePlusOneStillOpen":True,
    "ordinaryISPStillOpen":True}
final_sha = hashlib.sha256(json.dumps(
    final_certificate,sort_keys=True,separators=(",",":")).encode()).hexdigest()
emit("FINAL",
     certificate=final_certificate,certificateSha256=final_sha,
     completeFiniteOrdinaryDAG=dag_metadata,
     appendedDAGNodes=[
         dag_node_metadata(i,DAG[i])
         for i in range(DAG_OUTPUT_NODE_CURSOR,len(DAG))],
     appendedOrdinaryDAGRules=DAG_RULES[DAG_OUTPUT_RULE_CURSOR:],
     mathematicalInvocation=1,newWholeC40Target=True,
     coefficientPayloadPrinted=False,
     actualAllFifteenOrdinaryReturn=True,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
