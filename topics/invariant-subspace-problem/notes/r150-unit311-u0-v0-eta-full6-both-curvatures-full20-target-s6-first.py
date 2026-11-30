#!/usr/bin/env python3
"""NEW FIRST / PREPARATION ONLY: true 3+1+1, entire u=v=0 graph.

One absolute 120-second / 1-GiB invocation, external 135 seconds.
Both whole original curvature components are retained in fixed order:
A=2, then A=-6. All forty raw values and both complete 120-column
blocks are formed before the first target-membership calculation.
Each block has ONE target, the literal same S^6. No alternate exponent,
factorization, embedding, curve point, support, or second run is tried.

The initial algebra is QQ(eta)[U,Z]/(G3(U),Q2(U,Z)), with monic degrees
3 and 2 and the entire basis 1,U,U^2,Z,UZ,U^2Z. U, Z, and their norms
are NEVER inverted there. Source-level fractions are retained as their
actual QQ[eta,U,Z] numerator/denominator pairs before this reduction.

Every original coefficient and model quotient is retained. Complete
polynomial leaves, column transformations, linear solve coefficients,
ordinary model cofactors and the final twenty labels remain in memory.
Only bounded profiles/hashes are printed. Global high-degree products
are exact finite polynomial DAGs; they are not falsely reported expanded.

Only arithmetic class BRat is copied, byte-for-byte, from successful
755084002d7cde8baa12e652c74f4507baec361c lines 110-175. Its surrounding
context is now three-variable QQ[eta,U,Z]. No old entry, old mathematical
input, old source pair, factorization or frozen target is invoked.

Success over QQ(eta) gives a necessary pure-eta polynomial after all
actual denominators are cleared. It does NOT close its unknown fibers
or the entire conditional graph. A failure/nonmember is confined to
this exact fixed target. No import, AST, pilot or execution took place
during preparation. Root alone registers and runs this source.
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

def emit(stage, **values):
    values.update(stage=stage, seconds=time.perf_counter()-START,
                  statistics=dict(STAT))
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START",
     newGoal="BOTH_WHOLE_CURVATURE_COMPONENTS_TRUE_311_UVZERO_FREE6_FULL20_120_FIXED_S6",
     mathematicalInvocation=1, innerSeconds=120,
     addressSpaceBytes=1024**3, outerSeconds=135,
     componentOrder=["A=2", "A=-6"], originalsPerComponent=20,
     columnsPerComponent=120, targetExponentPerComponent=6,
     initialAlgebra="QQ(eta)[U,Z]/(monic G3(U),monic Q2(U,Z))",
     exactBasis=["1", "U", "U^2", "Z", "UZ", "U^2Z"],
     noFiniteAlgebraUnitOrNormInverse=True,
     noOldEntryOrBudgetExternalInputGeneration=True,
     python=sys.version.split()[0], dependency="python-flint",
     coefficientPayloadPrinted=False)

from flint import fmpq, fmpq_mpoly_ctx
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

# Complete values, not just profiles, are retained under every leaf id.
DAG_NODES = []
DAG_VALUES = {}
DAG_LEAF_CACHE = {}
DAG_RULES = []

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
    node_id = len(DAG_NODES)
    DAG_NODES.append({"kind": "add", "id": node_id,
                      "left": left, "right": right})
    return node_id

def dag_neg(value):
    if value == DZERO:
        return DZERO
    return dag_mul(dag_leaf(-1), value)

def dag_sub(left, right):
    return dag_add(left, dag_neg(right))

def dag_mul(left, right):
    if left == DZERO or right == DZERO:
        return DZERO
    if left == DONE:
        return right
    if right == DONE:
        return left
    node_id = len(DAG_NODES)
    DAG_NODES.append({"kind": "multiply", "id": node_id,
                      "left": left, "right": right})
    return node_id

def dag_sum(values):
    result = DZERO
    for value in values:
        result = dag_add(result, value)
    return result

def dag_scale(value, scalar):
    return dag_mul(dag_leaf(scalar), value)

def record_rule(kind, **values):
    rule = {"kind": kind, "index": len(DAG_RULES)}
    rule.update(values)
    DAG_RULES.append(rule)
    return rule["index"]

CERTIFICATES = []

def certificate_leaf(value, label):
    value = cp(value)
    remainder, gcofactor, qcofactor = normal_form(value)
    result = {
        "id": len(CERTIFICATES), "expression": dag_leaf(value),
        "normal": remainder, "G": dag_leaf(gcofactor), "Q": dag_leaf(qcofactor),
        "label": label}
    CERTIFICATES.append(result)
    record_rule("exact_monic_polynomial_division", certificate=result["id"],
                expression=result["expression"], normal=dag_leaf(remainder),
                G=result["G"], Q=result["Q"], label=label)
    return result

def certificate_product(left, right, label):
    """AB = normal + G*(g0+gA*B+rA*gB) + Q*(q0+qA*B+rA*qB)."""
    remainder, local_g, local_q = normal_form(left["normal"]*right["normal"])
    gcofactor = dag_sum([
        dag_leaf(local_g),
        dag_mul(left["G"], right["expression"]),
        dag_scale(right["G"], left["normal"])])
    qcofactor = dag_sum([
        dag_leaf(local_q),
        dag_mul(left["Q"], right["expression"]),
        dag_scale(right["Q"], left["normal"])])
    result = {
        "id": len(CERTIFICATES),
        "expression": dag_mul(left["expression"], right["expression"]),
        "normal": remainder, "G": gcofactor, "Q": qcofactor, "label": label}
    CERTIFICATES.append(result)
    record_rule("complete_product_reduction",
                certificate=result["id"], leftCertificate=left["id"],
                rightCertificate=right["id"],
                localG=dag_leaf(local_g), localQ=dag_leaf(local_q),
                localNormal=dag_leaf(remainder),
                G=gcofactor, Q=qcofactor, label=label)
    STAT["finiteProducts"] += 1
    return result

def certificate_power(base, exponent, label):
    assert isinstance(exponent, int) and exponent >= 0
    result = certificate_leaf(1, label+":one")
    running, remaining = base, exponent
    bit = 0
    while remaining:
        tick()
        if remaining & 1:
            result = certificate_product(result, running, label+":multiply:"+str(bit))
        remaining //= 2
        if remaining:
            running = certificate_product(running, running, label+":square:"+str(bit))
        bit += 1
    return result

BASIS_CERTIFICATES = [
    certificate_leaf(value, "basis:"+str(index))
    for index, value in enumerate(BASIS_POLYNOMIALS)]
NUMERATOR_CERTIFICATE_CACHE = {}

# Form every basis multiple of every actual numerator in both components.
# Their exact complete ordinary model quotients are kept. Even zero rows
# and duplicate shared raw rows keep their separate original labels.
for component in COMPONENTS:
    column_certificates, column_vectors, column_labels = [], [], []
    for source_index in range(20):
        numerator = component["NUM"][source_index]
        cachekey = str(numerator)
        if cachekey not in NUMERATOR_CERTIFICATE_CACHE:
            NUMERATOR_CERTIFICATE_CACHE[cachekey] = certificate_leaf(
                numerator, "actual_NUM:"+LABELS[source_index])
        numerator_certificate = NUMERATOR_CERTIFICATE_CACHE[cachekey]
        assert DAG_VALUES[numerator_certificate["expression"]] == BRat(numerator)
        for basis_index, basis_certificate in enumerate(BASIS_CERTIFICATES):
            column_index = 6*source_index+basis_index
            cert = certificate_product(
                numerator_certificate, basis_certificate,
                component["name"]+":column:"+str(column_index))
            coords = cp_coordinates(cert["normal"])
            column_certificates.append(cert)
            column_vectors.append(coords)
            column_labels.append({
                "column": column_index, "source": source_index,
                "sourceLabel": LABELS[source_index], "basis": basis_index,
                "exponent": list(BASIS_EXPONENTS[basis_index]),
                "certificate": cert["id"]})
            STAT["completeColumnReturns"] += 1
    assert len(column_certificates) == len(column_vectors) == len(column_labels) == 120
    component["COLUMN_CERTIFICATES"] = column_certificates
    component["COLUMNS"] = column_vectors
    component["COLUMN_LABELS"] = column_labels
    emit("ALL_120_ACTUAL_SOURCE_COLUMNS_AND_ORDINARY_MODEL_QUOTIENTS_RETURNED",
         component=component["name"], columns=120, zeroLabelsRetained=True,
         exactColumnOrder="source index 0..19, then basis index 0..5",
         columnLabels=column_labels,
         columnProfileHash=hashlib.sha256(json.dumps(
             [vector_profile(column) for column in column_vectors],
             sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
         noUorZorUnknownNormInverseInInitialFreeSixAlgebra=True)

assert STAT["completeColumnReturns"] == 240
emit("BOTH_COMPLETE_120_COLUMN_BLOCKS_RETURNED_BEFORE_ANY_TARGET",
     completeComponents=2, columnsPerComponent=120, allColumns=240,
     originalSourceCount=40, targetAttemptsSoFar=0)

SUPPORT_CERTIFICATE = certificate_leaf(1, "literal support S initial one")
for index, (name, factor, _) in enumerate(PAID_FACTORS):
    SUPPORT_CERTIFICATE = certificate_product(
        SUPPORT_CERTIFICATE, certificate_leaf(factor, "support factor:"+name),
        "literal support prefix:"+str(index))
TARGET_CERTIFICATE = certificate_power(SUPPORT_CERTIFICATE, 6, "unique literal S^6")
TARGET_VECTOR = cp_coordinates(TARGET_CERTIFICATE["normal"])
emit("UNIQUE_LITERAL_SUPPORT_POWER_SIX_FORMED",
     exponent=6, supportFactorCount=len(PAID_FACTORS),
     supportExpression=SUPPORT_CERTIFICATE["expression"],
     targetExpression=TARGET_CERTIFICATE["expression"],
     targetSixCoordinates=vector_profile(TARGET_VECTOR),
     sameTargetForBothWholeComponents=True,
     noAlternativeExponentOrSupportAttempt=True)

# Fixed full-column Gaussian reduction in the coefficient field QQ(eta).
# These are coefficient-field inversions only; every resulting eta
# denominator is retained and cleared in the final ordinary return.
LINEAR_SOLVES = []

def sparse_add_scaled(left, right, scalar):
    scalar = coefficient_eta(scalar)
    result = dict(left)
    for index, value in right.items():
        result[index] = result.get(index, BRat())+scalar*value
        if not result[index]:
            del result[index]
    return result

def linear_combination(columns, tags):
    result = tuple(BRat() for _ in range(6))
    for index, coefficient in sorted(tags.items()):
        result = vector_add(result, vector_scale(columns[index], coefficient))
    return result

def fixed_whole_column_solve(component):
    columns = component["COLUMNS"]
    pivots, scan_values = {}, []
    for column_index, original in enumerate(columns):
        tick()
        work = tuple(original)
        tags = {column_index: BRat(1)}
        reductions = []
        for pivot_row in sorted(pivots):
            pivot = pivots[pivot_row]
            factor = coefficient_eta(work[pivot_row])
            if factor:
                work = vector_add(work, vector_scale(pivot["vector"], -factor))
                tags = sparse_add_scaled(tags, pivot["tags"], -factor)
                reductions.append((pivot_row, factor))
        assert vector_equal(work, linear_combination(columns, tags))
        new_row = next((j for j, entry in enumerate(work) if entry), None)
        if new_row is not None:
            assert new_row not in pivots
            inverse_head = 1/coefficient_eta(work[new_row])
            normalized = vector_scale(work, inverse_head)
            normalized_tags = {
                index: coefficient*inverse_head for index, coefficient in tags.items()}
            assert normalized[new_row] == BRat(1)
            assert all(not normalized[row] for row in pivots)
            assert vector_equal(normalized, linear_combination(columns, normalized_tags))
            pivots[new_row] = {
                "vector": normalized, "tags": normalized_tags,
                "originalColumn": column_index, "head": work[new_row],
                "inverseHead": inverse_head}
            STAT["pivotBasisReturns"] += 1
        else:
            assert not any(work)
        scan_values.append({
            "column": column_index, "reductions": reductions,
            "remainder": work, "tags": tags, "newPivotRow": new_row})
        STAT["wholeColumnScans"] += 1
    assert len(scan_values) == 120
    work = tuple(TARGET_VECTOR)
    solution = {}
    target_steps = []
    for pivot_row in sorted(pivots):
        pivot = pivots[pivot_row]
        factor = coefficient_eta(work[pivot_row])
        if factor:
            solution = sparse_add_scaled(solution, pivot["tags"], factor)
            work = vector_add(work, vector_scale(pivot["vector"], -factor))
        target_steps.append((pivot_row, factor))
    reconstructed = vector_add(linear_combination(columns, solution), work)
    assert vector_equal(reconstructed, TARGET_VECTOR)
    result = {
        "component": component["name"], "pivots": pivots,
        "scans": scan_values, "targetSteps": target_steps,
        "solution": solution, "residual": work, "member": not any(work)}
    LINEAR_SOLVES.append(result)
    return result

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
        "ordinaryResidual": "M*(node-nodeStar)=(2PB,2PC,D0,EB,EC)^T",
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
RAW_NUM_DEN_CERTIFICATES = []
TERMINAL_CERTIFICATES = []
RESULTS = []

for component in COMPONENTS:
    solve = fixed_whole_column_solve(component)
    emit("FIXED_ALL_120_COLUMNS_SCANNED_AND_SINGLE_SIXTH_POWER_TARGET_DECIDED",
         component=component["name"], wholeColumnsScanned=120,
         coefficientFieldRank=len(solve["pivots"]),
         pivotSourceColumns=[
             {"row": row, "column": pivot["originalColumn"],
              "head": br_profile(pivot["head"])}
             for row, pivot in sorted(solve["pivots"].items())],
         fixedExponent=6, member=solve["member"],
         residual=vector_profile(solve["residual"]),
         nonzeroSolutionColumns=sorted(solve["solution"]),
         noTargetOrAlgorithmChanged=True)

    if not solve["member"]:
        RESULTS.append({
            "component": component["name"],
            "status": "FIXED_S6_NOT_MEMBER_IN_THIS_EXACT_SIX_DIMENSIONAL_NECESSARY_ENVIRONMENT",
            "unresolved": True, "cover": None,
            "linearSolve": solve, "target": TARGET_CERTIFICATE})
        continue

    solution = [coefficient_eta(solve["solution"].get(j, BRat())) for j in range(120)]
    assert vector_equal(
        linear_combination(component["COLUMNS"], solve["solution"]), TARGET_VECTOR)
    source_coefficients = [
        sumbr(solution[6*i+j]*BASIS_POLYNOMIALS[j] for j in range(6))
        for i in range(20)]
    rg = dag_sub(
        TARGET_CERTIFICATE["G"],
        dag_sum(dag_scale(component["COLUMN_CERTIFICATES"][j]["G"], solution[j])
                for j in range(120)))
    rq = dag_sub(
        TARGET_CERTIFICATE["Q"],
        dag_sum(dag_scale(component["COLUMN_CERTIFICATES"][j]["Q"], solution[j])
                for j in range(120)))

    membership_rule = record_rule(
        "full_120_labelled_normal_form_membership",
        component=component["name"],
        allColumnCertificates=[cert["id"] for cert in component["COLUMN_CERTIFICATES"]],
        targetCertificate=TARGET_CERTIFICATE["id"],
        allSolutionCoefficientLeaves=[dag_leaf(value) for value in solution],
        allTwentySourceCoefficientLeaves=[dag_leaf(value) for value in source_coefficients],
        residualZeroLeaf=DZERO, G=rg, Q=rq)
    numerator_tags = [
        dag_sum([
            dag_leaf(BRat(MODEL_H)*source_coefficients[i]),
            dag_mul(rg, dag_leaf(G_NUM_TAGS[i])),
            dag_mul(rq, dag_leaf(Q_NUM_TAGS[i]))])
        for i in range(20)]
    raw_tags = [
        dag_mul(numerator_tags[i], dag_leaf(component["DEN"][i]))
        for i in range(20)]
    for i in range(20):
        # The complete actual scalar RAW identities, including zero labels.
        assert component["RAW"][i]*BRat(component["DEN"][i]) == BRat(component["NUM"][i])
        RAW_NUM_DEN_CERTIFICATES.append({
            "component": component["name"], "index": i,
            "raw": component["RAW"][i], "num": component["NUM"][i],
            "den": component["DEN"][i], "numeratorTag": numerator_tags[i],
            "rawTag": raw_tags[i]})
    model_rule = record_rule(
        "ordinary_model_elimination_and_all_twenty_actual_DEN_RAW_returns",
        component=component["name"], membershipRule=membership_rule,
        target=dag_mul(dag_leaf(MODEL_H), TARGET_CERTIFICATE["expression"]),
        Hmodel=dag_leaf(MODEL_H), G=rg, Q=rq,
        modelGPolynomialTags=[dag_leaf(value) for value in G_NUM_TAGS],
        modelQPolynomialTags=[dag_leaf(value) for value in Q_NUM_TAGS],
        allTwentyNumeratorTags=numerator_tags, allTwentyActualRawTags=raw_tags,
        noTagOmitted=True)

    cleared_tags = [clear_dag_eta(node_id) for node_id in raw_tags]
    actual_eta_denominator = BONE
    for _, denominator in cleared_tags:
        actual_eta_denominator = eta_lcm(actual_eta_denominator, denominator)
    assert actual_eta_denominator and scalar_eta_poly(actual_eta_denominator)
    final_tags = [
        dag_scale(polynomial_id, bexact(actual_eta_denominator, denominator))
        for polynomial_id, denominator in cleared_tags]
    final_target = dag_mul(
        dag_leaf(actual_eta_denominator),
        dag_mul(dag_leaf(MODEL_H), TARGET_CERTIFICATE["expression"]))
    final_rule = record_rule(
        "complete_actual_eta_clearing_to_twenty_original_RAW_labels",
        component=component["name"], previousRule=model_rule,
        actualPureEtaDenominator=dag_leaf(actual_eta_denominator),
        allTwentyPolynomialRawTags=final_tags,
        literalTarget=final_target,
        exactTargetText="D(eta)*Hmodel*S^6",
        globalHighDegreePolynomialExpanded=False,
        completeFiniteOrdinaryPolynomialDAG=True)

    remaining, paid_eta, paid_steps = strip_only_paid_eta(actual_eta_denominator)
    assert actual_eta_denominator == paid_eta*remaining
    STAT["fixedTargetReturns"] += 1
    STAT["ordinaryRawDAGReturns"] += 20
    terminal = {
        "component": component["name"], "sourceCoefficients": source_coefficients,
        "solution": solution, "G": rg, "Q": rq,
        "numeratorTags": numerator_tags, "rawTags": raw_tags,
        "polynomialRawTags": final_tags, "target": final_target,
        "Deta": actual_eta_denominator, "paidEta": paid_eta,
        "necessaryCover": remaining, "etaRemovalSteps": paid_steps,
        "finalRule": final_rule}
    TERMINAL_CERTIFICATES.append(terminal)
    RESULTS.append({
        "component": component["name"], "status": "ORDINARY_NECESSARY_PURE_ETA_COVER",
        "unresolved": False, "cover": remaining, "terminal": terminal})
    emit("ALL_TWENTY_ACTUAL_NUM_DEN_RAW_ORDINARY_DAG_AND_PURE_ETA_COVER_RETURNED",
         component=component["name"], sourceCount=20,
         syntacticallyNonzeroOriginalTagNodes=[
             {"index": i, "label": LABELS[i], "polynomialTagNode": final_tags[i]}
             for i in range(20) if final_tags[i] != DZERO],
         actualPureEtaDenominator=bprofile(actual_eta_denominator),
         actualModelClearingUnit=bprofile(MODEL_H),
         literalCoreTarget="D(eta)*Hmodel*S^6",
         fixedSupportPower=6, paidEtaFactor=bprofile(paid_eta),
         necessaryPureEtaCover=bprofile(remaining),
         pureEtaRemovalOnly=["eta", "eta-1", "2-3eta"],
         unknownEtaFactorsAndAllMultiplicitiesRetained=True,
         paidUnitCancellationIsTheDisplayedFiniteOrdinaryRule=True,
         everyDAGPolynomialLeafRetainedInMemory=True,
         fullOrdinaryDAG=dag_fingerprint(),
         originalScaleAndRecoveryRules=RECOVERY_RULES,
         globalExpandedMultiplierClaim=False)

assert len(RESULTS) == 2
complete = all(result["cover"] is not None for result in RESULTS)
joint_cover = None
if complete:
    joint_cover = RESULTS[0]["cover"]*RESULTS[1]["cover"]
    assert scalar_eta_poly(joint_cover) and joint_cover
    record_rule(
        "whole_two_curvature_components_ordinary_cover_product",
        firstComponent=RESULTS[0]["component"], secondComponent=RESULTS[1]["component"],
        firstCover=dag_leaf(RESULTS[0]["cover"]),
        secondCover=dag_leaf(RESULTS[1]["cover"]),
        productCover=dag_leaf(joint_cover),
        curvatureDifference=8,
        scope="only the same original u=v=0 all-unit 3+1+1 graph")
manifest = {
    "components": [
        {"name": result["component"], "status": result["status"],
         "cover": None if result["cover"] is None else bprofile(result["cover"])}
        for result in RESULTS],
    "jointCover": None if joint_cover is None else bprofile(joint_cover),
    "dag": dag_fingerprint(),
    "normalReturnCount": len(NORMAL_VALUES),
    "actualPaidDenominatorCertificates": len(PAID_CERTIFICATES),
    "actualEtaClearingCertificates": len(CLEARED_DAG_VALUES),
    "allSourceValues": 40, "allColumns": 240,
    "fixedTargetPower": 6, "targetAttempts": 2,
    "rawOrdinaryReturnCount": STAT["ordinaryRawDAGReturns"]}
manifest_hash = hashlib.sha256(
    json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
emit("FINAL_BOTH_WHOLE_CURVATURE_COMPONENTS_FIXED_TARGET_BOUNDARY",
     manifest=manifest, manifestSHA256=manifest_hash,
     bothOrdinaryCoversReturned=complete,
     wholeConditionalGraphClosedOnlyIfJointPaidCoverConstant=(
         complete and int(joint_cover.total_degree()) == 0),
     unknownEtaZeroFibersRetained=(
         not complete or int(joint_cover.total_degree()) > 0),
     noFactorizationEmbeddingOrAlternativeTargetWasTried=True,
     noUorZorUnknownNormInverseOccurredInInitialFreeSixAlgebra=True,
     allActualPolynomialAndDAGDataRetained=True,
     noGeneral311OrISPConclusion=True)
signal.setitimer(signal.ITIMER_REAL, 0)
