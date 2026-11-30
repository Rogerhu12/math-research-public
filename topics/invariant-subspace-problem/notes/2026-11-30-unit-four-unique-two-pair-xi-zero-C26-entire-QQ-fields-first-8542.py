#!/usr/bin/env python3
"""FIRST complete QQ fields of the registered C26 on epsilon-plus / xi=0.

The registered seven same-point low values, actual denominators and their
seventeen-original DAG reconstruct C26 inside this same absolute clock.
Prior source 9275ecc05a12c1d4669fe11b0147e97621f20330, run 46344511467:
the registered ordinary necessary cover has degree 26 and its fixed hash.
It was not previously factored or processed over its whole constant fields.
This new target factors all of C26 over QQ, retains original multiplicities,
and processes every whole QQ[D]/phi in the fixed seven-source order in s.
Only actual original-unit support can pay a nonconstant gcd. Every successful
field returns a literal original-unit target to seven actual values + phi,
then to the same seventeen original generators. Power-difference / product
DAGs transport the original factor thickness with the C26 ordinary return.
No embedding, s root, unknown support norm, or generic same-block difference
unit is chosen. The other two chart/face combinations remain outside scope.
120 seconds / 1 GiB from immediately after importing only time; outer 135.
No pilot, no separate replay of the necessary-cover target, no frozen tail.
"""
import time
START=time.perf_counter()
DEADLINE=START+120
import resource
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
import signal
signal.setitimer(signal.ITIMER_REAL,max(0.000001,DEADLINE-time.perf_counter()))
import hashlib
import json
import sys

def emit(stage,**data):
    data.update(stage=stage,seconds=time.perf_counter()-START)
    print(json.dumps(data,sort_keys=True,separators=(",",":")),flush=True)

emit("START",newTarget="registered-C26-complete-QQ-fields-plus-xi-zero",
     mathematicalInvocationOfThisTarget=1,innerSeconds=120,
     addressSpaceBytes=1024**3,outerSeconds=135,
     python=sys.version.split()[0],dependency="python-flint",
     coefficientField="whole QQ[D]/phi",polynomialVariable="s",
     noPilot=True,noOldFrozenTailResumed=True,
     registeredNecessaryCoverReconstructedInsideSameClock=True,
     priorNecessarySource="9275ecc05a12c1d4669fe11b0147e97621f20330",
     plannedFinalScope="all C26 QQ fields; literal seven+phi and seventeen-original thickness DAG",
     noGlobalSameBlockDifferenceUnit=True,
     blockSwapImage="epsilon-minus and y-zero only",
     otherChartFaceCombinationsRetained=True)

import flint
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT=dict(exactBivariateProducts=0,paidDenominatorReturns=0,
          originalDefinitionReturns=0,ordinaryWeightBasisReturns=0,
          universalOriginalBridgeReturns=0,sourceNumeratorReturns=0,
          sourcePaidFactorDivisions=0,exactDPolynomialProducts=0,
          euclideanDivisions=0,sourceBezoutReturns=0,
          ordinarySevenSourceReturns=0,terminalPaidFactorDivisions=0,
          originalProjectionDAGSteps=0,conditionalUnitWitnesses=0)
CTX=fmpq_mpoly_ctx.get(("D","s"),"lex")
Dp,sp=CTX.gens()
ONE,ZERO=CTX.constant(1),CTX.constant(0)

def tick():
    if time.perf_counter()>=DEADLINE:
        raise TimeoutError("absolute 120-second first mathematical budget")

def poly(x):
    return x if hasattr(x,"to_dict") else CTX.constant(x)

def exact(a,b):
    tick()
    assert b
    q,r=divmod(a,b)
    assert not r and q*b==a
    STAT["exactBivariateProducts"]+=1
    return q

def profile(p):
    p=poly(p)
    rows=[(list(map(int,e)),str(c)) for e,c in sorted(p.to_dict().items())]
    data=json.dumps(rows,separators=(",",":")).encode()
    return dict(degrees=list(map(int,p.degrees())) if p else [-1,-1],
                totalDegree=int(p.total_degree()) if p else -1,
                terms=len(rows),sha256=hashlib.sha256(data).hexdigest())

class Rat:
    def __init__(self,n=0,d=None,reduce=True):
        if isinstance(n,Rat):
            self.n,self.d=n.n,n.d
            return
        n=poly(n);d=ONE if d is None else poly(d)
        assert d
        if not n:
            self.n,self.d=ZERO,ONE
            return
        if reduce:
            gg=n.gcd(d)
            n,d=exact(n,gg),exact(d,gg)
        lc=d.coefficient(0)
        self.n,self.d=n/lc,d/lc
    def __bool__(self):return bool(self.n)
    def __neg__(self):return Rat(-self.n,self.d,False)
    def __add__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other)
        if not self:return other
        if not other:return self
        gg=self.d.gcd(other.d)
        a,b=exact(self.d,gg),exact(other.d,gg)
        return Rat(self.n*b+other.n*a,a*other.d)
    __radd__=__add__
    def __sub__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return self+(-Rat(other))
    def __rsub__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return Rat(other)+(-self)
    def __mul__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other)
        if not self or not other:return Rat()
        a=self.n.gcd(other.d);b=other.n.gcd(self.d)
        return Rat(exact(self.n,a)*exact(other.n,b),
                   exact(self.d,b)*exact(other.d,a),False)
    __rmul__=__mul__
    def __truediv__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other);assert other
        return self*Rat(other.d,other.n,False)
    def __rtruediv__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return Rat(other)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        return Rat(self.n**n,self.d**n,False)
    def __eq__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other)
        return self.n*other.d==other.n*self.d

def rprofile(x):
    x=Rat(x)
    return dict(numerator=profile(x.n),denominator=profile(x.d))

def sumr(values):return sum(values,Rat())

SUPPORT=ONE
OLD_ATOMS=[]
OLD_SUPPORT_LCM_DAG=[]
PAID_CACHE=set()
PAID_DAG=[]

def paid_den(d):
    d=poly(d);assert d
    key=str(d)
    if key in PAID_CACHE:return
    rem=d;steps=[]
    while int(rem.total_degree())>0:
        tick();gg=rem.gcd(SUPPORT)
        if int(gg.total_degree())<=0:break
        nxt=exact(rem,gg);steps.append((rem,gg,nxt));rem=nxt
    assert int(rem.total_degree())==0,("unpaid actual denominator",profile(rem))
    PAID_DAG.append((d,steps,rem))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"]+=1

def paid(x):
    x=Rat(x);paid_den(x.d)
    return x

def add_unit(label,value,reason):
    global SUPPORT
    value=Rat(value);paid(value)
    assert value,("identically zero original old-unit image",label)
    OLD_ATOMS.append((label,value,reason))
    common=SUPPORT.gcd(value.n)
    new_support=exact(SUPPORT,common)*value.n
    assert common*new_support==SUPPORT*value.n
    OLD_SUPPORT_LCM_DAG.append((SUPPORT,value.n,common,new_support))
    SUPPORT=new_support
    paid(1/value)
    return value

# Actual old support is added sequentially, never by an unknown norm.
DD,SS=Rat(Dp),Rat(sp)
FC=DD**3-4
C=DD*SS**2-2*SS+DD**2/4
B=2*SS**2-DD**2*SS+DD/2
for name,value,why in [
    ("D",DD,"K/(64*g^2), published original mean unit"),
    ("s",SS,"two-chart ordinary identity (9)"),
    ("Fc=D^3-4",FC,"entire D^3=4 actual ordinary unit return"),
    ("C",C,"v*C=-Fc*s/D on the true epsilon-plus chart")]:
    add_unit(name,value,why)
tt=B/C
rho=DD/2-FC*SS**2/(DD*C)
eta=tt**2-DD
LL=tt**2-1
nn=DD-2
for name,value,why in [
    ("t",tt,"entire Tzero original return"),
    ("L=t^2-1",LL,"original alpha and beta units"),
    ("rho",rho,"actual reciprocal of the original paid weight gap"),
    ("eta",eta,"entire Szero original return"),
    ("D-minus-two",nn,"complete original N trace and M unit")]:
    add_unit(name,value,why)
sigma=tt-DD*rho
add_unit("sigma",sigma,"4*sigma^2=-eta*Fc in the true conic")
Qrho=DD*rho**2-2*tt*rho+1+eta*DD**2/4
assert not Qrho
assert 4*sigma**2+eta*FC==0
assert tt-2/DD==-FC*SS/(DD*C)
gap=4*DD**2/(LL*rho)
rr=16*tt/(LL*rho)-8*(3*tt**2+eta)/LL
HH=(tt**2+eta)/(2*LL*rho)-tt*(tt**2+3*eta)/(2*LL)
XX=(rr+32-gap)/2
YY=(rr+32+gap)/2
for name,value,why in [
    ("X",XX,"actual inverse of original ab"),
    ("Y",YY,"actual inverse of original cd"),
    ("d=Y-X",gap,"seven-half-partition separation, (ab-cd)/(ab*cd)"),
    ("H",HH,"actual h*k*z after entire h0/k0/S0 returns")]:
    add_unit(name,value,why)
AH=Rat(fmpq(1,4))-4/XX
AK=Rat(fmpq(1,4))-4/YY
add_unit("h^2",AH,"literal square of the paid original h")
add_unit("k^2",AK,"literal square of the paid original k")
assert HH**2==AH*AK*eta*XX*YY/4
assert 8*DD**2+LL*(tt**2+eta)*rr-32*tt*LL*HH==0

ARENA=[]
def dag(*entry):
    ARENA.append(entry)
    return len(ARENA)-1

class E4:
    """Whole actual weight algebra; no inversion of an arbitrary element."""
    _E4=True
    def __init__(self,x=0,pid=None):
        if isinstance(x,E4):
            self.c=x.c
            self.pid=x.pid if pid is None else pid
            return
        if isinstance(x,(tuple,list)):
            assert len(x)==4
            self.c=tuple(Rat(v) for v in x)
            self.pid=dag("weight-normal-polynomial",self.c) if pid is None else pid
        else:
            self.c=(Rat(x),Rat(),Rat(),Rat())
            self.pid=dag("base-scalar",self.c[0]) if pid is None else pid
    def __bool__(self):return any(bool(c) for c in self.c)
    def __neg__(self):return E4([-c for c in self.c],dag("negative",self.pid))
    def __add__(self,other):
        other=E4(other)
        return E4([self.c[i]+other.c[i] for i in range(4)],
                  dag("add",self.pid,other.pid))
    __radd__=__add__
    def __sub__(self,other):return self+(-E4(other))
    def __rsub__(self,other):return E4(other)+(-self)
    def __mul__(self,other):
        tick();other=E4(other);out=[Rat() for _ in range(4)]
        for i,a in enumerate(self.c):
            if not a:continue
            for j,b in enumerate(other.c):
                if not b:continue
                factor=Rat(1)
                if (i&j)&1:factor=factor*AH
                if (i&j)&2:factor=factor*AK
                z=i^j
                out[z]=out[z]+a*b*factor
        return E4(out,dag("multiply-with-ordinary-two-quadratic-quotients",
                          self.pid,other.pid))
    __rmul__=__mul__
    def __truediv__(self,other):
        assert not isinstance(other,E4),"only proved base inverses are allowed here"
        other=paid(Rat(other));paid(1/other)
        return E4([c/other for c in self.c],
                  dag("divide-by-actual-old-base-unit",self.pid,other))
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        out,base=E4(1),self
        while n:
            if n&1:out=out*base
            n//=2
            if n:base=base*base
        return out
    def __eq__(self,other):
        other=E4(other)
        return all(self.c[i]==other.c[i] for i in range(4))
    def base(self,label):
        assert not any(self.c[1:]),("non-base coefficient in a claimed invariant",label)
        return self.c[0]

EO,EZ=E4(1),E4(0)
hh,kk=E4([0,1,0,0]),E4([0,0,1,0])
WEIGHT_BASIS=[EO,hh,kk,hh*kk]
ID_RETURNS=[]
def original_return(label,left,right):
    left,right=E4(left),E4(right)
    assert left==right,("original definition or ordinary return failed",label)
    ID_RETURNS.append((label,left.pid,right.pid))
    STAT["originalDefinitionReturns"]+=1

# Ordinary (not only quotient) products for every pair of the four bases.
# A monomial dict uses exponents of formal h,k with Rat base coefficients.
def madd(a,b):
    out=dict(a)
    for mon,c in b.items():
        out[mon]=out.get(mon,Rat())+c
        if not out[mon]:del out[mon]
    return out
def mscale(a,c):return {mon:v*c for mon,v in a.items() if v*c}
def mmul(a,b):
    out={}
    for (i,j),c in a.items():
        for (k,l),d in b.items():
            mon=(i+k,j+l)
            out[mon]=out.get(mon,Rat())+c*d
    return {mon:v for mon,v in out.items() if v}
QH={(2,0):Rat(1),(0,0):-AH}
QK={(0,2):Rat(1),(0,0):-AK}
BASIS_ORDINARY=[]
for i in range(4):
    for j in range(4):
        a=(i&1)+(j&1);b=((i>>1)&1)+((j>>1)&1)
        ordinary={(a,b):Rat(1)}
        normal={(a%2,b%2):(AH if a==2 else Rat(1))*(AK if b==2 else Rat(1))}
        mh={(0,b):Rat(1)} if a==2 else {}
        mk={(0,0):AH} if b==2 and a==2 else ({(a,0):Rat(1)} if b==2 else {})
        diff=madd(madd(ordinary,mscale(normal,-1)),
                  mscale(madd(mmul(mh,QH),mmul(mk,QK)),-1))
        assert not diff
        BASIS_ORDINARY.append((i,j,mh,mk))
        STAT["ordinaryWeightBasisReturns"]+=1

zz=E4(HH)*hh*kk/(AH*AK)
original_return("same-point-z",hh*kk*zz,HH)
original_return("whole-z-square",zz**2,eta*XX*YY/4)
weights=[E4(fmpq(1,4))-hh/2,E4(fmpq(1,4))+hh/2,
         E4(fmpq(1,4))-kk/2,E4(fmpq(1,4))+kk/2]
aa,bb,cc,dw=weights
def tau(v):
    assert len(v)==4
    return sum((weights[i]*v[i] for i in range(4)),EZ)
def dact(v):
    return [sum((G[i][j]*weights[j]*v[j] for j in range(4)),EZ) for i in range(4)]

ell=(tt**2+eta)/DD
jj=2*tt/DD
pm,qm=1-jj,1+jj
PCAL=4*(tt*(tt+2)+eta)/(tt+1)+ell*(rr-gap)/2+8*pm*HH
QCAL=-4*ell*hh*XX-8*pm*kk*zz
RCAL=4*ell*kk*YY-8*qm*hh*zz
SCAL=16*zz
eA=[bb,-aa]
eB=[dw,-cc]
G=[[E4(0) for _ in range(4)] for _ in range(4)]
G[0][1]=G[1][0]=E4((tt+1)*XX)
G[2][3]=G[3][2]=E4((tt-1)*YY)
for i in range(2):
    for j in range(2):
        value=E4(PCAL)+QCAL*eA[i]+RCAL*eB[j]+SCAL*eA[i]*eB[j]
        G[i][j+2]=G[j+2][i]=value
for row in G:
    for v in row:
        for z in v.c:paid(z)
original_return("weight-sum-one",sum(weights,EZ),1)
original_return("actual-first-block-product",aa*bb,1/XX)
original_return("actual-second-block-product",cc*dw,1/YY)
dvec=dact([EO]*4)
FF=tau(dvec)/2
DDV=dact(dvec)
MEANS=[tau([z*z for z in row])-2*DDV[i]
       -2*dvec[i]**2+4*FF*dvec[i] for i,row in enumerate(G)]
for i,e in enumerate(MEANS):original_return("complete-raw-mean-"+str(i),e,0)

def Pvalue(v):
    m=tau(v)
    return tau([z**3 for z in v])/2-3*m*tau([z*z for z in v])/2+m**3

def Nfull(v):
    m=tau(v)
    return (tau([(dvec[i]-FF)*v[i]**2 for i in range(4)])/2
            -m*tau([dvec[i]*v[i] for i in range(4)])+FF*m*m
            +tau([v[i]*z for i,z in enumerate(dact(v))])/4)

# Explicit full quadratic coefficients: no node term is omitted.
NCOEFF={}
for i in range(4):
    NCOEFF[(i,i)]=weights[i]*(E4(fmpq(1,2))-weights[i])*(dvec[i]-FF)
    for j in range(i+1,4):
        NCOEFF[(i,j)]=weights[i]*weights[j]*(2*FF-dvec[i]-dvec[j]+G[i][j]/2)
def Nvalue(v):
    return sum((coef*v[i]*v[j] for (i,j),coef in NCOEFF.items()),EZ)
for i in range(4):
    vec=[EO if j==i else EZ for j in range(4)]
    original_return("full-quadratic-diagonal-"+str(i),Nfull(vec),Nvalue(vec))
    for j in range(i+1,4):
        vec=[EO if k in (i,j) else EZ for k in range(4)]
        original_return("full-quadratic-offdiagonal-"+str(i)+"-"+str(j),Nfull(vec),Nvalue(vec))

PN=[Pvalue(row) for row in G]
NN=[Nvalue(row) for row in G]
for i,row in enumerate(G):
    original_return("complete-node-N-full-form-"+str(i),NN[i],Nfull(row))
TN=tau(NN)
A4=DD**4+(eta+4)*DD**3-2*eta*DD**2-12*DD-24
B3=-DD**3+4*eta*DD+16*DD+16*eta
PSIN=tt*A4+3*B3*rho
original_return("complete-weighted-N-trace",TN,2*nn**2*PSIN/(DD*LL**2*rho**2))
original_return("complete-weighted-node-relation",tau(PN)-2*TN,0)
original_return("complete-physical-F",FF,nn*(4*tt*rho-tt**2-eta)/(2*LL*rho))
emit("COMPLETE_GENERAL_ORIGINAL_GRAM_NODES_AND_MEANS",
     epsilon=1,entireActualWeightDimension=4,ordinaryWeightBasisProducts=16,
     completeMeans=4,completePAndNNodes=4,
     trueQuadraticCoefficients=10,sourceEuclidStarted=False,
     noConicOrWeightRootSelected=True,noPhysicalFInverse=True,
     originalIdentityCount=len(ID_RETURNS),statistics=dict(STAT))


# Only actual old units needed by the new low values are inverted.
# J is conditional on the NEW xi=0 original face, with the full witness
# Jy^2-9=36Q0-4LP(3mu+ky) retained below.  No N-node product is inverted.
TNR=TN.base("complete weighted N")
add_unit("actual-weighted-N",TNR,
         "T_N+2*M^3=tau(H)-M*Ew, same original zero moment")
BR=1/YY
JR=1+2*BR
add_unit("J-on-xi-zero",JR,
         "new face only: J*y^2/9=1+qy/9, qy from original Pw/Ew/J0")
qR=AK
IHK=kk/AK
IHH=hh/AH

n0=(NN[0]+NN[1])/2
p0=(PN[0]+PN[1])/2
n1A=hh*(NN[0]-NN[1])/(2*AH)
p1A=hh*(PN[0]-PN[1])/(2*AH)
n1B=kk*(NN[2]-NN[3])/(2*AK)
p1B=kk*(PN[2]-PN[3])/(2*AK)
c0=1-7*BR
Z=JR*n0-c0*TN
OMEGA=3*Z/(2*JR*TNR)
XSTAR=(JR*n0+9*BR*TN)/(2*JR*TNR)
YSTAR=OMEGA*IHK
VSTAR=[XSTAR,XSTAR,(2*XSTAR+1+YSTAR)/4,(2*XSTAR+1-YSTAR)/4]
FQ=Z**2-4*JR*qR*TN**2
LA=JR**2*p0-JR*(2-5*BR)*n0+81*BR**2*TN
LBN=8*qR*n1B-6*n0+3*TN
LBP=4*JR**2*qR*p1B-9*(1-BR)*Z-18*JR*qR*TN
xiB=2*(tt-1)*kk*YY+RCAL/2
bN=BR*xiB/8
QB=E4(BR*(PCAL-8)/16)+4*kk*bN/3+(3-tt)*qR/9
LN=kk*bN+qR/3+OMEGA*QB

# Fixed seven-source order.  All seven are formed before source arithmetic.
LABELS=["n1A","p1A","LA","LBN","LBP","LN","FQ"]
VALUES=[n1A,p1A,LA,LBN,LBP,LN,FQ]
BASE_VALUES=[v.base(label) for label,v in zip(LABELS,VALUES)]
NS=len(LABELS)
assert NS==7

# Complete true zero-node N matrix coefficients needed by the original
# finite-difference DAG.  Polarization is bilinear, not an extra equation.
NBIL=[[EZ for _ in range(4)] for _ in range(4)]
for (i,j),coef in NCOEFF.items():
    if i==j:NBIL[i][i]=coef
    else:NBIL[i][j]=NBIL[j][i]=coef/2
def Npolar(v,w):
    return sum((NBIL[i][j]*v[i]*w[j] for i in range(4) for j in range(4)),EZ)
EONE=[EO]*4
QVEC=[EO,EO,-EO,-EO]
EAVEC=[bb,-aa,EZ,EZ]
EBVEC=[EZ,EZ,dw,-cc]
aN=(1/XX)*(2*(tt+1)*hh*XX+QCAL/2)/8
cN=aN+(tt+1)*hh/2
dN=-bN-(tt-1)*kk/2
eN=E4((PCAL+8)/(16*XX))+2*hh*aN
gN=E4(BR*(PCAL-8)/16)+2*kk*bN
original_return("tau-first-block-direction",tau(EAVEC),0)
original_return("tau-second-block-direction",tau(EBVEC),0)
original_return("tau-block-sign-direction",tau(QVEC),0)
original_return("first-block-difference-scale",EAVEC[0]-EAVEC[1],fmpq(1,2))
original_return("second-block-difference-scale",EBVEC[2]-EBVEC[3],fmpq(1,2))
for j in range(4):
    basis=[EO if i==j else EZ for i in range(4)]
    xib=basis[0]-basis[1]
    yb=basis[2]-basis[3]
    mub=tau([QVEC[i]*basis[i] for i in range(4)])
    tb=tau(basis)
    for i in range(4):
        original_return("whole-coordinate-linear-basis-"+str(j)+"-"+str(i),
            basis[i]-2*xib*EAVEC[i]-tb,
            mub*QVEC[i]+2*yb*EBVEC[i])
original_return("N-constant-direction-zero",Nvalue(EONE),0)
original_return("N-q-square",Nvalue(QVEC),2*tt)
original_return("N-one-q",Npolar(EONE,QVEC),1)
original_return("N-one-A",Npolar(EONE,EAVEC),aN)
original_return("N-one-B",Npolar(EONE,EBVEC),bN)
original_return("N-q-A",Npolar(QVEC,EAVEC),cN)
original_return("N-q-B",Npolar(QVEC,EBVEC),dN)
original_return("N-A-square",Nvalue(EAVEC),eN)
original_return("N-B-square",Nvalue(EBVEC),gN)
original_return("N-A-B",Npolar(EAVEC,EBVEC),zz/(XX*YY))

SLOPE=[EO/3,EO/3,EO/6+IHK/4,EO/6-IHK/4]
original_return("complete-N-omega-linear-coefficient",
                2*Npolar([EO/2]*4,SLOPE),(bN+kk/3)*IHK)
original_return("complete-N-omega-quadratic-coefficient",Nvalue(SLOPE),QB/qR)

# Whole same-point original checks; the residual FQ is never discarded.
QOM=JR*OMEGA**2-9*qR
DX=4*XSTAR**2-4*XSTAR+9
HSTAR=[NN[i]-2*TN*VSTAR[i]**2 for i in range(4)]
CSTAR=[PN[i]-4*TN*VSTAR[i]**3 for i in range(4)]
NSTAR=Nvalue(VSTAR)
c2=Rat(fmpq(1,12))+Rat(fmpq(1,16))/qR
original_return("actual-x-and-omega",XSTAR,EO/2+OMEGA/3)
original_return("actual-quadratic-FQ",QOM,9*FQ/(4*JR*TNR**2))
original_return("x-J-ordinary-error",JR*DX-9,FQ/(JR*TNR**2))
original_return("x-B-ordinary-error",BR*DX-2*XSTAR*(1-XSTAR),FQ/(2*JR*TNR**2))
original_return("x-C-D-cross-difference",
                (XSTAR-VSTAR[2])*(XSTAR-VSTAR[3]),
                -EO/2-FQ/(8*JR*qR*TNR**2))
original_return("whole-C-D-quadratic-sum",VSTAR[2]+VSTAR[3],XSTAR+EO/2)
original_return("whole-C-D-quadratic-product",VSTAR[2]*VSTAR[3],
                (XSTAR-1)/2-FQ/(8*JR*qR*TNR**2))
original_return("whole-C-D-difference",VSTAR[2]-VSTAR[3],YSTAR/2)
original_return("all-four-first-moment",tau(VSTAR),fmpq(1,2))
original_return("all-four-second-moment",tau([v*v for v in VSTAR])-EO/2,QOM/(36*qR))
original_return("all-four-third-moment",tau([v**3 for v in VSTAR])-EO/2,QOM/(24*qR))
original_return("complete-A-H-average",(HSTAR[0]+HSTAR[1])/2,-FQ/(2*JR**2*TNR))
original_return("complete-A-C-average",(CSTAR[0]+CSTAR[1])/2,
                LA/JR**2-(1+XSTAR)*FQ/(JR**2*TNR))
original_return("complete-A-H-odd",(HSTAR[0]-HSTAR[1])*IHH/2,n1A)
original_return("complete-A-C-odd",(CSTAR[0]-CSTAR[1])*IHH/2,p1A)
original_return("complete-B-H-odd",(HSTAR[2]-HSTAR[3])*IHK/2,
                LBN/(8*qR)-3*FQ/(8*JR**2*qR*TNR))
original_return("complete-B-C-odd",4*JR**2*qR*(CSTAR[2]-CSTAR[3])*IHK/2,
                LBP-9*(EO/2+c2*OMEGA)*FQ/TNR)
original_return("complete-H-weighted-average",tau(HSTAR),-TN*QOM/(18*qR))
original_return("complete-C-weighted-average",tau(CSTAR),-TN*QOM/(6*qR))
original_return("complete-original-Nzero-at-the-same-x",NSTAR,OMEGA*LN/qR)
original_return("inverse-Nzero-ordinary-FQ-error",LN,
                JR*OMEGA*NSTAR/9-FQ*LN/(4*JR*qR*TNR**2))
original_return("Omega-unit-only-mod-FQ",
                JR*OMEGA**2/(9*qR),1+FQ/(4*JR*qR*TNR**2))

# Universal polynomial identities in a small ordinary coefficient ring.
# These are actual identities, not numerical samples.  They justify the
# unexpanded original-coordinate coefficient DAG constructed next.
UFC=fmpq_mpoly_ctx.get(("k","mu","y","lambda0","omega","M","u","v","w","T"),"lex")
uk,umu,uy,ulam,uom,um,uu,uv,uw,uT=UFC.gens()
UZERO=UFC.constant(0)
UONE=UFC.constant(1)
UHALF=fmpq(1,2)
uc=UFC.constant(fmpq(1,4))-uk/2
ud=UFC.constant(fmpq(1,4))+uk/2
uB=uc*ud
uJ=1+2*uB
uq=uk**2
def umoment(degree):
    return (ulam+umu)**degree/2+uc*(ulam-umu+ud*uy)**degree+ud*(ulam-umu-uc*uy)**degree
uT1,uT2,uT3=[umoment(i) for i in (1,2,3)]
uP=uT3/2-3*uT1*uT2/2+uT1**3
UNIVERSAL_RETURNS=[]
def ucheck(label,left,right):
    assert left==right,("universal ordinary original bridge",label)
    STAT["universalOriginalBridgeReturns"]+=1
    UNIVERSAL_RETURNS.append(label)
ucheck("xi-zero-tau-definition",uT1,ulam)
ucheck("xi-zero-complete-cubic",4*uP,-uB*uy**2*(3*umu-uk*uy))
ucheck("xi-zero-complete-second-moment",uT2-ulam**2,umu**2+uB*uy**2/2)
ucheck("conditional-J-square-identity",uJ*uy**2-9,
       36*(umu**2+uB*uy**2/2-fmpq(1,4))
         -4*(3*umu-uk*uy)*(3*umu+uk*uy))
uV0=UFC.constant(fmpq(1,2))+uk*uy/3
uVC=UFC.constant(fmpq(1,2))+uk*uy/6+uy/4
uVD=UFC.constant(fmpq(1,2))+uk*uy/6-uy/4
uVV2=uV0**2/2+uc*uVC**2+ud*uVD**2
uVV3=uV0**3/2+uc*uVC**3+ud*uVD**3
ucheck("LP-stage-second-moment",uVV2-fmpq(1,2),(uJ*uy**2-9)/36)
ucheck("LP-stage-third-moment",uVV3-fmpq(1,2),(uJ*uy**2-9)/24)
ucheck("LP-stage-complete-Pw",4*uVV3-6*uVV2+1,UZERO)
uQom=uJ*uom**2-9*uq
uc0=1-7*uB
ucheck("H-average-before-Q-quotient",
       uJ*(uu-2*uT*(UFC.constant(fmpq(1,2))+uom/3)**2),
       uJ*uu-uc0*uT-2*uJ*uT*uom/3-2*uT*uQom/9)
ucheck("H-original-cubic-scale",
       uu+4*um**3*uw**2-4*(um**3+uT/2)*uw**2,
       uu-2*uT*uw**2)
ucheck("C-original-cubic-scale",
       uv+8*um**3*uw**3-8*(um**3+uT/2)*uw**3,
       uv-4*uT*uw**3)
for degree in (1,2,3):
    ucheck("finite-power-difference-"+str(degree),
           uu**degree-uv**degree,
           (uu-uv)*sum((uu**(degree-1-j)*uv**j for j in range(degree)),UZERO))
ucheck("quadratic-diagonal-polarization",uu**2-uv**2,(uu-uv)*(uu+uv))
ucheck("quadratic-offdiagonal-polarization",
       uu*uw-uv*uT,((uu-uv)*(uw+uT)+(uw-uT)*(uu+uv))/2)
ucheck("independent-zero-scale-return",
       uT+um*uu-um*(uu-2*um**2),uT+2*um**3)

# Direct complete original qM and trace identities (symbols are independent).
JFC=fmpq_mpoly_ctx.get(("M","TN","TP","tu2","tu3"),"lex")
jm,jN,jP,j2,j3=JFC.gens()
ucheck("weighted-N-scale-ordinary",
       jN+jm*j2-jm*(j2-2*jm**2),2*(jm**3+jN/2))
ucheck("weighted-node-trace-ordinary",
       jP+j3-2*(jN+jm*j2)-2*(j3/2-3*jm*j2/2+jm**3)-jm*(j2-2*jm**2),
       jP-2*jN)

# Explicit ordinary original-coordinate coefficient DAG.
# Its scalar leaves are the actual E4 expressions above; M and the four u
# remain original variables.  Local power-difference/polar identities have
# been returned as ordinary polynomials.  Large M,u multipliers are not
# expanded, and no such expansion is claimed by the metadata.
SDAG=[]
SCACHE={}
def snode(*a):
    SDAG.append(a);return len(SDAG)-1
def sc(c):
    key=str(fmpq(c))
    if key not in SCACHE:SCACHE[key]=snode("rational-constant",key)
    return SCACHE[key]
def sr(v):return snode("actual-weight-expression",E4(v).pid)
def sa(*args):return snode("sum",*args)
def sm(*args):return snode("product",*args)
def spow(a,n):
    assert isinstance(n,int) and n>=0
    return snode("nonnegative-power",a,n)
def sneg(a):return sm(sc(-1),a)
def ssub(a,b):return sa(a,sneg(b))
SZ,SO=sc(0),sc(1)
SM=snode("original-symbol","M")
SU=[snode("original-symbol","u"+str(i)) for i in range(4)]
IM=snode("old-original-unit-inverse",SM,"m/g is a published original unit")
WREF=[sr(w) for w in weights]
def stau(values):
    return sa(*(sm(WREF[i],values[i]) for i in range(4)))
def sN(values):
    return sa(*(sm(sr(coef),values[i],values[j]) for (i,j),coef in NCOEFF.items()))
def sC(values):
    return [sa(sr(PN[i]),spow(values[i],3)) for i in range(4)]
def sH(values):
    return [sa(sr(NN[i]),sm(SM,spow(values[i],2))) for i in range(4)]
def sEw(values):
    return ssub(stau([spow(u,2) for u in values]),sm(sc(2),spow(SM,2)))
def sPw(values):
    return sa(sm(sc(fmpq(1,2)),stau([spow(u,3) for u in values])),
              sneg(sm(sc(fmpq(3,2)),SM,stau([spow(u,2) for u in values]))),
              spow(SM,3))
SJ0=ssub(stau(SU),SM)
SXI=ssub(SU[0],SU[1])
SY=sm(ssub(SU[2],SU[3]),IM)
SMU=sm(sc(fmpq(1,2)),IM,
       stau([SU[0],SU[1],sneg(SU[2]),sneg(SU[3])]))
IY=snode("conditional-original-unit-inverse",SY,
         "global E=A*xi^2-B*y^2 unit and the new xi-zero face; no generic difference unit")
STAT["conditionalUnitWitnesses"]+=1

ORIGINAL_LABELS=["E_A","E_B","E_C","E_D",
                 "C_A","C_B","C_C","C_D",
                 "H_A","H_B","H_C","H_D","Ew","Pw","Nw",
                 "Xi=uA-uB","J0=tau(u)-M"]
NT=len(ORIGINAL_LABELS)
assert NT==17
def tzero():return [SZ for _ in range(NT)]
def tone(i):
    ans=tzero();ans[i]=SO;return ans
def tadd(*values):
    return [sa(*(v[j] for v in values)) for j in range(NT)]
def tscale(values,coefficient):
    return [sm(coefficient,v) for v in values]
def tevalsum(coefficients,values):
    return tadd(*(tscale(values[i],coefficients[i]) for i in range(len(values))))

# Original stages are returned by exact differences, never by a selected
# geometric point.  The same M and all four original u symbols are retained.
STATE=dict(u=list(SU),C=[tone(4+i) for i in range(4)],
           H=[tone(8+i) for i in range(4)],
           Ew=tone(12),Pw=tone(13),Nw=tone(14))
PROJECTION_DAG=[]
def advance_original(name,newu,delta_values,delta_tags,reason):
    old=STATE["u"]
    old_state={k:v for k,v in STATE.items()}
    dC=[];dH=[]
    for i in range(4):
        cfac=sa(spow(newu[i],2),sm(newu[i],old[i]),spow(old[i],2))
        hfac=sm(SM,sa(newu[i],old[i]))
        dC.append(tscale(delta_tags[i],cfac))
        dH.append(tscale(delta_tags[i],hfac))
    dEw=tevalsum([sm(WREF[i],sa(newu[i],old[i])) for i in range(4)],delta_tags)
    dPw=tevalsum([
        sm(WREF[i],sa(sm(sc(fmpq(1,2)),
                        sa(spow(newu[i],2),sm(newu[i],old[i]),spow(old[i],2))),
                      sneg(sm(sc(fmpq(3,2)),SM,sa(newu[i],old[i])))))
        for i in range(4)],delta_tags)
    dNw=tevalsum([
        sa(*(sm(sr(NBIL[i][j]),sa(newu[j],old[j])) for j in range(4)))
        for i in range(4)],delta_tags)
    STATE["u"]=newu
    STATE["C"]=[tadd(STATE["C"][i],dC[i]) for i in range(4)]
    STATE["H"]=[tadd(STATE["H"][i],dH[i]) for i in range(4)]
    STATE["Ew"]=tadd(STATE["Ew"],dEw)
    STATE["Pw"]=tadd(STATE["Pw"],dPw)
    STATE["Nw"]=tadd(STATE["Nw"],dNw)
    PROJECTION_DAG.append(dict(name=name,old=old,new=newu,
                               literalDelta=delta_values,deltaTags=delta_tags,
                               oldOriginalTags=old_state,
                               newOriginalTags={k:v for k,v in STATE.items()},
                               ordinaryRules=UNIVERSAL_RETURNS,
                               reason=reason))
    STAT["originalProjectionDAGSteps"]+=1

# Projection 1: remove precisely Xi, keeping both actual A/B support points.
coeff0=[sr(-2*z) for z in EAVEC]
delta0=[sm(c,SXI) for c in coeff0]
advance_original("new-xi-zero-face",
    [sa(SU[i],delta0[i]) for i in range(4)],delta0,
    [tscale(tone(15),c) for c in coeff0],
    "u -> u-2*(uA-uB)*eA; eA_A-eA_B=1/2 and tau(eA)=0")
# Projection 2: the independent M definition only.
cur=list(STATE["u"])
delta1=[sneg(SJ0) for _ in range(4)]
advance_original("independent-M-definition",
    [sa(cur[i],delta1[i]) for i in range(4)],delta1,
    [tscale(tone(16),sc(-1)) for _ in range(4)],
    "u -> u-J0*1; J0 is the original defining relation")

# The complete cubic has the unit LP head on this actual face.
SLP=ssub(sm(sc(3),SMU),sm(sr(kk),SY))
LP_TAG=tscale(STATE["Pw"],
             sm(sc(fmpq(-1,2)),sr(E4(1/BR)),spow(IM,3),spow(IY,2)))
delta_mu=sm(sc(fmpq(-1,3)),SLP)
delta_mu_tag=tscale(LP_TAG,sc(fmpq(-1,3)))
cur=list(STATE["u"])
delta2=[sm(sc(2),SM,sr(QVEC[i]),delta_mu) for i in range(4)]
advance_original("complete-Pw-linear-mu-recovery",
    [sa(cur[i],delta2[i]) for i in range(4)],delta2,
    [tscale(delta_mu_tag,sm(sc(2),SM,sr(QVEC[i]))) for i in range(4)],
    "Pw=-2*B*M^3*y^2*(3mu-k*y), no unknown node head inverted")

# Original qM is independent of every projection.
QM_TAG=tadd(tevalsum([sr(w/2) for w in weights],[tone(8+i) for i in range(4)]),
            tscale(tone(12),sm(sc(fmpq(-1,2)),SM)))
SOMEGA=sm(sr(kk),SY)
SV0=sa(sc(fmpq(1,2)),sm(sc(fmpq(1,3)),SOMEGA))
QOM_TAG=tscale(STATE["Ew"],sm(sr(E4(9*qR)),spow(IM,2)))
QY_TAG=tscale(QOM_TAG,sr(E4(1/qR)))
CONDITIONAL_J_DAG=dict(
 actualJ=JR,literalOriginalY=SY,
 target=SO,
 lhs=sm(sr(E4(JR/fmpq(9))),spow(SY,2)),
 residualTags=tscale(QY_TAG,sc(fmpq(1,9))),
 identity="J*y^2/9=1+qy/9; qy=36Q0-4LP(3mu+ky)",
 ordinaryZeroMomentSources=[12,13,16],
 zeroDifferenceSource=15)
STAT["conditionalUnitWitnesses"]+=1

HAV0_TAG=tadd(tscale(tadd(STATE["H"][0],STATE["H"][1]),sc(fmpq(1,2))),
              tscale(QM_TAG,sm(sc(-4),spow(SV0,2))))
LH_TAG=tadd(HAV0_TAG,tscale(QOM_TAG,sr(2*TN/(9*JR))))
SDELTA_OMEGA=ssub(sr(OMEGA),SOMEGA)
DELTA_OMEGA_TAG=tscale(LH_TAG,sr(E4(fmpq(3,2)/TNR)))
cur=list(STATE["u"])
delta3=[sm(sc(2),SM,sr(SLOPE[i]),SDELTA_OMEGA) for i in range(4)]
advance_original("complete-A-H-average-same-x-recovery",
    [sa(cur[i],delta3[i]) for i in range(4)],delta3,
    [tscale(DELTA_OMEGA_TAG,sm(sc(2),SM,sr(SLOPE[i]))) for i in range(4)],
    "Omega-omega=3*LH/(2*T_N), the original T_N unit only")

# Q(Omega)=Q(omega)+J*(Omega+omega)*(Omega-omega).
QSTAR_TAG=tadd(QOM_TAG,
              tscale(DELTA_OMEGA_TAG,sm(sr(E4(JR)),sa(sr(OMEGA),SOMEGA))))
FQ_TAG=tscale(QSTAR_TAG,sr(E4(4*JR*TNR**2/9)))
HSTAGS=[tadd(STATE["H"][i],tscale(QM_TAG,sr(-4*VSTAR[i]**2))) for i in range(4)]
CSTAGS=[tadd(STATE["C"][i],tscale(QM_TAG,sr(-8*VSTAR[i]**3))) for i in range(4)]
NSTAG=tscale(STATE["Nw"],sm(sc(fmpq(1,4)),spow(IM,2)))

TAG_n1A=tscale(tadd(HSTAGS[0],tscale(HSTAGS[1],sc(-1))),sr(IHH/2))
TAG_p1A=tscale(tadd(CSTAGS[0],tscale(CSTAGS[1],sc(-1))),sr(IHH/2))
TAG_LA=tadd(tscale(tadd(CSTAGS[0],CSTAGS[1]),sr(E4(JR**2/2))),
             tscale(FQ_TAG,sr((1+XSTAR)/TNR)))
TAG_LBN=tadd(tscale(tadd(HSTAGS[2],tscale(HSTAGS[3],sc(-1))),sr(4*qR*IHK)),
              tscale(FQ_TAG,sr(E4(3/(JR**2*TNR)))))
TAG_LBP=tadd(tscale(tadd(CSTAGS[2],tscale(CSTAGS[3],sc(-1))),sr(2*JR**2*qR*IHK)),
              tscale(FQ_TAG,sr(9*(EO/2+c2*OMEGA)/TNR)))
TAG_LN=tadd(tscale(NSTAG,sr(JR*OMEGA/9)),
             tscale(FQ_TAG,sr(-LN/(4*JR*qR*TNR**2))))
SOURCE_TAGS=[TAG_n1A,TAG_p1A,TAG_LA,TAG_LBN,TAG_LBP,TAG_LN,FQ_TAG]
assert len(SOURCE_TAGS)==NS and all(len(v)==NT for v in SOURCE_TAGS)

# Canonical endpoint and ordinary triangular normalization are retained as
# a finite coefficient DAG.  The last expression is 2*M*VSTAR at the same
# Omega, never a separate point or an arbitrary conic/weight root.
CANONICAL_COORDINATE_DAG=dict(
 basis=[EONE,QVEC,EAVEC,EBVEC],
 originalXi=SXI,originalMu=SMU,originalY=SY,definitionJ0=SJ0,
 coordinateEndpoint=[sm(sc(2),SM,sr(v)) for v in VSTAR],
 stages=PROJECTION_DAG,
 linearCoordinateIdentities=[
  "tau(eA)=tau(eB)=tau(q)=0; tau(1)=tau(q*q)=1",
  "eA_A-eA_B=eB_C-eB_D=1/2",
  "after Xi and J0: u=M*1+2*M*mu*q+2*M*y*eB",
  "after LP: omega=k*y and u=2*M*v(omega)",
  "after LH: u=2*M*v(Omega), x=1/2+Omega/3"],
 fullTrueNMatrixOrdinaryReturns=ID_RETURNS,
 conditionalJ=CONDITIONAL_J_DAG)

RAW=[]
SOURCE_DEN=[]
for label,value,base in zip(LABELS,VALUES,BASE_VALUES):
    paid(base)
    original_return("actual-seven-numerator-denominator-"+label,
                    value*base.d,base.n)
    RAW.append(base.n);SOURCE_DEN.append(base.d)
    STAT["sourceNumeratorReturns"]+=1

emit("ALL_SEVEN_LOW_ORIGINAL_VALUES_AND_ORDINARY_FACE_DAG_READY",
     fixedSourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
     actualSourceDenominators=[profile(p) for p in SOURCE_DEN],
     completeOriginalLabels=ORIGINAL_LABELS,
     exactNewFace="Xi=uA-uB=0",
     originalFifteenPreserved=True,
     addedDefinitionOnly="J0=tau(u)-M",
     allSevenFormedFirst=True,sourceEuclidStarted=False,
     actualThreeValueXRecovered=True,
     wholeCDQuadraticRetained=True,
     noOriginalABSupportPointsMerged=True,
     originalProjectionSteps=STAT["originalProjectionDAGSteps"],
     conditionalUnitWitnesses=STAT["conditionalUnitWitnesses"],
     allProjectionFiniteDifferencesOrdinary=True,
     originalCoordinateMultipliersExpanded=False,
     ordinaryOriginalDAGNodes=len(SDAG),
     ordinaryWeightQuotientDAGNodes=len(ARENA),
     universalOriginalBridgeReturns=UNIVERSAL_RETURNS,
     actualPaidAtoms=[dict(label=name,reason=why,**rprofile(value))
                      for name,value,why in OLD_ATOMS],
     scope="epsilon-plus intersect xi-zero; swapped epsilon-minus intersect y-zero",
     otherChartFaceCombinationsRetained=True,
     statistics=dict(STAT))

# Strip only factors supported by the literal actual old-unit product.
# This reduces input size without ever canceling an unpaid D content.
STRIPPED=[]
OLD_STRIP=[]
STRIP_DAG=[]
for i,p in enumerate(RAW):
    rem=p;unit=ONE;steps=[]
    while rem and int(rem.total_degree())>0:
        tick();gg=rem.gcd(SUPPORT)
        if int(gg.total_degree())<=0:break
        nxt=exact(rem,gg);steps.append((rem,gg,nxt))
        rem=nxt;unit=unit*gg
        STAT["sourcePaidFactorDivisions"]+=1
    assert unit*rem==p
    paid_den(unit)
    STRIPPED.append(rem);OLD_STRIP.append(unit);STRIP_DAG.append(steps)
emit("SEVEN_ACTUAL_SOURCE_DENOMINATORS_AND_OLD_UNIT_NORMALIZATION",
     fixedSourceOrder=LABELS,
     normalizedNumerators=[profile(p) for p in STRIPPED],
     actualRemovedOldUnits=[profile(p) for p in OLD_STRIP],
     literalOldSupport=profile(SUPPORT),
     actualOldSupportLCMReturns=len(OLD_SUPPORT_LCM_DAG),
     conditionalFaceUnitJRetainedWithOrdinaryWitness=True,
     anyUnknownPureDContentRemoved=False,
     completeSevenOrdinaryNumeratorBridges=True,
     allWholeWeightRootsRetained=True,
     statistics=dict(STAT))

# Arithmetic in QQ(D)[s].  Only the API/arithmetic pattern was read from
# the supplied reference source; no mathematical input from it is imported.
UZ,UO=fmpq_poly([]),fmpq_poly([1])
def uexact(a,b):
    tick();assert b
    q,r=divmod(a,b)
    assert not r and q*b==a
    STAT["exactDPolynomialProducts"]+=1
    return q
def from_univariate(p):
    return CTX.from_dict({(i,0):p[i] for i in range(int(p.degree())+1) if p[i]})
def to_univariate(p):
    data=p.to_dict()
    assert all(int(e[1])==0 for e in data)
    top=max((int(e[0]) for e in data),default=-1)
    coeffs=[fmpq(0)]*(top+1)
    for e,c in data.items():coeffs[int(e[0])]=c
    out=fmpq_poly(coeffs)
    assert from_univariate(out)==p
    return out
def uprofile(p):
    rows=[(i,str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    raw=json.dumps(rows,separators=(",",":")).encode()
    return dict(degree=int(p.degree()),terms=len(rows),
                sha256=hashlib.sha256(raw).hexdigest())

class QR:
    """Exact QQ(D), retaining only rational-function arithmetic here."""
    def __init__(self,n=0,d=None,reduce=True):
        if isinstance(n,QR):
            self.n,self.d=n.n,n.d
            return
        if not hasattr(n,"degree"):n=fmpq_poly([fmpq(n)])
        d=UO if d is None else d
        assert d
        if not n:
            self.n,self.d=UZ,UO
            return
        if reduce:
            gg=n.gcd(d)
            n,d=uexact(n,gg),uexact(d,gg)
        lc=d[int(d.degree())]
        self.n,self.d=n*(fmpq(1)/lc),d*(fmpq(1)/lc)
    def __bool__(self):return bool(self.n)
    def __neg__(self):return QR(-self.n,self.d,False)
    def __add__(self,other):
        other=QR(other)
        if not self:return other
        if not other:return self
        gg=self.d.gcd(other.d)
        a,b=uexact(self.d,gg),uexact(other.d,gg)
        return QR(self.n*b+other.n*a,a*other.d)
    __radd__=__add__
    def __sub__(self,other):return self+(-QR(other))
    def __rsub__(self,other):return QR(other)+(-self)
    def __mul__(self,other):
        other=QR(other)
        if not self or not other:return QR()
        a=self.n.gcd(other.d);b=other.n.gcd(self.d)
        return QR(uexact(self.n,a)*uexact(other.n,b),
                  uexact(self.d,b)*uexact(other.d,a),False)
    __rmul__=__mul__
    def __truediv__(self,other):
        other=QR(other);assert other
        return self*QR(other.d,other.n,False)
    def __eq__(self,other):
        other=QR(other)
        return self.n*other.d==other.n*self.d

def tr(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a
QONE=[QR(1)]
def qadd(a,b):
    return tr([(a[i] if i<len(a) else QR())+(b[i] if i<len(b) else QR())
               for i in range(max(len(a),len(b)))])
def qneg(a):return [-x for x in a]
def qsub(a,b):return qadd(a,qneg(b))
def qscale(a,c):
    c=QR(c);return tr([x*c for x in a])
def qmul(a,b):
    tick()
    if not a or not b:return []
    out=[QR() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if not x:continue
        for j,y in enumerate(b):
            if y:out[i+j]=out[i+j]+x*y
    return tr(out)
def qsum(values):
    out=[]
    for v in values:out=qadd(out,v)
    return out
def qeq(a,b):
    a,b=tr(a),tr(b)
    return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def qdivrem(a,b):
    tick();a,b=tr(a),tr(b);assert b
    original=list(a)
    out=[QR() for _ in range(max(0,len(a)-len(b)+1))]
    while a and len(a)>=len(b):
        tick();shift=len(a)-len(b)
        lead=a[-1]/b[-1]
        out[shift]=out[shift]+lead
        for j,c in enumerate(b):a[shift+j]=a[shift+j]-lead*c
        a=tr(a)
    out=tr(out)
    assert qeq(qadd(qmul(out,b),a),original)
    STAT["euclideanDivisions"]+=1
    return out,a
def qxgcd(a,b):
    a,b=tr(a),tr(b)
    if len(a)==1:
        left=[QR(1)/a[0]]
        assert qeq(qmul(left,a),QONE)
        STAT["sourceBezoutReturns"]+=1
        return list(QONE),left,[]
    r0,r1=list(a),list(b)
    s0,s1=list(QONE),[]
    t0,t1=[],list(QONE)
    while r1:
        quo,rem=qdivrem(r0,r1)
        r0,r1=r1,rem
        s0,s1=s1,qsub(s0,qmul(quo,s1))
        t0,t1=t1,qsub(t0,qmul(quo,t1))
    if r0:
        unit=QR(1)/r0[-1]
        r0,s0,t0=qscale(r0,unit),qscale(s0,unit),qscale(t0,unit)
    assert qeq(qadd(qmul(s0,a),qmul(t0,b)),r0)
    STAT["sourceBezoutReturns"]+=1
    return r0,s0,t0
def qfrom_mpoly(p):
    data=p.to_dict()
    top=max((int(e[1]) for e in data),default=-1)
    out=[]
    for j in range(top+1):
        c=CTX.from_dict({(int(e[0]),0):v for e,v in data.items() if int(e[1])==j})
        out.append(QR(to_univariate(c)))
    return tr(out)
def qprofile(a):
    rows=[]
    for j,c in enumerate(a):
        if c:
            rows.append([j,
                [[i,str(c.n[i])] for i in range(int(c.n.degree())+1) if c.n[i]],
                [[i,str(c.d[i])] for i in range(int(c.d.degree())+1) if c.d[i]]])
    raw=json.dumps(rows,separators=(",",":")).encode()
    return dict(sDegree=len(tr(a))-1,nonzeroCoefficients=len(rows),
                maxNumeratorDDegree=max((int(c.n.degree()) for c in a if c),default=-1),
                maxDenominatorDDegree=max((int(c.d.degree()) for c in a if c),default=-1),
                sha256=hashlib.sha256(raw).hexdigest())
def qden_lcm(values):
    den=UO
    for p in values:
        for c in p:
            if c:den=uexact(den,den.gcd(c.d))*c.d
    return den*(fmpq(1)/den[int(den.degree())])
def qscaled_mpoly(p,den):
    out=ZERO
    for j,c in enumerate(p):
        if c:out=out+from_univariate(c.n*uexact(den,c.d))*sp**j
    return out

QN=[qfrom_mpoly(p) for p in STRIPPED]
GEN=[]
TAGS=[[] for _ in range(NS)]
PREFIX_DAG=[]
for i,p in enumerate(QN):
    tick()
    oldgen=GEN
    GEN,left,right=qxgcd(GEN,p)
    TAGS=[qmul(left,tag) for tag in TAGS]
    TAGS[i]=qadd(TAGS[i],right)
    PREFIX_DAG.append((i,oldgen,left,right,GEN))
    emit("C26_DEFINITION_FIXED_SEVEN_PREFIX",
         sourceIndex=i,sourceLabel=LABELS[i],
         normalizedInput=profile(STRIPPED[i]),gcd=qprofile(GEN),
         completeLocalBezoutReturned=True,
         completeSevenSourcePrefixByExactBezoutComposition=True,
         allSevenOriginalSourcesAlreadyFormed=True,
         unknownDHeadInversionsAreInternalOnly=True,
         statistics=dict(STAT))

# This is the fixed registered parameter reconstruction, not a new generic
# target choice. A mismatch stops this invocation with its actual failure.
assert GEN and qeq(GEN,QONE)

# Only final actual coefficient denominators are now cleared.
# There is no assertion that any unknown D denominator is an old unit.
DEN_D=qden_lcm(TAGS+[GEN])
BETA=[qscaled_mpoly(tag,DEN_D) for tag in TAGS]
GEN_NUM=qscaled_mpoly(GEN,DEN_D)
assert sum((BETA[i]*STRIPPED[i] for i in range(NS)),ZERO)==GEN_NUM
STAT["ordinarySevenSourceReturns"]+=1

OLD_LCM=ONE
for value in OLD_STRIP:
    OLD_LCM=exact(OLD_LCM,OLD_LCM.gcd(value))*value
paid_den(OLD_LCM)
NUM_TAGS=[BETA[i]*exact(OLD_LCM,OLD_STRIP[i]) for i in range(NS)]
TARGET=OLD_LCM*GEN_NUM
assert sum((NUM_TAGS[i]*RAW[i] for i in range(NS)),ZERO)==TARGET
STAT["ordinarySevenSourceReturns"]+=1

# Cancel content only after all SEVEN actual ordinary numerator multipliers
# and the target are combined. This is exact polynomial division, not an
# inverse of that content, and preserves the ordinary identity on its zeros.
COMMON=TARGET
for tag in NUM_TAGS:COMMON=COMMON.gcd(tag)
assert COMMON
FINAL_TAGS=[exact(tag,COMMON) for tag in NUM_TAGS]
FINAL_TARGET=exact(TARGET,COMMON)
assert sum((FINAL_TAGS[i]*RAW[i] for i in range(NS)),ZERO)==FINAL_TARGET
STAT["ordinarySevenSourceReturns"]+=1
ACTUAL_TAGS=[FINAL_TAGS[i]*SOURCE_DEN[i] for i in range(NS)]
assert sum((Rat(ACTUAL_TAGS[i])*BASE_VALUES[i] for i in range(NS)),Rat())==Rat(FINAL_TARGET)
STAT["ordinarySevenSourceReturns"]+=1

FINAL_ORIGINAL_TAGS=[
 sa(*(sm(sr(E4(ACTUAL_TAGS[i])),SOURCE_TAGS[i][j]) for i in range(NS)))
 for j in range(NT)]
# BASIS_ORDINARY + ARENA returns every q_h/q_k remainder. SOURCE_TAGS and
# the checked universal bridges and four exact coordinate projections return
# the actual C/H/Ew/Pw/Nw sources and the added Xi face;
# the published full-mean/conic inverse transports their parameter errors.
# Original-coordinate denominators are previously paid units or the
# explicitly returned NEW-face y/J units; no generic difference is paid.
FINAL_ORDINARY_DAG=dict(
 actualScalarMultipliers=ACTUAL_TAGS,
 actualSourceNormalForms=[v.pid for v in VALUES],
 originalFifteenMultipliers=FINAL_ORIGINAL_TAGS[:15],
 newXiFaceMultiplier=FINAL_ORIGINAL_TAGS[15],
 originalDefinitionJ0Multiplier=FINAL_ORIGINAL_TAGS[16],
 completeWeightBasisQuotients=BASIS_ORDINARY,
 canonicalSamePointProjectionDAG=CANONICAL_COORDINATE_DAG,
 conditionalJOrdinaryWitness=CONDITIONAL_J_DAG,
 conditionalYOrdinaryWitness=
  "E=A*xi^2-B*y^2 unit, with the published seventh-power original certificate; xi=0",
 conditionalDenominatorRemoval=
  "finite geometric inverse of each literal 1+original-ideal error; no root selection",
 universalSourceReturns=UNIVERSAL_RETURNS,
 publishedInverseParameterBridges=[
  "full four mean recovery through its published original unit",
  "weighted trace=tau(C)-2*tau(H)-2*Pw-M*Ew",
  "Qrho ordinary transport through the true weight identities",
  "epsilon-plus conic chart ordinary errors Eplus/C and s*Eplus/C"],
 oldDenominatorProofDAG=PAID_DAG,
 actualOldSupportLCMProofDAG=OLD_SUPPORT_LCM_DAG)

emit("C26_DEFINITION_COMPLETE_ORIGINAL_DENOMINATOR_RETURN",
     genericGcd=qprofile(GEN),
     actualCoefficientClearing=uprofile(DEN_D),
     actualOldSourceUnitLCM=profile(OLD_LCM),
     allSevenCommonContent=profile(COMMON),
     literalOrdinaryTarget=profile(FINAL_TARGET),
     originalNumeratorMultipliers=[profile(p) for p in FINAL_TAGS],
     actualSevenSourceMultipliers=[profile(p) for p in ACTUAL_TAGS],
     completeOrdinarySevenNumeratorReturn=True,
     completeActualSevenDenominatorReturn=True,
     completeFifteenOriginalPlusXiAndDefinitionDAG=True,
     fullOriginalCoordinateMultipliersExpanded=False,
     unknownDDenominatorsNotDeclaredUnits=True,
     ordinaryWeightQuotientDAGNodes=len(ARENA),
     ordinaryOriginalCoefficientDAGNodes=len(SDAG),
     noPureDFactorizationOrFiberStageStarted=True,
     statistics=dict(STAT))

# Remove only ordinary factors of the actual old-unit support.  The
# remaining polynomial retains every unpaid D-zero face of this return.
REMAIN=FINAL_TARGET
REMOVED=ONE
TERMINAL_PAID_DAG=[]
while int(REMAIN.total_degree())>0:
    tick();common=REMAIN.gcd(SUPPORT)
    if int(common.total_degree())<=0:break
    nxt=exact(REMAIN,common)
    TERMINAL_PAID_DAG.append((REMAIN,common,nxt))
    REMAIN=nxt;REMOVED=REMOVED*common
    STAT["terminalPaidFactorDivisions"]+=1
assert REMOVED*REMAIN==FINAL_TARGET
paid_den(REMOVED)

# ---------------- NEW complete QQ constant-field target ----------------
# The preceding block reconstructs the registered C26 and its actual
# ordinary seven-source / seventeen-original DAG inside this SAME clock.
# It is a necessary parameter definition, not a separate repeated FIRST.
assert qeq(GEN,QONE)
assert all(int(e[1])==0 for e in REMAIN.to_dict())
C26_EXPECTED_SHA="740568041a4acc788bf907c1e71e80c849ccbe82dc4b22259cd8db38ee4f9c93"
C26_PROFILE=profile(REMAIN)
assert C26_PROFILE["degrees"]==[26,0]
assert C26_PROFILE["terms"]==27
assert C26_PROFILE["sha256"]==C26_EXPECTED_SHA
C26_U=to_univariate(REMAIN)
emit("REGISTERED_C26_PARAMETER_RECONSTRUCTED",
     priorSourceBlob="9275ecc05a12c1d4669fe11b0147e97621f20330",
     priorRun="46344511467",priorJob="141603574164",
     necessaryCover=C26_PROFILE,
     priorOrdinarySevenSourceAndSeventeenOriginalDAGRetained=True,
     sameAbsoluteClockIncludesReconstruction=True,
     noSeparateOldTargetInvocation=True,
     newCompleteQQFactorAndWholeSFieldTargetNotYetStarted=True,
     statistics=dict(STAT))

STAT.update(qqFactorProducts=0,constantFieldReductions=0,
            constantFieldInverseReturns=0,fieldPolynomialDivisions=0,
            fieldSourceBezoutReturns=0,fieldOrdinaryNumeratorReturns=0,
            fieldActualDenominatorReturns=0,fieldLiteralUnitReturns=0,
            fieldPaidSupportDivisions=0,globalPowerDAGSteps=0)

# fmpq_poly.factor returns all rational irreducible factors and their
# multiplicities. Normalize to monic without discarding its rational unit.
tick()
factor_content,factor_data=C26_U.factor()
FAC_SCALAR=fmpq(factor_content)
FACTORS=[]
for fac,exponent in factor_data:
    tick()
    exponent=int(exponent)
    assert exponent>0 and int(fac.degree())>0
    lead=fac[int(fac.degree())]
    monic=fac*(fmpq(1)/lead)
    assert monic[int(monic.degree())]==1
    FAC_SCALAR*=lead**exponent
    FACTORS.append((monic,exponent))
FACTORS.sort(key=lambda pair:
             (int(pair[0].degree()),
              tuple(str(pair[0][j]) for j in range(int(pair[0].degree())+1))))
factor_product=fmpq_poly([FAC_SCALAR])
for phi,exponent in FACTORS:
    tick()
    factor_product*=phi**exponent
    STAT["qqFactorProducts"]+=1
assert factor_product==C26_U
assert sum(int(phi.degree())*exponent for phi,exponent in FACTORS)==26
assert FACTORS
FACTOR_PROFILES=[
 dict(index=i,multiplicity=exponent,polynomial=uprofile(phi))
 for i,(phi,exponent) in enumerate(FACTORS)]
emit("COMPLETE_QQ_C26_FACTORIZATION_RETURNED",
     cover=C26_PROFILE,rationalUnit=uprofile(fmpq_poly([FAC_SCALAR])),
     factors=FACTOR_PROFILES,completeProductReturned=True,
     everyOriginalFactorMultiplicityRetained=True,
     fieldOrder="degree then full monic QQ coefficient-string tuple",
     noEmbeddingOrSRootSelected=True,
     statistics=dict(STAT))

# Whole K=QQ[D]/(phi), never an approximate root or a selected conjugate.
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
def xp(p):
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
        if c:out+=from_univariate(c.p)*sp**j
    assert keq(xp(out),a)
    return out
def kprofile(a):
    a=kt(a)
    rows=[[j,[[i,str(c.p[i])] for i in range(int(c.p.degree())+1) if c.p[i]]]
          for j,c in enumerate(a) if c]
    raw=json.dumps(rows,separators=(",",":")).encode()
    return dict(sDegree=len(a)-1,nonzeroCoefficients=len(rows),
                coefficientFieldDegree=int(PHI.degree()),
                canonicalBytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

# Store complete ordinary certificates in memory; publish only profiles.
# All actual polynomial coefficients have QQ coefficients, not field objects.
FIELD_CERTIFICATES=[]
RETAINED_FIELDS=[]
ABSENT_FIELDS=[]
CLOSED_FIELDS=[]
FIELD_PREFIX_PROFILES=[]

def ordinary_field_return(index,phi,exponent,field_inputs,
                          field_tags,literal_target,kind,
                          selected_labels,power):
    tick()
    phi_m=from_univariate(phi)
    target_field=xp(literal_target)
    assert keq(ksum(km(field_tags[j],field_inputs[j]) for j in range(NS)),
               target_field)
    lifts=[klift(tag) for tag in field_tags]
    difference=literal_target-sum(
        (lifts[j]*STRIPPED[j] for j in range(NS)),ZERO)
    phi_coefficient=exact(difference,phi_m)
    assert sum((lifts[j]*STRIPPED[j] for j in range(NS)),ZERO)+\
           phi_coefficient*phi_m==literal_target
    # Return every removed actual old source factor by positive multiplication.
    numerator_tags=[
        lifts[j]*exact(OLD_LCM,OLD_STRIP[j]) for j in range(NS)]
    literal_ordinary_target=OLD_LCM*literal_target
    phi_tag=OLD_LCM*phi_coefficient
    assert sum((numerator_tags[j]*RAW[j] for j in range(NS)),ZERO)+\
           phi_tag*phi_m==literal_ordinary_target
    STAT["fieldOrdinaryNumeratorReturns"]+=1
    actual_tags=[numerator_tags[j]*SOURCE_DEN[j] for j in range(NS)]
    assert sum((Rat(actual_tags[j])*BASE_VALUES[j] for j in range(NS)),Rat())+\
           Rat(phi_tag*phi_m)==Rat(literal_ordinary_target)
    STAT["fieldActualDenominatorReturns"]+=1
    # This is a literal original-unit product, not an arbitrary lift of a
    # residue-field representative. No unknown norm is being inverted.
    paid_den(literal_target)
    paid_den(literal_ordinary_target)
    STAT["fieldLiteralUnitReturns"]+=1
    original_tags=[
        sa(*(sm(sr(E4(actual_tags[j])),SOURCE_TAGS[j][i])
             for j in range(NS))) for i in range(NT)]
    record=dict(
        index=index,phi=phi,multiplicity=exponent,
        target=literal_ordinary_target,phiMultiplier=phi_tag,
        numeratorMultipliers=numerator_tags,actualMultipliers=actual_tags,
        originalSeventeenMultipliers=original_tags,
        selectedOldLabels=list(selected_labels),supportPower=power,kind=kind)
    FIELD_CERTIFICATES.append(record)
    if kind=="IDENTICALLY_ZERO_LITERAL_OLD_UNIT":
        ABSENT_FIELDS.append(index)
    else:
        CLOSED_FIELDS.append(index)
    emit("WHOLE_QQ_FIELD_ORDINARY_SEVEN_PLUS_PHI_RETURNED",
         fieldIndex=index,factorMultiplicity=exponent,
         constantField=uprofile(phi),targetKind=kind,
         selectedLiteralOldUnitLabels=selected_labels,supportPower=power,
         literalOrdinaryTarget=profile(literal_ordinary_target),
         numeratorMultipliers=[profile(p) for p in numerator_tags],
         actualSevenMultipliers=[profile(p) for p in actual_tags],
         phiMultiplier=profile(phi_tag),
         allSevenNumeratorsOrdinarilyReturned=True,
         allSevenActualDenominatorsOrdinarilyReturned=True,
         completeSeventeenOriginalPlusPhiDAGConstructed=True,
         noUnknownNormOrSDependentInverseUsed=True,
         allConjugatesAndAllSRootsRetained=True,
         originalFactorMultiplicityRetained=True,
         arbitraryResidueLiftNotClaimedAsGlobalUnit=True,
         statistics=dict(STAT))

for index,(phi,exponent) in enumerate(FACTORS):
    tick()
    PHI=phi
    KINV_CACHE.clear()
    # All seven actual numerators and seven stripped numerators are formed
    # in the entire field before any source ideal calculation or exclusion.
    field_raw=[xp(p) for p in RAW]
    field_inputs=[xp(p) for p in STRIPPED]
    field_den=[xp(p) for p in SOURCE_DEN]
    field_strip=[xp(p) for p in OLD_STRIP]
    for j in range(NS):
        assert keq(field_raw[j],km(field_strip[j],field_inputs[j]))
    field_atoms=[xp(value.n) for label,value,reason in OLD_ATOMS]
    emit("WHOLE_QQ_FIELD_ALL_SEVEN_ORIGINAL_SOURCES_FORMED",
         fieldIndex=index,factorMultiplicity=exponent,
         constantField=uprofile(phi),
         sevenActualNumerators=[kprofile(p) for p in field_raw],
         sevenActualDenominators=[kprofile(p) for p in field_den],
         sevenOldUnitStrippedNumerators=[kprofile(p) for p in field_inputs],
         allSevenOldFactorIdentitiesReturned=True,
         completeFieldNoRootSelection=True,
         statistics=dict(STAT))

    forbidden=[j for j,p in enumerate(field_atoms) if not p]
    if forbidden:
        j=forbidden[0]  # Fixed original old-support order.
        label,value,reason=OLD_ATOMS[j]
        assert not xp(value.n)
        ordinary_field_return(index,phi,exponent,field_inputs,
                              [[] for _ in range(NS)],value.n,
                              "IDENTICALLY_ZERO_LITERAL_OLD_UNIT",
                              [label],1)
        continue

    # If one of these were zero, a literal old-unit numerator would have
    # vanished identically; the preceding complete old-atom scan covers it.
    assert all(field_den)
    assert all(field_strip)

    fg=[]
    ftags=[[] for _ in range(NS)]
    prefix=[]
    for j,p in enumerate(field_inputs):
        tick()
        previous=fg
        fg,left,right=kxgcd(fg,p)
        ftags=[km(left,tag) for tag in ftags]
        ftags[j]=ka(ftags[j],right)
        assert keq(ksum(km(ftags[k],field_inputs[k]) for k in range(NS)),fg)
        prefix.append(dict(sourceIndex=j,sourceLabel=LABELS[j],
                           gcd=kprofile(fg)))
        emit("WHOLE_QQ_FIELD_FIXED_SEVEN_SOURCE_PREFIX_RETURNED",
             fieldIndex=index,factorMultiplicity=exponent,
             sourceIndex=j,sourceLabel=LABELS[j],
             actualInput=kprofile(p),gcd=kprofile(fg),
             ordinaryFieldBezoutReturned=True,
             allSevenOriginalSourcesAlreadyFormed=True,
             statistics=dict(STAT))
    FIELD_PREFIX_PROFILES.append(dict(index=index,prefixes=prefix))

    if not fg:
        assert all(not p for p in field_inputs)
        RETAINED_FIELDS.append(dict(
            index=index,phi=phi,multiplicity=exponent,
            reason="ALL_SEVEN_ZERO_AND_NO_IDENTICALLY_ZERO_OLD_UNIT"))
        emit("WHOLE_QQ_FIELD_RETAINED",
             fieldIndex=index,factorMultiplicity=exponent,
             reason="all seven sources zero; entire s-line retained",
             allSRootsAndMultiplicitiesRetained=True,
             noAdditionalModuleOrNewSourceStarted=True,
             statistics=dict(STAT))
        continue

    if len(fg)==1:
        assert keq(fg,[KQ(1)])
        ordinary_field_return(index,phi,exponent,field_inputs,
                              ftags,ONE,"UNIT_GCD",[],0)
        continue

    # A single fixed support test after the complete seven-source gcd.
    # Iterate the literal old atoms in their original order. Repeated gcd
    # removal retains the multiplicity bound deg_s(g); no root is chosen.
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
            reason="UNPAID_S_FACTOR_RETAINED",
            originalGcd=kprofile(fg),unpaidGcd=kprofile(unpaid)))
        emit("WHOLE_QQ_FIELD_RETAINED",
             fieldIndex=index,factorMultiplicity=exponent,
             reason="nonconstant gcd has an unpaid s-factor",
             completeSevenSourceGcd=kprofile(fg),
             entireUnpaidSFactor=kprofile(unpaid),
             originalGcdMultiplicityRetained=True,
             allConjugatesRetained=True,
             supportTestSteps=len(support_steps),
             noAdditionalModuleOrNewSourceStarted=True,
             statistics=dict(STAT))
        continue

    assert selected
    power=len(fg)-1
    support_literal=ONE
    support_field=[KQ(1)]
    selected_labels=[]
    for j in selected:
        label,value,reason=OLD_ATOMS[j]
        support_literal*=value.n
        support_field=km(support_field,field_atoms[j])
        selected_labels.append(label)
    paid_den(support_literal)
    literal_target=support_literal**power
    field_target=kpower(support_field,power)
    assert keq(xp(literal_target),field_target)
    quotient=kexact(field_target,fg)
    target_tags=[km(quotient,tag) for tag in ftags]
    assert keq(ksum(km(target_tags[j],field_inputs[j]) for j in range(NS)),
               field_target)
    ordinary_field_return(index,phi,exponent,field_inputs,
                          target_tags,literal_target,
                          "LITERAL_OLD_SUPPORT_TO_GCD_DEGREE",
                          selected_labels,power)

# ---------------- Ordinary global multiplicity transport ----------------
# This is a finite DAG, not an unperformed expansion of huge coefficients.
#
# For every closed factor we have the CHECKED literal identity
#   L_i = sum_j A_ij F_j + B_i phi_i,
# with L_i an actual previously paid unit product.
# Set Lprod=prod L_i^e_i, Bprod=prod B_i^e_i, Fclosed=prod phi_i^e_i.
# The exact difference-of-powers and telescoping recurrences below give
#   Lprod - Bprod*Fclosed = sum of the same 17 original generators.
# Let Cret be the product of retained factors with ORIGINAL multiplicities.
# C26=FAC_SCALAR*Fclosed*Cret and the registered original return is
# REMOVED*C26=FINAL_TARGET. Thus
#   REMOVED*Cret*Lprod
#     = REMOVED*Cret*(Lprod-Bprod*Fclosed)
#       + (Bprod/FAC_SCALAR)*FINAL_TARGET
# belongs to the same original ideal. The only division is the nonzero
# rational factor content. All factor multiplicities, including repeated
# closed factors, occur exactly. This is not a reduced-fiber inference.
retained_indices={r["index"] for r in RETAINED_FIELDS}
C_RETAINED=UO
F_CLOSED=UO
for index,(phi,exponent) in enumerate(FACTORS):
    if index in retained_indices:C_RETAINED*=phi**exponent
    else:F_CLOSED*=phi**exponent
assert F_CLOSED*C_RETAINED*FAC_SCALAR==C26_U
assert {r["index"] for r in FIELD_CERTIFICATES}==\
       set(range(len(FACTORS)))-retained_indices

GLOBAL_DIFF_TAGS=tzero()
GLOBAL_LPROD=SO
GLOBAL_BPHIPROD=SO
GLOBAL_BPROD=SO
GLOBAL_POWER_DAG=[]
for record in FIELD_CERTIFICATES:
    exponent=record["multiplicity"]
    ell_ref=sr(E4(record["target"]))
    b_ref=sr(E4(record["phiMultiplier"]))
    phi_ref=sr(E4(from_univariate(record["phi"])))
    bphi_ref=sm(b_ref,phi_ref)
    power_difference=sa(*(
        sm(spow(ell_ref,exponent-1-j),spow(bphi_ref,j))
        for j in range(exponent)))
    delta_tags=tscale(record["originalSeventeenMultipliers"],power_difference)
    old_diff=list(GLOBAL_DIFF_TAGS)
    old_bphi=GLOBAL_BPHIPROD
    ell_power=spow(ell_ref,exponent)
    bphi_power=spow(bphi_ref,exponent)
    GLOBAL_DIFF_TAGS=tadd(tscale(old_diff,ell_power),
                          tscale(delta_tags,old_bphi))
    GLOBAL_LPROD=sm(GLOBAL_LPROD,ell_power)
    GLOBAL_BPHIPROD=sm(old_bphi,bphi_power)
    GLOBAL_BPROD=sm(GLOBAL_BPROD,spow(b_ref,exponent))
    GLOBAL_POWER_DAG.append(dict(
        factorIndex=record["index"],exponent=exponent,
        literalUnit=ell_ref,phi=phi_ref,phiMultiplier=b_ref,
        completeDifferenceOfPowers=power_difference,
        newSeventeenDifferenceMultipliers=list(GLOBAL_DIFF_TAGS)))
    STAT["globalPowerDAGSteps"]+=exponent

retained_m=from_univariate(C_RETAINED)
rem_ret_ref=sr(E4(REMOVED*retained_m))
global_old_coefficient=sm(sc(fmpq(1)/FAC_SCALAR),GLOBAL_BPROD)
GLOBAL_ORIGINAL_TAGS=tadd(
    tscale(GLOBAL_DIFF_TAGS,rem_ret_ref),
    tscale(FINAL_ORIGINAL_TAGS,global_old_coefficient))
GLOBAL_LITERAL_TARGET=sm(rem_ret_ref,GLOBAL_LPROD)
GLOBAL_UNIT_FACTOR=sm(sr(E4(REMOVED)),GLOBAL_LPROD)
GLOBAL_ORDINARY_DAG=dict(
    originalLabels=ORIGINAL_LABELS,
    originalSeventeenMultipliers=GLOBAL_ORIGINAL_TAGS,
    literalTarget=GLOBAL_LITERAL_TARGET,
    literalOldUnitFactor=GLOBAL_UNIT_FACTOR,
    retainedPureDCover=retained_m,
    registeredC26OriginalReturn=FINAL_ORDINARY_DAG,
    completeQQFactorProduct=(FAC_SCALAR,FACTORS),
    completeOrdinaryFieldReturns=FIELD_CERTIFICATES,
    originalMultiplicityPowerDAG=GLOBAL_POWER_DAG,
    completeWeightBasisQuotients=BASIS_ORDINARY,
    conditionalDenominatorRemoval=FINAL_ORDINARY_DAG["conditionalDenominatorRemoval"],
    canonicalSamePointProjectionDAG=CANONICAL_COORDINATE_DAG,
    conditionalJOrdinaryWitness=CONDITIONAL_J_DAG,
    oldDenominatorProofDAG=PAID_DAG)

all_closed=not RETAINED_FIELDS
emit("FINAL",
     status="ENTIRE_NAMED_EPSILON_PLUS_XI_ZERO_FACE_EXCLUDED"
            if all_closed else "COMPLETE_RETAINED_QQ_FIELD_COVER",
     originalC26=C26_PROFILE,
     originalFactorMultiplicities=[r["multiplicity"] for r in FACTOR_PROFILES],
     absentWholeFields=ABSENT_FIELDS,closedWholeFields=CLOSED_FIELDS,
     retainedWholeFields=[
         dict(index=r["index"],multiplicity=r["multiplicity"],
              factor=uprofile(r["phi"]),reason=r["reason"])
         for r in RETAINED_FIELDS],
     necessaryRetainedPureDCover=uprofile(C_RETAINED),
     everyFactorProcessedInFixedOrder=True,
     everySuccessfulFieldOrdinarySevenPlusPhiReturned=True,
     allActualSevenDenominatorsReturned=True,
     completeSeventeenOriginalGlobalPowerDAGConstructed=True,
     originalFactorThicknessRetained=True,
     globalExpandedPolynomialMultipliersClaimed=False,
     globalReturnProof="checked local identities plus explicit power-difference and product DAG",
     literalGlobalOldUnitTargetWhenAllFieldsClose=True,
     wholeNamedPlusXiZeroFaceExcluded=all_closed,
     swappedMinusYZeroSameScope=True,
     otherChartFaceCombinationsRetained=True,
     wholeUniqueTwoPairExcluded=False,
     ordinaryISPCompleted=False,
     noOldFrozenTailResumed=True,noPilot=True,
     originalDAGNodes=len(SDAG),weightDAGNodes=len(ARENA),
     statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
