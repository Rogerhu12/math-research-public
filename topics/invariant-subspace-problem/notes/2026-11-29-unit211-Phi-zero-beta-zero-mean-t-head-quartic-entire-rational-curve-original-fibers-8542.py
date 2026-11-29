#!/usr/bin/env python3
"""NEW entire mean-t-head quartic curve: true means/E2 projection, all QQ fibers.

The published pure paper proves Delta_t = old_unit * PDelta and closes
u=0 by a four-original identity. Its remaining complete curve is the
bidirectional rational nu chart below. This input does NOT regenerate
W71, H48, C37, old mean-pair projections, or the frozen same-Q Euclid.

NEW Bq = ell*EBe + m*EBo - ((ell*ke+m*ko)/aE)*E1 is a complete
original polynomial in lambda on PDelta=0: all positive t coefficients
must return zero. Exactly [E2,lambda*E2,Bq,lambda*Bq] feed one 4x4
adjugate, with all seven original tags, terminal clearing and cancellation.
The resulting pure-nu support is factored over QQ with multiplicities.

For every entire irreducible QQ factor, retain the full number field,
compute the NEW same-lambda gcd of E2 and Bq, and, when nonconstant of
degree <=2, retain the monic original E1 t-quadratic. All seven originals
times every basis element generate the full finite ideal. Targets are
fixed as 1,Dnum,...,Dnum^dimension. Only an exact ordinary seven-original
return closes a field. Every unresolved field is retained. No modular
specialization, chosen complex root, geometric head inverse or D inverse.
ONE absolute 120 s / 1 GiB / outer 135 from before flint import.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
 'newCoordinateReturns':0,'newMeanScalarReturns':0,
 'newAdjugateCoordinates':0,'newTerminalOrdinaryReturns':0,
 'newTerminalCommonProducts':0,'newTerminalDenProducts':0,
 'newTerminalPaidProducts':0,'newProjectionFactorProducts':0,
 'newFieldInverses':0,'newFieldLambdaDivisions':0,
 'newFieldLambdaTagReturns':0,'newFieldMonicSteps':0,
 'newFieldOriginalColumns':0,'newFieldBasisReturns':0,
 'newFieldTargetReturns':0,'newFieldOrdinarySevenReturns':0,
 'newFieldLiftedQQSevenReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('nu','lambda','t'),'lex')
np,lp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);dd=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*3,
  'totalDegree':int(v.total_degree()) if v else -1,'terms':len(dd),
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
def weight(p):return all(not any(map(int,e[1:])) for e in p.to_dict())
paid_seen=set()
def paid(v):
 v=R(v);assert weight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  d=v.d
  while int(d.total_degree())>0:
   tick();g=d.gcd(PARAM_PAID)
   if int(g.total_degree())==0:break
   d=exact(d,g)
  assert d and int(d.total_degree())==0,('unpaid parameter denominator',pp(d))
  paid_seen.add(key);STAT['paidDenominatorChecks']+=1
 return v
# Necessary definition adapter only; all allowed denominators are on the
# declared parameter chart, including u and Dnu paid by the pure paper.
oldpaid=paid
def coeff(v,axis,power):
 v=paid(v);out={}
 for ex,c in v.n.to_dict().items():
  if int(ex[axis])==power:
   e=list(map(int,ex));e[axis]=0;out[tuple(e)]=c
 return R(ctx.from_dict(out),v.d)
def geom_degree(v,axis):
 v=paid(v);return max((int(e[axis]) for e in v.n.to_dict()),default=-1)
def ztag():return [R() for _ in range(7)]
def tagunit(i):
 out=ztag();out[i]=R(1);return out
def tscale(a,c):return [v*c for v in a]
def tadd(a,b):return [a[i]+b[i] for i in range(7)]
def ordinary_original(v,tag):
 assert sumR(tag[i]*RAW[i] for i in range(7))==v
def det(M):
 if not M:return R(1)
 if len(M)==1:return M[0][0]
 return sumR(((-1)**j)*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]])
             for j in range(len(M)))
def minor(M,row,col):
 return [r[:col]+r[col+1:] for i,r in enumerate(M) if i!=row]
def unip(p):
 p=poly(p);assert weight(p)
 d=max((int(e[0]) for e in p.to_dict()),default=-1)
 a=[fmpq(0)]*(d+1)
 for e,c in p.to_dict().items():a[int(e[0])]=c
 out=fmpq_poly(a)
 assert sum((poly(out[i])*np**i for i in range(int(out.degree())+1)),ZERO)==p
 return out
def up(p):
 d=int(p.degree())
 data=[(i,str(p[i])) for i in range(d+1) if p[i]]
 return {'degree':d,'terms':len(data),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
nu,lam,t=R(np),R(lp),R(tp)
Dnu=nu*nu+7
u=6*(1-nu)/Dnu
Q=4*(nu*nu+6*nu+1)*(nu*nu-5)/(Dnu*Dnu)
s=u-1;delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
M=2*u*ell-ell*ell*Q-u*u;bc=M/(4*delta);aw0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
PARAM_PAID=ONE
PAID_VALUES=[Dnu,u,Q,delta,s,ell,m,M,T0,J,P02,3-2*ell]
for value in PAID_VALUES:
 assert value and weight(value.n) and weight(value.d)
 PARAM_PAID*=value.n
PDelta=Q*Q-2*s*s*Q+8*s*s*(s*s+s-1)
assert not PDelta
z=Q/s-s
assert z==3+nu*u and (nu*nu+7)*u==6*(1-nu)
STAT['newCoordinateReturns']+=3

# Same beta=0 true coordinates. No old support or certificate definition.
f=u-u/(2*ell)+(2*Q*m/J)*lam
Er=(P02*lam+4*s*s*f+s*T0)/Q
T=T0*Er/P02-ell
sigma=(ell*(lam-R(3)/2)-T)/m
w=lam-1-T;V=f-Er+bc*t;A1=2*Er
W1=T0/2+2*u*f
x=(theta*V-m*W1)/M;y=(ell*W1-u*V)/M
for value in [u,Q,ell,m,M,f,Er,T,sigma,w,V,A1,W1,x,y]:paid(value)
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
aE=paid(-bc*ell*Q/(2*delta));assert aE
assert coeff(E1,2,2)==aE and geom_degree(E1,2)<=2
ke=coeff(EBe,2,2);ko=coeff(EBo,2,2)
kappa=paid((ell*ke+m*ko)/aE)
Bq=paid(ell*EBe+m*EBo-kappa*E1)
Btag=ztag();Btag[1]=-kappa;Btag[5]=ell;Btag[6]=m
ordinary_original(Bq,Btag)
assert geom_degree(E2,2)<=0 and geom_degree(Bq,2)<=0
assert geom_degree(E2,1)<=2 and geom_degree(Bq,1)<=2
STAT['newMeanScalarReturns']+=1
Dval=paid(ell*A2-T*T)
assert geom_degree(Dval,2)<=0
say('new_entire_quartic_parameter_and_complete_mean_scalar',
 parameterDenominator=rp(Dnu),parameterPaidSupport=pp(PARAM_PAID),
 E2=rp(E2),Bq=rp(Bq),BqOriginalTags=[rp(v) for v in Btag],
 trueE1TQuadraticHead=rp(aE),physicalD=rp(Dval),
 uZeroBranchUsesPublishedFourOriginal24457=True,
 noMeanIndividualHeadInverse=True,noDInverse=True)

# Exactly one fixed 2+2 ordinary Sylvester/adjugate target.
cols=[E2,lam*E2,Bq,lam*Bq]
ctags=[tagunit(0),tscale(tagunit(0),lam),Btag,tscale(Btag,lam)]
M4=[[coeff(v,1,i) for v in cols] for i in range(4)]
for j,v in enumerate(cols):
 assert sumR(M4[i][j]*lam**i for i in range(4))==v
target=det(M4)
adj=[((-1)**j)*det(minor(M4,0,j)) for j in range(4)]
for i in range(4):
 assert sumR(M4[i][j]*adj[j] for j in range(4))==(target if i==0 else R())
 STAT['newAdjugateCoordinates']+=1
tag=ztag()
for j in range(4):tag=tadd(tag,tscale(ctags[j],adj[j]))
ordinary_original(target,tag)
assert weight(target.n) and weight(target.d)
if not target:
 say('new_fixed_mean_E2_projection_zero',target=rp(target),
  completeSevenOriginalTags=[rp(v) for v in tag],
  retainedEntireParameterizedCurve=True,wholeMeanTHeadZeroExcluded=False)
 raise SystemExit(0)

# Global ordinary identity in the declared rational parameter chart.
ntags=[tag[i]/R(RAW[i].d) for i in range(7)]
DEN=ONE
for v in [target]+ntags:
 assert weight(v.d)
 DEN=exact(DEN,DEN.gcd(v.d))*v.d
left=exact(DEN,target.d)*target.n
omegas=[exact(DEN,v.d)*v.n for v in ntags]
STAT['newTerminalDenProducts']+=8
assert sum((omegas[i]*RAW_NUM[i] for i in range(7)),ZERO)==left
STAT['newTerminalOrdinaryReturns']+=1
common=left
for v in omegas:common=common.gcd(v)
left=exact(left,common);omegas=[exact(v,common) for v in omegas]
STAT['newTerminalCommonProducts']+=8
assert sum((omegas[i]*RAW_NUM[i] for i in range(7)),ZERO)==left
STAT['newTerminalOrdinaryReturns']+=1
removed=ONE
while int(left.total_degree())>0:
 tick();g=left.gcd(PARAM_PAID)
 if int(g.total_degree())==0:break
 left=exact(left,g);removed*=g;STAT['newTerminalPaidProducts']+=1
finaltags=[paid(R(v,removed)) for v in omegas]
assert sumR(finaltags[i]*R(RAW_NUM[i]) for i in range(7))==R(left)
STAT['newTerminalOrdinaryReturns']+=1
assert weight(left)
Cnu=unip(left)
say('new_fixed_mean_E2_projection_complete_original',
 fixedColumns=['E2','lambda_E2','Bq','lambda_Bq'],
 fixedCapacity=[2,2],target=rp(target),actualTerminalDenLCM=pp(DEN),
 commonAllSeven=pp(common),parameterPaidRemoved=pp(removed),
 support=pp(left),allSevenNumeratorTags=[rp(v) for v in finaltags],
 includesAllLambdaHeads=True,noOldSupportRegenerated=True)
if int(Cnu.degree())==0:
 assert Cnu
 say('new_entire_parameter_curve_unit',
  nonzeroConstant=str(Cnu[0]),allSevenOrdinaryReturn=True,
  parameterizedCurveExcluded=True,usesPublishedUZeroCompletion=True,
  wholeBetaZeroExcluded=False)
 raise SystemExit(0)
facconst,rawfactors=Cnu.factor()
factors=sorted([(f,m) for f,m in rawfactors],
               key=lambda fm:(int(fm[0].degree()),str(fm[0])))
product=fmpq_poly([facconst])
for phi,mult in factors:
 product*=phi**int(mult);STAT['newProjectionFactorProducts']+=1
assert product==Cnu
STAT['newProjectionFactorProducts']+=1
say('new_parameter_support_complete_QQ_factors',support=up(Cnu),
 factorConstant=str(facconst),
 completeFactors=[{'profile':up(phi),'multiplicity':int(mult)}
                  for phi,mult in factors],
 allPrimaryMultiplicitiesRetained=True)


def solve_whole_field(phi,multiplicity,index):
 """One whole QQ number field. No numerical embedding or modular lift."""
 phi=phi*(fmpq(1)/phi[int(phi.degree())]);nd=int(phi.degree())
 assert nd>0
 def K(v=0):
  return (v if isinstance(v,fmpq_poly) else fmpq_poly([v]))%phi
 KZERO=K();KONE=K(1);KNU=K(fmpq_poly([0,1]))
 def ka(a,b):return (a+b)%phi
 def km(a,b):return (a*b)%phi
 def ki(v):
  tick();v=K(v);assert v
  a,b=phi,v;s0,s1=KZERO,KONE
  while b:
   q,r=divmod(a,b);assert a==q*b+r
   a,b=b,r;s0,s1=s1,s0-q*s1
  assert int(a.degree())==0 and a[0]
  out=(s0*(fmpq(1)/a[0]))%phi
  assert (out*v)%phi==KONE
  STAT['newFieldInverses']+=1;return out
 def kprofile(v):
  v=K(v);return up(v)
 if not K(unip(PARAM_PAID)):
  say('new_parameter_factor_physically_forbidden',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=nd,completePaidPolynomialZero=True,
   allEmbeddingsExcludedByParameterUnits=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'paid-forbidden'}
 class KP:
  def __init__(self,v=0):
   if isinstance(v,KP):self.c=dict(v.c);return
   if isinstance(v,dict):
    self.c={tuple(map(int,e)):K(c) for e,c in v.items() if K(c)}
   else:
    c=K(v);self.c={(0,0):c} if c else {}
  def __bool__(self):return bool(self.c)
  def __neg__(self):return KP({e:-c for e,c in self.c.items()})
  def __add__(self,v):
   v=KP(v);out=dict(self.c)
   for e,c in v.c.items():out[e]=ka(out.get(e,KZERO),c)
   return KP(out)
  __radd__=__add__
  def __sub__(self,v):return self+-KP(v)
  def __rsub__(self,v):return KP(v)+-self
  def __mul__(self,v):
   v=KP(v);out={}
   for e,a in self.c.items():
    for f,b in v.c.items():
     g=(e[0]+f[0],e[1]+f[1])
     out[g]=ka(out.get(g,KZERO),km(a,b))
   return KP(out)
  __rmul__=__mul__
  def __pow__(self,n):
   assert isinstance(n,int) and n>=0
   out=KP(1);base=self
   while n:
    if n&1:out=out*base
    n//=2
    if n:base=base*base
   return out
  def __eq__(self,v):return self.c==KP(v).c
  def scale(self,c):return KP({e:km(v,K(c)) for e,v in self.c.items()})
  def deg(self,axis):return max((e[axis] for e in self.c),default=-1)
  def coeff(self,axis,power):
   out={}
   for e,c in self.c.items():
    if e[axis]==power:
     a=list(e);a[axis]=0;out[tuple(a)]=c
   return KP(out)
 LP=KP({(1,0):KONE});TP=KP({(0,1):KONE})
 npowers=[KONE]
 def cvpoly(p):
  out={}
  for e,cc in poly(p).to_dict().items():
   n,l,tt=map(int,e)
   while len(npowers)<=n:npowers.append(km(npowers[-1],KNU))
   ee=(l,tt)
   out[ee]=ka(out.get(ee,KZERO),km(K(cc),npowers[n]))
  return KP(out)
 denominator_inverses={}
 def weight_inverse(p):
  assert weight(p);key=str(p)
  if key not in denominator_inverses:
   denominator_inverses[key]=ki(K(unip(p)))
  return denominator_inverses[key]
 def cv(v):
  v=paid(v);return cvpoly(v.n).scale(weight_inverse(v.d))
 def kp(v):
  v=KP(v)
  canonical=[]
  for e,c in sorted(v.c.items()):
   canonical.append((e,[(i,str(c[i])) for i in range(int(c.degree())+1) if c[i]]))
  return {'lambdaDegree':v.deg(0),'tDegree':v.deg(1),
   'geometricTerms':len(v.c),
   'sha256':hashlib.sha256(str(canonical).encode()).hexdigest()}
 raw=[cv(v) for v in RAW];rawnum=[cvpoly(v) for v in RAW_NUM]
 bq=cv(Bq);bt=[cv(v) for v in Btag]
 assert sum((bt[i]*raw[i] for i in range(7)),KP())==bq
 def ktzero():return [KP() for _ in range(7)]
 def ktunit(i):
  v=ktzero();v[i]=KP(1);return v
 def ktadd(a,b):return [a[i]+b[i] for i in range(7)]
 def ktscale(a,c):return [v*c for v in a]
 def return_raw(v,tags):
  assert sum((tags[i]*raw[i] for i in range(7)),KP())==v
 def lift(v):
  data={}
  for (l,tt),c in KP(v).c.items():
   for i in range(int(c.degree())+1):
    if c[i]:data[(i,l,tt)]=c[i]
  return ctx.from_dict(data)
 def finish_return(v,tags,power,reason,extra):
  return_raw(v,tags)
  nt=[tags[i].scale(weight_inverse(RAW[i].d)) for i in range(7)]
  assert sum((nt[i]*rawnum[i] for i in range(7)),KP())==v
  STAT['newFieldOrdinarySevenReturns']+=1
  # Lift every actual coefficient to QQ[nu,lambda,t], and return the
  # missing whole-field relation explicitly instead of asserting only
  # a coordinate-vector membership.
  lifted=[lift(w) for w in nt]
  phiMP=ctx.from_dict({(i,0,0):phi[i] for i in range(nd+1) if phi[i]})
  trueTarget=ONE if power==0 else Dval.n**power
  difference=trueTarget-sum((lifted[i]*RAW_NUM[i] for i in range(7)),ZERO)
  fieldQuotient=exact(difference,phiMP)
  assert sum((lifted[i]*RAW_NUM[i] for i in range(7)),ZERO)+fieldQuotient*phiMP==trueTarget
  STAT['newFieldLiftedQQSevenReturns']+=1
  say('new_whole_QQ_field_original_target_return',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=nd,targetPower=power,target=kp(v),reason=reason,
   allSevenOrdinaryNumeratorTags=[kp(w) for w in nt],
   liftedQQSevenTagProfiles=[pp(w) for w in lifted],
   liftedQQFieldMultiplier=pp(fieldQuotient),liftedQQTarget=pp(trueTarget),
   completeQQOriginalSevenPlusFieldIdentityReturned=True,
   noDInverse=True,allComplexEmbeddingsRetained=True,
   primaryLiftExponent=power*multiplicity if power else 0,
   **extra)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'closed','targetPower':power,'reason':reason,
          'primaryLiftExponent':power*multiplicity if power else 0}

 # Complete degree-trimmed lambda gcd over the entire irreducible field.
 def lambda_div(a,b):
  assert b and b.deg(1)<=0 and a.deg(1)<=0
  before=a;v=a;q=KP();db=b.deg(0);ilc=ki(b.c[(db,0)])
  while v and v.deg(0)>=db:
   tick();dv=v.deg(0)
   term=KP({(dv-db,0):km(v.c[(dv,0)],ilc)})
   v=v-term*b;q=q+term
  assert before==q*b+v
  STAT['newFieldLambdaDivisions']+=1
  return q,v
 a,b=raw[0],bq;ta,tb=ktunit(0),bt
 assert a.deg(1)<=0 and b.deg(1)<=0
 while b:
  q,r=lambda_div(a,b)
  tr=ktadd(ta,ktscale(tb,-q));return_raw(r,tr)
  STAT['newFieldLambdaTagReturns']+=1
  a,b=b,r;ta,tb=tb,tr
 if not a:
  say('new_whole_QQ_field_lambda_fiber_retained',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=nd,reason='both_new_lambda_polynomials_zero',
   allLambdaAndTFibersRetained=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'retained','reason':'both-new-lambda-polynomials-zero'}
 dg=a.deg(0);invlead=ki(a.c[(dg,0)])
 g=a.scale(invlead);gt=[v.scale(invlead) for v in ta]
 assert g.c[(dg,0)]==KONE
 return_raw(g,gt);STAT['newFieldLambdaTagReturns']+=1
 assert dg<=2
 say('new_whole_QQ_field_same_lambda_original_gcd',
  factorIndex=index,factor=up(phi),multiplicity=multiplicity,
  wholeFieldDegree=nd,lambdaGcd=kp(g),lambdaDegree=dg,
  completeSevenOriginalTags=[kp(v) for v in gt])
 if dg==0:
  assert g==KP(1)
  return finish_return(g,gt,0,'new-same-lambda-gcd-unit',{})

 # True successive monic quotient K[lambda,t]/(g(lambda),qt).
 ae=cv(aE);assert ae.deg(0)==0 and ae.deg(1)==0
 iae=ki(ae.c[(0,0)])
 qt=raw[1].scale(iae);qtt=ktunit(1);qtt[1]=KP(iae)
 assert qt.deg(1)==2 and qt.coeff(1,2)==KP(1)
 return_raw(qt,qtt)
 dimension=2*dg
 def reduce_monic(p):
  before=KP(p);v=before;qtquot=KP();gquot=KP()
  while v and v.deg(1)>=2:
   tick();d=v.deg(1)
   term=v.coeff(1,d)*(TP**(d-2))
   old=v;v=v-term*qt;qtquot=qtquot+term
   assert old==v+term*qt and v.deg(1)<d
   STAT['newFieldMonicSteps']+=1
  while v and v.deg(0)>=dg:
   tick();d=v.deg(0)
   term=v.coeff(0,d)*(LP**(d-dg))
   old=v;v=v-term*g;gquot=gquot+term
   assert old==v+term*g and v.deg(0)<d
   STAT['newFieldMonicSteps']+=1
  assert before==v+qtquot*qt+gquot*g
  tags=ktadd(ktscale(qtt,qtquot),ktscale(gt,gquot))
  return_raw(before-v,tags)
  return v,tags
 def vector(v):
  assert v.deg(1)<=1 and v.deg(0)<dg
  out=[KZERO for _ in range(dimension)]
  for (i,j),c in v.c.items():out[j*dg+i]=c
  assert sum((KP({(i%dg,i//dg):c}) for i,c in enumerate(out)),KP())==v
  return out
 basis_monomials=[LP**i*TP**j for j in range(2) for i in range(dg)]
 column_values=[];column_tags=[];column_vectors=[]
 for i in range(7):
  for mon in basis_monomials:
   rem,difference=reduce_monic(mon*raw[i])
   tags=ktadd(ktscale(ktunit(i),mon),ktscale(difference,KP(-1)))
   return_raw(rem,tags)
   column_values.append(rem);column_tags.append(tags)
   column_vectors.append(vector(rem));STAT['newFieldOriginalColumns']+=1
 assert len(column_values)==7*dimension

 # A complete linear ideal in the genuine finite commutative algebra.
 def expr_update(e,other,scale):
  out=dict(e)
  for j,c in other.items():out[j]=ka(out.get(j,KZERO),km(scale,c))
  return {j:c for j,c in out.items() if c}
 basis={}
 for j,col in enumerate(column_vectors):
  v=list(col);expr={j:KONE}
  for p in sorted(basis):
   alpha=v[p]
   if alpha:
    bv,be=basis[p]
    v=[ka(v[i],-km(alpha,bv[i])) for i in range(dimension)]
    expr=expr_update(expr,be,-alpha)
  pivot=next((i for i,c in enumerate(v) if c),None)
  if pivot is None:
   assert all(sum((km(c,column_vectors[jj][i]) for jj,c in expr.items()),KZERO)%phi==KZERO
              for i in range(dimension))
   continue
  iv=ki(v[pivot]);v=[km(c,iv) for c in v]
  expr={jj:km(c,iv) for jj,c in expr.items()}
  for i in range(dimension):
   assert sum((km(c,column_vectors[jj][i]) for jj,c in expr.items()),KZERO)%phi==v[i]
  assert v[pivot]==KONE
  basis[pivot]=(v,expr);STAT['newFieldBasisReturns']+=1
 say('new_whole_QQ_field_complete_finite_original_ideal',
  factorIndex=index,factor=up(phi),multiplicity=multiplicity,
  wholeFieldDegree=nd,lambdaDegree=dg,freeKDimension=dimension,
  QQEnvironmentDimension=nd*dimension,originalColumnCount=len(column_values),
  fullIdealRank=len(basis),columns=[kp(v) for v in column_values],
  allOriginalBasisMultiplesIncluded=True,noDInverse=True)

 dn=cvpoly(Dval.n);target=KP(1);failed=[]
 for power in range(dimension+1):
  tick();rem,difference=reduce_monic(target)
  v=vector(rem);expression={}
  for p in sorted(basis):
   alpha=v[p]
   if alpha:
    bv,be=basis[p]
    v=[ka(v[i],-km(alpha,bv[i])) for i in range(dimension)]
    expression=expr_update(expression,be,alpha)
  if not any(v):
   assert sum((column_values[j].scale(c) for j,c in expression.items()),KP())==rem
   tags=difference
   for j,c in expression.items():
    tags=ktadd(tags,[w.scale(c) for w in column_tags[j]])
   return_raw(target,tags);STAT['newFieldTargetReturns']+=1
   return finish_return(target,tags,power,'complete-finite-original-ideal',
     {'freeKDimension':dimension,'fullIdealRank':len(basis),
      'originalColumnCount':len(column_values),
      'targetIsOriginalDValNumeratorPower':bool(power),
      'allPreviousTargetPowersFailed':failed})
  failed.append(power)
  say('new_whole_QQ_field_positive_target_retained',
   factorIndex=index,targetPower=power,
   remainingVectorProfiles=[kprofile(c) for c in v],
   noClaimOfPhysicalSolution=True)
  if power<dimension:target=target*dn
 say('new_whole_QQ_field_all_prescribed_targets_unresolved',
  factorIndex=index,factor=up(phi),multiplicity=multiplicity,
  wholeFieldDegree=nd,lambdaDegree=dg,freeKDimension=dimension,
  fullIdealRank=len(basis),failedTargetPowers=failed,
  entirePrimaryFiberRetained=True)
 return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
         'status':'retained','reason':'all-fixed-targets-nonzero',
         'lambdaDegree':dg,'freeKDimension':dimension}

answers=[]
for index,(phi,multiplicity) in enumerate(factors):
 tick();answers.append(solve_whole_field(phi,int(multiplicity),index))
retained=[v for v in answers if v['status']=='retained']
say('new_entire_quartic_curve_original_fiber_outcome',
 allWholeFieldResults=answers,retained=retained,
 allPrimaryMultiplicitiesRetained=True,
 parameterizedCurveExcluded=not retained,
 usesPublishedUZeroCompletion=True,
 originalWholeMeanTHeadZeroExcluded=not retained,
 wholeBetaZeroExcluded=False,ordinaryISPClaim=False,
 noOldTargetReplayed=True)
