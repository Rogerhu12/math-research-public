#!/usr/bin/env python3
"""FIRST whole lambda=-mu source: actual twelve originals and ordinary projection.

All original four-point means, D nodes, N(x,0), and five same-m node
coordinates are formed before any projection. The only parameter
elimination before their construction is the paid linear original mean
L_x, dividing 4*b. C=A-3*D*rho is an exact original combination; D is NOT
inverted. Every rho polynomial is transported by its explicit difference-
of-powers identity, retaining the whole A=D=0 fiber.
All projected sources have their twelve original tags returned after
fixed QQ(b)[k] generation and clearing of every b denominator.

No mathematical execution has preceded registration. No pilot, sampling,
factorization, root selection, alternate source pair, or budget increase.
Absolute 120 s / 1 GiB before flint import, outer driver 135 s.
Only small metadata and hashes are output; no coefficient file is saved.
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
     target="whole lambda=-mu twelve originals and ordinary rho projection",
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
closed=int(COVER.total_degree())==0
emit("FINAL",
     status="ENTIRE_LAMBDA_MINUS_MU_FACE_ORDINARY_UNIT" if closed else "NECESSARY_PURE_B_COVER",
     excludedNamedLambdaMinusMuFace=closed,excludedEntireNZeroFace=False,
     remainingPureBCover=profile(COVER),removedOldSupport=profile(REMOVED),
     clearingBDenominator=uprofile(DEN),
     projectedSupportExponent=support_exp,
     originalPaidClearingUnit=profile(ORIGINAL_UNIT),
     allTwelveSourcesFormed=True,completeOrdinaryOriginalReturn=True,
     allBDenominatorFibersRetained=True,wholeAEqualsDZeroFiberRetained=True,
     newHeadDInverted=False,factorizationOrFiberSearchCount=0,
     ordinaryISPCompleted=False,statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
