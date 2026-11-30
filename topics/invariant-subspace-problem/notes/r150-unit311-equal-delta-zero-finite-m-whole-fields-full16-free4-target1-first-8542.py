#!/usr/bin/env python3
"""
R150 unit311: equal-base-edge delta=0, complete finite-m cover, all fields.
NEW FIRST STATIC SOURCE. No preparation-time import/AST/pilot/execution.
Same first START: 120 seconds, 1 GiB RLIMIT_AS, outer wrapper 135 seconds.
One full QQ factorization of the explicit Pmath from the 4146 identities.
Each support-valid whole QQ[m]/phi: both complete monic quadratics, basis
(1,b,B,bB), all 16*4=64 columns, then the sole target 1. No selected root.
The sixteen rows are all fifteen actual P/N/mean values plus the actual
R_M definition; R_M is returned to E0/(2e), never silently specialized.
All physical values first retain formal Laurent kappa. No bare kappa=1.
Support-zero phi is excluded by its ordinary support/divisibility bridge,
not reported as an undefined four-dimensional matrix scan.
Every original multiplicity and every closed/open factor is retained.
Complete expanded ordinary base identities precede finite multiplicity DAGs.
No old FIRST entry, PID tail, generic goal, or previous computation is called.

Arithmetic-only adaptation:
755084002d7cde8baa12e652c74f4507baec361c:110-175 (BRat)
and 1107-1185 (CF/Euclidean inverse), with variables/statistics renamed,
whole inverse witnesses retained, and the new finite-four polynomial layer.
Finite polynomial DAG pattern: the same source 1330-1385. Actual leaves
are kept in memory, not replaced by hashes. All new mathematics is below.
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

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second whole finite-four FIRST budget")

def emit(stage, **values):
    tick()
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START",
     goal="ENTIRE_EQUAL_BASE_EDGE_DELTA_ZERO_FINITE_M_ALL_FIELDS_ORIGINAL_MULTIPLICITIES",
     mathematicalInvocation=1, baseParameter="m",
     trueAlgebra="QQ[m,b,B,kappa,kappa^-1] with both monic quadratics",
     exactFace="u=v and delta=w-r=0 in the original unit311 rank-five graph",
     originalSourceCount=15, additionalDefinitionRows=1,
     fixedColumnCountPerSupportValidField=64, fixedTarget="1",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     dependency="python-flint 0.9.0", python=sys.version.split()[0],
     noOldMathematicalEntryInvoked=True, noPilot=True)

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

CTX = fmpq_mpoly_ctx.get(("m", "b", "B"), "lex")
MV, BV, XV = CTX.gens()
CP_ZERO, CP_ONE = CTX.constant(0), CTX.constant(1)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
mp = fmpq_poly([0, 1])
STAT = {
    "cpExactDivisions": 0, "univariateDivisions": 0,
    "oldSupportPayments": 0, "fullOriginalValues": 0,
    "laurentWeightReturns": 0, "modelDefinitionReturns": 0,
    "globalInputColumns": 0, "ordinaryModelBridges": 0,
    "fullQQFactorizations": 0, "factorBackProducts": 0,
    "fieldInverses": 0, "fieldModulusReturns": 0,
    "fieldModelReductions": 0, "fieldColumns": 0,
    "fieldScans": 0, "fieldColumnTagReturns": 0,
    "fieldTargetAttempts": 0, "expandedBases": 0,
    "actualNumDenRawReturns": 0, "supportClosedFields": 0,
    "properQuotientReturns": 0, "multiplicityReturns": 0,
    "closedProductReturns": 0,
}

def cp(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def cexact(left, right):
    tick()
    left, right = cp(left), cp(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert not remainder and quotient*right == left
    STAT["cpExactDivisions"] += 1
    return quotient

def poly(value):
    if isinstance(value, fmpq_poly):
        return value
    if isinstance(value, (list, tuple)):
        return fmpq_poly(value)
    return fmpq_poly([value])

def udivrem(left, right):
    tick()
    left, right = poly(left), poly(right)
    assert right
    quotient, remainder = divmod(left, right)
    assert quotient*right+remainder == left
    assert not remainder or int(remainder.degree()) < int(right.degree())
    STAT["univariateDivisions"] += 1
    return quotient, remainder

def uexact(left, right):
    quotient, remainder = udivrem(left, right)
    assert not remainder
    return quotient

def umonic(value):
    value = poly(value)
    assert value
    return value/value[int(value.degree())]

def ulcm(left, right):
    left, right = poly(left), poly(right)
    assert left and right
    return umonic(uexact(left, left.gcd(right))*right)

def u_to_cp(value):
    value = poly(value)
    return CTX.from_dict({
        (i, 0, 0): value[i]
        for i in range(int(value.degree())+1) if value[i]})

def cp_to_u(value):
    data = cp(value).to_dict()
    assert all(int(exponent[1]) == int(exponent[2]) == 0
               for exponent in data)
    if not data:
        return UZ
    coefficients = [fmpq(0)]*(max(int(e[0]) for e in data)+1)
    for exponent, coefficient in data.items():
        coefficients[int(exponent[0])] += coefficient
    result = fmpq_poly(coefficients)
    assert u_to_cp(result) == cp(value)
    return result

def uprofile(value):
    value = poly(value)
    data = [str(value[i]) for i in range(int(value.degree())+1)]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree": int(value.degree()) if value else -1,
            "terms": sum(bool(value[i]) for i in range(len(data))),
            "sha256": hashlib.sha256(raw).hexdigest()}

def cprofile(value):
    value = cp(value)
    data = [(list(map(int, exponent)), str(coefficient))
            for exponent, coefficient in sorted(value.to_dict().items())]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degrees": list(map(int, value.degrees())) if value else [-1]*3,
            "totalDegree": int(value.total_degree()) if value else -1,
            "terms": len(data), "sha256": hashlib.sha256(raw).hexdigest()}

class BRat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, BRat):
            self.n, self.d = n.n, n.d
            return
        n = cp(n)
        d = CP_ONE if d is None else cp(d)
        assert d
        if not n:
            self.n, self.d = CP_ZERO, CP_ONE
            return
        if reduce:
            common = n.gcd(d)
            n, d = cexact(n, common), cexact(d, common)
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
        common = self.d.gcd(other.d)
        a0, b0 = cexact(self.d, common), cexact(other.d, common)
        return BRat(self.n*b0+other.n*a0, a0*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-BRat(other))

    def __rsub__(self, other):
        return BRat(other)+(-self)

    def __mul__(self, other):
        other = BRat(other)
        if not self or not other:
            return BRat()
        g0, h0 = self.n.gcd(other.d), other.n.gcd(self.d)
        return BRat(cexact(self.n, g0)*cexact(other.n, h0),
                    cexact(self.d, h0)*cexact(other.d, g0), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = BRat(other)
        assert other
        return self*BRat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return BRat(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return BRat(self.n**power, self.d**power, False)

    def __eq__(self, other):
        other = BRat(other)
        return self.n*other.d == other.n*self.d

def bsum(values):
    return sum(values, BRat())

def eqr(left, right):
    assert BRat(left) == BRat(right)
    STAT["modelDefinitionReturns"] += 1

def pure_num_den(value):
    value = BRat(value)
    return cp_to_u(value.n), cp_to_u(value.d)

class KL:
    """Actual finite Laurent polynomial in the old unit kappa."""
    def __init__(self, value=0, terms=None):
        if isinstance(value, KL) and terms is None:
            self.t = dict(value.t)
        elif terms is not None:
            self.t = {int(j): BRat(c) for j, c in terms.items() if BRat(c)}
        else:
            value = BRat(value)
            self.t = {0: value} if value else {}

    def __bool__(self):
        return bool(self.t)

    def __neg__(self):
        return KL(terms={j: -c for j, c in self.t.items()})

    def __add__(self, other):
        other = KL(other)
        result = dict(self.t)
        for j, c in other.t.items():
            result[j] = result.get(j, BRat())+c
        return KL(terms=result)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-KL(other))

    def __rsub__(self, other):
        return KL(other)+(-self)

    def __mul__(self, other):
        other = KL(other)
        result = {}
        for j, a0 in self.t.items():
            for k, b0 in other.t.items():
                result[j+k] = result.get(j+k, BRat())+a0*b0
        return KL(terms=result)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, KL):
            assert len(other.t) == 1
            exponent, coefficient = next(iter(other.t.items()))
            assert coefficient
            return KL(terms={j-exponent: c/coefficient for j, c in self.t.items()})
        other = BRat(other)
        assert other
        return KL(terms={j: c/other for j, c in self.t.items()})

    def __rtruediv__(self, other):
        return KL(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = KL(1), self
        while power:
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        return not (self-KL(other))

    def constant(self):
        assert all(j == 0 for j in self.t)
        return self.t.get(0, BRat())

KAPPA = KL(terms={1: BRat(1)})
KINV = KL(terms={-1: BRat(1)})

def kl_profile(value):
    value = KL(value)
    return [{"kappaPower": j, "num": cprofile(c.n), "den": cprofile(c.d)}
            for j, c in sorted(value.t.items())]

# The 4146 pure-m necessary environment. No numerical sample is used.
m = BRat(MV)
g, hm, ee = 3*m-1, 2*m-1, m-1
n = 2*m**3/g
aa = 1-n
zz = -m*hm*ee/g
VV = m**2*hm/g
FF = m*(4*m**2+13*m-6)/(6*g)
x0 = (5*m-1)/3
MM = n*x0
LAM = m**3*hm**2*(7*m-2)/(3*g**2)
HT = MM-aa*n-2*LAM
DT = 2*FF-aa*m-MM
CMEAN = ((4*FF-2*ee)*MM+n*aa*hm+2*n*MM-4*n*FF+4*ee*LAM)/2
CN = (3*(m-FF-zz/2)*zz**2+ee*aa*MM
      +(VV+zz-FF)*HT+(-VV-2*m*zz-MM+2*FF*m)*DT-aa*LAM)
KN = 2*CN-2*ee*CMEAN
KE = 3*zz**2+(m+1)*HT-CMEAN+aa*MM+(2*FF-3*m-zz)*DT
AM, BM = 4*m-3, n+2*ee
CHI = 1-2*n
eqr(CHI, -(m+1)*hm**2/g)
DM = m**3*hm**4*(m+1)*(7*m-2)
eqr(LAM*CHI, -DM/(3*g**3))
LM = -3*g**3*(AM*KE-2*KN)
SM = -3*g**3*(BM*KE-KN)
assert LM.d == SM.d == DM.d == CP_ONE
lm_u, sm_u, dm_u = cp_to_u(LM.n), cp_to_u(SM.n), cp_to_u(DM.n)
assert lm_u and dm_u
assert int(lm_u.degree()) <= 9 and int(sm_u.degree()) <= 10
ELL = LM/DM
SS = SM/DM
PI = ((MM+LAM)*SS-LAM*ELL-CMEAN)/n
CS = -2*x0*(MM+LAM)+2*CMEAN+12*LAM
CSTAR = 2*(x0-3)*CMEAN+3*(1+aa)*MM-2*aa*n-6*LAM
FPURE = (-2*LAM*SS**2-LAM*SS*ELL+2*LAM*ELL**2
         +2*LAM*(x0-3)*ELL+CS*SS+CSTAR)
PMATH_RAT = g**2*DM**2*FPURE
assert PMATH_RAT.d == CP_ONE
PMATH = cp_to_u(PMATH_RAT.n)
assert PMATH and int(PMATH.degree()) <= 26

SOLD = (mp*(3*mp-1)*(2*mp-1)*(mp-1)
        *(mp+1)*(7*mp-2)*lm_u)
assert SOLD
SOLD_CP = u_to_cp(SOLD)
PAID_RETURNS = []

def paid_poly(value, label):
    """Exact divisibility into a finite power of the fixed old support."""
    value = poly(value)
    assert value
    rest = umonic(value)
    factors = []
    while int(rest.degree()) > 0:
        tick()
        common = rest.gcd(SOLD)
        assert common and int(common.degree()) > 0
        quotient = uexact(rest, common)
        factors.append((rest, common, quotient))
        rest = quotient
    assert rest and int(rest.degree()) == 0
    PAID_RETURNS.append({"label": label, "value": value, "steps": factors})
    STAT["oldSupportPayments"] += 1
    return len(factors)

def paid_den(value, label):
    value = BRat(value)
    paid_poly(cp_to_u(value.d), label)

for key, value in [
    ("n", n), ("a", aa), ("z", zz), ("V", VV), ("Fstar", FF),
    ("M", MM), ("Lambda", LAM), ("KE", KE), ("KN", KN),
    ("ellstar", ELL), ("Sstar", SS), ("Pistar", PI),
    ("q_b_constant", LAM/ELL)]:
    paid_den(value, key)

bb = BRat(BV)
BB = BRat(XV)
cc = n-bb
CC = SS-BB
MACT = bb*BB+cc*CC
RM = MACT-MM
H_B = BB-aa-cc*ELL
H_C = CC-aa-bb*ELL
H_ACT = bb*H_B+cc*H_C
S_TOP = DT-aa*zz-H_ACT

pp = KL(zz)*KINV
hhG = KL(H_B)*KINV
jj = KL(H_C)*KINV
ssG = KL(S_TOP)*(KINV**2)
T0 = [KL(), KL(), pp, KL(1), KL(1)]
T1 = [KL(), -2*pp, KL(), KL(), KL()]
T2 = [pp, KL(), ssG, hhG, jj]
TB = [KL(1), KL(), hhG, KL(), KL(ELL)]
TC = [KL(1), KL(), jj, KL(ELL), KL()]

def vadd(left, right):
    return [left[i]+right[i] for i in range(5)]

def vscale(value, scalar):
    scalar = KL(scalar)
    return [scalar*entry for entry in value]

def vsum(values):
    result = [KL() for _ in range(5)]
    for value in values:
        result = vadd(result, value)
    return result

def vmul(left, right):
    return [
        left[0]*right[0],
        left[0]*right[1]+left[1]*right[0],
        left[0]*right[2]+left[1]*right[1]+left[2]*right[0],
        left[3]*right[3], left[4]*right[4]]

def vpower(value, power):
    result = [KL(1), KL(), KL(), KL(1), KL(1)]
    for _ in range(power):
        result = vmul(result, value)
    return result

def tau(value):
    return KL(aa)*value[0]+KAPPA*value[2]+KL(bb)*value[3]+KL(cc)*value[4]

def Dop(value):
    return vsum([
        vscale(T0, KL(aa)*value[0]+KAPPA*value[2]),
        vscale(T2, KAPPA*value[0]),
        vscale(T1, KAPPA*value[1]),
        vscale(TB, KL(bb)*value[3]),
        vscale(TC, KL(cc)*value[4])])

ONEV = [KL(1), KL(), KL(), KL(1), KL(1)]
DV = Dop(ONEV)
FACT = tau(DV)/2
assert DV == [KL(m), KL(), KL(DT)*KINV, KL(BB), KL(CC)]
assert FACT == KL(FF+RM/2)
assert tau(ONEV) == KL(1)

def Pfun(value):
    mu = tau(value)
    return tau(vpower(value, 3))/2-3*mu*tau(vpower(value, 2))/2+mu**3

def Nfun(value):
    mu = tau(value)
    square = vmul(value, value)
    return (tau(vmul(vadd(DV, vscale(ONEV, -FACT)), square))/2
            -mu*tau(vmul(DV, value))+FACT*mu**2
            +tau(vmul(value, Dop(value)))/4)

def Npolar(left, right):
    return Nfun(vadd(left, right))-Nfun(left)-Nfun(right)

mu0, mu1, mu2 = tau(T0), tau(T1), tau(T2)
a00 = tau(vmul(T0, T0))
a01 = tau(vmul(T0, T1))
a02 = tau(vmul(T0, T2))
a11 = tau(vmul(T1, T1))
PONE = (3*tau(vmul(vmul(T0, T0), T1))/2
        -3*(mu1*a00+2*mu0*a01)/2+3*mu0**2*mu1)
PTWO = (3*(tau(vmul(vmul(T0, T0), T2))
           +tau(vmul(T0, vmul(T1, T1))))/2
        -3*(mu2*a00+2*mu1*a01+mu0*(2*a02+a11))/2
        +3*mu0**2*mu2+3*mu0*mu1**2)
EV = vsum([
    vscale(vmul(T0, T0), aa),
    vscale(vmul(T0, T2), 2*KAPPA),
    vscale(vmul(T1, T1), KAPPA),
    vscale(vmul(TB, TB), bb), vscale(vmul(TC, TC), cc),
    vscale(Dop(DV), -2), vscale(vmul(DV, DV), -2),
    vscale(DV, 4*FACT)])

LABELS = ["P0", "P1", "P2", "PB", "PC",
          "N0", "N1", "N2", "NB", "NC",
          "E0", "E1", "E2", "EB", "EC"]
RAW_LAURENT = [
    Pfun(T0), PONE, PTWO, Pfun(TB), Pfun(TC),
    Nfun(T0), Npolar(T0, T1), Npolar(T0, T2)+Nfun(T1),
    Nfun(TB), Nfun(TC),
    EV[0], EV[1], EV[2], EV[3], EV[4]]
WEIGHTS = [1 if i in (2, 7, 12) else 0 for i in range(15)]
SCALES = [KAPPA if power else KL(1) for power in WEIGHTS]
RAW = []
for i in range(15):
    tick()
    scaled = SCALES[i]*RAW_LAURENT[i]
    value = scaled.constant()
    assert scaled == KL(value)
    RAW.append(value)
    STAT["fullOriginalValues"] += 1
    STAT["laurentWeightReturns"] += 1
assert all(not RAW_LAURENT[i] for i in (1, 6, 11))
eqr(RAW[0], 0)
eqr(RAW[10], 2*ee*RM)

# All matching/model identities retain the actual, unreplaced MACT and FACT.
QB = bb**2-n*bb+LAM/ELL
QX = BB**2-SS*BB+PI
R_LAM = bb*cc*ELL-LAM
eqr(R_LAM, -ELL*QB)
eqr(2*RAW[5], (VV-hm)*RM-ELL*QB)
EW = bb*RAW[13]+cc*RAW[14]
CM = 4*FF-2*ee+2*MACT-2*SS
eqr(EW, -2*n*QX+CM*RM-2*ELL*(ELL+2*ee-SS)*QB)
PI_ACT = BB*CC
P_M = 2*(SS**2-PI_ACT)-6*SS+3*(1+aa)
C_PI = -2*MM+6*n-2*n*SS
K_P = 2*ELL**2-6-3*ELL*SS+6*SS
eqr(FPURE, 2*(bb*RAW[3]+cc*RAW[4])-P_M*RM
    +C_PI*QX+ELL*K_P*QB)

def zero_tags():
    return [BRat() for _ in range(15)]

def tags_add(left, right):
    return [left[i]+right[i] for i in range(15)]

def tags_scale(value, scalar):
    scalar = BRat(scalar)
    return [scalar*entry for entry in value]

def raw_sum(tags):
    return bsum(tags[i]*RAW[i] for i in range(15))

def laurent_raw_sum(tags):
    result = KL()
    for i in range(15):
        result = result+KL(tags[i])*SCALES[i]*RAW_LAURENT[i]
    return result

R_TAG = zero_tags()
R_TAG[10] = 1/(2*ee)
QB_TAG = tags_scale(R_TAG, (VV-hm)/ELL)
QB_TAG[5] = QB_TAG[5]-2/ELL
QX_TAG = tags_add(tags_scale(R_TAG, CM),
                  tags_scale(QB_TAG, -2*ELL*(ELL+2*ee-SS)))
QX_TAG[13] = QX_TAG[13]-bb
QX_TAG[14] = QX_TAG[14]-cc
QX_TAG = tags_scale(QX_TAG, 1/(2*n))
P_TAG = tags_add(tags_scale(R_TAG, -P_M), tags_scale(QX_TAG, C_PI))
P_TAG = tags_add(P_TAG, tags_scale(QB_TAG, ELL*K_P))
P_TAG[3] = P_TAG[3]+2*bb
P_TAG[4] = P_TAG[4]+2*cc
for target, tags in [(RM, R_TAG), (QB, QB_TAG), (QX, QX_TAG), (FPURE, P_TAG)]:
    eqr(raw_sum(tags), target)
    assert laurent_raw_sum(tags) == KL(target)
    STAT["ordinaryModelBridges"] += 1
PMATH_TAG = tags_scale(P_TAG, g**2*DM**2)
eqr(raw_sum(PMATH_TAG), PMATH_RAT)

VALUES = RAW+[RM]
ALL_LABELS = LABELS+["R_M_actual_weighted_definition"]
NUM = [value.n for value in VALUES]
DEN = [value.d for value in VALUES]
assert len(NUM) == len(DEN) == 16
for i in range(16):
    paid_den(VALUES[i], "actual_DEN_"+str(i))
    assert BRat(NUM[i]) == BRat(DEN[i])*VALUES[i]
QB_NUM, QB_DEN = QB.n, QB.d
QX_NUM, QX_DEN = QX.n, QX.d
paid_den(QB, "Q_b_den")
paid_den(QX, "Q_B_den")
BASIS_EXP = [(0, 0), (1, 0), (0, 1), (1, 1)]
BASIS_CP = [CP_ONE, BV, XV, BV*XV]
GLOBAL_COLUMNS = []
for i in range(16):
    for j in range(4):
        tick()
        numerator = BASIS_CP[j]*NUM[i]
        assert BRat(numerator) == BRat(DEN[i])*BRat(BASIS_CP[j])*VALUES[i]
        GLOBAL_COLUMNS.append((i, j, numerator, DEN[i]))
        STAT["globalInputColumns"] += 1
assert len(GLOBAL_COLUMNS) == 64

def clear_raw_to_num(raw_tags, label):
    """Positive clearing only; every resulting parameter factor is old-paid."""
    ratios = [BRat(raw_tags[i])/BRat(DEN[i]) for i in range(15)]
    common = UO
    for i, ratio in enumerate(ratios):
        d0 = cp_to_u(ratio.d)
        paid_poly(d0, label+"_den_"+str(i))
        common = ulcm(common, d0)
    ordinary = [cexact(u_to_cp(common)*ratio.n, ratio.d) for ratio in ratios]
    for i in range(15):
        assert BRat(ordinary[i])*BRat(DEN[i]) == BRat(u_to_cp(common))*raw_tags[i]
    paid_poly(common, label+"_common")
    return common, ordinary

OLD_CLEAR, OLD_TAGS = clear_raw_to_num(PMATH_TAG, "old_Pmath_original")
OLD_LITERAL = u_to_cp(OLD_CLEAR*PMATH)
assert sum((OLD_TAGS[i]*NUM[i] for i in range(15)), CP_ZERO) == OLD_LITERAL
assert laurent_raw_sum([BRat(OLD_TAGS[i]*DEN[i]) for i in range(15)]) == KL(OLD_LITERAL)
STAT["actualNumDenRawReturns"] += 1

emit("ALL_FIFTEEN_ACTUAL_LAURENT_VALUES_SIXTEEN_ROWS_AND_64_INPUT_COLUMNS",
     allLabels=ALL_LABELS, originalKappaPowers=WEIGHTS,
     originalValues=[{"i": i, "label": ALL_LABELS[i],
                      "num": cprofile(NUM[i]), "den": cprofile(DEN[i])}
                     for i in range(16)],
     trueOddZeroIndices=[1, 6, 11], actualFEqualsFstarPlusRover2=True,
     actualE0Equals2eR=True, weightedDefinitionNotDiscarded=True,
     allGlobalColumnsFormed=64, q_b=cprofile(QB_NUM), q_B=cprofile(QX_NUM),
     trueQbDen=cprofile(QB_DEN), trueQBDen=cprofile(QX_DEN),
     modelBridgesToActualFifteenReturned=4,
     fixedOldSupport=uprofile(SOLD), explicitPmath=uprofile(PMATH),
     oldOrdinaryClearing=uprofile(OLD_CLEAR),
     oldLiteral=uprofile(OLD_CLEAR*PMATH),
     noFieldStarted=True, noKappaSpecialization=True, statistics=dict(STAT))

# One complete QQ factorization, in a fixed degree/coefficient order.
factor_content, factor_pairs = PMATH.factor(monic=True)
assert factor_content
FACTORS = [(factor, int(multiplicity)) for factor, multiplicity in factor_pairs]
FACTORS.sort(key=lambda item: (
    int(item[0].degree()),
    tuple(str(item[0][j]) for j in range(int(item[0].degree())+1))))
factor_back = poly(factor_content)
for factor, multiplicity in FACTORS:
    tick()
    assert factor and int(factor.degree()) >= 1 and multiplicity >= 1
    assert factor[int(factor.degree())] == 1
    factor_back = factor_back*(factor**multiplicity)
assert factor_back == PMATH
STAT["fullQQFactorizations"] += 1
STAT["factorBackProducts"] += 1
coefficient_payload = {
    "Pmath": [str(PMATH[j]) for j in range(int(PMATH.degree())+1)],
    "factors": [
        {"index": i, "multiplicity": multiplicity,
         "coefficients": [str(factor[j]) for j in range(int(factor.degree())+1)]}
        for i, (factor, multiplicity) in enumerate(FACTORS)]}
payload_bytes = len(json.dumps(coefficient_payload, separators=(",", ":")).encode())
emit("COMPLETE_PMATH_QQ_FACTORIZATION_ORIGINAL_MULTIPLICITIES",
     Pmath=uprofile(PMATH), content=str(factor_content),
     factors=[{"index": i, "multiplicity": multiplicity, **uprofile(factor)}
              for i, (factor, multiplicity) in enumerate(FACTORS)],
     fullProductReturned=True, originalMultiplicitiesRetained=True,
     coefficients=coefficient_payload if payload_bytes <= 16384 else None,
     coefficientPayloadBytes=payload_bytes,
     coefficientPayloadLimit=16384, noRootOrEmbeddingSelected=True,
     statistics=dict(STAT))

FIELD_MODULUS = None
FIELD_INDEX = None
FIELD_INV_CACHE = {}
ALL_INVERSE_WITNESSES = []
ALL_MODULUS_RETURNS = []
ALL_FIELD_COLUMN_RETURNS = []
ALL_FIELD_QUOTIENTS = []
ALL_UNRESOLVED_THICK_RETURNS = []

def field_reduce(value):
    assert FIELD_MODULUS is not None
    return udivrem(value, FIELD_MODULUS)[1]

def field_inverse(value):
    value = field_reduce(value)
    assert value
    key = str(value)
    if key in FIELD_INV_CACHE:
        return FIELD_INV_CACHE[key]
    r0, r1 = value, FIELD_MODULUS
    s0, s1 = UO, UZ
    t0, t1 = UZ, UO
    while r1:
        quotient, remainder = udivrem(r0, r1)
        r0, r1 = r1, remainder
        s0, s1 = s1, s0-quotient*s1
        t0, t1 = t1, t0-quotient*t1
    assert int(r0.degree()) == 0 and r0[0]
    scale = fmpq(1)/r0[0]
    s0, t0 = s0*scale, t0*scale
    assert s0*value+t0*FIELD_MODULUS == UO
    inverse = field_reduce(s0)
    q_inverse, rem_inverse = udivrem(inverse*value-UO, FIELD_MODULUS)
    assert not rem_inverse
    assert inverse*value-FIELD_MODULUS*q_inverse == UO
    witness = {
        "field": FIELD_INDEX, "modulus": FIELD_MODULUS, "value": value,
        "bezoutS": s0, "bezoutT": t0, "inverse": inverse,
        "reducedInverseCofactor": -q_inverse}
    ALL_INVERSE_WITNESSES.append(witness)
    FIELD_INV_CACHE[key] = inverse
    STAT["fieldInverses"] += 1
    return inverse

class CF:
    """An entire exact field QQ[m]/phi; all conjugates are retained."""
    def __init__(self, value=0):
        self.v = value.v if isinstance(value, CF) else field_reduce(poly(value))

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
        return CF(self.v*field_inverse(other.v))

    def __rtruediv__(self, other):
        return CF(other)/self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result, base = CF(1), self
        while power:
            if power & 1:
                result = result*base
            power //= 2
            if power:
                base = base*base
        return result

    def __eq__(self, other):
        return self.v == CF(other).v

def fclean(value):
    return {tuple(map(int, exponent)): CF(coefficient)
            for exponent, coefficient in value.items() if CF(coefficient)}

def fconstant(value):
    value = CF(value)
    return {(0, 0): value} if value else {}

def fmonomial(exponent, coefficient=1):
    coefficient = CF(coefficient)
    return {tuple(exponent): coefficient} if coefficient else {}

def fadd(left, right):
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, CF())+coefficient
    return fclean(result)

def fneg(value):
    return {exponent: -coefficient for exponent, coefficient in value.items()}

def fsub(left, right):
    return fadd(left, fneg(right))

def fscale(value, scalar):
    scalar = CF(scalar)
    return fclean({exponent: coefficient*scalar
                   for exponent, coefficient in value.items()})

def fmul(left, right):
    tick()
    result = {}
    for (i, j), a0 in left.items():
        for (k, l), b0 in right.items():
            exponent = (i+k, j+l)
            result[exponent] = result.get(exponent, CF())+a0*b0
    return fclean(result)

def fsum(values):
    result = {}
    for value in values:
        result = fadd(result, value)
    return result

def fequal(left, right):
    return not fsub(left, right)

def flift(value):
    data = {}
    for (i, j), coefficient in value.items():
        for k in range(int(coefficient.v.degree())+1):
            if coefficient.v[k]:
                data[(k, i, j)] = coefficient.v[k]
    return CTX.from_dict(data)

def fprofile(value):
    return cprofile(flift(value))

def cp_by_bB(value):
    groups = {}
    for exponent, coefficient in cp(value).to_dict().items():
        k, i, j = map(int, exponent)
        groups.setdefault((i, j), {})[k] = coefficient
    result = {}
    for exponent, data in groups.items():
        coefficients = [fmpq(0)]*(max(data)+1)
        for k, coefficient in data.items():
            coefficients[k] = coefficient
        result[exponent] = fmpq_poly(coefficients)
    return result

def full_modulus_cp(value, label):
    value = cp(value)
    quotient_data, remainder_data = {}, {}
    for (i, j), coefficient in cp_by_bB(value).items():
        quotient, remainder = udivrem(coefficient, FIELD_MODULUS)
        for k in range(int(quotient.degree())+1):
            if quotient[k]:
                quotient_data[(k, i, j)] = quotient[k]
        for k in range(int(remainder.degree())+1):
            if remainder[k]:
                remainder_data[(k, i, j)] = remainder[k]
    quotient = CTX.from_dict(quotient_data)
    remainder = CTX.from_dict(remainder_data)
    assert quotient*u_to_cp(FIELD_MODULUS)+remainder == value
    reduced = {exponent: CF(coefficient)
               for exponent, coefficient in cp_by_bB(remainder).items()}
    reduced = fclean(reduced)
    assert flift(reduced) == remainder
    ALL_MODULUS_RETURNS.append({
        "field": FIELD_INDEX, "label": label, "original": value,
        "quotient": quotient, "remainder": remainder,
        "modulus": FIELD_MODULUS})
    STAT["fieldModulusReturns"] += 1
    return reduced, quotient

def unresolved_thick_input_returns(factor, multiplicity, field_index):
    """Preserve all actual input remainders modulo the original phi^e."""
    modulus = factor**multiplicity
    inputs = [(NUM[i], "NUM_"+str(i)) for i in range(16)]
    inputs += [(DEN[i], "DEN_"+str(i)) for i in range(16)]
    inputs += [(SOLD_CP, "OLD_SUPPORT"), (QB_NUM, "QB_NUM"),
               (QB_DEN, "QB_DEN"), (QX_NUM, "QX_NUM"), (QX_DEN, "QX_DEN")]
    records = []
    for value, label in inputs:
        tick()
        qdata, rdata = {}, {}
        for (i, j), coefficient in cp_by_bB(value).items():
            quotient, remainder = udivrem(coefficient, modulus)
            for k in range(int(quotient.degree())+1):
                if quotient[k]:
                    qdata[(k, i, j)] = quotient[k]
            for k in range(int(remainder.degree())+1):
                if remainder[k]:
                    rdata[(k, i, j)] = remainder[k]
        quotient, remainder = CTX.from_dict(qdata), CTX.from_dict(rdata)
        assert quotient*u_to_cp(modulus)+remainder == value
        records.append({"label": label, "original": value,
                        "quotient": quotient, "remainder": remainder})
    assert len(records) == 37
    ALL_UNRESOLVED_THICK_RETURNS.append({
        "field": field_index, "originalMultiplicity": multiplicity,
        "modulus": modulus, "records": records})
    return records

def fscalar(value):
    assert all(exponent == (0, 0) for exponent in value)
    return value.get((0, 0), CF())

def f_from_vector(value):
    assert len(value) == 4
    return fclean({BASIS_EXP[j]: value[j] for j in range(4)})

def f_to_vector(value):
    assert all(exponent in BASIS_EXP for exponent in value)
    return [value.get(exponent, CF()) for exponent in BASIS_EXP]

def vec_add(left, right):
    return [left[i]+right[i] for i in range(len(left))]

def vec_sub(left, right):
    return [left[i]-right[i] for i in range(len(left))]

def vec_scale(value, scalar):
    return [CF(scalar)*entry for entry in value]

def vec_equal(left, right):
    return len(left) == len(right) and all(a0 == b0 for a0, b0 in zip(left, right))

def columns_sum(tags, columns):
    result = [CF() for _ in range(4)]
    for i, scalar in enumerate(tags):
        if scalar:
            result = vec_add(result, vec_scale(columns[i], scalar))
    return result

def reduce_two_monic(value, qb, qB):
    """Return the complete remainder and both ordinary model cofactors."""
    tick()
    original = fclean(value)
    remainder = dict(original)
    cb, cB = {}, {}
    assert qb.get((2, 0), CF()) == CF(1)
    assert qB.get((0, 2), CF()) == CF(1)
    assert all(j == 0 and i <= 2 for i, j in qb)
    assert all(i == 0 and j <= 2 for i, j in qB)
    while any(i >= 2 for i, j in remainder):
        exponent = max((i, j) for i, j in remainder if i >= 2)
        i, j = exponent
        term = fmonomial((i-2, j), remainder[exponent])
        remainder = fsub(remainder, fmul(term, qb))
        cb = fadd(cb, term)
    while any(j >= 2 for i, j in remainder):
        exponent = max(((j, i) for i, j in remainder if j >= 2))
        j, i = exponent
        term = fmonomial((i, j-2), remainder[(i, j)])
        remainder = fsub(remainder, fmul(term, qB))
        cB = fadd(cB, term)
    assert all(i <= 1 and j <= 1 for i, j in remainder)
    assert fequal(original, fadd(remainder, fadd(fmul(cb, qb), fmul(cB, qB))))
    STAT["fieldModelReductions"] += 1
    return remainder, cb, cB

# Actual polynomial leaves are retained throughout, not discarded after profiling.
DAG = []
DAG_RULES = []
BASE_VALUES = []
FIELD_RESULTS = []

def pnode(value):
    DAG.append(("polynomial", cp(value)))
    return len(DAG)-1

def addnode(nodes):
    nodes = tuple(nodes)
    assert all(isinstance(i, int) and 0 <= i < len(DAG) for i in nodes)
    DAG.append(("add", nodes))
    return len(DAG)-1

def mulnode(left, right):
    assert 0 <= left < len(DAG) and 0 <= right < len(DAG)
    DAG.append(("multiply", int(left), int(right)))
    return len(DAG)-1

def pownode(base, exponent):
    assert 0 <= base < len(DAG)
    assert isinstance(exponent, int) and exponent >= 0
    DAG.append(("power", int(base), int(exponent)))
    return len(DAG)-1

ZERO_NODE, ONE_NODE = pnode(CP_ZERO), pnode(CP_ONE)
NUM_NODES = [pnode(NUM[i]) for i in range(15)]
DEN_NODES = [pnode(DEN[i]) for i in range(15)]
OLD_TAG_NODES = [pnode(value) for value in OLD_TAGS]
OLD_UNIT_NODE = pnode(u_to_cp(OLD_CLEAR))
PMATH_NODE = pnode(u_to_cp(PMATH))
DAG_RULES.append({
    "kind": "expanded_old_Pmath_actual_fifteen",
    "tags": OLD_TAG_NODES, "num": NUM_NODES,
    "targetUnit": OLD_UNIT_NODE, "Pmath": PMATH_NODE,
    "actualDenominators": DEN_NODES, "kappaPowers": WEIGHTS})
ACC_TAGS = [ZERO_NODE for _ in range(15)]
ACC_COFACTOR, ACC_TARGET = ONE_NODE, ONE_NODE
CLOSED_PRODUCT, OPEN_PRODUCT = UO, UO
COMPLETE_FIELDS = 0

def base_into_original_multiplicity(base_tags, base_cofactor, base_target,
                                   factor, multiplicity, field_index, status):
    """Verified base, then full original power and product by finite DAG."""
    global ACC_TAGS, ACC_COFACTOR, ACC_TARGET, CLOSED_PRODUCT, COMPLETE_FIELDS
    tick()
    base_tags = [cp(value) for value in base_tags]
    base_cofactor, base_target = cp(base_cofactor), cp(base_target)
    assert len(base_tags) == 15
    phi_cp = u_to_cp(factor)
    assert (sum((base_tags[i]*NUM[i] for i in range(15)), CP_ZERO)
            +base_cofactor*phi_cp == base_target)
    paid_poly(cp_to_u(base_target), "field_"+str(field_index)+"_base_target")
    assert laurent_raw_sum([BRat(base_tags[i]*DEN[i]) for i in range(15)]) \
           +KL(base_cofactor*phi_cp) == KL(base_target)
    STAT["actualNumDenRawReturns"] += 1
    base_record = {
        "field": field_index, "factor": factor, "multiplicity": multiplicity,
        "tags": base_tags, "cofactor": base_cofactor, "target": base_target,
        "status": status}
    BASE_VALUES.append(base_record)
    tag_nodes = [pnode(value) for value in base_tags]
    cofactor_node, target_node, phi_node = (
        pnode(base_cofactor), pnode(base_target), pnode(phi_cp))
    DAG_RULES.append({
        "kind": "expanded_actual_fifteen_base",
        "field": field_index, "tags": tag_nodes, "cofactor": cofactor_node,
        "factor": phi_node, "target": target_node, "num": NUM_NODES,
        "actualDenominators": DEN_NODES, "kappaPowers": WEIGHTS})
    STAT["expandedBases"] += 1
    emit("FIELD_EXPANDED_ACTUAL_FIFTEEN_ORDINARY_BASE",
         field=field_index, status=status, factor=uprofile(factor),
         originalMultiplicity=multiplicity, target=cprofile(base_target),
         cofactor=cprofile(base_cofactor),
         allFifteenMultipliers=[
             {"index": i, "label": LABELS[i], "numMultiplier": cprofile(base_tags[i]),
              "actualRawMultiplier": cprofile(base_tags[i]*DEN[i]),
              "kappaPower": WEIGHTS[i]} for i in range(15)],
         completeNumDenAndFormalKappaReturned=True, statistics=dict(STAT))

    phi_times_cofactor = mulnode(phi_node, cofactor_node)
    geometric_node = addnode([
        mulnode(pownode(target_node, multiplicity-1-j),
                pownode(phi_times_cofactor, j))
        for j in range(multiplicity)])
    thick_tags = [mulnode(node, geometric_node) for node in tag_nodes]
    thick_cofactor = pownode(cofactor_node, multiplicity)
    thick_target = pownode(target_node, multiplicity)
    phi_power = factor**multiplicity
    phi_power_node = pnode(u_to_cp(phi_power))
    DAG_RULES.append({
        "kind": "finite_original_multiplicity_difference_of_powers",
        "field": field_index, "originalMultiplicity": multiplicity,
        "baseTags": tag_nodes, "baseCofactor": cofactor_node,
        "baseTarget": target_node, "factor": phi_node,
        "geometricSum": geometric_node,
        "thickTags": thick_tags, "thickCofactor": thick_cofactor,
        "thickTarget": thick_target, "factorPower": phi_power_node})
    STAT["multiplicityReturns"] += 1

    previous_product = CLOSED_PRODUCT
    previous_product_node = pnode(u_to_cp(previous_product))
    previous_tags = list(ACC_TAGS)
    previous_cofactor, previous_target = ACC_COFACTOR, ACC_TARGET
    joint_cofactor = mulnode(previous_cofactor, previous_product_node)
    ACC_TAGS = [
        addnode([mulnode(thick_target, previous_tags[i]),
                 mulnode(joint_cofactor, thick_tags[i])])
        for i in range(15)]
    ACC_COFACTOR = mulnode(previous_cofactor, thick_cofactor)
    ACC_TARGET = mulnode(previous_target, thick_target)
    CLOSED_PRODUCT = previous_product*phi_power
    DAG_RULES.append({
        "kind": "ordinary_closed_factor_product",
        "field": field_index, "previousTags": previous_tags,
        "previousCofactor": previous_cofactor, "previousTarget": previous_target,
        "previousProduct": previous_product_node,
        "newTags": thick_tags, "newCofactor": thick_cofactor,
        "newTarget": thick_target, "newFactorPower": phi_power_node,
        "tags": list(ACC_TAGS), "cofactor": ACC_COFACTOR,
        "target": ACC_TARGET, "product": pnode(u_to_cp(CLOSED_PRODUCT))})
    STAT["closedProductReturns"] += 1
    COMPLETE_FIELDS += 1
    FIELD_RESULTS.append({
        "field": field_index, "status": status,
        "factor": uprofile(factor), "originalMultiplicity": multiplicity,
        "ordinaryBaseTarget": cprofile(base_target),
        "baseNonzeroLabels": [LABELS[i] for i, value in enumerate(base_tags) if value]})
    emit("FIELD_ORIGINAL_MULTIPLICITY_AND_COMPLETE_CLOSED_PRODUCT_RETURNED",
         field=field_index, originalMultiplicity=multiplicity,
         closedProduct=uprofile(CLOSED_PRODUCT), openProduct=uprofile(OPEN_PRODUCT),
         baseTargetIsOldPaid=True, fullFiniteDAGNodes=len(DAG),
         fullFiniteDAGRules=len(DAG_RULES),
         noExpandedThickMultiplierClaim=True, statistics=dict(STAT))

def quotient_return(pivots, columns, qb, qB, field_index):
    """The complete four-dimensional quotient, only after target 1 fails."""
    def project(value):
        value = list(value)
        for row in sorted(pivots):
            coefficient = value[row]
            if coefficient:
                value = vec_sub(value, vec_scale(pivots[row][0], coefficient))
        return value
    retained = [j for j in range(4) if j not in pivots]
    assert retained
    multiplication = []
    for generator in [(1, 0), (0, 1)]:
        operator = []
        for exponent in BASIS_EXP:
            term = fmonomial((generator[0]+exponent[0], generator[1]+exponent[1]))
            rem, _, _ = reduce_two_monic(term, qb, qB)
            operator.append(f_to_vector(rem))
        multiplication.append(operator)
    def apply(operator, value):
        result = [CF() for _ in range(4)]
        for j in range(4):
            if value[j]:
                result = vec_add(result, vec_scale(operator[j], value[j]))
        return result
    for operator in multiplication:
        for row in sorted(pivots):
            assert all(not c for c in project(apply(operator, pivots[row][0])))
    assert all(all(not c for c in project(column)) for column in columns)
    qmatrices = []
    for operator in multiplication:
        qcols = []
        for j in retained:
            unit = [CF(1) if k == j else CF() for k in range(4)]
            image = project(apply(operator, unit))
            qcols.append([image[k] for k in retained])
        qmatrices.append(qcols)
    def qapply(operator, value):
        result = [CF() for _ in retained]
        for j, coefficient in enumerate(value):
            if coefficient:
                result = vec_add(result, vec_scale(operator[j], coefficient))
        return result
    qb_linear = qb.get((1, 0), CF())
    qb_constant = qb.get((0, 0), CF())
    qB_linear = qB.get((0, 1), CF())
    qB_constant = qB.get((0, 0), CF())
    for j in range(len(retained)):
        unit = [CF(1) if k == j else CF() for k in range(len(retained))]
        mb = qapply(qmatrices[0], unit)
        mB = qapply(qmatrices[1], unit)
        assert vec_equal(qapply(qmatrices[0], mB), qapply(qmatrices[1], mb))
        relb = vec_add(qapply(qmatrices[0], mb),
                       vec_add(vec_scale(mb, qb_linear), vec_scale(unit, qb_constant)))
        relB = vec_add(qapply(qmatrices[1], mB),
                       vec_add(vec_scale(mB, qB_linear), vec_scale(unit, qB_constant)))
        assert all(not value for value in relb+relB)
    unit_projection = project([CF(1), CF(), CF(), CF()])
    assert any(unit_projection)
    record = {
        "field": field_index, "modulus": FIELD_MODULUS,
        "dimension": len(retained), "retainedBasisIndices": retained,
        "pivots": {r: ([c.v for c in pivots[r][0]], [c.v for c in pivots[r][1]])
                   for r in pivots},
        "unit": [unit_projection[j].v for j in retained],
        "multiplicationBybAndB": [
            [[entry.v for entry in col] for col in op] for op in qmatrices]}
    ALL_FIELD_QUOTIENTS.append(record)
    STAT["properQuotientReturns"] += 1
    return record

for field_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_INDEX, FIELD_MODULUS = field_index, factor
    FIELD_INV_CACHE = {}
    factor_power = factor**multiplicity
    modulus_before = STAT["fieldModulusReturns"]
    FN, FD, NCOF, DCOF = [], [], [], []
    for i in range(16):
        reduced, cofactor = full_modulus_cp(NUM[i], "NUM_"+str(i))
        FN.append(reduced)
        NCOF.append(cofactor)
        reduced, cofactor = full_modulus_cp(DEN[i], "DEN_"+str(i))
        FD.append(reduced)
        DCOF.append(cofactor)
    FS, SCOF = full_modulus_cp(SOLD_CP, "OLD_SUPPORT")
    FQB_NUM, QB_NCOF = full_modulus_cp(QB_NUM, "QB_NUM")
    FQB_DEN, QB_DCOF = full_modulus_cp(QB_DEN, "QB_DEN")
    FQX_NUM, QX_NCOF = full_modulus_cp(QX_NUM, "QX_NUM")
    FQX_DEN, QX_DCOF = full_modulus_cp(QX_DEN, "QX_DEN")
    assert STAT["fieldModulusReturns"]-modulus_before == 37
    emit("FIELD_ALL_ACTUAL_INPUTS_AND_37_ORDINARY_MODULUS_RETURNS",
         field=field_index, factor=uprofile(factor), multiplicity=multiplicity,
         actualSourceLabels=ALL_LABELS,
         allOriginalNumDenAndDefinition=[
             {"index": i, "num": fprofile(FN[i]), "den": fprofile(FD[i]),
              "numCofactor": cprofile(NCOF[i]), "denCofactor": cprofile(DCOF[i])}
             for i in range(16)],
         support=fprofile(FS), supportCofactor=cprofile(SCOF),
         modelNumerators=[fprofile(FQB_NUM), fprofile(FQX_NUM)],
         modelDenominators=[fprofile(FQB_DEN), fprofile(FQX_DEN)],
         wholeFieldInputsReturned=37, noMatrixConstructedYet=True,
         statistics=dict(STAT))

    if not FS:
        # The complete support-zero component has an ordinary exclusion.
        # No monic algebra containing an undefined coefficient is constructed.
        support_quotient = uexact(SOLD, factor)
        assert u_to_cp(support_quotient) == SCOF
        assert not flift(FS)
        STAT["supportClosedFields"] += 1
        base_into_original_multiplicity(
            [CP_ZERO for _ in range(15)], u_to_cp(support_quotient), SOLD_CP,
            factor, multiplicity, field_index, "OLD_SUPPORT_ENTIRE_COMPONENT_EXCLUSION")
        continue

    # All inverse coefficients have an explicit QQ[m] Bezout witness.
    assert fscalar(FS)
    assert all(fscalar(value) for value in FD)
    qb_den = fscalar(FQB_DEN)
    qB_den = fscalar(FQX_DEN)
    assert qb_den and qB_den
    fqb = fscale(FQB_NUM, CF(1)/qb_den)
    fqB = fscale(FQX_NUM, CF(1)/qB_den)
    assert fqb.get((2, 0), CF()) == CF(1)
    assert fqB.get((0, 2), CF()) == CF(1)

    columns, reductions, origins = [], [], []
    column_before = STAT["fieldColumns"]
    for i in range(16):
        for j, exponent in enumerate(BASIS_EXP):
            tick()
            origin = fmul(fmonomial(exponent), FN[i])
            assert (flift(origin)+BASIS_CP[j]*NCOF[i]*u_to_cp(factor)
                    == GLOBAL_COLUMNS[4*i+j][2])
            rem, cb0, cB0 = reduce_two_monic(origin, fqb, fqB)
            columns.append(f_to_vector(rem))
            reductions.append((cb0, cB0))
            origins.append(origin)
            STAT["fieldColumns"] += 1
    assert len(columns) == 64 and STAT["fieldColumns"]-column_before == 64
    emit("FIELD_ALL_64_COLUMNS_AND_BOTH_MONIC_MODEL_COFACTORS_RETURNED",
         field=field_index, fixedBasis=["1", "b", "B", "bB"],
         sourceCount=16, actualColumnCount=64,
         columnOrder=[{"column": 4*i+j, "source": i, "basis": j}
                      for i in range(16) for j in range(4)],
         columnProfiles=[fprofile(f_from_vector(value)) for value in columns],
         noGaussianScanYet=True, noKappaSpecialization=True,
         wholeBothQuadraticFibresRetained=True, statistics=dict(STAT))

    pivots = {}
    scans_before = STAT["fieldScans"]
    for column_index in range(64):
        tick()
        residual = list(columns[column_index])
        representation = [CF(1) if j == column_index else CF() for j in range(64)]
        for row in sorted(pivots):
            coefficient = residual[row]
            if coefficient:
                residual = vec_sub(residual, vec_scale(pivots[row][0], coefficient))
                representation = vec_sub(
                    representation, vec_scale(pivots[row][1], coefficient))
        assert vec_equal(columns_sum(representation, columns), residual)
        STAT["fieldColumnTagReturns"] += 1
        if any(residual):
            row = next(j for j, coefficient in enumerate(residual) if coefficient)
            assert row not in pivots
            inverse = CF(1)/residual[row]
            residual = vec_scale(residual, inverse)
            representation = vec_scale(representation, inverse)
            assert residual[row] == CF(1)
            assert all(not residual[j] for j in range(row))
            assert vec_equal(columns_sum(representation, columns), residual)
            pivots[row] = (residual, representation)
        ALL_FIELD_COLUMN_RETURNS.append({
            "field": field_index, "column": column_index,
            "residual": [c.v for c in residual],
            "all64Tags": [c.v for c in representation]})
        STAT["fieldScans"] += 1
    assert STAT["fieldScans"]-scans_before == 64

    target = [CF(1), CF(), CF(), CF()]
    remainder = list(target)
    solution = [CF() for _ in range(64)]
    for row in sorted(pivots):
        coefficient = remainder[row]
        if coefficient:
            remainder = vec_sub(remainder, vec_scale(pivots[row][0], coefficient))
            solution = vec_add(solution, vec_scale(pivots[row][1], coefficient))
    assert vec_equal(vec_add(columns_sum(solution, columns), remainder), target)
    STAT["fieldTargetAttempts"] += 1
    member = not any(remainder)
    emit("FIELD_ALL_64_FIXED_SCANS_AND_SINGLE_LITERAL_ONE_TARGET",
         field=field_index, rank=len(pivots), pivots=sorted(pivots),
         fixedTarget="1", member=member,
         nonzeroSolutionColumns=[j for j, value in enumerate(solution) if value],
         targetRemainder=fprofile(f_from_vector(remainder)),
         all64ColumnsScanned=True, noAlternativeTarget=True,
         inverseWitnessCount=sum(w["field"] == field_index for w in ALL_INVERSE_WITNESSES),
         statistics=dict(STAT))

    if not member:
        quotient_record = quotient_return(pivots, columns, fqb, fqB, field_index)
        thick_records = unresolved_thick_input_returns(factor, multiplicity, field_index)
        OPEN_PRODUCT = OPEN_PRODUCT*factor_power
        FIELD_RESULTS.append({
            "field": field_index, "status": "PROPER_COMPLETE_FOUR_DIMENSIONAL_NECESSARY_QUOTIENT",
            "factor": uprofile(factor), "originalMultiplicity": multiplicity,
            "quotientDimensionOverWholeField": quotient_record["dimension"]})
        emit("FIELD_WHOLE_PROPER_QUOTIENT_RETAINED_WITH_ORIGINAL_MULTIPLICITY",
             field=field_index, originalMultiplicity=multiplicity,
             quotientDimensionOverField=quotient_record["dimension"],
             quotientBasisIndices=quotient_record["retainedBasisIndices"],
             quotientUnit=[uprofile(v) for v in quotient_record["unit"]],
             quotientMultiplication=[
                 [[uprofile(v) for v in col] for col in op]
                 for op in quotient_record["multiplicationBybAndB"]],
             openProduct=uprofile(OPEN_PRODUCT),
             unresolvedOriginalFactorPower=uprofile(factor_power),
             completeOriginalThicknessInputReturns=[
                 {"label": value["label"], "remainder": cprofile(value["remainder"]),
                  "modulusCofactor": cprofile(value["quotient"])}
                 for value in thick_records],
             reducedFieldQuotientComputed=True,
             originalThickQuotientNotClaimed=True,
             noPhysicalExistenceClaim=True, noSubtargetOrRootSearch=True,
             allFifteenOriginalSourcesAndDefinitionRetained=True,
             statistics=dict(STAT))
        continue

    assert len(pivots) == 4
    source_field_tags = [{} for _ in range(16)]
    q_b_field_tag, q_B_field_tag = {}, {}
    for column_index, coefficient in enumerate(solution):
        if not coefficient:
            continue
        i, j, _, _ = GLOBAL_COLUMNS[column_index]
        source_field_tags[i] = fadd(
            source_field_tags[i], fmonomial(BASIS_EXP[j], coefficient))
        q_b_field_tag = fsub(
            q_b_field_tag, fscale(reductions[column_index][0], coefficient))
        q_B_field_tag = fsub(
            q_B_field_tag, fscale(reductions[column_index][1], coefficient))
    field_return = fsum(
        fmul(source_field_tags[i], FN[i]) for i in range(16))
    field_return = fadd(field_return, fmul(q_b_field_tag, fqb))
    field_return = fadd(field_return, fmul(q_B_field_tag, fqB))
    assert fequal(field_return, fconstant(1))

    # Replace the two monic relations by their actual cleared polynomial forms.
    q_b_num_tag = fscale(q_b_field_tag, CF(1)/qb_den)
    q_B_num_tag = fscale(q_B_field_tag, CF(1)/qB_den)
    A16 = [flift(value) for value in source_field_tags]
    B_b, B_B = flift(q_b_num_tag), flift(q_B_num_tag)
    lifted_sum = sum((A16[i]*NUM[i] for i in range(16)), CP_ZERO)
    lifted_sum = lifted_sum+B_b*QB_NUM+B_B*QX_NUM
    residue, modulus_cofactor = full_modulus_cp(CP_ONE-lifted_sum, "BASE_DIFFERENCE")
    assert not residue
    assert lifted_sum+u_to_cp(factor)*modulus_cofactor == CP_ONE

    # Actual R_M, q_b and q_B are eliminated to the original fifteen rows.
    base_raw_tags = [BRat(A16[i]*DEN[i]) for i in range(15)]
    base_raw_tags = tags_add(
        base_raw_tags, tags_scale(R_TAG, BRat(A16[15]*DEN[15])))
    base_raw_tags = tags_add(
        base_raw_tags, tags_scale(QB_TAG, BRat(B_b*QB_DEN)))
    base_raw_tags = tags_add(
        base_raw_tags, tags_scale(QX_TAG, BRat(B_B*QX_DEN)))
    eqr(raw_sum(base_raw_tags)+BRat(u_to_cp(factor)*modulus_cofactor), 1)
    assert laurent_raw_sum(base_raw_tags)+KL(u_to_cp(factor)*modulus_cofactor) == KL(1)
    base_clear, base_tags = clear_raw_to_num(
        base_raw_tags, "field_"+str(field_index)+"_actual_return")
    base_target = u_to_cp(base_clear)
    base_cofactor = base_target*modulus_cofactor
    assert (sum((base_tags[i]*NUM[i] for i in range(15)), CP_ZERO)
            +u_to_cp(factor)*base_cofactor == base_target)
    base_into_original_multiplicity(
        base_tags, base_cofactor, base_target,
        factor, multiplicity, field_index, "COMPLETE_FOUR_DIMENSIONAL_TARGET_ONE_MEMBER")

assert poly(factor_content)*CLOSED_PRODUCT*OPEN_PRODUCT == PMATH
assert COMPLETE_FIELDS+len(ALL_FIELD_QUOTIENTS) == len(FACTORS)
assert STAT["fieldTargetAttempts"]+STAT["supportClosedFields"] == len(FACTORS)
assert STAT["fieldScans"] == 64*STAT["fieldTargetAttempts"]
assert STAT["fieldColumns"] == 64*STAT["fieldTargetAttempts"]

# Pure ordinary final substitution of Pmath; no second factorization or target.
open_node = pnode(u_to_cp(OPEN_PRODUCT))
old_times_open = mulnode(OLD_UNIT_NODE, open_node)
content_inverse = pnode(CP_ONE/factor_content)
cofactor_over_content = mulnode(ACC_COFACTOR, content_inverse)
FINAL_NUM_TAGS = [
    addnode([mulnode(old_times_open, ACC_TAGS[i]),
             mulnode(cofactor_over_content, OLD_TAG_NODES[i])])
    for i in range(15)]
FINAL_TARGET = mulnode(old_times_open, ACC_TARGET)
DAG_RULES.append({
    "kind": "substitute_complete_original_Pmath_identity",
    "factorContent": str(factor_content),
    "Pmath": PMATH_NODE, "closedProduct": pnode(u_to_cp(CLOSED_PRODUCT)),
    "openProduct": open_node, "oldUnit": OLD_UNIT_NODE,
    "oldTags": OLD_TAG_NODES, "accTags": ACC_TAGS,
    "accCofactor": ACC_COFACTOR, "accTarget": ACC_TARGET,
    "finalTags": FINAL_NUM_TAGS, "target": FINAL_TARGET})
DAG.append(("old_unit_kappa", 1))
KAPPA_NODE = len(DAG)-1
FINAL_RAW_TAGS = []
for i in range(15):
    node = mulnode(FINAL_NUM_TAGS[i], DEN_NODES[i])
    if WEIGHTS[i]:
        node = mulnode(node, KAPPA_NODE)
    FINAL_RAW_TAGS.append(node)
DAG_RULES.append({
    "kind": "all_fifteen_actual_DEN_and_formal_Laurent_kappa",
    "numTags": FINAL_NUM_TAGS, "actualRawTags": FINAL_RAW_TAGS,
    "denominators": DEN_NODES, "kappaPowers": WEIGHTS,
    "target": FINAL_TARGET, "originalLabels": LABELS})

def node_record(index, node):
    if node[0] == "polynomial":
        return {"id": index, "op": "polynomial", "profile": cprofile(node[1])}
    if node[0] == "add":
        return {"id": index, "op": "add", "inputs": list(node[1])}
    if node[0] == "multiply":
        return {"id": index, "op": "multiply", "left": node[1], "right": node[2]}
    if node[0] == "power":
        return {"id": index, "op": "power", "base": node[1], "exponent": node[2]}
    assert node[0] == "old_unit_kappa"
    return {"id": index, "op": "old_unit_kappa", "exponent": node[1]}

dag_metadata = {
    "nodes": [node_record(i, node) for i, node in enumerate(DAG)],
    "rules": DAG_RULES, "allActualLeavesRetainedInMemory": True,
    "originalRawTags": FINAL_RAW_TAGS, "target": FINAL_TARGET}
dag_bytes = json.dumps(dag_metadata, sort_keys=True, separators=(",", ":")).encode()
inverse_metadata = [
    {"field": witness["field"], "modulus": uprofile(witness["modulus"]),
     "value": uprofile(witness["value"]),
     "bezoutS": uprofile(witness["bezoutS"]),
     "bezoutT": uprofile(witness["bezoutT"]),
     "inverse": uprofile(witness["inverse"]),
     "reducedInverseCofactor": uprofile(witness["reducedInverseCofactor"])}
    for witness in ALL_INVERSE_WITNESSES]
inverse_bytes = json.dumps(inverse_metadata, sort_keys=True, separators=(",", ":")).encode()
paid_metadata = [
    {"label": item["label"], "value": uprofile(item["value"]),
     "steps": [{"current": uprofile(step[0]), "oldCommon": uprofile(step[1]),
                "quotient": uprofile(step[2])} for step in item["steps"]]}
    for item in PAID_RETURNS]
paid_bytes = json.dumps(paid_metadata, sort_keys=True, separators=(",", ":")).encode()
entire_closed = OPEN_PRODUCT == UO
emit("FINAL_ENTIRE_DELTA_ZERO_ORDINARY_UNIT" if entire_closed
     else "FINAL_EXACT_OPEN_FACTOR_NECESSARY_FOUR_DIMENSIONAL_QUOTIENTS",
     entireDeltaZeroClosed=entire_closed,
     Pmath=uprofile(PMATH), fullFactorContent=str(factor_content),
     fieldResults=FIELD_RESULTS, closedProduct=uprofile(CLOSED_PRODUCT),
     openProduct=uprofile(OPEN_PRODUCT),
     oldActualClearingUnit=uprofile(OLD_CLEAR),
     literalTarget="OLD_CLEAR*Fopen*product(base_old_paid_target^original_multiplicity)",
     originalFifteenLabels=LABELS, actualKappaWeightPowers=WEIGHTS,
     fullOrdinaryDAG=dag_metadata,
     fullOrdinaryDAGSha256=hashlib.sha256(dag_bytes).hexdigest(),
     allFieldInverseWitnessCount=len(ALL_INVERSE_WITNESSES),
     allFieldInverseWitnessProfiles=inverse_metadata,
     allFieldInverseWitnessSha256=hashlib.sha256(inverse_bytes).hexdigest(),
     oldSupportPaymentProfiles=paid_metadata,
     oldSupportPaymentSha256=hashlib.sha256(paid_bytes).hexdigest(),
     expandedBaseCount=len(BASE_VALUES), originalMultiplicityCount=COMPLETE_FIELDS,
     completeInputModulusCount=len(ALL_MODULUS_RETURNS),
     completeColumnTagCount=len(ALL_FIELD_COLUMN_RETURNS),
     properNecessaryQuotientCount=len(ALL_FIELD_QUOTIENTS),
     unresolvedOriginalThicknessInputCount=len(ALL_UNRESOLVED_THICK_RETURNS),
     expandedBasesActuallyMultipliedBack=True,
     thickAndGlobalMultipliersAreCompleteFiniteDAG=True,
     noClaimOfExpandedGlobalHighDegreeTags=True,
     physicalFiniteDifferencesAreTheInputProofLayer=True,
     noPhysicalPositionOrFullISPConclusion=True,
     noAlternativeTargetOrRestart=True, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL, 0)
