#!/usr/bin/env python3
"""FIRST / unexecuted: entire unique-single-half original five-seed model.
The successful A_chi=0 constant-field target is NOT run here.
Fixed QQ(chi)[theta]/true monic D-quartic; all 5 x 4 columns first.
Fixed target order: 1, then the fourth power of the listed original units.
Only complete ordinary six-scalar return and exact pure-chi cover belong
to this input.  No cover factorization, constant fields, extra seed or tail.
120 s / 1 GiB from this first clock; outer driver at most 135 s.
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
      'membershipCoordinates':0,'finalOrdinaryReturns':0}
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
say('complete-five-original-seeds-before-any-membership',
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

a4=Fr(only_chi(Alead))
q4=pc(theta_poly(F4),a4.inv())
assert len(q4)==5 and q4[-1]==F1
SEEDP=[theta_poly(p) for p in SEEDS]
VC=theta_poly(Vold)
COLUMNS=[]
COLUMN_QUOTIENTS=[]
for ii in range(5):
 for jj in range(4):
  quo,rr=pd(pshift(SEEDP[ii],jj),q4)
  COLUMNS.append(rr+[Fr(0)]*(4-len(rr)))
  COLUMN_QUOTIENTS.append(quo)
  STAT['formedColumns']+=1
assert len(COLUMNS)==20
say('all-twenty-original-columns',
    seedOrder=LABELS[:5],multiplicationOrder=[0,1,2,3],
    columnCount=20,ambientDimension=4,
    eachOrdinaryQuarticQuotientReturned=True,
    closedAchiTargetNotRepeated=True)

# The norm below is only of the THREE simultaneous physical nodes of f3.
# No norm over the four theta roots is formed or inverted.
disc=n*n*q*q-4*q**3-4*n**3*c-27*c*c+18*n*q*c
OLD_ATOMS=[
 ('theta',theta),('Hchi',Hchi),('jstar',(n-z)*Q(1,8)),
 ('three_root_discriminant',disc),('PD',PD),('ND',ND),
 ('weighted_N',TN),('three_actual_N_norm',Nnorm)]
assert all(pure_base(p) and p for _,p in OLD_ATOMS)

# Deterministic column-span algorithm.  All 20 columns already exist.
BASIS={}
SELECTED=[]
for idx,col in enumerate(COLUMNS):
 vv=list(col);tt=[Fr(0) for _ in range(20)];tt[idx]=Fr(1)
 for row in sorted(BASIS):
  if vv[row]:
   zc=vv[row];bv,bt,_=BASIS[row]
   vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
   tt=[tt[jj]-zc*bt[jj] for jj in range(20)]
 if any(vv):
  pivot=next(rr for rr in range(4) if vv[rr])
  iv=vv[pivot].inv()
  vv=[v*iv for v in vv];tt=[v*iv for v in tt]
  BASIS[pivot]=(vv,tt,idx);SELECTED.append((pivot,idx))
  STAT['basisColumns']+=1
 if len(BASIS)==4:break

def solve(target):
 vv=list(target);tt=[Fr(0) for _ in range(20)]
 for row in sorted(BASIS):
  if vv[row]:
   zc=vv[row];bv,bt,_=BASIS[row]
   vv=[vv[rr]-zc*bv[rr] for rr in range(4)]
   tt=[tt[jj]+zc*bt[jj] for jj in range(20)]
 if any(vv):return None
 for rr in range(4):
  assert sum((tt[jj]*COLUMNS[jj][rr] for jj in range(20)),Fr(0))==target[rr]
  STAT['membershipCoordinates']+=1
 return tt

target_kind='one'
target_raw=ONE
target_poly=[Fr(1)]
target_vec=[Fr(1),Fr(0),Fr(0),Fr(0)]
weights=solve(target_vec)
if weights is None:
 target_kind='fourth_power_of_all_listed_original_units'
 Sold=ONE
 for _,atom in OLD_ATOMS:Sold*=atom
 target_raw=Sold**4
 target_poly=theta_poly(target_raw)
 _,rr=pd(target_poly,q4)
 target_vec=rr+[Fr(0)]*(4-len(rr))
 weights=solve(target_vec)
if weights is None:
 say('completed-retained-generic-chart',
     genericRank=len(BASIS),selectedColumns=SELECTED,
     targetOrder=['one','listed_original_unit_product_power_four'],
     bothTargetsUnreturned=True,noPureChiCover=True,
     noFactorizationOrConstantFieldAttempt=True,
     originalUnitAtoms=[{'label':s,'profile':profile(p)} for s,p in OLD_ATOMS])
 sys.exit(0)
say('generic-four-coordinate-membership',
    genericRank=len(BASIS),target=target_kind,selectedColumns=SELECTED,
    actualNonzeroColumnMultipliers=[ii for ii,w in enumerate(weights) if w],
    allFourCoordinatesReturned=True,noThetaDependentInverse=True)

# Compose the full scalar sources, then clear only the ACTUAL denominators.
MULT=[]
for ii in range(5):
 MULT.append(trim([weights[4*ii+jj] for jj in range(4)]))
difference=list(target_poly)
for ii in range(5):difference=ps(difference,pm(MULT[ii],SEEDP[ii]))
qtag,rem=pd(difference,q4)
assert not rem
FIN=[pm(VC,m) for m in MULT]+[pc(qtag,Fr(2**17)/a4)]
DEN=U1
for pp in FIN:
 for a in pp:DEN=ulcm(DEN,a.d)
OUT=[cleared_raw(pp,DEN) for pp in FIN]
assert raw_u(DEN)*Vold*target_raw==sum((OUT[ii]*RAW[ii] for ii in range(6)),ZERO)
STAT['finalOrdinaryReturns']+=1

# A pure-chi COMMON divisor of the actual target and every multiplier may cancel.
# Nothing is removed from an individual source alone.
COMMON=DEN
for p in OUT:
 tp=theta_poly(p)
 for a in tp:
  assert a.d==U1
  COMMON=ugcd(COMMON,a.n)
  if int(COMMON.degree())==0:break
 if int(COMMON.degree())==0:break
if int(COMMON.degree())>0:
 DEN=uex(DEN,COMMON)
 OUT=[exact(p,raw_u(COMMON)) for p in OUT]
assert raw_u(DEN)*Vold*target_raw==sum((OUT[ii]*RAW[ii] for ii in range(6)),ZERO)
STAT['finalOrdinaryReturns']+=1

# Only these three pure-chi factors are already paid throughout the original chart.
COVER=DEN
PURE_OLD=U1
REMOVED=[]
for label,atom in [('chi',UX),('one_minus_four_chi',1-4*UX),
                   ('closed_Achi',1-2*UX+2*UX**2)]:
 count=0
 while COVER:
  qq,rr=divmod(COVER,atom)
  if rr:break
  assert qq*atom==COVER
  COVER=qq;PURE_OLD*=atom;count+=1
 REMOVED.append({'label':label,'layers':count})
assert COVER
lc=COVER[int(COVER.degree())]
COVER=COVER/lc
PURE_OLD*=lc
assert DEN==COVER*PURE_OLD
UNIT_TARGET=raw_u(PURE_OLD)*Vold*target_raw
assert raw_u(COVER)*UNIT_TARGET==sum((OUT[ii]*RAW[ii] for ii in range(6)),ZERO)
STAT['finalOrdinaryReturns']+=1
say('complete-ordinary-six-source-pure-chi-cover',
    sourceLabels=LABELS,target=target_kind,
    pureChiCover=uprofile(COVER),
    actualCombinedDenominator=uprofile(DEN*COMMON),
    commonCancelled=uprofile(COMMON),
    pureOldFactor=uprofile(PURE_OLD),removedPureOldLayers=REMOVED,
    originalUnitTarget=profile(UNIT_TARGET),
    ordinaryMultipliers=[profile(p) for p in OUT],
    actualNonzeroFinalSources=[LABELS[ii] for ii,p in enumerate(OUT) if p],
    selectedColumnsForNecessaryParameterDAG=SELECTED,
    completeRawPolynomialReturn=True,
    originalFiveSeedAndDLabelsComposed=True,
    noThetaNormInverse=True,
    allNewChiZeroFibersRetained=True,
    factorizationNotInThisInput=True,
    wholeChiFieldsNotInThisInput=True)
say('completed',
    necessaryPureChiCoverReturned=True,
    coverIsNonzeroConstant=(int(COVER.degree())==0),
    wholeNamedOriginalChartExcluded=(int(COVER.degree())==0),
    noConstantFieldOrAdditionalTargetAttempt=True)
