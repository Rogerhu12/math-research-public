#!/usr/bin/env python3
"""NEW registered-only input: entire p=0 unit311, seven true rows over QQ(t)[m].

This file is text only until the root's registered first invocation.
No import, AST, pilot, specialization, or mathematical execution was used
in its preparation. It never imports or executes an old entry point.

The entire same five-row Frobenius model is formed, including all fifteen
original values. Only then are its eight restored zeros returned. The
fixed remaining order is PB, PC, NB, NC, kappaE2, EB, EC, with fifteen
original tags retained throughout. The sole target is
S_old^degree_m(the whole seven-source gcd); degree zero means literal 1.
A zero gcd has its own unresolved exit and no target attempt.

All original bivariate denominators are retained and paid. Inverses
introduced solely by QQ(t) Euclid are cleared by one positive polynomial
in t. No unknown t fibre, multiplicity, or leading coefficient is removed.
No pure-t support stripping is performed after that clearing.

Text-only reuse of arithmetic/helper definitions from immutable
73fd30f5dd07945fdf0a19e12b7a55ad0aacca00:
lines 83-185 and 455-680, with coefficient/variable descriptive strings
changed to t/m. That old u=0 model, solver entry, target, and result are not
used. The present original face is p=0, not u=0.

One absolute 120-second / 1-GiB budget includes JSON input, imports,
construction, all seven gcd steps, all divisions, and ordinary return.
The external wrapper is 135 seconds. The launcher must supply the exact
registered JSON bytes on stdin. Resource limits are never reset.
"""
import time
START = time.perf_counter()
DEADLINE = START+120.0
import signal
signal.setitimer(signal.ITIMER_REAL, max(0.001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1073741824, 1073741824))
import sys
import json
import hashlib

TAG = "ISP-8542-20261201-unit311-entire-pzero-full-seven-QQt-m-pure-t-first"
EXPECTED = {
    "tag": TAG,
    "method": "full_fifteen_then_fixed_seven_QQt_m_labelled_euclid",
    "face": "original_unit311_entire_p_zero",
    "coefficient_parameter": "t",
    "polynomial_parameter": "m",
    "source_order": ["PB","PC","NB","NC","kappaE2","EB","EC"],
    "source_indices": [3,4,8,9,12,13,14],
    "target": "S_old^degree_m(full_seven_gcd);degree_zero_means_one",
    "zero_gcd": "unresolved_exit_without_target",
    "support": "t*(t-1)*m*(m-1)*(2*m-1)*(t-m)*(t-2*m)*(t+1-3*m)*(2*m-t-1)*num(J)*num(Dstar)*num(chi)*num(F-m)",
    "pure_t_factor_removal": "none",
    "seconds": 120,
    "address_space_bytes": 1073741824,
    "outer_seconds": 135,
    "dependency": "python-flint==0.9.0",
    "no_factorization": True,
    "no_specialization": True,
    "keep_all_multiplicities": True,
    "no_old_entry_invoked": True
}
given = json.load(sys.stdin)
assert given == EXPECTED, "fixed JSON input mismatch"

def emit(stage, **values):
    values.update(tag=TAG, stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", fixedInput=EXPECTED, python=sys.version.split()[0])
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
CTX = fmpq_mpoly_ctx.get(("t", "m"), "lex")
XV, AV = CTX.gens()
BONE, BZERO = CTX.constant(1), CTX.constant(0)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
xp = fmpq_poly([0, 1])
STAT = {
    "exactBivariateProducts": 0, "exactPolynomialProducts": 0,
    "paidPhysicalDenominatorReturns": 0, "physicalDefinitionReturns": 0,
    "allOriginalValuesFormed": 0, "restoredZeroReturns": 0,
    "actualNumeratorDenominatorReturns": 0, "ordinaryConversionReturns": 0,
    "originalSourceScans": 0, "labelledGcdReturns": 0,
    "ordinaryPolynomialDivisions": 0, "finalSevenDivisibilityReturns": 0,
    "fixedTargetReturns": 0, "actualPureTClearingReturns": 0,
    "actualOriginalRawReturns": 0, "actualFrobeniusCoefficientReturns": 0
}
CHECKS = []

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


def checked(name, left, right=0):
    eqb(left,right)
    CHECKS.append(name)

# Entire p=0 recovery. t and m are free indeterminates at construction time.
tt, mm = BRat(XV), BRat(AV)
ss0 = tt-1
MA = tt+1-3*mm
LL = 2*mm-tt-1
cc = -mm*(mm-1)*(2*mm-1)/(tt*ss0*MA)
bb = mm*(tt-mm)*(tt-2*mm)/(ss0*MA)
aa = 1-bb-cc
S2 = bb+cc*tt**2
VV = mm**2-S2/2
PFLAT = mm**3-3*mm*S2/2+(bb+cc*tt**3)/2
QPOS = 2*VV+tt**2-2*mm*tt
QSTAR = -cc*QPOS/(2*VV)
ALPHA = cc+QSTAR
JJHEAD = mm*(1-2*bb)*(1-2*cc)/(2*tt*LL)+QSTAR**2
JZERO = VV*(1-2*bb)*(1-2*cc)/(2*tt*LL)+mm*QSTAR**2
F_EXPECTED = JZERO/JJHEAD
YF = 1-mm*F_EXPECTED/VV
BBULLET = VV*tt*(1-2*cc)/(bb*LL)
CBULLET = VV*(1-2*bb)/(cc*tt*LL)
LBULLET = -2*(VV+(tt-mm)*CBULLET)/bb
BB = F_EXPECTED+BBULLET*YF
CC = F_EXPECTED+CBULLET*YF
ELL = LBULLET*YF
BETA = ((2*F_EXPECTED-3*mm)*ALPHA+cc*(tt-CC+mm))/VV
CHI = -VV*BETA+cc*tt/2-mm*ALPHA
FM = F_EXPECTED-mm
HB = BB-aa-cc*ELL
HC = CC-aa*tt-bb*ELL
M2 = 2*F_EXPECTED-aa*mm-bb*BB-cc*CC
SA = M2-bb*HB-cc*HC
DPHEAD = 3*cc*(tt-mm)/2-3*cc*tt*ALPHA+3*mm*ALPHA**2
APHEAD = 3*VV*M2+3*bb*(1-2*mm)*HB/2+3*cc*tt*(tt-2*mm)*HC/2
DSTAR = -APHEAD/DPHEAD
assert DSTAR, "the fixed actual D image is identically zero"

# Legal local-coordinate normalization xi=delta*epsilon_old.
# The trace top weight is kappa_new=kappa_old*delta^2=DSTAR, not 1.
KAPPA = DSTAR
WW = BETA
RR = 1+tt*BETA
NU_EXPECTED = ALPHA+mm*BETA
pp = BRat(0)
qq = QSTAR/KAPPA
HH = HB/KAPPA
JJ = HC/KAPPA
D2_EXPECTED = M2/KAPPA
sA = SA/KAPPA**2

# Every displayed support factor has a specific old ordinary parent.
BASE_FACTORS = [
    ("t",tt), ("t-1",tt-1), ("m",mm), ("m-1",mm-1),
    ("2m-1",2*mm-1), ("t-m",tt-mm), ("t-2m",tt-2*mm),
    ("mathfrakA",MA), ("L",LL)
]
SBASE = BONE
for name,value in BASE_FACTORS:
    assert value and value.d == BONE, ("base support is not a polynomial",name)
    SBASE = SBASE*value.n
assert SBASE
UNIT_RECORDS = []
PAID_CACHE = {}
PAID_CHAINS = []

def pay_denominator(denominator, support, stage):
    denominator, support = bpoly(denominator), bpoly(support)
    assert denominator and support
    cache_key = (stage,str(denominator))
    if cache_key in PAID_CACHE:
        return PAID_CACHE[cache_key]
    rem, product, chain = denominator, BONE, []
    while int(rem.total_degree()) > 0:
        tick()
        common = rem.gcd(support)
        assert int(common.total_degree()) > 0, (
            "unpaid physical denominator",stage,bprofile(rem))
        quotient = bexact(rem,common)
        support_quotient = bexact(support,common)
        assert common*quotient == rem
        assert common*support_quotient == support
        chain.append((rem,common,quotient,support_quotient))
        product = product*common
        rem = quotient
    assert rem and product*rem == denominator
    record = {
        "stage":stage, "denominator":denominator, "support":support,
        "chain":chain, "final_rational_unit":rem
    }
    PAID_CHAINS.append(record)
    PAID_CACHE[cache_key] = len(PAID_CHAINS)-1
    STAT["paidPhysicalDenominatorReturns"] += 1
    return PAID_CACHE[cache_key]

# Stage order prevents a later unit numerator from paying its own denominator.
SUPPORT = SBASE
for name,value,parent in [
    ("num(J)",JJHEAD,"72db9039868562c9d611782b88a94ae55d0eb225"),
    ("num(Dstar)",DSTAR,"3059c924480e37d53948674d68b7824ea7d46cdb:43;f768df8699a7b2970941c095368968fdd27702d1:dP"),
    ("num(chi)",CHI,"03416df27746baeb03ce999e26dbb28aa8c796fc"),
    ("num(F-m)",FM,"ca675f0a5ee0d5ceba4fd472fff0cc52cc7e6075")
]:
    assert value, ("paid actual unit image identically zero",name)
    before = SUPPORT
    chain_index = pay_denominator(value.d,before,name)
    SUPPORT = before*value.n
    UNIT_RECORDS.append({
        "name":name,"parent":parent,"numerator":value.n,
        "denominator":value.d,"denominator_chain_index":chain_index
    })
assert SUPPORT
PHYSICAL_SUPPORT = SUPPORT

MODEL_VALUES = {
    "m":mm,"t":tt,"mathfrakA":MA,"L":LL,"a":aa,"b":bb,"c":cc,
    "S2":S2,"V":VV,"Q":QPOS,"qstar":QSTAR,"alpha":ALPHA,
    "J":JJHEAD,"J0":JZERO,"F":F_EXPECTED,"F-m":FM,"YF":YF,
    "Bbullet":BBULLET,"Cbullet":CBULLET,"ellbullet":LBULLET,
    "B":BB,"C":CC,"ell":ELL,"beta":BETA,"chi":CHI,
    "HB":HB,"HC":HC,"M2":M2,"SA":SA,"dP":DPHEAD,"AP":APHEAD,
    "Dstar":DSTAR,"kappa":KAPPA,"w":WW,"r":RR,
    "nu":NU_EXPECTED,"p":pp,"q":qq,"hGram":HH,"jGram":JJ,
    "d2":D2_EXPECTED,"sGram":sA
}
for name,value in MODEL_VALUES.items():
    pay_denominator(value.d,PHYSICAL_SUPPORT,"final")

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


T0 = vec([0,0,0,1,tt])
T1 = vec([0,0,qq,WW,RR])
T2 = vec([0,qq,sA,HH,JJ])
TB = vec([1,WW,HH,0,ELL])
TC = vec([tt,RR,JJ,ELL,0])
ROWS = [T0,T1,T2,TB,TC]

def actD(value):
    return vsum([
        vscale(aa*value[0],T0),vscale(KAPPA*value[0],T2),
        vscale(KAPPA*value[1],T1),vscale(KAPPA*value[2],T0),
        vscale(bb*value[3],TB),vscale(cc*value[4],TC)
    ])

DV = actD(VONE)
FF = trace(DV)/2
D_MINUS_F = vsub(DV,vscale(FF,VONE))

def P(value):
    square = vmul(value,value)
    cube = vmul(square,value)
    tv = trace(value)
    return trace(cube)/2-3*tv*trace(square)/2+tv**3

def N(value):
    square = vmul(value,value)
    tv = trace(value)
    return trace(vmul(D_MINUS_F,square))/2 \
           -tv*trace(vmul(DV,value))+FF*tv**2 \
           +trace(vmul(value,actD(value)))/4

def BN(left,right):
    return trace(vmul(D_MINUS_F,vmul(left,right))) \
           -trace(left)*trace(vmul(DV,right)) \
           -trace(right)*trace(vmul(DV,left)) \
           +2*FF*trace(left)*trace(right) \
           +(trace(vmul(left,actD(right)))+trace(vmul(right,actD(left))))/4

# External Taylor coefficients through order 2. No term is dropped.
def vector_convolution(left,right):
    return [
        vsum(vmul(left[i],right[j])
             for i in range(len(left)) for j in range(len(right))
             if i+j == k)
        for k in range(3)
    ]

def scalar_convolution(left,right):
    return [
        sumbr(left[i]*right[j]
              for i in range(len(left)) for j in range(len(right))
              if i+j == k)
        for k in range(3)
    ]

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
    for i in range(3)
]
TAU_DJETS = [trace(vmul(DV,value)) for value in JETS]
TAU_CROSS = scalar_convolution(TAU_JETS,TAU_DJETS)
D_JETS = [actD(value) for value in JETS]
QUADRATIC_D_JETS = vector_convolution(JETS,D_JETS)
NJET = [
    trace(vmul(D_MINUS_F,JETS_SQUARE[i]))/2
    -TAU_CROSS[i]+FF*TAU_SQ[i]+trace(QUADRATIC_D_JETS[i])/4
    for i in range(3)
]
EVEC = vsum([
    vscale(aa,vmul(T0,T0)),vscale(2*KAPPA,vmul(T0,T2)),
    vscale(KAPPA,vmul(T1,T1)),vscale(bb,vmul(TB,TB)),
    vscale(cc,vmul(TC,TC))
])
MEAN = vsum([
    EVEC,vscale(-2,actD(DV)),vscale(-2,vmul(DV,DV)),
    vscale(4*FF,DV)
])
LABELS = ["P0","P1","P2","PB","PC","N0","N1","N2",
          "NB","NC","E0","E1","E2","EB","EC"]
RAW = PJET+[P(TB),P(TC)]+NJET+[N(TB),N(TC)]+list(MEAN)
assert len(RAW) == len(LABELS) == 15
STAT["allOriginalValuesFormed"] = 15
ACTIVE_INDICES = [3,4,8,9,12,13,14]
ZERO_RECOVERY_INDICES = [0,1,2,5,6,7,10,11]
assert sorted(ACTIVE_INDICES+ZERO_RECOVERY_INDICES) == list(range(15))
ROW_FACTORS = [BRat(1) for _ in range(15)]
ROW_FACTORS[12] = KAPPA
SOURCE_ROWS = [ROW_FACTORS[i]*RAW[i] for i in range(15)]
SOURCE_LABELS = LABELS.copy()
SOURCE_LABELS[12] = "kappaE2"

emit("ALL_FIFTEEN_TRUE_ORIGINAL_VALUES_AND_ALL_SEVEN_ROWS_FORMED",
     sourceCount=15,fixedSevenOrder=EXPECTED["source_order"],
     allRawProfiles=[{"index":i,"label":LABELS[i],**br_profile(RAW[i])}
                     for i in range(15)],
     sevenProfiles=[{"index":i,"label":SOURCE_LABELS[i],
                     **br_profile(SOURCE_ROWS[i])} for i in ACTIVE_INDICES],
     noRecoverySourceSkipped=True,
     noCoefficientOrRootSpecialization=True,
     statistics=dict(STAT))

# The following are identities in the entire two-variable model, not tests
# at points. All fifteen values above have already been constructed.
checked("weight_sum",aa+bb+cc,1)
checked("m_definition",bb+cc*tt,mm)
checked("P0_parameter_recovery",PFLAT)
checked("c_P0_parent",2*PFLAT,
        mm*(mm-1)*(2*mm-1)+cc*tt*(tt-1)*MA)
checked("a_image",aa,(mm-1)*(tt-mm)*LL/(tt*MA))
checked("V_image",VV,mm*(2*mm-1)*(tt-2*mm)/(2*MA))
checked("qstar_old_unit_image",QSTAR,bb*cc*(tt-1)*LL/(2*mm*VV))
checked("a_qstar_parent",aa+(tt-1)*QSTAR)
checked("J_F_recovery",JZERO-JJHEAD*F_EXPECTED)
checked("N2_J_recovery",KAPPA*NJET[2],KAPPA*(JZERO-JJHEAD*FF))
checked("B_affine",BB,FF+BBULLET*(1-mm*FF/VV))
checked("C_affine",CC,FF+CBULLET*(1-mm*FF/VV))
checked("ell_affine",ELL,LBULLET*(1-mm*FF/VV))
checked("beta_equation",VV*BETA,(2*FF-3*mm)*ALPHA+cc*(tt-CC+mm))
checked("dP_Hessian_parent",4*VV**2*DPHEAD+3*bb*cc*VV*LL)
checked("P2_D_recovery",KAPPA*PJET[2],
        APHEAD+KAPPA*DPHEAD+3*KAPPA*BETA**2*PFLAT)
checked("actual_trace_F",FF,F_EXPECTED)
for i,(left,right) in enumerate(zip(DV,vec([mm,NU_EXPECTED,D2_EXPECTED,BB,CC]))):
    checked("actual_d_"+str(i),left,right)
checked("trace_one",trace(VONE),1)
checked("trace_T0",trace(T0),mm)
checked("trace_T1",trace(T1),NU_EXPECTED)
checked("trace_TB",trace(TB),BB)
checked("trace_TC",trace(TC),CC)
checked("P0_Taylor",PJET[0],P(T0))
checked("N0_Taylor",NJET[0],N(T0))
checked("N2_both_full_terms",NJET[2],BN(T0,T2)+N(T1))
checked("chi_actual_polar",BN(T0,vec([0,1,0,0,0])),KAPPA*CHI)
STAT["actualFrobeniusCoefficientReturns"] += 4
for i in ZERO_RECOVERY_INDICES:
    checked("restored_original_"+LABELS[i],RAW[i])
    STAT["restoredZeroReturns"] += 1

# Reduced primitive QQ[t,m] numerator/denominator pairs use true
# multivariate gcds, not coefficient-field monic scaling.
NUM, DEN, RAW_NUM, RAW_DEN = [], [], [], []
for i in range(15):
    value, original = SOURCE_ROWS[i],RAW[i]
    pay_denominator(value.d,PHYSICAL_SUPPORT,"final")
    pay_denominator(original.d,PHYSICAL_SUPPORT,"final")
    NUM.append(value.n)
    DEN.append(value.d)
    RAW_NUM.append(original.n)
    RAW_DEN.append(original.d)
    checked("original_numden_"+LABELS[i],BRat(original.d)*original,BRat(original.n))
    checked("source_numden_"+SOURCE_LABELS[i],BRat(value.d)*value,BRat(value.n))
    checked("source_original_factor_"+LABELS[i],value,ROW_FACTORS[i]*original)
    STAT["actualNumeratorDenominatorReturns"] += 2
assert len(NUM) == len(DEN) == 15
emit("ALL_FIFTEEN_NUM_DEN_EIGHT_LOW_ZEROS_AND_PAID_SUPPORT_RETURNED",
     checks=len(CHECKS),zeroRecoveryIndices=ZERO_RECOVERY_INDICES,
     supportProfile=bprofile(SUPPORT),
     supportFactors=[name for name,value in BASE_FACTORS]+
                    [record["name"] for record in UNIT_RECORDS],
     allSevenPrimitivePairsReturned=True,
     actualKappaNotSetToOne=True,
     allUnknownTFibresRetained=True,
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
    """Exact QQ(t), with every actual denominator subsequently returned."""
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
    """Polynomials in m over exact QQ(t); division here is scalar only."""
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
            "AP scalar division must not invert an m polynomial")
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
            "pureTDenominator": profile(denominator)}


# Actual conversion of the same bivariate NUM and DEN, with no specialization.
ANUM = [a_from_bivar(value) for value in NUM]
ADEN = [a_from_bivar(value) for value in DEN]
ASUPPORT = a_from_bivar(SUPPORT)
for i in range(15):
    assert a_to_bivar(ANUM[i]) == NUM[i]
    assert a_to_bivar(ADEN[i]) == DEN[i]
    STAT["ordinaryConversionReturns"] += 2
assert a_to_bivar(ASUPPORT) == SUPPORT
STAT["ordinaryConversionReturns"] += 1
MAX_ACTIVE_M_DEGREE = max(ANUM[i].degree() for i in ACTIVE_INDICES)

def pack_u(value):
    value = poly(value)
    return [[i,str(value[i])] for i in range(int(value.degree())+1) if value[i]]

def pack_b(value):
    value = bpoly(value)
    return [[list(map(int,exponent)),str(coefficient)]
            for exponent,coefficient in sorted(value.to_dict().items())]

def pack_a(value):
    value = AP(value)
    return [{"n":pack_u(c.n),"d":pack_u(c.d)} for c in value.c]

def digest_json(value):
    raw = json.dumps(value,sort_keys=True,separators=(",",":")).encode("ascii")
    return {"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}

def ap_profile(value):
    value = AP(value)
    return {"degree_m":value.degree(),"nonzero_coefficients":sum(bool(c) for c in value.c),
            **digest_json(pack_a(value))}

def labelled_sum(tags):
    assert len(tags) == 15
    return suma(tags[i]*ANUM[i] for i in range(15))

def adivrem(dividend,divisor):
    dividend,divisor = AP(dividend),AP(divisor)
    assert divisor
    remainder,quotient = dividend,AP()
    while remainder and remainder.degree() >= divisor.degree():
        tick()
        shift = remainder.degree()-divisor.degree()
        factor = remainder[remainder.degree()]/divisor[divisor.degree()]
        term = AP([Rat() for _ in range(shift)]+[factor])
        quotient = quotient+term
        remainder = remainder-term*divisor
    assert quotient*divisor+remainder == dividend
    STAT["ordinaryPolynomialDivisions"] += 1
    return quotient,remainder

def axgcd(left,right):
    r0,r1 = AP(left),AP(right)
    s0,s1 = AP(1),AP()
    t0,t1 = AP(),AP(1)
    while r1:
        quotient,remainder = adivrem(r0,r1)
        r0,r1 = r1,remainder
        s0,s1 = s1,s0-quotient*s1
        t0,t1 = t1,t0-quotient*t1
    assert r0
    leading = r0[r0.degree()]
    r0,s0,t0 = r0/leading,s0/leading,t0/leading
    assert s0*AP(left)+t0*AP(right) == r0
    return r0,s0,t0

emit("ALL_TRUE_NUMERATORS_IN_QQt_m_WITH_ORDINARY_DEN_RETAINED",
     fixedSevenOrder=EXPECTED["source_order"],
     maxActiveMDegree=MAX_ACTIVE_M_DEGREE,
     sourceProfiles=[
         {"index":i,"label":SOURCE_LABELS[i],"degree_m":ANUM[i].degree(),
          "num":bprofile(NUM[i]),"den":bprofile(DEN[i])}
         for i in ACTIVE_INDICES],
     coefficientField="QQ(t)",polynomialVariable="m",
     positivePureTClearingRequired=True,statistics=dict(STAT))

GCD,GCD_TAGS = AP(),[AP() for _ in range(15)]
for scan_position,original_index in enumerate(ACTIVE_INDICES):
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
        quotient,remainder = adivrem(current,GCD)
        assert not remainder
    else:
        new_gcd,left_multiplier,right_multiplier = axgcd(GCD,current)
        GCD_TAGS = [left_multiplier*x for x in GCD_TAGS]
        GCD_TAGS[original_index] = GCD_TAGS[original_index]+right_multiplier
        GCD = new_gcd
    assert labelled_sum(GCD_TAGS) == GCD
    STAT["originalSourceScans"] += 1
    STAT["labelledGcdReturns"] += 1
    emit("FIXED_SEVEN_SCAN_RETURNED",
         scanPosition=scan_position,index=original_index,label=SOURCE_LABELS[original_index],
         wholeGcd=ap_profile(GCD),
         fifteenLabels=[ap_profile(x) for x in GCD_TAGS],
         unknownTHeadsNotPaid=True,statistics=dict(STAT))
assert STAT["originalSourceScans"] == 7

# The full exact objects are kept in RAM and hashed as a documented sequence
# of JSON-line records. Hash leaves never replace algebraic multipliers.
# No recomputable certificate payload is written to disk or the repository.
SOURCE_QUOTIENTS = []
TARGET = None
TARGET_QUOTIENT = None
TARGET_REMAINDER = None
RATIONAL_TAGS = None
ORDINARY = None
RAW_ORDINARY = None
DCLEAR = None
OLD_RETURN_DEN = None

def certificate_records():
    yield {"kind":"input","value":EXPECTED}
    yield {"kind":"checks","value":CHECKS}
    for name,value in MODEL_VALUES.items():
        yield {"kind":"model","name":name,"n":pack_b(value.n),"d":pack_b(value.d)}
    for i in range(15):
        yield {"kind":"source","index":i,"label":LABELS[i],
               "raw_n":pack_b(RAW_NUM[i]),"raw_d":pack_b(RAW_DEN[i]),
               "factor_n":pack_b(ROW_FACTORS[i].n),"factor_d":pack_b(ROW_FACTORS[i].d),
               "source_n":pack_b(NUM[i]),"source_d":pack_b(DEN[i]),
               "gcd_multiplier":pack_a(GCD_TAGS[i])}
    for record in UNIT_RECORDS:
        yield {"kind":"paid_unit","name":record["name"],"parent":record["parent"],
               "n":pack_b(record["numerator"]),"d":pack_b(record["denominator"]),
               "denominator_chain_index":record["denominator_chain_index"]}
    for i,record in enumerate(PAID_CHAINS):
        yield {"kind":"paid_denominator","index":i,"stage":record["stage"],
               "denominator":pack_b(record["denominator"]),"support":pack_b(record["support"]),
               "final_rational_unit":pack_b(record["final_rational_unit"])}
        for j,(remaining,common,quotient,support_quotient) in enumerate(record["chain"]):
            yield {"kind":"paid_denominator_step","index":i,"step":j,
                   "remaining":pack_b(remaining),"common":pack_b(common),
                   "quotient":pack_b(quotient),"support_quotient":pack_b(support_quotient)}
    yield {"kind":"support","base":pack_b(SBASE),"whole":pack_b(SUPPORT)}
    yield {"kind":"gcd","value":pack_a(GCD)}
    for i,qvalue in zip(ACTIVE_INDICES,SOURCE_QUOTIENTS):
        yield {"kind":"final_source_quotient","index":i,"value":pack_a(qvalue)}
    if TARGET is not None:
        yield {"kind":"target","power":TARGET_POWER,"value":pack_a(TARGET),
               "quotient":pack_a(TARGET_QUOTIENT),"remainder":pack_a(TARGET_REMAINDER)}
    if DCLEAR is not None:
        yield {"kind":"positive_pure_t_clearing","value":pack_u(DCLEAR),
               "old_original_tag_clearing":pack_b(OLD_RETURN_DEN)}
        for i in range(15):
            yield {"kind":"ordinary_return","index":i,
                   "rational_tag":pack_a(RATIONAL_TAGS[i]),
                   "ordinary_num_tag":pack_b(ORDINARY[i]),
                   "ordinary_original_tag":pack_b(RAW_ORDINARY[i])}

def certificate_digest():
    h = hashlib.sha256()
    size,count = 0,0
    for record in certificate_records():
        tick()
        block = (json.dumps(record,sort_keys=True,separators=(",",":"))+"\n").encode("ascii")
        h.update(block)
        size += len(block)
        count += 1
    return {"encoding":"canonical_ASCII_JSON_lines_in_generator_order",
            "bytes":size,"records":count,"sha256":h.hexdigest()}

def finish(status,**fields):
    emit("FINAL",status=status,rssKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         checks=len(CHECKS),statistics=dict(STAT),**fields)
    signal.setitimer(signal.ITIMER_REAL,0)
    sys.exit(0)

if not GCD:
    assert all(not ANUM[i] for i in ACTIVE_INDICES)
    finish("UNRESOLVED_ALL_SEVEN_ORIGINAL_NUMERATORS_ZERO",
           fixedTargetAttempted=False,allFifteenOriginalValuesRetained=True,
           certificate=certificate_digest(),
           noExistenceOrEmptinessClaim=True)

# Seven final divisions, in the same fixed order, even when a numerator is 0.
for i in ACTIVE_INDICES:
    qvalue,rvalue = adivrem(ANUM[i],GCD)
    assert not rvalue and qvalue*GCD == ANUM[i]
    SOURCE_QUOTIENTS.append(qvalue)
    STAT["finalSevenDivisibilityReturns"] += 1
assert STAT["finalSevenDivisibilityReturns"] == 7
TARGET_POWER = GCD.degree()
assert 0 <= TARGET_POWER <= MAX_ACTIVE_M_DEGREE
TARGET_BIVARIATE = SUPPORT**TARGET_POWER
TARGET = a_from_bivar(TARGET_BIVARIATE)
assert a_to_bivar(TARGET) == TARGET_BIVARIATE
TARGET_QUOTIENT,TARGET_REMAINDER = adivrem(TARGET,GCD)
assert TARGET_QUOTIENT*GCD+TARGET_REMAINDER == TARGET
emit("ONLY_PREDECLARED_SUPPORT_POWER_DIVISION_RETURNED",
     power=TARGET_POWER,degreeZeroMeansLiteralOne=True,
     gcd=ap_profile(GCD),target=bprofile(TARGET_BIVARIATE),
     quotient=ap_profile(TARGET_QUOTIENT),remainder=ap_profile(TARGET_REMAINDER),
     noNewTargetOrPowerSelected=True,statistics=dict(STAT))
if TARGET_REMAINDER:
    finish("UNRESOLVED_FIXED_SUPPORT_TARGET_NOT_MEMBER",
           fixedTargetReturned=False,gcd=ap_profile(GCD),
           remainder=ap_profile(TARGET_REMAINDER),
           exactAllPolynomialInformationRetainedInRAM=True,
           certificate=certificate_digest(),
           allUnknownTFibresAndMultiplicitiesRetained=True,
           noExistenceOrEmptinessClaim=True)

RATIONAL_TAGS = [TARGET_QUOTIENT*x for x in GCD_TAGS]
assert labelled_sum(RATIONAL_TAGS) == TARGET
STAT["fixedTargetReturns"] += 1

# Exactly one positive clearing of ALL actual coefficient-field denominators.
# DCLEAR is not called a unit and none of its factors is removed.
DCLEAR = UO
for value in RATIONAL_TAGS:
    for coefficient in value.c:
        DCLEAR = lcm_x(DCLEAR,coefficient.d)
assert DCLEAR
AORDINARY = [AP(DCLEAR)*value for value in RATIONAL_TAGS]
assert all(c.d == UO for value in AORDINARY for c in value.c)
assert labelled_sum(AORDINARY) == AP(DCLEAR)*TARGET
ORDINARY = [a_to_bivar(value) for value in AORDINARY]
LITERAL_TARGET = u_to_bivar(DCLEAR)*TARGET_BIVARIATE
assert sum((ORDINARY[i]*NUM[i] for i in range(15)),BZERO) == LITERAL_TARGET
STAT["actualPureTClearingReturns"] += 1

# index 12 was the true kappaE2 row. Clear the OLD denominator of DSTAR
# once, so that the final multipliers of all fifteen unweighted RAW entries
# are ordinary QQ[t,m] polynomials, including the E2 multiplier.
OLD_RETURN_DEN = KAPPA.d
pay_denominator(OLD_RETURN_DEN,PHYSICAL_SUPPORT,"final")
RAW_ORDINARY = []
for i in range(15):
    value = BRat(OLD_RETURN_DEN*ORDINARY[i]*DEN[i])*ROW_FACTORS[i]
    assert value.d == BONE, ("original tag multiplier did not clear",i)
    RAW_ORDINARY.append(value.n)
    checked("literal_original_tag_"+LABELS[i],
            value*RAW[i],BRat(OLD_RETURN_DEN*ORDINARY[i]*NUM[i]))
RAW_TARGET = OLD_RETURN_DEN*LITERAL_TARGET
checked("whole_fifteen_original_raw_return",
        sumbr(BRat(RAW_ORDINARY[i])*RAW[i] for i in range(15)),BRat(RAW_TARGET))
STAT["actualOriginalRawReturns"] += 1

# The small conclusion polynomial is shown only within a fixed text cap.
# This output choice does not change a target, computation, or certificate.
pure_t_data = pack_u(DCLEAR)
pure_t_text = json.dumps(pure_t_data,separators=(",",":"))
pure_t_display = pure_t_data if len(pure_t_text.encode("ascii")) <= 8192 else None
actual_certificate = certificate_digest()
emit("POSITIVE_PURE_t_AND_ALL_FIFTEEN_ORIGINAL_TAGS_RETURNED",
     pureT=profile(DCLEAR),pureTCoefficients=pure_t_display,
     coefficientTextCapBytes=8192,
     coefficientPayloadOmitted=pure_t_display is None,
     noPureTFactorRemoved=True,
     oldReturnDenominator=bprofile(OLD_RETURN_DEN),
     originalOrdinaryTarget=bprofile(RAW_TARGET),
     allFifteenMultiplierProfiles=[bprofile(x) for x in RAW_ORDINARY],
     fixedPower=TARGET_POWER,certificate=actual_certificate,
     unnormalizedPhysicalReturn="the specified finite original difference rules in the input proof",
     machineExpandedUnnormalizedCoordinates=False,
     statistics=dict(STAT))
finish("WHOLE_PZERO_ORDINARY_UNIT_RETURNED" if int(DCLEAR.degree()) == 0
       else "WHOLE_PZERO_NECESSARY_PURE_t_ORDINARY_POLYNOMIAL_RETURNED",
       pureT=profile(DCLEAR),noPureTFactorRemoved=True,
       fixedPower=TARGET_POWER,certificate=actual_certificate,
       allFifteenRawReturned=True,
       normalizedModelIsOnlyNecessaryForThePhysicalGraph=True,
       noClaimThatRemainingPositionsExist=True,
       general311AndOrdinaryISPStillOpen=True)
