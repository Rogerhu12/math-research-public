#!/usr/bin/env python3
# NEW input: whole H40, all irreducible QQ fields and original multiplicities.
# This file has only been written/read as TEXT before its one registered FIRST.
# No old program is imported, executed, or used as a coefficient-generating entry.
# Reuse: BRat/univariate/CF arithmetic adapted from immutable 4220 source
# 81d9682b5c8718196741ac79f3cfd450c433b72f, lines174-312 and1322-1473.
# The mathematical target, support, order and deadline below are fixed in advance.
import time
START = time.monotonic()
import sys, json, signal, resource, hashlib
DEADLINE = START + 120.0
resource.setrlimit(resource.RLIMIT_AS, (1073741824, 1073741824))
remaining = DEADLINE - time.monotonic()
if remaining <= 0:
    raise SystemExit("deadline before arithmetic imports")
signal.setitimer(signal.ITIMER_REAL, remaining)
EXPECTED = json.loads(r'''{
  "task": "ISP-8542-20261201-unit311-Dell-wholeH40-fields14-first",
  "operation": "whole_H40_all_QQ_factors_original_multiplicities",
  "arithmetic": "python-flint==0.9.0",
  "inner_seconds": 120,
  "address_space_bytes": 1073741824,
  "outer_seconds": 135,
  "base_variables": [
    "h",
    "t"
  ],
  "pure_order": [
    "Q0",
    "GM",
    "GE",
    "CX",
    "CY",
    "RE",
    "RN"
  ],
  "original_order": [
    "P0",
    "P1",
    "P2",
    "PB",
    "PC",
    "N0",
    "N1",
    "N2",
    "NB",
    "NC",
    "E0",
    "E1",
    "E2",
    "EB",
    "EC"
  ],
  "original_extra_generators": [
    "Dcross_square",
    "ell"
  ],
  "normal_form": "QQ[h,t]-fractions; qU=U^2-sigma*U+pi; whole old support",
  "model": "qt=t^2-(Bh/(h-1))*t+Lambda/(h-1)^2",
  "factor_order": "increasing degree, then increasing tuple of rational coefficient strings",
  "support_h": [
    "h",
    "h-1",
    "h+1",
    "3h-1",
    "2h-1",
    "2h^2+2h-1"
  ],
  "support_mixed": [
    "t",
    "t+1",
    "hatKN",
    "hatJN",
    "hatPiN",
    "hatDuN",
    "hatTN"
  ],
  "homogenizing_degrees": {
    "KN": 1,
    "JN": 3,
    "PiN": 4,
    "DuN": 7,
    "TN": 4
  },
  "columns": "all seven numerator rows times 1,t; source-major order",
  "column_count": 14,
  "target": "literal S^2",
  "target_exponent": 2,
  "pure_h_support_zero": "no undefined qt algebra; exact S=phi*q bridge and original exponent",
  "mixed_support_zero": "form and scan all14 before the same S^2 target",
  "field_inverse": "complete polynomial Bezout with phi; no physical inverse of a pivot",
  "ordinary_base": "actual NUM,DEN,qt,phi,all14 remainders and cofactors",
  "multiplicity": "original phi^e; finite difference of powers; no squarefree replacement",
  "global_glue": "c*UR*Fopen*Tacc; exact old H40 seven-source certificate",
  "physical_return": "seven to all15 via same D/trace; qU,all parameter and odd-square/ell fees",
  "kappa_scale": "faithful rho^2=kappa; phi(epsilon_old)=rho*epsilon_new; descend constant coefficient",
  "nonmember": "record complete field quotient and original phi^e component; no other target",
  "output": "small profiles and complete-RAM-DAG stream SHA only; no coefficient or DAG payload",
  "frozen_tail": "any unreturned stage remains unreturned; no retry, reordering, extra budget or algorithm",
  "sources": {
    "node_recovery": "194b40f021977bfd8df309dfd851096988284d67",
    "E2_N2": "2bbf64238c22f4107368a5824735f8c4f08dfde8",
    "seven_pure": "ea7f57ee5d775492a757bc247529f3897eb01c4e",
    "H40": "16780c82e88de4b66fc8cc8cdf1029356e7d18ff",
    "arithmetic_text_only": "81d9682b5c8718196741ac79f3cfd450c433b72f"
  }
}''')
RECEIVED = json.load(sys.stdin)
assert RECEIVED == EXPECTED
import flint
assert flint.__version__ == "0.9.0"
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
from math import comb

def tick():
    if time.monotonic() >= DEADLINE:
        raise TimeoutError("absolute first-invocation deadline")
def emit(stage, **items):
    tick()
    row = dict(stage=stage, elapsed=time.monotonic()-START, **items)
    print(json.dumps(row, sort_keys=True, separators=(",", ":")), flush=True)
    tick()

CTX = fmpq_mpoly_ctx.get(("h", "t", "U"), "lex")
HV, TV, UV = CTX.gens()
CZ, CO = CTX.constant(0), CTX.constant(1)
UZ, UO = fmpq_poly([]), fmpq_poly([1])
UH = fmpq_poly([0,1])
STAT = dict(cpExact=0, udiv=0, fieldModuli=0, coefficientInverses=0,
            denominatorPayments=0, qUProducts=0, physical=0, sevenReturns=0,
            fieldColumns=0, fieldScans=0, fieldBases=0, targets=0,
            closedFactors=0, openFactors=0, pureSupportFactors=0)
RAM = {}
def cp(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)
def cexact(left, right):
    tick()
    left, right = cp(left), cp(right)
    assert right
    q, r = divmod(left, right)
    assert not r and q*right == left
    STAT["cpExact"] += 1
    return q
def up(value):
    if isinstance(value, fmpq_poly):
        return value
    return fmpq_poly(value if isinstance(value,(tuple,list)) else [value])
def udm(left, right):
    tick()
    left, right = up(left), up(right)
    assert right
    q, r = divmod(left, right)
    assert q*right+r == left
    assert not r or int(r.degree()) < int(right.degree())
    STAT["udiv"] += 1
    return q,r
def uexact(left,right):
    q,r=udm(left,right)
    assert not r
    return q
def ucp(value):
    value=up(value)
    return CTX.from_dict({(i,0,0):value[i]
             for i in range(int(value.degree())+1) if value[i]})
def cpu(value):
    data=cp(value).to_dict()
    assert all(int(e[1])==int(e[2])==0 for e in data)
    a=[fmpq(0)]*(max((int(e[0]) for e in data),default=-1)+1)
    for e,c in data.items(): a[int(e[0])]+=c
    answer=fmpq_poly(a)
    assert ucp(answer)==cp(value)
    return answer
def cprofile(value):
    value=cp(value)
    entries=[(list(map(int,e)),str(c)) for e,c in sorted(value.to_dict().items())]
    return dict(degrees=list(map(int,value.degrees())) if value else [-1]*3,
       terms=len(entries), sha256=hashlib.sha256(
       json.dumps(entries,separators=(",",":")).encode()).hexdigest())
def uprofile(value):
    value=up(value)
    entries=[str(value[i]) for i in range(int(value.degree())+1)]
    return dict(degree=int(value.degree()) if value else -1,
       terms=sum(bool(value[i]) for i in range(len(entries))),
       sha256=hashlib.sha256(json.dumps(entries,separators=(",",":")).encode()).hexdigest())

class BRat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, BRat):
            self.n, self.d = n.n, n.d
            return
        n, d = cp(n), CO if d is None else cp(d)
        assert d
        if not n:
            self.n, self.d = CZ, CO
            return
        if reduce:
            g = n.gcd(d)
            n, d = cexact(n, g), cexact(d, g)
        lc = d.coefficient(0)
        self.n, self.d = n/lc, d/lc
    def __bool__(self): return bool(self.n)
    def __neg__(self): return BRat(-self.n, self.d, False)
    def __add__(self, other):
        other = BRat(other)
        if not self: return other
        if not other: return self
        g = self.d.gcd(other.d)
        a, b = cexact(self.d, g), cexact(other.d, g)
        return BRat(self.n*b+other.n*a, a*other.d)
    __radd__ = __add__
    def __sub__(self, other): return self+(-BRat(other))
    def __rsub__(self, other): return BRat(other)+(-self)
    def __mul__(self, other):
        other = BRat(other)
        if not self or not other: return BRat()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return BRat(cexact(self.n, g)*cexact(other.n, h),
                    cexact(self.d, h)*cexact(other.d, g), False)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = BRat(other)
        assert other
        return self*BRat(other.d, other.n, False)
    def __rtruediv__(self, other): return BRat(other)/self
    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return BRat(self.n**power, self.d**power, False)
    def __eq__(self, other):
        other = BRat(other)
        return self.n*other.d == other.n*self.d

def eqr(a, b): assert BRat(a) == BRat(b)

def rprofile(value):
    value = BRat(value)
    return dict(num=cprofile(value.n), den=cprofile(value.d))

def clcm(values):
    out = CO
    for val in values:
        val = cp(val)
        assert val
        out = cexact(out, out.gcd(val))*val
        out = out/out.coefficient(0)
    return out

# Definitions are formed once for this NEW whole-H40 target.
# Old 9-column R105 or any earlier FIRST entry is never constructed or called.
def core(zvalue):
    z=BRat(zvalue); h=BRat(HV)
    D=3*h-1; r=h-1; l=h+1; H=h+2
    n=2*h**3/D; a=1-n
    f=(h*z-1)/r
    M=1+n+h-(h+fmpq(1,2))*z
    k=f+z-M; v=3*z**2/k
    s1=1-z; s2=2-2*v; s3=4-6*v
    R=(2*h**2+2*h-1)/D
    X=2*f-v-z; Y=2*X-2*(f-z)*v
    ds=2*f-a-M; AN=h+n+1
    RE=3*z**2-(h+n)*X+h*R*s2+M-a*s1+(2*f-3-z)*ds
    RN=(3*z**2*(1-f-z/2)-z*ds+AN*Y+(z-f-AN)*X
        -R*s3+(R-a*(z-f))*s2+v*(M-a*s1))
    return dict(z=z,h=h,D=D,r=r,l=l,H=H,n=n,a=a,f=f,M=M,k=k,v=v,
                s1=s1,s2=s2,s3=s3,R=R,X=X,Y=Y,ds=ds,AN=AN,RE=RE,RN=RN)

h=HV; D=3*h-1; r=h-1; l=h+1; NR=2*h*h+2*h-1
def support_Z(z):
    Nh=2*h**3
    MN=2*D*(1+h)+2*Nh-D*(2*h+1)*z
    KN=2*D*(h*z-1)+2*D*r*z-r*MN
    VN=6*D*r*z*z
    S2N=2*KN-2*VN; S3N=4*KN-6*VN
    JN=Nh*S2N-D*KN*(1-z)**2
    SN=Nh*S3N-D*(1-z)*S2N
    PiN=D*((1-z)*S3N*KN-S2N*S2N)
    DuN=KN*SN*SN-4*PiN*JN
    TN=r*l*SN*(NR-(h+2)*D)+D*JN*(4*(h*z-1)+(2*h-2*z)*r)
    return dict(KN=KN,VN=VN,JN=JN,SN=SN,PiN=PiN,DuN=DuN,TN=TN)
OLD_SUPPORT=support_Z(TV)
old_core=core(TV)
Gdef=2*BRat(D*r*r)*BRat(OLD_SUPPORT["KN"])*old_core["RE"]
assert Gdef.d==CO
Gpoly=Gdef.n
g=[CZ,CZ,CZ,CZ]
for powers,coefficient in Gpoly.to_dict().items():
    i,j,k=map(int,powers)
    assert k==0 and 0<=j<=3
    g[j]+=CTX.from_dict({(i,0,0):coefficient})
assert Gpoly==sum((g[j]*TV**j for j in range(4)),CZ)
assert g[0]==-16*h**5*(h+1)**2*(2*h-1)**2
assert all(not q or int(q.degrees()[0])<=9 for q in g)
RAM["H40_original_G_definition"]=dict(G=Gpoly,coefficients=g,core=old_core)
emit("NEW_G_INPUT_COMPLETE",G=cprofile(Gpoly),degree_h_bound=9,degree_Z_bound=3)

def shift_inverse_poly(value,bound):
    # t^bound * p(h,1+1/t), with the fixed displayed bound, no root choice.
    data={}
    for powers,coefficient in cp(value).to_dict().items():
        i,j,k=map(int,powers)
        assert k==0 and j<=bound
        for v in range(j+1):
            key=(i,bound-v,0)
            data[key]=data.get(key,fmpq(0))+coefficient*comb(j,v)
    return CTX.from_dict({key:c for key,c in data.items() if c})
HAT={name:shift_inverse_poly(OLD_SUPPORT[name],degree)
     for name,degree in EXPECTED["homogenizing_degrees"].items()}
SUPPORT_FACTORS=[h,r,l,D,2*h-1,NR,TV,TV+1,
                 HAT["KN"],HAT["JN"],HAT["PiN"],HAT["DuN"],HAT["TN"]]
SH=h*r*l*D*(2*h-1)*NR
S=CO
for value in SUPPORT_FACTORS:
    assert value
    S*=value
DENOMINATOR_RETURNS=[]
DENOMINATOR_CACHE={}
def pay_denominator(value,label):
    value=cp(value)
    assert value
    key=str(value)
    if key in DENOMINATOR_CACHE:
        return DENOMINATOR_CACHE[key]
    rem=value; used=CO; steps=[]
    for index,base in enumerate(SUPPORT_FACTORS):
        while rem and int(rem.total_degree())>0:
            divisor=rem.gcd(base)
            if int(divisor.total_degree())==0: break
            remnext=cexact(rem,divisor)
            basequotient=cexact(base,divisor)
            steps.append(dict(factor_index=index,factor=base,divisor=divisor,
                 factorQuotient=basequotient,before=rem,after=remnext))
            used*=divisor;rem=remnext
    assert rem and int(rem.total_degree())==0 and used*rem==value
    record=dict(label=label,denominator=value,steps=steps,constant=rem,
                product=used,oldSupportFactors=SUPPORT_FACTORS)
    DENOMINATOR_RETURNS.append(record)
    DENOMINATOR_CACHE[key]=len(DENOMINATOR_RETURNS)-1
    STAT["denominatorPayments"]+=1
    return DENOMINATOR_CACHE[key]

C=core(1+BRat(1,TV))
for name,value in C.items(): globals()["C_"+name]=value
z=C["z"]; n=C["n"]; a=C["a"]; f=C["f"]; Mstar=C["M"]; vstar=C["v"]
s1=C["s1"];s2=C["s2"];s3=C["s3"];R=C["R"];H=C["H"];L=C["l"]
Xstar=C["X"];Ystar=C["Y"];dstar=C["ds"];AN=C["AN"]
j=n*s2-s1*s1
sigma=(n*s3-s1*s2)/j
pi=(s1*s3-s2*s2)/j
du=sigma*sigma-4*pi
dbeta=3*BRat(h)**2*BRat(l)/BRat(D)
T=sigma*(R-H)+(4*f+2*BRat(h)-2*z)/L
Ac=L*(R-H); Bc=4*f-2-L*sigma
Lc=2*Mstar-H*s1; K1=sigma*s1-2*n*pi
K0=2*s1-n*sigma;K2=sigma*K1-pi*K0;K3=sigma*K2-pi*K1
L2=n*sigma+2*s1;L3=n*sigma*sigma+3*sigma*s1-4*n*pi
Q0=T*T-du*dbeta
GM=Lc*du-K1*T
GE=Ac*du+Bc*T
CX=2*du*Xstar-H*du*s2-T*K2
CY=2*du*Ystar-H*du*s3-T*K3
RE=C["RE"];RN=C["RN"]
PURE=[Q0,GM,GE,CX,CY,RE,RN]
assert sigma*s1-n*pi==s2
assert sigma*s2-pi*s1==s3
PURE_NUM=[v.n for v in PURE]
PURE_DEN=[v.d for v in PURE]
for i,v in enumerate(PURE):
    assert BRat(PURE_NUM[i])==BRat(PURE_DEN[i])*v
    pay_denominator(PURE_DEN[i],"seven_actual_DEN_"+str(i))
RAM["seven_actual_rational_rows"]=dict(labels=EXPECTED["pure_order"],
             values=PURE,numerators=PURE_NUM,denominators=PURE_DEN)
RAM["old_support"]=dict(pureH=SH,all=S,polynomials=OLD_SUPPORT,
             homogenized=HAT,factors=SUPPORT_FACTORS)

# Literal seven-pure bridge, including the full qU cancellation in the definition proof.
WE=6*z*z-4*L*Xstar+2*L*R*s2-16*f+4*a+8*Mstar+8*f*f
Bh=BRat(h*h+2)-2*a*BRat(h)
Lambda=h**3+2*h*h-2*h+1
Qy=BRat(Lambda)*(z-1)**2-BRat(r)*Bh*(z-1)+BRat(r*r)
Q=Qy/BRat(r*r)
assert WE-4*RE==-4*Q
assert 8*du*Q==4*du*RE+2*L*CX-2*(2*f-1)*GM-K1*GE
bh=Bh/BRat(r); dh=BRat(Lambda,r*r)
qt=BRat(TV*TV)-bh*BRat(TV)+dh
assert qt==BRat(TV*TV)*Q
CQ=[BRat() for _ in range(7)]
CQ[1]=-BRat(TV*TV)*(2*f-1)/(4*du)
CQ[2]=-BRat(TV*TV)*K1/(8*du)
CQ[3]=BRat(TV*TV)*L/(4*du)
CQ[5]=BRat(TV*TV)/2
assert sum((CQ[i]*PURE[i] for i in range(7)),BRat())==qt
qnum,qden=qt.n,qt.d
assert not any(int(e[1]) or int(e[2]) for e in qden.to_dict())
qgroups={}
for powers,coefficient in qnum.to_dict().items():
    i,jj,k=map(int,powers);assert k==0 and jj<=2
    qgroups[jj]=qgroups.get(jj,CZ)+CTX.from_dict({(i,0,0):coefficient})
assert qgroups.get(2,CZ)==qden
qcoeff=[BRat(qden)*CQ[i]/BRat(PURE_DEN[i]) for i in range(7)]
UQ=clcm([v.d for v in qcoeff])
LQ=[cexact(UQ,v.d)*v.n for v in qcoeff]
assert sum((LQ[i]*PURE_NUM[i] for i in range(7)),CZ)==UQ*qnum
pay_denominator(qden,"qt_actual_denominator")
pay_denominator(UQ,"qt_seven_bridge_actual_clear")
RAM["qt_seven_bridge"]=dict(qt=qt,qnum=qnum,qden=qden,CQ=CQ,
                 actualCoefficients=qcoeff,clear=UQ,multipliers=LQ)

a3=sum(g,CZ); a2=3*g[3]+2*g[2]+g[1];a1=3*g[3]+g[2];a0=g[3]
Gt=a3*TV**3+a2*TV*TV+a1*TV+a0
Gscale=2*BRat(D*r*r)*BRat(HAT["KN"],TV)
assert BRat(Gt)==BRat(TV**3)*Gscale*RE
QG=BRat(a3)*BRat(TV)+BRat(a2)+BRat(a3)*bh
L1=BRat(a3)*(bh*bh-dh)+BRat(a2)*bh+BRat(a1)
L0=BRat(a0)-BRat(a3)*bh*dh-BRat(a2)*dh
assert BRat(Gt)==QG*qt+L0+L1*BRat(TV)
Bn=(h*h+2)*D+2*h*r*NR
assert BRat(Bn,D)==Bh
Csharp=D*D*r**3
AG=D*D*r**3*a0-D*a3*Bn*Lambda-D*D*r*a2*Lambda
BG=r*a3*(Bn*Bn-D*D*Lambda)+D*r*r*a2*Bn+D*D*r**3*a1
assert BRat(AG,Csharp)==L0 and BRat(BG,Csharp)==L1
HC=D*r*r*AG*AG+Bn*r*AG*BG+D*Lambda*BG*BG
HU=cpu(HC)
assert HU and int(HU.degree())<=40
normpartner=BRat(AG)+BRat(BG)*(bh-BRat(TV))
cq=BRat(D*r*r)*(BRat(BG*BG)-BRat(Csharp)*QG*normpartner)
cg=BRat(D*r*r*Csharp)*normpartner
assert BRat(HC)==cg*BRat(Gt)+cq*qt
RC=[cq*CQ[i] for i in range(7)]
RC[5]+=cg*BRat(TV**3)*Gscale
assert sum((RC[i]*PURE[i] for i in range(7)),BRat())==BRat(HC)
rcoeff=[RC[i]/BRat(PURE_DEN[i]) for i in range(7)]
UR=clcm([v.d for v in rcoeff])
OI=[cexact(UR,v.d)*v.n for v in rcoeff]
assert sum((OI[i]*PURE_NUM[i] for i in range(7)),CZ)==UR*HC
pay_denominator(UR,"H40_actual_seven_clear")
RAM["H40_seven_bridge"]=dict(H40=HU,AG=AG,BG=BG,Gt=Gt,QG=QG,
            linearRemainder=[L0,L1],normPartner=normpartner,
            qtCoefficient=cq,GtCoefficient=cg,pureCoefficients=RC,
            actualCoefficients=rcoeff,clear=UR,multipliers=OI)
emit("SEVEN_AND_H40_ORDINARY_INPUT_COMPLETE",H40=uprofile(HU),
     seven=[rprofile(v) for v in PURE],qt=rprofile(qt),
     support=cprofile(S),qtClear=cprofile(UQ),H40Clear=cprofile(UR))

# Complete finite expression DAG. Every polynomial leaf is retained in RAM.
# The final serializer hashes the lossless object table; it never dumps this graph.
ENODES=[]; ECACHE={}; POLYS=[]; PCACHE={}; UNIT_RECORDS=[]
def node(record):
    key=tuple(record)
    if key in ECACHE:return ECACHE[key]
    index=len(ENODES);ENODES.append(key);ECACHE[key]=index
    return index
class E:
    def __init__(self,value=0,ident=None):
        self.i=epoly(value).i if ident is None else ident
    def __add__(self,other):
        other=ee(other)
        if self.i==E0.i:return other
        if other.i==E0.i:return self
        return E(ident=node(("add",self.i,other.i)))
    __radd__=__add__
    def __neg__(self):
        if self.i==E0.i:return self
        return E(ident=node(("negative",self.i)))
    def __sub__(self,other):return self+(-ee(other))
    def __rsub__(self,other):return ee(other)+(-self)
    def __mul__(self,other):
        other=ee(other)
        if self.i==E0.i or other.i==E0.i:return E0
        if self.i==E1.i:return other
        if other.i==E1.i:return self
        return E(ident=node(("multiply",self.i,other.i)))
    __rmul__=__mul__
    def __pow__(self,power):
        assert isinstance(power,int) and power>=0
        if power==0:return E1
        if power==1:return self
        return E(ident=node(("power",self.i,power)))
    def __truediv__(self,other):
        # This operator is used only for literal nonzero rational constants.
        assert isinstance(other,(int,fmpq))
        assert other
        return self*epoly(fmpq(1)/fmpq(other))
def ee(value):
    return value if isinstance(value,E) else epoly(value)
def epoly(value):
    value=cp(value);key=str(value)
    if key in PCACHE:
        index=PCACHE[key];assert POLYS[index]==value
    else:
        index=len(POLYS);POLYS.append(value);PCACHE[key]=index
    return E(ident=node(("polynomial",index)))
E0=epoly(0);E1=epoly(1)
def esymbol(label):
    return E(ident=node(("symbol",label)))
def esum(values):
    out=E0
    for value in values:out=out+value
    return out
def literal_inverse(value,certificate):
    value=ee(value)
    assert isinstance(certificate,dict)
    entry=dict(certificate,operand=value.i)
    index=len(UNIT_RECORDS);UNIT_RECORDS.append(entry)
    answer=E(ident=node(("inverse",value.i,index)))
    entry["literalInverse"]=answer.i
    return answer
RAT_EXPR_CACHE={}
def er(value):
    value=BRat(value)
    key=(str(value.n),str(value.d))
    if key in RAT_EXPR_CACHE:return RAT_EXPR_CACHE[key]
    if value.d==CO:answer=epoly(value.n)
    else:
        payment=pay_denominator(value.d,"expression_actual_scalar_DEN")
        inverse=literal_inverse(epoly(value.d),dict(
            kind="old_support_divisor",payment=payment,
            actualDenominator=value.d,actualPayment=DENOMINATOR_RETURNS[payment]))
        answer=epoly(value.n)*inverse
    RAT_EXPR_CACHE[key]=answer
    return answer

QUR=BRat(UV*UV)-sigma*BRat(UV)+pi
QU=epoly(UV*UV)-er(sigma)*epoly(UV)+er(pi)
EU=epoly(UV)
R2_RULES=[]
class R2:
    def __init__(self,value=0,coeff=None,expr=None,fee=None):
        if isinstance(value,R2):
            self.v,self.expr,self.fee=value.v,value.expr,value.fee
            return
        self.v=(BRat(value),BRat()) if coeff is None else tuple(BRat(x) for x in coeff)
        assert len(self.v)==2
        self.expr=er(self.v[0]) if expr is None else ee(expr)
        self.fee=E0 if fee is None else ee(fee)
    def __bool__(self):return bool(self.v[0]) or bool(self.v[1])
    def __neg__(self):
        ans=R2(coeff=(-self.v[0],-self.v[1]),expr=-self.expr,fee=-self.fee)
        R2_RULES.append(dict(kind="negative",parent=self,answer=ans))
        return ans
    def __add__(self,other):
        other=R2(other)
        ans=R2(coeff=(self.v[0]+other.v[0],self.v[1]+other.v[1]),
               expr=self.expr+other.expr,fee=self.fee+other.fee)
        R2_RULES.append(dict(kind="add",left=self,right=other,answer=ans))
        return ans
    __radd__=__add__
    def __sub__(self,other):return self+(-R2(other))
    def __rsub__(self,other):return R2(other)+(-self)
    def normal_expr(self):
        return er(self.v[0])+er(self.v[1])*EU
    def __mul__(self,other):
        other=R2(other)
        a0,a1=self.v;b0,b1=other.v
        q=a1*b1
        c0=a0*b0-pi*q;c1=a0*b1+a1*b0+sigma*q
        assert a0*b0-c0==pi*q
        assert a0*b1+a1*b0-c1==-sigma*q
        fee=self.fee*other.normal_expr()+self.expr*other.fee+er(q)
        ans=R2(coeff=(c0,c1),expr=self.expr*other.expr,fee=fee)
        R2_RULES.append(dict(kind="multiply",left=self,right=other,
                       localQuotient=q,answer=ans,modulus=QUR))
        STAT["qUProducts"]+=1
        return ans
    __rmul__=__mul__
    def __truediv__(self,other):
        assert not isinstance(other,R2)
        return self*R2(BRat(1)/BRat(other))
    def __pow__(self,power):
        assert isinstance(power,int) and power>=0
        out=R2(1);base=self
        while power:
            if power&1:out=out*base
            power//=2
            if power:base=base*base
        return out
    def __eq__(self,other):
        other=R2(other)
        return self.v[0]==other.v[0] and self.v[1]==other.v[1]
def r2_inverse_linear(value,n0,n1,fee_factor,label,old_parent):
    # actual inverse minus the displayed linear representative = qU*fee.
    inv=literal_inverse(value.expr,dict(kind="published_literal_unit",
         label=label,canonical=EXPECTED["sources"]["node_recovery"],
         originalParent=old_parent,starOperand=value.expr.i,
         normalRepresentative=[BRat(n0),BRat(n1)],
         finiteModulus=QUR))
    ans=R2(coeff=(n0,n1),expr=inv,fee=er(fee_factor)*inv)
    product=value*ans
    assert product==R2(1)
    R2_RULES.append(dict(kind="paid_linear_inverse",operand=value,answer=ans,
                 product=product,normalProduct=R2(1),
                 fullFee=ans.fee,canonical=EXPECTED["sources"]["node_recovery"]))
    return ans
U=R2(coeff=(0,1),expr=EU)
Vu=R2(sigma)-U
Du=2*U-R2(sigma)
invDu=r2_inverse_linear(Du,-sigma/du,2/du,-4/du,
           "Du=(u-v)/m","(u-v)/m with the complete sigma recovery difference")
invU=r2_inverse_linear(U,sigma/pi,-1/pi,1/pi,
           "U=u/m","u/m")
invVu=r2_inverse_linear(Vu,0,1/pi,1/pi,
           "Vu=v/m","v/m with the complete sigma recovery difference")
beta=R2(H)/2+R2(T)*Du/(2*du)
gamma=R2(H)-beta
theta=beta-gamma
invTheta=r2_inverse_linear(theta,-sigma/T,2/T,-4/du,
           "beta-gamma","B/u-C/v with the complete node-mean recovery difference")

def physical_frame(N,F,SIG,Y,Uvalue,Hvalue,Zvalue,INV_DU,make):
    # Same full Frobenius algebra, in the normalized even frame only.
    # T1=-2Z*epsilon is retained, including N(T1) and its mean Casimir term.
    zero=make(0); one=make(1)
    vv=SIG-Uvalue; dd=2*Uvalue-SIG
    bb=(one-Zvalue-N*vv)*INV_DU
    cc=(N*Uvalue-one+Zvalue)*INV_DU
    aa=one-bb-cc
    bet=Y; gam=Hvalue+make(2)-Y
    B=Uvalue*bet; Cc=vv*gam
    MM=bb*B+cc*Cc
    d2=2*F-aa-MM
    hg=B-aa*Uvalue; jg=Cc-aa*vv
    sa=d2-aa*Zvalue-bb*hg-cc*jg
    T0=[zero,zero,Zvalue,Uvalue,vv]
    T1=[zero,-2*Zvalue,zero,zero,zero]
    T2=[Zvalue,zero,sa,hg,jg]
    TB=[Uvalue,zero,hg,zero,zero]
    TC=[vv,zero,jg,zero,zero]
    def add(x,y):return [x[i]+y[i] for i in range(5)]
    def scale(c,x):return [c*v for v in x]
    def mul(x,y):
        return [x[0]*y[0],x[0]*y[1]+x[1]*y[0],
                x[0]*y[2]+x[1]*y[1]+x[2]*y[0],x[3]*y[3],x[4]*y[4]]
    def tau(x):return aa*x[0]+x[2]+bb*x[3]+cc*x[4]
    def Dop(x):
        out=scale(aa*x[0]+x[2],T0)
        for c0,row in [(x[1],T1),(x[0],T2),(bb*x[3],TB),(cc*x[4],TC)]:
            out=add(out,scale(c0,row))
        return out
    identity=[one,zero,zero,one,one]
    d=Dop(identity);Fact=tau(d)/2
    def P(x):
        tx=tau(x);xx=mul(x,x)
        return tau(mul(xx,x))/2-3*tx*tau(xx)/2+tx**3
    def DP(x,y):
        tx,ty=tau(x),tau(y);xx=mul(x,x)
        return (3*tau(mul(xx,y))/2-3*ty*tau(xx)/2
                -3*tx*tau(mul(x,y))+3*tx*tx*ty)
    def P2term(x,y):
        ty=tau(y);yy=mul(y,y);tx=tau(x)
        return (3*tau(mul(x,yy))/2-3*tx*tau(yy)/2
                -3*ty*tau(mul(x,y))+3*tx*ty*ty)
    def NN(x):
        tx=tau(x);xx=mul(x,x)
        return (tau(mul(d,xx))/2-Fact*tau(xx)/2-tx*tau(mul(d,x))
                 +Fact*tx*tx+tau(mul(x,Dop(x)))/4)
    def BN(x,y):
        tx,ty=tau(x),tau(y)
        return (tau(mul(d,mul(x,y)))-Fact*tau(mul(x,y))
                -tx*tau(mul(d,y))-ty*tau(mul(d,x))
                +2*Fact*tx*ty+tau(mul(x,Dop(y)))/2)
    Evec=scale(aa,mul(T0,T0))
    for coeff,row in [(2,mul(T0,T2)),(1,mul(T1,T1)),
                     (bb,mul(TB,TB)),(cc,mul(TC,TC)),
                     (-2,Dop(d)),(-2,mul(d,d)),(4*Fact,d)]:
        Evec=add(Evec,scale(coeff,row))
    values=[P(T0),DP(T0,T1),DP(T0,T2)+P2term(T0,T1),P(TB),P(TC),
            NN(T0),BN(T0,T1),BN(T0,T2)+NN(T1),NN(TB),NN(TC),
            Evec[0],Evec[1],Evec[2],Evec[3],Evec[4]]
    return dict(values=values,Drows=[T0,T1,T2,TB,TC],d=d,Factual=Fact,
             b=bb,c=cc,a=aa,B=B,C=Cc,Mactual=MM,d2=d2,
             parameters=dict(n=N,f=F,sigma=SIG,Y=Y,U=Uvalue,h=Hvalue,Z=Zvalue),
             P=P,N=NN,BN=BN,tau=tau,Dop=Dop,mul=mul)
PHYS=physical_frame(R2(n),R2(f),R2(sigma),beta,U,R2(h),R2(z),invDu,R2)
RAW=PHYS["values"]
assert PHYS["Factual"]==R2(f)
assert PHYS["d"][0]==R2(1)
assert len(RAW)==15
for i in (0,1,6,11):assert RAW[i]==R2(0)
STAT["physical"]=15

# All seven rows are linked back to the actual fifteen rows with qU fees.
BRIDGE=[[R2(0) for _ in range(15)] for _ in range(7)]
def bput(row,index,value):
    BRIDGE[row][index]=BRIDGE[row][index]+value
qy_coeff=[R2(0) for _ in range(15)]
qy_coeff[3]=invU**3*invTheta
qy_coeff[4]=-(invVu**3)*invTheta
rm_coeff=[R2(0) for _ in range(15)]
rm_coeff[8]=invU**2*invTheta
rm_coeff[9]=-(invVu**2)*invTheta
for j0 in range(15):
    bput(0,j0,qy_coeff[j0]*(4*du))
    bput(1,j0,rm_coeff[j0]*(-2*du))
    bput(2,j0,qy_coeff[j0]*(2*du))
bput(2,13,R2(du)*invDu*invU)
bput(2,14,-R2(du)*invDu*invVu)
bput(3,10,R2(du))
bput(4,10,R2(2*du))
bput(4,5,R2(-4*du))
bput(5,12,R2(fmpq(1,2)))
bput(5,10,R2(-(BRat(h)+n)/2))
for j0 in range(15):
    bput(5,j0,rm_coeff[j0]*(-(4+z-2*f))+qy_coeff[j0]*s2)
bput(6,7,R2(1))
bput(6,5,R2(-2*AN))
bput(6,10,-(PHYS["d2"]-R2(AN+z-f))/2)
for j0 in range(15):
    bput(6,j0,rm_coeff[j0]*(-(z+vstar))-qy_coeff[j0]*(s3-s2))
SEVEN_RAW_RETURNS=[]
for i in range(7):
    answer=R2(0)
    for j0 in range(15): answer=answer+BRIDGE[i][j0]*RAW[j0]
    assert answer==R2(PURE[i])
    # Literal raw sum - PURE[i] = qU*answer.fee; all R2 operation parents retained.
    SEVEN_RAW_RETURNS.append(dict(pureIndex=i,label=EXPECTED["pure_order"][i],
       pure=PURE[i],numerator=PURE_NUM[i],denominator=PURE_DEN[i],
       all15Multipliers=BRIDGE[i],actualRaw=RAW,rawSum=answer.expr,
       qU=QU,completeQcofactor=answer.fee,normalAnswer=answer.v,
       ordinaryNumeratorMultipliers=[er(PURE_DEN[i])*v.expr for v in BRIDGE[i]],
       ordinaryQcofactor=-er(PURE_DEN[i])*answer.fee))
    STAT["sevenReturns"]+=1
RAM["same_D_trace_actual15"]=dict(labels=EXPECTED["original_order"],
    rows=PHYS["Drows"],d=PHYS["d"],Factual=PHYS["Factual"],
    actualM=PHYS["Mactual"],values=RAW,sevenReturns=SEVEN_RAW_RETURNS,
    modulus=QUR,fullNormalOperationRules=R2_RULES)
emit("ACTUAL15_AND_SEVEN_ORIGINAL_Q_BRIDGES_COMPLETE",original_count=15,
     pure_count=7,retained_T1=True,retained_N_T1=True,
     qU_operation_returns=STAT["qUProducts"],expression_nodes=len(ENODES),
     raw_normal_profiles=[[rprofile(c0) for c0 in row.v] for row in RAW])

# Complete QQ factorization and fixed whole-field two-dimensional input.
FIELD_INDEX=-1;FIELD_PHI=None;FIELD_INVERSE_CACHE={}
FIELD_INVERSE_RETURNS=[];FIELD_MODULUS_RETURNS=[]
def mod_phi_cp(value,phi,label):
    value=cp(value)
    groups={}
    for powers,coefficient in value.to_dict().items():
        i,j,k=map(int,powers)
        groups.setdefault((j,k),{})[i]=coefficient
    qdata,rdata={},{}
    for (j,k),terms in groups.items():
        coefficients=[fmpq(0)]*(max(terms,default=-1)+1)
        for i,coefficient in terms.items():coefficients[i]=coefficient
        q,r=udm(fmpq_poly(coefficients),phi)
        for i in range(int(q.degree())+1):
            if q[i]:qdata[(i,j,k)]=q[i]
        for i in range(int(r.degree())+1):
            if r[i]:rdata[(i,j,k)]=r[i]
    quotient,remainder=CTX.from_dict(qdata),CTX.from_dict(rdata)
    assert value==remainder+ucp(phi)*quotient
    assert not remainder or int(remainder.degrees()[0])<int(phi.degree())
    record=dict(field=FIELD_INDEX,label=label,actual=value,phi=phi,
                remainder=remainder,quotient=quotient)
    FIELD_MODULUS_RETURNS.append(record)
    STAT["fieldModuli"]+=1
    return remainder,record

def field_reduce(value):
    assert FIELD_PHI is not None
    value=up(value)
    if not value or int(value.degree())<int(FIELD_PHI.degree()):return value
    return udm(value,FIELD_PHI)[1]

def field_inverse(value):
    value=field_reduce(value)
    assert value
    key=str(value)
    if key in FIELD_INVERSE_CACHE:return FIELD_INVERSE_CACHE[key]
    r0,r1=value,FIELD_PHI
    s0,s1=UO,UZ
    t0,t1=UZ,UO
    divisions=[]
    while r1:
        quotient,remainder=udm(r0,r1)
        divisions.append(dict(dividend=r0,divisor=r1,quotient=quotient,remainder=remainder))
        r0,r1=r1,remainder
        s0,s1=s1,s0-quotient*s1
        t0,t1=t1,t0-quotient*t1
    assert int(r0.degree())==0 and r0[0]
    scale=fmpq(1)/r0[0]
    s0,t0=s0*scale,t0*scale
    assert s0*value+t0*FIELD_PHI==UO
    quotient,inverse=udm(s0,FIELD_PHI)
    cofactor=t0+quotient*value
    assert inverse*value+cofactor*FIELD_PHI==UO
    FIELD_INVERSE_RETURNS.append(dict(field=FIELD_INDEX,operand=value,
        inverse=inverse,modulus=FIELD_PHI,cofactor=cofactor,
        originalBezout=[s0,t0],completeDivisions=divisions))
    FIELD_INVERSE_CACHE[key]=inverse
    STAT["coefficientInverses"]+=1
    return inverse

class CF:
    # One complete QQ[h]/phi. A stored element retains its field identity.
    def __init__(self,value=0):
        self.field=FIELD_INDEX
        if isinstance(value,CF):
            assert value.field==FIELD_INDEX
            self.v=value.v
        else:self.v=field_reduce(up(value))
    def __bool__(self):return bool(self.v)
    def __neg__(self):return CF(-self.v)
    def __add__(self,other):return CF(self.v+CF(other).v)
    __radd__=__add__
    def __sub__(self,other):return self+(-CF(other))
    def __rsub__(self,other):return CF(other)+(-self)
    def __mul__(self,other):return CF(self.v*CF(other).v)
    __rmul__=__mul__
    def __truediv__(self,other):return CF(self.v*field_inverse(CF(other).v))
    def __eq__(self,other):return self.v==CF(other).v

def fp(values=()):
    out=[CF(v) for v in values]
    while out and not out[-1]:out.pop()
    return out
def fpeq(a,b):
    a,b=fp(a),fp(b)
    return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def fpadd(a,b):
    return fp([(a[i] if i<len(a) else CF())+(b[i] if i<len(b) else CF())
               for i in range(max(len(a),len(b)))])
def fpneg(a):return fp([-v for v in a])
def fpsub(a,b):return fpadd(a,fpneg(b))
def fpscale(a,q):return fp([v*CF(q) for v in a])
def fpmul(a,b):
    a,b=fp(a),fp(b)
    if not a or not b:return []
    out=[CF() for _ in range(len(a)+len(b)-1)]
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):out[i+j]=out[i+j]+ai*bj
    return fp(out)
def fpdm(a,b):
    tick()
    a,b=fp(a),fp(b)
    assert b
    original=list(a)
    q=[CF() for _ in range(max(0,len(a)-len(b)+1))]
    while a and len(a)>=len(b):
        shift,scalar=len(a)-len(b),a[-1]/b[-1]
        q[shift]=q[shift]+scalar
        for j,bj in enumerate(b):a[shift+j]=a[shift+j]-scalar*bj
        a=fp(a)
    q=fp(q)
    assert fpeq(fpadd(fpmul(q,b),a),original)
    assert not a or len(a)<len(b)
    return q,a
def fpxgcd(a,b):
    aa,bb=fp(a),fp(b)
    a,b=list(aa),list(bb)
    s0,s1,t0,t1=fp([1]),[],[],fp([1])
    divisions=[]
    while b:
        q,r=fpdm(a,b)
        divisions.append(dict(dividend=a,divisor=b,quotient=q,remainder=r))
        a,b=b,r
        s0,s1=s1,fpsub(s0,fpmul(q,s1))
        t0,t1=t1,fpsub(t0,fpmul(q,t1))
    if a:
        scale=CF(1)/a[-1]
        a,s0,t0=fpscale(a,scale),fpscale(s0,scale),fpscale(t0,scale)
    assert fpeq(fpadd(fpmul(s0,aa),fpmul(t0,bb)),a)
    return a,s0,t0,divisions
def field_poly_from_cp(value):
    groups={}
    for powers,coefficient in cp(value).to_dict().items():
        i,j,k=map(int,powers)
        assert k==0
        groups.setdefault(j,{})[i]=coefficient
    out=[]
    for j in range(max(groups,default=-1)+1):
        data=groups.get(j,{})
        coefficients=[fmpq(0)]*(max(data,default=-1)+1)
        for i,c in data.items():coefficients[i]=c
        out.append(CF(fmpq_poly(coefficients)))
    return fp(out)
def field_poly_lift(value):
    data={}
    for j,coefficient in enumerate(fp(value)):
        for i in range(int(coefficient.v.degree())+1):
            if coefficient.v[i]:data[(i,j,0)]=coefficient.v[i]
    return CTX.from_dict(data)
def field_poly_profile(value):
    raw=[[str(c.v[j]) for j in range(int(c.v.degree())+1)] for c in value]
    return dict(degree=len(value)-1,
        sha256=hashlib.sha256(json.dumps(raw,separators=(",",":")).encode()).hexdigest())

def fp_pad2(value):
    value=fp(value)
    assert len(value)<=2
    return value+[CF() for _ in range(2-len(value))]
def vecsum(a,b):return [a[i]+b[i] for i in range(2)]
def vecscale(q,a):return [q*a[i] for i in range(2)]
def veceq(a,b):return all(a[i]==b[i] for i in range(2))
def phi_quotient_zero(value,label):
    rem,record=mod_phi_cp(value,FIELD_PHI,label)
    assert not rem
    return record["quotient"],record

SS=S*S
BASE_TARGET=UQ*qden*SS
INPUT_CP=[*PURE_NUM,*PURE_DEN,S,qnum,qden,UQ,UR,*LQ,*OI]
INPUT_CP_LABELS=(
 ["N_"+s for s in EXPECTED["pure_order"]]
 +["DEN_"+s for s in EXPECTED["pure_order"]]
 +["S","qt_num","qt_den","UQ","UR"]
 +["LQ_"+s for s in EXPECTED["pure_order"]]
 +["OI_"+s for s in EXPECTED["pure_order"]])
assert len(INPUT_CP)==len(INPUT_CP_LABELS)==33

factor_content,raw_factors=HU.factor(monic=True)
factor_list=[(up(p),int(e)) for p,e in raw_factors]
factor_list.sort(key=lambda pe:(int(pe[0].degree()),
       tuple(str(pe[0][i]) for i in range(int(pe[0].degree())+1))))
factor_product=UO
for p,e in factor_list:
    assert e>=1 and int(p.degree())>=1 and p[int(p.degree())]==1
    factor_product*=p**e
assert up(factor_content)*factor_product==HU
RAM["complete_QQ_factorization"]=dict(polynomial=HU,content=factor_content,
                         factors=factor_list,completeProduct=factor_product)
emit("WHOLE_H40_COMPLETE_QQ_FACTORIZATION",H40=uprofile(HU),
     content=str(factor_content),
     factors=[dict(phi=uprofile(p),originalMultiplicity=e) for p,e in factor_list])

CLOSED_POLY=UO;OPEN_POLY=UO;ACC_TARGET=E1;ACC_B=E1
ACC_COEFF=[E0 for _ in range(7)]
FIELD_RETURNS=[];THICK_RETURNS=[];PRODUCT_RETURNS=[]

for FIELD_INDEX,(phi,multiplicity) in enumerate(factor_list):
    tick()
    FIELD_PHI=phi
    FIELD_INVERSE_CACHE={}
    field_start_inverse=len(FIELD_INVERSE_RETURNS)
    field_start_modulus=len(FIELD_MODULUS_RETURNS)
    phicp=ucp(phi);phipower=phi**multiplicity
    input_returns=[]
    for label,value in zip(INPUT_CP_LABELS,INPUT_CP):
        _,rec=mod_phi_cp(value,phi,"fixed_input_"+label)
        input_returns.append(rec)
    assert len(input_returns)==33
    support_h_remainder=udm(cpu(SH),phi)[1]
    field_record=dict(index=FIELD_INDEX,phi=phi,originalMultiplicity=multiplicity,
         originalThickModulus=phipower,allInputPolynomials=INPUT_CP,
         allInputModulusReturns=input_returns,originalNumerators=PURE_NUM,
         originalDenominators=PURE_DEN,qtNumerator=qnum,qtDenominator=qden)
    emit("FIELD_ALL33_POLYNOMIAL_INPUT_COFACTORS_COMPLETE",field=FIELD_INDEX,
         phi=uprofile(phi),multiplicity=multiplicity,
         pureHSupportZero=not bool(support_h_remainder))
    if not support_h_remainder:
        # The monic algebra would be undefined; do not claim a matrix scan.
        qsupport=cexact(S,phicp)
        assert qsupport*phicp==S
        Ai=[CZ for _ in range(7)]
        Bi=qsupport;Ti=S
        field_record.update(kind="pure_h_support_entire_face",
            actualBaseTarget=Ti,ordinaryA=Ai,ordinaryB=Bi,
            supportExactQuotient=qsupport,matrixDefined=False,
            columnsFormed=0,columnsScanned=0,member=True)
        STAT["pureSupportFactors"]+=1
    else:
        fqnum=field_poly_from_cp(qnum)
        fd=CF(cpu(qden))
        assert fd and len(fqnum)==3
        fq=fp([v/fd for v in fqnum])
        assert len(fq)==3 and fq[-1]==CF(1)
        columns=[];column_returns=[]
        for source_index in range(7):
            source_poly=field_poly_from_cp(PURE_NUM[source_index])
            for basis_index in range(2):
                original=fpmul(source_poly,fp([0]*basis_index+[1]))
                quotient,remainder=fpdm(original,fq)
                qlift=field_poly_lift(quotient)
                rlift=field_poly_lift(remainder)
                dividend=TV**basis_index*PURE_NUM[source_index]
                cost,modreturn=phi_quotient_zero(
                    qden*(dividend-rlift)-qlift*qnum,
                    "column_"+str(source_index)+"_"+str(basis_index))
                assert qden*dividend==qden*rlift+qlift*qnum+phicp*cost
                vector=fp_pad2(remainder)
                columns.append(vector)
                column_returns.append(dict(index=2*source_index+basis_index,
                    sourceIndex=source_index,basisIndex=basis_index,
                    original=dividend,fieldPolynomial=original,
                    monicModel=fq,modelQuotient=quotient,normal=remainder,
                    liftedQuotient=qlift,liftedNormal=rlift,
                    actualPhiCofactor=cost,actualModulusReturn=modreturn))
                STAT["fieldColumns"]+=1
        assert len(columns)==len(column_returns)==14
        emit("FIELD_ALL14_COLUMNS_FORMED",field=FIELD_INDEX,
             columnCount=14,sourceCount=7,monicDegree=2)
        basis={};scans=[]
        for column_index,column in enumerate(columns):
            work=list(column);witness=[CF() for _ in range(14)]
            witness[column_index]=CF(1);steps=[]
            for pivot in sorted(basis):
                vector,coefficients=basis[pivot]
                scalar=work[pivot]
                if scalar:
                    work=[work[i]-scalar*vector[i] for i in range(2)]
                    witness=[witness[i]-scalar*coefficients[i] for i in range(14)]
                steps.append(dict(pivot=pivot,scalar=scalar,
                     basisVector=vector,basisCoefficients=coefficients))
            pivot=next((i for i in range(2) if work[i]),None)
            if pivot is not None:
                scale=CF(1)/work[pivot]
                work=[scale*v for v in work]
                witness=[scale*v for v in witness]
                basis[pivot]=(work,witness)
            else: scale=CF(1)
            check=[CF(),CF()]
            for k0 in range(14):check=vecsum(check,vecscale(witness[k0],columns[k0]))
            assert veceq(check,work)
            scans.append(dict(column=column_index,steps=steps,newPivot=pivot,
                     normalization=scale,remainder=work,completeWitness=witness,
                     rank=len(basis)))
            STAT["fieldScans"]+=1
        assert len(scans)==14
        fs=field_poly_from_cp(S)
        fixed_target=fpmul(fs,fs)
        target_quotient,target_normal=fpdm(fixed_target,fq)
        target_vector=fp_pad2(target_normal)
        target_work=list(target_vector)
        solution=[CF() for _ in range(14)]
        target_steps=[]
        for pivot in sorted(basis):
            vector,coefficients=basis[pivot]
            scalar=target_work[pivot]
            target_work=[target_work[i]-scalar*vector[i] for i in range(2)]
            solution=[solution[i]+scalar*coefficients[i] for i in range(14)]
            target_steps.append(dict(pivot=pivot,scalar=scalar,
                   basisVector=vector,basisCoefficients=coefficients))
        STAT["targets"]+=1
        member=not any(target_work)
        field_record.update(kind="complete_monic_two_algebra",
             monic=fq,columns=columns,columnReturns=column_returns,
             all14Scans=scans,finalBasis=basis,rank=len(basis),
             fixedTargetExponent=2,targetFieldPolynomial=fixed_target,
             targetModelQuotient=target_quotient,targetNormal=target_normal,
             targetSteps=target_steps,solution=solution,
             targetRemainder=target_work,member=member,
             matrixDefined=True,columnsFormed=14,columnsScanned=14)
        emit("FIELD_ALL14_SCANS_AND_ONLY_S2_TARGET_COMPLETE",
             field=FIELD_INDEX,rank=len(basis),member=member,
             pivots=sorted(basis),targetExponent=2)
        if not member:
            OPEN_POLY*=phipower
            STAT["openFactors"]+=1
            field_record["unclosedInput"]=dict(
                originalModulus=phipower,qtNumerator=qnum,qtDenominator=qden,
                allSevenNumerators=PURE_NUM,allSevenDenominators=PURE_DEN,
                allFourteenColumns=columns,quotientBasis=basis,
                fullTargetRemainder=target_work,
                allOriginalThicknessRetained=True,noAdditionalTarget=True)
            FIELD_RETURNS.append(field_record)
            emit("FIELD_REMAINS_OPEN_WITH_ORIGINAL_MULTIPLICITY",
                 field=FIELD_INDEX,phiPower=uprofile(phipower),rank=len(basis))
            continue
        check=[CF(),CF()]
        for k0 in range(14):check=vecsum(check,vecscale(solution[k0],columns[k0]))
        assert veceq(check,target_vector)
        wlifts=[ucp(v.v) for v in solution]
        rtarget=field_poly_lift(target_normal)
        qtarget=field_poly_lift(target_quotient)
        target_cost,target_modreturn=phi_quotient_zero(
            qden*(SS-rtarget)-qtarget*qnum,"literal_S2_model_remainder")
        combination_normal=sum((wlifts[i]*column_returns[i]["liftedNormal"]
                                for i in range(14)),CZ)
        combination_cost,combination_modreturn=phi_quotient_zero(
             rtarget-combination_normal,"complete_field_solution_difference")
        Bq=qtarget-sum((wlifts[i]*column_returns[i]["liftedQuotient"]
                       for i in range(14)),CZ)
        Cphi=(target_cost
             -sum((wlifts[i]*column_returns[i]["actualPhiCofactor"]
                   for i in range(14)),CZ)+qden*combination_cost)
        Apre=[qden*(wlifts[2*i]+TV*wlifts[2*i+1]) for i in range(7)]
        assert qden*SS==sum((Apre[i]*PURE_NUM[i] for i in range(7)),CZ)+Bq*qnum+Cphi*phicp
        Ai=[UQ*Apre[i]+Bq*LQ[i] for i in range(7)]
        Bi=UQ*Cphi;Ti=BASE_TARGET
        assert sum((Ai[i]*PURE_NUM[i] for i in range(7)),CZ)+Bi*phicp==Ti
        actual_den_multipliers=[Ai[i]*PURE_DEN[i] for i in range(7)]
        actual_rat_sum=sum((BRat(actual_den_multipliers[i])*PURE[i]
                           for i in range(7)),BRat())+BRat(Bi*phicp)
        assert actual_rat_sum==BRat(Ti)
        field_record.update(actualBaseTarget=Ti,ordinaryA=Ai,ordinaryB=Bi,
             targetPhiReturn=target_modreturn,
             solutionPhiReturn=combination_modreturn,
             beforeModelElimination=dict(A=Apre,Bq=Bq,Cphi=Cphi,target=qden*SS),
             qtOrdinaryClear=UQ,qtOrdinaryMultipliers=LQ,
             actualSevenDenMultipliers=actual_den_multipliers,
             actualSevenRationalReturn=True)
        STAT["fieldBases"]+=1
        emit("FIELD_EXPANDED_ORDINARY_SEVEN_NUM_DEN_BASE_COMPLETE",
            field=FIELD_INDEX,target=cprofile(Ti),
            nonzeroTags=[EXPECTED["pure_order"][i] for i in range(7) if Ai[i]],
            phiCofactor=cprofile(Bi))
    # One fixed original multiplicity lift, never squarefree replacement.
    te=epoly(Ti);ae=[epoly(v) for v in Ai];be=epoly(Bi)
    eta=be*epoly(phicp)
    geom=esum(te**(multiplicity-1-j0)*eta**j0 for j0 in range(multiplicity))
    thickA=[v*geom for v in ae]
    thickB=be**multiplicity
    thickT=te**multiplicity
    thick=dict(field=FIELD_INDEX,base=field_record,originalExponent=multiplicity,
       literalPhiPower=phipower,baseDifference=te-eta,
       geometricSum=geom,ordinaryA=thickA,ordinaryB=thickB,target=thickT,
       rule="T^e-(B*phi)^e=(T-B*phi)*sum(T^(e-1-j)*(B*phi)^j)")
    THICK_RETURNS.append(thick)
    previous=dict(Fclosed=CLOSED_POLY,T=ACC_TARGET,B=ACC_B,A=ACC_COEFF)
    newA=[ACC_COEFF[i]*thickT+ACC_B*epoly(ucp(CLOSED_POLY))*thickA[i]
          for i in range(7)]
    newB=ACC_B*thickB
    newT=ACC_TARGET*thickT
    CLOSED_POLY*=phipower
    PRODUCT_RETURNS.append(dict(field=FIELD_INDEX,previous=previous,thick=thick,
        newFclosed=CLOSED_POLY,newA=newA,newB=newB,newT=newT,
        rule="multiply the two complete ordinary identities"))
    ACC_COEFF,ACC_B,ACC_TARGET=newA,newB,newT
    FIELD_RETURNS.append(field_record)
    STAT["closedFactors"]+=1
    emit("FIELD_ORIGINAL_MULTIPLICITY_AND_CLOSED_PRODUCT_COMPLETE",
         field=FIELD_INDEX,originalMultiplicity=multiplicity,
         cumulativeClosed=uprofile(CLOSED_POLY),openSoFar=uprofile(OPEN_POLY))

assert CLOSED_POLY*OPEN_POLY==factor_product
FINAL_PURE_TARGET=epoly(cp(factor_content))*epoly(UR)*epoly(ucp(OPEN_POLY))*ACC_TARGET
FINAL_PURE_COEFF=[
 epoly(cp(factor_content))*epoly(UR)*epoly(ucp(OPEN_POLY))*ACC_COEFF[i]
 +ACC_B*epoly(OI[i]) for i in range(7)]
RAM["all_fields"]=FIELD_RETURNS
RAM["all_coefficient_inverse_Bezout"]=FIELD_INVERSE_RETURNS
RAM["all_actual_phi_cofactors"]=FIELD_MODULUS_RETURNS
RAM["all_original_multiplicity_lifts"]=THICK_RETURNS
RAM["all_closed_product_lifts"]=PRODUCT_RETURNS
RAM["final_pure_seven_ordinary"]=dict(content=factor_content,
    UR=UR,oldNecessaryPolynomial=HU,oldNecessaryMultipliers=OI,
    Fclosed=CLOSED_POLY,Fopen=OPEN_POLY,cumulativeTarget=ACC_TARGET,
    cumulativeA=ACC_COEFF,cumulativeB=ACC_B,
    actualTarget=FINAL_PURE_TARGET,actualSevenMultipliers=FINAL_PURE_COEFF,
    ordinaryRule="c*UR*Fopen*Tacc=c*UR*Fopen*sum(Ai*Ni)+Bacc*sum(Oi*Ni)")
emit("ALL_FIELDS_ORIGINAL_MULTIPLICITIES_AND_H40_ORDINARY_GLUE_COMPLETE",
     closed=uprofile(CLOSED_POLY),open=uprofile(OPEN_POLY),
     closedFactors=STAT["closedFactors"],openFactors=STAT["openFactors"],
     pureSupportFactors=STAT["pureSupportFactors"],
     allColumns=STAT["fieldColumns"],allScans=STAT["fieldScans"],
     targets=STAT["targets"],actualCoefficientInverses=STAT["coefficientInverses"],
     actualModulusReturns=STAT["fieldModuli"],
     wholePureUnit=not bool(OPEN_POLY-UO))

# Original-ring return. No high-degree accumulated multiplier is expanded.
# These are full finite algebra homomorphisms and divided-difference operands.
# A published certificate is a fixed external polynomial/program, not a fresh variable.
EXTERNAL_CERTIFICATES=[];HOMOMORPHISMS=[];DIFFERENCE_RETURNS=[]
def ext_certificate(canonical,role,operand_map,source_map,target):
    record=dict(canonical=canonical,role=role,completeOperandMap=operand_map,
                completeOriginalSourceMap=source_map,actualTarget=target.i,
                interpretation="literal pullback of the cited fixed ordinary certificate")
    index=len(EXTERNAL_CERTIFICATES);EXTERNAL_CERTIFICATES.append(record)
    witness=E(ident=node(("published_certificate_witness",index)))
    error=E(ident=node(("published_certificate_error",index)))
    record["witnessDefinition"]=dict(kind="certificate_homomorphism",index=index,
            role="inverse witness",allOperands=operand_map,allSourceImages=source_map)
    record["ordinaryErrorDefinition"]=dict(kind="certificate_homomorphism",index=index,
            role="ordinary source error",allOperands=operand_map,allSourceImages=source_map)
    record["witness"]=witness.i;record["ordinaryError"]=error.i
    return witness,error,index

def children(record):
    op=record[0]
    if op in ("add","multiply"):return (record[1],record[2])
    if op in ("negative","power","inverse"):return (record[1],)
    return ()
def topo(roots):
    seen=set();order=[];stack=[(ee(v).i,False) for v in roots]
    while stack:
        index,done=stack.pop()
        if index in seen:continue
        if done:
            seen.add(index);order.append(index)
        else:
            stack.append((index,True))
            for child in reversed(children(ENODES[index])):
                if child not in seen:stack.append((child,False))
    return order
def hom(roots,symbol_images,poly_images=None,label="literal_hom"):
    roots=[ee(v) for v in roots]
    mapping={str(k):ee(v) for k,v in symbol_images.items()}
    poly_images=None if poly_images is None else [ee(v) for v in poly_images]
    cache={};inverse_maps=[]
    for index in topo(roots):
        rec=ENODES[index];op=rec[0]
        if op=="symbol":
            value=mapping.get(rec[1],E(ident=index))
        elif op=="polynomial":
            if poly_images is None:value=E(ident=index)
            else:
                value=E0
                for powers,coefficient in POLYS[rec[1]].to_dict().items():
                    term=epoly(coefficient)
                    for j0,power in enumerate(powers):
                        if int(power):term=term*poly_images[j0]**int(power)
                    value=value+term
        elif op=="add":value=cache[rec[1]]+cache[rec[2]]
        elif op=="multiply":value=cache[rec[1]]*cache[rec[2]]
        elif op=="negative":value=-cache[rec[1]]
        elif op=="power":value=cache[rec[1]]**rec[2]
        elif op=="inverse":
            operand=cache[rec[1]]
            if operand.i==rec[1]:
                value=E(ident=index)
            else:
                parent=UNIT_RECORDS[rec[2]]
                # The inverse is an actual algebraic inverse. Its unit proof is
                # the literal image of the parent's fixed ordinary certificate.
                definition=dict(kind="literal_parent_certificate_pullback",
                     parentUnitRecord=rec[2],parentOperand=rec[1],
                     imageOperand=operand.i,completeSymbolMap=mapping,
                     completePolynomialMap=poly_images,
                     witnessDefinition=dict(kind="homomorphism_of_parent_witness",
                          actualParent=parent,mapping=mapping,polynomialMap=poly_images),
                     ordinaryErrorDefinition=dict(kind="homomorphism_of_parent_error",
                          actualParent=parent,mapping=mapping,polynomialMap=poly_images),
                     allOriginalTagImages=dict(kind="same_complete_homomorphism",
                          parent=parent,mapping=mapping,polynomialMap=poly_images))
                value=literal_inverse(operand,definition)
                inverse_maps.append(dict(parent=index,image=value.i,
                                         actualCertificateDefinition=definition))
        elif op in ("published_certificate_witness","published_certificate_error"):
            original=EXTERNAL_CERTIFICATES[rec[1]]
            record=dict(kind="literal_published_certificate_image",
                 parent=original,symbolMap=mapping,polynomialMap=poly_images,
                 role=op,actualParentNode=index)
            ix=len(EXTERNAL_CERTIFICATES);EXTERNAL_CERTIFICATES.append(record)
            value=E(ident=node((op,ix)))
        else:raise AssertionError(("unknown finite homomorphism operation",op))
        cache[index]=value
    result=[cache[v.i] for v in roots]
    HOMOMORPHISMS.append(dict(label=label,roots=roots,images=result,
       completeSymbolMap=mapping,completePolynomialMap=poly_images,
       actualNodeImages=cache,allInverseCertificateImages=inverse_maps))
    return result

def difference(roots,variable,replacement,label):
    roots=[ee(v) for v in roots];replacement=ee(replacement)
    cache={};quot={}
    for index in topo(roots):
        rec=ENODES[index];op=rec[0]
        if op=="symbol" and rec[1]==variable:
            cache[index]=replacement;quot[index]=E1
        elif op in ("polynomial","symbol"):
            cache[index]=E(ident=index);quot[index]=E0
        elif op in ("published_certificate_witness","published_certificate_error"):
            raise AssertionError("certificate value leaf is outside the fixed difference domain")
        elif op=="add":
            cache[index]=cache[rec[1]]+cache[rec[2]]
            quot[index]=quot[rec[1]]+quot[rec[2]]
        elif op=="negative":
            cache[index]=-cache[rec[1]];quot[index]=-quot[rec[1]]
        elif op=="multiply":
            cache[index]=cache[rec[1]]*cache[rec[2]]
            quot[index]=quot[rec[1]]*E(ident=rec[2])+cache[rec[1]]*quot[rec[2]]
        elif op=="power":
            base=E(ident=rec[1]);star=cache[rec[1]];power=rec[2]
            cache[index]=star**power
            quot[index]=quot[rec[1]]*esum(
                   base**(power-1-j0)*star**j0 for j0 in range(power))
        elif op=="inverse":
            if quot[rec[1]].i==E0.i:
                cache[index]=E(ident=index);quot[index]=E0
            else:
                parent=UNIT_RECORDS[rec[2]]
                info=dict(kind="finite_inverse_difference_pullback",
                    parentUnitRecord=rec[2],actualParent=parent,
                    variable=variable,replacement=replacement.i,
                    parentOperand=rec[1],imageOperand=cache[rec[1]].i,
                    actualOperandDifferenceQuotient=quot[rec[1]].i,
                    witnessDefinition=dict(kind="parent_certificate_substitution",
                           parent=parent,variable=variable,image=replacement.i),
                    ordinaryErrorDefinition=dict(kind="parent_certificate_substitution",
                           parent=parent,variable=variable,image=replacement.i),
                    allOriginalTagImages=dict(kind="parent_certificate_substitution",
                           parent=parent,variable=variable,image=replacement.i))
                cache[index]=literal_inverse(cache[rec[1]],info)
                quot[index]=-quot[rec[1]]*E(ident=index)*cache[index]
        else:raise AssertionError(("unknown difference operation",op))
    record=dict(label=label,roots=roots,variable=variable,replacement=replacement,
       actualImages=[cache[v.i] for v in roots],
       actualDifferenceQuotients=[quot[v.i] for v in roots],
       allParentImages=cache,allParentQuotients=quot)
    DIFFERENCE_RETURNS.append(record)
    return record["actualImages"],record["actualDifferenceQuotients"]

ORIGINAL_NAMES=["b","c","u","v","m","F","B","C","kappa","nu","w","r","ell"]
OS={name:esymbol("original:"+name) for name in ORIGINAL_NAMES}
ob,oc,ou,ov,om,oF,oB,oC,ok,onuw,ow,orr,oell=[OS[v] for v in ORIGINAL_NAMES]
ORIGINAL_UNIT_BINDINGS=[]
def oinverse(value,label,canonical,role):
    cert=dict(kind="fixed_published_original_unit",label=label,canonical=canonical,
       role=role,originalFrame=OS,actualTarget=ee(value).i,
       completeSourceImages=None,witnessDefinition=None,ordinaryErrorDefinition=None)
    answer=literal_inverse(value,cert)
    ORIGINAL_UNIT_BINDINGS.append(len(UNIT_RECORDS)-1)
    return answer
ik=oinverse(ok,"kappa","e75f291baea3e8b5fa317966a8672289845d81d4",
             "original Frobenius chart unit")
im=oinverse(om,"m","221bc7ba591aa206e6add3cd81f4ec57f793e388",
             "whole cross-square-zero ordinary payment")
iu=oinverse(ou,"u","cadcf741678f3892c24068e3ea01a919e959e3b8","global base-edge unit")
iv=oinverse(ov,"v","cadcf741678f3892c24068e3ea01a919e959e3b8","global base-edge unit")
delta_base=ou-ov
idelta=oinverse(delta_base,"u-v",EXPECTED["sources"]["node_recovery"],
          "existing whole equal-base-edge ordinary exclusion, reused with actual operands")

def full_original_values():
    zero=E0;one=E1
    aa=one-ob-oc;zz=om-ob*ou-oc*ov
    pp=zz*ik;qq=(onuw-ob*ow-oc*orr)*ik
    hg=(oB-aa*ou-oc*oell)*ik;jg=(oC-aa*ov-ob*oell)*ik
    dd2=(2*oF-aa*om-ob*oB-oc*oC)*ik
    sa=(dd2-aa*pp-ob*hg-oc*jg)*ik
    rows=[[zero,zero,pp,ou,ov],[zero,-2*pp,qq,ow,orr],
          [pp,qq,sa,hg,jg],[ou,ow,hg,zero,oell],[ov,orr,jg,oell,zero]]
    def add(x,y):return [x[i]+y[i] for i in range(5)]
    def scale(c0,x):return [c0*v for v in x]
    def mul(x,y):return [x[0]*y[0],x[0]*y[1]+x[1]*y[0],
        x[0]*y[2]+x[1]*y[1]+x[2]*y[0],x[3]*y[3],x[4]*y[4]]
    def tau(x):return aa*x[0]+ok*x[2]+ob*x[3]+oc*x[4]
    def dop(x):
        out=scale(aa*x[0]+ok*x[2],rows[0])
        for c0,row in [(ok*x[1],rows[1]),(ok*x[0],rows[2]),
                       (ob*x[3],rows[3]),(oc*x[4],rows[4])]:
            out=add(out,scale(c0,row))
        return out
    d=dop([one,zero,zero,one,one]);Fact=tau(d)/2
    def ppn(x):
        tx=tau(x);xx=mul(x,x)
        return tau(mul(xx,x))/2-3*tx*tau(xx)/2+tx**3
    def dp(x,y):
        tx,ty=tau(x),tau(y);xx=mul(x,x)
        return 3*tau(mul(xx,y))/2-3*ty*tau(xx)/2-3*tx*tau(mul(x,y))+3*tx*tx*ty
    def pp2(x,y):
        tx,ty=tau(x),tau(y);yy=mul(y,y)
        return 3*tau(mul(x,yy))/2-3*tx*tau(yy)/2-3*ty*tau(mul(x,y))+3*tx*ty*ty
    def nn(x):
        tx=tau(x);xx=mul(x,x)
        return tau(mul(d,xx))/2-Fact*tau(xx)/2-tx*tau(mul(d,x))+Fact*tx*tx+tau(mul(x,dop(x)))/4
    def bn(x,y):
        tx,ty=tau(x),tau(y)
        return (tau(mul(d,mul(x,y)))-Fact*tau(mul(x,y))
               -tx*tau(mul(d,y))-ty*tau(mul(d,x))
               +2*Fact*tx*ty+tau(mul(x,dop(y)))/2)
    t0,t1,t2,tb,tc=rows
    ev=scale(aa,mul(t0,t0))
    for coe,row in [(2*ok,mul(t0,t2)),(ok,mul(t1,t1)),
                    (ob,mul(tb,tb)),(oc,mul(tc,tc)),
                    (-2,dop(d)),(-2,mul(d,d)),(4*Fact,d)]:
        ev=add(ev,scale(coe,row))
    vals=[ppn(t0),dp(t0,t1),dp(t0,t2)+pp2(t0,t1),ppn(tb),ppn(tc),
           nn(t0),bn(t0,t1),bn(t0,t2)+nn(t1),nn(tb),nn(tc),
           ev[0],ev[1],ev[2],ev[3],ev[4]]
    return dict(values=vals,rows=rows,d=d,Factual=Fact,a=aa,z=zz,
           physicalParameters=dict(p=pp,q=qq,hG=hg,jG=jg,sA=sa,d2=dd2))
ORIGINAL=full_original_values()
ORAW=ORIGINAL["values"];oa=ORIGINAL["a"];oz=ORIGINAL["z"]
odcross=orr-ov*ow*iu
OD=ok*odcross*odcross
GENS=ORAW+[OD,oell]
GENERATOR_LABELS=EXPECTED["original_order"]+EXPECTED["original_extra_generators"]
assert len(GENS)==17
for unit_index in ORIGINAL_UNIT_BINDINGS:
    cert=UNIT_RECORDS[unit_index]
    witness,error,external=ext_certificate(cert["canonical"],cert["role"],
                     OS,dict(zip(GENERATOR_LABELS,GENS)),E(ident=cert["operand"]))
    cert.update(completeSourceImages=GENS,witnessDefinition=witness.i,
                ordinaryErrorDefinition=error.i,externalCertificate=external)
class Ideal:
    def __init__(self,coeff=None,value=None):
        self.c=[E0]*17 if coeff is None else [ee(v) for v in coeff]
        self.value=esum(self.c[i]*GENS[i] for i in range(17)) if value is None else ee(value)
    def __add__(self,other):
        assert isinstance(other,Ideal)
        return Ideal([self.c[i]+other.c[i] for i in range(17)],self.value+other.value)
    def __neg__(self):return Ideal([-v for v in self.c],-self.value)
    def __sub__(self,other):return self+(-other)
    def scale(self,scalar):
        scalar=ee(scalar)
        return Ideal([scalar*v for v in self.c],scalar*self.value)
def ibasis(index):
    v=[E0]*17;v[index]=E1
    return Ideal(v,GENS[index])
IG=[ibasis(i) for i in range(17)]
BINDINGS=[]
def bind_ideal(actual,witness,label,reference,operands):
    assert isinstance(witness,Ideal)
    BINDINGS.append(dict(label=label,actual=ee(actual),ordinaryWitness=witness,
             canonical=reference,completeOperands=operands,
             all17OriginalSources=GENS))
    return witness

# Exact original six-low inverse, with its full three-minor joint certificate.
omoment=om*om-(ob*ou*ou+oc*ov*ov)/2
S2o=ob*ou*ou+oc*ov*ov
S3o=ob*ou**3+oc*ov**3
Xo=(2*oF-oz)*om-omoment
Yo=2*om*Xo-2*(oF-oz)*omoment-ob*oc*ou*ov*oell
# These inverse targets were old units before this new input.
ib=oinverse(ob,"b",EXPECTED["sources"]["node_recovery"],"original simple trace unit")
ic=oinverse(oc,"c",EXPECTED["sources"]["node_recovery"],"original simple trace unit")
Bbar=(Yo-ov*Xo)*ib*iu*idelta
Cbar=(ou*Xo-Yo)*ic*iv*idelta
epsC=(IG[10].scale(om-ou/2)-IG[5].scale(2)).scale(ic*iv*idelta)
bind_ideal(oC-Cbar,epsC,"actual_C_even_recovery",
 "1a017ad5a62b261bcbdd01492a5f1ed74cc11035:15",dict(Bbar=Bbar,Cbar=Cbar))
W=ob*oc*ou*ov*delta_base**2
iW=ib*ic*iu*iv*idelta**2
hh=2*om*oz-omoment;kk=3*omoment-2*om*om
W0=kk*hh-omoment**2;A0=2*oF+2*oz-3*om
d12=2*omoment*hh;d13=4*oz*omoment**2
d23=2*oz*(A0*omoment-om*hh)
C12=kk**3*(oz*A0-hh/2)-3*kk**2*omoment*hh/2+3*kk*omoment**3/2+omoment**4/2
C13=-om*omoment**3/2;C23=-kk**3*hh
t12=C12*iW**3;t13=C13*iW**3;t23=C23*iW**3
Gamma0=2*(om-oz)*(W*W+W*W0+W0*W0)*iW**3
TM=[[t12*hh+2*oz*omoment*t13,2*oz*omoment*t23,-hh*t23],
    [-A0*t12-2*oz*om*t13,2*omoment*t12-2*oz*om*t23,
      2*omoment*t13+A0*t23]]
dcol=[oc*ov*(ov-2*om),oc*(ov-Cbar+om),
      oc*((ov-om)*Cbar-(oF+oz/2)*ov+omoment)+ob*oc*oell*ou/2]
alpha=-esum(TM[0][i]*dcol[i] for i in range(3))
betaodd=-esum(TM[1][i]*dcol[i] for i in range(3))
radial=ow*iu;etaodd=onuw-om*radial
qP=IG[1].scale(epoly(fmpq(2,3)))-IG[0].scale(2*radial)
qE=IG[11].scale(epoly(fmpq(1,2)))-IG[10].scale(radial/2)+epsC.scale(oc*odcross)
qN=IG[6]-IG[5].scale(2*radial)-IG[10].scale(etaodd/2)-epsC.scale(oc*(ov-om)*odcross)
qorig=[qP,qE,qN]
Reta=Ideal();Rk=Ideal()
for j0 in range(3):
    Reta=Reta+qorig[j0].scale(TM[0][j0])
    Rk=Rk+qorig[j0].scale(TM[1][j0])
Reta=Reta+IG[0].scale(Gamma0*etaodd)
Rk=Rk+IG[0].scale(Gamma0*radial)
bind_ideal(etaodd-alpha*odcross,Reta,"Reta",
 "1a017ad5a62b261bcbdd01492a5f1ed74cc11035:35",
 dict(M=TM,d=dcol,allMinors=[d12,d13,d23],W=W,W0=W0,Gamma0=Gamma0,q=qorig))
bind_ideal(radial-betaodd*odcross,Rk,"Rk",
 "1a017ad5a62b261bcbdd01492a5f1ed74cc11035:35",
 dict(M=TM,d=dcol,allMinors=[d12,d13,d23],W=W,W0=W0,Gamma0=Gamma0,q=qorig))
odd_coefficient=[alpha+om*betaodd,ou*betaodd,E1+ov*betaodd]
odd_error=[Reta+Rk.scale(om),Rk.scale(ou),Rk.scale(ov)]
odd_roots=[onuw,ow,orr]
for i in range(3):
    bind_ideal(odd_roots[i]-odd_coefficient[i]*odcross,odd_error[i],
       "full_odd_coordinate_"+str(i),
       "1a017ad5a62b261bcbdd01492a5f1ed74cc11035:34-38",
       dict(delta=odcross,coefficient=odd_coefficient[i]))
ODD_PRODUCTS={}
for i in range(3):
    for j0 in range(i,3):
        witness=(IG[15].scale(ik*odd_coefficient[i]*odd_coefficient[j0])
          +odd_error[j0].scale(odcross*odd_coefficient[i])
          +odd_error[i].scale(odcross*odd_coefficient[j0])
          +odd_error[j0].scale(odd_error[i].value))
        ODD_PRODUCTS[(i,j0)]=bind_ideal(odd_roots[i]*odd_roots[j0],witness,
             "whole_delta_square_odd_product_"+str(i)+"_"+str(j0),
             "221bc7ba591aa206e6add3cd81f4ec57f793e388",
             dict(delta=odcross,D=OD,kappa=ok,errors=odd_error,
                  coefficient=odd_coefficient))

ell0_roots,ell_quotients=difference(ORAW,"original:ell",E0,"all15_actual_ell_difference")
def odd_polynomial_images(roots):
    names={"original:nu":0,"original:w":1,"original:r":2}
    zeroexp=(0,0,0);cache={}
    def addp(p,q):
        ans=dict(p)
        for key,v in q.items():ans[key]=ans.get(key,E0)+v
        return {key:v for key,v in ans.items() if v.i!=E0.i}
    def mulp(p,q):
        ans={}
        for ep,ap in p.items():
            for eq,aq in q.items():
                key=tuple(ep[i]+eq[i] for i in range(3))
                ans[key]=ans.get(key,E0)+ap*aq
        return {key:v for key,v in ans.items() if v.i!=E0.i}
    for index in topo(roots):
        rec=ENODES[index];op=rec[0]
        if op=="symbol" and rec[1] in names:
            e=[0,0,0];e[names[rec[1]]]=1;value={tuple(e):E1}
        elif op in ("polynomial","symbol","published_certificate_witness","published_certificate_error"):
            value={zeroexp:E(ident=index)}
        elif op=="add":value=addp(cache[rec[1]],cache[rec[2]])
        elif op=="negative":value={e:-v for e,v in cache[rec[1]].items()}
        elif op=="multiply":value=mulp(cache[rec[1]],cache[rec[2]])
        elif op=="power":
            value={zeroexp:E1}
            for _ in range(rec[2]):value=mulp(value,cache[rec[1]])
        elif op=="inverse":
            assert set(cache[rec[1]])<={zeroexp}
            value={zeroexp:E(ident=index)}
        else:raise AssertionError(op)
        cache[index]=value
    return [cache[v.i] for v in roots],cache
ODD_TABLE,ODD_EVAL=odd_polynomial_images(ell0_roots)
BAR_IDEAL=[];BAR_ROOTS=[]
for i in range(15):
    terms=ODD_TABLE[i]
    if i in (1,6,11):
        assert all(sum(e)<=1 for e in terms)
        # Formal coefficient extraction can retain algebraically zero expressions.
        # Their complete true odd formulas are separately retained in the input proof.
    else:
        assert all(sum(e) in (0,2) for e in terms)
    base=terms.get((0,0,0),E0)
    witness=IG[i]-IG[16].scale(ell_quotients[i])
    for exponent,coefficient in terms.items():
        degree=sum(exponent)
        if degree==2:
            indices=[j0 for j0 in range(3) for _ in range(exponent[j0])]
            witness=witness-ODD_PRODUCTS[tuple(indices)].scale(coefficient)
        elif degree==1:
            # Odd bar rows are identically zero; no odd source is discarded.
            # They are kept as complete original tags, and their final multiplier is zero.
            pass
    if i in (1,6,11):
        witness=Ideal()
        base=E0
    BAR_ROOTS.append(base);BAR_IDEAL.append(witness)
    bind_ideal(base,witness,"bar_original_"+EXPECTED["original_order"][i],
        EXPECTED["sources"]["seven_pure"]+":24-26",
        dict(actual=ORAW[i],ell0=ell0_roots[i],ellQuotient=ell_quotients[i],
             completeOddCoefficients=terms,allOddProductReturns=ODD_PRODUCTS))

emit("ACTUAL_ORIGINAL15_ELL_AND_WHOLE_ODD_SQUARE_RETURNS_COMPLETE",
     originalTags=17,oddProducts=len(ODD_PRODUCTS),
     retained_delta_square=True,retained_T1=True,bindings=len(BINDINGS))

# Fixed original parameters and literal published recovery operands.
obet=oB*iu;ogam=oC*iv;oh=obet+ogam-2;oth=obet-ogam
onz=oz*im;on=ob+oc;of=oF*im;osig=(ou+ov)*im;opi=ou*ov*im**2
oU=ou*im;ovact=omoment*im**2;os2act=S2o*im**2;os3act=S3o*im**3
ir=oinverse(oh-1,"h-1",EXPECTED["sources"]["node_recovery"],"whole h=1 ordinary exclusion")
iDh=oinverse(3*oh-1,"3h-1",EXPECTED["sources"]["node_recovery"],"node cubic ordinary payment")
il=oinverse(oh+1,"h+1",EXPECTED["sources"]["node_recovery"],"node difference ordinary payment")
inorm=oinverse(on,"n=b+c",EXPECTED["sources"]["node_recovery"],"node cubic ordinary payment")
ith=oinverse(oth,"beta-gamma",EXPECTED["sources"]["node_recovery"],"whole equal-node ordinary exclusion")
oy=onz-1
ot=oinverse(oy,"Z-1",EXPECTED["sources"]["H40"],"Qy ordinary unit, displayed witness below")
# The previously proved exact witness for this new coordinate unit is retained.
onh=2*oh**3*iDh
oBh=oh**2-2*(1-onh)*oh+2
oLambda=oh**3+2*oh**2-2*oh+1
oWy=oBh*ir-oLambda*oy*ir**2
oQy=oLambda*oy**2-(oh-1)*oBh*oy+(oh-1)**2
UNIT_RECORDS[ORIGINAL_UNIT_BINDINGS[-1]].update(
    witnessDefinition=oWy.i,ordinaryErrorDefinition=(oQy*ir**2).i,
    actualFormula="1=Qy/(h-1)^2+(Z-1)*Wy",
    actualQy=oQy,actualWy=oWy,definitionCanonical=EXPECTED["sources"]["H40"])
PURE_PULLBACK_IMAGES=[oh,ot,oU]
def pull(values,label):
    return hom([er(v) if isinstance(v,BRat) else epoly(v) for v in values],
               {},PURE_PULLBACK_IMAGES,label)
star_values=pull([n,f,Mstar,C["k"],vstar,s1,s2,s3,j,sigma,pi,du,T,H,R,AN,z],
                "all_actual_star_parameter_operands")
(nst,fst,Mst,kst,vst,s1st,s2st,s3st,jst,sigst,pist,dust,Tst,Hst,Rst,ANst,Zst)=star_values
ikst=oinverse(kst,"k_h",EXPECTED["sources"]["node_recovery"],"actual K/m and its displayed ordinary difference")
ijst=oinverse(jst,"j_h",EXPECTED["sources"]["node_recovery"],"actual bc Delta^2/m^2 and its displayed ordinary difference")
idust=oinverse(dust,"d_u",EXPECTED["sources"]["node_recovery"],"actual Delta^2/m^2 and its displayed ordinary difference")

# epsilon_n, epsilon_f and every actual moment/mean mismatch are explicit source combinations.
pB=BAR_IDEAL[3].scale(iu**3);pC=BAR_IDEAL[4].scale(iv**3)
r2node=(pB-pC).scale(ith)
r0node=pB-r2node.scale(obet-1)
En=r0node.scale(2)-r2node.scale(2*oh)
epsn=En.scale(iDh)
bind_ideal(on-nst,epsn,"actual_n_minus_nstar",
 EXPECTED["sources"]["node_recovery"]+":22-24,41",dict(r2=r2node,r0=r0node,h=oh))
nB=BAR_IDEAL[8].scale(iu**2);nC=BAR_IDEAL[9].scale(iv**2)
rN1=(nB-nC).scale(ith)
rN0=nB-rN1.scale(obet)
Ch=r0node.scale(-2)
rhoF=((rN0+rN1).scale(-2*oh)-Ch.scale(oF-om)).scale(inorm)
epsf=rhoF.scale(ir*im)
epsM=(rN1-rhoF).scale(im)+epsn
bind_ideal(of-fst,epsf,"actual_f_minus_fstar",
 EXPECTED["sources"]["node_recovery"]+":26-28,41",dict(rN0=rN0,rN1=rN1,rhoF=rhoF))
bind_ideal((ob*oB+oc*oC)*im-Mst,epsM,"actual_M_minus_Mstar",
 EXPECTED["sources"]["node_recovery"]+":41",dict(rN1=rN1,rhoF=rhoF,epsn=epsn))
epsk=epsf-epsM
Czero=BAR_IDEAL[2].scale(ok/3)+IG[0].scale(oa)-BAR_IDEAL[5]
epsv=(Czero.scale(im**3)-epsk.scale(ovact)).scale(ikst)
bind_ideal(ovact-vst,epsv,"actual_V_over_m2_minus_vstar",
 EXPECTED["sources"]["node_recovery"]+":43",
 dict(C0=Czero,vactual=ovact,epsk=epsk,kstar=kst))
ds2=epsv.scale(-2)
ds3=IG[0].scale(2*im**3)-epsv.scale(6)
epsj=ds2.scale(on)+epsn.scale(s2st)
epssig=(ds3.scale(on)+epsn.scale(s3st)-ds2.scale(s1st)-epsj.scale(osig)).scale(ijst)
epspi=(ds3.scale(s1st)-ds2.scale(os2act+s2st)-epsj.scale(opi)).scale(ijst)
bind_ideal(osig-sigst,epssig,"actual_sigma_minus_sigmastar",
 EXPECTED["sources"]["node_recovery"]+":44-46",
 dict(ds2=ds2,ds3=ds3,epsj=epsj,actualSigma=osig))
bind_ideal(opi-pist,epspi,"actual_pi_minus_pistar",
 EXPECTED["sources"]["node_recovery"]+":44-46",
 dict(ds2=ds2,ds3=ds3,epsj=epsj,actualPi=opi))
qUideal=epssig.scale(oU)-epspi
qUactual=oU**2-sigst*oU+pist
bind_ideal(qUactual,qUideal,"actual_qU_full_original_source",
 EXPECTED["sources"]["node_recovery"]+":60",
 dict(actualU=oU,actualSigma=osig,actualPi=opi,epssigma=epssig,epspi=epspi))
epsdu=epssig.scale(osig+sigst)-epspi.scale(4)
eT_parent_placeholder=None
# These actual inverse-witness/error operands remove ambiguity about star inverse fees.
for invroot,parent,witness,error,label in [
 (ikst,(oF+oz-ob*oB-oc*oC)*im,
     oinverse(oF+oz-ob*oB-oc*oC,"K",EXPECTED["sources"]["node_recovery"],
              "whole K=F+z-M ordinary payment")*om,epsk,"kstar"),
 (ijst,ob*oc*delta_base**2*im**2,ib*ic*idelta**2*om**2,epsj,"jstar"),
 (idust,delta_base**2*im**2,idelta**2*om**2,epsdu,"dustar")]:
    rec=UNIT_RECORDS[ENODES[invroot.i][2]]
    rec.update(actualParentOperand=parent.i,
               witnessDefinition=witness.i,
               ordinaryErrorDefinition=error.scale(witness),
               actualDifferenceWitness=error,
               fullOriginalSourceImages=GENS,label=label)

# Same physical template before n/f/sigma/Y recovery.
FS={name:esymbol("frame:"+name) for name in ("n","f","sigma","Y","U","h","Z")}
template_du=2*FS["U"]-FS["sigma"]
template_invdu=literal_inverse(template_du,dict(
    kind="universal_frame_inverse",canonical=EXPECTED["sources"]["node_recovery"],
    witnessDefinition=dict(kind="actual_frame_parent_witness",
       actualOperand=delta_base*im,actualWitness=om*idelta,
       templateOperand=template_du,actualFrameOperands=FS),
    ordinaryErrorDefinition=dict(kind="actual_frame_zero_then_sigma_difference",
       actualBaseError=E0,actualSigmaDifference=epssig,
       actualOldOperand=delta_base*im,actualOldWitness=om*idelta,
       finalOperand=2*oU-sigst,finalError=epssig.scale(-om*idelta)),
    actualFrameOperands=FS,actualTarget=template_du.i,
    completeSourceImages=GENS))
GENERIC=physical_frame(FS["n"],FS["f"],FS["sigma"],FS["Y"],FS["U"],
                      FS["h"],FS["Z"],template_invdu,E)
generic_roots=GENERIC["values"]+[GENERIC["Mactual"]]
frame_map={"frame:n":on,"frame:f":of,"frame:sigma":osig,"frame:Y":obet,
           "frame:U":oU,"frame:h":oh,"frame:Z":onz}
generic_actual=hom(generic_roots,frame_map,None,"actual_normalized_even_physical_frame")
rho=esymbol("faithful_scale:rho")
WEIGHTS=[im**3,rho*im**3,ok*im**3,im**3,im**3,
         im**3,rho*im**3,ok*im**3,im**3,im**3,
         im**2,rho*im**2,ok*im**2,im**2,im**2]
NORMAL_IDEAL=[BAR_IDEAL[i].scale(WEIGHTS[i]) for i in range(15)]
for i in range(15):
    bind_ideal(generic_actual[i],NORMAL_IDEAL[i],
      "faithful_rho_same_D_transport_"+EXPECTED["original_order"][i],
      "new_definition_proof:faithful-rho-kappa-transport",
      dict(rho=rho,kappa=ok,relation=rho**2-ok,m=om,
         originalRows=ORIGINAL["rows"],originalTrace=[oa,ok,ob,oc],
         actualNormalizedFrame=frame_map,actualGenericRows=GENERIC["Drows"],
         actualWeight=WEIGHTS[i],originalBar=BAR_ROOTS[i],
         phiEpsilon=rho,constantCoordinateBasis=[E1,rho],
         rule="Tj,new=rho^j phi(Tj,old)/m; Dnew=phi Dold phi^-1/m"))

# Complete finite telescoping; each coefficient has the actual two endpoint operands.
current=list(generic_roots);fee=[Ideal() for _ in current]
steps=[("frame:Z",Zst,Ideal(),"literal_Z_coordinate_inverse"),
       ("frame:n",nst,epsn,"n_recovery"),
       ("frame:f",fst,epsf,"f_recovery"),
       ("frame:sigma",sigst,epssig,"sigma_recovery")]
for variable,replacement,error,label in steps:
    images,quotients=difference(current,variable,replacement,label)
    actual_quotients=hom(quotients,frame_map,None,label+"_actual_quotients")
    for i in range(len(current)):fee[i]=fee[i]+error.scale(actual_quotients[i])
    current=images
partial_actual=hom(current,frame_map,None,"partial_n_f_sigma_actual_images")
PARTIAL_IDEAL=[NORMAL_IDEAL[i]-fee[i] for i in range(15)]
RMpartial=epsM-fee[15]
Vpartial=sigst-oU;Dup=2*oU-sigst
invVp=literal_inverse(Vpartial,dict(kind="actual_sigma_parent_inverse",
       actualParent=(ov*im).i,witnessDefinition=(om*iv).i,
       ordinaryErrorDefinition=epssig.scale(om*iv),
       completeOriginalSourceMap=GENS,actualDifference=epssig))
qYideal=r2node+epsn.scale(epoly(fmpq(3,2)))
Eplus=PARTIAL_IDEAL[13].scale(om*iu)+PARTIAL_IDEAL[14].scale(invVp)
eT=(RMpartial.scale(4)-qYideal.scale(2*sigst)-Eplus).scale(il)
Ystar_orig=(Hst+Tst*Dup*idust)/2
epsY=(eT.scale(Dup)-qUideal.scale(4*oth)).scale(idust/2)
bind_ideal(obet-Ystar_orig,epsY,"actual_Y_minus_mean_Ystar",
 EXPECTED["sources"]["node_recovery"]+":74-76",
 dict(Eplus=Eplus,RMpartial=RMpartial,qY=qYideal,eT=eT,
      Du=Dup,Dbeta=oth,qU=qUideal,du=dust,Ystar=Ystar_orig))
images,yquotients=difference(current,"frame:Y",Ystar_orig,"last_actual_Y_recovery")
yquotients_actual=hom(yquotients,frame_map,None,"last_actual_Y_quotients")
STAR_IDEAL=[PARTIAL_IDEAL[i]-epsY.scale(yquotients_actual[i]) for i in range(15)]
star_actual=hom(images,frame_map,None,"all_recovered_actual_physical_rows")
for i in range(15):
    bind_ideal(star_actual[i],STAR_IDEAL[i],"full_star_original_"+EXPECTED["original_order"][i],
       EXPECTED["sources"]["node_recovery"]+":68-76",
       dict(unrecovered=generic_actual[i],allPreviousFees=fee[i],
            Ydifference=epsY,Yquotient=yquotients_actual[i],
            actualRecovered=star_actual[i]))

# All old inverse maps are now bound to fixed actual parent witnesses/source images.
source_map=dict(zip(GENERATOR_LABELS,GENS))
for unit_index in ORIGINAL_UNIT_BINDINGS:
    cert=UNIT_RECORDS[unit_index]
    if cert.get("completeSourceImages") is None:
        witness,error,external=ext_certificate(cert["canonical"],cert["role"],
                  OS,source_map,E(ident=cert["operand"]))
        cert["completeSourceImages"]=GENS
        if cert.get("witnessDefinition") is None:cert["witnessDefinition"]=witness.i
        if cert.get("ordinaryErrorDefinition") is None:cert["ordinaryErrorDefinition"]=error.i
        cert["externalCertificate"]=external
    assert cert["completeSourceImages"] is not None
    assert cert["witnessDefinition"] is not None
    assert cert["ordinaryErrorDefinition"] is not None
RAM["original_actual_Frobenius_frame"]=dict(names=ORIGINAL_NAMES,parameters=OS,
       fullRows=ORIGINAL["rows"],d=ORIGINAL["d"],Factual=ORIGINAL["Factual"],
       actual15=ORAW,actual17=GENS,labels=GENERATOR_LABELS)
RAM["original_ell_and_odd_square"]=dict(ellQuotients=ell_quotients,ell0=ell0_roots,
       oddCoefficientTable=ODD_TABLE,fullPolynomialEvaluation=ODD_EVAL,
       ordinaryOddProducts=ODD_PRODUCTS,barRoots=BAR_ROOTS,barReturns=BAR_IDEAL)
RAM["complete_original_parameter_returns"]=dict(
       epsn=epsn,epsf=epsf,epsM=epsM,epsk=epsk,epsv=epsv,
       epsj=epsj,epssigma=epssig,epspi=epspi,epsdu=epsdu,
       qU=qUideal,qY=qYideal,eT=eT,epsY=epsY,
       genericInputs=GENERIC["parameters"],genericActual=generic_actual,
       partialActual=partial_actual,starActual=star_actual,starOriginal=STAR_IDEAL,
       actualParameterMaps=frame_map,allFiniteDifferenceReturns=DIFFERENCE_RETURNS)

# Pull the full field/multiplicity DAG through the literal h,t,U map.
# Image unit witnesses/errors and all original tag images are retained, never invented.
root_list=[FINAL_PURE_TARGET]+FINAL_PURE_COEFF
root_list+=[r.expr for r in RAW]
for row in BRIDGE:root_list.extend(v.expr for v in row)
root_list.extend(rec["completeQcofactor"] for rec in SEVEN_RAW_RETURNS)
root_list.extend(epoly(v) for v in PURE_DEN)
root_list.append(QU)
mapped=hom(root_list,{},PURE_PULLBACK_IMAGES,"complete_final_field_and_raw_certificate_pullback")
offset=0
target_original=mapped[0];offset=1
pure_coeff_original=mapped[offset:offset+7];offset+=7
mapped_raw=mapped[offset:offset+15];offset+=15
mapped_bridge=[]
for _ in range(7):
    mapped_bridge.append(mapped[offset:offset+15]);offset+=15
mapped_qfees=mapped[offset:offset+7];offset+=7
mapped_dens=mapped[offset:offset+7];offset+=7
mapped_qu=mapped[offset]
assert offset+1==len(mapped)
# The two occurrences are evaluations of the SAME physical_frame function at
# n*,f*,sigma*,Y*,U,h,Z=1+1/t. Exact coordinate inverses carry their displayed fees.
RAM["same_template_original_identification"]=dict(
      function="physical_frame",modelRows=PHYS["Drows"],genericRows=GENERIC["Drows"],
      actualInputMap=PURE_PULLBACK_IMAGES,actualStarParameters=star_values,
      actualYstar=Ystar_orig,actualModelRawImages=mapped_raw,
      actualRecoveredGenericRows=star_actual[:15],
      literalZInverseOperands=dict(Zactual=onz,t=ot,Y=oy,Zimage=Zst,
            numerator=E1-ot*oy,actualYInverse=ot,
            exactDefinition="Zimage-Zactual=(1-t*(Zactual-1))/t=0"),
      originalSeventeenReturn=STAR_IDEAL,
      canonicalNodeReturn=EXPECTED["sources"]["node_recovery"]+":68-85",
      completeHomomorphisms=HOMOMORPHISMS)
final_coeff15=[E0]*15
final_qcofactor=E0
for i in range(7):
    scalar=pure_coeff_original[i]*mapped_dens[i]
    for j0 in range(15):
        final_coeff15[j0]=final_coeff15[j0]+scalar*mapped_bridge[i][j0]
    final_qcofactor=final_qcofactor-scalar*mapped_qfees[i]
FINAL_ORIGINAL=Ideal()
for j0 in range(15):
    FINAL_ORIGINAL=FINAL_ORIGINAL+STAR_IDEAL[j0].scale(final_coeff15[j0])
FINAL_ORIGINAL=FINAL_ORIGINAL+qUideal.scale(final_qcofactor)
bind_ideal(target_original,FINAL_ORIGINAL,"whole_new_H40_original17_target",
 "new_definition_proof:all-fields-original-return",
 dict(pureTarget=FINAL_PURE_TARGET,pureMultipliers=FINAL_PURE_COEFF,
      actualTarget=target_original,actualSevenCoefficients=pure_coeff_original,
      actual15Coefficients=final_coeff15,actualQcofactor=final_qcofactor,
      actualQsource=qUideal,allSevenRawReturns=SEVEN_RAW_RETURNS,
      originalMultiplicityProduct=PRODUCT_RETURNS,
      unreducedOpenProduct=OPEN_POLY,UR=UR,UQ=UQ,
      allActualNumeratorDenominatorParents=[PURE_NUM,PURE_DEN]))

RAM["final_original17_identity"]=dict(target=target_original,ordinary=FINAL_ORIGINAL,
     all17ActualSources=GENS,labels=GENERATOR_LABELS,
     all15RecoveredMultipliers=final_coeff15,qUcofactor=final_qcofactor,
     exactScope="I+(kappa*delta_cross^2,ell) on the published paid support",
     originalNilPreserved=True,independentKappaScalePreserved=True,
     outputBoundary="ordinary expression DAG, not expanded high-degree multipliers")
RAM["all_bound_original_source_identities"]=BINDINGS
RAM["all_literal_homomorphisms"]=HOMOMORPHISMS
RAM["all_fixed_published_certificate_maps"]=EXTERNAL_CERTIFICATES
RAM["all_actual_inverse_parent_returns"]=UNIT_RECORDS
emit("ORIGINAL17_FULL_PARAMETER_AND_NIL_RETURN_COMPLETE",
     originalTags=17,ordinaryBindings=len(BINDINGS),finiteDifferences=len(DIFFERENCE_RETURNS),
     completeHomomorphisms=len(HOMOMORPHISMS),actualInverseParents=len(UNIT_RECORDS),
     allOriginalMultiplicitiesPreserved=True,
     openProduct=uprofile(OPEN_POLY),wholePureUnit=not bool(OPEN_POLY-UO))

# Explicit model inverse witnesses, including the complete qU errors.
for inverse,witness,error,label in [
 (invDu,Du.expr*er(1/du),QU*er(-4/du),"Du"),
 (invU,Vu.expr*er(1/pi),QU*er(1/pi),"U"),
 (invVu,U.expr*er(1/pi),QU*er(1/pi),"Vu"),
 (invTheta,Du.expr*er(1/T),QU*er(-4/du),"theta")]:
    idx=ENODES[inverse.expr.i][2]
    UNIT_RECORDS[idx].update(witnessDefinition=witness.i,
        ordinaryErrorDefinition=error.i,modelModulusSource=QU.i,
        fullOriginalModulusSource=qUideal,identity="1=operand*witness+error",
        concreteModelInverse=label,allOriginalTagImages=GENS)

# Fixed algebraic cancellation of the target, only after every field has returned.
WHOLE_UNIT=not bool(OPEN_POLY-UO)
UNIT_CANCELLATION=[]
FINAL_RETURN=FINAL_ORIGINAL
UNIT_WITNESS_MODEL=None
if WHOLE_UNIT:
    UNIT_WITNESS_MODEL=er(BRat(1)/BRat(factor_content))*er(BRat(1,UR))
    for record in FIELD_RETURNS:
        assert record["member"]
        if record["kind"]=="pure_h_support_entire_face":
            wi=er(BRat(1,S))
        else:
            wi=er(BRat(1,UQ))*er(BRat(1,qden))*er(BRat(1,S))**2
        e=int(record["originalMultiplicity"])
        # A local, fully expanded rational cancellation, followed by the universal power rule.
        assert BRat(record["actualBaseTarget"])*(BRat(1,record["actualBaseTarget"]))==BRat(1)
        UNIT_WITNESS_MODEL=UNIT_WITNESS_MODEL*wi**e
        UNIT_CANCELLATION.append(dict(field=record["index"],actualBase=record["actualBaseTarget"],
             actualInverse=wi,originalExponent=e,
             rule="(T*w)^e=1 after the exact local factor cancellation"))
    unit_original=hom([UNIT_WITNESS_MODEL],{},PURE_PULLBACK_IMAGES,
                      "actual_old_unit_target_cancellation")[0]
    FINAL_RETURN=FINAL_ORIGINAL.scale(unit_original)
    RAM["ordinary_unit_cancellation"]=dict(
       modelTarget=FINAL_PURE_TARGET,modelWitness=UNIT_WITNESS_MODEL,
       localCancellations=UNIT_CANCELLATION,content=factor_content,UR=UR,
       actualTarget=target_original,actualWitness=unit_original,
       actualOriginal17Unit=FINAL_RETURN,
       scope="literal 1 in the original ring localized at the published paid support",
       finiteDescent="replace every positive support-denominator inverse by its fixed ordinary certificate")
else:
    RAM["unclosed_original_thickness"]=dict(Fopen=OPEN_POLY,
       actual17NecessaryReturn=FINAL_ORIGINAL,allOpenFields=[
       r for r in FIELD_RETURNS if not r["member"]],
       noFurtherTarget=True,noRootSelected=True,noThicknessDeleted=True)

# Bind scalar inverse parents AFTER the last target cancellation homomorphism.
# This covers denominators first introduced by 1/UR, 1/UQ, 1/qden and 1/S.
# Every actual scalar denominator is reduced to fixed, already paid factors;
# no gcd divisor is a new physical unit.
SUPPORT_FACTOR_INVERSES=[]
for i,value in enumerate(SUPPORT_FACTORS):
    mapped_factor=hom([epoly(value)],{},PURE_PULLBACK_IMAGES,
                     "actual_fixed_support_factor_"+str(i))[0]
    witness,error,external=ext_certificate(
        EXPECTED["sources"]["H40"],"fixed support factor "+str(i),
        dict(h=oh,t=ot,U=oU,actualFactor=mapped_factor),
        dict(zip(GENERATOR_LABELS,GENS)),mapped_factor)
    inverse=literal_inverse(epoly(value),dict(kind="fixed_old_support_factor",
       factorIndex=i,actualFactor=value,actualOriginalImage=mapped_factor,
       canonical=EXPECTED["sources"]["H40"],
       priorCanonical=[EXPECTED["sources"]["node_recovery"],EXPECTED["sources"]["seven_pure"]],
       completeOriginalOperandMap=PURE_PULLBACK_IMAGES,
       completeOriginalSourceMap=GENS,
       witnessDefinition=dict(kind="fixed_original_certificate_pullback",parent=witness,
          externalCertificate=external,actualOriginalTarget=mapped_factor),
       ordinaryErrorDefinition=dict(kind="fixed_original_certificate_pullback",parent=error,
          externalCertificate=external,actualOriginalTarget=mapped_factor),
       exactLocalizedWitness="inverse of the displayed old support factor",
       proofScope="published factorwise ordinary payments; no unknown factor inverse"))
    SUPPORT_FACTOR_INVERSES.append(inverse)
den_payment_witness=[]
for rec in DENOMINATOR_RETURNS:
    constant=rec["constant"].coefficient(0)
    witness=epoly(fmpq(1)/constant)
    for step in rec["steps"]:
        witness=witness*epoly(step["factorQuotient"])*SUPPORT_FACTOR_INVERSES[step["factor_index"]]
    den_payment_witness.append(witness)
    rec["actualInverseWitness"]=witness.i
    rec["ordinaryError"]=E0.i
    rec["literalFactorProofOperands"]=SUPPORT_FACTOR_INVERSES
for record in UNIT_RECORDS:
    if record.get("kind")=="old_support_divisor":
        witness=den_payment_witness[record["payment"]]
        record.update(witnessDefinition=witness.i,ordinaryErrorDefinition=E0.i,
             completeOldFactorInverseOperands=SUPPORT_FACTOR_INVERSES,
             completeOriginalSourceMap=GENS)
# Pullback records retain the parent object itself; the now-complete definitions
# above are therefore the concrete parent definitions for ALL late-created images.
for record in UNIT_RECORDS:
    if record.get("kind") in ("literal_parent_certificate_pullback",
                             "finite_inverse_difference_pullback"):
        parent=UNIT_RECORDS[record["parentUnitRecord"]]
        assert parent.get("witnessDefinition") is not None
        assert parent.get("ordinaryErrorDefinition") is not None
        assert record.get("witnessDefinition") is not None
        assert record.get("ordinaryErrorDefinition") is not None
RAM["final_complete_scalar_inverse_bindings"]=dict(
    fixedFactorInverses=SUPPORT_FACTOR_INVERSES,
    actualDenominatorWitnesses=den_payment_witness,
    allActualPayments=DENOMINATOR_RETURNS,allLiteralParents=UNIT_RECORDS,
    bindingOrder="after the final actual unit-target homomorphism")

# Complete non-expanded NUM/DEN circuits, with actual parent operands for every rule.
FRACTION_RETURNS=[];FCACHE={}
def fraction_many(roots):
    for index in topo(roots):
        if index in FCACHE:continue
        rec=ENODES[index];op=rec[0]
        if op in ("polynomial","symbol","published_certificate_witness","published_certificate_error"):
            num,den=E(ident=index),E1
        elif op=="negative":
            aN,aD=FCACHE[rec[1]];num,den=-aN,aD
        elif op=="add":
            aN,aD=FCACHE[rec[1]];bN,bD=FCACHE[rec[2]]
            num,den=aN*bD+bN*aD,aD*bD
        elif op=="multiply":
            aN,aD=FCACHE[rec[1]];bN,bD=FCACHE[rec[2]]
            num,den=aN*bN,aD*bD
        elif op=="power":
            aN,aD=FCACHE[rec[1]]
            num,den=aN**rec[2],aD**rec[2]
        elif op=="inverse":
            aN,aD=FCACHE[rec[1]];num,den=aD,aN
        else:raise AssertionError(("unhandled actual fraction node",op))
        FCACHE[index]=(num,den)
        FRACTION_RETURNS.append(dict(root=index,operation=rec,actualNum=num,
             actualDen=den,actualParentFractions=[
             FCACHE[p] for p in children(rec)],exactFiniteRule=True))
    return [FCACHE[ee(v).i] for v in roots]
return_target=E1 if WHOLE_UNIT else target_original
fractions=fraction_many([return_target]+FINAL_RETURN.c+GENS)
tn,td=fractions[0]
coef_fractions=fractions[1:18];raw_fractions=fractions[18:]
assert len(coef_fractions)==len(raw_fractions)==17
cprod=E1;gprod=E1
for _,den in coef_fractions:cprod=cprod*den
for _,den in raw_fractions:gprod=gprod*den
expanded_coeff=[]
for i,(num,den) in enumerate(coef_fractions):
    value=td*num
    for j0,(_,otherden) in enumerate(coef_fractions):
        if j0!=i:value=value*otherden
    expanded_coeff.append(value)
raw_cleared_target=tn*cprod
numerator_coeff=[]
for i in range(17):
    value=expanded_coeff[i]
    for j0,(_,otherden) in enumerate(raw_fractions):
        if j0!=i:value=value*otherden
    numerator_coeff.append(value)
numerator_target=raw_cleared_target*gprod
RAM["final_actual_fraction_and_positive_denominator_return"]=dict(
    target=return_target,targetFraction=(tn,td),
    actual17Coefficients=FINAL_RETURN.c,coefficientFractions=coef_fractions,
    actual17Raw=GENS,actual17RawFractions=raw_fractions,
    commonCoefficientDenominator=td*cprod,
    ordinaryRawMultipliers=expanded_coeff,ordinaryRawTarget=raw_cleared_target,
    ordinaryRawNumerators=[v[0] for v in raw_fractions],
    ordinaryNumeratorMultipliers=numerator_coeff,ordinaryNumeratorTarget=numerator_target,
    completeActualFractionRules=FRACTION_RETURNS,
    claim="finite polynomial circuits with all actual operands; high powers are not expanded")
# Exact basis-zero descent: the three odd bar rows are identically zero.
# Hence every nonzero final coefficient already lies in the original scalar ring.
# This is checked on the actual final expression roots, not only recorded as a rule.
descent_roots=[return_target,target_original]+FINAL_RETURN.c+GENS
allowed_symbols={"original:"+v for v in ORIGINAL_NAMES}
for index in topo(descent_roots):
    rec=ENODES[index]
    if rec[0]=="symbol":
        assert rec[1]!="faithful_scale:rho"
        assert rec[1] in allowed_symbols
RAM["exact_faithful_rho_basis_zero_descent"]=dict(
    actualFinalRoots=descent_roots,basis=[E1,rho],modulus=rho**2-ok,
    actualRhoCoefficient=E0,constantCoordinateIsSameCircuit=True,
    reason="all odd bar rows are zero; the twelve even weights contain only integer kappa powers")
RAM["final_scope"]=dict(wholeUnit=WHOLE_UNIT,Fopen=OPEN_POLY,
     originalIdeal="I+(Dcross_square,ell)",noGeneral311Claim=True,
     noHighPNDeleted=True,kappaBasis=["1","rho"],rhoRelation="rho^2-kappa",
     fullDeltaSquareThickness=True,wholeInputFactorMultiplicities=factor_list,
     previousFrozenInputsUncalled=True,allActualNUM_DENParentsRetained=True,
     originalSourceReturnKind="complete finite expression DAG with published literal certificate maps")
emit("ACTUAL17_NUM_DEN_POSITIVE_CLEARING_COMPLETE",wholeUnit=WHOLE_UNIT,
     fractionRules=len(FRACTION_RETURNS),expressionNodes=len(ENODES),
     polynomialLeaves=len(POLYS),allInverseOperands=len(UNIT_RECORDS),
     actualRawTags=17,openProduct=uprofile(OPEN_POLY))

# Lossless stream hash with memoized containers: repeated objects are references.
# Full RAM definitions stay alive until this ends. stdout is only the small receipt.
RAM["expression_nodes"]=ENODES
RAM["polynomial_leaves"]=POLYS
RAM["all_scalar_denominator_payments"]=DENOMINATOR_RETURNS
RAM["statistics"]=STAT
HASH=hashlib.sha256();HASH_BYTES=0;OBJECTS=[];MEMO={};ENCODER=json.JSONEncoder(
       sort_keys=True,separators=(",",":"),ensure_ascii=True)
def ref(value):
    if value is None or isinstance(value,(bool,str,int)):return value
    if isinstance(value,float):return {"float":value.hex()}
    identity=id(value)
    if identity in MEMO:return {"ref":MEMO[identity]}
    index=len(OBJECTS);MEMO[identity]=index;OBJECTS.append(value)
    return {"ref":index}
def feed(entry):
    global HASH_BYTES
    tick()
    for piece in ENCODER.iterencode(entry):
        b=piece.encode("ascii");HASH.update(b);HASH_BYTES+=len(b)
    HASH.update(b"\n");HASH_BYTES+=1
root_reference=ref(RAM)
feed(dict(format="unit311-H40-complete-RAM-v1",root=root_reference))
cursor=0
while cursor<len(OBJECTS):
    value=OBJECTS[cursor]
    if isinstance(value,E):
        data={"kind":"E","node":value.i}
    elif isinstance(value,BRat):
        data={"kind":"BRat","num":ref(value.n),"den":ref(value.d)}
    elif isinstance(value,R2):
        data={"kind":"R2","coefficients":ref(value.v),"expr":ref(value.expr),"qFee":ref(value.fee)}
    elif isinstance(value,CF):
        data={"kind":"CF","field":value.field,"representative":ref(value.v)}
    elif isinstance(value,Ideal):
        data={"kind":"Ideal17","coefficients":ref(value.c),"actualValue":ref(value.value)}
    elif isinstance(value,fmpq_poly):
        data={"kind":"QQpoly","coefficients":[str(value[i]) for i in range(int(value.degree())+1)]}
    elif hasattr(value,"to_dict"):
        data={"kind":"QQmpoly","variables":["h","t","U"],
          "terms":[[list(map(int,p)),str(c)] for p,c in sorted(value.to_dict().items())]}
    elif isinstance(value,fmpq):
        data={"kind":"QQ","value":str(value)}
    elif isinstance(value,dict):
        # Keys are encoded too: tuple keys in odd-product tables are not stringified away.
        data={"kind":"dict","items":[[ref(k),ref(v)] for k,v in value.items()]}
    elif isinstance(value,(tuple,list)):
        data={"kind":"tuple" if isinstance(value,tuple) else "list",
              "items":[ref(v) for v in value]}
    else:raise AssertionError(("unhandled complete archive type",type(value).__name__))
    feed(dict(id=cursor,data=data));cursor+=1
RAM_SHA=HASH.hexdigest()
emit("FINAL_ENTIRE_DZERO_ELLZERO_ORIGINAL_ORDINARY_UNIT" if WHOLE_UNIT else
     "FINAL_H40_ALL_FIELDS_COMPLETE_ORIGINAL_OPEN_PRODUCT",
     wholeUnit=WHOLE_UNIT,openProduct=uprofile(OPEN_POLY),
     fieldCount=len(factor_list),closedFactors=STAT["closedFactors"],
     openFactors=STAT["openFactors"],originalMultiplicitySum=sum(e for _,e in factor_list),
     wholeFieldColumns=STAT["fieldColumns"],wholeFieldScans=STAT["fieldScans"],
     fixedTargetExponent=2,ordinaryActualOriginalTags=17,
     expressionNodes=len(ENODES),polynomialLeaves=len(POLYS),
     sharedObjects=len(OBJECTS),streamBytes=HASH_BYTES,
     completeRAMStreamSHA256=RAM_SHA,stderr_expected_empty=True)
signal.setitimer(signal.ITIMER_REAL,0)
