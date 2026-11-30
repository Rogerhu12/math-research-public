#!/usr/bin/env python3
"""FIRST: full E8 ramification two-row position source; fixed h(omega)^2.

This is a new physical four-jet/three-point-incidence input.
It neither imports nor continues any 3971 seven-source/module prefix.
All raw matrices and ordinary transport identities are formed first.
The only terminal test on each complete constant-algebra block is:
  degree zero: 1 in (Delta);
  degree one/two: the literal paid h(omega)^2 in (Delta);
  identically zero Delta: retain the entire block.
No eta module, omega-root choice, factor retry, or additional target.
Absolute 120 seconds / 1 GiB; outer driver 135 seconds.
Only small metadata, profiles, hashes, and counts are emitted.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120.0
import signal

def stop_budget(signum, frame):
    raise TimeoutError("absolute 120 second mathematical budget")

signal.signal(signal.SIGALRM, stop_budget)
signal.setitimer(signal.ITIMER_REAL, max(0.000001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import sys
import json
import hashlib
import math
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second mathematical budget")

def emit(stage, **values):
    tick()
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", invocation="ISP-8542-u0-ramification-E8-two-rows-h2-first",
     secondsBudget=120, addressSpaceBytes=1024**3, outerSeconds=135,
     mathematicalInvocation=1, priorTarget3971Continued=False,
     constantAlgebraDimension=8, fixedTarget="1 if degree 0; literal h^2 otherwise",
     python=sys.version.split()[0])

STAT = {
    "exactMultivariateDivisions": 0, "exactUnivariateDivisions": 0,
    "rawMatrixIdentities": 0, "paidActualDenominators": 0,
    "wholeE8Inverses": 0, "rhoTransportIdentities": 0,
    "constantSplits": 0, "coefficientComplementReturns": 0,
    "monicOmegaDivisions": 0, "ordinaryBlockReturns": 0,
    "crtIdentities": 0, "globalTelescopingSteps": 0,
}
CTX = fmpq_mpoly_ctx.get(("s", "rho", "omega"), "lex")
S, RHO, OM = CTX.gens()
ONE = CTX.constant(1)
ZERO = CTX.constant(0)

def mp(x):
    return x if hasattr(x, "to_dict") else CTX.constant(x)

def exact(a, b):
    tick()
    a, b = mp(a), mp(b)
    assert b
    q, r = divmod(a, b)
    assert not r and q*b == a
    STAT["exactMultivariateDivisions"] += 1
    return q

def profile(p):
    p = mp(p)
    entries = [(list(map(int, e)), str(c))
               for e, c in sorted(p.to_dict().items())]
    raw = json.dumps(entries, separators=(",", ":")).encode()
    return {"degrees": list(map(int, p.degrees())) if p else [-1]*3,
            "totalDegree": int(p.total_degree()) if p else -1,
            "terms": len(entries), "sha256": hashlib.sha256(raw).hexdigest()}

def up(x):
    return x if isinstance(x, fmpq_poly) else fmpq_poly([fmpq(x)])

UONE, UZERO, US = up(1), up(0), fmpq_poly([0, 1])

def udeg(p):
    return int(p.degree()) if p else -1

def monic(p):
    assert p
    return p / p[udeg(p)]

def uexact(a, b):
    tick()
    q, r = divmod(a, b)
    assert not r and q*b == a
    STAT["exactUnivariateDivisions"] += 1
    return q

def uxgcd(a, b):
    tick()
    oldr, r = a, b
    olds, s = UONE, UZERO
    oldt, t = UZERO, UONE
    while r:
        tick()
        q, rem = divmod(oldr, r)
        assert oldr == q*r+rem
        oldr, r = r, rem
        olds, s = s, olds-q*s
        oldt, t = t, oldt-q*t
    assert oldr
    lc = oldr[udeg(oldr)]
    g, aa, bb = oldr/lc, olds/lc, oldt/lc
    assert aa*a+bb*b == g
    return g, aa, bb

def ugcd(a, b):
    return uxgcd(a, b)[0]

def ulift(p):
    return sum((mp(p[i])*S**i for i in range(udeg(p)+1)), ZERO)

def ufrom(p):
    p = mp(p)
    entries = p.to_dict()
    assert all(int(e[1]) == 0 and int(e[2]) == 0 for e in entries)
    if not entries:
        return UZERO
    a = [fmpq(0)]*(1+max(int(e[0]) for e in entries))
    for e, c in entries.items():
        a[int(e[0])] += c
    return fmpq_poly(a)

def uprofile(p):
    return profile(ulift(p))

class Rat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n, d = mp(n), ONE if d is None else mp(d)
        assert d
        if not n:
            self.n, self.d = ZERO, ONE
            return
        if reduce:
            g = n.gcd(d)
            n, d = exact(n, g), exact(d, g)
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
        g = self.d.gcd(other.d)
        a, b = exact(self.d, g), exact(other.d, g)
        return Rat(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Rat(other))

    def __rsub__(self, other):
        return Rat(other)+(-self)

    def __mul__(self, other):
        other = Rat(other)
        if not self or not other:
            return Rat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return Rat(exact(self.n, g)*exact(other.n, h),
                   exact(self.d, h)*exact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        assert other
        return self*Rat(other.d, other.n, False)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return Rat(self.n**n, self.d**n, False)

    def __eq__(self, other):
        other = Rat(other)
        return self.n*other.d == other.n*self.d

def rprofile(r):
    return {"numerator": profile(r.n), "denominator": profile(r.d)}

def rpoly(r):
    r = Rat(r)
    return exact(r.n, r.d)

# The original kernel is fixed, not transformed by an arbitrary Gram change.
K = [[fmpq(a) for a in row] for row in [
    [0,0,0,0,5,-1], [0,0,0,-32,5,-1], [0,0,54,-4,5,0],
    [0,-32,-4,-8,0,0], [5,5,5,0,0,0], [-1,-1,0,0,0,0],
]]
def rational_inverse(a):
    n = len(a)
    b = [list(a[i])+[fmpq(int(i == j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        tick()
        k = next(i for i in range(j, n) if b[i][j])
        b[j], b[k] = b[k], b[j]
        c = b[j][j]
        b[j] = [x/c for x in b[j]]
        for i in range(n):
            if i != j and b[i][j]:
                c = b[i][j]
                b[i] = [x-c*y for x,y in zip(b[i], b[j])]
    out = [row[n:] for row in b]
    for i in range(n):
        for j in range(n):
            assert sum(a[i][k]*out[k][j] for k in range(n)) == int(i == j)
    return out
KI = rational_inverse(K)

def linpower(a, b, n):
    return [math.comb(n,j)*a**(n-j)*b**j for j in range(n+1)]

def mul_list(a, b):
    r = [ZERO]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] = r[i+j]+x*y
    return r

def mm(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), ZERO)
             for j in range(len(b[0]))] for i in range(len(a))]

def tr(a):
    return [list(row) for row in zip(*a)]

V = [mul_list(linpower(ONE,-ONE,5-i), linpower(RHO,-S,i)) for i in range(6)]
VN = [mul_list(linpower(-S,ONE,5-i), linpower(-RHO,ONE,i)) for i in range(6)]
SEP = RHO-S
for product in [mm(V,VN), mm(VN,V)]:
    for i in range(6):
        for j in range(6):
            assert product[i][j] == (SEP**5 if i == j else ZERO)
            STAT["rawMatrixIdentities"] += 1
KB = mm(mm(tr(V), K), V)
KIN = mm(mm(VN, KI), tr(VN))
for i in range(6):
    for j in range(6):
        assert sum((KB[i][k]*KIN[k][j] for k in range(6)), ZERO) == (
            SEP**10 if i == j else ZERO)
        STAT["rawMatrixIdentities"] += 1
assert KB[0][0] == ZERO and KB[0][1] == ZERO

# Every actual inverse below is a power of the already-paid support difference.
PAID_DEN_CACHE = set()
def paid_actual_den(d):
    d = mp(d)
    assert d
    key = str(d)
    if key in PAID_DEN_CACHE:
        return
    left = d
    while int(left.total_degree()) > 0:
        tick()
        g = left.gcd(SEP)
        assert int(g.total_degree()) > 0
        left = exact(left, g)
    assert int(left.total_degree()) == 0
    PAID_DEN_CACHE.add(key)
    STAT["paidActualDenominators"] += 1

gco = [KB[1][1],
       KB[1][2]-OM*KB[0][2],
       KB[1][3]-OM*KB[0][3],
       KB[1][4]-OM*KB[0][4]]
EPS_D = KB[1][5]-OM*KB[0][5]
a0 = gco+[ZERO,ZERO]
a1 = [ZERO]+gco+[ZERO]
a2 = [ZERO,ZERO]+gco
for j in range(6):
    assert a1[j] == KB[1][j]-OM*KB[0][j]-(EPS_D if j == 5 else ZERO)
RAW = [[Rat(sum((row[k]*KIN[k][col] for k in range(6)), ZERO), SEP**10)
        for col in [4,5]] for row in [a0,a2]]
AR, BR = RAW[0]
CR, DR = RAW[1]
HR = Rat(gco[3])
DETR = AR*DR-BR*CR
for r in [AR,BR,CR,DR,HR,DETR]:
    paid_actual_den(r.d)
# The omitted middle row has exactly the retained D-end error.
for col in [4,5]:
    lhs = Rat(sum((a1[k]*KIN[k][col] for k in range(6)), ZERO), SEP**10)
    rhs = Rat(-EPS_D*KIN[5][col], SEP**10)
    assert lhs == rhs
    STAT["rawMatrixIdentities"] += 1

# Complete etale constant algebra, with no irreducible factor or embedding choice.
E8 = 5*S**8+50*S**7+153*S**6-936*S**5-2888*S**4+15936*S**3-3392*S**2-25472*S+9600
EU = monic(ufrom(E8))
EP = ulift(EU)
assert E8 == 5*EP
AQ, BQ = S+1, -3*S**2-3*S-5
CQ, DQ = S**3-3*S**2+22*S, S**3-5*S**2
DELTA0 = BQ**2-3*AQ*CQ
LAMBDA0 = 9*AQ*DQ-BQ*CQ
LRHO, NRHO = 2*DELTA0, LAMBDA0
RHOREL = LRHO*RHO-NRHO
INV_RETURNS = []

def kmod(a):
    return divmod(a, EU)[1]

def kmul(a,b):
    return kmod(a*b)

def kpow(a,n):
    r = UONE
    for _ in range(n):
        r = kmul(r,a)
    return r

def kinv(a,label):
    g, v, q = uxgcd(a,EU)
    assert g == UONE
    v = kmod(v)
    q = uexact(UONE-v*a, EU)
    assert v*a+q*EU == UONE
    INV_RETURNS.append((label,a,v,q))
    STAT["wholeE8Inverses"] += 1
    return v

def ueval(p,x):
    r = fmpq(0)
    for i in range(udeg(p),-1,-1):
        r = r*x+p[i]
    return r

LRU, NRU = ufrom(LRHO), ufrom(NRHO)
rhoK = kmul(NRU,kinv(LRU,"old 2Delta0"))
rho_lift_error = uexact(LRU*rhoK-NRU,EU)
assert LRU*rhoK-NRU == EU*rho_lift_error
# Literal branch-independent old-support payment; no norm is assumed invertible.
linear_inverses = {}
for aa in [0,2,-6]:
    divisor = US-up(aa)
    eva = ueval(EU,fmpq(aa))
    assert eva
    quotient = uexact(EU-up(eva),divisor)
    inv = -quotient/eva
    assert divisor*inv+EU/eva == UONE
    linear_inverses[aa] = kmod(inv)
assert ueval(ufrom(E8),fmpq(0)) == 9600
assert ueval(ufrom(E8),fmpq(2)) == 13888
assert ueval(ufrom(E8),fmpq(-6)) == 1673280

ak,bk,ck,dk = [kmod(ufrom(v)) for v in [AQ,BQ,CQ,DQ]]
q_at_rho = kmul(ak,kpow(rhoK,3))+kmul(bk,kpow(rhoK,2))+kmul(ck,rhoK)+dk
assert not kmod(q_at_rho)
q_prime_at_rho = 3*kmul(ak,kpow(rhoK,2))+2*kmul(bk,rhoK)+ck
assert not kmod(q_prime_at_rho)
q_diag = -kmul(kpow(US,2),kmul(US-up(2),US+up(6)))
q_diag_inv = -kmul(kpow(linear_inverses[0],2),
                  kmul(linear_inverses[2],linear_inverses[-6]))
assert kmul(q_diag,q_diag_inv) == UONE
difference_q = kmul(ak,kmod(US**2+US*rhoK+rhoK**2))+kmul(bk,US+rhoK)+ck
sepK = kmod(US-rhoK)
sepKI = kmul(difference_q,q_diag_inv)
assert kmul(sepK,sepKI) == UONE
sep_error = uexact(sepK*sepKI-UONE,EU)
assert sepK*sepKI-UONE == EU*sep_error

SP = [UONE]
RP = [UONE]
def powers(cache,a,n):
    while len(cache) <= n:
        cache.append(kmul(cache[-1],a))
    return cache[n]

def eval_poly_k(p):
    p = mp(p)
    terms = p.to_dict()
    if not terms:
        return [UZERO]
    out = [UZERO]*(1+max(int(e[2]) for e in terms))
    for e,c0 in terms.items():
        tick()
        i,j,k = map(int,e)
        term = kmul(powers(SP,US,i),powers(RP,rhoK,j))*c0
        out[k] = kmod(out[k]+term)
    while len(out)>1 and not out[-1]:
        out.pop()
    return out

def olift(a):
    return sum((ulift(c0)*OM**i for i,c0 in enumerate(a)),ZERO)

def eval_rat_k(r,label):
    r = Rat(r)
    paid_actual_den(r.d)
    nn, dd = eval_poly_k(r.n), eval_poly_k(r.d)
    assert len(dd) == 1 and dd[0]
    iv = kinv(dd[0],"actual denominator "+label)
    return [kmul(a,iv) for a in nn]

LIFT = {}
for label, raw in [("A",AR),("B",BR),("C",CR),("D",DR),("h",HR),("Delta",DETR)]:
    v = eval_rat_k(raw,label)
    assert len(v) <= (3 if label == "Delta" else 2)
    LIFT[label] = olift(v)
AL,BL,CL,DL,HL,DETL = [LIFT[x] for x in ["A","B","C","D","h","Delta"]]
det_formation_error = exact(AL*DL-BL*CL-DETL,EP)
assert AL*DL-BL*CL == DETL+EP*det_formation_error

# Ordinary, unreduced rho transport.  The error is never just discarded in K8.
# For X = n/d and its polynomial representative f:
#   U(X-f) = QR*(2Delta0*rho-Lambda0) + QE*(E8/5),
#   U = (2Delta0)^m*d is a product of true old units.
BRIDGES = {}
def ordinary_bridge(raw,lift,label):
    raw = Rat(raw)
    difference = raw.n-raw.d*lift
    terms = difference.to_dict()
    m = max((int(e[1]) for e in terms),default=0)
    lp = [LRHO**j for j in range(m+1)]
    np = [NRHO**j for j in range(m+1)]
    homogenized = ZERO
    qr = ZERO
    for e,c0 in terms.items():
        tick()
        i,j,k = map(int,e)
        base = mp(c0)*S**i*OM**k
        homogenized = homogenized+base*lp[m-j]*np[j]
        for a in range(j):
            qr = qr+base*lp[m-1-a]*RHO**(j-1-a)*np[a]
    qe = exact(homogenized,EP)
    assert lp[m]*difference == RHOREL*qr+EP*qe
    U = lp[m]*raw.d
    assert Rat(U)*(raw-Rat(lift)) == Rat(RHOREL*qr+EP*qe)
    data = {"U":U,"QR":qr,"QE":qe,"rhoPower":m,"actualDen":raw.d,
            "raw":raw,"lift":lift}
    BRIDGES[label] = data
    STAT["rhoTransportIdentities"] += 1
    return data

for label,raw in [("A",AR),("B",BR),("C",CR),("D",DR),("h",HR),("Delta",DETR)]:
    ordinary_bridge(raw,LIFT[label],label)
ordinary_bridge(HR**2,HL**2,"literal_h_squared")
ordinary_bridge(Rat(1),ONE,"one")

SUPPORT_RAW = SEP*LRHO
SUPPORT_CACHE = set()
def paid_terminal_unit(p):
    p = mp(p)
    assert p
    key = str(p)
    if key in SUPPORT_CACHE:
        return
    left = p
    while int(left.total_degree())>0:
        tick()
        g = left.gcd(SUPPORT_RAW)
        assert int(g.total_degree())>0
        left = exact(left,g)
    assert int(left.total_degree())==0
    SUPPORT_CACHE.add(key)
    STAT["paidActualDenominators"] += 1

for data in BRIDGES.values():
    paid_terminal_unit(data["U"])

# Universal physical source data are names plus exact formulas in the input.
# No such name is silently treated as a new critical condition.
INHERITED_SOURCES = {
    "L0": "H4 L0 = sum ai ei ti^(-1) K(deltaBar,ui) - epsD M4 - sum Hr a0 Kbar^-1 er",
    "L2": "H4 L2 = sum ai ei ti K(deltaBar,ui) - epsD M6 - sum Hr a2 Kbar^-1 er",
    "epsD": "-K(deltaBar,uD)/gammaD",
    "rhoRelation": "2Delta0*rho-Lambda0 = (3A*rho+B) Q_t(s,rho)-9A Q(s,rho)",
    "E8": "s^2 E8 is the published full ordinary discriminant combination of Q and Q_t",
    "Hlow": "H0..H3 from the original FP coefficient identities and x1",
    "H4": "H4=(2 gamma m xi/gamma_w)*(-d x2^2/z), a paid conditional original unit",
    "Ki": "K(deltaBar,ui)=(2 gamma m/gamma_w)*(x1+y1+ei*zeta1)",
    "firstJets": "zeta1=-FP1/(6z); 2Hstar*y1=FN1-2N01*x1-2zU12*zeta1",
}
emit("ALL_RAW_TWO_ROWS_AND_ORDINARY_E8_RHO_BRIDGES",
     rawMatrixIdentities=STAT["rawMatrixIdentities"],
     rawRows=[[rprofile(x) for x in row] for row in RAW],
     rawHead=rprofile(HR), rawDeterminant=rprofile(DETR),
     reducedRows={k:profile(LIFT[k]) for k in ["A","B","C","D"]},
     reducedHead=profile(HL), reducedDeterminant=profile(DETL),
     ordinaryBridgeCount=len(BRIDGES),
     bridgeProfiles={k:{"U":profile(v["U"]),"rhoPower":v["rhoPower"],
                       "QR":profile(v["QR"]),"QE":profile(v["QE"])}
                     for k,v in BRIDGES.items()},
     actualInverseReturns=len(INV_RETURNS),
     inheritedOriginalFormulaCount=len(INHERITED_SOURCES),
     etaInverted=False, hInverted=False, unknownNormInverted=False)

# Polynomial arithmetic in omega over a complete QQ[s]/q algebra.
# q need not be irreducible; only monic omega division is used.
def omega_coefficients(p):
    terms = mp(p).to_dict()
    assert all(int(e[1]) == 0 for e in terms)
    if not terms:
        return [UZERO]
    m = max(int(e[2]) for e in terms)
    rows = []
    for j in range(m+1):
        rows.append(ufrom(sum((mp(c0)*S**int(e[0])
                             for e,c0 in terms.items() if int(e[2])==j),ZERO)))
    while len(rows)>1 and not rows[-1]:
        rows.pop()
    return rows

def oc(a,q):
    out = [divmod(x,q)[1] for x in a]
    while len(out)>1 and not out[-1]:
        out.pop()
    return out or [UZERO]

def oa(a,b,q):
    n = max(len(a),len(b))
    return oc([(a[i] if i<len(a) else UZERO)+(b[i] if i<len(b) else UZERO)
               for i in range(n)],q)

def om(a,b,q):
    out = [UZERO]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] = out[i+j]+x*y
    return oc(out,q)

def od_monic(a,b,q):
    tick()
    a,b = oc(a,q),oc(b,q)
    assert b[-1] == UONE
    r = list(a)
    out = [UZERO]*max(1,len(a)-len(b)+1)
    while len(r)>=len(b) and any(r):
        tick()
        j,c0 = len(r)-len(b),r[-1]
        out[j] = out[j]+c0
        for i,x in enumerate(b):
            r[i+j] = r[i+j]-c0*x
        r = oc(r,q)
    out = oc(out,q)
    assert oa(om(out,b,q),r,q) == a
    STAT["monicOmegaDivisions"] += 1
    return out,r

DCO = omega_coefficients(DETL)
DCO += [UZERO]*(3-len(DCO))
assert len(DCO)==3
SPLITS = []
BLOCKS = []
remaining = EU
for degree in [2,1,0]:
    if udeg(remaining)==0:
        break
    before = remaining
    g,gg0,gg1 = uxgcd(before,DCO[degree])
    component = uexact(before,g)
    assert gg0*before+gg1*DCO[degree] == g
    # This is the exact complementary split, not a selection of roots.
    cg,cu,cv = uxgcd(g,component)
    assert cg == UONE and cu*g+cv*component == UONE
    SPLITS.append((degree,before,g,component,gg0,gg1,cu,cv))
    STAT["constantSplits"] += 1
    STAT["coefficientComplementReturns"] += 1
    if udeg(component)>0:
        for j in range(degree+1,3):
            uexact(DCO[j],component)
        leadg,leadinv,leadq = uxgcd(DCO[degree],component)
        assert leadg == UONE
        leadinv = divmod(leadinv,component)[1]
        leadq = uexact(UONE-leadinv*DCO[degree],component)
        assert leadinv*DCO[degree]+leadq*component == UONE
        BLOCKS.append({"degree":degree,"q":component,"leadInverse":leadinv,
                       "leadComplement":leadq})
    remaining = g
if udeg(remaining)>0:
    for c0 in DCO:
        uexact(c0,remaining)
    BLOCKS.append({"degree":None,"q":remaining})
product = UONE
for item in BLOCKS:
    product = product*item["q"]
assert product == EU
# Full CRT is recorded even when none of the blocks is irreducible.
idempotents = []
for item in BLOCKS:
    q = item["q"]
    co = uexact(EU,q)
    g,iv,jv = uxgcd(co,q)
    assert g == UONE and iv*co+jv*q == UONE
    ee = divmod(iv*co,EU)[1]
    assert not divmod(ee-UONE,q)[1]
    assert not divmod(ee*ee-ee,EU)[1]
    idempotents.append(ee)
    STAT["crtIdentities"] += 2
assert not divmod(sum(idempotents,UZERO)-UONE,EU)[1]
for i in range(len(idempotents)):
    for j in range(i):
        assert not divmod(idempotents[i]*idempotents[j],EU)[1]
        STAT["crtIdentities"] += 1

emit("COMPLETE_CONSTANT_DEGREE_PARTITION",
     factors=[{"index":i,"constantDegree":udeg(b["q"]),
               "omegaDegree":b["degree"],"q":uprofile(b["q"])}
              for i,b in enumerate(BLOCKS)],
     productExactlyE8Div5=True, complementarySplits=len(SPLITS),
     crtIdentities=STAT["crtIdentities"],
     irreducibleFactorsSelected=False, embeddedRootsSelected=False)

# Common actual denominators of BOTH complete rows, not only their determinant.
DROWS = AR.d*BR.d*CR.d*DR.d
paid_actual_den(DROWS)
ROW0A,ROW0B = exact(DROWS,AR.d)*AR.n,exact(DROWS,BR.d)*BR.n
ROW2A,ROW2B = exact(DROWS,CR.d)*CR.n,exact(DROWS,DR.d)*DR.n
CD = BR.d*DR.d
paid_actual_den(CD)
BRD = BRIDGES["Delta"]
CLOSED = []
RETAINED = []
ALL_BLOCK_RESULTS = []

def ordinary_block_return(index,item,kind,coefficient,component_quotient):
    # First return to the raw rational rows, then multiply ALL their actual
    # denominators.  The literal target is an old-unit multiplier times
    # 1 or h_raw^2, never an arbitrary reduced representative.
    tb = BRIDGES["one" if kind=="one" else "literal_h_squared"]
    UT,UD = tb["U"],BRD["U"]
    U0 = CD*UT*UD
    paid_terminal_unit(U0)
    l0 = rpoly(Rat(U0*coefficient)*DR)
    l2 = rpoly(-Rat(U0*coefficient)*BR)
    rr = CD*(UD*tb["QR"]-UT*coefficient*BRD["QR"])
    ee = CD*(UD*tb["QE"]-UT*coefficient*BRD["QE"])
    qq = U0*component_quotient
    target = Rat(U0)*tb["raw"]
    assert target == Rat(l0)*AR+Rat(l2)*CR+Rat(rr*RHOREL+ee*EP+qq*ulift(item["q"]))
    assert Rat(l0)*BR+Rat(l2)*DR == Rat(0)
    literal = rpoly(Rat(DROWS)*target)
    out = [l0,l2,DROWS*ee,DROWS*rr]
    qout = DROWS*qq
    assert literal == out[0]*ROW0A+out[1]*ROW2A+out[2]*EP+out[3]*RHOREL+qout*ulift(item["q"])
    assert out[0]*ROW0B+out[1]*ROW2B == ZERO
    unit_multiplier = DROWS*U0
    paid_terminal_unit(unit_multiplier)
    assert literal == unit_multiplier*(ONE if kind=="one" else rpoly(HR**2))
    STAT["ordinaryBlockReturns"] += 1
    data = {"index":index,"q":item["q"],"kind":kind,"target":literal,
            "unitMultiplier":unit_multiplier,"multipliers":out,"qMultiplier":qout}
    CLOSED.append(data)
    return data

for index,item in enumerate(BLOCKS):
    tick()
    q,degree = item["q"],item["degree"]
    if degree is None:
        record = {"index":index,"constantDegree":udeg(q),"outcome":"retained-identically-zero-determinant",
                  "q":uprofile(q),"omegaDegree":None}
        RETAINED.append(item)
        ALL_BLOCK_RESULTS.append(record)
        emit("BLOCK_COMPLETE",**record,allTwoRowsRetained=True,etaZeroRetained=True)
        continue
    inv = item["leadInverse"]
    delta = oc([inv*c0 for c0 in DCO],q)
    assert len(delta)==degree+1 and delta[-1]==UONE
    delta_lift = olift(delta)
    delta_error = exact(delta_lift-ulift(inv)*DETL,ulift(q))
    assert delta_lift == ulift(inv)*DETL+ulift(q)*delta_error
    target_lift = ONE if degree==0 else HL**2
    quotient,remainder = od_monic(omega_coefficients(target_lift),delta,q)
    if any(remainder):
        record = {"index":index,"constantDegree":udeg(q),"omegaDegree":degree,
                  "outcome":"retained-fixed-h2-remainder",
                  "q":uprofile(q),"monicDelta":profile(delta_lift),
                  "fixedRemainder":profile(olift(remainder))}
        RETAINED.append(item)
        ALL_BLOCK_RESULTS.append(record)
        emit("BLOCK_COMPLETE",**record,allTwoRowsRetained=True,
             allOmegaRootsAndMultiplicityRetained=True,etaZeroRetained=True,
             alternateTargetAttempted=False)
        continue
    coefficient = ulift(inv)*olift(quotient)
    local_error = exact(target_lift-coefficient*DETL,ulift(q))
    assert target_lift == coefficient*DETL+ulift(q)*local_error
    kind = "one" if degree==0 else "literal-h-squared"
    returned = ordinary_block_return(index,item,kind,coefficient,local_error)
    record = {"index":index,"constantDegree":udeg(q),"omegaDegree":degree,
              "outcome":"closed","q":uprofile(q),"monicDelta":profile(delta_lift),
              "targetKind":kind,"literalTarget":profile(returned["target"]),
              "paidMultiplier":profile(returned["unitMultiplier"]),
              "ordinaryMultipliers":[profile(x) for x in returned["multipliers"]],
              "qMultiplier":profile(returned["qMultiplier"])}
    ALL_BLOCK_RESULTS.append(record)
    emit("BLOCK_COMPLETE",**record,ordinaryEtaConstantAndLinearCoordinatesReturned=True,
         actualBothRowDenominatorsReturned=True,inheritedEq26Eq27CompositionRetained=True)

# Complete, deliberately unexpanded ordinary global telescoping DAG.
# Leaves are already-verified exact polynomial identities above.  Every DAG
# operation is a ring addition or multiplication; no later arithmetic goal.
DAG = []
LEAF_HASHES = {}
def node(op,*args):
    index = len(DAG)
    DAG.append((op,)+args)
    return index
def leaf(p):
    key = json.dumps(profile(p),sort_keys=True,separators=(",",":"))
    if key not in LEAF_HASHES:
        LEAF_HASHES[key] = node("polynomial",key)
    return LEAF_HASHES[key]
def add(a,b):
    return node("add",a,b)
def mul(a,b):
    return node("multiply",a,b)

zeroN,oneN = leaf(ZERO),leaf(ONE)
product_T,product_qB = oneN,oneN
global_coefficients = [zeroN]*4
FC = UONE
q_multiplier_product = oneN
for item in CLOSED:
    # (P-C)T + C(T-qB) is the exact next (P*T-C*qB).
    tt = leaf(item["target"])
    oldC = product_qB
    global_coefficients = [
        add(mul(global_coefficients[j],tt),mul(oldC,leaf(item["multipliers"][j])))
        for j in range(4)]
    product_T = mul(product_T,tt)
    product_qB = mul(oldC,mul(leaf(ulift(item["q"])),leaf(item["qMultiplier"])))
    q_multiplier_product = mul(q_multiplier_product,leaf(item["qMultiplier"]))
    FC = FC*item["q"]
    STAT["globalTelescopingSteps"] += 1
FRET = uexact(EU,FC)
assert FRET*FC == EU
# FRET*product_T belongs to the four fixed ordinary sources.
# Since every product_T factor is a TRUE old unit in the original graph,
# FRET is the exact retained constant cover.  If FRET=1 this is ordinary 1.
retainedN = leaf(ulift(FRET))
final_target_node = mul(retainedN,product_T)
final_coefficients = [mul(retainedN,v) for v in global_coefficients]
final_coefficients[2] = add(final_coefficients[2],q_multiplier_product)
global_dag_digest = hashlib.sha256(
    json.dumps(DAG,separators=(",",":"),sort_keys=False).encode()).hexdigest()
assert sorted(b["q"].degree() for b in RETAINED) == sorted(
    b["q"].degree() for i,b in enumerate(BLOCKS)
    if not any(c0["index"]==i for c0 in CLOSED))
whole_closed = not RETAINED
assert whole_closed == (udeg(FRET)==0)

emit("FINAL_COMPLETE_FIXED_TWO_ROW_H2_COVER",
     wholeRamificationFaceExcluded=whole_closed,
     closedIndices=[x["index"] for x in CLOSED],
     retainedIndices=[r["index"] for r in ALL_BLOCK_RESULTS if r["outcome"]!="closed"],
     retainedConstantCover=uprofile(FRET),
     originalConstantMultiplicitiesPreserved=True,
     omegaMultiplicityAndEtaZeroPreserved=True,
     globalOrdinaryDAGReturned=True,globalDAGNodes=len(DAG),
     globalDAGSha256=global_dag_digest,
     primitiveOrdinaryBase=["DROWS*L0","DROWS*L2","E8/5","2Delta0*rho-Lambda0"],
     inheritedPrimitiveComposition="paper Eq26, Eq27, original low P/H jets and x1",
     onlyFixedTargetUsed=True, etaModuleAttempted=False,
     unknownNormInverted=False, importedOldTarget=False,
     statistics=STAT)
