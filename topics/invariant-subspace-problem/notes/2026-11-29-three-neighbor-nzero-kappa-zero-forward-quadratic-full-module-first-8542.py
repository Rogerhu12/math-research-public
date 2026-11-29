#!/usr/bin/env python3
"""FIRST original forward-neighbor quadratic module target, n=0 kappa=0.

Historical mathematical invocations 1/2: original mean correction and the
zero old Psi/Euler determinant; invocation 3: necessary C51; invocation 4:
C51 field resource stop. Those outcomes and frozen tails remain unchanged.
This is family invocation 5, first invocation of a genuinely different
forward-neighbor model using the original nonaffine Cramer unit and the
monic quadratic from all three moments, same-m nodes and the zero N node.

All sixteen original forward sources are formed first. All fourteen
columns (seven sources and their zeta multiples) are formed next, with
complete ordinary quotient tags. Fixed lexicographic 2-column determinants
are then generated in QQ(r)[t]. No original N inverse, old C51/factor/field
reconstruction, sample, alternate pair search, or pilot is used.
Absolute 120 s / 1 GiB start before flint import; outer driver 135 s.
Only small metadata/hashes are output; no coefficient artifact is written.
"""
import hashlib
import json
import resource
import signal
import sys
import time

START = time.perf_counter()
DEADLINE = START + 120
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
signal.setitimer(signal.ITIMER_REAL, 120)

def emit(stage, **values):
    values.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(values, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", innerSeconds=120, addressSpaceBytes=1024**3,
     outerSeconds=135, python=sys.version.split()[0],
     dependency="python-flint", mathematicalInvocation=5,
     newForwardQuadraticModuleTargetInvocation=1,
     priorRuns=["46309587311", "46311154501", "46312905743", "46314923019"],
     priorOutcomes=["original mean failure", "corrected definitions, old determinant zero",
                    "necessary C51", "C51 fields resource stop; frozen"],
     importedMathematicalInputs=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactBivariateProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "actualAlgebraInverseReturns": 0,
    "exactRPolynomialProducts": 0,
    "taggedEuclideanDivisions": 0,
    "taggedPairReturns": 0,
    "supportDivisions": 0,
    "ordinaryOriginalReturns": 0,
}
CTX = fmpq_mpoly_ctx.get(("r", "t"), "lex")
rp, tp = CTX.gens()
ONE = CTX.constant(1)
ZERO = CTX.constant(0)

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second mathematical budget")

def poly(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def exact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactBivariateProducts"] += 1
    return q

def profile(p):
    p = poly(p)
    terms = [(list(map(int, e)), str(c))
             for e, c in sorted(p.to_dict().items())]
    raw = json.dumps(terms, separators=(",", ":")).encode()
    return {
        "degrees": list(map(int, p.degrees())) if p else [-1, -1],
        "totalDegree": int(p.total_degree()) if p else -1,
        "terms": len(terms),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }

class Rat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n = poly(n)
        d = ONE if d is None else poly(d)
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
        return self + (-Rat(other))

    def __rsub__(self, other):
        return Rat(other) + (-self)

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
        return self * Rat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return Rat(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return Rat(self.n**n, self.d**n, False)

    def __eq__(self, other):
        other = Rat(other)
        return self.n*other.d == other.n*self.d

def rprofile(x):
    x = Rat(x)
    return {"numerator": profile(x.n), "denominator": profile(x.d)}

def sumr(values):
    return sum(values, Rat())

def eqr(a, b):
    assert Rat(a) == Rat(b)
    STAT["physicalDefinitionReturns"] += 1

# Published whole-mean coordinates; no r or t is inverted.
rr, tt = Rat(rp), Rat(tp)
ss = 1-rr
RR = -rr**2-4*tt
AA = (rr+tt)*(rr**2+tt)
HH = 4*AA-RR*ss**2
GG = 3*AA-RR*ss**2
cc = 4*GG/(3*HH)
aa = 2-3*cc
bb = 3*cc*(1-cc)
MM = 1/ss
ll = rr/ss
hh = tt/(cc*ss)
om = 3*cc**2*(1-cc)/RR
WW = om*(1-RR/3)
pp = (2*cc-1)*ll+cc/2
FF = 1+ll/2

BASE_UNITS = [
    ("s=1-r", ss.n),
    ("R=-r^2-4t", RR.n),
    ("H0", HH.n),
    ("G0", GG.n),
    ("3-R", (3-RR).n),
]
BASE_SUPPORT = ONE
for _, p0 in BASE_UNITS:
    assert p0
    BASE_SUPPORT *= p0
SUPPORT = BASE_SUPPORT
PAID_CACHE = set()

def paid_den(d):
    d = poly(d)
    assert d
    key = str(d)
    if key in PAID_CACHE:
        return
    left = d
    while int(left.total_degree()) > 0:
        tick()
        g = left.gcd(SUPPORT)
        if int(g.total_degree()) <= 0:
            break
        left = exact(left, g)
    assert int(left.total_degree()) == 0, (
        "unpaid source denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(x):
    x = Rat(x)
    paid_den(x.d)
    return x

for x0 in [cc, 1-cc, bb, om, WW, MM, ss, RR, HH, GG, 3-RR]:
    paid(x0)
    paid(1/x0)
for x0 in [aa, ll, hh, pp, FF]:
    paid(x0)
eqr(3*(1-cc)*HH, RR*ss**2)
eqr(3*cc*HH, 4*GG)
eqr(om*ll**2+bb*cc*MM**2+4*cc*om*MM*hh, 0)

# K=QQ(r,t)[x]/(x^3-a*x^2-b*x-omega), in the true basis (1,x,e).
# e=x^2-a*x-b; x*e=omega; e^2=omega*(x-a)-b*e.
class K:
    def __init__(self, a0=0, a1=0, a2=0):
        if isinstance(a0, K):
            self.c = a0.c
        else:
            self.c = (Rat(a0), Rat(a1), Rat(a2))

    def __bool__(self):
        return any(bool(z) for z in self.c)

    def __neg__(self):
        return K(*[-z for z in self.c])

    def __add__(self, other):
        other = K(other)
        return K(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-K(other))

    def __rsub__(self, other):
        return K(other) + (-self)

    def __mul__(self, other):
        other = K(other)
        a0, a1, a2 = self.c
        b0, b1, b2 = other.c
        return K(a0*b0+bb*a1*b1+om*(a1*b2+a2*b1)-aa*om*a2*b2,
                 a0*b1+a1*b0+aa*a1*b1+om*a2*b2,
                 a0*b2+a2*b0+a1*b1-bb*a2*b2)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return K(*[z/other for z in self.c])

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out, base = K(1), self
        while n:
            if n & 1:
                out = out*base
            n //= 2
            if n:
                base = base*base
        return out

    def __eq__(self, other):
        other = K(other)
        return all(self.c[i] == other.c[i] for i in range(3))

def sumk(values):
    return sum(values, K())

def kprofile(x):
    return [rprofile(z) for z in K(x).c]

def scalar(x):
    x = K(x)
    assert not x.c[1] and not x.c[2]
    return x.c[0]

def tau_tri(x):
    return K(x).c[1]

BASIS = [K(1), K(0, 1), K(0, 0, 1)]
kx, ke = BASIS[1], BASIS[2]
assert kx*kx == ke+kx*aa+bb
assert kx*ke == K(om)
assert ke*ke == (kx-aa)*om-ke*bb

H = [[Rat(0), Rat(1), Rat(0)],
     [Rat(1), aa, Rat(0)],
     [Rat(0), Rat(0), om]]
Hinv = [[-aa, Rat(1), Rat(0)],
        [Rat(1), Rat(0), Rat(0)],
        [Rat(0), Rat(0), 1/om]]
AM = [
    [pp, -aa*pp-(aa**2+bb)*ll-2*om*hh,
     -bb*pp-(om+aa*bb)*ll/2],
    [ll, pp+aa*ll, om*hh],
    [hh, aa*hh-bb*pp/om-(om+aa*bb)*ll/(2*om), -2*pp-aa*ll],
]
for i in range(3):
    for j in range(3):
        eqr(sumr(H[i][k]*Hinv[k][j] for k in range(3)), int(i == j))
KM = [[sumr(AM[i][k]*Hinv[k][j] for k in range(3))
       for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        eqr(KM[i][j], KM[j][i])

DM = [list(AM[i])+[z] for i, z in enumerate([cc, Rat(1), Rat(0)])]
DM.append([Rat(1), aa+cc, Rat(0), Rat(0)])
for row in DM:
    for value in row:
        paid(value)

# Four-point vectors are coefficient vectors in (1,y,e(y),D).
# Their coefficients may themselves be in K (the row-node x).
def full(v):
    assert len(v) == 4
    return [K(z) for z in v]

def fadd(v, w):
    return [v[i]+w[i] for i in range(4)]

def fscale(v, c0):
    return [z*c0 for z in v]

def fmul(v, w):
    a0, a1, a2, aD = v
    b0, b1, b2, bD = w
    return [
        a0*b0+(a1*b1)*bb+(a1*b2+a2*b1)*om-(a2*b2)*(aa*om),
        a0*b1+a1*b0+(a1*b1)*aa+(a2*b2)*om,
        a0*b2+a2*b0+a1*b1-(a2*b2)*bb,
        aD*bD,
    ]

def dact(v):
    return [sumk(v[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ftau(v):
    return v[1]+v[3]

fONE = full([1, 0, 0, 1])
dvec = dact(fONE)
dPARAM = [pp+cc, ll+1, hh, Rat(1)]
assert dvec == full(dPARAM)
assert scalar(ftau(dvec))/2 == FF

def node_N(v):
    v2 = fmul(v, v)
    dminusF = fadd(dvec, fscale(fONE, -FF))
    tx = ftau(v)
    return (ftau(fmul(dminusF, v2))/2
            -tx*ftau(fmul(dvec, v))
            +(tx*tx)*FF
            +ftau(fmul(v, dact(v)))/4)

def node_P(v):
    tx = ftau(v)
    v2 = fmul(v, v)
    return ftau(fmul(v2, v))/2-(tx*ftau(v2))*Rat(3)/2+tx**3

ROW = [sumk(BASIS[i]*KM[i][j] for i in range(3)) for j in range(3)]
ROW.append(kx+cc)
assert sumk(ROW[j]*BASIS[j] for j in range(3)) == K()
DROW = full([cc, 1, 0, 0])
NU = node_N(ROW)
PU = node_P(ROW)
ND = scalar(node_N(DROW))
PD = scalar(node_P(DROW))

# Every original mean is built from the same raw row and full D.
eTRI = ftau(fmul(ROW, ROW))
eD = scalar(ftau(fmul(DROW, DROW)))
evec = full(list(eTRI.c)+[eD])
Efull = fadd(fadd(evec, fscale(dact(dvec), -2)),
             fadd(fscale(fmul(dvec, dvec), -2), fscale(dvec, 4*FF)))
Eraw = [scalar(z) for z in Efull]
J0 = -3*rr**3+2*rr**2-3*rr-6*rr**2*tt-10*tt-6*tt**2
# The corrected original mean includes +2*b*h^2 from -2*d^2.
# Psi is the corrected Phi divided only by the already-paid unit G0.
PSI_R = 3*HH*(RR-rr-2)+ss*(RR*J0-18*tt**2)
assert PSI_R.d == ONE
PSI = PSI_R.n
PSI_MULT = 6*HH*ss
assert PSI_MULT.d == ONE
eqr(PSI_R, PSI_MULT*Eraw[2])
eqr(Eraw[0], 0)
eqr(Eraw[1], 0)
eqr(Eraw[3], 0)
eqr(ND, 0)
eqr(PD, 0)
for value in list(NU.c)+list(PU.c)+Eraw+[ND, PD]:
    paid(value)
emit("TRUE_FOUR_POINT_NP_AND_MEANS_READY",
     flintVersion=getattr(flint, "__version__", "unknown"),
     originalMean=[rprofile(z) for z in Eraw],
     originalN=kprofile(NU), originalP=kprofile(PU),
     originalDNodes=[rprofile(ND), rprofile(PD)],
     psi=profile(PSI), psiActualMeanMultiplier=rprofile(PSI_MULT),
     fullFourthPoint=True, statistics=dict(STAT))


# New physical input only. No algebra inverse is formed.
STAT.update(forwardCoefficientReturns=0, quadraticRemainderReturns=0,
            originalColumnReturns=0, fixedModuleMinorCount=0,
            ordinaryForwardSourceReturns=0)

def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))

n0,n1,n2=NU.c
p0,p1,p2=PU.c
NM=[
    [n0,bb*n1+om*n2,om*(n1-aa*n2)],
    [n1,n0+aa*n1,om*n2],
    [n2,n1,n0-bb*n2],
]
NCOLS=[(NU*z).c for z in BASIS]
assert NM==[[NCOLS[j][i] for j in range(3)] for i in range(3)]
NDET=det3(NM)
CROW=[n1**2-n0*n2-aa*n1*n2,
      -n0*n1+bb*n1*n2+om*n2**2,
      n0**2+aa*n0*n1-bb*n1**2-om*n1*n2]
for j in range(3):
    eqr(sumr(CROW[i]*NM[i][j] for i in range(3)),NDET if j==2 else Rat(0))
GAMMA=sumr(CROW[i]*PU.c[i] for i in range(3))
paid(GAMMA)
paid(NDET)

def boundary_zero_unit(name):
    emit("FINAL",status="IDENTICALLY_ZERO_PAID_PHYSICAL_UNIT",
         zeroUnit=name,noOrdinaryModuleReturnClaim=True,
         newOriginalForwardSourcesAllFormed=False,
         noFrozenTargetReplayed=True,ordinaryISPCompleted=False,
         statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

if not NDET:
    boundary_zero_unit("det(M_original_N)")

EXTRA_UNITS=[]
def add_original_unit(name,value):
    global SUPPORT
    value=Rat(value)
    paid(value)
    if not value:
        boundary_zero_unit(name)
    EXTRA_UNITS.append((name,value))
    SUPPORT*=value.n

add_original_unit("n1=-2*m^3 from the same original second moment",n1)
add_original_unit("Ggamma: original nonaffine Cramer identity",GAMMA)
delta=1-cc
ELL=(n0-cc*delta*n2-cc*n1)/(n1*om*(3-RR))
add_original_unit("ell: whole zero-constant face ordinary exclusion",ELL)
SUPPORT*=rp
BASE_UNITS.append(("r: original lambda unit",rp))

emit("ORIGINAL_CRAMER_AND_QUADRATIC_UNITS_READY",
     determinantOriginalN=rprofile(NDET),
     cramerRow=[rprofile(c) for c in CROW],
     originalGammaParameter=rprofile(GAMMA),
     originalQuadraticConstant=rprofile(ELL),
     extraOriginalUnits=[{"name":name,**rprofile(value)}
                         for name,value in EXTRA_UNITS],
     originalNInverseFormed=False,allUnitsFromPublishedOriginalIdentities=True,
     frozenC51Reconstructed=False,statistics=dict(STAT))

class ZP:
    """Polynomial in zeta with exact QQ(r,t) coefficients."""
    def __init__(self,value=0):
        if isinstance(value,ZP):
            self.c=list(value.c)
        elif isinstance(value,(list,tuple)):
            self.c=[Rat(c) for c in value]
        else:
            self.c=[Rat(value)]
        while self.c and not self.c[-1]:
            self.c.pop()

    def __bool__(self):
        return bool(self.c)

    def __getitem__(self,j):
        return self.c[j] if j<len(self.c) else Rat(0)

    def __neg__(self):
        return ZP([-c for c in self.c])

    def __add__(self,other):
        other=ZP(other)
        return ZP([self[i]+other[i] for i in range(max(len(self.c),len(other.c)))])

    __radd__=__add__

    def __sub__(self,other):
        return self+(-ZP(other))

    def __rsub__(self,other):
        return ZP(other)+(-self)

    def __mul__(self,other):
        tick()
        other=ZP(other)
        if not self or not other:
            return ZP()
        out=[Rat(0) for _ in range(len(self.c)+len(other.c)-1)]
        for i,a in enumerate(self.c):
            if a:
                for j,b in enumerate(other.c):
                    if b:
                        out[i+j]=out[i+j]+a*b
        return ZP(out)

    __rmul__=__mul__

    def __truediv__(self,other):
        other=Rat(other)
        assert other
        return ZP([c/other for c in self.c])

    def __pow__(self,k):
        assert isinstance(k,int) and k>=0
        out=ZP(1)
        base=self
        while k:
            if k&1:
                out=out*base
            k//=2
            if k:
                base=base*base
        return out

    def __eq__(self,other):
        other=ZP(other)
        return len(self.c)==len(other.c) and all(a==b for a,b in zip(self.c,other.c))

def zsum(values):
    out=ZP()
    for value in values:
        out=out+value
    return out

def zpaid(value):
    value=ZP(value)
    for c in value.c:
        paid(c)
    return value

def zprofile(value):
    value=ZP(value)
    data=[{"power":j,**rprofile(c)} for j,c in enumerate(value.c) if c]
    raw=json.dumps(data,sort_keys=True,separators=(",",":")).encode()
    return {"zetaDegree":len(value.c)-1,"nonzeroCoefficients":len(data),
            "maxNumeratorTotalDegree":max(
                (item["numerator"]["totalDegree"] for item in data),default=-1),
            "maxDenominatorTotalDegree":max(
                (item["denominator"]["totalDegree"] for item in data),default=-1),
            "numeratorTerms":sum(item["numerator"]["terms"] for item in data),
            "denominatorTerms":sum(item["denominator"]["terms"] for item in data),
            "sha256":hashlib.sha256(raw).hexdigest()}

def zden_lcm(values):
    den=ONE
    for value in values:
        for c in ZP(value).c:
            if c:
                den=exact(den,den.gcd(c.d))*c.d
    return den

def zpolynomial(value):
    value=ZP(value)
    assert all(c.d==ONE for c in value.c)
    return value

def zdivrem(a,b):
    a,b=ZP(a),ZP(b)
    assert b
    original=a
    quo=ZP()
    rem=a
    while rem and len(rem.c)>=len(b.c):
        tick()
        shift=len(rem.c)-len(b.c)
        lead=rem.c[-1]/b.c[-1]
        term=ZP([Rat(0)]*shift+[lead])
        quo=quo+term
        rem=rem-b*term
    assert quo*b+rem==original
    zpaid(quo)
    zpaid(rem)
    STAT["quadraticRemainderReturns"]+=1
    return quo,rem

ZZ=ZP([0,1])

def zk_product(u,v):
    u0,u1,u2=u
    v0,v1,v2=v
    return [
        u0*v0+(u1*v1)*bb+
            (u1*v2+u2*v1-(u2*v2)*aa)*om,
        u0*v1+u1*v0+(u1*v1)*aa+(u2*v2)*om,
        u0*v2+u2*v0+u1*v1-(u2*v2)*bb,
    ]

VFOR=[ZP(cc*Rat(3)/4)-(ZZ**2)*om,ZP(Rat(1)/2),ZZ]
V2=zk_product(VFOR,VFOR)
V3=zk_product(V2,VFOR)
VMOM=[VFOR[1]-Rat(1)/2,V2[1]-Rat(1)/2,V3[1]-Rat(1)/2]
assert not VMOM[0] and not VMOM[1]
TCUBIC=(ZZ**4)*(16*om**2)+(ZZ**3)*(32*cc*delta*om)
TCUBIC=TCUBIC+(ZZ**2)*(8*aa*om)-ZZ*(8*om)+cc**2
assert TCUBIC==VMOM[2]*Rat(-32)/3
FN=[ZP(NU.c[j])-V2[j]*(2*n1) for j in range(3)]
FP=[ZP(PU.c[j])-V3[j]*(4*n1) for j in range(3)]
assert not FN[1]

# Actual complete four-point N quadratic coefficients, not a shortened surrogate.
FBASIS=[full([int(i==j) for i in range(4)]) for j in range(4)]
NDIAG=[scalar(node_N(v)) for v in FBASIS]
NCROSS={}
for i in range(4):
    for j in range(i+1,4):
        NCROSS[(i,j)]=scalar(node_N(fadd(FBASIS[i],FBASIS[j])))-NDIAG[i]-NDIAG[j]
for value in NDIAG+list(NCROSS.values()):
    paid(value)
VF4=list(VFOR)+[ZP()]
N_ZERO=zsum((VF4[i]**2)*NDIAG[i] for i in range(4))
N_ZERO=N_ZERO+zsum((VF4[i]*VF4[j])*NCROSS[(i,j)]
                    for i in range(4) for j in range(i+1,4))
RAW_NAMES=[
    "mean_constant","mean_x","mean_e","mean_D","node_N_D","node_P_D",
    "forward_same_m_N_constant","forward_same_m_N_x","forward_same_m_N_e",
    "forward_same_m_P_constant","forward_same_m_P_x","forward_same_m_P_e",
    "forward_moment_one","forward_moment_two","forward_moment_three",
    "forward_N_zero_node",
]
RAW=[ZP(z) for z in Eraw+[ND,PD]]+FN+FP+VMOM+[N_ZERO]
assert len(RAW)==len(RAW_NAMES)==16
for value in RAW:
    zpaid(value)
STAT["forwardCoefficientReturns"]+=16

QZ=ZZ-(ZZ**2)*(2*delta)-ELL
QTAG=[Rat(0) for _ in range(16)]
QTAG[6]=-1/(n1*om*(3-RR))
QTAG[8]=cc*delta/(n1*om*(3-RR))
QTAG[14]=Rat(4)/(3*om*(3-RR))
for tag in QTAG:
    paid(tag)
assert zsum(RAW[j]*QTAG[j] for j in range(16))==QZ
zpaid(QZ)
assert QZ[2]==-2*delta

emit("ALL_SIXTEEN_ORIGINAL_FORWARD_SOURCES_READY",
     sources=[{"name":name,**zprofile(value)} for name,value in zip(RAW_NAMES,RAW)],
     actualFullNDiagonal=[rprofile(v) for v in NDIAG],
     actualFullNCross=[{"pair":list(pair),**rprofile(value)}
                      for pair,value in NCROSS.items()],
     originalThirdMomentMultiplier="-32/3",
     quadratic=zprofile(QZ),
     quadraticOriginalTags=[{"name":name,**rprofile(tag)}
                            for name,tag in zip(RAW_NAMES,QTAG)],
     allOriginalForwardSourcesFormed=True,fullFourthPoint=True,
     sameOriginalMTransport=True,originalNInverseFormed=False,
     thetaNotInverted=True,allThetaZeroFibersRetained=True,
     statistics=dict(STAT))

# Fixed whole original list, then each source followed by its zeta multiple.
ESS_NAMES=["Psi_true_mean","forward_N_e","forward_P_constant",
           "forward_P_x","forward_P_e","third_moment_T","N_zero_node"]
ESS_INDEX=[2,8,9,10,11,14,15]
ESS_SCALE=[PSI_MULT,Rat(1),Rat(1),Rat(1),Rat(1),Rat(-32)/3,Rat(1)]
ESS=[RAW[idx]*scale for idx,scale in zip(ESS_INDEX,ESS_SCALE)]
assert ESS[0]==ZP(PSI_R) and ESS[5]==TCUBIC
COLS=[]
COLTAGS=[]
COL_NAMES=[]
for i in range(7):
    for shift in (0,1):
        original=ESS[i] if shift==0 else ESS[i]*ZZ
        quo,rem=zdivrem(original,QZ)
        assert len(rem.c)<=2
        tags=[-(quo*q) for q in QTAG]
        tags[ESS_INDEX[i]]=tags[ESS_INDEX[i]]+((ZZ**shift)*ESS_SCALE[i])
        assert zsum(tags[j]*RAW[j] for j in range(16))==rem
        den=zden_lcm([rem])
        paid_den(den)
        scaled=zpolynomial(rem*Rat(den))
        tags=[tag*Rat(den) for tag in tags]
        for tag in tags:
            zpaid(tag)
        assert zsum(tags[j]*RAW[j] for j in range(16))==scaled
        vector=[scaled[j].n for j in range(2)]
        COLS.append(vector)
        COLTAGS.append(tags)
        COL_NAMES.append(ESS_NAMES[i]+("_times_zeta" if shift else ""))
        STAT["originalColumnReturns"]+=1
        emit("FORWARD_ORIGINAL_COLUMN_ORDINARY_RETURN",
             column=len(COLS)-1,name=COL_NAMES[-1],originalIndex=ESS_INDEX[i],
             zetaShift=shift,quotient=zprofile(quo),remainder=zprofile(rem),
             actualClearingUnit=profile(den),
             rowProfiles=[profile(v) for v in vector],
             actualSixteenTags=[{"name":name,**zprofile(tag)}
                                for name,tag in zip(RAW_NAMES,tags)],
             allOriginalForwardSourcesAlreadyFormed=True,
             statistics=dict(STAT))
assert len(COLS)==14
emit("ALL_FOURTEEN_FORWARD_MODULE_COLUMNS_READY",
     columnNames=COL_NAMES,
     fixedPairOrder="lexicographic (i,j), 0<=i<j<14; stop only after gcd 1",
     support=profile(SUPPORT),allSixteenOriginalTagsRetained=True,
     originalNInverseFormed=False,oldC51FactorOrFieldReconstruction=False,
     statistics=dict(STAT))

UZ,UO=fmpq_poly([]),fmpq_poly([1])
def uexact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactRPolynomialProducts"] += 1
    return q

def to_univariate(p):
    data = p.to_dict()
    assert all(int(e[1]) == 0 for e in data)
    d = max((int(e[0]) for e in data), default=-1)
    coeffs = [fmpq(0)]*(d+1)
    for e, value in data.items():
        coeffs[int(e[0])] = value
    out = fmpq_poly(coeffs)
    assert from_univariate(out) == p
    return out

def from_univariate(p):
    return CTX.from_dict({(i, 0):p[i]
                         for i in range(int(p.degree())+1) if p[i]})

def uprofile(p):
    data = [(i, str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree":int(p.degree()), "terms":len(data),
            "sha256":hashlib.sha256(raw).hexdigest()}

class QR:
    """Exact QQ(r), with every polynomial division multiplied back."""
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, QR):
            self.n, self.d = n.n, n.d
            return
        if not hasattr(n, "degree"):
            n = fmpq_poly([fmpq(n)])
        d = UO if d is None else d
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        if reduce:
            g = n.gcd(d)
            n, d = uexact(n, g), uexact(d, g)
        lc = d[int(d.degree())]
        self.n = n*(fmpq(1)/lc)
        self.d = d*(fmpq(1)/lc)

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return QR(-self.n, self.d, False)

    def __add__(self, other):
        other = QR(other)
        if not self:
            return other
        if not other:
            return self
        g = self.d.gcd(other.d)
        a, b = uexact(self.d, g), uexact(other.d, g)
        return QR(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-QR(other))

    def __rsub__(self, other):
        return QR(other) + (-self)

    def __mul__(self, other):
        other = QR(other)
        if not self or not other:
            return QR()
        g = self.n.gcd(other.d)
        h = other.n.gcd(self.d)
        return QR(uexact(self.n, g)*uexact(other.n, h),
                  uexact(self.d, h)*uexact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = QR(other)
        assert other
        return self*QR(other.d, other.n, False)

    def __eq__(self, other):
        other = QR(other)
        return self.n*other.d == other.n*self.d

def tr(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def qconst(x):
    x = QR(x)
    return [x] if x else []

QZERO, QONE = [], [QR(1)]

def qadd(a, b):
    n = max(len(a), len(b))
    return tr([(a[i] if i < len(a) else QR())+
               (b[i] if i < len(b) else QR()) for i in range(n)])

def qadd_all(values):
    out = []
    for value in values:
        out = qadd(out, value)
    return out

def qneg(a):
    return [-x for x in a]

def qsub(a, b):
    return qadd(a, qneg(b))

def qscale(a, c):
    c = QR(c)
    return tr([x*c for x in a])

def qmul(a, b):
    tick()
    if not a or not b:
        return []
    out = [QR() for _ in range(len(a)+len(b)-1)]
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i+j] = out[i+j]+x*y
    return tr(out)

def qeq(a, b):
    a, b = tr(a), tr(b)
    return len(a) == len(b) and all(x == y for x, y in zip(a, b))

def qdivrem(a, b):
    tick()
    a, b = tr(a), tr(b)
    assert b
    original = list(a)
    out = [QR() for _ in range(max(0, len(a)-len(b)+1))]
    while a and len(a) >= len(b):
        tick()
        shift = len(a)-len(b)
        c = a[-1]/b[-1]
        out[shift] = out[shift]+c
        for j, value in enumerate(b):
            a[shift+j] = a[shift+j]-c*value
        a = tr(a)
    out = tr(out)
    assert qeq(qadd(qmul(out, b), a), original)
    STAT["taggedEuclideanDivisions"] += 1
    return out, a

def qexact(a, b):
    q, rem = qdivrem(a, b)
    assert not rem
    return q

def qmonic(a):
    a = tr(a)
    return qscale(a, QR(1)/a[-1]) if a else []

def qxgcd(a, b):
    a, b = tr(a), tr(b)
    r0, r1 = list(a), list(b)
    s0, s1 = list(QONE), []
    t0, t1 = [], list(QONE)
    while r1:
        tick()
        quo, rem = qdivrem(r0, r1)
        r0, r1 = r1, rem
        s0, s1 = s1, qsub(s0, qmul(quo, s1))
        t0, t1 = t1, qsub(t0, qmul(quo, t1))
    if r0:
        scale = QR(1)/r0[-1]
        r0, s0, t0 = qscale(r0, scale), qscale(s0, scale), qscale(t0, scale)
    assert qeq(qadd(qmul(s0, a), qmul(t0, b)), r0)
    STAT["taggedPairReturns"] += 1
    return r0, s0, t0

def qgcd(a, b):
    a, b = tr(a), tr(b)
    while b:
        _, rem = qdivrem(a, b)
        a, b = b, rem
    return qmonic(a)

def qfrom_mpoly(p):
    data = p.to_dict()
    dt = max((int(e[1]) for e in data), default=-1)
    out = []
    for j in range(dt+1):
        coeff = CTX.from_dict({(int(e[0]), 0):c
                              for e, c in data.items() if int(e[1]) == j})
        out.append(QR(to_univariate(coeff)))
    return tr(out)

def qprofile(a):
    data = []
    for j, c in enumerate(a):
        if c:
            data.append([j,
                [[i, str(c.n[i])] for i in range(int(c.n.degree())+1) if c.n[i]],
                [[i, str(c.d[i])] for i in range(int(c.d.degree())+1) if c.d[i]]])
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"tDegree":len(tr(a))-1, "nonzeroCoefficients":len(data),
            "maxNumeratorRDegree":max((int(c.n.degree()) for c in a if c), default=-1),
            "maxDenominatorRDegree":max((int(c.d.degree()) for c in a if c), default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}

def qden_lcm(polys):
    den = UO
    for a in polys:
        for c in a:
            if c:
                den = uexact(den, den.gcd(c.d))*c.d
    if den:
        den = den*(fmpq(1)/den[int(den.degree())])
    return den

def qscaled_mpoly(a, den):
    out = ZERO
    for j, c in enumerate(a):
        if c:
            out += from_univariate(c.n*uexact(den, c.d))*tp**j
    return out


GEN=[]
TAGS=[]
MINORS=[]
QN=[]
PAIR_LIST=[]
for i in range(14):
    for j in range(i+1,14):
        if len(GEN)==1:
            break
        tick()
        determinant=COLS[i][0]*COLS[j][1]-COLS[j][0]*COLS[i][1]
        MINORS.append(determinant)
        PAIR_LIST.append((i,j))
        current=qfrom_mpoly(determinant)
        QN.append(current)
        TAGS.append([])
        STAT["fixedModuleMinorCount"]+=1
        if current:
            GEN,left,right=qxgcd(GEN,current)
            TAGS=[qmul(left,tag) for tag in TAGS]
            TAGS[-1]=qadd(TAGS[-1],right)
            emit("FIXED_LEXICOGRAPHIC_MODULE_GENERATION_STAGE",
                 appendedPair=[i,j],appendedColumns=[COL_NAMES[i],COL_NAMES[j]],
                 minor=profile(determinant),gcd=qprofile(GEN),
                 visitedPairs=len(PAIR_LIST),
                 allFourteenColumnsAlreadyFormed=True,
                 allSixteenOriginalForwardSourcesAlreadyFormed=True,
                 statistics=dict(STAT))
    if len(GEN)==1:
        break
if not GEN:
    emit("FINAL",status="ALL_FIXED_TWO_ROW_MINORS_ZERO",
         noExclusionClaim=True,allOriginalForwardSourcesFormed=True,
         allColumnsFormed=True,visitedPairs=len(PAIR_LIST),
         originalNInverseFormed=False,oldFrozenTargetsReplayed=False,
         ordinaryISPCompleted=False,statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

assert qeq(qadd_all(qmul(TAGS[i],QN[i]) for i in range(len(TAGS))),GEN)
QS=qfrom_mpoly(SUPPORT)
REMAIN=list(GEN)
TO_SUPPORT=list(QONE)
EXPONENT=0
supported=True
while len(REMAIN)>1:
    tick()
    common=qgcd(REMAIN,QS)
    if len(common)<=1:
        supported=False
        break
    REMAIN=qexact(REMAIN,common)
    TO_SUPPORT=qmul(TO_SUPPORT,qexact(QS,common))
    EXPONENT+=1
    STAT["supportDivisions"]+=1
    emit("NEW_ORIGINAL_SUPPORT_DIVISION",
         exponent=EXPONENT,removed=qprofile(common),
         remaining=qprofile(REMAIN),statistics=dict(STAT))

if supported:
    assert qeq(REMAIN,QONE)
    TARGET_Q=list(QONE)
    for _ in range(EXPONENT):
        TARGET_Q=qmul(TARGET_Q,QS)
    assert qeq(qmul(GEN,TO_SUPPORT),TARGET_Q)
    TAGS=[qmul(tag,TO_SUPPORT) for tag in TAGS]
else:
    TARGET_Q=list(GEN)

assert qeq(qadd_all(qmul(TAGS[i],QN[i]) for i in range(len(TAGS))),TARGET_Q)
DEN_R=qden_lcm(TAGS+[TARGET_Q])
MINOR_TAGS=[qscaled_mpoly(tag,DEN_R) for tag in TAGS]
TARGET=qscaled_mpoly(TARGET_Q,DEN_R)
assert sum((MINOR_TAGS[i]*MINORS[i] for i in range(len(MINORS))),ZERO)==TARGET
if supported:
    assert TARGET==from_univariate(DEN_R)*SUPPORT**EXPONENT

# Each determinant's exact scalar-row cofactor transports to all 16 originals.
FORWARD_TAGS=[ZP() for _ in range(16)]
for k,(i,j) in enumerate(PAIR_LIST):
    tick()
    weight=MINOR_TAGS[k]
    if not weight:
        continue
    Ai,Bi=COLS[i]
    Aj,Bj=COLS[j]
    for n in range(16):
        cofactor=COLTAGS[i][n]*Rat(Bj)-COLTAGS[j][n]*Rat(Bi)
        FORWARD_TAGS[n]=FORWARD_TAGS[n]+cofactor*Rat(weight)
assert zsum(FORWARD_TAGS[i]*RAW[i] for i in range(16))==ZP(TARGET)
for tag in FORWARD_TAGS:
    zpaid(tag)

TAG_DEN=zden_lcm(FORWARD_TAGS)
SOURCE_DEN=zden_lcm(RAW)
paid_den(TAG_DEN)
paid_den(SOURCE_DEN)
NUM_TAGS=[zpolynomial(tag*Rat(TAG_DEN)) for tag in FORWARD_TAGS]
NUM_SOURCES=[zpolynomial(value*Rat(SOURCE_DEN)) for value in RAW]
ORDINARY_TARGET=TAG_DEN*SOURCE_DEN*TARGET
assert zsum(NUM_TAGS[i]*NUM_SOURCES[i] for i in range(16))==ZP(ORDINARY_TARGET)
ACTUAL_TAGS=[zpolynomial(tag*Rat(SOURCE_DEN)) for tag in NUM_TAGS]
assert zsum(ACTUAL_TAGS[i]*RAW[i] for i in range(16))==ZP(ORDINARY_TARGET)
STAT["ordinaryForwardSourceReturns"]+=3

emit("ALL_SIXTEEN_FORWARD_ORIGINALS_ORDINARY_RETURN",
     literalOrdinaryTarget=profile(ORDINARY_TARGET),
     coefficientFieldClearing=uprofile(DEN_R),
     actualSourceCommonDenominator=profile(SOURCE_DEN),
     actualTagClearingDenominator=profile(TAG_DEN),
     commonNumeratorMultipliers=[
         {"name":name,**zprofile(tag)} for name,tag in zip(RAW_NAMES,NUM_TAGS)],
     actualOriginalMultipliers=[
         {"name":name,**zprofile(tag)} for name,tag in zip(RAW_NAMES,ACTUAL_TAGS)],
     completeOrdinaryOriginalReturn=True,allActualSourceDenominatorsReturned=True,
     fixedPairList=[list(pair) for pair in PAIR_LIST],
     allThetaZeroFibersRetained=True,statistics=dict(STAT))

if not supported:
    emit("FINAL",status="UNPAID_FORWARD_MODULE_GCD_REMAINS",
         genericGcd=qprofile(GEN),unpaidRemainder=qprofile(REMAIN),
         ordinaryNecessaryTarget=profile(ORDINARY_TARGET),
         completeOrdinaryOriginalReturn=True,
         excludedKappaZeroBranch=False,ordinaryISPCompleted=False,
         noSourceOrTargetChange=True,noFactorOrFiberSearch=True,
         oldFrozenTargetsReplayed=False,statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

COVER=from_univariate(DEN_R)
REMOVED=ONE
while int(COVER.total_degree())>0:
    tick()
    common=COVER.gcd(SUPPORT)
    if int(common.total_degree())<=0:
        break
    COVER=exact(COVER,common)
    REMOVED*=common
assert COVER*REMOVED==from_univariate(DEN_R)
assert all(int(e[1])==0 for e in COVER.to_dict())
paid_den(REMOVED)
closed=int(COVER.total_degree())==0
emit("FINAL",
     status="ORIGINAL_FORWARD_MODULE_UNIT" if closed else "NEW_FORWARD_NECESSARY_PURE_R_COVER",
     excludedKappaZeroBranch=closed,excludedGeneralThreeNeighborK4=False,
     remainingPureRCover=profile(COVER),removedPaidFactor=profile(REMOVED),
     newUnitSupport=profile(SUPPORT),supportExponent=EXPONENT,
     originalCramerUnit=rprofile(GAMMA),originalQuadraticConstant=rprofile(ELL),
     allOriginalForwardSourcesFormed=True,allFourteenColumnsFormed=True,
     completeOrdinaryOriginalReturn=True,
     allDenominatorZeroFibersRetained=True,allThetaZeroFibersRetained=True,
     originalNInverseFormed=False,oldC51FactorOrFieldReconstruction=False,
     allCoefficientDataKeptInMemoryOnly=True,ordinaryISPCompleted=False,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
