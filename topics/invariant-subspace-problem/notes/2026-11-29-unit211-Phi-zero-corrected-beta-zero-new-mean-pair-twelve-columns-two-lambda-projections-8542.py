#!/usr/bin/env python3
"""NEW beta=0 mean-pair input on the correct Phi second NV head.

The natural specialization uses a=-E2, b=-(N1-2(u-1)E1), q=E1/aE.
It does NOT regenerate the old three beta rules, old four-same-f gcd,
C37, old twenty columns, or either old lambda quintic/cofactor.
The free monic-t-quadratic environment gives twelve exact original
columns for a,b,E3,NV,EBe,EBo. Two NEW mean-pair scalars K and NB
feed the fixed-capacity lambda Sylvesters (a,K), sizes 2+3, and
(b,NB), sizes 2+4. All seven original multipliers are returned.
Only their actual common factor and old paid weight support can cancel.
No head, t, lambda, beta, C37 or D inverse. Zero determinants retained.
Self-contained unique 120-second / 1-GiB input, outer 135; no retries.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
      'naturalBetaZeroReturns':0,'seedDivisionReturns':0,
      'twelveOriginalColumns':0,'twelveColumnCoordinates':0,
      'reverseSevenReturns':0,'newMeanPairOriginalReturns':0,
      'bareissDivisions':0,'bareissProducts':0,
      'adjugateCoordinates':0,'lambdaPolynomialReturns':0,
      'sevenOriginalReturns':0,'finalDenominatorProducts':0,
      'finalCommonProducts':0,'finalPaidProducts':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','Q','lambda','t'),'lex')
up,Qp,lp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);dd=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*4,
         'totalDegree':int(v.total_degree()) if v else -1,
         'terms':len(dd),
         'sha256':hashlib.sha256(str(sorted(dd.items())).encode()).hexdigest()}
def exact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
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
def sumR(v):return sum(v,R())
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
  paid_seen.add(key);STAT['paidDenominatorChecks']+=1
 return v
def coeff_t(v):
 v=oldpaid(v);groups={}
 for ex,cc in v.n.to_dict().items():
  k=int(ex[3]);ee=(int(ex[0]),int(ex[1]),int(ex[2]),0)
  groups.setdefault(k,{})[ee]=cc
 return {k:R(ctx.from_dict(dd),v.d) for k,dd in groups.items()}
def at_t(v,k):return coeff_t(v).get(k,R())
def lambda_degree(v):
 v=oldpaid(v);assert all(int(e[3])==0 for e in v.n.to_dict())
 return max((int(e[2]) for e in v.n.to_dict()),default=-1)
def lambda_coeffs(p,bound):
 p=poly(p);groups={}
 for ex,cc in p.to_dict().items():
  assert int(ex[3])==0
  k=int(ex[2]);assert k<=bound
  ee=(int(ex[0]),int(ex[1]),0,0)
  groups.setdefault(k,{})[ee]=cc
 out=[ctx.from_dict(groups.get(k,{})) for k in range(bound+1)]
 assert sum((out[k]*lp**k for k in range(bound+1)),ZERO)==p
 return out
u,Q,lam,t=map(R,(up,Qp,lp,tp))
s=u-1;delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
Lp=Qp-2*(up-1)*(up-2);Mnp=2*up*Lp-Lp*Lp-up*up*Qp
M=R(Mnp)/Q;bc=M/(4*delta);aw0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
PAID=Qp*(Qp-1)*(up-1)*(Qp+4*(up-1))*Lp*Mnp*(up*Qp-Lp)*(3*Qp-2*Lp)*(Qp-4*(up-1)**2)

# Entire beta=0 affine chart; no old C37 coefficient definition needed.
f=u-u/(2*ell)+(2*Q*m/J)*lam
Er=(P02*lam+4*s*s*f+s*T0)/Q
T=T0*Er/P02-ell
sigma=(ell*(lam-R(3)/2)-T)/m
w=lam-1-T;V=f-Er+bc*t;A1=2*Er
W1=T0/2+2*u*f
x=(theta*V-m*W1)/M;y=(ell*W1-u*V)/M
for value in [f,Er,T,sigma,w,V,A1,W1,x,y]:oldpaid(value)

# True dual-germ multiplication, including the genuine d*d in mean1.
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
  v=E(v);return E(self.a*v.a+delta*self.b*v.b,
                 self.a*v.b+self.b*v.a)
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
bw=E(ell/2,m/(2*delta));cw=bw.conj();aw=E(aw0)
p=E(1,1);q=p.conj();X=E(x,y);Y=X.conj()
rB=X-aw*p-cw*E(t);rC=Y-aw*q-bw*E(t)
rows=[[E(),E(),p,q],[E(),E(A1),rB,rC],
      [p,rB,E(),E(t)],[q,rC,E(t),E()]]
one=[E(1),E(),E(1),E(1)]
def va(v,w):return [v[i]+w[i] for i in range(4)]
def vm(v,w):return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tr(v):return aw*v[0]+v[1]+bw*v[2]+cw*v[3]
def DK(v):return [tr(vm(row,v)) for row in rows]
d=DK(one);F2=tr(d);Kd=DK(d)
def N4(v):
 vv=vm(v,v);tv=tr(v)
 return 2*tr(vm(d,vv))-F2*tr(vv)-4*tv*tr(vm(d,v))+2*F2*tv*tv+tr(vm(v,DK(v)))
def mean(j):
 sq=2*tr(vm(rows[0],rows[1])) if j==1 else tr(vm(rows[j],rows[j]))
 return sq-2*Kd[j]-2*vm(d,d)[j]+2*F2*d[j]
E1e=mean(1);EB=mean(2);EC=mean(3)
assert not E1e.b and EC==EB.conj()
E1=E1e.a;EBe=EB.a;EBo=EB.b
N1e=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1e.b;N1=N1e.a
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
aa=lam-R(3)/2;h=E(lam-R(1)/2,-sigma);k=h.conj()
E2e=bw*(h-1)**2+cw*(k-1)**2-E(A2)
E3e=bw*(h-1)**3+cw*(k-1)**3-E(B3)
NVe=N4([E(1),E(w),h,k])
assert not E2e.b and not E3e.b and not NVe.b
E2,E3,NV=E2e.a,E3e.a,NVe.a
RAW=[oldpaid(v) for v in [E2,E1,N1,E3,NV,EBe,EBo]]
LABELS=['E2','true_E1','complete_N1','E3','complete_NV','EBe','EBo']
RAW_NUM=[v.n for v in RAW]
def ztag():return [R() for _ in RAW]
def unit_tag(i):
 out=ztag();out[i]=R(1);return out
def ts(tag,c):return [c*v for v in tag]
def ta(a,b):return [x+y for x,y in zip(a,b)]
def tm(a,b):return [x-y for x,y in zip(a,b)]
def raw_return(value,tag,key):
 assert value==sumR(c*v for c,v in zip(tag,RAW));STAT[key]+=1
def hat(v):return v[0]+v[1]*t

# Natural triangular representatives, deliberately not the old q1/q2/q3.
# a=-E2 is an old-unit multiple of old q1|beta=0.
# b=-(N1-2s E1) differs from MINUS old q2|beta=0 by an old-weight multiple of a.
a=-E2;b=-(N1-2*s*E1)
a_tag=ts(unit_tag(0),R(-1))
b_tag=ta(ts(unit_tag(1),2*s),ts(unit_tag(2),R(-1)))
assert lambda_degree(a)<=2 and lambda_degree(b)<=2
aE=-bc*ell*Q/(2*delta);oldpaid(1/aE)
qt=E1/aE;qt_tag=ts(unit_tag(1),1/aE)
assert at_t(qt,2)==1 and all(j<=2 for j in coeff_t(qt))
c0=-at_t(qt,0);c2=-at_t(qt,1)
assert lambda_degree(c0)<=2 and lambda_degree(c2)<=1
assert qt==t*t-c2*t-c0
for val,tag in [(a,a_tag),(b,b_tag),(qt,qt_tag)]:
 raw_return(val,tag,'naturalBetaZeroReturns')
say('new_beta_zero_natural_original_representatives',
    originalLabels=LABELS,
    originalProfiles=[rp(v) for v in RAW],
    aProfile=rp(a),bProfile=rp(b),monicTProfile=rp(qt),
    paidWeightSupport=pp(PAID),noOldThreeRules=True,
    noC37Regeneration=True,statistics=STAT)

def div_qt(value):
 rem=oldpaid(value);quot=R()
 while rem:
  cs=coeff_t(rem);dd=max(cs)
  if dd<2:break
  tick();term=cs[dd]*t**(dd-2)
  rem=rem-term*qt;quot=quot+term
 assert value==rem+quot*qt
 STAT['seedDivisionReturns']+=1
 return [at_t(rem,0),at_t(rem,1)],quot
SEEDS=[a,b,E3,NV,EBe,EBo]
SEED_TAGS=[a_tag,b_tag,unit_tag(3),unit_tag(4),unit_tag(5),unit_tag(6)]
REM=[];RTAG=[];QUOT=[];COLUMNS=[];COLUMN_TAGS=[]
for i,(value,tag) in enumerate(zip(SEEDS,SEED_TAGS)):
 vec,quot=div_qt(value)
 newtag=tm(tag,ts(qt_tag,quot))
 raw_return(hat(vec),newtag,'twelveOriginalColumns')
 if i<4:assert not vec[1] and not quot
 assert lambda_degree(vec[0])<=[2,2,3,3,2,2][i]
 assert lambda_degree(vec[1])<=([-1]*4+[1,1])[i]
 REM.append(vec);RTAG.append(newtag);QUOT.append(quot)
 mult=[c0*vec[1],vec[0]+c2*vec[1]]
 multtag=tm(ts(newtag,t),ts(qt_tag,vec[1]))
 assert hat(mult)==t*hat(vec)-vec[1]*qt
 raw_return(hat(mult),multtag,'twelveOriginalColumns')
 COLUMNS.extend([vec,mult]);COLUMN_TAGS.extend([newtag,multtag])
 for col in [vec,mult]:
  for value0 in col:oldpaid(value0);STAT['twelveColumnCoordinates']+=1
 for value0 in newtag+multtag:oldpaid(value0)
# Reverse identities: all seven originals lie in q and the six seed rows.
REVERSE=[(-hat(REM[0]),E2),
         (aE*qt,E1),
         (2*s*aE*qt-hat(REM[1]),N1),
         (hat(REM[2])+QUOT[2]*qt,E3),
         (hat(REM[3])+QUOT[3]*qt,NV),
         (hat(REM[4])+QUOT[4]*qt,EBe),
         (hat(REM[5])+QUOT[5]*qt,EBo)]
for left,right in REVERSE:
 assert left==right;STAT['reverseSevenReturns']+=1
assert len(COLUMNS)==12 and len(COLUMN_TAGS)==12
say('new_free_two_generator_twelve_column_exact_original_presentation',
    seedLabels=['a','b','E3','complete_NV','EBe','EBo'],
    seedCoordinateLambdaDegrees=[[lambda_degree(x) for x in v] for v in REM],
    columnProfiles=[[rp(x) for x in v] for v in COLUMNS],
    fullTHeadZeroFibersRetained=True,statistics=STAT)

# New mean pair only. No old E2/aN gcd or moment-only projection.
p5,h5=REM[4];p6,h6=REM[5]
K=p5*h6-p6*h5
NB=p5*p5+c2*p5*h5-c0*h5*h5
K_tag=tm(ts(RTAG[4],h6),ts(RTAG[5],h5))
NB_tag=ta(ts(RTAG[4],p5+c2*h5-h5*t),ts(qt_tag,h5*h5))
assert lambda_degree(K)<=3 and lambda_degree(NB)<=4
raw_return(K,K_tag,'newMeanPairOriginalReturns')
raw_return(NB,NB_tag,'newMeanPairOriginalReturns')
for value in K_tag+NB_tag:oldpaid(value)
say('two_new_mean_pair_scalars_before_fixed_lambda_projections',
    crossProfile=rp(K),meanBNormProfile=rp(NB),
    crossLambdaCapacity=3,normLambdaCapacity=4,
    crossOriginalTags=[rp(x) for x in K_tag],
    normOriginalTags=[rp(x) for x in NB_tag],
    noHeadInversion=True,statistics=STAT)

def det_ff(matrix):
 n=len(matrix);assert all(len(row)==n for row in matrix)
 if not n:return ONE
 work=[row[:] for row in matrix];previous=ONE;sign=1
 for k in range(n-1):
  tick();pivot=next((i for i in range(k,n) if work[i][k]),None)
  if pivot is None:return ZERO
  if pivot!=k:work[k],work[pivot]=work[pivot],work[k];sign=-sign
  pv=work[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    num=pv*work[i][j]-work[i][k]*work[k][j]
    STAT['bareissProducts']+=2
    work[i][j]=exact(num,previous);STAT['bareissDivisions']+=1
   work[i][k]=ZERO
  previous=pv
 return sign*work[-1][-1]
def sylvester_columns(P,mcap,Q0,ncap):
 ac=lambda_coeffs(P,mcap);bc0=lambda_coeffs(Q0,ncap);n=mcap+ncap
 cols=[]
 for j in range(ncap):cols.append([ac[i-j] if 0<=i-j<=mcap else ZERO for i in range(n)])
 for j in range(mcap):cols.append([bc0[i-j] if 0<=i-j<=ncap else ZERO for i in range(n)])
 return [[cols[j][i] for j in range(n)] for i in range(n)]
def first_adjugate(M0):
 n=len(M0);cof=[]
 for j in range(n):
  tick();minor=[[M0[i][k] for k in range(n) if k!=j] for i in range(1,n)]
  cof.append((-1 if j%2 else 1)*det_ff(minor))
 determinant=sum((M0[0][j]*cof[j] for j in range(n)),ZERO)
 for i in range(n):
  returned=sum((M0[i][j]*cof[j] for j in range(n)),ZERO)
  assert returned==(determinant if i==0 else ZERO)
  STAT['adjugateCoordinates']+=1
 return determinant,cof
def clear_seven(name,target,tags):
 raw_return(R(target),tags,'sevenOriginalReturns')
 # RAW_i = numerator_i / denominator_i; transport to ordinary numerators.
 omega=[oldpaid(v/RAW[i].d) for i,v in enumerate(tags)]
 den=ONE
 for value in omega:
  g=den.gcd(value.d);den=exact(den,g)*value.d
 assert weight(den)
 nums=[exact(den,value.d)*value.n for value in omega]
 lhs=den*target
 assert lhs==sum((v*f0 for v,f0 in zip(nums,RAW_NUM)),ZERO)
 STAT['sevenOriginalReturns']+=1
 STAT['finalDenominatorProducts']+=7
 if not target:
  say('new_fixed_projection_zero_retained',name=name,
      determinant=pp(target),terminalDenominator=pp(den),
      originalNumeratorMultipliers=[pp(x) for x in nums],
      noCommonCancellationForZero=True,statistics=STAT)
  return ZERO
 common=lhs
 for value in nums:
  if value:common=common.gcd(value)
 assert common
 lhs=exact(lhs,common);nums=[exact(value,common) for value in nums]
 assert lhs==sum((v*f0 for v,f0 in zip(nums,RAW_NUM)),ZERO)
 STAT['sevenOriginalReturns']+=1;STAT['finalCommonProducts']+=8
 assert weight(lhs)
 paid_factor=ONE;support=lhs
 while int(support.total_degree())>0:
  tick();g=support.gcd(PAID)
  if int(g.total_degree())==0:break
  support=exact(support,g);paid_factor=paid_factor*g
 assert support*paid_factor==lhs
 final=[oldpaid(R(value,paid_factor)) for value in nums]
 assert R(support)==sumR(c*R(f0) for c,f0 in zip(final,RAW_NUM))
 STAT['sevenOriginalReturns']+=1;STAT['finalPaidProducts']+=8
 say('new_fixed_projection_complete_seven_original_return',
     name=name,determinantProfile=pp(target),
     terminalDenominatorProfile=pp(den),commonAllSevenProfile=pp(common),
     paidRemovedProfile=pp(paid_factor),supportProfile=pp(support),
     finalOriginalNumeratorMultipliers=[rp(x) for x in final],
     entireSupportZeroRetained=True,statistics=STAT)
 return support
def projection(name,F,mcap,Ftag,G,ncap,Gtag):
 # Only clear the two actual polynomial denominators; heads are never inverted.
 oldpaid(F);oldpaid(G);P=F.n;Q0=G.n
 M0=sylvester_columns(P,mcap,Q0,ncap)
 determinant,cof=first_adjugate(M0)
 multF=sum((cof[j]*lp**j for j in range(ncap)),ZERO)
 multG=sum((cof[ncap+j]*lp**j for j in range(mcap)),ZERO)
 assert determinant==multF*P+multG*Q0
 STAT['lambdaPolynomialReturns']+=1
 tags=ta(ts(Ftag,R(multF*F.d)),ts(Gtag,R(multG*G.d)))
 say('new_fixed_lambda_sylvester_original_adjugate',
     name=name,capacity=[mcap,ncap],size=mcap+ncap,
     actualDegrees=[lambda_degree(F),lambda_degree(G)],
     matrixProfiles=[[pp(x) for x in row] for row in M0],
     determinantProfile=pp(determinant),
     firstSourceMultiplier=pp(multF),secondSourceMultiplier=pp(multG),
     allLeadingCoefficientZeroFibersRetained=True,statistics=STAT)
 return clear_seven(name,determinant,tags)

SUPPORTS=[
 projection('new_a_mean_pair_cross_fixed_5',a,2,a_tag,K,3,K_tag),
 projection('new_b_meanB_norm_fixed_6',b,2,b_tag,NB,4,NB_tag)]
pair={'bothNonzero':bool(SUPPORTS[0]) and bool(SUPPORTS[1]),
      'wholeBetaZeroExcluded':False,'newFiniteWeightClaim':False}
if pair['bothNonzero']:
 tick();gg=SUPPORTS[0].gcd(SUPPORTS[1])
 qa=exact(SUPPORTS[0],gg);qb=exact(SUPPORTS[1],gg)
 pair.update(gcdProfile=pp(gg),quotientProfiles=[pp(qa),pp(qb)],
             gcdIsConstant=int(gg.total_degree())==0,
             degreeProductBound=int(SUPPORTS[0].total_degree())*int(SUPPORTS[1].total_degree()))
 # A multivariate gcd of one only bounds common complex weight points.
 pair['newFiniteWeightClaim']=int(gg.total_degree())==0
say('complete_new_beta_zero_mean_pair_input',
    supports=[pp(x) for x in SUPPORTS],newPairComparison=pair,
    remainingOriginalFibersRetained=True,noC37CoefficientAccess=True,
    noOldE2aNGcd=True,noRepeat=True,statistics=STAT)
