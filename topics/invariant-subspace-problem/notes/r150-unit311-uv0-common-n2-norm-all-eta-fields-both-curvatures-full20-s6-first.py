#!/usr/bin/env python3
"""NEW FIRST / STATIC PREPARATION ONLY.

True rank-H5 unit 3+1+1, entire u=v=0 graph. One absolute
120-second / 1-GiB invocation, external 135 seconds, including input
generation, imports, exact ordinary certificates, factorization and fields.

NEW INPUT: the determinant of the common actual NUM(N2) multiplication
matrix on the whole monic six-dimensional algebra. A finite Laplace
formula gives det and adj(M)e0 without a Norm inverse. The complete
ordinary adjugate/model/actual-DEN return is part of this invocation.

Then factor the entire necessary Norm polynomial once over QQ, retaining
every irreducible factor and its original multiplicity. In every whole
QQ[eta]/phi field keep both original curvature components A=2 and A=-6,
all forty actual RAW values and both complete 120-column blocks before
either membership. Each block has only the literal S^6 target. No U,
Z, finite-algebra Norm, unknown physical head or chosen embedding is
inverted. A nonmember is retained; it never causes a changed target.

This source does NOT invoke or reconstruct the old generic-eta S^6 solve
from d8228a4ce40dc2ea5cbfe69d450e5575d4b6de57. Its common physical
definitions, monic division, coefficient arithmetic and ordinary DAG
rules are statically reused as documented in the companion input.
The known C11 profile is not an input or a factor-selection rule.

All full polynomial leaves, source/modulus cofactors, field Bezout
inverses, 120 labels, original multiplicities and final ordinary DAGs
remain in memory. Whole large multipliers are not claimed expanded.
Only bounded profiles are printed, except the complete Norm/factor
rational coefficient table when its total JSON payload is <=16384 bytes.

No import, AST, pilot, mathematical execution or old-entry call occurred
during preparation. Root alone registers and executes this fixed source.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120.0
import signal
signal.setitimer(signal.ITIMER_REAL, max(0.001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import hashlib
import json
import sys

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("fixed absolute 120-second mathematical budget")

STAT = {
    "exactBivariateProducts": 0, "physicalDefinitionReturns": 0,
    "paidDenominatorReturns": 0, "paidFactorDivisions": 0,
    "originalRawValuesFormed": 0, "actualNumDenReturns": 0,
    "modelSourceReturns": 0, "monicDivisionReturns": 0,
    "finiteProducts": 0, "completeColumnReturns": 0,
    "wholeColumnScans": 0, "pivotBasisReturns": 0,
    "fixedTargetReturns": 0, "ordinaryRawDAGReturns": 0,
    "actualEtaDenominatorReturns": 0
}

STAT.update({
    "normMatrixColumns": 0, "normMinorReturns": 0, "normAdjugateRows": 0,
    "normOrdinaryRawReturns": 0, "normNecessaryCoverReturns": 0,
    "wholeQQFactorProducts": 0, "fieldDivisions": 0, "fieldInverses": 0,
    "fieldInputModulusReturns": 0, "fieldMonicReturns": 0,
    "fieldProductReturns": 0, "fieldColumns": 0, "fieldScans": 0,
    "fieldBaseReturns": 0, "fieldThickReturns": 0,
    "fieldAccumulatedReturns": 0, "componentFinalReturns": 0
})

def emit(stage, **values):
    values.update(stage=stage, seconds=time.perf_counter()-START,
                  statistics=dict(STAT))
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START",
     newGoal="NEW_COMMON_N2_NORM_ADJ_ALL_ETA_FIELDS_BOTH_WHOLE_CURVATURES_FULL20_FIXED_S6",
     mathematicalInvocation=1, innerSeconds=120,
     addressSpaceBytes=1024**3, outerSeconds=135,
     componentOrder=["A=2", "A=-6"], originalsPerComponent=20,
     columnsPerComponent=120, targetExponentPerComponent=6,
     initialAlgebra="QQ(eta)[U,Z]/(monic G3(U),monic Q2(U,Z))",
     exactBasis=["1", "U", "U^2", "Z", "UZ", "U^2Z"],
     noFiniteAlgebraUnitOrNormInverse=True,
     noOldEntryOrBudgetExternalInputGeneration=True,
     python=sys.version.split()[0], dependency="python-flint",
     exactCoverAndFactorCoefficientPayloadLimitBytes=16384,
     noOldGenericEtaS6Membership=True)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
CTX = fmpq_mpoly_ctx.get(("eta", "U", "Z"), "lex")
EV, UV, ZV = CTX.gens()
BONE, BZERO = CTX.constant(1), CTX.constant(0)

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
        "degrees": list(map(int, value.degrees())) if value else [-1, -1, -1],
        "totalDegree": int(value.total_degree()) if value else -1,
        "terms": len(data), "sha256": hashlib.sha256(raw).hexdigest()}

# BEGIN EXACT CLASS COPY: 755084002... lines 110-175.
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
# END EXACT ARITHMETIC CLASS COPY.

def br_profile(value):
    value = BRat(value)
    return {"numerator": bprofile(value.n), "denominator": bprofile(value.d)}

def eqb(left, right):
    assert BRat(left) == BRat(right)
    STAT["physicalDefinitionReturns"] += 1

def sumbr(values):
    return sum(values, BRat())

def scalar_eta_poly(value):
    value = bpoly(value)
    return all(exponent[1] == 0 and exponent[2] == 0
               for exponent in value.to_dict())

def coefficient_eta(value):
    value = BRat(value)
    assert scalar_eta_poly(value.n) and scalar_eta_poly(value.d)
    return value

def monomial(i=0, j=0):
    assert isinstance(i, int) and isinstance(j, int) and i >= 0 and j >= 0
    return UV**i*ZV**j

ETA, UU, ZZ = BRat(EV), BRat(UV), BRat(ZV)
BB, CC = 1/ZZ, ZZ/UU
PP, SS = 1/UU, BB+CC
ALPHA, BETA = 1-2*BB, 1-2*CC
AB, AC = 1-3*BB, 1-3*CC
QETA = 2-3*ETA
ELL0 = ETA-6*PP
RB, RC = ELL0+QETA*BB, ELL0+QETA*CC
tt = BETA*RC/(ALPHA*RB)
THETA = AC*BETA-tt*AB*ALPHA
gg = ETA*ALPHA*BETA
LAM = gg/tt
L0 = 1-2*BB-2*CC+2*BB*CC
ff = (gg-L0)/2

# These are the exact complete five-node adjugate numerators.
# No AB or AC is inverted.
NODE_P = 3*CC*LAM*tt**2-2*CC**3
NODE_Q = 3*BB*LAM-2*BB**3
NODE_R = -LAM*(tt**2-tt)-4*ff*(CC-tt*BB)+2*CC**2-2*tt*BB**2
bb = (BETA*NODE_P-tt*AB*NODE_R-tt**2*BETA*NODE_Q)/THETA
cc = (ALPHA*NODE_P-AC*NODE_R-tt**2*ALPHA*NODE_Q)/(tt*THETA)
QY = (LAM+BETA*cc+4*ff*BB-2*BB**2)/2
yy = QY/LAM
aa = 1-bb-cc
mm = bb+cc*tt
zz = yy-mm
DDSTAR = bb+cc*tt**2
VV = yy**2-DDSTAR/2
HLOW = tt-2*yy*(1+tt)+2*yy**2+DDSTAR
qstar = zz/LAM
hstar = (BB-cc)/LAM
jstar = (CC-bb)/LAM
sstar = 2*(ff-bb*BB-cc*CC+bb*cc)/LAM**2
D2STAR = (2*ff-bb*BB-cc*CC)/LAM

eqb(BB*CC, PP)
eqb(gg, LAM*tt)
eqb(gg, ETA*ALPHA*BETA)
eqb(tt*ALPHA*RB-BETA*RC, 0)
eqb(AB*AC*NODE_R-ALPHA*AB*NODE_P+tt*BETA*AC*NODE_Q, 0)
eqb(AC*bb, NODE_P)
eqb(AB*cc, NODE_Q)
eqb(ALPHA*bb-tt*BETA*cc, NODE_R)
eqb(2*ff+L0-LAM*tt, 0)
eqb(3*BETA-2*AC, 1)
eqb(3*ALPHA-2*AB, 1)

# Every support numerator is an already proved unit on this exact graph.
# This ordered list is fixed before any source or finite-algebra target.
# The source's only purely rational coefficient inversions are explicit
# paid source-level fractions. There is no inverse in the free-six algebra.
UNIT_VALUES = [
    ("eta", ETA, "bf0e: eta=Lambda*t/(alpha*beta)"),
    ("eta_minus_one", ETA-1, "bf0e: entire eta=1 ordinary exclusion"),
    ("two_minus_three_eta", QETA, "bf0e: entire eta=2/3 ordinary exclusion"),
    ("U", UU, "bf0e: actual U=1/(B*C); both node values paid"),
    ("Z", ZZ, "bf0e: actual Z=1/B"),
    ("alpha", ALPHA, "bf0e: complete Ccal with Lambda*t*Theta"),
    ("beta", BETA, "bf0e: complete Ccal with Lambda*t*Theta"),
    ("B_minus_C", BB-CC, "bf0e: entire B=C ordinary exclusion"),
    ("RB", RB, "bf0e: q*(B-C) and true Lcal"),
    ("RC", RC, "bf0e: q*(B-C) and true Lcal"),
    ("t", tt, "e85c: actual r/w"),
    ("t_minus_one", tt-1, "e85c: entire equal two odd row values"),
    ("Theta", THETA, "93611: entire node-linear-degeneracy exclusion"),
    ("Lambda", LAM, "e85c: actual kappa*w^2/ell^2"),
    ("f", ff, "144d: entire F=0 ordinary exclusion"),
    ("b", bb, "e75f: original simple weight"),
    ("c", cc, "e75f: original simple weight"),
    ("y", yy, "36eab: actual nu/w"),
    ("z", zz, "95964: actual kappa*q/w"),
    ("V", VV, "95964: actual V1/w^2"),
    ("H", HLOW, "e85c: true fourth-highest recovery head")
]
PAID_FACTORS = []
PAID_CERTIFICATES = []
PAID_CACHE = {}

def paid_den(denominator, factors=None, label=""):
    denominator = bpoly(denominator)
    assert denominator
    factors = PAID_FACTORS if factors is None else factors
    cachekey = (str(denominator), len(factors))
    if cachekey in PAID_CACHE:
        return PAID_CACHE[cachekey]
    original = denominator
    remaining = denominator
    divisions = []
    while int(remaining.total_degree()) > 0:
        tick()
        progress = False
        for index, (_, factor, _) in enumerate(factors):
            common = remaining.gcd(factor)
            if int(common.total_degree()) > 0:
                next_remaining = bexact(remaining, common)
                support_quotient = bexact(factor, common)
                assert common*next_remaining == remaining
                assert common*support_quotient == factor
                divisions.append({
                    "factorIndex": index, "common": common,
                    "next": next_remaining, "supportQuotient": support_quotient})
                remaining = next_remaining
                progress = True
                STAT["paidFactorDivisions"] += 1
        if not progress:
            break
    assert int(remaining.total_degree()) == 0, (
        "unpaid actual physical denominator", label, bprofile(remaining))
    product = remaining
    for division in divisions:
        product = product*division["common"]
    assert product == original
    certificate = {
        "label": label, "original": original, "constant": remaining,
        "factorCount": len(factors), "divisions": divisions}
    PAID_CERTIFICATES.append(certificate)
    PAID_CACHE[cachekey] = certificate
    STAT["paidDenominatorReturns"] += 1
    return certificate

for unit_label, unit_value, unit_proof in UNIT_VALUES:
    assert unit_value, ("identically zero claimed paid numerator", unit_label)
    paid_den(unit_value.d, label="unit:"+unit_label)
    PAID_FACTORS.append((unit_label, unit_value.n, unit_proof))

for value in [
        BB, CC, PP, SS, ALPHA, BETA, AB, AC, QETA, ELL0, RB, RC,
        tt, THETA, gg, LAM, L0, ff, NODE_P, NODE_Q, NODE_R, bb, cc,
        QY, yy, aa, mm, zz, DDSTAR, VV, HLOW, qstar, hstar, jstar,
        sstar, D2STAR]:
    paid_den(value.d, label="full physical definition")

emit("ALL_PAID_SOURCE_LEVEL_RECOVERY_DENOMINATORS_RETURNED",
     unitFactorCount=len(PAID_FACTORS),
     fixedSupportFactors=[
         {"index": index, "name": name, "profile": bprofile(value),
          "ordinaryPayment": proof}
         for index, (name, value, proof) in enumerate(PAID_FACTORS)],
     actualDefinitionProfiles={
         "B": br_profile(BB), "C": br_profile(CC), "t": br_profile(tt),
         "Theta": br_profile(THETA), "Lambda": br_profile(LAM),
         "b": br_profile(bb), "c": br_profile(cc), "f": br_profile(ff),
         "y": br_profile(yy), "z": br_profile(zz), "V": br_profile(VV)},
     noABorACInverse=True, noUnknownNormInverse=True,
     supportIsLiteralProductNotFactorGuess=True)

class Loc:
    """The actual epsilon^3=0 times two distinct simple factors."""
    def __init__(self, *values):
        if len(values) == 1 and isinstance(values[0], Loc):
            self.c = values[0].c
        elif len(values) == 1:
            value = BRat(values[0])
            self.c = (value, BRat(), BRat(), value, value)
        elif len(values) == 5:
            self.c = tuple(BRat(value) for value in values)
        else:
            assert not values
            self.c = tuple(BRat() for _ in range(5))

    def __neg__(self):
        return Loc(*[-value for value in self.c])

    def __add__(self, other):
        other = Loc(other)
        return Loc(*[left+right for left, right in zip(self.c, other.c)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Loc(other))

    def __rsub__(self, other):
        return Loc(other)+(-self)

    def __mul__(self, other):
        other = Loc(other)
        result = [
            sumbr(self.c[i]*other.c[j-i] for i in range(j+1))
            for j in range(3)]
        result.extend([self.c[3]*other.c[3], self.c[4]*other.c[4]])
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
        return all(left == right for left, right in zip(self.c, other.c))

def sumloc(values):
    return sum(values, Loc())

T0 = Loc()
T1 = Loc(0, 0, qstar, 1, tt)
T2 = Loc(0, qstar, sstar, hstar, jstar)
TB = Loc(0, 1, hstar, 0, 1)
TC = Loc(0, tt, jstar, 1, 0)
ROWS = [T0, T1, T2, TB, TC]

def tau(value):
    value = Loc(value)
    return value.c[0]*aa+value.c[2]*LAM+value.c[3]*bb+value.c[4]*cc

def Dop(value):
    value = Loc(value)
    z0, z1, z2, yB, yC = value.c
    return (T0*(aa*z0+LAM*z2)+T2*(LAM*z0)+T1*(LAM*z1)
            +TB*(bb*yB)+TC*(cc*yC))

d0 = Dop(Loc(1))
e0 = T0**2*aa+(T0*T2)*(2*LAM)+T1**2*LAM+TB**2*bb+TC**2*cc
Eraw = e0-Dop(d0)*2-d0**2*2+d0*(4*ff)
assert d0 == Loc(0, yy, D2STAR, BB, CC)
eqb(tau(d0), 2*ff)
eqb(tau(Loc(1)), 1)

def Pform(value):
    value = Loc(value)
    trace = tau(value)
    return tau(value**3)/2-3*trace*tau(value**2)/2+trace**3

def Nform(value):
    value = Loc(value)
    trace = tau(value)
    return (tau((d0-Loc(ff))*value**2)/2-trace*tau(d0*value)
            +ff*trace**2+tau(value*Dop(value))/4)

def BN(left, right):
    left, right = Loc(left), Loc(right)
    return (tau((d0-Loc(ff))*left*right)
            -tau(left)*tau(d0*right)-tau(right)*tau(d0*left)
            +2*ff*tau(left)*tau(right)+tau(left*Dop(right))/2)

def original_jet_coefficients(gamma, p_count, n_count):
    length = max(p_count, n_count)
    def entry(index):
        return gamma[index] if index < len(gamma) else Loc()
    square = [
        sumloc(entry(i)*entry(j-i) for i in range(j+1))
        for j in range(length)]
    cube = [
        sumloc(entry(i)*entry(k)*entry(j-i-k)
               for i in range(j+1) for k in range(j-i+1))
        for j in range(p_count)]
    traces = [tau(entry(j)) for j in range(length)]
    dtraces = [tau(d0*entry(j)) for j in range(length)]
    high, low = [], []
    for j in range(p_count):
        high.append(
            tau(cube[j])/2
            -3*sumbr(traces[i]*tau(square[j-i]) for i in range(j+1))/2
            +sumbr(traces[i]*traces[k]*traces[j-i-k]
                   for i in range(j+1) for k in range(j-i+1)))
    for j in range(n_count):
        low.append(
            tau((d0-Loc(ff))*square[j])/2
            -sumbr(traces[i]*dtraces[j-i] for i in range(j+1))
            +ff*sumbr(traces[i]*traces[j-i] for i in range(j+1))
            +sumbr(tau(entry(i)*Dop(entry(j-i))) for i in range(j+1))/4)
    return high, low

PA, NA = original_jet_coefficients([T0, T1, T2], 5, 4)
PB, PC, NB, NC = Pform(TB), Pform(TC), Nform(TB), Nform(TC)
RAW18 = PA[:3]+[PB, PC]+NA[:3]+[NB, NC]+list(Eraw.c)+[PA[3], PA[4], NA[3]]
LABELS = [
    "P0", "P1", "P2", "PB", "PC",
    "N0", "N1", "N2", "NB", "NC",
    "E0", "E1", "E2", "EB", "EC",
    "PA3", "PA4", "NA3", "K1", "K2"]
assert len(RAW18) == 18 and len(LABELS) == 20
eqb(PA[3], Pform(T1))
eqb(NA[3], BN(T1, T2))
eqb(NA[2], BN(T0, T2)+Nform(T1))
eqb(PB, 0)
eqb(PC, 0)
eqb(Eraw.c[3], 0)
eqb(Eraw.c[4], 0)

XK = tt*(BB-cc)-(CC-bb)
YK = tt*(BB-cc)+(CC-bb)
DK = bb*BB+cc*CC-bb*cc
CURVATURES = [
    ("A=2", fmpq(961, 36673), fmpq(2491, 2821)),
    ("A=-6", fmpq(52441, 2905), -fmpq(525937, 72625))]
COMPONENTS = []
for component_name, rho, kval in CURVATURES:
    raw = RAW18+[XK**2-rho*zz**2,
                2*tt*(ff-DK)-zz*YK-kval*zz**2]
    numerators, denominators = [], []
    for source_index, value in enumerate(raw):
        value = BRat(value)
        paid_den(value.d, label=component_name+":"+LABELS[source_index])
        eqb(value*BRat(value.d), value.n)
        numerators.append(value.n)
        denominators.append(value.d)
        STAT["actualNumDenReturns"] += 1
    assert len(raw) == len(numerators) == len(denominators) == 20
    STAT["originalRawValuesFormed"] += 20
    COMPONENTS.append({
        "name": component_name, "rho": rho, "k": kval,
        "RAW": raw, "NUM": numerators, "DEN": denominators})
    emit("COMPLETE_TWENTY_TRUE_ORIGINAL_VALUES_AND_ACTUAL_DEN_FORMED",
         component=component_name, fixedSourceOrder=LABELS,
         curvatureConstants={"rho": str(rho), "k": str(kval)},
         trueOriginalAlgebra="epsilon^3 TIMES simple_B TIMES simple_C",
         allTwentyActualPairs=[
             {"index": i, "label": LABELS[i],
              "numerator": bprofile(numerators[i]),
              "denominator": bprofile(denominators[i])}
             for i in range(20)],
         fullMeanAndNOperatorRetained=True,
         noSingleSimpleRootOrCurvatureEmbeddingSelected=True)

assert len(COMPONENTS) == 2
emit("BOTH_WHOLE_CURVATURE_COMPONENTS_ALL_FORTY_ORIGINAL_VALUES_READY",
     componentCount=2, originalValueCount=40, mathematicalCalls=1,
     noFiniteReductionOrMembershipYet=True)


# Two monic model relations, each returned to the same actual NB/NC.
# The reciprocal U substitution never divides the unknown highest P head.
def a_coefficients(pvalue):
    local_ell = ETA-6*pvalue
    a3 = -12*ETA**2*QETA
    a2 = -(12*ETA**2+2*ETA-2)*local_ell+4*ETA*QETA*(2*ETA-1)
    a1 = 4*ETA*local_ell*(2*ETA-1)-(ETA-1)*QETA*(ETA+2*pvalue)
    a0 = -ETA*(ETA-1)*local_ell
    return a0, a1, a2, a3

a0, a1, a2, a3 = a_coefficients(PP)
symbol_a0, symbol_a1, symbol_a2, symbol_a3 = a_coefficients(UU)
F_SYMBOL = (symbol_a0**2-symbol_a0*symbol_a2*UU
            +symbol_a3*symbol_a1*UU**2-symbol_a3**2*UU**3)
assert F_SYMBOL.d == BONE
assert all(exponent[2] == 0 and exponent[1] <= 3
           for exponent in F_SYMBOL.n.to_dict())
A_COEFFICIENTS = []
for degree in range(4):
    data = {}
    for exponent, coefficient in F_SYMBOL.n.to_dict().items():
        if exponent[1] == degree:
            assert exponent[2] == 0
            data[(exponent[0], 0, 0)] = coefficient
    A_COEFFICIENTS.append(BRat(CTX.from_dict(data)))
A0, A1, A2, A3 = A_COEFFICIENTS
eqb(A0, ETA**4*(ETA-1)**2)
MODEL_G = UU**3+(A1/A0)*UU**2+(A2/A0)*UU+A3/A0
a00 = -ETA**2*(ETA-1)
a01 = 6*ETA*(ETA-1)
a20 = -2*ETA*(18*ETA**2-13*ETA+3)
a21 = 6*(12*ETA**2+2*ETA-2)
TETA = (a00*UU**2+(a01-a20)*UU-a21)/a3
MODEL_Q = ZZ**2-TETA*ZZ+UU
paid_den(MODEL_G.d, label="monic G coefficient denominator")
paid_den(MODEL_Q.d, label="monic Q coefficient denominator")
assert scalar_eta_poly(MODEL_G.d) and scalar_eta_poly(MODEL_Q.d)

def ZPOL(value):
    return a3*value**3+a2*value**2+a1*value+a0

ZB_MULTIPLIER = 4*tt*AB*RB/(ALPHA*BETA**2)
ZC_MULTIPLIER = 4*AC*RC/(tt*ALPHA**2*BETA)
ZB = ZB_MULTIPLIER*NB
ZC = ZC_MULTIPLIER*NC
eqb(ZB, ZPOL(BB))
eqb(ZC, ZPOL(CC))
R1 = (ZB-ZC)/(BB-CC)
R0 = ZB-BB*R1
eqb(R1, a3*(SS**2-PP)+a2*SS+a1)
eqb(R0, a0-PP*(a3*SS+a2))
F_VALUE = a0**2-a0*a2*PP+a3*a1*PP**2-a3**2*PP**3
eqb(F_VALUE, a3*PP**2*R1+(a3*SS*PP+a0)*R0)
eqb(MODEL_G, UU**3*F_VALUE/A0)
eqb(TETA-UU*SS, UU**2*R0/a3)
eqb(MODEL_Q, -UU**2*ZZ*R0/a3)

R1_TAGS = [BRat() for _ in LABELS]
R1_TAGS[8] = ZB_MULTIPLIER/(BB-CC)
R1_TAGS[9] = -ZC_MULTIPLIER/(BB-CC)
R0_TAGS = [-BB*value for value in R1_TAGS]
R0_TAGS[8] = R0_TAGS[8]+ZB_MULTIPLIER
G_RAW_TAGS = [
    UU**3*(a3*PP**2*R1_TAGS[i]+(a3*SS*PP+a0)*R0_TAGS[i])/A0
    for i in range(20)]
Q_RAW_TAGS = [-UU**2*ZZ*R0_TAGS[i]/a3 for i in range(20)]
for component in COMPONENTS:
    eqb(sumbr(G_RAW_TAGS[i]*component["RAW"][i] for i in range(20)),
        MODEL_G)
    eqb(sumbr(Q_RAW_TAGS[i]*component["RAW"][i] for i in range(20)),
        MODEL_Q)
    STAT["modelSourceReturns"] += 2

# Turn both relations into literal polynomial NUM identities by one
# actual paid common denominator. This multiplier is kept in the final
# raw certificate and canceled only by the already proved unit sources.
G_NUM_RAT_TAGS = [
    G_RAW_TAGS[i]/BRat(COMPONENTS[0]["DEN"][i]) for i in range(20)]
Q_NUM_RAT_TAGS = [
    Q_RAW_TAGS[i]/BRat(COMPONENTS[0]["DEN"][i]) for i in range(20)]
MODEL_H = BONE
for value in G_NUM_RAT_TAGS+Q_NUM_RAT_TAGS:
    paid_den(value.d, label="actual model-to-NUM denominator")
    common = MODEL_H.gcd(value.d)
    MODEL_H = MODEL_H*bexact(value.d, common)
assert MODEL_H
paid_den(MODEL_H, label="full model relation clearing unit Hmodel")
G_NUM_TAGS = [
    bexact(MODEL_H, value.d)*value.n for value in G_NUM_RAT_TAGS]
Q_NUM_TAGS = [
    bexact(MODEL_H, value.d)*value.n for value in Q_NUM_RAT_TAGS]
MODEL_G_NUM = bexact(MODEL_H, MODEL_G.d)*MODEL_G.n
MODEL_Q_NUM = bexact(MODEL_H, MODEL_Q.d)*MODEL_Q.n
for component in COMPONENTS:
    g_return = sum((G_NUM_TAGS[i]*component["NUM"][i]
                    for i in range(20)), BZERO)
    q_return = sum((Q_NUM_TAGS[i]*component["NUM"][i]
                    for i in range(20)), BZERO)
    assert g_return == MODEL_G_NUM and q_return == MODEL_Q_NUM
    STAT["modelSourceReturns"] += 2

emit("BOTH_MONIC_MODEL_RELATIONS_RETURNED_TO_ALL_TWENTY_REAL_NUM_LABELS",
     G3=br_profile(MODEL_G), Q2=br_profile(MODEL_Q),
     actualA0=br_profile(A0), unknownA3=br_profile(A3),
     Teta=br_profile(TETA), Hmodel=bprofile(MODEL_H),
     modelToNumeratorTags=[
         {"index": i, "label": LABELS[i],
          "Gtag": bprofile(G_NUM_TAGS[i]), "Qtag": bprofile(Q_NUM_TAGS[i])}
         for i in range(20)],
     nonzeroModelLabels=[i for i in range(20)
                         if G_NUM_TAGS[i] or Q_NUM_TAGS[i]],
     entireMonicDegreeThreeAndDegreeTwo=True,
     noUorZorA3orNormInverseInInitialFreeSixAlgebra=True,
     trueOrdinaryRelations=[
         "Hmodel*G3=sum(Gtag_i*NUM_i)",
         "Hmodel*Q2=sum(Qtag_i*NUM_i)"])

BASIS_EXPONENTS = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
BASIS_POLYNOMIALS = [monomial(i, j) for i, j in BASIS_EXPONENTS]

def cp(value):
    value = BRat(value)
    assert scalar_eta_poly(value.d), (
        "a U/Z denominator must be cleared before free-six arithmetic",
        br_profile(value))
    return value

def cp_degree(value, axis):
    value = cp(value)
    return max((int(exponent[axis]) for exponent in value.n.to_dict()),
               default=-1)

def cp_coefficient(value, axis, degree):
    value = cp(value)
    data = {}
    for exponent, coefficient in value.n.to_dict().items():
        if int(exponent[axis]) == degree:
            exponent = list(exponent)
            exponent[axis] = 0
            data[tuple(exponent)] = coefficient
    return cp(BRat(CTX.from_dict(data), value.d))

def cp_coordinates(value):
    value = cp(value)
    assert cp_degree(value, 1) < 3 and cp_degree(value, 2) < 2
    result = []
    for i, j in BASIS_EXPONENTS:
        coefficient = cp_coefficient(cp_coefficient(value, 2, j), 1, i)
        result.append(coefficient_eta(coefficient))
    rebuilt = sumbr(result[k]*BASIS_POLYNOMIALS[k] for k in range(6))
    assert rebuilt == value
    return tuple(result)

def vector_add(left, right):
    return tuple(a+b for a, b in zip(left, right))

def vector_scale(value, scalar):
    scalar = coefficient_eta(scalar)
    return tuple(scalar*a for a in value)

def vector_equal(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right))

def vector_profile(value):
    data = [br_profile(coefficient_eta(entry)) for entry in value]
    digest = hashlib.sha256(
        json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"length": len(data), "coordinateProfiles": data, "sha256": digest}

NORMAL_CACHE = {}
NORMAL_VALUES = []

def normal_form(value):
    """Only monic Z^2 and U^3 divisions; no finite-algebra inverse."""
    value = cp(value)
    cachekey = (str(value.n), str(value.d))
    if cachekey in NORMAL_CACHE:
        return NORMAL_CACHE[cachekey]
    remainder, qcofactor, gcofactor = value, BRat(), BRat()
    while cp_degree(remainder, 2) >= 2:
        tick()
        degree = cp_degree(remainder, 2)
        factor = cp_coefficient(remainder, 2, degree)*monomial(0, degree-2)
        qcofactor = qcofactor+factor
        remainder = remainder-factor*MODEL_Q
        assert cp_degree(remainder, 2) < degree
    while cp_degree(remainder, 1) >= 3:
        tick()
        degree = cp_degree(remainder, 1)
        factor = cp_coefficient(remainder, 1, degree)*monomial(degree-3, 0)
        gcofactor = gcofactor+factor
        remainder = remainder-factor*MODEL_G
        assert cp_degree(remainder, 1) < degree
    assert cp_degree(remainder, 1) < 3 and cp_degree(remainder, 2) < 2
    assert remainder+gcofactor*MODEL_G+qcofactor*MODEL_Q == value
    result = (cp(remainder), cp(gcofactor), cp(qcofactor))
    NORMAL_VALUES.append({"input": value, "remainder": result[0],
                          "Gcofactor": result[1], "Qcofactor": result[2]})
    if len(NORMAL_CACHE) < 2048:
        NORMAL_CACHE[cachekey] = result
    STAT["monicDivisionReturns"] += 1
    return result


# Complete finite ordinary polynomial DAG. Leaves hold full CP values.
DAG_NODES, DAG_RULES = [], []
DAG_VALUES, DAG_LEAF_CACHE, DAG_OPERATION_CACHE = {}, {}, {}

def dag_leaf(value):
    value = cp(value)
    key = (str(value.n), str(value.d))
    if key in DAG_LEAF_CACHE:
        return DAG_LEAF_CACHE[key]
    node_id = len(DAG_NODES)
    DAG_NODES.append({"kind": "full_CP_leaf", "id": node_id,
                      "profile": br_profile(value)})
    DAG_VALUES[node_id] = value
    DAG_LEAF_CACHE[key] = node_id
    return node_id

DZERO, DONE = dag_leaf(0), dag_leaf(1)

def dag_add(left, right):
    if left == DZERO:
        return right
    if right == DZERO:
        return left
    key = ("add", left, right)
    if key in DAG_OPERATION_CACHE:
        return DAG_OPERATION_CACHE[key]
    node_id = len(DAG_NODES)
    DAG_NODES.append({"kind": "add", "id": node_id,
                      "left": left, "right": right})
    DAG_OPERATION_CACHE[key] = node_id
    return node_id

def dag_mul(left, right):
    if left == DZERO or right == DZERO:
        return DZERO
    if left == DONE:
        return right
    if right == DONE:
        return left
    key = ("multiply", left, right)
    if key in DAG_OPERATION_CACHE:
        return DAG_OPERATION_CACHE[key]
    node_id = len(DAG_NODES)
    DAG_NODES.append({"kind": "multiply", "id": node_id,
                      "left": left, "right": right})
    DAG_OPERATION_CACHE[key] = node_id
    return node_id

def dag_neg(value):
    return dag_mul(dag_leaf(-1), value)

def dag_sub(left, right):
    return dag_add(left, dag_neg(right))

def dag_sum(values):
    out = DZERO
    for value in values:
        out = dag_add(out, value)
    return out

def dag_scale(value, scalar):
    return dag_mul(dag_leaf(scalar), value)

def dag_power(value, power):
    assert isinstance(power, int) and power >= 0
    out, base = DONE, value
    while power:
        tick()
        if power & 1:
            out = dag_mul(out, base)
        power //= 2
        if power:
            base = dag_mul(base, base)
    return out

def record_rule(kind, **values):
    rule = {"kind": kind, "index": len(DAG_RULES)}
    rule.update(values)
    DAG_RULES.append(rule)
    return rule["index"]

SUPPORT_NODE = DONE
for unit_name, unit_factor, _ in PAID_FACTORS:
    SUPPORT_NODE = dag_mul(SUPPORT_NODE, dag_leaf(unit_factor))
SUPPORT_SIX_NODE = dag_power(SUPPORT_NODE, 6)

# The two displayed symbolic products are not generic target membership.
record_rule("fixed_literal_support_expression_only",
            support=SUPPORT_NODE, target=SUPPORT_SIX_NODE, exponent=6,
            factors=[{"name": name, "leaf": dag_leaf(value)}
                     for name, value, _ in PAID_FACTORS],
            noGenericEtaMembership=True)
# Each clearing leaf holds the FULL CP value. This exact structural
# denominator return does not inspect a profile in place of a polynomial.
CLEARED_DAG_CACHE = {}
CLEARED_DAG_VALUES = []

def eta_lcm(left, right):
    left, right = bpoly(left), bpoly(right)
    assert left and right and scalar_eta_poly(left) and scalar_eta_poly(right)
    common = left.gcd(right)
    out = left*bexact(right, common)
    assert not divmod(out, left)[1] and not divmod(out, right)[1]
    return out

def clear_dag_eta(node_id):
    if node_id in CLEARED_DAG_CACHE:
        return CLEARED_DAG_CACHE[node_id]
    node = DAG_NODES[node_id]
    if node["kind"] == "full_CP_leaf":
        value = DAG_VALUES[node_id]
        assert scalar_eta_poly(value.d)
        numerator_id = dag_leaf(value.n)
        denominator = value.d
        detail = {"type": "leaf", "fullValue": value}
    elif node["kind"] == "add":
        left_num, left_den = clear_dag_eta(node["left"])
        right_num, right_den = clear_dag_eta(node["right"])
        denominator = eta_lcm(left_den, right_den)
        left_scale = bexact(denominator, left_den)
        right_scale = bexact(denominator, right_den)
        numerator_id = dag_add(dag_scale(left_num, left_scale),
                               dag_scale(right_num, right_scale))
        detail = {"type": "add", "leftScale": left_scale,
                  "rightScale": right_scale, "leftDen": left_den,
                  "rightDen": right_den}
    elif node["kind"] == "multiply":
        left_num, left_den = clear_dag_eta(node["left"])
        right_num, right_den = clear_dag_eta(node["right"])
        denominator = left_den*right_den
        assert scalar_eta_poly(denominator) and denominator
        numerator_id = dag_mul(left_num, right_num)
        detail = {"type": "multiply", "leftDen": left_den, "rightDen": right_den}
    else:
        raise AssertionError(("unknown ordinary polynomial DAG node", node["kind"]))
    result = (numerator_id, denominator)
    CLEARED_DAG_CACHE[node_id] = result
    CLEARED_DAG_VALUES.append({
        "inputNode": node_id, "polynomialNumeratorNode": numerator_id,
        "actualEtaDenominator": denominator, "detail": detail})
    record_rule("actual_eta_denominator_clear",
                inputNode=node_id, polynomialNumeratorNode=numerator_id,
                denominator=dag_leaf(denominator), clearingIndex=len(CLEARED_DAG_VALUES)-1)
    STAT["actualEtaDenominatorReturns"] += 1
    return result

def strip_only_paid_eta(value):
    value = bpoly(value)
    assert value and scalar_eta_poly(value)
    fixed_paid = EV*(EV-1)*(2-3*EV)
    remaining, paid_product, steps = value, BONE, []
    while int(remaining.total_degree()) > 0:
        common = remaining.gcd(fixed_paid)
        if int(common.total_degree()) == 0:
            break
        next_remaining = bexact(remaining, common)
        assert common*next_remaining == remaining
        steps.append({"before": remaining, "common": common, "after": next_remaining})
        paid_product = paid_product*common
        remaining = next_remaining
    assert paid_product*remaining == value
    return remaining, paid_product, steps

def dag_fingerprint():
    manifest = {"nodes": DAG_NODES, "rules": DAG_RULES}
    raw = json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()
    return {"nodes": len(DAG_NODES), "fullPolynomialLeaves": len(DAG_VALUES),
            "rules": len(DAG_RULES),
            "sha256": hashlib.sha256(raw).hexdigest()}

RECOVERY_RULES = [
    {
        "name": "exact_conditional_p_source",
        "sourceBlob": "95964c60f4ba3a652e1b24ac677a140cf825f606",
        "identity": "p=[P2-(d2-3*m0/kappa)*P1/nu]/(3*kappa*V1)",
        "scope": "entire original u=v=0 graph, old nu/V1/kappa units"
    },
    {
        "name": "same_original_K_unit_scale_transport",
        "sourceBlob": "d053e3ab10650c11030987ac93d1ff96d0d0b165",
        "lambda0": "ell/w",
        "trace": "tau_new=tau_old o phi^-1; kappa_new=kappa/lambda0^2",
        "kernel": "G_new=ell^-1*S0*G_old*S0",
        "operator": "D_new=ell^-1*S0*D_old*S0^-1",
        "highAndLow": "P_Aj_new=(lambda0^j/ell^3)*P_Aj_old; N_Aj_new=(lambda0^j/ell^3)*N_Aj_old",
        "mean": "E_Aj_new=lambda0^j/ell^2 times original mean coordinate",
        "simpleNodes": "P/N times ell^-3; mean times ell^-2",
        "noSquareRootOrNewPhysicalCurve": True
    },
    {
        "name": "true_high_physical_jet_errors",
        "sourceBlob": "99f5308b1d1e53076b47d1c593aa6dcdd83b1d61",
        "PA3": "3P3(T0,T0,T3)+6P3(T0,T1,T2)",
        "PA4": "3P3(T0,T0,T4)+6P3(T0,T1,T3)+3P3(T0,T2,T2)",
        "NA3": "BN(T0,T3)",
        "additional": "actual T1,T2,D,d,F minus simultaneous sigma(p=u=v=0) evaluation"
    },
    {
        "name": "complete_five_node_inverse",
        "sourceBlob": "93611be4b7c2a3b930cf295ef3bc682d52a3e3ec",
        "matrixRows": [
            ["-3B", "0", "1-3B", "0", "0"],
            ["-3Ct^2", "1-3C", "0", "0", "0"],
            ["-t", "0", "0", "2", "0"],
            ["1", "0", "1-2C", "4B", "-2"],
            ["t^2", "1-2B", "0", "4C", "-2t"]],
        "determinant": "-4*t*Theta",
        "starDefinitionAtSameT": "nodeStar(t)=-M(t)^-1*h(B,C), h=(2B^3,2C^3,L0,-2B^2,-2C^2)",
        "ordinaryResidualAtSameT": "M(t)*(node-nodeStar(t))=(2PB,2PC,D0,EB,EC)^T",
        "laterTSubstitution": "M(t)*(node-nodeStar(tStar))=F+(M(tStar)-M(t))*nodeStar(tStar)",
        "constantColumnDifference": "h(B,C) is independent of t, so h(tStar)-h(t)=0",
        "finiteMatrixDifferenceRule": "each entry of M(tStar)-M(t) is an explicit multiple of tStar-t",
        "D0Source": "bc*D0=bPB+cPC+(bB*EB+cC*EC)/2-2(bNB+cNC)+Lambda*N-Lambda*y*E"
    },
    {
        "name": "eta_recovery_and_two_monic_source_relations",
        "sourceBlob": "bf0e338bf1efd658cc44b98dc326f85ccc41df18",
        "tResidual": "t-tStar=Lcal/(alpha*RB)",
        "fResidual": "f-(Lambda*t-L0)/2=D0/2",
        "UandZ": "U=1/(B*C), Z=1/B are actual coordinate definitions only",
        "ordinaryModelReturns": "full Hmodel*G3 and Hmodel*Q2 are actually returned in this run"
    },
    {
        "name": "finite_polynomial_and_rational_telescoping",
        "polynomialRule": "X^j-Y^j=(X-Y)*sum_{i=0}^{j-1}X^(j-1-i)Y^i",
        "multivariableRule": "replace coordinates in the written fixed order one at a time",
        "rationalRule": "A/d-Astar/dstar=(dstar*(A-Astar)-Astar*(d-dstar))/(d*dstar)",
        "application": "apply to every complete polynomial leaf and every finite DAG product; clear actual old unit denominators",
        "noReducedPointArgument": True
    },
    {
        "name": "paid_unit_division_and_product_cancellation",
        "divisionRule": "if unit f=g*q, then 1=g*(q*vf)+ef from 1=f*vf+ef",
        "productRule": "1-product(gj*vj)=sum_j(1-gj*vj)*product_{i<j}(gi*vi)",
        "actualData": "all common factors, support quotients and next denominators are retained by paid_den",
        "use": "cancel only Hmodel, S and the three predeclared paid eta factors in the conditional original ideal"
    },
    {
        "name": "both_original_fixed_K_components",
        "sourceBlob": "e85c16d55f074c1fcd04f81d8c80d75be76385d2",
        "componentOrder": ["A=2", "A=-6"],
        "constants": [
            ["961/36673", "2491/2821"],
            ["52441/2905", "-525937/72625"]],
        "noSimpleRootChoice": True,
        "ordinaryCRT": "whole distinct curvature factors A-2 and A+6; their difference is 8",
        "scope": "both components must return before their necessary pure-eta covers can be multiplied"
    }
]

# New Norm input: only the common actual N2 numerator, six whole columns.
N2_NUM = COMPONENTS[0]["NUM"][7]
N2_DEN = COMPONENTS[0]["DEN"][7]
assert COMPONENTS[1]["NUM"][7] == N2_NUM
assert COMPONENTS[1]["DEN"][7] == N2_DEN
NORM_COLUMNS, NORM_COLUMN_RECORDS = [], []
for basis_index, basis_poly in enumerate(BASIS_POLYNOMIALS):
    value = cp(N2_NUM*basis_poly)
    reduced, gcofactor, qcofactor = normal_form(value)
    coords = cp_coordinates(reduced)
    NORM_COLUMNS.append(coords)
    NORM_COLUMN_RECORDS.append({
        "basis": basis_index, "input": value, "normal": reduced,
        "G": gcofactor, "Q": qcofactor, "coordinates": coords})
    STAT["normMatrixColumns"] += 1
NORM_MATRIX = tuple(tuple(NORM_COLUMNS[j][i] for j in range(6))
                    for i in range(6))
emit("COMMON_N2_WHOLE_SIX_MULTIPLICATION_MATRIX_FORMED",
     numerator=bprofile(N2_NUM), actualDenominator=bprofile(N2_DEN),
     columns=[vector_profile(col) for col in NORM_COLUMNS],
     sourceIndex=7, sourceLabel="N2", sixBasisColumns=6,
     noGenericEtaS6Solve=True)

# Cached finite Laplace formula, not division by a determinant or pivot.
NORM_MINOR_VALUES = {}
NORM_MINOR_RECORDS = []

def norm_minor(rows, columns):
    tick()
    rows, columns = tuple(rows), tuple(columns)
    assert len(rows) == len(columns)
    key = (rows, columns)
    if key in NORM_MINOR_VALUES:
        return NORM_MINOR_VALUES[key]
    if not rows:
        value, summands = BRat(1), []
    else:
        value, summands = BRat(), []
        for position, column in enumerate(columns):
            subcolumns = columns[:position]+columns[position+1:]
            child = norm_minor(rows[1:], subcolumns)
            term = NORM_MATRIX[rows[0]][column]*child
            if position & 1:
                term = -term
            value = value+term
            summands.append((column, rows[1:], subcolumns, term))
    value = coefficient_eta(value)
    NORM_MINOR_VALUES[key] = value
    NORM_MINOR_RECORDS.append({
        "rows": rows, "columns": columns, "value": value,
        "actualLaplaceSummands": summands})
    STAT["normMinorReturns"] += 1
    return value

NORM_DETERMINANT = norm_minor(tuple(range(6)), tuple(range(6)))
NORM_ADJ_E0 = []
for column in range(6):
    minor = norm_minor(tuple(range(1, 6)),
                       tuple(j for j in range(6) if j != column))
    NORM_ADJ_E0.append(-minor if column & 1 else minor)
assert NORM_DETERMINANT, "fixed actual N2 determinant is zero; no alternate input"
for row in range(6):
    value = sumbr(NORM_MATRIX[row][j]*NORM_ADJ_E0[j] for j in range(6))
    expected = NORM_DETERMINANT if row == 0 else BRat()
    assert value == expected
    STAT["normAdjugateRows"] += 1

NORM_ADJ_POLY = sumbr(NORM_ADJ_E0[j]*BASIS_POLYNOMIALS[j] for j in range(6))
NORM_G = sumbr(NORM_ADJ_E0[j]*NORM_COLUMN_RECORDS[j]["G"] for j in range(6))
NORM_Q = sumbr(NORM_ADJ_E0[j]*NORM_COLUMN_RECORDS[j]["Q"] for j in range(6))
assert (N2_NUM*NORM_ADJ_POLY-NORM_G*MODEL_G-NORM_Q*MODEL_Q
        == NORM_DETERMINANT)
NORM_NUM_TAGS = [
    (MODEL_H*NORM_ADJ_POLY if i == 7 else BRat())
    -NORM_G*G_NUM_TAGS[i]-NORM_Q*Q_NUM_TAGS[i]
    for i in range(20)]
assert sumbr(NORM_NUM_TAGS[i]*COMPONENTS[0]["NUM"][i]
             for i in range(20)) == MODEL_H*NORM_DETERMINANT
NORM_RAW_TAGS = [
    NORM_NUM_TAGS[i]*COMPONENTS[0]["DEN"][i] for i in range(20)]
assert sumbr(NORM_RAW_TAGS[i]*COMPONENTS[0]["RAW"][i]
             for i in range(20)) == MODEL_H*NORM_DETERMINANT
for i in range(20):
    assert BRat(COMPONENTS[0]["NUM"][i]) == COMPONENTS[0]["DEN"][i]*COMPONENTS[0]["RAW"][i]
    if i not in (7, 8, 9):
        assert not NORM_RAW_TAGS[i]
    STAT["normOrdinaryRawReturns"] += 1

PURE_ETA_PAID_RECORDS = []

def paid_pure_eta(value, label):
    value = bpoly(value)
    assert value and scalar_eta_poly(value)
    remaining, product, steps = strip_only_paid_eta(value)
    assert int(remaining.total_degree()) == 0 and remaining
    assert product*remaining == value
    record = {"label": label, "value": value, "paidProduct": product,
              "constant": remaining, "actualExactSteps": steps}
    PURE_ETA_PAID_RECORDS.append(record)
    return record

for i, value in enumerate(NORM_ADJ_E0+[NORM_DETERMINANT]):
    paid_pure_eta(value.d, "actual Norm/adj coefficient denominator:"+str(i))
NORM_CLEAR = BONE
for i, value in enumerate(NORM_RAW_TAGS):
    paid_pure_eta(value.d, "actual Norm RAW tag denominator:"+str(i))
    NORM_CLEAR = eta_lcm(NORM_CLEAR, value.d)
NORM_POLY_TAGS = [
    bexact(NORM_CLEAR, value.d)*value.n*NORM_DETERMINANT.d
    for value in NORM_RAW_TAGS]
assert sumbr(NORM_POLY_TAGS[i]*COMPONENTS[0]["RAW"][i]
             for i in range(20)) == NORM_CLEAR*MODEL_H*NORM_DETERMINANT.n

NORM_REMAINING, NORM_PAID, NORM_REMOVALS = strip_only_paid_eta(NORM_DETERMINANT.n)
assert NORM_REMAINING
NORM_LEAD = NORM_REMAINING.coefficient(0)
FETA_B = NORM_REMAINING/NORM_LEAD
assert scalar_eta_poly(FETA_B)
assert NORM_PAID*NORM_LEAD*FETA_B == NORM_DETERMINANT.n
NORM_UNIT = NORM_CLEAR*MODEL_H*NORM_PAID*NORM_LEAD
paid_den(NORM_UNIT, label="actual ordinary Norm necessary-cover unit")
assert sumbr(NORM_POLY_TAGS[i]*COMPONENTS[0]["RAW"][i]
             for i in range(20)) == NORM_UNIT*FETA_B
NORM_TAG_NODES = [dag_leaf(value) for value in NORM_POLY_TAGS]
NORM_UNIT_NODE = dag_leaf(NORM_UNIT)
NORM_RETURN_RULE = record_rule(
    "new_common_N2_norm_adjugate_complete_original_return",
    actualNumerator=dag_leaf(N2_NUM), actualDenominator=dag_leaf(N2_DEN),
    adjugateColumn=[dag_leaf(value) for value in NORM_ADJ_E0],
    determinant=dag_leaf(NORM_DETERMINANT),
    adjugatePolynomial=dag_leaf(NORM_ADJ_POLY),
    Gcofactor=dag_leaf(NORM_G), Qcofactor=dag_leaf(NORM_Q),
    Hmodel=dag_leaf(MODEL_H), actualEtaClearing=dag_leaf(NORM_CLEAR),
    allTwentyOriginalTags=NORM_TAG_NODES,
    targetUnit=NORM_UNIT_NODE, necessaryCover=dag_leaf(FETA_B),
    identity="sum O_i RAW_i = U_norm * F_eta",
    expandedNormBaseActuallyReturned=True, normNeverInverted=True)
STAT["normNecessaryCoverReturns"] += 1
emit("NEW_COMMON_N2_NORM_ADJ_ALL_MODEL_DEN_RAW_ORDINARY_COVER_RETURNED",
     determinant=br_profile(NORM_DETERMINANT),
     adjugateColumn=[br_profile(value) for value in NORM_ADJ_E0],
     finiteLaplaceMinorCount=len(NORM_MINOR_RECORDS),
     exactSixAdjugateRows=STAT["normAdjugateRows"],
     actualEtaClear=bprofile(NORM_CLEAR), actualPaidNormFactors=bprofile(NORM_PAID),
     completeNecessaryNormPolynomial=bprofile(FETA_B),
     actualNormUnit=bprofile(NORM_UNIT), ordinaryRule=NORM_RETURN_RULE,
     allTwentyRawTagProfiles=[bprofile(value) for value in NORM_POLY_TAGS],
     noKnownC11CoefficientOrProfileUsed=True,
     noOldGenericTargetOrOldEntryInvoked=True)

def upoly(value):
    return value if isinstance(value, fmpq_poly) else fmpq_poly(value if isinstance(value, (list, tuple)) else [value])

UO, UZ = upoly(1), upoly(0)

def eta_to_u(value):
    value = bpoly(value)
    assert scalar_eta_poly(value)
    data = value.to_dict()
    degree = max((int(e[0]) for e in data), default=-1)
    out = upoly([data.get((j, 0, 0), fmpq(0)) for j in range(degree+1)])
    return out

def u_to_eta(value):
    value = upoly(value)
    return CTX.from_dict({
        (j, 0, 0): value[j] for j in range(int(value.degree())+1) if value[j]})

def u_profile(value):
    value = upoly(value)
    data = [[j, str(value[j])] for j in range(int(value.degree())+1) if value[j]]
    payload = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": int(value.degree()), "terms": len(data),
            "sha256": hashlib.sha256(payload).hexdigest()}

def u_exact(left, right):
    tick()
    left, right = upoly(left), upoly(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert not remainder and quotient*right == left
    return quotient

FETA = eta_to_u(FETA_B)
assert FETA and FETA[int(FETA.degree())] == 1
FACTOR_CONTENT, factor_pairs = FETA.factor(monic=True)
FACTORS = [(upoly(factor), int(multiplicity)) for factor, multiplicity in factor_pairs]
FACTORS.sort(key=lambda pair: (
    int(pair[0].degree()),
    json.dumps([str(pair[0][j]) for j in range(int(pair[0].degree())+1)],
               separators=(",", ":"))))
factor_product = upoly(FACTOR_CONTENT)
for factor, multiplicity in FACTORS:
    assert int(factor.degree()) > 0 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_product = factor_product*factor**multiplicity
assert factor_product == FETA
STAT["wholeQQFactorProducts"] += 1
exact_coefficient_table = {
    "completeNecessaryNormPolynomial": [str(FETA[j]) for j in range(int(FETA.degree())+1)],
    "factorContent": str(FACTOR_CONTENT),
    "allFactors": [
        {"index": index, "multiplicity": multiplicity,
         "coefficientsAscending": [str(factor[j]) for j in range(int(factor.degree())+1)]}
        for index, (factor, multiplicity) in enumerate(FACTORS)]}
coefficient_payload = json.dumps(exact_coefficient_table, separators=(",", ":")).encode()
COEFFICIENT_EXPORT = (
    {"completeTableExported": True, "payloadBytes": len(coefficient_payload),
     "table": exact_coefficient_table}
    if len(coefficient_payload) <= 16384 else
    {"completeTableExported": False, "requiredPayloadBytes": len(coefficient_payload),
     "fixedPayloadLimitBytes": 16384,
     "reason": "complete exact table exceeds fixed bound; no coefficient subset guessed"})
emit("ENTIRE_NORM_QQ_FACTORIZATION_ALL_FACTORS_ORIGINAL_MULTIPLICITIES_RETURNED",
     completeNormCover=u_profile(FETA), content=str(FACTOR_CONTENT),
     factorCount=len(FACTORS),
     factors=[{"index": i, "originalMultiplicity": m, **u_profile(f)}
              for i, (f, m) in enumerate(FACTORS)],
     coefficientExport=COEFFICIENT_EXPORT, completeProductReturned=True,
     noPrescribedDegreeOrEqualityWithOldC11=True,
     noSelectedFactorEmbeddingOrSupportZeroDeletion=True)

# Exact whole constant fields. No embedding or root is selected.
FIELD_MODULUS = None
FIELD_PHI_B = None
FIELD_INDEX = None
FIELD_INV_CACHE = {}
FIELD_INV_RECORDS = []
FIELD_NORMAL_CACHE = {}
FIELD_NORMAL_VALUES = []
FIELD_CP_RETURNS = []

def field_reduce(value):
    value = upoly(value)
    assert FIELD_MODULUS is not None
    return divmod(value, FIELD_MODULUS)[1]

def field_inverse(value):
    tick()
    value = field_reduce(value)
    assert value, "zero coefficient in the entire irreducible constant field"
    key = str(value)
    if key in FIELD_INV_CACHE:
        return FIELD_INV_CACHE[key]
    r0, r1 = FIELD_MODULUS, value
    s0, s1, t0, t1 = UZ, UO, UO, UZ
    steps = []
    while r1:
        tick()
        quotient, remainder = divmod(r0, r1)
        assert quotient*r1+remainder == r0
        steps.append({"r0": r0, "r1": r1, "q": quotient, "r": remainder,
                      "s0": s0, "s1": s1, "t0": t0, "t1": t1})
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
        t0, t1 = t1, t0-quotient*t1
        STAT["fieldDivisions"] += 1
    assert int(r0.degree()) == 0 and r0[0]
    assert s0*value+t0*FIELD_MODULUS == r0
    inverse = field_reduce(s0/r0[0])
    modulus_cofactor = -u_exact(value*inverse-UO, FIELD_MODULUS)
    assert value*inverse+FIELD_MODULUS*modulus_cofactor == UO
    FIELD_INV_RECORDS.append({
        "fieldIndex": FIELD_INDEX, "value": value, "inverse": inverse,
        "modulusCofactor": modulus_cofactor, "allEuclideanSteps": steps})
    FIELD_INV_CACHE[key] = inverse
    STAT["fieldInverses"] += 1
    return inverse

class CF:
    def __init__(self, value=0):
        self.p = value.p if isinstance(value, CF) else field_reduce(value)

    def __bool__(self):
        return bool(self.p)

    def __neg__(self):
        return CF(-self.p)

    def __add__(self, other):
        return CF(self.p+CF(other).p)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-CF(other))

    def __rsub__(self, other):
        return CF(other)+(-self)

    def __mul__(self, other):
        return CF(self.p*CF(other).p)

    __rmul__ = __mul__

    def __truediv__(self, other):
        return CF(self.p*field_inverse(CF(other).p))

    def __rtruediv__(self, other):
        return CF(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, value = CF(1), self
        while power:
            if power & 1:
                result = result*value
            power //= 2
            if power:
                value = value*value
        return result

    def __eq__(self, other):
        return self.p == CF(other).p

class FP:
    """K_phi[U,Z], before the monic model reduction."""
    def __init__(self, value=0):
        if isinstance(value, FP):
            self.d = dict(value.d)
        elif isinstance(value, dict):
            self.d = {}
            for exponent, coefficient in value.items():
                assert len(exponent) == 2 and min(exponent) >= 0
                coefficient = CF(coefficient)
                if coefficient:
                    self.d[tuple(exponent)] = coefficient
        else:
            coefficient = CF(value)
            self.d = {(0, 0): coefficient} if coefficient else {}

    def __bool__(self):
        return bool(self.d)

    def __neg__(self):
        return FP({e: -c for e, c in self.d.items()})

    def __add__(self, other):
        other = FP(other)
        result = dict(self.d)
        for exponent, coefficient in other.d.items():
            result[exponent] = result.get(exponent, CF())+coefficient
        return FP(result)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-FP(other))

    def __rsub__(self, other):
        return FP(other)+(-self)

    def __mul__(self, other):
        tick()
        other = FP(other)
        result = {}
        for (i, j), left in self.d.items():
            for (k, l), right in other.d.items():
                exponent = (i+k, j+l)
                result[exponent] = result.get(exponent, CF())+left*right
        return FP(result)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, value = FP(1), self
        while power:
            if power & 1:
                result = result*value
            power //= 2
            if power:
                value = value*value
        return result

    def __eq__(self, other):
        other = FP(other)
        return self.d.keys() == other.d.keys() and all(
            self.d[e] == other.d[e] for e in self.d)

    def degree(self, axis):
        return max((e[axis] for e in self.d), default=-1)

    def coefficient(self, axis, degree):
        result = {}
        for exponent, coefficient in self.d.items():
            if exponent[axis] == degree:
                exponent = list(exponent)
                exponent[axis] = 0
                result[tuple(exponent)] = coefficient
        return FP(result)

def fmonomial(i=0, j=0):
    return FP({(i, j): CF(1)})

def fp_key(value):
    return tuple((i, j, str(c.p))
                 for (i, j), c in sorted(FP(value).d.items()))

def fp_profile(value):
    value = FP(value)
    data = [[i, j, [[k, str(c.p[k])]
                     for k in range(int(c.p.degree())+1) if c.p[k]]]
            for (i, j), c in sorted(value.d.items())]
    payload = json.dumps(data, separators=(",", ":")).encode()
    return {"degreesUZ": [value.degree(0), value.degree(1)],
            "termsUZ": len(data), "sha256": hashlib.sha256(payload).hexdigest()}

def lift_cf(value):
    return cp(u_to_eta(CF(value).p))

def lift_fp(value):
    value = FP(value)
    out = BRat()
    for (i, j), coefficient in value.d.items():
        out = out+lift_cf(coefficient)*monomial(i, j)
    assert out.d == BONE
    return cp(out)

def field_from_cp(value):
    value = cp(value)
    denominator = CF(eta_to_u(value.d))
    assert denominator, "a previously paid eta coefficient denominator vanished"
    inverse = CF(1)/denominator
    groups = {}
    for (eta_degree, i, j), coefficient in value.n.to_dict().items():
        key = (int(i), int(j))
        groups.setdefault(key, {})[(int(eta_degree), 0, 0)] = coefficient
    return FP({
        key: CF(eta_to_u(CTX.from_dict(data)))*inverse
        for key, data in groups.items()})

def phi_exact_cp(value):
    value = cp(value)
    quotient = cp(BRat(bexact(value.n, FIELD_PHI_B), value.d))
    assert quotient*FIELD_PHI_B == value
    return quotient

def field_modulus_return(value, label):
    value = cp(value)
    reduced = field_from_cp(value)
    lifted = lift_fp(reduced)
    cofactor = phi_exact_cp(value-lifted)
    assert value == lifted+cofactor*FIELD_PHI_B
    record = {"fieldIndex": FIELD_INDEX, "label": label,
              "input": value, "fieldValue": reduced, "lifted": lifted,
              "actualPhiCofactor": cofactor}
    FIELD_CP_RETURNS.append(record)
    STAT["fieldInputModulusReturns"] += 1
    return reduced, lifted, cofactor

FMODEL_G, FMODEL_Q = None, None

def field_normal_form(value):
    value = FP(value)
    key = fp_key(value)
    if key in FIELD_NORMAL_CACHE:
        return FIELD_NORMAL_CACHE[key]
    remainder, gcofactor, qcofactor = value, FP(), FP()
    while remainder.degree(1) >= 2:
        tick()
        degree = remainder.degree(1)
        coefficient = remainder.coefficient(1, degree)*fmonomial(0, degree-2)
        qcofactor = qcofactor+coefficient
        remainder = remainder-coefficient*FMODEL_Q
        assert remainder.degree(1) < degree
    while remainder.degree(0) >= 3:
        tick()
        degree = remainder.degree(0)
        coefficient = remainder.coefficient(0, degree)*fmonomial(degree-3, 0)
        gcofactor = gcofactor+coefficient
        remainder = remainder-coefficient*FMODEL_G
        assert remainder.degree(0) < degree
    assert remainder.degree(0) < 3 and remainder.degree(1) < 2
    assert remainder+gcofactor*FMODEL_G+qcofactor*FMODEL_Q == value
    result = (remainder, gcofactor, qcofactor)
    FIELD_NORMAL_VALUES.append({
        "fieldIndex": FIELD_INDEX, "input": value, "remainder": remainder,
        "Gcofactor": gcofactor, "Qcofactor": qcofactor})
    if len(FIELD_NORMAL_CACHE) < 4096:
        FIELD_NORMAL_CACHE[key] = result
    STAT["fieldMonicReturns"] += 1
    return result

FIELD_LOCAL_NORMAL_RETURNS = []

def field_normal_cp(value, label):
    value = cp(value)
    reduced_input = field_from_cp(value)
    remainder, gcofactor, qcofactor = field_normal_form(reduced_input)
    normal_lift = lift_fp(remainder)
    g_lift, q_lift = lift_fp(gcofactor), lift_fp(qcofactor)
    phi_cofactor = phi_exact_cp(
        value-normal_lift-g_lift*MODEL_G-q_lift*MODEL_Q)
    assert (normal_lift+g_lift*MODEL_G+q_lift*MODEL_Q
            +phi_cofactor*FIELD_PHI_B == value)
    record = {
        "fieldIndex": FIELD_INDEX, "label": label, "input": value,
        "normalFieldValue": remainder, "normalLift": normal_lift,
        "Gcofactor": g_lift, "Qcofactor": q_lift,
        "phiCofactor": phi_cofactor}
    FIELD_LOCAL_NORMAL_RETURNS.append(record)
    return record

def field_coords(value):
    value = FP(value)
    assert value.degree(0) < 3 and value.degree(1) < 2
    out = tuple(value.d.get(e, CF()) for e in BASIS_EXPONENTS)
    assert sum((FP({e: out[j]}) for j, e in enumerate(BASIS_EXPONENTS)), FP()) == value
    return out

def field_vector_profile(value):
    data = [u_profile(CF(entry).p) for entry in value]
    raw = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    return {"length": len(value), "coordinates": data,
            "sha256": hashlib.sha256(raw).hexdigest()}

# Every certificate has the literal identity
# expr = normalLift + G*g + Q*q + phi*h.
# Full CP leaves and every local expanded equality remain in memory.
FIELD_CERTIFICATES = []
FIELD_SCAN_RECORDS = []
FIELD_BASE_RECORDS = []

def field_certificate(value, label):
    local = field_normal_cp(value, label)
    result = {
        "expr": dag_leaf(local["input"]),
        "normal": local["normalFieldValue"],
        "lift": local["normalLift"],
        "G": dag_leaf(local["Gcofactor"]),
        "Q": dag_leaf(local["Qcofactor"]),
        "phi": dag_leaf(local["phiCofactor"])}
    rule = record_rule(
        "actual_field_local_polynomial_modulus_and_model_return",
        fieldIndex=FIELD_INDEX, label=label, input=result["expr"],
        normal=dag_leaf(result["lift"]), Gcofactor=result["G"],
        Qcofactor=result["Q"], phiCofactor=result["phi"],
        phi=dag_leaf(FIELD_PHI_B), modelG=dag_leaf(MODEL_G),
        modelQ=dag_leaf(MODEL_Q), localExpandedEqualityActuallyReturned=True)
    result["rule"] = rule
    FIELD_CERTIFICATES.append(result)
    return result

def field_certificate_product(left, right, label):
    local = field_normal_cp(left["lift"]*right["lift"], label)
    out = {
        "expr": dag_mul(left["expr"], right["expr"]),
        "normal": local["normalFieldValue"], "lift": local["normalLift"]}
    for name, local_name in (("G", "Gcofactor"), ("Q", "Qcofactor"),
                             ("phi", "phiCofactor")):
        out[name] = dag_sum([
            dag_leaf(local[local_name]),
            dag_mul(left[name], right["expr"]),
            dag_scale(right[name], left["lift"])])
    out["rule"] = record_rule(
        "finite_field_product_with_complete_original_model_and_phi_errors",
        fieldIndex=FIELD_INDEX, label=label,
        leftRule=left["rule"], rightRule=right["rule"],
        product=out["expr"], normal=dag_leaf(out["lift"]),
        localInput=dag_leaf(local["input"]),
        localG=dag_leaf(local["Gcofactor"]),
        localQ=dag_leaf(local["Qcofactor"]),
        localPhi=dag_leaf(local["phiCofactor"]),
        Gcofactor=out["G"], Qcofactor=out["Q"], phiCofactor=out["phi"],
        formula="g_AB=g0+g_A*B+r_A*g_B; identical formulas for Q and phi",
        localExpandedEqualityActuallyReturned=True)
    FIELD_CERTIFICATES.append(out)
    STAT["fieldProductReturns"] += 1
    return out

def field_certificate_power(value, power, label):
    assert isinstance(power, int) and power >= 0
    out = field_certificate(1, label+":one")
    base, index = value, 0
    while power:
        if power & 1:
            out = field_certificate_product(out, base, label+":multiply:"+str(index))
        power //= 2
        if power:
            base = field_certificate_product(base, base, label+":square:"+str(index))
        index += 1
    return out

def sparse_add_scaled(left, right, scalar):
    result = dict(left)
    scalar = CF(scalar)
    for key, value in right.items():
        result[key] = result.get(key, CF())+scalar*value
        if not result[key]:
            del result[key]
    return result

def field_linear_combination(columns, recipe):
    out = [CF() for _ in range(6)]
    for index, scalar in recipe.items():
        for row in range(6):
            out[row] = out[row]+scalar*columns[index][row]
    return tuple(out)

def field_whole_120_scan(columns, target, component_name):
    assert len(columns) == 120 and all(len(column) == 6 for column in columns)
    pivots = {}
    full_records = []
    for index, column in enumerate(columns):
        tick()
        work, recipe = list(column), {index: CF(1)}
        divisions = []
        for row in sorted(pivots):
            factor = work[row]
            if factor:
                previous = tuple(work)
                work = [work[j]-factor*pivots[row]["vector"][j] for j in range(6)]
                recipe = sparse_add_scaled(recipe, pivots[row]["recipe"], -factor)
                divisions.append({"row": row, "factor": factor,
                                  "before": previous, "after": tuple(work)})
        nonzero = [row for row in range(6) if work[row]]
        if nonzero:
            row = nonzero[0]
            inverse = CF(1)/work[row]
            work = [entry*inverse for entry in work]
            recipe = {key: value*inverse for key, value in recipe.items()}
            assert work[row] == CF(1)
            assert field_linear_combination(columns, recipe) == tuple(work)
            pivots[row] = {"column": index, "vector": tuple(work), "recipe": recipe}
        else:
            row, inverse = None, CF(1)
            assert field_linear_combination(columns, recipe) == tuple(CF() for _ in range(6))
        full_records.append({
            "column": index, "divisions": divisions, "newPivotRow": row,
            "actualScaling": inverse, "fullColumnRecipe": recipe,
            "returnedVector": tuple(work)})
        STAT["fieldScans"] += 1
    work, solution = list(target), {}
    target_steps = []
    for row in sorted(pivots):
        factor = work[row]
        if factor:
            previous = tuple(work)
            work = [work[j]-factor*pivots[row]["vector"][j] for j in range(6)]
            solution = sparse_add_scaled(solution, pivots[row]["recipe"], factor)
            target_steps.append({"row": row, "factor": factor,
                                 "before": previous, "after": tuple(work)})
    rebuilt = field_linear_combination(columns, solution)
    assert tuple(rebuilt[j]+work[j] for j in range(6)) == tuple(target)
    member = not any(work)
    result = {
        "fieldIndex": FIELD_INDEX, "component": component_name,
        "rank": len(pivots), "pivotColumns": [pivots[r]["column"] for r in sorted(pivots)],
        "all120ColumnReturns": full_records, "targetSteps": target_steps,
        "member": member, "solution": solution, "residual": tuple(work),
        "literalTargetExponent": 6}
    FIELD_SCAN_RECORDS.append(result)
    return result

def dag_linear_difference(target_id, column_ids, solution):
    return dag_sub(target_id, dag_sum([
        dag_scale(column_ids[index], lift_cf(coefficient))
        for index, coefficient in sorted(solution.items())]))

def return_field_ordinary_base(component, columns, target, scan):
    assert scan["member"] and len(columns) == 120
    solution = scan["solution"]
    coefficient_polynomials = [BRat() for _ in range(20)]
    for column_index, scalar in sorted(solution.items()):
        source_index, basis_index = divmod(column_index, 6)
        coefficient_polynomials[source_index] = (
            coefficient_polynomials[source_index]
            +lift_cf(scalar)*BASIS_POLYNOMIALS[basis_index])
    normal_delta = target["lift"]-sumbr(
        lift_cf(scalar)*columns[index]["lift"]
        for index, scalar in sorted(solution.items()))
    normal_phi = phi_exact_cp(normal_delta)
    assert field_from_cp(normal_delta) == FP()
    gcofactor = dag_linear_difference(
        target["G"], [col["G"] for col in columns], solution)
    qcofactor = dag_linear_difference(
        target["Q"], [col["Q"] for col in columns], solution)
    phi_cofactor = dag_add(
        dag_linear_difference(target["phi"], [col["phi"] for col in columns], solution),
        dag_leaf(normal_phi))
    membership_rule = record_rule(
        "whole_120_column_field_membership_returned_to_literal_S6",
        fieldIndex=FIELD_INDEX, component=component["name"],
        columnRules=[col["rule"] for col in columns], targetRule=target["rule"],
        target=SUPPORT_SIX_NODE, exponent=6,
        actualCoefficientPolynomials=[dag_leaf(value) for value in coefficient_polynomials],
        normalDifference=dag_leaf(normal_delta),
        exactNormalDifferencePhiQuotient=dag_leaf(normal_phi),
        Gcofactor=gcofactor, Qcofactor=qcofactor, phiCofactor=phi_cofactor,
        fieldPhi=dag_leaf(FIELD_PHI_B), fullScanIndex=len(FIELD_SCAN_RECORDS)-1,
        all120ColumnsScanned=True, noAlternateTarget=True)
    numerator_tags, raw_tags = [], []
    for i in range(20):
        tag = dag_sum([
            dag_leaf(MODEL_H*coefficient_polynomials[i]),
            dag_scale(gcofactor, G_NUM_TAGS[i]),
            dag_scale(qcofactor, Q_NUM_TAGS[i])])
        numerator_tags.append(tag)
        raw_tags.append(dag_scale(tag, component["DEN"][i]))
        assert BRat(component["NUM"][i]) == (
            component["RAW"][i]*component["DEN"][i])
    model_phi = dag_scale(phi_cofactor, MODEL_H)
    eta_denominator = BONE
    clearing = []
    for node in raw_tags+[model_phi]:
        numerator_node, denominator = clear_dag_eta(node)
        paid_pure_eta(denominator, "field ordinary base actual tag denominator")
        clearing.append((numerator_node, denominator))
        eta_denominator = eta_lcm(eta_denominator, denominator)
    paid_pure_eta(eta_denominator, "field ordinary base full eta clearing")
    cleared = [
        dag_scale(numerator_node, bexact(eta_denominator, denominator))
        for numerator_node, denominator in clearing]
    polynomial_tags, polynomial_phi = cleared[:20], cleared[20]
    base_unit = eta_denominator*MODEL_H
    paid_den(base_unit, label="entire constant field ordinary base clearing unit")
    base_target = dag_mul(dag_leaf(base_unit), SUPPORT_SIX_NODE)
    raw_return_rule = record_rule(
        "entire_constant_field_full_twenty_actual_DEN_RAW_ordinary_base",
        fieldIndex=FIELD_INDEX, component=component["name"],
        membershipRule=membership_rule, Hmodel=dag_leaf(MODEL_H),
        actualNumTags=numerator_tags, actualDenominators=[
            dag_leaf(value) for value in component["DEN"]],
        actualNumerators=[dag_leaf(value) for value in component["NUM"]],
        actualRawSourceReference=component["name"],
        allTwentyRawTagsBeforeEtaClear=raw_tags,
        actualEtaClearing=dag_leaf(eta_denominator),
        allTwentyPolynomialRawTags=polynomial_tags,
        phiCofactor=polynomial_phi, phi=dag_leaf(FIELD_PHI_B),
        baseUnit=dag_leaf(base_unit), target=base_target,
        supportExponent=6,
        identity="U_phi*S^6=sum A_i RAW_i+B_phi*phi",
        proofMode="all local equalities expanded; complete finite ordinary DAG for literal target",
        noClaimOfGloballyExpandedS6=True)
    result = {
        "fieldIndex": FIELD_INDEX, "component": component["name"],
        "phi": FIELD_PHI_B, "target": base_target, "unit": base_unit,
        "unitNode": dag_leaf(base_unit), "exponent": 6,
        "tags": polynomial_tags, "cofactor": polynomial_phi,
        "ordinaryRule": raw_return_rule, "actualEtaDenominator": eta_denominator}
    FIELD_BASE_RECORDS.append(result)
    STAT["fieldBaseReturns"] += 1
    return result

# Original factor multiplicity and complete-product ordinary composition.
# The accumulating multipliers remain full finite polynomial DAGs.
FIELD_THICK_RECORDS = []
FIELD_ACCUMULATED_RECORDS = []

def thicken_field_base(base, multiplicity):
    assert multiplicity >= 1
    phi_node = dag_leaf(base["phi"])
    beta_phi = dag_mul(base["cofactor"], phi_node)
    geometric = dag_sum([
        dag_mul(dag_power(base["target"], multiplicity-1-j),
                dag_power(beta_phi, j))
        for j in range(multiplicity)])
    tags = [dag_mul(value, geometric) for value in base["tags"]]
    cofactor = dag_power(base["cofactor"], multiplicity)
    target = dag_power(base["target"], multiplicity)
    field_power = FIELD_PHI_B**multiplicity
    unit_node = dag_power(base["unitNode"], multiplicity)
    exponent = 6*multiplicity
    rule = record_rule(
        "complete_original_factor_multiplicity_by_finite_difference_of_powers",
        fieldIndex=FIELD_INDEX, component=base["component"],
        originalMultiplicity=multiplicity, baseRule=base["ordinaryRule"],
        baseTarget=base["target"], betaPhi=beta_phi,
        exactGeometricSum=geometric, allTwentyRawTags=tags,
        phiPower=dag_leaf(field_power), phiPowerCofactor=cofactor,
        target=target, paidUnitNode=unit_node, supportExponent=exponent,
        identity="T^m-(B*phi)^m=(T-B*phi)*sum T^(m-1-j)(B*phi)^j",
        fullNilThicknessRetained=True)
    result = {
        "fieldIndex": FIELD_INDEX, "component": base["component"],
        "tags": tags, "cofactor": cofactor, "target": target,
        "factorPower": field_power, "unitNode": unit_node,
        "exponent": exponent, "ordinaryRule": rule}
    FIELD_THICK_RECORDS.append(result)
    STAT["fieldThickReturns"] += 1
    return result

ACCUMULATORS = []
for component in COMPONENTS:
    ACCUMULATORS.append({
        "name": component["name"], "closed": UO, "open": UO,
        "target": DONE, "tags": [DZERO for _ in range(20)], "cofactor": DONE,
        "unitNode": DONE, "exponent": 0, "closedFields": [], "openFields": [],
        "ordinaryRule": record_rule(
            "empty_closed_product_start", component=component["name"],
            target=DONE, factorProduct=dag_leaf(1),
            allTwentyRawTags=[DZERO for _ in range(20)], factorCofactor=DONE)})

def accumulate_thick_return(acc, thick, factor, multiplicity):
    old_closed = u_to_eta(acc["closed"])
    new_tags = [
        dag_add(dag_mul(thick["target"], acc["tags"][i]),
                dag_mul(dag_mul(acc["cofactor"], dag_leaf(old_closed)),
                        thick["tags"][i]))
        for i in range(20)]
    new_target = dag_mul(acc["target"], thick["target"])
    new_cofactor = dag_mul(acc["cofactor"], thick["cofactor"])
    new_closed = acc["closed"]*factor**multiplicity
    assert u_to_eta(new_closed) == old_closed*thick["factorPower"]
    new_unit_node = dag_mul(acc["unitNode"], thick["unitNode"])
    new_exponent = acc["exponent"]+thick["exponent"]
    rule = record_rule(
        "all_completed_factors_original_multiplicities_full_product_ordinary_glue",
        fieldIndex=FIELD_INDEX, component=acc["name"],
        previousRule=acc["ordinaryRule"], addedThickRule=thick["ordinaryRule"],
        previousClosed=dag_leaf(old_closed),
        addedFactorPower=dag_leaf(thick["factorPower"]),
        completeClosedProduct=dag_leaf(u_to_eta(new_closed)),
        allTwentyRawTags=new_tags, closedProductCofactor=new_cofactor,
        target=new_target, paidUnitNode=new_unit_node, supportExponent=new_exponent,
        identity="new tags=Tnew*oldTags+oldB*oldClosed*newTags; newB=oldB*Bnew",
        noExpandedHighPowerClaim=True)
    acc.update({
        "closed": new_closed, "target": new_target, "tags": new_tags,
        "cofactor": new_cofactor, "unitNode": new_unit_node,
        "exponent": new_exponent, "ordinaryRule": rule})
    acc["closedFields"].append(FIELD_INDEX)
    FIELD_ACCUMULATED_RECORDS.append({
        "component": acc["name"], "fieldIndex": FIELD_INDEX,
        "closed": new_closed, "target": new_target, "tags": list(new_tags),
        "cofactor": new_cofactor, "ordinaryRule": rule})
    STAT["fieldAccumulatedReturns"] += 1

ALL_FIELD_COLUMN_RECORDS = []
FIELD_COMPLETION_SUMMARIES = []

for FIELD_INDEX, (FIELD_MODULUS, multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_PHI_B = u_to_eta(FIELD_MODULUS)
    FIELD_INV_CACHE = {}
    FIELD_NORMAL_CACHE = {}
    assert FIELD_MODULUS.gcd(eta_to_u(EV*(EV-1)*(2-3*EV))) == UO
    modulus_start = len(FIELD_CP_RETURNS)
    local_start = len(FIELD_LOCAL_NORMAL_RETURNS)
    input_returns = []
    for component in COMPONENTS:
        for i in range(20):
            for name in ("NUM", "DEN"):
                value = component[name][i]
                out = field_modulus_return(
                    value, component["name"]+":"+LABELS[i]+":"+name)
                input_returns.append({
                    "component": component["name"], "index": i, "type": name,
                    "fieldValue": out[0], "lifted": out[1], "cofactor": out[2]})
    for name, factor, _ in PAID_FACTORS:
        field_modulus_return(factor, "literal support factor:"+name)
    gmod, _, _ = field_modulus_return(MODEL_G, "whole monic G3")
    qmod, _, _ = field_modulus_return(MODEL_Q, "whole monic Q2")
    field_modulus_return(MODEL_H, "actual Hmodel clearing multiplier")
    FMODEL_G, FMODEL_Q = gmod, qmod
    assert FMODEL_G.degree(0) == 3 and FMODEL_G.degree(1) == 0
    assert FMODEL_G.coefficient(0, 3) == FP(1)
    assert FMODEL_Q.degree(1) == 2 and FMODEL_Q.coefficient(1, 2) == FP(1)
    assert len(FIELD_CP_RETURNS)-modulus_start == 80+len(PAID_FACTORS)+3
    emit("FIELD_ALL_FORTY_NUM_DEN_AND_ALL_SUPPORT_MODEL_MODULUS_COFACTORS_RETURNED",
         fieldIndex=FIELD_INDEX, factor=u_profile(FIELD_MODULUS),
         originalMultiplicity=multiplicity,
         sourcePairCount=40, actualSourceModulusCofactors=80,
         supportModulusCofactors=len(PAID_FACTORS),
         modelAndHModulusCofactors=3,
         wholeFieldDegree=int(FIELD_MODULUS.degree()),
         completeDegreeThreeTimesDegreeTwoAlgebra=True,
         noActualPhysicalDenominatorInvertedInTheFiniteAlgebra=True)

    # Both complete blocks are built before either unique target is tested.
    component_columns = []
    for component in COMPONENTS:
        columns = []
        for source_index in range(20):
            for basis_index, basis_poly in enumerate(BASIS_POLYNOMIALS):
                label = (component["name"]+":"+LABELS[source_index]
                         +":basis:"+str(basis_index))
                certificate = field_certificate(
                    component["NUM"][source_index]*basis_poly, label)
                certificate["coordinates"] = field_coords(certificate["normal"])
                certificate["sourceIndex"] = source_index
                certificate["basisIndex"] = basis_index
                columns.append(certificate)
                STAT["fieldColumns"] += 1
        assert len(columns) == 120
        component_columns.append(columns)
        ALL_FIELD_COLUMN_RECORDS.append({
            "fieldIndex": FIELD_INDEX, "component": component["name"],
            "all120Columns": columns})
    assert len(component_columns) == 2
    emit("FIELD_BOTH_COMPONENTS_ALL_240_ORDINARY_COLUMNS_RETURNED_BEFORE_TARGETS",
         fieldIndex=FIELD_INDEX, factor=u_profile(FIELD_MODULUS),
         originalMultiplicity=multiplicity,
         components=[{"name": COMPONENTS[k]["name"], "columns": 120,
                      "sourceCount": 20, "basisLength": 6,
                      "sourceMajorBasisMinorOrder": True}
                     for k in range(2)],
         completeLocalReturnCount=len(FIELD_LOCAL_NORMAL_RETURNS)-local_start,
         bothBlocksComplete=True, targetHasNotBeenTested=True)

    support_certificate = field_certificate(1, "fixed S product:one")
    for name, factor, _ in PAID_FACTORS:
        factor_certificate = field_certificate(factor, "fixed S factor:"+name)
        support_certificate = field_certificate_product(
            support_certificate, factor_certificate, "fixed S multiply:"+name)
    assert support_certificate["expr"] == SUPPORT_NODE
    target_certificate = field_certificate_power(
        support_certificate, 6, "unique literal S^6")
    assert target_certificate["expr"] == SUPPORT_SIX_NODE
    target_coordinates = field_coords(target_certificate["normal"])

    for component_index, component in enumerate(COMPONENTS):
        columns = component_columns[component_index]
        scan = field_whole_120_scan(
            [col["coordinates"] for col in columns],
            target_coordinates, component["name"])
        emit("FIELD_COMPONENT_COMPLETE_120_SCAN_AND_UNIQUE_S6_TARGET_RETURNED",
             fieldIndex=FIELD_INDEX, component=component["name"],
             factor=u_profile(FIELD_MODULUS), originalMultiplicity=multiplicity,
             columnsScanned=120, rank=scan["rank"],
             pivotColumns=scan["pivotColumns"],
             nonzeroSolutionColumns=sorted(scan["solution"]),
             literalTargetExponent=6, member=scan["member"],
             targetNormalProfile=field_vector_profile(target_coordinates),
             residual=field_vector_profile(scan["residual"]),
             supportMayVanish=True, noAlternatePowerOrTarget=True)
        acc = ACCUMULATORS[component_index]
        if not scan["member"]:
            acc["open"] = acc["open"]*FIELD_MODULUS**multiplicity
            acc["openFields"].append(FIELD_INDEX)
            FIELD_COMPLETION_SUMMARIES.append({
                "fieldIndex": FIELD_INDEX, "component": component["name"],
                "status": "complete_scan_target_nonmember_original_factor_retained",
                "multiplicity": multiplicity, "factor": u_profile(FIELD_MODULUS)})
            continue
        base = return_field_ordinary_base(
            component, columns, target_certificate, scan)
        emit("FIELD_COMPONENT_ALL_TWENTY_ACTUAL_DEN_RAW_ORDINARY_BASE_RETURNED",
             fieldIndex=FIELD_INDEX, component=component["name"],
             factor=u_profile(FIELD_MODULUS), originalMultiplicity=multiplicity,
             ordinaryRule=base["ordinaryRule"], literalTargetExponent=6,
             actualEtaDenominator=bprofile(base["actualEtaDenominator"]),
             actualBaseUnit=bprofile(base["unit"]),
             allTwentyRawTags=base["tags"], phiCofactor=base["cofactor"],
             fullCPLeavesRetained=True,
             returnMode="expanded local equalities plus complete finite ordinary DAG",
             noClaimOfExpandedGlobalS6=True, finitePolynomialDAG=dag_fingerprint())
        thick = thicken_field_base(base, multiplicity)
        accumulate_thick_return(acc, thick, FIELD_MODULUS, multiplicity)
        FIELD_COMPLETION_SUMMARIES.append({
            "fieldIndex": FIELD_INDEX, "component": component["name"],
            "status": "whole_field_base_original_multiplicity_and_accumulated_product_returned",
            "multiplicity": multiplicity, "factor": u_profile(FIELD_MODULUS),
            "baseRule": base["ordinaryRule"],
            "thickRule": thick["ordinaryRule"],
            "accumulatedRule": acc["ordinaryRule"]})
        emit("FIELD_COMPONENT_ORIGINAL_MULTIPLICITY_AND_COMPLETE_PRODUCT_RETURNED",
             fieldIndex=FIELD_INDEX, component=component["name"],
             originalMultiplicity=multiplicity,
             closedProduct=u_profile(acc["closed"]),
             retainedOpenProduct=u_profile(acc["open"]),
             accumulatedSupportExponent=acc["exponent"],
             thickRule=thick["ordinaryRule"],
             completeProductRule=acc["ordinaryRule"],
             completeNilThickness=True, noSquareFreeReplacement=True)

COMPONENT_FINAL_RECORDS = []
for component, acc in zip(COMPONENTS, ACCUMULATORS):
    assert upoly(FACTOR_CONTENT)*acc["closed"]*acc["open"] == FETA
    open_b = u_to_eta(acc["open"])
    multiplier = NORM_UNIT*FACTOR_CONTENT*open_b
    final_tags = [
        dag_add(dag_scale(acc["tags"][i], multiplier),
                dag_mul(acc["cofactor"], NORM_TAG_NODES[i]))
        for i in range(20)]
    final_target = dag_scale(acc["target"], multiplier)
    final_rule = record_rule(
        "new_Norm_cover_combined_with_all_completed_original_factor_powers",
        component=component["name"],
        normRule=NORM_RETURN_RULE, accumulatedRule=acc["ordinaryRule"],
        factorContent=str(FACTOR_CONTENT),
        Feta=dag_leaf(FETA_B), Fclosed=dag_leaf(u_to_eta(acc["closed"])),
        Fopen=dag_leaf(open_b), normUnit=NORM_UNIT_NODE,
        allTwentyOriginalRawTags=final_tags, target=final_target,
        accumulatedSupportExponent=acc["exponent"],
        accumulatedPaidUnitNode=acc["unitNode"],
        identity="U_norm*c_fac*Fopen*Tacc=sum (U_norm*c_fac*Fopen*Li+Bacc*Oi) RAW_i",
        completeProductEqualityActuallyReturned=True,
        noUnknownEtaDenominatorDiscarded=True)
    final_record = {
        "component": component["name"], "closed": acc["closed"], "open": acc["open"],
        "target": final_target, "allTwentyTags": final_tags,
        "ordinaryRule": final_rule, "exponent": acc["exponent"],
        "wholeComponentClosed": int(acc["open"].degree()) == 0}
    COMPONENT_FINAL_RECORDS.append(final_record)
    STAT["componentFinalReturns"] += 1
    emit("COMPONENT_FINAL_NEW_NORM_ALL_FIELDS_ORIGINAL_MULTIPLICITIES_ORDINARY_RETURN",
         component=component["name"], allFieldsScanned=len(FACTORS),
         Fclosed=u_profile(acc["closed"]), Fopen=u_profile(acc["open"]),
         closedFields=acc["closedFields"], retainedOpenFields=acc["openFields"],
         supportExponent=acc["exponent"], ordinaryRule=final_rule,
         allTwentyOriginalTags=final_tags,
         wholeComponentClosed=final_record["wholeComponentClosed"],
         normUnitProfile=bprofile(NORM_UNIT),
         noClaimBeyondReturnedFieldAndMultiplicityRecords=True)

JOINT_OPEN = ACCUMULATORS[0]["open"]*ACCUMULATORS[1]["open"]
all_closed = int(JOINT_OPEN.degree()) == 0
joint_rule = record_rule(
    "both_true_fixed_curvature_components_original_ordinary_CRT_scope",
    componentRules=[row["ordinaryRule"] for row in COMPONENT_FINAL_RECORDS],
    completeJointOpenCover=dag_leaf(u_to_eta(JOINT_OPEN)),
    componentDifference=8,
    publishedRecoveryRules=RECOVERY_RULES,
    ordinaryIdentity="(A-2)-(A+6)=-8; actual (A-2)*(A+6) lies in the original conditional ideal",
    finalConclusion=("ordinary 1 in I+(u,v)" if all_closed
                     else "complete joint Fopen_plus*Fopen_minus necessary in I+(u,v)"),
    proofLayer="published exact recovery, finite differences, unit cancellation and CRT",
    noMachineClaimOfEvaluatingUnnormalizedPhysicalKAtFreeParameters=True)
emit("FINAL_NEW_NORM_ALL_ETA_FIELDS_BOTH_CURVATURES_FULL_ORIGINAL_RETURN",
     result=("ENTIRE_U_V_ZERO_ORIGINAL_311_FACE_ORDINARY_CLOSED" if all_closed
             else "NEW_COMPLETE_NORM_FIBER_JOINT_NECESSARY_ETA_COVER"),
     normCover=u_profile(FETA), fullQQFactorCount=len(FACTORS),
     components=[
         {"name": row["component"], "Fopen": u_profile(row["open"]),
          "supportExponent": row["exponent"],
          "wholeComponentClosed": row["wholeComponentClosed"],
          "ordinaryRule": row["ordinaryRule"]}
         for row in COMPONENT_FINAL_RECORDS],
     jointNecessaryCover=u_profile(JOINT_OPEN),
     finalOriginalRecoveryRule=joint_rule,
     exactNormAndFactorCoefficientExport=COEFFICIENT_EXPORT,
     finitePolynomialDAG=dag_fingerprint(),
     completeRuntimeValueCounts={
         "normMinorRecords": len(NORM_MINOR_RECORDS),
         "wholeFieldInverseBezoutRecords": len(FIELD_INV_RECORDS),
         "actualInputModulusCofactors": len(FIELD_CP_RETURNS),
         "actualLocalExpandedNormalReturns": len(FIELD_LOCAL_NORMAL_RETURNS),
         "fieldCertificates": len(FIELD_CERTIFICATES),
         "full120ScanRecords": len(FIELD_SCAN_RECORDS),
         "ordinaryBases": len(FIELD_BASE_RECORDS),
         "originalMultiplicityReturns": len(FIELD_THICK_RECORDS),
         "completeProductReturns": len(FIELD_ACCUMULATED_RECORDS),
         "actualDAGDenominatorReturns": len(CLEARED_DAG_VALUES),
         "pureEtaPaidDenominatorReturns": len(PURE_ETA_PAID_RECORDS)},
     recoveryProofLayerIsSeparateFromNormalizedMachineReturns=True,
     oldGenericEtaS6TargetWasNeverInvoked=True,
     oneAbsoluteBudgetIncludesAllDefinitionsNormFactorsFieldsAndOutput=True)
signal.setitimer(signal.ITIMER_REAL, 0)
