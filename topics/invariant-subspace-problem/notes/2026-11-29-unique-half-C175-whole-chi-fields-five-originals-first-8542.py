#!/usr/bin/env python3
"""FIRST / unexecuted: every whole chi field of the newly returned C175.
The old generic search is not run. Its fixed first four A0 columns define
C175 as a necessary input DAG, with the recorded exact degree and hash.
All QQ factors and original multiplicities; each entire quartic theta
algebra; all 5 x 4 original columns before the two fixed targets.
Every closed field returns a literal old unit through the six raw sources
and its whole chi modulus. No theta root or theta norm is inverted.
120 s / 1 GiB from the first clock; outer driver at most 135 s.
Implementation repairs retain the first failure and increment math attempt.
"""
import hashlib,json,resource,signal,sys,time
START=time.perf_counter()
DEADLINE=START+120.0
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120.0)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT={'ordinaryDivisions':0,'traceReturns':0,'rawNodeDefinitions':0,
      'normAdjCoordinates':0,'originalBridgeReturns':0,
      'rationalGCDs':0,'univariateExactDivisions':0,
      'thetaNormalReturns':0,'formedColumns':0,'basisColumns':0,
      'membershipCoordinates':0,'finalOrdinaryReturns':0,'wholeFieldInverses':0,
      'fieldCoefficientReductions':0,'formedConstantFields':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 120-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)

ctx=fmpq_mpoly_ctx.get(('X','Y','theta','chi'),'lex')
X,Y,theta,chi=ctx.gens()
ZERO=ctx.constant(0)
ONE=ctx.constant(1)
def Q(a,b=1):return ctx.constant(fmpq(a,b))
def rawpoly(z):return z if hasattr(z,'to_dict') else ctx.constant(z)
def profile(z):
 z=rawpoly(z)
 seq=[(list(map(int,e)),str(a)) for e,a in sorted(z.to_dict().items())]
 bs=json.dumps(seq,separators=(',',':')).encode()
 return {'degrees':list(map(int,z.degrees())) if z else [-1]*4,
         'totalDegree':int(z.total_degree()) if z else -1,
         'terms':len(seq),'bytes':len(bs),
         'sha256':hashlib.sha256(bs).hexdigest()}
def ordinary_div(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['ordinaryDivisions']+=1
 return q,r
def exact(a,b):
 q,r=ordinary_div(a,b)
 assert not r
 return q
def axis_coefficient(p,axis,index):
 d={}
 for ex,a in p.to_dict().items():
  ex=tuple(map(int,ex))
  if ex[axis]==index:
   ee=list(ex);ee[axis]=0;ee=tuple(ee)
   d[ee]=d.get(ee,fmpq(0))+a
 return ctx.from_dict({e:a for e,a in d.items() if a})
def pure_base(p):
 return all(not int(e[0]) and not int(e[1]) for e in p.to_dict())

# Global corrected mean/weighted-trace chart.  No A_chi relation imposed yet.
dchi=1-4*chi
Hchi=1+theta*chi*(1-chi)
eps=theta*chi
L=theta*(1-chi)
n=1+L
z=theta*dchi
k=z*(1+eps)
c=theta**2*dchi*Hchi*Q(1,8)
q=(k+n*n-1)*Q(1,4)
r2=eps
r1=(L-n*eps)*Q(1,2)
r0=(-L*L+(k+L)*eps)*Q(1,4)
assert 8*c==n*k-z
assert z*z-(n+2)*z+3*k==ZERO
assert r0==(-L*L+(4*q-n*L)*eps)*Q(1,4)
fX=X**3-n*X**2+q*X-c
fY=Y**3-n*Y**2+q*Y-c

TRACE_QUOTIENTS=[]
def sig(p,axis):
 f=fX if axis==0 else fY
 quo,rem=ordinary_div(p,f)
 assert all(int(e[axis])<3 for e in rem.to_dict())
 out=axis_coefficient(rem,axis,0)
 TRACE_QUOTIENTS.append((axis,quo,rem-out))
 STAT['traceReturns']+=1
 return out

AY=4*c-2*q*Y+L*Y**2
BY=-2*q+2*(n+1)*Y-2*Y**2
CY=L-2*Y
h=AY*Q(1,2)
RY=r0+r1*Y+r2*Y**2
RX=r0+r1*X+r2*X**2
Fbar=c*Q(1,2)+r0*Q(1,4)
kernel=4*c-2*q*(X+Y)+L*(X**2+Y**2)+2*(n+1)*X*Y-2*X*Y*(X+Y)
assert kernel==(X-Y)**2*(2*X+2*Y-n-1)-2*fX-2*fY
assert r0+(-(L+k)*Q(1,4))*eps+L*L*Q(1,4)==ZERO

def Bop(x):
 return (AY*sig(x,1)+BY*sig(Y*x,1)+CY*sig(Y**2*x,1))*Q(1,2)
def P_original(x,zd):
 ax=sig(x,1)
 x2=sig(x*x,1)
 x3=sig(x*x*x,1)
 ans=(2*x3-3*ax*x2+ax**3-3*zd*(x2-ax*ax))*Q(1,8)
 STAT['rawNodeDefinitions']+=1
 return ans
def N_original(x,zd):
 ax=sig(x,1)
 ans=(2*sig(h*x*x,1)+sig(RY*x*x,1)-2*Fbar*sig(x*x,1)
      -2*ax*sig(h*x,1)-ax*sig(RY*x,1)+2*Fbar*ax*ax
      +sig(x*Bop(x),1))*Q(1,8)
 ans+=zd*(c*ax-sig(h*x,1))*Q(1,4)
 STAT['rawNodeDefinitions']+=1
 return ans

# These are the complete original P and N; ordinary f3 quotients are retained.
Praw=P_original(kernel,RX)
Nraw=N_original(kernel,RX)
QP,PP=ordinary_div(Praw,fX)
QN,NN=ordinary_div(Nraw,fX)
assert all(int(e[0])<3 and not int(e[1]) for e in PP.to_dict())
assert all(int(e[0])<3 and not int(e[1]) for e in NN.to_dict())
PD=P_original(RY,ZERO)
ND=N_original(RY,ZERO)
TN=(sig(Nraw,0)+ND)*Q(1,2)
assert pure_base(PD) and pure_base(ND) and pure_base(TN)


# Necessary parameter definitions only: no repeated closed-face computation.
Ach=1-2*chi+2*chi**2
pc=1+3*theta*chi**2*Ach
bc=-1+8*chi-10*chi**2+6*chi**3
nc=4+theta*bc
tc=64*chi+6*(3-12*chi+32*chi**2)*theta+6*chi*dchi**2*theta**2-chi*dchi**3*theta**3
F4=exact(chi*nc**3-tc*pc**2,theta)
AD=2*ND**3-TN*PD**2
Vold=c**3*theta**10*chi**2
Alead=9*chi**5*dchi**3*Ach**2
assert axis_coefficient(F4,2,4)==Alead
assert Vold*F4==Q(2**17)*AD

# Three already-defined peripheral coefficients, used here on the whole chart.
QA,AREM=ordinary_div(2*NN**3-TN*PP**2,fX)
AC=[axis_coefficient(AREM,0,jj) for jj in range(3)]
assert AREM==sum((AC[jj]*X**jj for jj in range(3)),ZERO)
assert all(pure_base(a) for a in AC)

# Actual multiplication norm in the SAME three physical roots; not a theta norm.
MC=[]
for jj in range(3):
 qq,rr=ordinary_div(NN*X**jj,fX)
 MC.append([axis_coefficient(rr,0,ii) for ii in range(3)])
MM=[[MC[jj][ii] for jj in range(3)] for ii in range(3)]
def det3(a):
 return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
Nnorm=det3(MM)
adj=[]
for jj in range(3):
 cc=[t for t in range(3) if t!=jj]
 v=MM[1][cc[0]]*MM[2][cc[1]]-MM[1][cc[1]]*MM[2][cc[0]]
 adj.append(v if jj%2==0 else -v)
for ii in range(3):
 assert sum((MM[ii][jj]*adj[jj] for jj in range(3)),ZERO)==(Nnorm if ii==0 else ZERO)
 STAT['normAdjCoordinates']+=1
Ipoly=sum((adj[jj]*X**jj for jj in range(3)),ZERO)
qnorm,rnorm=ordinary_div(Ipoly*NN-Nnorm,fX)
assert not rnorm
qeta,Etanum=ordinary_div(PP*Ipoly,fX)
assert Nnorm*PP-Etanum*NN==fX*(qeta*NN-PP*qnorm)
STAT['originalBridgeReturns']+=1

def swap_xy(p):
 dd={}
 for ex,a in p.to_dict().items():
  ex=list(map(int,ex));ex[0],ex[1]=ex[1],ex[0]
  dd[tuple(ex)]=a
 return ctx.from_dict(dd)
eta0=axis_coefficient(Etanum,0,0)
Dtotal=ND*Nnorm
WB=ND*swap_xy(Etanum)
WD=PD*Nnorm
B1num=ND*eta0+PD*Nnorm-2*Dtotal
BNnum=N_original(WB,WD)
assert 2*((sig(WB,1)+WD)*Q(1,2)-Dtotal)==B1num
assert pure_base(B1num) and pure_base(BNnum)
STAT['originalBridgeReturns']+=1
SEEDS=AC+[B1num,BNnum]
RAW=SEEDS+[AD]
LABELS=['peripheral_A0','peripheral_A1','peripheral_A2',
        'complete_zero_first_moment_numerator','complete_zero_N_numerator',
        'true_D_node']
assert all(pure_base(p) for p in RAW)
say('new-C175-whole-field-input-five-original-definitions',
    labels=LABELS,seedProfiles=[profile(p) for p in SEEDS],
    fullThreePhysicalRootNorm=profile(Nnorm),
    normAdjugateCoordinatesReturned=3,
    etaOrdinaryBridge=profile(qeta*NN-PP*qnorm),
    B1ActualDenominator=profile(2*Dtotal),
    BNActualDenominator=profile(Dtotal**2),
    trueDQuartic=profile(F4),trueDPositiveMultiplier=profile(Vold),
    correctRzero=True,noThetaNormInverse=True,
    allPhysicalRootEmbeddingsPreserved=True)

# Exact arithmetic of QQ(chi); no theta-dependent element is inverted.
UZ=fmpq_poly([0])
U1=fmpq_poly([1])
UX=fmpq_poly([0,1])
def up(x):
 return x if isinstance(x,fmpq_poly) else fmpq_poly([fmpq(x)])
def uex(a,b):
 tick()
 qq,rr=divmod(a,b)
 assert not rr and qq*b==a
 STAT['univariateExactDivisions']+=1
 return qq
def ugcd(a,b):
 tick();STAT['rationalGCDs']+=1
 return a.gcd(b)
def ulcm(a,b):
 return uex(a,ugcd(a,b))*b if a and b else UZ
def uprofile(p):
 p=up(p)
 seq=[str(p[jj]) for jj in range(int(p.degree())+1)] if p else []
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degree':int(p.degree()),'terms':sum(bool(p[jj]) for jj in range(int(p.degree())+1)),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def raw_u(p):
 out={}
 for jj in range(int(p.degree())+1):
  if p[jj]:out[(0,0,0,jj)]=p[jj]
 return ctx.from_dict(out)
def only_chi(p):
 aa={}
 for ex,a in p.to_dict().items():
  ex=tuple(map(int,ex))
  assert ex[0]==ex[1]==ex[2]==0
  aa[ex[3]]=a
 return fmpq_poly([aa.get(jj,fmpq(0)) for jj in range(max(aa,default=-1)+1)])
class Fr:
 __slots__=('n','d')
 def __init__(self,n=0,d=1):
  if isinstance(n,Fr):
   if d!=1:raise TypeError('unexpected Fr denominator')
   self.n,self.d=n.n,n.d;return
  n,d=up(n),up(d)
  if not d:raise ZeroDivisionError('zero pure-chi denominator')
  if not n:self.n,self.d=UZ,U1;return
  gg=ugcd(n,d)
  n,d=uex(n,gg),uex(d,gg)
  lc=d[int(d.degree())]
  self.n,self.d=n/lc,d/lc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return Fr(-self.n,self.d)
 def __add__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return Fr(self.n*o.d+o.n*self.d,self.d*o.d)
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,Fr) else -Fr(o))
 def __rsub__(self,o):return Fr(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return Fr(self.n*o.n,self.d*o.d)
 __rmul__=__mul__
 def inv(self):
  if not self.n:raise ZeroDivisionError('zero pure-chi field element')
  return Fr(self.d,self.n)
 def __truediv__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self*o.inv()
 def __rtruediv__(self,o):return Fr(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self.n==o.n and self.d==o.d
 def __pow__(self,nn):
  if nn<0:return self.inv()**(-nn)
  a,b=self,Fr(1)
  while nn:
   if nn&1:b=b*a
   a=a*a;nn//=2
  return b
FZ=Fr(0)
F1=Fr(1)
def trim(p):
 p=list(p)
 while p and not p[-1]:p.pop()
 return p
def pa(a,b):
 z=[Fr(0) for _ in range(max(len(a),len(b)))]
 for jj in range(len(a)):z[jj]=z[jj]+a[jj]
 for jj in range(len(b)):z[jj]=z[jj]+b[jj]
 return trim(z)
def pn(a):return [-x for x in a]
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
 if not a or not b:return []
 z=[Fr(0) for _ in range(len(a)+len(b)-1)]
 for ii,x in enumerate(a):
  for jj,y in enumerate(b):
   if x and y:z[ii+jj]=z[ii+jj]+x*y
 return trim(z)
def pc(a,s):return trim([x*s for x in a])
def pshift(a,jj):return [Fr(0)]*jj+list(a) if a else []
def peq(a,b):return trim(a)==trim(b)
def pd(a,b):
 tick()
 a,b=trim(a),trim(b)
 if not b:raise ZeroDivisionError('zero theta divisor')
 qout=[Fr(0) for _ in range(max(0,len(a)-len(b)+1))]
 rr=list(a)
 while len(rr)>=len(b):
  jj=len(rr)-len(b);v=rr[-1]/b[-1]
  qout[jj]=qout[jj]+v
  for ii in range(len(b)):rr[ii+jj]=rr[ii+jj]-v*b[ii]
  rr=trim(rr)
 assert peq(pa(pm(qout,b),rr),a)
 STAT['thetaNormalReturns']+=1
 return trim(qout),rr
def theta_poly(p):
 dd={}
 for ex,a in p.to_dict().items():
  ex=tuple(map(int,ex))
  assert not ex[0] and not ex[1]
  dd.setdefault(ex[2],{})[ex[3]]=a
 ans=[]
 for ii in range(max(dd,default=-1)+1):
  d=dd.get(ii,{})
  ans.append(Fr(fmpq_poly([d.get(jj,fmpq(0)) for jj in range(max(d,default=-1)+1)])))
 return trim(ans)
def cleared_raw(p,den):
 out=ZERO
 for jj,a in enumerate(p):
  if a:
   out+=raw_u(uex(a.n*den,a.d))*theta**jj
 return out

# Necessary definition of the already-returned C175. The old twenty-column
# search, old success target, and old expanded ordinary certificate are not
# repeated. The recorded first four A0 columns define its unique inverse.
a4=Fr(only_chi(Alead))
q4=pc(theta_poly(F4),a4.inv())
assert len(q4)==5 and q4[-1]==F1
A0P=theta_poly(AC[0])
fixed_columns=[]
for jj in range(4):
 _,rr=pd(pshift(A0P,jj),q4)
 fixed_columns.append(rr+[Fr(0)]*(4-len(rr)))
fixed_basis={}
for jj in range(4):
 vv=list(fixed_columns[jj]);tt=[Fr(0) for _ in range(4)];tt[jj]=Fr(1)
 for row in range(jj):
  zc=vv[row];bv,bt=fixed_basis[row]
  vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
  tt=[tt[rr]-zc*bt[rr] for rr in range(4)]
 assert vv[jj] and all(not vv[rr] for rr in range(jj))
 iv=vv[jj].inv()
 fixed_basis[jj]=([v*iv for v in vv],[v*iv for v in tt])
vv=[Fr(1),Fr(0),Fr(0),Fr(0)]
inverse_A0=[Fr(0) for _ in range(4)]
for row in range(4):
 zc=vv[row];bv,bt=fixed_basis[row]
 vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
 inverse_A0=[inverse_A0[jj]+zc*bt[jj] for jj in range(4)]
assert not any(vv)
inverse_A0=trim(inverse_A0)
qtag,rr=pd(ps([Fr(1)],pm(inverse_A0,A0P)),q4)
assert not rr
fixed_terminal=[pm(theta_poly(Vold),inverse_A0),pc(qtag,Fr(2**17)/a4)]
DEN=U1
for pp in fixed_terminal:
 for aa in pp:DEN=ulcm(DEN,aa.d)
# The common factor is defined coefficientwise, without regenerating the old
# expanded six-source certificate or evaluating an old generic membership.
COMMON=DEN
for pp in fixed_terminal:
 for aa in pp:
  COMMON=ugcd(COMMON,uex(aa.n*DEN,aa.d))
  if int(COMMON.degree())==0:break
 if int(COMMON.degree())==0:break
COVER=uex(DEN,COMMON)
for atom in [UX,1-4*UX,1-2*UX+2*UX**2]:
 while COVER:
  qq,rr=divmod(COVER,atom)
  if rr:break
  COVER=qq
assert COVER
COVER=COVER/COVER[int(COVER.degree())]
EXPECTED_COVER_SHA='709a406d232a052e68d6e856f98fa657264258aa0b1ad1c71e5bf95180f5743d'
assert int(COVER.degree())==175 and uprofile(COVER)['sha256']==EXPECTED_COVER_SHA
say('necessary-C175-parameter-DAG-defined',cover=uprofile(COVER),
    fixedKnownA0Columns=[0,1,2,3],oldGenericSearchRepeated=False,
    oldExpandedCertificateRegenerated=False,
    sourceSuccessRun=46302352744,sourceSuccessJob=141469891429)

# This is the new mathematical input: all rational factors, with no square
# free replacement of the original covering polynomial.
tick()
content,factors=COVER.factor()
product=fmpq_poly([content])
for ff,ee in factors:product=product*ff**int(ee)
assert product==COVER
FACTORS=[(ff/ff[int(ff.degree())],int(ee)) for ff,ee in factors]
FACTORS.sort(key=lambda fe:(int(fe[0].degree()),
                           tuple(str(fe[0][j]) for j in range(int(fe[0].degree())+1))))
monic_product=U1
for ff,ee in FACTORS:monic_product=monic_product*ff**ee
assert monic_product==COVER
say('all-C175-QQ-factors-with-original-multiplicities',
    factorTriplesDegreeMultiplicitySHA=[
      [int(ff.degree()),ee,uprofile(ff)['sha256']] for ff,ee in FACTORS],
    factorCount=len(FACTORS),totalDegreeWithMultiplicity=175,
    exactProductReturned=True,noRootOrEmbeddingSelected=True)

def ubezout(a,b):
 r0,r1=a,b;s0,s1=U1,UZ;t0,t1=UZ,U1
 while r1:
  tick()
  qq,r2=divmod(r0,r1)
  r0,r1=r1,r2;s0,s1=s1,s0-qq*s1;t0,t1=t1,t0-qq*t1
 if r0:
  lc=r0[int(r0.degree())]
  r0,s0,t0=r0/lc,s0/lc,t0/lc
 assert r0==s0*a+t0*b
 return r0,s0,t0

MOD=None
def field_reduce(a):
 tick()
 STAT['fieldCoefficientReductions']+=1
 return divmod(up(a),MOD)[1]
class K:
 __slots__=('n','d')
 def __init__(self,n=0,d=1):
  if isinstance(n,K):
   if d!=1:raise TypeError('unexpected whole-field denominator')
   self.n,self.d=n.n,U1;return
  if d!=1:raise TypeError('whole-field constants are lifted polynomials')
  self.n,self.d=field_reduce(n),U1
 def __bool__(self):return bool(self.n)
 def __neg__(self):return K(-self.n)
 def __add__(self,o):
  o=o if isinstance(o,K) else K(o)
  return K(self.n+o.n)
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,K) else -K(o))
 def __rsub__(self,o):return K(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,K) else K(o)
  return K(self.n*o.n)
 __rmul__=__mul__
 def inv(self):
  if not self.n:raise ZeroDivisionError('zero whole-chi-field element')
  if int(self.n.degree())==0:
   out=K(fmpq(1)/self.n[0])
   assert self.n*out.n==U1
  else:
   gg,ss,tt=ubezout(self.n,MOD)
   assert gg==U1
   out=K(ss)
   quotient=uex(ss-out.n,MOD)
   assert self.n*out.n+MOD*(tt+quotient*self.n)==U1
  STAT['wholeFieldInverses']+=1
  return out
 def __truediv__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self*o.inv()
 def __rtruediv__(self,o):return K(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self.n==o.n
 def __pow__(self,nn):
  if nn<0:return self.inv()**(-nn)
  a,b=self,K(1)
  while nn:
   if nn&1:b=b*a
   nn//=2
   if nn:a=a*a
  return b

disc=n*n*q*q-4*q**3-4*n**3*c-27*c*c+18*n*q*c
OLD_ATOMS=[('theta',theta),('Hchi',Hchi),('jstar',(n-z)*Q(1,8)),
 ('three_root_discriminant',disc),('PD',PD),('ND',ND),
 ('weighted_N',TN),('three_actual_N_norm',Nnorm)]
assert all(pure_base(p) and p for _,p in OLD_ATOMS)
Sold=None
def lift_field(pp):
 out=ZERO
 for jj,aa in enumerate(pp):
  if aa:out+=raw_u(aa.n)*theta**jj
 return out

def all_columns(seed_polynomials,quartic):
 columns=[]
 for polynomial in seed_polynomials:
  quo,rem=pd(polynomial,quartic)
  for jj in range(4):
   if jj:
    carry,rem=pd(pshift(rem,1),quartic)
    quo=pa(pshift(quo,1),carry)
   assert peq(pshift(polynomial,jj),pa(pm(quo,quartic),rem))
   columns.append(rem+[Fr(0)]*(4-len(rem)))
   STAT['formedColumns']+=1
 assert len(columns)==20
 return columns

def make_basis(columns):
 basis={};selected=[]
 for idx,col in enumerate(columns):
  vv=list(col);tt=[Fr(0) for _ in range(20)];tt[idx]=Fr(1)
  for row in sorted(basis):
   if vv[row]:
    zc=vv[row];bv,bt=basis[row]
    vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
    tt=[tt[jj]-zc*bt[jj] for jj in range(20)]
  if any(vv):
   pivot=next(rr for rr in range(4) if vv[rr])
   iv=vv[pivot].inv()
   basis[pivot]=([v*iv for v in vv],[v*iv for v in tt])
   selected.append(idx);STAT['basisColumns']+=1
  if len(basis)==4:break
 return basis,selected

def solve_field(target,columns,basis):
 vv=list(target);tt=[Fr(0) for _ in range(20)]
 for row in sorted(basis):
  if vv[row]:
   zc=vv[row];bv,bt=basis[row]
   vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
   tt=[tt[jj]+zc*bt[jj] for jj in range(20)]
 if any(vv):return None
 for rr in range(4):
  assert sum((tt[jj]*columns[jj][rr] for jj in range(20)),Fr(0))==target[rr]
  STAT['membershipCoordinates']+=1
 return tt

# Fr is rebound only after its necessary generic parameter definition has
# ended. All following inverses are in the whole field QQ[chi]/(MOD).
Fr=K
CLOSED=[];RETAINED=[];CERTIFICATE_HASHES=[]
global_vold_power=1
global_sold_power=0
for fi,(phi,multiplicity) in enumerate(FACTORS):
 tick();MOD=phi
 FZ,F1=Fr(0),Fr(1)
 STAT['formedConstantFields']+=1
 a4=Fr(only_chi(Alead))
 assert a4
 q4=pc(theta_poly(F4),a4.inv())
 assert len(q4)==5 and q4[-1]==F1
 seedp=[theta_poly(p) for p in SEEDS]
 columns=all_columns(seedp,q4)
 basis,selected=make_basis(columns)
 unit_power=0
 target_raw=ONE;target_poly=[Fr(1)]
 target_vec=[Fr(1),Fr(0),Fr(0),Fr(0)]
 weights=solve_field(target_vec,columns,basis)
 if weights is None:
  unit_power=4
  if Sold is None:
   Sold=ONE
   for _,atom in OLD_ATOMS:Sold*=atom
  target_raw=Sold**4
  target_poly=theta_poly(target_raw)
  _,rr=pd(target_poly,q4)
  target_vec=rr+[Fr(0)]*(4-len(rr))
  weights=solve_field(target_vec,columns,basis)
 if weights is None:
  RETAINED.append(fi)
  print(json.dumps({'stage':'whole-field-retained','i':fi,
    'rank':len(basis),'columns':20,'bothTargetsUnreturned':True,
    'seconds':time.perf_counter()-START},separators=(',',':')),flush=True)
  continue
 mult=[trim([weights[4*ii+jj] for jj in range(4)]) for ii in range(5)]
 difference=list(target_poly)
 for ii in range(5):difference=ps(difference,pm(mult[ii],seedp[ii]))
 qtag,rem=pd(difference,q4)
 assert not rem
 ordinary=[Vold*lift_field(pp) for pp in mult]
 ordinary.append(lift_field(pc(qtag,Fr(2**17)/a4)))
 literal=Vold*target_raw
 raw_difference=literal-sum((ordinary[ii]*RAW[ii] for ii in range(6)),ZERO)
 phi_multiplier,phi_remainder=ordinary_div(raw_difference,raw_u(phi))
 assert not phi_remainder
 assert literal==sum((ordinary[ii]*RAW[ii] for ii in range(6)),ZERO)+raw_u(phi)*phi_multiplier
 STAT['finalOrdinaryReturns']+=1
 cert_profiles=[profile(p) for p in ordinary]+[profile(phi_multiplier)]
 cert_sha=hashlib.sha256(json.dumps(cert_profiles,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 CLOSED.append(fi);CERTIFICATE_HASHES.append([fi,cert_sha])
 global_vold_power+=multiplicity
 global_sold_power+=multiplicity*unit_power
 print(json.dumps({'stage':'whole-field-seven-original-ordinary-return',
   'i':fi,'rank':len(basis),'columns':20,'unitPower':unit_power,
   'selected':selected,'certificateProfilesSHA256':cert_sha,
   'nonzeroSources':[ii for ii,pp in enumerate(ordinary) if pp],
   'seconds':time.perf_counter()-START},separators=(',',':')),flush=True)

remaining=U1
for fi in RETAINED:
 pp,ee=FACTORS[fi];remaining=remaining*pp**ee
if RETAINED:
 say('complete-new-input-with-whole-fields-retained',closed=CLOSED,
     retained=RETAINED,remainingCover=uprofile(remaining),
     necessaryChiThetaLengthBound=4*int(remaining.degree()),
     wholeUniqueHalfChartExcluded=False,
     allUnreturnedFieldsKeptWithOriginalMultiplicity=True,
     noAdditionalTargetOrRootChoice=True)
else:
 assert len(CLOSED)==len(FACTORS)
 # The old verified C175*PURE_OLD*Vold belongs to the six-source ideal.
 # Every new identity has literal Vold*Sold^r on its left and phi*B modulo
 # that SAME ideal. Raise it to the original multiplicity and multiply.
 # This defines a full ordinary finite multiplication DAG with the stated
 # literal old unit as target; no giant global multiplier is claimed run.
 say('whole-unique-half-original-chart-excluded',closed=CLOSED,
     originalMultiplicities=[ee for _,ee in FACTORS],
     globalVoldPower=global_vold_power,globalSoldPower=global_sold_power,
     oldPureChiUnitFactorFromRun=46302352744,
     globalFiniteOrdinaryProductDAGDefined=True,
     expandedGlobalMultipliersComputed=False,
     allThetaRootsAndNilThicknessPreserved=True,
     noGeneralFourWeightOrISPClaim=True)

