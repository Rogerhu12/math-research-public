#!/usr/bin/env python3
"""NEW entire Q+2(u-1)^2 curve: true EBo monic lambda^2 and same-point fibers.

This input has no mathematical-file dependencies. It rebuilds only the
seven original definitions on the complete s=u-1 chart. It does NOT
regenerate C37/H48/W71, any old projection, or any frozen same-Q Euclid.

The NEW EBo quadratic is monic in lambda by its already-paid coefficient.
Complete E3 and NV are divided by that single quadratic. Their same-root
cross C and the complete NV norm N have t degrees <=2 and <=3 on this
whole curve. Exactly [C,t*C,t^2*C,N,t*N] form one fixed 5x5 adjugate.
Every target is returned to all seven original numerators before final
common cancellation and old-unit-only stripping. Zero/degenerate targets
are retained without replacing the pair.

Every QQ factor is kept with its multiplicity. In its WHOLE number field,
the new same-lambda gcd uses original E2,E3,NV in that fixed order. A
nonconstant gcd together with the true E1 monic t^2 gives a genuine free
2*deg(g) algebra. All seven originals times its full basis are included.
The prescribed targets are 1,Dnum,...,Dnum^dimension. Only a complete
ordinary QQ seven-original-plus-factor identity can close a component.
No chosen root, modular lift, new geometric inverse or D inverse.
ONE absolute 120 s / 1 GiB before flint import; external driver 135 s.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
 'newCoordinateReturns':0,'newSmallScalarReturns':0,'newLambdaMonicSteps':0,'newLambdaRemainderReturns':0,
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
ctx=fmpq_mpoly_ctx.get(('s','lambda','t'),'lex')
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
# declared whole s chart. The published u-zero theorem pays u; all other
# factors are the pullback of the existing beta-zero U support.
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
ss,lam,t=R(np),R(lp),R(tp)
s=ss;u=s+1;Q=-2*s*s
delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
M=2*u*ell-ell*ell*Q-u*u;bc=M/(4*delta);aw0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
PARAM_PAID=(np*(np+1)*(np-2)*(2*np-1)*(np*np-np+1)*
            (2*np*np+1)*(7*np**3-6*np*np+3*np-2))
PAID_VALUES=[s,u,Q,delta,ell,m,M,T0,J,P02,3-2*ell]
for value in PAID_VALUES:
 assert value and weight(value.n) and weight(value.d)
 paid(value);paid(1/value)
assert not Q+2*s*s
assert ell==2-1/s and m==(s*s-s+1)/s
assert M==(7*s**3-6*s*s+3*s-2)/s
assert T0==2*s*(s-2) and J==-6*s*s and P02==-4*s*s*(2*s-1)
STAT['newCoordinateReturns']+=7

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
Dval=paid(ell*A2-T*T);assert geom_degree(Dval,2)<=0
# The complete original NV, including BOTH F2 contributions.
Rval=aa*aa-delta*sigma*sigma
nv_short=2*(Rval*Er-f*(Rval+4*lam-3)-w*(u*aa+theta*sigma))-2*f*E2
assert NV==nv_short
assert geom_degree(E2,2)<=0 and geom_degree(E3,2)<=0 and geom_degree(NV,2)<=0
assert geom_degree(E2,1)<=2 and geom_degree(E3,1)<=3 and geom_degree(NV,1)<=3
STAT['newCoordinateReturns']+=1

# Only the genuinely new true EBo lambda-quadratic is made monic.
hB=paid(-32*u*s*s/J);paid(1/hB)
assert geom_degree(EBo,1)==2 and coeff(EBo,1,2)==hB
qB=paid(EBo/hB)
qa=-coeff(qB,1,1);qb=-coeff(qB,1,0)
assert qB==lam*lam-qa*lam-qb
assert geom_degree(qa,1)<=0 and geom_degree(qb,1)<=0
assert geom_degree(qa,2)<=1 and geom_degree(qb,2)<=1
qtag=tscale(tagunit(6),1/hB)
ordinary_original(qB,qtag);STAT['newLambdaRemainderReturns']+=1
def lambda_monic_remainder(value):
 before=value;rem=value;quot=R()
 while rem and geom_degree(rem,1)>=2:
  tick();d=geom_degree(rem,1)
  term=coeff(rem,1,d)*lam**(d-2)
  rem=rem-term*qB;quot=quot+term
  assert geom_degree(rem,1)<d
  STAT['newLambdaMonicSteps']+=1
 assert before==quot*qB+rem
 assert geom_degree(rem,1)<=1
 return rem,quot
r3,Q3=lambda_monic_remainder(E3)
rV,QV=lambda_monic_remainder(NV)
r3tag=tadd(tagunit(3),tscale(qtag,-Q3))
rVtag=tadd(tagunit(4),tscale(qtag,-QV))
ordinary_original(r3,r3tag);ordinary_original(rV,rVtag)
STAT['newLambdaRemainderReturns']+=2
A3,B3r=coeff(r3,1,0),coeff(r3,1,1)
AV,BV=coeff(rV,1,0),coeff(rV,1,1)
assert r3==A3+B3r*lam and rV==AV+BV*lam

# Two NEW complete same-lambda necessary scalars, with ordinary seven tags.
Csmall=paid(A3*BV-AV*B3r)
Ctag=tadd(tscale(r3tag,BV),tscale(rVtag,-B3r))
Nsmall=paid(AV*AV+qa*AV*BV-qb*BV*BV)
Ntag=tadd(tscale(rVtag,AV+qa*BV-BV*lam),tscale(qtag,BV*BV))
ordinary_original(Csmall,Ctag);ordinary_original(Nsmall,Ntag)
STAT['newSmallScalarReturns']+=2
assert geom_degree(Csmall,1)<=0 and geom_degree(Nsmall,1)<=0
assert geom_degree(Csmall,2)<=2 and geom_degree(Nsmall,2)<=3
say('new_entire_odd_mean_head_curve_original_pair',
 parameterPaidSupport=pp(PARAM_PAID),trueEBoLambdaHead=rp(hB),
 trueMonicLambdaQuadratic=rp(qB),qa=rp(qa),qb=rp(qb),
 completeE3Remainder=rp(r3),completeNVRemainder=rp(rV),
 completeNVIdentityReturned=True,
 cross=rp(Csmall),completeNVNorm=rp(Nsmall),
 crossSevenOriginalTags=[rp(v) for v in Ctag],
 normSevenOriginalTags=[rp(v) for v in Ntag],
 trueE1TQuadraticHead=rp(aE),physicalD=rp(Dval),
 includesEntireQPlusTwoSsquareZero=True,
 usesPublishedEntireUZeroUnit=True,noDInverse=True)

# EXACTLY one fixed capacity 2+3 target, including all degree-drop fibers.
cols=[Csmall,t*Csmall,t*t*Csmall,Nsmall,t*Nsmall]
ctags=[Ctag,tscale(Ctag,t),tscale(Ctag,t*t),Ntag,tscale(Ntag,t)]
M5=[[coeff(v,2,i) for v in cols] for i in range(5)]
for j,v in enumerate(cols):
 assert sumR(M5[i][j]*t**i for i in range(5))==v
target=det(M5)
adj=[((-1)**j)*det(minor(M5,0,j)) for j in range(5)]
for i in range(5):
 assert sumR(M5[i][j]*adj[j] for j in range(5))==(target if i==0 else R())
 STAT['newAdjugateCoordinates']+=1
tag=ztag()
for j in range(5):tag=tadd(tag,tscale(ctags[j],adj[j]))
ordinary_original(target,tag)
assert weight(target.n) and weight(target.d)
if not target:
 say('new_fixed_cross_norm_projection_zero',
  fixedColumns=['C','t_C','t2_C','NVnorm','t_NVnorm'],
  fixedCapacity=[2,3],target=rp(target),
  completeSevenOriginalTags=[rp(v) for v in tag],
  retainedEntireParameterizedCurve=True,
  entireQPlusTwoSsquareZeroExcluded=False,wholeBetaZeroExcluded=False)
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
Cs=unip(left)
say('new_fixed_cross_NVnorm_projection_complete_original',
 fixedColumns=['C','t_C','t2_C','NVnorm','t_NVnorm'],
 fixedCapacity=[2,3],target=rp(target),actualTerminalDenLCM=pp(DEN),
 commonAllSeven=pp(common),parameterPaidRemoved=pp(removed),
 support=pp(left),allSevenNumeratorTags=[rp(v) for v in finaltags],
 includesAllTHeads=True,noOldSupportRegenerated=True)
if int(Cs.degree())==0:
 assert Cs
 say('new_entire_parameter_curve_unit',
  nonzeroConstant=str(Cs[0]),allSevenOrdinaryReturn=True,
  parameterizedCurveExcluded=True,entireQPlusTwoSsquareZeroExcluded=True,usesPublishedEntireUZeroUnit=True,
  wholeBetaZeroExcluded=False)
 raise SystemExit(0)
facconst,rawfactors=Cs.factor()
factors=sorted([(f,m) for f,m in rawfactors],
               key=lambda fm:(int(fm[0].degree()),str(fm[0])))
product=fmpq_poly([facconst])
for phi,mult in factors:
 product*=phi**int(mult);STAT['newProjectionFactorProducts']+=1
assert product==Cs
STAT['newProjectionFactorProducts']+=1
say('new_parameter_support_complete_QQ_factors',support=up(Cs),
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
 KZERO=K();KONE=K(1);KS=K(fmpq_poly([0,1]))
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
 spowers=[KONE]
 def cvpoly(p):
  out={}
  for e,cc in poly(p).to_dict().items():
   n,l,tt=map(int,e)
   while len(spowers)<=n:spowers.append(km(spowers[-1],KS))
   ee=(l,tt)
   out[ee]=ka(out.get(ee,KZERO),km(K(cc),spowers[n]))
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
  # Lift every actual coefficient to QQ[s,lambda,t], and return the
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
 a=KP();ta=ktzero()
 for source_index in [0,3,4]:
  b=raw[source_index];tb=ktunit(source_index)
  assert a.deg(1)<=0 and b.deg(1)<=0
  while b:
   q,r=lambda_div(a,b)
   tr=ktadd(ta,ktscale(tb,-q));return_raw(r,tr)
   STAT['newFieldLambdaTagReturns']+=1
   a,b=b,r;ta,tb=tb,tr
  if a:
   dg=a.deg(0);invlead=ki(a.c[(dg,0)])
   a=a.scale(invlead);ta=[v.scale(invlead) for v in ta]
   assert a.c[(dg,0)]==KONE
   return_raw(a,ta);STAT['newFieldLambdaTagReturns']+=1
  say('new_whole_QQ_field_same_lambda_gcd_checkpoint',
   factorIndex=index,originalIndex=source_index,originalLabel=LABELS[source_index],
   currentGcd=kp(a),currentDegree=a.deg(0),
   allWholeFieldEmbeddingsRetained=True)
  if a and a.deg(0)==0:break
 if not a:
  say('new_whole_QQ_field_lambda_fiber_retained',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=nd,reason='all_three_original_lambda_polynomials_zero',
   allLambdaAndTFibersRetained=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'retained','reason':'all-original-lambda-polynomials-zero'}
 g=a;gt=ta;dg=g.deg(0)
 assert dg<=3 and g.c[(dg,0)]==KONE
 return_raw(g,gt)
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
say('new_entire_odd_mean_head_curve_original_fiber_outcome',
 allWholeFieldResults=answers,retained=retained,
 allPrimaryMultiplicitiesRetained=True,
 entireQPlusTwoSsquareZeroExcluded=not retained,
 allNonforbiddenComponentsReturnedOne=all(
  v['status']=='paid-forbidden' or
  (v['status']=='closed' and v['targetPower']==0) for v in answers),
 usesPublishedEntireUZeroUnit=True,
 physicalDNonzeroRangeOnlyWhenPositiveTargetUsed=True,
 wholeBetaZeroExcluded=False,ordinaryISPClaim=False,
 noOldTargetReplayed=True)
