#!/usr/bin/env python3
"""FIRST B38 full QQ constant fields from all eight original projections.

The previous lambda=-mu twelve-original source is reconstructed only to
construct its actual necessary B38 input, with exact B46/B38 hash pins.
Every complete irreducible QQ factor and its full multiplicity is retained.
Every factor is processed in the full k polynomial ring. A remaining gcd
supported only on the already-paid support and the original D head gives
an ordinary positive power of D, never an inverse. That exact D=0 face,
with all original multiplicities, is left to the independent C8 source.
No D or A is inverted, and no complex embedding is selected.

For every other factor all eight projections and all twelve actual
numerators/denominators are specialized before fixed (QQ[b]/(f))[k] generation.
Each field identity is lifted modulo f, transported through the exact rho
difference-of-powers and original C=A-3D*rho identities, and returned to all
twelve actual sources before exact polynomial-DAG multiplicity lifting and
complete product glue. Base field identities are expanded and multiplied
back; large thick/global multipliers are explicit finite polynomial DAGs.
The final target keeps the actual paid clearing polynomials, without an
unnecessary expansion to a larger support power.

Absolute 120 s / 1 GiB before flint import, outer driver 135 s.
No mathematical execution, import/AST preflight, pilot, or factor trial
has preceded registration. No previous frozen constant-field tail is run.
Only small metadata and hashes; no recomputable coefficient files.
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
     dependency="python-flint", mathematicalInvocation=2, newTargetInvocation=1,
     target="B38 all QQ constant fields, all eight projections, all twelve originals",
     predecessorRun="46316842494", predecessorJob="141515561437",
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
CTX = fmpq_mpoly_ctx.get(("b", "k", "rho"), "lex")
bp, kp, rhop = CTX.gens()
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
        "degrees": list(map(int, p.degrees())) if p else [-1, -1, -1],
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


bb, kk, rh = Rat(bp), Rat(kp), Rat(rhop)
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
SOURCE_SUPPORT=bp*kp*rhop*(2*bp-1)*(2*bp+1)*qstar.n
DENOM_SUPPORT=bp*kp*rhop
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

# Fixed essential order: both surviving means, D node, all five original nodes.
ESS_NAMES=["L0","Le","LD"]+RAW_NAMES[7:]
ESS=[L0,LE,LD]+NODE_FIVE
RAW_INDEX=[0,2,5,7,8,9,10,11]
RAW_SCALE=[1/(kk**2*rh),1/kk,2/(kk**3*rh)]+[Rat(1)]*5
for value,idx,scale in zip(ESS,RAW_INDEX,RAW_SCALE):
    eqr(value,scale*RAW[idx])

A=-3*(bb+1)*(6*bb**3+17*bb**2+9*bb+2)*kk**2+4*(36*bb**2+30*bb+7)*kk-32*(3*bb+1)
D=(72*bb**3+132*bb**2+66*bb+13)*kk-4*(18*bb**2+27*bb+7)
CC=A-3*D*rh
C_COEF=[12*bb*(1-6*bb),-12*(6*bb+1),4*(1-6*bb)]+[Rat(0)]*5
eqr(CC,sumr(C_COEF[i]*ESS[i] for i in range(8))+18*bb*(1-6*bb)*LX)
assert A.d==D.d==CC.d==ONE
AP,DP,CP=A.n,(3*D).n,CC.n

# No D inverse: every projected polynomial is returned by difference of powers.
PROJ=[]
RHO_QUOT=[]
RHO_DEG=[]
BK_SUPPORT=bp*kp
for i,value in enumerate(ESS):
    denleft=value.d
    while int(denleft.total_degree())>0:
        common=denleft.gcd(BK_SUPPORT)
        assert int(common.total_degree())>0
        denleft=exact(denleft,common)
    assert denleft and int(denleft.total_degree())==0
    data=value.n.to_dict()
    degree=max((int(e[2]) for e in data),default=-1)
    if degree<0:
        PROJ.append(ZERO)
        RHO_QUOT.append(ZERO)
        RHO_DEG.append(0)
        continue
    projected,quot=ZERO,ZERO
    for ell in range(degree+1):
        coef=CTX.from_dict({(int(e[0]),int(e[1]),0):c
                           for e,c in data.items() if int(e[2])==ell})
        if not coef:
            continue
        projected+=coef*AP**ell*DP**(degree-ell)
        if ell:
            inner=sum(((DP*rhop)**(ell-1-j)*AP**j for j in range(ell)),ZERO)
            quot+=coef*DP**(degree-ell)*inner
    assert projected==DP**degree*value.n+CP*quot
    assert all(int(e[2])==0 for e in projected.to_dict())
    PROJ.append(projected)
    RHO_QUOT.append(quot)
    RHO_DEG.append(degree)
    STAT["ordinaryOriginalReturns"]+=1
emit("ALL_ORIGINAL_NODE_POLYNOMIAL_PROJECTIONS_READY",
     coefficientA=profile(AP),unpaidHeadThreeD=profile(DP),
     originalLinearCombination=profile(CP),
     projections=[{"name":name,"rhoDegree":degree,**profile(p)}
                  for name,degree,p in zip(ESS_NAMES,RHO_DEG,PROJ)],
     wholeAEqualsDZeroFiberRetained=True, newHeadInverted=False,
     statistics=dict(STAT))
UZ, UO = fmpq_poly([]), fmpq_poly([1])

def uexact(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactBPolynomialProducts"] += 1
    return q

def to_univariate(p):
    data = p.to_dict()
    assert all(int(e[1]) == 0 and int(e[2]) == 0 for e in data)
    d = max((int(e[0]) for e in data), default=-1)
    coeffs = [fmpq(0)]*(d+1)
    for e, value in data.items():
        coeffs[int(e[0])] = value
    out = fmpq_poly(coeffs)
    assert from_univariate(out) == p
    return out

def from_univariate(p):
    return CTX.from_dict({(i, 0, 0):p[i]
                         for i in range(int(p.degree())+1) if p[i]})

def uprofile(p):
    data = [(i, str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw = json.dumps(data, separators=(",", ":")).encode()
    return {"degree":int(p.degree()), "terms":len(data),
            "sha256":hashlib.sha256(raw).hexdigest()}

class QR:
    """Exact QQ(b), with every polynomial division multiplied back."""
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
    assert all(int(e[2]) == 0 for e in data)
    dt = max((int(e[1]) for e in data), default=-1)
    out = []
    for j in range(dt+1):
        coeff = CTX.from_dict({(int(e[0]), 0, 0):c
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
            "maxNumeratorBDegree":max((int(c.n.degree()) for c in a if c), default=-1),
            "maxDenominatorBDegree":max((int(c.d.degree()) for c in a if c), default=-1),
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
            out += from_univariate(c.n*uexact(den, c.d))*kp**j
    return out


ORDER=list(range(8))
QP=[qfrom_mpoly(p) for p in PROJ]
TAGS=[[] for _ in ESS]
GEN=[]
processed=[]
for idx in ORDER:
    tick()
    if len(GEN)==1:
        break
    GEN,left,right=qxgcd(GEN,QP[idx])
    TAGS=[qmul(left,x) for x in TAGS]
    TAGS[idx]=qadd(TAGS[idx],right)
    processed.append(idx)
    assert qeq(qadd_all(qmul(TAGS[i],QP[i]) for i in range(8)),GEN)
    emit("FIXED_WHOLE_NODE_TAGGED_GENERATION_STAGE",
         appendedIndex=idx,appendedName=ESS_NAMES[idx],
         gcd=qprofile(GEN),processedIndices=list(processed),
         allOriginalSourcesAlreadyFormed=True,statistics=dict(STAT))
if not GEN:
    emit("FINAL",status="ALL_PROJECTED_GENERATORS_ZERO",
         allTwelveOriginalSourcesFormed=True,noExclusionClaim=True,
         newHeadDInverted=False,ordinaryISPCompleted=False,
         statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

# These are already-paid original units. No D, A, leading term or new factor.
SUPPORT_PROJ=bp*kp*(2*bp-1)*(2*bp+1)
QS=qfrom_mpoly(SUPPORT_PROJ)
REMAIN=list(GEN)
TO_SUPPORT=list(QONE)
support_exp=0
supported=True
while len(REMAIN)>1:
    common=qgcd(REMAIN,QS)
    if len(common)<=1:
        supported=False
        break
    REMAIN=qexact(REMAIN,common)
    TO_SUPPORT=qmul(TO_SUPPORT,qexact(QS,common))
    support_exp+=1
    STAT["supportDivisions"]+=1
if supported:
    assert qeq(REMAIN,QONE)
    TARGET_Q=list(QONE)
    for _ in range(support_exp):
        TARGET_Q=qmul(TARGET_Q,QS)
    assert qeq(qmul(GEN,TO_SUPPORT),TARGET_Q)
    TAGS=[qmul(x,TO_SUPPORT) for x in TAGS]
else:
    TARGET_Q=list(GEN)

assert qeq(qadd_all(qmul(TAGS[i],QP[i]) for i in range(8)),TARGET_Q)
DEN=qden_lcm(TAGS+[TARGET_Q])
PROJ_TAG=[qscaled_mpoly(x,DEN) for x in TAGS]
PROJ_TARGET=qscaled_mpoly(TARGET_Q,DEN)
assert sum((PROJ_TAG[i]*PROJ[i] for i in range(8)),ZERO)==PROJ_TARGET
STAT["ordinaryOriginalReturns"]+=1

# Transport the complete polynomial projections through C's actual tags.
C_TAG=sum((PROJ_TAG[i]*RHO_QUOT[i] for i in range(8)),ZERO)
ESS_TAG=[
    Rat(PROJ_TAG[i]*DP**RHO_DEG[i]*ESS[i].d)+Rat(C_TAG)*C_COEF[i]
    for i in range(8)
]
eqr(sumr(ESS_TAG[i]*ESS[i] for i in range(8)),Rat(PROJ_TARGET))
RAW_TAG=[Rat(0) for _ in RAW]
for tag,idx,scale in zip(ESS_TAG,RAW_INDEX,RAW_SCALE):
    RAW_TAG[idx]=RAW_TAG[idx]+tag*scale
eqr(sumr(RAW_TAG[i]*RAW[i] for i in range(12)),Rat(PROJ_TARGET))
for tag in RAW_TAG:
    paid(tag)

# Clear actual multiplier denominators, then actual original source denominators.
# Only the already-paid b,k,rho factors enter this extra original unit.
TAG_DEN=ONE
for tag in RAW_TAG:
    TAG_DEN=exact(TAG_DEN,TAG_DEN.gcd(tag.d))*tag.d
SRC_DEN=ONE
for value in RAW:
    SRC_DEN=exact(SRC_DEN,SRC_DEN.gcd(value.d))*value.d
paid_den(TAG_DEN)
paid_den(SRC_DEN)
POLY_RAW_TAG=[tag.n*exact(TAG_DEN,tag.d) for tag in RAW_TAG]
NUM_TAG=[POLY_RAW_TAG[i]*exact(SRC_DEN,RAW[i].d) for i in range(12)]
ACT_TAG=[NUM_TAG[i]*RAW[i].d for i in range(12)]
ORIGINAL_UNIT=TAG_DEN*SRC_DEN
FINAL_TARGET=ORIGINAL_UNIT*PROJ_TARGET
assert sum((NUM_TAG[i]*RAW[i].n for i in range(12)),ZERO)==FINAL_TARGET
assert sum((exact(ACT_TAG[i]*RAW[i].n,RAW[i].d)
            for i in range(12)),ZERO)==FINAL_TARGET
STAT["ordinaryOriginalReturns"]+=2
emit("ALL_TWELVE_ORIGINAL_NUMERATOR_AND_DENOMINATOR_RETURN",
     projectedTarget=profile(PROJ_TARGET),
     originalPaidClearingUnit=profile(ORIGINAL_UNIT),
     actualOrdinaryTarget=profile(FINAL_TARGET),
     ordinaryNumeratorMultipliers=[
         {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,NUM_TAG)],
     actualOriginalMultipliers=[
         {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,ACT_TAG)],
     allTwelveOriginalsReturned=True,wholeAEqualsDZeroFiberRetained=True,
     newHeadDInverted=False,statistics=dict(STAT))

if not supported:
    emit("FINAL",status="UNPAID_QQB_K_GCD_REMAINS",
         excludedNamedLambdaMinusMuFace=False,excludedEntireNZeroFace=False,
         gcd=qprofile(GEN),unpaidRemainder=qprofile(REMAIN),
         completeOrdinaryOriginalReturn=True,noReplacementTarget=True,
         wholeAEqualsDZeroFiberRetained=True,
         ordinaryISPCompleted=False,statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

COVER=from_univariate(DEN)
assert PROJ_TARGET==COVER*SUPPORT_PROJ**support_exp
REMOVED=ONE
while int(COVER.total_degree())>0:
    common=COVER.gcd(SUPPORT_PROJ)
    if int(common.total_degree())<=0:
        break
    COVER=exact(COVER,common)
    REMOVED*=common
assert COVER*REMOVED==from_univariate(DEN)
assert all(int(e[1])==0 and int(e[2])==0 for e in COVER.to_dict())

# The predecessor's returned polynomial is only a necessary input here.
assert supported and support_exp==0
assert int(COVER.total_degree())==38
assert uprofile(DEN)["sha256"]=="0c355a96facaef03a714638875eb74000ab325578fd788041a97450741b4186e"
assert profile(COVER)["sha256"]=="1921c0b438a0af88fddcb3baadcfde5c511593d74ecdf6a4c6bb2eb9d87c3693"
OLD_TAGS=list(NUM_TAG)
OLD_UNIT=ORIGINAL_UNIT*REMOVED*SUPPORT_PROJ**support_exp
NPOLYS=[value.n for value in RAW]
assert FINAL_TARGET==OLD_UNIT*COVER
assert sum((OLD_TAGS[i]*NPOLYS[i] for i in range(12)),ZERO)==OLD_UNIT*COVER
emit("B38_ACTUAL_NECESSARY_INPUT_READY",
     predecessorRun="46316842494",predecessorJob="141515561437",
     predecessorSourceSha256="eb53984af9a796545bd87ed6eaf0f5011d4ee9023deb7fa2b801325a39700f28",
     cover=profile(COVER),oldPaidUnit=profile(OLD_UNIT),
     allTwelveActualSourcesRetained=True,oldSourceUsedOnlyAsNecessaryInput=True,
     oldFrozenTargetsReplayed=False,statistics=dict(STAT))

STAT.update({
    "factorBackProducts":0,"constantFieldBDivisions":0,
    "constantFieldInverses":0,"constantFieldKDivisions":0,
    "constantFieldPairReturns":0,"modulusOrdinaryReturns":0,
    "multiplicityDAGReturns":0,"productDAGReturns":0,
    "ordinaryProjectionTransportReturns":0,"originalDZeroComponents":0,
})
KNOWN_SUPPORT=bp*kp*rhop*(2*bp-1)*(2*bp+1)

def paid_known(p):
    left=poly(p)
    assert left
    while int(left.total_degree())>0:
        tick()
        common=left.gcd(KNOWN_SUPPORT)
        assert int(common.total_degree())>0
        left=exact(left,common)
    assert left and int(left.total_degree())==0
    STAT["paidDenominatorReturns"]+=1

paid_known(OLD_UNIT)

# Published exact D=0 cover, without asserting that its fields are empty.
q8=18*bp**2+27*bp+7
d1=72*bp**3+132*bp**2+66*bp+13
a2=-3*(bp+1)*(6*bp**3+17*bp**2+9*bp+2)
a1=4*(36*bp**2+30*bp+7)
C8=(-3*(bp+1)*(6*bp**3+17*bp**2+9*bp+2)*q8**2
     +(36*bp**2+30*bp+7)*q8*d1-2*(3*bp+1)*d1**2)
T8=a2*D.n+8*a2*q8+a1*d1
assert d1**2*AP==16*C8+D.n*T8
assert (12*bp**2-1)*q8-(3*bp-1)*d1==6
C8U=to_univariate(C8)
assert int(C8U.degree())==8 and C8U[8]==-5832 and C8U[0]==5
STAT["ordinaryProjectionTransportReturns"]+=2

B38=to_univariate(COVER)
factor_content,factor_pairs=B38.factor(monic=True)
assert factor_content
FACTORS=[(f,int(m)) for f,m in factor_pairs]
FACTORS.sort(key=lambda fm:(int(fm[0].degree()),
    tuple(str(fm[0][i]) for i in range(int(fm[0].degree())+1))))
factor_product=fmpq_poly([factor_content])
for factor,multiplicity in FACTORS:
    assert int(factor.degree())>=1 and multiplicity>=1
    assert factor[int(factor.degree())]==1
    factor_product*=factor**multiplicity
assert factor_product==B38
STAT["factorBackProducts"]+=1
emit("COMPLETE_QQ_B38_FACTORIZATION_READY",
     content=str(factor_content),cover=uprofile(B38),
     factors=[{"index":i,"multiplicity":m,**uprofile(f)}
              for i,(f,m) in enumerate(FACTORS)],
     originalDZeroNecessaryC8Cover=uprofile(C8U),
     completeFactorProductReturned=True,selectedComplexRoots=False,
     statistics=dict(STAT))

MOD = None
INV_CACHE = {}

def udivrem_field(a, b):
    tick()
    assert b
    q, rem = divmod(a, b)
    assert q*b+rem == a
    assert not rem or int(rem.degree()) < int(b.degree())
    STAT["constantFieldBDivisions"] += 1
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
    STAT["constantFieldKDivisions"] += 1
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
    assert all(int(e[2])==0 for e in data)
    degree=max((int(e[1]) for e in data),default=-1)
    out=[]
    for j in range(degree+1):
        coeff=CTX.from_dict({(int(e[0]),0,0):c
                             for e,c in data.items() if int(e[1])==j})
        out.append(KF(to_univariate(coeff)))
    return ktrim(out)

def kto_mpoly(a):
    return sum((from_univariate(c.v)*kp**j
                for j,c in enumerate(a) if c), ZERO)

def kprofile(a):
    data=[[j,[[i,str(c.v[i])] for i in range(int(c.v.degree())+1) if c.v[i]]]
          for j,c in enumerate(a) if c]
    raw=json.dumps(data,separators=(",",":")).encode()
    return {"kDegree":len(ktrim(a))-1,
            "nonzeroCoefficients":len(data),
            "maxReducedBDegree":max((int(c.v.degree()) for c in a if c),default=-1),
            "sha256":hashlib.sha256(raw).hexdigest()}


def reduce_b_mpoly(p):
    """Reduce every coefficient of k,rho in the entire constant field."""
    grouped={}
    for e,c in p.to_dict().items():
        key=(int(e[1]),int(e[2]))
        row=grouped.setdefault(key,{})
        row[int(e[0])]=c
    out={}
    for (dk,dr),row in grouped.items():
        degree=max(row,default=-1)
        coeff=fmpq_poly([row.get(j,fmpq(0)) for j in range(degree+1)])
        red=ureduce(coeff)
        for j in range(int(red.degree())+1):
            if red[j]:
                out[(j,dk,dr)]=red[j]
    return CTX.from_dict(out)

def source_transport(projected_tags,projected_target,factor_mp):
    """Actual ordinary eight-projection to twelve-original return modulo f."""
    lifted=[kto_mpoly(tag) for tag in projected_tags]
    total=sum((lifted[i]*PROJ[i] for i in range(8)),ZERO)
    proj_cofactor=exact(projected_target-total,factor_mp)
    assert total+proj_cofactor*factor_mp==projected_target

    qtag=sum((lifted[i]*RHO_QUOT[i] for i in range(8)),ZERO)
    etag=[Rat(lifted[i]*DP**RHO_DEG[i]*ESS[i].d)+Rat(qtag)*C_COEF[i]
          for i in range(8)]
    eqr(sumr(etag[i]*ESS[i] for i in range(8)),Rat(total))
    rtag=[Rat(0) for _ in RAW]
    for tag,idx,scale in zip(etag,RAW_INDEX,RAW_SCALE):
        rtag[idx]=rtag[idx]+tag*scale
    eqr(sumr(rtag[i]*RAW[i] for i in range(12)),Rat(total))
    td=ONE
    for tag in rtag:
        paid(tag)
        td=exact(td,td.gcd(tag.d))*tag.d
    paid_den(td)
    ptag=[tag.n*exact(td,tag.d) for tag in rtag]
    ntag=[ptag[i]*exact(SRC_DEN,RAW[i].d) for i in range(12)]
    unit=td*SRC_DEN
    paid_known(unit)
    original_cofactor=unit*proj_cofactor
    actual_target=unit*projected_target
    assert sum((ntag[i]*NPOLYS[i] for i in range(12)),ZERO)+original_cofactor*factor_mp==actual_target
    atag=[ntag[i]*RAW[i].d for i in range(12)]
    assert sum((exact(atag[i]*RAW[i].n,RAW[i].d)
                for i in range(12)),ZERO)+original_cofactor*factor_mp==actual_target
    STAT["modulusOrdinaryReturns"]+=3
    STAT["ordinaryProjectionTransportReturns"]+=2
    return ntag,original_cofactor,actual_target,unit,lifted,proj_cofactor

# The generic DAG operations below are the same exact finite polynomial
# representation used by the independent original C8 source. Only base
# field identities are expanded; every twelve-label multiplier is retained.
DAG=[]
DAG_IDENTITIES=[]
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

D_ID=leaf(D.n)
ACC_TAGS=[leaf(ZERO) for _ in RAW]
ACC_COFACTOR=leaf(ONE)
ACC_UNIT_ID=leaf(ONE)
ACC_TARGET_ID=leaf(ONE)
ACC_D_EXPONENT=0
RESOLVED_PRODUCT=ONE
OPEN_PRODUCT=ONE
CONDITIONAL_D_PRODUCT=ONE
COMPONENTS=[]
ORDER_FIELDS=list(range(8))

for field_index,(factor,multiplicity) in enumerate(FACTORS):
    tick()
    MOD=factor
    INV_CACHE={}
    factor_mp=from_univariate(factor)
    factor_power=factor_mp**multiplicity
    FN=[kfrom_mpoly(p) for p in PROJ]
    FD=[kfrom_mpoly(value.d) for value in ESS]
    FS=kfrom_mpoly(SUPPORT_PROJ)
    FDHEAD=kfrom_mpoly(D.n)
    assert FDHEAD  # (12*b^2-1)*q8-(3*b-1)*d1=6 prevents an identically zero D.
    RAW_FIELD_NUM=[reduce_b_mpoly(value.n) for value in RAW]
    RAW_FIELD_DEN=[reduce_b_mpoly(value.d) for value in RAW]
    assert all(bool(value) for value in RAW_FIELD_DEN)
    emit("WHOLE_CONSTANT_FIELD_ALL_ORIGINALS_READY",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         allEightProjections=[{"name":name,**kprofile(p)}
                              for name,p in zip(ESS_NAMES,FN)],
         allEightOriginalNormalizedDenominators=[{"name":name,**kprofile(p)}
                                                for name,p in zip(ESS_NAMES,FD)],
         allTwelveActualNumerators=[{"name":name,**profile(p)}
                                   for name,p in zip(RAW_NAMES,RAW_FIELD_NUM)],
         allTwelveActualDenominators=[{"name":name,**profile(p)}
                                     for name,p in zip(RAW_NAMES,RAW_FIELD_DEN)],
         paidProjectedSupport=kprofile(FS),
         wholeRationalConstantField=True,embeddingSelected=False,
         statistics=dict(STAT))

    # C8 only identifies the known D=0 geometry; no constant field is skipped.
    c8_common=factor.gcd(C8U)
    divides_c8=int(c8_common.degree())>0
    if divides_c8:
        c8_quotient=uexact(C8U,factor)
        assert c8_quotient*factor==C8U
    emit("WHOLE_CONSTANT_FIELD_ORIGINAL_D_GEOMETRY",
         fieldIndex=field_index,factorDividesOriginalC8=divides_c8,
         originalDHead=kprofile(FDHEAD),noConstantFieldSkipped=True,
         newHeadDInverted=False,statistics=dict(STAT))

    assert all(bool(value) for value in FD)
    if not FS:
        tags=[[] for _ in PROJ]
        field_exp=1
        field_d_exp=0
        processed_field=[]
        final_gcd=[]
        ntags,cofactor,unit_target,clearing_unit,lifted,proj_cofactor=source_transport(
            tags,SUPPORT_PROJ,factor_mp)
        field_status="PAID_SUPPORT_ZERO_IN_WHOLE_FIELD"
    else:
        gen=[]
        tags=[[] for _ in PROJ]
        processed_field=[]
        for idx in ORDER_FIELDS:
            tick()
            if len(gen)==1:
                break
            gen,left,right=kxgcd(gen,FN[idx])
            tags=[kmul(left,tag) for tag in tags]
            tags[idx]=kadd(tags[idx],right)
            processed_field.append(idx)
            assert keq(ksum(kmul(tags[i],FN[i]) for i in range(8)),gen)
            emit("WHOLE_CONSTANT_FIELD_FIXED_EIGHT_SOURCE_STAGE",
                 fieldIndex=field_index,appendedIndex=idx,
                 appendedName=ESS_NAMES[idx],gcd=kprofile(gen),
                 processedIndices=list(processed_field),
                 statistics=dict(STAT))
        final_gcd=list(gen)
        remain=list(gen)
        to_support=[KF(1)]
        field_exp=0
        field_d_exp=0
        chosen_support=FS
        field_closed=bool(gen)
        while field_closed and len(remain)>1:
            common=kgcd(remain,FS)
            if len(common)<=1:
                field_closed=False
                break
            remain=kexact(remain,common)
            to_support=kmul(to_support,kexact(FS,common))
            field_exp+=1
        if not field_closed and gen:
            # Fixed second permitted outcome: an ordinary positive D power.
            # D is not paid or inverted. Any further gcd factor stays open.
            remain=list(gen)
            to_support=[KF(1)]
            field_exp=0
            chosen_support=kmul(FS,FDHEAD)
            field_closed=True
            while len(remain)>1:
                common=kgcd(remain,chosen_support)
                if len(common)<=1:
                    field_closed=False
                    break
                remain=kexact(remain,common)
                to_support=kmul(to_support,kexact(chosen_support,common))
                field_exp+=1
            if field_closed:
                field_d_exp=field_exp
        if not field_closed:
            necessary=kto_mpoly(gen)
            ntags,cofactor,unit_target,clearing_unit,lifted,proj_cofactor=source_transport(
                tags,necessary,factor_mp)
            OPEN_PRODUCT*=factor_power
            COMPONENTS.append({"index":field_index,"closed":False,
                               "resolvedModuloOriginalDZero":False,
                               "multiplicity":multiplicity,"factor":uprofile(factor)})
            emit("ENTIRE_OTHER_CONSTANT_FIELD_REMAINS_OPEN",
                 fieldIndex=field_index,factor=uprofile(factor),
                 fullMultiplicityRetained=multiplicity,
                 allProjectedGeneratorsZero=not bool(gen),
                 genericGcd=kprofile(gen),unpaidRemainder=kprofile(remain),
                 originalNecessaryTarget=profile(unit_target),
                 ordinaryModulusCofactor=profile(cofactor),
                 ordinaryTwelveNumeratorMultipliers=[
                     {"name":name,**profile(p)} for name,p in zip(RAW_NAMES,ntags)],
                 actualOriginalDenominatorsReturned=True,
                 noExclusionClaim=True,noReplacementTarget=True,
                 statistics=dict(STAT))
            continue
        assert keq(remain,[KF(1)])
        target_field=[KF(1)]
        for _ in range(field_exp):
            target_field=kmul(target_field,chosen_support)
        assert keq(kmul(gen,to_support),target_field)
        tags=[kmul(tag,to_support) for tag in tags]
        assert keq(ksum(kmul(tags[i],FN[i]) for i in range(8)),target_field)
        ntags,cofactor,unit_target,clearing_unit,lifted,proj_cofactor=source_transport(
            tags,(SUPPORT_PROJ*(D.n if field_d_exp else ONE))**field_exp,factor_mp)
        field_status=("ALL_EIGHT_SOURCES_ORIGINAL_D_POWER_RETURNED" if field_d_exp else
                      "ALL_EIGHT_PROJECTED_SOURCES_AND_TWELVE_ORIGINALS_RETURNED")

    unit_component=clearing_unit*SUPPORT_PROJ**field_exp
    paid_known(unit_component)
    assert unit_target==unit_component*D.n**field_d_exp
    emit("WHOLE_CONSTANT_FIELD_ORDINARY_TWELVE_RETURN",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         sourceStatus=field_status,processedIndices=processed_field,
         genericGcd=kprofile(final_gcd),paidSupportExponent=field_exp,
         originalDPositiveExponent=field_d_exp,newHeadDInverted=False,
         truePaidUnit=profile(unit_component),
         projectedModulusCofactor=profile(proj_cofactor),
         originalModulusCofactor=profile(cofactor),
         actualPaidClearingUnit=profile(clearing_unit),
         actualOrdinaryTarget=profile(unit_target),
         eightProjectedMultipliers=[{"name":name,**profile(p)}
                                    for name,p in zip(ESS_NAMES,lifted)],
         ordinaryTwelveNumeratorMultipliers=[{"name":name,**profile(p)}
                                            for name,p in zip(RAW_NAMES,ntags)],
         actualTwelveSourceMultipliers=[{"name":name,**profile(p*value.d)}
                                       for name,p,value in zip(RAW_NAMES,ntags,RAW)],
         wholeOriginalDenominatorReturn=True,
         statistics=dict(STAT))

    # Exact finite difference-of-powers DAG. The base twelve-source
    # identity has already been expanded and checked by source_transport.
    base_target=leaf(unit_target)
    base_unit=leaf(unit_component)
    base_cofactor=leaf(cofactor)
    factor_id=leaf(factor_mp)
    bf=mulid(base_cofactor,factor_id)
    geom=addids(mulid(powid(base_target,multiplicity-1-j),powid(bf,j))
                for j in range(multiplicity))
    thick_tags=[mulid(leaf(tag),geom) for tag in ntags]
    thick_cofactor=powid(base_cofactor,multiplicity)
    thick_target=powid(base_target,multiplicity)
    thick_unit=powid(base_unit,multiplicity)
    thick_d_exp=field_d_exp*multiplicity
    DAG_IDENTITIES.append({
        "kind":"exact-difference-of-powers",
        "baseExpandedOrdinaryIdentity":True,
        "baseOriginalNumerators":12,"baseActualDenominatorsReturned":True,
        "multiplicity":multiplicity,"factorPower":leaf(factor_power),
        "cofactor":thick_cofactor,"numeratorTags":list(thick_tags),
        "target":thick_target,"paidUnit":thick_unit,
        "originalDPositiveExponent":thick_d_exp,
        "baseUnitTimesDIdentityExpandedAndChecked":True,
    })
    STAT["multiplicityDAGReturns"]+=1

    # Exact product gluing. Positive powers of D are never marked paid.
    old_product=leaf(RESOLVED_PRODUCT)
    next_tags=[addids((mulid(thick_target,ACC_TAGS[i]),
        mulid(mulid(ACC_COFACTOR,old_product),thick_tags[i])))
        for i in range(12)]
    next_cofactor=mulid(ACC_COFACTOR,thick_cofactor)
    next_unit=mulid(ACC_UNIT_ID,thick_unit)
    next_d_exp=ACC_D_EXPONENT+thick_d_exp
    next_target=mulid(next_unit,powid(D_ID,next_d_exp))
    old_target=ACC_TARGET_ID
    RESOLVED_PRODUCT*=factor_power
    ACC_TAGS,ACC_COFACTOR=next_tags,next_cofactor
    ACC_UNIT_ID,ACC_D_EXPONENT,ACC_TARGET_ID=next_unit,next_d_exp,next_target
    DAG_IDENTITIES.append({
        "kind":"exact-product-gluing",
        "previousTarget":old_target,"newComponentTarget":thick_target,
        "accountedProduct":leaf(RESOLVED_PRODUCT),
        "target":ACC_TARGET_ID,"paidUnit":ACC_UNIT_ID,
        "originalDPositiveExponent":ACC_D_EXPONENT,
        "cofactor":ACC_COFACTOR,"numeratorTags":list(ACC_TAGS),
        "targetUsesOnlyExactProductAndIntegerPowerLaws":True,
    })
    STAT["productDAGReturns"]+=1
    if field_d_exp:
        CONDITIONAL_D_PRODUCT*=factor_power
        STAT["originalDZeroComponents"]+=1
    COMPONENTS.append({"index":field_index,"closed":not bool(field_d_exp),
                       "resolvedModuloOriginalDZero":True,
                       "originalDPositiveExponent":thick_d_exp,
                       "factorDividesOriginalC8":divides_c8,
                       "multiplicity":multiplicity,"factor":uprofile(factor)})
    emit("WHOLE_CONSTANT_FIELD_ORIGINAL_MULTIPLICITY_AND_GLUE_DAG_RETURNED",
         fieldIndex=field_index,factor=uprofile(factor),
         originalMultiplicity=multiplicity,
         cumulativeAccountedProduct=profile(RESOLVED_PRODUCT),
         componentTruePaidUnit=profile(unit_component),
         componentOriginalDPositiveExponent=thick_d_exp,
         cumulativeOriginalDPositiveExponent=ACC_D_EXPONENT,
         allOriginalMultiplicitiesReturned=True,
         allTwelveOriginalLabelsRetained=True,
         actualBaseIdentityExpandedAndChecked=True,
         allActualOriginalDenominatorsReturned=True,
         originalDZeroNotExcluded=bool(ACC_D_EXPONENT),
         fullOrdinaryFinitePolynomialDAG=True,
         expandedThickOrGlobalMultipliersComputed=False,
         dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
         statistics=dict(STAT))

assert RESOLVED_PRODUCT*OPEN_PRODUCT*factor_content==COVER
old_open=leaf(OLD_UNIT*OPEN_PRODUCT)
FINAL_ALL_TAGS=[addids((mulid(old_open,ACC_TAGS[i]),
    mulid(ACC_COFACTOR,leaf(OLD_TAGS[i]*(fmpq(1)/factor_content)))))
    for i in range(12)]
FINAL_ALL_ACTUAL=[mulid(FINAL_ALL_TAGS[i],leaf(RAW[i].d))
                  for i in range(12)]
FINAL_ALL_TARGET=mulid(old_open,ACC_TARGET_ID)
DAG_IDENTITIES.append({
    "kind":"old-B38-ordinary-source-substitution",
    "oldExpandedTwelveSourceIdentity":True,
    "completeFactorProductAlreadyReturned":True,
    "numeratorTags":FINAL_ALL_TAGS,"actualOriginalTags":FINAL_ALL_ACTUAL,
    "literalTarget":FINAL_ALL_TARGET,
    "originalDPositiveExponent":ACC_D_EXPONENT,
    "allTrueUnitLeavesPaidBeforeComposition":True,
})
STAT["productDAGReturns"]+=1
dag_meta=[]
for node in DAG:
    if node[0]=="polynomial":
        dag_meta.append(["polynomial",profile(node[1])["sha256"]])
    else:
        dag_meta.append(list(node))
dag_raw=json.dumps({"nodes":dag_meta,"identities":DAG_IDENTITIES},
                   sort_keys=True,separators=(",",":")).encode()
dag_sha=hashlib.sha256(dag_raw).hexdigest()
no_other_b_fields=int(OPEN_PRODUCT.total_degree())==0
all_closed=no_other_b_fields and ACC_D_EXPONENT==0
only_d_open=no_other_b_fields and ACC_D_EXPONENT>0
emit("FINAL",
     status=("ENTIRE_LAMBDA_MINUS_MU_FACE_ORDINARY_UNIT" if all_closed else
             "ONLY_ORIGINAL_D_ZERO_FACE_REMAINS" if only_d_open else
             "ORIGINAL_D_POWER_AND_REMAINING_FULL_MULTIPLICITY_B_FIELDS"),
     excludedNamedLambdaMinusMuFace=all_closed,
     excludedEntireNZeroFace=False,allQQFactorsAccountedFor=True,
     allWholeConstantFieldsProcessed=True,
     factorCount=len(FACTORS),components=COMPONENTS,
     remainingOriginalMultiplicityBCover=profile(OPEN_PRODUCT),
     factorsAccountedForOnlyModuloDZero=profile(CONDITIONAL_D_PRODUCT),
     originalDPositiveExponent=ACC_D_EXPONENT,
     originalDHead=profile(D.n),oldPaidUnit=profile(OLD_UNIT),
     literalTargetFactors="OLD_UNIT*OPEN_PRODUCT*PRODUCT(true_paid_unit_i^multiplicity_i)*D^E",
     ordinaryTwelveNumeratorTagCount=len(FINAL_ALL_TAGS),
     actualTwelveSourceTagCount=len(FINAL_ALL_ACTUAL),
     wholeOriginalDenominatorReturn=True,
     fullOriginalMultiplicityAndGlobalOrdinaryDAG=True,
     dagNodeCount=len(DAG),dagIdentityCount=len(DAG_IDENTITIES),
     dagStructureAndLeafProfilesSha256=dag_sha,
     expandedThickOrGlobalMultipliersComputed=False,
     newHeadDInverted=False,wholeAEqualsDZeroFiberRetained=True,
     selectedComplexRoots=False,alternateTargetCount=0,
     ordinaryISPCompleted=False,statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
