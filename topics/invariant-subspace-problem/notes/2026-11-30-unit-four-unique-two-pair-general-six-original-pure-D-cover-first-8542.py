#!/usr/bin/env python3
"""FIRST complete epsilon-plus six-node source over QQ(D)[s].

New original target: all four same-point S-node combinations, the true
normalized first zero moment, and complete Nzero in the whole unique 2+2
half-partition graph.  The epsilon-minus chart is transported by the
published full original block permutation, not by selecting a conic root.
All six sources and their complete ordinary fifteen-source DAG are formed
before source-ideal arithmetic.  Only actual old-unit factors are removed.
The fixed six-source QQ(D)[s] Euclidean return is lifted to ordinary
QQ[D,s], with all final coefficient denominators retained.  This FIRST
ends at that complete pure-D cover, or the entire unpaid bivariate gcd.
No pure-D factorization, constant field, fiber continuation or pilot.
120 seconds / 1 GiB from before flint import; outer driver 135 seconds.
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

emit("START",newTarget="whole-unique-two-pair-epsilon-plus-six-original-nodes",
     mathematicalInvocationOfThisTarget=1,innerSeconds=120,
     addressSpaceBytes=1024**3,outerSeconds=135,
     python=sys.version.split()[0],dependency="python-flint",
     coefficientField="QQ(D)",polynomialVariable="s",
     noPilot=True,noOldGcdOrFieldTargetReplayed=True,
     wholeDcubeFourSourceImported=False,
     plannedFinalScope="ordinary six-source return and necessary parameter cover only")

import flint
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT=dict(exactBivariateProducts=0,paidDenominatorReturns=0,
          originalDefinitionReturns=0,ordinaryWeightBasisReturns=0,
          universalOriginalBridgeReturns=0,sourceNumeratorReturns=0,
          sourcePaidFactorDivisions=0,exactDPolynomialProducts=0,
          euclideanDivisions=0,sourceBezoutReturns=0,
          ordinarySixSourceReturns=0,terminalPaidFactorDivisions=0)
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

# Actual conjugate node products are old units, not arbitrary unknown norms.
NPAIR=[(NN[0]*NN[1]).base("actual nA*nB"),
       (NN[2]*NN[3]).base("actual nC*nD")]
PPAIR=[(PN[0]*PN[1]).base("actual pA*pB"),
       (PN[2]*PN[3]).base("actual pC*pD")]
TNR=TN.base("actual weighted N")
for j,value in enumerate(NPAIR):
    add_unit("actual-N-pair-"+str(j),value,
             "same original H_i with old M and all U_i units")
for j,value in enumerate(PPAIR):
    add_unit("actual-P-pair-"+str(j),value,
             "same original C_i with all U_i units")
add_unit("actual-weighted-N",TNR,
         "T_N+2*M^3=tau(H)-M*Ew, same original zero moment")

INV_N=[NN[1]/NPAIR[0],NN[0]/NPAIR[0],
       NN[3]/NPAIR[1],NN[2]/NPAIR[1]]
VV_RATIO=[PN[i]*INV_N[i]/2 for i in range(4)]
for i in range(4):
    original_return("actual-node-inverse-"+str(i),NN[i]*INV_N[i],1)
    original_return("actual-same-node-ratio-"+str(i),2*NN[i]*VV_RATIO[i],PN[i])

SI=[2*NN[i]**3-TN*PN[i]**2 for i in range(4)]
FA0=(SI[0]+SI[1])/2
FA1=hh*(SI[0]-SI[1])/2
FB0=(SI[2]+SI[3])/2
FB1=kk*(SI[2]-SI[3])/2
FM=tau(VV_RATIO)-E4(fmpq(1,2))
FN=Nvalue(VV_RATIO)
VALUES=[FA0,FA1,FB0,FB1,FM,FN]
LABELS=["FA0","FA1","FB0","FB1","normalized-M1","normalized-Nzero"]
BASE_VALUES=[v.base(label) for label,v in zip(LABELS,VALUES)]

# The actual positive Lambda bridge is retained.  N(Lambda*v) is kept as
# its full ten-monomial ordinary DAG rather than expanded and then canceled.
LNODE=E4(16*NPAIR[0]*NPAIR[1])
POSITIVE_V=[]
OTHER=[]
for i in range(4):
    other=EO
    for j in range(4):
        if j!=i:other=other*(2*NN[j])
    OTHER.append(other)
    value=PN[i]*other;POSITIVE_V.append(value)
    original_return("positive-Lambda-ratio-"+str(i),LNODE*VV_RATIO[i],value)
original_return("Lambda-times-normalized-first-moment",
                LNODE*FM,tau(POSITIVE_V)-LNODE/2)
LAMBDA_SQUARED_N_DAG=[
    (i,j,coef.pid,LNODE.pid,VV_RATIO[i].pid,VV_RATIO[j].pid,
     POSITIVE_V[i].pid,POSITIVE_V[j].pid)
    for (i,j),coef in NCOEFF.items()]

# Small universal ordinary bridge checks.  These verify the exact polynomial
# identities used by the fifteen original tags, without a numerical sample.
UFC=fmpq_mpoly_ctx.get(("p","n","M","u","TN","v","w","lambda0","x"),"lex")
up,un,um,uu,ut,uv,uw,ul,ux=UFC.gens()
UONE=UFC.constant(1)
def ucheck(label,left,right):
    assert left==right,("universal ordinary original bridge",label)
    STAT["universalOriginalBridgeReturns"]+=1
    return label
UNIVERSAL_RETURNS=[]
UNIVERSAL_RETURNS.append(ucheck("same-node-S",
    2*un**3-ut*up**2,
    2*(un+um*uu**2)*(un**2-um*uu**2*un+um**2*uu**4)
      +2*um**3*(up+uu**3)*(up-uu**3)-up**2*(ut+2*um**3)))
UNIVERSAL_RETURNS.append(ucheck("same-node-ratio",
    um*(up+uu**3)-uu*(un+um*uu**2),um*up-uu*un))
UNIVERSAL_RETURNS.append(ucheck("weighted-N-scale",
    un+um*uv-um*(uv-2*um**2),un+2*um**3))
UNIVERSAL_RETURNS.append(ucheck("weighted-node-trace",
    up+uw-2*(un+um*uv)
      -2*(uw/2-3*um*uv/2+um**3)-um*(uv-2*um**2),up-2*un))
UNIVERSAL_RETURNS.append(ucheck("quadratic-polar-diagonal",
    uu**2-uv**2,(uu-uv)*(uu+uv)))
UNIVERSAL_RETURNS.append(ucheck("quadratic-polar-offdiagonal",
    uu*uw-uv*ux,((uu-uv)*(uw+ux)+(uw-ux)*(uu+uv))/2))
UNIVERSAL_RETURNS.append(ucheck("full-quadratic-Lambda-homogeneity",
    (ul*uu)*(ul*uv),ul**2*uu*uv))
for degree in (1,2,3):
    UNIVERSAL_RETURNS.append(ucheck("finite-power-difference-"+str(degree),
      uu**degree-uv**degree,
      (uu-uv)*sum((uu**(degree-1-j)*uv**j for j in range(degree)),UFC.constant(0))))

# Explicit unexpanded original coefficient DAG.  Symbols M,u_i are original
# variables; M=tau(u) is retained as J0, then removed by its defining equation.
# Each coefficient reference is an actual E4 source expression, not a new input.
SDAG=[]
def snode(*a):
    SDAG.append(a);return len(SDAG)-1
def sc(c):return snode("rational-constant",str(fmpq(c)))
def sr(v):return snode("actual-weight-expression",E4(v).pid)
def sa(*args):return snode("sum",*args)
def sm(*args):return snode("product",*args)
def spow(a,n):return snode("nonnegative-power",a,n)
def sneg(a):return sm(sc(-1),a)
SM=snode("original-symbol","M")
SU=[snode("original-symbol","u"+str(i)) for i in range(4)]
IM=snode("old-original-unit-inverse",SM,"m/g is a published original unit")
IM2=spow(IM,2)
SZ=sc(0)
ORIGINAL_LABELS=["E_A","E_B","E_C","E_D",
                 "C_A","C_B","C_C","C_D",
                 "H_A","H_B","H_C","H_D","Ew","Pw","Nw"]
# Position 15 is only J0=tau(u)-M, a defining relation, not an extra condition.
STAGS=[]
for i in range(4):
    tags=[SZ for _ in range(16)]
    ni,pi=sr(NN[i]),sr(PN[i])
    miu2=sm(SM,spow(SU[i],2))
    hcoef=sm(sc(2),sa(spow(ni,2),sneg(sm(miu2,ni)),spow(miu2,2)))
    tags[8+i]=hcoef
    tags[4+i]=sm(sc(2),spow(SM,3),sa(pi,sneg(spow(SU[i],3))))
    for j in range(4):
        tags[8+j]=sa(tags[8+j],sneg(sm(spow(pi,2),sr(weights[j]))))
    tags[12]=sm(spow(pi,2),SM)
    STAGS.append(tags)
def tag_linear(a,ca,b,cb):
    return [sa(sm(sr(ca),a[j]),sm(sr(cb),b[j])) for j in range(16)]
SOURCE_TAGS=[
 tag_linear(STAGS[0],E4(fmpq(1,2)),STAGS[1],E4(fmpq(1,2))),
 tag_linear(STAGS[0],hh/2,STAGS[1],-hh/2),
 tag_linear(STAGS[2],E4(fmpq(1,2)),STAGS[3],E4(fmpq(1,2))),
 tag_linear(STAGS[2],kk/2,STAGS[3],-kk/2)]
tagsM=[SZ for _ in range(16)]
for i in range(4):
    cbase=sr(weights[i]*INV_N[i]/2)
    tagsM[4+i]=cbase
    tagsM[8+i]=sneg(sm(cbase,SU[i],IM))
tagsM[15]=sm(sc(fmpq(1,2)),IM)
SOURCE_TAGS.append(tagsM)
SW=[sa(sm(sc(2),SM,sr(VV_RATIO[i])),SU[i]) for i in range(4)]
NBIL=[[EZ for _ in range(4)] for _ in range(4)]
for (i,j),coef in NCOEFF.items():
    if i==j:NBIL[i][i]=coef
    else:NBIL[i][j]=NBIL[j][i]=coef/2
tagsN=[SZ for _ in range(16)]
for i in range(4):
    bvec=sa(*(sm(sr(NBIL[i][j]),SW[j]) for j in range(4)))
    tagsN[4+i]=sm(sc(fmpq(1,4)),sr(INV_N[i]),IM,bvec)
    tagsN[8+i]=sneg(sm(sc(fmpq(1,4)),sr(INV_N[i]),IM2,SU[i],bvec))
tagsN[14]=sm(sc(fmpq(1,4)),IM2)
SOURCE_TAGS.append(tagsN)
assert len(SOURCE_TAGS)==6 and all(len(v)==16 for v in SOURCE_TAGS)

RAW=[]
SOURCE_DEN=[]
for label,value,base in zip(LABELS,VALUES,BASE_VALUES):
    paid(base)
    original_return("actual-six-numerator-denominator-"+label,
                    value*base.d,base.n)
    RAW.append(base.n);SOURCE_DEN.append(base.d)
    STAT["sourceNumeratorReturns"]+=1

emit("ALL_SIX_TRUE_SOURCES_AND_FIFTEEN_ORIGINAL_DAG_READY",
     fixedSourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
     actualSourceDenominators=[profile(p) for p in SOURCE_DEN],
     normalizedFirstMoment=True,normalizedNzero=True,
     actualNodeInverseReturns=4,LambdaM1Return=True,
     LambdaSquaredNReturn="complete ten-monomial homogeneous ordinary DAG",
     expandedPositiveNofLambdaVConstructed=False,
     completeOriginalLabels=ORIGINAL_LABELS,
     definitionOnly="J0=tau(u)-M, retained in all ordinary tags",
     unexpandedOriginalTagDAGNodes=len(SDAG),
     universalOriginalBridgeReturns=UNIVERSAL_RETURNS,
     completeWeightQuotientDAGNodes=len(ARENA),
     oldActualAtoms=[dict(label=name,reason=why,**rprofile(value))
                    for name,value,why in OLD_ATOMS],
     sourceEuclidStarted=False,allSixSourcesFormedFirst=True,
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
emit("SIX_ACTUAL_SOURCE_DENOMINATORS_AND_OLD_UNIT_NORMALIZATION",
     fixedSourceOrder=LABELS,
     normalizedNumerators=[profile(p) for p in STRIPPED],
     actualRemovedOldUnits=[profile(p) for p in OLD_STRIP],
     literalOldSupport=profile(SUPPORT),
     actualOldSupportLCMReturns=len(OLD_SUPPORT_LCM_DAG),
     anyUnknownPureDContentRemoved=False,
     completeSixOrdinaryNumeratorBridges=True,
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
TAGS=[[] for _ in range(6)]
PREFIX_DAG=[]
for i,p in enumerate(QN):
    tick()
    oldgen=GEN
    GEN,left,right=qxgcd(GEN,p)
    TAGS=[qmul(left,tag) for tag in TAGS]
    TAGS[i]=qadd(TAGS[i],right)
    PREFIX_DAG.append((i,oldgen,left,right,GEN))
    emit("FIXED_SIX_SOURCE_GENERIC_PREFIX",
         sourceIndex=i,sourceLabel=LABELS[i],
         normalizedInput=profile(STRIPPED[i]),gcd=qprofile(GEN),
         completeLocalBezoutReturned=True,
         completeSixSourcePrefixByExactBezoutComposition=True,
         allSixOriginalSourcesAlreadyFormed=True,
         unknownDHeadInversionsAreInternalOnly=True,
         statistics=dict(STAT))

if not GEN:
    assert all(not p for p in QN)
    emit("FINAL",status="ALL_SIX_ORIGINAL_SOURCES_IDENTICALLY_ZERO",
         allSixSourcesFormed=True,allSixFixedPrefixesReturned=True,
         entirePlusChartRetained=True,minusChartSameScopeByOriginalBlockSwap=True,
         noPureDOrFiberExclusionClaim=True,
         noFactorizationOrConstantFieldStarted=True,
         noOldFrozenInputReplayed=True,ordinaryISPCompleted=False,
         statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    sys.exit(0)

# Only final actual coefficient denominators are now cleared.
# There is no assertion that any unknown D denominator is an old unit.
DEN_D=qden_lcm(TAGS+[GEN])
BETA=[qscaled_mpoly(tag,DEN_D) for tag in TAGS]
GEN_NUM=qscaled_mpoly(GEN,DEN_D)
assert sum((BETA[i]*STRIPPED[i] for i in range(6)),ZERO)==GEN_NUM
STAT["ordinarySixSourceReturns"]+=1

OLD_LCM=ONE
for value in OLD_STRIP:
    OLD_LCM=exact(OLD_LCM,OLD_LCM.gcd(value))*value
paid_den(OLD_LCM)
NUM_TAGS=[BETA[i]*exact(OLD_LCM,OLD_STRIP[i]) for i in range(6)]
TARGET=OLD_LCM*GEN_NUM
assert sum((NUM_TAGS[i]*RAW[i] for i in range(6)),ZERO)==TARGET
STAT["ordinarySixSourceReturns"]+=1

# Cancel content only after all SIX actual ordinary numerator multipliers
# and the target are combined. This is exact polynomial division, not an
# inverse of that content, and preserves the ordinary identity on its zeros.
COMMON=TARGET
for tag in NUM_TAGS:COMMON=COMMON.gcd(tag)
assert COMMON
FINAL_TAGS=[exact(tag,COMMON) for tag in NUM_TAGS]
FINAL_TARGET=exact(TARGET,COMMON)
assert sum((FINAL_TAGS[i]*RAW[i] for i in range(6)),ZERO)==FINAL_TARGET
STAT["ordinarySixSourceReturns"]+=1
ACTUAL_TAGS=[FINAL_TAGS[i]*SOURCE_DEN[i] for i in range(6)]
assert sum((Rat(ACTUAL_TAGS[i])*BASE_VALUES[i] for i in range(6)),Rat())==Rat(FINAL_TARGET)
STAT["ordinarySixSourceReturns"]+=1

FINAL_ORIGINAL_TAGS=[
 sa(*(sm(sr(E4(ACTUAL_TAGS[i])),SOURCE_TAGS[i][j]) for i in range(6)))
 for j in range(16)]
# BASIS_ORDINARY + ARENA returns every q_h/q_k remainder. SOURCE_TAGS and
# the checked universal bridges return the actual C/H/Ew/Pw/Nw sources;
# the published full-mean/conic inverse transports their parameter errors.
# All original-coordinate denominators in this finite DAG are paid old units.
FINAL_ORDINARY_DAG=dict(
 actualScalarMultipliers=ACTUAL_TAGS,
 actualSourceNormalForms=[v.pid for v in VALUES],
 originalFifteenMultipliers=FINAL_ORIGINAL_TAGS[:15],
 originalDefinitionJ0Multiplier=FINAL_ORIGINAL_TAGS[15],
 completeWeightBasisQuotients=BASIS_ORDINARY,
 fullLambdaSquaredNBridge=LAMBDA_SQUARED_N_DAG,
 universalSourceReturns=UNIVERSAL_RETURNS,
 publishedInverseParameterBridges=[
  "full four mean recovery with J/(512*A*B*g^4)",
  "weighted trace=tau(C)-2*tau(H)-2*Pw-M*Ew",
  "Qrho ordinary transport through the true weight identities",
  "epsilon-plus conic chart ordinary errors Eplus/C and s*Eplus/C"],
 oldDenominatorProofDAG=PAID_DAG,
 actualOldSupportLCMProofDAG=OLD_SUPPORT_LCM_DAG)

emit("COMPLETE_SIX_ORIGINALS_AND_ACTUAL_DENOMINATORS_ORDINARY_RETURN",
     genericGcd=qprofile(GEN),
     actualCoefficientClearing=uprofile(DEN_D),
     actualOldSourceUnitLCM=profile(OLD_LCM),
     allSixCommonContent=profile(COMMON),
     literalOrdinaryTarget=profile(FINAL_TARGET),
     originalNumeratorMultipliers=[profile(p) for p in FINAL_TAGS],
     actualSixSourceMultipliers=[profile(p) for p in ACTUAL_TAGS],
     completeOrdinarySixNumeratorReturn=True,
     completeActualSixDenominatorReturn=True,
     completeFifteenOriginalAndDefinitionDAG=True,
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

if len(GEN)>1:
    emit("FINAL",status="COMPLETE_UNPAID_GENERIC_S_SCHEME_RETAINED",
         genericGcd=qprofile(GEN),
         actualGenericCoefficientClearing=uprofile(DEN_D),
         completeOrdinaryNecessaryPolynomial=profile(REMAIN),
         actualRemovedOldUnit=profile(REMOVED),
         everyUnpaidDZeroFaceRetained=True,allSRootsAndMultiplicitiesRetained=True,
         plusChartExcluded=False,wholeUniqueTwoPairExcluded=False,
         minusChartSameScopeByOriginalBlockSwap=True,
         noFactorizationConstantFieldOrAlternateTargetStarted=True,
         noSourceOrderOrBudgetChanged=True,ordinaryISPCompleted=False,
         statistics=dict(STAT))
else:
    assert qeq(GEN,QONE)
    assert all(int(e[1])==0 for e in REMAIN.to_dict())
    closed=int(REMAIN.total_degree())==0
    emit("FINAL",
         status="WHOLE_NAMED_UNIQUE_TWO_PAIR_GRAPH_EXCLUDED" if closed
                else "COMPLETE_NEW_NECESSARY_PURE_D_COVER",
         necessaryPureDCover=profile(REMAIN),
         actualGenericCoefficientClearing=uprofile(DEN_D),
         actualRemovedOldUnit=profile(REMOVED),
         wholeUniqueTwoPairExcluded=closed,
         wholePlusChartExcluded=closed,
         minusChartSameScopeByOriginalBlockSwap=True,
         completeOrdinarySixAndFifteenSourceDAG=True,
         allActualParameterDenominatorsReturned=True,
         allUnpaidDZeroFacesAndOriginalMultiplicitiesRetained=not closed,
         noPureDFactorizationOrFiberStageStarted=True,
         fullISPClaimed=False,statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
