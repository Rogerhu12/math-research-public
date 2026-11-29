#!/usr/bin/env python3
"""NEW whole Hmix=0 original fibers, including its Q-head degeneration.

No mathematical source dependencies and no execution of an older target.
The two new seeds C3,C4 have complete seven-original-plus-Hmix identities.
The existing monic moment cubic is rebuilt only as a parameter definition.
The fixed order is: s=-1/3 whole quadratic Q algebra; generic QQ(s);
all whole QQ factors of the actual final pure-s cover. Every Q quotient,
including its repeated factors, is retained. No chosen complex root.
Each finite algebra has basis Q^j*zeta^k, j<deg(gQ), k<3, and uses all
six original seeds times its entire basis. Its sole prescribed target is 1.
Terminal identities return to the ordinary seven original numerators and
Hmix, and in a constant field also to its defining phi(s). Only the old
paid product may be used as a positive target/denominator. No D inverse.
ONE absolute 120 seconds / 1 GiB from before flint import; outer 135.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'oldPaidDenominatorChecks':0,
 'newCoordinateReturns':0,'newSeedOrdinaryReturns':0,
 'newMonicCubicTransportReturns':0,'baseFieldInverses':0,
 'QPolynomialDivisions':0,'QPrimaryRemovals':0,'QQuotientInverses':0,
 'newMonicZetaDivisions':0,'newOriginalColumns':0,
 'newLinearBasisReturns':0,'newFiniteTargetReturns':0,
 'newOrdinaryEightReturns':0,'newFinalDenominatorProducts':0,
 'newFinalCommonProducts':0,'newPaidSupportProducts':0,
 'newCoverFactorProducts':0,'newQQNineSourceReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('s','Q','zeta','t'),'lex')
sp,Qp,zp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);dd=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*4,
  'totalDegree':int(v.total_degree()) if v else -1,'terms':len(dd),
  'sha256':hashlib.sha256(str(sorted(dd.items())).encode()).hexdigest()}
def up(p):
 d=int(p.degree());data=[(i,str(p[i])) for i in range(d+1) if p[i]]
 return {'degree':d,'terms':len(data),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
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
  return R(exact(self.n,g)*exact(v.n,h),exact(self.d,h)*exact(v.d,g),False)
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
def pure_s(p):return all(not any(map(int,e[1:])) for e in p.to_dict())
paid_seen=set()
def paid(v):
 v=R(v);assert weight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  dd=v.d
  while int(dd.total_degree())>0:
   tick();g=dd.gcd(OLD_W)
   if int(g.total_degree())==0:break
   dd=exact(dd,g)
  assert dd and int(dd.total_degree())==0,('unpaid weight denominator',pp(dd))
  paid_seen.add(key);STAT['oldPaidDenominatorChecks']+=1
 return v
def coeff(v,axis,power):
 v=R(v);assert all(not int(e[axis]) for e in v.d.to_dict())
 out={}
 for ex,c in v.n.to_dict().items():
  if int(ex[axis])==power:
   e=list(map(int,ex));e[axis]=0;out[tuple(e)]=c
 return R(ctx.from_dict(out),v.d)
def degree(v,axis):
 v=R(v);assert all(not int(e[axis]) for e in v.d.to_dict())
 return max((int(e[axis]) for e in v.n.to_dict()),default=-1)
def ztag():return [R() for _ in range(8)]
def tagunit(i):
 out=ztag();out[i]=R(1);return out
def tscale(a,c):return [v*c for v in a]
def tadd(a,b):return [a[i]+b[i] for i in range(8)]
def ordinary(v,tag):
 assert sumR(tag[i]*RAW8[i] for i in range(8))==v
def det(A):
 if not A:return R(1)
 if len(A)==1:return A[0][0]
 return sumR(((-1)**j)*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
             for j in range(len(A)))
def minor(A,row,col):return [r[:col]+r[col+1:] for i,r in enumerate(A) if i!=row]
def unip(p):
 p=poly(p);assert pure_s(p)
 d=max((int(e[0]) for e in p.to_dict()),default=-1)
 a=[fmpq(0)]*(d+1)
 for e,c in p.to_dict().items():a[int(e[0])]=c
 out=fmpq_poly(a)
 assert sum((poly(out[i])*sp**i for i in range(int(out.degree())+1)),ZERO)==p
 return out
def mp_uni(p):
 return ctx.from_dict({(i,0,0,0):p[i] for i in range(int(p.degree())+1) if p[i]})

s,Q,zeta,t=R(sp),R(Qp),R(zp),R(tp)
u=s+1;delta=1-Q;L=Q-2*s*(s-1);ell=L/Q;m=u-ell
M=2*u*ell-ell*ell*Q-u*u;bc=M/(4*delta)
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
Kq=Q+2*s-2;v=2*u-3
PDelta=J*L-2*s*v*T0;Pplus=Q+2*s*s
BM=-Qp**2+(3*sp**2-4*sp+1)*Qp-4*sp*(sp-1)*(sp**2+1)
OLD_W=(sp*(sp+1)*Qp*(Qp-1)*(Qp+4*sp)*(Qp-2*sp*(sp-1))*
       BM*(Qp+2*sp-2)*(Qp+4*sp*(sp-1))*(Qp-4*sp**2)*
       (Qp+2*sp**2)*(Qp**2-2*sp**2*Qp+8*sp**2*(sp**2+sp-1)))
for value in [s,u,Q,delta,ell,m,M,bc,T0,J,P02,3-2*ell,PDelta,Pplus]:
 paid(value);paid(1/value)
assert Q*M==R(BM)
assert PDelta==Q*Q-2*s*s*Q+8*s*s*(s*s+s-1)

# Centered beta=0 chart. Every denominator has the declared old support.
h0=u-R(1)/2;c=Kq/(2*u)
lamstar=J/(4*ell*Q);klam=J/(4*u*s);lam=lamstar-klam*zeta
f=h0-c*zeta
x=h0-v*zeta+theta*t/(4*delta)
y=R(1)/2+zeta-u*t/(4*delta)
V=ell*x+m*y;Er=f-V+bc*t;A1=2*Er
T=T0*Er/P02-ell;sigma=(ell*(lam-R(3)/2)-T)/m;w=lam-1-T
W1=T0/2+2*u*f
for value in [f,x,y,V,Er,A1,T,sigma,w,W1,lam,klam]:paid(value)
assert f==u-u/(2*ell)+(2*Q*m/J)*lam
assert Er==(P02*lam+4*s*s*f+s*T0)/Q
assert x==(theta*V-m*W1)/M and y==(ell*W1-u*V)/M
assert degree(f,3)<=0 and degree(Er,3)<=0 and degree(sigma,3)<=0
STAT['newCoordinateReturns']+=5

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
bw=E(ell/2,m/(2*delta));cw=bw.conj();aw=E(1-ell)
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
def N4(vv):
 sq=vm(vv,vv);tv=tr(vv)
 return (2*tr(vm(d,sq))-F2*tr(sq)-4*tv*tr(vm(d,vv))
         +2*F2*tv*tv+tr(vm(vv,DK(vv))))
# Do not call an ordinary mean(row1). This is the true dual coefficient:
E1rho=(2*tr(vm(rows[0],rows[1]))-2*Kd[1]
       -4*d[0]*d[1]+2*F2*d[1])
EB=tr(vm(rows[2],rows[2]))-2*Kd[2]-2*vm(d,d)[2]+2*F2*d[2]
EC=tr(vm(rows[3],rows[3]))-2*Kd[3]-2*vm(d,d)[3]+2*F2*d[3]
assert not E1rho.b and EC==EB.conj()
E1,EBe,EBo=E1rho.a,EB.a,EB.b
N1rho=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1rho.b;N1=N1rho.a
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
hv=E(lam-R(1)/2,-sigma);kv=hv.conj()
E2rho=bw*(hv-1)**2+cw*(kv-1)**2-E(A2)
E3rho=bw*(hv-1)**3+cw*(kv-1)**3-E(B3)
NVrho=N4([E(1),E(w),hv,kv])
assert not E2rho.b and not E3rho.b and not NVrho.b
E2,E3,NV=E2rho.a,E3rho.a,NVrho.a
RAW=[paid(a) for a in [E2,E1,N1,E3,NV,EBe,EBo]]
LABELS=['E2','true_dual_E1','complete_N1','E3','complete_NV','EBe','EBo']
for a,cap in [(E2,2),(E3,3),(NV,3)]:
 assert degree(a,3)<=0 and degree(a,2)<=cap

# New whole Hmix branch and its ordinary seven-original tags.
aE=paid(-bc*ell*Q/(2*delta));oStar=paid(ell*s*s/delta)
kO=paid(m*Pplus/(4*delta**2));paid(1/aE);paid(1/oStar);paid(1/kO)
cE=paid(-2*bc*T0/u)
A=[-(2*ell-1)*(Q-2*u*s)/2,
   ((s+3)*Q**2-4*s*u*(s-1)*Q+16*s*s*(s-1)*(s+2))/(u*Q),
   2*(u*u*(ell-1)*J+2*u*Kq*(u-s*ell)+Kq*Kq)/(u*u)]
B=[R(),4*s*(1-ell)+J/u,-2*J/u]
assert E1==aE*t*t+cE*zeta*t+sumR(A[i]*zeta**i for i in range(3))
assert EBo==(kO*t*t+(oStar+(J-4*s*m)*zeta/(2*delta))*t+
             sumR(B[i]*zeta**i for i in range(3)))
STAT['newCoordinateReturns']+=2
Hpoly=(-(3*sp+1)*Qp**3+2*sp*(3*sp**2-2*sp+1)*Qp**2
       -8*sp**2*(sp+1)*(2*sp**2-1)*Qp
       -16*sp**3*(sp-1)*(sp**2+2*sp-1))
hden=paid(2*u*ell**2*Q**2*s**2);hcoef=paid(R(Hpoly)/hden)
assert Q*(2*m*Pplus*T0+ell*Q*u*(4*s*m-J))==R(Hpoly)
rStar=paid(-kO/aE);gamma=paid(cE/aE)
ppoly=sumR(paid((B[i]+rStar*A[i])/oStar)*zeta**i for i in range(3))
dpoly=sumR(paid(A[i]/aE)*zeta**i for i in range(3))
qE=paid(E1/aE);Lcal=paid((EBo+rStar*E1)/oStar)
assert qE==t*t+gamma*zeta*t+dpoly
assert Lcal==(1-hcoef*zeta)*t+ppoly
rR=paid(2*s*v/(ell*Q));cR=paid(-2*bc*PDelta/(u*ell*Q));paid(1/cR)
Rcal=paid(-bc*s*v*t*t/delta+4*bc*(f-(h0-v*zeta))*t-4*(f-u)*Er)
assert 2*Rcal+E1-ell*EBe-m*EBo==R()
Mcal=paid((Rcal-rR*E1)/cR)
qpoly=Mcal-zeta*t
assert degree(qpoly,3)<=0 and degree(qpoly,2)<=2
e0=s*(R(1)/2-ell);e1=2*s*ell-u-c
Rcoeff=[2*e0,2*e1+4*c*e0,4*c*e1]
assert qpoly==sumR(paid((Rcoeff[i]-rR*A[i])/cR)*zeta**i for i in range(3))
RAW8=RAW+[R(Hpoly)];RAWNUM=[a.n for a in RAW]+[Hpoly]
Tq=tscale(tagunit(1),1/aE)
TL=tadd(tscale(tagunit(6),1/oStar),tscale(tagunit(1),rStar/oStar))
TM=tadd(tscale(tagunit(1),-(1+2*rR)/(2*cR)),
        tadd(tscale(tagunit(5),ell/(2*cR)),tscale(tagunit(6),m/(2*cR))))
C3=paid(qpoly-zeta*ppoly)
C4=paid(ppoly**2-gamma*zeta*ppoly+dpoly)
TC3=tadd(TM,tscale(TL,-zeta));TC3[7]=TC3[7]-zeta*zeta*t/hden
TC4=tadd(Tq,tscale(TL,-(t-ppoly+gamma*zeta)))
TC4[7]=TC4[7]-zeta*t*(t-ppoly+gamma*zeta)/hden
aN=paid(N1-2*s*E1);TaN=tadd(tagunit(2),tscale(tagunit(1),-2*s))
SEEDS=[C3,C4,E2,aN,E3,NV]
SEED_TAGS=[TC3,TC4,tagunit(0),TaN,tagunit(3),tagunit(4)]
SEED_NAMES=['new_C3','new_C4','E2','N1_minus_2s_true_E1','E3','complete_NV']
for a,tags,cap in zip(SEEDS,SEED_TAGS,[3,4,2,2,3,3]):
 assert degree(a,3)<=0 and degree(a,2)<=cap
 ordinary(a,tags);STAT['newSeedOrdinaryReturns']+=1

# Necessary existing moment-cubic definition only. No old four-column
# determinant target, H48 factorization, or certificate comparison is run.
cMom=paid(2*P02/(T0*(J-Q)))
HM=[[ell-2,R(),ell-4,cMom*(J*ell-T0)],
    [-2*m,ell-2,-3*m,-cMom*J*m],
    [ell*delta,-2*m,3*ell*delta,-cMom*delta*(J*ell-T0)],
    [R(),ell*delta,-m*delta,cMom*J*m*delta]]
dHM=paid(2*P02*m*delta*(3-2*ell));paid(1/dHM)
vv=[paid(((-1)**j)*det(minor(HM,0,j))/dHM) for j in range(4)]
qZtag=tadd(tscale(tagunit(0),vv[0]*lam+vv[1]*sigma+2*vv[3]*f),
           tadd(tscale(tagunit(3),vv[2]),tscale(tagunit(4),vv[3])))
qZtag=tscale(qZtag,1/((-klam)**3))
qZ=paid(sumR(qZtag[i]*RAW8[i] for i in range(8)))
assert degree(qZ,3)<=0 and degree(qZ,2)==3 and coeff(qZ,2,3)==R(1)
ordinary(qZ,qZtag);STAT['newMonicCubicTransportReturns']+=1
for tags in SEED_TAGS+[qZtag]:
 for a in tags:paid(a)
say('new_entire_Hmix_original_seeds_and_monic_environment',
 oldPaidSupport=pp(OLD_W),HmixPolynomial=pp(Hpoly),
 trueDualE1Explicit=True,newC3=rp(C3),newC4=rp(C4),
 sixFixedSeedNames=SEED_NAMES,sixSeedProfiles=[rp(a) for a in SEEDS],
 samePointMonicZetaCubic=rp(qZ),
 completeSevenPlusHmixSeedTags=[[rp(a) for a in tags] for tags in SEED_TAGS],
 monicCubicSevenTags=[rp(a) for a in qZtag],
 fixedOrder=['whole_s_minus_one_third','generic_QQ_s','all_actual_cover_fields'],
 onlyFiniteTarget='one',allQHeadZeroFibersRetained=True,noDInverse=True,
 noOldH48OrC37OrW71TargetReplayed=True)

# The remaining code is the common whole-Q quotient engine. It does not
# assume that Base[Q]/g is a field; only a verified old-paid inverse is used.
class RatS:
 """The generic coefficient field QQ(s), with actual reduced fractions."""
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,RatS):self.n=n.n;self.d=n.d;return
  n=n if isinstance(n,fmpq_poly) else fmpq_poly([n])
  d=fmpq_poly([1]) if d is None else (d if isinstance(d,fmpq_poly) else fmpq_poly([d]))
  assert d
  if not n:self.n=fmpq_poly();self.d=fmpq_poly([1]);return
  if reduce:
   g=n.gcd(d);nn,r=divmod(n,g);dd,rr=divmod(d,g)
   assert not r and not rr and nn*g==n and dd*g==d;n,d=nn,dd
  lc=d[int(d.degree())];self.n=n*(fmpq(1)/lc);self.d=d*(fmpq(1)/lc)
 def __bool__(self):return bool(self.n)
 def __neg__(self):return RatS(-self.n,self.d,False)
 def __add__(self,v):
  v=RatS(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a,r=divmod(self.d,g);b,rr=divmod(v.d,g)
  assert not r and not rr
  return RatS(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-RatS(v)
 def __rsub__(self,v):return RatS(v)+-self
 def __mul__(self,v):
  v=RatS(v)
  if not self or not v:return RatS()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  a,r=divmod(self.n,g);b,rr=divmod(v.n,h)
  c,rrr=divmod(self.d,h);d,rrrr=divmod(v.d,g)
  assert not r and not rr and not rrr and not rrrr
  return RatS(a*b,c*d,False)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=RatS(v);assert v;STAT['baseFieldInverses']+=1
  return self*RatS(v.d,v.n,False)
 def __rtruediv__(self,v):return RatS(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return RatS(self.n**n,self.d**n,False)
 def __eq__(self,v):
  v=RatS(v);return self.n*v.d==v.n*self.d

def run_whole_model(phi=None,multiplicity=1,index='generic'):
 """All inverses in a constant field use its complete QQ polynomial.

 Qf below is a formal rational-function field used ONLY to build ordinary
 source identities. The finite Q quotient is a separate class AQ: its
 coefficients are never inverted as though AQ were a field.
 """
 generic=phi is None
 if generic:
  Base=RatS;field_degree=None;phiMP=None
 else:
  phi=phi*(fmpq(1)/phi[int(phi.degree())])
  field_degree=int(phi.degree());assert field_degree>0
  phiMP=mp_uni(phi);inverse_cache={}
  class NF:
   def __init__(self,a=0):
    if isinstance(a,NF):self.a=a.a;return
    self.a=(a if isinstance(a,fmpq_poly) else fmpq_poly([a]))%phi
   def __bool__(self):return bool(self.a)
   def __neg__(self):return NF(-self.a)
   def __add__(self,v):return NF(self.a+NF(v).a)
   __radd__=__add__
   def __sub__(self,v):return NF(self.a-NF(v).a)
   def __rsub__(self,v):return NF(v)-self
   def __mul__(self,v):return NF(self.a*NF(v).a)
   __rmul__=__mul__
   def inv(self):
    assert self;key=str(self.a)
    if key not in inverse_cache:
     aa,bb=phi,self.a;ss0,ss1=fmpq_poly(),fmpq_poly([1])
     while bb:
      tick();qq,rr=divmod(aa,bb);assert aa==qq*bb+rr
      aa,bb=bb,rr;ss0,ss1=ss1,ss0-qq*ss1
     assert int(aa.degree())==0 and aa[0]
     out=NF(ss0*(fmpq(1)/aa[0]))
     assert out*self==NF(1)
     inverse_cache[key]=out;STAT['baseFieldInverses']+=1
    return inverse_cache[key]
   def __truediv__(self,v):return self*NF(v).inv()
   def __rtruediv__(self,v):return NF(v)/self
   def __pow__(self,n):
    assert isinstance(n,int) and n>=0
    out=NF(1);a=self
    while n:
     if n&1:out=out*a
     n//=2
     if n:a=a*a
    return out
   def __eq__(self,v):return self.a==NF(v).a
  Base=NF
 B0,B1=Base(),Base(1);BS=Base(fmpq_poly([0,1]))
 def bp(a):
  a=Base(a)
  return {'numerator':up(a.n),'denominator':up(a.d)} if generic else up(a.a)
 def btoken(a):
  a=Base(a)
  if generic:return (str(a.n),str(a.d))
  return str(a.a)
 def trim(a):
  a=[Base(c) for c in a]
  while a and not a[-1]:a.pop()
  return a
 def pa(a,b):
  n=max(len(a),len(b));out=[B0]*n
  for i in range(n):out[i]=(a[i] if i<len(a) else B0)+(b[i] if i<len(b) else B0)
  return trim(out)
 def pn(a):return [-c for c in a]
 def ps(a,b):return pa(a,pn(b))
 def pm(a,b):
  if not a or not b:return []
  out=[B0]*(len(a)+len(b)-1)
  for i,c in enumerate(a):
   if c:
    for j,d in enumerate(b):
     if d:out[i+j]=out[i+j]+c*d
  return trim(out)
 def pc(a,c):return trim([v*Base(c) for v in a])
 def ppower(a,n):
  assert isinstance(n,int) and n>=0
  out=[B1]
  while n:
   if n&1:out=pm(out,a)
   n//=2
   if n:a=pm(a,a)
  return out
 def pd(a,b):
  tick();a=trim(a);b=trim(b);assert b
  if len(a)<len(b):
   STAT['QPolynomialDivisions']+=1;return [],a
  if len(b)==1:
   out=pc(a,B1/b[0]);assert pm(out,b)==a
   STAT['QPolynomialDivisions']+=1;return out,[]
  before=list(a);out=[B0]*max(0,len(a)-len(b)+1);ilc=B1/b[-1]
  while a and len(a)>=len(b):
   shift=len(a)-len(b);c=a[-1]*ilc;out[shift]=out[shift]+c
   a=ps(a,[B0]*shift+pc(b,c))
  out=trim(out);assert pa(pm(out,b),a)==before
  STAT['QPolynomialDivisions']+=1;return out,a
 def pe(a,b):
  q,r=pd(a,b);assert not r and pm(q,b)==trim(a);return q
 def pmonic(a):
  a=trim(a);return pc(a,B1/a[-1]) if a else []
 def pgcd(a,b):
  a,b=trim(a),trim(b)
  if (len(a)==1 or len(b)==1):return [B1]
  while b:
   _,r=pd(a,b);a,b=b,r
  return pmonic(a)
 def pxgcd(a,b):
  a,b=trim(a),trim(b);oa,ob=list(a),list(b)
  s0,s1=[B1],[];t0,t1=[],[B1]
  while b:
   q,r=pd(a,b);a,b=b,r
   s0,s1=s1,ps(s0,pm(q,s1));t0,t1=t1,ps(t0,pm(q,t1))
  if not a:return [],[],[]
  c=B1/a[-1];a,s0,t0=pc(a,c),pc(s0,c),pc(t0,c)
  assert pa(pm(s0,oa),pm(t0,ob))==a
  return a,s0,t0
 def pprofile(a):
  a=trim(a);data=[(i,btoken(c)) for i,c in enumerate(a) if c]
  return {'Qdegree':len(a)-1,'Qterms':len(data),
   'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 class Qf:
  def __init__(self,n=0,d=None,reduce=True):
   if isinstance(n,Qf):self.n=n.n;self.d=n.d;return
   n=trim(n if isinstance(n,list) else [Base(n)])
   d=[B1] if d is None else trim(d if isinstance(d,list) else [Base(d)])
   assert d
   if not n:self.n=[];self.d=[B1];return
   if len(d)==1:self.n=pc(n,B1/d[0]);self.d=[B1];return
   if reduce:
    g=pgcd(n,d);n=pe(n,g);d=pe(d,g)
   lc=B1/d[-1];self.n=pc(n,lc);self.d=pc(d,lc)
  def __bool__(self):return bool(self.n)
  def __neg__(self):return Qf(pn(self.n),self.d,False)
  def __add__(self,v):
   v=Qf(v)
   if not self:return v
   if not v:return self
   if self.d==v.d:return Qf(pa(self.n,v.n),self.d)
   g=pgcd(self.d,v.d);a=pe(self.d,g);b=pe(v.d,g)
   return Qf(pa(pm(self.n,b),pm(v.n,a)),pm(a,v.d))
  __radd__=__add__
  def __sub__(self,v):return self+-Qf(v)
  def __rsub__(self,v):return Qf(v)+-self
  def __mul__(self,v):
   v=Qf(v)
   if not self or not v:return Qf()
   if self.d==[B1] and v.d==[B1]:return Qf(pm(self.n,v.n),[B1],False)
   g=pgcd(self.n,v.d);h=pgcd(v.n,self.d)
   return Qf(pm(pe(self.n,g),pe(v.n,h)),pm(pe(self.d,h),pe(v.d,g)),False)
  __rmul__=__mul__
  def __truediv__(self,v):
   v=Qf(v);assert v;return self*Qf(v.d,v.n,False)
  def __rtruediv__(self,v):return Qf(v)/self
  def __pow__(self,n):
   assert isinstance(n,int) and n>=0
   return Qf(ppower(self.n,n),ppower(self.d,n),False)
  def __eq__(self,v):
   v=Qf(v);return pm(self.n,v.d)==pm(v.n,self.d)
 class GP:
  """Ordinary polynomials in (zeta,t) over formal Base(Q)."""
  def __init__(self,v=0):
   if isinstance(v,GP):self.c=dict(v.c);return
   if isinstance(v,dict):
    self.c={tuple(map(int,e)):Qf(c) for e,c in v.items() if Qf(c)}
   else:
    c=Qf(v);self.c={(0,0):c} if c else {}
  def __bool__(self):return bool(self.c)
  def __neg__(self):return GP({e:-c for e,c in self.c.items()})
  def __add__(self,v):
   v=GP(v);out=dict(self.c)
   for e,c in v.c.items():out[e]=out.get(e,Qf())+c
   return GP(out)
  __radd__=__add__
  def __sub__(self,v):return self+-GP(v)
  def __rsub__(self,v):return GP(v)+-self
  def __mul__(self,v):
   v=GP(v);out={}
   for e,c in self.c.items():
    for f,d in v.c.items():
     a=(e[0]+f[0],e[1]+f[1]);out[a]=out.get(a,Qf())+c*d
   return GP(out)
  __rmul__=__mul__
  def scale(self,c):return GP({e:v*Qf(c) for e,v in self.c.items()})
  def __pow__(self,n):
   assert isinstance(n,int) and n>=0
   out=GP(1);a=self
   while n:
    if n&1:out=out*a
    n//=2
    if n:a=a*a
   return out
  def __eq__(self,v):
   v=GP(v);return self.c.keys()==v.c.keys() and all(c==v.c[e] for e,c in self.c.items())
  def deg(self,axis):return max((e[axis] for e in self.c),default=-1)
  def coefficient(self,axis,power):
   out={}
   for e,c in self.c.items():
    if e[axis]==power:
     a=list(e);a[axis]=0;out[tuple(a)]=c
   return GP(out)
 def gprofile(v):
  v=GP(v);data=[(e,pprofile(c.n),pprofile(c.d)) for e,c in sorted(v.c.items())]
  return {'zetaDegree':v.deg(0),'tDegree':v.deg(1),'geometricTerms':len(data),
   'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 ZP=GP({(1,0):Qf(1)});TP=GP({(0,1):Qf(1)})
 sPowers=[B1]
 def cvpoly(p):
  out={}
  for e,c in poly(p).to_dict().items():
   si,qi,zi,ti=map(int,e)
   while len(sPowers)<=si:sPowers.append(sPowers[-1]*BS)
   key=(zi,ti);row=out.setdefault(key,[])
   while len(row)<=qi:row.append(B0)
   row[qi]=row[qi]+Base(c)*sPowers[si]
  return GP({e:Qf(trim(a)) for e,a in out.items()})
 def weightpoly(p):
  assert weight(p);g=cvpoly(p)
  assert g.deg(0)<=0 and g.deg(1)<=0
  value=g.c.get((0,0),Qf());assert value.d==[B1]
  return value.n
 def cv(v):
  v=R(v);assert weight(v.d)
  den=weightpoly(v.d);assert den
  return cvpoly(v.n).scale(Qf([B1],den))
 def gtags(v):return [cv(a) for a in v]
 def gsum(v):return sum(v,GP())
 HR=weightpoly(Hpoly);Pall=weightpoly(OLD_W)
 # Detect an identically forbidden whole constant field before attempting
 # any raw denominator inverse there.
 if not Pall:
  assert not generic
  quotient=exact(OLD_W,phiMP)
  assert quotient*phiMP==OLD_W
  STAT['newQQNineSourceReturns']+=1
  say('new_whole_Hmix_constant_field_old_unit_forbidden',
   fieldIndex=index,field=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=field_degree,oldPaidTarget=pp(OLD_W),
   ordinaryPhiMultiplier=pp(quotient),allEmbeddingsRetained=True)
  return {'status':'paid-forbidden','index':index,'factor':up(phi),
          'multiplicity':multiplicity}
 raw=[cv(a) for a in RAW8];rawnum=[cvpoly(a) for a in RAWNUM]
 seed=[cv(a) for a in SEEDS];stags=[gtags(v) for v in SEED_TAGS]
 qz=cv(qZ);qtags=gtags(qZtag)
 for a,tags in zip(seed,stags):
  assert gsum(tags[i]*raw[i] for i in range(8))==a
 assert gsum(qtags[i]*raw[i] for i in range(8))==qz
 assert qz.deg(1)<=0 and qz.deg(0)==3 and qz.coefficient(0,3)==GP(1)
 def lift_base_to_R(a):
  assert generic;a=Base(a)
  return R(mp_uni(a.n),mp_uni(a.d))
 def lift_qpoly_to_R(a):
  return sumR(lift_base_to_R(c)*Q**i for i,c in enumerate(a) if c)
 def lift_generic(v):
  assert generic
  return sumR((lift_qpoly_to_R(c.n)/lift_qpoly_to_R(c.d))*zeta**e[0]*t**e[1]
              for e,c in GP(v).c.items())
 def lift_constant_polynomial(v):
  assert not generic;out={}
  for (zi,ti),cc in GP(v).c.items():
   assert cc.d==[B1]
   for qi,aa in enumerate(cc.n):
    for si in range(int(aa.a.degree())+1):
     if aa.a[si]:out[(si,qi,zi,ti)]=out.get((si,qi,zi,ti),fmpq(0))+aa.a[si]
  return ctx.from_dict(out)

 if not HR:
  say('new_whole_Hmix_zero_Q_polynomial_retained',
   fieldIndex=index,field=None if generic else up(phi),
   multiplicity=multiplicity,entireQAndGeometricFiberRetained=True)
  return {'status':'retained','index':index,'reason':'entire-H-polynomial-zero'}
 lcH=HR[-1];H0=pmonic(HR);G=list(H0);removals=[]
 while len(G)>1:
  tick();bad=pgcd(G,Pall)
  if len(bad)<=1:break
  old=list(G);G=pe(G,bad);assert pm(G,bad)==old
  removals.append(pprofile(bad));STAT['QPrimaryRemovals']+=1
 assert len(pgcd(G,Pall))==1
 badAll=pe(H0,G)
 assert pm(G,badAll)==H0
 # This real divisibility pays the whole removed primary, not just its roots.
 paidPower=ppower(Pall,max(0,len(H0)-1))
 paidQuotient=pe(paidPower,badAll)
 assert pm(paidQuotient,badAll)==paidPower
 say('new_whole_Hmix_Q_quotient',
  fieldIndex=index,field=None if generic else up(phi),
  multiplicity=multiplicity,wholeFieldDegree=field_degree,
  originalH=pprofile(HR),actualQDegree=len(HR)-1,
  entireGoodQPolynomial=pprofile(G),goodQDegree=len(G)-1,
  wholeRemovedPrimary=pprofile(badAll),primaryRemovalSteps=removals,
  removedPrimaryDividesOldPaidPower=max(0,len(H0)-1),
  allGoodQMultiplicitiesRetained=True,noQRootSelected=True)

 def finish(tags,reason,extra):
  """Return the actual merged eight ordinary source multipliers."""
  assert gsum(tags[i]*raw[i] for i in range(8))==GP(1)
  STAT['newOrdinaryEightReturns']+=1
  if generic:
   lifted=[lift_generic(a) for a in tags]
   ordinary(R(1),lifted);STAT['newOrdinaryEightReturns']+=1
   nt=[lifted[i]/R(RAW8[i].d) for i in range(8)]
   DEN=ONE
   for a in nt:
    assert weight(a.d)
    DEN=exact(DEN,DEN.gcd(a.d))*a.d
   omegas=[exact(DEN,a.d)*a.n for a in nt];left=DEN
   STAT['newFinalDenominatorProducts']+=8
   assert sum((omegas[i]*RAWNUM[i] for i in range(8)),ZERO)==left
   STAT['newOrdinaryEightReturns']+=1
   common=left
   for a in omegas:common=common.gcd(a)
   left=exact(left,common);omegas=[exact(a,common) for a in omegas]
   STAT['newFinalCommonProducts']+=9
   assert sum((omegas[i]*RAWNUM[i] for i in range(8)),ZERO)==left
   STAT['newOrdinaryEightReturns']+=1
   removed=ONE
   while int(left.total_degree())>0:
    tick();gg=left.gcd(OLD_W)
    if int(gg.total_degree())==0:break
    left=exact(left,gg);removed*=gg;STAT['newPaidSupportProducts']+=1
   finaltags=[paid(R(a,removed)) for a in omegas]
   assert sumR(finaltags[i]*R(RAWNUM[i]) for i in range(8))==R(left)
   assert pure_s(left) and left
   STAT['newOrdinaryEightReturns']+=1
   Cs=unip(left)
   say('new_generic_Hmix_terminal_pure_s_original_cover',
    reason=reason,actualFinalEightDenominatorLCM=pp(DEN),
    commonAllEight=pp(common),onlyOldPaidRemoved=pp(removed),
    pureSCover=up(Cs),coverOrdinaryProfile=pp(left),
    finalSevenNumeratorAndHmixMultipliers=[rp(a) for a in finaltags],
    allUnpaidPureSPolesRetained=True,noGenericEmptyToGlobalEmptyInference=True,
    **extra)
   return {'status':'cover','cover':Cs,'index':index}
  nt=[tags[i].scale(Qf([B1],weightpoly(RAW8[i].d))) for i in range(8)]
  assert gsum(nt[i]*rawnum[i] for i in range(8))==GP(1)
  DEN=[B1]
  for a in nt:
   for cc in a.c.values():DEN=pm(pe(DEN,pgcd(DEN,cc.d)),cc.d)
  DEN=pmonic(DEN);rest=list(DEN);power=0
  while len(rest)>1:
   tick();gg=pgcd(rest,Pall)
   assert len(gg)>1,('unpaid terminal Q denominator',pprofile(rest))
   rest=pe(rest,gg);power+=1
  actualTarget=ppower(Pall,power);denQuotient=pe(actualTarget,DEN)
  assert pm(denQuotient,DEN)==actualTarget
  ordinaryTags=[a.scale(Qf(actualTarget)) for a in nt]
  for a in ordinaryTags:
   assert all(cc.d==[B1] for cc in a.c.values())
  assert gsum(ordinaryTags[i]*rawnum[i] for i in range(8))==GP(Qf(actualTarget))
  STAT['newOrdinaryEightReturns']+=1
  lifted=[lift_constant_polynomial(a) for a in ordinaryTags]
  trueTarget=OLD_W**power
  difference=trueTarget-sum((lifted[i]*RAWNUM[i] for i in range(8)),ZERO)
  phiQuotient=exact(difference,phiMP)
  assert sum((lifted[i]*RAWNUM[i] for i in range(8)),ZERO)+phiQuotient*phiMP==trueTarget
  STAT['newQQNineSourceReturns']+=1
  say('new_whole_Hmix_constant_field_ordinary_original_return',
   fieldIndex=index,field=up(phi),multiplicity=multiplicity,
   wholeFieldDegree=field_degree,reason=reason,
   finiteTarget='one',ordinaryQQTargetOldPaidPower=power,
   actualTerminalQDenominatorLCM=pprofile(DEN),
   allSevenAndHmixOrdinaryMultipliers=[gprofile(a) for a in ordinaryTags],
   liftedQQSevenAndHmixMultiplierProfiles=[pp(a) for a in lifted],
   liftedQQPhiMultiplier=pp(phiQuotient),liftedQQTarget=pp(trueTarget),
   completeOrdinaryQQSevenPlusHmixPlusPhiReturned=True,
   allFieldEmbeddingsAndPrimaryMultiplicitiesRetained=True,noDInverse=True,
   **extra)
  return {'status':'closed','index':index,'factor':up(phi),
          'multiplicity':multiplicity,'ordinaryOldPaidTargetPower':power}
 if len(G)==1:
  # H has no physically possible Q component. A formal fraction is used
  # only here; finish returns its actual old-paid positive target.
  tags=[GP() for _ in range(8)];tags[7]=GP(Qf([B1],HR))
  return finish(tags,'entire-Q-primary-old-unit-removal',{'freeBaseDimension':0})

 dq=len(G)-1;assert 1<=dq<=3
 class AQ:
  """The complete, possibly nonreduced and nonfield, Base[Q]/G."""
  def __init__(self,v=0):
   if isinstance(v,AQ):self.a=list(v.a);return
   aa=trim(v if isinstance(v,list) else [Base(v)])
   self.a=pd(aa,G)[1] if len(aa)>=len(G) else aa
  def __bool__(self):return bool(self.a)
  def __neg__(self):return AQ(pn(self.a))
  def __add__(self,v):return AQ(pa(self.a,AQ(v).a))
  __radd__=__add__
  def __sub__(self,v):return AQ(ps(self.a,AQ(v).a))
  def __rsub__(self,v):return AQ(v)-self
  def __mul__(self,v):return AQ(pm(self.a,AQ(v).a))
  __rmul__=__mul__
  def __pow__(self,n):
   assert isinstance(n,int) and n>=0
   out=AQ(1);aa=self
   while n:
    if n&1:out=out*aa
    n//=2
    if n:aa=aa*aa
   return out
  def __eq__(self,v):return self.a==AQ(v).a
 AQ0,AQ1=AQ(),AQ(1)
 qden_cache={}
 def aq_value(c):
  c=Qf(c)
  if c.d==[B1]:return AQ(c.n)
  key=str([btoken(a) for a in c.d])
  if key not in qden_cache:
   rest=list(c.d)
   while len(rest)>1:
    gg=pgcd(rest,Pall)
    assert len(gg)>1,('non-old-paid Q denominator before quotient',pprofile(rest))
    rest=pe(rest,gg)
   gg,aa,bb=pxgcd(G,c.d);assert gg==[B1]
   inv=AQ(bb);assert inv*AQ(c.d)==AQ1
   qden_cache[key]=inv;STAT['QQuotientInverses']+=1
  return AQ(c.n)*qden_cache[key]
 def ztrim(a):
  a=[AQ(c) for c in a]
  while a and not a[-1]:a.pop()
  return a
 def za(a,b):
  n=max(len(a),len(b))
  return ztrim([(a[i] if i<len(a) else AQ0)+(b[i] if i<len(b) else AQ0)
                for i in range(n)])
 def zneg(a):return [-c for c in a]
 def zm(a,b):
  if not a or not b:return []
  out=[AQ0]*(len(a)+len(b)-1)
  for i,c in enumerate(a):
   for j,dd in enumerate(b):out[i+j]=out[i+j]+c*dd
  return ztrim(out)
 def zscale(a,c):return ztrim([v*AQ(c) for v in a])
 def zcv(v):
  v=GP(v);assert v.deg(1)<=0
  a=[AQ0]*(v.deg(0)+1)
  for (zi,ti),c in v.c.items():
   assert ti==0;a[zi]=aq_value(c)
  return ztrim(a)
 monic=zcv(qz);assert len(monic)==4 and monic[-1]==AQ1
 def zreduce(a):
  before=ztrim(a);rem=list(before);quot=[AQ0]*max(0,len(rem)-3)
  while len(rem)>=4:
   tick();shift=len(rem)-4;cc=rem[-1]
   quot[shift]=quot[shift]+cc
   rem=za(rem,[AQ0]*shift+zneg(zscale(monic,cc)))
  quot=ztrim(quot)
  assert za(zm(quot,monic),rem)==before
  STAT['newMonicZetaDivisions']+=1
  return rem,quot
 dimension=3*dq
 def vector(a):
  a=ztrim(a);assert len(a)<=3
  out=[B0]*dimension
  for k,c in enumerate(a):
   assert len(c.a)<=dq
   for j,bb in enumerate(c.a):out[k*dq+j]=bb
  assert ztrim([AQ(out[k*dq:(k+1)*dq]) for k in range(3)])==a
  return out
 seedAQ=[zcv(a) for a in seed]
 column_vectors=[];column_profiles=[];column_indices=[]
 for i in range(6):
  for k in range(3):
   for j in range(dq):
    qmon=AQ([B0]*j+[B1])
    before=[AQ0]*k+zscale(seedAQ[i],qmon)
    rem,quot=zreduce(before)
    assert za(zm(quot,monic),rem)==ztrim(before)
    vec=vector(rem);column_vectors.append(vec);column_indices.append((i,j,k))
    column_profiles.append({'seed':SEED_NAMES[i],'Qpower':j,'zetaPower':k,
     'sha256':hashlib.sha256(str([btoken(c) for c in vec]).encode()).hexdigest()})
    STAT['newOriginalColumns']+=1
 assert len(column_vectors)==6*dimension
 def expr_add(e,other,scale):
  out=dict(e)
  for j,c in other.items():out[j]=out.get(j,B0)+scale*c
  return {j:c for j,c in out.items() if c}
 basis={};processed=0
 for j,col in enumerate(column_vectors):
  tick();processed+=1;vv=list(col);ex={j:B1}
  for pivot in sorted(basis):
   alpha=vv[pivot]
   if alpha:
    bv,be=basis[pivot]
    vv=[vv[i]-alpha*bv[i] for i in range(dimension)]
    ex=expr_add(ex,be,-alpha)
  pivot=next((i for i,c in enumerate(vv) if c),None)
  if pivot is None:
   for i in range(dimension):
    assert sum((c*column_vectors[jj][i] for jj,c in ex.items()),B0)==B0
   continue
  inv=B1/vv[pivot];vv=[c*inv for c in vv];ex={jj:c*inv for jj,c in ex.items()}
  for i in range(dimension):
   assert sum((c*column_vectors[jj][i] for jj,c in ex.items()),B0)==vv[i]
  assert vv[pivot]==B1
  basis[pivot]=(vv,ex);STAT['newLinearBasisReturns']+=1
  if len(basis)==dimension:break
 say('new_whole_Hmix_complete_six_seed_finite_ideal',
  fieldIndex=index,field=None if generic else up(phi),
  multiplicity=multiplicity,wholeFieldDegree=field_degree,
  entireQDegree=dq,monicZetaDegree=3,freeBaseDimension=dimension,
  QQDimension=None if generic else field_degree*dimension,
  allOriginalColumnCount=len(column_vectors),processedLinearColumns=processed,
  actualIdealRank=len(basis),fixedSeedOrder=SEED_NAMES,
  completeColumnProfiles=column_profiles,
  actualNewC3AndC4Included=True,allQAndZetaMultiplicitiesRetained=True)
 vv=[B1]+[B0]*(dimension-1);ex={}
 for pivot in sorted(basis):
  alpha=vv[pivot]
  if alpha:
   bv,be=basis[pivot]
   vv=[vv[i]-alpha*bv[i] for i in range(dimension)]
   ex=expr_add(ex,be,alpha)
 if any(vv):
  say('new_whole_Hmix_one_target_retained',
   fieldIndex=index,field=None if generic else up(phi),multiplicity=multiplicity,
   freeBaseDimension=dimension,idealRank=len(basis),
   actualOneRemainder=[bp(c) for c in vv],
   entireUnresolvedFiberRetained=True,noAlternativeTargetOrOrderUsed=True)
  return {'status':'retained','index':index,'reason':'fixed-one-target-nonzero',
          'freeBaseDimension':dimension,'idealRank':len(basis)}
 for i in range(dimension):
  assert sum((c*column_vectors[jj][i] for jj,c in ex.items()),B0)==(B1 if i==0 else B0)
 STAT['newFiniteTargetReturns']+=1
 omegas=[GP() for _ in range(6)]
 for jj,c0 in ex.items():
  i,j,k=column_indices[jj]
  omegas[i]=omegas[i]+GP({(k,0):Qf([B0]*j+[c0])})
 combination=gsum(omegas[i]*seed[i] for i in range(6))-GP(1)
 # Ordinary monic division, outside the finite quotient. This restores
 # the complete q_zeta source, rather than trusting a coordinate vector.
 before=combination;rem=before;qquot=GP()
 while rem and rem.deg(0)>=3:
  tick();dd=rem.deg(0);term=rem.coefficient(0,dd)*ZP**(dd-3)
  rem=rem-term*qz;qquot=qquot+term
  assert rem.deg(0)<dd
 assert before==qquot*qz+rem and rem.deg(1)<=0 and rem.deg(0)<=2
 qLambda={}
 for e,cc in rem.c.items():
  quotient=pe(cc.n,G)
  qLambda[e]=Qf(quotient,cc.d)
 lamQ=GP(qLambda)
 assert rem==lamQ.scale(Qf(G))
 tags=[GP() for _ in range(8)]
 for i in range(6):
  tags=[tags[j]+omegas[i]*stags[i][j] for j in range(8)]
 tags=[tags[j]-qquot*qtags[j] for j in range(8)]
 # HR=lcH*badAll*G. badAll has already been returned as a divisor of
 # an old-paid positive power; no new Q factor is made a physical unit.
 tags[7]=tags[7]-lamQ.scale(Qf([B1],pc(badAll,lcH)))
 assert gsum(tags[i]*raw[i] for i in range(8))==GP(1)
 STAT['newOrdinaryEightReturns']+=1
 return finish(tags,'new-six-seed-complete-finite-ideal',
  {'freeBaseDimension':dimension,'actualIdealRank':len(basis),
   'allOriginalColumnCount':len(column_vectors),
   'selectedOriginalColumns':[list(column_indices[j]) for j in sorted(ex)],
   'fullOrdinaryMonicCubicQuotientReturned':True,
   'wholeGoodQDivisibilityReturned':True})

# Fixed order. The Q-head fiber is not postponed or discarded.
special_phi=fmpq_poly([1,3])
special=run_whole_model(special_phi,1,'special_s_minus_one_third')
generic=run_whole_model(None,1,'generic')
answers=[special]
if generic['status']!='cover':
 say('new_entire_Hmix_original_outcome',
  genericResult=generic,completedWholeFieldResults=answers,
  entireHmixExcluded=False,retained=['generic-whole-Hmix'],
  noOldTargetReplayed=True,noDInverse=True,wholeBetaZeroExcluded=False)
 raise SystemExit(0)
Cs=generic['cover'];assert Cs
if int(Cs.degree())==0:
 say('new_entire_Hmix_original_outcome',
  pureSCover=up(Cs),completedWholeFieldResults=answers,retained=[],
  genericOrdinaryCoverIsNonzeroConstant=True,entireHmixExcluded=True,
  noOldTargetReplayed=True,noDInverse=True,wholeBetaZeroExcluded=False)
 raise SystemExit(0)
facconst,factor_list=Cs.factor()
factors=sorted([(p,int(e)) for p,e in factor_list],
               key=lambda pe0:(int(pe0[0].degree()),str(pe0[0])))
product=fmpq_poly([facconst])
for phi,mult in factors:
 product*=phi**mult;STAT['newCoverFactorProducts']+=1
assert product==Cs
STAT['newCoverFactorProducts']+=1
say('new_Hmix_terminal_cover_complete_QQ_factors',
 actualPureSCover=up(Cs),factorConstant=str(facconst),
 completeFactors=[{'profile':up(phi),'multiplicity':mult} for phi,mult in factors],
 allPrimaryMultiplicitiesRetained=True,
 noCoefficientPayloadOrOldSupportFetched=True)
special_monic=special_phi*(fmpq(1)/special_phi[int(special_phi.degree())])
retained=[]
for index,(phi,mult) in enumerate(factors):
 tick();monic=phi*(fmpq(1)/phi[int(phi.degree())])
 if monic==special_monic:
  answer=dict(special);answer['multiplicity']=mult
  answer['reusesCompletedSpecialFieldWithoutExecution']=True
 else:
  answer=run_whole_model(phi,mult,index)
 answers.append(answer)
 if answer['status']=='retained':retained.append(answer)
say('new_entire_Hmix_original_outcome',
 actualPureSCover=up(Cs),completedWholeFieldResults=answers,retained=retained,
 entireHmixExcluded=not retained,
 allOriginalPrimaryMultiplicitiesPreservedByUnitLift=True,
 everyClosedFieldHasOrdinaryQQSevenPlusHmixPlusPhiIdentity=True,
 entireQHeadZeroFiberIncluded=True,noDInverse=True,
 wholeBetaZeroExcluded=False,ordinaryISPClaim=False,noOldTargetReplayed=True)

