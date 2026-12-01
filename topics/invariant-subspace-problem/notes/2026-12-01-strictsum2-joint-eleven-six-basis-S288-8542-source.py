#!/usr/bin/env python3
"""Registered joint rank-six FIRST. Immutable raw parents, one run, no probes."""
import time
START = time.monotonic()
import hashlib
import json
import math
import resource
import signal
import sys
from collections import deque
from itertools import combinations
from flint import fmpq, fmpq_mpoly_ctx

def timeout(*unused):
    raise TimeoutError("one 900-second wall budget")

resource.setrlimit(resource.RLIMIT_AS, (6442450944, 6442450944))
signal.signal(signal.SIGALRM, timeout)
signal.setitimer(signal.ITIMER_REAL, max(.001, 900 - (time.monotonic()-START)))
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
spec = json.load(sys.stdin)
P = spec["parameters"]
pins = spec["proofPins"]
ORDER = ["M012","M013","M023","M123","NK","NQ","P4","mean0","mean1","mean2","mean3"]
if P["rawOrder"] != ORDER or P["power"] != 288 or P["seconds"] != 900:
    raise ValueError("incompatible registered inputs")

def out(stage, **data):
    print(json.dumps({"stage":stage,"elapsed":time.monotonic()-START,**data},
                     sort_keys=True,separators=(",",":")),flush=True)

out("START", parameters=P, proofPins=pins)
R=fmpq_mpoly_ctx.get(("T","Z","Y","nu","w"),"lex")
T,Z,Y,V,W=R.gens()
zero,one=R.constant(0),R.constant(1)
def con(x):
    return R.constant(x)
def must(b,s):
    if not b:
        raise ArithmeticError(s)

# Retain every signed ordinary operation and all actual QQ polynomial leaves in RAM.
# Polynomial identity hashes have a deterministic encoding independent of object id.
polys=[]
byid={}
index={}
def idx(p):
    i=id(p)
    if i in byid:
        return byid[i]
    b=str(p).encode("ascii")
    d=hashlib.sha256(b).hexdigest()
    if d in index:
        j=index[d]
        must(polys[j]==p,"polynomial digest collision")
    else:
        j=len(polys); polys.append(p); index[d]=j
    if polys[j] is p:
        byid[i]=j
    return j

records=[]
digest=hashlib.sha256()
def rec(kind,*args):
    obj=[kind,*args]
    records.append(obj)
    digest.update(json.dumps(obj,separators=(",",":"),sort_keys=True).encode()+b"\n")
    return len(records)-1

def bind(label,p):
    return rec("source",label,idx(p))

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),zero)
def trans(A):
    return list(zip(*A))
def mm(A,B):
    return [[dot(r,c) for c in trans(B)] for r in A]
def det(A):
    if not A:
        return one
    if len(A)==1:
        return A[0][0]
    return sum(((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
                for j in range(len(A)) if A[0][j]),zero)
def coeff(p,var,k):
    data={}
    for m,c in p.to_dict().items():
        b=[int(v) for v in m]
        if b[var]==k:
            b[var]=0
            data[tuple(b)]=c
    return R.from_dict(data)
def deg(p,var):
    return int(p.degrees()[var]) if p else -1

def xg(a,b):
    h,k=a,b
    s,t=one,zero
    u,v=zero,one
    while k:
        q,r=divmod(h,k)
        h,k=k,r; s,t=t,s-q*t; u,v=v,u-q*v
    if not h:
        return zero,zero,zero
    sc=one_lc(h)
    ans=h*sc,s*sc,u*sc
    must(ans[1]*a+ans[2]*b==ans[0],"univariate Bezout")
    return ans

def one_lc(h):
    mon=max(h.to_dict())
    return fmpq(1)/h.to_dict()[mon]

K0=[[0,0,0,0,5,-1],[0,0,0,-32,5,-1],[0,0,54,-4,5,0],
    [0,-32,-4,-8,0,0],[5,5,5,0,0,0],[-1,-1,0,0,0,0]]
K0=[[con(i) for i in r] for r in K0]
# Fixed inverse by rational cofactors; no parameter head inverse.
def fixed_inverse(A):
    ds=det(A); must(deg(ds,4)==0 and bool(ds),"fixed metric invertible")
    inv=one_lc(ds)
    return [[(-1)**(r+c)*inv*det([row[:r]+row[r+1:]
            for j,row in enumerate(A) if j!=c]) for c in range(6)] for r in range(6)]
J0=fixed_inverse(K0)
S=[[zero for _ in range(6)] for _ in range(6)]
for r in range(6):
    for j in range(r+1):
        S[r][5-r+j]=math.comb(r,j)*(-1)**(r-j)*W**j
I=[[math.comb(5-r,j)*(-1)**j*W**(5-r-j) if j<=5-r else zero
    for j in range(6)] for r in range(6)]
K=mm(mm(trans(S),K0),S)
J=mm(mm(I,J0),trans(I))
must(mm(K,J)==[[one if i==j else zero for j in range(6)] for i in range(6)],"metric inverse")
f=[(math.comb(4,j)*(-W)**(4-j) if j<=4 else zero) -
   V*math.comb(5,j)*(-W)**(5-j) for j in range(6)]
co=[dot(row,f) for row in J0]
minors=[det([[co[i+j] for j in select] for i in range(3)])
        for select in combinations(range(4),3)]
# Use a 4246 preparation, never an AH-only Groebner calculation.
colbase=[V**j*minors[i] for i in (0,2) for j in range(3)]
A=[[coeff(p,3,k) for p in colbase] for k in range(6)]
res=det(A)
must(bool(res),"nonzero 4246 resultant")
rc=[(-1)**j*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(6)]
must(dot(rc,colbase)==res,"full cofactor ordinary identity")
ns=one_lc(res)
qw=res*ns
rw=[ns*(rc[0]+V*rc[1]+V**2*rc[2]),zero,
    ns*(rc[3]+V*rc[4]+V**2*rc[5]),zero]
must(dot(rw,minors)==qw and 1<=deg(qw,4)<=81,"first preparation parent")
leads=[coeff(m,3,3) for m in minors]
g=qw; cs=[one]
for h in leads:
    g,a,b=xg(g,h)
    cs=[a*c for c in cs]+[b]
must(g==one and cs[0]*qw+dot(cs[1:],leads)==one,"all four heads modulo resultant")
qv=dot(cs[1:],minors)+cs[0]*qw*V**3
must(coeff(qv,3,3)==one and deg(qv,3)==3,"monic second preparation")
rv=[c+cs[0]*V**3*r for c,r in zip(cs[1:],rw)]
must(qv==dot(rv,minors),"second preparation ordinary parents")
rec("preparation",idx(qw),[idx(p) for p in rw],idx(qv),[idx(p) for p in rv],
    [idx(p) for p in minors],pins["framesAndPreparation"])
out("PREPARATION",wDegree=deg(qw,4),baseDimension=3*deg(qw,4),oldGB=False)

# Every normal form is an exact triangular ordinary division in the free polynomial ring.
# Relations are stored in descending variable order. Never divide by a coefficient head.
base=[qv,qw]
def nf(p,mods,why):
    orig=p
    quot=[]
    for m in mods:
        q,p=divmod(p,m); quot.append(q)
    must(orig==p+dot(quot,mods),"ordinary normal form: "+why)
    tag=rec("nf",why,sys._getframe(1).f_lineno,idx(orig),idx(p),[idx(m) for m in mods],[idx(q) for q in quot])
    return p,tag
def red(p,mods):
    return nf(p,mods,"arithmetic")[0]
def ev(a,x,mods):
    ret=zero
    for c in reversed(a):
        ret=red(ret*x+c,mods)
    return ret
def power(x,n,mods):
    y=one
    while n:
        if n&1: y=red(y*x,mods)
        n//=2
        if n: x=red(x*x,mods)
    return y
def mul(mods,*terms):
    v=one
    for t in terms:
        v=red(v*t,mods)
    return v
def bm(*p): return mul(base,*p)
def br(p): return red(p,base)
def bp(p,k): return power(p,k,base)
def replace_var(p,axis,x,mods):
    return ev([coeff(p,axis,i) for i in range(deg(p,axis)+1)],x,mods)

u=[br(r[0]) for r in J]; v=[br(r[1]) for r in J]
b=[br(vv+V*uu) for vv,uu in zip(v,u)]
K=[[br(y) for y in row] for row in K]
k,h,h3=K[5],K[4],K[3]
de=br(b[0]*b[2]-b[1]**2)
sn=br(b[0]*b[3]-b[1]*b[2]); pn=br(b[1]*b[3]-b[2]**2)
d2=bp(de,2); sp=br(sn*pn); ss=br(sn**2-pn*de)
k0=br(d2*k[0]-pn*de*k[2]-sp*k[3])
k1=br(d2*k[1]+sn*de*k[2]+ss*k[3])
h0=br(d2*de*h[0]-pn*d2*h[2]-sp*de*h[3]-pn*ss*h[4])
h1=br(d2*de*h[1]+sn*d2*h[2]+ss*de*h[3]+(sn**3-2*sn*pn*de)*h[4])
kn=br(b[2]*k1+b[1]*k0); hn=br(b[2]*h1+b[1]*h0)
d=br(de*kn); L=br(2*k[3]*d)
G=[br(hn*k[i]-d*h[i]) for i in range(5)]
must(G[4]==L,"quartic leading numerator")
aw=br(12-6*W-2*W**2); bw=br(W*(W-2)*(W+6))
aa=br(bw*d); rr=br((6*aw-2*V*bw)*d-3*bw*hn)
n=[br(aa*vv+rr*uu) for vv,uu in zip(v,u)]
U=[br(L*n[3-i]+sum((G[3-j]*n[2-i-j] for j in range(3-i)),zero))
   for i in range(4)]
c0=br(d2*U[0]-pn*de*U[2]-sp*U[3]); c1=br(d2*U[1]+sn*de*U[2]+ss*U[3])
xiN=-c0
nk=br(sum((G[j]*u[j+1] for j in range(5)),zero))
nq=br(de*c0**2+sn*c0*c1+pn*c1**2)
# g=(sum G_j X^j)/L. Dg=L*c1^3 clears all cubic coefficients.
dg=br(L*bp(c1,3))
gn=[br(sum((G[j]*bp(xiN,j-1-i)*bp(c1,3-(j-1-i)) for j in range(i+1,5)),zero))
    for i in range(3)]
qY=Y**3+sum((br(gn[i]*bp(dg,2-i))*Y**i for i in range(3)),zero)
cubic=[qY]+base
def cb(p): return red(p,cubic)
tildek=[br(k[i]*bp(dg,5-i)) for i in range(6)]
tildeh=[br(h3[i]*bp(dg,5-i)) for i in range(6)]
kp=ev(tildek,Y,cubic); hp=ev(tildeh,Y,cubic)
mcols=[cb(kp*Y**j) for j in range(3)]
mk=[[coeff(z,2,i) for z in mcols] for i in range(3)]
dk=br(det(mk))
# adj(M_k)*h via Cramer's numerator, no norm inversion.
jth=[]
for j in range(3):
    mt=[[coeff(hp,2,i) if a==j else mk[i][a] for a in range(3)] for i in range(3)]
    jth.append(br(det(mt)))
jn=sum((jth[i]*Y**i for i in range(3)),zero)
must(cb(kp*jn-dk*hp)==zero,"positive adjugate theta")
def homogeneous(a,p,q):
    return br(sum((a[j]*bp(p,j)*bp(q,len(a)-1-j) for j in range(len(a))),zero))
ki=homogeneous(k,xiN,c1); hi=homogeneous(h3,xiN,c1)
di=bm(c1,aa,ki)
dt=bm(dg,dg,dk,di)
ht=cb(bm(dg,dg,di)*jn)
q2y=coeff(qY,2,2); q1y=coeff(qY,2,1)
qT=T**2+(Y+q2y)*T+cb(Y**2+q2y*Y+q1y)
pair=[qT,qY]+base
tprime=cb(-Y-q2y)-T
hc=replace_var(ht,2,T,pair)
hd=replace_var(ht,2,tprime,pair)
ac=red(hc-ht,pair); ad=red(hd-ht,pair)
sflat=red(ac+ad,pair); pflat=red(ac*ad,pair)
must(deg(sflat,0)<=0 and deg(pflat,0)<=0,"unordered theta coefficients")
qZ=Z**2+fmpq(2,3)*sflat*Z+fmpq(1,2)*pflat
core=[qZ,qY]+base
full=[qT]+core
rec("modelParents",idx(qY),idx(qZ),idx(qT),idx(dg),idx(dt),idx(dk),idx(di),
    pins["joint"],pins["actualP4"],pins["moments"])
out("BOTH_MONIC_MODELS",modelTags=["qY","qZ"],intermediate="qT",basis=6)

# Formal positive fractions. Their denominator factors may be zero in the
# preparatory algebra. No cancellation by such a factor is performed.
from functools import lru_cache
def ff(p): return red(p,full)
@lru_cache(maxsize=4096)
def factpow(i,n): return power(polys[i],n,full)
def scaled(num,factors):
    v=num
    for i,n in sorted(factors.items()):
        if n: v=ff(v*factpow(i,n))
    return v
def plusmap(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,0)+v
    return c
class Fr:
    def __init__(self,n,d=None):
        self.n=n; self.d={} if d is None else d
    def __add__(self,o):
        o=fr(o)
        keys=set(self.d)|set(o.d)
        h={k:max(self.d.get(k,0),o.d.get(k,0)) for k in keys}
        n1=scaled(self.n,{k:h[k]-self.d.get(k,0) for k in keys})
        n2=scaled(o.n,{k:h[k]-o.d.get(k,0) for k in keys})
        v=Fr(ff(n1+n2),h)
        rec("fraction-add",fid(self),fid(o),fid(v))
        return v
    __radd__=__add__
    def __neg__(self): return Fr(-self.n,self.d)
    def __sub__(self,o): return self+(-fr(o))
    def __rsub__(self,o): return fr(o)+(-self)
    def __mul__(self,o):
        o=fr(o); v=Fr(ff(self.n*o.n),plusmap(self.d,o.d))
        rec("fraction-multiply",fid(self),fid(o),fid(v))
        return v
    __rmul__=__mul__
    def __pow__(self,n):
        must(type(n)==int and n>=0,"nonnegative formal power")
        return Fr(power(self.n,n,full),{k:n*v for k,v in self.d.items() if n*v})
def fid(f): return [idx(f.n),sorted(f.d.items())]
def fr(x):
    if isinstance(x,Fr): return x
    if isinstance(x,(int,fmpq)): return Fr(con(x))
    return Fr(x)
support=[]
def divp(p,q,name,parent):
    p,q=fr(p),fr(q)
    i=idx(q.n)
    support.append((name,parent,q.n))
    rec("positiveDivision",name,parent,idx(p.n),sorted(p.d.items()),i,sorted(q.d.items()))
    return Fr(scaled(p.n,q.d),plusmap(p.d,{i:1}))
def swap(p):
    return replace_var(p,0,tprime,full)
def descend(f,name):
    P0=f.n; Q0=scaled(one,f.d)
    P1,Q1=swap(P0),swap(Q0)
    must(ff(P0*Q1-P1*Q0)==zero,"invariance cross product "+name)
    n0=ff(fmpq(1,2)*(P0*Q1+P1*Q0)); hh=ff(Q0*Q1)
    must(deg(n0,0)<=0 and deg(hh,0)<=0,"true C2 descent "+name)
    rec("descent",name,idx(P0),idx(Q0),idx(P1),idx(Q1),idx(n0),idx(hh))
    return n0
def evalfr(coeffs,x):
    v0=fr(0)
    for c in reversed(coeffs): v0=v0*x+fr(c)
    return v0

# Coordinates, currents and supports are the two published recovery chains.
X=divp(Z,dt,"Dtheta","joint-11-14")
sig=divp(sflat,dt,"Dtheta/Sigma","joint-11-14")
pi=divp(pflat,fr(dt)**2,"Dtheta^2/Pi","joint-11-14")
ax=divp(ac,dt,"Dtheta/A","joint-11-14")
bx=divp(ad,dt,"Dtheta/B","joint-11-14")
delta=divp(hi,ki,"k(xi*) scaled","4279-7-37")-divp(ht,dt,"Dtheta/Theta_b","joint-11-14")
coords=[divp(xiN,c1,"C1","4279-35-39"),
        divp(Y,dg,"Dg/b","joint-10"),divp(T,dg,"Dg/c","joint-10"),
        divp(tprime,dg,"Dg/d","joint-10")]
tau1=divp(-4*sig,3*pi,"3Pi","4287-7-12")
t=-2+tau1*X
a2=t*X
Uval=[fr(2),t,divp(a2,X+ax,"X+A","4287-5-7"),
      divp(a2,X+bx,"X+B","4287-5-7")]
t2=t**2
def weight(z,j):
    num=z**3-3*z**2+(2-3*t2)*z+t2*(2*t+5)
    der=4*z**3-12*z**2+2*(4-3*t2)*z+2*t2*(t+4)
    return divp(num,der,"gUprime/"+str(j),"joint-1-5")
weights=[weight(z,j) for j,z in enumerate(Uval)]
kval=[evalfr(k,x) for x in coords]
gam=[divp(z,kk,"k[position]/"+str(j),"joint-16-17") for j,(z,kk) in enumerate(zip(Uval,kval))]
# Position quartic g'=G'/L and C4=U/(L*aa).
gu=[j*G[j] for j in range(1,5)]
omega=divp(kval[1]*evalfr(U,coords[1]),fr(aa)*evalfr(gu,coords[1]),
           "omega_b position derivative and moment scale","4279-20-21-27-31")
tt=2*sig**2-9*pi
j0=2*delta-sig*fmpq(2,3)
j1=divp(-4*tt,9*pi,"9Pi/J","4287-13-24")
f0=64-5*omega*j0**2
f1=-96*tau1-omega*(10*j0*j1-2*tau1*j0**2)
f2=52*tau1**2-omega*(5*j1**2-4*tau1*j0*j1)
f3=-12*tau1**3+2*omega*tau1*j1**2
f4=tau1**4
q1=sig*fmpq(2,3); q0=pi*fmpq(1,2)
eta0=f0-q0*f2+q0*q1*f3+(q0**2-q0*q1**2)*f4
eta1=f1-q1*f2+(q1**2-q0)*f3+(2*q0*q1-q1**3)*f4
# Record actual monic quotient on the unscaled theta coordinate, along with
# every Fr denominator. It is a polynomial identity before imposing q(X).
qdiv=[f2-q1*f3+(q1**2-q0)*f4,f3-q1*f4,f4]
checkcoef=[q0*qdiv[0]+eta0, q1*qdiv[0]+q0*qdiv[1]+eta1,
           qdiv[0]+q1*qdiv[1]+q0*qdiv[2],qdiv[1]+q1*qdiv[2],qdiv[2]]
for a,b0 in zip(checkcoef,[f0,f1,f2,f3,f4]):
    must((a-b0).n==zero,"ordinary P4 theta monic quotient")
rec("P4-ordinary-parents",pins["actualP4"],[fid(z) for z in qdiv],fid(eta0),fid(eta1),
    "4287(20)-(30); actual Gamma, six moments, and both query errors")
p4=descend(eta0+eta1*X,"P4")
out("ACTUAL_P4_SOURCE_FORMED",parent=pins["actualP4"],thetaDivision=True)
# Raw six edges use one symmetric metric. Diagonal G^K=Gamma^2 K(v,v);
# independent self stays in 4274 and in the signed (23)-(24) returns.
vpos=[[x**i for i in range(6)] for x in coords]
def bil(a,b0):
    return sum((a[j]*evalfr(K[j],b0) for j in range(6)),fr(0))
gram=[[fr(0)]*4 for j in range(4)]
for i in range(4):
    for j in range(i,4):
        gij=gam[i]*gam[j]*bil(vpos[i],coords[j])
        gram[i][j]=gij; gram[j][i]=gij
D=[[gram[i][j]*weights[j] for j in range(4)] for i in range(4)]
ds=[sum(r,fr(0)) for r in D]
F=sum((a*b0 for a,b0 in zip(weights,ds)),fr(0))*fmpq(1,2)
dd=[sum((D[i][j]*ds[j] for j in range(4)),fr(0)) for i in range(4)]
d2diag=[sum((D[i][j]*D[j][i] for j in range(4)),fr(0)) for i in range(4)]
means=[]
for r in range(4):
    z=[u0**r for u0 in Uval]
    moment=sum((z[i]*d2diag[i]+weights[i]*z[i]*
                (-2*dd[i]-2*ds[i]**2+4*F*ds[i]) for i in range(4)),fr(0))
    means.append(descend(moment,"mean"+str(r)))
    out("ACTUAL_MEAN_SOURCE_FORMED",power=r,numberFormed=len(means))
rec("mean-return",pins["joint"],pins["fourK"],"(7),(9),(23),(24)",
    [fid(i) for i in Uval],[fid(i) for i in weights],[fid(i) for i in gam],
    [[fid(i) for i in r] for r in gram],[idx(p) for p in means])

# All supports are physical units. Symmetrize individual ordered factors, both
# paid after exchanging c,d. Missing or nilpotent supports are never inverted.
def det_base(A):
    # Subset dynamic programming avoids coefficient-head divisions.
    cache={0:one}
    for mask in range(1,1<<len(A)):
        row=mask.bit_count()-1
        js=[j for j in range(len(A)) if mask&(1<<j)]
        cache[mask]=br(sum(((-1)**(row+i)*A[row][j]*cache[mask^(1<<j)]
                           for i,j in enumerate(js)),zero))
    return cache[(1<<len(A))-1]
def syl(f,g):
    m=len(f)-1; n0=len(g)-1
    cols=[]
    for a0,shifts in ((f,n0),(g,m)):
        for j in range(shifts): cols.append([zero]*j+a0+[zero]*(m+n0-j-len(a0)))
    return [list(r) for r in zip(*cols)]
hnk=det_base([[n[r+c] for c in range(3)] for r in range(3)])
gd=det_base(syl(G,[j*G[j] for j in range(1,5)]))
gk=det_base(syl(G,k[:4]))
for j in range(4):
    for q in range(j):
        support.append(("actual X difference/"+str(q)+"/"+str(j),"4279(21)",(coords[j]-coords[q]).n))
        support.append(("actual U difference/"+str(q)+"/"+str(j),"4285(4)",(Uval[j]-Uval[q]).n))
    support.append(("actual weight/"+str(j),"4287 section 2",weights[j].n))
for lab,z0 in (("X",X),("a2",a2),("t",t),("t-2",t-2),("t+1",t+1),
               ("omega_b",omega),("A",ax),("B",bx),("A-B",ax-bx),("T-head",tt),
               ("j2",j0+j1*X)):
    support.append((lab,"4285/4287 ordinary units",z0.n))
oldbase=[("rest Hankel",hnk),("all position differences resultant",gd),
         ("all four k values resultant",gk),("w",br(W)),("bw",bw),("Delta",de),("eta_k numerator",kn),
         ("rho*-nu numerator",br(rr-V*aa)),("xi first head",c1),
         ("position quadratic discriminant",br(sn**2-4*pn*de)),
         ("Dg",dg),("Di",di),("det ktilde",dk),("Dtheta",dt)]
sup=one
seen=set()
for name,parent,p in ([(n,"4279,4291",z) for n,z in oldbase]+support):
    h=ff(p*swap(p))
    must(deg(h,0)<=0,"symmetric ordinary support")
    rec("support-ordinary",name,parent,idx(p),idx(h))
    a=idx(h)
    if a not in seen: sup=red(sup*h,core); seen.add(a)
raw=minors+[nk,nq,p4]+means
must(len(raw)==11,"all eleven sources")
parents=[bind(n,p) for n,p in zip(ORDER,raw)]
rec("raw-definition-DAG",{"Delta":idx(de),"SN":idx(sn),"PN":idx(pn),"K":idx(kn),
    "H":idx(hn),"L":idx(L),"AA":idx(aa),"G":[idx(t0) for t0 in G],
    "N":[idx(t0) for t0 in n],"C4num":[idx(t0) for t0 in U],"C0":idx(c0),
    "C1":idx(c1),"Dg":idx(dg),"Di":idx(di),"Dtheta":idx(dt),
    "scaledTheta":idx(ht),"qY":idx(qY),"qZ":idx(qZ),"qT":idx(qT),
    "trueP4":idx(p4),"means":[idx(p) for p in means]},spec["ordinaryRecipes"])
rec("physical-provenance",parents,pins,"NK=L*EK; NQ=Delta*(L*A*Delta^2)^2*EQ",
    "4291(12),(14),(19),(23)-(25), qT ordered trace, two primitive charts")
basis=[one,Y,Y**2,Z,Y*Z,Y**2*Z]
columns=[]; coltags=[]
for row,f in enumerate(raw):
    for lam,e in enumerate(basis):
        z,nid=nf(e*f,core,"column:"+str(row)+":"+str(lam))
        columns.append(z); coltags.append(rec("column",row,lam,idx(e),parents[row],nid))
out("ALL_ELEVEN_AND_66_FORMED",rows=ORDER,count=len(columns),supports=len(seen),
    auxiliaryPreparation=["Phi","R"],modelParents=["qY","qZ"],noEta1Inversion=True,
    rawSHA256=[hashlib.sha256(str(p).encode()).hexdigest() for p in raw])

# Exact QQ span and provenance of the 66-column module over Q[w,nu].
# Close the entire set together under w and nu. Every retained vector is a
# finite ordinary combination of the 11 source labels modulo the four monics.
piv={}
queue=deque()
ambient=18*deg(qw,4)
def leading(p):
    terms=p.to_dict(); m=max(terms)
    return tuple(int(k0) for k0 in m),terms[m]
def eliminate(p,reason):
    # Keep unreducible terms while reducing all lower pivot terms too.
    work=p; residual=zero; ops=[]
    while work:
        key,c=leading(work)
        if key in piv:
            v0,node=piv[key]
            work=work-c*v0
            ops.append([node,c])
        else:
            h=R.from_dict({key:c})
            residual=residual+h; work=work-h
    check=residual
    for node,cc in ops: check=check+cc*polys[records[node][1]]
    must(check==p,"exact pivot elimination")
    return residual,rec("eliminate",reason,idx(p),idx(residual),[[node,str(cc)] for node,cc in ops])
def adjoin(p,tg):
    r,el=eliminate(p,tg)
    if not r: return
    key,c=leading(r); u0=fmpq(1)/c; z=r*u0
    must(key not in piv and leading(z)[1]==1,"new monic QQ pivot")
    node=rec("pivot",idx(z),tg,el,str(u0))
    piv[key]=(z,node);queue.append((z,node))
for p,tg in zip(columns,coltags): adjoin(p,tg)
out("ALL_66_SCANNED",count=66,rank=len(piv),ambient=ambient)
interactions=0
while queue:
    v0,node=queue.popleft()
    for nm,g in (("w",W),("nu",V)):
        r,nd=nf(g*v0,core,"closure/"+nm)
        adjoin(r,rec("multiply-ideal",node,idx(g),nd)); interactions+=1
    if interactions%128==0:
        out("JOINT_CLOSURE",processedEdges=interactions,rank=len(piv))
must(interactions==2*len(piv),"all basis edges")
dim=ambient-len(piv)
must(0<=dim<=288,"joint full residual dimension")
out("JOINT_MODULE_CLOSED",rank=len(piv),dimension=dim,edges=interactions,ambient=ambient)

# Keep the entire S multiplication on a basis of the actual joint quotient.
# This proves the residual linear operator even when S is a zero divisor.
units=[]
for z in range(2):
    for y in range(3):
        for v0 in range(3):
            for w0 in range(deg(qw,4)):
                key=(0,z,y,v0,w0)
                if key not in piv: units.append((key,R.from_dict({key:fmpq(1)})))
must(len(units)==dim,"complete quotient basis")
edges=[]
for key,m in units:
    z,nd=nf(sup*m,core,"support edge")
    r,ed=eliminate(z,"support edge")
    edges.append(rec("actual-S-edge",list(key),idx(m),idx(sup),nd,ed,idx(r)))
out("ALL_ACTUAL_S_EDGES",count=len(edges),dimension=dim)

# Positive exponent works on the full local rings. No eta1 equality slice.
def product(a,b):
    p,i,e=a; q,j,f=b
    z,nid=nf(p*q,core,"joint-target-product")
    r,eid=eliminate(z,"joint-target-product")
    node=rec("power-congruence",i,j,e,f,idx(p),idx(q),nid,eid,idx(r))
    return r,node,e+f
def setup(p,e):
    z,nd=nf(p,core,"power leaf");r,ed=eliminate(z,"power leaf")
    return r,rec("power-leaf",idx(p),e,nd,ed,idx(r)),e
resid=setup(one,0); h=setup(sup,1); n0=288
while n0:
    if n0&1: resid=product(resid,h)
    n0//=2
    if n0:h=product(h,h)
r,terminal,e=resid
must(e==288,"registered positive terminal power")
rec("complete-return",e,terminal,idx(r),parents,coltags,edges,
    {"baseToFour":[[idx(t) for t in rw],[idx(t) for t in rv]],
     "twoModelParents":[idx(qY),idx(qZ)],"orderedAuxiliary":idx(qT),
     "physical":pins,"support":idx(sup),"rows":ORDER})
# Bind all polynomial bytes to their ordered ids and hash every signed proof record.
ph=hashlib.sha256()
for p in polys:
    bs=str(p).encode("ascii")
    ph.update(len(bs).to_bytes(8,"big"));ph.update(bs)
cover=hashlib.sha256((ph.hexdigest()+digest.hexdigest()).encode()).hexdigest()
out("FINAL",target="actual S^288",targetMember=not bool(r),residualDimension=dim,
    finiteOrdinaryDAGComplete=True,allElevenOriginalLabelsBound=True,
    allActualDenominatorsBound=True,resourceTail=False,fullColumnCount=66,
    fullColumnScanCount=66,closureEdges=interactions,supportEdgeCount=len(edges),
    certificateSHA256=cover,recordCount=len(records),polynomialCount=len(polys))
