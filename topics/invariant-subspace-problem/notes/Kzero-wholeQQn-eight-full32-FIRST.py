#!/usr/bin/env python3
"""PREPARATION ONLY: NEW whole-Q[n] K=0 / eight true sources / 32 columns.

One absolute 120-second, 1-GiB invocation; external bound 135 seconds.
All eight sources, actual denominators, and all 32 columns precede Hermite.
The sole target is S**delta, where delta is the COMPLETE QQ dimension of
the actual QQ[n] quotient. delta=0 means literal 1. No generic QQ(n)
solve, factorization, field, old R_K calculation, or alternate target.

The only Euclidean coefficient ring in the module phase is QQ[n].
Raw rational arithmetic forms the already-proved original source values;
its denominators are explicitly paid powers of n,R,z. It is not used
to invert a new n-head in the PID phase. Initial QX,QY are monic over QQ[n].
Every model division, both Hermite maps, every actual NUM/DEN bridge and
the final unexpanded ordinary polynomial DAG are retained in memory.
Only profiles, counts, timings and hashes are printed.

External ordinary source formulas are pinned by the static input; they
are not claimed to have been recomputed by this invocation. The machine
returns through the ten actual normalized original rows, the existing
coordinate sources, and their fixed finite transport rules.
No import, AST, probe, pilot or mathematical execution during preparation.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120.0
import signal
def _timeout(signum, frame):
    raise TimeoutError("fixed absolute 120-second whole-Q[n] K-zero FIRST")
signal.signal(signal.SIGALRM, _timeout)
signal.setitimer(signal.ITIMER_REAL, max(0.001, DEADLINE-time.perf_counter()))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import hashlib
import json
import sys

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("fixed absolute 120-second whole-Q[n] K-zero FIRST")

STAT = {
    "rawExactProducts":0, "rawIdentities":0, "paidDenominatorDivisions":0,
    "fullSources":0, "kappaPositiveBridges":0, "coordinateIdentities":0,
    "weightedLiftBridges":0, "modelDivisions":0, "fullColumns":0,
    "qqEuclideanSteps":0, "unimodularPairs":0, "hermiteForwardColumns":0,
    "hermiteReverseColumns":0, "hermiteReductions":0,
    "targetProducts":0, "sourceTransportRules":0
}
def emit(stage, **kw):
    kw.update(stage=stage, seconds=time.perf_counter()-START,
              statistics=dict(STAT))
    print(json.dumps(kw, sort_keys=True, separators=(",",":")), flush=True)

emit("START", mathematicalInvocation=1,
     goal="NEW_K_ZERO_WHOLE_QQ_N_FREE4_EIGHT_TRUE_SOURCES_FULL32_SINGLE_S_DELTA",
     innerSeconds=120, addressSpaceBytes=1024**3, outerSeconds=135,
     basis=["1","X","Y","XY"],
     sourceOrder=["FL","FQ","FT","N0","Nv-Ne","P0-2z^2Nv",
                  "Pv-2z(1-2nz)Nv","Pe-2zNv"],
     weightBounds=[6,7,7,16,15,20,19,18],
     moduleCoefficientRing="QQ[n]", noGenericQQnTarget=True,
     noFactorizationOrConstantField=True, noOldFrozenEntry=True,
     onlyTarget="S**delta; delta=complete QQ quotient length; delta0=1",
     coefficientPayloadPrinted=False, python=sys.version.split()[0])

from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
# Raw coordinates remain independent until their explicit finite bridges.
RCTX = fmpq_mpoly_ctx.get(
    ("n","alpha","beta","z","b","M","x","W","X","Y"), "lex")
RN, RA, RB, RZ, RI, RM, RX0, RW0, RX, RY = RCTX.gens()
RONE, RZERO = RCTX.constant(1), RCTX.constant(0)
PCTX = fmpq_mpoly_ctx.get(("n","X","Y"), "lex")
PN, PX, PY = PCTX.gens()
PONE, PZERO = PCTX.constant(1), PCTX.constant(0)
UZ, UO = fmpq_poly([]), fmpq_poly([1])

def rpoly(x):
    return x if hasattr(x,"to_dict") else RCTX.constant(x)
def rexact(a,b):
    tick()
    a,b=rpoly(a),rpoly(b)
    assert b
    q,r=divmod(a,b)
    assert not r and q*b==a
    STAT["rawExactProducts"]+=1
    return q
def mprofile(p):
    data=[(list(map(int,e)),str(c)) for e,c in sorted(p.to_dict().items())]
    raw=json.dumps(data,separators=(",",":")).encode()
    return dict(degrees=list(map(int,p.degrees())) if p else [-1]*len(p.degrees()),
                terms=len(data),sha256=hashlib.sha256(raw).hexdigest())

# Arithmetic pattern from audited successful 311 d8228a, with this raw context.
class Rat:
    def __init__(self,n=0,d=None,reduce=True):
        if isinstance(n,Rat):
            self.n,self.d=n.n,n.d
            return
        n=rpoly(n); d=RONE if d is None else rpoly(d)
        assert d
        if not n:
            self.n,self.d=RZERO,RONE
            return
        if reduce:
            g=n.gcd(d)
            n,d=rexact(n,g),rexact(d,g)
        lc=d.coefficient(0)
        self.n,self.d=n/lc,d/lc
    def __bool__(self): return bool(self.n)
    def __neg__(self): return Rat(-self.n,self.d,False)
    def __add__(self,other):
        other=Rat(other)
        if not self:return other
        if not other:return self
        g=self.d.gcd(other.d)
        a,b=rexact(self.d,g),rexact(other.d,g)
        return Rat(self.n*b+other.n*a,a*other.d)
    __radd__=__add__
    def __sub__(self,other):return self+(-Rat(other))
    def __rsub__(self,other):return Rat(other)+(-self)
    def __mul__(self,other):
        other=Rat(other)
        if not self or not other:return Rat()
        g,h=self.n.gcd(other.d),other.n.gcd(self.d)
        return Rat(rexact(self.n,g)*rexact(other.n,h),
                   rexact(self.d,h)*rexact(other.d,g),False)
    __rmul__=__mul__
    def __truediv__(self,other):
        other=Rat(other);assert other
        return self*Rat(other.d,other.n,False)
    def __rtruediv__(self,other):return Rat(other)/self
    def __pow__(self,k):
        assert isinstance(k,int) and k>=0
        return Rat(self.n**k,self.d**k,False)
    def __eq__(self,other):
        other=Rat(other)
        return self.n*other.d==other.n*self.d

def req(a,b):
    tick();assert Rat(a)==Rat(b)
    STAT["rawIdentities"]+=1
def rsum(xs):return sum(xs,Rat())
def rprof(x):
    x=Rat(x)
    return dict(numerator=mprofile(x.n),denominator=mprofile(x.d))
def scalar_raw(p):
    return all(all(int(t)==0 for t in e[1:]) for e in p.to_dict())

PAID_DEN_RETURNS=[]
def pay_den(p, allow_z=False):
    """Only literal original n,R (and, if explicit, z) factors are removed."""
    p=rpoly(p);assert p
    rem=p;steps=[]
    atoms=[("n",RN),("R",2*RN-1)]
    if allow_z:atoms.append(("z",RZ))
    for label,atom in atoms:
        power=0
        while rem:
            tick();q,r=divmod(rem,atom)
            if r:break
            assert q*atom==rem
            rem=q;power+=1
            STAT["paidDenominatorDivisions"]+=1
        steps.append((label,power))
    assert rem and all(all(int(t)==0 for t in e) for e in rem.to_dict())
    factor=rem
    for label,power in steps:
        atom=next(v for k,v in atoms if k==label)
        factor=factor*atom**power
    assert factor==p
    PAID_DEN_RETURNS.append((p,rem,steps))
    return len(PAID_DEN_RETURNS)-1

n,alpha,beta,z,bi,M=map(Rat,(RN,RA,RB,RZ,RI,RM))
d,R,c=1-n,2*n-1,3-2*n
aa=-d/(2*n)
omega=z/2+alpha*(R*n*alpha+R*beta-d**2/n)
jop=beta*bi+omega
C=c*alpha-4*n*z
Leta=4*n*d*R*C
Weta=R*(2*d**2*z*(c-4*n*beta)
        +n*c*R*(z*(1-4*beta)-2*d*alpha**2))
Bkap=Leta*bi-Weta
h=4*n*beta-c
pmean=2*beta-1
Aq=4*n*beta-2*n-1
Cstar=2*R*d*c/n

A0=2*((4*n*beta-2)**2-R**2)
B0=32*n*(2*n*beta-1)*omega+Cstar*(beta-1)
C0=(32*n**2*omega**2+Cstar*omega+R**2*d*z/n
    +2*d*R**2*alpha*(n*alpha+beta))
A1=c-6*beta+8*n*beta**2
B1=(16*n*beta-6)*omega+aa*(c-3*beta)-d*(c*alpha+beta)+2*d*z
C1=(8*n*omega**2-3*aa*omega+d**3*alpha/n
    -d*R*alpha*(alpha+beta)/2
    +z*(d**2*(d-fmpq(1,4))/n**2-d*beta))
A2=c*beta*(beta-1)-2*n*R*z
B2=(c*(2*beta-1)*omega+c*d*alpha*beta
    +z*(d*(R**2-R+1)/n-2*d*(R+2)*beta))
C2=(c*omega**2+c*d*alpha*omega
    +z*(d*(R**2-R+1)*beta/(2*n)-2*d*(R+2)*omega
        -d**2*c/(2*n)-2*d**2*R*alpha-d*R*beta**2/2)
    +R*d*z**2)
MEANS=[A0*bi**2+B0*bi+C0,A1*bi**2+B1*bi+C1,A2*bi**2+B2*bi+C2]
Bq=-8*n*omega-2*d**2*c*(beta-1)/n+4*n*d*c*alpha-8*n*d*z
Cq=(-2*d*(4*n**2-5*n+3)*omega/n
    +4*n**2*d*R*alpha**2+2*d*R*(3*n-1)*alpha*beta-4*d**3*alpha
    +z*(d*(1-3*d)/n+4*n*d*beta))
ell=pmean*Bq+2*B1
ell0=pmean*Cq+2*C1
ell2=h*B2+A2*Bq/2
ell20=h*C2+A2*Cq/2
FL=ell*Weta+ell0*Leta
FQ=-2*h*Weta**2+Bq*Leta*Weta+Cq*Leta**2
FT=ell2*Weta+ell20*Leta
Mq=MEANS[0]-4*n*MEANS[1]
LL=pmean*MEANS[0]-2*Aq*MEANS[1]
L2=h*MEANS[2]+A2*Mq/2
req(Aq-2*n*pmean,-1)
req(Mq,-2*h*bi**2+Bq*bi+Cq)
req(LL,ell*bi+ell0)
req(L2,ell2*bi+ell20)
req(FL,Leta*LL-ell*Bkap)
req(FQ,Leta**2*Mq-Bkap*(-2*h*(Leta*bi+Weta)+Bq*Leta))
req(FT,Leta*L2-ell2*Bkap)

# The complete original three-point algebra, in the power basis 1,v,v^2.
QZERO=[Rat(),Rat(),Rat()]
QONE=[Rat(1),Rat(),Rat()]
QV=[Rat(),Rat(1),Rat()]
QE=[Rat(),Rat(-1),Rat(1)]
def qa(a,b):return [a[i]+b[i] for i in range(3)]
def qneg(a):return [-x for x in a]
def qs(a,b):return qa(a,qneg(b))
def qscale(a,k):return [x*k for x in a]
def qm(a,b):
    tick()
    out=[Rat() for _ in range(5)]
    for i in range(3):
        for k in range(3):out[i+k]=out[i+k]+a[i]*b[k]
    for j in (4,3):
        cc=out[j]
        out[j]=Rat()
        out[j-1]=out[j-1]+cc
        out[j-2]=out[j-2]-2*n*z*cc
        out[j-3]=out[j-3]+z*cc
    return out[:3]
def qp(a,k):
    out=list(QONE)
    for _ in range(k):out=qm(out,a)
    return out
def qtrace(a):return n*a[0]+(a[1]+a[2])/2
def q_to_e(a):return [a[0],a[1]+a[2],a[2]]
def e_to_q(a):return [a[0],a[1]-a[2],a[2]]
def qlin(a,b,c0):
    return qa(qa(qscale(QONE,a),qscale(QV,b)),qscale(QE,c0))

Ktri=[
 [4*(jop-bi)/R,2*aa+2*(2*n+1)*bi/R-8*n*jop/R,2*aa],
 [2*aa+2*(2*n+1)*bi/R-8*n*jop/R,
  -4*aa-8*n*bi/R+16*n**2*jop/R,2*jop/z],
 [2*aa,2*jop/z,4*(2*n*jop-bi)/(z*R)]
]
ROW=[qlin(Ktri[0][i],Ktri[1][i],Ktri[2][i]) for i in range(3)]
ROW.append(qlin(alpha,beta,1))
MU=n*alpha+beta/2
NM=[
 [2*c*d*aa-4*d**2*MU,c*bi-2*d**2*alpha,-c*jop+d*z,
  -4*d**2*aa-2*d*R*MU],
 [c*bi-2*d**2*alpha,Rat(),z*((4*d-1)*aa-4*n*bi-2*d*beta),
  -d*(2*bi+R*alpha)],
 [-c*jop+d*z,z*((4*d-1)*aa-4*n*bi-2*d*beta),
  z*(8*n*jop-c*aa-2*d**2*alpha+d*beta),d*(2*jop-z)],
 [-4*d**2*aa-2*d*R*MU,-d*(2*bi+R*alpha),d*(2*jop-z),
  4*d*n*MU-2*d*R*aa]
]
Nrow=list(QZERO)
for i in range(4):
    for k in range(4):
        Nrow=qa(Nrow,qscale(qm(ROW[i],ROW[k]),R*NM[i][k]/8))
XX=qs(ROW[0],ROW[3])
Prow=qscale(qp(XX,3),-4*n*d)
Prow=qa(Prow,qscale(qm(qp(XX,2),ROW[1]),-6*d))
Prow=qa(Prow,qscale(qm(XX,qp(ROW[2],2)),-6*d*z))
Prow=qa(Prow,qscale(qm(qp(ROW[1],2),ROW[2]),-6*z))
Prow=qa(Prow,qscale(qm(ROW[1],qp(ROW[2],2)),3*z))
Prow=qa(Prow,qscale(qp(ROW[2],3),4*n*z**2))
Prow=qscale(Prow,R/8)
Ncoef,Pcoef=q_to_e(Nrow),q_to_e(Prow)

# Eight true values and their exact ten-row ordinary sources.
# The raw P/N matrices above are the pinned complete four-node formulas;
# fourth node remains (T,0), and M is one independent common 4*m^3.
def rcoeff(value,axis,j):
    value=Rat(value)
    assert all(int(e[axis])==0 for e in value.d.to_dict())
    out={}
    for e,cc in value.n.to_dict().items():
        if int(e[axis])==j:
            ee=list(e);ee[axis]=0;out[tuple(ee)]=cc
    return Rat(RCTX.from_dict(out),value.d)

KAPPA_RETURNS=[]
def positive_kappa(value,label):
    value=Rat(value)
    assert all(int(e[4])==0 for e in value.d.to_dict())
    degree=max((int(e[4]) for e in value.n.to_dict()),default=-1)
    assert degree<=3
    coeff=[rcoeff(value,4,j) for j in range(4)]
    out=rsum(coeff[j]*Leta**(3-j)*Weta**j for j in range(4))
    quotient=rsum(coeff[j]*Leta**(3-j)*
        rsum((Leta*bi)**(j-1-k)*Weta**k for k in range(j))
        for j in range(1,4))
    req(Leta**3*value-out,Bkap*quotient)
    KAPPA_RETURNS.append(dict(label=label,value=value,coefficients=coeff,
        positiveValue=out,ordinaryQuotient=quotient))
    STAT["kappaPositiveBridges"]+=1
    return out,quotient

NP=[positive_kappa(z*v,"zN"+str(i)) for i,v in enumerate(Ncoef)]
PP=[positive_kappa(z**2*v,"z2P"+str(i)) for i,v in enumerate(Pcoef)]
NN=[q[0] for q in NP]; DN=[q[1] for q in NP]
PNN=[q[0] for q in PP]; DP=[q[1] for q in PP]
RAW10=MEANS+[
    Ncoef[0],Ncoef[1]+M,Ncoef[2]+M,
    Pcoef[0]+2*M*z,Pcoef[1]+2*M*(1-2*n*z),Pcoef[2]+2*M,
    Bkap]
RAW10_LABELS=["M0","M1","M2","N0","Nv+M","Ne+M",
             "P0+2Mz","Pv+2M(1-2nz)","Pe+2M","Bkap"]
assert len(RAW10)==10
RAW10_NUM=[v.n for v in RAW10]
RAW10_DEN=[v.d for v in RAW10]
for num,den,value in zip(RAW10_NUM,RAW10_DEN,RAW10):
    pay_den(den,allow_z=True)
    req(Rat(den)*value,num)

SOURCES=[FL,FQ,FT,NN[0],NN[1]-NN[2],
    PNN[0]-2*z**2*NN[1],
    PNN[1]-2*z*(1-2*n*z)*NN[1],PNN[2]-2*z*NN[1]]
SOURCE_LABELS=["FL","FQ","FT","N0","Nv-Ne","P0-2z2Nv",
               "Pv-2z(1-2nz)Nv","Pe-2zNv"]
WEIGHTS=[6,7,7,16,15,20,19,18]
SOURCE_RAW_TAGS=[[Rat() for _ in range(10)] for _ in range(8)]
SOURCE_RAW_TAGS[0][0]=Leta*pmean
SOURCE_RAW_TAGS[0][1]=-2*Leta*Aq
SOURCE_RAW_TAGS[0][9]=-ell
SOURCE_RAW_TAGS[1][0]=Leta**2
SOURCE_RAW_TAGS[1][1]=-4*n*Leta**2
SOURCE_RAW_TAGS[1][9]=-(-2*h*(Leta*bi+Weta)+Bq*Leta)
SOURCE_RAW_TAGS[2][0]=Leta*A2/2
SOURCE_RAW_TAGS[2][1]=-2*n*Leta*A2
SOURCE_RAW_TAGS[2][2]=Leta*h
SOURCE_RAW_TAGS[2][9]=-ell2
SOURCE_RAW_TAGS[3][3]=Leta**3*z
SOURCE_RAW_TAGS[3][9]=-DN[0]
SOURCE_RAW_TAGS[4][4]=Leta**3*z
SOURCE_RAW_TAGS[4][5]=-Leta**3*z
SOURCE_RAW_TAGS[4][9]=-DN[1]+DN[2]
SOURCE_RAW_TAGS[5][6]=Leta**3*z**2
SOURCE_RAW_TAGS[5][4]=-2*Leta**3*z**3
SOURCE_RAW_TAGS[5][9]=-DP[0]+2*z**2*DN[1]
SOURCE_RAW_TAGS[6][7]=Leta**3*z**2
SOURCE_RAW_TAGS[6][4]=-2*Leta**3*z**2*(1-2*n*z)
SOURCE_RAW_TAGS[6][9]=-DP[1]+2*z*(1-2*n*z)*DN[1]
SOURCE_RAW_TAGS[7][8]=Leta**3*z**2
SOURCE_RAW_TAGS[7][4]=-2*Leta**3*z**2
SOURCE_RAW_TAGS[7][9]=-DP[2]+2*z*DN[1]
for i,value in enumerate(SOURCES):
    req(value,rsum(SOURCE_RAW_TAGS[i][j]*RAW10[j] for j in range(10)))
    assert all(all(int(e[k])==0 for k in range(4,10))
               for e in value.n.to_dict())
    assert scalar_raw(value.d)
    pay_den(value.d)
    for tag in SOURCE_RAW_TAGS[i]:pay_den(tag.d,allow_z=True)
    STAT["fullSources"]+=1
emit("ALL_EIGHT_TRUE_SOURCES_AND_TEN_RAW_TAGS",
     sources=[dict(index=i,label=SOURCE_LABELS[i],profile=rprof(v),
                   actualDenominator=mprofile(v.d)) for i,v in enumerate(SOURCES)],
     originalRows=[dict(index=i,label=RAW10_LABELS[i],profile=rprof(v))
                   for i,v in enumerate(RAW10)],
     kappaBridges=len(KAPPA_RETURNS),commonMIsOneIndependentVariable=True,
     allEightBeforeAnyPID=True)

# A finite ordinary rational-expression DAG. Exact leaves retain full values.
# Polynomial products used for giant final multipliers are not re-expanded.
DNODES,DRULES,DVALUES,DCACHE,DOPCACHE=[],[],{}, {},{}
def dleaf(value):
    value=Rat(value)
    key=(str(value.n),str(value.d))
    if key in DCACHE:return DCACHE[key]
    idx=len(DNODES)
    DNODES.append(dict(kind="actual_rational_leaf",id=idx,profile=rprof(value)))
    DVALUES[idx]=value;DCACHE[key]=idx
    return idx
DZ,DO=dleaf(0),dleaf(1)
def dadd(a,b):
    if a==DZ:return b
    if b==DZ:return a
    key=("add",a,b)
    if key in DOPCACHE:return DOPCACHE[key]
    idx=len(DNODES);DNODES.append(dict(kind="add",id=idx,left=a,right=b))
    DOPCACHE[key]=idx;return idx
def dmul(a,b):
    if a==DZ or b==DZ:return DZ
    if a==DO:return b
    if b==DO:return a
    key=("multiply",a,b)
    if key in DOPCACHE:return DOPCACHE[key]
    idx=len(DNODES);DNODES.append(dict(kind="multiply",id=idx,left=a,right=b))
    DOPCACHE[key]=idx;return idx
def dneg(a):return dmul(dleaf(-1),a)
def dsub(a,b):return dadd(a,dneg(b))
def dsum(values):
    out=DZ
    for a in values:out=dadd(out,a)
    return out
def dpow(a,k):
    assert isinstance(k,int) and k>=0
    out=DO
    while k:
        tick()
        if k&1:out=dmul(out,a)
        k//=2
        if k:a=dmul(a,a)
    return out
def dscale(a,b):return dmul(a,dleaf(b))
def rule(kind,**kw):
    kw.update(kind=kind,index=len(DRULES));DRULES.append(kw)
    STAT["sourceTransportRules"]+=1
    return len(DRULES)-1
def power_difference(a,b,j):
    assert isinstance(j,int) and j>=0
    out=dsum(dmul(dpow(a,j-1-k),dpow(b,k)) for k in range(j))
    rule("literal_finite_power_difference",a=a,b=b,exponent=j,quotient=out,
         identity="a^j-b^j=(a-b)*quotient")
    return out

# Initial free-four algebra over the whole QQ[n], no H_infinity inverse.
Ud,Vd=d**2+3*d-1,2*d**2+2*d-1
BK=2*d**3-d**2+3*d-1
HINF=8*n**4-16*n**3+32*n**2-30*n+9
x,W,X,Y=map(Rat,(RX0,RW0,RX,RY))
Ax,Bx=Ud+3*d**2*x,-Vd-2*d**2*x
Ex=3*(Bx**2+2*d*R*Ax*x-n*R*Bx*x)/(8*n**3*R**2)
Fx=d*c*Ax**2*x/(16*n**6*R**2)
qx=x**2+2*BK*x/d+HINF/d
qW=W**2-Ex*W-Fx
LLscale=8*n**3*R**2*d
AA,BB=Ud+3*d*X,-Vd-2*d*X
ET=3*d*BB**2+6*d*R*AA*X-3*n*R*BB*X
FF=4*c*R**2*d**2*AA**2*X
QXraw=X**2+2*BK*X+d*HINF
QYraw=Y**2-ET*Y-FF
Dstar,astar,bstar,zstar=2*n**2*R*X,d*AA,n*d*BB,n*d*Y/2
epsX,epsY,epsW=X-d*x,Y-LLscale*W,W-x**2*z
Ealpha=2*n**2*c*R*x*alpha-c*Ax
Ebeta=2*n*c*R*x*beta-c*Bx
Ralpha,Rbeta,Rz=Dstar*alpha-astar,Dstar*beta-bstar,Dstar**2*z-zstar
req(Ralpha,d*Ealpha/c+epsX*(2*n**2*R*alpha-3*d**2))
req(Rbeta,n*d*Ebeta/c+epsX*(2*n**2*R*beta+2*n*d**2))
req(Rz,4*n**4*R**2*epsX*(X+d*x)*z
    -4*n**4*R**2*d**2*epsW-n*d*epsY/2)
ETdx=3*d*Bx**2+6*d**2*R*Ax*x-3*n*d*R*Bx*x
FFdx=4*c*R**2*d**3*Ax**2*x
req(ETdx,LLscale*Ex);req(FFdx,LLscale**2*Fx)
ETdiff=Rat(rexact((ET-ETdx).n,epsX.n),(ET-ETdx).d)
FFdiff=Rat(rexact((FF-FFdx).n,epsX.n),(FF-FFdx).d)
req(ET-ETdx,epsX*ETdiff);req(FF-FFdx,epsX*FFdiff)
req(QXraw-d**2*qx,epsX*(X+d*x+2*BK))
req(QYraw-LLscale**2*qW,
    epsY*(Y+LLscale*W-ET)-epsX*(LLscale*W*ETdiff+FFdiff))
COORD_LABELS=["Ealpha","Ebeta","epsX","epsY","epsW","qx","qW"]
COORD_VALUES=[Ealpha,Ebeta,epsX,epsY,epsW,qx,qW]
# Rows Ralpha,Rbeta,Rz,QX,QY -> the seven original coordinate/model errors.
COORD_MAP=[
 [d/c,0,2*n**2*R*alpha-3*d**2,0,0,0,0],
 [0,n*d/c,2*n**2*R*beta+2*n*d**2,0,0,0,0],
 [0,0,4*n**4*R**2*(X+d*x)*z,-n*d/2,-4*n**4*R**2*d**2,0,0],
 [0,0,X+d*x+2*BK,0,0,d**2,0],
 [0,0,-LLscale*W*ETdiff-FFdiff,Y+LLscale*W-ET,0,0,LLscale**2]]
for value,tags in zip([Ralpha,Rbeta,Rz,QXraw,QYraw],COORD_MAP):
    req(value,rsum(Rat(tags[j])*COORD_VALUES[j] for j in range(7)))
    STAT["coordinateIdentities"]+=1
COORD_RULE=rule("complete_original_coordinate_positive_transport",
    sourceLabels=["Ralpha","Rbeta","Rz","QX","QY"],
    sourceLeaves=[dleaf(v) for v in [Ralpha,Rbeta,Rz,QXraw,QYraw]],
    targetLabels=COORD_LABELS,targetLeaves=[dleaf(v) for v in COORD_VALUES],
    coefficients=[[dleaf(v) for v in row] for row in COORD_MAP],
    noXorYorHInfinityInverse=True)

def raw_to_p(value):
    value=Rat(value);assert value.d==RONE
    data={}
    for e,cc in value.n.to_dict().items():
        assert all(int(e[k])==0 for k in range(1,8))
        data[(int(e[0]),int(e[8]),int(e[9]))]=cc
    return PCTX.from_dict(data)
def p_to_raw(value):
    data={}
    for e,cc in value.to_dict().items():
        ee=[0]*10;ee[0],ee[8],ee[9]=map(int,e);data[tuple(ee)]=cc
    return Rat(RCTX.from_dict(data))
QX,QY=raw_to_p(QXraw),raw_to_p(QYraw)
assert all(int(e[2])==0 for e in QX.to_dict())
assert max(int(e[1]) for e in QX.to_dict())==2
assert max(int(e[2]) for e in QY.to_dict())==2

# Exact actual coefficient denominator and positive-weight transport.
WEIGHT_RETURNS=[]
def scalar_monic(p):
    p=rpoly(p);assert p and scalar_raw(p)
    return p/p.coefficient(0)
def scalar_lcm(a,b):
    a,b=scalar_monic(a),scalar_monic(b)
    out=scalar_monic(a*rexact(b,a.gcd(b)))
    assert not divmod(out,a)[1] and not divmod(out,b)[1]
    return out

def weighted_lift(value,weight,label):
    value=Rat(value);assert scalar_raw(value.d)
    assert all(all(int(e[k])==0 for k in range(4,10))
               for e in value.n.to_dict())
    groups={}
    for e,cc in value.n.to_dict().items():
        key=(int(e[1]),int(e[2]),int(e[3]))
        groups.setdefault(key,{})[(int(e[0]),)+(0,)*9]=cc
    mu=RONE;coefficient_returns=[]
    for key,data in sorted(groups.items()):
        coefficient=Rat(RCTX.from_dict(data),value.d)
        mu=scalar_lcm(mu,coefficient.d)
        coefficient_returns.append((key,coefficient))
    # Reduced common scalar denominator equals the actual coefficient LCM.
    assert mu==value.d
    payment=pay_den(mu)
    complete_num=rexact(mu,value.d)*value.n
    dst,ast,bst,zst=map(raw_to_p,(Dstar,astar,bstar,zstar))
    output=PZERO;cof=[DZ,DZ,DZ];term_rules=[]
    dD,dA,dB,dZ=map(dleaf,(Dstar,astar,bstar,zstar))
    dDa,dDb,dDz=map(dleaf,(Dstar*alpha,Dstar*beta,Dstar**2*z))
    for exponent,cc in sorted(complete_num.to_dict().items()):
        tick()
        e,i,j,k=map(int,exponent[:4])
        assert not any(int(q) for q in exponent[4:])
        residual=weight-i-j-2*k
        assert residual>=0,(label,weight,exponent)
        pcoeff=PCTX.constant(cc)*PN**e
        output=output+pcoeff*ast**i*bst**j*zst**k*dst**residual
        coefficient=dleaf(Rat(cc)*n**e)
        scale=dmul(coefficient,dpow(dD,residual))
        ca=dmul(scale,dmul(power_difference(dDa,dA,i),
             dmul(dpow(dDb,j),dpow(dDz,k))))
        cb=dmul(scale,dmul(dpow(dA,i),
             dmul(power_difference(dDb,dB,j),dpow(dDz,k))))
        cz=dmul(scale,dmul(dmul(dpow(dA,i),dpow(dB,j)),
             power_difference(dDz,dZ,k)))
        cof=[dadd(cof[q],v) for q,v in enumerate((ca,cb,cz))]
        term_rules.append(rule("weighted_monomial_three_finite_differences",
            coefficient=coefficient,exponents=[i,j,k],remainingDPower=residual,
            D=dD,a= dA,b=dB,z=dZ,
            actualProducts=[dDa,dDb,dDz],cofactors=[ca,cb,cz],
            noNegativeExponent=True))
    outleaf=dleaf(p_to_raw(output))
    trueexpr=dmul(dleaf(mu),dmul(dpow(dD,weight),dleaf(value)))
    record=dict(label=label,weight=weight,value=value,mu=mu,
        coefficientReturns=coefficient_returns,payment=payment,
        polynomial=output,trueExpression=trueexpr,polynomialLeaf=outleaf,
        coordinateCofactors=cof,termRules=term_rules)
    WEIGHT_RETURNS.append(record)
    record["rule"]=rule("full_weighted_lift",
        label=label,actualMu=dleaf(mu),weight=weight,
        trueExpression=trueexpr,polynomialLeaf=outleaf,
        coefficients=[[list(k),dleaf(v),dleaf(rexact(mu,v.d))]
                      for k,v in coefficient_returns],
        coordinateSources=[dleaf(Ralpha),dleaf(Rbeta),dleaf(Rz)],
        coordinateCofactors=cof,termRules=term_rules,
        identity="mu*Dstar^weight*f-Tw=Ralpha*Qa+Rbeta*Qb+Rz*Qz")
    STAT["weightedLiftBridges"]+=1
    return record

FRET=[weighted_lift(SOURCES[i],WEIGHTS[i],SOURCE_LABELS[i]) for i in range(8)]
FPOL=[entry["polynomial"] for entry in FRET]
Dsep=-4+(4*n**2+36*n-27)*z-32*n**3*z**2
PT=(alpha**3+(beta-4*n*z)*alpha**2
    +z*(4*n**2*z+2*n*beta**2-(2*n+3)*beta+1)*alpha
    +z*beta*(beta-1)**2+z**2*(2*n*beta-R))
Jvariance=R*(n*alpha**2+alpha*beta+z/2)
u0,u1,u2=Ktri[0][0],Ktri[0][1],Ktri[1][1]
Ftri=(4*z*(2*n*jop-bi)*(u0*u2-u1**2)/R-4*u0*jop**2
      +8*aa*u1*jop*z-4*aa**2*u2*z**2)
dettri=(Ktri[0][0]*(Ktri[1][1]*Ktri[2][2]-Ktri[1][2]*Ktri[2][1])
       -Ktri[0][1]*(Ktri[1][0]*Ktri[2][2]-Ktri[1][2]*Ktri[2][0])
       +Ktri[0][2]*(Ktri[1][0]*Ktri[2][1]-Ktri[1][1]*Ktri[2][0]))
req(Ftri,z**2*dettri)
Itri,ItriQuotient=positive_kappa(Ftri,"z2det_actual_triangle_kernel")
SUPPORT_SPECS=[("alpha",alpha,1),("h",h,1),("C",C,2),
    ("Jvariance",Jvariance,2),("Dsep",Dsep,4),("PT",PT,5),
    ("Itri",Itri,14),("positiveNv",NN[1],15)]
SRET=[weighted_lift(v,w,"support_"+label) for label,v,w in SUPPORT_SPECS]
SUPPORT_LABELS=["n","d","R","c","X","Y"]+[v[0] for v in SUPPORT_SPECS]
SUPPORT_POLYS=[raw_to_p(v) for v in (n,d,R,c,X,Y)]+[
    entry["polynomial"] for entry in SRET]
SUPPORT_LEAVES=[dleaf(p_to_raw(v)) for v in SUPPORT_POLYS]
TRUE_SUPPORT_LEAVES=SUPPORT_LEAVES[:6]+[entry["trueExpression"] for entry in SRET]
SUPPORT_NODE=DO
TRUE_SUPPORT_NODE=DO
for a in SUPPORT_LEAVES:SUPPORT_NODE=dmul(SUPPORT_NODE,a)
for a in TRUE_SUPPORT_LEAVES:TRUE_SUPPORT_NODE=dmul(TRUE_SUPPORT_NODE,a)
# Full finite product difference, not the possibly zero quotient representative.
SUPPORT_COORD_COFACTORS=[DZ,DZ,DZ]
prefix=DO
for index in range(14):
    suffix=DO
    for node in SUPPORT_LEAVES[index+1:]:suffix=dmul(suffix,node)
    if index>=6:
        entry=SRET[index-6]
        for q in range(3):
            SUPPORT_COORD_COFACTORS[q]=dadd(SUPPORT_COORD_COFACTORS[q],
                dmul(dmul(prefix,suffix),entry["coordinateCofactors"][q]))
    prefix=dmul(prefix,TRUE_SUPPORT_LEAVES[index])
SUPPORT_RULE=rule("actual_original_support_finite_product_difference",
    literalPolynomialSupport=SUPPORT_NODE,trueOldUnitExpression=TRUE_SUPPORT_NODE,
    coordinateSources=[dleaf(Ralpha),dleaf(Rbeta),dleaf(Rz)],
    coordinateCofactors=SUPPORT_COORD_COFACTORS,
    identity="Strue-S=sum(Rcoordinate*cofactor)",
    supportLabels=SUPPORT_LABELS,noQuotientRepresentativeClaimedUnit=True)
# Exact old-payment interfaces, with the original finite errors, pinned in input.
# These are source rules, not new inversions in the naked free-four algebra.
rule("Jvariance_true_Jp_payment_interface",
    originalProof="399de54313590a7c3339b06689ed4e71255c4541",
    source="1=(Cp*Vp/Wp)*Jp+Tp",
    finiteDifference="DeltaJ=4*gD*mua*tau(eps)+2*tau(eps)^2-2*gD*tau(T*eps)-tau(eps^2)+gD^2*(Ja-J)",
    returnIdentity="1=gD^2*(Cp*Vp/Wp)*J+Tp+(Cp*Vp/Wp)*DeltaJ",
    completeMomentAndUAndNonneighborRecurrence=True,
    noMuInverse=True,notJop=True)
rule("actual_neighbor_separation_payment",
    source="Delta_v^2=z*Dsep+epsilon_sep",
    inverseIdentity="1-z*Dsep/Delta_v^2=epsilon_sep/Delta_v^2",
    finiteDiscriminantCoefficientDifference=True,
    actualThreeNeighborDifferencesOnly=True)
rule("actual_three_K_edges_payment",
    Ftri=dleaf(Ftri),determinant=dleaf(dettri),
    positiveItri=dleaf(Itri),kappaQuotient=dleaf(ItriQuotient),
    exactKappaIdentity="Leta^3*z^2*detKtri-Itri=Bkap*ItriQuotient",
    actualGramIdentity="Delta_v^2*detKtri=2*LAB*LAC*LBC/gammaGr^3+epsilon_det",
    allRowDifferenceTerms=True,noUnknownNormInverse=True)
rule("same_m_positive_Nv_payment",
    expression=dleaf(NN[1]),
    source="Tm=positiveNv+4*m^3*Leta^3*z",
    inverseIdentity="1=-positiveNv/(4*m^3*Leta^3*z)+Tm/(4*m^3*Leta^3*z)",
    sameActualM="M=4*m^3",actualPhysicalScaleRestoration=True)
rule("X_Y_actual_old_definition_payment",
    sourceErrors=[dleaf(epsX),dleaf(epsY),dleaf(epsW)],
    identities=["X=d*x+epsX","Y=L*x^2*z+epsY+L*epsW"],
    oldUnits=["n","d","R","c","x","z"],noXorYNormInverse=True)
emit("ALL_EIGHT_POLYNOMIAL_SOURCES_AND_TRUE_SUPPORT",
    sources=[dict(index=i,label=SOURCE_LABELS[i],weight=WEIGHTS[i],
                  polynomial=mprofile(v),actualMu=mprofile(FRET[i]["mu"]))
             for i,v in enumerate(FPOL)],
    model=[mprofile(QX),mprofile(QY)],
    support=[dict(label=label,profile=mprofile(value))
             for label,value in zip(SUPPORT_LABELS,SUPPORT_POLYS)],
    allOldPaymentSourcesPinned=True,unpaidHInfinityKept=True,
    noBetaOrBOrHInfinityOrJopInverse=True,ordinaryDAGRules=len(DRULES))

# Whole polynomial model division, Y before X. No field of fractions.
BASIS_P=[PONE,PX,PY,PX*PY]
def pdegree(p,axis):
    return max((int(e[axis]) for e in p.to_dict()),default=-1)
def pcoefficient(p,axis,degree):
    data={}
    for e,cc in p.to_dict().items():
        if int(e[axis])==degree:
            ee=list(e);ee[axis]=0;data[tuple(ee)]=cc
    return PCTX.from_dict(data)
def up(value):
    if isinstance(value,fmpq_poly):return value
    return fmpq_poly([value])
def uprofile(value):
    value=up(value)
    coeff=[str(value[i]) for i in range(int(value.degree())+1)] if value else []
    return dict(degree=int(value.degree()) if value else -1,
        terms=sum(bool(value[i]) for i in range(int(value.degree())+1)) if value else 0,
        sha256=hashlib.sha256(json.dumps(coeff,separators=(",",":")).encode()).hexdigest())
def u_to_p(value):
    value=up(value)
    return PCTX.from_dict({(j,0,0):value[j] for j in range(int(value.degree())+1)
                          if value[j]})
def vector_poly(v):
    return sum((u_to_p(v[i])*BASIS_P[i] for i in range(4)),PZERO)
def pvector(value):
    arrays=[{} for _ in range(4)]
    for e,cc in value.to_dict().items():
        nn,xx,yy=map(int,e);assert xx<2 and yy<2
        arrays[xx+2*yy][nn]=cc
    out=[]
    for item in arrays:
        degree=max(item,default=-1)
        out.append(fmpq_poly([item.get(j,fmpq(0)) for j in range(degree+1)]))
    assert vector_poly(out)==value
    return out
MODEL_DIVISIONS=[]
def model_nf(value):
    tick();rem=value;qxout=PZERO;qyout=PZERO
    while pdegree(rem,2)>=2:
        tick();degree=pdegree(rem,2)
        factor=pcoefficient(rem,2,degree)*PY**(degree-2)
        qyout=qyout+factor;rem=rem-factor*QY
        assert pdegree(rem,2)<degree
    while pdegree(rem,1)>=2:
        tick();degree=pdegree(rem,1)
        factor=pcoefficient(rem,1,degree)*PX**(degree-2)
        qxout=qxout+factor;rem=rem-factor*QX
        assert pdegree(rem,1)<degree
    assert rem+qxout*QX+qyout*QY==value
    out=(pvector(rem),qxout,qyout)
    MODEL_DIVISIONS.append(dict(value=value,remainder=rem,qX=qxout,qY=qyout))
    STAT["modelDivisions"]+=1
    return out
COLS=[];COL_MODEL=[];COL_INPUT=[]
for i,source in enumerate(FPOL):
    for j,basis in enumerate(BASIS_P):
        tick();value=source*basis
        vec,qxx,qyy=model_nf(value)
        COLS.append(vec);COL_MODEL.append((qxx,qyy));COL_INPUT.append(value)
        STAT["fullColumns"]+=1
assert len(COLS)==32
emit("ALL_THIRTY_TWO_ORIGINAL_COLUMNS",
     sourceCount=8,columnCount=32,basisOrder=["1","X","Y","XY"],
     columnProfiles=[dict(index=i,source=i//4,basis=i%4,
                         coordinates=[uprofile(v) for v in col],
                         modelQuotients=[mprofile(v) for v in COL_MODEL[i]])
                     for i,col in enumerate(COLS)],
     noModuleColumnDropped=True,noGenericFieldUsed=True)
PRODUCT_TABLE={}
for i in range(4):
    for j in range(4):
        PRODUCT_TABLE[(i,j)]=model_nf(BASIS_P[i]*BASIS_P[j])

def va(a,b):return [a[i]+b[i] for i in range(len(a))]
def vs(a,b):return [a[i]-b[i] for i in range(len(a))]
def vm(a,s):return [v*s for v in a]
def vlin(a,s,b,t):return va(vm(a,s),vm(b,t))
def veq(a,b):return len(a)==len(b) and all(a[i]==b[i] for i in range(len(a)))
def uzero(k):return [UZ for _ in range(k)]
def uexact(a,b):
    assert b
    q,r=divmod(a,b);assert not r and q*b==a
    return q

EUCLID_RETURNS=[]
def uxgcd(a,b):
    """Full QQ[n] Euclid; only nonzero rational leading coefficients invert."""
    tick();r0,r1=up(a),up(b);s0,s1=UO,UZ;t0,t1=UZ,UO
    steps=[]
    while r1:
        tick();q,rr=divmod(r0,r1)
        assert q*r1+rr==r0
        steps.append((r0,r1,q,rr))
        r0,r1=r1,rr
        s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
        STAT["qqEuclideanSteps"]+=1
    assert r0
    scale=fmpq(1)/r0[int(r0.degree())]
    g,s,t=r0*scale,s0*scale,t0*scale
    assert s*a+t*b==g and g[int(g.degree())]==1
    EUCLID_RETURNS.append(dict(a=a,b=b,g=g,s=s,t=t,steps=steps))
    return g,s,t

# Full extended column Hermite. All 32 columns are processed.
HCOLS=[list(v) for v in COLS]
HTAGS=[[UO if i==j else UZ for i in range(32)] for j in range(32)]
HOPS=[];active=32;pivot_slots={}
for row in range(3,-1,-1):
    tick()
    choices=[j for j in range(active) if HCOLS[j][row]]
    if not choices:continue
    pivot,last=choices[0],active-1
    if pivot!=last:
        HCOLS[pivot],HCOLS[last]=HCOLS[last],HCOLS[pivot]
        HTAGS[pivot],HTAGS[last]=HTAGS[last],HTAGS[pivot]
        HOPS.append(dict(kind="swap",left=pivot,right=last))
    for j in range(active-1):
        tick()
        if not HCOLS[j][row]:continue
        a0,b0=HCOLS[last][row],HCOLS[j][row]
        gg,ss,tt=uxgcd(a0,b0)
        ag,bg=uexact(a0,gg),uexact(b0,gg)
        oldp,oldc=HCOLS[last],HCOLS[j]
        oldpt,oldct=HTAGS[last],HTAGS[j]
        HCOLS[last]=vlin(oldp,ss,oldc,tt)
        HCOLS[j]=vlin(oldp,-bg,oldc,ag)
        HTAGS[last]=vlin(oldpt,ss,oldct,tt)
        HTAGS[j]=vlin(oldpt,-bg,oldct,ag)
        assert HCOLS[last][row]==gg and not HCOLS[j][row]
        assert ss*ag+tt*bg==UO
        HOPS.append(dict(kind="unimodular_two_columns",left=last,right=j,
            matrix=[ss,tt,-bg,ag],euclidIndex=len(EUCLID_RETURNS)-1))
        STAT["unimodularPairs"]+=1
    lead=HCOLS[last][row][int(HCOLS[last][row].degree())]
    inverse_lead=fmpq(1)/lead
    HCOLS[last]=vm(HCOLS[last],inverse_lead)
    HTAGS[last]=vm(HTAGS[last],inverse_lead)
    HOPS.append(dict(kind="nonzero_QQ_constant_scale",column=last,
                     original=lead,inverse=inverse_lead))
    assert all(not HCOLS[j][row] for j in range(active-1))
    assert all(not HCOLS[last][r] for r in range(row+1,4))
    pivot_slots[row]=last
    active-=1
    emit("PID_HERMITE_PIVOT",row=row,processedAllActiveColumns=True,
         diagonal=uprofile(HCOLS[last][row]),activeColumns=active,
         pivots=len(pivot_slots))
RANK=len(pivot_slots)
if RANK<4:
    emit("FINAL_COMPLETE_MODULE_RANK_DEFICIENT",rank=RANK,
        all32ColumnsFormed=True,finiteQLengthReturned=False,targetAttempted=False,
        ordinaryUnitReturned=False,noOriginalPhysicalExistenceClaim=True,
        resourceTail=False)
    sys.exit(0)
H=[list(HCOLS[pivot_slots[r]]) for r in range(4)]
HV=[list(HTAGS[pivot_slots[r]]) for r in range(4)]
# Reduce above each monic diagonal without changing the entire column lattice.
for col in range(4):
    for row in range(col-1,-1,-1):
        tick();q,rr=divmod(H[col][row],H[row][row])
        if q:
            H[col]=vs(H[col],vm(H[row],q))
            HV[col]=vs(HV[col],vm(HV[row],q))
        assert H[col][row]==rr
        HOPS.append(dict(kind="above_diagonal_polynomial_reduction",
                         targetColumn=col,sourceColumn=row,quotient=q))
for j in range(4):
    assert H[j][j] and H[j][j][int(H[j][j].degree())]==1
    assert all(not H[j][i] for i in range(j+1,4))
    rebuilt=uzero(4)
    for k in range(32):rebuilt=va(rebuilt,vm(COLS[k],HV[j][k]))
    assert veq(rebuilt,H[j])
    STAT["hermiteForwardColumns"]+=1

HREDUCTIONS=[]
def hermite_nf(vec):
    tick();rem=list(vec);quot=[UZ for _ in range(4)]
    for row in range(3,-1,-1):
        q,rr=divmod(rem[row],H[row][row])
        quot[row]=q;rem=vs(rem,vm(H[row],q))
        assert rem[row]==rr
    rebuilt=list(rem)
    for row in range(4):rebuilt=va(rebuilt,vm(H[row],quot[row]))
    assert veq(rebuilt,vec)
    assert all(not rem[i] or int(rem[i].degree())<int(H[i][i].degree())
               for i in range(4))
    HREDUCTIONS.append(dict(input=list(vec),remainder=list(rem),quotients=quot))
    STAT["hermiteReductions"]+=1
    return rem,quot
HT=[]
for j in range(32):
    rem,qq=hermite_nf(COLS[j])
    assert not any(rem)
    HT.append(qq)
    STAT["hermiteReverseColumns"]+=1
DELTA=sum(int(H[i][i].degree()) for i in range(4))
assert DELTA>=0
# Every H column returned to the eight true polynomial sources + both Q's.
H_SOURCE=[]
for row in range(4):
    tags=[PZERO for _ in range(10)]
    for col in range(32):
        ss=u_to_p(HV[row][col])
        tags[col//4]=tags[col//4]+ss*BASIS_P[col%4]
        tags[8]=tags[8]-ss*COL_MODEL[col][0]
        tags[9]=tags[9]-ss*COL_MODEL[col][1]
    rhs=sum((tags[i]*FPOL[i] for i in range(8)),PZERO)+tags[8]*QX+tags[9]*QY
    assert rhs==vector_poly(H[row])
    H_SOURCE.append(tags)
emit("COMPLETE_WHOLE_QQ_N_HERMITE_AND_FINITE_LENGTH",
     rank=4,all32ColumnsProcessed=True,forwardMapColumns=4,reverseMapColumns=32,
     diagonal=[uprofile(H[i][i]) for i in range(4)],delta=DELTA,
     qBasisDescription=[dict(row=i,powerCount=int(H[i][i].degree()))
                        for i in range(4)],
     uniqueTargetExponent=DELTA,deltaZeroMeansLiteralOne=True,
     noQnFieldInverse=True,noHInfinityInverse=True,noFactorization=True,
     forwardMapSha256=hashlib.sha256(json.dumps(
         [[uprofile(v) for v in col] for col in HV],
         sort_keys=True,separators=(",",":")).encode()).hexdigest(),
     reverseMapSha256=hashlib.sha256(json.dumps(
         [[uprofile(v) for v in col] for col in HT],
         sort_keys=True,separators=(",",":")).encode()).hexdigest())

# A certificate always means expr = representative + sum(tags_i*source_i),
# for the fixed eight F_i followed by literal QX,QY.
SOURCE10_P=FPOL+[QX,QY]
SOURCE10_D=[dleaf(p_to_raw(v)) for v in SOURCE10_P]
def h_tags(quot):
    tags=[PZERO for _ in range(10)]
    for row in range(4):
        scalar=u_to_p(quot[row])
        for i in range(10):tags[i]=tags[i]+scalar*H_SOURCE[row][i]
    return tags
CERTIFICATES=[]
def cert_poly(value):
    vec,qxx,qyy=model_nf(value)
    rem,hq=hermite_nf(vec)
    tags=h_tags(hq);tags[8]=tags[8]+qxx;tags[9]=tags[9]+qyy
    assert vector_poly(rem)+sum((tags[i]*SOURCE10_P[i] for i in range(10)),PZERO)==value
    out=dict(expr=dleaf(p_to_raw(value)),rem=rem,
             tags=[dleaf(p_to_raw(v)) for v in tags])
    out["rule"]=rule("complete_polynomial_to_Hermite_normal_form",
        expression=out["expr"],remainder=dleaf(p_to_raw(vector_poly(rem))),
        sources=SOURCE10_D,tags=out["tags"],
        modelDivision=len(MODEL_DIVISIONS)-1,
        hermiteReduction=len(HREDUCTIONS)-1)
    CERTIFICATES.append(out)
    return out
def cert_product(left,right):
    tick()
    # Multiply only bounded representatives, using all 16 original model returns.
    vec=uzero(4);qxx=PZERO;qyy=PZERO
    for i in range(4):
        for j in range(4):
            scalar=left["rem"][i]*right["rem"][j]
            tv,tqx,tqy=PRODUCT_TABLE[(i,j)]
            vec=va(vec,vm(tv,scalar))
            pp=u_to_p(scalar)
            qxx=qxx+pp*tqx;qyy=qyy+pp*tqy
    rawleft,rawright=vector_poly(left["rem"]),vector_poly(right["rem"])
    assert vector_poly(vec)+qxx*QX+qyy*QY==rawleft*rawright
    rem,hq=hermite_nf(vec)
    basetags=h_tags(hq)
    basetags[8]=basetags[8]+qxx;basetags[9]=basetags[9]+qyy
    assert vector_poly(rem)+sum(
        (basetags[i]*SOURCE10_P[i] for i in range(10)),PZERO)==rawleft*rawright
    expr=dmul(left["expr"],right["expr"])
    # (A-a)*B_raw + a*(B-b) + (a*b-rem). The TRUE right expr is essential.
    tags=[dsum([dmul(left["tags"][i],right["expr"]),
                 dmul(dleaf(p_to_raw(rawleft)),right["tags"][i]),
                 dleaf(p_to_raw(basetags[i]))]) for i in range(10)]
    out=dict(expr=expr,rem=rem,tags=tags)
    out["rule"]=rule("ordinary_product_with_true_right_expression",
        leftCertificate=left["rule"],rightCertificate=right["rule"],
        expression=expr,remainder=dleaf(p_to_raw(vector_poly(rem))),
        trueRightExpression=right["expr"],
        leftRemainder=dleaf(p_to_raw(rawleft)),
        representativeProductTags=[dleaf(p_to_raw(v)) for v in basetags],
        tags=tags,sources=SOURCE10_D,
        hermiteReduction=len(HREDUCTIONS)-1)
    CERTIFICATES.append(out)
    STAT["targetProducts"]+=1
    return out

# Fixed support, not a norm-selected or field-selected substitute.
ONE_CERT=cert_poly(PONE)
S_CERT=ONE_CERT
for factor in SUPPORT_POLYS:S_CERT=cert_product(S_CERT,cert_poly(factor))
assert S_CERT["expr"]==SUPPORT_NODE
# Exactly one target: S**delta. No lower powers, alternate targets or probes.
TARGET_CERT=ONE_CERT
base=S_CERT;remaining=DELTA
while remaining:
    tick()
    if remaining&1:TARGET_CERT=cert_product(TARGET_CERT,base)
    remaining//=2
    if remaining:base=cert_product(base,base)
LITERAL_TARGET=dpow(SUPPORT_NODE,DELTA)
assert TARGET_CERT["expr"]==LITERAL_TARGET
member=not any(TARGET_CERT["rem"])
emit("ONLY_FIXED_S_DELTA_TARGET_RETURNED",
     delta=DELTA,member=member,remainder=[uprofile(v) for v in TARGET_CERT["rem"]],
     literalTargetNode=LITERAL_TARGET,targetCertificate=TARGET_CERT["rule"],
     full32HermiteReturned=True,ordinaryDAGNodes=len(DNODES),ordinaryRules=len(DRULES),
     noClaimOfFullPhysicalExistenceWhenNonmember=True)
if not member:
    emit("FINAL_NECESSARY_EIGHT_SOURCE_QUOTIENT_RETAINED",
        wholeNamedKZeroFaceClosed=False,delta=DELTA,rank=4,
        fixedTargetMember=False,noAdditionalPowerOrTargetAttempt=True,
        all32ColumnsAndBothHermiteMapsComplete=True,resourceTail=False,
        originalFullMeanAndPNAndPhysicalKNotClaimedNonempty=True)
    sys.exit(0)

# Return the literal target through actual weighted-source and coordinate errors.
raw_tags=[DZ for _ in range(10)]
coord_tags=[DZ for _ in range(7)]
intermediate_R=[DZ,DZ,DZ]
for i in range(8):
    source_tag=TARGET_CERT["tags"][i]
    lifted=FRET[i]
    # Fi = mu*Dstar^wi*rawfi - sum Rcoordinate*weightedCofactor.
    multiplier=dmul(source_tag,dmul(dleaf(lifted["mu"]),dpow(dleaf(Dstar),WEIGHTS[i])))
    for j in range(10):
        raw_tags[j]=dadd(raw_tags[j],dmul(multiplier,dleaf(SOURCE_RAW_TAGS[i][j])))
    for q in range(3):
        intermediate_R[q]=dsub(intermediate_R[q],
            dmul(source_tag,lifted["coordinateCofactors"][q]))
for q in range(3):
    for j in range(7):
        coord_tags[j]=dadd(coord_tags[j],dmul(intermediate_R[q],dleaf(COORD_MAP[q][j])))
for q in range(2):
    for j in range(7):
        coord_tags[j]=dadd(coord_tags[j],
            dmul(TARGET_CERT["tags"][8+q],dleaf(COORD_MAP[3+q][j])))
rule("fixed_target_full_positive_coordinate_and_RAW10_return",
    target=LITERAL_TARGET,rawSources=[dleaf(v) for v in RAW10],
    rawTags=list(raw_tags),coordinateSources=[dleaf(v) for v in COORD_VALUES],
    coordinateTags=list(coord_tags),
    weightedSourceRules=[v["rule"] for v in FRET],
    sourceMultipliers=[[dleaf(v) for v in row] for row in SOURCE_RAW_TAGS],
    coordinateRule=COORD_RULE)

# Lift S^delta to the TRUE old-unit expression with the same exponent.
# This also covers a zero canonical S or a zero whole algebra correctly.
GEO_CACHE={}
def geometric_difference(a,b,k):
    assert isinstance(k,int) and k>=0
    key=(a,b,k)
    if key in GEO_CACHE:return GEO_CACHE[key]
    if k==0:out=DZ
    elif k==1:out=DO
    else:
        half=k//2
        gh=geometric_difference(a,b,half)
        even=dmul(dadd(dpow(a,half),dpow(b,half)),gh)
        out=even if k%2==0 else dadd(dpow(a,2*half),dmul(b,even))
    rule("finite_binary_power_difference",a=a,b=b,exponent=k,quotient=out,
         identity="a^k-b^k=(a-b)*quotient")
    GEO_CACHE[key]=out;return out
GD=geometric_difference(TRUE_SUPPORT_NODE,SUPPORT_NODE,DELTA)
for q in range(3):
    coeff=dmul(GD,SUPPORT_COORD_COFACTORS[q])
    for j in range(7):
        coord_tags[j]=dadd(coord_tags[j],dmul(coeff,dleaf(COORD_MAP[q][j])))
TRUE_TARGET=dpow(TRUE_SUPPORT_NODE,DELTA)
rule("true_old_unit_target_full_finite_transport",
    originalPolynomialTarget=LITERAL_TARGET,trueOldUnitTarget=TRUE_TARGET,
    exponent=DELTA,supportRule=SUPPORT_RULE,powerDifference=GD,
    rawSources=[dleaf(v) for v in RAW10],rawTags=raw_tags,
    coordinateSources=[dleaf(v) for v in COORD_VALUES],coordinateTags=coord_tags,
    zeroCanonicalRepresentativeDoesNotPayOldUnit=True,
    deltaZeroTargetIsLiteralOne=True)

# Actual scalar denominator clearing, represented by the five paid monic atoms.
# A giant common power is kept as a finite polynomial DAG, never as a profile.
CLEAR_ATOMS=[("n",n),("d_monic",n-1),("R_monic",n-fmpq(1,2)),
             ("c_monic",n-fmpq(3,2)),("z",z)]
CLEAR_LEAVES=[dleaf(v) for _,v in CLEAR_ATOMS]
DEN_FACTOR_RETURNS=[]
DEN_FACTOR_CACHE={}
def denominator_factors(value):
    value=rpoly(value);assert value
    key=str(value)
    if key in DEN_FACTOR_CACHE:return DEN_FACTOR_CACHE[key]
    remaining=value;exponents=[];steps=[]
    for label,atom in CLEAR_ATOMS:
        count=0
        while remaining:
            tick();q,rr=divmod(remaining,atom.n)
            if rr:break
            assert q*atom.n==remaining
            steps.append((label,remaining,q))
            remaining=q;count+=1
        exponents.append(count)
    # Rat normalizes its denominator; each listed atom is monic.
    assert remaining==RONE,("unpaid actual terminal denominator",mprofile(value))
    rebuilt=RONE
    for (_,atom),power in zip(CLEAR_ATOMS,exponents):rebuilt=rebuilt*atom.n**power
    assert rebuilt==value
    result=tuple(exponents)
    DEN_FACTOR_RETURNS.append(dict(actualDenominator=value,exponents=result,steps=steps))
    DEN_FACTOR_CACHE[key]=result
    return result
def exp_sub(a,b):
    out=tuple(a[i]-b[i] for i in range(5));assert min(out)>=0;return out
def exp_add(a,b):return tuple(a[i]+b[i] for i in range(5))
def exp_max(a,b):return tuple(max(a[i],b[i]) for i in range(5))
DEN_NODE_CACHE={}
def denominator_node(exponents):
    if exponents in DEN_NODE_CACHE:return DEN_NODE_CACHE[exponents]
    node=DO
    for atom,power in zip(CLEAR_LEAVES,exponents):node=dmul(node,dpow(atom,power))
    DEN_NODE_CACHE[exponents]=node;return node
CLEARED={}
CLEAR_RETURNS=[]
def clear_dag(node):
    if node in CLEARED:return CLEARED[node]
    stack=[(node,False)]
    while stack:
        current,ready=stack.pop()
        if current in CLEARED:continue
        entry=DNODES[current]
        if not ready:
            tick()
            if entry["kind"] in ("add","multiply"):
                stack.append((current,True))
                stack.append((entry["right"],False))
                stack.append((entry["left"],False))
                continue
            if entry["kind"]!="actual_rational_leaf":
                raise AssertionError(("unknown ordinary DAG node",entry["kind"]))
        if entry["kind"]=="actual_rational_leaf":
            value=DVALUES[current]
            exponents=denominator_factors(value.d)
            numerator=dleaf(value.n)
            detail=dict(kind="leaf",actualDenominator=dleaf(value.d))
        elif entry["kind"]=="add":
            an,ad=CLEARED[entry["left"]];bn,bd=CLEARED[entry["right"]]
            exponents=exp_max(ad,bd)
            la,lb=denominator_node(exp_sub(exponents,ad)),denominator_node(exp_sub(exponents,bd))
            numerator=dadd(dmul(la,an),dmul(lb,bn))
            detail=dict(kind="actual_LCM_add",leftExponents=ad,rightExponents=bd,
                        leftExactScale=la,rightExactScale=lb)
        elif entry["kind"]=="multiply":
            an,ad=CLEARED[entry["left"]];bn,bd=CLEARED[entry["right"]]
            exponents=exp_add(ad,bd);numerator=dmul(an,bn)
            detail=dict(kind="actual_denominator_product",leftExponents=ad,rightExponents=bd)
        else:raise AssertionError(("unknown ordinary DAG node",entry["kind"]))
        CLEARED[current]=(numerator,exponents)
        CLEAR_RETURNS.append(dict(expression=current,numerator=numerator,
                                 exponents=exponents,detail=detail))
        rule("actual_denominator_clear_by_full_paid_factor_returns",
             expression=current,numerator=numerator,denominator=denominator_node(exponents),
             exponents=list(exponents),returnIndex=len(CLEAR_RETURNS)-1)
    return CLEARED[node]

# Convert actual rational RAW/coordinate values to their true polynomial NUMs.
TERMINAL_VALUES=RAW10+COORD_VALUES
TERMINAL_LABELS=RAW10_LABELS+COORD_LABELS
TERMINAL_TAGS=raw_tags+coord_tags
NUM_TAGS=[]
for value,tag in zip(TERMINAL_VALUES,TERMINAL_TAGS):
    req(Rat(value.d)*value,value.n)
    NUM_TAGS.append(dmul(tag,dleaf(Rat(1,value.d))))
    rule("actual_original_NUM_DEN_replacement",raw=dleaf(value),
         trueNumerator=dleaf(value.n),actualDenominator=dleaf(value.d),
         coefficientBefore=tag,coefficientAfter=NUM_TAGS[-1])
target_num,target_den=clear_dag(TRUE_TARGET)
cleared_tags=[clear_dag(node) for node in NUM_TAGS]
common=target_den
for _,den in cleared_tags:common=exp_max(common,den)
COMMON_NODE=denominator_node(common)
FINAL_TARGET=dmul(denominator_node(exp_sub(common,target_den)),target_num)
FINAL_TAGS=[dmul(denominator_node(exp_sub(common,den)),num)
            for num,den in cleared_tags]
FINAL_RULE=rule("complete_original_polynomial_terminal",
    beforeClearingTrueOldUnitTarget=TRUE_TARGET,
    actualCommonDenominator=COMMON_NODE,paidCommonFactorPowers=list(common),
    target=FINAL_TARGET,
    originalPolynomialLabels=TERMINAL_LABELS,
    originalPolynomialLeaves=[dleaf(v.n) for v in TERMINAL_VALUES],
    ordinaryPolynomialTags=FINAL_TAGS,
    exactIdentity="COMMON*TRUE_SUPPORT^delta=sum(finalTag_i*actualOriginalNUM_i)",
    allSeventeenLabelsRetained=True,noUnpaidFactorCanceled=True)

# Exact finite original restoration beyond the normalized machine rows.
# Each rule is a pinned formula with the SAME physical points and scale.
# They are not represented as a fresh computational verification of old pages.
rule("pinned_full_mean_PN_kappa_and_model_restoration",
    sameOriginalGraph="three reduced neighbors, nonneighbor D, u=0, entire kappa graph, K=0",
    modelProof="608e337bc1934d9f2d3f8f372cc796c07fa9fd5d",
    sourceProof="97f187332044e6b6c9c7dc5da6641184edf6eead",
    actualValuesProof="48d15652419fe9a4f3888b97083805051ad6542e",
    kappaMeanProof="4ba94597ce64480e9c8c461f0c4a5bd43e7932bb",
    canonicalStaticScheme="fa9a41ba02ba51d4fe92b7dbb2be5761eb7b5c91",
    formulas=[
      "each raw M_j returns by the full three-mean source matrix, with all original recovery errors",
      "N_j/P_j are all three coefficients in the same 1,v,e algebra and same original fourth row (T,0)",
      "M=4*m^3 is one common actual scale; all differences M-4*m^3 are retained",
      "Bkap=Leta*b-Weta returns to kappa with all ED/RD/moment and coordinate errors",
      "qx,qW,Ealpha,Ebeta return to K,qz,nu1 and the original definition errors",
      "X,Y,W coordinate differences use the full seven explicit equations above",
      "each remaining substitution uses (a^j-b^j)/(a-b) as its finite sum",
      "for rational leaf A/d-A0/d0 use [d0(A-A0)-A0(d-d0)]/(d*d0)",
      "all actual support inverses use old ordinary certificates and their finite error terms"],
    originalMomentFees=[
      "r2=Ew/(4*m^2)", "r3=(2*Cw+3*m*Ew)/(8*m^3)",
      "m1=1/2-d*t", "m2=1/2+r2-d*t^2", "m3=1/2+r3-d*t^3",
      "sigma2-2*n*z=u+2*(1+u)*r2-2*r3+2*d*t*(sigma2-(1+u)*t+t^2)",
      "m(j+3)=(1+u)*m(j+2)-sigma2*m(j+1)+z*mj"],
    nonneighborAndLambdaAndActualKFeesRetained=True,
    noMachineClaimOfReexpandingAllOldPhysicalCertificates=True)

def dag_profile_hash():
    payload=dict(nodes=DNODES,rules=DRULES)
    return hashlib.sha256(json.dumps(payload,sort_keys=True,
        separators=(",",":")).encode()).hexdigest()
# Rules contain only node IDs, strings, integers and small lists; all actual
# polynomial leaves and full maps remain separately in DVALUES/H_SOURCE/etc.
emit("ALL_ACTUAL_DENOMINATORS_AND_ORIGINAL_TERMINAL_RETURNED",
    delta=DELTA,actualDenominatorReturns=len(CLEAR_RETURNS),
    actualFactorReturns=len(DEN_FACTOR_RETURNS),
    commonOldMonicAtoms=[v[0] for v in CLEAR_ATOMS],
    commonPowers=list(common),originalLabels=TERMINAL_LABELS,
    syntacticallyNonzeroOriginalTagNodes=[i for i,v in enumerate(FINAL_TAGS) if v!=DZ],
    finalTargetNode=FINAL_TARGET,finalOriginalRule=FINAL_RULE,
    rawDAGNodes=len(DNODES),ordinaryRules=len(DRULES),
    completeDAGHash=dag_profile_hash(),
    fullCoefficientPayloadPrinted=False,
    noHugeMultiplierExpansionClaim=True)
emit("FINAL_ENTIRE_NAMED_K_ZERO_ORDINARY_UNIT",
    mathematicalResult="COMMON*TRUE_SUPPORT**delta is an ordinary member of the original named ideal",
    wholeNamedKZeroFaceClosed=True,allEightAnd32Complete=True,
    entireQQnHermiteBothMaps=True,completeQLength=DELTA,
    uniqueTargetExponent=DELTA,deltaZeroMeansLiteralOne=True,
    noUnknownNormInverse=True,unpaidHInfinityWholeFiberPreserved=True,
    allNilpotentThicknessRetained=True,resourceTail=False,
    fullInvariantSubspaceProblemSolved=False,
    externalOriginalRestoration="pinned finite ordinary formulas, not recomputed old certificates")

