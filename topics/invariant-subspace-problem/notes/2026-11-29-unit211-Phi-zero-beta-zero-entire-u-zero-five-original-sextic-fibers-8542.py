#!/usr/bin/env python3
"""FIRST entire beta=0,u=0 original five-condition QQ input.

This is the full u=0 branch, NOT PDelta=0 or Q=-2. The exact weight
chart is ell=l, Q=4/(1-l). Only old support l(1-l)(l+3)(3-2l)
is inverted. The TRUE Gram and the full N4 (including both F2 terms)
return E2,E1,N1,EBe,EBo and their new short identities.

G=(N1+2E1)/Q and L=8*A(l)*lambda+B(l) are original identities.
5329*A-(2*d-1107)*d=51264, d=B-(3*l+15)*A, pays A on L=0.
The new F6=B^2+4*l*A*B+4*l*(2-3*l)*A^2 has all five original tags.
Factor F6 completely over QQ once, retain every factor/multiplicity.
For each whole field K, use the true inverse of A and the tagged
lambda-linear relation, then the original monic t-quadratic.
All five originals times BOTH basis elements form the full ideal.
Fixed targets are 1,Dnum,Dnum^2. Only a full five-original return,
then a complete ordinary QQ identity with the field polynomial,
closes a field. All unresolved fields remain.

No C37/H48/W71/PDelta support regenerated. No old gcd or projection.
No modular specialization, chosen complex root, new head or D inverse.
Self-contained ONE absolute120 s / 1GiB before flint import; outer135.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx
NORIGINAL=5
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
 'newCoordinateReturns':0,'newTrueGramShortReturns':0,
 'newFiveOriginalReturns':0,'newLinearUnitIdentityReturns':0,
 'newSexticFactorProducts':0,'newFieldInverses':0,
 'newFieldLinearReturns':0,'newFieldMonicSteps':0,
 'newFieldOriginalColumns':0,'newFieldBasisReturns':0,
 'newFieldTargetReturns':0,'newFieldOrdinaryFiveReturns':0,
 'newFieldLiftedQQFiveReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('ell','lambda','t'),'lex')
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
# Every denominator belongs to the exact old u=0 coefficient chart.
oldpaid=paid
def coeff(v,axis,power):
 v=paid(v);out={}
 for ex,c in v.n.to_dict().items():
  if int(ex[axis])==power:
   e=list(map(int,ex));e[axis]=0;out[tuple(e)]=c
 return R(ctx.from_dict(out),v.d)
def geom_degree(v,axis):
 v=paid(v);return max((int(e[axis]) for e in v.n.to_dict()),default=-1)
def ztag():return [R() for _ in range(NORIGINAL)]
def tagunit(i):
 out=ztag();out[i]=R(1);return out
def tscale(a,c):return [v*c for v in a]
def tadd(a,b):return [a[i]+b[i] for i in range(NORIGINAL)]
def ordinary_original(v,tag):
 assert sumR(tag[i]*RAW[i] for i in range(NORIGINAL))==v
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

# Entire u=0 coefficient chart, retaining all Q and both t roots.
ell,lam,t=R(np),R(lp),R(tp)
u=R(0);s=R(-1);Q=4/(1-ell);delta=1-Q
L=Q-4;m=-ell;M=-Q*ell*ell;bc=M/(4*delta);aw0=1-ell
T0=-L;J=L;P02=-2*L;theta=-ell*Q;kap=bc/ell
PARAM_PAID=np*(1-np)*(np+3)*(3-2*np)
assert Q*(1-ell)==4 and ell==L/Q
assert M==delta*ell*ell-m*m
assert Q-1==(ell+3)/(1-ell)
STAT['newCoordinateReturns']+=4
f=-2*lam;Er=ell-2*lam;T=-lam-ell/2
sigma=1-(1+1/ell)*lam;w=2*lam+ell/2-1
V=-ell+bc*t;A1=2*Er;W1=-ell*Q/2
x=-R(1)/2+kap*t;y=R(1)/2
assert f==u-u/(2*ell)+(2*Q*m/J)*lam
assert Er==(P02*lam+4*s*s*f+s*T0)/Q
assert T==T0*Er/P02-ell
assert sigma==(ell*(lam-R(3)/2)-T)/m
assert x==(theta*V-m*W1)/M and y==(ell*W1-u*V)/M
STAT['newCoordinateReturns']+=6
for value in [Q,delta,L,ell,m,M,bc,T0,J,P02,f,Er,T,sigma,w,V,A1,W1,x,y]:
 paid(value)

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

assert mean(0)==E(0)
assert F2==E(2*f) and d[0]==E(0) and d[1]==E(ell-4*lam-bc*t)
E1e=mean(1);EB=mean(2);EC=mean(3)
assert not E1e.b and EC==EB.conj()
E1=E1e.a;EBe=EB.a;EBo=EB.b
N1e=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1e.b;N1=N1e.a
A2=2*lam*lam-2*lam+1
h=E(lam-R(1)/2,-sigma);k=h.conj()
E2e=bw*(h-1)**2+cw*(k-1)**2-E(A2)
assert not E2e.b;E2=E2e.a
RAW=[paid(v) for v in [E2,E1,N1,EBe,EBo]]
RAW_NUM=[v.n for v in RAW]
LABELS=['true_E2','true_E1','complete_N1','true_EB_even','true_EB_odd']
aE=paid(-bc*ell*Q/(2*delta))
assert aE and coeff(E1,2,2)==aE and geom_degree(E1,2)==2
E1short=aE*t*t+2*bc*(4*lam-1)*t+32*lam*lam-8*ell*lam-ell*ell*Q/2
Beshort=(ell/2-ell*kap-2*kap*kap)*t*t
Beshort+=(kap*(2*ell+4-8*lam)-ell)*t+12*lam+1-Q/2
Boshort=-ell*(Q+2)*t*t/(4*delta*delta)+(ell/delta)*t+4*lam-1
Nshort=-4*bc*bc*t*t/ell-4*bc*(4*lam-1)*t
Nshort+=16*L*lam*lam-4*L*(ell+1)*lam+2*L*(1-ell)
for original,short in [(E1,E1short),(EBe,Beshort),(EBo,Boshort),(N1,Nshort)]:
 assert original==short
 STAT['newTrueGramShortReturns']+=1
Ccoef=2*ell*ell+11*ell+3
E2short=4*Ccoef*lam*lam-4*ell*(5*ell+11)*lam+ell*(ell*ell+11*ell+4)
assert -4*ell*(1-ell)*E2==E2short
STAT['newTrueGramShortReturns']+=1
G=16*lam*lam-8*ell*lam+ell*(2-3*ell)
Gtag=ztag();Gtag[1]=2/Q;Gtag[2]=1/Q
ordinary_original(G,Gtag);STAT['newFiveOriginalReturns']+=1
Avec=2*ell*ell+ell-19
Bvec=6*ell**3+33*ell*ell+31*ell+10
Llin=8*Avec*lam+Bvec
Ltag=ztag();Ltag[0]=-16*(1-ell)
Ltag[1]=-2*Ccoef/(ell*Q);Ltag[2]=-Ccoef/(ell*Q)
ordinary_original(Llin,Ltag);STAT['newFiveOriginalReturns']+=1
dlin=Bvec-(3*ell+15)*Avec
assert dlin==73*ell+295
assert 5329*Avec-(2*dlin-1107)*dlin==51264
assert dlin==Llin-(8*lam+3*ell+15)*Avec
STAT['newLinearUnitIdentityReturns']+=3
F6=Bvec*Bvec+4*ell*Avec*Bvec+4*ell*(2-3*ell)*Avec*Avec
Ftag=tadd(tscale(Gtag,4*Avec*Avec),
          tscale(Ltag,4*ell*Avec+Bvec-8*Avec*lam))
ordinary_original(F6,Ftag);STAT['newFiveOriginalReturns']+=1
assert F6.d==ONE and weight(F6.n)
Funi=unip(F6.n)
assert int(Funi.degree())==6 and Funi[6]==36
Dval=paid(ell*A2-T*T)
assert geom_degree(Dval,2)<=0
say('new_entire_u_zero_true_gram_five_short_identities',
 originalNames=LABELS,originalProfiles=[rp(v) for v in RAW],
 completeF2TermsRetained=True,F2=rp(F2.a),
 trueTQuadraticHead=rp(aE),
 newPureLambdaQuadratic=rp(G),newLambdaLinear=rp(Llin),
 lambdaLinearAllFiveTags=[rp(v) for v in Ltag],
 originalAUnitConstant=51264,
 parameterPaidSupport=pp(PARAM_PAID),physicalD=rp(Dval),
 originalCoordinateChartBidirectional=True,
 noPDeltaOrOldSupportUsed=True,noDInverse=True)
# New sextic is itself a complete ordinary five-original identity.
# Convert its actual rational-original multipliers to original numerators.
for tag in [Gtag,Ltag,Ftag]:
 for v in tag:paid(v)
FnumTags=[paid(Ftag[i]/R(RAW[i].d)) for i in range(NORIGINAL)]
assert sumR(FnumTags[i]*R(RAW_NUM[i]) for i in range(NORIGINAL))==F6
STAT['newFiveOriginalReturns']+=1
say('new_entire_u_zero_sextic_complete_original',
 sextic=up(Funi),allFiveOrdinaryNumeratorTags=[rp(v) for v in FnumTags],
 completeOriginalReturn=True,noUnknownFactorStripped=True,
 allPrimaryMultiplicitiesToBeRetained=True)
facconst,rawfactors=Funi.factor()
factors=sorted([(p,int(mult)) for p,mult in rawfactors],
               key=lambda fm:(int(fm[0].degree()),str(fm[0])))
product=fmpq_poly([facconst])
for phi,mult in factors:
 product*=phi**mult;STAT['newSexticFactorProducts']+=1
assert product==Funi
STAT['newSexticFactorProducts']+=1
say('new_entire_u_zero_sextic_complete_QQ_factors',
 support=up(Funi),factorConstant=str(facconst),
 completeFactors=[{'profile':up(phi),'multiplicity':mult} for phi,mult in factors],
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
 def ktzero():return [KP() for _ in range(NORIGINAL)]
 def ktunit(i):
  v=ktzero();v[i]=KP(1);return v
 def ktadd(a,b):return [a[i]+b[i] for i in range(NORIGINAL)]
 def ktscale(a,c):return [v*c for v in a]
 def return_raw(v,tags):
  assert sum((tags[i]*raw[i] for i in range(NORIGINAL)),KP())==v
 def lift(v):
  data={}
  for (l,tt),c in KP(v).c.items():
   for i in range(int(c.degree())+1):
    if c[i]:data[(i,l,tt)]=c[i]
  return ctx.from_dict(data)
 def finish_return(v,tags,power,reason,extra):
  return_raw(v,tags)
  nt=[tags[i].scale(weight_inverse(RAW[i].d)) for i in range(NORIGINAL)]
  assert sum((nt[i]*rawnum[i] for i in range(NORIGINAL)),KP())==v
  STAT['newFieldOrdinaryFiveReturns']+=1
  # Lift every actual coefficient to QQ[ell,lambda,t], and return the
  # missing whole-field relation explicitly instead of asserting only
  # a coordinate-vector membership.
  lifted=[lift(w) for w in nt]
  phiMP=ctx.from_dict({(i,0,0):phi[i] for i in range(nd+1) if phi[i]})
  trueTarget=ONE if power==0 else Dval.n**power
  difference=trueTarget-sum((lifted[i]*RAW_NUM[i] for i in range(NORIGINAL)),ZERO)
  fieldQuotient=exact(difference,phiMP)
  assert sum((lifted[i]*RAW_NUM[i] for i in range(NORIGINAL)),ZERO)+fieldQuotient*phiMP==trueTarget
  STAT['newFieldLiftedQQFiveReturns']+=1
  say('new_whole_QQ_field_original_target_return',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=nd,targetPower=power,target=kp(v),reason=reason,
   allFiveOrdinaryNumeratorTags=[kp(w) for w in nt],
   liftedQQFiveTagProfiles=[pp(w) for w in lifted],
   liftedQQFieldMultiplier=pp(fieldQuotient),liftedQQTarget=pp(trueTarget),
   completeQQOriginalFivePlusFieldIdentityReturned=True,
   noDInverse=True,allComplexEmbeddingsRetained=True,
   primaryLiftExponent=power*multiplicity if power else 0,
   **extra)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'closed','targetPower':power,'reason':reason,
          'primaryLiftExponent':power*multiplicity if power else 0}

 # New original lambda-linear relation on the whole sextic factor.
 # F6 mod A is B^2; the displayed 51264 identity excludes A=B=0.
 # Thus every surviving field has A!=0, and the actual inverse is returned.
 ak=K(unip(Avec.n));bk=K(unip(Bvec.n))
 assert Avec.d==ONE and Bvec.d==ONE and ak
 i8a=ki(km(K(8),ak))
 g=LP+KP(km(bk,i8a));gt=[cv(v).scale(i8a) for v in Ltag]
 dg=1
 assert g.deg(0)==1 and g.deg(1)==0 and g.coeff(0,1)==KP(1)
 return_raw(g,gt);STAT['newFieldLinearReturns']+=1
 say('new_whole_QQ_field_original_lambda_linear',
  factorIndex=index,factor=up(phi),multiplicity=multiplicity,
  wholeFieldDegree=nd,lambdaLinear=kp(g),lambdaDegree=dg,
  AInverseReturned=True,completeFiveOriginalTags=[kp(v) for v in gt])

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
 for i in range(NORIGINAL):
  for mon in basis_monomials:
   rem,difference=reduce_monic(mon*raw[i])
   tags=ktadd(ktscale(ktunit(i),mon),ktscale(difference,KP(-1)))
   return_raw(rem,tags)
   column_values.append(rem);column_tags.append(tags)
   column_vectors.append(vector(rem));STAT['newFieldOriginalColumns']+=1
 assert len(column_values)==NORIGINAL*dimension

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
 assert dimension==2
 for power in (0,1,2):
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
say('new_entire_u_zero_five_original_fiber_outcome',
 allWholeFieldResults=answers,retained=retained,
 allPrimaryMultiplicitiesRetained=True,
 entireUZeroExcluded=not retained,
 allSurvivingFieldsClosedByTargetOne=all(
  v['status']=='paid-forbidden' or v.get('targetPower')==0 for v in answers),
 wholeBetaZeroExcluded=False,ordinaryISPClaim=False,
 noOldTargetReplayed=True)
