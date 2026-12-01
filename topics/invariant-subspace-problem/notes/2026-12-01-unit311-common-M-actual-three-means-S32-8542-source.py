# R150 common-M actual three means: one fixed 32-dimensional ordinary input.
# Author: Astra-ISP-8542378f-20261127 / literature_deddens, with root.
# AI-assisted GPT-6 Astra Pro. 2026-12-01 UTC.
# This file is a static specification until root registers its exact bytes.
# No previous FIRST, timeout tail, or success is replayed by this file.
import time
START = time.monotonic()
import signal
import resource
import sys
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
INNER_SECONDS = 900.0
MEMORY_BYTES = 6 * 1024 * 1024 * 1024
resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
signal.setitimer(signal.ITIMER_REAL, max(0.001, INNER_SECONDS - (time.monotonic() - START)))
import json
import hashlib
import math
from fractions import Fraction

CHECKS = 0
PHASES = []
def require(condition, label):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(label)

def event(phase, **data):
    row = {"phase": phase, "elapsed_seconds": time.monotonic() - START,
           "checks": CHECKS}
    row.update(data)
    PHASES.append(row)
    print(json.dumps(row, sort_keys=True, separators=(",", ":")), flush=True)

def fq(value):
    return value if isinstance(value, Fraction) else Fraction(value)

class Poly:
    __slots__ = ("n", "terms")
    def __init__(self, n, terms=None):
        self.n = n
        clean = {}
        if terms:
            for exponent, coefficient in terms.items():
                exponent = tuple(exponent)
                coefficient = fq(coefficient)
                if len(exponent) != n or min(exponent, default=0) < 0:
                    raise ValueError("invalid polynomial exponent")
                if coefficient:
                    clean[exponent] = clean.get(exponent, Fraction(0)) + coefficient
            clean = {e: c for e, c in clean.items() if c}
        self.terms = clean
    @staticmethod
    def scalar(n, value):
        value = fq(value)
        return Poly(n, {(0,) * n: value}) if value else Poly(n)
    @staticmethod
    def variable(n, index):
        exponent = [0] * n
        exponent[index] = 1
        return Poly(n, {tuple(exponent): 1})
    def coerce(self, other):
        if isinstance(other, Poly):
            if other.n != self.n:
                raise ValueError("different polynomial rings")
            return other
        return Poly.scalar(self.n, other)
    def __bool__(self):
        return bool(self.terms)
    def __neg__(self):
        return Poly(self.n, {e: -c for e, c in self.terms.items()})
    def __add__(self, other):
        other = self.coerce(other)
        result = self.terms.copy()
        for e, c in other.terms.items():
            result[e] = result.get(e, Fraction(0)) + c
            if not result[e]:
                del result[e]
        return Poly(self.n, result)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-self.coerce(other))
    def __rsub__(self, other):
        return self.coerce(other) - self
    def __mul__(self, other):
        other = self.coerce(other)
        result = {}
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                exponent = tuple(e[i] + f[i] for i in range(self.n))
                result[exponent] = result.get(exponent, Fraction(0)) + c * d
        return Poly(self.n, result)
    __rmul__ = __mul__
    def __truediv__(self, other):
        if isinstance(other, Poly):
            raise TypeError("only a nonzero rational constant may be divided here")
        other = fq(other)
        if not other:
            raise ZeroDivisionError()
        return Poly(self.n, {e: c / other for e, c in self.terms.items()})
    def __pow__(self, exponent):
        if not isinstance(exponent, int) or exponent < 0:
            raise ValueError("nonnegative integer power required")
        result = Poly.scalar(self.n, 1)
        base = self
        while exponent:
            if exponent & 1:
                result = result * base
            exponent //= 2
            if exponent:
                base = base * base
        return result
    def __eq__(self, other):
        try:
            other = self.coerce(other)
        except (TypeError, ValueError):
            return False
        return self.terms == other.terms
    def degree(self, variable=None):
        if not self:
            return -1
        if variable is None:
            return max(sum(e) for e in self.terms)
        return max(e[variable] for e in self.terms)
    def coefficient(self, exponent):
        return self.terms.get(tuple(exponent), Fraction(0))
    def pack(self):
        return [[list(e), c.numerator, c.denominator]
                for e, c in sorted(self.terms.items())]

def psum(items, n):
    result = Poly(n)
    for item in items:
        result = result + item
    return result

def scalar_pack(value):
    value = fq(value)
    return [value.numerator, value.denominator]

def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")

INPUT_BYTES = sys.stdin.buffer.read()
INPUT = json.loads(INPUT_BYTES.decode("utf-8"))
require(INPUT["schema"] == "R150-unit311-common-M-actual-three-means-S32-v1", "schema")
require(INPUT["budget"] == {"inner_seconds": 900, "memory_bytes": 6442450944,
                            "outer_seconds": 960}, "registered full budget")
require(INPUT["variables"] == ["r", "Z"], "pure variables")
require(INPUT["source_order"] == ["K_squared", "actual_second_moment",
        "simple_mean_sum", "simple_mean_opposite_linear", "weighted_mean"], "all five rows")
require(INPUT["basis"] == {"r_count": 16, "Z_count": 2,
                           "order": "Z-major_then_r-increasing"}, "fixed basis")
require(INPUT["support_order"] == ["r", "Z", "t", "pi_num", "disc_num", "edge_num"],
        "fixed original support")
require(INPUT["target_power"] == 32, "fixed target exponent")
require(INPUT["column_order"] == "source-major_then_basis-order", "all column order")
require(INPUT["universal_variables"] == ["g", "b", "c", "U", "W", "ell"],
        "actual even polynomial ring")
require(INPUT["parents"]["weight_proof_blob"] ==
        "baa3f4767f752bcae098f9acc567a319274cee85", "exact 4284 parent")
require(INPUT["parents"]["M_proof_blob"] ==
        "5a5b1e7ee147afe677fbabd9db1d5a428ec3a245", "exact 4280 parent")
require(INPUT["parents"]["seven_pure_proof_blob"] ==
        "50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f", "exact 4266 parent")
with open(__file__, "rb") as source_stream:
    SOURCE_BYTES = source_stream.read()
SOURCE_SHA256 = hashlib.sha256(SOURCE_BYTES).hexdigest()
require(SOURCE_SHA256 == INPUT["source_sha256"], "immutable source hash")
require(len(INPUT["source_blob"]) == 40 and
        all(c in "0123456789abcdef" for c in INPUT["source_blob"]), "source blob identity")
require(INPUT["certificate_path"] ==
        "/tmp/R150-unit311-common-M-actual-three-means-S32-certificate.json",
        "transient certificate path")

# Full actual even source construction.  The epsilon direction is retained
# in the ordinary matrix trace; no square root of kappa is introduced.
ug, ub, uc, uU, uW, uell = [Poly.variable(6, j) for j in range(6)]
uzero = Poly(6)
uone = Poly.scalar(6, 1)
ua = uone - ub - uc
uZ = uone - ub * uU - uc * uW
ue = ug - ua
uS = 2 * uZ * ue
uh = ue * uU
uj = ue * uW
uT = ub * uc * uell
usigma = uU + uW
upi = uU * uW
un = ub + uc
uq = ub * uU + uc * uW
uS2 = ub * uU**2 + uc * uW**2
uD = [
    [uZ, uzero, uzero, ub*uU, uc*uW],
    [uzero, -2*uZ, uzero, uzero, uzero],
    [ua*uZ+uS, uzero, uZ, ub*uh, uc*uj],
    [ua*uU+uh, uzero, uU, uzero, uc*uell],
    [ua*uW+uj, uzero, uW, ub*uell, uzero],
]
unit_vector = [uone, uzero, uzero, uone, uone]
def umatvec(matrix, vector):
    return [psum((matrix[i][j] * vector[j] for j in range(5)), 6)
            for i in range(5)]
def utau(vector):
    return ua*vector[0] + vector[2] + ub*vector[3] + uc*vector[4]
def ueven_product(x, y):
    require(x[1] == 0 and y[1] == 0, "even function product, epsilon retained separately")
    return [x[0]*y[0], uzero, x[0]*y[2]+x[2]*y[0],
            x[3]*y[3], x[4]*y[4]]
ud = umatvec(uD, unit_vector)
uf = utau(ud) / 2
ud2 = ug*(1+uZ)-ua
require(ud == [uone, uzero, ud2, ug*uU+uc*uell, ug*uW+ub*uell],
        "actual D times one")
require(uf == ug+uT, "actual function trace F")
uDd = umatvec(uD, ud)
ugB = [uU, uzero, uh, uzero, uell]
ugC = [uW, uzero, uj, uell, uzero]
uEB = utau(ueven_product(ugB, ugB)) - 2*uDd[3] - 2*ud[3]**2 + 4*uf*ud[3]
uEC = utau(ueven_product(ugC, ugC)) - 2*uDd[4] - 2*ud[4]**2 + 4*uf*ud[4]
utrD2 = psum((uD[i][j]*uD[j][i] for i in range(5) for j in range(5)), 6)
utd2 = utau(ueven_product(ud, ud))
uWeighted = utrD2 - 4*utd2 + 8*uf**2
uKg = 2*ug-ua-2*ug**2
uVg = 2*ua+4*ug*(uf-1)-2*ug*uZ
uJg = 4*uf-2*ug*usigma+(2*ua-1)*uell
require(uEB == uKg*uU**2+uVg*uU+uc*uell*(uJg-2*ug*uU),
        "all original EB terms")
require(uEC == uKg*uW**2+uVg*uW+ub*uell*(uJg-2*ug*uW),
        "all original EC terms")
uEL = uEB+uEC
uEC0 = -uW*uEB-uU*uEC
uEL_expected = uKg*(usigma**2-2*upi)+uVg*usigma + \
               uell*(un*uJg+2*ug*uq-2*ug*un*usigma)
uEC0_expected = -upi*(uKg*usigma+2*uVg) + \
                uell*(2*ug*un*upi-uq*uJg)
uWeighted_expected = 6*uZ**2 + 2*(2*ug-ua)*uS2 + 2*uT*uell - \
    4*(ua+2*ud2+ug**2*uS2+2*ug*uT*usigma+uT*un*uell) + 8*uf**2
require(uEL == uEL_expected, "full simple mean sum")
require(uEC0 == uEC0_expected, "full opposite linear simple mean")
require(uWeighted == uWeighted_expected, "full weighted mean including epsilon diagonal")
require(uS2 == usigma*uq-upi*un, "actual second moment, not replaced by V")
require(uU*uEL+uEC0 == (uU-uW)*uEB, "ordinary EB recovery")
require(uW*uEL+uEC0 == -(uU-uW)*uEC, "ordinary EC recovery")
UNIVERSAL = {
    "variables": INPUT["universal_variables"],
    "D": [[p.pack() for p in row] for row in uD],
    "d": [p.pack() for p in ud], "F": uf.pack(),
    "EB": uEB.pack(), "EC": uEC.pack(), "weighted": uWeighted.pack(),
    "sum": uEL.pack(), "opposite_linear": uEC0.pack(),
    "second_moment": uS2.pack(),
}
event("ALL_ACTUAL_EVEN_MEANS_FORMED", universal_bytes=len(canonical_bytes(UNIVERSAL)))

# Pure two-variable coefficient polynomials, with original published order.
r = Poly.variable(2, 0)
Z = Poly.variable(2, 1)
zero = Poly(2)
one = Poly.scalar(2, 1)
def univariate(coefficients):
    return Poly(2, {(i, 0): c for i, c in enumerate(coefficients) if c})
def z_rows(rows):
    return Poly(2, {(i, j): c for j, row in enumerate(rows)
                   for i, c in enumerate(row) if c})
EXPECTED = {
    "P_Z_rows": [[-96,24,-28,20,-3], [0,264,-48,4], [0,0,32]],
    "K_Z_rows": [[96,-16,-52,8,1], [0,-272,56,10], [0,0,16]],
    "A_r": [-101,20,2], "H_r": [-136,28,5],
    "B_r": [-288,56,76,4,-5], "C_r": [96,-16,-52,8,1],
}
require(INPUT["polynomials"] == EXPECTED, "exact seven coefficient arrays")
P = z_rows(INPUT["polynomials"]["P_Z_rows"])
K = z_rows(INPUT["polynomials"]["K_Z_rows"])
Ar = univariate(INPUT["polynomials"]["A_r"])
Hr = univariate(INPUT["polynomials"]["H_r"])
Br = univariate(INPUT["polynomials"]["B_r"])
Cr = univariate(INPUT["polynomials"]["C_r"])
L = P-2*K
require(L == -8*r*Ar*Z+Br, "complete P-2K identity")
R8 = Br**2+Ar*Hr*Br+4*Ar**2*Cr
unit_u = Ar*Hr+2*Br-L
unit_v = 4*Ar**2-2*unit_u
require(R8 == unit_u*P+unit_v*K, "ordinary R8, without inverse A_r")
require(R8.degree(0) == 8 and R8.degree(1) == 0 and
        R8.coefficient((8,0)) == -9, "actual degree eight and head")
R16 = R8**2/81
R16_P = (unit_u**2*P+2*unit_u*unit_v*K)/81
R16_K2 = unit_v**2/81
require(R16 == R16_P*P+R16_K2*K**2, "all P squared and P K cross terms")
require(R16.degree(0) == 16 and R16.coefficient((16,0)) == 1,
        "monic full square sixteen")

# The denominators below are only the three displayed old support factors.
Fnum = 4*r-4*r*Z-r**2
t = Fnum-12
anum = 3*(4+4*r-2*r*Z-r**2)
nnum = 4*r**2-anum
q = 1-Z
qnum = 4*r*Z*(5-r)
snum = 2*t+qnum
pnum = qnum**2+2*qnum*t+2*r*Z*t**2-8*r**2*Z**2*t
dnum = snum**2-4*pnum
enum = 4*r**2*nnum*snum*q*t-nnum**2*pnum-16*r**4*t**2*q**2
ellnum = 4*r**3*t*dnum
DEN_FACTORS = (r, t, enum)
DEN_POWERS = {}
def factor_power(index, exponent):
    key = (index, exponent)
    if key not in DEN_POWERS:
        DEN_POWERS[key] = DEN_FACTORS[index]**exponent
    return DEN_POWERS[key]

class Local:
    __slots__ = ("num", "poles")
    def __init__(self, numerator, poles=(0,0,0)):
        self.num = numerator if isinstance(numerator, Poly) else Poly.scalar(2, numerator)
        self.poles = tuple(poles)
        if len(self.poles) != 3 or min(self.poles) < 0:
            raise ValueError("invalid fixed support exponent")
    def coerce(self, other):
        return other if isinstance(other, Local) else Local(other)
    def __neg__(self):
        return Local(-self.num, self.poles)
    def __add__(self, other):
        other = self.coerce(other)
        target = tuple(max(a,b) for a,b in zip(self.poles, other.poles))
        def expand(item):
            value = item.num
            for j in range(3):
                value = value * factor_power(j, target[j]-item.poles[j])
            return value
        return Local(expand(self)+expand(other), target)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-self.coerce(other))
    def __rsub__(self, other):
        return self.coerce(other)-self
    def __mul__(self, other):
        other = self.coerce(other)
        return Local(self.num*other.num,
                     tuple(a+b for a,b in zip(self.poles, other.poles)))
    __rmul__ = __mul__
    def __truediv__(self, constant):
        return Local(self.num/constant, self.poles)
    def __pow__(self, exponent):
        if not isinstance(exponent,int) or exponent < 0:
            raise ValueError("nonnegative power")
        return Local(self.num**exponent, tuple(exponent*p for p in self.poles))
    def is_zero(self):
        return self.num == 0
    def pack(self):
        return {"numerator":self.num.pack(), "old_factor_poles":list(self.poles)}

ag = Local(anum/4, (2,0,0))
ng = Local(nnum/4, (2,0,0))
gg = Local(3, (1,0,0))
fg = Local(Fnum/4, (1,0,0))
Tg = Local(t/4, (1,0,0))
sig = Local(snum, (0,1,0))
pin = Local(pnum, (0,2,0))
ellg = Local(ellnum, (0,0,1))
qg = Local(q)
Zg = Local(Z)
S2act = sig*qg-pin*ng
trace_definition = S2act-2*(1-r*Z)
Kg = 2*gg-ag-2*gg**2
Vg = 2*ag+4*gg*(fg-1)-2*gg*Zg
Jg = 4*fg-2*gg*sig+(2*ag-1)*ellg
EL = Kg*(sig**2-2*pin)+Vg*sig+ellg*(ng*Jg+2*gg*qg-2*gg*ng*sig)
EC0 = -pin*(Kg*sig+2*Vg)+ellg*(2*gg*ng*pin-qg*Jg)
d2g = gg*(1+Zg)-ag
Weighted = 6*Zg**2+2*(2*gg-ag)*S2act+2*Tg*ellg - \
    4*(ag+2*d2g+gg**2*S2act+2*gg*Tg*sig+Tg*ng*ellg)+8*fg**2
require((ag+ng-1).is_zero(), "rest mass actual profile")
require((fg-gg-Tg).is_zero(), "actual F profile")
require((sig-(2+Local(4*r*Z*(5-r), (0,1,0)))).is_zero(),
        "sigma profile with original T denominator")
require((pin-(sig**2-2*sig+2*r*Z-
        Local(8*r**2*Z**2, (0,1,0)))).is_zero(), "pi full profile")
Eact = ng*sig*qg-ng**2*pin-qg**2
Dact = sig**2-4*pin
require((Eact-Local(enum/16,(4,2,0))).is_zero(), "edge numerator exact")
require((Dact-Local(dnum,(0,2,0))).is_zero(), "difference discriminant exact")
require((ellg*Eact-Tg*Dact).is_zero(), "actual ell from bc and trace, no V substitution")
raw_rows = [Local(K**2), trace_definition, EL, EC0, Weighted]
CLEAR_POLES = (4,3,2)
CLEAR = 8*r**4*t**3*enum**2
cleared = []
raw_denominators = []
for index, row in enumerate(raw_rows):
    if index == 0:
        cleared.append(K**2)
        raw_denominators.append(one)
        require(row.poles == (0,0,0), "K square stays unmultiplied")
        continue
    require(all(row.poles[j] <= CLEAR_POLES[j] for j in range(3)),
            "all raw denominator poles bounded")
    numerator = row.num*8
    denominator = one
    for j in range(3):
        numerator = numerator*factor_power(j,CLEAR_POLES[j]-row.poles[j])
        denominator = denominator*factor_power(j,row.poles[j])
    require(numerator*denominator == CLEAR*row.num, "literal original NUM/DEN")
    require(all(c.denominator == 1 for c in numerator.terms.values()),
            "integer positive-cleared original numerator")
    cleared.append(numerator)
    raw_denominators.append(CLEAR)
support_factors = [r,Z,t,pnum,dnum,enum]
S_old = one
for factor in support_factors:
    require(bool(factor), "nonzero original support polynomial")
    S_old = S_old*factor
require(S_old.degree() <= 26, "displayed support degree bound")
require(all(p.degree() <= 33 for p in cleared), "all five numerator degree bounds")
MODEL = {
    "P":P.pack(), "K":K.pack(), "R8":R8.pack(), "R16":R16.pack(),
    "R16_P_multiplier":R16_P.pack(), "R16_K_squared_multiplier":R16_K2.pack(),
    "profile":{"Fnum":Fnum.pack(),"a_num":anum.pack(),"n_num":nnum.pack(),
               "t":t.pack(),"sigma_num":snum.pack(),"pi_num":pnum.pack(),
               "disc_num":dnum.pack(),"edge_num":enum.pack(),"ell_num":ellnum.pack()},
    "raw_rows":[row.pack() for row in raw_rows],
    "positive_clear":CLEAR.pack(),
    "numerators":[p.pack() for p in cleared],
    "literal_denominators":[p.pack() for p in raw_denominators],
    "support_factors":[p.pack() for p in support_factors], "S_old":S_old.pack(),
}
event("ALL_FIVE_ORIGINAL_NUMDEN_FORMED",
      raw_numerator_total_degrees=[p.degree() for p in cleared],
      raw_poles=[list(row.poles) for row in raw_rows],
      S_old_total_degree=S_old.degree(),
      model_bytes=len(canonical_bytes(MODEL)))

# Exact division only by the already monic rational polynomial R16.
# The next construction has no parameter inversion.
def divide_R_all(poly):
    work = poly.terms.copy()
    quotient = {}
    rcoeff = [(e[0],c) for e,c in R16.terms.items()]
    z_levels = sorted({e[1] for e in work}, reverse=True)
    for zdegree in z_levels:
        while True:
            high = [e[0] for e in work if e[1] == zdegree and e[0] >= 16]
            if not high:
                break
            top = max(high)
            coefficient = work[(top,zdegree)]
            shift = top-16
            qe = (shift,zdegree)
            quotient[qe] = quotient.get(qe,Fraction(0))+coefficient
            for rdegree, rc in rcoeff:
                exponent = (shift+rdegree,zdegree)
                work[exponent] = work.get(exponent,Fraction(0))-coefficient*rc
                if not work[exponent]:
                    del work[exponent]
    return Poly(2,work), Poly(2,quotient)

c0 = R16.coefficient((0,0))
require(c0 == Fraction(44160**2,81), "exact nonzero constant of the full R8 square")
r_quotient = Poly(2,{(i-1,j):c for (i,j),c in (R16-c0).terms.items()})
r_inverse = -r_quotient/c0
require(r*r_inverse == 1-R16/c0, "exact r inverse error")
Plinear = z_rows([[],INPUT["polynomials"]["P_Z_rows"][1]])
Pconstant = univariate(INPUT["polynomials"]["P_Z_rows"][0])
Ptilde = Z**2+(r_inverse**2/32)*(Plinear+Pconstant)
Pbar, Pbar_R_quotient = divide_R_all(Ptilde)
Pbar_P = r_inverse**2/32
Pbar_R = (2-R16/c0)*Z**2/c0-Pbar_R_quotient
require(Ptilde == Pbar+R16*Pbar_R_quotient, "monic Z coefficient reduction identity")
require(Pbar == Pbar_P*P+Pbar_R*R16, "full Pbar ordinary parent")
require(Pbar.coefficient((0,2)) == 1 and
        all(j <= 2 and (j != 2 or (i == 0 and c == 1))
            for (i,j),c in Pbar.terms.items()), "monic Z quadratic")
require(all(i < 16 for (i,j) in Pbar.terms), "fixed coefficient representatives")
BASIS = [r**i*Z**j for j in range(2) for i in range(16)]
BASIS_EXPONENTS = [(i,j) for j in range(2) for i in range(16)]
require(len(BASIS) == 32, "complete free rank thirty-two")

def normal_form(poly, label):
    # R reduction is interleaved with Z division, so intermediate r degrees
    # stay bounded.  Both ordinary quotients are kept without cancellation.
    work, qR = divide_R_all(poly)
    qP = zero
    while work.degree(1) >= 2:
        top = work.degree(1)
        lead = Poly(2,{(i,top-2):c for (i,j),c in work.terms.items() if j == top})
        qP = qP+lead
        work = work-lead*Pbar
        work, addR = divide_R_all(work)
        qR = qR+addR
    require(all(i < 16 and j < 2 for i,j in work.terms), label+": normal bounds")
    require(poly == work+qR*R16+qP*Pbar, label+": full ordinary division")
    return work, qR, qP

def vector(poly):
    require(all(e in BASIS_EXPONENTS for e in poly.terms), "vector uses full fixed basis")
    return [poly.coefficient(e) for e in BASIS_EXPONENTS]

def from_vector(values):
    return Poly(2,{e:c for e,c in zip(BASIS_EXPONENTS,values) if c})

ENVIRONMENT = {
    "r_inverse":r_inverse.pack(), "r_inverse_error_scalar":scalar_pack(c0),
    "Ptilde":Ptilde.pack(), "Pbar":Pbar.pack(),
    "Pbar_P_multiplier":Pbar_P.pack(), "Pbar_R16_multiplier":Pbar_R.pack(),
    "basis":[list(e) for e in BASIS_EXPONENTS],
}
event("FULL_NILPOTENT_ENVIRONMENT", dimension=32,
      R16_degree=R16.degree(0), Pbar_Z_degree=Pbar.degree(1))

# Every one of the five sources is multiplied by every one of the thirty-two
# basis vectors.  No row is dropped after a favorable partial result.
COLUMNS = []
MATRIX_COLUMNS = []
for source_index, source in enumerate(cleared):
    for basis_index, monomial in enumerate(BASIS):
        remainder, qR, qP = normal_form(source*monomial,
            "source_%d_basis_%d"%(source_index,basis_index))
        record = {"source":source_index,"basis":basis_index,
                  "remainder":remainder.pack(),"R16_quotient":qR.pack(),
                  "Pbar_quotient":qP.pack()}
        COLUMNS.append(record)
        MATRIX_COLUMNS.append(vector(remainder))
require(len(COLUMNS) == 160 and len(MATRIX_COLUMNS) == 160, "all 160 original columns")
event("ALL_160_ORDINARY_COLUMNS_RETURNED", columns=160,
      column_certificate_bytes=len(canonical_bytes(COLUMNS)))

# The actual S_old is never replaced by a convenient polynomial representative
# on the left of the ordinary target identity.
S_TABLE = []
S_MATRIX_COLUMNS = []
S_QR = []
S_QP = []
for basis_index, monomial in enumerate(BASIS):
    remainder, qR, qP = normal_form(S_old*monomial, "actual_S_basis_%d"%basis_index)
    S_TABLE.append({"basis":basis_index,"remainder":remainder.pack(),
                    "R16_quotient":qR.pack(),"Pbar_quotient":qP.pack()})
    S_MATRIX_COLUMNS.append(vector(remainder))
    S_QR.append(qR)
    S_QP.append(qP)

# A coefficient DAG avoids expanding S_old^32 or its final large cofactors.
# All leaf polynomials and all local ordinary edges are fully verified below.
DAG = []
DAG_LEAVES = {}
def dag_poly(poly):
    packed = poly.pack()
    key = canonical_bytes(packed)
    if key not in DAG_LEAVES:
        DAG_LEAVES[key] = len(DAG)
        DAG.append({"op":"polynomial","value":packed})
    return DAG_LEAVES[key]
def dag_add(left,right):
    node = len(DAG)
    DAG.append({"op":"add","left":left,"right":right})
    return node
def dag_sub(left,right):
    node = len(DAG)
    DAG.append({"op":"subtract","left":left,"right":right})
    return node
def dag_mul(left,right):
    node = len(DAG)
    DAG.append({"op":"multiply","left":left,"right":right})
    return node
def dag_scaled_poly(poly, constant):
    return dag_poly(poly*constant)
ZERO_NODE = dag_poly(zero)
S_NODE = dag_poly(S_old)
R16_NODE = dag_poly(R16)
PBAR_NODE = dag_poly(Pbar)
target_current = one
target_HR = ZERO_NODE
target_HP = ZERO_NODE
TARGET_EDGES = []
for exponent in range(1,33):
    previous_vector = vector(target_current)
    next_vector = [
        sum((previous_vector[j]*S_MATRIX_COLUMNS[j][i] for j in range(32)),
            Fraction(0))
        for i in range(32)
    ]
    next_poly = from_vector(next_vector)
    local_qR = psum((S_QR[j]*previous_vector[j] for j in range(32)),2)
    local_qP = psum((S_QP[j]*previous_vector[j] for j in range(32)),2)
    require(S_old*target_current == next_poly+local_qR*R16+local_qP*Pbar,
            "target actual S ordinary edge %d"%exponent)
    prev_HR = target_HR
    prev_HP = target_HP
    target_HR = dag_add(dag_mul(S_NODE,prev_HR),dag_poly(local_qR))
    target_HP = dag_add(dag_mul(S_NODE,prev_HP),dag_poly(local_qP))
    TARGET_EDGES.append({
        "exponent":exponent,"previous":target_current.pack(),"next":next_poly.pack(),
        "local_R16_quotient":local_qR.pack(),"local_Pbar_quotient":local_qP.pack(),
        "previous_HR_node":prev_HR,"previous_HP_node":prev_HP,
        "HR_node":target_HR,"HP_node":target_HP,
    })
    target_current = next_poly
require(len(TARGET_EDGES) == 32, "all fixed 32 target edges")
TARGET_VECTOR = vector(target_current)
event("ACTUAL_S32_ALL_EDGES_RETURNED", target_power=32,
      target_normal_terms=len(target_current.terms))

# Fixed full-column rational membership.  Denominator clearing is only by
# nonzero rational integers, never by a parameter coefficient.
def integer_scaled_column(values):
    scale = 1
    for value in values:
        scale = math.lcm(scale,value.denominator)
    return scale,[int(value*scale) for value in values]

COLUMN_SCALES = []
INTEGER_COLUMNS = []
for column in MATRIX_COLUMNS:
    scale, values = integer_scaled_column(column)
    COLUMN_SCALES.append(scale)
    INTEGER_COLUMNS.append(values)
TARGET_SCALE, INTEGER_TARGET = integer_scaled_column(TARGET_VECTOR)
ORIGINAL_INTEGER_ROWS = [
    [INTEGER_COLUMNS[j][i] for j in range(160)]+[INTEGER_TARGET[i]]
    for i in range(32)
]
ROWS = [row+[int(i==j) for j in range(32)]
        for i,row in enumerate(ORIGINAL_INTEGER_ROWS)]
PIVOTS = []
rank = 0
ELIMINATION_OPERATIONS = []
for column in range(160):
    selected = next((i for i in range(rank,32) if ROWS[i][column]),None)
    if selected is None:
        continue
    if selected != rank:
        ROWS[rank],ROWS[selected] = ROWS[selected],ROWS[rank]
        ELIMINATION_OPERATIONS.append(["swap",rank,selected])
    pivot = ROWS[rank][column]
    for i in range(rank+1,32):
        entry = ROWS[i][column]
        if not entry:
            continue
        updated = [pivot*x-entry*y for x,y in zip(ROWS[i],ROWS[rank])]
        divisor = 0
        for value in updated:
            divisor = math.gcd(divisor,abs(value))
        if divisor:
            updated = [value//divisor for value in updated]
        first = next((value for value in updated if value),0)
        if first < 0:
            updated = [-value for value in updated]
            divisor = -divisor
        ROWS[i] = updated
        ELIMINATION_OPERATIONS.append(["eliminate",i,rank,pivot,entry,divisor])
    PIVOTS.append((rank,column))
    rank += 1
    if rank == 32:
        # All 160 columns have already been formed and verified.  No further
        # row pivot can exist; the loop still inspects the remaining columns.
        continue
require(rank == len(PIVOTS), "complete deterministic rank")
# The appended 32 coordinates are an explicit rational/integer row witness.
for i,row in enumerate(ROWS):
    transform = row[161:]
    for j in range(161):
        value = sum(transform[k]*ORIGINAL_INTEGER_ROWS[k][j] for k in range(32))
        require(value == row[j], "full row transform %d,%d"%(i,j))
inconsistent = next((i for i,row in enumerate(ROWS)
                     if not any(row[:160]) and row[160]),None)
ALPHAS = None
NONMEMBER = None
if inconsistent is not None:
    witness = ROWS[inconsistent][161:]
    require(all(sum(witness[i]*INTEGER_COLUMNS[j][i] for i in range(32)) == 0
                for j in range(160)), "nonmember witness annihilates all columns")
    witness_target = sum(witness[i]*INTEGER_TARGET[i] for i in range(32))
    require(witness_target != 0, "nonmember witness detects actual target")
    NONMEMBER = {"left_witness":witness,"target_pairing":witness_target}
else:
    scaled_solution = [Fraction(0) for _ in range(160)]
    for row_index,column in reversed(PIVOTS):
        residue = Fraction(ROWS[row_index][160]) - sum(
            (Fraction(ROWS[row_index][j])*scaled_solution[j]
             for j in range(column+1,160)), Fraction(0))
        scaled_solution[column] = residue/ROWS[row_index][column]
    require(all(sum((Fraction(INTEGER_COLUMNS[j][i])*scaled_solution[j]
                     for j in range(160)),Fraction(0)) == INTEGER_TARGET[i]
                for i in range(32)), "full integer-scaled solution")
    ALPHAS = [scaled_solution[j]*COLUMN_SCALES[j]/TARGET_SCALE for j in range(160)]
    require(all(sum((MATRIX_COLUMNS[j][i]*ALPHAS[j] for j in range(160)),
                    Fraction(0)) == TARGET_VECTOR[i] for i in range(32)),
            "all original rational columns and target")
event("FULL_160_COLUMN_MEMBERSHIP_RETURNED", rank=rank,
      member=(ALPHAS is not None), elimination_operations=len(ELIMINATION_OPERATIONS))

def unpack_poly(packed):
    return Poly(2,{tuple(e):Fraction(n,d) for e,n,d in packed})

FINAL = {
    "member": ALPHAS is not None,
    "parent_order": ["P","K_squared","actual_second_moment","simple_mean_sum",
                     "simple_mean_opposite_linear","weighted_mean"],
    "physical_scope": "J_M = I + (Dcal, Xi, M_B, M_C)",
    "published_parent_interfaces": {
        "P": {"blob": INPUT["parents"]["weight_proof_blob"], "equations":[20,21,22]},
        "K_squared": {"blob": INPUT["parents"]["weight_proof_blob"], "equations":[25,26,27,28,29,30]},
        "actual_second_moment": {
            "identity":"-q*epsilon_sigma + (1-a)*epsilon_pi - pi0*epsilon_a",
            "blob":INPUT["parents"]["weight_proof_blob"], "equations":[1,16,18,19]},
        "simple_mean_sum": {
            "actual_row":"E_B + E_C",
            "transport":"endpoint rational finite difference in (a,g,f,sigma,pi)",
            "blob":INPUT["parents"]["weight_proof_blob"], "equations":[4,6,7,13,16,18,19,43]},
        "simple_mean_opposite_linear": {
            "actual_row":"-W*E_B-U*E_C",
            "transport":"endpoint rational finite difference in (a,g,f,sigma,pi)",
            "blob":INPUT["parents"]["weight_proof_blob"], "equations":[4,6,7,13,16,18,19,43]},
        "weighted_mean": {
            "actual_row":"tr(D_M^2)-4*tau((D_M*1)^2)+8*f^2",
            "transport":"full actual D/F difference and endpoint rational finite difference",
            "blob":INPUT["parents"]["weight_proof_blob"], "equations":[6,13,16,18,19,42,43]},
    },
    "disclaimer":"The program verifies the new pure parent identity and the full universal even means. "
                 "Published physical unit witnesses and once-delta transports are bound by the "
                 "registered proof, not silently recomputed or replaced by free zero labels.",
}
if ALPHAS is not None:
    original_coefficients = [
        psum((BASIS[k]*ALPHAS[source_index*32+k] for k in range(32)),2)
        for source_index in range(5)
    ]
    column_R_sum = psum((unpack_poly(COLUMNS[j]["R16_quotient"])*ALPHAS[j]
                        for j in range(160)),2)
    column_P_sum = psum((unpack_poly(COLUMNS[j]["Pbar_quotient"])*ALPHAS[j]
                        for j in range(160)),2)
    require(target_current == psum((original_coefficients[i]*cleared[i]
                                    for i in range(5)),2) -
            column_R_sum*R16-column_P_sum*Pbar,
            "full original columns, not only normal vector equality")
    coefficient_R = dag_sub(target_HR,dag_poly(column_R_sum))
    coefficient_Pbar = dag_sub(target_HP,dag_poly(column_P_sum))
    coefficient_Rtotal = dag_add(coefficient_R,
                                 dag_mul(coefficient_Pbar,dag_poly(Pbar_R)))
    coefficient_P = dag_add(
        dag_mul(coefficient_Pbar,dag_poly(Pbar_P)),
        dag_mul(coefficient_Rtotal,dag_poly(R16_P)))
    coefficient_K2 = dag_add(dag_poly(original_coefficients[0]),
                              dag_mul(coefficient_Rtotal,dag_poly(R16_K2)))
    COFACTOR_NODES = [coefficient_P,coefficient_K2]
    for i in range(1,5):
        COFACTOR_NODES.append(dag_poly(original_coefficients[i]*CLEAR))
    require(len(COFACTOR_NODES) == 6, "all six ordinary pure parents")
    for node_index,node in enumerate(DAG):
        if node["op"] == "polynomial":
            require(unpack_poly(node["value"]).pack() == node["value"],
                    "canonical coefficient leaf")
        else:
            require(node["op"] in ("add","subtract","multiply") and
                    0 <= node["left"] < node_index and 0 <= node["right"] < node_index,
                    "every ordinary DAG edge is finite and backward bound")
    FINAL.update({
        "all_original_cofactors": [scalar_pack(a) for a in ALPHAS],
        "five_source_coefficients":[p.pack() for p in original_coefficients],
        "column_R16_sum":column_R_sum.pack(),
        "column_Pbar_sum":column_P_sum.pack(),
        "six_parent_cofactor_nodes":COFACTOR_NODES,
        "target_identity":"S_old^32 = sum_i(cofactor_node_i * original_pure_parent_i)",
        "cofactor_domain":"QQ[r,Z], only nonzero rational constant denominators",
        "all_160_source_divisions_verified":True,
        "all_32_actual_S_edges_verified":True,
        "all_environment_parent_identities_verified":True,
        "full_terminal_original_column_identity_verified":True,
        "physical_return_rule":"Compose the displayed 4284/actual-mean ordinary parents; "
          "if 1=e_S*S_old+E_S is the registered old support witness, use "
          "1=e_S^32*S_old^32+E_S*sum_{j=0}^{31}(e_S*S_old)^j. "
          "No inverse of a new coefficient, norm, pivot polynomial, or new denominator is used.",
    })
else:
    FINAL.update({
        "nonmember_certificate":NONMEMBER,
        "all_160_source_divisions_verified":True,
        "all_32_actual_S_edges_verified":True,
        "all_environment_parent_identities_verified":True,
        "scope":"Only the fixed target is not in this exact five-source ideal in the full "
                "32-dimensional environment. No new inverse, closure, or restart follows.",
    })

# This is a local, transient certificate.  The public repository receives only
# registered definitions/source/input and the real run receipt/hash, never this
# expanded calculation payload.
CERTIFICATE = {
    "schema":"R150-unit311-common-M-actual-three-means-S32-certificate-v1",
    "source_blob":INPUT["source_blob"], "source_sha256":SOURCE_SHA256,
    "input_sha256":hashlib.sha256(INPUT_BYTES).hexdigest(),
    "registered_input":INPUT, "universal_actual_sources":UNIVERSAL,
    "pure_model":MODEL, "environment":ENVIRONMENT,
    "all_160_columns":COLUMNS,
    "actual_S_multiplication_table":S_TABLE, "all_32_target_edges":TARGET_EDGES,
    "matrix_column_scales":COLUMN_SCALES,
    "target_scale":TARGET_SCALE, "pivots":[list(p) for p in PIVOTS],
    "elimination_operations":ELIMINATION_OPERATIONS,
    "echelon_with_explicit_row_transforms":ROWS,
    "coefficient_DAG":DAG, "final_return":FINAL,
    "checks_before_serialization":CHECKS,
}
certificate_hash = hashlib.sha256()
certificate_bytes = 0
encoder = json.JSONEncoder(sort_keys=True,separators=(",",":"),ensure_ascii=True)
with open(INPUT["certificate_path"],"wb") as certificate_stream:
    for chunk in encoder.iterencode(CERTIFICATE):
        payload = chunk.encode("ascii")
        certificate_stream.write(payload)
        certificate_hash.update(payload)
        certificate_bytes += len(payload)
    certificate_stream.flush()
event("COMPLETE_FIXED_S32_MEMBER_ORIGINAL_PARENT_DAG" if ALPHAS is not None
      else "COMPLETE_FIXED_S32_NONMEMBER_LEFT_WITNESS",
      member=(ALPHAS is not None), rank=rank,
      all_five_original_sources=True, all_160_columns=True, all_32_target_edges=True,
      source_sha256=SOURCE_SHA256,
      input_sha256=hashlib.sha256(INPUT_BYTES).hexdigest(),
      certificate_path=INPUT["certificate_path"],
      certificate_bytes=certificate_bytes,
      certificate_sha256=certificate_hash.hexdigest(),
      maximum_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
