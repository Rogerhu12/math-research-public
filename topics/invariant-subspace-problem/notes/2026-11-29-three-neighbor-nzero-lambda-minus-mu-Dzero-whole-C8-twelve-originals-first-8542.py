#!/usr/bin/env python3
"""FIRST: lambda=-mu, entire D=0 head, full C8 and twelve original sources.
Only the paid D=0 linear recovery k=4q/d1 and the old Lx recovery are used.
All twelve true four-point mean/node functions are formed before factorization.
Complete QQ factorization of C8, all whole constant fields and original
multiplicities; no embedding selection. All base twelve-source polynomial
and actual-denominator returns are expanded and checked. Thickening and
global product gluing are exact finite ordinary DAGs, without expanding
their large composed multipliers. No earlier target is repeated.
First mathematical invocation only; 120 s / 1 GiB / external 135 s.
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
     dependency="python-flint", mathematicalInvocation=1,
     target="entire lambda=-mu D=0 C8 all constant fields and twelve originals",
     importedMathematicalInputs=False)

import flint
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactBivariateProducts": 0,
    "paidDenominatorReturns": 0,
    "physicalDefinitionReturns": 0,
    "actualAlgebraInverseReturns": 0,
    "exactBPolynomialProducts": 0,
    "taggedEuclideanDivisions": 0,
    "taggedPairReturns": 0,
    "supportDivisions": 0,
    "ordinaryOriginalReturns": 0,
}
CTX = fmpq_mpoly_ctx.get(("b", "rho"), "lex")
bp, rhop = CTX.gens()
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


bb, rh = Rat(bp), Rat(rhop)
QP=18*bp**2+27*bp+7
D1P=72*bp**3+132*bp**2+66*bp+13
qpar,d1par=Rat(QP),Rat(D1P)
kk=4*qpar/d1par
eqr((12*bb**2-1)*qpar-(3*bb-1)*d1par,6)
eqr(d1par*((12*bb**2-1)*kk-4*(3*bb-1)),24)
sig=(4*bb+2-kk*(2*bb**2+bb+1)-6*rh)/(4*bb)
ww=kk**2*rh
mu=bb*kk
alpha=kk*rh*sig
hh=bb-Rat(1)/2
jj=bb+Rat(1)/2
pp=mu-ww/kk
qq=alpha+pp
FF=mu/2
gg=2-(bb+1)*kk/2
dd0=4/kk-1-2*bb
qstar=2*bb*sig+1
SOURCE_SUPPORT=bp*QP*D1P*rhop*(2*bp-1)*(2*bp+1)*qstar.n
DENOM_SUPPORT=bp*QP*D1P*rhop
PAID_CACHE=set()

def paid_den(d):
    d=poly(d)
    key=str(d)
    if key in PAID_CACHE:
        return
    left=d
    while int(left.total_degree())>0:
        common=left.gcd(DENOM_SUPPORT)
        if int(common.total_degree())<=0:
            break
        left=exact(left,common)
    assert left and int(left.total_degree())==0
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"]+=1

def paid(x):
    x=Rat(x)
    paid_den(x.d)
    return x

for value in [bb,kk,rh,sig,ww,mu,alpha,hh,jj,pp,qq,FF,gg,dd0,qstar]:
    paid(value)

class K:
    def __init__(self,a0=0,a1=0,a2=0):
        self.c=a0.c if isinstance(a0,K) else (Rat(a0),Rat(a1),Rat(a2))

    def __bool__(self):
        return any(bool(c) for c in self.c)

    def __neg__(self):
        return K(*[-c for c in self.c])

    def __add__(self,other):
        other=K(other)
        return K(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__=__add__

    def __sub__(self,other):
        return self+(-K(other))

    def __rsub__(self,other):
        return K(other)+(-self)

    def __mul__(self,other):
        other=K(other)
        a0,a1,a2=self.c
        b0,b1,b2=other.c
        return K(a0*b0+ww*(a1*b2+a2*b1)+ww*(kk-2)*a2*b2,
                 a0*b1+a1*b0+2*a1*b1+ww*a2*b2,
                 a0*b2+a2*b0+a1*b1+kk*(a1*b2+a2*b1)+kk*(kk-2)*a2*b2)

    __rmul__=__mul__

    def __truediv__(self,other):
        other=Rat(other)
        return K(*[c/other for c in self.c])

    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        out,base=K(1),self
        while n:
            if n&1:
                out=out*base
            n//=2
            if n:
                base=base*base
        return out

    def __eq__(self,other):
        other=K(other)
        return all(a==b for a,b in zip(self.c,other.c))

def sumk(values):
    return sum(values,K())

def scalar(x):
    x=K(x)
    assert not x.c[1] and not x.c[2]
    return x.c[0]

def kprofile(x):
    return [rprofile(c) for c in K(x).c]

BASIS=[K(1),K(0,1),K(0,0,1)]
xx,ee=BASIS[1:]
assert xx*xx == xx*2+ee
assert xx*ee == K(ww)+ee*kk
assert ee*ee == (xx+kk-2)*ww+ee*(kk*(kk-2))

H=[[Rat(0),Rat(1),Rat(0)],
   [Rat(1),Rat(2),Rat(0)],
   [Rat(0),Rat(0),ww]]
HI=[[-Rat(2),Rat(1),Rat(0)],
    [Rat(1),Rat(0),Rat(0)],
    [Rat(0),Rat(0),1/ww]]
AM=[
    [pp,-(1+2*bb)*ww+2*ww/kk+2*mu,ww*gg],
    [-mu,-ww/kk-mu,ww*hh],
    [hh,1+2*bb-(bb+1)*kk/2,2*ww/kk],
]
KM=[[sumr(AM[i][l]*HI[l][j] for l in range(3))
     for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        eqr(sumr(H[i][l]*HI[l][j] for l in range(3)),int(i==j))
        eqr(KM[i][j],KM[j][i])
DM=[list(AM[i])+[z] for i,z in enumerate([alpha,mu,Rat(1)])]
DM.append([mu,alpha+2*mu,ww,Rat(0)])
for row in DM:
    for value in row:
        paid(value)

def full(v):
    assert len(v)==4
    return [K(x) for x in v]

def fadd(v,w):
    return [v[i]+w[i] for i in range(4)]

def fscale(v,c):
    return [x*c for x in v]

def fmul(v,w):
    a0,a1,a2,aD=v
    b0,b1,b2,bD=w
    return [a0*b0+(a1*b2+a2*b1)*ww+(a2*b2)*(ww*(kk-2)),
            a0*b1+a1*b0+2*a1*b1+(a2*b2)*ww,
            a0*b2+a2*b0+a1*b1+(a1*b2+a2*b1)*kk+(a2*b2)*(kk*(kk-2)),
            aD*bD]

def dact(v):
    return [sumk(v[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ftau(v):
    return v[1]+v[3]

FONE=full([1,0,0,1])
dvec=dact(FONE)
assert dvec==full([qq,0,jj,mu])
assert scalar(ftau(dvec))/2==FF

def node_N(v):
    v2=fmul(v,v)
    dm=fadd(dvec,fscale(FONE,-FF))
    tx=ftau(v)
    return (ftau(fmul(dm,v2))/2-tx*ftau(fmul(dvec,v))
            +(tx*tx)*FF+ftau(fmul(v,dact(v)))/4)

def node_P(v):
    v2=fmul(v,v)
    tx=ftau(v)
    return ftau(fmul(v2,v))/2-tx*ftau(v2)*Rat(3)/2+tx**3

ROW=[sumk(BASIS[i]*KM[i][j] for i in range(3)) for j in range(3)]
ROW.append(K(alpha,mu,1))
assert ROW==[K(ww*dd0,pp,gg),K(pp,-mu,hh),K(gg,hh,2/kk),K(alpha,mu,1)]
assert sumk(ROW[j]*BASIS[j] for j in range(3))==K()
DROW=full([alpha,mu,1,0])
NU,PU=node_N(ROW),node_P(ROW)
ND,PD=scalar(node_N(DROW)),scalar(node_P(DROW))
N_ZERO=scalar(node_N(full([0,1,0,0])))
etr=ftau(fmul(ROW,ROW))
eD=scalar(ftau(fmul(DROW,DROW)))
Efull=fadd(fadd(full(list(etr.c)+[eD]),fscale(dact(dvec),-2)),
           fadd(fscale(fmul(dvec,dvec),-2),fscale(dvec,4*FF)))
Eraw=[scalar(c) for c in Efull]

LX=6*rh+4*bb*sig+kk*(2*bb**2+bb+1)-4*bb-2
LE=(bb+1)*kk**2/2-(bb+2)*kk+2+rh*(
    kk*(-3*bb**2+2*bb+Rat(13)/4)+(1-6*bb)*sig+6*bb-7)
L0=(bb+1)*(bb+3)*kk**2/4-(6*bb**2+5*bb+7)*kk/2+4+6*bb-6*bb*sig+rh*(
    -sig**2+6*sig+(5+6*bb)*kk-18)
LD=3*rh*sig*(bb*sig+1)+kk*(3*bb**2+3*bb+1)-3*bb-2
eqr(LX,0)
eqr(Eraw[1],kk**2*rh*LX)
eqr(Eraw[2],kk*LE)
eqr(Eraw[0],kk**2*rh*L0)
eqr(Eraw[3],0)
eqr(N_ZERO,0)
eqr(2*PD,kk**3*rh*LD)
eqr(4*ND,2*PD)
NODE_FIVE=[NU.c[0],NU.c[1]-2*NU.c[2],
           PU.c[0]-ww*NU.c[2],PU.c[1]-4*NU.c[2],
           PU.c[2]-(kk+2)*NU.c[2]]
RAW_NAMES=["mean_constant","mean_x","mean_e","mean_D","N_D","P_D","N_x_zero",
           "H_constant","H_x_minus_two_H_e",
           "C_constant_minus_w_H_e","C_x_minus_four_H_e","C_e_minus_kplus2_H_e"]
RAW=Eraw+[ND,PD,N_ZERO]+NODE_FIVE
assert len(RAW)==len(RAW_NAMES)==12
for value in RAW:
    paid(value)
emit("ALL_TWELVE_TRUE_ORIGINALS_READY",
     flintVersion=getattr(flint,"__version__","unknown"),
     sources=[{"name":name,**rprofile(value)} for name,value in zip(RAW_NAMES,RAW)],
     originalN=kprofile(NU),originalP=kprofile(PU),
     actualSameMCube=rprofile(-NU.c[2]),
     fullFourthPoint=True, sameOriginalMTransport=True,
     statistics=dict(STAT))


# Complete D=0 necessary input, returned to all actual twelve numerators.
A2=-3*(bb+1)*(6*bb**3+17*bb**2+9*bb+2)
A1=4*(36*bb**2+30*bb+7)
A0=-32*(3*bb+1)
AA=A2*kk**2+A1*kk+A0
DD=d1par*kk-4*qpar
CC=AA-3*DD*rh
COVER=-3*(bp+1)*(6*bp**3+17*bp**2+9*bp+2)*QP**2 \
      +(36*bp**2+30*bp+7)*QP*D1P-2*(3*bp+1)*D1P**2
assert int(COVER.total_degree())==8
assert COVER.to_dict().get((0,0))==5
eqr(DD,0)
eqr(16*Rat(COVER),d1par**2*CC)
eqr(CC,12*bb*(1-6*bb)*L0-12*(6*bb+1)*LE
        +4*(1-6*bb)*LD+18*bb*(1-6*bb)*LX)
RAW_C8_TAG=[Rat(0) for _ in RAW]
RAW_C8_TAG[0]=d1par**2*12*bb*(1-6*bb)/(16*kk**2*rh)
RAW_C8_TAG[1]=d1par**2*18*bb*(1-6*bb)/(16*kk**2*rh)
RAW_C8_TAG[2]=-d1par**2*12*(6*bb+1)/(16*kk)
RAW_C8_TAG[5]=d1par**2*8*(1-6*bb)/(16*kk**3*rh)
eqr(sumr(RAW_C8_TAG[i]*RAW[i] for i in range(12)),Rat(COVER))
NPOLYS=[v.n for v in RAW]
NUM_RAT_TAG=[RAW_C8_TAG[i]/Rat(RAW[i].d) for i in range(12)]
OLD_UNIT=ONE
for tag in NUM_RAT_TAG:
    paid(tag)
    OLD_UNIT=exact(OLD_UNIT,OLD_UNIT.gcd(tag.d))*tag.d
paid_den(OLD_UNIT)
OLD_TAGS=[tag.n*exact(OLD_UNIT,tag.d) for tag in NUM_RAT_TAG]
assert sum((OLD_TAGS[i]*NPOLYS[i] for i in range(12)),ZERO)==OLD_UNIT*COVER
OLD_ACTUAL=[OLD_TAGS[i]*RAW[i].d for i in range(12)]
assert sum((exact(OLD_ACTUAL[i]*RAW[i].n,RAW[i].d)
            for i in range(12)),ZERO)==OLD_UNIT*COVER
STAT["ordinaryOriginalReturns"]+=2
SUPPORT=SOURCE_SUPPORT
emit("DZERO_COMPLETE_C8_TWELVE_SOURCE_NECESSARY_INPUT_READY",
     completeC8=profile(COVER),originalPaidUnit=profile(OLD_UNIT),
     allTwelveNumerators=[{"name":n,**profile(p)} for n,p in zip(RAW_NAMES,NPOLYS)],
     allTwelveActualDenominators=[{"name":n,**profile(v.d)} for n,v in zip(RAW_NAMES,RAW)],
     allTwelveOrdinaryNecessaryTags=[profile(p) for p in OLD_TAGS],
     literalOldSupport=profile(SUPPORT),
     actualDZeroLinearRecovery=True,noBOrRhoFiberDeleted=True,
     statistics=dict(STAT))
STAT.update({
    "exactRPolynomialProducts":0,"factorBackProducts":0,
    "constantFieldRDivisions":0,"constantFieldInverses":0,
    "constantFieldTDivisions":0,"constantFieldPairReturns":0,
    "modulusOrdinaryReturns":0,"multiplicityDAGReturns":0,
    "productDAGReturns":0,
})
UZ, UO = fmpq_poly([]), fmpq_poly([1])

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


C8=to_univariate(COVER)
content,pairs=C8.factor(monic=True)
assert content
FACTORS=[(f,int(m)) for f,m in pairs]
FACTORS.sort(key=lambda fm:(int(fm[0].degree()),
     tuple(str(fm[0][i]) for i in range(int(fm[0].degree())+1))))
product=fmpq_poly([content])
for f,m in FACTORS:
    assert int(f.degree())>=1 and m>=1 and f[int(f.degree())]==1
    product*=f**m
assert product==C8
STAT["factorBackProducts"]+=1
emit("COMPLETE_C8_QQ_FACTORIZATION_READY",
     content=str(content),completeCover=uprofile(C8),
     factors=[{"index":i,"multiplicity":m,**uprofile(f)}
              for i,(f,m) in enumerate(FACTORS)],
     originalFactorProductReturned=True,noComplexEmbeddingSelected=True,
     statistics=dict(STAT))
MOD = None
INV_CACHE = {}

def udivrem_field(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert q*b+rem == a
    assert not rem or int(rem.degree()) < int(b.degree())
    STAT["constantFieldRDivisions"] += 1
    return q, rem

def ureduce(a):
    return udivrem_field(a, MOD)[1]

def uinverse_field(a):
    a = ureduce(a)
    assert a
    key = str(a)
    if key in INV_CACHE:
        return INV_CACHE[key]
    r0, r1 = a, MOD
    s0, s1 = UO, UZ
    t0, t1 = UZ, UO
    while r1:
        quo, rem = udivrem_field(r0, r1)
        r0, r1 = r1, rem
        s0, s1 = s1, s0-quo*s1
        t0, t1 = t1, t0-quo*t1
    assert int(r0.degree()) == 0 and r0[0]
    scale = fmpq(1)/r0[0]
    s0, t0 = s0*scale, t0*scale
    assert s0*a+t0*MOD == UO
    inv = ureduce(s0)
    assert ureduce(a*inv) == UO
    INV_CACHE[key] = inv
    STAT["constantFieldInverses"] += 1
    return inv

class KF:
    """Whole exact constant field QQ[b]/MOD, without any embedding."""
    def __init__(self, value=0):
        if isinstance(value, KF):
            self.v = value.v
            return
        if not hasattr(value, "degree"):
            value = fmpq_poly([fmpq(value)])
        self.v = ureduce(value)

    def __bool__(self):
        return bool(self.v)

    def __neg__(self):
        return KF(-self.v)

    def __add__(self, other):
        return KF(self.v+KF(other).v)

    __radd__ = __add__

    def __sub__(self, other):
        return KF(self.v-KF(other).v)

    def __rsub__(self, other):
        return KF(other)-self

    def __mul__(self, other):
        return KF(self.v*KF(other).v)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = KF(other)
        assert other
        return KF(self.v*uinverse_field(other.v))

    def __eq__(self, other):
        return self.v == KF(other).v

def ktrim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def kadd(a, b):
    return ktrim([(a[i] if i < len(a) else KF())+
                  (b[i] if i < len(b) else KF())
                  for i in range(max(len(a), len(b)))])

def ksum(values):
    out = []
    for value in values:
        out = kadd(out, value)
    return out

def ksub(a, b):
    return kadd(a, [-x for x in b])

def kscale(a, c):
    c = KF(c)
    return ktrim([x*c for x in a])

def kmul(a, b):
    tick()
    if not a or not b:
        return []
    out = [KF() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    out[i+j] = out[i+j]+x*y
    return ktrim(out)

def keq(a, b):
    a, b = ktrim(a), ktrim(b)
    return len(a) == len(b) and all(x == y for x,y in zip(a,b))

def kdivrem(a, b):
    tick()
    a, b = ktrim(a), ktrim(b)
    assert b
    original = list(a)
    quo = [KF() for _ in range(max(0,len(a)-len(b)+1))]
    while a and len(a) >= len(b):
        shift = len(a)-len(b)
        c = a[-1]/b[-1]
        quo[shift] = quo[shift]+c
        for j,x in enumerate(b):
            a[shift+j] = a[shift+j]-c*x
        a = ktrim(a)
    quo = ktrim(quo)
    assert keq(kadd(kmul(quo,b),a),original)
    STAT["constantFieldTDivisions"] += 1
    return quo,a

def kexact(a, b):
    quo,rem = kdivrem(a,b)
    assert not rem
    return quo

def kmonic(a):
    a = ktrim(a)
    return kscale(a,KF(1)/a[-1]) if a else []

def kxgcd(a, b):
    a,b = ktrim(a),ktrim(b)
    r0,r1 = list(a),list(b)
    s0,s1 = [KF(1)],[]
    t0,t1 = [],[KF(1)]
    while r1:
        quo,rem = kdivrem(r0,r1)
        r0,r1 = r1,rem
        s0,s1 = s1,ksub(s0,kmul(quo,s1))
        t0,t1 = t1,ksub(t0,kmul(quo,t1))
    if r0:
        c = KF(1)/r0[-1]
        r0,s0,t0 = kscale(r0,c),kscale(s0,c),kscale(t0,c)
    assert keq(kadd(kmul(s0,a),kmul(t0,b)),r0)
    STAT["constantFieldPairReturns"] += 1
    return r0,s0,t0

def kgcd(a,b):
    a,b = ktrim(a),ktrim(b)
    while b:
        _,rem = kdivrem(a,b)
        a,b = b,rem
    return kmonic(a)

def kfrom_mpoly(p):
    data=p.to_dict()
    degree=max((int(e[1]) for e in data),default=-1)
    out=[]
    for j in range(degree+1):
        coeff=CTX.from_dict({(int(e[0]),0):c
                             for e,c in data.items() if int(e[1])==j})
        out.append(KF(to_univariate(coeff)))
    return ktrim(out)

def kto_mpoly(a):
    return sum((from_univariate(c.v)*rhop**j
                for j,c in enumerate(a) if c), ZERO)

def kprofile(a):
    data=[[j,[[i,str(c.v[i])] for i in range(int(c.v.degree())+1) if c.v[i]]]
          for j,c in enumerate(a) if c]
    raw=json.dumps(data,separators=(",",":")).encode()
    return {"rhoDegree":len(ktrim(a))-1,
            "nonzeroCoefficients":len(data),
            "maxReducedBDegree":max((int(c.v.degree()) for c in a if c),default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}

def lifted_ordinary(tags, target, factor_mp):
    lifted=[kto_mpoly(x) for x in tags]
    total=sum((lifted[i]*NPOLYS[i] for i in range(12)),ZERO)
    cofactor=exact(target-total,factor_mp)
    assert total+cofactor*factor_mp == target
    actual=[lifted[i]*RAW[i].d for i in range(12)]
    assert sum((exact(actual[i]*RAW[i].n,RAW[i].d)
                for i in range(12)),ZERO)+cofactor*factor_mp == target
    STAT["modulusOrdinaryReturns"] += 2
    return lifted,cofactor


# All large composed coefficient expressions remain explicit polynomial DAGs.
# Leaf identities are fully expanded and verified by lifted_ordinary.
# Thickening uses T^m-(Bf)^m=(T-Bf)*sum T^(m-1-j)(Bf)^j.
# Product gluing uses (T1-B1*F1)*T2+B1*F1*(T2-B2*F2).
DAG=[]
def leaf(p):
    DAG.append(("polynomial",poly(p)));return len(DAG)-1
def addids(ids):
    ids=tuple(ids)
    if not ids:return leaf(ZERO)
    DAG.append(("add",ids));return len(DAG)-1
def mulid(a,b):
    DAG.append(("mul",int(a),int(b)));return len(DAG)-1
def powid(a,n):
    assert isinstance(n,int) and n>=0
    DAG.append(("pow",int(a),n));return len(DAG)-1
SUPPORT_ID=leaf(SUPPORT)
ACC_TAGS=[leaf(ZERO) for _ in RAW]
ACC_COFACTOR=leaf(ONE)
CLOSED_PRODUCT=ONE
OPEN_PRODUCT=ONE
ACC_EXPONENT=0
COMPONENTS=[]
DAG_IDENTITIES=[]
ORDER=list(range(12))

for field_index,(factor,multiplicity) in enumerate(FACTORS):
    tick()
    MOD=factor
    INV_CACHE={}
    factor_mp=from_univariate(factor)
    factor_power=factor_mp**multiplicity
    FN=[kfrom_mpoly(p) for p in NPOLYS]
    FD=[kfrom_mpoly(v.d) for v in RAW]
    FS=kfrom_mpoly(SUPPORT)
    emit("C8_WHOLE_CONSTANT_FIELD_ALL_TWELVE_READY",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         allTwelveNumerators=[{"name":n,**kprofile(v)} for n,v in zip(RAW_NAMES,FN)],
         allTwelveActualDenominators=[{"name":n,**kprofile(v)} for n,v in zip(RAW_NAMES,FD)],
         oldSupport=kprofile(FS),wholeField=True,selectedEmbedding=False,
         statistics=dict(STAT))
    if not FS:
        field_exp=1
        tags=[[] for _ in RAW]
        lifted,cofactor=lifted_ordinary(tags,SUPPORT,factor_mp)
        processed=[]
        final_gcd=[]
        source_status="WHOLE_FIELD_OLD_SUPPORT_ZERO"
    else:
        assert all(bool(v) for v in FD)
        gen=[]
        tags=[[] for _ in RAW]
        processed=[]
        for idx in ORDER:
            tick()
            if len(gen)==1:break
            gen,left,right=kxgcd(gen,FN[idx])
            tags=[kmul(left,v) for v in tags]
            tags[idx]=kadd(tags[idx],right)
            processed.append(idx)
            assert keq(ksum(kmul(tags[i],FN[i]) for i in range(12)),gen)
            emit("C8_WHOLE_FIELD_FIXED_TWELVE_TAGGED_STAGE",
                 fieldIndex=field_index,appendedIndex=idx,
                 appendedName=RAW_NAMES[idx],processedIndices=list(processed),
                 gcd=kprofile(gen),statistics=dict(STAT))
        final_gcd=list(gen)
        remain=list(gen)
        to_support=[KF(1)]
        field_exp=0
        supported=bool(gen)
        while supported and len(remain)>1:
            common=kgcd(remain,FS)
            if len(common)<=1:
                supported=False;break
            remain=kexact(remain,common)
            to_support=kmul(to_support,kexact(FS,common))
            field_exp+=1
        if not supported:
            necessary=kto_mpoly(gen)
            lifted,cofactor=lifted_ordinary(tags,necessary,factor_mp)
            OPEN_PRODUCT*=factor_power
            COMPONENTS.append({"index":field_index,"closed":False,
                "factor":uprofile(factor),"multiplicity":multiplicity})
            emit("C8_WHOLE_FIELD_UNPAID_SCHEME_RETAINED",
                 fieldIndex=field_index,factor=uprofile(factor),
                 originalMultiplicityRetained=multiplicity,
                 gcd=kprofile(gen),unpaidRemainder=kprofile(remain),
                 ordinaryNecessaryTarget=profile(necessary),
                 ordinaryModulusCofactor=profile(cofactor),
                 allTwelveActualDenominatorsReturned=True,
                 noExclusionClaim=True,statistics=dict(STAT))
            continue
        assert keq(remain,[KF(1)])
        target_field=[KF(1)]
        for _ in range(field_exp):target_field=kmul(target_field,FS)
        assert keq(kmul(gen,to_support),target_field)
        tags=[kmul(v,to_support) for v in tags]
        assert keq(ksum(kmul(tags[i],FN[i]) for i in range(12)),target_field)
        lifted,cofactor=lifted_ordinary(tags,SUPPORT**field_exp,factor_mp)
        source_status="ALL_TWELVE_ORDINARY_FIELD_RETURN"

    # The base identity is expanded and checked before this DAG is formed.
    target_poly=SUPPORT**field_exp
    base_target=leaf(target_poly)
    base_cofactor=leaf(cofactor)
    factor_id=leaf(factor_mp)
    bf=mulid(base_cofactor,factor_id)
    geom=addids(mulid(powid(base_target,multiplicity-1-j),powid(bf,j))
                for j in range(multiplicity))
    thick_tags=[mulid(leaf(v),geom) for v in lifted]
    thick_cofactor=powid(base_cofactor,multiplicity)
    thick_exp=field_exp*multiplicity
    thick_target=powid(SUPPORT_ID,thick_exp)
    DAG_IDENTITIES.append({"kind":"exact-difference-of-powers",
        "baseExpandedOrdinaryIdentity":True,"multiplicity":multiplicity,
        "factorPower":leaf(factor_power),"cofactor":thick_cofactor,
        "numeratorTags":list(thick_tags),"target":thick_target})
    STAT["multiplicityDAGReturns"]+=1

    old_closed=leaf(CLOSED_PRODUCT)
    next_tags=[addids((mulid(thick_target,ACC_TAGS[i]),
        mulid(mulid(ACC_COFACTOR,old_closed),thick_tags[i])))
        for i in range(12)]
    next_cofactor=mulid(ACC_COFACTOR,thick_cofactor)
    CLOSED_PRODUCT*=factor_power
    ACC_EXPONENT+=thick_exp
    ACC_TAGS,ACC_COFACTOR=next_tags,next_cofactor
    DAG_IDENTITIES.append({"kind":"exact-product-gluing",
        "closedProduct":leaf(CLOSED_PRODUCT),"target":powid(SUPPORT_ID,ACC_EXPONENT),
        "cofactor":ACC_COFACTOR,"numeratorTags":list(ACC_TAGS)})
    STAT["productDAGReturns"]+=1
    COMPONENTS.append({"index":field_index,"closed":True,
        "factor":uprofile(factor),"multiplicity":multiplicity})
    emit("C8_WHOLE_FIELD_ORIGINAL_MULTIPLICITY_DAG_CLOSED",
         fieldIndex=field_index,factor=uprofile(factor),multiplicity=multiplicity,
         sourceStatus=source_status,gcd=kprofile(final_gcd),
         processedIndices=processed,reducedSupportExponent=field_exp,
         thickSupportExponent=thick_exp,
         ordinaryModulusCofactor=profile(cofactor),
         allTwelveOrdinaryNumeratorMultipliers=[profile(v) for v in lifted],
         allTwelveActualDenominatorsReturned=True,
         actualBaseIdentityExpandedAndChecked=True,
         fullOriginalMultiplicityByExactOrdinaryDAG=True,
         cumulativeProductByExactOrdinaryDAG=True,
         dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
         expandedThickOrGlobalMultipliersComputed=False,
         statistics=dict(STAT))

assert CLOSED_PRODUCT*OPEN_PRODUCT*content==COVER
old_open=leaf(OLD_UNIT*OPEN_PRODUCT)
FINAL_TAGS=[addids((mulid(old_open,ACC_TAGS[i]),
     mulid(ACC_COFACTOR,leaf(OLD_TAGS[i]*(fmpq(1)/content)))))
     for i in range(12)]
ACTUAL_TAGS=[mulid(FINAL_TAGS[i],leaf(RAW[i].d)) for i in range(12)]
FINAL_TARGET=mulid(old_open,powid(SUPPORT_ID,ACC_EXPONENT))
DAG_IDENTITIES.append({"kind":"old-C8-ordinary-source-substitution",
    "oldExpandedTwelveSourceIdentity":True,
    "numeratorTags":FINAL_TAGS,"actualOriginalTags":ACTUAL_TAGS,
    "literalTarget":FINAL_TARGET})
closed=int(OPEN_PRODUCT.total_degree())==0
emit("FINAL",
     status="ENTIRE_LAMBDA_MINUS_MU_DZERO_FACE_CLOSED" if closed
            else "FULL_MULTIPLICITY_C8_REMAINDER_RETAINED",
     entireDZeroFaceExcluded=closed,entireLambdaMinusMuFaceExcluded=False,
     completeC8FactorizationAndAllFieldsProcessed=True,
     remainingCover=profile(OPEN_PRODUCT),components=COMPONENTS,
     actualOldPaidUnit=profile(OLD_UNIT),literalSupport=profile(SUPPORT),
     literalSupportExponent=ACC_EXPONENT,
     finalTargetFactors="OLD_UNIT*OPEN_PRODUCT*SUPPORT^ACC_EXPONENT",
     allTwelveNumeratorsAndActualDenominatorsReturned=True,
     fullOriginalMultiplicityAndGlobalOrdinaryDAG=True,
     dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
     expandedThickOrGlobalMultipliersComputed=False,
     allConstantFieldEmbeddingsAndRhoFibersRetained=True,
     mathematicalInvocation=1,ordinaryISPCompleted=False,
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
