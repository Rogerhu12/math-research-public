#!/usr/bin/env python3
"""FIRST / UNEXECUTED: unique 2+2 half weights, S=0, entire true-node curve.
This is a NEW original face, not the completed U0 or T0 inputs.
The complete weighted trace gives r=-8t^2/(t^2-1), d=4t^5/(t^2-1).
All four true rows and ALL eight new one-variable sources are formed first.
h and k are NOT inverted: the odd node sources are multiplied by h and k.
Their scalarization is NECESSARY ONLY; no reverse ideal equality is claimed.
The monic free-four algebra preserves h=0, k=0 and all nilpotent thickness.
Fixed order: FA0,FA1,FB0,FB1,M1,M2,M3,Nzero.
After complete ordinary transports: QQ[t] joint extended gcd, target 1
or exactly W_old^deg(g); an unpaid gcd or zero gcd is kept in full.
120 seconds / 1 GiB from the FIRST clock, external limit at most 135 sec.
Root rule 12: any known implementation repair is a separately recorded run.
"""
import hashlib,json,resource,signal,sys,time
START=time.perf_counter()
DEADLINE=START+120.0
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120.0)
from flint import fmpq,fmpq_poly

STAT={'polynomialDivisions':0,'arithmeticGCDs':0,'basisOrdinaryReturns':0,
      'freeFourProducts':0,'ordinaryDAGNodes':0,'originalIdentityReturns':0,
      'pureScalarReturns':0,'oldDenominatorReturns':0,'sourceBezoutReturns':0,
      'positivePowerDivisions':0,'finalEightNumeratorReturns':0,
      'actualSourceDenominatorReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 120-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
Z=fmpq_poly([0]);ONE=fmpq_poly([1]);RR=fmpq_poly([0,1])
def up(x):
 return x if isinstance(x,fmpq_poly) else fmpq_poly([fmpq(x)])
def deg(x):return int(x.degree())
def div(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['polynomialDivisions']+=1
 return q,r
def exdiv(a,b):
 q,r=div(a,b);assert not r
 return q
def agcd(a,b):
 tick();STAT['arithmeticGCDs']+=1
 g=a.gcd(b)
 if g:g=g/g[deg(g)]
 return g
def profile(p):
 p=up(p)
 seq=[str(p[i]) for i in range(deg(p)+1)] if p else []
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degree':deg(p),'terms':sum(bool(p[i]) for i in range(deg(p)+1)),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}

# Rational coefficient arithmetic only.  The definition layer explicitly
# supplies inverses of L=t^2-1, CX and CY, and NO other polynomial inverse.
# The gcd here merely normalizes coefficient fractions; it is not a pilot
# or an ideal calculation on any source.
class Fr:
 __slots__=('n','d')
 def __init__(self,n=0,d=1):
  if isinstance(n,Fr):
   if d!=1:raise TypeError('unexpected rational coefficient denominator')
   self.n,self.d=n.n,n.d;return
  n,d=up(n),up(d)
  if not d:raise ZeroDivisionError('zero parameter denominator')
  if not n:self.n,self.d=Z,ONE;return
  if deg(d)>0:
   g=agcd(n,d)
   if deg(g)>0:n,d=exdiv(n,g),exdiv(d,g)
  lc=d[deg(d)]
  self.n,self.d=n/lc,d/lc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return Fr(-self.n,self.d)
 def __add__(self,o):
  if hasattr(o,'c'):return NotImplemented
  o=o if isinstance(o,Fr) else Fr(o)
  if not self:return o
  if not o:return self
  if self.d==o.d:return Fr(self.n+o.n,self.d)
  return Fr(self.n*o.d+o.n*self.d,self.d*o.d)
 __radd__=__add__
 def __sub__(self,o):
  if hasattr(o,'c'):return NotImplemented
  return self+(-o if isinstance(o,Fr) else -Fr(o))
 def __rsub__(self,o):return Fr(o)-self
 def __mul__(self,o):
  if hasattr(o,'c'):return NotImplemented
  o=o if isinstance(o,Fr) else Fr(o)
  if not self or not o:return Fr(0)
  return Fr(self.n*o.n,self.d*o.d)
 __rmul__=__mul__
 def __truediv__(self,o):
  if hasattr(o,'c'):return NotImplemented
  o=o if isinstance(o,Fr) else Fr(o)
  if not o or deg(o.n)>0:
   raise ValueError('definition attempted an unlisted polynomial inverse')
  return Fr(self.n*o.d,self.d*o.n)
 def __eq__(self,o):
  if hasattr(o,'c'):return NotImplemented
  o=o if isinstance(o,Fr) else Fr(o)
  return self.n==o.n and self.d==o.d
 def __pow__(self,n):
  n=int(n)
  if n<0:raise ValueError('use only the explicitly supplied old inverses')
  return Fr(self.n**n,self.d**n)
def fprofile(x):
 return {'numerator':profile(x.n),'denominator':profile(x.d)}


# The only definition denominators are L, CX, CY, all actual old units.
LL=RR**2-1
CX=RR**5-6*RR**2+8
CY=RR**5+6*RR**2-8
BASE=LL*CX*CY
XFR=Fr(-2*CX,LL)
YFR=Fr(2*CY,LL)
AFR=Fr(-LL,2*CX)
BFR=Fr(LL,2*CY)
H2=Fr(fmpq(1,4))-4*AFR
K2=Fr(fmpq(1,4))-4*BFR
QGEN=[
 {(2,0):Fr(1),(0,0):-H2},
 {(0,2):Fr(1),(0,0):-K2}
]
# Ordinary (h,k) polynomials.  Both quadratics are monic.  No h/k inverse.
def clean(p):return {e:c for e,c in p.items() if c}
def pa(a,b):
 r=dict(a)
 for e,c in b.items():r[e]=r.get(e,Fr(0))+c
 return clean(r)
def pn(a):return {e:-c for e,c in a.items()}
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
 r={}
 for e,c in a.items():
  for f,dv in b.items():
   ef=tuple(e[j]+f[j] for j in range(2))
   r[ef]=r.get(ef,Fr(0))+c*dv
 return clean(r)
def reduce_ordinary(a):
 a=clean(a);r=dict(a);qs=[{}, {}]
 for j in (1,0):
  while True:
   candidates=[e for e in r if e[j]>=2]
   if not candidates:break
   tick()
   e=max(candidates);c=r[e]
   f=list(e);f[j]-=2;f=tuple(f)
   mon={f:c}
   qs[j]=pa(qs[j],mon)
   r=ps(r,pm(mon,QGEN[j]))
 back=dict(r)
 for q,g in zip(qs,QGEN):back=pa(back,pm(q,g))
 assert back==a
 assert all(max(e)<=1 for e in r)
 return r,qs
BITS=[(i&1,(i>>1)&1) for i in range(4)]
def bix(e):
 assert all(v in (0,1) for v in e)
 return e[0]+2*e[1]
TABLE=[];BASIS_QUOTIENTS=[]
for i in range(4):
 row=[];qrow=[]
 for j in range(4):
  mon=tuple(BITS[i][a]+BITS[j][a] for a in range(2))
  rem,qq=reduce_ordinary({mon:Fr(1)})
  cv=[Fr(0) for _ in range(4)]
  for e,c in rem.items():cv[bix(e)]=c
  row.append(tuple(cv));qrow.append(qq)
  STAT['basisOrdinaryReturns']+=1
 TABLE.append(row);BASIS_QUOTIENTS.append(qrow)

# All actual operations retain a finite ordinary q_h/q_k provenance DAG.
# A product's q multipliers are the bilinear combination of the 16
# verified BASIS_QUOTIENTS.  Large final composite multipliers are not
# expanded.  No confluence hypothesis beyond these monic definitions.
ARENA=[]
class A4:
 __slots__=('c','pid')
 def __init__(self,c,op):
  self.c=tuple(c);self.pid=len(ARENA)
  ARENA.append((op,self.c));STAT['ordinaryDAGNodes']+=1
 @staticmethod
 def scalar(x):
  x=x if isinstance(x,Fr) else Fr(x)
  return A4((x,)+tuple(Fr(0) for _ in range(3)),('scalar',x))
 @staticmethod
 def basis(i):
  return A4(tuple(Fr(int(j==i)) for j in range(4)),('basis',int(i)))
 def __bool__(self):return any(self.c)
 def __neg__(self):return A4(tuple(-x for x in self.c),('neg',self.pid))
 def __add__(self,o):
  o=o if isinstance(o,A4) else A4.scalar(o)
  if not self:return o
  if not o:return self
  return A4(tuple(x+y for x,y in zip(self.c,o.c)),('add',self.pid,o.pid))
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,A4) else -A4.scalar(o))
 def __rsub__(self,o):return A4.scalar(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,A4) else A4.scalar(o)
  if not self or not o:return AZERO
  c=[Fr(0) for _ in range(4)]
  for i,a in enumerate(self.c):
   if a:
    for j,bv in enumerate(o.c):
     if bv:
      ab=a*bv
      for k,v in enumerate(TABLE[i][j]):
       if v:c[k]=c[k]+ab*v
  STAT['freeFourProducts']+=1
  return A4(tuple(c),('mul',self.pid,o.pid))
 __rmul__=__mul__
 def __truediv__(self,o):
  if isinstance(o,A4):raise ValueError('no inverse in the free-four algebra')
  oo=o if isinstance(o,Fr) else Fr(o)
  if not oo or deg(oo.n)>0:
   raise ValueError('only explicit old parameter denominators may enter')
  return self*A4.scalar(Fr(oo.d,oo.n))
 def __pow__(self,n):
  n=int(n)
  if n<0:raise ValueError('no negative power in the free-four algebra')
  a,b=self,AONE
  while n:
   tick()
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b
 def __eq__(self,o):
  o=o if isinstance(o,A4) else A4.scalar(o)
  return self.c==o.c
 def base(self,label):
  assert not any(self.c[1:]),('non-pure original scalar',label)
  STAT['pureScalarReturns']+=1
  return self.c[0]
AZERO=A4.scalar(0);AONE=A4.scalar(1)
ID_RETURNS=[]
def original_return(label,a,b=0):
 a=a if isinstance(a,A4) else A4.scalar(a)
 b=b if isinstance(b,A4) else A4.scalar(b)
 assert a==b,('ordinary original parameter identity',label)
 ID_RETURNS.append((label,a.pid,b.pid));STAT['originalIdentityReturns']+=1

tt=A4.scalar(RR)
hh=A4.basis(1);kk=A4.basis(2)
xx=A4.scalar(XFR);yy=A4.scalar(YFR)
AA=A4.scalar(AFR);BB=A4.scalar(BFR)
rpar=A4.scalar(Fr(-8*RR**2,LL))
dpar=A4.scalar(Fr(4*RR**5,LL))
CROSSCONST=A4.scalar(Fr(4*RR*(RR**2-2),LL))
original_return('A-X-original',AA*xx,1)
original_return('B-Y-original',BB*yy,1)
original_return('h-square-original',hh**2,(1-16*AA)/4)
original_return('k-square-original',kk**2,(1-16*BB)/4)
original_return('r-original',xx+yy-32,rpar)
original_return('d-original',yy-xx,dpar)
original_return('true-mean-J-zero',rpar*LL+8*tt**2,0)
WEIGHTS=[AONE/4-hh/2,AONE/4+hh/2,AONE/4-kk/2,AONE/4+kk/2]
original_return('weight-sum',sum(WEIGHTS,AZERO),1)
original_return('first-weight-product',WEIGHTS[0]*WEIGHTS[1],AA)
original_return('second-weight-product',WEIGHTS[2]*WEIGHTS[3],BB)
G=[[AZERO for j in range(4)] for i in range(4)]
G[0][1]=G[1][0]=(tt+1)*xx
G[2][3]=G[3][2]=(tt-1)*yy
for i,e in ((0,1),(1,-1)):
 for j,fsgn in ((2,1),(3,-1)):
  v=CROSSCONST-e*hh*xx+fsgn*kk*yy
  G[i][j]=G[j][i]=v
def tau(z):return sum((WEIGHTS[i]*z[i] for i in range(4)),AZERO)
def Dapply(z):
 return [sum((G[i][j]*WEIGHTS[j]*z[j] for j in range(4)),AZERO) for i in range(4)]
DV=[tau(row) for row in G]
FF=tau(DV)/2
DDV=Dapply(DV)
MEAN=[]
for i in range(4):
 ev=tau([v*v for v in G[i]])-2*DDV[i]-2*DV[i]**2+4*FF*DV[i]
 MEAN.append(ev);original_return('full-original-mean-'+str(i),ev,0)
original_return('F-original-complete',FF,Fr(-RR*(RR**2-2)*(RR**2-4),2*LL))
def Pvalue(z):
 m=tau(z)
 return tau([x**3 for x in z])/2-3*m*tau([x*x for x in z])/2+m**3
def Nvalue(z):
 m=tau(z)
 return (tau([(DV[i]-FF)*z[i]**2 for i in range(4)])/2
         -m*tau([DV[i]*z[i] for i in range(4)])+FF*m*m
         +tau([z[i]*v for i,v in enumerate(Dapply(z))])/4)
PN=[Pvalue(row) for row in G]
NN=[Nvalue(row) for row in G]
TN=tau(NN)
QQ4=RR**8+4*RR**6-3*RR**4-12*RR**2+24
original_return('full-weighted-N-original',TN,
                Fr(2*RR*(RR**2-2)**2*QQ4,LL**2))
original_return('new-weighted-node-trace-original',tau(PN)-2*TN,0)
SI=[2*NN[i]**3-TN*PN[i]**2 for i in range(4)]
FA0=(SI[0]+SI[1])/2
FA1=hh*(SI[0]-SI[1])/2
FB0=(SI[2]+SI[3])/2
FB1=kk*(SI[2]-SI[3])/2
# These four are NECESSARY positive combinations.  h/k can vanish.
# Do not reconstruct S_A,S_B from them by dividing h or k.
FRACTIONS=[q.base(label) for q,label in
           zip((FA0,FA1,FB0,FB1),('FA0','FA1','FB0','FB1'))]
for label,lhs,rhs in (
 ('first-node-even-positive',2*FA0,SI[0]+SI[1]),
 ('first-node-odd-positive',2*FA1,hh*(SI[0]-SI[1])),
 ('second-node-even-positive',2*FB0,SI[2]+SI[3]),
 ('second-node-odd-positive',2*FB1,kk*(SI[2]-SI[3])),
):original_return(label,lhs,rhs)
LNODE=AONE;PALL=AONE
for n,p in zip(NN,PN):LNODE=LNODE*(2*n);PALL=PALL*p
LV=LNODE.base('actual-four-N-product')
PV=PALL.base('actual-four-P-product')
TNV=TN.base('actual-weighted-N-unit-image')
VV=[];OTHER=[]
for i in range(4):
 prod=AONE
 for j in range(4):
  if j!=i:prod=prod*(2*NN[j])
 OTHER.append(prod)
 vi=PN[i]*prod;VV.append(vi)
 original_return('positive-actual-node-ratio-'+str(i),2*NN[i]*vi,LNODE*PN[i])
MOMS=[]
for j in (1,2,3):
 m=tau([x**j for x in VV])-LNODE**j/2
 MOMS.append(m);FRACTIONS.append(m.base('positive-zero-moment-'+str(j)))
NZ=Nvalue(VV)
FRACTIONS.append(NZ.base('complete-original-Nzero-with-no-head-division'))
LABELS=['FA0','FA1','FB0','FB1','M1','M2','M3','Nzero']
RAW=[f.n for f in FRACTIONS]
SOURCE_DEN=[f.d for f in FRACTIONS]

DEN_CERTS=[]
def paid_denominator(den,label):
 q=den;layers=0
 while deg(q)>0:
  tick();gg=agcd(q,BASE)
  assert deg(gg)>0,('unpaid actual denominator',label)
  q=exdiv(q,gg);layers+=1
 multiple=exdiv(BASE**layers,den)
 assert BASE**layers==den*multiple
 DEN_CERTS.append((label,den,layers,multiple))
 STAT['oldDenominatorReturns']+=1
 return layers
for label,raw,den,f in zip(LABELS,RAW,SOURCE_DEN,FRACTIONS):
 paid_denominator(den,'source-'+label)
 assert Fr(raw,den)==f
 original_return('actual-raw-denominator-'+label,A4.scalar(den)*A4.scalar(f),raw)
 STAT['actualSourceDenominatorReturns']+=1
ATOM_VALUES=[('t',Fr(RR)),('L_t_square_minus_one',Fr(LL)),
 ('CX_original_X_numerator',Fr(CX)),('CY_original_Y_numerator',Fr(CY)),
 ('actual_weighted_N_unit',TNV),
 ('actual_four_N_product',LV),('actual_four_P_product',PV)]
WOLD=ONE;ZERO_UNITS=[]
for label,value in ATOM_VALUES:
 paid_denominator(value.d,'old-unit-'+label)
 if not value:ZERO_UNITS.append(label)
 WOLD=WOLD*value.n
# All seven atoms are actual original units.  h,k,4-t^6,F and every cross
# edge are deliberately absent.  All eight new sources already exist.
say('all-eight-full-S-zero-original-one-variable-sources-and-ordinary-transports',
 sourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
 actualSourceDenominators=[profile(p) for p in SOURCE_DEN],
 sourceOldDenominatorLayers=[z[2] for z in DEN_CERTS[:8]],
 oldUnitAtoms=[{'label':s,**fprofile(f)} for s,f in ATOM_VALUES],
 literalOldUnit=profile(WOLD),zeroOriginalUnitImages=ZERO_UNITS,
 basisOrdinaryReturns=16,ordinaryDAGNodes=len(ARENA),
 fullOriginalIdentityCount=len(ID_RETURNS),
 fullFourSingletonRowsAndMeansReturned=True,
 firstFourScalarSourcesAreNecessaryPositiveCombinationsOnly=True,
 reverseNodeIdealEquivalenceClaimed=False,
 hZeroKZeroAndTheirNilpotentThicknessPreserved=True,
 samePositiveActualPOverTwoNForAllThreeZeroMoments=True,
 completeOriginalNzeroReturned=True,
 noGenericTFieldIdealStep=True,
 allTZeroFibersHKRootsAndOriginalThicknessPreserved=True,
 unknownCrossEdgesAndAllNeighborCollisionsRetained=True,
 ordinarySourceLabels='four true C_i,H_i plus Ew,Pw,Nw and m=tau(U); all full mean/J and weighted-trace finite differences',
 globalExpandedQMultipliersComputed=False,
 completeOrdinaryQMultiplierDAGDefinedByAll16VerifiedBasisProducts=True)
if ZERO_UNITS:
 say('complete-named-S-zero-scope-excluded-by-literal-original-unit-zero',
     zeroOriginalUnitImages=ZERO_UNITS,allEightSourcesFormed=True,
     noSourceIdealEuclideanStepStarted=True,
     noClaimAboutSNonzeroOrFullISP=True)
 sys.exit(0)
# Only NOW does the fixed complete source-ideal Euclid begin in QQ[t].
def bezout(a,b):
 r0,r1=a,b;s0,s1=ONE,Z;t0,t1=Z,ONE
 while r1:
  qq,r2=div(r0,r1)
  r0,r1=r1,r2;s0,s1=s1,s0-qq*s1;t0,t1=t1,t0-qq*t1
 if r0:
  lc=r0[deg(r0)];r0,s0,t0=r0/lc,s0/lc,t0/lc
 assert r0==s0*a+t0*b
 STAT['sourceBezoutReturns']+=1
 return r0,s0,t0
GCD=Z
TAGS=[Z for _ in RAW]
for i,p in enumerate(RAW):
 newg,a,b=bezout(GCD,p)
 TAGS=[a*z for z in TAGS];TAGS[i]=TAGS[i]+b;GCD=newg
 assert GCD==sum((TAGS[j]*RAW[j] for j in range(len(RAW))),Z)
 say('fixed-all-eight-one-variable-prefix',
     sourceIndex=i,sourceLabel=LABELS[i],gcd=profile(GCD),
     completeOrdinaryEightSourceReturn=True,
     noSourceOrRootOrderChanged=True)
assert GCD==sum((TAGS[i]*RAW[i] for i in range(len(RAW))),Z)
POSITIVE=[TAGS[i]*SOURCE_DEN[i] for i in range(len(RAW))]
returned=sum((Fr(POSITIVE[i])*FRACTIONS[i] for i in range(len(RAW))),Fr(0))
assert returned==Fr(GCD)
STAT['finalEightNumeratorReturns']+=2
say('complete-eight-source-gcd-and-actual-denominator-return',
 gcd=profile(GCD),numeratorMultipliers=[profile(p) for p in TAGS],
 actualPositiveSourceMultipliers=[profile(p) for p in POSITIVE],
 completeOrdinaryEightNumeratorErrorZero=True,
 allEightActualDenominatorsMultipliedBack=True,
 originalNodeMeanZeroTransportDAGPreserved=True,
 allHKRootsZeroHeadsAndParameterThicknessPreserved=True)
if not GCD:
 say('complete-fixed-input-with-whole-curve-retained',
     reason='all-eight-original-polynomials-identically-zero',
     entireSZeroCurveRetained=True,completeNamedScopeExcluded=False)
 sys.exit(0)
if deg(GCD)==0:
 assert GCD==ONE
 say('complete-named-S-zero-scope-excluded',
     literalOldUnitPower=0,literalTarget='1',
     ordinaryEightNumeratorAndActualDenominatorReturnComplete=True,
     allOriginalSourcesByCompleteOrdinaryTransportDAG=True,
     allTZeroFibersAndAllHKRootsCovered=True,
     noClaimAboutSNonzeroOrFullISP=True)
 sys.exit(0)

# The sole positive target is LITERALLY WOLD^degree(GCD), not a reduced
# representative declared to be a global unit.  Every power step supplies
# a normal polynomial division; the resulting ordinary quotient is a
# finite DAG and need not be expanded to a huge coefficient vector.
POWER=deg(GCD)
POW_DAG=[]
def positive_power_mod(n):
 if n==0:
  return ONE,('zero-quotient',)
 if n==1:
  qq,rrr=div(WOLD,GCD)
  POW_DAG.append(('base',1,qq,rrr))
  STAT['positivePowerDivisions']+=1
  return rrr,('base-quotient',len(POW_DAG)-1)
 half,qhalf=positive_power_mod(n//2)
 qq,rem=div(half*half,GCD)
 POW_DAG.append(('square',n//2,half,qq,rem,qhalf))
 STAT['positivePowerDivisions']+=1
 qsquare=('square-quotient',n//2,qhalf,half,qq)
 # If W^a=gQ+R, W^(2a)=g*(gQ^2+2QR+q)+rem.
 if n%2==0:return rem,qsquare
 qodd,rodd=div(rem*WOLD,GCD)
 POW_DAG.append(('odd',n,rem,qodd,rodd,qsquare))
 STAT['positivePowerDivisions']+=1
 # Multiply the previous full identity by W, then return rem*W=gq+rodd.
 return rodd,('odd-quotient',qsquare,qodd)
REM,QPOWER=positive_power_mod(POWER)
if REM:
 say('complete-fixed-input-with-unpaid-one-variable-scheme-retained',
     necessaryGCD=profile(GCD),attemptedLiteralOldUnitPower=POWER,
     actualPowerRemainder=profile(REM),
     completeOrdinaryEightGCDReturn=True,
     allRootsAndOriginalMultiplicityOfNecessaryGCDRetained=True,
     noFactorRootEmbeddingOrAdditionalTargetStarted=True,
     completeNamedScopeExcluded=False)
 sys.exit(0)
# The checked power DAG gives WOLD^POWER=GCD*QPOWER.  Multiplying the
# already checked eight-source ordinary identity by that SAME QPOWER
# returns the literal old-unit power in the original ideal.  The q_h,q_k
# and all actual-denominator multipliers compose through ARENA,
# BASIS_QUOTIENTS and the displayed original finite difference identities.
say('complete-named-S-zero-scope-excluded',
 gcd=profile(GCD),literalOldUnitPower=POWER,
 literalOldUnit=profile(WOLD),
 verifiedPositivePowerPolynomialDivisions=len(POW_DAG),
 positivePowerRemainder=profile(REM),
 literalPositivePowerOrdinaryDAGReturned=True,
 largeExpandedPositivePowerMultipliersComputed=False,
 baseOrdinaryEightNumeratorAndActualDenominatorReturnComplete=True,
 allOriginalSourcesByCompleteOrdinaryTransportDAG=True,
 allTZeroFibersHKRootsZeroHeadsAndPrimaryThicknessCovered=True,
 noUnknownNormOrAdditionalSourceInverted=True,
 noClaimAboutSNonzeroOrFullISP=True)
