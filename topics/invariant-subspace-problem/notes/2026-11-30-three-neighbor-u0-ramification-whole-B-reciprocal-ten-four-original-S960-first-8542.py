#!/usr/bin/env python3
"""FIRST: whole finite ramification base, reciprocal monic ten, all four originals.
All K8 components, both eta heads and their nilpotents, all ordered neighbor roots.
The complete four sources and thirty B-columns precede one fixed S_y**960 target.
No old h**2 target, no 3971 continuation, no root selection, no unknown norm inverse.
Absolute 120 seconds including imports; 1 GiB; outer 135 seconds.
Only profiles, hashes, counts, source labels and ordinary proof-DAG metadata.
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

emit("START",
     invocation="ISP-8542-20261130-ramification-whole-base-reciprocal-ten-four-S960-first",
     secondsBudget=120, addressSpaceBytes=1024**3, outerSeconds=135,
     mathematicalInvocation=1, fixedTarget="literal S_y**960",
     wholeK8=True, wholeOrderedRootAlgebra=True, allFourThenThirtyColumns=True,
     prior3971Or3988TargetRepeated=False, python=sys.version.split()[0])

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

# Only the already-proved necessary position polynomial is reconstructed.
# The old h**2 test and old degree-partition target are deliberately absent.
DCO = eval_rat_k(DETR,"Delta for new finite-base input")
DCO += [UZERO]*(3-len(DCO))
assert len(DCO)==3
leadg,leadinv,leadq=uxgcd(DCO[2],EU)
assert leadg==UONE
leadinv=kmod(leadinv)
leadq=uexact(UONE-leadinv*DCO[2],EU)
assert leadinv*DCO[2]+leadq*EU==UONE
DELTA_MONIC=olift([kmul(leadinv,c0) for c0 in DCO])
assert profile(DELTA_MONIC)["sha256"] == "cb86b66c908238975136430b6db18e2c8f8cbcd21ca3a7963c86b8128dcf6508"
DELTA_MONIC_ERROR=exact(DELTA_MONIC-ulift(leadinv)*DETL,EP)
assert DELTA_MONIC==ulift(leadinv)*DETL+EP*DELTA_MONIC_ERROR

# Both raw linear sources retain their actual denominators and rho errors.
DROWS=AR.d*BR.d*CR.d*DR.d
paid_actual_den(DROWS)
RAW_ROW0=(exact(DROWS,AR.d)*AR.n,exact(DROWS,BR.d)*BR.n)
RAW_ROW2=(exact(DROWS,CR.d)*CR.n,exact(DROWS,DR.d)*DR.n)
emit("RAW_POSITION_AND_TWO_ORIGINAL_ROWS",
     matrixIdentities=STAT["rawMatrixIdentities"],
     necessaryMonicOmega=profile(DELTA_MONIC),
     ordinaryRhoBridges=len(BRIDGES), oldSupportDenominators=STAT["paidActualDenominators"],
     originalRowsActualDenominator=profile(DROWS),
     oldH2TestPerformed=False, etaInverted=False, anyRootSelected=False)


# ---------------------------------------------------------------------------
# Exact finite-algebra and ordinary certificate engine.
# Every NF remainder has a polynomial cofactor.  Coefficients in a large
# terminal certificate are expression DAGs, never discarded quotient errors.
# ---------------------------------------------------------------------------
FCTX=fmpq_mpoly_ctx.get(("y","tb","ta","eta","omega","rho","s"),"lex")
YY,TB,TA,ETA,OO,RR,SS=FCTX.gens()
FONE,FZERO=FCTX.constant(1),FCTX.constant(0)
FV=[YY,TB,TA,ETA,OO,RR,SS]
FSTAT={"localPolynomialIdentities":0,"normalForms":0,"derivedRelations":0,
       "minimalPolynomialReturns":0,"wholeAlgebraInverses":0,
       "oldUnitLocalizations":0,"fittingReturns":0,
       "quotientBasisProducts":0,"ordinaryEliminations":0,
       "thirtyColumns":0,"globalBPivots":0,"rationalPivots":0}
MONO_CACHE={(0,)*7:FONE}
def fm(x):
    return x if hasattr(x,"to_dict") else FCTX.constant(x)
def fmono(e):
    e=tuple(map(int,e))
    if e in MONO_CACHE:
        return MONO_CACHE[e]
    p=FONE
    for v,n0 in zip(FV,e):
        if n0: p=p*v**n0
    if len(MONO_CACHE)<12000:
        MONO_CACHE[e]=p
    return p
def fbuild(d):
    return sum((fm(c)*fmono(e) for e,c in d.items() if c),FZERO)
def lift3(p):
    return fbuild({(0,0,0,0,int(e[2]),int(e[1]),int(e[0])):c
                   for e,c in mp(p).to_dict().items()})
def fprofile(p):
    p=fm(p)
    rows=[(list(map(int,e)),str(c)) for e,c in sorted(p.to_dict().items())]
    raw=json.dumps(rows,separators=(",",":")).encode()
    return {"degrees":list(map(int,p.degrees())) if p else [-1]*7,
            "terms":len(rows),"sha256":hashlib.sha256(raw).hexdigest()}
def coeffs(p,var):
    buckets={}
    for ee,c in fm(p).to_dict().items():
        e=list(map(int,ee)); j=e[var]; e[var]=0
        b=buckets.setdefault(j,{})
        et=tuple(e); b[et]=b.get(et,fmpq(0))+c
    return {j:fbuild(d) for j,d in buckets.items()}
def literal(a,b):
    tick()
    assert fm(a)==fm(b)
    FSTAT["localPolynomialIdentities"]+=1

class Expr:
    __slots__=("idx",)
    def __init__(self,idx): self.idx=idx
    def __add__(self,other): return dag.add(self,other)
    __radd__=__add__
    def __neg__(self): return dag.neg(self)
    def __sub__(self,other): return self+(-dag.wrap(other))
    def __rsub__(self,other): return dag.wrap(other)+(-self)
    def __mul__(self,other): return dag.mul(self,other)
    __rmul__=__mul__
    def __pow__(self,n0): return dag.power(self,n0)

class ExpressionDAG:
    def __init__(self):
        self.nodes=[]; self.atom_cache={}; self.op_cache={}; self.stream=hashlib.sha256()
    def atom(self,p):
        p=fm(p); key=str(p)
        if key not in self.atom_cache:
            i=len(self.nodes); self.nodes.append(("poly",p))
            self.stream.update((str(i)+":poly:"+key+"\n").encode())
            self.atom_cache[key]=i
        return Expr(self.atom_cache[key])
    def wrap(self,x): return x if isinstance(x,Expr) else self.atom(x)
    def op(self,kind,args):
        key=(kind,)+tuple(args)
        if key not in self.op_cache:
            self.op_cache[key]=len(self.nodes); self.nodes.append(key)
            self.stream.update((str(self.op_cache[key])+":"+repr(key)+"\n").encode())
        return Expr(self.op_cache[key])
    def add(self,a,b):
        a,b=self.wrap(a),self.wrap(b)
        if a.idx==EZ.idx:return b
        if b.idx==EZ.idx:return a
        if a.idx>b.idx:a,b=b,a
        return self.op("add",(a.idx,b.idx))
    def neg(self,a):
        a=self.wrap(a)
        if a.idx==EZ.idx:return a
        return self.op("neg",(a.idx,))
    def mul(self,a,b):
        a,b=self.wrap(a),self.wrap(b)
        if a.idx==EZ.idx or b.idx==EZ.idx:return EZ
        if a.idx==EONE.idx:return b
        if b.idx==EONE.idx:return a
        if a.idx>b.idx:a,b=b,a
        return self.op("mul",(a.idx,b.idx))
    def power(self,a,n0):
        a=self.wrap(a); assert isinstance(n0,int) and n0>=0
        if n0==0:return EONE
        if n0==1:return a
        return self.op("pow",(a.idx,n0))
    def digest(self):
        return self.stream.hexdigest()

dag=ExpressionDAG()
EZ=dag.atom(FZERO); EONE=dag.atom(FONE)

def cadd(a,b):
    out=dict(a)
    for k,v in b.items():
        out[k]=out.get(k,EZ)+v
        if out[k].idx==EZ.idx:del out[k]
    return out
def cscale(a,b):
    b=dag.wrap(b)
    if b.idx==EZ.idx:return {}
    return {k:v*b for k,v in a.items() if v.idx!=EZ.idx}
def csub(a,b):return cadd(a,cscale(b,-1))
def cc(k,v=1):return {k:dag.wrap(v)} if dag.wrap(v).idx!=EZ.idx else {}

REL=[]; ROOTS=[]; UNIT_IMAGES=[]; CHECKS=[]
FIRST_ZERO_CERT=None; FIRST_ZERO_RELATION_LIMIT=None; FIRST_ZERO_LABEL=None
def root_relation(p,label,source):
    p=fm(p); idx=len(REL)
    REL.append({"p":p,"label":label,"root":True,"source":source})
    ROOTS.append(idx); return idx
def root_expression(expr,label,source,actual_denominator):
    # Unexpanded TRUE polynomial numerator; no quotient representative is
    # silently substituted for this root.  It is never used as an NF divisor.
    idx=len(REL)
    REL.append({"p":None,"expression":dag.wrap(expr),"label":label,
                "root":True,"source":source,
                "actualDenominatorExpression":dag.wrap(actual_denominator)})
    ROOTS.append(idx)
    return idx
def derived_relation(p,multiplier,terms,label,proof,unit_labels=()):
    p=fm(p); multiplier=dag.wrap(multiplier); idx=len(REL)
    assert all(i<idx for i in terms)
    REL.append({"p":p,"label":label,"root":False,
                "multiplier":multiplier,"terms":dict(terms),
                "proof":proof,"unitLabels":list(unit_labels)})
    FSTAT["derivedRelations"]+=1
    return idx
def certify_literal_relation(p,terms,label):
    rhs=sum((fm(v)*REL[i]["p"] for i,v in terms.items()),FZERO)
    literal(p,rhs)
    return derived_relation(p,EONE,{i:dag.wrap(v) for i,v in terms.items()},
                            label,{"kind":"literal_polynomial"})
def note_unit(actual,image,system,label,source):
    # image is an original paid unit modulo retained earlier source relations.
    r,c0=system.nf(fm(actual)-fm(image),True)
    assert not r
    UNIT_IMAGES.append({"label":label,"actual":fm(actual),"image":fm(image),
                        "error":c0,"source":source})
    return label

class FiniteAlgebra:
    def setup(self,basis):
        self.basis=list(basis)
        self.dim=len(self.basis)
        self.bexps=[]
        for b in self.basis:
            d=b.to_dict()
            assert len(d)==1
            e,c=next(iter(d.items())); assert c==1
            self.bexps.append(tuple(map(int,e)))
        self.bindex={e:i for i,e in enumerate(self.bexps)}
    def vector(self,p):
        p=fm(p); out=[fmpq(0)]*self.dim
        for e,c in p.to_dict().items():
            key=tuple(map(int,e)); assert key in self.bindex
            out[self.bindex[key]]+=c
        return out
    def polynomial(self,v):
        assert len(v)==self.dim
        return sum((fm(c)*b for c,b in zip(v,self.basis) if c),FZERO)
    def red(self,p):return self.nf(fm(p),False)[0]
    def mul(self,a,b):return self.red(fm(a)*fm(b))
    def power(self,a,n0):
        a=self.red(a); r=self.red(1)
        while n0:
            tick()
            if n0&1:r=self.mul(r,a)
            n0//=2
            if n0:a=self.mul(a,a)
        return r
    def cv(self,p):return Certified.start(self,p)
    def zero_check(self,p,label):
        r,c0=self.nf(fm(p),True); assert not r
        CHECKS.append((label,c0))
        return c0

class RationalAlgebra(FiniteAlgebra):
    def __init__(self):self.setup([FONE])
    def nf(self,p,proof=False):
        p=fm(p)
        assert all(not any(map(int,e)) for e in p.to_dict())
        FSTAT["normalForms"]+=1
        return p,{}

class PolynomialOver:
    def __init__(self,parent,var):
        self.parent,self.var=parent,var
    def nf(self,p,proof=False):
        rem=FZERO; cert={}
        for j,c0 in coeffs(p,self.var).items():
            r,c1=self.parent.nf(c0,proof)
            mon=FV[self.var]**j
            rem+=r*mon
            if proof:cert=cadd(cert,cscale(c1,mon))
        FSTAT["normalForms"]+=1
        return rem,cert
    def red(self,p):return self.nf(p,False)[0]
    def cv(self,p):return Certified.start(self,p)

class MonicExtension(FiniteAlgebra):
    def __init__(self,parent,var,degree,rel_id):
        self.parent,self.var,self.degree,self.rel_id=parent,var,degree,rel_id
        self.relation=REL[rel_id]["p"]
        co=coeffs(self.relation,var)
        assert max(co)==degree and co[degree]==FONE
        assert all(j<degree or j==degree for j in co)
        self.setup([b*FV[var]**j for j in range(degree) for b in parent.basis])
    def nf(self,p,proof=False):
        p=fm(p); tick()
        q,r=divmod(p,self.relation)
        if proof:literal(p,q*self.relation+r)
        assert all(j<self.degree for j in coeffs(r,self.var))
        out=FZERO; cert=cc(self.rel_id,q) if proof and q else {}
        for j,c0 in coeffs(r,self.var).items():
            rr,cc0=self.parent.nf(c0,proof)
            m=FV[self.var]**j; out+=rr*m
            if proof:cert=cadd(cert,cscale(cc0,m))
        FSTAT["normalForms"]+=1
        return out,cert

class Certified:
    # Exact identity: x = p + sum(c[i] * REL[i]["p"]).
    __slots__=("A","x","p","c")
    def __init__(self,A,x,p,c):
        self.A,self.x,self.p,self.c=A,dag.wrap(x),fm(p),dict(c)
    @classmethod
    def start(cls,A,p):
        p=fm(p); r,c0=A.nf(p,True)
        return cls(A,dag.atom(p),r,c0)
    def wrap(self,x):
        if isinstance(x,Certified):
            assert x.A is self.A; return x
        return Certified.start(self.A,x)
    def __add__(self,other):
        other=self.wrap(other)
        r,c0=self.A.nf(self.p+other.p,True)
        return Certified(self.A,self.x+other.x,r,cadd(cadd(self.c,other.c),c0))
    __radd__=__add__
    def __neg__(self):return Certified(self.A,-self.x,-self.p,cscale(self.c,-1))
    def __sub__(self,other):return self+(-self.wrap(other))
    def __rsub__(self,other):return self.wrap(other)+(-self)
    def __mul__(self,other):
        other=self.wrap(other)
        r,c0=self.A.nf(self.p*other.p,True)
        # (X-pX)Y + pX(Y-pY) + (pX*pY-r)
        ct=cadd(cscale(self.c,other.x),cscale(other.c,self.p))
        return Certified(self.A,self.x*other.x,r,cadd(ct,c0))
    __rmul__=__mul__
    def __pow__(self,n0):
        assert isinstance(n0,int) and n0>=0
        r=self.wrap(1); a=self
        while n0:
            if n0&1:r=r*a
            n0//=2
            if n0:a=a*a
        return r

def zero_relation_from(A,p,multiplier,label,unit_labels=()):
    v=A.cv(multiplier)*A.cv(p)
    assert not v.p
    return derived_relation(p,dag.atom(multiplier),v.c,label,
                            {"kind":"verified_NF_with_all_cofactors"},
                            unit_labels)

class LinearQuotient(FiniteAlgebra):
    def __init__(self,parent,rel_ids,label):
        self.parent=parent; self.pivots={}
        self.label=label
        # ALL generators times ALL original parent basis vectors, fixed order.
        for rid in rel_ids:
            for j,b in enumerate(parent.basis):
                tick()
                value=parent.cv(REL[rid]["p"]*b)
                p=value.p
                witness=csub(cc(rid,b),value.c)
                vec=parent.vector(p)
                for pos in sorted(self.pivots):
                    if vec[pos]:
                        row,rrid=self.pivots[pos]
                        q0=vec[pos]
                        vec=[x-q0*y for x,y in zip(vec,row)]
                        witness=csub(witness,cc(rrid,q0))
                nz=next((i for i,x in enumerate(vec) if x),None)
                if nz is not None:
                    lead=vec[nz]; vec=[x/lead for x in vec]
                    witness=cscale(witness,fmpq(1)/lead)
                    poly=parent.polynomial(vec)
                    rrid=derived_relation(poly,EONE,witness,
                         label+" basis relation "+str(nz),
                         {"kind":"full_parent_ideal_span","source":rid,"basisIndex":j})
                    self.pivots[nz]=(vec,rrid)
                FSTAT["quotientBasisProducts"]+=1
        self.free=[i for i in range(parent.dim) if i not in self.pivots]
        self.setup([parent.basis[i] for i in self.free])
        global FIRST_ZERO_CERT,FIRST_ZERO_RELATION_LIMIT,FIRST_ZERO_LABEL
        if self.dim==0 and parent.dim and FIRST_ZERO_CERT is None:
            zero,ordinary_one=self.nf(FONE,True)
            assert not zero
            FIRST_ZERO_CERT=dict(ordinary_one)
            FIRST_ZERO_RELATION_LIMIT=len(REL)
            FIRST_ZERO_LABEL=label
            assert all(i<FIRST_ZERO_RELATION_LIMIT for i in FIRST_ZERO_CERT)
    def nf(self,p,proof=False):
        r,cert=self.parent.nf(p,proof)
        vec=self.parent.vector(r)
        for pos in sorted(self.pivots):
            row,rid=self.pivots[pos]
            if vec[pos]:
                c0=vec[pos]
                vec=[x-c0*y for x,y in zip(vec,row)]
                if proof:cert=cadd(cert,cc(rid,c0))
        out=self.parent.polynomial(vec)
        FSTAT["normalForms"]+=1
        return out,cert

def rational_span(A,columns,target):
    # Fixed input column order and least available coordinate pivot.
    # Return coefficients in the given columns; no field or root selection.
    pivots={}
    for j,col in enumerate(columns):
        tick()
        v=A.vector(A.red(col)); rep={j:fmpq(1)}
        for pos in sorted(pivots):
            row,rrep=pivots[pos]
            if v[pos]:
                z=v[pos]; v=[x-z*y for x,y in zip(v,row)]
                for k,c0 in rrep.items():
                    rep[k]=rep.get(k,fmpq(0))-z*c0
                    if not rep[k]:del rep[k]
        nz=next((i for i,x in enumerate(v) if x),None)
        if nz is not None:
            z=v[nz]; v=[x/z for x in v]
            rep={k:c0/z for k,c0 in rep.items()}
            pivots[nz]=(v,rep)
    v=A.vector(A.red(target)); out={}
    for pos in sorted(pivots):
        row,rep=pivots[pos]
        if v[pos]:
            z=v[pos]; v=[x-z*y for x,y in zip(v,row)]
            for k,c0 in rep.items():out[k]=out.get(k,fmpq(0))+z*c0
    if any(v):return None,len(pivots)
    return out,len(pivots)

def minimal_polynomial(A,a,label):
    # First dependence among 1,a,... on the WHOLE finite algebra.
    if A.dim==0:
        val=A.cv(1); assert not val.p
        return fmpq_poly([1]),val
    ar=A.red(a); powers0=[A.red(1)]; pivots={}
    for j in range(A.dim+1):
        tick()
        v=A.vector(powers0[j]); rep={j:fmpq(1)}
        for pos in sorted(pivots):
            row,rrep=pivots[pos]
            if v[pos]:
                z=v[pos]; v=[x-z*y for x,y in zip(v,row)]
                for k,c0 in rrep.items():
                    rep[k]=rep.get(k,fmpq(0))-z*c0
                    if not rep[k]:del rep[k]
        nz=next((i for i,x in enumerate(v) if x),None)
        if nz is None:
            assert rep.get(j)==1
            mu=fmpq_poly([rep.get(k,fmpq(0)) for k in range(j+1)])
            val=A.cv(0); aa=A.cv(a)
            for k in range(j,-1,-1):val=val*aa+fm(mu[k])
            assert not val.p
            FSTAT["minimalPolynomialReturns"]+=1
            CHECKS.append((label+" minimal polynomial",val.c))
            return mu,val
        z=v[nz]; pivots[nz]=([x/z for x in v],
                             {k:c0/z for k,c0 in rep.items()})
        powers0.append(A.mul(powers0[-1],ar))
    raise AssertionError("finite-algebra Krylov dependence missing")

def polynomial_eval_cv(A,p,a):
    r=A.cv(0); aa=A.cv(a)
    for i in range(udeg(p),-1,-1):r=r*aa+fm(p[i])
    return r

def unit_inverse(A,a,label):
    # None means NONUNIT IN THE ENTIRE ALGEBRA.  No fiber is removed.
    mu,proof=minimal_polynomial(A,a,label)
    if A.dim==0:
        iv=FZERO; A.zero_check(fm(a)*iv-1,label+" zero-algebra inverse")
        return iv
    if not mu[0]:return None
    pp=fmpq_poly([-mu[i+1]/mu[0] for i in range(udeg(mu))])
    iv=polynomial_eval_cv(A,pp,a).p
    A.zero_check(fm(a)*iv-1,label+" whole-algebra inverse")
    FSTAT["wholeAlgebraInverses"]+=1
    return iv

def localize_old(A,actual,label,source,paid_value=None):
    # Remove ONLY the already-paid unit's whole nilpotent primary component.
    # mu=a^r*h, h(0)!=0.  a^r*h(a)=0 is returned ordinarily before quotient.
    actual=fm(actual); aa=A.red(actual)
    if paid_value is None:
        note_unit(actual,aa,A,label,source)
    else:
        # The true paid numerator and its clearing bridge are in UNIT_IMAGES.
        # actual is only the finite element used by the unchanged algorithm.
        chk=A.cv(actual)
        assert chk.p==aa
        CHECKS.append((label+" working image reduction",chk.c))
    if A.dim==0:return A,FZERO
    mu,mpf=minimal_polynomial(A,actual,"old unit "+label)
    r=0
    while r<=udeg(mu) and not mu[r]:r+=1
    assert r<=udeg(mu)
    hp=fmpq_poly([mu[i] for i in range(r,udeg(mu)+1)])
    assert hp[0]
    hval=polynomial_eval_cv(A,hp,actual)
    if r:
        av=(paid_value if paid_value is not None else A.cv(actual))**r
        vv=av*A.cv(hval.p)
        # av*h(a) differs from mu(a) only by the retained h normal-form error.
        assert not vv.p
        hid=derived_relation(hval.p,av.x,vv.c,"old-unit localization "+label,
                             {"kind":"positive_power_minimal_polynomial",
                              "exponent":r,"minimalDegree":udeg(mu)},[label])
        A=LinearQuotient(A,[hid],"localize "+label)
    ip=fmpq_poly([-hp[i+1]/hp[0] for i in range(udeg(hp))])
    inverse=polynomial_eval_cv(A,ip,actual).p
    A.zero_check(actual*inverse-1,label+" localized ordinary inverse")
    FSTAT["oldUnitLocalizations"]+=1
    FSTAT["wholeAlgebraInverses"]+=1
    return A,inverse

def fitting(A,a,label):
    # Return e (unit part), inverse supported on e; complement retains all nil.
    if A.dim==0:return FZERO,FZERO
    mu,_=minimal_polynomial(A,a,label)
    r=0
    while r<=udeg(mu) and not mu[r]:r+=1
    hp=fmpq_poly([mu[i] for i in range(r,udeg(mu)+1)])
    if r==0:
        iv=unit_inverse(A,a,label+" all-unit")
        assert iv is not None
        return A.red(1),iv
    if udeg(hp)==0:return FZERO,FZERO
    xr=fmpq_poly([0]*r+[1])
    gg,uu,vv=uxgcd(xr,hp); assert gg==UONE
    ee=polynomial_eval_cv(A,uu*xr,a).p
    invp=fmpq_poly([-hp[i+1]/hp[0] for i in range(udeg(hp))])
    inv=A.mul(ee,polynomial_eval_cv(A,invp,a).p)
    for pp,lab in [(ee*ee-ee,"idempotent"),(fm(a)*inv-ee,"partial inverse"),
                   ((1-ee)*A.power(a,A.dim),"complete nilpotent complement")]:
        A.zero_check(pp,label+" "+lab)
    FSTAT["fittingReturns"]+=3
    return ee,inv

# Initial ordinary roots.  No extra derivative, mean or free Gram is added.
R_E8=root_relation(lift3(EP),"E8/5","whole original double-polar discriminant")
R_RHO=root_relation(lift3(RHOREL),"Rrho","original Q/QT ordinary difference")
R_L0=root_relation(lift3(RAW_ROW0[0])+ETA*lift3(RAW_ROW0[1]),
                   "raw fourth-P row zero",
                   "original Eq26 first row, Hlow and D-definition errors retained")
R_L2=root_relation(lift3(RAW_ROW2[0])+ETA*lift3(RAW_ROW2[1]),
                   "raw fourth-P row two",
                   "original Eq26 second row, Hlow and D-definition errors retained")

Q=RationalAlgebra()
K8=MonicExtension(Q,6,8,R_E8)
rho_rel=RR-lift3(ulift(rhoK))
r_rho=certify_literal_relation(
    lift3(LRHO)*rho_rel,
    {R_RHO:FONE,R_E8:-lift3(ulift(rho_lift_error))},
    "rho numerator identity")
# r_rho has polynomial L*rho_rel; use that literal equality to normalize by
# the already-paid whole K8 constant L, never by an unknown position norm.
R_RHOM=derived_relation(rho_rel,dag.atom(lift3(LRHO)),cc(r_rho),
                        "monic rho recovery",{"kind":"literal old-unit normalization"},
                        ["old 2Delta0"])
KR=MonicExtension(K8,5,1,R_RHOM)

def normalized_row(which):
    names=("A","B") if which==0 else ("C","D")
    first,second=[BRIDGES[z] for z in names]
    ua,ub=first["U"],second["U"]
    pa=lift3(LIFT[names[0]])+ETA*lift3(LIFT[names[1]])
    mul=lift3(DROWS*ua*ub)
    qr=lift3(DROWS*ub*first["QR"])+ETA*lift3(DROWS*ua*second["QR"])
    qe=lift3(DROWS*ub*first["QE"])+ETA*lift3(DROWS*ua*second["QE"])
    rawid=R_L0 if which==0 else R_L2
    terms={rawid:lift3(ua*ub),R_RHO:-qr,R_E8:-qe}
    literal(mul*pa,sum((v*REL[i]["p"] for i,v in terms.items()),FZERO))
    return derived_relation(pa,dag.atom(mul),
                 {i:dag.atom(v) for i,v in terms.items()},
                 "normalized full eta row "+str(which),
                 {"kind":"all_actual_denominators_and_rho_cofactors"},
                 ["old rho-s","old 2Delta0"])
R_NL0=normalized_row(0); R_NL2=normalized_row(2)
AA,BB,CC0,DD=[lift3(z) for z in [AL,BL,CL,DL]]
delta=lift3(DELTA_MONIC)
delta_error=lift3(DELTA_MONIC_ERROR-ulift(leadinv)*det_formation_error)
R_DELTA=certify_literal_relation(delta,
    {R_NL0:lift3(ulift(leadinv))*DD,
     R_NL2:-lift3(ulift(leadinv))*BB,R_E8:delta_error},
    "whole monic omega quadratic from the two original rows")
A0=MonicExtension(KR,4,2,R_DELTA)
HW=lift3(gco[3])
A,hinv=localize_old(A0,HW,"original cubic highest h_omega",
                    "actual D column and all three support differences")

# Ordinary full Fitting decomposition, with NO individual B or D inversion.
eb,vb=fitting(A,BB,"first eta head B")
ff=A.red(1-eb)
ed0,vd0=fitting(A,DD,"second eta head D")
ed=A.mul(ff,ed0); vd=A.mul(ff,vd0)
e0=A.red(1-eb-ed)
for expr,label in [(eb*ed,"orthogonal heads"),(e0*e0-e0,"remaining idempotent"),
                   (vb*BB-eb,"B supported inverse"),(vd*DD-ed,"D supported inverse"),
                   (e0*vb,"remaining times B inverse"),(e0*vd,"remaining times D inverse")]:
    A.zero_check(expr,label)
for head,lab in [(BB,"B16 on remaining component"),(DD,"D16 on remaining component")]:
    vvcheck=A.cv(e0)*(A.cv(head)**16)
    assert not vvcheck.p
    CHECKS.append((lab,vvcheck.c))
eta0=A.red(-vb*AA-vd*CC0)
r0=A.red(AA+BB*eta0); r2=A.red(CC0+DD*eta0)
# This actual whole-algebra membership is NOT inferred from physical emptiness.
cols=[A.mul(r,b) for r in [r0,r2] for b in A.basis]
member,erank=rational_span(A,cols,e0)
assert member is not None, "whole two-row e0 cofactor has not returned"
uu=A.red(sum((fm(c0)*A.basis[j%A.dim] for j,c0 in member.items()
             if j<A.dim),FZERO)) if A.dim else FZERO
vv=A.red(sum((fm(c0)*A.basis[j%A.dim] for j,c0 in member.items()
             if j>=A.dim),FZERO)) if A.dim else FZERO
uu=A.mul(e0,uu); vv=A.mul(e0,vv)
A.zero_check(e0-uu*r0-vv*r2,"e0 actual membership in the two recovered constant rows")
HH=A.red(uu*BB+vv*DD)
A.zero_check(e0*HH-HH,"H supported on e0")
hn=A.cv(HH)**31; assert not hn.p
CHECKS.append(("whole double-head nilpotent H31",hn.c))
AE=PolynomialOver(A,3)
L0,L2=REL[R_NL0]["p"],REL[R_NL2]["p"]
coef0=uu-HH*vb; coef2=vv-HH*vd
comb=AE.cv(coef0)*AE.cv(L0)+AE.cv(coef2)*AE.cv(L2)
assert comb.p==AE.red(e0+ETA*HH)
# F=e0-eta H+...+(eta H)^30 in the full unbounded eta polynomial ring.
F=A.red(e0); hp=A.red(1)
for j in range(1,31):
    hp=A.mul(hp,HH)
    F+=((-1)**j)*ETA**j*hp
ret=AE.cv(F)*comb
assert ret.p==A.red(e0)
e0terms=csub(cadd(cc(R_NL0,dag.atom(F)*coef0),
                  cc(R_NL2,dag.atom(F)*coef2)),ret.c)
R_E0=derived_relation(e0,EONE,e0terms,"entire eta double-head component",
                     {"kind":"e0_membership_then_31_term_geometric_return",
                      "memberRank":erank,"nilpotentPower":31})
gexpr=AE.cv(vb)*AE.cv(L0)+AE.cv(vd)*AE.cv(L2)+AE.cv(ETA)*AE.cv(e0)
eta_graph=ETA-eta0
assert gexpr.p==AE.red(eta_graph)
eta_nf=AE.cv(eta_graph)
terms=cadd(cadd(cc(R_NL0,vb),cc(R_NL2,vd)),cc(R_E0,ETA))
terms=cadd(terms,csub(eta_nf.c,gexpr.c))
R_ETAG=derived_relation(eta_graph,EONE,terms,"ordinary complete eta graph",
                        {"kind":"two partial inverses plus the full e0 return"})
CE=MonicExtension(A,3,1,R_ETAG)
C=LinearQuotient(CE,[R_NL0,R_NL2],"both full eta rows")
C,etainv=localize_old(C,ETA,"actual eta from the D column",
                     "true D column, gamma definition, Fi and H4 unit")
assert C.dim<=16
emit("ENTIRE_ETA_POSITION_ALGEBRA",
     dimension=C.dim,omegaEnvironment=16,
     e0ActualMembershipReturned=True,e0MembershipRank=erank,
     nilpotentPower=31,twoIndividualHeadsInverted=False,
     allFittingIdentitiesReturned=True,
     relations=len(REL),dagNodes=len(dag.nodes),statistics=dict(FSTAT))


# ---------------------------------------------------------------------------
# The SAME complete three-root support, followed only by true old unit images.
# The two monic extensions include all six orders and all initial multiplicity.
# ---------------------------------------------------------------------------
GC=[lift3(x) for x in gco]
KBF=[[lift3(x) for x in row] for row in KB]
KIF=[[lift3(x) for x in row] for row in KIN]
raw_gA=sum((GC[j]*TA**j for j in range(4)),FZERO)
raw_gB=sum((GC[j]*TB**j for j in range(4)),FZERO)
R_GA=root_relation(raw_gA,"original first-jet cubic at neighbor A",
                   "K(v1,vA)-omega K(v0,vA), actual support and scale retained")
R_GB=root_relation(raw_gB,"original first-jet cubic at neighbor B",
                   "same cubic, no selected embedding or discarded root")
hiv=unit_inverse(C,HW,"already-localized cubic highest coefficient")
assert hiv is not None
gmon=[C.red(hiv*GC[j]) for j in range(3)]+[FONE]
CA=PolynomialOver(C,2)
qa=TA**3+gmon[2]*TA**2+gmon[1]*TA+gmon[0]
va=CA.cv(HW)*CA.cv(qa)-CA.cv(raw_gA)
assert not va.p
R_QA=derived_relation(qa,dag.atom(HW),cadd(cc(R_GA),va.c),
                      "whole ordered first neighbor cubic",
                      {"kind":"original first-jet monic normalization"},
                      ["original cubic highest h_omega"])
B3=MonicExtension(C,2,3,R_QA)
qb=TB**2+(gmon[2]+TA)*TB+gmon[1]+gmon[2]*TA+TA**2
BC=PolynomialOver(B3,1)
vab=BC.cv(HW*(TB-TA))*BC.cv(qb)-BC.cv(raw_gB)+BC.cv(raw_gA)
assert not vab.p
R_QB=derived_relation(qb,dag.atom(HW*(TB-TA)),
                      cadd(csub(cc(R_GB),cc(R_GA)),vab.c),
                      "whole ordered complementary neighbor quadratic",
                      {"kind":"ordinary cubic difference quotient"},
                      ["original cubic highest h_omega","original support difference B-A"])
B6=MonicExtension(B3,1,2,R_QB)
TC=-gmon[2]-TA-TB
TT=[TA,TB,TC]
for i,ti in enumerate(TT):
    B6.zero_check(sum((GC[j]*ti**j for j in range(4)),FZERO),
                  "same full cubic at neighbor "+str(i))
assert B6.dim<=96

def kernel_coeff_at(ti,j):
    return sum((ti**i*KBF[i][j] for i in range(6)),FZERO)
def kernel_pair(ti,tj):
    return sum((ti**i*tj**j*KBF[i][j]
                for i in range(6) for j in range(6)),FZERO)

SUPPORT=[]
for i,ti in enumerate(TT):
    SUPPORT.append((ti,"t_"+str(i),"true neighbor separated from zero"))
for i,j in [(0,1),(0,2),(1,2)]:
    SUPPORT.append((TT[i]-TT[j],"support difference "+str(i)+str(j),
                    "five distinct reduced physical support points"))
KAPPAS=[kernel_coeff_at(ti,0) for ti in TT]
KDI=[kernel_coeff_at(ti,5) for ti in TT]
KPAIR={(i,j):kernel_pair(TT[i],TT[j]) for i,j in [(0,1),(0,2),(1,2)]}
for i in range(3):
    SUPPORT.append((KAPPAS[i],"kappa_"+str(i),"actual nonzero neighbor and actual scales"))
    SUPPORT.append((KDI[i],"D edge kernel "+str(i),"original full K4 D-neighbor edge"))
for ij,p in KPAIR.items():
    SUPPORT.append((p,"triangle edge kernel "+str(ij),"original full K4 triangle edge"))

def localized_product(A,atoms,label,paid_value=None,clearing_value=None):
    total=A.cv(1)
    for actual,lab,source in atoms:
        total=total*A.cv(actual)
    if paid_value is None:
        paid_value=total
        clearing_value=A.cv(1)
    assert paid_value.A is A and clearing_value.A is A
    clearing_error=paid_value-clearing_value*total
    assert not clearing_error.p
    UNIT_IMAGES.append({"label":label,"actualExpression":paid_value.x,
                        "clearingExpression":clearing_value.x,
                        "image":total.p,"ordinaryClearingError":clearing_error.c,
                        "source":[{"label":lab,"source":src} for _,lab,src in atoms]})
    # The finite element and its minimal polynomial are UNCHANGED.  Only its
    # positive ordinary multiplier is the true old-unit clearing numerator.
    out,iv=localize_old(A,total.p,label,"true old-unit numerator with full clearing bridge",
                       paid_value=paid_value)
    aa=[out.red(p) for p,_,_ in atoms]
    pre=[out.red(1)]
    for p in aa:pre.append(out.mul(pre[-1],p))
    suf=[FZERO]*(len(aa)+1);suf[-1]=out.red(1)
    for j in range(len(aa)-1,-1,-1):suf[j]=out.mul(aa[j],suf[j+1])
    inverses=[]
    for j,(actual,lab,src) in enumerate(atoms):
        inv=out.mul(iv,out.mul(pre[j],suf[j+1]))
        out.zero_check(actual*inv-1,"literal support inverse "+lab)
        inverses.append(inv)
    return out,inverses

B,SUPPORT_INV=localized_product(B6,SUPPORT,"all literal pure support units")
INV_ATOM={str(p):iv for (p,_,_),iv in zip(SUPPORT,SUPPORT_INV)}
def known_inverse(A,p,label):
    p=fm(p)
    if str(p) in INV_ATOM:iv=A.red(INV_ATOM[str(p)])
    elif str(-p) in INV_ATOM:iv=-A.red(INV_ATOM[str(-p)])
    else:
        iv=unit_inverse(A,p,label)
        assert iv is not None,"unpaid nonunit requested: "+label
    A.zero_check(p*iv-1,label+" exact whole inverse")
    return iv
IK=[known_inverse(B,p,"kappa "+str(i)) for i,p in enumerate(KAPPAS)]
# Kbar^-1 is the ORIGINAL fixed inverse with its ordinary sep denominator.
ISEP=-lift3(ulift(sepKI))
B.zero_check((RR-SS)*ISEP-1,"whole original frame difference inverse")
IS10=B.power(ISEP,10)
WV=[B.red(IS10*(KIF[j][4]+ETA*KIF[j][5])) for j in range(6)]
for j in range(6):
    B.zero_check((RR-SS)**10*WV[j]-(KIF[j][4]+ETA*KIF[j][5]),
                  "actual inverse-frame coordinate "+str(j))

FPOL=[]
for i,ti in enumerate(TT):
    row=[]
    for j in range(6):
        rr=kernel_coeff_at(ti,j)
        fij=B.red(IK[i]*rr)
        B.zero_check(KAPPAS[i]*fij-rr,
                     "actual polar denominator "+str(i)+":"+str(j))
        row.append(fij)
    FPOL.append(row)
ELL=[]; ELL_RAW_NUM=[]; ELL_RAW_DEN=[]; ELL_CLEAR_ERRORS=[]
for i in range(3):
    j,k=[z for z in range(3) if z!=i]
    iv1=known_inverse(B,TT[i]-TT[j],"neighbor difference for Lagrange")
    iv2=known_inverse(B,TT[i]-TT[k],"neighbor difference for Lagrange")
    alph=B.red((WV[2]-(TT[j]+TT[k])*WV[1]+TT[j]*TT[k]*WV[0])*iv1*iv2)
    ell=B.red(KAPPAS[i]*alph)
    ELL.append(ell)
    rawnum=KAPPAS[i]*(
        (KIF[2][4]+ETA*KIF[2][5])
        -(TT[j]+TT[k])*(KIF[1][4]+ETA*KIF[1][5])
        +TT[j]*TT[k]*(KIF[0][4]+ETA*KIF[0][5]))
    rawden=(RR-SS)**10*(TT[i]-TT[j])*(TT[i]-TT[k])
    # TRUE ell=rawnum/rawden.  Keep this even if its canonical image is zero.
    clear=B.cv(rawnum)-B.cv(rawden)*B.cv(ell)
    assert not clear.p
    ELL_RAW_NUM.append(rawnum); ELL_RAW_DEN.append(rawden)
    ELL_CLEAR_ERRORS.append(clear.c)
    CHECKS.append(("literal ell numerator/denominator "+str(i),clear.c))
for j in range(6):
    e=sum((ELL[i]*FPOL[i][j] for i in range(3)),FZERO)
    e-=FONE if j==4 else ETA if j==5 else FZERO
    B.zero_check(e,"full E-star matching coefficient "+str(j))
# In particular the omitted middle row is returned through its actual epsilon_D.
B.zero_check(lift3(EPS_D),"middle-row actual D error via whole E8/Rrho")
B.zero_check(sum(ELL,FZERO),"full ell sum")
B.zero_check(sum((ELL[i]*FPOL[i][5] for i in range(3)),FZERO)-ETA,
             "full eta matching")
B.zero_check(sum((ELL[i]*FPOL[i][4] for i in range(3)),FZERO)-1,
             "full fourth coefficient matching")

ELL_NUM_PRODUCT=B.cv(1); ELL_DEN_PRODUCT=B.cv(1)
for pn,pd in zip(ELL_RAW_NUM,ELL_RAW_DEN):
    ELL_NUM_PRODUCT=ELL_NUM_PRODUCT*B.cv(pn)
    ELL_DEN_PRODUCT=ELL_DEN_PRODUCT*B.cv(pd)
B,ELL_INV=localized_product(
    B,[(p,"ell_"+str(i),"actual E-star/H4 coefficient and original Fi/scale")
       for i,p in enumerate(ELL)],
    "all three true E-star coefficients",
    paid_value=ELL_NUM_PRODUCT,clearing_value=ELL_DEN_PRODUCT)
av,bv,cv=[B.red(p) for p in ELL]
ia,ib,ic=[B.red(p) for p in ELL_INV]
et=B.red(ETA)
ie=unit_inverse(B,ETA,"already-paid actual eta")
assert ie is not None
assert B.red(av+bv+cv)==FZERO
B.zero_check(av*ia-1,"ell A inverse")
B.zero_check(bv*ib-1,"ell B inverse")
B.zero_check(cv*ic-1,"ell C inverse")
B.zero_check(et*ie-1,"actual eta inverse")
KK=[B.red(row[5]) for row in FPOL]
LL=[B.red(row[4]) for row in FPOL]
HIJ={}
for ij,raw in KPAIR.items():
    i,j=ij
    hij=B.red(raw*IK[i]*IK[j])
    B.zero_check(KAPPAS[i]*KAPPAS[j]*hij-raw,"normalized original triangle edge "+str(ij))
    HIJ[ij]=hij
B.zero_check(sum((ELL[i]*KK[i] for i in range(3)),FZERO)-ETA,
             "eta matching after all genuine support localizations")
B.zero_check(sum((ELL[i]*LL[i] for i in range(3)),FZERO)-1,
             "fourth matching after all genuine support localizations")
assert B.dim<=96
emit("WHOLE_ORDERED_SUPPORT_AND_MATCHING",
     baseDimension=B.dim,constantPositionBound=16,orderedRootBound=6,
     allSixOrders=True,anyEmbeddingSelected=False,anyUnknownNormInverted=False,
     tMinusOneLocalized=False,matchingCoefficients=6,
     literalSupportAtoms=len(SUPPORT)+3+2,
     relations=len(REL),dagNodes=len(dag.nodes),statistics=dict(FSTAT))

# ---------------------------------------------------------------------------
# ALL FOUR TRUE SOURCES in the same B[y], with their actual denominators.
# No ordinary scalar coefficient is recovered from a fabricated free Gram.
# ---------------------------------------------------------------------------
BY=PolynomialOver(B,0)

class TrueFractionModel:
    # cv is the UNCHANGED working Certified value.  n/d is the true expression.
    # Exact polynomial bridge: d*cv.x - n = sum(error[i]*REL[i]["p"]).
    # Only old geometric denominators occur in d.  No fraction is evaluated,
    # no norm is inverted, and this layer makes no additional membership test.
    __slots__=("cv","n","d","error")
    def __init__(self,cv,n,d,error):
        self.cv,self.n,self.d,self.error=cv,dag.wrap(n),dag.wrap(d),dict(error)
    @property
    def A(self):return self.cv.A
    @property
    def x(self):return self.cv.x
    @property
    def p(self):return self.cv.p
    @property
    def c(self):return self.cv.c
    @classmethod
    def literal(cls,p):
        p=fm(p)
        return cls(BY.cv(p),dag.atom(p),EONE,{})
    @classmethod
    def primitive(cls,working,numerator,denominator,label):
        w=BY.cv(working)
        clear=BY.cv(denominator)*w-BY.cv(numerator)
        assert not clear.p
        CHECKS.append((label+" actual fraction bridge",clear.c))
        return cls(w,dag.atom(numerator),dag.atom(denominator),clear.c)
    def wrap(self,other):
        if isinstance(other,TrueFractionModel):
            assert other.A is self.A
            return other
        return TrueFractionModel.literal(other)
    def __add__(self,other):
        other=self.wrap(other)
        return TrueFractionModel(
            self.cv+other.cv,self.n*other.d+other.n*self.d,self.d*other.d,
            cadd(cscale(self.error,other.d),cscale(other.error,self.d)))
    __radd__=__add__
    def __neg__(self):
        return TrueFractionModel(-self.cv,-self.n,self.d,cscale(self.error,-1))
    def __sub__(self,other):return self+(-self.wrap(other))
    def __rsub__(self,other):return self.wrap(other)+(-self)
    def __mul__(self,other):
        other=self.wrap(other)
        # Dx*Dy*wx*wy-Nx*Ny = Dy*wy*(Dx*wx-Nx)+Nx*(Dy*wy-Ny).
        return TrueFractionModel(
            self.cv*other.cv,self.n*other.n,self.d*other.d,
            cadd(cscale(self.error,other.d*other.x),
                 cscale(other.error,self.n)))
    __rmul__=__mul__
    def __pow__(self,n0):
        assert isinstance(n0,int) and n0>=0
        r=self.wrap(1); a=self
        while n0:
            if n0&1:r=r*a
            n0//=2
            if n0:a=a*a
        return r

def yc(p):
    return p if isinstance(p,TrueFractionModel) else TrueFractionModel.literal(p)
def ysum(items):
    out=yc(0)
    for p in items:out=out+p
    return out
ay,by,cy=[
    TrueFractionModel.primitive(work,nn,dd,"ell "+str(i))
    for i,(work,nn,dd) in enumerate(zip([av,bv,cv],ELL_RAW_NUM,ELL_RAW_DEN))]
MKK=[TrueFractionModel.primitive(KK[i],kernel_coeff_at(TT[i],5),KAPPAS[i],
                                "true polar fifth "+str(i)) for i in range(3)]
MLL=[TrueFractionModel.primitive(LL[i],kernel_coeff_at(TT[i],4),KAPPAS[i],
                                "true polar fourth "+str(i)) for i in range(3)]
MHIJ={ij:TrueFractionModel.primitive(HIJ[ij],raw,KAPPAS[ij[0]]*KAPPAS[ij[1]],
                                   "true normalized triangle "+str(ij))
       for ij,raw in KPAIR.items()}
y=yc(YY)
Ay=ay-by*y
By=ay+cy*y
Jy=ay**2+2*ay*(cy-by)*y-3*by*cy*y**2
Hy=ay*(ay+2*by)+2*by*cy*y
qh=[ay*(ay+2*cy*y)*(ay-2*by*y),
    Hy*(ay-2*by*y),-Hy*(ay+2*cy*y)]
ZZ=[Ay*By,-by*y*By,cy*y*Ay]
assert ysum(qh).p==B.red(av**3)
for zq,lab in [(ysum(qh)-ay**3,"pi sum exact matching"),
               (yc(sum((ELL[i]*KK[i] for i in range(3)),FZERO))-yc(ETA),
                "actual eta match before P15"),
               (yc(sum((ELL[i]*LL[i] for i in range(3)),FZERO))-yc(1),
                "actual fourth match before P14")]:
    assert not zq.p;CHECKS.append((lab,zq.c))
def AH(uu):
    return ysum(qh[i]*yc(uu[i]) for i in range(3))
def BH(uu,vv):
    return ysum(qh[i]*ZZ[i]*yc(uu[i])*yc(vv[i]) for i in range(3))
TY=ysum(qh[i]*qh[j]*MHIJ[i,j] for i,j in [(0,1),(0,2),(1,2)])
def S1H(uu,vv):
    return ysum(qh[i]*qh[j]*MHIJ[i,j]*
                (ZZ[i]**2*yc(uu[i])*yc(vv[i])+ZZ[j]**2*yc(uu[j])*yc(vv[j]))
                for i,j in [(0,1),(0,2),(1,2)])
def S2H(uu):
    return ysum(qh[i]*qh[j]*MHIJ[i,j]*
                (ZZ[i]*yc(uu[i])+ZZ[j]*yc(uu[j]))
                for i,j in [(0,1),(0,2),(1,2)])
def S3H(uu,vv):
    return ysum(qh[i]*qh[j]*MHIJ[i,j]*ZZ[i]*ZZ[j]*
                (yc(uu[i])*yc(vv[j])+yc(uu[j])*yc(vv[i]))
                for i,j in [(0,1),(0,2),(1,2)])

Ak,Al=AH(MKK),AH(MLL)
Bkk,Bkl=BH(MKK,MKK),BH(MKK,MLL)
C15=ysum(qh[i]*ZZ[i]**2*MKK[i]**3 for i in range(3))
C14=ysum(qh[i]*ZZ[i]**2*MKK[i]**2*MLL[i] for i in range(3))
NUM15=2*ay**6*C15-3*ay**3*Jy*Ak*Bkk+Jy**2*Ak**3
NUM14=3*(2*ay**6*C14-ay**3*Jy*(Al*Bkk+2*Ak*Bkl)+Jy**2*Ak**2*Al)
def raw_N_num(uu,vv):
    au,avv=AH(uu),AH(vv)
    return (2*ay**6*S1H(uu,vv)
            -ay**3*Jy*(TY*BH(uu,vv)+au*S2H(vv)+avv*S2H(uu))
            +Jy**2*TY*au*avv+ay**6*S3H(uu,vv))
NUMN0,NUMN1=raw_N_num(MKK,MKK),raw_N_num(MKK,MLL)
DENP=(8*ay**9*Jy**2)
DENN=(16*ay**12*Jy**2)
RAW_FOUR=[NUM15,NUM14,NUMN0,NUMN1]
RAW_DEN=[DENP,DENP,DENN,DENN]
ORIGINAL_TAGS=[
    "true P highest coefficient 15",
    "true P highest coefficient 14",
    "true H10 minus 2*d*delta*P15, with epsilon_m/epsilon_0 errors",
    "true H9 minus (4/3)*d*delta*P14, with epsilon_m/epsilon_0 errors",
]
FOUR_IDS=[]; REAL_FOUR_IDS=[]; TRUE_NUM=[]; TRUE_DEN=[]
for i,rr in enumerate(RAW_FOUR):
    dd=RAW_DEN[i]
    # The TRUE rational source is (rr.n/rr.d)/(dd.n/dd.d).
    tn=rr.n*dd.d
    td=rr.d*dd.n
    TRUE_NUM.append(tn); TRUE_DEN.append(td)
    realid=root_expression(tn,"true cleared four-source numerator "+str(i),{
        "originalTag":ORIGINAL_TAGS[i],
        "trueNumeratorExpression":tn.idx,"actualDenominatorExpression":td.idx,
        "workingDenominatorExpression":dd.x.idx,
        "ordinaryNumeratorSubstitution":{str(k):v.idx for k,v in rr.error.items()},
        "ordinaryDenominatorSubstitution":{str(k):v.idx for k,v in dd.error.items()},
        "originalPowersAndScales":
          ["lambda_sc","gamma_w","actual gamma_D definition","Fi and full E-star",
           "epsilon_0","epsilon_m","original coefficient inverse Sym15/Sym10"]},td)
    REAL_FOUR_IDS.append(realid)
    # td*rr.p-dd.x*tn =
    #   dd.n*(rr.d*rr.x-rr.n)-rr.n*(dd.d*dd.x-dd.n)-td*(rr.x-rr.p).
    bridge=csub(csub(cscale(rr.error,dd.n),cscale(dd.error,rr.n)),
                cscale(rr.c,td))
    rid=derived_relation(rr.p,td,cadd(cc(realid,dd.x),bridge),
        "working four-source numerator "+str(i),
        {"kind":"true_fraction_substitution_and_actual_denominator",
         "trueRoot":realid,"trueDenominatorExpression":td.idx,
         "workingDenominatorExpression":dd.x.idx},
        ["actual old P/N denominator","true ell and polar denominator products"])
    FOUR_IDS.append(rid)

# The four rational traces are formed directly, before any column or gcd.
# Their common numerators are checked via the actual trace summands, with no
# y-dependent inverse and no polynomial norm substituted for its denominator.
P15_TRACE=2*ay**6*C15-3*ay**3*Jy*Ak*Bkk+Jy**2*Ak**3
P14_TRACE=3*(2*ay**6*C14-ay**3*Jy*(Al*Bkk+2*Ak*Bkl)+Jy**2*Ak**2*Al)
for rr,tt0 in [(NUM15,P15_TRACE),(NUM14,P14_TRACE)]:
    dd=rr-tt0;assert not dd.p
    CHECKS.append(("full ordinary P trace denominator return",dd.c))
# N uses ALL four original summands, including tau(X D Y)/4.
for rr,uu,vv in [(NUMN0,MKK,MKK),(NUMN1,MKK,MLL)]:
    tt0=(2*ay**6*S1H(uu,vv)-ay**3*Jy*TY*BH(uu,vv)
         -ay**3*Jy*(AH(uu)*S2H(vv)+AH(vv)*S2H(uu))
         +Jy**2*TY*AH(uu)*AH(vv)+ay**6*S3H(uu,vv))
    dd=rr-tt0;assert not dd.p
    CHECKS.append(("full ordinary N bilinear trace denominator return",dd.c))

# Exact original triangular P/H transport, kept with all defining errors.
PH_TRANSPORT={
 "P15":"lambda_sc^3*p15 = FP15-epsilon0^3",
 "P14":"lambda_sc^3*p14 = FP14-3*epsilon0^2*r4",
 "N0":"2*lambda_sc^3*n0 = FH10-2*d*delta*FP15-(1+2*epsilon_m)*epsilon0^2+2*d*delta*epsilon0^3",
 "N1":"4*lambda_sc^3*n1 = FH9-(4/3)*d*delta*FP14-2*(1+2*epsilon_m)*epsilon0*r4+4*d*delta*epsilon0^2*r4",
 "coefficientBasis":"same actual Sym15/Sym10 inverse; only old (rho-s) powers",
 "trueEStar":"all six matching coordinates; L0/L2 and middle epsilon_D are retained",
 "trueScale":"gamma=lambda_sc^2*gamma_w^2*delta*gD; no independent D rescaling"
}
emit("ALL_FOUR_TRUE_ORIGINALS_FORMED",
     sourceOrder=ORIGINAL_TAGS,
     rawNumerators=[fprofile(x.p) for x in RAW_FOUR],
     actualDenominatorProfiles=[fprofile(x.p) for x in RAW_DEN],
     actualDenominatorExpressionNodes=[x.idx for x in TRUE_DEN],
     trueNumeratorExpressionNodes=[x.idx for x in TRUE_NUM],
     completeCanonicalToTrueFractionBridges=True,
     wholeBaseDimension=B.dim,allFourBeforeAnyColumns=True,
     completePNIncludingMatrixLastTerm=True,transport=PH_TRANSPORT,
     relations=len(REL),dagNodes=len(dag.nodes))

# Monicity uses ONLY the fully returned E-star matching and paid b,c,eta.
# The raw P15 numerator's y10 coefficient is a^5*Ktheta=-576*b^5*c^5*eta^3.
HEAD=B.red(-576*bv**5*cv**5*ETA**3)
IHEAD=B.red(-fmpq(1,576)*B.power(ib,5)*B.power(ic,5)*B.power(ie,3))
B.zero_check(HEAD*IHEAD-1,"working P15 reciprocal top inverse with true-head bridge below")
num15co=coeffs(NUM15.p,0)
assert all(j<=10 for j in num15co)
B.zero_check(num15co.get(10,FZERO)-HEAD,
             "P15 y10 head including entire ell and eta matching cofactors")
QY=YY**10+sum((B.red(IHEAD*c0)*YY**j for j,c0 in num15co.items() if j<10),FZERO)
HEAD_TRUE=(BY.cv(-576)*(BY.cv(ELL_RAW_NUM[1])**5)
           *(BY.cv(ELL_RAW_NUM[2])**5)*(BY.cv(ETA)**3))
HEAD_CLEAR=(BY.cv(ELL_RAW_DEN[1])**5)*(BY.cv(ELL_RAW_DEN[2])**5)
head_bridge=HEAD_TRUE-HEAD_CLEAR*BY.cv(HEAD)
assert not head_bridge.p
CHECKS.append(("literal reciprocal head clearing bridge",head_bridge.c))
qq=HEAD_TRUE*BY.cv(QY)-HEAD_CLEAR*BY.cv(NUM15.p)
assert not qq.p
R_QY=derived_relation(QY,HEAD_TRUE.x,
                      cadd(cc(FOUR_IDS[0],HEAD_CLEAR.x),qq.c),
                      "whole reciprocal monic ten",
                      {"kind":"true numerator head with all denominator differences",
                       "trueHeadExpression":HEAD_TRUE.x.idx,
                       "headClearingExpression":HEAD_CLEAR.x.idx},
                      ["true ell_B numerator","true ell_C numerator","actual eta"])
T=MonicExtension(B,0,10,R_QY)
assert T.dim==10*B.dim and T.dim<=960

# Three normalizations are exactly the four-value paper, not selected seeds.
I3A5=B.red(fmpq(1,3)*B.power(ia,5))
IA6=B.power(ia,6)
NORMALIZERS=[I3A5,IA6,IA6]
SEEDS=[]
for idx,norm in zip([1,2,3],NORMALIZERS):
    ss=yc(RAW_FOUR[idx].p)*yc(norm)
    SEEDS.append(ss)
    if idx==1:
        chk=yc(3*av**5)*ss-yc(RAW_FOUR[idx].p)
    else:chk=yc(av**6)*ss-yc(RAW_FOUR[idx].p)
    assert not chk.p
    CHECKS.append(("actual four-value normalization "+str(idx),chk.c))

Ey=2*by*cy*Ay*By
Ny=ay*(by-cy)+3*by*cy*y
Dy=y*Ey-Jy*Ny
Ry=2*Jy*Ny-y*Ey
SY_FACTORS=[y,Ay,By,Jy,Hy,ay+2*cy*y,ay-2*by*y,Ny,Dy,Ry,TY]
SY=yc(1)
for pp in SY_FACTORS:SY=SY*pp
SUPPORT_Y_SOURCES=[
 "y=a/L","A=a*y*theta","B=a*y*(theta-1)","Jy=a*y^2*J",
 "Hy=Jy*(vA-1)/y","a+2cy=-Jy*(vB-1)/A",
 "a-2by=-Jy*(vC-1)/B","Ny=n*y*Ey/Jy",
 "Dy=d*y*Ey","Ry=R*y*Ey","Ty=2*a^6*Lambda_triangle",
]
# SY.n/SY.d is the TRUE old-unit product.  SY.cv is only its working model.
# SY.d*SY.x-SY.n has the full ordinary error SY.error, including every ell,
# polar and edge substitution.  No canonical zero is called an original unit.
TRUE_SY_NUM=SY.n; TRUE_SY_DEN=SY.d
TRUE_SY_ERROR=dict(SY.error)
YCOLS=[]; COLUMN_COF=[]
for i,seed in enumerate(SEEDS):
    for j in range(10):
        value=T.cv(YY**j)*T.cv(seed.p)
        YCOLS.append(value.p)
        COLUMN_COF.append(value.c)
        FSTAT["thirtyColumns"]+=1
    emit("ONE_COMPLETE_TEN_COLUMN_ORIGINAL_GROUP",
         originalIndex=i+1,columnsReturned=(i+1)*10,
         ordinaryMonicQuotientsRetained=True,baseDimension=B.dim,
         relations=len(REL),dagNodes=len(dag.nodes))
assert len(YCOLS)==30
emit("ALL_THIRTY_B_COLUMNS",
     bRows=10,bColumns=30,qqAmbient=T.dim,wholeBaseDimension=B.dim,
     fullFourOriginals=True,allMonicQuotientsRetained=True,
     workingSupportProfile=fprofile(SY.p),supportFactors=SUPPORT_Y_SOURCES,
     trueSupportNumeratorNode=TRUE_SY_NUM.idx,
     trueSupportDenominatorNode=TRUE_SY_DEN.idx,
     trueSupportErrorNodes={str(k):v.idx for k,v in TRUE_SY_ERROR.items()},
     uniqueTargetPower=960,unknownNormInversions=0,
     relations=len(REL),dagNodes=len(dag.nodes))


# ---------------------------------------------------------------------------
# Unique target, after ALL thirty columns: first global-B unit row operations,
# then the entire remaining QQ system, in a fixed streaming column order.
# No component is removed because a pivot coefficient is a nonunit.
# ---------------------------------------------------------------------------
def rebase_certificate(val,newA):
    rem,cf=newA.nf(val.p,True)
    return Certified(newA,val.x,rem,cadd(val.c,cf))
TARGET=rebase_certificate(SY,T)**960
oneB=B.red(1)
def badd(a,b):return B.red(a+b)
def bsub(a,b):return B.red(a-b)
def bmul(a,b):return B.mul(a,b)
def matrix_column(p):
    d=coeffs(p,0)
    assert all(j<10 for j in d)
    return [B.red(d.get(i,FZERO)) for i in range(10)]
ORIGINAL_COLUMNS=[matrix_column(p) for p in YCOLS]
ORIGINAL_TARGET=matrix_column(TARGET.p)
BM=[[ORIGINAL_COLUMNS[j][i] for j in range(30)] for i in range(10)]
BT=list(ORIGINAL_TARGET)
PIVOT_COLUMNS=[]; PIVOT_RECORDS=[]; NONUNIT_CACHE=set(); INVERSE_CACHE={}
def scalar_multiple_one(p):
    if B.dim==0:return fmpq(0)
    op=B.vector(oneB); vp=B.vector(p)
    first=next(i for i,c0 in enumerate(op) if c0)
    q0=vp[first]/op[first]
    return q0 if all(v==q0*w for v,w in zip(vp,op)) else None
def entire_pivot_inverse(p,label):
    p=B.red(p); key=str(p)
    if key in INVERSE_CACHE:return INVERSE_CACHE[key]
    if key in NONUNIT_CACHE:return None
    scalar=scalar_multiple_one(p)
    if scalar is not None and scalar:
        iv=B.red(fmpq(1)/scalar)
        co=B.zero_check(p*iv-1,label+" rational unit inverse")
    else:
        iv=unit_inverse(B,p,label)
        if iv is None:
            NONUNIT_CACHE.add(key);return None
        co=B.zero_check(p*iv-1,label+" complete B inverse")
    INVERSE_CACHE[key]=iv
    PIVOT_RECORDS.append({"coefficient":p,"inverse":iv,"ordinaryError":co,"label":label})
    return iv

global_pivots=0
if B.dim:
    while global_pivots<10:
        tick()
        selected=None
        unused=[j for j in range(30) if j not in PIVOT_COLUMNS]
        # Fixed priority: already literal rational units, then all other entries
        # in row/column lexicographic order.  Nonunits only stay in the matrix.
        for passno in [0,1]:
            for i in range(global_pivots,10):
                if selected is not None:break
                for j in unused:
                    p=BM[i][j]
                    if not p:continue
                    scalar=scalar_multiple_one(p)
                    if passno==0 and not (scalar is not None and scalar):continue
                    if passno==1 and scalar is not None:continue
                    iv=entire_pivot_inverse(p,"B pivot "+str(global_pivots)+":"+str(i)+":"+str(j))
                    if iv is not None:
                        selected=(i,j,iv);break
            if selected is not None:break
        if selected is None:break
        i,j,iv=selected; r=global_pivots
        if i!=r:BM[r],BM[i]=BM[i],BM[r];BT[r],BT[i]=BT[i],BT[r]
        BM[r]=[bmul(iv,v) for v in BM[r]]
        BT[r]=bmul(iv,BT[r])
        assert BM[r][j]==oneB
        for k in range(10):
            if k==r:continue
            q0=BM[k][j]
            if not q0:continue
            BM[k]=[bsub(x,bmul(q0,y0)) for x,y0 in zip(BM[k],BM[r])]
            BT[k]=bsub(BT[k],bmul(q0,BT[r]))
            assert not BM[k][j]
        PIVOT_COLUMNS.append(j);global_pivots+=1
        FSTAT["globalBPivots"]+=1
        emit("ONE_WHOLE_B_UNIT_PIVOT",
             pivotCount=global_pivots,sourceColumn=j,wholeBaseDimension=B.dim,
             allCoefficientInverseReturns=True,removedNonunitFibers=0)
free_columns=[j for j in range(30) if j not in PIVOT_COLUMNS]
free_rows=list(range(global_pivots,10))
RES_DIM=len(free_rows)*B.dim
emit("WHOLE_B_UNIT_ELIMINATION_COMPLETE",
     pivotCount=global_pivots,nonunitCoefficientsRetained=len(NONUNIT_CACHE),
     remainingOriginalColumns=len(free_columns),remainingQQRows=RES_DIM,
     allThirtyHadFormedFirst=True,anyNewLocalization=False)

def residual_vector(column,basis_element):
    out=[]
    for i in free_rows:out.extend(B.vector(bmul(BM[i][column],basis_element)))
    return out

# Pivot rows store just the triangular elimination trace; their dense original
# coefficient vectors are reconstructed only once, after the fixed target test.
QPIV=[]; QPOS={}
FULL_RANK_STOP=False
for j in free_columns:
    if FULL_RANK_STOP:break
    for bindex,basis_element in enumerate(B.basis):
        tick()
        v=residual_vector(j,basis_element)
        trace=[]
        for pi,piv in enumerate(QPIV):
            z=v[piv["pos"]]
            if z:
                v=[x-z*y0 for x,y0 in zip(v,piv["row"])]
                trace.append((pi,z))
        pos=next((i for i,x in enumerate(v) if x),None)
        if pos is not None:
            lead=v[pos]; row=[x/lead for x in v]
            rec={"pos":pos,"row":row,"column":j,"basisIndex":bindex,
                 "lead":lead,"trace":trace}
            QPOS[pos]=len(QPIV); QPIV.append(rec)
            FSTAT["rationalPivots"]+=1
            if len(QPIV)==RES_DIM:
                # A complete rational basis proves every remaining column is
                # already in its span; the entire ambient space is covered.
                FULL_RANK_STOP=True;break
    emit("ONE_COMPLETE_RESIDUAL_ORIGINAL_COLUMN",
         sourceColumn=j,qqRank=len(QPIV),qqRows=RES_DIM,
         completeRationalAmbientSpanned=FULL_RANK_STOP)

v=[]
for i in free_rows:v.extend(B.vector(BT[i]))
weights=[fmpq(0)]*len(QPIV)
for pi,piv in enumerate(QPIV):
    z=v[piv["pos"]]
    if z:
        v=[x-z*y0 for x,y0 in zip(v,piv["row"])]
        weights[pi]+=z
FOUND=not any(v)
if not FOUND:
    raw=json.dumps([str(x) for x in v],separators=(",",":")).encode()
    emit("FIXED_S960_TARGET_NOT_IN_FOUR_SOURCE_IDEAL",
         completeAllThirtyColumns=True,wholeBaseDimension=B.dim,
         globalBPivots=global_pivots,remainingQQRank=len(QPIV),remainingQQRows=RES_DIM,
         targetPower=960,remainderNonzeroCoordinates=sum(bool(x) for x in v),
         remainderSha256=hashlib.sha256(raw).hexdigest(),
         allConstantComponentsAndNilpotentsRetained=True,
         originalFull27NonemptyClaimed=False,
         originalPhysicalEmptyClaimed=False,
         noChangedTargetOrExtraPower=True,resourceTail=False,
         relations=len(REL),dagNodes=len(dag.nodes),statistics=dict(FSTAT))
    sys.exit(0)

# Reconstruct the actual B multipliers of the original thirty columns.
COLUMNS_COEFF=[FZERO]*30
for pi in range(len(QPIV)-1,-1,-1):
    tick()
    lam=weights[pi]
    if not lam:continue
    rec=QPIV[pi]; c0=lam/rec["lead"]
    j=rec["column"]
    COLUMNS_COEFF[j]=badd(COLUMNS_COEFF[j],fm(c0)*B.basis[rec["basisIndex"]])
    for earlier,z in rec["trace"]:weights[earlier]-=c0*z
for r,j in enumerate(PIVOT_COLUMNS):
    COLUMNS_COEFF[j]=bsub(BT[r],sum((bmul(BM[r][k],COLUMNS_COEFF[k])
                                  for k in free_columns),FZERO))
for i in range(10):
    check=bsub(ORIGINAL_TARGET[i],
               sum((bmul(ORIGINAL_COLUMNS[j][i],COLUMNS_COEFF[j]) for j in range(30)),FZERO))
    assert not check
emit("FIXED_S960_ALL_TEN_COORDINATES_RETURNED",
     targetPower=960,wholeBaseDimension=B.dim,allThirtyColumns=True,
     coefficientNonzeros=sum(bool(x) for x in COLUMNS_COEFF),
     globalBPivots=global_pivots,remainingQQRank=len(QPIV),
     fullOriginalCoordinatesZero=True)

GROUP_COEFF=[
 sum((COLUMNS_COEFF[10*i+j]*YY**j for j in range(10)),FZERO)
 for i in range(3)]
RETURN=TARGET
ROOT_CERT={}
for i,coef in enumerate(GROUP_COEFF):
    multiplier=T.cv(coef)
    seedval=rebase_certificate(SEEDS[i],T)
    RETURN=RETURN-multiplier*seedval
    ROOT_CERT=cadd(ROOT_CERT,cc(FOUR_IDS[i+1],multiplier.x*dag.atom(NORMALIZERS[i])))
assert not RETURN.p
ROOT_CERT=cadd(ROOT_CERT,RETURN.c)
ZERO_BASE_COFACTOR=(B.dim==0)

def power_difference(a,b,n0):
    # Universal polynomial (a^n-b^n)/(a-b), represented without division.
    # This is a fixed finite identity, not an additional target test.
    assert isinstance(n0,int) and n0>=1
    if n0==1:return EONE
    m=n0//2
    hm=power_difference(a,b,m)
    even=hm*(a**m+b**m)
    return even if n0%2==0 else a*even+b**(2*m)

def ordinary_eliminate(target_expr,certificate):
    # Invariant: target_expr = sum(certificate[id]*relation[id]).
    # All new relation terms have strictly smaller IDs.  Before replacing a
    # derived relation, multiply BOTH target and ALL retained coefficients by
    # its true paid multiplier.  Expression roots need no NF operation.
    terminal_target=dag.wrap(target_expr)
    pending=dict(certificate); roots={}; cleared=[]
    for rid in range(len(REL)-1,-1,-1):
        tick()
        if rid not in pending:continue
        coef=pending.pop(rid)
        if coef.idx==EZ.idx:continue
        item=REL[rid]
        if item["root"]:
            roots[rid]=roots.get(rid,EZ)+coef
            if "rawExpression" in item:
                pending=csub(pending,cscale(item["rawBridge"],coef))
            continue
        mm0=item["multiplier"]
        terminal_target=terminal_target*mm0
        pending=cscale(pending,mm0)
        roots=cscale(roots,mm0)
        pending=cadd(pending,cscale(item["terms"],coef))
        if mm0.idx!=EONE.idx:
            cleared.append({"relation":rid,"multiplier":mm0,
                            "paidLabels":item["unitLabels"]})
        FSTAT["ordinaryEliminations"]+=1
    assert not pending
    assert all(REL[i]["root"] for i in roots)
    return terminal_target,roots,cleared

TRUE_TARGET=TRUE_SY_NUM**960
STRUCTURAL_ZERO_RETURN=None
if ZERO_BASE_COFACTOR:
    # Keep the FIRST ordinary 1-cofactor, before any canonical value can
    # collapse to zero.  Its full reverse return proves W in the original
    # POSITION ideal, with W a product of true paid numerators, independently
    # of the canonical SY model and independently of the four P/N roots.
    assert FIRST_ZERO_CERT is not None
    assert FIRST_ZERO_RELATION_LIMIT<=REAL_FOUR_IDS[0]
    assert all(i<FIRST_ZERO_RELATION_LIMIT for i in FIRST_ZERO_CERT)
    structural_w,structural_roots,CLEARED_MULTIPLIERS=ordinary_eliminate(
        EONE,FIRST_ZERO_CERT)
    assert all(i<REAL_FOUR_IDS[0] for i in structural_roots)
    STRUCTURAL_ZERO_RETURN={
        "firstZeroLabel":FIRST_ZERO_LABEL,
        "firstZeroRelationLimit":FIRST_ZERO_RELATION_LIMIT,
        "ordinaryOneCofactorNodes":{str(k):v.idx for k,v in FIRST_ZERO_CERT.items()},
        "truePaidWExpressionNode":structural_w.idx,
        "originalPositionMultiplierNodes":{str(k):v.idx for k,v in structural_roots.items()}}
    # W=Sigma(position multipliers) is the exclusion evidence.  Multiplication
    # by NS^960 gives the SAME registered target after the actual denominator
    # DS^960: W*DS^960*(true S_y)^960.  No 0=1 in a zero algebra is used as an
    # untransported original certificate; no extra membership target is tried.
    TERMINAL_TARGET=structural_w*TRUE_TARGET
    RAW_FINAL=cscale(structural_roots,TRUE_TARGET)
    TRUE_TARGET_POWER_BRIDGE=None
else:
    # ROOT_CERT already proves (working SY.x)^960 in the full relation ideal.
    # DS*SY.x-NS=Sigma(E_i R_i), so:
    # NS^960=DS^960*(SY.x)^960-H_960(DS*SY.x,NS)*Sigma(E_i R_i).
    hd=power_difference(TRUE_SY_DEN*SY.x,TRUE_SY_NUM,960)
    true_cert=csub(cscale(ROOT_CERT,TRUE_SY_DEN**960),
                   cscale(TRUE_SY_ERROR,hd))
    TRUE_TARGET_POWER_BRIDGE={
        "power":960,"workingTargetNode":TARGET.x.idx,
        "trueNumeratorNode":TRUE_SY_NUM.idx,"trueDenominatorNode":TRUE_SY_DEN.idx,
        "differencePolynomialNode":hd.idx,
        "ordinaryBaseErrorNodes":{str(k):v.idx for k,v in TRUE_SY_ERROR.items()}}
    TERMINAL_TARGET,RAW_FINAL,CLEARED_MULTIPLIERS=ordinary_eliminate(
        TRUE_TARGET,true_cert)

# Each expression root is its TRUE numerator = its TRUE unreduced denominator
# times the same original P/N value.  Multiply that actual expression here.
# The canonical denominator polynomial is used only in size profiles.
ORDINARY_ACTUAL={}
for rid,coef in RAW_FINAL.items():
    item=REL[rid]
    if "actualDenominatorExpression" in item:
        denexpr=item["actualDenominatorExpression"]
    else:
        denexpr=dag.atom(item.get("actualDenominator",FONE))
    ORDINARY_ACTUAL[rid]=coef*denexpr

# Full deterministic transcript hash without coefficient payloads.
proof_rows=[]
for i,item in enumerate(REL):
    row={"index":i,"label":item["label"],"root":item["root"]}
    if item["p"] is None:
        row.update(trueExpressionNode=item["expression"].idx,
                   actualDenominatorExpressionNode=item["actualDenominatorExpression"].idx)
    else:
        row["polynomial"]=fprofile(item["p"])
    if not item["root"]:
        row.update(multiplier=item["multiplier"].idx,
                   earlierTags=sorted(item["terms"]),
                   coefficientNodes={str(k):v.idx for k,v in item["terms"].items()},
                   proof=item["proof"],paidLabels=item["unitLabels"])
    elif "rawExpression" in item:
        row.update(rawExpression=item["rawExpression"].idx,
                   rawBridgeNodes={str(k):v.idx for k,v in item["rawBridge"].items()},
                   actualDenominator=fprofile(item["actualDenominator"]))
    proof_rows.append(row)
proof_hash=hashlib.sha256(json.dumps(proof_rows,sort_keys=True,separators=(",",":")).encode()).hexdigest()
emit("ORDINARY_FOUR_ORIGINALS_ALL_BASE_AND_LOCALIZATION_RETURN",
     fixedTarget="literal S_y**960",
     ordinaryTarget=("independently returned true position W times NS**960"
                      if ZERO_BASE_COFACTOR else "true NS**960 times explicitly paid ordinary multipliers"),
     targetDenominatorMeaning="NS**960=DS**960*(true S_y)**960; DS contains only actual old denominators",
     extraTargetTests=0,zeroBaseCofactorUsed=ZERO_BASE_COFACTOR,
     structuralZeroReturn=STRUCTURAL_ZERO_RETURN,
     trueSupportNumeratorNode=TRUE_SY_NUM.idx,
     trueSupportDenominatorNode=TRUE_SY_DEN.idx,
     finiteTargetPowerBridge=TRUE_TARGET_POWER_BRIDGE,
     targetExpressionNode=TERMINAL_TARGET.idx,targetPower=960,
     allFourActualDenominatorsReturned=True,
     allE8RrhoAndTwoRowErrorsReturned=True,
     wholeOrderedThreeRoots=True,allRootDifferenceMultipliersPaid=True,
     e0ActuallyReturnedInFullFiniteBase=True,doubleHeadNilpotencePower=31,
     entirePositionComponentsRetained=True,noUnknownNormInverse=True,
     rawTagsWithRetainedDAGMultipliers=[REL[i]["label"] for i in sorted(ORDINARY_ACTUAL)],
     originalFourWithRecordedMultiplierNodes=[i for i,rid in enumerate(REAL_FOUR_IDS)
                          if rid in ORDINARY_ACTUAL and ORDINARY_ACTUAL[rid].idx!=EZ.idx],
     clearedOrdinaryMultipliers=len(CLEARED_MULTIPLIERS),
     ordinaryUnitImages=len(UNIT_IMAGES),
     proofRelationCount=len(REL),proofSha256=proof_hash,
     expressionNodes=len(dag.nodes),expressionDagSha256=dag.digest(),
     statistics=dict(FSTAT))
emit("FINAL",
     allRegisteredStagesReturned=True,
     targetMember=True,targetPower=960,
     namedRamifiedThreeNeighborUzeroFourOriginalSubschemeExcluded=True,
     fullISPCompleted=False,allOtherOpenBranchesPreserved=True,
     physicalFull27NonemptyClaimed=False,
     old3971Or3988TargetsReplayed=False,additionalTargetsAttempted=0,
     mathematicalInvocation=1,secondsBudget=120,
     addressSpaceBytes=1024**3,outerSeconds=135,
     wholeBaseDimension=B.dim,wholeTenEnvironmentDimension=T.dim,
     retainedNecessaryFourSourceBlocks=0,
     metadataOnly=True,coefficientsPersisted=False)
