#!/usr/bin/env python3
"""
R150 unit311, whole m=0: NEW entire C85 all-fields FIRST.
Preparation is static text only: no import, AST, pilot or mathematical run.
This is the complete unknown C85 support left by successful 4214/4215.
No previous entry, generic 330-row scan or former target is called.
The necessary C85 input is regenerated only from original minors 0, 1, 8;
the exact standard-Euclid compression is proved in the complete input.
All 15 physical sources, eight actual NUM/DEN rows, 11 by 4 coefficients
and 330 original adjugate returns are formed before the new field goal.
One full QQ factorization retains every factor and original multiplicity.
On each complete non-support field, all 330 original minor images precede
the complete fixed-order scan. The sole target is x**degree(g_phi).
Zero gcd or nonmembership retains that entire original factor thickness.
Every coefficient-field inverse has a QQ[R] Bezout certificate modulo phi.
Expanded eight-source base identities precede finite original-multiplicity
and complete-product ordinary DAGs. No field inverse is a physical unit.
The final eight-to-fifteen, two monic, seven low, actual-coordinate and
u-scale returns are performed exactly once after the new entire goal.
No R+1, Dnum, Norm(Dnum), F, ell or unproved physical head is inverted.
One PID / 120 seconds includes every definition, factor, return and hash;
1 GiB address space and external 135 seconds. Unreturned tails freeze.
Only small bounded profiles/counts/hashes are printed. Full actual
polynomial and DAG operands are retained in RAM and losslessly hashed.

Static textual reuse from successful 15464e274d9ebe7890ced29e22db052c9adf9226:
27-38 clock/import setup; 148-1195 arithmetic, complete original model,
all eight/330 ordinary sources and seven current low differences;
1319-1748 actual original return and lossless archive, with the precise
DAG-tag/field-receipt adaptations listed in the new mathematical input.
The old 1198-1313 generic scan and target and old 1772 alarm-off are omitted.
No former mathematical entry or resource-frozen computation is invoked.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120
import signal
signal.setitimer(signal.ITIMER_REAL, max(0.001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import sys
import json
import hashlib
import itertools


EXPECTED = {
    "invocation": "ISP-8542-20261201-unit311-mzero-C85-all-fields-330-fixed-xpower-FIRST",
    "goal": "WHOLE_UNIT311_MZERO_C85_ALL_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_ALL_EIGHT",
    "inner_seconds": 120,
    "address_space_bytes": 1073741824,
    "outer_seconds": 135,
    "dependency": "python-flint==0.9.0",
    "original_labels": [
        "P0",
        "P1",
        "P2",
        "PB",
        "PC",
        "N0",
        "N1",
        "N2",
        "NB",
        "NC",
        "E0",
        "E1",
        "E2",
        "EB",
        "EC"
    ],
    "contracted_labels": [
        "Q1",
        "Q2",
        "QN",
        "Eplus",
        "GP",
        "HP",
        "GN",
        "HN"
    ],
    "matrix_rows": [
        "Q1",
        "Q2",
        "QN",
        "Eplus",
        "GP",
        "HP",
        "GN",
        "HN",
        "Y_Q1",
        "Y_Q2",
        "Y_QN"
    ],
    "coefficient_order": [
        "1",
        "Y",
        "Y^2",
        "Y^3"
    ],
    "necessary_input_minor_indices": [
        0,
        1,
        8
    ],
    "necessary_input_profile": {
        "Dclear_degree": 95,
        "Dclear_sha256": "ecca3a710308bdb1f2eab20ad48ad4c88736fbc8dfec33cb769b4f3f7500c006",
        "Kpaid_degree": 10,
        "Kpaid_sha256": "4dbaaac5f19bdf58fd6ba50c76a19031dd47a514aef004dccbb5f5bfb70b378e",
        "C85_degree": 85,
        "C85_sha256": "5313c5633cfca19ed2fd985d46da965c93a4849ba4ee5cd0cd92a9c7f155e971"
    },
    "factor_order": "one complete QQ factor(monic=True), returned order, all original multiplicities",
    "minor_order": "lexicographic 4-subsets of rows 0..10; all 330 ordinary adjugate returns",
    "field_gcd_order": "all 330 in the same order, including zero and post-unit original divisions",
    "field_target": "literal x^degree(g_phi), once; degree(1)=0; g_phi=0 has no target",
    "support_zero_rule": "S_R=R^2-4; if phi divides S_R, use S_R^multiplicity and (S_R/phi)^multiplicity; no undefined physical field",
    "pure_R_paid_support": [
        "R-2",
        "R+2"
    ],
    "physical_support": [
        "c",
        "t",
        "t-1",
        "t+1",
        "kappa",
        "nu"
    ],
    "no_inverse": [
        "R+1",
        "F",
        "ell",
        "new physical heads",
        "Dnum",
        "Norm(Dnum)"
    ],
    "final_target": "factor_content*Kpaid*Fopen*product(closed_field_targets_to_original_multiplicities)",
    "output": "stdout <=65536 bytes: compact profiles/counts/SHA; complete exact field and ordinary DAG operands retained in RAM and losslessly stream-hashed; no coefficient payload",
    "no_old_entry": True,
    "no_old_330_generic_scan": True,
    "no_pilot": True
}

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("120s entire C85/all-fields/all330 ordinary FIRST")

OUTPUT_BYTES=0
MAX_STDOUT_BYTES=65536

def emit(stage, **items):
    global OUTPUT_BYTES
    tick()
    items.update(stage=stage, seconds=time.perf_counter()-START)
    payload=json.dumps(items, sort_keys=True, separators=(",", ":"))
    amount=len(payload.encode("utf-8"))+1
    assert OUTPUT_BYTES+amount<=MAX_STDOUT_BYTES
    OUTPUT_BYTES+=amount
    print(payload,flush=True)

input_bytes = sys.stdin.buffer.read(65537)
assert 0 < len(input_bytes) <= 65536
ACTUAL_INPUT = json.loads(input_bytes.decode("utf-8"))
assert ACTUAL_INPUT == EXPECTED
emit("START_FIXED_INPUT_VERIFIED", invocation=EXPECTED["invocation"],
     inputBytes=len(input_bytes), inputSHA256=hashlib.sha256(input_bytes).hexdigest(),
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     originalSources=15, scalarSources=8, matrixRows=11, matrixColumns=4,
     allMinors=330, noMathematicalReplay=True, noPilot=True,
     python=sys.version.split()[0])


from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

CTX = fmpq_mpoly_ctx.get(("R", "x", "Y"), "lex")
RV, XV, YV = CTX.gens()
CZ, CO = CTX.constant(0), CTX.constant(1)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
UR = fmpq_poly([0, 1])
LABELS = EXPECTED["original_labels"]
JLABELS = EXPECTED["contracted_labels"]
STAT = dict(cpExact=0, udiv=0, pxdiv=0, physical=0, lowReturns=0,
            tNormalReturns=0, nuModulusReturns=0, denominatorPayments=0,
            contracted=0, minors=0, adjugateReturns=0, gcdScans=0,
            targetAttempts=0, ordinaryRawReturns=0)

def cp(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def cexact(left, right):
    tick()
    left, right = cp(left), cp(right)
    assert right
    q, r = divmod(left, right)
    assert not r and q*right == left
    STAT["cpExact"] += 1
    return q

def up(value):
    if isinstance(value, fmpq_poly):
        return value
    return fmpq_poly(value if isinstance(value, (tuple, list)) else [value])

def udm(left, right):
    tick()
    left, right = up(left), up(right)
    assert right
    q, r = divmod(left, right)
    assert q*right+r == left
    assert not r or int(r.degree()) < int(right.degree())
    STAT["udiv"] += 1
    return q, r

def uexact(left, right):
    q, r = udm(left, right)
    assert not r
    return q

def ucp(value):
    value = up(value)
    return CTX.from_dict({(i, 0, 0):value[i]
                          for i in range(int(value.degree())+1) if value[i]})

def cpu(value):
    value = cp(value)
    data = value.to_dict()
    assert all(int(e[1]) == int(e[2]) == 0 for e in data)
    a = [fmpq(0)]*(max((int(e[0]) for e in data), default=-1)+1)
    for e, c in data.items():
        a[int(e[0])] += c
    answer = fmpq_poly(a)
    assert ucp(answer) == value
    return answer

def cprofile(value):
    value = cp(value)
    entries = [(list(map(int, e)), str(c))
               for e, c in sorted(value.to_dict().items())]
    raw = json.dumps(entries, separators=(",", ":")).encode()
    return dict(degrees=list(map(int, value.degrees())) if value else [-1]*3,
                totalDegree=int(value.total_degree()) if value else -1,
                terms=len(entries), sha256=hashlib.sha256(raw).hexdigest())

def uprofile(value):
    value = up(value)
    entries = [str(value[i]) for i in range(int(value.degree())+1)]
    return dict(degree=int(value.degree()) if value else -1,
                terms=sum(bool(value[i]) for i in range(len(entries))),
                sha256=hashlib.sha256(json.dumps(
                    entries, separators=(",", ":")).encode()).hexdigest())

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
            g = n.gcd(d)
            n, d = cexact(n, g), cexact(d, g)
        lc = d.coefficient(0)
        self.n, self.d = n/lc, d/lc
    def __bool__(self): return bool(self.n)
    def __neg__(self): return BRat(-self.n, self.d, False)
    def __add__(self, other):
        other = BRat(other)
        if not self: return other
        if not other: return self
        g = self.d.gcd(other.d)
        a, b = cexact(self.d, g), cexact(other.d, g)
        return BRat(self.n*b+other.n*a, a*other.d)
    __radd__ = __add__
    def __sub__(self, other): return self+(-BRat(other))
    def __rsub__(self, other): return BRat(other)+(-self)
    def __mul__(self, other):
        other = BRat(other)
        if not self or not other: return BRat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return BRat(cexact(self.n, g)*cexact(other.n, h),
                    cexact(self.d, h)*cexact(other.d, g), False)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = BRat(other)
        assert other
        return self*BRat(other.d, other.n, False)
    def __rtruediv__(self, other): return BRat(other)/self
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return BRat(self.n**power, self.d**power, False)
    def __eq__(self, other):
        other = BRat(other)
        return self.n*other.d == other.n*self.d

def eqr(a, b): assert BRat(a) == BRat(b)

def rprofile(value):
    value = BRat(value)
    return dict(num=cprofile(value.n), den=cprofile(value.d))

def clcm(values):
    out = CO
    for val in values:
        val = cp(val)
        assert val
        out = cexact(out, out.gcd(val))*val
        out = out/out.coefficient(0)
    return out

CP_SUPPORT = (XV, RV-2, RV+2)
DEN_RETURNS = []
DEN_CACHE = {}

def pay_denominator(value, label):
    value = cp(value)
    key = str(value)
    if key in DEN_CACHE:
        return DEN_CACHE[key]
    cur, exponents, steps = value, [], []
    for base in CP_SUPPORT:
        count = 0
        while cur and int(cur.total_degree()) > 0:
            q, rem = divmod(cur, base)
            if rem:
                break
            assert q*base == cur
            steps.append(dict(before=cur, factor=base, quotient=q))
            cur = q
            count += 1
        exponents.append(count)
    assert cur and int(cur.total_degree()) == 0
    assert cur*CP_SUPPORT[0]**exponents[0]*CP_SUPPORT[1]**exponents[1]*CP_SUPPORT[2]**exponents[2] == value
    rec = dict(label=label, denominator=value, exponents=exponents,
               nonzeroRational=str(cur.coefficient(0)), exactSteps=steps)
    DEN_CACHE[key] = rec
    DEN_RETURNS.append(rec)
    STAT["denominatorPayments"] += 1
    return rec

# Exact QQ(R), then polynomials in x. These are elimination coefficients,
# never physical inverses; every actual denominator is positively cleared.
class RF:
    def __init__(self, n=0, d=None):
        if isinstance(n, RF):
            self.n, self.d = n.n, n.d
            return
        n, d = up(n), UO if d is None else up(d)
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        g = n.gcd(d)
        n, d = uexact(n, g), uexact(d, g)
        lc = d[int(d.degree())]
        self.n, self.d = n/lc, d/lc
    def __bool__(self): return bool(self.n)
    def __neg__(self): return RF(-self.n, self.d)
    def __add__(self, other):
        other = RF(other)
        return RF(self.n*other.d+other.n*self.d, self.d*other.d)
    __radd__ = __add__
    def __sub__(self, other): return self+(-RF(other))
    def __rsub__(self, other): return RF(other)+(-self)
    def __mul__(self, other):
        other = RF(other)
        return RF(self.n*other.n, self.d*other.d)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = RF(other)
        assert other
        return RF(self.n*other.d, self.d*other.n)
    def __eq__(self, other):
        other = RF(other)
        return self.n*other.d == other.n*self.d

def px(values=()):
    out = [RF(v) for v in values]
    while out and not out[-1]:
        out.pop()
    return out

def pxeq(a, b):
    a, b = px(a), px(b)
    return len(a) == len(b) and all(x == y for x, y in zip(a, b))

def pxadd(a, b):
    a, b = px(a), px(b)
    return px([(a[i] if i < len(a) else RF())+
               (b[i] if i < len(b) else RF()) for i in range(max(len(a), len(b)))])

def pxneg(a): return px([-v for v in a])
def pxsub(a, b): return pxadd(a, pxneg(b))
def pxscale(a, q): return px([v*RF(q) for v in a])

def pxmul(a, b):
    a, b = px(a), px(b)
    if not a or not b: return []
    out = [RF() for _ in range(len(a)+len(b)-1)]
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i+j] = out[i+j]+ai*bj
    return px(out)

def pxdm(a, b):
    tick()
    a, b = px(a), px(b)
    assert b
    original = list(a)
    q = [RF() for _ in range(max(0, len(a)-len(b)+1))]
    while a and len(a) >= len(b):
        shift, scalar = len(a)-len(b), a[-1]/b[-1]
        q[shift] = q[shift]+scalar
        for j, bj in enumerate(b):
            a[shift+j] = a[shift+j]-scalar*bj
        a = px(a)
    q = px(q)
    assert pxeq(pxadd(pxmul(q, b), a), original)
    assert not a or len(a) < len(b)
    STAT["pxdiv"] += 1
    return q, a

def pxxgcd(a, b):
    a, b = px(a), px(b)
    aa, bb = list(a), list(b)
    s0, s1, t0, t1 = px([1]), [], [], px([1])
    divisions = []
    while b:
        q, rem = pxdm(a, b)
        divisions.append(dict(dividend=a, divisor=b, quotient=q, remainder=rem))
        a, b = b, rem
        s0, s1 = s1, pxsub(s0, pxmul(q, s1))
        t0, t1 = t1, pxsub(t0, pxmul(q, t1))
    if a:
        inv = RF(1)/a[-1]
        a, s0, t0 = pxscale(a, inv), pxscale(s0, inv), pxscale(t0, inv)
    assert pxeq(pxadd(pxmul(s0, aa), pxmul(t0, bb)), a)
    return a, s0, t0, divisions

def cp_to_px(value):
    data, groups = cp(value).to_dict(), {}
    assert all(int(e[2]) == 0 for e in data)
    for e, coefficient in data.items():
        i, j = int(e[0]), int(e[1])
        groups.setdefault(j, {})[i] = coefficient
    out = []
    for j in range(max(groups, default=-1)+1):
        a = [fmpq(0)]*(max(groups.get(j, {}), default=-1)+1)
        for i, c in groups.get(j, {}).items(): a[i] = c
        out.append(RF(fmpq_poly(a)))
    return px(out)

def px_to_cp_with_den(value, denominator):
    data = {}
    for j, a in enumerate(px(value)):
        coeff = a.n*uexact(denominator, a.d)
        for i in range(int(coeff.degree())+1):
            if coeff[i]: data[(i, j, 0)] = coeff[i]
    return CTX.from_dict(data)

def px_profile(value):
    value = px(value)
    raw = [[[str(v.n[i]) for i in range(int(v.n.degree())+1)],
            [str(v.d[i]) for i in range(int(v.d.degree())+1)]] for v in value]
    return dict(degree=len(value)-1, nonzeroCoefficients=sum(bool(v) for v in value),
                maxNumeratorDegree=max((int(v.n.degree()) for v in value),default=-1),
                maxDenominatorDegree=max((int(v.d.degree()) for v in value),default=-1),
                sha256=hashlib.sha256(json.dumps(raw,separators=(",",":")).encode()).hexdigest())



# Full finite expression circuits. Every leaf retains its actual polynomial.
EXPR, EXPR_INDEX, POLY_VALUES, POLY_INDEX, RULES = [], {}, [], {}, []
INVERSE_OPERANDS, EXPANSION_MAPS = [], []

def enode(record):
    key = tuple(record)
    if key not in EXPR_INDEX:
        EXPR_INDEX[key] = len(EXPR)
        EXPR.append(key)
    return EXPR_INDEX[key]

class E:
    def __init__(self, value=0, node=None):
        if node is not None:
            self.node = node
        elif isinstance(value, E):
            self.node = value.node
        else:
            self.node = enode(("rational", str(fmpq(value))))
    def __add__(self, other):
        other = E(other)
        if self.node == EZ.node: return other
        if other.node == EZ.node: return self
        return E(node=enode(("add", self.node, other.node)))
    __radd__ = __add__
    def __neg__(self):
        if self.node == EZ.node: return self
        return E(node=enode(("neg", self.node)))
    def __sub__(self, other): return self+(-E(other))
    def __rsub__(self, other): return E(other)+(-self)
    def __mul__(self, other):
        other = E(other)
        if self.node == EZ.node or other.node == EZ.node: return EZ
        if self.node == EO.node: return other
        if other.node == EO.node: return self
        return E(node=enode(("mul", self.node, other.node)))
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = E(other)
        rec = EXPR[other.node]
        if rec[0] == "rational":
            assert fmpq(rec[1])
            return self*E(1/fmpq(rec[1]))
        return self*einv(other, "literal_actual_denominator")
    def __rtruediv__(self, other): return E(other)/self
    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        if exponent == 0: return EO
        if exponent == 1: return self
        return E(node=enode(("pow", self.node, exponent)))

EZ, EO = E(0), E(1)

def esymbol(name): return E(node=enode(("symbol", name)))

def epoly(value):
    value = cp(value)
    key = str(value)
    if key not in POLY_INDEX:
        POLY_INDEX[key] = len(POLY_VALUES)
        POLY_VALUES.append(value)
    return E(node=enode(("polynomial", POLY_INDEX[key])))

def einv(value, provenance):
    value = E(value)
    assert value.node != EZ.node
    result = E(node=enode(("inverse", value.node)))
    INVERSE_OPERANDS.append(dict(inverse=result.node, actualOperand=value.node,
                                 provenance=provenance,
                                 ordinaryUse="positive literal denominator clearing"))
    return result

def erat(value, label="actual_R_x_Y_coefficient"):
    value = BRat(value)
    pay_denominator(value.d, label)
    return epoly(value.n)/epoly(value.d)

def echildren(node):
    rec = EXPR[node]
    if rec[0] in ("add", "mul"): return [rec[1], rec[2]]
    if rec[0] in ("neg", "inverse", "pow"): return [rec[1]]
    return []

def evaluate_stack(root, cache, one):
    stack = [(root, False)]
    while stack:
        node, ready = stack.pop()
        if node in cache: continue
        if not ready:
            stack.append((node, True))
            for child in reversed(echildren(node)):
                if child not in cache: stack.append((child, False))
        else:
            cache[node] = one(node, cache)
    return cache[root]

def esum(values):
    out = EZ
    for value in values: out = out+value
    return out

R = BRat(RV)
xx, yy = BRat(XV), BRat(YV)
ee, dd = R+2, R-2
fr = ((1-4*xx)*yy+2-2*xx*(7*R+15))/18
fflat = xx*(R-BRat(fmpq(1,2)))-(R+1+xx)*yy/(2*ee)
dstar = fflat-fr
dnum = (ee*(xx*(32*R+21)-2)-(10*R+11+xx*(1-4*R))*yy).n
eqr(18*ee*dstar, BRat(dnum))
WW = (5-2*xx)*yy+1-xx*(16*R+33)
lr = dd*WW/(9*xx)
jr = ((xx+2)*yy+4-xx*(R+6))/(9*xx*ee)
eqr(fr, xx*lr/dd-yy/2+xx*ee)
eqr(jr, 3+(yy+4*fr/xx)/ee)

TS, NS, KS = esymbol("t"), esymbol("nu"), esymbol("kappa")
TI, SI, HI, KI = (einv(TS, "old t"), einv(TS-1, "old t-1"),
                  einv(TS+1, "old t+1"), einv(KS, "old kappa"))
QT = TS**2-epoly(RV)*TS+1
QN_MODEL = NS**2-TS*erat(dstar, "Dstar")*KI

# Laurent kappa / polynomial nu / t degree <=1, over the true BRat base.
# Only t^2-Rt+1 is used in these products. Nu is not reduced prematurely.
def lp(value=None):
    out = {}
    for key, coefficient in (value or {}).items():
        key = tuple(map(int, key))
        coefficient = BRat(coefficient)
        if coefficient:
            out[key] = out.get(key, BRat())+coefficient
    return {key:v for key,v in out.items() if v}

def lpadd(a, b):
    out = dict(a)
    for key, c in b.items(): out[key] = out.get(key, BRat())+c
    return lp(out)

def lpneg(a): return lp({key:-c for key,c in a.items()})
def lpsub(a,b): return lpadd(a,lpneg(b))
def lpscale(a,c): return lp({key:v*BRat(c) for key,v in a.items()})

def lpmul(a,b):
    out, qt = {}, {}
    for (ka,ta,na), va in a.items():
        for (kb,tb,nb), vb in b.items():
            k,t,n,c = ka+kb,ta+tb,na+nb,va*vb
            assert t <= 2
            if t == 2:
                out[(k,1,n)] = out.get((k,1,n),BRat())+R*c
                out[(k,0,n)] = out.get((k,0,n),BRat())-c
                qt[(k,0,n)] = qt.get((k,0,n),BRat())+c
            else:
                out[(k,t,n)] = out.get((k,t,n),BRat())+c
    return lp(out), lp(qt)

def lpeq(a,b): return not lpsub(a,b)

def lpexpr(a):
    return esum(erat(c, "actual_t_normal_coefficient")*
                ((KS**k) if k >= 0 else (KI**(-k)))*
                (TS**t)*(NS**n)
                for (k,t,n),c in sorted(a.items()))

def lpprofile(a):
    return [dict(kappaPower=k,tPower=t,nuPower=n,**rprofile(c))
            for (k,t,n),c in sorted(a.items())]

NORMAL_RETURNS = []

class X:
    def __init__(self,value=0, actual=None, normal=None, qt=None):
        if isinstance(value,X) and actual is None:
            self.actual,self.normal,self.qt=value.actual,value.normal,value.qt
            return
        if actual is None:
            value=BRat(value)
            self.actual=erat(value)
            self.normal=lp({(0,0,0):value})
            self.qt=EZ
        else:
            self.actual=E(actual)
            self.normal=lp(normal)
            self.qt=E(qt)
    def __add__(self,other):
        other=X(other)
        return X(actual=self.actual+other.actual,
                 normal=lpadd(self.normal,other.normal),qt=self.qt+other.qt)
    __radd__=__add__
    def __neg__(self):
        return X(actual=-self.actual,normal=lpneg(self.normal),qt=-self.qt)
    def __sub__(self,other): return self+(-X(other))
    def __rsub__(self,other): return X(other)+(-self)
    def __mul__(self,other):
        other=X(other)
        val, local_qt=lpmul(self.normal,other.normal)
        tag=self.qt*other.actual+lpexpr(self.normal)*other.qt+lpexpr(local_qt)
        out=X(actual=self.actual*other.actual,normal=val,qt=tag)
        NORMAL_RETURNS.append(dict(kind="t_monic_product",
            left=self.actual.node,right=other.actual.node,
            leftNormal=self.normal,rightNormal=other.normal,
            localQuotient=local_qt,normal=val,actualQtTag=tag.node,
            identityLeft=out.actual.node,
            identityRight=(lpexpr(val)+tag*QT).node))
        STAT["tNormalReturns"]+=1
        return out
    __rmul__=__mul__
    def __truediv__(self,other):
        other=BRat(other)
        assert other.d == CO and int(other.n.total_degree()) == 0 and other
        return self*X(BRat(1)/other)
    def __pow__(self,exponent):
        assert isinstance(exponent,int) and exponent>=0
        out,base=X(1),self
        while exponent:
            if exponent&1: out=out*base
            exponent//=2
            if exponent: base=base*base
        return out

TX=X(actual=TS,normal={(0,1,0):1},qt=EZ)
NX=X(actual=NS,normal={(0,0,1):1},qt=EZ)
KX=X(actual=KS,normal={(1,0,0):1},qt=EZ)
KIX=X(actual=KI,normal={(-1,0,0):1},qt=EZ)
TIX=X(actual=TI,normal={(0,0,0):R,(0,1,0):-1},qt=TI)
SIX=X(actual=SI,normal={(0,0,0):(1-R)/dd,(0,1,0):BRat(1)/dd},
      qt=-erat(BRat(1)/dd)*SI)
HIX=X(actual=HI,normal={(0,0,0):(R+1)/ee,(0,1,0):-BRat(1)/ee},
      qt=erat(BRat(1)/ee)*HI)
RULES.append(dict(kind="three_literal_old_inverse_t_returns",
    tInverse=TI.node,tNormal=TIX.normal,tQtTag=TIX.qt.node,
    sInverse=SI.node,sNormal=SIX.normal,sQtTag=SIX.qt.node,
    hInverse=HI.node,hNormal=HIX.normal,hQtTag=HIX.qt.node,
    modulus=QT.node,
    exactPolynomialIdentities=[
        "(t-1)*(t+1-R)=(t^2-R*t+1)+(R-2)",
        "(t+1)*(R+1-t)=(R+2)-(t^2-R*t+1)",
        "t*(R-t)=1-(t^2-R*t+1)"]))
QNU=lp({(0,0,2):1,(-1,1,0):-dstar})

def nu_division(value,label):
    original,work,quotient=lp(value),lp(value),{}
    while work and max(key[2] for key in work)>=2:
        degree=max(key[2] for key in work)
        top=lp({(k,t,n-2):c for (k,t,n),c in work.items() if n==degree})
        quotient=lpadd(quotient,top)
        product,_=lpmul(top,QNU)
        work=lpsub(work,product)
    product,local_qt=lpmul(quotient,QNU)
    assert lpeq(lpadd(product,work),original)
    assert all(n<2 for k,t,n in work)
    rec=dict(label=label,original=original,quotient=quotient,remainder=work,
             productTQuotient=local_qt,
             ordinaryIdentity="original=quotient*qnu+remainder-productTQuotient*qt")
    STAT["nuModulusReturns"]+=1
    return quotient,work,local_qt,rec

def fifteen(P):
    zero=P["u"]*0
    one=zero+1
    a,b,c,kap=one-P["b"]-P["c"],P["b"],P["c"],P["kappa"]
    p,q,s,hg,jg=P["p"],P["q"],P["s"],P["hG"],P["jG"]
    u,v,w,r,ell=P["u"],P["v"],P["w"],P["r"],P["ell"]
    t0=[zero,zero,p,u,v]
    t1=[zero,-2*p,q,w,r]
    t2=[p,q,s,hg,jg]
    tb=[u,w,hg,zero,ell]
    tc=[v,r,jg,ell,zero]
    onev=[one,zero,zero,one,one]
    def add(U,V): return [U[i]+V[i] for i in range(5)]
    def scale(U,z): return [z*U[i] for i in range(5)]
    def sumv(vectors):
        out=[zero for _ in range(5)]
        for vec in vectors: out=add(out,vec)
        return out
    def mul(U,V):
        return [U[0]*V[0],U[0]*V[1]+U[1]*V[0],
                U[0]*V[2]+U[1]*V[1]+U[2]*V[0],U[3]*V[3],U[4]*V[4]]
    def power(U,e):
        out=list(onev)
        for _ in range(e):out=mul(out,U)
        return out
    def tr(U):return a*U[0]+kap*U[2]+b*U[3]+c*U[4]
    def oper(U):
        return sumv([scale(t0,a*U[0]+kap*U[2]),scale(t1,kap*U[1]),
                     scale(t2,kap*U[0]),scale(tb,b*U[3]),scale(tc,c*U[4])])
    dv=oper(onev)
    ff=tr(dv)/2
    def pf(U):
        mu=tr(U)
        return tr(power(U,3))/2-3*mu*tr(power(U,2))/2+mu**3
    def nf(U):
        mu=tr(U)
        return (tr(mul(add(dv,scale(onev,-ff)),mul(U,U)))/2
                -mu*tr(mul(dv,U))+ff*mu**2+tr(mul(U,oper(U)))/4)
    def polar(U,V):return nf(add(U,V))-nf(U)-nf(V)
    mu0,mu1,mu2=tr(t0),tr(t1),tr(t2)
    a00,a01=tr(mul(t0,t0)),tr(mul(t0,t1))
    a02,a11=tr(mul(t0,t2)),tr(mul(t1,t1))
    p1=(3*tr(mul(mul(t0,t0),t1))/2
        -3*(mu1*a00+2*mu0*a01)/2+3*mu0**2*mu1)
    p2=(3*(tr(mul(mul(t0,t0),t2))+tr(mul(t0,mul(t1,t1))))/2
        -3*(mu2*a00+2*mu1*a01+mu0*(2*a02+a11))/2
        +3*mu0**2*mu2+3*mu0*mu1**2)
    ev=sumv([scale(mul(t0,t0),a),scale(mul(t0,t2),2*kap),
             scale(mul(t1,t1),kap),scale(mul(tb,tb),b),scale(mul(tc,tc),c),
             scale(oper(dv),-2),scale(mul(dv,dv),-2),scale(dv,4*ff)])
    rows=[pf(t0),p1,p2,pf(tb),pf(tc),nf(t0),polar(t0,t1),
          polar(t0,t2)+nf(t1),nf(tb),nf(tc),*ev]
    assert len(rows)==15
    return dict(rows=rows,T0=t0,T1=t1,T2=t2,TB=tb,TC=tc,
                trace=[a,kap,b,c],D1=dv,F=ff)

# Full true star model, retaining formal kappa and the entire t,nu algebra.
SX,HX=TX-1,TX+1
CX=X(xx)*TIX*SIX
BX=-X(xx)*TX**2*SIX
AX=1-BX-CX
BVAL=(1+X(yy)*HIX)/2
CVAL=TX*(1+TX*X(yy)*HIX)/2
FVAL=TX*X(fr)*HIX
ELL=TX*X(lr)*HIX
OMEGA=1+HX*X(jr)*TIX
RHO=1+HX*X(jr)
Z=X(xx)*HX
V=X(xx)*TX/2
Q0=1-BX*OMEGA-CX*RHO
HB=BVAL-AX-CX*ELL
HC=CVAL-AX*TX-BX*ELL
M=BX*BVAL+CX*CVAL
M2=2*FVAL-M
SA=M2-AX*Z-BX*HB-CX*HC
PARAM=dict(p=Z*KIX,q=Q0*NX*KIX,s=SA*KIX**2,
           hG=HB*KIX,jG=HC*KIX,w=OMEGA*NX,r=RHO*NX,
           ell=ELL,u=X(1),v=TX,b=BX,c=CX,kappa=KX)
PHYSICAL=fifteen(PARAM)
RAW=PHYSICAL["rows"]
assert lpeq(PHYSICAL["F"].normal,FVAL.normal)
assert lpeq(PHYSICAL["D1"][0].normal,{})
STAT["physical"]=15

RAW_RETURNS=[]
RAW_NORMAL=[]
WEIGHTS=[0,0,1,0,0,0,0,1,0,0,0,0,1,0,0]
for i,row in enumerate(RAW):
    weighted=(KX**WEIGHTS[i])*row
    qnu,rem,prodqt,rec=nu_division(weighted.normal,LABELS[i])
    den=clcm([v.d for v in rem.values()])
    payment=pay_denominator(den,"actual_raw_normal_"+LABELS[i])
    nums={key:cexact(den,v.d)*v.n for key,v in rem.items()}
    assert all(BRat(nums[key],den)==val for key,val in rem.items())
    qt_tag=weighted.qt-lpexpr(prodqt)
    rec.update(source=weighted.actual.node,weight=WEIGHTS[i],
               actualQtTag=qt_tag.node,actualQnuTag=lpexpr(qnu).node,
               actualNormalDenominator=den,actualNormalNumerators=nums,
               denominatorPayment=payment,
               exactIdentityRight=(lpexpr(rem)+qt_tag*QT+lpexpr(qnu)*QN_MODEL).node)
    RAW_RETURNS.append(rec)
    RAW_NORMAL.append(rem)
for i in (0,1,2,5,6,10,11):
    assert not RAW_NORMAL[i]
P2Q=RAW[2]-(Z*X(fmpq(3,2)))*X(actual=QN_MODEL,normal=QNU,qt=EZ)
assert not P2Q.normal
RULES.append(dict(kind="actual_P2_to_nu_monic",
    originalP2=RAW[2].actual.node,z=Z.actual.node,
    qnu=QN_MODEL.node,tCofactor=P2Q.qt.node,qt=QT.node,
    identity="P2=(3*z/2)*qnu+actualQtCofactor*qt"))
emit("ALL_FIFTEEN_TRUE_VALUES_AND_TWO_MONIC_RETURNS",
     sources=[dict(index=i,label=LABELS[i],weight=WEIGHTS[i],
                   actualNormalDenominator=cprofile(r["actualNormalDenominator"]),
                   numeratorCoordinates=[dict(kappaPower=k,tPower=t,nuPower=n,
                                              **cprofile(v))
                     for (k,t,n),v in sorted(r["actualNormalNumerators"].items())])
              for i,r in enumerate(RAW_RETURNS)],
     sevenZeroLabels=[LABELS[i] for i in (0,1,2,5,6,10,11)],
     statistics=dict(STAT))


# Eight actual original linear combinations. Their scalar values are derived
# from the physical fifteen, not supplied as unrelated simplified equations.
BRIDGE=[[X(0) for _ in range(15)] for _ in range(8)]
def put(row,index,value): BRIDGE[row][index]=BRIDGE[row][index]+value
epb,epc=X(1),TIX**2
put(0,13,-2*HX*SIX); put(0,14,2*HX*SIX*TIX**2)
put(1,12,KX*TIX); put(1,13,BX*TIX**2); put(1,14,CX)
put(2,7,HX*KX*TIX**2)
put(2,6,-KX*NX*TIX*(HX*OMEGA*TIX-1))
put(2,13,X(xx**2*ee/4)); put(2,14,X(xx**2*ee/4)*TIX**2)
put(3,13,epb); put(3,14,epc)
put(4,3,X(8)); put(4,4,8*TIX**3)
put(4,13,X(-3*(2-yy))); put(4,14,X(-3*(2-yy))*TIX**2)
put(5,3,-8*HX*SIX); put(5,4,8*HX*SIX*TIX**3)
put(5,13,X(3*yy)); put(5,14,X(3*yy)*TIX**2)
put(6,8,X(1)); put(6,9,TIX**3)
put(6,13,X(fr/4)); put(6,14,X(fr/4)*TIX**2)
put(7,8,-HX*SIX); put(7,9,HX*SIX*TIX**3)
put(7,13,X(-(2*xx*ee-fr-yy)/4))
put(7,14,X(-(2*xx*ee-fr-yy)/4)*TIX**2)

Aplus=(-1-2*fr-xx*(3*R+4+yy)+2*xx*lr
       +(4*fr*yy-R*yy**2/2-xx*lr**2-xx*lr*yy)/ee)
Bplus=2*ee*jr**2-R
Q1=(-yy**2-2*R*fr+(xx-R-1)*yy+xx*ee*(2*R+1)
    +2*xx*lr*(2*R+2+yy-lr)/dd)
A2=(xx**2*(5*ee-yy)+2*xx**2*R*lr/dd-xx**2*R*lr**2/(dd*ee)
    -xx*yy**2/2-2*xx*fr+(8*fr**2+4*xx*fr*yy-xx**2*lr*yy)/ee)
B2=-4-xx*(3*R+2)-4*xx*ee*jr
Q2=A2+dstar*B2
Hs=-1-2*xx*(R+1)+yy/2+xx*lr
Hd=yy/2+xx*R*lr/dd
AN=(-3*xx**2*ee*fr-3*xx**3*ee**2/2
    +xx*(yy*Hs+(yy+2)*Hd)/4-xx*fr*(Hd-Hs)/2
    +xx**2*((3*R+4)*Hd-3*ee*Hs)/4-xx**2*lr*Hs/(2*dd))
BN=(-xx*ee*(xx+1)*jr/2+fr*(1+xx*(R-1)/2)
    +xx*yy/4+xx*(5*R+12)/4-xx**2/2-xx**2*ee*R/4)
QN=AN+xx**2*ee*Aplus/4+dstar*BN
EXPECTED_FIRST_FOUR=[Q1,Q2,QN,Aplus+dstar*Bplus]
NUM,DEN,SCALARS,EIGHT_RETURNS=[],[],[],[]
for i in range(8):
    combo=X(0)
    for j in range(15): combo=combo+BRIDGE[i][j]*RAW[j]
    qnu,rem,localqt,modrec=nu_division(combo.normal,"contracted_"+JLABELS[i])
    assert all(key==(0,0,0) for key in rem)
    value=rem.get((0,0,0),BRat())
    if i<4: eqr(value,EXPECTED_FIRST_FOUR[i])
    pay_denominator(value.d,"eight_actual_den_"+JLABELS[i])
    assert not value.n or int(value.n.degrees()[2]) <= (2 if i<3 else 3)
    NUM.append(value.n); DEN.append(value.d); SCALARS.append(value)
    qt_tag=combo.qt-lpexpr(localqt)
    rec=dict(label=JLABELS[i],actualCombination=combo.actual.node,
             actualFifteenCoefficients=[v.actual.node for v in BRIDGE[i]],
             actualNumerator=value.n,actualDenominator=value.d,
             qtTag=qt_tag.node,qnuTag=lpexpr(qnu).node,
             fullModulus=modrec,
             identityLeft=combo.actual.node,
             identityRight=(erat(value)+qt_tag*QT+lpexpr(qnu)*QN_MODEL).node)
    EIGHT_RETURNS.append(rec)
    RULES.append(dict(kind="expanded_actual_eight_scalar_bridge",**rec))
    STAT["contracted"]+=1
emit("ALL_EIGHT_ACTUAL_DENOMINATORS_AND_TRUE_CUBIC_BOUNDS",
     rows=[dict(index=i,label=JLABELS[i],numerator=cprofile(NUM[i]),
                denominator=cprofile(DEN[i])) for i in range(8)],
     actualRawCount=15,statistics=dict(STAT))

ROW_POLYS=list(NUM)+[YV*NUM[i] for i in range(3)]
ROW_MAP=[(i,CO) for i in range(8)]+[(i,YV) for i in range(3)]
def ycoeffs(value):
    data,cols=cp(value).to_dict(),[{} for _ in range(4)]
    for ex,c in data.items():
        i,j,k=map(int,ex)
        assert 0<=k<=3
        cols[k][(i,j,0)]=c
    out=[CTX.from_dict(q) for q in cols]
    assert sum((out[k]*YV**k for k in range(4)),CZ)==value
    return out
MATRIX=[ycoeffs(row) for row in ROW_POLYS]
assert len(MATRIX)==11
TRIPLES={}
def det3(rows,cols):
    key=(tuple(rows),tuple(cols))
    if key not in TRIPLES:
        a,b,c=[[MATRIX[i][j] for j in cols] for i in rows]
        TRIPLES[key]=(a[0]*(b[1]*c[2]-b[2]*c[1])
                      -a[1]*(b[0]*c[2]-b[2]*c[0])
                      +a[2]*(b[0]*c[1]-b[1]*c[0]))
    return TRIPLES[key]

MINORS,MINOR_RETURNS=[],[]
SUBSETS=list(itertools.combinations(range(11),4))
assert len(SUBSETS)==330
for number,rows in enumerate(SUBSETS):
    tick()
    cofactors=[]
    for i in range(4):
        sub=rows[:i]+rows[i+1:]
        cofactors.append((-1 if i%2 else 1)*det3(sub,(1,2,3)))
    determinant=sum((cofactors[i]*MATRIX[rows[i]][0] for i in range(4)),CZ)
    assert all(int(ex[2])==0 for ex in determinant.to_dict())
    for col in range(4):
        actual=sum((cofactors[i]*MATRIX[rows[i]][col] for i in range(4)),CZ)
        assert actual==(determinant if col==0 else CZ)
    tags=[CZ for _ in range(8)]
    for i,row_index in enumerate(rows):
        index,multiple=ROW_MAP[row_index]
        tags[index]+=cofactors[i]*multiple
    assert sum((tags[i]*NUM[i] for i in range(8)),CZ)==determinant
    MINORS.append(determinant)
    MINOR_RETURNS.append(dict(index=number,rows=list(rows),
         matrix=[MATRIX[i] for i in rows],adjugateFirstRow=cofactors,
         determinant=determinant,eightTags=tags,
         coefficientOrder=["1","Y","Y^2","Y^3"],
         identity="determinant=sum(eightTags_i*NUM_i)"))
    STAT["minors"]+=1
    STAT["adjugateReturns"]+=1
assert len(MINOR_RETURNS)==330
emit("ALL_330_MINORS_AND_COMPLETE_ORIGINAL_EIGHT_ADJUGATE_RETURNS",
     count=330,allFormedBeforeEuclid=True,
     nonzeroCount=sum(bool(v) for v in MINORS),
     completeProfileSHA256=hashlib.sha256(json.dumps(
         [dict(index=i,rows=list(SUBSETS[i]),**cprofile(v)) for i,v in enumerate(MINORS)],
         sort_keys=True,separators=(",",":")).encode()).hexdigest(),
     statistics=dict(STAT))


# Universal finite coordinate differences, with actual numerator/denominator
# operands. No inverse witness is fabricated: all inverses are subsequently
# removed by positive ordinary denominator multiplication.
SUBSTITUTION_RETURNS=[]
def substitute_nodes(roots,replacements,polynomial_images=None,label="literal_map"):
    cache={}
    def one(node,done):
        if node in replacements: return E(replacements[node])
        rec=EXPR[node]
        kind=rec[0]
        if kind=="rational":return E(node=node)
        if kind=="symbol":return E(node=node)
        if kind=="polynomial":
            if polynomial_images is None:return E(node=node)
            total=EZ
            for powers,coefficient in POLY_VALUES[rec[1]].to_dict().items():
                term=E(coefficient)
                for j,power in enumerate(powers):
                    term=term*(polynomial_images[j]**int(power))
                total=total+term
            return total
        a=done[rec[1]]
        if kind=="add":return a+done[rec[2]]
        if kind=="mul":return a*done[rec[2]]
        if kind=="neg":return -a
        if kind=="pow":return a**rec[2]
        if kind=="inverse":return einv(a,"literal image of actual inverse "+str(node))
        raise AssertionError(kind)
    values=[evaluate_stack(E(root).node,cache,one) for root in roots]
    SUBSTITUTION_RETURNS.append(dict(label=label,roots=[E(r).node for r in roots],
        replacements={str(k):E(v).node for k,v in replacements.items()},
        polynomialImages=None if polynomial_images is None else [p.node for p in polynomial_images],
        actualImages={str(k):v.node for k,v in cache.items()},
        inverseImages=[dict(parent=k,parentOperand=EXPR[k][1],actualOperand=EXPR[v.node][1],
                            actualImage=v.node)
                       for k,v in cache.items() if EXPR[k][0]=="inverse"]))
    return values

DIFFERENCE_RETURNS=[]
def finite_difference(roots,variable,replacement,label):
    variable,replacement=E(variable),E(replacement)
    cache={}
    records=[]
    def one(node,done):
        if node==variable.node:return (replacement,EO)
        rec,kind=EXPR[node],EXPR[node][0]
        if kind in ("symbol","rational","polynomial"):
            return (E(node=node),EZ)
        na,qa=done[rec[1]]
        if kind=="add":
            nb,qb=done[rec[2]]
            result=(na+nb,qa+qb)
        elif kind=="neg":result=(-na,-qa)
        elif kind=="mul":
            nb,qb=done[rec[2]]
            result=(na*nb,qa*E(node=rec[2])+na*qb)
        elif kind=="pow":
            degree=rec[2]
            geometric=esum(E(node=rec[1])**(degree-1-j)*na**j
                           for j in range(degree))
            result=(na**degree,qa*geometric)
        elif kind=="inverse":
            if qa.node==EZ.node:
                result=(E(node=node),EZ)
            else:
                newinverse=einv(na,"finite actual inverse image")
                result=(newinverse,-qa*E(node=node)*newinverse)
                records.append(dict(kind="ordinary_inverse_difference",
                    oldOperand=rec[1],newOperand=na.node,
                    operandQuotient=qa.node,oldInverse=node,newInverse=newinverse.node,
                    variable=variable.node,replacement=replacement.node,
                    quotient=result[1].node,
                    crossMultipliedIdentity="a*b*(1/a-1/b)=b-a"))
        else:raise AssertionError(kind)
        records.append(dict(node=node,new=result[0].node,quotient=result[1].node))
        return result
    output=[evaluate_stack(E(root).node,cache,one) for root in roots]
    DIFFERENCE_RETURNS.append(dict(label=label,variable=variable.node,
       replacement=replacement.node,roots=[E(v).node for v in roots],
       new=[v[0].node for v in output],quotients=[v[1].node for v in output],
       completeRules=records,
       identity="old-new=(variable-replacement)*actualFiniteQuotient"))
    return output

LOW_NAMES=("m","b","c","t","B","C","F","nu","w","r","ell","kappa")
LOW={name:esymbol("low_"+name) for name in LOW_NAMES}
mo,bo,co,to,Bo,Co,Fo,no,wo,ro,lo,ko=[LOW[name] for name in LOW_NAMES]
so,ho=to-1,to+1
ao=1-bo-co
zo=mo-bo-co*to
Mo=bo*Bo+co*Co
M2o=2*Fo-ao*mo-Mo
HBo=Bo-ao-co*lo
HCo=Co-ao*to-bo*lo
LOW_PARAM=dict(p=zo/ko,q=(no-bo*wo-co*ro)/ko,
       s=(M2o-ao*zo-bo*HBo-co*HCo)/(ko**2),
       hG=HBo/ko,jG=HCo/ko,w=wo,r=ro,ell=lo,
       u=EO,v=to,b=bo,c=co,kappa=ko)
LOW_PHYSICAL=fifteen(LOW_PARAM)
LOW_RAW_INITIAL=list(LOW_PHYSICAL["rows"])
LOW_RAW=list(LOW_RAW_INITIAL)
LOW_PARAM_CURRENT=dict(LOW_PARAM)
LOW_TAGS=[[EO if i==j else EZ for j in range(16)] for i in range(15)]
LOW_STAGE_RECORDS=[]

# Exact rational verification of the seven small low-source identities.
# This is not an auxiliary mathematical goal: it is part of this input's
# source/trace restoration and is charged to the same absolute 120s budget.
AUXCTX=fmpq_mpoly_ctx.get(LOW_NAMES,"lex")
AZ,AO=AUXCTX.constant(0),AUXCTX.constant(1)
AUXGEN=dict(zip(LOW_NAMES,AUXCTX.gens()))
AUX_SYMBOLS={LOW[name].node:AUXGEN[name] for name in LOW_NAMES}
AUX_VALUES=[]
def ac(value):
    return value if hasattr(value,"to_dict") else AUXCTX.constant(value)
class AR:
    def __init__(self,n=0,d=None):
        if isinstance(n,AR):
            self.n,self.d=n.n,n.d;return
        n,d=ac(n),AO if d is None else ac(d)
        assert d
        if not n:self.n,self.d=AZ,AO;return
        g=n.gcd(d)
        qn,rn=divmod(n,g);qd,rd=divmod(d,g)
        assert not rn and not rd and qn*g==n and qd*g==d
        scalar=qd.coefficient(0)
        self.n,self.d=qn/scalar,qd/scalar
    def __add__(self,b):
        b=AR(b);return AR(self.n*b.d+b.n*self.d,self.d*b.d)
    __radd__=__add__
    def __neg__(self):return AR(-self.n,self.d)
    def __sub__(self,b):return self+(-AR(b))
    def __mul__(self,b):
        b=AR(b);return AR(self.n*b.n,self.d*b.d)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=AR(b);assert b.n;return AR(self.n*b.d,self.d*b.n)
    def __pow__(self,k):return AR(self.n**k,self.d**k)

def aux_eval(root):
    cache={}
    def one(node,done):
        rec=EXPR[node];kind=rec[0]
        if kind=="rational":return AR(fmpq(rec[1]))
        if kind=="symbol":
            assert node in AUX_SYMBOLS
            return AR(AUX_SYMBOLS[node])
        if kind=="polynomial":raise AssertionError("unpulled base polynomial in low proof")
        a=done[rec[1]]
        if kind=="add":return a+done[rec[2]]
        if kind=="mul":return a*done[rec[2]]
        if kind=="neg":return -a
        if kind=="pow":return a**rec[2]
        if kind=="inverse":return AR(1)/a
        raise AssertionError(kind)
    return evaluate_stack(E(root).node,cache,one)

def verify_low(left,right,label):
    tick()
    a,b=aux_eval(left),aux_eval(right)
    assert a.n*b.d==b.n*a.d
    AUX_VALUES.append(dict(label=label,left=E(left).node,right=E(right).node,
                           leftNumerator=a.n,leftDenominator=a.d,
                           rightNumerator=b.n,rightDenominator=b.d,
                           crossDifference=AZ))
    return len(AUX_VALUES)-1

verify_low(LOW_PHYSICAL["F"],Fo,"general_current_F_is_actual_trace")
verify_low(LOW_PHYSICAL["D1"][0],mo,"general_current_m_is_actual_D1_constant")

Rlow=to+1/to
xlow=co*to*so
Ylow=ho*(2*Bo-1)
elow=ho**2/to
flow=((1-4*xlow)*Ylow+2-2*xlow*(7*Rlow+15))/18
Fstar_low=to*flow/ho
bstar_low=-co*to**3
Cstar_low=to**2*Bo-to*so/2
zstar_low=co*to*so*ho
Vstar_low=co*to**2*so/2
ellstar_low=so*(Fo-zstar_low+to*Bo-to/2)/(co*to**2)
omega_low=1+(ho/to)*(3+(Ylow+4*(Fo*ho/to)/xlow)/elow)
# These replacements use the current, not pre-restoration, F.
LOW_STEPS=[
    ("m",EZ,None,EO,"defining_face_mraw"),
    ("b",bstar_low,0,E(2),"P0"),
    ("C",Cstar_low,10,-EO/(2*co*to),"E0"),
    ("ell",ellstar_low,5,-E(2)/(co**2*to**4),"N0"),
    ("r",to*wo-so*no,1,E(2)/(3*co*to**2),"P1"),
    ("w",omega_low*no,11,-EO/(2*Vstar_low),"E1"),
    ("F",Fstar_low,6,E(2)/(9*zstar_low*no),"N1")]
for step,(name,replacement,source,coefficient,source_label) in enumerate(LOW_STEPS):
    variable=LOW[name]
    before=list(LOW_RAW)
    tags_before=[list(v) for v in LOW_TAGS]
    if source is None:
        difference_tags=[EZ for _ in range(16)]
        difference_tags[15]=EO
        check=None
    else:
        check=verify_low(variable-replacement,coefficient*before[source],
                         "literal_current_"+source_label+"_recovery")
        difference_tags=[coefficient*v for v in tags_before[source]]
    param_order=list(LOW_PARAM_CURRENT)
    roots=before+[LOW_PARAM_CURRENT[k] for k in param_order]
    differences=finite_difference(roots,variable,replacement,
                                  "current_"+str(step)+"_"+source_label)
    LOW_RAW=[pair[0] for pair in differences[:15]]
    LOW_PARAM_CURRENT={k:differences[15+j][0] for j,k in enumerate(param_order)}
    LOW_TAGS=[[tags_before[i][j]-differences[i][1]*difference_tags[j]
               for j in range(16)] for i in range(15)]
    LOW_STAGE_RECORDS.append(dict(index=step,label=source_label,
        variable=variable.node,replacement=replacement.node,
        currentSource=None if source is None else before[source].node,
        exactCurrentCoefficient=coefficient.node,
        sourceTags=[v.node for v in difference_tags],
        differenceQuotients=[v[1].node for v in differences[:15]],
        actualFifteenBefore=[v.node for v in before],
        actualFifteenAfter=[v.node for v in LOW_RAW],
        actualSixteenTags=[[v.node for v in row] for row in LOW_TAGS],
        exactAuxiliaryReturn=check))
    STAT["lowReturns"]+=1
assert STAT["lowReturns"]==7

# The star physical map and the successive current low substitutions agree
# parameter by parameter. This proves all fifteen images at once through
# the very same D/trace template, retaining the monic qnu rather than nu=0.
BASE_TO_LOW={TS.node:to,NS.node:no,KS.node:ko}
star_keys=list(PARAM)
STAR_PARAMETER_LOW=substitute_nodes([PARAM[k].actual for k in star_keys],
        BASE_TO_LOW,(Rlow,xlow,Ylow),"complete_star_parameter_pullback")
STAR_PARAMETER_MATCHES=[]
for name,value in zip(star_keys,STAR_PARAMETER_LOW):
    check=verify_low(value,LOW_PARAM_CURRENT[name],
                     "all_actual_star_parameter_"+name)
    STAR_PARAMETER_MATCHES.append(dict(name=name,actualImage=value.node,
        currentParameter=LOW_PARAM_CURRENT[name].node,exactReturn=check))
qt_low=substitute_nodes([QT],BASE_TO_LOW,(Rlow,xlow,Ylow),
                        "literal_t_quadratic_pullback")[0]
verify_low(qt_low,EZ,"literal_R_t_relation_is_zero")
emit("SEVEN_FULL_CURRENT_LOW_DIFFERENCES_AND_ACTUAL_PARAMETER_MATCHES",
     lowReturns=len(LOW_STAGE_RECORDS),parameters=len(STAR_PARAMETER_MATCHES),
     includesDefiningMFace=True,nuNeverSpecializedToZero=True,
     actualDAndTraceVerified=True,statistics=dict(STAT))


# Necessary input only. Successful 4214 proved that the canonical labelled
# Euclid updates at indices 2..7 are (1,0), and all updates after 8 are the
# explicit post-unit identity. We do not call that former 330-row goal.
STAT.update(inputMinorSteps=0,fullQQFactors=0,fieldModuli=0,
            coefficientInverses=0,fieldScans=0,fieldTargets=0,
            fieldBases=0,originalMultiplicityReturns=0,
            closedProductReturns=0,openFactors=0,supportClosedFactors=0)
INPUT_GCD_RETURNS=[]
ig=[]; itags={}
for index in EXPECTED["necessary_input_minor_indices"]:
    current=cp_to_px(MINORS[index])
    oldg,oldtags=list(ig),dict(itags)
    ig,left,right,divisions=pxxgcd(ig,current)
    itags={j:pxmul(left,value) for j,value in oldtags.items()}
    itags={j:value for j,value in itags.items() if value}
    if right:itags[index]=pxadd(itags.get(index,[]),right)
    itags={j:value for j,value in itags.items() if value}
    assert pxeq(pxadd(pxmul(left,oldg),pxmul(right,current)),ig)
    INPUT_GCD_RETURNS.append(dict(index=index,source=MINORS[index],
        oldGcd=oldg,newGcd=list(ig),left=left,right=right,
        completeDivisions=divisions,oldTags=oldtags,newTags=dict(itags)))
    STAT["inputMinorSteps"]+=1
assert pxeq(ig,px([1])) and sorted(itags)==[0,1,8]
D_CLEAR=UO
PURE_R_DEN_STEPS=[]
for index in sorted(itags):
    for power,coefficient in enumerate(itags[index]):
        before=D_CLEAR
        common=D_CLEAR.gcd(coefficient.d)
        D_CLEAR=uexact(D_CLEAR,common)*coefficient.d
        D_CLEAR=D_CLEAR/D_CLEAR[int(D_CLEAR.degree())]
        assert not udm(D_CLEAR,coefficient.d)[1]
        PURE_R_DEN_STEPS.append(dict(minor=index,xPower=power,
             denominator=coefficient.d,before=before,common=common,after=D_CLEAR))
INPUT_CLEAR_MINOR_TAGS={i:px_to_cp_with_den(value,D_CLEAR)
                        for i,value in itags.items()}
assert sum((value*MINORS[i] for i,value in INPUT_CLEAR_MINOR_TAGS.items()),CZ)==ucp(D_CLEAR)
OLD_EIGHT_TAGS=[CZ for _ in range(8)]
for index,multiple in INPUT_CLEAR_MINOR_TAGS.items():
    for j in range(8):
        OLD_EIGHT_TAGS[j]+=multiple*MINOR_RETURNS[index]["eightTags"][j]
assert sum((OLD_EIGHT_TAGS[j]*NUM[j] for j in range(8)),CZ)==ucp(D_CLEAR)
C85,K_PAID=D_CLEAR,UO
PURE_R_PAID_STEPS=[]
for base in (UR-2,UR+2):
    while C85 and int(C85.degree())>0:
        quotient,remainder=udm(C85,base)
        if remainder:break
        PURE_R_PAID_STEPS.append(dict(before=C85,factor=base,quotient=quotient))
        C85=quotient;K_PAID=K_PAID*base
assert K_PAID*C85==D_CLEAR
for name,value in (("Dclear",D_CLEAR),("Kpaid",K_PAID),("C85",C85)):
    profile=uprofile(value)
    assert profile["degree"]==EXPECTED["necessary_input_profile"][name+"_degree"]
    assert profile["sha256"]==EXPECTED["necessary_input_profile"][name+"_sha256"]
INPUT_RETURN=dict(kind="three_actual_minor_necessary_input",
    successfulSource="15464e274d9ebe7890ced29e22db052c9adf9226",
    successfulReceipt="6e20532390f2c1383f05e9372ddb23d54568238a",
    sourceIndices=[0,1,8],completeThreeEuclidReturns=INPUT_GCD_RETURNS,
    actualDenominatorSteps=PURE_R_DEN_STEPS,clearMinorTags=INPUT_CLEAR_MINOR_TAGS,
    originalEightTags=OLD_EIGHT_TAGS,eightNumerators=NUM,
    Dclear=D_CLEAR,paidPart=K_PAID,C85=C85,paidSteps=PURE_R_PAID_STEPS,
    identity="sum(O_i*n_i)=Kpaid*C85",
    formerGeneric330ScanCalled=False,formerTargetCalled=False)
RULES.append(INPUT_RETURN)
emit("ESTABLISHED_C85_NECESSARY_INPUT_GENERATED",
     sourceIndices=[0,1,8],cover=uprofile(C85),
     sameEstablishedDefinition=True,noFormer330GenericScan=True,
     noFormerTarget=True)

# The complete new goal starts here. Every QQ factor and original exponent
# is retained, including any support-zero component.
factor_content,factor_pairs=C85.factor(monic=True)
assert factor_content
FACTORS=[(phi,int(multiplicity)) for phi,multiplicity in factor_pairs]
product=up(factor_content)
for phi,multiplicity in FACTORS:
    assert phi and int(phi.degree())>=1 and multiplicity>=1
    assert phi[int(phi.degree())]==1
    product=product*phi**multiplicity
assert product==C85
STAT["fullQQFactors"]=len(FACTORS)
FACTOR_RETURN=dict(content=factor_content,factors=FACTORS,
                   completeProduct=product,original=C85)
emit("ENTIRE_C85_QQ_FACTOR_PRODUCT",
     content=str(factor_content),factors=[
         dict(i=i,m=e,**uprofile(phi)) for i,(phi,e) in enumerate(FACTORS)],
     allOriginalMultiplicities=True)

FIELD_PHI=None
FIELD_INDEX=-1
FIELD_INVERSE_CACHE={}
FIELD_INVERSE_RETURNS=[]
ALL_FIELD_RETURNS=[]
ALL_FIELD_MODULUS_RETURNS=[]
SUPPORT_R=UR*UR-4
SUPPORT_R_CP=ucp(SUPPORT_R)

def mod_phi_cp(value,phi,label):
    value=cp(value)
    groups={}
    for powers,coefficient in value.to_dict().items():
        i,j,k=map(int,powers)
        groups.setdefault((j,k),{})[i]=coefficient
    qdata,rdata={},{}
    for (j,k),terms in groups.items():
        coefficients=[fmpq(0)]*(max(terms,default=-1)+1)
        for i,coefficient in terms.items():coefficients[i]=coefficient
        q,r=udm(fmpq_poly(coefficients),phi)
        for i in range(int(q.degree())+1):
            if q[i]:qdata[(i,j,k)]=q[i]
        for i in range(int(r.degree())+1):
            if r[i]:rdata[(i,j,k)]=r[i]
    quotient,remainder=CTX.from_dict(qdata),CTX.from_dict(rdata)
    assert value==remainder+ucp(phi)*quotient
    assert not remainder or int(remainder.degrees()[0])<int(phi.degree())
    record=dict(field=FIELD_INDEX,label=label,actual=value,phi=phi,
                remainder=remainder,quotient=quotient)
    ALL_FIELD_MODULUS_RETURNS.append(record)
    STAT["fieldModuli"]+=1
    return remainder,record

def field_reduce(value):
    assert FIELD_PHI is not None
    value=up(value)
    if not value or int(value.degree())<int(FIELD_PHI.degree()):return value
    return udm(value,FIELD_PHI)[1]

def field_inverse(value):
    value=field_reduce(value)
    assert value
    key=str(value)
    if key in FIELD_INVERSE_CACHE:return FIELD_INVERSE_CACHE[key]
    r0,r1=value,FIELD_PHI
    s0,s1=UO,UZ
    t0,t1=UZ,UO
    divisions=[]
    while r1:
        quotient,remainder=udm(r0,r1)
        divisions.append(dict(dividend=r0,divisor=r1,quotient=quotient,remainder=remainder))
        r0,r1=r1,remainder
        s0,s1=s1,s0-quotient*s1
        t0,t1=t1,t0-quotient*t1
    assert int(r0.degree())==0 and r0[0]
    scale=fmpq(1)/r0[0]
    s0,t0=s0*scale,t0*scale
    assert s0*value+t0*FIELD_PHI==UO
    quotient,inverse=udm(s0,FIELD_PHI)
    cofactor=t0+quotient*value
    assert inverse*value+cofactor*FIELD_PHI==UO
    FIELD_INVERSE_RETURNS.append(dict(field=FIELD_INDEX,operand=value,
        inverse=inverse,modulus=FIELD_PHI,cofactor=cofactor,
        originalBezout=[s0,t0],completeDivisions=divisions))
    FIELD_INVERSE_CACHE[key]=inverse
    STAT["coefficientInverses"]+=1
    return inverse

class CF:
    # One complete QQ[R]/phi. A stored element retains its field identity.
    def __init__(self,value=0):
        self.field=FIELD_INDEX
        if isinstance(value,CF):
            assert value.field==FIELD_INDEX
            self.v=value.v
        else:self.v=field_reduce(up(value))
    def __bool__(self):return bool(self.v)
    def __neg__(self):return CF(-self.v)
    def __add__(self,other):return CF(self.v+CF(other).v)
    __radd__=__add__
    def __sub__(self,other):return self+(-CF(other))
    def __rsub__(self,other):return CF(other)+(-self)
    def __mul__(self,other):return CF(self.v*CF(other).v)
    __rmul__=__mul__
    def __truediv__(self,other):return CF(self.v*field_inverse(CF(other).v))
    def __eq__(self,other):return self.v==CF(other).v

def fp(values=()):
    out=[CF(v) for v in values]
    while out and not out[-1]:out.pop()
    return out
def fpeq(a,b):
    a,b=fp(a),fp(b)
    return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def fpadd(a,b):
    return fp([(a[i] if i<len(a) else CF())+(b[i] if i<len(b) else CF())
               for i in range(max(len(a),len(b)))])
def fpneg(a):return fp([-v for v in a])
def fpsub(a,b):return fpadd(a,fpneg(b))
def fpscale(a,q):return fp([v*CF(q) for v in a])
def fpmul(a,b):
    a,b=fp(a),fp(b)
    if not a or not b:return []
    out=[CF() for _ in range(len(a)+len(b)-1)]
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):out[i+j]=out[i+j]+ai*bj
    return fp(out)
def fpdm(a,b):
    tick()
    a,b=fp(a),fp(b)
    assert b
    original=list(a)
    q=[CF() for _ in range(max(0,len(a)-len(b)+1))]
    while a and len(a)>=len(b):
        shift,scalar=len(a)-len(b),a[-1]/b[-1]
        q[shift]=q[shift]+scalar
        for j,bj in enumerate(b):a[shift+j]=a[shift+j]-scalar*bj
        a=fp(a)
    q=fp(q)
    assert fpeq(fpadd(fpmul(q,b),a),original)
    assert not a or len(a)<len(b)
    return q,a
def fpxgcd(a,b):
    aa,bb=fp(a),fp(b)
    a,b=list(aa),list(bb)
    s0,s1,t0,t1=fp([1]),[],[],fp([1])
    divisions=[]
    while b:
        q,r=fpdm(a,b)
        divisions.append(dict(dividend=a,divisor=b,quotient=q,remainder=r))
        a,b=b,r
        s0,s1=s1,fpsub(s0,fpmul(q,s1))
        t0,t1=t1,fpsub(t0,fpmul(q,t1))
    if a:
        scale=CF(1)/a[-1]
        a,s0,t0=fpscale(a,scale),fpscale(s0,scale),fpscale(t0,scale)
    assert fpeq(fpadd(fpmul(s0,aa),fpmul(t0,bb)),a)
    return a,s0,t0,divisions
def field_poly_from_cp(value):
    groups={}
    for powers,coefficient in cp(value).to_dict().items():
        i,j,k=map(int,powers)
        assert k==0
        groups.setdefault(j,{})[i]=coefficient
    out=[]
    for j in range(max(groups,default=-1)+1):
        data=groups.get(j,{})
        coefficients=[fmpq(0)]*(max(data,default=-1)+1)
        for i,c in data.items():coefficients[i]=c
        out.append(CF(fmpq_poly(coefficients)))
    return fp(out)
def field_poly_lift(value):
    data={}
    for j,coefficient in enumerate(fp(value)):
        for i in range(int(coefficient.v.degree())+1):
            if coefficient.v[i]:data[(i,j,0)]=coefficient.v[i]
    return CTX.from_dict(data)
def field_poly_profile(value):
    raw=[[str(c.v[j]) for j in range(int(c.v.degree())+1)] for c in value]
    return dict(degree=len(value)-1,
        sha256=hashlib.sha256(json.dumps(raw,separators=(",",":")).encode()).hexdigest())
def degree_runs(values):
    out=[]
    for i,value in enumerate(values):
        if not out or out[-1][1]!=value:out.append([i,value])
    return out


# Fixed ordinary accumulation. Higher products remain complete finite DAGs;
# only the expanded field bases and the pure target products are multiplied.
F_CLOSED,F_OPEN=UO,UO
ACC_TAGS=[EZ for _ in range(8)]
ACC_B,ACC_TARGET=EO,EO
ACC_TARGET_CP=CO
CLOSED_MULTIPLICITY_RETURNS=[]
CLOSED_PRODUCT_RETURNS=[]
TOTAL_X_EXPONENT=0
TOTAL_SUPPORT_EXPONENT=0
FIELD_SUMMARIES=[]
for field_index,(phi,multiplicity) in enumerate(FACTORS):
    tick()
    FIELD_INDEX=field_index;FIELD_PHI=phi;FIELD_INVERSE_CACHE={}
    modulus_begin=len(ALL_FIELD_MODULUS_RETURNS)
    inverse_begin=len(FIELD_INVERSE_RETURNS)
    phicp=ucp(phi)
    reduced_support,support_return=mod_phi_cp(SUPPORT_R_CP,phi,"paid_R_support")
    scalar_moduli=[]
    reduced_num,reduced_den=[],[]
    for i in range(8):
        remainder,record=mod_phi_cp(NUM[i],phi,"actual_NUM_"+JLABELS[i])
        reduced_num.append(remainder);scalar_moduli.append(record)
        remainder,record=mod_phi_cp(DEN[i],phi,"actual_DEN_"+JLABELS[i])
        reduced_den.append(remainder);scalar_moduli.append(record)
    reduced_x,xreturn=mod_phi_cp(XV,phi,"actual_x_support")
    scalar_moduli.append(xreturn)
    assert len(scalar_moduli)==17 and reduced_x==XV
    scans=[];fg=[];ftags={};quotient=[];remainder=[]
    member=False;base_tags=None;base_B=None;base_T=None
    exponent=None;field_status=None
    field_record=dict(index=field_index,phi=phi,originalMultiplicity=multiplicity,
        allActualScalarPairs=scalar_moduli,paidSupportReturn=support_return,
        genericActualFifteen=[v.actual.node for v in RAW],
        genericActualRawModulusReturns=RAW_RETURNS,
        genericActualEightBridges=EIGHT_RETURNS,
        eightActualNUM=NUM,eightActualDEN=DEN,
        reducedNUM=reduced_num,reducedDEN=reduced_den)
    if not reduced_support:
        # No field evaluation of a physical denominator is attempted here.
        base_tags=[CZ for _ in range(8)]
        base_B=cexact(SUPPORT_R_CP,phicp)
        base_T=SUPPORT_R_CP
        assert base_B*phicp==base_T
        member=True;field_status="PAID_SUPPORT_ENTIRE_COMPONENT"
        STAT["supportClosedFactors"]+=1
        field_record.update(supportZero=True,physicalFieldConstructed=False,
                            noUndefinedMatrixScanClaim=True)
    else:
        matrix_remainders=[];matrix_returns=[]
        for i,row in enumerate(MATRIX):
            images=[]
            for j,value in enumerate(row):
                rem,record=mod_phi_cp(value,phi,"matrix_"+str(i)+"_"+str(j))
                images.append(rem);matrix_returns.append(record)
            matrix_remainders.append(images)
        assert len(matrix_returns)==44
        reduced_rows=list(reduced_num)+[YV*reduced_num[i] for i in range(3)]
        for i in range(11):
            assert sum((matrix_remainders[i][j]*YV**j for j in range(4)),CZ)==reduced_rows[i]
        # The original 330 adjugate identities were constructed exactly once.
        # Each field image has its full actual phi quotient. No determinant,
        # root or subset replaces any original row.
        field_minors=[];minor_moduli=[]
        for i,value in enumerate(MINORS):
            rem,record=mod_phi_cp(value,phi,"original_minor_"+str(i))
            field_minors.append(field_poly_from_cp(rem))
            minor_moduli.append(record)
        assert len(field_minors)==len(minor_moduli)==330
        field_record.update(supportZero=False,physicalFieldConstructed=True,
            matrixReturns=matrix_returns,matrixImages=matrix_remainders,
            all330ActualMinorImages=field_minors,
            all330ActualMinorQuotients=minor_moduli,
            ordinaryAdjugateParents=MINOR_RETURNS)
        emit("FIELD_COMPLETE_INPUT",i=field_index,degree=int(phi.degree()),
             numden=17,matrix=44,minors=330,allBeforeScan=True)
        degrees=[]
        for i,current in enumerate(field_minors):
            tick()
            oldg,oldtags=list(fg),dict(ftags)
            post_unit=fpeq(fg,fp([1]))
            if post_unit:
                left,right=fp([1]),[]
                ng=list(fg)
                divisions=[dict(dividend=current,divisor=list(fg),
                    quotient=current,remainder=[],postUnitLiteralDivision=True)]
                assert fpeq(current,divisions[0]["quotient"])
            else:
                ng,left,right,divisions=fpxgcd(fg,current)
            nexttags=dict(oldtags) if post_unit else {}
            if not post_unit:
                for j,value in oldtags.items():
                    updated=fpmul(left,value)
                    if updated:nexttags[j]=updated
            if right:
                updated=fpadd(nexttags.get(i,[]),right)
                if updated:nexttags[i]=updated
                elif i in nexttags:del nexttags[i]
            if ng:
                if fpeq(ng,fp([1])):cq,cr=current,[]
                else:cq,cr=fpdm(current,ng)
                assert not cr
            else:
                cq,cr=[],[]
                assert not oldg and not current
            assert fpeq(fpadd(fpmul(left,oldg),fpmul(right,current)),ng)
            fg,ftags=ng,nexttags
            scans.append(dict(index=i,originalMinor=MINORS[i],fieldSource=current,
                oldGcd=oldg,newGcd=list(fg),left=left,right=right,
                completeDivisions=divisions,currentQuotient=cq,currentRemainder=cr,
                oldLabels=oldtags,newLabels=dict(ftags)))
            degrees.append(len(fg)-1)
            STAT["fieldScans"]+=1
        assert len(scans)==330
        field_record.update(all330Scans=scans,finalGcd=fg,finalLabels=ftags,
                            allOriginalDivisionsReturned=True)
        if not fg:
            field_status="ALL_330_ZERO_ENTIRE_FACTOR_RETAINED"
            field_record.update(soleTargetAttempted=False,member=False)
        else:
            exponent=len(fg)-1
            literal=fp([0]*exponent+[1])
            quotient,remainder=fpdm(literal,fg)
            STAT["fieldTargets"]+=1
            member=not remainder
            field_record.update(soleTargetAttempted=True,soleExponent=exponent,
                soleTarget=literal,soleQuotient=quotient,soleRemainder=remainder,
                member=member,noAlternativeTarget=True)
            if not member:
                field_status="SOLE_X_POWER_NOT_MEMBER_ENTIRE_FACTOR_RETAINED"
            else:
                final_tags={i:fpmul(quotient,value) for i,value in ftags.items()}
                final_tags={i:value for i,value in final_tags.items() if value}
                actual_sum=[]
                for i,value in final_tags.items():
                    actual_sum=fpadd(actual_sum,fpmul(value,field_minors[i]))
                assert fpeq(actual_sum,literal)
                lifted_minor_tags={i:field_poly_lift(value)
                                   for i,value in final_tags.items()}
                unreduced_tags=[CZ for _ in range(8)]
                for i,value in lifted_minor_tags.items():
                    for j in range(8):
                        unreduced_tags[j]+=value*MINOR_RETURNS[i]["eightTags"][j]
                base_tags=[];tag_moduli=[]
                for j,value in enumerate(unreduced_tags):
                    rem,record=mod_phi_cp(value,phi,"ordinary_base_tag_"+JLABELS[j])
                    base_tags.append(rem);tag_moduli.append(record)
                base_T=XV**exponent
                total=sum((base_tags[j]*NUM[j] for j in range(8)),CZ)
                base_B=cexact(base_T-total,phicp)
                assert total+base_B*phicp==base_T
                field_status="EXPANDED_ALL_EIGHT_BASE_RETURNED"
                field_record.update(finalFieldMinorTags=final_tags,
                    actualLiftedMinorTags=lifted_minor_tags,
                    unreducedEightTags=unreduced_tags,
                    allEightTagModulusReturns=tag_moduli)
        field_record["gcdDegreeRuns"]=degree_runs(degrees)
    field_record["status"]=field_status
    field_record["member"]=member
    field_record["modulusRange"]=[modulus_begin,len(ALL_FIELD_MODULUS_RETURNS)]
    field_record["coefficientInverseRange"]=[inverse_begin,len(FIELD_INVERSE_RETURNS)]
    if not member:
        F_OPEN=F_OPEN*phi**multiplicity
        STAT["openFactors"]+=1
        field_record.update(entireOriginalThickness=phi**multiplicity,
            retainedEightOriginalNUM=NUM,retainedEightOriginalDEN=DEN,
            noPhysicalPointOrEmptinessClaim=True)
        ALL_FIELD_RETURNS.append(field_record)
        summary=dict(i=field_index,status=field_status,e=multiplicity,
            gcd=field_poly_profile(fg),runs=field_record.get("gcdDegreeRuns",[]),
            target=exponent,member=False)
        if fg:summary["remainder"]=field_poly_profile(remainder)
        FIELD_SUMMARIES.append(summary)
        emit("FIELD_RETURN",**summary)
        continue

    # Expanded local identity, including all original NUM/DEN operands.
    assert base_tags is not None and base_B is not None and base_T is not None
    assert sum((base_tags[j]*NUM[j] for j in range(8)),CZ)+base_B*phicp==base_T
    base_profiles=dict(tags=[cprofile(v) for v in base_tags],
                       cofactor=cprofile(base_B),target=cprofile(base_T))
    base_sha=hashlib.sha256(json.dumps(base_profiles,sort_keys=True,
                          separators=(",",":")).encode()).hexdigest()
    base_record=dict(field=field_index,allEightTags=base_tags,
        allEightNumerators=NUM,allEightDenominators=DEN,
        actualEightBridges=EIGHT_RETURNS,phi=phi,cofactor=base_B,target=base_T,
        actualFifteenParents=[v.actual.node for v in RAW],
        expandedExactIdentity=True,sha256=base_sha,
        identity="sum(a_i*n_i)+B*phi=T")
    field_record["expandedBase"]=base_record
    STAT["fieldBases"]+=1
    RULES.append(dict(kind="expanded_whole_field_ordinary_base",**base_record))

    # T^e-(B*phi)^e=(T-B*phi)*G; every operand is an actual polynomial leaf.
    Tnode,Bnode,Phinode=epoly(base_T),epoly(base_B),epoly(phicp)
    terms=[Tnode**(multiplicity-1-j)*(Bnode*Phinode)**j
           for j in range(multiplicity)]
    geometric=esum(terms)
    thick_tags=[epoly(value)*geometric for value in base_tags]
    thick_B=Bnode**multiplicity
    thick_phi=phi**multiplicity
    thick_target_cp=base_T**multiplicity
    thick_target=epoly(thick_target_cp)
    thick=dict(field=field_index,originalMultiplicity=multiplicity,
        actualBase=base_record,geometricTerms=[v.node for v in terms],
        geometricSum=geometric.node,allEightTags=[v.node for v in thick_tags],
        cofactor=thick_B.node,phiPower=thick_phi,target=thick_target.node,
        actualTargetPolynomial=thick_target_cp,
        identity="T^e=sum(a_i*G*n_i)+B^e*phi^e")
    CLOSED_MULTIPLICITY_RETURNS.append(thick)
    RULES.append(dict(kind="complete_original_multiplicity_geometric_return",**thick))
    STAT["originalMultiplicityReturns"]+=1

    previous_tags=list(ACC_TAGS)
    previous_B,previous_target=ACC_B,ACC_TARGET
    previous_closed,previous_target_cp=F_CLOSED,ACC_TARGET_CP
    ACC_TAGS=[thick_target*previous_tags[j]+
              previous_B*epoly(ucp(previous_closed))*thick_tags[j] for j in range(8)]
    ACC_B=previous_B*thick_B
    F_CLOSED=previous_closed*thick_phi
    ACC_TARGET_CP=previous_target_cp*thick_target_cp
    ACC_TARGET=epoly(ACC_TARGET_CP)
    product_record=dict(field=field_index,
        previousTags=[v.node for v in previous_tags],previousB=previous_B.node,
        previousClosed=previous_closed,previousTarget=previous_target.node,
        actualThickReturn=thick,
        nextTags=[v.node for v in ACC_TAGS],nextB=ACC_B.node,
        nextClosed=F_CLOSED,nextTarget=ACC_TARGET.node,
        actualTargetProduct=dict(left=previous_target_cp,right=thick_target_cp,
                                product=ACC_TARGET_CP),
        identity="Tnew*Tacc=sum((Tnew*A_i+Bacc*Fclosed*a_i)*n_i)+Bacc*b*Fclosed*phi^e")
    CLOSED_PRODUCT_RETURNS.append(product_record)
    RULES.append(dict(kind="complete_closed_product_ordinary_return",**product_record))
    STAT["closedProductReturns"]+=1
    if field_status=="PAID_SUPPORT_ENTIRE_COMPONENT":
        TOTAL_SUPPORT_EXPONENT+=multiplicity
    else:TOTAL_X_EXPONENT+=multiplicity*exponent
    field_record.update(originalMultiplicityReturn=thick,
                        cumulativeProductReturn=product_record)
    ALL_FIELD_RETURNS.append(field_record)
    summary=dict(i=field_index,status=field_status,e=multiplicity,member=True,
        target=exponent,baseSHA256=base_sha,
        nonzeroEightTags=[i for i,value in enumerate(base_tags) if value],
        runs=field_record.get("gcdDegreeRuns",[]))
    FIELD_SUMMARIES.append(summary)
    emit("FIELD_RETURN",**summary)

# Complete factor product and old necessary-input substitution.
assert up(factor_content)*F_CLOSED*F_OPEN==C85
assert len(ALL_FIELD_RETURNS)==len(FACTORS)
assert ACC_TARGET_CP==XV**TOTAL_X_EXPONENT*SUPPORT_R_CP**TOTAL_SUPPORT_EXPONENT
outer=epoly(ucp(up(factor_content)*K_PAID*F_OPEN))
ORDINARY_EIGHT_TAGS=[outer*ACC_TAGS[i]+ACC_B*epoly(OLD_EIGHT_TAGS[i])
                     for i in range(8)]
TARGET_CP=ucp(up(factor_content)*K_PAID*F_OPEN)*ACC_TARGET_CP
GLOBAL_FIELD_RETURN=dict(factorContent=factor_content,paidPart=K_PAID,
    completeC85=C85,closedProduct=F_CLOSED,openProduct=F_OPEN,
    originalNecessaryInput=INPUT_RETURN,allFieldReturns=ALL_FIELD_RETURNS,
    cumulativeTags=[v.node for v in ACC_TAGS],cumulativeB=ACC_B.node,
    cumulativeTarget=ACC_TARGET.node,actualCumulativeTarget=ACC_TARGET_CP,
    allEightFinalTags=[v.node for v in ORDINARY_EIGHT_TAGS],
    literalTarget=TARGET_CP,xExponent=TOTAL_X_EXPONENT,
    paidSupportExponent=TOTAL_SUPPORT_EXPONENT,
    identity="cfac*Kpaid*Fopen*Tacc=sum((cfac*Kpaid*Fopen*A_i+Bacc*O_i)*n_i)")
RULES.append(dict(kind="complete_C85_product_and_old_input_return",**GLOBAL_FIELD_RETURN))
C_COVER=F_OPEN
MEMBER=True  # A complete global necessary ordinary return exists, even if Fopen is nonconstant.
STATUS=("ENTIRE_C85_ALL_FIELDS_ORIGINAL_ORDINARY_UNIT"
        if int(F_OPEN.degree())==0 else
        "COMPLETE_C85_NEW_NECESSARY_OPEN_FACTOR_PRODUCT")
emit("ALL_C85_FIELDS_ORIGINAL_MULTIPLICITIES_AND_GLOBAL_PRODUCT_RETURNED",
     fields=len(FACTORS),closed=STAT["fieldBases"],open=STAT["openFactors"],
     openProduct=uprofile(F_OPEN),closedProduct=uprofile(F_CLOSED),
     xExponent=TOTAL_X_EXPONENT,paidSupportExponent=TOTAL_SUPPORT_EXPONENT,
     allEightRetained=True,noSquarefreeReplacement=True)

FINAL_RAW_TAGS=None
FINAL_RAW_TARGET=None
ORIGINAL_RETURN=None
if MEMBER:
    # Contracted scalar_i=actual_i-Qt_i*qt-Qnu_i*qnu.
    STAR_TAGS=[EZ for _ in range(15)]
    T_TAG,N_TAG=EZ,EZ
    for i in range(8):
        multiplier=ORDINARY_EIGHT_TAGS[i]*epoly(DEN[i])
        for j in range(15):
            STAR_TAGS[j]=STAR_TAGS[j]+multiplier*BRIDGE[i][j].actual
        T_TAG=T_TAG-multiplier*E(node=EIGHT_RETURNS[i]["qtTag"])
        N_TAG=N_TAG-multiplier*E(node=EIGHT_RETURNS[i]["qnuTag"])
    # P2=(3z/2)qnu+P2Q.qt*qt, with its actual t cofactor above.
    qnu_to_P2=E(2)/(3*Z.actual)
    STAR_TAGS[2]=STAR_TAGS[2]+N_TAG*qnu_to_P2
    T_TAG=T_TAG-N_TAG*qnu_to_P2*P2Q.qt
    STAR_TARGET=epoly(TARGET_CP)
    RULES.append(dict(kind="all_eight_to_actual_fifteen_and_two_monic_return",
        eightTags=ORDINARY_EIGHT_TAGS,eightDenominators=DEN,
        actualEightBridges=EIGHT_RETURNS,actualFifteen=[v.actual.node for v in RAW],
        actualRawModelReturns=RAW_RETURNS,
        qnuToP2=qnu_to_P2.node,qnuP2QtFee=P2Q.qt.node,
        allActualRawTags=[v.node for v in STAR_TAGS],remainingQtTag=T_TAG.node,
        target=STAR_TARGET.node,qt=QT.node,
        identity="cfac*Kpaid*Fopen*Tacc=sum(starRawTag_i*RAW_i_star)+Ttag*qt"))
    # One exact literal homomorphism, preserving both actual operands of
    # every inverse. q_t maps identically to zero, not merely to a point.
    mapped=substitute_nodes(STAR_TAGS+[STAR_TARGET,T_TAG],BASE_TO_LOW,
                    (Rlow,xlow,Ylow),"final_actual_fifteen_low_pullback")
    LOW_FINAL_TAGS=mapped[:15]
    LOW_FINAL_TARGET=mapped[15]
    LOW_SIXTEEN_TAGS=[esum(LOW_FINAL_TAGS[i]*LOW_TAGS[i][j] for i in range(15))
                    for j in range(16)]
    RULES.append(dict(kind="finite_current_low_source_return",
        initialFifteen=[v.node for v in LOW_RAW_INITIAL],
        finalFifteen=[v.node for v in LOW_RAW],
        allSevenCurrentDifferences=LOW_STAGE_RECORDS,
        actualParameterMatches=STAR_PARAMETER_MATCHES,
        mappedStarTags=[v.node for v in LOW_FINAL_TAGS],
        allSixteenTags=[v.node for v in LOW_SIXTEEN_TAGS],
        definingM=mo.node,literalQtZero=qt_low.node,
        actualRemainingQtTagImage=mapped[16].node,target=LOW_FINAL_TARGET.node,
        identity="target=sum(L_i*actualLowRaw_i)+L_m*m"))

    # Full original (unscaled) germ coordinates. The scale u is retained.
    PHYS_NAMES=("p","q","s","hG","jG","w","r","ell","u","v","b","c","kappa")
    PHYS={name:esymbol("physical_"+name) for name in PHYS_NAMES}
    ACTUAL_ORIGINAL=fifteen(PHYS)
    UINV=einv(PHYS["u"],"4136 whole311 original u unit")
    an=1-PHYS["b"]-PHYS["c"]
    norm={name:(PHYS[name] if name in ("b","c","kappa") else PHYS[name]*UINV)
          for name in PHYS_NAMES}
    normalized=fifteen(norm)
    raw_m=PHYS["kappa"]*PHYS["p"]+PHYS["b"]*PHYS["u"]+PHYS["c"]*PHYS["v"]
    raw_nu=PHYS["kappa"]*PHYS["q"]+PHYS["b"]*PHYS["w"]+PHYS["c"]*PHYS["r"]
    actual_B=an*PHYS["u"]+PHYS["kappa"]*PHYS["hG"]+PHYS["c"]*PHYS["ell"]
    actual_C=an*PHYS["v"]+PHYS["kappa"]*PHYS["jG"]+PHYS["b"]*PHYS["ell"]
    COORD_IMAGE=dict(m=raw_m*UINV,b=PHYS["b"],c=PHYS["c"],
       t=PHYS["v"]*UINV,B=actual_B*UINV,C=actual_C*UINV,
       F=ACTUAL_ORIGINAL["F"]*UINV,nu=raw_nu*UINV,
       w=PHYS["w"]*UINV,r=PHYS["r"]*UINV,ell=PHYS["ell"]*UINV,
       kappa=PHYS["kappa"])
    coordinate_map={LOW[name].node:COORD_IMAGE[name] for name in LOW_NAMES}
    PARAMETER_IMAGES=substitute_nodes([LOW_PARAM[name] for name in PHYS_NAMES],
                                      coordinate_map,None,
                                      "actual_general_coordinate_inverse")
    # The three affine triangular coordinate identities are complete
    # operands; their verification is performed in the original ring below.
    PARAMETER_PAIR_RECORDS=[dict(name=name,actualImage=left.node,
                requiredOriginalNormalized=norm[name].node)
            for name,left in zip(PHYS_NAMES,PARAMETER_IMAGES)]
    ORIGINAL_WEIGHT=[3]*10+[2]*5
    original=substitute_nodes(LOW_SIXTEEN_TAGS+[LOW_FINAL_TARGET],
                coordinate_map,None,"actual_original_fifteen_coefficients")
    ORIGINAL_LOCAL_TAGS=[original[i]*UINV**ORIGINAL_WEIGHT[i] for i in range(15)]
    ORIGINAL_LOCAL_TAGS.append(original[15]*UINV)
    ORIGINAL_LOCAL_TARGET=original[16]
    ORIGINAL_RETURN=dict(originalParameters={k:v.node for k,v in PHYS.items()},
        actualD1=[v.node for v in ACTUAL_ORIGINAL["D1"]],
        actualF=ACTUAL_ORIGINAL["F"].node,
        originalFifteen=[v.node for v in ACTUAL_ORIGINAL["rows"]],
        actualOriginalNUMDEN=[dict(numerator=v.node,denominator=EO.node) for v in ACTUAL_ORIGINAL["rows"]],
        normalizedFifteen=[v.node for v in normalized["rows"]],
        actualMraw=raw_m.node,actualNuraw=raw_nu.node,
        actualCoordinateImages={k:v.node for k,v in COORD_IMAGE.items()},
        parameterMatches=PARAMETER_PAIR_RECORDS,originalSourceWeights=ORIGINAL_WEIGHT,
        allSixteenLocalizedTags=[v.node for v in ORIGINAL_LOCAL_TAGS],
        localizedTarget=ORIGINAL_LOCAL_TARGET.node,
        identity="localizedTarget=sum(L_i*RAW_i_original)+L_m*mraw",
        noKappaNormalization=True)
    RULES.append(dict(kind="actual_u_scale_and_full_original_coordinate_return",
                      **ORIGINAL_RETURN))


# Complete original denominator proof and finite ordinary return.
# Every reachable inverse is first paid in the low coordinate ring. Its
# numerator and denominator are exact products of the six fixed old units;
# no polynomial depending on F, ell, B, R+1 or Dnum is accepted.
AUX_AMBIENT=tuple(LOW_NAMES)
AUX_POLYNOMIALS={}
def register_aux(value):
    AUX_POLYNOMIALS[id(value)]=(value,AUX_AMBIENT)
    return value
for record in AUX_VALUES:
    for key in ("leftNumerator","leftDenominator","rightNumerator",
                "rightDenominator","crossDifference"):
        register_aux(record[key])

def reachable(roots):
    seen,stack=set(),[E(r).node for r in roots]
    while stack:
        node=stack.pop()
        if node in seen:continue
        seen.add(node)
        stack.extend(echildren(node))
    return sorted(seen)

INVERSE_PAYMENT_RETURNS=[]
SUPPORT_LOW=(AUXGEN["c"],AUXGEN["t"],AUXGEN["t"]-1,AUXGEN["t"]+1,
             AUXGEN["kappa"],AUXGEN["nu"])
def exact_low_support(value,label):
    assert value
    current=value
    powers,steps=[],[]
    for factor in SUPPORT_LOW:
        exponent=0
        while int(current.total_degree())>0:
            quotient,remainder=divmod(current,factor)
            if remainder:break
            assert quotient*factor==current
            steps.append(dict(before=register_aux(current),factor=register_aux(factor),
                              quotient=register_aux(quotient)))
            current=quotient
            exponent+=1
        powers.append(exponent)
    assert int(current.total_degree())==0 and current
    restored=current
    for factor,power in zip(SUPPORT_LOW,powers):restored=restored*factor**power
    assert restored==value
    return dict(label=label,actualPolynomial=register_aux(value),
                constant=str(current.coefficient(0)),powers=powers,
                completeExactDivisionSteps=steps)

if MEMBER:
    for node in reachable(LOW_SIXTEEN_TAGS+[LOW_FINAL_TARGET]):
        rec=EXPR[node]
        if rec[0]!="inverse":continue
        actual=aux_eval(E(node=rec[1]))
        numerator=exact_low_support(actual.n,"actual_inverse_numerator_"+str(node))
        denominator=exact_low_support(actual.d,"actual_inverse_denominator_"+str(node))
        INVERSE_PAYMENT_RETURNS.append(dict(inverse=node,actualOperand=rec[1],
            actualNumerator=numerator,actualDenominator=denominator,
            rawImages=["c","v/u","(v-u)/u","(v+u)/u","kappa","nu_raw/u"],
            paidSources=[
                "original simple trace c and Frobenius kappa",
                "4136 whole u and v",
                "4175 whole u-v",
                "4178 m0 t+1 ordinary unit",
                "4205 only m0 nu_raw ordinary unit"]))
    assert all(r["actualNumerator"]["actualPolynomial"] for r in INVERSE_PAYMENT_RETURNS)

    # Actual inverse triangular coordinates are now verified over the full
    # independent original germ variables, before the m=0 quotient.
    AUXCTX=fmpq_mpoly_ctx.get(PHYS_NAMES,"lex")
    AZ,AO=AUXCTX.constant(0),AUXCTX.constant(1)
    AUXGEN=dict(zip(PHYS_NAMES,AUXCTX.gens()))
    AUX_SYMBOLS={PHYS[name].node:AUXGEN[name] for name in PHYS_NAMES}
    AUX_AMBIENT=tuple(PHYS_NAMES)
    ORIGINAL_PARAMETER_CHECKS=[]
    for pair in PARAMETER_PAIR_RECORDS:
        check=verify_low(E(node=pair["actualImage"]),
                        E(node=pair["requiredOriginalNormalized"]),
                        "unquotiented_actual_parameter_"+pair["name"])
        record=AUX_VALUES[check]
        for key in ("leftNumerator","leftDenominator","rightNumerator",
                    "rightDenominator","crossDifference"):
            register_aux(record[key])
        ORIGINAL_PARAMETER_CHECKS.append(check)
    # The original m and nu are exact actual trace/germ expressions.
    check=verify_low(COORD_IMAGE["m"],raw_m*UINV,"literal_mraw_scale")
    for key in ("leftNumerator","leftDenominator","rightNumerator",
                "rightDenominator","crossDifference"):
        register_aux(AUX_VALUES[check][key])
    norm_map={PHYS[name].node:norm[name] for name in PHYS_NAMES}
    normalized_images=substitute_nodes(ACTUAL_ORIGINAL["rows"],norm_map,None,
                                      "literal_original_G_over_u_normalization")
    assert all(a.node==b.node for a,b in zip(normalized_images,normalized["rows"]))

    GRADING={}
    def grade_one(node,done):
        rec=EXPR[node];kind=rec[0]
        if kind=="rational":return None if not fmpq(rec[1]) else 0
        if kind=="symbol":
            name=rec[1]
            assert name.startswith("physical_")
            return 0 if name[9:] in ("b","c","kappa") else 1
        if kind=="polynomial":raise AssertionError("unexpected polynomial in raw grading")
        a=done[rec[1]]
        if kind=="neg":return a
        if kind=="inverse":
            assert a is not None
            return -a
        if kind=="pow":return 0 if rec[2]==0 else (None if a is None else a*rec[2])
        b=done[rec[2]]
        if kind=="mul":return None if a is None or b is None else a+b
        if kind=="add":
            if a is None:return b
            if b is None:return a
            assert a==b
            return a
        raise AssertionError(kind)
    for i,row in enumerate(ACTUAL_ORIGINAL["rows"]):
        weight=evaluate_stack(row.node,GRADING,grade_one)
        assert weight is None or weight==ORIGINAL_WEIGHT[i]
    RULES.append(dict(kind="complete_unquotiented_coordinate_and_homogeneity_return",
         originalParameterChecks=ORIGINAL_PARAMETER_CHECKS,
         literalNormalizedImages=[v.node for v in normalized_images],
         originalRaw=[v.node for v in ACTUAL_ORIGINAL["rows"]],
         normalizedRaw=[v.node for v in normalized["rows"]],
         actualNodeGrading=GRADING,weights=ORIGINAL_WEIGHT,
         kappaFixed=PHYS["kappa"].node,
         inversePayments=INVERSE_PAYMENT_RETURNS,
         identity="RAW_i(G/u,tau)=u^(-weight_i)*RAW_i(G,tau)"))

FRACTION_CACHE={}
FRACTION_RETURNS=[]
def literal_fraction(root):
    def one(node,done):
        rec=EXPR[node];kind=rec[0]
        if kind in ("symbol","polynomial","rational"):
            result=(E(node=node),EO)
        elif kind=="neg":
            a,b=done[rec[1]];result=(-a,b)
        elif kind=="pow":
            a,b=done[rec[1]];result=(a**rec[2],b**rec[2])
        elif kind=="mul":
            a,b=done[rec[1]];c,d=done[rec[2]]
            result=(a*c,b*d)
        elif kind=="add":
            a,b=done[rec[1]];c,d=done[rec[2]]
            if b.node==d.node:result=(a+c,b)
            else:result=(a*d+c*b,b*d)
        elif kind=="inverse":
            a,b=done[rec[1]]
            result=(b,a)
        else:raise AssertionError(kind)
        FRACTION_RETURNS.append(dict(kind="literal_fraction_"+kind,input=node,
            numerator=result[0].node,denominator=result[1].node,
            actualChildren=[dict(child=child,numerator=done[child][0].node,
                                 denominator=done[child][1].node)
                            for child in echildren(node)]))
        return result
    return evaluate_stack(E(root).node,FRACTION_CACHE,one)

RAW_STAR_FRACTIONS=[literal_fraction(v.actual) for v in RAW]
RAW_STAR_NUMDEN_RETURNS=[dict(label=LABELS[i],actualRaw=RAW[i].actual.node,
    numerator=a.node,denominator=b.node,normalModulusReturn=RAW_RETURNS[i])
    for i,(a,b) in enumerate(RAW_STAR_FRACTIONS)]

if MEMBER:
    coefficient_fractions=[literal_fraction(v) for v in ORIGINAL_LOCAL_TAGS]
    target_num,target_den=literal_fraction(ORIGINAL_LOCAL_TARGET)
    prefix=[EO]
    for numerator,denominator in coefficient_fractions:
        prefix.append(prefix[-1]*denominator)
    suffix=[EO for _ in range(17)]
    for j in range(15,-1,-1):
        suffix[j]=coefficient_fractions[j][1]*suffix[j+1]
    denominator_product=prefix[-1]
    exact_denominator_quotients=[prefix[j]*suffix[j+1] for j in range(16)]
    FINAL_RAW_TAGS=[target_den*coefficient_fractions[j][0]*exact_denominator_quotients[j]
                    for j in range(16)]
    FINAL_RAW_TARGET=denominator_product*target_num
    ORIGINAL_RETURN.update(
        actualCoefficientFractions=[dict(num=a.node,den=b.node)
                                      for a,b in coefficient_fractions],
        actualTargetFraction=dict(num=target_num.node,den=target_den.node),
        actualDenominatorProduct=denominator_product.node,
        actualDenominatorQuotients=[v.node for v in exact_denominator_quotients],
        allSixteenOrdinaryTags=[v.node for v in FINAL_RAW_TAGS],
        ordinaryTarget=FINAL_RAW_TARGET.node,
        literalSourceCount=15,definingFaceTag=15,
        unknownPureRRemoved=False)
    RULES.append(dict(kind="complete_actual_NUM_DEN_RAW_positive_ordinary_return",
        exactFractionReturns=FRACTION_RETURNS,
        actualInversePayments=INVERSE_PAYMENT_RETURNS,
        allCurrentRecoveryStages=LOW_STAGE_RECORDS,
        targetNumerator=target_num.node,targetDenominator=target_den.node,
        prefix=[v.node for v in prefix],suffix=[v.node for v in suffix],
        denominatorProduct=denominator_product.node,
        actualDenominatorQuotients=[v.node for v in exact_denominator_quotients],
        allSixteenOrdinaryTags=[v.node for v in FINAL_RAW_TAGS],
        originalFifteen=[v.node for v in ACTUAL_ORIGINAL["rows"]],
        definingFace=raw_m.node,ordinaryTarget=FINAL_RAW_TARGET.node,
        identity="D_coeff*T_num=sum(T_den*a_i*(D_coeff/b_i)*RAW_i)+tag_m*mraw",
        allNilpotentsRetained=True,noSquarefreeReplacement=True,
        completeUnknownPureRCover=C_COVER,paidPureRPart=K_PAID))
    STAT["ordinaryRawReturns"]=15
    emit("COMPLETE_ORIGINAL_FIFTEEN_NUM_DEN_AND_DEFINING_FACE_RETURN",
        ordinaryRawSources=15,definingFace="mraw",originalTags=16,
        lowStages=7,parameterMatches=len(ORIGINAL_PARAMETER_CHECKS),
        actualInversePayments=len(INVERSE_PAYMENT_RETURNS),
        fractionRules=len(FRACTION_RETURNS),
        ordinaryTargetNode=FINAL_RAW_TARGET.node,
        allOrdinaryTagNodes=[v.node for v in FINAL_RAW_TAGS],
        fullPureRCover=uprofile(C_COVER),statistics=dict(STAT))


# Complete, lossless in-RAM proof archive. stdout deliberately contains
# only bounded profiles/counts/SHA, never the full DAG or coefficients.
# Shared containers and all exact polynomial coefficients are hashed once.
ARCHIVE_CONTAINERS=[]
ARCHIVE_CONTAINER_INDEX={}
ARCHIVE_RECORDS=[]
ARCHIVE_POLYNOMIALS=[]
ARCHIVE_POLY_INDEX={}

def archive(value):
    if value is None or isinstance(value,(str,int,bool)):
        return value
    if isinstance(value,fmpq):
        return {"rational":str(value)}
    if isinstance(value,E):
        return {"expression":value.node}
    if isinstance(value,fmpq_poly):
        key=("R_univariate",id(value))
        if key not in ARCHIVE_POLY_INDEX:
            ARCHIVE_POLY_INDEX[key]=len(ARCHIVE_POLYNOMIALS)
            ARCHIVE_POLYNOMIALS.append(("univariate",value,("R",)))
        return {"polynomial":ARCHIVE_POLY_INDEX[key]}
    if hasattr(value,"to_dict"):
        ambient=AUX_POLYNOMIALS.get(id(value),(None,("R","x","Y")))[1]
        key=("multivariate",id(value),tuple(ambient))
        if key not in ARCHIVE_POLY_INDEX:
            ARCHIVE_POLY_INDEX[key]=len(ARCHIVE_POLYNOMIALS)
            ARCHIVE_POLYNOMIALS.append(("multivariate",value,tuple(ambient)))
        return {"polynomial":ARCHIVE_POLY_INDEX[key]}
    if isinstance(value,CF):
        return {"coefficientField":value.field,"representative":archive(value.v)}
    if isinstance(value,(list,tuple,dict,BRat,RF)):
        key=id(value)
        if key not in ARCHIVE_CONTAINER_INDEX:
            ARCHIVE_CONTAINER_INDEX[key]=len(ARCHIVE_CONTAINERS)
            ARCHIVE_CONTAINERS.append(value)
            ARCHIVE_RECORDS.append(None)
        return {"container":ARCHIVE_CONTAINER_INDEX[key]}
    raise AssertionError(("unserializable complete proof operand",type(value).__name__))



RECEIPT=dict(
    invocation=EXPECTED["invocation"],fixedInput=EXPECTED,status=STATUS,
    statistics=dict(STAT),
    sourceDependencies=[
        "15464e274d9ebe7890ced29e22db052c9adf9226",
        "03a4995fb00cc029f244a9b67f91e134fd8ec58e",
        "6e20532390f2c1383f05e9372ddb23d54568238a",
        "c07d9c1fe76fe76c2eea728931ca16eb2ab5dd1a",
        "e3f734d9b05ce404e34843ea5ea792353c4860e6",
        "d18597051163b6ccac46a8f1b12420d97c91a225"],
    expressionNodes=EXPR,
    expressionPolynomialBindings=[dict(index=i,actualPolynomial=v)
                                  for i,v in enumerate(POLY_VALUES)],
    expressionRules=RULES,actualInverseOperands=INVERSE_OPERANDS,
    physicalParameters={k:v.actual.node for k,v in PARAM.items()},
    physicalVectors={name:[v.actual.node for v in PHYSICAL[name]]
                     for name in ("T0","T1","T2","TB","TC","trace","D1")},
    physicalF=PHYSICAL["F"].actual.node,
    physicalFifteen=[v.actual.node for v in RAW],
    allActualRawModulusReturns=RAW_RETURNS,
    allActualUnreducedRawNUMDEN=RAW_STAR_NUMDEN_RETURNS,
    allTNormalReturns=NORMAL_RETURNS,
    eightNumerators=NUM,eightDenominators=DEN,eightActualBridges=EIGHT_RETURNS,
    allActualDenominatorPayments=DEN_RETURNS,
    completeElevenMatrix=MATRIX,rowPolynomials=ROW_POLYS,rowMap=ROW_MAP,
    complete330OriginalMinorReturns=MINOR_RETURNS,
    establishedNecessaryInput=INPUT_RETURN,
    completeFactorization=FACTOR_RETURN,
    allFields=ALL_FIELD_RETURNS,allFieldModulusReturns=ALL_FIELD_MODULUS_RETURNS,
    allCoefficientFieldInverseWitnesses=FIELD_INVERSE_RETURNS,
    originalMultiplicityReturns=CLOSED_MULTIPLICITY_RETURNS,
    completeClosedProductReturns=CLOSED_PRODUCT_RETURNS,
    completeGlobalFieldReturn=GLOBAL_FIELD_RETURN,
    exactLowIdentities=AUX_VALUES,allSevenCurrentLowSteps=LOW_STAGE_RECORDS,
    completeFiniteDifferenceReturns=DIFFERENCE_RETURNS,
    completeLiteralMaps=SUBSTITUTION_RETURNS,
    allActualInversePayments=INVERSE_PAYMENT_RETURNS,
    completeLiteralFractions=FRACTION_RETURNS,
    finalEightOrdinaryDAGTags=[v.node for v in ORDINARY_EIGHT_TAGS],
    inputPureDenominator=D_CLEAR,inputPaidPurePart=K_PAID,inputC85=C85,
    completeOpenProduct=F_OPEN,completeClosedProduct=F_CLOSED,
    originalOrdinaryReturn=ORIGINAL_RETURN,
    ordinaryOriginalTags=[v.node for v in FINAL_RAW_TAGS],
    ordinaryOriginalTarget=FINAL_RAW_TARGET.node,
    noNormInverse=True,noChangedTarget=True,noRootSelection=True,
    noOldEntry=True,noOld330GenericScan=True,noSquarefreeReplacement=True,
    nonmemberScope="entire original phi^e retained; no physical-point claim")

archive_root=archive(RECEIPT)
cursor=0
while cursor<len(ARCHIVE_CONTAINERS):
    tick()
    value=ARCHIVE_CONTAINERS[cursor]
    if isinstance(value,dict):
        record=dict(type="dict",items=[[archive(k),archive(v)] for k,v in value.items()])
    elif isinstance(value,list):
        record=dict(type="list",items=[archive(v) for v in value])
    elif isinstance(value,tuple):
        record=dict(type="tuple",items=[archive(v) for v in value])
    elif isinstance(value,BRat):
        record=dict(type="BRat",numerator=archive(value.n),denominator=archive(value.d))
    elif isinstance(value,RF):
        record=dict(type="QQ_R_fraction",numerator=archive(value.n),denominator=archive(value.d))
    else:raise AssertionError(type(value).__name__)
    ARCHIVE_RECORDS[cursor]=record
    cursor+=1
assert all(value is not None for value in ARCHIVE_RECORDS)

encoder=json.JSONEncoder(sort_keys=True,separators=(",",":"),ensure_ascii=True)
archive_hash=hashlib.sha256()
archive_bytes=0
def hash_item(value):
    global archive_bytes
    for chunk in encoder.iterencode(value):
        tick()
        raw=chunk.encode("ascii")
        archive_hash.update(raw)
        archive_bytes+=len(raw)
    archive_hash.update(b"\n")
    archive_bytes+=1

hash_item(dict(format="complete-typed-ordinary-dag-v1",root=archive_root,
               containers=len(ARCHIVE_RECORDS),polynomials=len(ARCHIVE_POLYNOMIALS)))
for index,record in enumerate(ARCHIVE_RECORDS):
    hash_item(dict(container=index,record=record))
for index,(kind,value,ambient) in enumerate(ARCHIVE_POLYNOMIALS):
    if kind=="univariate":
        exact=[str(value[j]) for j in range(int(value.degree())+1)]
    else:
        exact=[[list(map(int,e)),str(c)] for e,c in sorted(value.to_dict().items())]
    hash_item(dict(polynomial=index,type=kind,variables=list(ambient),
                   completeExactCoefficients=exact))


source_bytes=open(__file__,"rb").read()
final_name=("FINAL_ENTIRE_MZERO_C85_ALL_FIELDS_ORIGINAL_ORDINARY_UNIT"
            if int(F_OPEN.degree())==0 else
            "FINAL_COMPLETE_C85_NECESSARY_OPEN_PRODUCT_ORIGINAL_RETURN")
emit(final_name,status=STATUS,sourceSHA256=hashlib.sha256(source_bytes).hexdigest(),
     inputSHA256=hashlib.sha256(input_bytes).hexdigest(),
     fields=len(FACTORS),allOriginalFactorsAndMultiplicities=True,
     supportClosed=STAT["supportClosedFactors"],
     scannedFields=len(FACTORS)-STAT["supportClosedFactors"],
     actualScans=STAT["fieldScans"],all330FormedBeforeEachDefinedFieldScan=True,
     fieldTargets=STAT["fieldTargets"],closedBases=STAT["fieldBases"],
     openFactors=STAT["openFactors"],openProduct=uprofile(F_OPEN),
     originalC85=uprofile(C85),inputKpaid=uprofile(K_PAID),
     xExponent=TOTAL_X_EXPONENT,paidSupportExponent=TOTAL_SUPPORT_EXPONENT,
     completeDAG=dict(expressions=len(EXPR),rules=len(RULES),
         sharedContainers=len(ARCHIVE_RECORDS),actualPolynomialLeaves=len(ARCHIVE_POLYNOMIALS),
         completeCanonicalBytes=archive_bytes,sha256=archive_hash.hexdigest(),
         fullValuesRetainedInRAM=True,fullDAGPrinted=False),
     ordinaryOriginalTarget=FINAL_RAW_TARGET.node,
     ordinaryOriginalTags=[v.node for v in FINAL_RAW_TAGS],
     originalSources=15,definingFaceTag="mraw",
     physicalSupport=["c","t","t-1","t+1","kappa","nu","u"],
     statistics=dict(STAT),peakRSSKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     includesAllDefinitionsFactorizationHashingAndOrdinaryReturn=True,
     noOld330GenericScan=True,noUnreturnedTailClaim=True)
signal.setitimer(signal.ITIMER_REAL,0)
