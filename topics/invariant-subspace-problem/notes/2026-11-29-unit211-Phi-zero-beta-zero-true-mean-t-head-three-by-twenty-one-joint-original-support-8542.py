#!/usr/bin/env python3
"""NEW beta-zero true-mean t-head and three-by-twenty-one original model.

No H48 / C37 / same-Q Euclid / old mean-pair projections are executed.
Necessary true Gram definitions are self-contained. First return Delta*t+g
from the three full means, with Delta a pure-weight two-by-two coefficient
determinant and no individual head inverted. Factor only this NEW head.
On the explicitly stated Delta != 0 chart, the previously proved monic
lambda cubic gives a genuine free three-dimensional environment. All seven
original rows and all lambda/lambda^2 multiples are returned: 21 columns.
Exactly the three columns N1, EBe, EBo (indices 6,15,18) feed one new
three-by-three adjugate. Merge all seven original multipliers, clear ALL
actual terminal denominators, cancel their common factor together, and
remove only OLD paid weight factors. This last polynomial identity holds
on the entire original beta-zero weight chart, including Delta = 0.
No exchange of columns, retry, same-Q computation, or postselected point.
ONE absolute 120 s / 1 GiB / outer 135, starting before flint import.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
 'newHeadOriginalReturns':0,'newHeadFactorProducts':0,
 'newChartDenominatorChecks':0,'newTLinearDivisions':0,
 'newLambdaMonicDivisions':0,'newOriginalColumnReturns':0,
 'newColumnCoordinateReturns':0,'newAdjugateCoordinates':0,
 'newFullSevenTerminalReturns':0,'newTerminalDenProducts':0,
 'newTerminalOrdinaryReturns':0,'newTerminalCommonProducts':0,
 'newTerminalOldPaidProducts':0,'newSupportFactorProducts':0,
 'newOriginalUnitReturns':0}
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




# Necessary qt and two mean remainders only; no old K / norm / resultant.
aE=oldpaid(-bc*ell*Q/(2*delta))
qt=oldpaid(RAW[1]/aE)
qtco=coeff_t(qt);assert max(qtco,default=-1)==2 and qtco[2]==1
c2=oldpaid(-qtco.get(1,R()));c0=oldpaid(-qtco.get(0,R()))
ke=at_t(RAW[5],2);ko=at_t(RAW[6],2)
re=oldpaid(RAW[5]-ke*qt);ro=oldpaid(RAW[6]-ko*qt)
assert max(coeff_t(re),default=-1)<=1 and max(coeff_t(ro),default=-1)<=1
pe,he=at_t(re,0),at_t(re,1);po,ho=at_t(ro,0),at_t(ro,1)
assert lambda_degree(pe)<=2 and lambda_degree(po)<=2
assert lambda_degree(he)<=1 and lambda_degree(ho)<=1
e0,e1=[R(v0,he.d) for v0 in lambda_coeffs(he.n,1)]
o0,o1=[R(v0,ho.d) for v0 in lambda_coeffs(ho.n,1)]
Delta=oldpaid(e1*o0-o1*e0)
g=oldpaid(e1*po-o1*pe)
assert Delta and weight(Delta.n) and lambda_degree(g)<=2
retag=unit_tag(5);retag[1]=-ke/aE
rotag=unit_tag(6);rotag[1]=-ko/aE
headtag=tm(ts(rotag,e1),ts(retag,o1))
head=Delta*t+g
raw_return(head,headtag,'newHeadOriginalReturns')
say('new_true_mean_t_head_complete_original',
    headDelta=rp(Delta),constantLambdaPolynomial=rp(g),
    originalTags=[rp(v0) for v0 in headtag],
    noIndividualMeanHeadInverted=True,
    completeHeadZeroFiberRetained=True,statistics=STAT)

# Complete QQ factorization of only the new head's unknown support.
head_support=Delta.n;head_removed=ONE
while int(head_support.total_degree())>0:
 tick();gg=head_support.gcd(PAID)
 if int(gg.total_degree())==0:break
 head_support=exact(head_support,gg);head_removed=head_removed*gg
assert R(Delta.n)==R(head_removed*head_support)
hc,hf=head_support.factor();head_rebuilt=poly(hc);head_factors=[]
for fac,power in hf:
 tick();fac=poly(fac);power=int(power)
 head_rebuilt=head_rebuilt*fac**power;STAT['newHeadFactorProducts']+=1
 head_factors.append({'profile':pp(fac),'multiplicity':power,
                      'monicProfile':pp(fac/fac.coefficient(0))})
assert head_rebuilt==head_support;STAT['newHeadFactorProducts']+=1
say('new_true_mean_t_head_complete_QQ_support',
    unknownHeadSupport=pp(head_support),oldPaidRemoved=pp(head_removed),
    factorConstant=str(hc),completeQQFactors=head_factors,
    headAlreadyOldPaid=(int(head_support.total_degree())==0),
    wholeHeadZeroBranchExcluded=False,statistics=STAT)

# The following arithmetic is expressly on A[Delta^-1]. Only the final
# ordinary seven-source identity returns to the whole old A chart.
CHART_PAID=PAID*Delta.n
chart_seen=set()
def charted(v0):
 v0=R(v0);assert weight(v0.d)
 key=str(v0.d)
 if key not in chart_seen:
  d0=v0.d
  while int(d0.total_degree())>0:
   tick();gg=d0.gcd(CHART_PAID)
   if int(gg.total_degree())==0:break
   d0=exact(d0,gg)
  assert d0 and int(d0.total_degree())==0,('outside explicit head chart',pp(d0))
  chart_seen.add(key);STAT['newChartDenominatorChecks']+=1
 return v0
qL=charted(head/Delta);qLtag=[charted(v0/Delta) for v0 in headtag]
raw_return(qL,qLtag,'newHeadOriginalReturns')

# Necessary coefficient definition of the already proved original monic
# lambda cubic. Do not rerun the old head determinant or H48 return.
c=oldpaid(2*P02/(T0*(J-Q)))
HH=[[ell-2,R(),ell-4,c*(J*ell-T0)],
    [-2*m,ell-2,-3*m,-c*J*m],
    [ell*delta,-2*m,3*ell*delta,-c*delta*(J*ell-T0)],
    [R(),ell*delta,-m*delta,c*J*m*delta]]
head_det=oldpaid(2*P02*m*delta*(3-2*ell))
def det3R(mm):
 return (mm[0][0]*(mm[1][1]*mm[2][2]-mm[1][2]*mm[2][1])
       -mm[0][1]*(mm[1][0]*mm[2][2]-mm[1][2]*mm[2][0])
       +mm[0][2]*(mm[1][0]*mm[2][1]-mm[1][1]*mm[2][0]))
vv=[]
for j in range(4):
 minor=[[HH[i][k] for k in range(4) if k!=j] for i in range(1,4)]
 vv.append(oldpaid(((-1) if j%2 else 1)*det3R(minor)/head_det))
qltag=ztag()
qltag[0]=oldpaid(vv[0]*lam+vv[1]*sigma+2*vv[3]*f)
qltag[3]=vv[2];qltag[4]=vv[3]
qlambda=oldpaid(sumR(v0*f0 for v0,f0 in zip(qltag,RAW)))
qlco=[oldpaid(R(v0,qlambda.d)) for v0 in lambda_coeffs(qlambda.n,3)]
assert qlco[3]==1 and lambda_degree(qlambda)==3

def axis_coeff(v0,axis):
 v0=charted(v0);groups={}
 for ex,cc in v0.n.to_dict().items():
  k=int(ex[axis]);ee=list(map(int,ex));ee[axis]=0
  groups.setdefault(k,{})[tuple(ee)]=cc
 return {k:charted(R(ctx.from_dict(dd),v0.d)) for k,dd in groups.items()}
def ordinary_reduce(value,tag):
 value=charted(value);tag=[charted(v0) for v0 in tag]
 # t = -g/Delta, then the true monic lambda cubic. Both transformations
 # have explicit original tags; no assumed three-generator confluence.
 while True:
  tc=axis_coeff(value,3);td=max(tc,default=-1)
  if td<1:break
  tick();a0=tc[td]*t**(td-1)
  value=charted(value-a0*qL);tag=tm(tag,ts(qLtag,a0))
  STAT['newTLinearDivisions']+=1
 while True:
  lc=axis_coeff(value,2);ld=max(lc,default=-1)
  if ld<3:break
  tick();a0=lc[ld]*lam**(ld-3)
  value=charted(value-a0*qlambda);tag=tm(tag,ts(qltag,a0))
  STAT['newLambdaMonicDivisions']+=1
 tag=[charted(v0) for v0 in tag]
 assert all(not int(ex[3]) and int(ex[2])<=2 for ex in value.n.to_dict())
 raw_return(value,tag,'newOriginalColumnReturns')
 lc=axis_coeff(value,2);col=[lc.get(k,R()) for k in range(3)]
 assert value==sumR(col[k]*lam**k for k in range(3))
 STAT['newColumnCoordinateReturns']+=1
 return value,tag,col

columns=[];column_tags=[];column_values=[]
for idx in range(7):
 tick();r0,tag0,col0=ordinary_reduce(RAW[idx],unit_tag(idx))
 row_profiles=[]
 for k0 in range(3):
  if k0==0:rr,tt,cc=r0,tag0,col0
  else:rr,tt,cc=ordinary_reduce(r0*lam**k0,ts(tag0,lam**k0))
  columns.append(cc);column_tags.append(tt);column_values.append(rr)
  row_profiles.append({'lambdaPower':k0,'value':rp(rr),
                       'coordinates':[rp(v0) for v0 in cc]})
 say('new_original_head_chart_three_columns',
     originalIndex=idx,originalName=LABELS[idx],columns=row_profiles,
     exactEnvironment='A[Delta^-1][lambda]/monic_original_lambda_cubic',
     trueFreeRank=3,headZeroFiberRetained=True,statistics=STAT)

assert len(columns)==21

# Fixed new joint target: full N1, EBe, EBo; never change these columns.
selected=[6,15,18]
MM=[[columns[j][i] for j in selected] for i in range(3)]
cof=[]
for j in range(3):
 ks=[k for k in range(3) if k!=j]
 cof.append(((-1) if j%2 else 1)*
            (MM[1][ks[0]]*MM[2][ks[1]]-MM[1][ks[1]]*MM[2][ks[0]]))
target=charted(sumR(MM[0][j]*cof[j] for j in range(3)))
assert weight(target.n)
for i in range(3):
 assert sumR(MM[i][j]*cof[j] for j in range(3))==(target if i==0 else R())
 STAT['newAdjugateCoordinates']+=1
terminal=ztag()
for j in range(3):terminal=ta(terminal,ts(column_tags[selected[j]],cof[j]))
terminal=[charted(v0) for v0 in terminal]
raw_return(target,terminal,'newFullSevenTerminalReturns')

# Convert actual terminal multipliers from F_i to ordinary numerator n_i.
# Include the target denominator, clear every unknown head pole, and cancel
# only a factor common to the entire polynomial identity.
num_terminal=[charted(v0/R(F0.d)) for v0,F0 in zip(terminal,RAW)]
den=ONE
for d0 in [target.d]+[v0.d for v0 in num_terminal]:
 gg=den.gcd(d0);den=exact(den,gg)*d0;STAT['newTerminalDenProducts']+=1
left=exact(den,target.d)*target.n
nums=[exact(den,v0.d)*v0.n for v0 in num_terminal]
assert left==sum((v0*n0 for v0,n0 in zip(nums,RAW_NUM)),ZERO)
STAT['newTerminalOrdinaryReturns']+=1
common=left
for v0 in nums:
 if v0:common=common.gcd(v0)
if not common:common=ONE
left=exact(left,common);nums=[exact(v0,common) for v0 in nums]
STAT['newTerminalCommonProducts']+=8
assert left==sum((v0*n0 for v0,n0 in zip(nums,RAW_NUM)),ZERO)
STAT['newTerminalOrdinaryReturns']+=1
cover=left;removed=ONE
while cover and int(cover.total_degree())>0:
 tick();gg=cover.gcd(PAID)
 if int(gg.total_degree())==0:break
 cover=exact(cover,gg);removed=removed*gg
 STAT['newTerminalOldPaidProducts']+=1
assert weight(cover)
outtags=[oldpaid(R(v0,removed)) for v0 in nums]
assert R(cover)==sumR(v0*R(n0) for v0,n0 in zip(outtags,RAW_NUM))
STAT['newTerminalOrdinaryReturns']+=1
say('new_full_N1_two_means_fixed_adjugate_global_original_support',
    selectedColumns=selected,selectedOriginalNames=['complete_N1','EBe','EBo'],
    chartTarget=rp(target),actualTerminalDenLCM=pp(den),
    commonWholeIdentity=pp(common),oldPaidRemoved=pp(removed),
    globalWeightSupport=pp(cover),
    allSevenOriginalNumeratorTags=[rp(v0) for v0 in outtags],
    globalIdentityIncludesDeltaZero=True,
    unknownHeadWasNotDeclaredPhysicalUnit=True,
    wholeBetaZeroExcluded=bool(cover) and int(cover.total_degree())==0,
    statistics=STAT)
if not cover:
 say('new_fixed_joint_target_zero_retained',
     noAlternativeColumnsAttempted=True,
     wholeBetaZeroExcluded=False,statistics=STAT)
elif int(cover.total_degree())==0:
 unit=[oldpaid(v0/R(cover)) for v0 in outtags]
 assert R(1)==sumR(v0*R(n0) for v0,n0 in zip(unit,RAW_NUM))
 STAT['newOriginalUnitReturns']+=1
 say('new_full_N1_two_means_entire_original_unit',
     allSevenOriginalNumeratorTags=[rp(v0) for v0 in unit],
     wholeBetaZeroExcluded=True,statistics=STAT)
else:
 fc,ff=cover.factor();rebuilt=poly(fc);factor_rows=[]
 for fac,power in ff:
  tick();fac=poly(fac);power=int(power)
  rebuilt=rebuilt*fac**power;STAT['newSupportFactorProducts']+=1
  factor_rows.append({'profile':pp(fac),'multiplicity':power,
                      'monicProfile':pp(fac/fac.coefficient(0))})
 assert rebuilt==cover;STAT['newSupportFactorProducts']+=1
 say('new_global_original_joint_support_complete_QQ_factors',
     globalWeightSupport=pp(cover),factorConstant=str(fc),
     completeQQFactors=factor_rows,allMultiplicityFibersRetained=True,
     wholeBetaZeroExcluded=False,statistics=STAT)
