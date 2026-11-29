#!/usr/bin/env python3
"""FIRST / unexecuted: unique two-pair-half balanced four-node condition.
Scope: alpha+beta=0, S=0; the already-proved h,k and all W0 atoms are units.
All four QQ[X,t] originals are formed first, in the fixed order
FA0, FA1, FB0, FB1.  Then QQ(t)[X] extended gcd, target 1 or W0^deg(g).
Only actual terminal pure-t denominators define the exceptional cover.
Every QQ factor is retained with its original multiplicity.  Each complete
constant field uses the same four originals and all X roots/multiplicities.
No X root, embedding, norm of W0, sampled point, or pilot is used.
120 s / 1 GiB from the first clock below; outer driver at most 135 s.
Any implementation repair is a separately recorded run under root rule 12.
"""
import hashlib,json,resource,signal,sys,time
START=time.perf_counter()
DEADLINE=START+120.0
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120.0)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT={'rawNodeQuotientReturns':0,'ordinaryDivisions':0,
      'rationalPolynomialGCDs':0,'univariateDivisions':0,
      'univariateExactDivisions':0,'wholeFieldInverses':0,
      'fieldCoefficientReductions':0,'XDivisions':0,
      'twoSourceBezoutReturns':0,'fourSourceReturns':0,
      'finalOrdinaryReturns':0,'formedConstantFields':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 120-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)

ctx=fmpq_mpoly_ctx.get(('X','t'),'lex')
X,t=ctx.gens()
ZERO,ONE=ctx.constant(0),ctx.constant(1)
def Q(a,b=1):return ctx.constant(fmpq(a,b))
def rawpoly(p):return p if hasattr(p,'to_dict') else ctx.constant(p)
def profile(p):
 p=rawpoly(p)
 seq=[(list(map(int,e)),str(a)) for e,a in sorted(p.to_dict().items())]
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degrees':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,
         'terms':len(seq),'bytes':len(bb),
         'sha256':hashlib.sha256(bb).hexdigest()}
def ordinary_div(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['ordinaryDivisions']+=1
 return q,r
def exact_raw(a,b):
 q,r=ordinary_div(a,b)
 assert not r
 return q

# These are the complete four scalar originals of the published 3808 chart.
D=X-16
Y=16+3*t*t*D
L=t*D
DB=Y-16
ct=3*t
Tcal=3*(X-Y)*(X+Y-8)+4*L*(X+Y+4)
pA=3*X*(X+8)+(5*X-8)*L
qA=(8-X)-(X+8)*t
nA=3*X*X+8*X-X*Y+8*Y+6*X*L
wA=3*X+3*t*t*D+2*(X+8)*t
pB=3*Y*(Y+8)-(5*Y-8)*L
nB=3*Y*Y+8*Y-X*Y+8*X-6*Y*L
qBt=3*t*(8-Y)+(Y+8)
wBt=9*t*Y+3*t*D-2*(Y+8)
FA0=nA**3+3*X*D*nA*wA**2-2*Tcal*pA**2-18*Tcal*X*D*qA**2
FA1=3*nA**2*wA+X*D*wA**3+12*Tcal*pA*qA
FB0=ct**2*nB**3+3*Y*DB*nB*wBt**2+2*Tcal*ct**2*pB**2+18*Tcal*Y*DB*qBt**2
FB1=3*ct**2*nB**2*wBt+Y*DB*wBt**3-12*Tcal*ct**2*pB*qBt
RAW=[FA0,FA1,FB0,FB1]
LABELS=['FA0','FA1','FB0','FB1']
ATOMS=[('X',X),('Y',Y),('D',D),('t',t),
       ('one_minus_three_t_squared',1-3*t*t),('Tcal',Tcal)]
W0=ONE
for label,atom in ATOMS:
 assert atom
 W0=W0*atom
assert DB==3*t*t*D and X-Y==D*(1-3*t*t)

# Formal r-polynomial bookkeeping returns the complete two actual nodes
# of each pair.  It neither picks a square root nor discards the r-odd part.
def rtrim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def radd(a,b):
 c=[ZERO for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):c[i]=c[i]+x
 for i,x in enumerate(b):c[i]=c[i]+x
 return rtrim(c)
def rneg(a):return [-x for x in a]
def rsub(a,b):return radd(a,rneg(b))
def rmul(a,b):
 if not a or not b:return []
 c=[ZERO for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=c[i+j]+x*y
 return rtrim(c)
def rscale(a,x):return rtrim([z*x for z in a])
def rpow(a,n):
 b=[ONE]
 for _ in range(n):b=rmul(b,a)
 return b
def rc(a,i):return a[i] if i<len(a) else ZERO
PA=[pA*Q(1,6),D*qA]
NA=[nA*Q(1,12),-D*wA*Q(1,6)]
SA=rsub(rscale(rpow(NA,3),Q(2)),rscale(rpow(PA,2),Tcal*Q(1,12)))
leftA=radd(rscale(SA,4*D),[-D*FA0*Q(1,216),D**2*FA1*Q(1,108)])
rightA=rmul([-X,ZERO,4*D],[rc(SA,2),rc(SA,3)])
assert rtrim(leftA)==rtrim(rightA)
STAT['rawNodeQuotientReturns']+=1
# PBc=ct*P_B and NBc=ct*N_B; the whole-pair interchange changes their sign.
PBc=[-ct*pB*Q(1,6),-DB*qBt]
NBc=[-ct*nB*Q(1,12),DB*wBt*Q(1,6)]
SBc=rsub(rscale(rpow(NBc,3),Q(2)),rscale(rpow(PBc,2),ct*Tcal*Q(1,12)))
leftB=radd(rscale(SBc,4*DB),
           [DB*ct*FB0*Q(1,216),-DB**2*FB1*Q(1,108)])
rightB=rmul([-Y,ZERO,4*DB],[rc(SBc,2),rc(SBc,3)])
assert rtrim(leftB)==rtrim(rightB)
STAT['rawNodeQuotientReturns']+=1
say('all-four-originals-and-two-full-node-quotients',
    sourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
    supportAtoms=[{'label':s,**profile(a)} for s,a in ATOMS],
    literalOriginalUnit=profile(W0),
    firstPairQuadratic='4 D r^2-X',
    secondPairQuadratic='4 DB r^2-Y',
    bothOddCoefficientsKept=True,
    noOriginalNodeOrUnitSpecialization=True)

UZ,U1,UT=fmpq_poly([0]),fmpq_poly([1]),fmpq_poly([0,1])
def up(x):
 return x if isinstance(x,fmpq_poly) else fmpq_poly([fmpq(x)])
def udiv(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['univariateDivisions']+=1
 return q,r
def uexact(a,b):
 q,r=udiv(a,b)
 assert not r
 STAT['univariateExactDivisions']+=1
 return q
def ugcd(a,b):
 tick();STAT['rationalPolynomialGCDs']+=1
 g=a.gcd(b)
 if g:g=g/g[int(g.degree())]
 return g
def ulcm(a,b):
 if not a or not b:return UZ
 q=uexact(a,ugcd(a,b))*b
 return q/q[int(q.degree())]
def uprofile(p):
 p=up(p)
 seq=[str(p[j]) for j in range(int(p.degree())+1)] if p else []
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degree':int(p.degree()),
         'terms':sum(bool(p[j]) for j in range(int(p.degree())+1)),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def raw_u(p):
 return ctx.from_dict({(0,j):p[j] for j in range(int(p.degree())+1) if p[j]})
def xcoeffs(p):
 dd={}
 for ex,a in p.to_dict().items():
  i,j=map(int,ex)
  d=dd.setdefault(i,{})
  d[j]=d.get(j,fmpq(0))+a
 out=[]
 for i in range(max(dd,default=-1)+1):
  d=dd.get(i,{})
  out.append(fmpq_poly([d.get(j,fmpq(0)) for j in range(max(d,default=-1)+1)]))
 return out

# QQ(t), with polynomial numerators and denominators.  All denominator
# cancellation is exact.  No X-dependent element is inverted here.
class Fr:
 __slots__=('n','d')
 def __init__(self,n=0,d=1):
  if isinstance(n,Fr):
   if d!=1:raise TypeError('unexpected rational-field denominator')
   self.n,self.d=n.n,n.d;return
  n,d=up(n),up(d)
  if not d:raise ZeroDivisionError('zero pure-t denominator')
  if not n:self.n,self.d=UZ,U1;return
  g=ugcd(n,d)
  n,d=uexact(n,g),uexact(d,g)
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
  if not self.n:raise ZeroDivisionError('zero rational-field element')
  return Fr(self.d,self.n)
 def __truediv__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self*o.inv()
 def __rtruediv__(self,o):return Fr(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self.n==o.n and self.d==o.d
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  a,b=self,Fr(1)
  while n:
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b

def ubezout(a,b):
 # Complete QQ[t] inverse certificate, including every conjugate.
 r0,r1=a,b
 s0,s1=U1,UZ
 t0,t1=UZ,U1
 while r1:
  q,r2=udiv(r0,r1)
  r0,r1=r1,r2
  s0,s1=s1,s0-q*s1
  t0,t1=t1,t0-q*t1
 if r0:
  lc=r0[int(r0.degree())]
  r0,s0,t0=r0/lc,s0/lc,t0/lc
 assert r0==s0*a+t0*b
 return r0,s0,t0

MOD=None
class K:
 __slots__=('n',)
 def __init__(self,n=0):
  if isinstance(n,K):self.n=n.n;return
  if MOD is None:raise RuntimeError('constant field not initialized')
  _,self.n=udiv(up(n),MOD)
  STAT['fieldCoefficientReductions']+=1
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
  if not self.n:raise ZeroDivisionError('zero complete constant-field element')
  g,s,tt=ubezout(self.n,MOD)
  assert g==U1
  out=K(s)
  assert self.n*out.n+MOD*(tt+uexact(s-out.n,MOD)*self.n)==U1
  STAT['wholeFieldInverses']+=1
  return out
 def __truediv__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self*o.inv()
 def __rtruediv__(self,o):return K(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self.n==o.n
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  a,b=self,K(1)
  while n:
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b

# Ordinary polynomial Euclid in X.  CO is Fr or the entire field K.
CO=Fr
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pzero():return []
def pone():return [CO(1)]
def pa(a,b):
 c=[CO(0) for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):c[i]=c[i]+x
 for i,x in enumerate(b):c[i]=c[i]+x
 return trim(c)
def pn(a):return [-x for x in a]
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
 if not a or not b:return []
 c=[CO(0) for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  if not x:continue
  for j,y in enumerate(b):
   if y:c[i+j]=c[i+j]+x*y
 return trim(c)
def pc(a,c):return trim([x*c for x in a])
def ppow(a,n):
 b=pone()
 while n:
  tick()
  if n&1:b=pm(b,a)
  n//=2
  if n:a=pm(a,a)
 return b
def pdiv(a,b):
 tick()
 a,b=trim(a),trim(b)
 if not b:raise ZeroDivisionError('zero X polynomial divisor')
 q=[CO(0) for _ in range(max(0,len(a)-len(b)+1))]
 r=list(a)
 while len(r)>=len(b):
  tick()
  j=len(r)-len(b)
  v=r[-1]/b[-1]
  q[j]=q[j]+v
  for i,x in enumerate(b):r[i+j]=r[i+j]-v*x
  r=trim(r)
 assert trim(pa(pm(q,b),r))==a
 STAT['XDivisions']+=1
 return trim(q),r
def xpoly(p):return trim([CO(c) for c in xcoeffs(p)])
def sumproducts(tags,polys):
 out=[]
 for a,b in zip(tags,polys):out=pa(out,pm(a,b))
 return out
def pbezout(a,b):
 r0,r1=trim(a),trim(b)
 s0,s1=pone(),[]
 t0,t1=[],pone()
 while r1:
  q,r2=pdiv(r0,r1)
  r0,r1=r1,r2
  s0,s1=s1,ps(s0,pm(q,s1))
  t0,t1=t1,ps(t0,pm(q,t1))
 if r0:
  ilc=r0[-1].inv()
  r0,s0,t0=pc(r0,ilc),pc(s0,ilc),pc(t0,ilc)
 assert trim(pa(pm(s0,a),pm(t0,b)))==r0
 STAT['twoSourceBezoutReturns']+=1
 return r0,s0,t0
def joint_four(polys,where):
 g=[]
 tags=[[] for _ in range(4)]
 for i,f in enumerate(polys):
  gg,s,b=pbezout(g,f)
  tags=[pm(s,z) for z in tags]
  tags[i]=pa(tags[i],b)
  g=gg
  assert sumproducts(tags,polys)==g
  STAT['fourSourceReturns']+=1
  say('fixed-four-source-gcd-prefix',scope=where,sourceIndex=i,
      sourceLabel=LABELS[i],inputXDegree=len(f)-1,gcdXDegree=len(g)-1,
      completeFourSourceIdentity=True)
 return g,tags
def target_for(g,wp):
 if not g:return None,None,None
 power=0 if len(g)==1 else len(g)-1
 target=pone() if not power else ppow(wp,power)
 q,r=pdiv(target,g)
 if r:return power,target,None
 assert pm(q,g)==target
 return power,target,q
def cleared_generic(p,den):
 ans=ZERO
 for i,a in enumerate(p):
  if a:ans=ans+raw_u(uexact(a.n*den,a.d))*X**i
 return ans
def lift_field(p):
 ans=ZERO
 for i,a in enumerate(p):
  if a:ans=ans+raw_u(a.n)*X**i
 return ans

# All four complete sources above precede the first generic gcd.
POLYS=[xpoly(p) for p in RAW]
WGEN=xpoly(W0)
g,gtags=joint_four(POLYS,'QQ(t)[X]')
power,target,multiple=target_for(g,WGEN)
if multiple is None:
 say('generic-target-not-returned',
     gcdXDegree=len(g)-1,attemptedUnitPower=power,
     allFourSourcesReturned=True,genericScopeRetained=True,
     noPureParameterCoverClaimed=True,noFactorOrFieldStageStarted=True)
 sys.exit(0)
tags=[pm(multiple,z) for z in gtags]
assert sumproducts(tags,POLYS)==target
DEN=U1
for tag in tags:
 for a in tag:
  if a:DEN=ulcm(DEN,a.d)
ORD=[cleared_generic(tag,DEN) for tag in tags]
literal=W0**power
assert raw_u(DEN)*literal==sum((ORD[i]*RAW[i] for i in range(4)),ZERO)
STAT['finalOrdinaryReturns']+=1
# Only a common PURE-t factor of the actual denominator and all four actual
# multipliers may be cancelled.  No unreturned intermediate denominator
# defines the exceptional cover.
COMMON=DEN
for z in ORD:
 for zc in xcoeffs(z):
  COMMON=ugcd(COMMON,zc)
  if int(COMMON.degree())==0:break
 if int(COMMON.degree())==0:break
if not COMMON:raise AssertionError('zero terminal common factor')
DEN=uexact(DEN,COMMON)
ORD=[exact_raw(z,raw_u(COMMON)) for z in ORD]
lc=DEN[int(DEN.degree())]
DEN=DEN/lc
ORD=[z/fmpq(lc) for z in ORD]
assert raw_u(DEN)*literal==sum((ORD[i]*RAW[i] for i in range(4)),ZERO)
STAT['finalOrdinaryReturns']+=1
say('generic-complete-ordinary-four-original-return',
    genericGCDXDegree=len(g)-1,targetUnitPower=power,
    literalTarget=profile(literal),actualPureTDenominator=uprofile(DEN),
    commonPureTFactor=uprofile(COMMON),
    finalMultipliers=[profile(z) for z in ORD],
    allFourOriginalPolynomialErrorsZero=True,
    noXDependentDenominator=True,unknownParameterZerosRetained=True)

# A constant denominator already closes the complete named scope.
if int(DEN.degree())==0:
 say('complete-named-balanced-condition-excluded',
     returnedGenericUnitPower=power,parameterCoverDegree=0,
     factors=[],closedFields=[],retainedFields=[],
     ordinaryFourOriginalReturnComplete=True,
     noFullDegreeFourOrISPClaim=True)
 sys.exit(0)

tick()
content,factors=DEN.factor()
FACTORS=[(f/f[int(f.degree())],int(e)) for f,e in factors]
FACTORS.sort(key=lambda fe:(int(fe[0].degree()),
                           tuple(str(fe[0][j]) for j in range(int(fe[0].degree())+1))))
product=fmpq_poly([content])
for f,e in factors:product=product*f**int(e)
assert product==DEN
# Recompute the unit content after monic normalization of every factor.
MONICPRODUCT=U1
for f,e in FACTORS:MONICPRODUCT=MONICPRODUCT*f**e
factorContent=DEN[int(DEN.degree())]/MONICPRODUCT[int(MONICPRODUCT.degree())]
assert DEN==factorContent*MONICPRODUCT
say('entire-QQ-pure-t-factorization',
    cover=uprofile(DEN),content=str(factorContent),
    factors=[{'index':i,'multiplicity':e,**uprofile(f)} for i,(f,e) in enumerate(FACTORS)],
    productReturned=True,allFactorsAndMultiplicitiesPreserved=True,
    noEmbeddingOrXRootSelected=True)

CLOSED=[]
RETAINED=[]
CERTIFICATES=[]
GLOBAL_POWER=power
pure_paid=UT*(U1-3*UT**2)
for fi,(phi,multiplicity) in enumerate(FACTORS):
 tick()
 MOD=phi
 CO=K
 STAT['formedConstantFields']+=1
 fp=[xpoly(p) for p in RAW]
 fw=xpoly(W0)
 paidq,paidr=udiv(pure_paid,phi)
 say('whole-constant-field-input',
     fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
     modulus=uprofile(phi),allFourXDegrees=[len(p)-1 for p in fp],
     originalUnitXDegree=len(fw)-1,
     dividesPureOldUnit=not bool(paidr),
     wholeFieldAllConjugates=True,allXRootsAndMultiplicitiesPreserved=True)
 if not fw:
  # W0 is the literal old unit, not merely a field representative.
  quotient,remainder=ordinary_div(W0,raw_u(phi))
  assert not remainder and W0==raw_u(phi)*quotient
  STAT['finalOrdinaryReturns']+=1
  CLOSED.append(fi)
  CERTIFICATES.append({'phi':phi,'multiplicity':multiplicity,
                       'power':1,'tags':[ZERO]*4,'quotient':quotient})
  GLOBAL_POWER+=multiplicity
  say('whole-field-literal-old-unit-zero-return',
      fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
      literalTarget=profile(W0),unitPower=1,
      finalMultipliers=[profile(ZERO) for _ in range(4)],
      phiMultiplier=profile(quotient),
      ordinaryFourOriginalPlusPhiErrorZero=True)
  continue
 fg,ftags=joint_four(fp,'whole-field-'+str(fi))
 fpower,ftarget,fmultiple=target_for(fg,fw)
 if fmultiple is None:
  RETAINED.append(fi)
  say('whole-field-retained',
      fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
      gcdXDegree=len(fg)-1,attemptedUnitPower=fpower,
      reason='all-four-zero' if not fg else 'unpaid-gcd-factor',
      noXRootSelected=True,noFurtherTargetOrAlgorithmAttempted=True)
  continue
 mtags=[pm(fmultiple,z) for z in ftags]
 assert sumproducts(mtags,fp)==ftarget
 lifted=[lift_field(z) for z in mtags]
 # The target is the complete raw W0^power, never lift_field(ftarget).
 literalTarget=W0**fpower
 assert xpoly(literalTarget)==ftarget
 difference=literalTarget-sum((lifted[i]*RAW[i] for i in range(4)),ZERO)
 phiq,phir=ordinary_div(difference,raw_u(phi))
 assert not phir
 assert literalTarget==sum((lifted[i]*RAW[i] for i in range(4)),ZERO)+raw_u(phi)*phiq
 STAT['finalOrdinaryReturns']+=1
 CLOSED.append(fi)
 CERTIFICATES.append({'phi':phi,'multiplicity':multiplicity,
                      'power':fpower,'tags':lifted,'quotient':phiq})
 GLOBAL_POWER+=multiplicity*fpower
 say('whole-field-complete-ordinary-four-plus-phi-return',
     fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
     gcdXDegree=len(fg)-1,unitPower=fpower,
     literalTarget=profile(literalTarget),
     finalMultipliers=[profile(z) for z in lifted],
     phiMultiplier=profile(phiq),
     ordinaryFourOriginalPlusPhiErrorZero=True,
     noNormOfOriginalUnitInverted=True)

if RETAINED:
 say('complete-fixed-input-with-retained-fields',
     parameterCover=uprofile(DEN),closedFields=CLOSED,
     retainedFields=RETAINED,
     retainedFactorProfiles=[{'index':i,'multiplicity':FACTORS[i][1],
                             **uprofile(FACTORS[i][0])} for i in RETAINED],
     completeNamedScopeExcluded=False,
     noUnreturnedFieldOrAdditionalInputClaim=True)
else:
 assert len(CERTIFICATES)==len(FACTORS)
 # Each verified certificate is W0^r=I+phi*B in the ORDINARY raw ring.
 # Multiply it with its ORIGINAL factor multiplicity.  With
 # DEN=kappa*product(phi^e) and DEN*W0^power in I, this defines a finite
 # multiplication DAG for kappa*W0^GLOBAL_POWER in I.  No CRT, radical
 # assumption, root selection, or recomputation of a closed fiber is used.
 say('complete-named-balanced-condition-excluded',
     parameterCover=uprofile(DEN),closedFields=CLOSED,retainedFields=[],
     multiplicities=[e for _,e in FACTORS],
     globalLiteralOldUnitPower=GLOBAL_POWER,
     globalNonzeroRationalMultiplier=str(factorContent),
     globalProductDAGDefinedFromVerifiedOrdinaryIdentities=True,
     globalExpandedMultipliersComputed=False,
     allPrimaryThicknessPreserved=True,
     ordinaryFourOriginalScopeOnly=True,
     noFullDegreeFourOrISPClaim=True)
