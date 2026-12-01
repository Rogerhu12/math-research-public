#!/usr/bin/env python3
"""One univariate marked-octic FIRST. Complete signed QQ[w] ordinary returns."""
import time
T0=time.monotonic()
import hashlib
import json
import math
import resource
import signal
import sys
from itertools import combinations
from flint import fmpq, fmpq_mpoly_ctx

def timeout(*args):
    raise TimeoutError("registered octic FIRST wall limit")
resource.setrlimit(resource.RLIMIT_AS,(6442450944,6442450944))
signal.signal(signal.SIGALRM,timeout)
signal.setitimer(signal.ITIMER_REAL,max(.001,900-(time.monotonic()-T0)))
if hasattr(sys,"set_int_max_str_digits"): sys.set_int_max_str_digits(0)
cfg=json.load(sys.stdin)
par=cfg["parameters"]; pins=cfg["proofPins"]
ORDER=["H8monic","M012","M013","M023","M123","NK","NQ"]
def chk(v,msg):
    if not v: raise ArithmeticError(msg)
def out(stage,**kw):
    print(json.dumps({"stage":stage,"elapsed":time.monotonic()-T0,**kw},
                     sort_keys=True,separators=(",",":")),flush=True)
chk(par["rawOrder"]==ORDER and par["power"]==8 and par["relativeColumns"]==48,
    "registered input mismatch")
out("START",parameters=par,proofPins=pins)
R=fmpq_mpoly_ctx.get(("w",),"lex")
w,=R.gens()
O=R.constant(0); E=R.constant(1)
def c(n,d=1): return R.constant(fmpq(n,d))
def deg(p): return int(p.total_degree()) if p else -1
def coeff(p,j):
    return p.to_dict().get((int(j),),fmpq(0))
def dot(a,b):
    chk(len(a)==len(b),"dot lengths")
    return sum((x*y for x,y in zip(a,b)),O)
def mat(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]
def tr(A): return [list(row) for row in zip(*A)]
def eye(n):
    return [[E if i==j else O for j in range(n)] for i in range(n)]
def xg(a,b):
    r,s=a,b; x,y=E,O; z,t=O,E
    while s:
        q,v=divmod(r,s)
        r,s=s,v; x,y=y,x-q*y; z,t=t,z-q*t
    chk(bool(r),"nonzero gcd")
    h=fmpq(1)/coeff(r,deg(r))
    r,x,z=r*h,x*h,z*h
    chk(r==x*a+z*b and coeff(r,deg(r))==1,"ordinary full xgcd")
    return r,x,z
def div_exact(a,b,name):
    q,r=divmod(a,b)
    chk(not r and q*b==a,name)
    return q
def det3(A):
    a,b,d=A
    return a[0]*(b[1]*d[2]-b[2]*d[1])-a[1]*(b[0]*d[2]-b[2]*d[0])+a[2]*(b[0]*d[1]-b[1]*d[0])
def det(A):
    # Bareiss over the free polynomial ring. Exact arithmetic divisions are
    # verified identities and make no parameter a unit on a physical fiber.
    n=len(A); B=[row[:] for row in A]; d=E; sign=1
    for k in range(n-1):
        i=next((j for j in range(k,n) if B[j][k]),None)
        if i is None:return O
        if i!=k: B[i],B[k]=B[k],B[i]; sign=-sign
        p=B[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                B[i][j]=div_exact(p*B[i][j]-B[i][k]*B[k][j],d,"Bareiss")
            B[i][k]=O
        d=p
    return sign*B[-1][-1]
def syl(f,g):
    a,b=len(f)-1,len(g)-1
    cols=[]
    for h,n in ((f,b),(g,a)):
        for j in range(n):cols.append([O]*j+h+[O]*(a+b-len(h)-j))
    return tr(cols)
POLS=[]; by_hash={}; ID={}
def pid(p):
    k=id(p)
    if k in ID:return ID[k]
    dig=hashlib.sha256(str(p).encode("ascii")).hexdigest()
    if dig in by_hash:
        j=by_hash[dig];chk(POLS[j]==p,"hash collision")
    else:
        j=len(POLS);POLS.append(p);by_hash[dig]=j
    if POLS[j] is p: ID[k]=j
    return j
ledger=[]; tape=hashlib.sha256()
def rec(name,*args):
    event=[name,*args];ledger.append(event)
    tape.update(json.dumps(event,separators=(",",":"),sort_keys=True).encode()+b"\n")
    return len(ledger)-1

K0=[[0,0,0,0,5,-1],[0,0,0,-32,5,-1],[0,0,54,-4,5,0],
    [0,-32,-4,-8,0,0],[5,5,5,0,0,0],[-1,-1,0,0,0,0]]
K0=[[c(n) for n in row] for row in K0]
J0=[
[c(1,128),c(-1,128),O,c(1,32),c(1,40),c(-7,8)],
[c(-1,128),c(1,128),O,c(-1,32),c(-1,40),c(-1,8)],
[O,O,O,O,c(1,5),E],[c(1,32),c(-1,32),O,O,O,O],
[c(1,40),c(-1,40),c(1,5),O,c(-54,25),c(-54,5)],
[c(-7,8),c(-1,8),E,O,c(-54,5),c(-54)]]
chk(mat(K0,J0)==eye(6),"fixed K inverse")
S=[[O]*6 for i in range(6)]
for i in range(6):
    for j in range(i+1): S[i][5-i+j]=math.comb(i,j)*(-1)**(i-j)*w**j
I=[[math.comb(5-i,j)*(-1)**j*w**(5-i-j) if j<=5-i else O for j in range(6)]
   for i in range(6)]
chk(mat(S,I)==eye(6),"Sym5 inverse")
K=mat(mat(tr(S),K0),S); J=mat(mat(I,J0),tr(I))
chk(mat(K,J)==eye(6),"current K inverse")
k=K[5]; h=K[4]; k3=k[3]; k2=k[2]
chk(k[4:]==[O,O] and h[4]==-2*k3 and h[5]==O,"actual degree heads")
P=[dot(row,[O]+h[:5]) for row in J]
Q=[dot(row,[O]+k[:5]) for row in J]
zP=[-20*w**2+5*w**3,76*w-15*w**2+5*w**3,-32-3*w-15*w**2,
    5+9*w,-E,O]
zQ=[5*w**3-w**4,-27*w**2+4*w**3-w**4,27*w+4*w**3,-5-4*w-4*w**2,1+w,O]
def convert(z):
    return [dot(row,z) for row in mat(I,J0)]
chk(convert(zP)==P and convert(zQ)==Q,"free seven-identity octic source tables")
H=P[0]*Q[1]-P[1]*Q[0]
H8=div_exact(H,w**2,"actual w^2 removal")
chk(deg(H8)==8 and coeff(H8,0)==-21 and coeff(H8,8)==fmpq(-21,2560),
    "true complete octic with actual endpoint and leading coefficient")
hm=H8*fmpq(-2560,21)
chk(coeff(hm,8)==1,"true monic carrier")
d,aa,bb=xg(Q[0],Q[1])
q0d=div_exact(Q[0],d,"Q0/d");q1d=div_exact(Q[1],d,"Q1/d")
fnum=aa*P[0]+bb*P[1]
R2=d*P[2]-fnum*Q[2]
chk(d*P[0]-fnum*Q[0]==bb*H and d*P[1]-fnum*Q[1]==-aa*H,
    "complete first two moment ordinary determinants")
vden=k3*d*R2
vnum=2*k2*d*R2-k3*fnum*R2-2*k3*d**2
rhoN=6*k2*d*R2-2*vnum-3*k3*fnum*R2
# Full positive H3/P5 relation after substitution, no physical denominator inverted.
chk((2*k2*d*R2-vnum-k3*fnum*R2)*R2==2*d*vden,"third query positive return")
chk(rhoN+2*vnum+3*k3*fnum*R2==6*k2*d*R2,"actual rho positive recovery")
rec("new-physical-octic-and-third-query",pins["octic"],[pid(x) for x in P],[pid(x) for x in Q],
    *[pid(x) for x in (H,H8,hm,d,aa,bb,q0d,q1d,fnum,R2,vden,vnum,rhoN)],
    cfg["ordinaryRecipes"]["octic"],cfg["ordinaryRecipes"]["slope"])
out("OCTIC_AND_THIRD_QUERY",degree=8,removedEndpointMultiplicity=2,
    rawH8=pid(H8),slopeNumerator=pid(vnum),slopeDenominator=pid(vden))

# Entire free QQ[w] rows, before reduction by H8.
u=[row[0] for row in J]; v=[row[1] for row in J]
bn=[vden*b+vnum*a for a,b in zip(u,v)]
N=[vden*b+rhoN*a for a,b in zip(u,v)]
fac=[(vden*math.comb(4,i)*(-w)**(4-i) if i<=4 else O)-
     vnum*math.comb(5,i)*(-w)**(5-i) for i in range(6)]
orig=[dot(row,fac) for row in J0]
chk([dot(row,bn) for row in S]==orig,"four actual L^4M direction numerators")
m=[det3([[orig[r+j] for j in js] for r in range(3)])
   for js in combinations(range(4),3)]
Delta=bn[0]*bn[2]-bn[1]**2; sn=bn[0]*bn[3]-bn[1]*bn[2]
pn=bn[1]*bn[3]-bn[2]**2
gd=2*k3*d
G=[fnum*k[i]-d*h[i] for i in range(5)]
chk(G[4]==gd,"monic true g denominator")
C=[gd*N[3-i]+sum((G[3-j]*N[2-i-j] for j in range(3-i)),O) for i in range(4)]
c0=Delta**2*C[0]-pn*Delta*C[2]-sn*pn*C[3]
c1=Delta**2*C[1]+sn*Delta*C[2]+(sn**2-pn*Delta)*C[3]
cden=Delta**2*gd*vden
nk=sum((G[i]*u[i+1] for i in range(5)),O)
nq=Delta*c0**2+sn*c0*c1+pn*c1**2
chk(nk==-(d*P[0]-fnum*Q[0]),"EK exactly agrees with priced shift row")
# The full C4/Qdir monic quotient is stored and verified coefficientwise.
cq=[Delta*C[2]+sn*C[3],Delta*C[3]]
rem=[c0,c1,O,O]
for i in range(2):
    for j,b0 in enumerate((pn,-sn,Delta)):rem[i+j]=rem[i+j]+cq[i]*b0
chk(rem==[Delta**2*x for x in C],"true C4 short division")
raw=[hm]+m+[nk,nq]
rec("all-seven-physical-labels",ORDER,[pid(x) for x in raw],
    [pid(x) for x in (vden**3,gd,Delta*cden**2)], [pid(x) for x in C],
    [pid(x) for x in cq], [pid(x) for x in (Delta,sn,pn,c0,c1)], cfg["ordinaryRecipes"])
out("ALL_SEVEN_RAW",rows=ORDER,degrees=[deg(x) for x in raw])

# Distinct named true supports are retained even when their polynomial values agree.
# Every partial product modulo hm comes with an actual ordinary quotient.
bw=w*(w-2)*(w+6)
hnk=det3([[N[i+j] for j in range(3)] for i in range(3)])
dis=det(syl(G,[i*G[i] for i in range(1,5)]))
allk=det(syl(G,k[:4]))
supports=[
 ("marked-w",w),("marked-bw",bw),("k3",k3),("paid-univariate-d",d),
 ("paid-third-query-R2",R2),("slope-denominator",vden),("g-denominator",gd),
 ("direction-Delta-numerator",Delta),("eta_k-Delta-actual",vden*Q[1]+vnum*Q[0]),
 ("rho_star-minus_nu-numerator",rhoN-vnum),("C1-actual-first-head",c1),
 ("direction-Q-discriminant",sn**2-4*pn*Delta),("C4-common-denominator",cden),
 ("actual-rest-Hankel",hnk),("four-position-differences-resultant",dis),
 ("all-four-k-values-resultant",allk)]
chk([k for k,x in supports]==par["supportOrder"],"complete support order")
sup=E; scale_tags=[]
for label,p in supports:
    q,r=divmod(sup*p,hm)
    chk(sup*p==hm*q+r and deg(r)<8,"support positive reduction")
    scale_tags.append(rec("real-support-factor",label,pid(p),pid(sup),pid(q),pid(r),
                          cfg["ordinaryRecipes"]["support"]))
    sup=r
out("ALL_ACTUAL_SUPPORT",count=len(supports),targetBaseDegree=deg(sup),
    supportFactorDegrees=[deg(p) for label,p in supports])

def verify_tag(p,tag,why):
    chk(len(tag)==7 and dot(raw,tag)==p,"seven-label identity: "+why)
    return rec(why,pid(p),[pid(x) for x in tag])
def zero_tag():return [O for i in range(7)]
def subtract(a,b,k):
    return [x-k*y for x,y in zip(a,b)]
columns=[]
for i in range(1,7):
    for j in range(8):
        e=w**j; q,r=divmod(e*raw[i],hm)
        chk(deg(r)<8,"octavic column")
        tag=zero_tag(); tag[0]=-q; tag[i]=e
        node=verify_tag(r,tag,"ordinary-column")
        columns.append((r,tag,node))
chk(len(columns)==48,"six by eight columns")
out("ALL_48_COLUMNS",count=len(columns),carrierDimension=8)

# Each pivot retains seven actual QQ[w] coefficients, not an abstract span witness.
piv={}
def subspace(p):
    work=p; r=O; tag=zero_tag(); edges=[]
    while work:
        j=deg(work); z=coeff(work,j)
        if j in piv:
            h,v,node=piv[j]; work=work-z*h
            tag=[x+z*y for x,y in zip(tag,v)];edges.append([node,str(z)])
        else:
            term=w**j*z; r=r+term; work=work-term
    node=verify_tag(p-r,tag,"ordinary-span-projection")
    return r,tag,rec("pivot-edges",node,edges,pid(p),pid(r))
for p,tag,cnode in columns:
    r,used,node=subspace(p)
    if not r:continue
    j=deg(r); z=fmpq(1)/coeff(r,j)
    v=[(a-b)*z for a,b in zip(tag,used)]
    h=r*z; pnid=verify_tag(h,v,"ordinary-pivot")
    chk(j not in piv and coeff(h,j)==1,"fresh monic pivot")
    piv[j]=(h,v,rec("pivot-origin",pnid,cnode,node))
for p,_,node in columns:
    chk(not subspace(p)[0],"verify all 48 after final pivot")
# All powers up to w^7 were already used. Check w stability explicitly.
for j,(p,tag,node) in sorted(piv.items()):
    q,r=divmod(w*p,hm)
    rem,used,edge=subspace(r)
    chk(not rem,"complete ideal w closure")
    used[0]=used[0]+q
    verify_tag(w*p,used,"ordinary-w-edge")
dim=8-len(piv)
basis=[w**i for i in range(8) if i not in piv]
chk(len(basis)==dim,"actual quotient basis")
out("JOINT_MODULE_CLOSED",rank=len(piv),dimension=dim,columnCount=48)

# Every multiplication edge of the one actual supported quotient.
sedges=[]
for b in basis:
    p=sup*b
    q,r=divmod(p,hm); rem,tag,node=subspace(r)
    tag[0]=tag[0]+q
    sedges.append(verify_tag(p-rem,tag,"ordinary-actual-S-edge"))
out("ALL_ACTUAL_S_EDGES",count=len(sedges),dimension=dim)

# Here S is exactly the registered canonical monic remainder of the full supported product.
# A signed seven-polynomial identity for S^8 - residual is checked in the FREE ring.
full=sup**8
q,r=divmod(full,hm)
rem,tag,node=subspace(r)
tag[0]=tag[0]+q
last=verify_tag(full-rem,tag,"complete-seven-ordinary-terminal-in-QQ[w]")
rec("registered-original-return",last,scale_tags,sedges,pins,cfg["ordinaryRecipes"],
    "H8monic=-2560/21*(D0*Q1-D1*Q0)/w^2; paid w",
    "S(Ssharp)=1-e; S^8 membership gives one via finite geometric sum")
h=hashlib.sha256()
for p in POLS:
    z=str(p).encode("ascii"); h.update(len(z).to_bytes(8,"big"));h.update(z)
combine=hashlib.sha256((h.hexdigest()+tape.hexdigest()).encode()).hexdigest()
out("FINAL",target="actual canonical S^8",targetMember=not bool(rem),
    residualDimension=dim,residualDegree=deg(rem),finiteOrdinaryDAGComplete=True,
    allSevenOriginalLabelsBound=True,allActualDenominatorsBound=True,resourceTail=False,
    fullColumnCount=48,fullColumnScanCount=48,supportEdgeCount=len(sedges),
    certificateSHA256=combine,freeRingTerminalVerified=True,
    terminalCoefficientDegrees=[deg(p) for p in tag],polynomialCount=len(POLS),recordCount=len(ledger))
