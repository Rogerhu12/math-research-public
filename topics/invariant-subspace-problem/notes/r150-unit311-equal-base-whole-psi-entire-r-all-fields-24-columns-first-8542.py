#!/usr/bin/env python3
"""
R150 unit311: whole equal-base-edge Psi chart, all finite R fields.
NEW FIRST STATIC SOURCE. Preparation executes no import, AST, pilot, or math.
One PID, one START/120s timer, 1 GiB RLIMIT_AS, outer deadline 135s.
The true corrected 4164 F/G generate R by one fixed seven-column adjugate.
All irreducible QQ factors and original multiplicities of R are retained.
Each support-valid whole field has the complete monic cubic y algebra.
The exact 4162 intersection ideal gives eight scalar sources, all 24
columns are formed and scanned, and the sole target is the literal S^3.
No y factorization, selected embedding, eta inverse, or unknown norm inverse.
The three odd rows are eta(PB-PC), eta(NB-NC), eta(EB-EC), hence xi_* O_i.
All fifteen physical values are formed with formal kappa and two full
monic quadratic relations before any field; raw denominators are retained.
Expanded finite local identities precede finite ordinary multiplicity,
product, denominator, and recovery DAGs. Polynomial leaves remain in RAM.
The final composed fifteen multipliers are not expanded into huge payloads.

Arithmetic-only adaptation, no previous mathematical entry is called:
cf9cbedd9238f01421d1e9a4b98dd86ef3f4e23b:81-319 (exact polynomial/BRat/KL)
and 664-744 (whole-field inverse witnesses), with two variables and new
quadric, cubic, 24-column and finite-certificate layers.
The correct new pure source is b475de4971e3ca0d60f825dbe65366670c724656,
published 4164 main492abf3eefeb0866c730c6583bc5deb86fc0262a.
The withdrawn e5b4/fb490 Nsharp expressions are not used.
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
        raise TimeoutError("absolute 120s whole-Psi finite-field FIRST budget")

def emit(stage, **values):
    tick()
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", mathematicalInvocation=1,
     goal="WHOLE_UNIT311_EQUAL_BASE_EDGES_PSI_COMPLETE_R_FIELDS_ORIGINAL_MULTIPLICITIES",
     sourceCount=15, contractedCount=8, fixedColumns=24, soleTarget="S^3",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     noOldMathematicalEntry=True, noPilot=True, noYFactorization=True,
     dependency="python-flint 0.9.0", python=sys.version.split()[0])

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

CTX = fmpq_mpoly_ctx.get(("m", "y"), "lex")
MV, YV = CTX.gens()
CZ, CO = CTX.constant(0), CTX.constant(1)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
mp = fmpq_poly([0, 1])
STAT = {
    "cpExactDivisions": 0, "univariateDivisions": 0,
    "literalSupportPayments": 0, "headAdjugateReturns": 0,
    "physicalValues": 0, "physicalWeightReturns": 0,
    "contractedRows": 0, "ordinaryRawBridges": 0,
    "FGSourceBridges": 0, "sevenAdjugateReturns": 0,
    "QQFactorizations": 0, "factorProductReturns": 0,
    "fieldInverses": 0, "modulusReturns": 0,
    "cubicReductions": 0, "fieldColumns": 0, "fieldScans": 0,
    "columnTagReturns": 0, "targetAttempts": 0,
    "expandedBases": 0, "supportBlocks": 0, "properQuotients": 0,
    "multiplicityReturns": 0, "closedProductReturns": 0,
}

def cp(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def cexact(left, right):
    tick()
    left, right = cp(left), cp(right)
    assert right
    q, r = divmod(left, right)
    assert not r and q*right == left
    STAT["cpExactDivisions"] += 1
    return q

def poly(value):
    if isinstance(value, fmpq_poly):
        return value
    return fmpq_poly(value if isinstance(value, (tuple, list)) else [value])

def udivrem(left, right):
    tick()
    left, right = poly(left), poly(right)
    assert right
    q, r = divmod(left, right)
    assert q*right+r == left
    assert not r or int(r.degree()) < int(right.degree())
    STAT["univariateDivisions"] += 1
    return q, r

def uexact(left, right):
    q, r = udivrem(left, right)
    assert not r
    return q

def u_to_cp(value):
    value = poly(value)
    return CTX.from_dict({(i, 0): value[i]
                          for i in range(int(value.degree())+1) if value[i]})

def cp_to_u(value):
    data = cp(value).to_dict()
    assert all(int(ex[1]) == 0 for ex in data)
    if not data:
        return UZ
    result = [fmpq(0)]*(max(int(ex[0]) for ex in data)+1)
    for ex, c in data.items():
        result[int(ex[0])] += c
    result = fmpq_poly(result)
    assert u_to_cp(result) == cp(value)
    return result

def cp_y_coeffs(value):
    groups = {}
    for ex, c in cp(value).to_dict().items():
        i, j = map(int, ex)
        groups.setdefault(j, {})[i] = c
    if not groups:
        return []
    out = []
    for j in range(max(groups)+1):
        data = groups.get(j, {})
        coeff = [fmpq(0)]*(max(data)+1) if data else []
        for i, c in data.items():
            coeff[i] = c
        out.append(fmpq_poly(coeff))
    return out

def cp_from_y_coeffs(values):
    data = {}
    for j, value in enumerate(values):
        value = poly(value)
        for i in range(int(value.degree())+1):
            if value[i]:
                data[(i, j)] = value[i]
    return CTX.from_dict(data)

def cp_lcm(values):
    result = CO
    for value in values:
        value = cp(value)
        assert value
        result = cexact(result, result.gcd(value))*value
        result = result/result.coefficient(0)
    return result

def cprofile(value):
    value = cp(value)
    data = [(list(map(int, ex)), str(c))
            for ex, c in sorted(value.to_dict().items())]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degrees": list(map(int, value.degrees())) if value else [-1, -1],
            "totalDegree": int(value.total_degree()) if value else -1,
            "terms": len(data), "sha256": hashlib.sha256(raw).hexdigest()}

def uprofile(value):
    value = poly(value)
    data = [str(value[i]) for i in range(int(value.degree())+1)]
    return {"degree": int(value.degree()) if value else -1,
            "terms": sum(bool(value[i]) for i in range(len(data))),
            "sha256": hashlib.sha256(
                json.dumps(data, separators=(",", ":")).encode()).hexdigest()}

class BRat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, BRat):
            self.n, self.d = n.n, n.d
            return
        n, d = cp(n), CO if d is None else cp(d)
        assert d
        if not n:
            self.n, self.d = CZ, CO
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
        a, b = cexact(self.d, common), cexact(other.d, common)
        return BRat(self.n*b+other.n*a, a*other.d)
    __radd__ = __add__
    def __sub__(self, other):
        return self+(-BRat(other))
    def __rsub__(self, other):
        return BRat(other)+(-self)
    def __mul__(self, other):
        other = BRat(other)
        if not self or not other:
            return BRat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return BRat(cexact(self.n, g)*cexact(other.n, h),
                    cexact(self.d, h)*cexact(other.d, g), False)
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

def eqr(left, right):
    assert BRat(left) == BRat(right)

def rat_profile(value):
    value = BRat(value)
    return {"num": cprofile(value.n), "den": cprofile(value.d)}

def rat_polynomial(value):
    value = BRat(value)
    assert value.d == CO
    return value.n

def matrix_multiply(left, right):
    size = len(left)
    assert len(right) == size
    return [[sum((left[i][k]*right[k][j] for k in range(size)), UZ)
             for j in range(size)] for i in range(size)]

def fixed_adjugate_first_column(matrix):
    """Fixed Faddeev-LeVerrier over QQ[m]; only integer division."""
    size = len(matrix)
    eye = [[UO if i == j else UZ for j in range(size)] for i in range(size)]
    B = [list(row) for row in eye]
    previous = None
    coefficients = []
    for k in range(1, size+1):
        tick()
        AB = matrix_multiply(matrix, B)
        ck = -sum((AB[i][i] for i in range(size)), UZ)/k
        coefficients.append(ck)
        if k == size:
            previous = B
        B = [[AB[i][j]+(ck if i == j else UZ)
              for j in range(size)] for i in range(size)]
    assert all(not entry for row in B for entry in row)
    determinant = ((-1)**size)*coefficients[-1]
    adjcol = [((-1)**(size-1))*previous[i][0] for i in range(size)]
    returned = [sum((matrix[i][j]*adjcol[j] for j in range(size)), UZ)
                for i in range(size)]
    assert returned == [determinant]+[UZ]*(size-1)
    return determinant, adjcol, coefficients

# Complete polynomial leaves and arithmetic expression DAG. Not hashes alone.
EXPR = []
EXPR_LEAF_VALUES = {}
EXPR_RATIONAL_DENOMINATORS = []
EXPR_SYMBOLS = {}
EXPR_RULES = []

def xpoly(value):
    value = cp(value)
    node = len(EXPR)
    EXPR.append(("polynomial", node))
    EXPR_LEAF_VALUES[node] = value
    return node

XZ, XO = xpoly(CZ), xpoly(CO)

def xsymbol(name):
    if name not in EXPR_SYMBOLS:
        EXPR_SYMBOLS[name] = len(EXPR)
        EXPR.append(("symbol", name))
    return EXPR_SYMBOLS[name]

def xadd(*nodes):
    nodes = tuple(nodes)
    assert all(isinstance(i, int) and 0 <= i < len(EXPR) for i in nodes)
    if not nodes:
        return XZ
    if len(nodes) == 1:
        return nodes[0]
    EXPR.append(("add", nodes))
    return len(EXPR)-1

def xneg(node):
    EXPR.append(("negate", node))
    return len(EXPR)-1

def xmul(left, right):
    assert 0 <= left < len(EXPR) and 0 <= right < len(EXPR)
    EXPR.append(("multiply", left, right))
    return len(EXPR)-1

def xpow(node, power):
    assert 0 <= node < len(EXPR) and isinstance(power, int) and power >= 0
    EXPR.append(("power", node, power))
    return len(EXPR)-1

def xrat(value, label="rational_leaf"):
    value = BRat(value)
    n, d = xpoly(value.n), xpoly(value.d)
    EXPR.append(("rational_leaf", n, d, label))
    node = len(EXPR)-1
    EXPR_RATIONAL_DENOMINATORS.append((node, value.d, label))
    return node

KX, ETAX, DELTAX = xsymbol("kappa"), xsymbol("eta"), xsymbol("delta")
EXPR.append(("laurent_monomial", KX, -1))
KIX = len(EXPR)-1

def xscale(value, node, label="scalar"):
    return xmul(xrat(value, label), node)

# Correct 4162/4164 pure base. These are definitions, not specialized roots.
m, yy = BRat(MV), BRat(YV)
g, h, ee, tt = 3*m-1, 2*m-1, m-1, 5*m-2
dy, sy = 2*yy-m, 3*yy-5*m+1
LL = m*dy/(2*ee**2)
nn = 2*m**3/g
aa = 1-nn
zz = -m*h*ee/g
VV = m**2*h/g
sigma = h**2*LL/m
kk = 2*ee**2*sigma/g
LAM = nn*kk/2
MM = nn*yy
FM = m**2*yy/g-m*h*(m-2)/(2*g)
HT = nn*(yy-aa-kk)
DT = 2*FM-aa*m-MM
D0 = 4*h**2*sy/g

AE0 = 2*(3*zz**2+HT*(m+1-yy)+(2*FM-3*m-zz)*DT)
AN0 = (3*(m-FM-zz/2)*zz**2
       +(VV+zz-FM-ee*yy)*HT
       +(-VV-2*m*zz-MM+2*FM*m)*DT+LAM*(yy-aa-kk))
ES = (-2*yy**2+(4*FM-2*ee+2*nn)*yy+aa*h-4*FM
      +2*kk**2/nn+2*kk*(ee-yy))
BN0 = nn*(yy-FM-2*zz)-LAM
E0c, N0c, W0c = AE0+nn*D0/4, AN0+BN0*D0/8, nn*(ES+D0/4)
AE1 = -2*nn*sigma*(sigma-kk)
AN1 = nn*(sigma-kk)*(kk/2-ee*sigma)
KN = m**2*h**2*LL/(2*g)+m**3*h**2*ee*LL**2/g**2
E1c = AE1+2*VV*(m-2)*D0*LL**2
N1c = AN1+D0*KN
W1c = -2*nn*sigma**2+2*kk**2-2*nn*kk*sigma-D0*nn*h*LL**2
eqr(AN1, (m*ee/g)*AE1)
CH = D0*m**2*h*LL/(2*g**2)
eqr(N1c-(m*ee/g)*E1c, CH*(h*g+6*m*ee*LL))

# The fixed ten-column pure-head Bezout identity, no sample evaluation.
E4u = fmpq_poly([2, -10, 19, -23, 9])
W6u = fmpq_poly([-2, 12, -28, 32, -15, -5, 9])
HEAD_COLS = [E4u*mp**j for j in range(6)] + [W6u*mp**j for j in range(4)]
HEAD_MATRIX = [[poly(HEAD_COLS[j][i]) for j in range(10)] for i in range(10)]
C10POLY, HEAD_ADJ, HEAD_CHARACTERISTIC = fixed_adjugate_first_column(HEAD_MATRIX)
assert C10POLY and int(C10POLY.degree()) == 0
assert all(not p or int(p.degree()) == 0 for p in HEAD_ADJ)
C10 = C10POLY[0]
AHEAD = fmpq_poly([HEAD_ADJ[i][0] for i in range(6)])
BHEAD = fmpq_poly([HEAD_ADJ[i+6][0] for i in range(4)])
assert AHEAD*E4u+BHEAD*W6u == poly(C10)
STAT["headAdjugateReturns"] += 1

LSTAR = -h*g/(6*m*ee)
d0L, d1L = 2*h**2*(2-7*m)/g, 12*h**2*ee**2/(m*g)
rs, rk = h**2/m, 2*ee**2*h**2/(m*g)
Ec2 = -2*nn*rs*(rs-rk)+2*VV*(m-2)*d0L
Ec3 = 2*VV*(m-2)*d1L
Wc2 = -2*nn*rs**2+2*rk**2-2*nn*rk*rs-nn*h*d0L
Wc3 = -nn*h*d1L
eqr(D0, d0L+d1L*LL)
eqr(E1c, Ec2*LL**2+Ec3*LL**3)
eqr(W1c, Wc2*LL**2+Wc3*LL**3)
ESTAR, WSTAR = Ec2*LSTAR**2+Ec3*LSTAR**3, Wc2*LSTAR**2+Wc3*LSTAR**3
aE, aW = -4*h**3*LSTAR**2/g**2, 4*h**3*LSTAR**2/(m**2*g**2)
eqr(ESTAR, aE*BRat(u_to_cp(E4u)))
eqr(WSTAR, aW*BRat(u_to_cp(W6u)))
dE = Ec2*(LL+LSTAR)+Ec3*(LL**2+LL*LSTAR+LSTAR**2)
dW = Wc2*(LL+LSTAR)+Wc3*(LL**2+LL*LSTAR+LSTAR**2)
eqr(E1c-ESTAR, (LL-LSTAR)*dE)
eqr(W1c-WSTAR, (LL-LSTAR)*dW)
al = BRat(u_to_cp(AHEAD))/(C10*aE)
be = BRat(u_to_cp(BHEAD))/(C10*aW)
Td = al*dE+be*dW
cL = 1/(6*m*ee*CH)
uE, uN, uW = al+(m*ee/g)*Td*cL, -Td*cL, be
eqr(uE*E1c+uN*N1c+uW*W1c, 1)
XI = -uE*E0c-uN*N0c-uW*W0c
AXI, BXI = XI.n, XI.d
HXI = AXI+BXI
assert HXI
ETA2 = BRat(AXI, HXI)
DSTAR = D0*(1+XI)
eqr(1-ETA2, 1/(1+XI))
eqr(XI, BRat(AXI, BXI))
eqr(1+XI, BRat(HXI, BXI))

QP = ES+h**2*sy/g
QE = (6*zz**2/nn+2*(yy-aa-kk)*(m+1-yy)
      +2*(2*FM-3*m-zz)*DT/nn-ES)
JJ = (-6*(5*m-2)*yy**2+(88*m**2-47*m+4)*yy
      -58*m**3+27*m**2+10*m-5)
PP, QQ = m**3*g*QP, m**3*g*QE
UU = PP+QQ
ESHARP = h**2*(m-3)+2*m*(m-2)*sy
WSHARP = h*(2*ee**4-m**3*(g+2*ee**2))-2*m**5*sy
# This is the corrected Nsharp. No old (m-2) omission is retained.
NSHARP = m*dy*h**2*(m-3)+h*sy*(ee*g+m**2*dy)
eqr(NSHARP, m*dy*ESHARP+sy*(h*ee*g+3*m**2*dy))
eqr(E0c, 2*UU/g**2)
eqr(W0c, 2*PP/g**2)
eqr(N0c, m**3*h**2*ee*JJ/(2*g**3))
eqr(E1c, m**3*h**3*dy**2*ESHARP/(ee**4*g**2))
eqr(W1c, h**3*dy**2*WSHARP/(ee**4*g**2))
eqr(N1c, m**3*h**3*dy*NSHARP/(ee**3*g**3))
FPOLY = rat_polynomial(UU*WSHARP-m**3*PP*ESHARP)
GPOLY = rat_polynomial(4*UU*NSHARP-m**3*h**2*dy*JJ*ESHARP)
FCO, GCO = cp_y_coeffs(FPOLY), cp_y_coeffs(GPOLY)
assert len(FCO) == 4 and len(GCO) == 5
LEADF = rat_polynomial(-24*m**4*h**2*ee**2*tt)
LEADG = rat_polynomial(72*m**4*h**2*(7*m**2-14*m+4))
assert u_to_cp(FCO[3]) == LEADF and u_to_cp(GCO[4]) == LEADG
for j, value in enumerate(FCO):
    assert not value or int(value.degree()) <= 13-j
for j, value in enumerate(GCO):
    assert not value or int(value.degree()) <= 12-j
eqr(25*(7*m**2-14*m+4)-(7*tt-42)*tt, -12)

PURE_SUPPORT = (mp*(3*mp-1)*(2*mp-1)*(mp-1)*(5*mp-2))
BASE_SUPPORT = rat_polynomial(m*g*h*ee*dy*sy)
SUPPORT = u_to_cp(PURE_SUPPORT)*(2*YV-MV)*(3*YV-5*MV+1)*HXI
assert SUPPORT
SUPPORT_NODE = xpoly(SUPPORT)
ALL_SUPPORT_RETURNS = []

def paid_polynomial(value, label, support=SUPPORT):
    """Every division is literal; its product is kept as a finite DAG."""
    value, support = cp(value), cp(support)
    assert value and support
    original, remainder = value, value
    quotient_node = XO
    steps = []
    while int(remainder.total_degree()) > 0:
        tick()
        divisor = remainder.gcd(support)
        assert divisor and int(divisor.total_degree()) > 0, (label, cprofile(remainder))
        next_remainder = cexact(remainder, divisor)
        support_quotient = cexact(support, divisor)
        steps.append((remainder, divisor, next_remainder, support_quotient))
        quotient_node = xmul(quotient_node, xpoly(support_quotient))
        remainder = next_remainder
    scalar = remainder.coefficient(0)
    assert scalar
    quotient_node = xscale(1/scalar, quotient_node, label+"_constant")
    record = {"label": label, "original": original, "support": support,
              "power": len(steps), "steps": steps, "quotientNode": quotient_node}
    ALL_SUPPORT_RETURNS.append(record)
    EXPR_RULES.append({"kind": "literal_support_product",
                       "value": xpoly(value), "support": xpoly(support),
                       "power": len(steps), "quotient": quotient_node,
                       "localSteps": [[xpoly(v) for v in step] for step in steps]})
    STAT["literalSupportPayments"] += 1
    return record

# Bxi is paid before Hxi is added. Hxi has the independent 4162 original bridge.
paid_polynomial(BXI, "Bxi_only_old_pure_base_support", BASE_SUPPORT)
for label, value in [("uE", uE), ("uN", uN), ("uW", uW),
                     ("D0", D0), ("L", LL), ("xi", XI)]:
    paid_polynomial(value.d, label+"_actual_denominator", BASE_SUPPORT)
EXPR_RULES.append({
    "kind": "original_pure_head_and_xi_recovery",
    "headCertificate": [xrat(uE, "uE"), xrat(uN, "uN"), xrat(uW, "uW")],
    "headValues": [xrat(E1c), xrat(N1c), xrat(W1c)],
    "xiNumerator": xpoly(AXI), "xiDenominator": xpoly(BXI),
    "Hxi": xpoly(HXI),
    "literalXiDifference": "xi-xi_star=uE*RE+uN*RN+uW*RW",
    "literalHUnitBridge": "Hxi=Bxi*(1+xi_star), 4162(29)-(30)",
    "noXiOrEtaInverse": True,
})

class KL:
    """Finite Laurent polynomial in the actual old unit kappa."""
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
        out = dict(self.t)
        for j, c in other.t.items():
            out[j] = out.get(j, BRat())+c
        return KL(terms=out)
    __radd__ = __add__
    def __sub__(self, other):
        return self+(-KL(other))
    def __rsub__(self, other):
        return KL(other)+(-self)
    def __mul__(self, other):
        other = KL(other)
        out = {}
        for i, a in self.t.items():
            for j, b in other.t.items():
                out[i+j] = out.get(i+j, BRat())+a*b
        return KL(terms=out)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = KL(other)
        assert len(other.t) == 1
        power, value = next(iter(other.t.items()))
        assert value
        return KL(terms={j-power: c/value for j, c in self.t.items()})
    def __rtruediv__(self, other):
        return KL(other)/self
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out, base = KL(1), self
        while power:
            if power & 1:
                out = out*base
            power //= 2
            if power:
                base = base*base
        return out
    def __eq__(self, other):
        return not (self-KL(other))
    def constant(self):
        assert all(j == 0 for j in self.t)
        return self.t.get(0, BRat())

KV, KVI = KL(terms={1: BRat(1)}), KL(terms={-1: BRat(1)})
DELTA2 = KL(DSTAR)*KVI

class Q4:
    """Full free basis 1,eta,delta,eta*delta. No root is selected."""
    def __init__(self, value=0, coefficients=None):
        if isinstance(value, Q4) and coefficients is None:
            self.c = tuple(value.c)
        elif coefficients is not None:
            assert len(coefficients) == 4
            self.c = tuple(KL(c) for c in coefficients)
        else:
            self.c = (KL(value), KL(), KL(), KL())
    def __bool__(self):
        return any(self.c)
    def __neg__(self):
        return Q4(coefficients=[-c for c in self.c])
    def __add__(self, other):
        other = Q4(other)
        return Q4(coefficients=[self.c[i]+other.c[i] for i in range(4)])
    __radd__ = __add__
    def __sub__(self, other):
        return self+(-Q4(other))
    def __rsub__(self, other):
        return Q4(other)+(-self)
    def __mul__(self, other):
        other = Q4(other)
        out = [KL() for _ in range(4)]
        for i, a in enumerate(self.c):
            if not a:
                continue
            for j, b in enumerate(other.c):
                if not b:
                    continue
                ep, dp = i%2+j%2, i//2+j//2
                c = a*b
                if ep == 2:
                    c = c*ETA2
                    ep = 0
                if dp == 2:
                    c = c*DELTA2
                    dp = 0
                out[ep+2*dp] = out[ep+2*dp]+c
        return Q4(coefficients=out)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = Q4(other)
        assert not any(other.c[1:]) and other.c[0]
        return Q4(coefficients=[c/other.c[0] for c in self.c])
    def __rtruediv__(self, other):
        return Q4(other)/self
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out, base = Q4(1), self
        while power:
            if power & 1:
                out = out*base
            power //= 2
            if power:
                base = base*base
        return out
    def __eq__(self, other):
        return not (self-Q4(other))
    def scalar(self):
        assert not any(self.c[1:])
        return self.c[0].constant()
    def eta_pair(self):
        assert not self.c[2] and not self.c[3]
        return self.c[0].constant(), self.c[1].constant()

ETA = Q4(coefficients=[0, 1, 0, 0])
DELTA = Q4(coefficients=[0, 0, 1, 0])

def kl_expr(value, label):
    value = KL(value)
    nodes = []
    for power, coeff in sorted(value.t.items()):
        if power >= 0:
            kn = xpow(KX, power)
        else:
            EXPR.append(("laurent_monomial", KX, power))
            kn = len(EXPR)-1
        nodes.append(xmul(xrat(coeff, label+"_coefficient"), kn))
    return xadd(*nodes)

def q4_expr(value, label):
    value = Q4(value)
    bases = [XO, ETAX, DELTAX, xmul(ETAX, DELTAX)]
    return xadd(*(xmul(kl_expr(c, label+"_basis_"+str(i)), bases[i])
                  for i, c in enumerate(value.c) if c))

PHYSICAL_PARAMETER_LEAVES = []
class X:
    """Actual value plus the complete finite arithmetic expression circuit."""
    def __init__(self, value=0, node=None, label="literal"):
        if isinstance(value, X) and node is None:
            self.v, self.node = value.v, value.node
        else:
            self.v = Q4(value)
            self.node = q4_expr(self.v, label) if node is None else node
    def __bool__(self):
        return bool(self.v)
    def __neg__(self):
        return X(-self.v, xneg(self.node))
    def __add__(self, other):
        other = X(other)
        return X(self.v+other.v, xadd(self.node, other.node))
    __radd__ = __add__
    def __sub__(self, other):
        return self+(-X(other))
    def __rsub__(self, other):
        return X(other)+(-self)
    def __mul__(self, other):
        other = X(other)
        return X(self.v*other.v, xmul(self.node, other.node))
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = X(other)
        inverse = Q4(1)/other.v
        inverse_node = q4_expr(inverse, "actual_paid_scalar_inverse")
        assert other.v*inverse == Q4(1)
        EXPR_RULES.append({"kind": "exact_scalar_inverse_in_two_monic_model",
                           "scalar": other.node, "inverse": inverse_node})
        return X(self.v*inverse, xmul(self.node, inverse_node))
    def __rtruediv__(self, other):
        return X(other)/self
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return X(self.v**power, xpow(self.node, power))
    def __eq__(self, other):
        return self.v == X(other).v

def par(value, name):
    result = X(value, label=name)
    PHYSICAL_PARAMETER_LEAVES.append({"name": name, "node": result.node,
                                       "value": result.v})
    return result

EK, EKI = par(KV, "kappa"), par(KVI, "kappa_inverse")
EETA, EDELTA = par(ETA, "eta"), par(DELTA, "delta")
EA, EN = par(aa, "a"), par(nn, "n")
EM, EZ, EDT = par(m, "m"), par(zz, "z"), par(DT, "d_top")
EXI, ESIG, EL = par(XI, "xi_star"), par(sigma, "sigma"), par(LL, "L")
EBW, ECW = EN*(1-EETA)/2, EN*(1+EETA)/2
BB = par(yy, "y")+ESIG*EXI+ESIG*(1+EXI)*EETA
CC = par(yy, "y")+ESIG*EXI-ESIG*(1+EXI)*EETA
ELLE = par(2*kk/nn, "ell_zero")*(1+EXI)
theta = EETA*(1-2*EL)
w0, r0 = (1+theta)/2, (theta-1)/2
nu0 = -EM*EL*EETA
q0 = -EZ*EL*EETA
ww, rr, nu = w0*EDELTA, r0*EDELTA, nu0*EDELTA
pp, qq = EZ*EKI, q0*EDELTA*EKI
HB, HC = BB-EA-ECW*ELLE, CC-EA-EBW*ELLE
HACT = EBW*HB+ECW*HC
ST = EDT-EA*EZ-HACT
hhG, jjG, ssG = HB*EKI, HC*EKI, ST*(EKI**2)

T0 = [X(), X(), pp, X(1), X(1)]
T1 = [X(), -2*pp, qq, ww, rr]
T2 = [pp, qq, ssG, hhG, jjG]
TB = [X(1), ww, hhG, X(), ELLE]
TC = [X(1), rr, jjG, ELLE, X()]

def vadd(left, right):
    return [left[i]+right[i] for i in range(5)]
def vscale(value, scalar):
    scalar = X(scalar)
    return [scalar*entry for entry in value]
def vsum(values):
    out = [X() for _ in range(5)]
    for value in values:
        out = vadd(out, value)
    return out
def vmul(left, right):
    return [left[0]*right[0],
            left[0]*right[1]+left[1]*right[0],
            left[0]*right[2]+left[1]*right[1]+left[2]*right[0],
            left[3]*right[3], left[4]*right[4]]
def vpow(value, power):
    out = [X(1), X(), X(), X(1), X(1)]
    for _ in range(power):
        out = vmul(out, value)
    return out
def tau(value):
    return EA*value[0]+EK*value[2]+EBW*value[3]+ECW*value[4]
def Dop(value):
    return vsum([vscale(T0, EA*value[0]+EK*value[2]),
                 vscale(T2, EK*value[0]), vscale(T1, EK*value[1]),
                 vscale(TB, EBW*value[3]), vscale(TC, ECW*value[4])])

ONEV = [X(1), X(), X(), X(1), X(1)]
DV = Dop(ONEV)
FACT = tau(DV)/2
assert tau(ONEV) == X(1)
assert DV == [EM, nu, EDT*EKI, BB, CC]
assert FACT == X(FM)
assert HACT == X(HT)

def Pfun(value):
    mu = tau(value)
    return tau(vpow(value, 3))/2-3*mu*tau(vpow(value, 2))/2+mu**3
def Nfun(value):
    mu = tau(value)
    return (tau(vmul(vadd(DV, vscale(ONEV, -FACT)), vmul(value, value)))/2
            -mu*tau(vmul(DV, value))+FACT*mu**2
            +tau(vmul(value, Dop(value)))/4)
def Npolar(left, right):
    return Nfun(vadd(left, right))-Nfun(left)-Nfun(right)

mu0, mu1, mu2 = tau(T0), tau(T1), tau(T2)
a00, a01 = tau(vmul(T0, T0)), tau(vmul(T0, T1))
a02, a11 = tau(vmul(T0, T2)), tau(vmul(T1, T1))
PONE = (3*tau(vmul(vmul(T0, T0), T1))/2
        -3*(mu1*a00+2*mu0*a01)/2+3*mu0**2*mu1)
PTWO = (3*(tau(vmul(vmul(T0, T0), T2))
            +tau(vmul(T0, vmul(T1, T1))))/2
        -3*(mu2*a00+2*mu1*a01+mu0*(2*a02+a11))/2
        +3*mu0**2*mu2+3*mu0*mu1**2)
EV = vsum([vscale(vmul(T0, T0), EA),
           vscale(vmul(T0, T2), 2*EK), vscale(vmul(T1, T1), EK),
           vscale(vmul(TB, TB), EBW), vscale(vmul(TC, TC), ECW),
           vscale(Dop(DV), -2), vscale(vmul(DV, DV), -2),
           vscale(DV, 4*FACT)])
LABELS = ["P0", "P1", "P2", "PB", "PC", "N0", "N1", "N2", "NB", "NC",
          "E0", "E1", "E2", "EB", "EC"]
RAW = [Pfun(T0), PONE, PTWO, Pfun(TB), Pfun(TC),
       Nfun(T0), Npolar(T0, T1), Npolar(T0, T2)+Nfun(T1),
       Nfun(TB), Nfun(TC), EV[0], EV[1], EV[2], EV[3], EV[4]]
WEIGHTS = [1 if i in (2, 7, 12) else 0 for i in range(15)]
SCALED = [(EK if WEIGHTS[i] else X(1))*RAW[i] for i in range(15)]
RAW_PAIR, RAW_DEN, RAW_NUMPAIR = [], [], []
for i, value in enumerate(SCALED):
    tick()
    p0, p1 = value.v.eta_pair()
    den = cp_lcm([p0.d, p1.d])
    pair = (cexact(den, p0.d)*p0.n, cexact(den, p1.d)*p1.n)
    assert value.v == Q4(BRat(pair[0], den))+Q4(BRat(pair[1], den))*ETA
    RAW_PAIR.append((p0, p1))
    RAW_DEN.append(den)
    RAW_NUMPAIR.append(pair)
    paid_polynomial(den, "actual_RAW_DEN_"+str(i))
    STAT["physicalValues"] += 1
    STAT["physicalWeightReturns"] += 1
ZERO_ROWS = (0, 1, 2, 5, 6, 10, 11)
assert all(not RAW[i].v for i in ZERO_ROWS)

# Full actual eight-row contraction. The first three are K_E/K_N/K_W
# AFTER D and xi recovery, not unstarred raw E2/N2 polynomials.
JX = [SCALED[12], SCALED[7],
      EBW*SCALED[13]+ECW*SCALED[14],
      EBW*SCALED[3]+ECW*SCALED[4],
      EBW*SCALED[8]+ECW*SCALED[9],
      EETA*(SCALED[3]-SCALED[4]),
      EETA*(SCALED[8]-SCALED[9]),
      EETA*(SCALED[13]-SCALED[14])]
JLABELS = ["K_E", "K_N", "K_W", "weighted_P", "weighted_N",
           "xi_OP", "xi_ON", "xi_OE"]
JVAL = [value.v.scalar() for value in JX]
eqr(JVAL[0], E0c+E1c*XI)
eqr(JVAL[1], N0c+N1c*XI)
eqr(JVAL[2], W0c+W1c*XI)
eqr(uE*JVAL[0]+uN*JVAL[1]+uW*JVAL[2], 0)

SS = 2*yy+2*sigma*XI
PI = yy**2+(2*yy*sigma-sigma**2)*XI
ELL = (2*kk/nn)*(1+XI)
TCUT = 1-2*LL
TM2 = nn*(yy**2+sigma**2*XI)
TM3 = nn*(yy**3+3*yy*sigma**2*XI+2*sigma**3*XI**2)
U0 = 2*MM-aa*nn-4*LAM
QCUT = yy+sigma*(1+2*XI)
PWSTAR = (2*TM3-6*TM2+3*(1+aa)*MM-2*aa*nn
          +LAM*(2*ELL**2-6-3*ELL*SS+6*SS)
          +3*nn*D0*((1-yy)*(BRat(1)/4+LL**2*XI)
                     -sigma*TCUT*XI/2))/2
CNW = (((m-FM)/2+zz/4)*U0+3*nn*DT/4-nn*HT/4-MM*DT
       +(FM-m)*TM2
       +LAM*(ELL*(SS/2-FM-nn)-2*PI+(m+1)*SS-aa))
BW0 = nn*(nn-FM)/8-LAM/4
BW1 = (nn*LL**2*((nn-FM+zz)/2+m*(1-yy))
       +m*nn*sigma*LL/2+LAM*(LL**2-LL))
NWSTAR = CNW+D0*(BW0+BW1*XI)
QPCUT = TCUT*(1-SS/2)-sigma*(1+XI+XI*TCUT**2)/2
QNCUT = ((nn-FM)*TCUT-zz*LL)/2+kk*(-BRat(1)/4+XI*(LL**2-LL)) \
        -m*LL*(1-SS/2-sigma*XI*TCUT)
OP = (sigma*(2*(SS**2-PI)-6*SS+3*(1+aa))
      +kk*(ELL**2-3+(6-3*ELL)*QCUT)+3*D0*QPCUT/2)
ON = (2*sigma*((m-FM)*(1-SS)-DT+zz/2)
      +2*kk*(FM-m-PI+m*QCUT-zz/2+(SS-aa)/2
              +ELL*(yy-sigma-FM-nn)/2)+D0*QNCUT)
OE = (2*sigma*(4*FM-2*ee-2*SS)
      +2*kk*(ELL+2*ee+2*sigma-2*yy)+D0*(1+2*ee*LL))
for actual, expected in zip(JVAL[3:],
                            [PWSTAR, NWSTAR, XI*OP, XI*ON, XI*OE]):
    eqr(actual, expected)
NUM = [value.n for value in JVAL]
DEN = [value.d for value in JVAL]
for i in range(8):
    paid_polynomial(DEN[i], "contracted_actual_DEN_"+str(i))
    assert BRat(NUM[i]) == BRat(DEN[i])*JVAL[i]
    STAT["contractedRows"] += 1

TAG = [[Q4() for _ in range(15)] for _ in range(8)]
TAG[0][12] = Q4(1)
TAG[1][7] = Q4(1)
for i, left, right in [(2, 13, 14), (3, 3, 4), (4, 8, 9)]:
    TAG[i][left], TAG[i][right] = EBW.v, ECW.v
for i, left, right in [(5, 3, 4), (6, 8, 9), (7, 13, 14)]:
    TAG[i][left], TAG[i][right] = ETA, -ETA
for i in range(8):
    assert sum((TAG[i][j]*SCALED[j].v for j in range(15)), Q4()) == Q4(JVAL[i])

# A single complete ordinary 8 -> actual 15 NUM bridge, including eta^2.
# U8*N_i = sum_j (Aij+Bij*eta)*(RAWNUM0_j+RAWNUM1_j*eta)
#          + QETA_COFACTOR_i*(Hxi*eta^2-Axi).
PRE_RAW_TAGS = []
for i in range(8):
    row = []
    for j in range(15):
        v = Q4(BRat(DEN[i], RAW_DEN[j]))*TAG[i][j]
        row.append(v.eta_pair())
    PRE_RAW_TAGS.append(row)
DRAW = cp_lcm([c.d for row in PRE_RAW_TAGS for pair in row for c in pair])
paid_polynomial(DRAW, "common_actual_eight_to_fifteen_denominator")
U8 = HXI*DRAW
paid_polynomial(U8, "ordinary_eight_to_fifteen_unit")
RAW_BRIDGE_TAGS, RAW_BRIDGE_QETA = [], []
for i in range(8):
    pre = [(cexact(DRAW, a.d)*a.n, cexact(DRAW, b.d)*b.n)
           for a, b in PRE_RAW_TAGS[i]]
    tags = [(HXI*a, HXI*b) for a, b in pre]
    qeta = -sum((pre[j][1]*RAW_NUMPAIR[j][1] for j in range(15)), CZ)
    constant = U8*NUM[i]-sum(
        (tags[j][0]*RAW_NUMPAIR[j][0] for j in range(15)), CZ)
    odd = -sum((tags[j][0]*RAW_NUMPAIR[j][1]
                +tags[j][1]*RAW_NUMPAIR[j][0] for j in range(15)), CZ)
    square = -sum((tags[j][1]*RAW_NUMPAIR[j][1] for j in range(15)), CZ)
    assert constant == -qeta*AXI and not odd and square == qeta*HXI
    RAW_BRIDGE_TAGS.append(tags)
    RAW_BRIDGE_QETA.append(qeta)
    STAT["ordinaryRawBridges"] += 1

# F and G are returned to the same actual K_E/K_N/K_W numerators.
pf = ee**4*g**4/(2*dy**2*h**3)
pg = 2*ee**3*g**5/(m**3*h**3*dy)
FTAG_R = [BRat() for _ in range(8)]
GTAG_R = [BRat() for _ in range(8)]
FTAG_R[0], FTAG_R[2] = pf*W1c/BRat(DEN[0]), -pf*E1c/BRat(DEN[2])
GTAG_R[0], GTAG_R[1] = pg*N1c/BRat(DEN[0]), -pg*E1c/BRat(DEN[1])
eqr(sum((FTAG_R[i]*BRat(NUM[i]) for i in range(8)), BRat()), BRat(FPOLY))
eqr(sum((GTAG_R[i]*BRat(NUM[i]) for i in range(8)), BRat()), BRat(GPOLY))
UF = cp_lcm([v.d for v in FTAG_R])
UG = cp_lcm([v.d for v in GTAG_R])
FTAG = [cexact(UF, v.d)*v.n for v in FTAG_R]
GTAG = [cexact(UG, v.d)*v.n for v in GTAG_R]
assert sum((FTAG[i]*NUM[i] for i in range(8)), CZ) == UF*FPOLY
assert sum((GTAG[i]*NUM[i] for i in range(8)), CZ) == UG*GPOLY
paid_polynomial(UF, "F_complete_original_numerator_bridge_unit")
paid_polynomial(UG, "G_complete_original_numerator_bridge_unit")
STAT["FGSourceBridges"] += 2

S7_COLS = []
for shift in range(4):
    S7_COLS.append([UZ]*shift+FCO+[UZ]*(3-shift))
for shift in range(3):
    S7_COLS.append([UZ]*shift+GCO+[UZ]*(2-shift))
assert all(len(col) == 7 for col in S7_COLS)
S7 = [[S7_COLS[j][i] for j in range(7)] for i in range(7)]
RCOVER, ADJ7, CHARACTERISTIC7 = fixed_adjugate_first_column(S7)
assert RCOVER and int(RCOVER.degree()) <= 76
AR = cp_from_y_coeffs(ADJ7[:4])
BR = cp_from_y_coeffs(ADJ7[4:])
assert AR*FPOLY+BR*GPOLY == u_to_cp(RCOVER)
UR = UF*UG
RTAG = [AR*UG*FTAG[i]+BR*UF*GTAG[i] for i in range(8)]
assert sum((RTAG[i]*NUM[i] for i in range(8)), CZ) == UR*u_to_cp(RCOVER)
paid_polynomial(UR, "R_complete_original_numerator_bridge_unit")
STAT["sevenAdjugateReturns"] += 1

NUM_NODES = [xpoly(value) for value in NUM]
RAW_NUMPAIR_NODES = [[xpoly(a), xpoly(b)] for a, b in RAW_NUMPAIR]
RAW_DEN_NODES = [xpoly(value) for value in RAW_DEN]
UF_NODE, UG_NODE, UR_NODE = xpoly(UF), xpoly(UG), xpoly(UR)
U8_NODE, F_NODE, G_NODE, R_NODE = xpoly(U8), xpoly(FPOLY), xpoly(GPOLY), xpoly(u_to_cp(RCOVER))
FTAG_NODES = [xpoly(v) for v in FTAG]
GTAG_NODES = [xpoly(v) for v in GTAG]
RTAG_NODES = [xpoly(v) for v in RTAG]
RAW_BRIDGE_NODES = [[[xpoly(a), xpoly(b)] for a, b in row] for row in RAW_BRIDGE_TAGS]
RAW_QETA_NODES = [xpoly(v) for v in RAW_BRIDGE_QETA]
EXPR_RULES.extend([
    {"kind": "expanded_F_original_eight", "unit": UF_NODE,
     "F": F_NODE, "tags": FTAG_NODES, "num": NUM_NODES},
    {"kind": "expanded_G_original_eight", "unit": UG_NODE,
     "G": G_NODE, "tags": GTAG_NODES, "num": NUM_NODES},
    {"kind": "expanded_seven_column_adjugate_and_R_original_eight",
     "R": R_NODE, "unit": UR_NODE, "tags": RTAG_NODES, "num": NUM_NODES,
     "AR": xpoly(AR), "BR": xpoly(BR), "F": F_NODE, "G": G_NODE},
    {"kind": "expanded_eight_to_actual_fifteen_eta_model",
     "unit": U8_NODE, "eightNum": NUM_NODES,
     "fifteenNumeratorPairs": RAW_NUMPAIR_NODES,
     "fifteenActualDenominators": RAW_DEN_NODES, "kappaPowers": WEIGHTS,
     "allTags": RAW_BRIDGE_NODES, "etaCofactors": RAW_QETA_NODES,
     "etaModel": {"Hxi": xpoly(HXI), "Axi": xpoly(AXI), "eta": ETAX}},
])

# Every rational expression leaf already formed has its actual old support proof.
# Later field operations use polynomial representatives and only QQ constants.
LEAF_SUPPORT_RETURNS = []
for node, denominator, label in list(EXPR_RATIONAL_DENOMINATORS):
    LEAF_SUPPORT_RETURNS.append(
        (node, paid_polynomial(denominator, "expression_"+str(node)+"_"+label)))
emit("ALL_FIFTEEN_EIGHT_CONTRACTED_RAW_BRIDGES_AND_CORRECT_R_RETURNED",
     allFifteen=[
        {"index": i, "label": LABELS[i], "weight": WEIGHTS[i],
         "constantNum": cprofile(RAW_NUMPAIR[i][0]),
         "etaNum": cprofile(RAW_NUMPAIR[i][1]), "actualDen": cprofile(RAW_DEN[i])}
        for i in range(15)],
     exactZeroRows=list(ZERO_ROWS),
     allEight=[{"index": i, "label": JLABELS[i],
                "num": cprofile(NUM[i]), "den": cprofile(DEN[i])} for i in range(8)],
     xiNumerator=cprofile(AXI), xiDenominator=cprofile(BXI), Hxi=cprofile(HXI),
     support=cprofile(SUPPORT), UF=cprofile(UF), UG=cprofile(UG), UR=cprofile(UR),
     F=cprofile(FPOLY), G=cprofile(GPOLY), R=uprofile(RCOVER),
     actualEightToFifteenUnit=cprofile(U8), statistics=dict(STAT),
     noFieldStarted=True, noUnknownNormInverted=True)

# Exactly one complete factorization, after all source/ordinary bridges.
factor_content, factor_list = RCOVER.factor(monic=True)
FACTORS = [(poly(factor), int(multiplicity)) for factor, multiplicity in factor_list]
FACTORS.sort(key=lambda fm: (
    int(fm[0].degree()),
    tuple(str(fm[0][i]) for i in range(int(fm[0].degree())+1))))
factor_back = poly(factor_content)
for factor, multiplicity in FACTORS:
    assert multiplicity >= 1 and int(factor.degree()) >= 1
    assert factor[int(factor.degree())] == 1
    factor_back = factor_back*factor**multiplicity
assert factor_back == RCOVER
STAT["QQFactorizations"] += 1
STAT["factorProductReturns"] += 1
emit("COMPLETE_R_QQ_FACTORIZATION_WITH_ORIGINAL_MULTIPLICITIES",
     R=uprofile(RCOVER), content=str(factor_content),
     factors=[{"index": i, "originalMultiplicity": e, **uprofile(f)}
              for i, (f, e) in enumerate(FACTORS)],
     fullProductReturned=True, noSquarefreeReplacement=True,
     noYFactorizationOrRootSelection=True, statistics=dict(STAT))

# Complete monic-model remainder circuits, built once before the first field.
# Each quotient is a finite expression DAG with actual polynomial leaves.
# No huge expanded final fifteen-multiplier object is constructed.
ETA_REL_NODE = xrat(ETA2, "actual_eta_monic_relation_coefficient")
DELTA_REL_NODE = kl_expr(DELTA2, "actual_delta_monic_relation_coefficient")
QETA_MONIC_NODE = xadd(xpow(ETAX, 2), xneg(ETA_REL_NODE))
QDELTA_MONIC_NODE = xadd(xpow(DELTAX, 2), xneg(DELTA_REL_NODE))
NORMAL_CACHE = {}
CONTAINS_QUAD_CACHE = {}
COEFFICIENT_VALUES = {}
NORMAL_FORM_RULES = []

def expression_children(node):
    data = EXPR[node]
    kind = data[0]
    if kind == "add":
        return data[1]
    if kind in ("multiply",):
        return data[1:3]
    if kind in ("negate", "power"):
        return (data[1],)
    return ()

def iterative_cached(root, cache, children, compute):
    """Explicit finite DFS stack: no dependence on Python recursion depth."""
    stack = [(root, False)]
    while stack:
        node, expanded = stack.pop()
        if node in cache:
            continue
        tick()
        if expanded:
            compute(node)
        else:
            stack.append((node, True))
            for child in reversed(tuple(children(node))):
                if child not in cache:
                    stack.append((child, False))
    return cache[root]

def _contains_quad_one(node):
    if node in CONTAINS_QUAD_CACHE:
        return CONTAINS_QUAD_CACHE[node]
    data = EXPR[node]
    if data[0] == "symbol":
        value = data[1] in ("eta", "delta")
    else:
        value = any(contains_quad(k) for k in expression_children(node))
    CONTAINS_QUAD_CACHE[node] = value
    return value

def contains_quad(node):
    return iterative_cached(node, CONTAINS_QUAD_CACHE, expression_children,
                            _contains_quad_one)

def reduced_expression(coefficients):
    return xadd(coefficients[0], xmul(coefficients[1], ETAX),
                xmul(coefficients[2], DELTAX),
                xmul(coefficients[3], xmul(ETAX, DELTAX)))

def normal_product(left, right, original_right, output_node):
    ac, ae, ad = left
    bc, be, bd = right
    convoluted = {(i, j): XZ for i in range(3) for j in range(3)}
    for i in range(4):
        for j in range(4):
            ep, dp = i%2+j%2, i//2+j//2
            convoluted[(ep, dp)] = xadd(convoluted[(ep, dp)], xmul(ac[i], bc[j]))
    local_delta = xadd(*[
        xmul(convoluted[(ep, 2)], xpow(ETAX, ep)) for ep in range(3)])
    rem = {}
    for ep in range(3):
        rem[(ep, 0)] = xadd(convoluted[(ep, 0)],
                            xmul(DELTA_REL_NODE, convoluted[(ep, 2)]))
        rem[(ep, 1)] = convoluted[(ep, 1)]
    local_eta = xadd(rem[(2, 0)], xmul(rem[(2, 1)], DELTAX))
    coefficients = [
        xadd(rem[(0, 0)], xmul(ETA_REL_NODE, rem[(2, 0)])),
        rem[(1, 0)],
        xadd(rem[(0, 1)], xmul(ETA_REL_NODE, rem[(2, 1)])),
        rem[(1, 1)]]
    left_reduced = reduced_expression(ac)
    eta_cofactor = xadd(xmul(ae, original_right), xmul(left_reduced, be), local_eta)
    delta_cofactor = xadd(xmul(ad, original_right), xmul(left_reduced, bd), local_delta)
    NORMAL_FORM_RULES.append({
        "kind": "two_monic_product_division",
        "output": output_node, "leftCoefficients": ac, "rightCoefficients": bc,
        "leftEtaCofactor": ae, "leftDeltaCofactor": ad,
        "rightEtaCofactor": be, "rightDeltaCofactor": bd,
        "originalRight": original_right, "leftReduced": left_reduced,
        "convolution": [[ep, dp, convoluted[(ep, dp)]]
                        for ep in range(3) for dp in range(3)],
        "localDeltaQuotient": local_delta, "localEtaQuotient": local_eta,
        "coefficients": coefficients, "etaCofactor": eta_cofactor,
        "deltaCofactor": delta_cofactor})
    return coefficients, eta_cofactor, delta_cofactor

def _normal_form_one(node):
    if node in NORMAL_CACHE:
        return NORMAL_CACHE[node]
    tick()
    data = EXPR[node]
    kind = data[0]
    if not contains_quad(node):
        result = ([node, XZ, XZ, XZ], XZ, XZ)
    elif kind == "symbol":
        assert data[1] in ("eta", "delta")
        result = ([XZ, XO, XZ, XZ] if data[1] == "eta"
                  else [XZ, XZ, XO, XZ], XZ, XZ)
    elif kind == "add":
        children = [normal_form(k) for k in data[1]]
        result = ([xadd(*(a[0][i] for a in children)) for i in range(4)],
                  xadd(*(a[1] for a in children)),
                  xadd(*(a[2] for a in children)))
    elif kind == "negate":
        c, a, b = normal_form(data[1])
        result = ([xneg(v) for v in c], xneg(a), xneg(b))
    elif kind == "multiply":
        result = normal_product(normal_form(data[1]), normal_form(data[2]),
                                data[2], node)
    elif kind == "power":
        base, power = data[1], data[2]
        assert power >= 0
        result = ([XO, XZ, XZ, XZ], XZ, XZ)
        nr = normal_form(base)
        for j in range(1, power+1):
            current_node = node if j == power else xpow(base, j)
            result = normal_product(result, nr, base, current_node)
    else:
        raise AssertionError(("unsupported monic-model circuit node", kind))
    assert all(not contains_quad(k) for k in result[0])
    NORMAL_CACHE[node] = result
    return result

def normal_form(node):
    return iterative_cached(node, NORMAL_CACHE, expression_children, _normal_form_one)

def _evaluate_coefficient_one(node):
    """Exact Laurent evaluation only for eta/delta-free remainder coefficients."""
    if node in COEFFICIENT_VALUES:
        return COEFFICIENT_VALUES[node]
    tick()
    assert not contains_quad(node)
    data = EXPR[node]
    kind = data[0]
    if kind == "polynomial":
        result = KL(BRat(EXPR_LEAF_VALUES[node]))
    elif kind == "rational_leaf":
        result = KL(BRat(EXPR_LEAF_VALUES[data[1]], EXPR_LEAF_VALUES[data[2]], False))
    elif kind == "symbol":
        assert data[1] == "kappa"
        result = KV
    elif kind == "laurent_monomial":
        assert data[1] == KX
        result = KL(terms={data[2]: BRat(1)})
    elif kind == "add":
        result = sum((evaluate_coefficient(k) for k in data[1]), KL())
    elif kind == "negate":
        result = -evaluate_coefficient(data[1])
    elif kind == "multiply":
        result = evaluate_coefficient(data[1])*evaluate_coefficient(data[2])
    elif kind == "power":
        result = evaluate_coefficient(data[1])**data[2]
    else:
        raise AssertionError(("unsupported exact coefficient node", kind))
    COEFFICIENT_VALUES[node] = result
    return result

def evaluate_coefficient(node):
    return iterative_cached(node, COEFFICIENT_VALUES, expression_children,
                            _evaluate_coefficient_one)

RAW_MODEL_RETURNS = []
for i in range(15):
    coefficients, qe, qd = normal_form(SCALED[i].node)
    evaluated = [evaluate_coefficient(k) for k in coefficients]
    assert all(evaluated[j] == SCALED[i].v.c[j] for j in range(4))
    assert not evaluated[2] and not evaluated[3]
    a, b = RAW_PAIR[i]
    assert evaluated[0] == KL(a) and evaluated[1] == KL(b)
    record = {
        "index": i, "label": LABELS[i],
        "unscaledActualExpression": RAW[i].node,
        "scaledActualExpression": SCALED[i].node, "kappaPower": WEIGHTS[i],
        "remainderCoefficients": coefficients,
        "etaMonicCofactor": qe, "deltaMonicCofactor": qd,
        "actualNumerators": RAW_NUMPAIR_NODES[i],
        "actualDenominator": RAW_DEN_NODES[i]}
    RAW_MODEL_RETURNS.append(record)
EXPR_RULES.append({
    "kind": "all_fifteen_complete_monic_remainder_circuits",
    "etaMonic": QETA_MONIC_NODE, "deltaMonic": QDELTA_MONIC_NODE,
    "completeLocalDivisionRules": NORMAL_FORM_RULES,
    "allFifteenReturns": RAW_MODEL_RETURNS,
    "exactRemainderCoefficientsCheckedInFormalLaurentRing": True})

# Literal xi substitution of the full physical P/N/E circuit, including D,F,tau.
# This is a finite difference, not an identification of eta=0 and eta^2=0.
XI_ORIGINAL = xsymbol("xi_original")
J0_ORIGINAL = xsymbol("j0_original")
XI_DIFFERENCE = xadd(XI_ORIGINAL, xneg(EXI.node))
XI_TELESCOPING = []
XI_DIFF_CACHE = {}

def _xi_difference_one(node):
    if node in XI_DIFF_CACHE:
        return XI_DIFF_CACHE[node]
    if node == EXI.node:
        result = (XI_ORIGINAL, XO)
    else:
        data, kind = EXPR[node], EXPR[node][0]
        children = expression_children(node)
        if not children:
            result = (node, XZ)
        elif kind == "add":
            pieces = [xi_difference(k) for k in children]
            result = (xadd(*(p[0] for p in pieces)), xadd(*(p[1] for p in pieces)))
        elif kind == "negate":
            u, q = xi_difference(children[0])
            result = (xneg(u), xneg(q))
        elif kind == "multiply":
            ua, qa = xi_difference(children[0])
            ub, qb = xi_difference(children[1])
            result = (xmul(ua, ub),
                      xadd(xmul(qa, ub), xmul(children[0], qb)))
        elif kind == "power":
            u, q = xi_difference(children[0])
            exponent = data[2]
            summands = [xmul(xpow(u, exponent-1-j), xpow(children[0], j))
                        for j in range(exponent)]
            result = (xpow(u, exponent), xmul(q, xadd(*summands)))
        else:
            raise AssertionError(("unsupported finite xi difference", kind))
    XI_DIFF_CACHE[node] = result
    XI_TELESCOPING.append({"starred": node, "original": result[0],
                           "differenceQuotient": result[1]})
    return result

def xi_difference(node):
    return iterative_cached(node, XI_DIFF_CACHE,
                            lambda k: () if k == EXI.node else expression_children(k),
                            _xi_difference_one)

RAW_ORIGINAL_XI, RAW_XI_DIFFERENCES = [], []
for value in RAW:
    original, difference = xi_difference(value.node)
    RAW_ORIGINAL_XI.append(original)
    RAW_XI_DIFFERENCES.append(difference)
EXPR_RULES.append({
    "kind": "full_physical_xi_finite_difference",
    "starredParameter": EXI.node, "originalParameter": XI_ORIGINAL,
    "difference": XI_DIFFERENCE, "completeRules": XI_TELESCOPING,
    "allOriginalRawExpressions": RAW_ORIGINAL_XI,
    "allRawDifferenceQuotients": RAW_XI_DIFFERENCES,
    "identity": "RAW_i(xi)-RAW_i(xi_star)=(xi-xi_star)*difference_i"})

# Retain full polynomial leaves; transient exact coefficient values are no longer needed.
# All monic cofactors remain defined by the complete expression circuit above.
COEFFICIENT_VALUES.clear()
emit("ALL_FIFTEEN_FULL_MONIC_COFACTORS_AND_XI_TELESCOPING_RETURNED",
     sourceCount=len(RAW_MODEL_RETURNS),
     monicDivisionRules=len(NORMAL_FORM_RULES),
     xiDifferenceRules=len(XI_TELESCOPING),
     actualEtaZeroThickness="eta^2=xi_star/(1+xi_star), never eta=0",
     formalDeltaRelation="delta^2=D0*(1+xi_star)/kappa",
     expressionNodes=len(EXPR), completePolynomialLeafCount=len(EXPR_LEAF_VALUES),
     noExpandedGlobalFifteenMultiplierClaim=True)

FIELD_MODULUS = None
FIELD_INDEX = None
FIELD_INVERSE_CACHE = {}
ALL_INVERSE_RETURNS = []
ALL_MODULUS_RETURNS = []
ALL_COLUMN_RETURNS = []
ALL_BASE_RETURNS = []
ALL_QUOTIENT_RETURNS = []
ALL_OPEN_THICK_INPUTS = []
FIELD_RESULTS = []

def freduce(value):
    assert FIELD_MODULUS is not None
    return udivrem(value, FIELD_MODULUS)[1]

def finverse(value):
    value = freduce(value)
    assert value
    key = str(value)
    if key in FIELD_INVERSE_CACHE:
        return FIELD_INVERSE_CACHE[key]
    r0, r1 = value, FIELD_MODULUS
    s0, s1, t0, t1 = UO, UZ, UZ, UO
    while r1:
        q, r = udivrem(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0-q*s1
        t0, t1 = t1, t0-q*t1
    assert r0 and int(r0.degree()) == 0
    scale = fmpq(1)/r0[0]
    s0, t0 = s0*scale, t0*scale
    assert s0*value+t0*FIELD_MODULUS == UO
    inverse = freduce(s0)
    q, r = udivrem(inverse*value-UO, FIELD_MODULUS)
    assert not r and inverse*value-q*FIELD_MODULUS == UO
    ALL_INVERSE_RETURNS.append({
        "field": FIELD_INDEX, "modulus": FIELD_MODULUS,
        "value": value, "inverse": inverse,
        "BezoutS": s0, "BezoutT": t0, "reducedCofactor": -q})
    FIELD_INVERSE_CACHE[key] = inverse
    STAT["fieldInverses"] += 1
    return inverse

class CF:
    """Whole characteristic-zero field QQ[m]/phi, never an embedding."""
    def __init__(self, value=0):
        self.v = value.v if isinstance(value, CF) else freduce(poly(value))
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
        return CF(self.v*finverse(other.v))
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

def fp(values):
    out = [CF(v) for v in values]
    while out and not out[-1]:
        out.pop()
    return out
def fadd(left, right):
    return fp([(left[i] if i < len(left) else CF())
               +(right[i] if i < len(right) else CF())
               for i in range(max(len(left), len(right)))])
def fneg(value):
    return [-v for v in value]
def fsub(left, right):
    return fadd(left, fneg(right))
def fscale(value, scalar):
    scalar = CF(scalar)
    return fp([scalar*v for v in value])
def fmul(left, right):
    tick()
    if not left or not right:
        return []
    out = [CF() for _ in range(len(left)+len(right)-1)]
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                if b:
                    out[i+j] = out[i+j]+a*b
    return fp(out)
def fpow(value, power):
    assert isinstance(power, int) and power >= 0
    out, base = [CF(1)], value
    while power:
        if power & 1:
            out = fmul(out, base)
        power //= 2
        if power:
            base = fmul(base, base)
    return out
def fshift(value, power):
    return [CF()]*power+list(value) if value else []
def feq(left, right):
    return not fsub(left, right)
def flift(value):
    return cp_from_y_coeffs([v.v for v in value])
def fprofile(value):
    return cprofile(flift(value))

def full_modulus(value, label, modulus=None, keep=True):
    value = cp(value)
    modulus = FIELD_MODULUS if modulus is None else poly(modulus)
    qs, rs = [], []
    for coefficient in cp_y_coeffs(value):
        q, r = udivrem(coefficient, modulus)
        qs.append(q)
        rs.append(r)
    quotient, remainder = cp_from_y_coeffs(qs), cp_from_y_coeffs(rs)
    assert quotient*u_to_cp(modulus)+remainder == value
    if keep:
        ALL_MODULUS_RETURNS.append({
            "field": FIELD_INDEX, "label": label, "original": value,
            "modulus": modulus, "quotient": quotient, "remainder": remainder})
        STAT["modulusReturns"] += 1
    reduced = fp([CF(v) for v in rs]) if modulus == FIELD_MODULUS else None
    if reduced is not None:
        assert flift(reduced) == remainder
    return reduced, quotient, remainder

def cubic_divrem(value, monic):
    value, monic = fp(value), fp(monic)
    assert len(monic) == 4 and monic[3] == CF(1)
    rem = list(value)
    quo = [CF() for _ in range(max(0, len(rem)-3))]
    while len(rem) >= 4:
        tick()
        j, a = len(rem)-4, rem[-1]
        quo[j] = quo[j]+a
        rem = fsub(rem, fshift(fscale(monic, a), j))
    quo, rem = fp(quo), fp(rem)
    assert feq(value, fadd(fmul(quo, monic), rem))
    STAT["cubicReductions"] += 1
    return quo, rem

def vector(value):
    assert len(value) <= 3
    return list(value)+[CF()]*(3-len(value))
def v3add(left, right):
    return [left[i]+right[i] for i in range(3)]
def v3sub(left, right):
    return [left[i]-right[i] for i in range(3)]
def v3scale(value, scalar):
    return [CF(scalar)*v for v in value]
def veq(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right))
def column_sum(tags, columns):
    out = [CF(), CF(), CF()]
    for i, a in enumerate(tags):
        if a:
            out = v3add(out, v3scale(columns[i], a))
    return out

ALL_INPUTS = []
for i in range(15):
    ALL_INPUTS.extend([
        ("RAWNUM0_"+str(i), RAW_NUMPAIR[i][0]),
        ("RAWNUM1_"+str(i), RAW_NUMPAIR[i][1]),
        ("RAWDEN_"+str(i), RAW_DEN[i])])
for i in range(8):
    ALL_INPUTS.extend([("CONTRACTED_NUM_"+str(i), NUM[i]),
                       ("CONTRACTED_DEN_"+str(i), DEN[i])])
ALL_INPUTS.extend([
    ("SUPPORT", SUPPORT), ("F", FPOLY), ("G", GPOLY),
    ("UF", UF), ("UG", UG), ("UR", UR), ("U8", U8),
    ("R", u_to_cp(RCOVER)), ("Axi", AXI), ("Bxi", BXI), ("Hxi", HXI),
    ("D0_NUM", D0.n), ("D0_DEN", D0.d),
    ("Dstar_NUM", DSTAR.n), ("Dstar_DEN", DSTAR.d)])
assert len(ALL_INPUTS) == 76

def unresolved_thick_inputs(factor, multiplicity, field_index):
    modulus = factor**multiplicity
    records = []
    for label, value in ALL_INPUTS:
        _, q, r = full_modulus(value, "OPEN_THICK_"+label,
                                modulus=modulus, keep=False)
        records.append({"label": label, "original": value,
                        "quotient": q, "remainder": r})
    assert len(records) == 76
    record = {"field": field_index, "originalMultiplicity": multiplicity,
              "modulus": modulus, "inputs": records}
    ALL_OPEN_THICK_INPUTS.append(record)
    return record

def quotient_return(pivots, columns, monic, target_residue, field_index):
    def project(value):
        out = list(value)
        for row in sorted(pivots):
            a = out[row]
            if a:
                out = v3sub(out, v3scale(pivots[row][0], a))
        return out
    retained = [r for r in range(3) if r not in pivots]
    assert retained
    multiplication = []
    for j in range(3):
        _, rem = cubic_divrem([CF()]*(j+1)+[CF(1)], monic)
        multiplication.append(vector(rem))
    def apply(value):
        out = [CF(), CF(), CF()]
        for j, a in enumerate(value):
            if a:
                out = v3add(out, v3scale(multiplication[j], a))
        return out
    assert all(not c for col in columns for c in project(col))
    for row in sorted(pivots):
        assert not any(project(apply(pivots[row][0])))
    qcols = []
    for j in retained:
        basis = [CF(int(k == j)) for k in range(3)]
        image = project(apply(basis))
        qcols.append([image[k] for k in retained])
    def qapply(value):
        out = [CF() for _ in retained]
        for j, a in enumerate(value):
            for k in range(len(retained)):
                out[k] = out[k]+a*qcols[j][k]
        return out
    for j in range(len(retained)):
        u = [CF(int(k == j)) for k in range(len(retained))]
        p1 = qapply(u)
        p2 = qapply(p1)
        p3 = qapply(p2)
        rel = [p3[k]+monic[2]*p2[k]+monic[1]*p1[k]+monic[0]*u[k]
               for k in range(len(retained))]
        assert not any(rel)
    target_projected = project(target_residue)
    assert any(target_projected)
    record = {
        "field": field_index, "modulus": FIELD_MODULUS,
        "dimension": len(retained), "basisIndices": retained,
        "pivots": {r: {"vector": [v.v for v in pivots[r][0]],
                        "tags": [v.v for v in pivots[r][1]]} for r in pivots},
        "multiplicationByY": [[v.v for v in col] for col in qcols],
        "targetResidue": [target_projected[r].v for r in retained],
        "originalEtaAndDeltaRelationsRetained": {
            "etaNumerator": AXI, "etaDenominator": HXI,
            "DstarNumerator": DSTAR.n, "DstarDenominator": DSTAR.d},
    }
    ALL_QUOTIENT_RETURNS.append(record)
    STAT["properQuotients"] += 1
    return record

# The ordinary product is a finite expression DAG, never an expanded
# product of all field multipliers. Every expanded base below is exact.
ACC_TAGS = [XZ for _ in range(8)]
ACC_COFACTOR, ACC_TARGET = XO, XO
CLOSED_PRODUCT, OPEN_PRODUCT = UO, UO
CLOSED_FIELDS = 0
SUPPORT_EXPONENT = 0
UF_EXPONENT = 0
TARGET3 = SUPPORT**3
TARGET3_NODE = xpoly(TARGET3)
assert TARGET3 == SUPPORT*SUPPORT*SUPPORT
EXPR_RULES.append({"kind": "literal_fixed_target",
                   "support": SUPPORT_NODE, "power": 3, "target": TARGET3_NODE})

def close_base_by_original_power(tags, cofactor, target, factor, multiplicity,
                                 field_index, status, base_rule_index):
    global ACC_TAGS, ACC_COFACTOR, ACC_TARGET, CLOSED_PRODUCT, CLOSED_FIELDS
    tick()
    assert len(tags) == 8 and multiplicity >= 1
    phi_node = xpoly(u_to_cp(factor))
    phi_b = xmul(phi_node, cofactor)
    summands = [xmul(xpow(target, multiplicity-1-j), xpow(phi_b, j))
                for j in range(multiplicity)]
    geometric = xadd(*summands)
    thick_tags = [xmul(tag, geometric) for tag in tags]
    thick_cofactor = xpow(cofactor, multiplicity)
    thick_target = xpow(target, multiplicity)
    phi_power = factor**multiplicity
    phi_power_node = xpoly(u_to_cp(phi_power))
    EXPR_RULES.append({
        "kind": "finite_original_multiplicity",
        "field": field_index, "baseRule": base_rule_index,
        "tags": list(tags), "cofactor": cofactor, "target": target,
        "factor": phi_node, "originalMultiplicity": multiplicity,
        "geometricSummands": summands, "geometricSum": geometric,
        "thickTags": thick_tags, "thickCofactor": thick_cofactor,
        "thickTarget": thick_target, "factorPower": phi_power_node,
        "identity": "T^e-(B*phi)^e=(T-B*phi)*sum(T^(e-1-j)*(B*phi)^j)",
    })
    STAT["multiplicityReturns"] += 1
    previous_tags = list(ACC_TAGS)
    previous_cofactor, previous_target = ACC_COFACTOR, ACC_TARGET
    previous_product = CLOSED_PRODUCT
    previous_product_node = xpoly(u_to_cp(previous_product))
    bridge = xmul(previous_cofactor, previous_product_node)
    ACC_TAGS = [xadd(xmul(thick_target, previous_tags[i]),
                     xmul(bridge, thick_tags[i])) for i in range(8)]
    ACC_COFACTOR = xmul(previous_cofactor, thick_cofactor)
    ACC_TARGET = xmul(previous_target, thick_target)
    CLOSED_PRODUCT = previous_product*phi_power
    EXPR_RULES.append({
        "kind": "ordinary_closed_product",
        "field": field_index,
        "previousTags": previous_tags, "previousCofactor": previous_cofactor,
        "previousTarget": previous_target, "previousProduct": previous_product_node,
        "newTags": thick_tags, "newCofactor": thick_cofactor,
        "newTarget": thick_target, "newFactorPower": phi_power_node,
        "tags": list(ACC_TAGS), "cofactor": ACC_COFACTOR,
        "target": ACC_TARGET, "product": xpoly(u_to_cp(CLOSED_PRODUCT)),
        "identity": "nextTag_i=Tnew*oldTag_i+oldB*oldProduct*newTag_i",
    })
    STAT["closedProductReturns"] += 1
    CLOSED_FIELDS += 1
    emit("FIELD_ORIGINAL_POWER_AND_ACCUMULATED_ORDINARY_PRODUCT_RETURNED",
         field=field_index, status=status, originalMultiplicity=multiplicity,
         closedProduct=uprofile(CLOSED_PRODUCT), openProduct=uprofile(OPEN_PRODUCT),
         supportExponent=SUPPORT_EXPONENT, UFExponent=UF_EXPONENT,
         expressionNodes=len(EXPR), rules=len(EXPR_RULES),
         completeFiniteDAG=True, expandedGlobalMultiplierClaim=False,
         statistics=dict(STAT))

for field_index, (factor, multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_INDEX, FIELD_MODULUS = field_index, factor
    FIELD_INVERSE_CACHE = {}
    input_mod_start = len(ALL_MODULUS_RETURNS)
    field_inputs = {}
    for label, value in ALL_INPUTS:
        reduced, quotient, remainder = full_modulus(value, label)
        field_inputs[label] = (reduced, quotient, remainder)
    assert len(ALL_MODULUS_RETURNS)-input_mod_start == 76
    emit("FIELD_ALL_76_ACTUAL_NUM_DEN_AND_MODEL_MODULUS_RETURNS",
         field=field_index, factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         records=[{"label": r["label"], "quotient": cprofile(r["quotient"]),
                   "remainder": cprofile(r["remainder"])}
                  for r in ALL_MODULUS_RETURNS[input_mod_start:]],
         inverseCountBeforeMatrix=STAT["fieldInverses"],
         noYMatrixConstructedYet=True, statistics=dict(STAT))

    # Paid pure-m factors are closed without constructing an undefined model.
    if not CF(PURE_SUPPORT):
        phi_cp = u_to_cp(factor)
        quotient = cexact(SUPPORT, phi_cp)
        assert quotient*phi_cp == SUPPORT
        cofactor_node = xpoly(quotient)
        base_rule = len(EXPR_RULES)
        EXPR_RULES.append({
            "kind": "expanded_paid_pure_m_support_block",
            "field": field_index, "factor": xpoly(phi_cp),
            "cofactor": cofactor_node, "target": SUPPORT_NODE,
            "allEightTags": [XZ]*8,
            "noMonicCubicOrMatrixConstructed": True})
        STAT["supportBlocks"] += 1
        SUPPORT_EXPONENT += multiplicity
        FIELD_RESULTS.append({
            "field": field_index, "status": "PAID_PURE_M_SUPPORT_ENTIRE_ORIGINAL_POWER",
            "factor": uprofile(factor), "originalMultiplicity": multiplicity,
            "matrixColumns": 0, "target": "S^originalMultiplicity"})
        close_base_by_original_power([XZ]*8, cofactor_node, SUPPORT_NODE,
                                     factor, multiplicity, field_index,
                                     "paid_pure_m_support", base_rule)
        continue

    FN = [field_inputs["CONTRACTED_NUM_"+str(i)][0] for i in range(8)]
    FS = field_inputs["SUPPORT"][0]
    FFIELD = field_inputs["F"][0]
    assert len(FFIELD) == 4
    lead_inverse = CF(1)/FFIELD[3]
    MONIC = fscale(FFIELD, lead_inverse)
    assert len(MONIC) == 4 and MONIC[3] == CF(1)
    # No y denominator, Norm, S, Bxi, Hxi, dy or sy is inverted here.
    columns, column_F_cofactors = [], []
    column_records = []
    for i in range(8):
        for power in range(3):
            tick()
            number = 3*i+power
            value = fshift(FN[i], power)
            qmonic, remainder = cubic_divrem(value, MONIC)
            qF = fscale(qmonic, lead_inverse)
            assert feq(value, fadd(fmul(qF, FFIELD), remainder))
            original = NUM[i]*(YV**power)
            lifted_remainder, lifted_qF = flift(remainder), flift(qF)
            gap = original-lifted_remainder-lifted_qF*FPOLY
            check, phi_quotient, rem_cp = full_modulus(
                gap, "COLUMN_"+str(number)+"_ORDINARY_PHI_COFACTOR")
            assert not check and not rem_cp
            assert (lifted_remainder+lifted_qF*FPOLY
                    +phi_quotient*u_to_cp(factor)) == original
            columns.append(vector(remainder))
            column_F_cofactors.append(qF)
            record = {
                "field": field_index, "column": number, "source": i, "yPower": power,
                "original": original, "remainder": lifted_remainder,
                "Fcofactor": lifted_qF, "phiCofactor": phi_quotient,
            }
            ALL_COLUMN_RETURNS.append(record)
            column_records.append(record)
            STAT["fieldColumns"] += 1
    assert len(columns) == 24
    emit("FIELD_ALL_24_COLUMNS_AND_COMPLETE_MODEL_PHI_COFACTORS",
         field=field_index, factor=uprofile(factor),
         monicCubic=fprofile(MONIC),
         columns=[{"column": r["column"], "source": r["source"], "yPower": r["yPower"],
                   "remainder": cprofile(r["remainder"]),
                   "Fcofactor": cprofile(r["Fcofactor"]),
                   "phiCofactor": cprofile(r["phiCofactor"])}
                  for r in column_records],
         targetAttempted=False, statistics=dict(STAT))

    pivots = {}
    scan_records = []
    for number, column in enumerate(columns):
        tick()
        residual = list(column)
        tags = [CF(int(i == number)) for i in range(24)]
        for row in sorted(pivots):
            scalar = residual[row]
            if scalar:
                residual = v3sub(residual, v3scale(pivots[row][0], scalar))
                tags = [tags[j]-scalar*pivots[row][1][j] for j in range(24)]
        assert veq(column_sum(tags, columns), residual)
        new_row = next((r for r in range(3) if residual[r]), None)
        if new_row is not None:
            inverse = CF(1)/residual[new_row]
            residual = v3scale(residual, inverse)
            tags = [inverse*t for t in tags]
            assert residual[new_row] == CF(1)
            assert veq(column_sum(tags, columns), residual)
            pivots[new_row] = (residual, tags)
        scan_records.append({"column": number, "rank": len(pivots),
                             "newPivot": new_row,
                             "tags": [v.v for v in tags],
                             "returnedVector": [v.v for v in residual]})
        STAT["fieldScans"] += 1
        STAT["columnTagReturns"] += 1
    assert len(scan_records) == 24

    # The only target, attempted only after all 24 columns and scans.
    target_field = fpow(FS, 3)
    tq_monic, target_rem = cubic_divrem(target_field, MONIC)
    tq_F = fscale(tq_monic, lead_inverse)
    assert feq(target_field, fadd(fmul(tq_F, FFIELD), target_rem))
    target_gap = TARGET3-flift(target_rem)-flift(tq_F)*FPOLY
    check, target_phi, target_cp_rem = full_modulus(
        target_gap, "S_CUBED_ORDINARY_MODEL_PHI_COFACTOR")
    assert not check and not target_cp_rem
    assert TARGET3 == flift(target_rem)+flift(tq_F)*FPOLY+target_phi*u_to_cp(factor)
    target_vector = vector(target_rem)
    residual = list(target_vector)
    solution = [CF() for _ in range(24)]
    for row in sorted(pivots):
        scalar = residual[row]
        if scalar:
            residual = v3sub(residual, v3scale(pivots[row][0], scalar))
            solution = [solution[j]+scalar*pivots[row][1][j] for j in range(24)]
    assert veq(v3add(column_sum(solution, columns), residual), target_vector)
    STAT["targetAttempts"] += 1
    member = not any(residual)
    emit("FIELD_ALL_24_SCANS_AND_SOLE_LITERAL_S_CUBED_TARGET",
         field=field_index, rank=len(pivots), member=member,
         scanRanks=[r["rank"] for r in scan_records],
         pivotColumns=[r["column"] for r in scan_records if r["newPivot"] is not None],
         targetRemainder=fprofile(target_rem),
         solutionColumns=[i for i, a in enumerate(solution) if a],
         residual=[uprofile(v.v) for v in residual],
         targetFcofactor=fprofile(tq_F), targetPhiCofactor=cprofile(target_phi),
         noAlternativeTarget=True, statistics=dict(STAT))

    if not member:
        quotient = quotient_return(pivots, columns, MONIC, target_vector, field_index)
        thick_inputs = unresolved_thick_inputs(factor, multiplicity, field_index)
        OPEN_PRODUCT = OPEN_PRODUCT*factor**multiplicity
        FIELD_RESULTS.append({
            "field": field_index, "status": "SOLE_S_CUBED_NOT_MEMBER_COMPLETE_REMAINDER",
            "factor": uprofile(factor), "originalMultiplicity": multiplicity,
            "quotientDimension": quotient["dimension"], "target": "S^3",
            "originalThickInputCount": len(thick_inputs["inputs"])})
        emit("FIELD_COMPLETE_PROPER_QUOTIENT_AND_ORIGINAL_THICK_INPUT_RETAINED",
             field=field_index, dimension=quotient["dimension"],
             targetResidue=[uprofile(v) for v in quotient["targetResidue"]],
             originalMultiplicity=multiplicity,
             originalThickModulus=uprofile(thick_inputs["modulus"]),
             allOriginalThickInputs=[
                 {"label": r["label"], "quotient": cprofile(r["quotient"]),
                  "remainder": cprofile(r["remainder"])}
                 for r in thick_inputs["inputs"]],
             openProduct=uprofile(OPEN_PRODUCT),
             noPhysicalPointOrClosureClaim=True, statistics=dict(STAT))
        continue

    source_tags = [flift(fp(solution[3*i:3*i+3])) for i in range(8)]
    fcofactor = list(tq_F)
    for j, scalar in enumerate(solution):
        if scalar:
            fcofactor = fsub(fcofactor, fscale(column_F_cofactors[j], scalar))
    Fcofactor = flift(fcofactor)
    gap = TARGET3-sum((source_tags[i]*NUM[i] for i in range(8)), CZ)-Fcofactor*FPOLY
    check, phi_cofactor, rem_cp = full_modulus(
        gap, "EXPANDED_BASE_COMPLETE_ORDINARY_PHI_COFACTOR")
    assert not check and not rem_cp
    assert (sum((source_tags[i]*NUM[i] for i in range(8)), CZ)
            +Fcofactor*FPOLY+phi_cofactor*u_to_cp(factor)) == TARGET3
    ALL_BASE_RETURNS.append({
        "field": field_index, "factor": factor, "originalMultiplicity": multiplicity,
        "tags": source_tags, "Fcofactor": Fcofactor,
        "phiCofactor": phi_cofactor, "target": TARGET3,
        "allScans": scan_records})
    STAT["expandedBases"] += 1
    tag_nodes = [xpoly(v) for v in source_tags]
    Fcof_node, phicof_node = xpoly(Fcofactor), xpoly(phi_cofactor)
    expanded_rule = len(EXPR_RULES)
    EXPR_RULES.append({
        "kind": "expanded_field_eight_plus_F_and_phi",
        "field": field_index, "tags": tag_nodes, "num": NUM_NODES,
        "Fcofactor": Fcof_node, "F": F_NODE,
        "phiCofactor": phicof_node, "phi": xpoly(u_to_cp(factor)),
        "target": TARGET3_NODE})
    base_tags = [xadd(xmul(UF_NODE, tag_nodes[i]),
                      xmul(Fcof_node, FTAG_NODES[i])) for i in range(8)]
    base_cofactor = xmul(UF_NODE, phicof_node)
    base_target = xmul(UF_NODE, TARGET3_NODE)
    base_rule = len(EXPR_RULES)
    EXPR_RULES.append({
        "kind": "positive_F_model_substitution",
        "field": field_index, "expandedRule": expanded_rule,
        "FbridgeUnit": UF_NODE, "FbridgeTags": FTAG_NODES,
        "Fcofactor": Fcof_node, "originalTags": tag_nodes,
        "originalPhiCofactor": phicof_node, "originalTarget": TARGET3_NODE,
        "tags": base_tags, "cofactor": base_cofactor, "target": base_target,
        "identity": "UF*S^3=sum((UF*a_i+b*f_i)*N_i)+(UF*c)*phi"})
    SUPPORT_EXPONENT += 3*multiplicity
    UF_EXPONENT += multiplicity
    FIELD_RESULTS.append({
        "field": field_index, "status": "EXACT_EXPANDED_BASE_THEN_FINITE_ORDINARY_DAG",
        "factor": uprofile(factor), "originalMultiplicity": multiplicity,
        "expandedTarget": "S^3", "ordinaryBaseTarget": "UF*S^3",
        "expandedNonzeroEightLabels": [JLABELS[i] for i, v in enumerate(source_tags) if v]})
    emit("FIELD_EXPANDED_ORDINARY_BASE_AND_POSITIVE_ORIGINAL_F_SUBSTITUTION",
         field=field_index, originalMultiplicity=multiplicity,
         eightTags=[{"index": i, "label": JLABELS[i], **cprofile(v)}
                    for i, v in enumerate(source_tags)],
         Fcofactor=cprofile(Fcofactor), phiCofactor=cprofile(phi_cofactor),
         expandedBaseExactlyChecked=True,
         originalModelSubstitution="complete finite DAG, UF is a paid polynomial",
         statistics=dict(STAT))
    close_base_by_original_power(base_tags, base_cofactor, base_target,
                                 factor, multiplicity, field_index,
                                 "ordinary_module_member", base_rule)

assert poly(factor_content)*CLOSED_PRODUCT*OPEN_PRODUCT == RCOVER
FINAL_TAGS = [xadd(
    xmul(xmul(UR_NODE, xpoly(u_to_cp(OPEN_PRODUCT))), ACC_TAGS[i]),
    xmul(xscale(1/factor_content, ACC_COFACTOR, "R_factor_content_inverse"),
         RTAG_NODES[i])) for i in range(8)]
FINAL_TARGET = xmul(xmul(UR_NODE, xpoly(u_to_cp(OPEN_PRODUCT))), ACC_TARGET)
EXPR_RULES.append({
    "kind": "ordinary_final_original_R_substitution",
    "factorContent": str(factor_content), "R": R_NODE,
    "UR": UR_NODE, "Rtags": RTAG_NODES,
    "closedProduct": xpoly(u_to_cp(CLOSED_PRODUCT)),
    "openProduct": xpoly(u_to_cp(OPEN_PRODUCT)),
    "accTags": list(ACC_TAGS), "accCofactor": ACC_COFACTOR,
    "accTarget": ACC_TARGET, "tags": FINAL_TAGS, "target": FINAL_TARGET,
    "identity": "UR*Fopen*Tacc=sum((UR*Fopen*L_i+Bacc*r_i/cfac)*N_i)",
})

# Compose the fully checked eight -> fifteen bridge without expanding the
# field/multiplicity multipliers. Raw monic cofactors are complete circuits.
FIFTEEN_PAIR_TAGS = []
for j in range(15):
    FIFTEEN_PAIR_TAGS.append([
        xadd(*(xmul(FINAL_TAGS[i], RAW_BRIDGE_NODES[i][j][k]) for i in range(8)))
        for k in range(2)])
FIFTEEN_POLY_TAGS = [
    xadd(a, xmul(b, ETAX)) for a, b in FIFTEEN_PAIR_TAGS]
QETA_GLOBAL_TAG = xadd(*[
    xmul(FINAL_TAGS[i], RAW_QETA_NODES[i]) for i in range(8)])
FIFTEEN_TARGET = xmul(U8_NODE, FINAL_TARGET)
STAR_RAW_TAGS = []
for j in range(15):
    STAR_RAW_TAGS.append(
        xmul(xmul(FIFTEEN_POLY_TAGS[j], RAW_DEN_NODES[j]),
             xpow(KX, WEIGHTS[j])))
CE = xadd(xmul(xpoly(HXI), QETA_GLOBAL_TAG),
          xneg(xadd(*[
              xmul(xmul(FIFTEEN_POLY_TAGS[j], RAW_DEN_NODES[j]),
                   RAW_MODEL_RETURNS[j]["etaMonicCofactor"])
              for j in range(15)])))
CD = xneg(xadd(*[
    xmul(xmul(FIFTEEN_POLY_TAGS[j], RAW_DEN_NODES[j]),
         RAW_MODEL_RETURNS[j]["deltaMonicCofactor"])
    for j in range(15)]))
EXPR_RULES.append({
    "kind": "complete_eight_to_actual_fifteen_and_two_model_substitution",
    "eightTags": FINAL_TAGS, "eightTarget": FINAL_TARGET, "U8": U8_NODE,
    "actualBridgeTags": RAW_BRIDGE_NODES, "actualBridgeEtaCofactors": RAW_QETA_NODES,
    "fifteenPairTags": FIFTEEN_PAIR_TAGS, "actualDenominators": RAW_DEN_NODES,
    "actualMonicReturns": RAW_MODEL_RETURNS,
    "unscaledRawTags": STAR_RAW_TAGS, "target": FIFTEEN_TARGET,
    "etaMonicTag": CE, "deltaMonicTag": CD,
    "identity": "U8*T=sum(rawTag_i*RAW_i_star)+CE*qeta+CD*qdelta",
})

# Exact 4162 D and xi errors. The original xi is left symbolic, not divided out.
# The two coordinate symbols are pulled back literally in the final tail:
# j0_original=1-eta^2, xi_original=eta^2/(1-eta^2).
# Before that literal pullback, keep the actual two defining expressions.
ETA_COORDINATE_FEE = xadd(xpow(ETAX, 2),
                         xneg(xmul(XI_ORIGINAL, J0_ORIGINAL)))
J0_COORDINATE_FEE = xadd(xmul(J0_ORIGINAL, xadd(XO, XI_ORIGINAL)), xneg(XO))
QETA_COORDINATE_TAG = CE
J0_COORDINATE_TAG = xmul(CE, xrat(BRat(AXI, HXI), "eta_coordinate_identity_fee"))
# qeta=Bxi*j0_original*(xi-xi_star)/Hxi
#       +ETA_COORDINATE_FEE+(AXI/HXI)*J0_COORDINATE_FEE;
# qdelta=(Z+D0*(xi-xi_star))/kappa.
CXI = xadd(
    xmul(xmul(CE, xrat(BRat(BXI, HXI), "eta_actual_xi_error")), J0_ORIGINAL),
    xmul(xmul(CD, xrat(D0, "delta_actual_xi_error")), KIX),
    xneg(xadd(*[xmul(STAR_RAW_TAGS[j], RAW_XI_DIFFERENCES[j])
                 for j in range(15)])))
CZERR = xmul(CD, KIX)
ALPHA_E = xmul(J0_ORIGINAL, xadd(
    xrat(nn/4, "E_D_constant"),
    xmul(xrat(2*VV*(m-2)*LL**2, "E_D_xi"), XI_ORIGINAL)))
ALPHA_N = xmul(J0_ORIGINAL, xadd(
    xrat(BN0/8, "N_D_constant"), xmul(xrat(KN, "N_D_xi"), XI_ORIGINAL)))
ALPHA_W = xmul(xrat(nn, "weighted_D_n"), xmul(
    J0_ORIGINAL, xadd(xrat(BRat(1)/4),
                     xneg(xmul(xrat(h*LL**2, "weighted_D_xi"), XI_ORIGINAL)))))
UE_NODE, UN_NODE, UW_NODE = xrat(uE, "uE_original"), xrat(uN, "uN_original"), xrat(uW, "uW_original")
ZTAG = xadd(CZERR, xneg(xmul(CXI, xadd(
    xmul(UE_NODE, ALPHA_E), xmul(UN_NODE, ALPHA_N), xmul(UW_NODE, ALPHA_W)))))
RAW_ORIGINAL_TAGS = list(STAR_RAW_TAGS)
RAW_ORIGINAL_TAGS[12] = xadd(RAW_ORIGINAL_TAGS[12], xmul(xmul(CXI, UE_NODE), KX))
RAW_ORIGINAL_TAGS[7] = xadd(RAW_ORIGINAL_TAGS[7], xmul(xmul(CXI, UN_NODE), KX))
RAW_ORIGINAL_TAGS[13] = xadd(RAW_ORIGINAL_TAGS[13], xmul(xmul(CXI, UW_NODE), EBW.node))
RAW_ORIGINAL_TAGS[14] = xadd(RAW_ORIGINAL_TAGS[14], xmul(xmul(CXI, UW_NODE), ECW.node))
Z_P2_MULTIPLIER = xmul(xrat(-8/(3*ee*nn), "literal_Z_to_P2"),
                       xmul(KX, xadd(XO, XI_ORIGINAL)))
RAW_ORIGINAL_TAGS[2] = xadd(RAW_ORIGINAL_TAGS[2], xmul(ZTAG, Z_P2_MULTIPLIER))
EXPR_RULES.append({
    "kind": "complete_actual_D_xi_and_two_quadratic_error_return",
    "source": "0e05aade8efcd410dfcadbb5da4ac78eca769785:12,17,27,29,37,42,45-50",
    "actualXiDifference": XI_DIFFERENCE,
    "originalJ0": J0_ORIGINAL, "literalOldCoordinate": "j0_original*(1+xi_original)=1",
    "originalEtaCoordinate": "eta^2=xi_original*j0_original",
    "xiErrorTag": CXI, "initialZTag": CZERR,
    "actualEtaCoordinateFee": ETA_COORDINATE_FEE,
    "actualJ0CoordinateFee": J0_COORDINATE_FEE,
    "actualEtaCoordinateTag": QETA_COORDINATE_TAG,
    "actualJ0CoordinateTag": J0_COORDINATE_TAG,
    "coordinateScope": "These two symbols are literal rational coordinates, not independent new variables; the final pullback returns both defining expressions exactly zero.",
    "E_D_coefficient": ALPHA_E, "N_D_coefficient": ALPHA_N,
    "W_D_coefficient": ALPHA_W, "pureHeadCoefficients": [UE_NODE, UN_NODE, UW_NODE],
    "finalZTag": ZTAG, "literalZP2Multiplier": Z_P2_MULTIPLIER,
    "allFifteenOriginalXiExpressions": RAW_ORIGINAL_XI,
    "allFifteenOriginalXiTags": RAW_ORIGINAL_TAGS, "target": FIFTEEN_TARGET,
    "identities": [
        "qeta=Bxi*j0_original*(xi-xi_star)/Hxi",
        "qdelta=(Z+D0*(xi-xi_star))/kappa",
        "xi-xi_star=uE*(kappa*E2-alphaE*Z)+uN*(kappa*N2-alphaN*Z)+uW*(b*EB+c*EC-alphaW*Z)",
        "Z=-8*kappa*(1+xi_original)*P2/(3*e*n)",
    ]})

# Every actual nonconstant rational leaf denominator is paid before the
# final literal denominator product. Constants need only characteristic zero.
paid_leaf_ids = {node for node, _ in LEAF_SUPPORT_RETURNS}
for node, denominator, label in list(EXPR_RATIONAL_DENOMINATORS):
    if node not in paid_leaf_ids and int(denominator.total_degree()) > 0:
        LEAF_SUPPORT_RETURNS.append(
            (node, paid_polynomial(denominator, "final_expression_"+str(node)+"_"+label)))
        paid_leaf_ids.add(node)

# Literal fraction-DAG conversion: only actual denominator factors, no norm.
FRACTION_CACHE = {}
FRACTION_RULES = []

def product_nodes(nodes):
    out = XO
    for node in nodes:
        out = xmul(out, node)
    return out

def _fraction_node_one(node):
    if node in FRACTION_CACHE:
        return FRACTION_CACHE[node]
    tick()
    data, kind = EXPR[node], EXPR[node][0]
    if kind in ("polynomial", "symbol"):
        result = (node, XO)
    elif kind == "rational_leaf":
        result = (data[1], data[2])
    elif kind == "laurent_monomial":
        power = data[2]
        result = (xpow(KX, power), XO) if power >= 0 else (XO, xpow(KX, -power))
    elif kind == "negate":
        a, b = fraction_node(data[1])
        result = (xneg(a), b)
    elif kind == "multiply":
        a, b = fraction_node(data[1])
        c, d = fraction_node(data[2])
        result = (xmul(a, c), xmul(b, d))
    elif kind == "power":
        a, b = fraction_node(data[1])
        result = (xpow(a, data[2]), xpow(b, data[2]))
    elif kind == "add":
        parts = [fraction_node(k) for k in data[1]]
        prefix, suffix = [XO], [XO]*(len(parts)+1)
        for _, den in parts:
            prefix.append(xmul(prefix[-1], den))
        for j in range(len(parts)-1, -1, -1):
            suffix[j] = xmul(parts[j][1], suffix[j+1])
        quotients = [xmul(prefix[j], suffix[j+1]) for j in range(len(parts))]
        result = (xadd(*[xmul(parts[j][0], quotients[j]) for j in range(len(parts))]),
                  prefix[-1])
        FRACTION_RULES.append({
            "kind": "literal_sum_denominator_product",
            "input": node, "parts": [list(p) for p in parts],
            "prefix": prefix, "suffix": suffix, "quotients": quotients,
            "numerator": result[0], "denominator": result[1]})
    else:
        raise AssertionError(("unsupported literal fraction-DAG node", kind))
    FRACTION_CACHE[node] = result
    if kind != "add":
        FRACTION_RULES.append({"kind": "literal_fraction_"+kind,
                               "input": node, "numerator": result[0],
                               "denominator": result[1]})
    return result

def fraction_node(node):
    return iterative_cached(node, FRACTION_CACHE, expression_children, _fraction_node_one)

RAW_TAG_FRACTIONS = [fraction_node(node) for node in RAW_ORIGINAL_TAGS]
prefix, suffix = [XO], [XO]*16
for _, den in RAW_TAG_FRACTIONS:
    prefix.append(xmul(prefix[-1], den))
for j in range(14, -1, -1):
    suffix[j] = xmul(RAW_TAG_FRACTIONS[j][1], suffix[j+1])
FINAL_DENOMINATOR = prefix[-1]
FINAL_DENOMINATOR_QUOTIENTS = [xmul(prefix[j], suffix[j+1]) for j in range(15)]
FINAL_ORDINARY_RAW_TAGS = [
    xmul(RAW_TAG_FRACTIONS[j][0], FINAL_DENOMINATOR_QUOTIENTS[j]) for j in range(15)]
FINAL_ORDINARY_TARGET = xmul(FINAL_DENOMINATOR, FIFTEEN_TARGET)
EXPR_RULES.append({
    "kind": "all_actual_fifteen_literal_ordinary_denominator_return",
    "allFractionRules": FRACTION_RULES,
    "allFifteenCoefficientFractions": [list(p) for p in RAW_TAG_FRACTIONS],
    "denominatorPrefix": prefix, "denominatorSuffix": suffix,
    "commonDenominator": FINAL_DENOMINATOR,
    "allLiteralDenominatorQuotients": FINAL_DENOMINATOR_QUOTIENTS,
    "allFifteenOrdinaryTags": FINAL_ORDINARY_RAW_TAGS,
    "allActualOriginalXiExpressions": RAW_ORIGINAL_XI,
    "target": FINAL_ORDINARY_TARGET,
    "denominatorLeaves": [
        {"node": node, "actualDenominator": xpoly(den),
         "supportIsOldPaid": node in paid_leaf_ids or int(den.total_degree()) == 0}
        for node, den, label in EXPR_RATIONAL_DENOMINATORS],
    "identity": "D_actual*target=sum(Numerator_i*(D_actual/Den_i)*RAW_i_original_xi)",
    "noExpandedGlobalMultiplierClaim": True,
})

# Full ordinary low-coordinate recovery, with actual operands.
# This layer is a finite symbolic proof, not a second evaluation of Q4 RAW.
# Published full original identities are instantiated on the SAME P/N/E circuit.
FORMAL_RULES, FORMAL_UNIT_RETURNS = [], []
FORMAL_CONST = {"0": XZ, "1": XO}
FORMAL_INVERSE_CACHE = {}
FORMAL_SUBSTITUTIONS = []
FORMAL_DIFFERENCES = []

FORMAL_CERTIFICATE_MAPS = []
FORMAL_CERTIFICATE_MAP_BY_KEY = {}
FORMAL_CERTIFICATE_IMAGE_CACHE = {}

def certificate_map(replacements, label):
    """A finite ring homomorphism, with every actual coordinate operand."""
    key = tuple(sorted(replacements.items()))
    if key not in FORMAL_CERTIFICATE_MAP_BY_KEY:
        index = len(FORMAL_CERTIFICATE_MAPS)
        FORMAL_CERTIFICATE_MAP_BY_KEY[key] = index
        FORMAL_CERTIFICATE_MAPS.append({
            "label": label, "replacements": list(key),
            "literalExpressionImages": {}, "certificateOperandImages": [],
            "unitCertificateBindings": []})
    return FORMAL_CERTIFICATE_MAP_BY_KEY[key]

def certificate_image(operand, map_id):
    """Proof-only homomorphism node; it does not reevaluate a physical RAW."""
    mapping = FORMAL_CERTIFICATE_MAPS[map_id]
    key = (operand, map_id)
    if key not in FORMAL_CERTIFICATE_IMAGE_CACHE:
        explicit = dict(mapping["replacements"])
        if operand in explicit:
            out = explicit[operand]
        elif operand in (XZ, XO):
            out = operand
        else:
            EXPR.append(("certificate_homomorphism", operand, map_id))
            out = len(EXPR)-1
        FORMAL_CERTIFICATE_IMAGE_CACHE[key] = out
        mapping["certificateOperandImages"].append([operand, out])
    return FORMAL_CERTIFICATE_IMAGE_CACHE[key]

def certificate_source_images(map_id):
    """Share the actual fifteen sources, coefficient vectors and error images."""
    mapping = FORMAL_CERTIFICATE_MAPS[map_id]
    if "originalSourceImages" in mapping:
        return
    mapping["originalSourcePreimages"] = list(LOW_RAW_ORIGINAL)
    mapping["originalSourceImages"] = [
        certificate_image(node, map_id) for node in LOW_RAW_ORIGINAL]
    families = []
    def family(label, nodes):
        nodes = list(nodes)
        families.append({
            "label": label, "preimages": nodes,
            "images": [certificate_image(node, map_id) for node in nodes]})
    for i, tags in enumerate(LOW_TAGS):
        family("complete_low_tag_row_"+str(i), tags)
    for i, difference in enumerate(FORMAL_DIFFERENCES):
        for key in ("coordinateDifferenceOriginalTags", "differenceOriginalTags"):
            if key in difference:
                family("difference_"+str(i)+"_"+key, difference[key])
    for i, proof in enumerate(SUPPORT_UNIT_PROOFS):
        if proof["originalLowTags"] is not None:
            family("support_"+str(i)+"_originalLowTags", proof["originalLowTags"])
    mapping["originalCoefficientFamilies"] = families
    mapping["supportProofImages"] = [
        {"supportProof": i, "parentCertificate": proof,
         "unitImage": certificate_image(proof["unit"], map_id),
         "witnessImage": certificate_image(proof["witness"], map_id),
         "errorImage": certificate_image(proof["error"], map_id)}
        for i, proof in enumerate(SUPPORT_UNIT_PROOFS)]
    mapping["homomorphismDefinition"] = {
        "nodeOpcode": "certificate_homomorphism",
        "operands": ["actual_expression_node", "actual_complete_coordinate_map"],
        "meaning": "Apply this finite map to the full expression and the cited ordinary certificate; compose with any earlier certificate map. Original source coefficients and source values use this same map.",
        "noPhysicalRawReevaluation": True}

def bind_literal_unit_certificate(parent_id, child_id, map_id, actual_unit_image):
    parent, child = FORMAL_UNIT_RETURNS[parent_id], FORMAL_UNIT_RETURNS[child_id]
    certificate_source_images(map_id)
    witness_operand = parent.get("witnessDefinition", parent["inverseWitness"])
    error_operand = parent.get("ordinaryErrorDefinition", parent["ordinaryError"])
    witness_image = certificate_image(witness_operand, map_id)
    error_image = certificate_image(error_operand, map_id)
    child["witnessDefinition"] = witness_image
    child["ordinaryErrorDefinition"] = error_image
    child["witnessBindingEquation"] = [child["inverseWitness"], witness_image]
    child["ordinaryErrorBindingEquation"] = [child["ordinaryError"], error_image]
    binding = {
        "parentUnitRecord": parent_id, "childUnitRecord": child_id,
        "parentCertificate": parent, "homomorphism": map_id,
        "parentUnit": parent["unit"], "actualUnitImage": actual_unit_image,
        "parentWitnessOperand": witness_operand, "actualWitnessImage": witness_image,
        "parentErrorOperand": error_operand, "actualErrorImage": error_image,
        "witnessBindingEquation": child["witnessBindingEquation"],
        "errorBindingEquation": child["ordinaryErrorBindingEquation"],
        "pulledIdentityOperands": [XO, actual_unit_image, witness_image, error_image],
        "actualOriginalSourceImages": FORMAL_CERTIFICATE_MAPS[map_id]["originalSourceImages"],
        "actualOriginalCoefficientFamilies": FORMAL_CERTIFICATE_MAPS[map_id]["originalCoefficientFamilies"],
        "identity": "sigma(1-U*eU)=1-sigma(U)*sigma(eU)=sigma(EU), with the displayed actual source and coefficient images"}
    child["literalCertificatePullback"] = binding
    FORMAL_CERTIFICATE_MAPS[map_id]["unitCertificateBindings"].append(binding)


def fc(value):
    value = fmpq(value)
    key = str(value)
    if key not in FORMAL_CONST:
        FORMAL_CONST[key] = xpoly(cp(value))
    return FORMAL_CONST[key]

def fa(*args):
    args = tuple(v for v in args if v != XZ)
    return XZ if not args else args[0] if len(args) == 1 else xadd(*args)

def fn(node):
    if node == XZ:
        return XZ
    if EXPR[node][0] == "negate":
        return EXPR[node][1]
    return xneg(node)

def fm(left, right):
    if left == XZ or right == XZ:
        return XZ
    if left == XO:
        return right
    if right == XO:
        return left
    return xmul(left, right)

def fpw(node, power):
    assert isinstance(power, int) and power >= 0
    if power == 0:
        return XO
    if power == 1 or node in (XZ, XO):
        return node
    return xpow(node, power)

def old_inverse(node, label, source, parent=None, difference=None):
    """Actual denominator, witness, error and prior proof stay in the DAG."""
    key = (node, label, parent, difference)
    if key in FORMAL_INVERSE_CACHE:
        return FORMAL_INVERSE_CACHE[key]
    recovering_parent = (parent is not None and difference is not None
                         and FORMAL_DIFFERENCES[difference]["kind"]
                         == "old_unit_recovery_error_with_literal_operands")
    witness = (FORMAL_UNIT_RETURNS[parent]["inverseWitness"] if recovering_parent else
               xsymbol("old_inverse_witness_"+str(len(FORMAL_UNIT_RETURNS))+"_"+label))
    error = fa(XO, fn(fm(node, witness)))
    record = {
        "label": label, "unit": node, "inverseWitness": witness,
        "ordinaryError": error, "source": source,
        "parentUnitRecord": parent, "actualDifferenceRecord": difference,
        "identity": "1-unit*inverseWitness=ordinaryError_in_the_cited_original_ideal",
    }
    record_id = len(FORMAL_UNIT_RETURNS)
    FORMAL_UNIT_RETURNS.append(record)
    EXPR.append(("paid_inverse", node, record_id))
    inverse = len(EXPR)-1
    record["fractionInverseNode"] = inverse
    FORMAL_INVERSE_CACHE[key] = inverse
    return inverse

class FExpr:
    """Only a complete formal arithmetic circuit; no test value or root."""
    def __init__(self, value=0, node=None):
        if isinstance(value, FExpr) and node is None:
            self.node = value.node
        else:
            self.node = fc(value) if node is None else node
    def __neg__(self):
        return FExpr(node=fn(self.node))
    def __add__(self, other):
        other = FExpr(other)
        return FExpr(node=fa(self.node, other.node))
    __radd__ = __add__
    def __sub__(self, other):
        return self+(-FExpr(other))
    def __rsub__(self, other):
        return FExpr(other)+(-self)
    def __mul__(self, other):
        other = FExpr(other)
        return FExpr(node=fm(self.node, other.node))
    __rmul__ = __mul__
    def __truediv__(self, other):
        # The template's only direct divisions are characteristic-zero constants.
        assert not isinstance(other, FExpr)
        other = fmpq(other)
        assert other
        return self*FExpr(1/other)
    def __pow__(self, power):
        return FExpr(node=fpw(self.node, power))

def fs(name):
    return FExpr(node=xsymbol(name))

def fi(value, label, source, parent=None, difference=None):
    value = FExpr(value)
    return FExpr(node=old_inverse(value.node, label, source, parent, difference))

def formal_children(node):
    data, kind = EXPR[node], EXPR[node][0]
    if kind == "paid_inverse":
        return (data[1],)
    if kind == "polynomial_substitution":
        return data[2:4]
    if kind == "bihomogeneous_substitution":
        return data[2:6]
    return expression_children(node)

def literal_substitution(roots, replacements, label):
    """Iterative, cached substitution. It records the complete mapping."""
    cache, rules = {}, []
    map_id = certificate_map(replacements, label)
    def one(node):
        if node in replacements:
            out = replacements[node]
        else:
            data, kind = EXPR[node], EXPR[node][0]
            kids = formal_children(node)
            new = [cache[k] for k in kids]
            if not kids or tuple(new) == tuple(kids):
                out = node
            elif kind == "add":
                out = fa(*new)
            elif kind == "negate":
                out = fn(new[0])
            elif kind == "multiply":
                out = fm(new[0], new[1])
            elif kind == "power":
                out = fpw(new[0], data[2])
            elif kind == "polynomial_substitution":
                EXPR.append(("polynomial_substitution", data[1], new[0], new[1]))
                out = len(EXPR)-1
            elif kind == "bihomogeneous_substitution":
                EXPR.append(("bihomogeneous_substitution", data[1], *new, data[6], data[7]))
                out = len(EXPR)-1
            elif kind == "paid_inverse":
                parent = data[2]
                diff_record = len(FORMAL_DIFFERENCES)
                FORMAL_DIFFERENCES.append({
                    "kind": "literal_coordinate_pullback_of_old_unit",
                    "label": label, "oldUnit": data[1], "newUnit": new[0],
                    "completeSubstitution": sorted(replacements.items()),
                    "parentUnitRecord": parent})
                out = old_inverse(
                    new[0], FORMAL_UNIT_RETURNS[parent]["label"]+"_pullback_"+label,
                    "literal pullback of the recorded old unit certificate",
                    parent, diff_record)
                bind_literal_unit_certificate(parent, EXPR[out][2], map_id, new[0])
            else:
                raise AssertionError(("unsupported formal substitution", kind))
        cache[node] = out
        FORMAL_CERTIFICATE_MAPS[map_id]["literalExpressionImages"][node] = out
        rules.append((node, out))
    children = lambda k: () if k in replacements else formal_children(k)
    results = [iterative_cached(root, cache, children, one) for root in roots]
    FORMAL_SUBSTITUTIONS.append({
        "label": label, "replacements": sorted(replacements.items()),
        "homomorphism": map_id,
        "roots": list(roots), "images": results, "completeNodeMap": rules})
    return results

def finite_one_coordinate(roots, variable, replacement, label, source_tags):
    """old-new=(variable-replacement)*quotient, including BOTH inverse operands."""
    cache, rules = {}, []
    delta_variable = fa(variable, fn(replacement))
    def one(node):
        if node == variable:
            result = (replacement, XO)
        else:
            data, kind = EXPR[node], EXPR[node][0]
            kids = formal_children(node)
            if not kids:
                result = (node, XZ)
            else:
                parts = [cache[k] for k in kids]
                if all(q == XZ for _, q in parts):
                    result = (node, XZ)
                elif kind == "add":
                    result = (fa(*(p[0] for p in parts)), fa(*(p[1] for p in parts)))
                elif kind == "negate":
                    result = (fn(parts[0][0]), fn(parts[0][1]))
                elif kind == "multiply":
                    a, qa = parts[0]
                    b, qb = parts[1]
                    result = (fm(a, b), fa(fm(qa, kids[1]), fm(a, qb)))
                elif kind == "power":
                    a, qa = parts[0]
                    power = data[2]
                    geom = fa(*[fm(fpw(kids[0], power-1-j), fpw(a, j))
                                for j in range(power)])
                    result = (fpw(a, power), fm(qa, geom))
                elif kind == "paid_inverse":
                    a, qa = parts[0]
                    parent = data[2]
                    record_id = len(FORMAL_DIFFERENCES)
                    old_witness = FORMAL_UNIT_RETURNS[parent]["inverseWitness"]
                    FORMAL_DIFFERENCES.append({
                        "kind": "old_unit_recovery_error_with_literal_operands",
                        "label": label, "oldUnit": kids[0], "newUnit": a,
                        "coordinateDifference": delta_variable,
                        "unitDifferenceQuotient": qa,
                        "coordinateDifferenceOriginalTags": list(source_tags),
                        "oldWitness": old_witness,
                        "newUnitError": fa(FORMAL_UNIT_RETURNS[parent]["ordinaryError"],
                                           fm(fm(delta_variable, qa), old_witness)),
                        "identity": "1-newUnit*oldWitness=(1-oldUnit*oldWitness)+(oldUnit-newUnit)*oldWitness"})
                    ainv = old_inverse(
                        a, FORMAL_UNIT_RETURNS[parent]["label"]+"_after_"+label,
                        "finite recovery of an already paid original unit",
                        parent, record_id)
                    result = (ainv, fn(fm(qa, fm(node, ainv))))
                else:
                    raise AssertionError(("unsupported finite ordinary difference", kind))
        cache[node] = result
        rules.append({"old": node, "new": result[0], "quotient": result[1]})
    children = lambda k: () if k == variable else formal_children(k)
    results = [iterative_cached(root, cache, children, one) for root in roots]
    FORMAL_DIFFERENCES.append({
        "kind": "complete_one_coordinate_telescoping",
        "label": label, "variable": variable, "replacement": replacement,
        "difference": delta_variable, "differenceOriginalTags": list(source_tags),
        "roots": list(roots), "results": [list(v) for v in results],
        "completeRules": rules,
        "identity": "old-new=(variable-replacement)*actual_quotient"})
    return results

# A single symbolic original physical circuit, not a second Q4 computation.
PRIMITIVE_NAMES = ("p", "q", "s", "hG", "jG", "w", "r", "ell",
                   "u", "v", "b", "c", "kappa")
PRIMITIVE = {name: fs("original_physical_"+name) for name in PRIMITIVE_NAMES}

def physical_fifteen_circuit(P):
    a, b, c, kap = 1-P["b"]-P["c"], P["b"], P["c"], P["kappa"]
    p, q, s, hg, jg = P["p"], P["q"], P["s"], P["hG"], P["jG"]
    u, v, w, r, ell = P["u"], P["v"], P["w"], P["r"], P["ell"]
    t0 = [FExpr(0), FExpr(0), p, u, v]
    t1 = [FExpr(0), -2*p, q, w, r]
    t2 = [p, q, s, hg, jg]
    tb = [u, w, hg, FExpr(0), ell]
    tc = [v, r, jg, ell, FExpr(0)]
    onev = [FExpr(1), FExpr(0), FExpr(0), FExpr(1), FExpr(1)]
    def add(U, V):
        return [U[i]+V[i] for i in range(5)]
    def scale(U, z):
        return [z*U[i] for i in range(5)]
    def sumv(vectors):
        out = [FExpr(0) for _ in range(5)]
        for vec in vectors:
            out = add(out, vec)
        return out
    def mul(U, V):
        return [U[0]*V[0], U[0]*V[1]+U[1]*V[0],
                U[0]*V[2]+U[1]*V[1]+U[2]*V[0], U[3]*V[3], U[4]*V[4]]
    def power(U, exponent):
        out = list(onev)
        for _ in range(exponent):
            out = mul(out, U)
        return out
    def tr(U):
        return a*U[0]+kap*U[2]+b*U[3]+c*U[4]
    def oper(U):
        return sumv([scale(t0, a*U[0]+kap*U[2]), scale(t1, kap*U[1]),
                     scale(t2, kap*U[0]), scale(tb, b*U[3]), scale(tc, c*U[4])])
    dv = oper(onev)
    ff = tr(dv)/2
    def pf(U):
        mu = tr(U)
        return tr(power(U, 3))/2-3*mu*tr(power(U, 2))/2+mu**3
    def nf(U):
        mu = tr(U)
        return (tr(mul(add(dv, scale(onev, -ff)), mul(U, U)))/2
                -mu*tr(mul(dv, U))+ff*mu**2+tr(mul(U, oper(U)))/4)
    def polar(U, V):
        return nf(add(U, V))-nf(U)-nf(V)
    mu0, mu1, mu2 = tr(t0), tr(t1), tr(t2)
    a00, a01 = tr(mul(t0, t0)), tr(mul(t0, t1))
    a02, a11 = tr(mul(t0, t2)), tr(mul(t1, t1))
    p1 = (3*tr(mul(mul(t0, t0), t1))/2
          -3*(mu1*a00+2*mu0*a01)/2+3*mu0**2*mu1)
    p2 = (3*(tr(mul(mul(t0, t0), t2))+tr(mul(t0, mul(t1, t1))))/2
          -3*(mu2*a00+2*mu1*a01+mu0*(2*a02+a11))/2
          +3*mu0**2*mu2+3*mu0*mu1**2)
    ev = sumv([scale(mul(t0, t0), a), scale(mul(t0, t2), 2*kap),
               scale(mul(t1, t1), kap), scale(mul(tb, tb), b), scale(mul(tc, tc), c),
               scale(oper(dv), -2), scale(mul(dv, dv), -2), scale(dv, 4*ff)])
    rows = [pf(t0), p1, p2, pf(tb), pf(tc), nf(t0), polar(t0, t1),
            polar(t0, t2)+nf(t1), nf(tb), nf(tc), *ev]
    return {
        "rows": [x.node for x in rows], "parameters": {k: x.node for k, x in P.items()},
        "T0": [x.node for x in t0], "T1": [x.node for x in t1],
        "T2": [x.node for x in t2], "TB": [x.node for x in tb],
        "TC": [x.node for x in tc], "traceWeights": [a.node, kap.node, b.node, c.node],
        "actualD1": [x.node for x in dv], "actualF": ff.node,
    }

PHYSICAL_TEMPLATE = physical_fifteen_circuit(PRIMITIVE)
LOW_NAMES = ("m", "n", "M", "F", "X", "W", "nu", "L")
LOW = {name: fs("low_original_"+name) for name in LOW_NAMES}
mo, no, Mo, Fo, Xo, Wo, nuo, Lo = [LOW[k] for k in LOW_NAMES]
eta_o, delta_o, kappa_o = FExpr(node=ETAX), FExpr(node=DELTAX), FExpr(node=KX)
go, ho, eo = 3*mo-1, 2*mo-1, mo-1
UNIT_BASE_SOURCE = "b4a4b6ada7cbd88e1079ebce84a772222f18e0bd:1-4; published equal-base head exclusions"
im = fi(mo, "m", UNIT_BASE_SOURCE)
ig = fi(go, "g", UNIT_BASE_SOURCE)
ih = fi(ho, "h", UNIT_BASE_SOURCE)
ie = fi(eo, "e", UNIT_BASE_SOURCE)
ik = fi(kappa_o, "kappa", "original nondegenerate Frobenius top trace")
ind = fi(no, "n", UNIT_BASE_SOURCE)
idelta = fi(delta_o, "delta", "4154:b3fdfdae819d98787fd7a386b195b2d74e9c00ad")
nstar_o, zstar_o, Vstar_o = 2*mo**3*ig, -mo*ho*eo*ig, mo**2*ho*ig
kf_o = 2*mo*ho**2*ig
k0_o = mo**2*ho**2*(mo**2-5*mo+2)*ig**2
ikf_o = go*im*ih**2/2
Lambda_o = 2*zstar_o**2*Lo
bstar_o, cstar_o = nstar_o*(1-eta_o)/2, nstar_o*(1+eta_o)/2

def reverse_low_coordinates():
    bo, co = no*(1-eta_o)/2, no*(1+eta_o)/2
    ib = fi(bo, "b_from_n_eta", "original b unit under the exact n/eta coordinate change")
    ic = fi(co, "c_from_n_eta", "original c unit under the exact n/eta coordinate change")
    ao, zo = 1-no, mo-no
    Bvalue, Cvalue = (Mo+co*Xo)*ind, (Mo-bo*Xo)*ind
    ell = Lambda_o*ib*ic
    w, r = (Wo+co*delta_o)*ind, (Wo-bo*delta_o)*ind
    q = (nuo-Wo)*ik
    p = zo*ik
    hg, jg = (Bvalue-ao-co*ell)*ik, (Cvalue-ao-bo*ell)*ik
    dtop = (2*Fo-ao*mo-Mo)*ik
    s = (dtop-ao*p-bo*hg-co*jg)*ik
    params = dict(p=p, q=q, s=s, hG=hg, jG=jg, w=w, r=r, ell=ell,
                  u=FExpr(1), v=FExpr(1), b=bo, c=co, kappa=kappa_o)
    return params, dict(b=bo, c=co, B=Bvalue, C=Cvalue, ell=ell, dtop=dtop)

LOW_PARAMETERS, LOW_AUXILIARY = reverse_low_coordinates()
LOW_PARAMETER_KEYS = list(PRIMITIVE_NAMES)
LOW_TEMPLATE_MAP = {PRIMITIVE[k].node: LOW_PARAMETERS[k].node for k in PRIMITIVE_NAMES}
LOW_RAW_ORIGINAL = literal_substitution(
    PHYSICAL_TEMPLATE["rows"], LOW_TEMPLATE_MAP, "exact_low_coordinate_inverse")
LOW_PARAMETER_INITIAL = [LOW_PARAMETERS[k].node for k in LOW_PARAMETER_KEYS]
LOW_CURRENT_RAW = list(LOW_RAW_ORIGINAL)
LOW_CURRENT_PARAMETERS = list(LOW_PARAMETER_INITIAL)
LOW_TAGS = [[XO if i == j else XZ for j in range(15)] for i in range(15)]
LOW_STAGE_RETURNS = []

# All six full, unquotiented low identities, with both actual physical
# and explicit scalar operands. The nu*E0/2 and n-error square are not dropped.
bo0, co0 = LOW_AUXILIARY["b"], LOW_AUXILIARY["c"]
B0o, C0o = LOW_AUXILIARY["B"], LOW_AUXILIARY["C"]
w0o, r0o = LOW_PARAMETERS["w"], LOW_PARAMETERS["r"]
z0o, V0o = mo-no, mo**2-no/2
mixed0o = bo0*B0o*w0o+co0*C0o*r0o
P0_SHORT = mo**3-go*no/2
E0_SHORT = no*(1+2*mo)-4*mo**2-2*Mo+4*mo*Fo
N0_SHORT = (-ho*Mo+2*V0o*(Fo-z0o)+Lambda_o)/2
P1_SHORT = 3*(2*V0o*nuo-ho*Wo)/2
E1_SHORT = 2*((2*Fo+2*z0o-3*mo)*nuo+(mo+1)*Wo-mixed0o)
N1_SHORT = (nuo*E0_SHORT/2+2*z0o*mo*nuo-eo*mixed0o
            +(-Fo-z0o/2+V0o)*Wo+Lambda_o*(w0o+r0o)/2)
LOW_COMPLETE_IDENTITIES = [
    {"label": label, "actualPhysicalExpression": LOW_RAW_ORIGINAL[LABELS.index(label)],
     "fullScalarExpression": value.node,
     "source": "b4a4b6ada7cbd88e1079ebce84a772222f18e0bd:(7),(11); full trace/D construction in e75f",
     "unquotientedIdentity": "actualPhysicalExpression=fullScalarExpression"}
    for label, value in [("P0", P0_SHORT), ("E0", E0_SHORT), ("N0", N0_SHORT),
                         ("P1", P1_SHORT), ("E1", E1_SHORT), ("N1", N1_SHORT)]]
FORMAL_RULES.append({
    "kind": "published_full_original_low_identities_with_all_operands",
    "physicalTemplate": PHYSICAL_TEMPLATE,
    "coordinateMap": LOW_TEMPLATE_MAP, "allSixFullIdentities": LOW_COMPLETE_IDENTITIES,
    "trace": [((1-no).node), KX, bo0.node, co0.node],
    "ordinaryFeeConvention": "All six identities are the already proved full equations before taking any low-source quotient; the following finite operators instantiate their exact recovery."})

def source_row(**entries):
    row = [XZ]*15
    for label, coefficient in entries.items():
        row[LABELS.index(label)] = FExpr(coefficient).node
    return row

def recover_low_stage(label, variable, replacement, local_tags, published_identity):
    global LOW_CURRENT_RAW, LOW_CURRENT_PARAMETERS, LOW_TAGS
    original_delta_tags = [
        fa(*(fm(local_tags[i], LOW_TAGS[i][j]) for i in range(15)))
        for j in range(15)]
    rhs = fa(*(fm(local_tags[j], LOW_CURRENT_RAW[j]) for j in range(15)))
    roots = LOW_CURRENT_RAW+LOW_CURRENT_PARAMETERS
    result = finite_one_coordinate(roots, variable.node, replacement.node, label,
                                   original_delta_tags)
    new_raw = [p[0] for p in result[:15]]
    quotients = [p[1] for p in result[:15]]
    new_tags = [[fa(LOW_TAGS[i][j], fn(fm(quotients[i], original_delta_tags[j])))
                 for j in range(15)] for i in range(15)]
    record = {
        "stage": label, "variable": variable.node, "replacement": replacement.node,
        "actualDifference": fa(variable.node, fn(replacement.node)),
        "actualCurrentRawSources": list(LOW_CURRENT_RAW),
        "actualLocalSourceMultipliers": list(local_tags),
        "actualSourceCombination": rhs,
        "originalSourceMultipliersForDifference": original_delta_tags,
        "publishedFullIdentity": published_identity,
        "actualRawDifferenceQuotients": quotients,
        "oldRawTags": LOW_TAGS, "newRawTags": new_tags, "newRawValues": new_raw,
        "allParameterDifferences": [list(p) for p in result[15:]],
        "proofKind": "literal instance of the cited complete original identity, followed by every finite difference operator; not an extra numerical rerun",
    }
    LOW_STAGE_RETURNS.append(record)
    LOW_CURRENT_RAW = new_raw
    LOW_CURRENT_PARAMETERS = [p[0] for p in result[15:]]
    LOW_TAGS = new_tags

recover_low_stage(
    "n", no, nstar_o, source_row(P0=-2*ig),
    "b4a4(7),(9): n-nstar=-2P0/g, before every other recovery")
recover_low_stage(
    "M", Mo, 2*mo*Fo+Vstar_o*(mo-2), source_row(E0=FExpr(-1)/2),
    "b4a4(9) in the exact n image: M-Mstar(F)=-E0/2; all earlier n errors are retained by the recorded tag matrix")
Fstar_o = (Lambda_o-k0_o)*ikf_o
recover_low_stage(
    "F", Fo, Fstar_o, source_row(N0=-2*ikf_o),
    "b4a4(9), Lambda=2*zstar^2*L: 2N0=KF*(Fstar-F) after n,M; no F inverse")
alpha_o = go*im**2/2
recover_low_stage(
    "nu", nuo, alpha_o*Wo, source_row(P1=go*im**2*ih/3),
    "b4a4(12) after n,M,F: nu-alpha*W=P1/(3Vstar)")
def explicitly_recovered_weight(which, newvalue, coefficient):
    oldvalue = LOW_AUXILIARY[which]
    parent = next(i for i, rec in enumerate(FORMAL_UNIT_RETURNS)
                  if rec["label"] == which+"_from_n_eta")
    witness = FORMAL_UNIT_RETURNS[parent]["inverseWitness"]
    difference = (coefficient*(no-nstar_o)).node
    original_tags = [
        fm(coefficient.node, v)
        for v in LOW_STAGE_RETURNS[0]["originalSourceMultipliersForDifference"]]
    record_id = len(FORMAL_DIFFERENCES)
    FORMAL_DIFFERENCES.append({
        "kind": "old_unit_recovery_error_with_literal_operands",
        "label": which+"_after_n", "oldUnit": oldvalue.node, "newUnit": newvalue.node,
        "actualDifference": difference, "oldWitness": witness,
        "differenceOriginalTags": original_tags,
        "newUnitError": fa(FORMAL_UNIT_RETURNS[parent]["ordinaryError"],
                           fm(difference, witness)),
        "identity": "1-newWeight*oldWitness=(1-oldWeight*oldWitness)+(oldWeight-newWeight)*oldWitness"})
    return fi(newvalue, which+"_after_n", "exact n-recovery of original simple trace unit",
              parent, record_id)

ibstar = explicitly_recovered_weight("b", bstar_o, (1-eta_o)/2)
icstar = explicitly_recovered_weight("c", cstar_o, (1+eta_o)/2)
hVinv = go*im**2*ih**2
ellstar_o = Lambda_o*ibstar*icstar
Xstar_o = go*ellstar_o*(cstar_o-bstar_o)*ie**2/2
minus_X_factor = -idelta*ie**2/2
x_N1 = minus_X_factor*(2*nstar_o*go*ibstar*icstar)
x_E1 = minus_X_factor*(nstar_o*go*(zstar_o**2-eo*ho*Vstar_o)*ibstar*icstar*hVinv)
recover_low_stage(
    "X", Xo, Xstar_o, source_row(E1=x_E1, N1=x_N1),
    "b4a4(13)-(18) after nu: Psi*delta=(2ng/(bc))*N1+[ng(zstar^2-e*hVstar)/(bc*hVstar)]*E1; X-Xstar=-Psi/(2e^2); delta inverse is the published 4154 unit")
Wstar_o = -Lambda_o*(cstar_o-bstar_o)*delta_o*go**2*im**2*ih**2*ie**2/2
recover_low_stage(
    "W", Wo, Wstar_o, source_row(E1=-nstar_o*hVinv/2),
    "b4a4(13),(17) after X: W-Wstar=-n*E1/(2*h*Vstar); Wstar=-Lambda*(c-b)*delta/(2*zstar^2)")
FORMAL_RULES.append({
    "kind": "all_six_original_low_recoveries_with_actual_operands",
    "coordinateInverse": {k: v.node for k, v in LOW_PARAMETERS.items()},
    "originalPhysicalTemplate": PHYSICAL_TEMPLATE,
    "allInitialLowRawValues": LOW_RAW_ORIGINAL,
    "sixStages": LOW_STAGE_RETURNS,
    "allRecoveredRawValues": list(LOW_CURRENT_RAW),
    "allRecoveredParameterValues": list(LOW_CURRENT_PARAMETERS),
    "allFifteenOriginalLowTags": LOW_TAGS,
    "ordinaryIdentity": "recovered_RAW_i=sum_j(LOW_TAGS[i][j]*unrecovered_RAW_j)",
    "noBareScalarFOrUnknownHeadInverse": True,
})

# Literal coordinate pullback. xi and j0 are NOT independent auxiliary
# variables in the final original ring. Both coordinate fees are retained
# as actual DAG nodes, then checked exactly zero after this pullback.
y_from_L = mo/2+eo**2*Lo*im
j0_from_eta = 1-eta_o**2
ij0_from_eta = fi(j0_from_eta, "j0_from_eta",
                  "j0=4bc/n^2, original b,c,n units; no eta inverse")
xi_from_eta = eta_o**2*ij0_from_eta
PULLBACK_CACHE = {}
PULLBACK_RULES = []

def cp_substitution_node(leaf, mnode, ynode):
    assert EXPR[leaf][0] == "polynomial"
    if int(EXPR_LEAF_VALUES[leaf].total_degree()) <= 0:
        return leaf
    EXPR.append(("polynomial_substitution", leaf, mnode, ynode))
    return len(EXPR)-1

def normalized_children(node):
    data, kind = EXPR[node], EXPR[node][0]
    if kind == "rational_leaf":
        return data[1:3]
    if kind == "laurent_monomial":
        return (data[1],)
    return expression_children(node)

def normalized_pullback(roots):
    def one(node):
        data, kind = EXPR[node], EXPR[node][0]
        if node == XI_ORIGINAL:
            out = xi_from_eta.node
        elif node == J0_ORIGINAL:
            out = j0_from_eta.node
        elif kind == "polynomial":
            out = cp_substitution_node(node, mo.node, y_from_L.node)
        elif kind == "rational_leaf":
            a, b = PULLBACK_CACHE[data[1]], PULLBACK_CACHE[data[2]]
            if EXPR_LEAF_VALUES[data[2]] == CO:
                out = a
            else:
                inverse = old_inverse(
                    b, "actual_CP_den_"+str(node),
                    "literal pullback of the full paid_polynomial denominator return; support operands are returned below")
                record = FORMAL_UNIT_RETURNS[EXPR[inverse][2]]
                record["actualCPDenominatorLeaf"] = data[2]
                record["originalRationalLeaf"] = node
                record["literalCoordinatePullback"] = [mo.node, y_from_L.node]
                out = fm(a, inverse)
        elif kind == "symbol":
            out = node
        elif kind == "laurent_monomial":
            power = data[2]
            out = fpw(kappa_o.node, power) if power >= 0 else fpw(ik.node, -power)
        elif kind == "add":
            out = fa(*(PULLBACK_CACHE[k] for k in data[1]))
        elif kind == "negate":
            out = fn(PULLBACK_CACHE[data[1]])
        elif kind == "multiply":
            out = fm(PULLBACK_CACHE[data[1]], PULLBACK_CACHE[data[2]])
        elif kind == "power":
            out = fpw(PULLBACK_CACHE[data[1]], data[2])
        else:
            raise AssertionError(("unsupported normalized original pullback", kind))
        PULLBACK_CACHE[node] = out
        PULLBACK_RULES.append((node, out))
    return [iterative_cached(root, PULLBACK_CACHE, normalized_children, one) for root in roots]

# Parameters only, using the cached xi finite differences already formed.
# No second Q4 evaluation of the fifteen original values occurs here.
PREFIX_PHYSICAL_PARAMETERS = [
    pp.node, qq.node, ssG.node, hhG.node, jjG.node, ww.node, rr.node, ELLE.node,
    XO, XO, EBW.node, ECW.node, EK.node]
PREFIX_ORIGINAL_XI_PARAMETERS = [xi_difference(v)[0] for v in PREFIX_PHYSICAL_PARAMETERS]
MODEL_PARAMETER_PULLBACK = normalized_pullback(PREFIX_ORIGINAL_XI_PARAMETERS)
ACTUAL_COORDINATE_FEES = normalized_pullback([ETA_COORDINATE_FEE, J0_COORDINATE_FEE])

# A small exact parameter check, not the physical source/field calculation again.
# Five independent variables retain all eta/delta/kappa thickness; no quadric,
# phi, F, R or selected value is imposed in this parameter-matching check.
MATCHCTX = fmpq_mpoly_ctx.get(("m", "L", "eta", "kappa", "delta"), "lex")
MATCHV = MATCHCTX.gens()
MATCHZ, MATCHO = MATCHCTX.constant(0), MATCHCTX.constant(1)

class MatchRat:
    def __init__(self, n=0, d=None):
        if isinstance(n, MatchRat) and d is None:
            self.n, self.d = n.n, n.d
            return
        n = n if hasattr(n, "to_dict") else MATCHCTX.constant(n)
        d = MATCHO if d is None else d if hasattr(d, "to_dict") else MATCHCTX.constant(d)
        assert d
        if not n:
            self.n, self.d = MATCHZ, MATCHO
            return
        common = n.gcd(d)
        qn, rn = divmod(n, common)
        qd, rd = divmod(d, common)
        assert not rn and not rd and qn*common == n and qd*common == d
        lc = qd.coefficient(0)
        self.n, self.d = qn/lc, qd/lc
    def __add__(self, other):
        other = MatchRat(other)
        return MatchRat(self.n*other.d+other.n*self.d, self.d*other.d)
    __radd__ = __add__
    def __neg__(self):
        return MatchRat(-self.n, self.d)
    def __sub__(self, other):
        return self+(-MatchRat(other))
    def __mul__(self, other):
        other = MatchRat(other)
        return MatchRat(self.n*other.n, self.d*other.d)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = MatchRat(other)
        assert other.n
        return MatchRat(self.n*other.d, self.d*other.n)
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return MatchRat(self.n**power, self.d**power)
    def __eq__(self, other):
        other = MatchRat(other)
        return self.n*other.d == other.n*self.d

MATCH_SYMBOLS = {
    mo.node: MatchRat(MATCHV[0]), Lo.node: MatchRat(MATCHV[1]),
    ETAX: MatchRat(MATCHV[2]), KX: MatchRat(MATCHV[3]),
    DELTAX: MatchRat(MATCHV[4])}
MATCH_CACHE = {}
PARAMETER_EXACT_RETURNS = []

def evaluate_matching_parameter(node):
    def one(k):
        data, kind = EXPR[k], EXPR[k][0]
        if kind == "symbol":
            assert k in MATCH_SYMBOLS, ("unrecovered parameter in exact match", data[1])
            value = MATCH_SYMBOLS[k]
        elif kind == "polynomial":
            cpv = EXPR_LEAF_VALUES[k]
            assert int(cpv.total_degree()) <= 0
            value = MatchRat(cpv.coefficient(0) if cpv else 0)
        elif kind == "polynomial_substitution":
            left, right = MATCH_CACHE[data[2]], MATCH_CACHE[data[3]]
            value = sum((MatchRat(coef)*left**int(ex[0])*right**int(ex[1])
                         for ex, coef in EXPR_LEAF_VALUES[data[1]].to_dict().items()),
                        MatchRat())
        elif kind == "paid_inverse":
            value = MatchRat(1)/MATCH_CACHE[data[1]]
        elif kind == "add":
            value = sum((MATCH_CACHE[z] for z in data[1]), MatchRat())
        elif kind == "negate":
            value = -MATCH_CACHE[data[1]]
        elif kind == "multiply":
            value = MATCH_CACHE[data[1]]*MATCH_CACHE[data[2]]
        elif kind == "power":
            value = MATCH_CACHE[data[1]]**data[2]
        else:
            raise AssertionError(("unsupported parameter exact check", kind))
        MATCH_CACHE[k] = value
    return iterative_cached(node, MATCH_CACHE, formal_children, one)

for j, label in enumerate(LOW_PARAMETER_KEYS):
    a, b = MODEL_PARAMETER_PULLBACK[j], LOW_CURRENT_PARAMETERS[j]
    av, bv = evaluate_matching_parameter(a), evaluate_matching_parameter(b)
    assert av == bv
    # Full numerator difference and both actual denominators remain in RAM.
    PARAMETER_EXACT_RETURNS.append({
        "name": label, "leftExpression": a, "rightExpression": b,
        "leftNumerator": av.n, "leftDenominator": av.d,
        "rightNumerator": bv.n, "rightDenominator": bv.d,
        "ordinaryDifference": av.n*bv.d-bv.n*av.d})
for j, node in enumerate(ACTUAL_COORDINATE_FEES):
    val = evaluate_matching_parameter(node)
    assert val == MatchRat()
    PARAMETER_EXACT_RETURNS.append({
        "name": ["eta_coordinate_definition", "j0_coordinate_definition"][j],
        "leftExpression": node, "rightExpression": XZ,
        "leftNumerator": val.n, "leftDenominator": val.d,
        "rightNumerator": MATCHZ, "rightDenominator": MATCHO,
        "ordinaryDifference": val.n})
# Keep the complete exact matching values; do not replace them by a hash flag.
MATCH_CACHE.clear()

MODEL_RAW_PULLBACK = normalized_pullback(RAW_ORIGINAL_XI)
NORMALIZED_TAG_PULLBACK = normalized_pullback(FINAL_ORDINARY_RAW_TAGS)
NORMALIZED_TARGET_PULLBACK = normalized_pullback([FINAL_ORDINARY_TARGET])[0]
FULL_LOW_TAGS = [
    fa(*(fm(NORMALIZED_TAG_PULLBACK[i], LOW_TAGS[i][j]) for i in range(15)))
    for j in range(15)]
FORMAL_RULES.append({
    "kind": "actual_parameter_congruence_then_complete_six_low_source_return",
    "originalPhysicalTemplate": PHYSICAL_TEMPLATE,
    "prefixPhysicalParametersInOriginalXi": PREFIX_ORIGINAL_XI_PARAMETERS,
    "literalCoordinateDefinitions": {
        "m": mo.node, "y": y_from_L.node, "kappa": KX, "eta": ETAX, "delta": DELTAX,
        "xi_original": xi_from_eta.node, "j0_original": j0_from_eta.node},
    "actualCoordinateFeeNodes": ACTUAL_COORDINATE_FEES,
    "parameterMatchingReturnIndices": list(range(len(PARAMETER_EXACT_RETURNS))),
    "modelRawPullback": MODEL_RAW_PULLBACK,
    "sixStageRawValues": list(LOW_CURRENT_RAW),
    "allFifteenNormalizedTags": NORMALIZED_TAG_PULLBACK,
    "allFifteenRecoveredToOriginalTags": LOW_TAGS,
    "allFifteenUnrecoveredLowTags": FULL_LOW_TAGS,
    "target": NORMALIZED_TARGET_PULLBACK,
    "identity": "pullback(Dactual*target)=sum(FULL_LOW_TAGS[j]*unrecovered_original_low_RAW[j])",
    "proof": "The complete common physical P/N/E circuit is congruent under the exact thirteen parameter equalities; each six-low-source step has its full finite difference quotient and current-source multiplier matrix."})
emit("ALL_ORIGINAL_MONIC_XI_AND_SIX_LOW_SOURCE_OPERANDS_RETURNED",
     actualRawSources=15, exactPhysicalParameterReturns=13, exactCoordinateFeeReturns=2,
     lowRecoveryStages=len(LOW_STAGE_RETURNS),
     normalFormsReused=len(RAW_MODEL_RETURNS),
     fullLowSourceTagMatrixShape=[15, 15], expressionNodes=len(EXPR),
     noSecondPhysicalQ4Evaluation=True, noIndependentXiJ0Coordinates=True)

# Explicit support payments in the actual original low ring.
# dy is an old L unit, sy is paid by the true P2/old delta unit,
# and Hxi is paid by the true xi difference. No unknown norm is inverted.
SUPPORT_UNIT_PROOFS = []

def unit_record(unit, witness, error, label, parents=(), original_tags=None):
    record = {"label": label, "unit": unit, "witness": witness, "error": error,
              "parents": list(parents), "originalLowTags": original_tags,
              "identity": "1-unit*witness=error_in_the_complete_original_ideal"}
    SUPPORT_UNIT_PROOFS.append(record)
    return len(SUPPORT_UNIT_PROOFS)-1

def inherited_formal_unit(value, inverse, label):
    invdata = EXPR[inverse.node]
    assert invdata[0] == "paid_inverse"
    record_id = invdata[2]
    rec = FORMAL_UNIT_RETURNS[record_id]
    return unit_record(value.node, rec["inverseWitness"], rec["ordinaryError"], label,
                       parents=[{"oldUnitRecord": record_id}])

def product_unit(left, right, label):
    A, B = SUPPORT_UNIT_PROOFS[left], SUPPORT_UNIT_PROOFS[right]
    return unit_record(
        fm(A["unit"], B["unit"]), fm(A["witness"], B["witness"]),
        fa(A["error"], fm(fm(A["unit"], A["witness"]), B["error"])),
        label, parents=[left, right])

def power_unit(parent, exponent, label):
    A = SUPPORT_UNIT_PROOFS[parent]
    product = fm(A["unit"], A["witness"])
    geom = fa(*[fpw(product, j) for j in range(exponent)])
    result = unit_record(fpw(A["unit"], exponent), fpw(A["witness"], exponent),
                         fm(A["error"], geom), label, parents=[parent])
    SUPPORT_UNIT_PROOFS[result]["power"] = exponent
    SUPPORT_UNIT_PROOFS[result]["geometricSum"] = geom
    return result

def multiply_low_source_tags(tags):
    return [fa(*(fm(tags[i], LOW_TAGS[i][j]) for i in range(15))) for j in range(15)]

UM, UG0, UH, UE = [
    inherited_formal_unit(a, inv, label)
    for a, inv, label in [(mo, im, "m"), (go, ig, "g"), (ho, ih, "h"), (eo, ie, "e")]]
t_o = 5*mo-2
it_o = fi(t_o, "t_5m_minus_2",
          "4164:b475de4971e3ca0d60f825dbe65366670c724656, R(2/5) nonzero fixed seven-column ordinary bridge; original powers retained")
UT = inherited_formal_unit(t_o, it_o, "t=5m-2")
iL_o = fi(Lo, "L",
          "4149:a035029a7073854ab35d4730d8b829419a56d161 and 4154; whole equal-edge odd chart")
dy_o, sy_o = 2*y_from_L-mo, 3*y_from_L-5*mo+1
idy_witness = (mo*ie**2*iL_o/2).node
UDY = unit_record(dy_o.node, idy_witness, XZ, "dy_exact_L_coordinate",
                  parents=[{"oldLInverse": iL_o.node}],
                  original_tags=[XZ]*15)
P2_LOW_MULT = normalized_pullback([Z_P2_MULTIPLIER])[0]
sy_witness = (4*ho**2*ig*(1+xi_from_eta)*ik*idelta**2).node
sy_error_factor = fm(P2_LOW_MULT, (ik*idelta**2).node)
sy_tags = [fm(sy_error_factor, LOW_TAGS[2][j]) for j in range(15)]
sy_error = fa(*(fm(sy_tags[j], LOW_RAW_ORIGINAL[j]) for j in range(15)))
USY = unit_record(
    sy_o.node, sy_witness, sy_error, "sy_true_P2_old_delta_unit",
    parents=[{"P2ZMultiplier": P2_LOW_MULT, "oldDeltaInverse": idelta.node,
              "oldKappaInverse": ik.node}], original_tags=sy_tags)
SUPPORT_UNIT_PROOFS[USY]["exactIdentity"] = (
    "1-sy*4h^2*(1+xi)/(g*kappa*delta^2)=Z/(kappa*delta^2), "
    "Z=-8*kappa*(1+xi)*P2/(3en), with all six low errors already returned")
BASE_UNIT = UM
for nxt in (UG0, UH, UE, UDY, USY):
    BASE_UNIT = product_unit(BASE_UNIT, nxt, "base_support_product")
BASE_PULLED_NODE = normalized_pullback([xpoly(BASE_SUPPORT)])[0]
SUPPORT_UNIT_PROOFS[BASE_UNIT]["literalPolynomialUnit"] = BASE_PULLED_NODE

# Bxi was explicitly proved supported by BASE_SUPPORT, before Hxi was added.
BXI_PAYMENT = next(record for record in ALL_SUPPORT_RETURNS
                   if record["label"] == "Bxi_only_old_pure_base_support")
BASE_POWER = power_unit(BASE_UNIT, BXI_PAYMENT["power"], "Bxi_base_support_power")
BXI_LOW, HXI_LOW = normalized_pullback([xpoly(BXI), xpoly(HXI)])
BXI_QUOTIENT_LOW = normalized_pullback([BXI_PAYMENT["quotientNode"]])[0]
BBASE = SUPPORT_UNIT_PROOFS[BASE_POWER]
UBXI = unit_record(
    BXI_LOW, fm(BXI_QUOTIENT_LOW, BBASE["witness"]), BBASE["error"],
    "literal_Bxi_support_divisions", parents=[BASE_POWER])
SUPPORT_UNIT_PROOFS[UBXI]["literalSupportPayment"] = {
    "value": BXI_LOW, "quotient": BXI_QUOTIENT_LOW, "power": BXI_PAYMENT["power"],
    "support": BASE_PULLED_NODE,
    "identity": "Bxi*quotient=BASE_SUPPORT^power"}

# Actual xi difference tags before the six-low-source descent.
XI_ORIGINAL_SOURCE_TAGS = [XZ]*15
XI_ORIGINAL_SOURCE_TAGS[12] = fm(UE_NODE, KX)
XI_ORIGINAL_SOURCE_TAGS[7] = fm(UN_NODE, KX)
XI_ORIGINAL_SOURCE_TAGS[13] = fm(UW_NODE, EBW.node)
XI_ORIGINAL_SOURCE_TAGS[14] = fm(UW_NODE, ECW.node)
XI_ORIGINAL_SOURCE_TAGS[2] = fn(fm(
    fa(fm(UE_NODE, ALPHA_E), fm(UN_NODE, ALPHA_N), fm(UW_NODE, ALPHA_W)),
    Z_P2_MULTIPLIER))
XI_LOW_TAGS = multiply_low_source_tags(normalized_pullback(XI_ORIGINAL_SOURCE_TAGS))
XI_LOW_ERROR = fa(*(fm(XI_LOW_TAGS[j], LOW_RAW_ORIGINAL[j]) for j in range(15)))
BPROOF = SUPPORT_UNIT_PROOFS[UBXI]
H_WITNESS = fm(j0_from_eta.node, BPROOF["witness"])
H_ERROR = fa(BPROOF["error"],
             fm(fm(BXI_LOW, BPROOF["witness"]), fm(j0_from_eta.node, XI_LOW_ERROR)))
UHXI = unit_record(HXI_LOW, H_WITNESS, H_ERROR, "Hxi_full_original_xi_recovery",
                   parents=[UBXI, {"xiOriginalTags": XI_LOW_TAGS}])
SUPPORT_UNIT_PROOFS[UHXI]["exactIdentity"] = (
    "1-Hxi*j0*eBxi=(1-Bxi*eBxi)+(Bxi*eBxi)*j0*(xi-xi_star)")
SUPPORT_UNIT = UM
for nxt in (UG0, UH, UE, UT, UDY, USY, UHXI):
    SUPPORT_UNIT = product_unit(SUPPORT_UNIT, nxt, "entire_fixed_literal_S_product")
SUPPORT_LOW = normalized_pullback([SUPPORT_NODE])[0]
SUPPORT_UNIT_PROOFS[SUPPORT_UNIT]["literalPolynomialUnit"] = SUPPORT_LOW

# Every exact old-support division now has an actual inverse witness/error DAG.
# No actual CP denominator is assigned a witness from a mere hash match.
CP_UNIT_PAYMENTS = []
CP_UNIT_PAYMENT_BY_TEXT = {}
for index, payment in enumerate(ALL_SUPPORT_RETURNS):
    tick()
    base = BASE_UNIT if payment["support"] == BASE_SUPPORT else SUPPORT_UNIT
    assert payment["support"] == BASE_SUPPORT or payment["support"] == SUPPORT
    proof = power_unit(base, payment["power"], "actual_CP_support_power_"+str(index))
    unit, quotient = normalized_pullback([xpoly(payment["original"]), payment["quotientNode"]])
    P = SUPPORT_UNIT_PROOFS[proof]
    out = unit_record(unit, fm(quotient, P["witness"]), P["error"],
                      "actual_CP_supported_unit_"+str(index), parents=[proof])
    CP_UNIT_PAYMENTS.append({
        "index": index, "original": payment["original"], "support": payment["support"],
        "power": payment["power"], "fullLocalDivisions": payment["steps"],
        "originalQuotientNode": payment["quotientNode"],
        "pulledUnit": unit, "pulledQuotient": quotient, "unitProof": out})
    CP_UNIT_PAYMENT_BY_TEXT[str(payment["original"])] = index
for rec in FORMAL_UNIT_RETURNS:
    if "actualCPDenominatorLeaf" in rec:
        denominator = EXPR_LEAF_VALUES[rec["actualCPDenominatorLeaf"]]
        if int(denominator.total_degree()) > 0:
            idx = CP_UNIT_PAYMENT_BY_TEXT[str(denominator)]
            payment = CP_UNIT_PAYMENTS[idx]
            assert payment["original"] == denominator
            proof = SUPPORT_UNIT_PROOFS[payment["unitProof"]]
            rec["actualCPUnitPayment"] = idx
            rec["witnessDefinition"] = proof["witness"]
            rec["ordinaryErrorDefinition"] = proof["error"]
FORMAL_RULES.append({
    "kind": "all_fixed_support_and_actual_CP_denominator_unit_witnesses",
    "allSupportUnitProofs": SUPPORT_UNIT_PROOFS,
    "allActualCPUnitPayments": CP_UNIT_PAYMENTS,
    "literalFixedSupport": SUPPORT_LOW, "literalBaseSupport": BASE_PULLED_NODE,
    "supportProof": SUPPORT_UNIT, "baseSupportProof": BASE_UNIT,
    "BxiProof": UBXI, "HxiProof": UHXI, "syProof": USY, "dyProof": UDY,
    "originalXiErrorTags": XI_LOW_TAGS,
    "noUnknownNormOrXiEtaInverse": True,
    "sequence": "old m,g,h,e,L,delta -> dy,sy -> Bxi -> Hxi -> fixed S -> every actual supported polynomial denominator"})

# Same physical Gram and the original equal-edge ideal, including u-v.
# The top trace kappa is never set to one.
ORIGINAL_V_UNIT_SOURCE = "4117:ac18a09944ce377b2019d92b484e5db966293bff; (u,v)=(1), hence v is paid in the u=v graph"
vr = PRIMITIVE["v"]
ivr = fi(vr, "common_physical_edge_v", ORIGINAL_V_UNIT_SOURCE)
br, cr, kr = PRIMITIVE["b"], PRIMITIVE["c"], PRIMITIVE["kappa"]
nr, ar = br+cr, 1-br-cr
inr = fi(nr, "primitive_n", UNIT_BASE_SOURCE)
mr = nr+kr*PRIMITIVE["p"]*ivr
gr, hr, er = 3*mr-1, 2*mr-1, mr-1
imr = fi(mr, "primitive_normalized_m", UNIT_BASE_SOURCE)
igr = fi(gr, "primitive_normalized_g", UNIT_BASE_SOURCE)
ihr = fi(hr, "primitive_normalized_h", UNIT_BASE_SOURCE)
ier = fi(er, "primitive_normalized_e", UNIT_BASE_SOURCE)
eta_r = (cr-br)*inr
delta_r = (PRIMITIVE["w"]-PRIMITIVE["r"])*ivr
W_r = (br*PRIMITIVE["w"]+cr*PRIMITIVE["r"])*ivr
nu_r = kr*PRIMITIVE["q"]*ivr+W_r
B_r = ar+(kr*PRIMITIVE["hG"]+cr*PRIMITIVE["ell"])*ivr
C_r = ar+(kr*PRIMITIVE["jG"]+br*PRIMITIVE["ell"])*ivr
M_r = br*B_r+cr*C_r
Lambda_r = br*cr*PRIMITIVE["ell"]*ivr
L_r = Lambda_r*gr**2*imr**2*ihr**2*ier**2/2
equal_fee_vector = [XZ]*15+[XO]
EQ_ROOTS = PHYSICAL_TEMPLATE["rows"]+[PHYSICAL_TEMPLATE["actualF"]]
EQ_RESULTS = finite_one_coordinate(
    EQ_ROOTS, PRIMITIVE["u"].node, PRIMITIVE["v"].node,
    "original_equal_base_edges_u_to_v", equal_fee_vector)
EQUAL_PHYSICAL_RAW = [item[0] for item in EQ_RESULTS[:15]]
EQUAL_PHYSICAL_DIFFERENCES = [item[1] for item in EQ_RESULTS[:15]]
F_r = FExpr(node=EQ_RESULTS[15][0])*ivr
LOW_TO_PHYSICAL = {
    mo.node: mr.node, no.node: nr.node, Mo.node: M_r.node, Fo.node: F_r.node,
    Xo.node: (B_r-C_r).node, Wo.node: W_r.node, nuo.node: nu_r.node,
    Lo.node: L_r.node, ETAX: eta_r.node, DELTAX: delta_r.node, KX: kr.node}
PHYSICAL_PULLBACK_TAGS = literal_substitution(
    FULL_LOW_TAGS, LOW_TO_PHYSICAL, "unrecovered_low_to_same_physical_Gram")
PHYSICAL_PULLBACK_TARGET = literal_substitution(
    [NORMALIZED_TARGET_PULLBACK], LOW_TO_PHYSICAL, "target_to_same_physical_Gram")[0]

# Structural homogeneity of the complete original circuit, not a sampled claim.
GRAM_SYMBOLS = {PRIMITIVE[k].node for k in
                ("p", "q", "s", "hG", "jG", "w", "r", "ell", "u", "v")}
TRACE_SYMBOLS = {PRIMITIVE[k].node for k in ("b", "c", "kappa")}
DEGREE_CACHE = {}
HOMOGENEITY_RULES = []

def physical_homogeneous_degree(root):
    def one(node):
        data, kind = EXPR[node], EXPR[node][0]
        if kind == "polynomial":
            cpv = EXPR_LEAF_VALUES[node]
            assert int(cpv.total_degree()) <= 0
            degree = None if not cpv else 0
        elif kind == "symbol":
            assert node in GRAM_SYMBOLS or node in TRACE_SYMBOLS
            degree = 1 if node in GRAM_SYMBOLS else 0
        elif kind == "add":
            degrees = {DEGREE_CACHE[k] for k in data[1] if DEGREE_CACHE[k] is not None}
            assert len(degrees) <= 1
            degree = next(iter(degrees)) if degrees else None
        elif kind == "negate":
            degree = DEGREE_CACHE[data[1]]
        elif kind == "multiply":
            a, b = DEGREE_CACHE[data[1]], DEGREE_CACHE[data[2]]
            degree = None if a is None or b is None else a+b
        elif kind == "power":
            degree = 0 if data[2] == 0 else (
                None if DEGREE_CACHE[data[1]] is None else DEGREE_CACHE[data[1]]*data[2])
        else:
            raise AssertionError(("unsupported original homogeneity node", kind))
        DEGREE_CACHE[node] = degree
        HOMOGENEITY_RULES.append((node, degree))
    return iterative_cached(root, DEGREE_CACHE, expression_children, one)

PHYSICAL_DEGREES = [3 if j < 10 else 2 for j in range(15)]
for j in range(15):
    assert physical_homogeneous_degree(PHYSICAL_TEMPLATE["rows"][j]) == PHYSICAL_DEGREES[j]
UNNORMALIZED_RAW_TAGS = [
    fm(PHYSICAL_PULLBACK_TAGS[j], fpw(ivr.node, PHYSICAL_DEGREES[j]))
    for j in range(15)]
UNNORMALIZED_EQUAL_EDGE_TAG = fn(fa(*[
    fm(UNNORMALIZED_RAW_TAGS[j], EQUAL_PHYSICAL_DIFFERENCES[j]) for j in range(15)]))
UNNORMALIZED_SOURCES = PHYSICAL_TEMPLATE["rows"]+[
    (PRIMITIVE["u"]-PRIMITIVE["v"]).node]
UNNORMALIZED_TAGS = UNNORMALIZED_RAW_TAGS+[UNNORMALIZED_EQUAL_EDGE_TAG]
FORMAL_RULES.append({
    "kind": "same_physical_Gram_common_edge_and_complete_original_ideal",
    "physicalCoordinates": {k: v.node for k, v in PRIMITIVE.items()},
    "exactLowCoordinatePullback": sorted(LOW_TO_PHYSICAL.items()),
    "equalPhysicalRows": EQUAL_PHYSICAL_RAW,
    "allEqualEdgeDifferenceQuotients": EQUAL_PHYSICAL_DIFFERENCES,
    "homogeneityDegrees": PHYSICAL_DEGREES,
    "completeHomogeneityRules": HOMOGENEITY_RULES,
    "commonEdge": vr.node, "actualCommonEdgeInverse": ivr.node,
    "traceTopRetained": kr.node,
    "allFifteenUnnormalizedRawTags": UNNORMALIZED_RAW_TAGS,
    "uMinusVTag": UNNORMALIZED_EQUAL_EDGE_TAG,
    "allSixteenOriginalSources": UNNORMALIZED_SOURCES,
    "target": PHYSICAL_PULLBACK_TARGET,
    "identity": "target=sum(tag_j*actual_RAW_j)+equalEdgeTag*(u-v)",
    "coordinateInverseProof": [
        "(M+cX)/n=B and (M-bX)/n=C for M=bB+cC, X=B-C, n=b+c",
        "(W+c*delta)/n=w/v and (W-b*delta)/n=r/v",
        "(m-n)/kappa=p/v and (nu-W)/kappa=q/v",
        "2F=a*m+kappa*d2+M is the full trace of the same D1; the inverse formulas return hG/v,jG/v,s/v",
        "Lambda=2*(-m*h*e/g)^2*L is the chosen exact old-unit coordinate before low recovery",
        "b=n*(1-eta)/2,c=n*(1+eta)/2 are exact, never a squarefree or selected-eta substitution"],
})

# Extend the already returned literal fraction DAG, using explicit homogenized
# polynomial substitution. Each leaf is the FULL actual QQ[m,y] polynomial.
# No high-degree field or global multiplier is expanded after pullback.
def _fraction_node_extended_one(node):
    data, kind = EXPR[node], EXPR[node][0]
    if kind == "paid_inverse":
        numerator, denominator = FRACTION_CACHE[data[1]]
        result = (denominator, numerator)
        FRACTION_RULES.append({
            "kind": "literal_inverse_fraction_with_actual_old_unit_payment",
            "input": node, "argument": data[1], "oldUnitRecord": data[2],
            "argumentNumerator": numerator, "argumentDenominator": denominator,
            "numerator": result[0], "denominator": result[1]})
        FRACTION_CACHE[node] = result
        return result
    if kind == "polynomial_substitution":
        leaf, mnode, ynode = data[1:4]
        an, ad = FRACTION_CACHE[mnode]
        bn, bd = FRACTION_CACHE[ynode]
        polynomial = EXPR_LEAF_VALUES[leaf]
        degrees = tuple(map(int, polynomial.degrees())) if polynomial else (0, 0)
        Mdegree, Ydegree = max(0, degrees[0]), max(0, degrees[1])
        EXPR.append(("bihomogeneous_substitution", leaf, an, ad, bn, bd, Mdegree, Ydegree))
        numerator = len(EXPR)-1
        denominator = fm(fpw(ad, Mdegree), fpw(bd, Ydegree))
        result = (numerator, denominator)
        FRACTION_RULES.append({
            "kind": "literal_finite_polynomial_homogenization",
            "input": node, "fullPolynomialLeaf": leaf,
            "mNumerator": an, "mDenominator": ad,
            "yNumerator": bn, "yDenominator": bd,
            "maximumDegrees": [Mdegree, Ydegree],
            "numerator": numerator, "denominator": denominator,
            "literalNumerator": "sum(p_ij*an^i*ad^(Mdegree-i)*bn^j*bd^(Ydegree-j))"})
        FRACTION_CACHE[node] = result
        return result
    if kind == "bihomogeneous_substitution":
        # Its four arguments were already returned polynomial numerators/
        # denominators, so this is itself a finite polynomial expression.
        result = (node, XO)
        FRACTION_CACHE[node] = result
        return result
    return _fraction_node_one(node)

def fraction_node(node):
    return iterative_cached(node, FRACTION_CACHE, formal_children, _fraction_node_extended_one)

PHYSICAL_FRACTIONS = [fraction_node(node) for node in UNNORMALIZED_TAGS]
TARGET_NUMERATOR, TARGET_DENOMINATOR = fraction_node(PHYSICAL_PULLBACK_TARGET)
PREF, SUFF = [XO], [XO]*17
for _, denominator in PHYSICAL_FRACTIONS:
    PREF.append(fm(PREF[-1], denominator))
for j in range(15, -1, -1):
    SUFF[j] = fm(PHYSICAL_FRACTIONS[j][1], SUFF[j+1])
PHYSICAL_CLEARING_DENOMINATOR = PREF[-1]
PHYSICAL_DENOMINATOR_QUOTIENTS = [fm(PREF[j], SUFF[j+1]) for j in range(16)]
PHYSICAL_ORDINARY_TAGS = [
    fm(TARGET_DENOMINATOR, fm(PHYSICAL_FRACTIONS[j][0], PHYSICAL_DENOMINATOR_QUOTIENTS[j]))
    for j in range(16)]
PHYSICAL_ORDINARY_TARGET = fm(PHYSICAL_CLEARING_DENOMINATOR, TARGET_NUMERATOR)
FORMAL_RULES.append({
    "kind": "complete_actual_physical_sixteen_term_ordinary_return",
    "allActualSources": UNNORMALIZED_SOURCES,
    "allActualCoefficientFractions": [list(v) for v in PHYSICAL_FRACTIONS],
    "actualTargetFraction": [TARGET_NUMERATOR, TARGET_DENOMINATOR],
    "coefficientDenominatorPrefix": PREF, "coefficientDenominatorSuffix": SUFF,
    "commonActualDenominator": PHYSICAL_CLEARING_DENOMINATOR,
    "allActualDenominatorQuotients": PHYSICAL_DENOMINATOR_QUOTIENTS,
    "allActualOrdinaryTags": PHYSICAL_ORDINARY_TAGS,
    "actualOrdinaryTarget": PHYSICAL_ORDINARY_TARGET,
    "identity": "Dcoeff*Tnum=sum(Tden*ai*(Dcoeff/di)*actual_source_i)",
    "allPolynomialSubstitutionOperandsRetained": True,
    "actualSourceCount": 15, "equalEdgeIdealGeneratorCount": 1,
    "rawScaleWeights": PHYSICAL_DEGREES,
})

# Actual finite powers for inherited inverse certificates. The witness and
# its source error are operands, not a name or a sampled zero.
OLD_UNIT_POWER_RETURNS = []
for record_id, record in enumerate(FORMAL_UNIT_RETURNS):
    unit, witness, err = record["unit"], record["inverseWitness"], record["ordinaryError"]
    # The generator relation suffices for every finite use. Its literal
    # multiplication/power propagation is also recorded at each actual node.
    OLD_UNIT_POWER_RETURNS.append({
        "unitRecord": record_id, "unit": unit, "witness": witness, "error": err,
        "power": 1, "geometricSum": XO,
        "left": fa(XO, fn(fm(unit, witness))), "right": err})
FORMAL_RULES.append({
    "kind": "old_unit_error_ideal_and_finite_product_power_rules",
    "allActualOldUnitRecords": FORMAL_UNIT_RETURNS,
    "allActualGeneratorPowerReturns": OLD_UNIT_POWER_RETURNS,
    "productRule": {
        "universalOperands": ["U", "eU", "V", "eV"],
        "identity": "1-(U*V)*(eU*eV)=(1-U*eU)+(U*eU)*(1-V*eV)"},
    "powerRule": {
        "universalOperands": ["U", "eU", "N"],
        "identity": "1-(U*eU)^N=(1-U*eU)*sum((U*eU)^j,j=0..N-1)"},
    "finiteOperands": {
        "allArithmeticNodes": "the complete flat EXPR list supplied below",
        "allActualOldUnitErrors": [r["ordinaryError"] for r in FORMAL_UNIT_RETURNS],
        "allLowSourceErrorMatrices": [r["newRawTags"] for r in LOW_STAGE_RETURNS],
        "allActualFractionRules": "FRACTION_RULES supplied below"},
    "scope": "This is the finite ordinary substitution of already published old unit certificates; no inverse of an unknown m, y, phi norm, xi, eta, F, or unsupported head is introduced."})

ACC_LITERAL_TARGET = fm(fpw(UF_NODE, UF_EXPONENT), fpw(SUPPORT_NODE, SUPPORT_EXPONENT))
FORMAL_RULES.append({
    "kind": "entire_closed_product_literal_paid_target_factorization",
    "actualAccTarget": ACC_TARGET, "literalAccTarget": ACC_LITERAL_TARGET,
    "UF": UF_NODE, "UFExponent": UF_EXPONENT,
    "S": SUPPORT_NODE, "SExponent": SUPPORT_EXPONENT,
    "allFieldStatuses": FIELD_RESULTS,
    "factorContent": str(factor_content),
    "closedProduct": xpoly(u_to_cp(CLOSED_PRODUCT)),
    "openProduct": xpoly(u_to_cp(OPEN_PRODUCT)),
    "R": R_NODE,
    "identity": "R=cfac*Fclosed*Fopen and Tacc=UF^UFExponent*S^SExponent",
    "deduction": "If Fopen=1, the final positive target is a product of proved old units and actual old-unit denominator factors. If Fopen is nonconstant, the return is only its complete necessary original condition, with the retained original powers and proper quotients."})
emit("FULL_PHYSICAL_ORDINARY_LOW_INVERSE_AND_COMMON_EDGE_OPERANDS_RETURNED",
     originalSourceCount=15, equalEdgeGeneratorCount=1,
     allActualOrdinaryTagCount=len(PHYSICAL_ORDINARY_TAGS),
     exactParameterMatchingReturns=len(PARAMETER_EXACT_RETURNS),
     finiteLowRecoveries=len(LOW_STAGE_RETURNS),
     oldUnitOperandReturns=len(FORMAL_UNIT_RETURNS),
     literalFractionRules=len(FRACTION_RULES),
     supportExponent=SUPPORT_EXPONENT, UFExponent=UF_EXPONENT,
     closedProduct=uprofile(CLOSED_PRODUCT), openProduct=uprofile(OPEN_PRODUCT),
     expressionNodes=len(EXPR), noExpandedGlobalRawMultiplierClaim=True)

# Complete immutable execution receipt material. Exact polynomial objects stay
# live in RAM; output carries their profiles and the entire finite DAG shape.
# No coefficient payload, reconstructed old target, or sampled certificate.
ARCHIVE_EXTERNAL_VALUES = {}
ARCHIVE_EXTERNAL_RECORDS = []
ARCHIVE_UNIVARIATE_CACHE = {}
ARCHIVE_UNIVARIATE_VALUES = {}
ARCHIVE_MPOLY_CACHE = {}
ARCHIVE_CONTAINER_INDEX = {}
ARCHIVE_CONTAINER_VALUES = []
ARCHIVE_CONTAINER_RECORDS = []
ARCHIVE_CONTAINER_CURSOR = 0
PROFILE_CACHE = {}

def external_polynomial(value, label):
    key = (tuple(label), id(value))
    if key in ARCHIVE_MPOLY_CACHE:
        return ARCHIVE_MPOLY_CACHE[key]
    ref = len(ARCHIVE_EXTERNAL_RECORDS)
    terms = [(list(map(int, ex)), str(c)) for ex, c in sorted(value.to_dict().items())]
    raw = json.dumps(terms, separators=(",", ":")).encode()
    profile = {
        "variables": label, "degrees": list(map(int, value.degrees())) if value else [],
        "terms": len(terms), "sha256": hashlib.sha256(raw).hexdigest()}
    ARCHIVE_EXTERNAL_VALUES[ref] = value
    ARCHIVE_EXTERNAL_RECORDS.append({"reference": ref, **profile})
    ARCHIVE_MPOLY_CACHE[key] = {"externalPolynomialReference": ref}
    return ARCHIVE_MPOLY_CACHE[key]

def archive(value):
    """Encode an atom or allocate one shared container, without recursive copies."""
    tick()
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, fmpq):
        return {"rational": str(value)}
    if isinstance(value, CF):
        return {"wholeFieldResidue": archive(value.v)}
    if isinstance(value, fmpq_poly):
        key = id(value)
        if key not in ARCHIVE_UNIVARIATE_CACHE:
            ARCHIVE_UNIVARIATE_VALUES[key] = value
            ARCHIVE_UNIVARIATE_CACHE[key] = xpoly(u_to_cp(value))
        return {"polynomialLeaf": ARCHIVE_UNIVARIATE_CACHE[key]}
    if hasattr(value, "to_dict"):
        dimensions = len(value.degrees())
        if dimensions == 2:
            key = id(value)
            if key not in ARCHIVE_MPOLY_CACHE:
                ARCHIVE_MPOLY_CACHE[key] = {"polynomialLeaf": xpoly(value)}
            return ARCHIVE_MPOLY_CACHE[key]
        return external_polynomial(value, ["m", "L", "eta", "kappa", "delta"])
    if isinstance(value, (dict, tuple, list)):
        key = id(value)
        if key not in ARCHIVE_CONTAINER_INDEX:
            ref = len(ARCHIVE_CONTAINER_RECORDS)
            ARCHIVE_CONTAINER_INDEX[key] = ref
            ARCHIVE_CONTAINER_VALUES.append(value)
            kind = "dict" if isinstance(value, dict) else "tuple" if isinstance(value, tuple) else "list"
            ARCHIVE_CONTAINER_RECORDS.append({"reference": ref, "kind": kind, "items": None})
        return {"containerReference": ARCHIVE_CONTAINER_INDEX[key]}
    raise AssertionError(("unsupported exact receipt operand", type(value).__name__))

def drain_archive_containers():
    """A finite queue. Every shared list/tuple/dict is emitted exactly once."""
    global ARCHIVE_CONTAINER_CURSOR
    while ARCHIVE_CONTAINER_CURSOR < len(ARCHIVE_CONTAINER_VALUES):
        tick()
        index = ARCHIVE_CONTAINER_CURSOR
        value, record = ARCHIVE_CONTAINER_VALUES[index], ARCHIVE_CONTAINER_RECORDS[index]
        if isinstance(value, dict):
            record["items"] = [[archive(k), archive(v)] for k, v in value.items()]
        else:
            record["items"] = [archive(v) for v in value]
        ARCHIVE_CONTAINER_CURSOR += 1
    assert all(record["items"] is not None for record in ARCHIVE_CONTAINER_RECORDS)

# Exact local source/model identities and whole-field inverse witnesses are
# referenced before serializing the flat node table, so every new leaf is in it.
RECEIPT_ROOT = archive({
    "format": "complete finite original-ideal arithmetic DAG, profile-only polynomial leaves",
    "R": RCOVER, "factorContent": factor_content,
    "allQQFactorsWithOriginalMultiplicities": FACTORS,
    "F": FPOLY, "G": GPOLY, "FLeadingPaidPolynomial": LEADF,
    "fixedSupport": SUPPORT, "fixedTarget": TARGET3,
    "allOriginalActualNumeratorPairs": RAW_NUMPAIR,
    "allOriginalActualDenominators": RAW_DEN,
    "allEightActualNumerators": NUM, "allEightActualDenominators": DEN,
    "allFixedSevenAdjugateColumns": S7_COLS, "actualSevenAdjugateFirstColumn": ADJ7,
    "allPureHeadAdjugateColumns": HEAD_COLS, "pureHeadAdjugateFirstColumn": HEAD_ADJ,
    "allCompleteExpandedOriginalBridges": EXPR_RULES,
    "allFixedSupportDivisions": ALL_SUPPORT_RETURNS,
    "allWholeFieldInverseBezoutReturns": ALL_INVERSE_RETURNS,
    "allActualModulusReturns": ALL_MODULUS_RETURNS,
    "allOriginalCubicColumnReturns": ALL_COLUMN_RETURNS,
    "allExactExpandedBases": ALL_BASE_RETURNS,
    "allCompleteProperQuotients": ALL_QUOTIENT_RETURNS,
    "allUnclosedOriginalThickInputs": ALL_OPEN_THICK_INPUTS,
    "allFieldResults": FIELD_RESULTS,
    "allLiteralXiDifferenceRules": XI_TELESCOPING,
    "allCachedMonicNormalFormReturns": [
        {"node": node, "coefficientNodes": result[0],
         "etaCofactor": result[1], "deltaCofactor": result[2]}
        for node, result in sorted(NORMAL_CACHE.items())],
    "allExactUnconstrainedParameterMatches": PARAMETER_EXACT_RETURNS,
    "allFiniteFormalSubstitutions": FORMAL_SUBSTITUTIONS,
    "allLiteralOrdinaryCertificateHomomorphisms": FORMAL_CERTIFICATE_MAPS,
    "allFiniteFormalDifferencesIncludingInverseOperands": FORMAL_DIFFERENCES,
    "allActualOldUnitReturns": FORMAL_UNIT_RETURNS,
    "allActualSupportUnitProofs": SUPPORT_UNIT_PROOFS,
    "allLiteralFractionAndHomogenizationReturns": FRACTION_RULES,
    "allOriginalRecoveryRules": FORMAL_RULES,
    "closedProduct": CLOSED_PRODUCT, "openProduct": OPEN_PRODUCT,
    "positiveBeforeRawTarget": FINAL_TARGET,
    "fullOriginalRawTags": PHYSICAL_ORDINARY_TAGS,
    "fullOriginalRawSources": UNNORMALIZED_SOURCES,
    "fullOriginalPositiveTarget": PHYSICAL_ORDINARY_TARGET,
    "statistics": dict(STAT),
    "scope": "The original unit311 equal-base-edge Psi graph, with all old physical conditions and u-v; never the whole general311 graph.",
})
drain_archive_containers()
POLYNOMIAL_LEAF_PROFILES = []
for node, value in sorted(EXPR_LEAF_VALUES.items()):
    tick()
    key = id(value)
    if key not in PROFILE_CACHE:
        PROFILE_CACHE[key] = cprofile(value)
    POLYNOMIAL_LEAF_PROFILES.append({"node": node, **PROFILE_CACHE[key]})
RECEIPT = {
    "format": "lossless shared-container original-certificate DAG v2",
    "root": RECEIPT_ROOT,
    "completeContainerTable": ARCHIVE_CONTAINER_RECORDS,
    "containerReferenceDefinition": "Each reference names exactly one typed dict/list/tuple entry; dict keys and values are encoded separately without string-key coercion. Shared references preserve all original operands, including repeated rule tables.",
    "certificateHomomorphismDefinition": "Each certificate_homomorphism node uses its actual operand and the full coordinate map in allLiteralOrdinaryCertificateHomomorphisms; witness/error definitions and source/coefficient images are explicit.",
}
RECEIPT["completeFlatExpressionNodes"] = EXPR
RECEIPT["completePolynomialLeafProfiles"] = POLYNOMIAL_LEAF_PROFILES
RECEIPT["completeExternalPolynomialProfiles"] = ARCHIVE_EXTERNAL_RECORDS
RECEIPT["fullPolynomialObjectsRetainedInRAM"] = {
    "QQ_m_y_leaves": len(EXPR_LEAF_VALUES),
    "parameterMatchingLeaves": len(ARCHIVE_EXTERNAL_VALUES)}
emit("COMPLETE_FINITE_ORIGINAL_CERTIFICATE_READY_FOR_BOUNDED_CHUNKS",
     expressionNodes=len(EXPR), polynomialLeaves=len(EXPR_LEAF_VALUES),
     sourceRules=len(EXPR_RULES), originalRecoveryRules=len(FORMAL_RULES),
     sharedContainers=len(ARCHIVE_CONTAINER_RECORDS),
     literalCertificateMaps=len(FORMAL_CERTIFICATE_MAPS),
     literalFractionRules=len(FRACTION_RULES),
     allExpandedBases=STAT["expandedBases"], allOriginalPowers=STAT["multiplicityReturns"],
     allClosedProducts=STAT["closedProductReturns"],
     factorCount=len(FACTORS), closedFieldCount=CLOSED_FIELDS,
     openProduct=uprofile(OPEN_PRODUCT), originalRawTags=16,
     noExpandedGlobalRawMultiplierClaim=True)

# Stream all DAG metadata in fixed <=49152-character chunks. The full stream
# and its SHA are returned, not just the last record or a validation flag.
# This output and its hashing are part of the same 120-second timer.
encoder = json.JSONEncoder(sort_keys=True, separators=(",", ":"), ensure_ascii=True)
pending, chunk_number, metadata_bytes = "", 0, 0
metadata_hash = hashlib.sha256()
for token in encoder.iterencode(RECEIPT):
    pending += token
    while len(pending) >= 49152:
        piece, pending = pending[:49152], pending[49152:]
        encoded = piece.encode("utf-8")
        metadata_hash.update(encoded)
        metadata_bytes += len(encoded)
        emit("FULL_DAG_METADATA_CHUNK", index=chunk_number, payload=piece)
        chunk_number += 1
if pending:
    encoded = pending.encode("utf-8")
    metadata_hash.update(encoded)
    metadata_bytes += len(encoded)
    emit("FULL_DAG_METADATA_CHUNK", index=chunk_number, payload=pending)
    chunk_number += 1
emit("FULL_DAG_METADATA_END",
     chunks=chunk_number, bytes=metadata_bytes, sha256=metadata_hash.hexdigest(),
     factorCount=len(FACTORS), closedFieldCount=CLOSED_FIELDS,
     originalMultiplicityCount=sum(e for _, e in FACTORS),
     allOriginalInverseWitnesses=STAT["fieldInverses"],
     allActualModulusReturns=STAT["modulusReturns"],
     allColumns=STAT["fieldColumns"], allScans=STAT["fieldScans"],
     targetAttempts=STAT["targetAttempts"],
     completeNodeAndRuleMetadataReturned=True)
if OPEN_PRODUCT == UO:
    emit("FINAL_ENTIRE_EQUAL_BASE_EDGE_PSI_ORIGINAL_ORDINARY_UNIT",
         originalSourceCount=15, equalEdgeIdealGeneratorCount=1,
         allOriginalQQFactorsClosed=True, allOriginalMultiplicitiesRetained=True,
         supportExponent=SUPPORT_EXPONENT, UFExponent=UF_EXPONENT,
         openProduct=uprofile(OPEN_PRODUCT), ordinaryTargetNode=PHYSICAL_ORDINARY_TARGET,
         ordinaryRawTagNodes=PHYSICAL_ORDINARY_TAGS,
         completeDAGMetadataSHA256=metadata_hash.hexdigest(),
         statistics=dict(STAT), noClaimAboutGeneral311=True,
         proofLayers="exact expanded local returns; complete finite ordinary DAG; published full original low identities with actual substitutions and old-unit operands")
else:
    emit("FINAL_COMPLETE_NECESSARY_OPEN_ORIGINAL_FACTOR_COVER",
         originalSourceCount=15, equalEdgeIdealGeneratorCount=1,
         allOriginalMultiplicitiesRetained=True,
         supportExponent=SUPPORT_EXPONENT, UFExponent=UF_EXPONENT,
         openProduct=uprofile(OPEN_PRODUCT), ordinaryTargetNode=PHYSICAL_ORDINARY_TARGET,
         ordinaryRawTagNodes=PHYSICAL_ORDINARY_TAGS,
         completeProperQuotientCount=len(ALL_QUOTIENT_RETURNS),
         completeOriginalThickInputs=len(ALL_OPEN_THICK_INPUTS),
         completeDAGMetadataSHA256=metadata_hash.hexdigest(),
         statistics=dict(STAT), noPhysicalPointOrEmptyGraphClaim=True,
         noRetryOfUnreturnedTarget=True)
signal.setitimer(signal.ITIMER_REAL, 0)
