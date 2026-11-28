#!/usr/bin/env python3
"""NEW correct Phi second NV head: actual beta=bN, with beta=0 retained.
Three ordinary monic rules, anchored in E2/true E1/complete N1, reduce
beta^2,beta*t,t^2 to 1,beta,t over the old paid weight ring[lambda].
These are ordinary returned remainders, NOT an assumed free algebra or
an assumed confluent rewriting system. Only FOUR new rows are reduced:
E3, COMPLETE NV, EBe, EBo. The two fixed NEW 3-by-3 column triples are
(E3,EBe,EBo) and (COMPLETE NV,EBe,EBo), both with lambda bound five.
All adjugate tags merge into SEVEN actual original equations before
ordinary numerator clearing and common multiplier cancellation.
No beta inverse, C37 localization, old d20 twenty-column computation,
old scalar cofactor, gcd of necessary scalars, factorization or prime.
Self-contained: one absolute 120-second /1-GiB input, outer135; no retry.
"""
import hashlib,json,resource,signal,time
from pathlib import Path
from flint import fmpq_mpoly_ctx
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={'exactPolynomialProducts':0,'oldPaidDenominatorChecks':0,
      'newBetaCoordinateReturns':0,'newTrueGramReturns':0,
      'newRuleOriginalReturns':0,'newRuleSevenTagCoordinates':0,
      'newOrdinaryReductionSteps':0,'newOrdinaryReductionReturns':0,
      'newRemainderCoordinates':0,'newAdjugateCoordinates':0,
      'newSevenOriginalReturns':0,'finalDenominatorProducts':0,
      'finalCommonProducts':0,'finalOldPaidProducts':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','Q','lambda','beta','t'),'lex')
up,Qp,lp,bp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);d=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*5,
         'totalDegree':int(v.total_degree()) if v else -1,'terms':len(d),
         'sha256':hashlib.sha256(str(sorted(d.items())).encode()).hexdigest()}
def exact(a,b):
 q,r=divmod(a,b);assert not r and q*b==a
 STAT['exactPolynomialProducts']+=1;return q
class R:
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=poly(n);d=ONE if d is None else poly(d);assert d
  if not n:self.n=ZERO;self.d=ONE;return
  if reduce:
   g=n.gcd(d);n=exact(n,g);d=exact(d,g)
  lc=d.coefficient(0);self.n=n/lc;self.d=d/lc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return R(-self.n,self.d,False)
 def __add__(self,v):
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=exact(self.d,g);b=exact(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  v=R(v)
  if not self or not v:return R()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return R(exact(self.n,g)*exact(v.n,h),
           exact(self.d,h)*exact(v.d,g),False)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);assert v;return self*R(v.d,v.n,False)
 def __rtruediv__(self,v):return R(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n,False)
 def __eq__(self,v):
  v=R(v);return self.n*v.d==v.n*self.d
def rp(v):
 v=R(v);return {'numerator':pp(v.n),'denominator':pp(v.d)}
def sumR(values):return sum(values,R())
def weight(p):return all(not any(map(int,e[2:])) for e in p.to_dict())
paid_seen=set()
def oldpaid(v):
 v=R(v);assert weight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  d=v.d
  while int(d.total_degree())>0:
   tick();g=d.gcd(PAID)
   if int(g.total_degree())==0:break
   d=exact(d,g)
  assert d and int(d.total_degree())==0,('unpaid denominator',pp(d))
  paid_seen.add(key);STAT['oldPaidDenominatorChecks']+=1
 return v
def geo(v):
 v=oldpaid(v)
 return max((sum(map(int,e[2:])) for e in v.n.to_dict()),default=-1)
def only_lambda(v):
 v=oldpaid(v);assert all(not any(map(int,e[3:])) for e in v.n.to_dict())
 return max((int(e[2]) for e in v.n.to_dict()),default=-1)
def split_bt(v):
 v=oldpaid(v);groups={}
 for ex,cc in v.n.to_dict().items():
  ij=(int(ex[3]),int(ex[4]));ee=(int(ex[0]),int(ex[1]),int(ex[2]),0,0)
  groups.setdefault(ij,{})[ee]=cc
 return {ij:R(ctx.from_dict(dd),v.d) for ij,dd in groups.items()}
def at_bt(v,i,j):return split_bt(v).get((i,j),R())

u,Q,lam,beta,t=map(R,(up,Qp,lp,bp,tp))
s=u-1;delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
Lp=Qp-2*(up-1)*(up-2);Mnp=2*up*Lp-Lp*Lp-up*up*Qp
M=R(Mnp)/Q;bc=M/(4*delta);a0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
# All factors are already paid on the stated physical Phi / second-head
# chart. 3Q-2L is the B2 ell=3/2 exclusion; J is old whole true A0.
# C37 is deliberately NOT inverted: its complete zero curve is included.
PAID=Qp*(Qp-1)*(up-1)*(Qp+4*(up-1))*Lp*Mnp*(up*Qp-Lp)*(3*Qp-2*Lp)*(Qp-4*(up-1)**2)

# Actual beta=bN affine coordinates, with beta arbitrary and beta=0 kept.
f=u-u/(2*ell)+(2*Q*m/J)*lam-delta*beta/(s*ell*J)
Er=(P02*lam+4*s*s*f+s*T0)/Q
T=T0*Er/P02-ell
sigma=(ell*(lam-R(3)/2)-T)/m
w=lam-1-T;V=f-Er+bc*t;A1=2*f-2*V+2*bc*t
W1=T0/2+2*u*f;V2=2*u-ell*Q
x=(theta*V-m*W1)/M;y=(ell*W1-u*V)/M
x0=x-theta*t/(4*delta);y0=y+u*t/(4*delta)
cBeta=ell*ell*J*Q*Q*m/(2*delta*T0)
COORD=[
 (J*(f-u+u/(2*ell)),2*Q*m*lam-delta*beta/(s*ell)),
 (lam,(J*f-Q*V+bc*Q*t-s*T0)/P02),
 (T,-ell+T0*(f-V+bc*t)/P02),
 (ell*(3-2*lam)+2*T+2*m*sigma,R()),
 (A1,2*Er),
 (4*bc*(W1-x0-delta*y0-2*s*s),beta),
 (at_bt(sigma,1,0),1/cBeta)]
for left,right in COORD:
 assert left==right;STAT['newBetaCoordinateReturns']+=1
for value in [f,Er,T,sigma,w,V,A1,W1,x,y,x0,y0,cBeta,1/cBeta]:
 oldpaid(value)
for value in [f,Er,T,sigma,w,V,A1,W1,x,y,x0,y0]:assert geo(value)<=1
assert weight(cBeta.n) and weight(cBeta.d)
say('new_true_beta_coordinate_with_entire_beta_zero_retained',
    coordinateProfiles={name:rp(v) for name,v in
      [('f',f),('E',Er),('T',T),('sigma',sigma),('bN',beta)]},
    betaSigmaDerivative=rp(cBeta),paidWeightSupport=pp(PAID),
    noC37Localization=True,noGeometryHeadInverse=True,statistics=STAT)

# Full true dual-germ Gram. No compact mean1 and no replacement norm.
class E:
 def __init__(self,a=0,b=0):
  if isinstance(a,E):self.a=a.a;self.b=a.b;return
  self.a=R(a);self.b=R(b)
 def __bool__(self):return bool(self.a) or bool(self.b)
 def __neg__(self):return E(-self.a,-self.b)
 def __add__(self,v):
  v=E(v);return E(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __sub__(self,v):return self+-E(v)
 def __rsub__(self,v):return E(v)+-self
 def __mul__(self,v):
  v=E(v);return E(self.a*v.a+delta*self.b*v.b,self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);return E(self.a/v,self.b/v)
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=E(1)
  for _ in range(n):out=out*self
  return out
 def __eq__(self,v):
  v=E(v);return self.a==v.a and self.b==v.b
 def conj(self):return E(self.a,-self.b)
bw=E(ell/2,m/(2*delta));cw=bw.conj();aw=E(a0)
p=E(1,1);q=p.conj();X=E(x,y);Y=X.conj()
rB=X-aw*p-cw*E(t);rC=Y-aw*q-bw*E(t)
rows=[[E(),E(),p,q],[E(),E(A1),rB,rC],
      [p,rB,E(),E(t)],[q,rC,E(t),E()]]
one=[E(1),E(),E(1),E(1)]
def va(v,w):return [v[i]+w[i] for i in range(4)]
def vs(a,v):return [a*x for x in v]
def vm(v,w):return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tr(v):return aw*v[0]+v[1]+bw*v[2]+cw*v[3]
def DK(v):return [tr(vm(row,v)) for row in rows]
d=DK(one);F2=tr(d);Kd=DK(d)
def N4(v):
 vv=vm(v,v);tv=tr(v)
 return 2*tr(vm(d,vv))-F2*tr(vv)-4*tv*tr(vm(d,v))+2*F2*tv*tv+tr(vm(v,DK(v)))
def center(v):return va(v,vs(-tr(v),one))
def mean(j):
 sq=2*tr(vm(rows[0],rows[1])) if j==1 else tr(vm(rows[j],rows[j]))
 return sq-2*Kd[j]-2*vm(d,d)[j]+2*F2*d[j]
E1e=mean(1);EB=mean(2);EC=mean(3)
assert not E1e.b and EC==EB.conj()
E1=E1e.a;EBe=EB.a;EBo=EB.b
E0=2*W1-T0-4*u*f
cv0,cv1=center(rows[0]),center(rows[1])
Pjet=3*tr(vm(vm(cv0,cv0),cv1))
assert F2==E(2*f) and not E0
assert N4(rows[0])==E(2*lam*P02)
assert Pjet==E(3*w*P02)
N1e=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1e.b;N1=N1e.a
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
a=lam-R(3)/2;h=E(lam-R(1)/2,-sigma);k=h.conj()
vphys=[E(1),E(w),h,k]
E2e=bw*(h-1)**2+cw*(k-1)**2-E(A2)
E3e=bw*(h-1)**3+cw*(k-1)**3-E(B3)
NVe=N4(vphys)
assert not E2e.b and not E3e.b and not NVe.b
E2,E3,NV=E2e.a,E3e.a,NVe.a
assert E2==ell*a*a-2*m*a*sigma+ell*delta*sigma*sigma-A2
assert E3==ell*a**3-3*m*a*a*sigma+3*ell*delta*a*sigma*sigma-m*delta*sigma**3-B3
NVcompact=(2*(-(lam*lam+lam-R(3)/4-delta*sigma*sigma)*f
             +(a*a-delta*sigma*sigma)*Er-w*(u*a+theta*sigma))-2*f*E2)
assert NV==NVcompact and all(int(ex[4])==0 for ex in NV.n.to_dict())
STAT['newTrueGramReturns']+=14
RAW=[oldpaid(v) for v in [E2,E1,N1,E3,NV,EBe,EBo]]
LABELS=['E2','true_E1','complete_N1','E3','complete_NV','EBe','EBo']
RAW_NUM=[v.n for v in RAW]
for oi,bound in enumerate([2,2,2,3,3,2,2]):assert geo(RAW[oi])<=bound
say('seven_same_point_true_originals_in_beta_coordinates',
    originalLabels=LABELS,originalProfiles=[rp(v) for v in RAW],
    fullNVIndependentOfT=True,trueDualSquareUsed=True,statistics=STAT)

def zero_tag():return [R() for _ in RAW]
def unit_tag(i):
 out=zero_tag();out[i]=R(1);return out
def tscale(tag,c):return [c*v for v in tag]
def tadd(a,b):return [x+y for x,y in zip(a,b)]
def tsub(a,b):return [x-y for x,y in zip(a,b)]
def raw_return(value,tags,stat):
 assert value==sumR(c*v for c,v in zip(tags,RAW))
 STAT[stat]+=1

# Three ordinary monic rules. They are triangular combinations of the
# first THREE original equations, not a Groebner-basis assumption.
aBB=at_bt(E2,2,0)
assert aBB==ell*delta/(cBeta*cBeta) and weight(aBB.n)
oldpaid(1/aBB)
qBB=E2/aBB;tagBB=tscale(unit_tag(0),1/aBB)
Nbar=N1-2*s*E1;aN=Nbar-beta*t
assert all(int(ex[4])==0 for ex in aN.n.to_dict())
assert geo(aN)<=2 and at_bt(Nbar,1,1)==1
ABB=at_bt(aN,2,0);assert weight(ABB.n)
qBT=Nbar-ABB*qBB
tagBT=tsub(tsub(unit_tag(2),tscale(unit_tag(1),2*s)),tscale(tagBB,ABB))
aE=-bc*ell*Q/(2*delta)
assert at_bt(E1,0,2)==aE;oldpaid(1/aE)
qE=E1/aE;dBB=at_bt(qE,2,0);dBT=at_bt(qE,1,1)
assert weight(dBB.n) and weight(dBT.n)
qTT=qE-dBB*qBB-dBT*qBT
tagTT=tsub(tsub(tscale(unit_tag(1),1/aE),tscale(tagBB,dBB)),tscale(tagBT,dBT))
RULES=[qBB,qBT,qTT];RULE_TAGS=[tagBB,tagBT,tagTT]
LEADS=[(2,0),(1,1),(0,2)]
for rule,tag,lead in zip(RULES,RULE_TAGS,LEADS):
 oldpaid(rule);assert geo(rule)<=2
 assert at_bt(rule,*lead)==1
 assert all(i+j<=1 for i,j in split_bt(rule-beta**lead[0]*t**lead[1]))
 for value in tag:oldpaid(value)
 raw_return(rule,tag,'newRuleOriginalReturns')
 STAT['newRuleSevenTagCoordinates']+=len(tag)
# Reverse identities give equality of the first-three original ideals.
assert E2==aBB*qBB
assert E1==aE*(qTT+dBB*qBB+dBT*qBT)
assert N1==qBT+ABB*qBB+2*s*E1
STAT['newRuleOriginalReturns']+=3
say('three_new_ordinary_monic_beta_t_rules',
    ruleLeadingMonomials=['beta^2','beta*t','t^2'],
    ruleProfiles=[rp(v) for v in RULES],
    sevenOriginalTags=[[rp(v) for v in tag] for tag in RULE_TAGS],
    exactFirstThreeIdealChange=True,freeThreeGeneratorClaim=False,
    confluenceClaim=False,noBetaInverse=True,statistics=STAT)

def ordinary_reduce(value):
 # Select maximal (beta+t total degree,beta degree,t degree), then
 # beta^2 before beta*t before t^2. Each step lowers beta+t degree.
 original=value;rem=value;quot=[R(),R(),R()]
 while True:
  tick();groups=split_bt(rem)
  bad=[(i+j,i,j) for i,j in groups if i+j>=2]
  if not bad:break
  _,i,j=max(bad);coef=groups[(i,j)]
  if i>=2:ri=0;di,dj=i-2,j
  elif i and j:ri=1;di,dj=i-1,j-1
  else:ri=2;di,dj=0,j-2
  multiplier=coef*beta**di*t**dj
  rem-=multiplier*RULES[ri];quot[ri]+=multiplier
  STAT['newOrdinaryReductionSteps']+=1
 tags=zero_tag()
 for qi,tag in zip(quot,RULE_TAGS):tags=tadd(tags,tscale(tag,qi))
 assert original==rem+sumR(qi*rr for qi,rr in zip(quot,RULES))
 assert original==rem+sumR(c*v for c,v in zip(tags,RAW))
 groups=split_bt(rem);assert all(i+j<=1 for i,j in groups)
 cc=[groups.get((0,0),R()),groups.get((1,0),R()),groups.get((0,1),R())]
 assert rem==cc[0]+beta*cc[1]+t*cc[2]
 for value in cc+tags:oldpaid(value)
 STAT['newOrdinaryReductionReturns']+=2
 STAT['newRemainderCoordinates']+=3
 return cc,tags

# Exactly four NEW original rows; no basis multiples or old d20 columns.
REDUCED={};TRACES={}
for oi,bound in [(3,3),(4,3),(5,2),(6,2)]:
 tick();cc,tags=ordinary_reduce(RAW[oi])
 for v,shift in zip(cc,[0,1,1]):assert only_lambda(v)<=bound-shift
 REDUCED[oi]=cc;TRACES[oi]=tags
 say('new_ordinary_three_coordinate_original_row',originalIndex=oi,
     originalLabel=LABELS[oi],lambdaDegrees=[only_lambda(v) for v in cc],
     threeCoordinateProfiles=[rp(v) for v in cc],
     sevenOriginalTraceProfiles=[rp(v) for v in tags],statistics=STAT)

def det2(a,b,c,d):return a*d-b*c
FIXED=[('E3_EBe_EBo',(3,5,6)),('completeNV_EBe_EBo',(4,5,6))]
OUTCOMES=[]
for name,indices in FIXED:
 tick();mat=[[REDUCED[j][i] for j in indices] for i in range(3)]
 omega=[]
 for j in range(3):
  rest=[k for k in range(3) if k!=j]
  omega.append(((-1)**j)*det2(mat[1][rest[0]],mat[1][rest[1]],
                            mat[2][rest[0]],mat[2][rest[1]]))
 target=sumR(mat[0][j]*omega[j] for j in range(3))
 for i in range(3):
  assert sumR(mat[i][j]*omega[j] for j in range(3))==(target if i==0 else R())
  STAT['newAdjugateCoordinates']+=1
 assert only_lambda(target)<=5
 merged=zero_tag()
 for oi,om in zip(indices,omega):
  merged[oi]+=om
  merged=tsub(merged,tscale(TRACES[oi],om))
 for value in merged+[target]:oldpaid(value)
 raw_return(target,merged,'newSevenOriginalReturns')
 # Convert to SEVEN ordinary original polynomial NUMERATORS first.
 numerator_mult=[coeff/R(raw.d) for coeff,raw in zip(merged,RAW)]
 for value in numerator_mult:oldpaid(value)
 denominator=ONE
 for value in numerator_mult+[target]:
  denominator=exact(denominator,denominator.gcd(value.d))*value.d
 denominator=denominator/denominator.coefficient(0)
 ordinary=[v.n*exact(denominator,v.d) for v in numerator_mult]
 scalar=target.n*exact(denominator,target.d)
 assert scalar==sum((v*r for v,r in zip(ordinary,RAW_NUM)),ZERO)
 STAT['newSevenOriginalReturns']+=1
 STAT['finalDenominatorProducts']+=8
 # Only the common factor of ALL SEVEN actual multipliers is canceled.
 # Exact target division and the full identity are returned afterward.
 common=ZERO
 for v in ordinary:common=common.gcd(v)
 if not common:common=ONE
 common=common/common.coefficient(0)
 scalar=exact(scalar,common);ordinary=[exact(v,common) for v in ordinary]
 assert scalar==sum((v*r for v,r in zip(ordinary,RAW_NUM)),ZERO)
 STAT['newSevenOriginalReturns']+=1
 STAT['finalCommonProducts']+=8
 assert all(not any(map(int,ex[3:])) for ex in scalar.to_dict())
 assert only_lambda(R(scalar))<=5
 say('new_fixed_three_column_seven_original_common_cancellation',
     name=name,originalIndices=list(indices),lambdaDegreeBound=5,
     originalLambdaDegree=only_lambda(target),targetBeforeClearing=rp(target),
     actualAdjugateMultiplierProfiles=[rp(v) for v in omega],
     sevenMergedOriginalMultiplierProfiles=[rp(v) for v in merged],
     actualFinalDenominatorLCM=pp(denominator),
     commonAllSevenActualMultipliers=pp(common),
     ordinaryScalar=pp(scalar),ordinarySevenMultipliers=[pp(v) for v in ordinary],
     preservesEntireCommonZero=True,statistics=STAT)
 if not scalar:
  OUTCOMES.append({'name':name,'scalarZero':True,'excludesWholeNamedHead':False})
  continue
 # Remove only the already paid OLD weight factors from this new scalar.
 stripped=scalar;removed=ONE
 while int(stripped.total_degree())>0:
  tick();g=stripped.gcd(PAID)
  if int(g.total_degree())==0:break
  stripped=exact(stripped,g);removed*=g
 lc=stripped.coefficient(0);stripped=stripped/lc;removed*=lc
 assert stripped*removed==scalar
 STAT['finalOldPaidProducts']+=1
 final_num=[R(v,removed) for v in ordinary]
 final_raw=[v*R(raw.d) for v,raw in zip(final_num,RAW)]
 for value in final_num+final_raw:oldpaid(value)
 assert R(stripped)==sumR(v*R(r) for v,r in zip(final_num,RAW_NUM))
 raw_return(R(stripped),final_raw,'newSevenOriginalReturns')
 deg=only_lambda(R(stripped))
 head=R(ctx.from_dict({(int(ex[0]),int(ex[1]),0,0,0):cc
                      for ex,cc in stripped.to_dict().items() if int(ex[2])==deg}))
 assert weight(head.n) and head
 OUTCOMES.append({'name':name,'scalarZero':False,'lambdaDegree':deg,
                  'profile':pp(stripped),'excludesWholeNamedHead':int(stripped.total_degree())==0})
 say('new_fixed_original_necessary_scalar',name=name,
     lambdaDegree=deg,lambdaDegreeBound=5,scalar=pp(stripped),
     lambdaLeadingCoefficient=rp(head),removedOldPaidWeightProduct=pp(removed),
     finalSevenOriginalMultiplierProfiles=[rp(v) for v in final_raw],
     finalSevenNumeratorMultiplierProfiles=[rp(v) for v in final_num],
     allUnpaidScalarAndHeadZerosRetained=True,
     excludesWholeNamedHead=(int(stripped.total_degree())==0),
     noWholePhiExclusion=True,statistics=STAT)

say('completed_new_beta_three_rules_two_fixed_cofactors',outcomes=OUTCOMES,
    newOriginalRows=4,fixedCofactors=2,originalTags=7,
    noOldD20ColumnsOrScalarGoals=True,noScalarGcdOrFactorization=True,
    betaZeroAndC37ZeroRetained=True,freeOrConfluenceAssumption=False,
    noPhysicalDInverse=True,secondsBudget=120,memoryBudgetBytes=1024**3,
    sourceSha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    statistics=STAT)
