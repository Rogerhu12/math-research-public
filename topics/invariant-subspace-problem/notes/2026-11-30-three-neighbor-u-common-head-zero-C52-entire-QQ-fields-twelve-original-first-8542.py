#!/usr/bin/env python3
"""FIRST C52 complete QQ constant fields of the original h-zero model.

In ONE 120-second / 1-GiB budget, reconstruct only the registered
necessary C52 and its full twelve-original identity, with the exact
published profile.  Then factor C52 completely over QQ, retain every
original multiplicity, and process each WHOLE QQ[x]/phi[y] in fixed order.
All twelve actual sources, denominators and paid strip identities are
formed before each field calculation. No root or y-embedding is selected.
Only literal actual-old-unit targets are lifted to the twelve original
numerators plus phi, then back through all actual source denominators.
The final ordinary product/power DAG retains every factor thickness.
No separate replay, old unresolved tail, pilot, or sampled field occurs.
"""
import time
START = time.perf_counter()
DEADLINE = START+120
import signal
signal.setitimer(signal.ITIMER_REAL,max(0.001,DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
import hashlib
import json
import sys

def emit(stage,**values):
    values.update(stage=stage,seconds=time.perf_counter()-START)
    print(json.dumps(values,sort_keys=True,separators=(",",":")),flush=True)

emit("START",target="H_ZERO_C52_ALL_QQ_FIELDS_COMPLETE_TWELVE_ORIGINAL_RETURN",
     innerSeconds=120,addressSpaceBytes=1024**3,outerSeconds=135,
     python=sys.version.split()[0],dependency="python-flint",
     originalSourceCount=12,newTargetInvocation=1,
     coefficientOutput=False,oldFrozenTargetsReplayed=False,
     registeredNecessaryCoverOnlyReconstructedInSameBudget=True,
     allQQFactorsAndOriginalMultiplicitiesRequired=True)

import flint
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT={
    "exactPhysicalPolynomialProducts":0,
    "paidDenominatorReturns":0,
    "physicalDefinitionReturns":0,
    "exactXPolynomialProducts":0,
    "paidNumeratorStrips":0,
    "fieldPolynomialDivisions":0,
    "fieldTaggedGcdReturns":0,
    "ordinaryOriginalReturns":0,
    "paidPureXDivisions":0,
    "qqFactorProducts":0,"constantFieldReductions":0,
    "constantFieldInverseReturns":0,"fieldSourceBezoutReturns":0,
    "fieldPaidSupportDivisions":0,"fieldOrdinaryNumeratorReturns":0,
    "fieldActualDenominatorReturns":0,"fieldLiteralUnitReturns":0,
    "globalPowerDAGSteps":0,
}
CTX=fmpq_mpoly_ctx.get(("x","y"),"lex")
xp,yp=CTX.gens()
ONE=CTX.constant(1)
ZERO=CTX.constant(0)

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
    STAT["exactPhysicalPolynomialProducts"] += 1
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




# Entire h0 coordinates; every restored denominator has original payment.
xx,yy=Rat(xp),Rat(yp)
f0=3*xx**3+3*xx**2-3*xx*yy-2*yy-yy**2
Y0=yy*(yy-1)
dd=Y0/(2*f0)
nn=1-dd
RR=1-2*dd
cc=1+2*dd
be=cc/(4*nn)
al=3*cc*xx/(8*nn**2)
zz=-3*cc**2*yy/(32*nn**3)
qq=xx*(3*xx+2)-yy
ww=RR*cc*qq-2*dd*cc*yy-8*dd**2*xx
UU=ww+2*RR*dd
TT=nn*qq+dd*(1-yy)
EE=3*UU**2-8*RR*dd*UU+4*RR**2*dd*TT
bb=cc*EE/(32*RR*nn**2*UU)
omega=3*cc*ww/(64*nn**3)
JJ=be*bb+omega
aa=-dd/(2*nn)
LAM=RR*aa
MU=nn*al+be/2
FF=LAM/2+dd*MU
W0=9*xx**3+9*xx**2+6*xx**2*yy+3*xx*yy-yy-2*yy**2
THETA=Y0**2*W0-2*f0**2*qq*(xx+yy)
assert f0.d==ONE and Y0.d==ONE and THETA.d==ONE
NHEAD=2*f0.n-Y0.n
RHEAD=f0.n-Y0.n
CHEAD=f0.n+Y0.n

# This first support suffices to pay the actual rational U denominator.
PRE_UNITS=[
    ("f: true PD source and y(y-1),d units",f0.n),
    ("y: original z",yp),
    ("y-1: original A2 unit on h0",yp-ONE),
    ("N=2f-Y: original n",NHEAD),
    ("Rhead=f-Y: original R",RHEAD),
    ("Chead=f+Y: original c on h0",CHEAD),
]
PRE_SUPPORT=ONE
for name,value in PRE_UNITS:
    assert value
    PRE_SUPPORT*=value

def strip_paid_polynomial(value,support):
    assert value and support
    left=value
    while int(left.total_degree())>0:
        tick()
        common=left.gcd(support)
        if int(common.total_degree())<=0:
            break
        left=exact(left,common)
    return left

assert int(strip_paid_polynomial(UU.d,PRE_SUPPORT).total_degree())==0
assert UU.n
BASE_UNITS=PRE_UNITS+[
    ("num(U): original B0 unit on h0",UU.n),
    ("q: original Q",qq.n),
    ("x+y: original kappa",(xx+yy).n),
    ("x+1: Theta(-1,y) ordinary unit",(xx+1).n),
]
BASE_SUPPORT=ONE
for name,value in BASE_UNITS:
    assert value
    BASE_SUPPORT*=value
PAID_CACHE=set()

def paid_den(d):
    d=poly(d)
    assert d
    key=str(d)
    if key in PAID_CACHE:
        return
    left=strip_paid_polynomial(d,BASE_SUPPORT)
    assert int(left.total_degree())==0,(
        "unpaid actual physical denominator",profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"]+=1

def paid(value):
    value=Rat(value)
    paid_den(value.d)
    return value

for name,value in BASE_UNITS:
    paid(1/Rat(value))
for value in [f0,Y0,dd,nn,RR,cc,be,al,zz,qq,ww,UU,TT,EE,
              bb,omega,JJ,aa,LAM,MU,FF,W0,THETA]:
    paid(value)
paid(1/zz)
# No alpha or x inverse is used.
class K:
    """The true three-point algebra in (1,v,e), u=0."""
    def __init__(self, a0=0, a1=0, a2=0):
        if isinstance(a0, K):
            self.c = a0.c
        else:
            self.c = (Rat(a0), Rat(a1), Rat(a2))

    def __bool__(self):
        return any(bool(x) for x in self.c)

    def __neg__(self):
        return K(*[-x for x in self.c])

    def __add__(self, other):
        other = K(other)
        return K(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-K(other))

    def __rsub__(self, other):
        return K(other)+(-self)

    def __mul__(self, other):
        other = K(other)
        a0, a1, a2 = self.c
        b0, b1, b2 = other.c
        cross = a1*b2+a2*b1
        return K(
            a0*b0+zz*cross-zz*a2*b2,
            a0*b1+a1*b0+a1*b1-2*zz*nn*cross+zz*a2*b2,
            a0*b2+a2*b0+a1*b1-2*zz*nn*a2*b2,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return K(*[x/other for x in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out, base = K(1), self
        while power:
            if power & 1:
                out = out*base
            power //= 2
            if power:
                base = base*base
        return out

    def __eq__(self, other):
        other = K(other)
        return all(self.c[i] == other.c[i] for i in range(3))

def sumk(values):
    return sum(values, K())

def scalar(value):
    value = K(value)
    assert not value.c[1] and not value.c[2]
    return value.c[0]

def tau_tri(value):
    value = K(value)
    return value.c[0]*nn+value.c[1]/2


BASIS=[K(1),K(0,1),K(0,0,1)]
kv,ke=BASIS[1],BASIS[2]
assert kv*kv==kv+ke
assert kv*ke==K(zz)-kv*(2*zz*nn)
assert ke*ke==K(-zz)+kv*zz-ke*(2*zz*nn)
H=[
    [nn,Rat(1)/2,Rat(0)],
    [Rat(1)/2,Rat(1)/2,Rat(0)],
    [Rat(0),Rat(0),-zz*RR/2],
]
HINV=[
    [2/RR,-2/RR,Rat(0)],
    [-2/RR,4*nn/RR,Rat(0)],
    [Rat(0),Rat(0),-2/(zz*RR)],
]
AM=[
    [aa-bb,aa+bb-2*JJ,-zz*RR*aa],
    [2*nn*bb-2*dd*aa,-aa-bb+4*nn*JJ,-RR*JJ],
    [JJ/zz-dd,aa+JJ/zz,2*bb-4*nn*JJ],
]
for i in range(3):
    for j in range(3):
        eqr(sumr(H[i][k]*HINV[k][j] for k in range(3)),int(i==j))
KM=[[sumr(AM[i][k]*HINV[k][j] for k in range(3))
     for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        eqr(KM[i][j],KM[j][i])
TPARAM=[al,be,Rat(1)]
DM=[list(AM[i])+[dd*TPARAM[i]] for i in range(3)]
DM.append([MU,(al+be)/2,-zz*RR/2,Rat(0)])
for row in DM+KM:
    for value in row:
        paid(value)

def full(values):
    assert len(values) == 4
    return [K(x) for x in values]

def fadd(v, w):
    return [v[i]+w[i] for i in range(4)]

def fscale(v, c0):
    return [x*c0 for x in v]

def fmul(v, w):
    a0, a1, a2, aD = v
    b0, b1, b2, bD = w
    cross = a1*b2+a2*b1
    return [
        a0*b0+cross*zz-(a2*b2)*zz,
        a0*b1+a1*b0+a1*b1-cross*(2*zz*nn)+(a2*b2)*zz,
        a0*b2+a2*b0+a1*b1-(a2*b2)*(2*zz*nn),
        aD*bD,
    ]

def dact(v):
    return [sumk(v[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ftau(v):
    return v[0]*nn+v[1]/2+v[3]*dd


FONE=full([1,0,0,1])
DVEC=dact(FONE)
assert DVEC==full([aa-bb+dd*al,2*nn*bb-2*dd*aa+dd*be,JJ/zz,MU])
eqr(scalar(ftau(DVEC))/2,FF)

def node_N(v):
    v2=fmul(v,v)
    dminusF=fadd(DVEC,fscale(FONE,-FF))
    tx=ftau(v)
    return (ftau(fmul(dminusF,v2))/2
            -tx*ftau(fmul(DVEC,v))
            +(tx*tx)*FF
            +ftau(fmul(v,dact(v)))/4)

def node_P(v):
    tx=ftau(v)
    v2=fmul(v,v)
    return ftau(fmul(v2,v))/2-(tx*ftau(v2))*Rat(3)/2+tx**3

ROW=[sumk(BASIS[i]*KM[i][j] for i in range(3)) for j in range(3)]
ROW.append(K(al)+kv*be+ke)
assert sumk(ROW[j]*BASIS[j] for j in range(3))==K()
DROW=full([al,be,1,0])
NU=node_N(ROW)
PU=node_P(ROW)
RAW_PD=scalar(node_P(DROW))
RAW_ND=scalar(node_N(DROW))
RAW_NW=scalar(node_N(full([0,1,0,0])))
ETRI=ftau(fmul(ROW,ROW))
ED_SQUARE=scalar(ftau(fmul(DROW,DROW)))
EVEC=full(list(ETRI.c)+[ED_SQUARE])
EFULL=fadd(fadd(EVEC,fscale(dact(DVEC),-2)),
           fadd(fscale(fmul(DVEC,DVEC),-2),fscale(DVEC,4*FF)))
ECOEFF=[scalar(value) for value in EFULL]
EK=K(*ECOEFF[:3])
RAW_ED=ECOEFF[3]
RAW_E0=tau_tri(EK)
RAW_EV=tau_tri(kv*EK)
RAW_EW=tau_tri((ke+K(2*zz*nn))*EK)
N0,NV,NE=NU.c
P0,PV,PE=PU.c
RAW_NAMES=[
    "Nw_original_zero_node",
    "ED_original_fourth_mean",
    "PD_original_D_cubic",
    "ND_original_D_quadratic",
    "E0_original_internal_mean",
    "Ev_original_internal_mean",
    "Ew_original_internal_mean",
    "N0_same_m",
    "Nv_minus_Ne_same_m",
    "P0_minus_2zNv_same_m",
    "Pv_minus_2(1-2zn)Nv_same_m",
    "Pe_minus_2Nv_same_m",
]
RAW=[
    RAW_NW,RAW_ED,RAW_PD,RAW_ND,RAW_E0,RAW_EV,RAW_EW,
    N0,NV-NE,P0-2*zz*NV,
    PV-2*(1-2*zz*nn)*NV,PE-2*NV,
]
assert len(RAW)==12
for value in RAW:
    paid(value)
NUM=[value.n for value in RAW]
DEN=[value.d for value in RAW]
emit("ALL_TWELVE_ACTUAL_ORIGINAL_SOURCES_FORMED",
     sources=[{"index":i,"name":name,**rprofile(value)}
              for i,(name,value) in enumerate(zip(RAW_NAMES,RAW))],
     flintVersion=getattr(flint,"__version__","unknown"),
     fullFourthPoint=True,commonMRelation="Nv=-4*m^3",
     projectionStarted=False,allRestoredZeroSourcesRetained=True,
     statistics=dict(STAT))

# Check the original bridges only after all twelve physical sources.
eqr(4*nn*be-cc,0)
eqr(RAW_NW,0)
eqr(RAW_ED,0)
eqr(RAW_PD,0)
eqr(RAW_E0,0)
eqr(omega,zz/2+al*(RR*nn*al+RR*be-dd**2/nn))
eqr(JJ,be*bb+omega)
eqr(2*dd*f0-Y0,-2048*nn**5*RAW_PD/(9*RR*cc**3))
QACT=RR*(zz+2*al*(nn*al+be))/4
KAPPA=cc*al-4*nn*zz
DELTA=(dd*cc*al**2-8*dd*nn*zz*al
       +zz*(2*nn*be**2-cc*be+cc/2)+4*nn**2*zz**2)
eqr(dd*DELTA-4*nn*QACT*KAPPA,
    8*nn*(RAW_ND-dd*RAW_PD)/RR)
eqr(QACT,3*RR*cc**2*qq/(128*nn**3))
eqr(KAPPA,3*cc**2*(xx+yy)/(8*nn**2))
eqr(THETA,4096*f0**2*nn**5*RAW_ND/(9*RR*cc**3))

B0=(32*nn*(2*nn*be-1)*omega+
    (2*RR*dd*cc/nn)*(be-1))
eqr(B0,-3*RR*cc*UU/(4*nn**2))
A0=2*((4*nn*be-2)**2-RR**2)
C0=(32*nn**2*omega**2+(2*RR*dd*cc/nn)*omega+
    RR**2*dd*zz/nn+2*dd*RR**2*al*(nn*al+be))
eqr(A0,0)
eqr(RAW_E0,A0*bb**2+B0*bb+C0)
eqr(RAW_E0,(3*cc**2/(128*nn**4))*(EE-UU*(32*RR*nn**2*bb/cc)))
# Exact polynomial division returns the paid x+1 difference source;
# no selected root or polynomial substitution API is used.
THETA_XPLUS=exact(THETA.n+2*yp**2*(yp-ONE)**3,xp+ONE)

def det3(matrix):
    return (matrix[0][0]*(matrix[1][1]*matrix[2][2]-matrix[1][2]*matrix[2][1])
            -matrix[0][1]*(matrix[1][0]*matrix[2][2]-matrix[1][2]*matrix[2][0])
            +matrix[0][2]*(matrix[1][0]*matrix[2][1]-matrix[1][1]*matrix[2][0]))
TACT=K(al)+kv*be+ke
MT_COLUMNS=[(TACT*v).c for v in BASIS]
MT=[[MT_COLUMNS[j][i] for j in range(3)] for i in range(3)]
DET_A=det3(AM)
DET_MT=det3(MT)
DISC_V=zz*(-4+zz*(4*nn**2+36*nn-27)-32*nn**3*zz**2)
PHYSICAL_UNITS=[
    ("Nv=-4*m^3",NV),
    ("detA: actual triangle edges and weights",DET_A),
    ("detMT: actual D edges",DET_MT),
    ("discV: original distinct neighbor values",DISC_V),
]
for name,value in PHYSICAL_UNITS:
    paid(value)
SUPPORT_FACTORS=[value for name,value in BASE_UNITS]
SUPPORT_NAMES=[name for name,value in BASE_UNITS]
for name,value in PHYSICAL_UNITS:
    SUPPORT_FACTORS.append(value.n)
    SUPPORT_NAMES.append(name+";actual numerator")
SUPPORT=ONE
for factor in SUPPORT_FACTORS:
    SUPPORT*=factor
ZERO_PAID=[name for name,value in PHYSICAL_UNITS if not value]
emit("ALL_ORIGINAL_BRIDGES_AND_ACTUAL_SUPPORT_RETURNED",
     theta=profile(THETA.n),thetaOriginalMultiplier=rprofile(
         4096*f0**2*nn**5/(9*RR*cc**3)),
     firstMeanHead=rprofile(B0),dRestorationMultiplier=rprofile(1/(2*f0)),
     bRestorationMultiplier=rprofile(1/B0),
     physicalUnits=[{"name":name,**rprofile(value)}
                    for name,value in PHYSICAL_UNITS],
     actualSupport=profile(SUPPORT),
     actualSupportFactorCount=len(SUPPORT_FACTORS),
     zeroActualPaidUnits=ZERO_PAID,
     allTwelveOriginalSourcesAlreadyFormed=True,
     noAlphaOrXInverse=True,noConjugateNormInverse=True,
     statistics=dict(STAT))

assert SUPPORT, "registered original C52 model has a zero support image"

# Strip only actual paid source factors, with all originals already present.
PRIMITIVE=[]
STRIP_UNITS=[]
for source_index,value in enumerate(NUM):
    tick()
    if not value:
        primitive,unit=ZERO,ONE
    else:
        primitive,unit=value,ONE
        while int(primitive.total_degree())>0:
            common=primitive.gcd(SUPPORT)
            if int(common.total_degree())<=0:
                break
            primitive=exact(primitive,common)
            unit*=common
            STAT["paidNumeratorStrips"]+=1
        assert primitive*unit==value
        assert int(strip_paid_polynomial(unit,SUPPORT).total_degree())==0
    PRIMITIVE.append(primitive)
    STRIP_UNITS.append(unit)
emit("ALL_TWELVE_ACTUAL_PAID_NUMERATOR_STRIPS_RETURNED",
     sourceCount=12,allZeroSourcesRetained=True,
     primitiveProfiles=[profile(p) for p in PRIMITIVE],
     actualPaidStripProfiles=[profile(p) for p in STRIP_UNITS],
     everyOrdinaryIdentity="NUM_i = actualPaidStrip_i * primitive_i",
     allExactQuotientsMultipliedBack=True,
     unknownXFactorsNotPaidByGenericArithmetic=True,
     statistics=dict(STAT))

UZ,UO=fmpq_poly([]),fmpq_poly([1])
def uexact(a,b):
    tick()
    assert b
    q,rem=divmod(a,b)
    assert not rem and q*b==a
    STAT["exactXPolynomialProducts"]+=1
    return q

def uprofile(p):
    data=[(i,str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw=json.dumps(data,separators=(",",":")).encode()
    return {"degree":int(p.degree()),"terms":len(data),
            "sha256":hashlib.sha256(raw).hexdigest()}

def from_univariate(p):
    return CTX.from_dict({(i,0):p[i]
                          for i in range(int(p.degree())+1) if p[i]})

def to_univariate(p):
    data=p.to_dict()
    assert all(int(e[1])==0 for e in data)
    deg=max((int(e[0]) for e in data),default=-1)
    co=[fmpq(0)]*(deg+1)
    for e,value in data.items():
        co[int(e[0])]=value
    out=fmpq_poly(co)
    assert from_univariate(out)==p
    return out

class QR:
    """Exact QQ(x), with every polynomial division multiplied back."""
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


def ulcm(a, b):
    assert a and b
    out = uexact(a, a.gcd(b))*b
    lc = out[int(out.degree())]
    out = out*(fmpq(1)/lc)
    assert not divmod(out, a)[1] and not divmod(out, b)[1]
    return out


# Polynomials in y over exact QQ(x), low coefficient first.
def ptrim(p):
    p=list(p)
    while p and not p[-1]:
        p.pop()
    return p

def pzero():
    return []

def pone():
    return [QR(1)]

def padd(a,b):
    out=[QR() for _ in range(max(len(a),len(b)))]
    for i in range(len(out)):
        out[i]=(a[i] if i<len(a) else QR())+(b[i] if i<len(b) else QR())
    return ptrim(out)

def pneg(a):
    return [-x for x in a]

def psub(a,b):
    return padd(a,pneg(b))

def pscale(a,c0):
    c0=QR(c0)
    return ptrim([x*c0 for x in a]) if c0 else []

def pmul(a,b):
    tick()
    if not a or not b:
        return []
    out=[QR() for _ in range(len(a)+len(b)-1)]
    for i,x0 in enumerate(a):
        for j,y0 in enumerate(b):
            out[i+j]=out[i+j]+x0*y0
    return ptrim(out)

def peq(a,b):
    return not psub(a,b)

def pdivmod(a,b):
    tick()
    assert b
    quotient=[QR() for _ in range(max(0,len(a)-len(b)+1))]
    remainder=list(a)
    while remainder and len(remainder)>=len(b):
        shift=len(remainder)-len(b)
        c0=remainder[-1]/b[-1]
        quotient[shift]=quotient[shift]+c0
        for j in range(len(b)):
            remainder[shift+j]=remainder[shift+j]-c0*b[j]
        remainder=ptrim(remainder)
    quotient=ptrim(quotient)
    assert peq(padd(pmul(quotient,b),remainder),a)
    assert not remainder or len(remainder)<len(b)
    STAT["fieldPolynomialDivisions"]+=1
    return quotient,remainder

def pxgcd(a,b):
    r0,r1=list(a),list(b)
    s0,s1=pone(),pzero()
    t0,t1=pzero(),pone()
    while r1:
        q,r=pdivmod(r0,r1)
        r0,r1=r1,r
        s0,s1=s1,psub(s0,pmul(q,s1))
        t0,t1=t1,psub(t0,pmul(q,t1))
    assert r0
    leading=r0[-1]
    inv=QR(1)/leading
    g,s,t=pscale(r0,inv),pscale(s0,inv),pscale(t0,inv)
    assert peq(padd(pmul(s,a),pmul(t,b)),g)
    assert g[-1]==QR(1)
    return g,s,t

def pfrom_poly(p):
    groups={}
    for e,value in p.to_dict().items():
        xi,yi=map(int,e)
        groups.setdefault(yi,{})[xi]=value
    degree=max(groups,default=-1)
    out=[QR() for _ in range(degree+1)]
    for yi,terms in groups.items():
        co=[fmpq(0)]*(max(terms)+1)
        for xi,value in terms.items():
            co[xi]=value
        out[yi]=QR(fmpq_poly(co))
    return ptrim(out)

def pclear_poly(p,denominator):
    data={}
    for yi,value in enumerate(p):
        num=value.n*uexact(denominator,value.d)
        for xi in range(int(num.degree())+1):
            if num[xi]:
                data[(xi,yi)]=num[xi]
    out=CTX.from_dict(data)
    assert peq(pfrom_poly(out),pscale(p,QR(denominator)))
    return out

def pprofile(p):
    data=[]
    for i,value in enumerate(p):
        if value:
            data.append([i,
                [[j,str(value.n[j])] for j in range(int(value.n.degree())+1)
                 if value.n[j]],
                [[j,str(value.d[j])] for j in range(int(value.d.degree())+1)
                 if value.d[j]]])
    raw=json.dumps(data,separators=(",",":")).encode()
    return {
        "yDegree":len(p)-1,
        "nonzeroCoefficients":len(data),
        "maxNumeratorXDegree":max((int(a.n.degree()) for a in p),default=-1),
        "maxDenominatorXDegree":max((int(a.d.degree()) for a in p),default=-1),
        "sha256":hashlib.sha256(raw).hexdigest(),
    }

YP=[pfrom_poly(p) for p in PRIMITIVE]
for value,original in zip(YP,PRIMITIVE):
    assert pclear_poly(value,UO)==original
# Complete originals and actual paid strips precede this fixed order.
ORDER=[3,5,6,7,8,9,10,11,0,1,2,4]
assert sorted(ORDER)==list(range(12))
G=[]
TAGS=[[] for _ in range(12)]
USED=[]
for source_index in ORDER:
    tick()
    value=YP[source_index]
    if not value:
        continue
    USED.append(source_index)
    if not G:
        inv=QR(1)/value[-1]
        G=pscale(value,inv)
        TAGS[source_index]=[inv]
    else:
        Gnew,u0,v0=pxgcd(G,value)
        TAGS=[pmul(u0,p) for p in TAGS]
        TAGS[source_index]=padd(TAGS[source_index],v0)
        G=Gnew
    full_sum=[]
    for i in range(12):
        full_sum=padd(full_sum,pmul(TAGS[i],YP[i]))
    assert peq(full_sum,G)
    STAT["fieldTaggedGcdReturns"]+=1
    emit("FIXED_ORIGINAL_INDEX_TAGGED_GCD_RETURNED",
         sourceIndex=source_index,usedOriginalIndices=list(USED),
         currentGcd=pprofile(G),tagCount=12,
         allOriginalSourcesWereFormedBeforeProjection=True,
         fullRationalFieldTagIdentityReturned=True,
         statistics=dict(STAT))
    if len(G)==1:
        break

assert G and len(G)==1, "registered C52 necessary definition did not return its unit"
assert USED==[3,5], "registered ND/Ev definition order mismatch"

assert peq(G,pone())
DX=UO
for tag in TAGS:
    for value in tag:
        DX=ulcm(DX,value.d)
CLEARED_TAGS=[pclear_poly(tag,DX) for tag in TAGS]
DX_POLY=from_univariate(DX)
CLEARED_SUM=ZERO
for tag,primitive in zip(CLEARED_TAGS,PRIMITIVE):
    CLEARED_SUM+=tag*primitive
assert CLEARED_SUM==DX_POLY
STAT["ordinaryOriginalReturns"]+=1
emit("ACTUAL_PURE_X_DENOMINATORS_AND_CLEARED_ORIGINAL_GENERATORS_RETURNED",
     actualPureXClearing=uprofile(DX),
     sourceCount=12,allZeroTagsRetained=True,
     clearedTagProfiles=[profile(p) for p in CLEARED_TAGS],
     actualExpandedOrdinaryIdentity="sum A_i * primitive_i = DX(x)",
     actualExpandedSum=profile(CLEARED_SUM),
     everyCoefficientDenominatorActuallyMultipliedBack=True,
     allUnknownXHeadsPresentInActualClearing=True,
     statistics=dict(STAT))

# Full ordinary source return without unnecessary expanded support products.
# Every base NUM_i=U_i*primitive_i was already multiplied back.
DAG=[{"op":"leaf","value":ZERO},{"op":"leaf","value":ONE}]
def dleaf(value):
    value=poly(value)
    if not value:
        return 0
    if value==ONE:
        return 1
    DAG.append({"op":"leaf","value":value})
    return len(DAG)-1

def dmul(a,b):
    if not a or not b:
        return 0
    if a==1:
        return b
    if b==1:
        return a
    DAG.append({"op":"mul","args":(a,b)})
    return len(DAG)-1

def dadd(values):
    values=[i for i in values if i]
    if not values:
        return 0
    if len(values)==1:
        return values[0]
    DAG.append({"op":"add","args":tuple(values)})
    return len(DAG)-1

ACTIVE=[i for i,tag in enumerate(CLEARED_TAGS) if tag]
PAID_PRODUCT_NODE=1
for i in ACTIVE:
    PAID_PRODUCT_NODE=dmul(PAID_PRODUCT_NODE,dleaf(STRIP_UNITS[i]))
ORDINARY_NUM_TAGS=[]
ORDINARY_RAW_TAGS=[]
for i in range(12):
    if not CLEARED_TAGS[i]:
        ORDINARY_NUM_TAGS.append(0)
        ORDINARY_RAW_TAGS.append(0)
        continue
    other_units=1
    for j in ACTIVE:
        if j!=i:
            other_units=dmul(other_units,dleaf(STRIP_UNITS[j]))
    tag_node=dmul(dleaf(CLEARED_TAGS[i]),other_units)
    ORDINARY_NUM_TAGS.append(tag_node)
    ORDINARY_RAW_TAGS.append(dmul(tag_node,dleaf(DEN[i])))
ORDINARY_NUM_SUM=dadd([
    dmul(ORDINARY_NUM_TAGS[i],dleaf(NUM[i])) for i in range(12)])
ORDINARY_TARGET=dmul(PAID_PRODUCT_NODE,dleaf(DX_POLY))
RULES=[
    {
        "rule":"ALL_ACTUAL_PAID_SOURCE_FACTORS_EXPANDED",
        "identity":"NUM_i=STRIP_UNITS_i*PRIMITIVE_i",
        "sourceCount":12,
        "allExactPolynomialProductsReturned":True,
    },
    {
        "rule":"ACTUAL_QQX_DENOMINATORS_CLEARED_AND_EXPANDED",
        "identity":"sum CLEARED_TAGS_i*PRIMITIVE_i=DX(x)",
        "sourceCount":12,"actualPureXClearing":uprofile(DX),
        "allCoefficientClearingDivisionsMultipliedBack":True,
    },
    {
        "rule":"POSITIVE_PAID_MULTIPLIER_RETURN_TO_ALL_ORIGINALS",
        "activeOriginalIndices":ACTIVE,
        "ordinaryNumeratorTagNodes":ORDINARY_NUM_TAGS,
        "ordinaryRawTagNodes":ORDINARY_RAW_TAGS,
        "actualOriginalDenominatorProfiles":[profile(p) for p in DEN],
        "ordinaryNumeratorSumNode":ORDINARY_NUM_SUM,
        "ordinaryTargetNode":ORDINARY_TARGET,
        "paidProductNode":PAID_PRODUCT_NODE,
        "literalTarget":"product(actual paid strip_i for nonzero tags) * DX(x)",
        "allZeroMultipliersRetained":True,
        "globalProductNotExpanded":True,
    },
]
STAT["ordinaryOriginalReturns"]+=1

# Only actual original paid support divisors are removed from pure DX.
COPEN_POLY=DX_POLY
REMOVED_X=ONE
while int(COPEN_POLY.total_degree())>0:
    common=COPEN_POLY.gcd(SUPPORT)
    if int(common.total_degree())<=0:
        break
    COPEN_POLY=exact(COPEN_POLY,common)
    REMOVED_X*=common
    STAT["paidPureXDivisions"]+=1
assert REMOVED_X*COPEN_POLY==DX_POLY
assert int(strip_paid_polynomial(REMOVED_X,SUPPORT).total_degree())==0
COPEN=to_univariate(COPEN_POLY)
RULES.append({
    "rule":"ONLY_ACTUAL_PHYSICAL_PAID_PURE_X_FACTORS_REMOVED",
    "actualPureXClearing":uprofile(DX),
    "actualPaidRemovedX":profile(REMOVED_X),
    "necessaryPureX":uprofile(COPEN),
    "fullProductMultipliedBack":True,
    "everyUnpaidXFactorRetained":True,
})
dag_meta=[]
for index,node in enumerate(DAG):
    if node["op"]=="leaf":
        dag_meta.append({"index":index,"op":"leaf",
                         "polynomial":profile(node["value"])})
    else:
        assert all(0<=parent<index for parent in node["args"])
        dag_meta.append({"index":index,"op":node["op"],
                         "args":list(node["args"])})
certificate_digest=hashlib.sha256(json.dumps(
    {"nodes":dag_meta,"rules":RULES},
    sort_keys=True,separators=(",",":")).encode()).hexdigest()
closed=int(COPEN.degree())==0
emit("REGISTERED_NECESSARY_C52_ORIGINAL_DEFINITION_RECONSTRUCTED",
     status=("ENTIRE_H_ZERO_ORIGINAL_K4_FACE_ORDINARY_UNIT"
             if closed else "NECESSARY_PURE_X_COVER_ON_ENTIRE_H_ZERO_FACE"),
     wholeHZeroFaceClosed=closed,broaderUzeroNotClaimed=True,
     sourceCount=12,fixedOriginalOrder=ORDER,usedOriginalIndices=USED,
     actualPureXClearing=uprofile(DX),
     actualPaidRemovedX=profile(REMOVED_X),
     necessaryPureX=uprofile(COPEN),
     ordinaryNumeratorTagCount=12,ordinaryRawTagCount=12,
     allZeroMultipliersRetained=True,
     actualSourceDenominatorsReturned=True,
     allBaseOrdinaryProductsExpanded=True,
     finalOrdinaryProductsRepresentedByFiniteDag=True,
     literalTarget="product(actual paid strip_i for nonzero tags) * REMOVED_X * Copen(x)",
     certificateSha256=certificate_digest,
     dagNodeCount=len(DAG),proofRuleCount=len(RULES),
     unknownXZeroFibresRetained=True,
     factorizationStarted=False,constantFieldStarted=False,
     noAlternateSourcePairTargetPowerOrField=True,
     statistics=dict(STAT))


# The preceding original calculation is solely the self-contained
# definition of this NEW field input.  It is neither a separate run
# nor a new claim for the earlier successful necessary-cover target.
C52= COPEN
C52_POLY=COPEN_POLY
C52_PROFILE=uprofile(C52)
DX_PROFILE=uprofile(DX)
assert C52_PROFILE==dict(
    degree=52,terms=35,
    sha256="69f552dca65ec91baa364a427f9d938c8980eecee1c5b922f50e6d003587f5d7")
assert DX_PROFILE==dict(
    degree=71,terms=54,
    sha256="7cda84d7c2d34ca402a967c7d8862730ef7a7d656bb5512e5e87d3737afe2966")
assert int(REMOVED_X.total_degree())==19 and len(REMOVED_X.to_dict())==20
assert REMOVED_X*C52_POLY==DX_POLY
NS=12
FIELD_OLD_ATOMS=list(zip(SUPPORT_NAMES,SUPPORT_FACTORS))
assert len(FIELD_OLD_ATOMS)==14
RESTORATION_DAG={
 "originalRawNames":RAW_NAMES,
 "exactOriginalScope":"three-neighbor full K4, n!=0,u=0,h=4*n*beta-c=0",
 "zeroNodeError":"lambda+d*R/(2*n)=-2*Nw0/(z*n)",
 "fourthMeanError":"J-beta*b-omega=ED/R",
 "physicalDSource":"Fcal=2*d*f-y*(y-1)=-2048*n^5*PD/(9*R*c^3)",
 "dError":"d-d0=Fcal/(2*f)",
 "nError":"n-n0=-Fcal/(2*f)",
 "RError":"R-R0=-Fcal/f",
 "cError":"c-c0=Fcal/f",
 "firstMeanError":"b-b0=M0/B0 after the d recovery",
 "ordinaryRules":[
    "a^n-b^n=(a-b)*sum(a^(n-1-j)*b^j,j=0..n-1)",
    "a/b-a0/b0=(b0*(a-a0)-a0*(b-b0))/(b*b0)",
    "clear only the original paid denominators before lifting"],
 "sameThreePointAlgebraAndAllConjugates":True,
 "noExtraDerivativeSource":True,
 "referenceModelBlob":"024dea47a3198e8a49a2650222a5ab85dfa1efa1",
}
emit("C52_EXACT_REGISTERED_PARAMETERS_MATCHED",
     registeredRun=46353937249,registeredJob=141633529229,
     necessaryCover=C52_PROFILE,actualOriginalClearing=DX_PROFILE,
     actualPaidRemovedPureX=profile(REMOVED_X),
     fullTwelveOriginalIdentityRetained=True,
     parameterDefinitionOnly=True,noSeparateOldRunPerformed=True,
     noConstantFieldsPreviouslyExecuted=True,statistics=dict(STAT))

# Positive least common multiple of ALL actual original strip units.
# It is a literal divisor of products of already-paid support, never a norm.
OLD_LCM=ONE
OLD_LCM_DAG=[]
for i,unit in enumerate(STRIP_UNITS):
    common=OLD_LCM.gcd(unit)
    nxt=exact(OLD_LCM,common)*unit
    assert common*nxt==OLD_LCM*unit
    OLD_LCM_DAG.append((i,OLD_LCM,unit,common,nxt))
    OLD_LCM=nxt
assert all(exact(OLD_LCM,u)*u==OLD_LCM for u in STRIP_UNITS)
FULL_PAID_DAG=[]
def full_paid_poly(value):
    value=poly(value);assert value
    left=value;steps=[]
    while int(left.total_degree())>0:
        tick();common=left.gcd(SUPPORT)
        if int(common.total_degree())<=0:break
        nxt=exact(left,common)
        steps.append((left,common,nxt));left=nxt
    assert int(left.total_degree())==0,("unpaid literal original target",profile(left))
    FULL_PAID_DAG.append((value,steps,left))
full_paid_poly(OLD_LCM)

tick()
factor_content,factor_data=C52.factor()
FAC_SCALAR=fmpq(factor_content)
FACTORS=[]
for fac,exponent in factor_data:
    tick();exponent=int(exponent)
    assert exponent>0 and int(fac.degree())>0
    lead=fac[int(fac.degree())]
    monic=fac*(fmpq(1)/lead)
    FAC_SCALAR*=lead**exponent
    FACTORS.append((monic,exponent))
FACTORS.sort(key=lambda pair:
             (int(pair[0].degree()),
              tuple(str(pair[0][j]) for j in range(int(pair[0].degree())+1))))
factor_product=fmpq_poly([FAC_SCALAR])
for phi,exponent in FACTORS:
    tick();factor_product*=phi**exponent;STAT["qqFactorProducts"]+=1
assert factor_product==C52
assert sum(int(phi.degree())*exponent for phi,exponent in FACTORS)==52
assert FACTORS
FACTOR_PROFILES=[
 dict(index=i,multiplicity=e,polynomial=uprofile(p))
 for i,(p,e) in enumerate(FACTORS)]
emit("COMPLETE_QQ_C52_FACTORIZATION_RETURNED",cover=C52_PROFILE,
     rationalUnit=uprofile(fmpq_poly([FAC_SCALAR])),
     factors=FACTOR_PROFILES,completeProductReturned=True,
     everyOriginalFactorMultiplicityRetained=True,
     fieldOrder="degree then full monic QQ coefficient-string tuple",
     noEmbeddingOrYRootSelected=True,statistics=dict(STAT))

# Whole K=QQ[x]/(phi), never an approximate root or a selected conjugate.
# A field inversion is only of a nonzero element of this constant field.
# Its complete lift is later removed by the ordinary +phi difference.
PHI=None
KINV_CACHE={}

def kmod(p):
    tick()
    quotient,remainder=divmod(p,PHI)
    assert quotient*PHI+remainder==p
    STAT["constantFieldReductions"]+=1
    return remainder

def uxgcd_exact(a,b):
    tick()
    r0,r1=a,b
    s0,s1=UO,UZ
    t0,t1=UZ,UO
    while r1:
        tick()
        quotient,remainder=divmod(r0,r1)
        assert quotient*r1+remainder==r0
        r0,r1=r1,remainder
        s0,s1=s1,s0-quotient*s1
        t0,t1=t1,t0-quotient*t1
    if r0:
        invlead=fmpq(1)/r0[int(r0.degree())]
        r0,s0,t0=r0*invlead,s0*invlead,t0*invlead
    assert s0*a+t0*b==r0
    return r0,s0,t0

class KQ:
    __slots__=("p",)
    def __init__(self,value=0,reduced=False):
        if isinstance(value,KQ):
            self.p=value.p
            return
        if not hasattr(value,"degree"):
            value=fmpq_poly([fmpq(value)])
        self.p=value if reduced else kmod(value)
    def __bool__(self):return bool(self.p)
    def __neg__(self):return KQ(-self.p,True)
    def __add__(self,other):
        other=KQ(other)
        return KQ(self.p+other.p,True)
    __radd__=__add__
    def __sub__(self,other):return self+(-KQ(other))
    def __rsub__(self,other):return KQ(other)+(-self)
    def __mul__(self,other):
        other=KQ(other)
        if not self or not other:return KQ(0,True)
        return KQ(kmod(self.p*other.p),True)
    __rmul__=__mul__
    def inverse(self):
        assert self
        key=tuple(str(self.p[j]) for j in range(int(self.p.degree())+1))
        if key in KINV_CACHE:return KQ(KINV_CACHE[key],True)
        gcd,left,right=uxgcd_exact(self.p,PHI)
        assert gcd==UO
        inverse=kmod(left)
        assert kmod(self.p*inverse)==UO
        KINV_CACHE[key]=inverse
        STAT["constantFieldInverseReturns"]+=1
        return KQ(inverse,True)
    def __truediv__(self,other):return self*KQ(other).inverse()
    def __eq__(self,other):
        other=KQ(other)
        return self.p==other.p

def kt(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a
def ka(a,b):
    return kt([(a[j] if j<len(a) else KQ())+
               (b[j] if j<len(b) else KQ())
               for j in range(max(len(a),len(b)))])
def kn(a):return [-c for c in a]
def ks(a,b):return ka(a,kn(b))
def kc(a,c):
    c=KQ(c)
    return kt([x*c for x in a])
def km(a,b):
    tick()
    if not a or not b:return []
    out=[KQ() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if not x:continue
        for j,y in enumerate(b):
            if y:out[i+j]=out[i+j]+x*y
    return kt(out)
def ksum(values):
    out=[]
    for value in values:out=ka(out,value)
    return out
def keq(a,b):
    a,b=kt(a),kt(b)
    return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def kpower(a,n):
    assert isinstance(n,int) and n>=0
    out=[KQ(1)]
    while n:
        if n&1:out=km(out,a)
        n//=2
        if n:a=km(a,a)
    return out
def kd(a,b):
    tick()
    a,b=kt(a),kt(b)
    assert b
    original=list(a)
    quotient=[KQ() for _ in range(max(0,len(a)-len(b)+1))]
    invlead=b[-1].inverse()
    while a and len(a)>=len(b):
        tick()
        shift=len(a)-len(b)
        lead=a[-1]*invlead
        quotient[shift]=quotient[shift]+lead
        for j,c in enumerate(b):a[shift+j]=a[shift+j]-lead*c
        a=kt(a)
    quotient=kt(quotient)
    assert keq(ka(km(quotient,b),a),original)
    STAT["fieldPolynomialDivisions"]+=1
    return quotient,a
def kexact(a,b):
    quotient,remainder=kd(a,b)
    assert not remainder
    return quotient
def kxgcd(a,b):
    tick()
    a,b=kt(a),kt(b)
    one=[KQ(1)]
    if len(a)==1:
        left=[a[0].inverse()]
        assert keq(km(left,a),one)
        STAT["fieldSourceBezoutReturns"]+=1
        return one,left,[]
    r0,r1=list(a),list(b)
    s0,s1=one,[]
    t0,t1=[],one
    while r1:
        quotient,remainder=kd(r0,r1)
        r0,r1=r1,remainder
        s0,s1=s1,ks(s0,km(quotient,s1))
        t0,t1=t1,ks(t0,km(quotient,t1))
    if r0:
        unit=r0[-1].inverse()
        r0,s0,t0=kc(r0,unit),kc(s0,unit),kc(t0,unit)
    assert keq(ka(km(s0,a),km(t0,b)),r0)
    STAT["fieldSourceBezoutReturns"]+=1
    return r0,s0,t0
def field_image(p):
    data=p.to_dict()
    top=max((int(e[1]) for e in data),default=-1)
    out=[]
    for j in range(top+1):
        coeff=CTX.from_dict({
            (int(e[0]),0):v for e,v in data.items() if int(e[1])==j})
        out.append(KQ(to_univariate(coeff)))
    return kt(out)
def klift(a):
    out=ZERO
    for j,c in enumerate(a):
        if c:out+=from_univariate(c.p)*yp**j
    assert keq(field_image(out),a)
    return out
def kprofile(a):
    a=kt(a)
    rows=[[j,[[i,str(c.p[i])] for i in range(int(c.p.degree())+1) if c.p[i]]]
          for j,c in enumerate(a) if c]
    raw=json.dumps(rows,separators=(",",":")).encode()
    return dict(yDegree=len(a)-1,nonzeroCoefficients=len(rows),
                coefficientFieldDegree=int(PHI.degree()),
                canonicalBytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


FIELD_CERTIFICATES=[]
RETAINED_FIELDS=[]
ABSENT_FIELDS=[]
CLOSED_FIELDS=[]
FIELD_PREFIX_PROFILES=[]

def ordinary_field_return(index,phi,exponent,field_inputs,field_tags,
                          literal_target,kind,selected_labels,power):
    tick()
    phi_m=from_univariate(phi)
    target_field=field_image(literal_target)
    assert keq(ksum(km(field_tags[j],field_inputs[j]) for j in range(NS)),
               target_field)
    lifts=[klift(tag) for tag in field_tags]
    primitive_sum=sum((lifts[j]*PRIMITIVE[j] for j in range(NS)),ZERO)
    phi_coefficient=exact(literal_target-primitive_sum,phi_m)
    assert primitive_sum+phi_coefficient*phi_m==literal_target

    # Restore every actual paid source factor by positive multiplication.
    numerator_tags=[
        lifts[j]*exact(OLD_LCM,STRIP_UNITS[j]) for j in range(NS)]
    literal_ordinary_target=OLD_LCM*literal_target
    phi_tag=OLD_LCM*phi_coefficient
    assert sum((numerator_tags[j]*NUM[j] for j in range(NS)),ZERO)+\
        phi_tag*phi_m==literal_ordinary_target
    STAT["fieldOrdinaryNumeratorReturns"]+=1

    actual_tags=[numerator_tags[j]*DEN[j] for j in range(NS)]
    assert sumr(Rat(actual_tags[j])*RAW[j] for j in range(NS))+\
        Rat(phi_tag*phi_m)==Rat(literal_ordinary_target)
    STAT["fieldActualDenominatorReturns"]+=1

    # literal_target is the ACTUAL old polynomial, not a field lift of it.
    full_paid_poly(literal_target)
    full_paid_poly(literal_ordinary_target)
    STAT["fieldLiteralUnitReturns"]+=1
    record=dict(
        index=index,phi=phi,multiplicity=exponent,
        target=literal_ordinary_target,phiMultiplier=phi_tag,
        numeratorMultipliers=numerator_tags,actualMultipliers=actual_tags,
        primitiveMultipliers=lifts,actualSourceDenominators=DEN,
        actualPaidSourceStripLCM=OLD_LCM,
        selectedOldLabels=list(selected_labels),supportPower=power,kind=kind,
        originalRestorationDAG=RESTORATION_DAG)
    FIELD_CERTIFICATES.append(record)
    if kind=="IDENTICALLY_ZERO_LITERAL_OLD_UNIT":ABSENT_FIELDS.append(index)
    else:CLOSED_FIELDS.append(index)
    emit("WHOLE_QQ_FIELD_ORDINARY_TWELVE_PLUS_PHI_RETURNED",
         fieldIndex=index,factorMultiplicity=exponent,
         constantField=uprofile(phi),targetKind=kind,
         selectedLiteralOldUnitLabels=selected_labels,supportPower=power,
         literalOrdinaryTarget=profile(literal_ordinary_target),
         nonzeroActualOriginalMultiplierIndices=[
           j for j,p in enumerate(actual_tags) if p],
         numeratorMultipliers=[profile(p) for p in numerator_tags],
         actualTwelveMultipliers=[profile(p) for p in actual_tags],
         phiMultiplier=profile(phi_tag),
         allTwelveNumeratorsOrdinarilyReturned=True,
         allTwelveActualDenominatorsOrdinarilyReturned=True,
         completeRestorationErrorsRetained=True,
         allConjugatesAndAllYRootsRetained=True,
         originalFactorMultiplicityRetained=True,
         arbitraryResidueLiftNotClaimedAsGlobalUnit=True,
         noUnknownNormOrYDependentInverse=True,
         statistics=dict(STAT))

for index,(phi,exponent) in enumerate(FACTORS):
    tick()
    PHI=phi
    KINV_CACHE.clear()
    # All twelve unchanged original sources precede exclusion or field gcd.
    field_raw=[field_image(p) for p in NUM]
    field_inputs=[field_image(p) for p in PRIMITIVE]
    field_den=[field_image(p) for p in DEN]
    field_strip=[field_image(p) for p in STRIP_UNITS]
    for j in range(NS):
        assert keq(field_raw[j],km(field_strip[j],field_inputs[j]))
    field_atoms=[field_image(p) for label,p in FIELD_OLD_ATOMS]
    emit("WHOLE_QQ_FIELD_ALL_TWELVE_ORIGINALS_FORMED",
         fieldIndex=index,factorMultiplicity=exponent,
         constantField=uprofile(phi),
         actualTwelveNumerators=[kprofile(p) for p in field_raw],
         actualTwelveDenominators=[kprofile(p) for p in field_den],
         allTwelveStrippedInputs=[kprofile(p) for p in field_inputs],
         allTwelveActualStripIdentitiesReturned=True,
         completeFieldNoRootSelection=True,
         everyYLeadingDropRetained=True,statistics=dict(STAT))

    forbidden=[j for j,p in enumerate(field_atoms) if not p]
    if forbidden:
        j=forbidden[0]
        label,literal_atom=FIELD_OLD_ATOMS[j]
        assert not field_image(literal_atom)
        ordinary_field_return(index,phi,exponent,field_inputs,
                              [[] for _ in range(NS)],literal_atom,
                              "IDENTICALLY_ZERO_LITERAL_OLD_UNIT",[label],1)
        continue
    # A zero DEN or paid strip would force a scanned old atom to be zero
    # in the whole integral polynomial ring K_phi[y].
    assert all(field_den)
    assert all(field_strip)

    fg=[]
    ftags=[[] for _ in range(NS)]
    prefix=[]
    for j in ORDER:
        tick()
        p=field_inputs[j]
        fg,left,right=kxgcd(fg,p)
        ftags=[km(left,tag) for tag in ftags]
        ftags[j]=ka(ftags[j],right)
        assert keq(ksum(km(ftags[k],field_inputs[k]) for k in range(NS)),fg)
        prefix.append(dict(sourceIndex=j,sourceLabel=RAW_NAMES[j],gcd=kprofile(fg)))
        emit("WHOLE_QQ_FIELD_FIXED_TWELVE_SOURCE_PREFIX_RETURNED",
             fieldIndex=index,factorMultiplicity=exponent,
             sourceIndex=j,sourceLabel=RAW_NAMES[j],
             actualInput=kprofile(p),gcd=kprofile(fg),
             completeFieldBezoutReturned=True,
             allTwelveOriginalSourcesAlreadyFormed=True,
             statistics=dict(STAT))
    FIELD_PREFIX_PROFILES.append(dict(index=index,prefixes=prefix))

    if not fg:
        assert all(not p for p in field_inputs)
        RETAINED_FIELDS.append(dict(
            index=index,phi=phi,multiplicity=exponent,
            reason="ALL_TWELVE_ZERO_NO_ZERO_OLD_UNIT"))
        emit("WHOLE_QQ_FIELD_RETAINED",fieldIndex=index,
             factorMultiplicity=exponent,
             reason="all twelve sources zero; entire y-line retained",
             allConjugatesAndAllYRootsAndMultiplicitiesRetained=True,
             noAdditionalModuleOrSourceStarted=True,statistics=dict(STAT))
        continue

    if len(fg)==1:
        assert keq(fg,[KQ(1)])
        ordinary_field_return(index,phi,exponent,field_inputs,ftags,
                              ONE,"UNIT_GCD",[],0)
        continue

    # Single predetermined old-support test, after ALL twelve sources.
    # It never inverts a y-polynomial or its norm.
    unpaid=list(fg)
    selected=[]
    support_steps=[]
    for j,atom in enumerate(field_atoms):
        while len(unpaid)>1:
            tick()
            common,uleft,uright=kxgcd(unpaid,atom)
            if len(common)<=1:break
            previous=unpaid
            unpaid=kexact(unpaid,common)
            assert keq(km(unpaid,common),previous)
            if j not in selected:selected.append(j)
            support_steps.append((j,len(previous)-1,len(common)-1,len(unpaid)-1))
            STAT["fieldPaidSupportDivisions"]+=1
    if len(unpaid)>1:
        RETAINED_FIELDS.append(dict(
            index=index,phi=phi,multiplicity=exponent,
            reason="UNPAID_Y_FACTOR_RETAINED",
            completeGcd=kprofile(fg),unpaidGcd=kprofile(unpaid)))
        emit("WHOLE_QQ_FIELD_RETAINED",fieldIndex=index,
             factorMultiplicity=exponent,
             reason="complete twelve-source gcd has an unpaid y-factor",
             completeTwelveSourceGcd=kprofile(fg),
             entireUnpaidYFactor=kprofile(unpaid),
             everyOriginalMultiplicityRetained=True,
             allConjugatesRetained=True,supportTestSteps=len(support_steps),
             noAdditionalModuleOrSourceStarted=True,statistics=dict(STAT))
        continue

    assert selected
    power=len(fg)-1
    support_literal=ONE
    support_field=[KQ(1)]
    selected_labels=[]
    for j in selected:
        label,atom=FIELD_OLD_ATOMS[j]
        support_literal*=atom
        support_field=km(support_field,field_atoms[j])
        selected_labels.append(label)
    full_paid_poly(support_literal)
    literal_target=support_literal**power
    field_target=kpower(support_field,power)
    assert keq(field_image(literal_target),field_target)
    quotient=kexact(field_target,fg)
    target_tags=[km(quotient,tag) for tag in ftags]
    assert keq(ksum(km(target_tags[j],field_inputs[j]) for j in range(NS)),
               field_target)
    ordinary_field_return(index,phi,exponent,field_inputs,target_tags,
                          literal_target,"LITERAL_OLD_SUPPORT_TO_GCD_DEGREE",
                          selected_labels,power)

# Ordinary global thickness transport from the REGISTERED C52 identity.
# Ugen * REMOVED_X * C52 = sum_j originalGenericTag_j * NUM_j.
# Every successful field gives literal L_i = sum_j A_ij NUM_j+B_i*phi_i.
# Complete power differences produce
# P-Q*Fclosed=sum_j T_j*NUM_j, with all original exponents.
# Since C52=c*Fclosed*Cret, the ordinary global target is
# Ugen*REMOVED_X*Cret*P, with coefficient
# Ugen*REMOVED_X*Cret*T_j+(Q/c)*originalGenericTag_j.
# All factors in Ugen, REMOVED_X and P are actual paid original units.
retained_indices={r["index"] for r in RETAINED_FIELDS}
C_RETAINED=UO
F_CLOSED=UO
for index,(phi,exponent) in enumerate(FACTORS):
    if index in retained_indices:C_RETAINED*=phi**exponent
    else:F_CLOSED*=phi**exponent
assert F_CLOSED*C_RETAINED*FAC_SCALAR==C52
assert {r["index"] for r in FIELD_CERTIFICATES}==\
       set(range(len(FACTORS)))-retained_indices

def dpower(node,exponent):
    assert isinstance(exponent,int) and exponent>=0
    if exponent==0:return 1
    if not node:return 0
    if exponent==1:return node
    DAG.append({"op":"pow","args":(node,),"exponent":exponent})
    return len(DAG)-1

GLOBAL_DIFF_TAGS=[0]*NS
GLOBAL_LPROD=1
GLOBAL_BPHIPROD=1
GLOBAL_BPROD=1
GLOBAL_POWER_DAG=[]
for record in FIELD_CERTIFICATES:
    exponent=record["multiplicity"]
    ell_ref=dleaf(record["target"])
    b_ref=dleaf(record["phiMultiplier"])
    phi_ref=dleaf(from_univariate(record["phi"]))
    bphi_ref=dmul(b_ref,phi_ref)
    power_difference=dadd([
        dmul(dpower(ell_ref,exponent-1-j),dpower(bphi_ref,j))
        for j in range(exponent)])
    delta_tags=[dmul(dleaf(tag),power_difference)
                for tag in record["numeratorMultipliers"]]
    ell_power=dpower(ell_ref,exponent)
    bphi_power=dpower(bphi_ref,exponent)
    old_bphi=GLOBAL_BPHIPROD
    GLOBAL_DIFF_TAGS=[
        dadd([dmul(GLOBAL_DIFF_TAGS[j],ell_power),
              dmul(delta_tags[j],old_bphi)]) for j in range(NS)]
    GLOBAL_LPROD=dmul(GLOBAL_LPROD,ell_power)
    GLOBAL_BPHIPROD=dmul(old_bphi,bphi_power)
    GLOBAL_BPROD=dmul(GLOBAL_BPROD,dpower(b_ref,exponent))
    GLOBAL_POWER_DAG.append(dict(
        factorIndex=record["index"],originalExponent=exponent,
        literalOldUnit=ell_ref,phi=phi_ref,phiMultiplier=b_ref,
        completePowerDifferenceNode=power_difference,
        completeTwelveDifferenceMultipliers=list(GLOBAL_DIFF_TAGS)))
    STAT["globalPowerDAGSteps"]+=exponent

retained_m=from_univariate(C_RETAINED)
generic_rem_ret=dmul(PAID_PRODUCT_NODE,dleaf(REMOVED_X*retained_m))
old_coefficient=dmul(GLOBAL_BPROD,dleaf(ONE*fmpq(1)/FAC_SCALAR))
GLOBAL_NUM_TAGS=[
    dadd([dmul(generic_rem_ret,GLOBAL_DIFF_TAGS[j]),
          dmul(old_coefficient,ORDINARY_NUM_TAGS[j])]) for j in range(NS)]
GLOBAL_RAW_TAGS=[dmul(GLOBAL_NUM_TAGS[j],dleaf(DEN[j])) for j in range(NS)]
GLOBAL_LITERAL_TARGET=dmul(generic_rem_ret,GLOBAL_LPROD)
GLOBAL_UNIT_FACTOR=dmul(dmul(PAID_PRODUCT_NODE,dleaf(REMOVED_X)),GLOBAL_LPROD)
GLOBAL_ORDINARY_DAG=dict(
    originalRawLabels=RAW_NAMES,
    completeTwelveNumeratorMultipliers=GLOBAL_NUM_TAGS,
    completeTwelveActualDenominatorMultipliers=GLOBAL_RAW_TAGS,
    literalTarget=GLOBAL_LITERAL_TARGET,literalOldUnitFactor=GLOBAL_UNIT_FACTOR,
    retainedPureXCover=retained_m,
    registeredC52OriginalReturn=RULES,
    genericOriginalNumeratorMultipliers=ORDINARY_NUM_TAGS,
    genericOriginalRawMultipliers=ORDINARY_RAW_TAGS,
    genericOldUnitProduct=PAID_PRODUCT_NODE,
    actualRemovedPaidX=REMOVED_X,
    completeQQFactorProduct=(FAC_SCALAR,FACTORS),
    completeOrdinaryFieldReturns=FIELD_CERTIFICATES,
    originalMultiplicityPowerDAG=GLOBAL_POWER_DAG,
    completeOldStripLCMDAG=OLD_LCM_DAG,
    exactOriginalRestorationDAG=RESTORATION_DAG,
    actualDenominatorProfiles=[profile(p) for p in DEN],
    oldSupportPaymentDAG=FULL_PAID_DAG)

all_closed=not RETAINED_FIELDS
emit("FINAL",
     status="ENTIRE_ORIGINAL_H_ZERO_K4_FACE_EXCLUDED"
            if all_closed else "COMPLETE_RETAINED_QQ_FIELD_COVER",
     registeredC52=C52_PROFILE,
     originalFactorMultiplicities=[p["multiplicity"] for p in FACTOR_PROFILES],
     absentWholeFields=ABSENT_FIELDS,closedWholeFields=CLOSED_FIELDS,
     retainedWholeFields=[
         dict(index=r["index"],multiplicity=r["multiplicity"],
              factor=uprofile(r["phi"]),reason=r["reason"])
         for r in RETAINED_FIELDS],
     necessaryRetainedPureXCover=uprofile(C_RETAINED),
     everyFactorProcessedInFixedOrder=True,
     everySuccessfulFieldOrdinaryTwelvePlusPhiReturned=True,
     allActualTwelveDenominatorsReturned=True,
     completeOriginalRestorationAndGlobalPowerDAGConstructed=True,
     originalFactorThicknessRetained=True,
     expandedGlobalPolynomialMultipliersClaimed=False,
     globalReturnProof="checked local identities and full power-difference/product DAG",
     literalGlobalOldUnitTargetWhenAllFieldsClose=True,
     wholeHZeroFaceClosed=all_closed,broaderUzeroNotClaimed=True,
     ordinaryISPCompleted=False,noOldFrozenTailResumed=True,noPilot=True,
     completeOrdinaryDAGNodes=len(DAG),statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
