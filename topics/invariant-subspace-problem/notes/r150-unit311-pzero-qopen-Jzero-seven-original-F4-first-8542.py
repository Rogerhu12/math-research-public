#!/usr/bin/env python3
"""One exact first invocation: all seven genuine p=0, q-open, J=0 residuals.
No pilot, imports, AST, or research execution precedes the registered run.
The only fixed membership target is F^4. All seven rows are formed first.
Raw coefficient data stay in RAM; only complete certificate SHA-256 is printed.
"""
import time
START = time.perf_counter()
import signal
import resource
signal.setitimer(signal.ITIMER_REAL, max(0.001, 120.0-(time.perf_counter()-START)))
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
from fractions import Fraction as Q
import hashlib
import json
import sys

INVOCATION = "ISP-8542-20261201-unit311-pzero-qopen-Jzero-seven-full-original-F4-first"
NAMES = ("PB", "PC", "NB", "NC", "E2", "EB", "EC")
INVERSES = {}
DIVISIONS = 0

def emit(stage, **kw):
    print(json.dumps(dict(stage=stage, invocation=INVOCATION,
        elapsedSeconds=time.perf_counter()-START, **kw),
        ensure_ascii=False, sort_keys=True, separators=(",", ":")), flush=True)

def rat(x):
    x = Q(x)
    return [x.numerator, x.denominator]

class BP:
    """Literal QQ[m,F] polynomial. No quotient reductions in these operations."""
    __slots__ = ("d",)
    def __init__(self, x=0):
        if isinstance(x, BP):
            self.d = dict(x.d)
        elif isinstance(x, dict):
            self.d = {ij:Q(v) for ij,v in x.items() if v}
        else:
            x = Q(x)
            self.d = {(0,0):x} if x else {}
    @staticmethod
    def co(x):
        return x if isinstance(x, BP) else BP(x)
    def __bool__(self):
        return bool(self.d)
    def __eq__(self, x):
        return self.d == BP.co(x).d
    def __add__(self, x):
        z = dict(self.d)
        for ij,v in BP.co(x).d.items():
            z[ij] = z.get(ij,Q(0)) + v
            if not z[ij]:
                del z[ij]
        return BP(z)
    __radd__ = __add__
    def __neg__(self):
        return BP({ij:-v for ij,v in self.d.items()})
    def __sub__(self, x):
        return self + (-BP.co(x))
    def __rsub__(self, x):
        return BP.co(x) + (-self)
    def __mul__(self, x):
        z = {}
        for (i,j),v in self.d.items():
            for (k,l),w in BP.co(x).d.items():
                ij = (i+k,j+l)
                z[ij] = z.get(ij,Q(0)) + v*w
        return BP(z)
    __rmul__ = __mul__
    def __truediv__(self, x):
        x = Q(x)
        if not x:
            raise ZeroDivisionError("rational BP denominator")
        return BP({ij:v/x for ij,v in self.d.items()})
    def __pow__(self, n):
        assert isinstance(n,int) and n >= 0
        z, b = BP(1), self
        while n:
            if n & 1:
                z = z*b
            n >>= 1
            if n:
                b = b*b
        return z
    def degF(self):
        return max((j for i,j in self.d), default=-1)
    def degM(self):
        return max((i for i,j in self.d), default=-1)
    def data(self):
        return [[i,j,*rat(v)] for (i,j),v in sorted(self.d.items())]
    def reduce_phi(self):
        """Return literal r,q with self=r+(4m^2+m+2)q and deg_m r<2."""
        r, q = dict(self.d), {}
        while True:
            candidates = [ij for ij in r if ij[0] >= 2]
            if not candidates:
                break
            i,j = max(candidates)
            v = r.pop((i,j))/4
            ij = (i-2,j)
            q[ij] = q.get(ij,Q(0)) + v
            for ij,c in [((i-1,j),v),((i-2,j),2*v)]:
                r[ij] = r.get(ij,Q(0))-c
                if not r[ij]:
                    del r[ij]
        return BP(r), BP(q)

class K:
    """QQ[m]/(4m^2+m+2), with every scalar inverse carrying a phi witness."""
    __slots__ = ("a","b")
    def __init__(self, a=0, b=0):
        self.a, self.b = Q(a), Q(b)
    @staticmethod
    def co(x):
        return x if isinstance(x,K) else K(x)
    def __bool__(self):
        return bool(self.a or self.b)
    def __eq__(self,x):
        x=K.co(x)
        return self.a==x.a and self.b==x.b
    def __add__(self,x):
        x=K.co(x)
        return K(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):
        return K(-self.a,-self.b)
    def __sub__(self,x):
        return self+(-K.co(x))
    def __rsub__(self,x):
        return K.co(x)+(-self)
    def __mul__(self,x):
        x=K.co(x)
        return K(self.a*x.a-self.b*x.b/2,
                 self.a*x.b+self.b*x.a-self.b*x.b/4)
    __rmul__=__mul__
    def inv(self):
        if not self:
            raise ZeroDivisionError("zero quadratic-field coefficient")
        norm=self.a*self.a-self.a*self.b/4+self.b*self.b/2
        assert norm
        z=K((self.a-self.b/4)/norm,-self.b/norm)
        # Literal 1-(a+bm)z = [b^2/(4 norm)] phi, before quotient.
        fee=self.b*self.b/(4*norm)
        assert 1-self.a*z.a == 2*fee
        assert -(self.a*z.b+self.b*z.a) == fee
        assert -self.b*z.b == 4*fee
        key=(self.a,self.b)
        if key not in INVERSES:
            INVERSES[key]=dict(value=self.data(),inverse=z.data(),phiFee=rat(fee))
        return z
    def __truediv__(self,x):
        return self*K.co(x).inv()
    def data(self):
        return [rat(self.a),rat(self.b)]

def trim(p):
    p=list(p)
    while p and not p[-1]:
        p.pop()
    return p

def padd(p,q):
    return trim([(p[i] if i<len(p) else K())+
                 (q[i] if i<len(q) else K()) for i in range(max(len(p),len(q)))])

def pneg(p):
    return [-v for v in p]

def psub(p,q):
    return padd(p,pneg(q))

def pmul(p,q):
    if not p or not q:
        return []
    r=[K() for _ in range(len(p)+len(q)-1)]
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            r[i+j]=r[i+j]+a*b
    return trim(r)

def pscale(p,a):
    return trim([v*a for v in p])

def pdiv(p,q):
    global DIVISIONS
    if not q:
        raise ZeroDivisionError("polynomial divisor")
    DIVISIONS += 1
    r=list(p)
    out=[K() for _ in range(max(0,len(p)-len(q)+1))]
    lead_inv=q[-1].inv()
    while r and len(r)>=len(q):
        j=len(r)-len(q)
        a=r[-1]*lead_inv
        out[j]=out[j]+a
        for i,b in enumerate(q):
            r[i+j]=r[i+j]-a*b
        r=trim(r)
    return trim(out),r

def egcd(p,q):
    r0,r1=list(p),list(q)
    s0,s1=[K(1)],[]
    t0,t1=[],[K(1)]
    while r1:
        a,r=pdiv(r0,r1)
        r0,r1=r1,r
        s0,s1=s1,psub(s0,pmul(a,s1))
        t0,t1=t1,psub(t0,pmul(a,t1))
    if not r0:
        return [],s0,t0
    inv=r0[-1].inv()
    return pscale(r0,inv),pscale(s0,inv),pscale(t0,inv)

def to_poly(r):
    assert r.degM()<2
    z=[K() for _ in range(r.degF()+1)]
    for (i,j),v in r.d.items():
        z[j]=z[j]+(K(v) if i==0 else K(0,v))
    return trim(z)

def lift(p):
    z={}
    for j,x in enumerate(p):
        if x.a: z[(0,j)]=x.a
        if x.b: z[(1,j)]=x.b
    return BP(z)

def pdata(p):
    return [a.data() for a in p]

def digest(x):
    raw=json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    return len(raw),hashlib.sha256(raw).hexdigest()

m=BP({(1,0):1})
F=BP({(0,1):1})
PHI=4*m*m+m+2
t=2*m*m
s=t-1
L=2*m-t-1
em=-2*m-Q(1,2)
es=(4*m-15)/31
assert 1-m*em-PHI/2 == 0
assert 1-s*es-(8-2*m)*PHI/31 == 0

# Every inverse in the actual profile uses only em and es and their phi fees.
a=L*em/2
b=m*t*es
c=-em*es/2
V=m*m
Y=1-F*em
B=F-(m+1)*Y
C=F-m*(2*m+1)*Y
ell=2*s*s*em*Y
q0=-L*em*es/2
alpha=c+q0
beta=((2*F-3*m)*alpha+c*(t-C+m))*em*em
w0=beta
r0=1+t*beta
n0=alpha+m*beta
D=-2*m*s*s*F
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

PB,NB,EB=simple_rows(BP(1),t,b,c,B,C,HB,HC,w0,r0)
PC,NC,EC=simple_rows(t,BP(1),c,b,C,B,HC,HB,r0,w0)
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

# Complete low input identities, with original P2/N2 rather than shortcuts.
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
low={"trace_weights":a+b+c-1,"base_mean":m-b-c*t,
     "q_definition":n0-b*w0-c*r0-q0,
     "P0":P0,"E0":E0,"N0":N0,"P1_coefficient":P1c,
     "E1_coefficient":E1c,"N1_coefficient":N1c,"P2":P2,"N2":N2}
low_fees={}
for name,z in low.items():
    r,q=z.reduce_phi()
    assert not r, ("low source identity",name)
    assert z==PHI*q
    low_fees[name]=q.data()

raw_rows=[PB,PC,NB,NC,E2,EB,EC]
assert len(raw_rows)==7
rows=[]
row_fees=[]
for name,z in zip(NAMES,raw_rows):
    assert z.degF()<=4,("unplanned F degree",name,z.degF())
    r,q=z.reduce_phi()
    assert z==r+PHI*q
    rows.append(to_poly(r))
    row_fees.append(q)
emit("ALL_SEVEN_ORIGINAL_ROWS_AND_COMPLETE_LOW_IDENTITIES_RETURNED",
     rows=7,lowIdentities=len(low),rawFDegrees=[z.degF() for z in raw_rows],
     reducedFDegrees=[len(z)-1 for z in rows],
     rawMMax=max(z.degM() for z in raw_rows))

g=[]
cof=[[] for _ in NAMES]
for j,p in enumerate(rows):
    gn,x,y=egcd(g,p)
    cof=[pmul(x,v) for v in cof]
    cof[j]=padd(cof[j],y)
    g=gn

acc=[]
for u,r in zip(cof,rows):
    acc=padd(acc,pmul(u,r))
assert acc==g
row_quotients=[]
if g:
    for r in rows:
        q,rem=pdiv(r,g)
        assert not rem
        row_quotients.append(q)
else:
    assert not any(rows)
    row_quotients=[[] for _ in rows]

g_raw=lift(g)
for u,r in zip(cof,raw_rows):
    g_raw=g_raw-lift(u)*r
g_rem,g_phi=g_raw.reduce_phi()
assert not g_rem
assert g_raw==PHI*g_phi

target=[K(),K(),K(),K(),K(1)]
if g:
    target_q,target_rem=pdiv(target,g)
else:
    target_q,target_rem=[],target
member=not target_rem
target_cof=[]
target_phi=BP()
if member:
    target_cof=[pmul(target_q,u) for u in cof]
    err=lift(target)
    for u,r in zip(target_cof,raw_rows):
        err=err-lift(u)*r
    rem,target_phi=err.reduce_phi()
    assert not rem
    assert err==PHI*target_phi

certificate={
 "invocation":INVOCATION,"phi":[2,1,4],"fixedTarget":"F^4",
 "rows":list(NAMES),"rawRows":[z.data() for z in raw_rows],
 "reducedRows":[pdata(z) for z in rows],
 "rowPhiQuotients":[z.data() for z in row_fees],
 "lowPhiQuotients":low_fees,
 "gcd":pdata(g),"gcdCofactors":[pdata(z) for z in cof],
 "gcdPhiCofactor":g_phi.data(),"rowGcdQuotients":[pdata(z) for z in row_quotients],
 "targetQuotient":pdata(target_q),"targetRemainder":pdata(target_rem),
 "targetCofactors":[pdata(z) for z in target_cof],
 "targetPhiCofactor":target_phi.data(),
 "inversePhiWitnesses":list(INVERSES.values()),
 "allLiteralOrdinaryIdentitiesVerified":True}
nbytes,sha=digest(certificate)
valuation=next((i for i,v in enumerate(g) if v),None)
stage=("FINAL_ENTIRE_PZERO_QOPEN_JZERO_ORIGINAL_ORDINARY_UNIT"
       if member else "FINAL_COMPLETE_SEVEN_ROW_GCD_TARGET_NONMEMBER")
emit(stage,allSevenRowsProcessed=True,exactField="QQ[m]/(4m^2+m+2)",
     gcdDegree=len(g)-1,gcdFValuation=valuation,fixedTarget="F^4",
     targetMember=member,targetRemainderDegree=len(target_rem)-1,
     ordinaryGcdReturn=True,ordinaryTargetReturn=member,
     allSevenGcdDivisibilities=True,coefficientInverseWitnesses=len(INVERSES),
     polynomialDivisions=DIVISIONS,certificateBytes=nbytes,
     certificateSha256=sha,coefficientPayloadSaved=False,
     peakRSSKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     originalReturn="4183 six low sources; new J-head full profile; old F unit; seven originals and phi")
