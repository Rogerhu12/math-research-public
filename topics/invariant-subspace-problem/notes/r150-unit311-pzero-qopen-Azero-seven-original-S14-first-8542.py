#!/usr/bin/env python3
"""Exactly one full seven-source first invocation on p=0,q-open,A=0.
A means t+1-3m, not the physical support point.
The whole m=1,t=2 component is retained; B/C transports the other component.
All seven literal QQ[c] numerators precede Euclid. Fixed target S^14.
No pilot, import, AST, modular trial, or research run precedes registration.
"""
import time
START=time.perf_counter()
import signal
import resource
signal.setitimer(signal.ITIMER_REAL,max(0.001,120.0-(time.perf_counter()-START)))
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
from fractions import Fraction as Q
import hashlib
import json

INVOCATION="ISP-8542-20261201-unit311-pzero-qopen-Azero-seven-full-original-S14-first"
NAMES=("PB","PC","NB","NC","E2","EB","EC")
DIVISIONS=0

def trim(x):
    z=list(x)
    while z and not z[-1]:
        z.pop()
    return tuple(z)

class P:
    """Literal univariate QQ[c] polynomial; no algebraic quotient."""
    __slots__=("v",)
    def __init__(self,x=0):
        if isinstance(x,P):
            self.v=x.v
        elif isinstance(x,(list,tuple)):
            self.v=trim(Q(a) for a in x)
        else:
            self.v=trim([Q(x)])
    @staticmethod
    def co(x):
        return x if isinstance(x,P) else P(x)
    def __bool__(self):
        return bool(self.v)
    def __eq__(self,x):
        return self.v==P.co(x).v
    def deg(self):
        return len(self.v)-1
    def __add__(self,x):
        x=P.co(x)
        return P([(self.v[i] if i<len(self.v) else Q(0))+
                  (x.v[i] if i<len(x.v) else Q(0))
                  for i in range(max(len(self.v),len(x.v)))])
    __radd__=__add__
    def __neg__(self):
        return P([-a for a in self.v])
    def __sub__(self,x):
        return self+(-P.co(x))
    def __rsub__(self,x):
        return P.co(x)+(-self)
    def __mul__(self,x):
        x=P.co(x)
        if not self or not x:
            return P()
        z=[Q(0)]*(len(self.v)+len(x.v)-1)
        for i,a in enumerate(self.v):
            for j,b in enumerate(x.v):
                z[i+j]+=a*b
        return P(z)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=Q(x)
        if not x:
            raise ZeroDivisionError("rational coefficient")
        return P([a/x for a in self.v])
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        z,b=P(1),self
        while n:
            if n&1:
                z=z*b
            n>>=1
            if n:
                b=b*b
        return z
    def data(self):
        return [[a.numerator,a.denominator] for a in self.v]

def pdiv(p,q):
    global DIVISIONS
    if not q:
        raise ZeroDivisionError("polynomial divisor")
    DIVISIONS+=1
    r=list(p.v)
    out=[Q(0)]*max(0,len(r)-len(q.v)+1)
    while r and len(r)>=len(q.v):
        j=len(r)-len(q.v)
        a=r[-1]/q.v[-1]
        out[j]+=a
        for i,b in enumerate(q.v):
            r[i+j]-=a*b
        r=list(trim(r))
    return P(out),P(r)

def egcd(p,q):
    r0,r1=p,q
    s0,s1=P(1),P()
    t0,t1=P(),P(1)
    while r1:
        a,r=pdiv(r0,r1)
        r0,r1=r1,r
        s0,s1=s1,s0-a*s1
        t0,t1=t1,t0-a*t1
    if not r0:
        return P(),s0,t0
    lc=r0.v[-1]
    return r0/lc,s0/lc,t0/lc

class R:
    """Exact fraction p/rho^n, without gcd or cancelling any parameter."""
    __slots__=("p","n")
    def __init__(self,p=0,n=0):
        if isinstance(p,R):
            assert n==0
            self.p,self.n=p.p,p.n
        else:
            assert isinstance(n,int) and n>=0
            self.p,self.n=P.co(p),n
    @staticmethod
    def co(x):
        return x if isinstance(x,R) else R(x)
    def __add__(self,x):
        x=R.co(x)
        n=max(self.n,x.n)
        return R(self.p*RHO**(n-self.n)+x.p*RHO**(n-x.n),n)
    __radd__=__add__
    def __neg__(self):
        return R(-self.p,self.n)
    def __sub__(self,x):
        return self+(-R.co(x))
    def __rsub__(self,x):
        return R.co(x)+(-self)
    def __mul__(self,x):
        x=R.co(x)
        return R(self.p*x.p,self.n+x.n)
    __rmul__=__mul__
    def __truediv__(self,x):
        return R(self.p/Q(x),self.n)
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        return R(self.p**n,self.n*n)

def emit(stage,**kw):
    print(json.dumps(dict(stage=stage,invocation=INVOCATION,
        elapsedSeconds=time.perf_counter()-START,**kw),
        ensure_ascii=False,sort_keys=True,separators=(",",":")),flush=True)

cp=P([0,1])
bp=1-2*cp
JP=12*cp**2-6*cp+1
ZP=16*cp**2-18*cp+1
FP=-16*cp**3+28*cp**2-8*cp+1
WP=40*cp**2-26*cp+5
RHO=2*bp*JP
SUPPORT=bp*cp*JP*ZP
m,t,L=Q(1),Q(2),Q(-1)
a,b,c=R(cp),R(bp),R(cp)
V=b/2
F=R(bp*FP,1)
B=R(bp*(36*cp**2-8*cp+1),1)
C=R(bp*(32*cp**2-10*cp+1),1)
ell=R(4*bp*cp*(2*cp+1),1)
q0=-c
alpha=c+q0
w0=R(2*cp*WP,1)
r0=1+t*w0
n0=w0
D=R(-bp*bp*ZP,1)
HB=B-a-c*ell
HC=C-a*t-b*ell
M2=2*F-a*m-b*B-c*C
SA=M2-b*HB-c*HC

def simple_rows(u,v,bi,ci,Bi,Ci,Hi,Hj,wi,wj):
    T2=a*u*u+2*u*Hi+ci*ell*ell
    T3=a*u*u*u+3*u*u*Hi+ci*ell*ell*ell
    L1=a*m*u+m*Hi+u*M2+ci*Ci*ell
    L2=a*m*u*u+2*m*u*Hi+M2*u*u+ci*Ci*ell*ell
    Ki=u*u*SA+2*ci*ell*(a*u*v+u*Hj+v*Hi)
    Pi=T3/2-3*Bi*T2/2+Bi**3+D*(3*(u-Bi)*wi*wi/2)
    Ni=(L2-F*T2)/2-Bi*L1+F*Bi*Bi+Ki/4
    Ni=Ni+D*((m-F)*wi*wi/2+(u-Bi)*n0*wi+
             (u*q0*wi+ci*ell*wi*wj)/2)
    Ei=T2-2*L1-2*Bi*Bi+4*F*Bi+D*(wi*wi-2*n0*wi)
    return Pi,Ni,Ei

PB,NB,EB=simple_rows(Q(1),t,b,c,B,C,HB,HC,w0,r0)
PC,NC,EC=simple_rows(t,Q(1),c,b,C,B,HC,HB,r0,w0)
S2=b+c*t*t
S3=b+c*t*t*t
X1=b*w0+c*t*r0
W2=b*w0*w0+c*r0*r0
J1=b*B*w0+c*C*r0
J2=b*B*w0*w0+c*C*r0*r0
Z0=b*B+c*t*C
Z2=m*SA+b*B*HB+c*C*HC
K02=S2*SA+b*c*ell*(t*HB+HC)
E2=2*b*HB+2*c*t*HC-2*Z2-4*m*M2+4*F*M2
E2=E2+D*(W2-2*n0*q0-2*n0*n0)
literal_rows=(PB,PC,NB,NC,E2,EB,EC)

# All original rows already exist. Check the complete original low identities
# in this same invocation, not by a preliminary trial or selected subset.
P0=m**3-3*S2*m/2+S3/2
E0=S2-2*b*B-2*c*t*C-2*m*m+4*F*m
N0=b*(1-2*m)*B/2+c*t*(t-2*m)*C/2+F*V+b*c*t*ell/2
P1c=3*(2*V*n0+b*(1-2*m)*w0+c*t*(t-2*m)*r0)/2
E1c=2*((2*F-3*m)*n0+b*(1-B+m)*w0+c*(t-C+m)*r0)
N1c=n0*E0/2+b*w0*((1-m)*B-F+V)
N1c=N1c+c*r0*((t-m)*C-F*t+V)+b*c*ell*(t*w0+r0)/2
AP2=3*V*M2+3*b*(1-2*m)*HB/2+3*c*t*(t-2*m)*HC/2
BP2=3*(b*(1-m)*w0*w0+c*(t-m)*r0*r0)/2-3*n0*X1+3*m*n0*n0
P2=AP2+D*BP2
AN2=b*(B-F)*HB+c*(C-F)*t*HC-m*Z2-M2*Z0+2*F*m*M2+K02/2
BN2=J2/2-F*W2/2-2*m*n0*q0+F*n0*n0-n0*J1+q0*X1+b*c*ell*w0*r0/2
N2=AN2+D*BN2
ib=R(2*JP,1)
Y=1-2*F*ib
Q0=2*V+t*t-2*m*t
JC=m*(1-2*b)*(1-2*c)/(2*t*L)+q0*q0
J0C=V*(1-2*b)*(1-2*c)/(2*t*L)+m*q0*q0
checks={
 "trace":a+b+c-1,"base_mean":m-b-c*t,
 "variance":V-m*m+S2/2,"q_definition":n0-b*w0-c*r0-q0,
 "P0":P0,"E0":E0,"N0":N0,"P1":P1c,"E1":E1c,"N1":N1c,
 "P2":P2,"N2":N2,
 "affine_B":b*L*(B-F)-V*t*(1-2*c)*Y,
 "affine_C":c*t*L*(C-F)-V*(1-2*b)*Y,
 "affine_ell":b*ell+2*V*Y+2*(t-m)*(C-F),
 "beta":V*w0-((2*F-3*m)*alpha+c*(t-C+m)),
 "qstar":2*V*q0+c*Q0,
 "J":JC-R(JP)/4,"J0":J0C-R(FP)/8,
 "J_F":JC*F-J0C,
 "D_P2":D+R(bp*ZP,0)*R(bp,1),
 "D_Z_unit_relation":2*R(JP)*D+b*R(ZP)
}
for name,z in checks.items():
    z=R.co(z)
    assert not z.p,("complete original identity",name,z.p.deg(),z.n)

raw=[]
for name,z in zip(NAMES,literal_rows):
    assert z.n<=4,("unexpected denominator exponent",name,z.n)
    p=z.p*RHO**(4-z.n)
    assert p.deg()<=14,("unplanned full degree",name,p.deg())
    assert R(p,4).p*RHO**z.n==z.p*RHO**4
    raw.append(p)
emit("ALL_SEVEN_ORIGINAL_QQ_C_ROWS_AND_COMPLETE_LOW_IDENTITIES_RETURNED",
     rows=7,lowIdentities=len(checks),rhoPower=4,
     rawDegrees=[p.deg() for p in raw],originalDenominatorPowers=[z.n for z in literal_rows],
     fixedTarget="(b*c*Jp*Zp)^14")

g=P()
cof=[P() for _ in NAMES]
for j,p in enumerate(raw):
    gn,x,y=egcd(g,p)
    cof=[x*u for u in cof]
    cof[j]=cof[j]+y
    g=gn
assert sum((u*r for u,r in zip(cof,raw)),P())==g
divisibilities=[]
if g:
    for p in raw:
        quot,rem=pdiv(p,g)
        assert not rem
        divisibilities.append(quot)
else:
    assert not any(raw)
    divisibilities=[P() for _ in raw]

target=SUPPORT**14
if g:
    tq,tr=pdiv(target,g)
else:
    tq,tr=P(),target
member=not tr
target_cof=[tq*u for u in cof] if member else []
if member:
    assert sum((u*r for u,r in zip(target_cof,raw)),P())==target
certificate={
 "invocation":INVOCATION,"variable":"c","rowNames":list(NAMES),
 "rho":RHO.data(),"rhoPower":4,"support":SUPPORT.data(),"fixedExponent":14,
 "rawSevenRows":[p.data() for p in raw],
 "literalOriginalRows":[{"numerator":z.p.data(),"denominatorPower":z.n} for z in literal_rows],
 "completeLowChecks":[{"name":name,"denominatorPower":R.co(z).n,"zeroNumerator":True}
                     for name,z in checks.items()],
 "gcd":g.data(),"gcdCofactors":[u.data() for u in cof],
 "gcdDivisionQuotients":[u.data() for u in divisibilities],
 "targetQuotient":tq.data(),"targetRemainder":tr.data(),
 "ordinaryTargetCofactors":[u.data() for u in target_cof],
 "allLiteralOrdinaryIdentitiesVerified":True}
payload=json.dumps(certificate,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
stage=("FINAL_ENTIRE_PZERO_QOPEN_AZERO_ORIGINAL_ORDINARY_UNIT"
       if member else "FINAL_COMPLETE_SEVEN_SOURCE_TARGET_NONMEMBER")
emit(stage,allSevenRowsProcessed=True,gcdDegree=g.deg(),
     allSevenDivisibilities=True,ordinaryGcdReturn=True,
     fixedTarget="(b*c*Jp*Zp)^14",targetMember=member,
     targetRemainderDegree=tr.deg(),ordinaryTargetReturn=member,
     polynomialDivisions=DIVISIONS,certificateBytes=len(payload),
     certificateSha256=hashlib.sha256(payload).hexdigest(),coefficientPayloadSaved=False,
     peakRSSKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     originalReturn="4183 full six low recovery; 4185 J unit; whole A CRT; F/D profiles; old support units; all seven originals")
