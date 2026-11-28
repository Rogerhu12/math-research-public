#!/usr/bin/env python3
"""NEW beta=0 complete moment/NV four-column terminal identity and factors.

Only the original definitions of the correct beta=0 Gram are reused.
Fixed columns: E2, lambda*E2, E3, full NV, coordinates 1,lambda,lambda^2,lambda^3.
The universal first adjugate column is returned in all seven original slots.
Only common content of ALL actual numerator multipliers may cancel; only old
paid weight factors may then be stripped. The resulting support is factored
over QQ with every multiplicity and full factor multiplication retained.
The nonzero rational-function witness at (u,Q)=(2,2) is already a paper proof:
this source does not evaluate that point or run an old nonzero check.
If the actual final support is constant, return the ordinary original unit
and stop. Otherwise define the necessary original monic lambda^3 from the
already-proved four-head inverse, then complete the new QQ factorization.
No old twelve columns, mean-pair scalars, 5/6 Sylvesters, C37, pair comparison,
old beta rules, generic E2/aN gcd, Q-primary extraction, or failed gate.
Self-contained ONE absolute 120 seconds / 1 GiB, outer 135, no retry.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
      'newFourColumnReassemblies':0,'newAdjugateCoordinates':0,
      'newSevenOriginalReturns':0,'terminalDenominatorProducts':0,
      'terminalCommonProducts':0,'oldPaidRemovalProducts':0,
      'monicCubicInverseCoordinates':0,'monicCubicOriginalReturns':0,
      'factorProducts':0,'unitOriginalReturns':0}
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


# A fixed ordinary polynomial container, not a presumed free moment algebra.
# Its columns differ from the already-proved rational B only by old units.
P=[RAW[0].n,lp*RAW[0].n,RAW[3].n,RAW[4].n]
COL=[lambda_coeffs(p0,3) for p0 in P]
for p0,cc in zip(P,COL):
 assert p0==sum((lp**i*cc[i] for i in range(4)),ZERO)
 STAT['newFourColumnReassemblies']+=1
B=[[COL[j][i] for j in range(4)] for i in range(4)]
def det3p(a):
 assert len(a)==3 and all(len(r0)==3 for r0 in a)
 return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
cof=[]
for j in range(4):
 tick()
 minor=[[B[i][k] for k in range(4) if k!=j] for i in range(1,4)]
 cof.append((-1 if j%2 else 1)*det3p(minor))
target=sum((B[0][j]*cof[j] for j in range(4)),ZERO)
for i in range(4):
 assert sum((B[i][j]*cof[j] for j in range(4)),ZERO)==(target if i==0 else ZERO)
 STAT['newAdjugateCoordinates']+=1
assert weight(target)
assert target==(cof[0]+lp*cof[1])*RAW[0].n+cof[2]*RAW[3].n+cof[3]*RAW[4].n
tags=ztag()
tags[0]=R((cof[0]+lp*cof[1])*RAW[0].d)
tags[3]=R(cof[2]*RAW[3].d)
tags[4]=R(cof[3]*RAW[4].d)
raw_return(R(target),tags,'newSevenOriginalReturns')
for v0 in tags:oldpaid(v0)
say('new_four_complete_moment_columns_and_seven_original_identity',
    columns=['E2','lambda*E2','E3','complete_NV'],
    matrixProfiles=[[pp(v0) for v0 in r0] for r0 in B],
    rawDeterminantProfile=pp(target),
    originalRationalMultipliers=[rp(v0) for v0 in tags],
    paperNonzeroWitnessNotReexecuted=True,
    allLambdaHeadZeroFibersRetained=True,statistics=STAT)

# True final numerator multipliers, before any content cancellation.
omega=[oldpaid(v0/RAW[i].d) for i,v0 in enumerate(tags)]
den=ONE
for v0 in omega:
 g0=den.gcd(v0.d);den=exact(den,g0)*v0.d
assert weight(den)
nums=[exact(den,v0.d)*v0.n for v0 in omega]
lhs=den*target
assert lhs==sum((v0*f0 for v0,f0 in zip(nums,RAW_NUM)),ZERO)
STAT['terminalDenominatorProducts']+=7
STAT['newSevenOriginalReturns']+=1
if not target:
 say('zero_new_four_column_output_retained',
     targetProfile=pp(target),terminalDenominator=pp(den),
     allOriginalNumeratorMultipliers=[pp(v0) for v0 in nums],
     wholeBetaZeroExcluded=False,unresolvedWholeBranch=True,statistics=STAT)
else:
 common=lhs
 for v0 in nums:
  if v0:common=common.gcd(v0)
 lhs=exact(lhs,common)
 nums=[exact(v0,common) for v0 in nums]
 assert lhs==sum((v0*f0 for v0,f0 in zip(nums,RAW_NUM)),ZERO)
 STAT['terminalCommonProducts']+=8
 STAT['newSevenOriginalReturns']+=1
 assert weight(lhs)
 removed=ONE;support=lhs
 while int(support.total_degree())>0:
  tick();g0=support.gcd(PAID)
  if int(g0.total_degree())==0:break
  support=exact(support,g0);removed=removed*g0
 assert support*removed==lhs
 final=[oldpaid(R(v0,removed)) for v0 in nums]
 assert R(support)==sumR(v0*R(f0) for v0,f0 in zip(final,RAW_NUM))
 STAT['oldPaidRemovalProducts']+=8
 STAT['newSevenOriginalReturns']+=1
 say('new_four_column_actual_terminal_support',
     rawDeterminantProfile=pp(target),terminalDenominatorProfile=pp(den),
     commonAllSevenProfile=pp(common),oldPaidRemovedProfile=pp(removed),
     finalSupportProfile=pp(support),
     finalOriginalNumeratorMultipliers=[rp(v0) for v0 in final],
     entireUnpaidSupportZeroRetained=True,statistics=STAT)
 if int(support.total_degree())==0:
  unit=[oldpaid(v0/R(support)) for v0 in final]
  assert R(1)==sumR(v0*R(f0) for v0,f0 in zip(unit,RAW_NUM))
  STAT['unitOriginalReturns']+=1
  say('complete_new_four_column_original_unit',
      ordinaryOriginalNumeratorMultipliers=[rp(v0) for v0 in unit],
      wholeBetaZeroExcluded=True,noOldProjectionReexecution=True,
      noPointEvaluation=True,statistics=STAT)
 else:
  # Necessary coefficients for the NEXT whole-constant-domain goal.
  # H is the already-proved head of lambda E2, sigma E2, E3, Nsharp.
  # No old head determinant/rank proof or generic pivot inversion is rerun.
  cH=2*P02/(T0*(J-Q))
  hh=[
   [ell-2,R(),ell-4,cH*(J*ell-T0)],
   [-2*m,ell-2,-3*m,-cH*J*m],
   [ell*delta,-2*m,3*ell*delta,-cH*delta*(J*ell-T0)],
   [R(),ell*delta,-m*delta,cH*J*m*delta]]
  paid_head=2*P02*m*delta*(3-2*ell)
  oldpaid(1/paid_head)
  def det3r(a):
   return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
          -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
          +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
  vv=[]
  for j in range(4):
   minor=[[hh[i][k] for k in range(4) if k!=j] for i in range(1,4)]
   vv.append(oldpaid(((-1 if j%2 else 1)*det3r(minor))/paid_head))
  for i in range(4):
   assert sumR(hh[i][j]*vv[j] for j in range(4))==R(1 if i==0 else 0)
   STAT['monicCubicInverseCoordinates']+=1
  qtags=ztag()
  qtags[0]=oldpaid(vv[0]*lam+vv[1]*sigma+2*vv[3]*f)
  qtags[3]=vv[2];qtags[4]=vv[3]
  qlam=sumR(v0*f0 for v0,f0 in zip(qtags,RAW))
  oldpaid(qlam)
  assert lambda_degree(qlam)==3
  qc=lambda_coeffs(qlam.n,3)
  assert R(qc[3],qlam.d)==1
  assert qlam==sumR(R(qc[i],qlam.d)*lam**i for i in range(4))
  raw_return(qlam,qtags,'monicCubicOriginalReturns')
  say('new_whole_domain_monic_lambda_cubic_parameter',
      monicCubicProfile=rp(qlam),
      coefficientProfiles=[rp(R(v0,qlam.d)) for v0 in qc],
      originalSevenTags=[rp(v0) for v0 in qtags],
      coefficientsOnlyOldPaid=True,
      noFreeThreeGeneratorAssumption=True,statistics=STAT)
  tick()
  constant,factors=support.factor()
  rebuilt=poly(constant);rows0=[]
  for fac,exponent in factors:
   tick();fac=poly(fac);exponent=int(exponent)
   assert exponent>=1 and weight(fac)
   rebuilt=rebuilt*fac**exponent
   STAT['factorProducts']+=1
   rows0.append({'factorProfile':pp(fac),'multiplicity':exponent,
                 'monicProfile':pp(fac/fac.coefficient(0))})
  assert rebuilt==support
  STAT['factorProducts']+=1
  say('complete_new_four_column_QQ_factor_parameters',
      finalSupportProfile=pp(support),factorConstant=str(constant),
      completeQQFactors=rows0,allMultiplicitiesRetained=True,
      wholeBetaZeroExcluded=False,
      allUnpaidFactorFibersRetained=True,
      noOldProjectionReexecution=True,noC37Access=True,
      noNewCommonSupportComparison=True,noPointEvaluation=True,
      statistics=STAT)
