#!/usr/bin/env python3
"""FIRST NEW full W/b0/f0 TWELVE-original same-lambda TWO-by-TWENTY module.
Fp1009; zero dependencies; one absolute 120 s / 1 GiB, outer 135 s.
NEW complete target contains true N1, full NV and ALL FOUR singleton N/P.
No CNP/C7 four-scalar joint tail, Gnu 32-minor tail, or old R6/NS/Nlow
execution is resumed. R6/weighted/Low identities are necessary definitions
inside the new full twelve-source model, never separate old targets.

GLOBAL Fp[e,k] qd,d0,X,20 columns and every ordinary twelve-source label
are constructed BEFORE passing to Fp(e)[k]. Whole new e fields specialize
these same complete global objects; no generic e pole is inverted there.
Direct labelled TWO-ROW module Hermite operations only: no Fitting-as-ann,
no scalar-minor projection, no k-polynomial inverse or selected k root.
Fixed targets: e0; if not a member and rank 2, T^n e0 with
n=deg(g)+deg(h). T represents the literal old-unit polynomial
W=S_old*qd^3*dD*lambda*D. Fixed full 20-column order is declared below.
Only a complete ordinary return to UNREDUCED W^n and all twelve originals
may produce a pure-e cover, from the ACTUAL terminal multipliers.
All new whole e factors, their multiplicities and dropped k degrees remain.
An unresolved generic/field module stops and retains the whole remaining
scope. No retry, changed order, additional target or budget extension.
UNEXECUTED mathematical source. Static syntax checks do not execute this file.
"""
import hashlib,json,resource,signal,time
from collections import defaultdict
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT=defaultdict(int)
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('e','k','lambda','sigma','t'),PRIME,'lex')
ep,kp,lp,sp,tp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(int(v)%PRIME)
def invp(v):
 v=int(v)%PRIME;assert v
 a=pow(v,PRIME-2,PRIME);assert a*v%PRIME==1;return a
def exact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
 STAT['ordinaryExactDivisions']+=1;return q
class R:
 def __init__(self,n=0,d=None):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=polynomial(n);d=ONE if d is None else polynomial(d);assert d
  if not n:self.n=ZERO;self.d=ONE;return
  tick();g=n.gcd(d);n=exact(n,g);d=exact(d,g)
  c=invp(d.coefficient(0));self.n=n*c;self.d=d*c
 def __bool__(self):return bool(self.n)
 def __neg__(self):return R(-self.n,self.d)
 def __add__(self,v):
  if not(isinstance(v,(R,int)) or hasattr(v,'to_dict')):return NotImplemented
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=exact(self.d,g);b=exact(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  if not(isinstance(v,(R,int)) or hasattr(v,'to_dict')):return NotImplemented
  v=R(v)
  if not self or not v:return R()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return R(exact(self.n,g)*exact(v.n,h),exact(self.d,h)*exact(v.d,g))
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);assert v;return self*R(v.d,v.n)
 def __rtruediv__(self,v):return R(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n)
 def __eq__(self,v):
  v=R(v);return self.n*v.d==v.n*self.d
def qc(a,b):
 assert R(a)==R(b);STAT['rationalIdentities']+=1
def sumR(a):return sum(a,R())
def weight(p):return all(int(ex[2])==int(ex[3])==int(ex[4])==0 for ex in p.to_dict())
def pure_e(p):return all(int(ex[1])==int(ex[2])==int(ex[3])==int(ex[4])==0 for ex in p.to_dict())
def coefficient(a,axis,power):
 a=R(a);assert all(int(ex[axis])==0 for ex in a.d.to_dict())
 data={}
 for ex,v in a.n.to_dict().items():
  if int(ex[axis])==power:
   ee=list(map(int,ex));ee[axis]=0;data[tuple(ee)]=int(v)%PRIME
 return R(ctx.from_dict(data),a.d)
def degree(a,axis):
 a=R(a);assert all(int(ex[axis])==0 for ex in a.d.to_dict())
 return max((int(ex[axis]) for ex in a.n.to_dict()),default=-1)
def substitute(a,axis,v):
 a=R(a);assert all(int(ex[axis])==0 for ex in a.d.to_dict())
 out=sumR(coefficient(a,axis,j)*R(v)**j for j in range(degree(a,axis)+1))
 assert all(int(ex[axis])==0 for ex in out.n.to_dict())
 return out
def prof(p):
 p=polynomial(p);data=[[list(map(int,ex)),int(v)%PRIME]
  for ex,v in sorted(p.to_dict().items())]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'degrees_e_k_lambda_sigma_t':list(map(int,p.degrees())) if p else [-1]*5,
  'totalDegree':int(p.total_degree()) if p else -1,
  'terms':len(data),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def rp(a):
 a=R(a);return {'numerator':prof(a.n),'denominator':prof(a.d)}
def lcmp(a,b):return exact(a,a.gcd(b))*b


# Pure W weights and the full free lambda,sigma,t geometry.
e,k,lam,sigma,t=map(R,(ep,kp,lp,sp,tp))
u=e+1;Q=e*k;Vbar=u*k+2;delta=1-Q
ell=u*((k+2)**2-2*e*k)/(k*Vbar);m=u-ell
M=delta*ell**2-m*m;bc=M/(4*delta);aa=1-ell
V2=2*u-ell*Q;T0=V2-2*u*u;W=T0/2
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
P=(2-3*u)*V2-Q*u+2*u**3;Phi=T0+4*u-4+Q
theta=u-ell*Q;kappa=u*Q*ell/Ast
mu=2*lam-3;T=kappa*mu;w=lam-1-T
S=((1-u)*T0-lam*P)/Q
LP=P*(T+ell)+T0*S+bc*Phi*t
tP=-(P*(T+ell)+T0*S)/(bc*Phi)
V=S+bc*t;x=(theta*V-m*W)/M;y=(ell*W-u*V)/M;A1=-2*S

class ER:
 def __init__(self,a=0,b=0):
  if isinstance(a,ER):self.a=R(a.a);self.b=R(a.b);return
  self.a=R(a);self.b=R(b)
 def __bool__(self):return bool(self.a) or bool(self.b)
 def __neg__(self):return ER(-self.a,-self.b)
 def __add__(self,v):
  v=ER(v);return ER(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __sub__(self,v):return self+-ER(v)
 def __rsub__(self,v):return ER(v)+-self
 def __mul__(self,v):
  v=ER(v);return ER(self.a*v.a+delta*self.b*v.b,self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=ER(1);v=self
  while n:
   if n&1:z=z*v
   n//=2
   if n:v=v*v
  return z
 def __eq__(self,v):
  v=ER(v);return self.a==v.a and self.b==v.b
 def conj(self):return ER(self.a,-self.b)
def ec(a,b):
 assert ER(a)==ER(b);STAT['rhoIdentities']+=1
rho=ER(0,1);one=ER(1);zero=ER()
b=ER(ell/2,m/(2*delta));c=b.conj();p=one+rho;q=one-rho
X=ER(x,y);Y=X.conj();tt=ER(t)
rB=X-aa*p-c*tt;rC=Y-aa*q-b*tt
rows=[[zero,zero,p,q],[zero,ER(A1),rB,rC],
      [p,rB,zero,tt],[q,rC,tt,zero]]
identity=[one,zero,one,one]
def vm(a,b):
 return [a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[2]*b[2],a[3]*b[3]]
def va(a,b):return [a[i]+b[i] for i in range(4)]
def tau(a):return aa*a[0]+a[1]+b*a[2]+c*a[3]
def DK(a):return [tau(vm(row,a)) for row in rows]
d=DK(identity);F2=tau(d);Kd=DK(d)
ec(F2,0);ec(d[0],u);ec(d[1],-V-aa*u)
def N4(v):
 sq=vm(v,v);tv=tau(v)
 return (2*tau(vm(d,sq))-F2*tau(sq)-4*tv*tau(vm(d,v))
         +2*F2*tv*tv+tau(vm(v,DK(v))))

def P3(v):
 sq=vm(v,v);tv=tau(v)
 return tau(vm(sq,v))-3*tv*tau(sq)+2*tv**3
E0=tau(vm(rows[0],rows[0]))-2*Kd[0]-2*d[0]**2+2*F2*d[0]
ec(E0,0);ec(N4(rows[0]),2*lam*P)
# Literal true dual cross and literal singleton square rows.
E1rho=2*tau(vm(rows[0],rows[1]))-2*Kd[1]-4*d[0]*d[1]+2*F2*d[1]
EBrho=tau(vm(rows[2],rows[2]))-2*Kd[2]-2*d[2]**2+2*F2*d[2]
ECrho=tau(vm(rows[3],rows[3]))-2*Kd[3]-2*d[3]**2+2*F2*d[3]
ec(ECrho,EBrho.conj());assert not E1rho.b
PjetOver3=(tau(vm(vm(rows[0],rows[0]),rows[1]))
 -tau(rows[1])*tau(vm(rows[0],rows[0]))
 -2*ER(u)*tau(vm(rows[0],rows[1]))+2*ER(u*u)*tau(rows[1]))
Perrrho=3*PjetOver3-ER(3*w*P)
a0=(T+ell)/ell;gamma=m/ell;alpha=a0+gamma*sigma
hB=ER(alpha)-rho*ER(sigma);hC=hB.conj()
A2=2*lam**2-2*lam+1;B3=4*lam**3-6*lam**2+3*lam-1
D=ell*A2-T*T
E2rho=b*(hB-one)**2+c*(hC-one)**2-ER(A2)
E3rho=b*(hB-one)**3+c*(hC-one)**3-ER(B3)
NBrho=N4(rows[2]);NCrho=N4(rows[3])
PBrho=P3(rows[2]);PCrho=P3(rows[3])
FN=NBrho-ER(2*lam*P)*hB**2
FP=PBrho-ER(P)*hB**3
ec(NCrho-ER(2*lam*P)*hC**2,FN.conj())
ec(PCrho-ER(P)*hC**3,FP.conj())
for rr in (Perrrho,E2rho,E3rho):assert not rr.b
Perr,E2,E3=[rr.a for rr in (Perrrho,E2rho,E3rho)]
qc(Perr,3*LP);qc(LP,bc*Phi*(t-tP))
qc(E2,(M*sigma*sigma-D)/ell)
qc(E3,(T**3+3*T*M*sigma*sigma+2*m*M*sigma**3)/ell**2-B3)
Ne,No,Pe,Po=NBrho.a,NBrho.b,PBrho.a,PBrho.b
qc(FN.a,Ne-2*lam*P*(alpha**2+delta*sigma**2))
qc(FN.b,No+4*lam*P*alpha*sigma)
qc(FP.a,Pe-P*(alpha**3+3*alpha*delta*sigma**2))
qc(FP.b,Po+P*(3*alpha**2*sigma+delta*sigma**3))
N1rho=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-ER(4*lam*w*P)
NVrho=N4([one,ER(w),hB,hC])
assert not N1rho.b and not NVrho.b
RAW=[E1rho.a,EBrho.a,EBrho.b,E2,E3,N1rho.a,NVrho.a,
     FN.a,FN.b,FP.a,FP.b,Perr]
NAMES=['true_dual_E1','true_EB_even','true_EB_odd','raw_E2',
 'raw_centered_E3','true_full_N1','true_full_NV','complete_Ne',
 'complete_No','complete_Pe','complete_Po','raw_Pjet_error']
PERR=11
RAWNUM=[v.n for v in RAW];RAWDEN=[v.d for v in RAW]
def unit_tag(i):
 out=[R() for _ in RAW];out[i]=R(1);return out
def ta(a,b):return [x+y for x,y in zip(a,b)]
def ts(a,c0):return [x*c0 for x in a]
def combo(tag):return sumR(x*y for x,y in zip(tag,RAW))
def difference_quotient(F,axis,z0):
 F=R(F);z=R(ctx.gens()[axis])
 out=R()
 for j in range(1,degree(F,axis)+1):
  out+=coefficient(F,axis,j)*sumR(z**(j-1-h)*R(z0)**h for h in range(j))
 qc(F-substitute(F,axis,z0),(z-R(z0))*out)
 STAT['ordinaryDifferenceQuotients']+=1;return out

# Old mean monic relation is only a necessary coefficient definition.
# This is only the necessary monic coefficient definition for the NEW full module.
# No old scalar projection, resultant, factor or frozen joint gcd is run.
BH=[[-2*V2/M,theta/delta,R()],
 [-2*(theta*theta+delta*u*u)/(M*M),R(-1),ell/2],
 [4*theta*u/(M*M),-1/delta,-m/(2*delta)]]
def det2(B):return B[0][0]*B[1][1]-B[0][1]*B[1][0]
adj=[[((-1)**(i+j))*det2([[BH[r][c0] for c0 in range(3) if c0!=i]
 for r in range(3) if r!=j]) for j in range(3)] for i in range(3)]
desired=[R(1),-2*bc,bc*bc]
gmean=[(Q/P)**2*sumR(desired[i]*adj[i][j] for i in range(3))/(-Q/(delta*delta))
 for j in range(3)]
qtag=[R() for _ in RAW]
qL=R()
for i in range(3):
 qtag[i]=gmean[i]
 qtag[PERR]-=gmean[i]*difference_quotient(RAW[i],4,tP)/(3*bc*Phi)
 qL+=gmean[i]*substitute(RAW[i],4,tP)
qc(qL,combo(qtag))
assert degree(qL,2)==2 and coefficient(qL,2,2)==1
assert degree(qL,3)<=0 and degree(qL,4)<=0
qa,qb=coefficient(qL,2,1),coefficient(qL,2,0)
qc(qL,lam*lam+qa*lam+qb)
assert weight(qa.n) and weight(qa.d) and weight(qb.n) and weight(qb.d)


# Complete new twelve-source same-lambda definitions. Every raw source stays.
cgeom=2*m*D
Kspec=ell**2*B3+2*T**3-3*ell*T*A2
H=cgeom*sigma-Kspec
Htag=ta(ts(unit_tag(4),ell**2),ts(unit_tag(3),-ell*(3*T+2*m*sigma)))
qc(H,combo(Htag))
R6=M*Kspec*Kspec-4*m*m*D**3
R6tag=ta(ts(unit_tag(3),4*m*m*D*D*ell),ts(Htag,-M*(cgeom*sigma+Kspec)))
qc(R6,combo(R6tag))
SN=ell*Ne+m*No-2*lam*P*(ell+2*T+A2)
SNtag=ta(ta(ts(unit_tag(7),ell),ts(unit_tag(8),m)),ts(unit_tag(3),2*lam*P))
qc(SN,combo(SNtag))
VNo=cgeom*(M*ell*No+4*lam*P*m*D)+4*lam*P*M*(T+ell)*Kspec
VNotag=ta(ts(ta(ts(unit_tag(8),M*ell),ts(unit_tag(3),-4*lam*P*m*ell)),cgeom),
          ts(Htag,-4*lam*P*M*(T+ell)))
qc(VNo,combo(VNotag))
UT=(T+ell)*gamma**2+delta*(T-3*ell)
Cfull=(6*lam*ell*M*Pe+2*lam*m*M*Po+3*m*M*a0*No
 -6*lam*ell*M*P*a0**3+6*lam*P*UT*D
 +8*lam*P*delta*(T**3-ell**2*B3))
Ctag=[R() for _ in RAW]
Ctag[9]=6*lam*ell*M;Ctag[10]=2*lam*m*M;Ctag[8]=3*m*M*a0
Ctag[3]=-6*lam*ell*P*UT;Ctag[4]=8*lam*P*delta*ell**2
qc(Cfull,combo(Ctag))
Ae=a0*Ne-2*lam*Pe;Be=gamma*Ne-delta*No
Ue=cgeom*Ae+Be*Kspec
Uetag=ta(ta(ta(ts(unit_tag(7),cgeom*alpha),
                 ts(unit_tag(8),-cgeom*delta*sigma)),
              ts(unit_tag(9),-2*lam*cgeom)),ts(Htag,-Be))
qc(Ue,combo(Uetag))
for ff in (R6,SN,VNo,Cfull,Ue):assert degree(ff,3)<=0
def at_Pjet(F,tg):
 ret=substitute(F,4,tP)
 out=ta(tg,ts(unit_tag(PERR),-difference_quotient(F,4,tP)/(3*bc*Phi)))
 qc(ret,combo(out));return ret,out
source_names=['true_E1_at_Pjet','true_EBe_at_Pjet','true_EBo_at_Pjet',
 'full_N1_at_Pjet','positive_c_squared_full_NV','raw_R6_definition',
 'full_weighted_N_definition','full_odd_N_Hplus_definition',
 'new_complete_CNP','new_complete_Ue']
VALUES=[];VALUE_TAGS=[]
for ii in (0,1,2,5):
 ff,tg=at_Pjet(RAW[ii],unit_tag(ii));VALUES.append(ff);VALUE_TAGS.append(tg)
nvp,nvpt=at_Pjet(RAW[6],unit_tag(6));assert degree(nvp,3)<=2
nv0,nv1,nv2=[coefficient(nvp,3,j) for j in range(3)]
NVpure=cgeom*cgeom*nv0+cgeom*Kspec*nv1+Kspec*Kspec*nv2
NVtag=ta(ts(nvpt,cgeom*cgeom),ts(Htag,-(cgeom*nv1+(cgeom*sigma+Kspec)*nv2)))
qc(NVpure,combo(NVtag));assert degree(NVpure,3)<=0 and degree(NVpure,4)<=0
VALUES.append(NVpure);VALUE_TAGS.append(NVtag)
for ff,tg in ((R6,R6tag),(SN,SNtag),(VNo,VNotag),(Cfull,Ctag),(Ue,Uetag)):
 vv,ttag=at_Pjet(ff,tg);VALUES.append(vv);VALUE_TAGS.append(ttag)
assert len(VALUES)==len(VALUE_TAGS)==10
for vv in VALUES:assert degree(vv,3)<=0 and degree(vv,4)<=0
for ii,bd in ((5,6),(6,3),(7,5),(8,4),(9,6)):assert degree(VALUES[ii],2)<=bd

def monic_div(F):
 orig=R(F);rem=orig;quot=R()
 while degree(rem,2)>=2:
  jj=degree(rem,2)-2;cf=coefficient(rem,2,jj+2)
  term=cf*lam**jj;quot+=term;rem-=term*qL
 qc(orig,quot*qL+rem)
 STAT['newFullModuleMonicDivisions']+=1;return quot,rem
REMAINDERS=[];REMAINDER_TAGS=[];AB=[]
for ii,(ff,tg) in enumerate(zip(VALUES,VALUE_TAGS)):
 qq,rr=monic_div(ff);rt=ta(tg,ts(qtag,-qq))
 qc(rr,combo(rt))
 aa0,bb0=coefficient(rr,2,0),coefficient(rr,2,1)
 qc(rr,aa0+bb0*lam)
 for vv in (aa0,bb0):assert weight(vv.n) and weight(vv.d)
 REMAINDERS.append(rr);REMAINDER_TAGS.append(rt);AB.append((aa0,bb0))
 STAT['newFullTwelveRemainderReturns']+=1
say('new_full_twelve_ten_same_lambda_values_complete',
 prime=PRIME,originalNames=NAMES,valueOrder=source_names,
 actualLambdaDegrees=[degree(vv,2) for vv in VALUES],
 allTenOrdinaryTwelveOriginalReturns=True,trueDualCross=True,
 fullNVAllThreeSigmaCoefficients=True,positiveDOnlyInDefinitions=True,
 noOldCNP_C7JointTail=True,noOldGnuOrR6_NS_NlowTarget=True,statistics=STAT)

# Literal old eighteen weight numerators. No new geometry norm is a unit.
FOUNDATIONS=[('e',ep),('u',ep+1),('k',kp),('Vbar',(ep+1)*kp+2)]
ATOMS=[(n,R(v)) for n,v in FOUNDATIONS]+[
 ('Q',Q),('delta',delta),('ell',ell),('m',m),('M',M),
 ('k_plus_two',k+2),('Q_minus_two',Q-2),('Phi',Phi),
 ('k_plus_four',k+4),('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),
 ('two_u_minus_one',2*u-1),('P02',P)]
paid_seen=set()
def pay_den(p,support):
 assert p and weight(p)
 key=(str(p),tuple(n for n,_ in support))
 if key in paid_seen:return
 before=p;prod=ONE
 for _,aa0 in support:
  assert aa0 and weight(aa0)
  while True:
   gg=p.gcd(aa0)
   if int(gg.total_degree())==0:break
   p=exact(p,gg);prod*=gg;STAT['oldPaidDenominatorDivisions']+=1
 assert int(p.total_degree())==0 and prod*p==before
 assert int(p.coefficient(0))%PRIME
 paid_seen.add(key)
for _,atom in ATOMS:pay_den(atom.d,FOUNDATIONS)
PAID=[(n,v.n) for n,v in ATOMS]
assert len(PAID)==18
SOLD=ONE
for _,atom in PAID:SOLD*=atom
for den in RAWDEN:pay_den(den,PAID)
def strip_paid(p):
 assert p and weight(p)
 out=p;fac=ONE;hist=[]
 for label,atom in PAID:
  nn=0
  while True:
   gg=out.gcd(atom)
   if int(gg.total_degree())==0:break
   out=exact(out,gg);fac*=gg;nn+=1
  if nn:hist.append({'paidUnit':label,'gcdLayers':nn})
 assert out*fac==p;pay_den(fac,PAID)
 return out,fac,hist

# All data below are GLOBAL ordinary Fp[e,k] objects, before ANY generic field.
QD=lcmp(qa.d,qb.d);pay_den(QD,PAID)
AQ=exact(QD,qa.d)*qa.n;BQ=exact(QD,qb.d)*qb.n
QTAG_R=[qtag[j]/R(RAWDEN[j]) for j in range(len(RAW))]
DQLAB=QD
for vv in QTAG_R:
 pay_den(vv.d,PAID);DQLAB=lcmp(DQLAB,vv.d)
pay_den(DQLAB,PAID)
QTAG_NUM=[exact(DQLAB,vv.d)*vv.n for vv in QTAG_R]
qordinary=R(DQLAB)*qL
assert qordinary.d==ONE
assert sum((aa0*ff for aa0,ff in zip(QTAG_NUM,RAWNUM)),ZERO)==qordinary.n
STAT['globalMonicOrdinaryTwelveReturn']+=1
COL_R=[];COL_RTAGS=[];COL_COORDS=[]
for rr,rt,(aa0,bb0) in zip(REMAINDERS,REMAINDER_TAGS,AB):
 xr=R(QD)*(-qb*bb0+(aa0-qa*bb0)*lam)
 xt=ta(ts(rt,R(QD)*lam),ts(qtag,-R(QD)*bb0))
 qc(xr,combo(xt))
 for ff,tg in ((rr,rt),(xr,xt)):
  aa1,bb1=coefficient(ff,2,0),coefficient(ff,2,1)
  qc(ff,aa1+bb1*lam)
  nt=[tg[j]/R(RAWDEN[j]) for j in range(len(RAW))]
  COL_R.append(ff);COL_RTAGS.append(nt);COL_COORDS.append((aa1,bb1))
D0=DQLAB
for pair,nt in zip(COL_COORDS,COL_RTAGS):
 for vv in list(pair)+nt:
  pay_den(vv.d,PAID);D0=lcmp(D0,vv.d)
pay_den(D0,PAID)
COLUMNS=[];COLPOLY=[];COLTAGS=[]
for ci,(ff,pair,nt) in enumerate(zip(COL_R,COL_COORDS,COL_RTAGS)):
 pp=R(D0)*ff;assert pp.d==ONE
 coordinates=[]
 for vv in pair:
  aa0=R(D0)*vv;assert aa0.d==ONE and weight(aa0.n)
  coordinates.append(aa0.n)
 tt=[exact(D0,vv.d)*vv.n for vv in nt]
 assert sum((aa0*rr for aa0,rr in zip(tt,RAWNUM)),ZERO)==pp.n
 assert pp.n==coordinates[0]+coordinates[1]*lp
 COLUMNS.append(coordinates);COLPOLY.append(pp.n);COLTAGS.append(tt)
 STAT['globalTwentyOrdinaryTwelveReturns']+=1
assert len(COLUMNS)==len(COLTAGS)==20

I2=[[ONE,ZERO],[ZERO,ONE]]
def m2add(A,B):return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def m2scale(A,z):return [[z*A[i][j] for j in range(2)] for i in range(2)]
def m2mul(A,B):
 tick();return [[sum((A[i][h]*B[h][j] for h in range(2)),ZERO)
                 for j in range(2)] for i in range(2)]
def m2v(A,v):return [sum((A[i][j]*v[j] for j in range(2)),ZERO) for i in range(2)]
XMAT=[[ZERO,-BQ],[QD,-AQ]]
XBLOCK=[[ZERO,-BQ*QD],[ONE,-AQ]]
X2=m2mul(XMAT,XMAT)
assert m2add(m2add(X2,m2scale(XMAT,AQ)),m2scale(I2,BQ*QD))==[[ZERO,ZERO],[ZERO,ZERO]]
for j in range(10):
 assert m2v(XMAT,COLUMNS[2*j])==COLUMNS[2*j+1]
 assert m2v(XMAT,COLUMNS[2*j+1])==[
  -BQ*QD*COLUMNS[2*j][r]-AQ*COLUMNS[2*j+1][r] for r in range(2)]
 STAT['globalXStableCoordinates']+=4
DCO=[coefficient(D,2,j) for j in range(3)]
assert degree(D,2)<=2
DD=ONE
for vv in DCO:
 assert weight(vv.n) and weight(vv.d);pay_den(vv.d,PAID)
 DD=lcmp(DD,vv.d)
pay_den(DD,PAID)
DC=[exact(DD,vv.d)*vv.n for vv in DCO]
def unit_matrix(A):
 A2=m2mul(A,A)
 GG=m2add(m2add(m2scale(A2,DC[2]),m2scale(A,DC[1]*QD)),
           m2scale(I2,DC[0]*QD*QD))
 return m2scale(m2mul(A,GG),SOLD)
TMAT=unit_matrix(XMAT);TBLOCK=unit_matrix(XBLOCK)
WR=R(SOLD*QD**3*DD)*lam*D
assert WR.d==ONE and degree(WR,2)<=3
WPOLY=WR.n
for j in range(2):
 _,rr=monic_div(WR*lam**j)
 qc(rr,R(TMAT[0][j])+R(TMAT[1][j])*lam)
for j in range(10):
 for h in range(2):
  expected=[sum((COLUMNS[2*j+z][r]*TBLOCK[z][h] for z in range(2)),ZERO) for r in range(2)]
  assert m2v(TMAT,COLUMNS[2*j+h])==expected
  STAT['globalUnitActionCoordinates']+=2
# Necessary monic scalar definition and all source labels are now global.
# Fixed NEW-generator-first order; identical order in every whole e field.
SEED_ORDER=[9,8,7,6,4,3,0,1,2,5]
COLUMN_ORDER=[2*j+h for j in SEED_ORDER for h in (0,1)]
assert sorted(COLUMN_ORDER)==list(range(20))
say('new_full_twelve_global_twenty_column_module_complete',
 columnCount=20,coordinateCount=40,originalCount=12,
 qd=prof(QD),d0=prof(D0),qOriginalDenominator=prof(DQLAB),dD=prof(DD),
 XEntries=[prof(v) for row in XMAT for v in row],
 literalOldUnitW=prof(WPOLY),oldWeightCount=18,
 fixedColumnOrder=COLUMN_ORDER,fixedSeedOrder=[source_names[j] for j in SEED_ORDER],
 globalColumnProfiles=[[prof(v) for v in pair] for pair in COLUMNS],
 allTwentyOrdinaryTwelveLabelsReturned=True,
 XStableByOriginalMonicRelation=True,
 noGenericEPoleInFieldDefinitions=True,noFittingAsAnnihilator=True,
 statistics=STAT)

def trim0(a):
 a=[int(v)%PRIME for v in a]
 while a and not a[-1]:a.pop()
 return a
def add0(a,b):
 out=[0]*max(len(a),len(b))
 for i,v in enumerate(a):out[i]=(out[i]+v)%PRIME
 for i,v in enumerate(b):out[i]=(out[i]+v)%PRIME
 return trim0(out)
def sc0(a,c):return trim0([int(c)*v for v in a])
def sub0(a,b):return add0(a,sc0(b,-1))
def mul0(a,b):
 if not a or not b:return []
 tick();return trim0((nmod_poly(a,PRIME)*nmod_poly(b,PRIME)).coeffs())
def div0(a,b):
 a=trim0(a);b=trim0(b);assert b;tick()
 A=nmod_poly(a,PRIME);B=nmod_poly(b,PRIME)
 q,r=divmod(A,B);assert q*B+r==A
 out,rem=trim0(q.coeffs()),trim0(r.coeffs())
 assert add0(mul0(out,b),rem)==a
 STAT['FpPolynomialDivisions']+=1;return out,rem
def ex0(a,b):
 q,r=div0(a,b);assert not r;return q
def gcd0(a,b):
 tick();g=nmod_poly(a,PRIME).gcd(nmod_poly(b,PRIME))
 return trim0(g.coeffs())
def xg0(a,b):
 tick();A=nmod_poly(a,PRIME);B=nmod_poly(b,PRIME)
 g,x,y=A.xgcd(B);assert x*A+y*B==g
 out=[trim0(v.coeffs()) for v in (g,x,y)]
 assert add0(mul0(out[1],a),mul0(out[2],b))==out[0]
 STAT['FpBezoutReturns']+=1;return out
def pow0(a,n):
 out=[1]
 while n:
  if n&1:out=mul0(out,a)
  n//=2
  if n:a=mul0(a,a)
 return out
def up(a):
 a=trim0(a);bb=json.dumps(a,separators=(',',':')).encode()
 return {'degree':len(a)-1,'terms':sum(bool(v) for v in a),
  'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
class FE:
 def __init__(self,n=0,d=None):
  if isinstance(n,FE):self.n=n.n[:];self.d=n.d[:];return
  n=trim0(n if isinstance(n,(list,tuple)) else [n])
  d=[1] if d is None else trim0(d);assert d
  if not n:self.n=[];self.d=[1];return
  g=gcd0(n,d);n=ex0(n,g);d=ex0(d,g);c=invp(d[-1])
  self.n=sc0(n,c);self.d=sc0(d,c)
 def __bool__(self):return bool(self.n)
 def __neg__(self):return FE(sc0(self.n,-1),self.d)
 def __add__(self,v):
  if not isinstance(v,(FE,int,list,tuple)):return NotImplemented
  v=FE(v)
  if not self:return v
  if not v:return self
  g=gcd0(self.d,v.d);a=ex0(self.d,g);b=ex0(v.d,g)
  return FE(add0(mul0(self.n,b),mul0(v.n,a)),mul0(a,v.d))
 __radd__=__add__
 def __sub__(self,v):return self+-FE(v)
 def __rsub__(self,v):return FE(v)+-self
 def __mul__(self,v):
  if not isinstance(v,(FE,int,list,tuple)):return NotImplemented
  v=FE(v)
  if not self or not v:return FE()
  g=gcd0(self.n,v.d);h=gcd0(v.n,self.d)
  return FE(mul0(ex0(self.n,g),ex0(v.n,h)),mul0(ex0(self.d,h),ex0(v.d,g)))
 __rmul__=__mul__
 def inv(self):
  assert self
  out=FE(self.d,self.n);assert self*out==1
  STAT['baseFractionInverses']+=1;return out
 def __truediv__(self,v):return self*FE(v).inv()
 def __rtruediv__(self,v):return FE(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return FE(pow0(self.n,n),pow0(self.d,n))
 def __eq__(self,v):
  if not isinstance(v,(FE,int,list,tuple)):return False
  v=FE(v);return mul0(self.n,v.d)==mul0(v.n,self.d)
class K:
 mod=None
 def __init__(self,v=0):
  if isinstance(v,K):self.c=v.c[:];return
  a=trim0(v if isinstance(v,(list,tuple)) else [v])
  if len(a)>=len(self.mod):a=div0(a,self.mod)[1]
  self.c=a
 def __bool__(self):return bool(self.c)
 def __neg__(self):return K(sc0(self.c,-1))
 def __add__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return K(add0(self.c,K(v).c))
 __radd__=__add__
 def __sub__(self,v):return self+-K(v)
 def __rsub__(self,v):return K(v)+-self
 def __mul__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return K(mul0(self.c,K(v).c))
 __rmul__=__mul__
 def inv(self):
  assert self
  if len(self.c)==1:out=K(invp(self.c[0]))
  else:
   gg,ss,_=xg0(self.c,self.mod);assert len(gg)==1
   out=K(sc0(ss,invp(gg[0])))
  assert self*out==1;STAT['wholeFieldInverses']+=1;return out
 def __truediv__(self,v):return self*K(v).inv()
 def __rtruediv__(self,v):return K(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=K(1);a=self
  while n:
   if n&1:out=out*a
   n//=2
   if n:a=a*a
  return out
 def __eq__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return False
  return self.c==K(v).c
CF=FE
def pt(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 out=[CF() for _ in range(max(len(a),len(b)))]
 for i,v in enumerate(a):out[i]+=v
 for i,v in enumerate(b):out[i]+=v
 return pt(out)
def ps(a,c):return pt([v*c for v in a])
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return []
 tick();out=[CF() for _ in range(len(a)+len(b)-1)]
 for i,v in enumerate(a):
  for j,w0 in enumerate(b):out[i+j]+=v*w0
 return pt(out)
def ppow(a,n):
 out=[CF(1)]
 while n:
  if n&1:out=pm(out,a)
  n//=2
  if n:a=pm(a,a)
 return out
def pd(a,b):
 a=pt(a);b=pt(b);assert b;before=a[:]
 q=[CF() for _ in range(max(0,len(a)-len(b)+1))]
 while a and len(a)>=len(b):
  shift=len(a)-len(b);c0=a[-1]/b[-1];q[shift]+=c0
  a=pn(a,[CF() for _ in range(shift)]+ps(b,c0))
 q=pt(q);assert pa(pm(q,b),a)==before
 STAT['kPolynomialDivisions']+=1;return q,a
def pexact(a,b):
 q,r=pd(a,b);assert not r;return q
def pmonic(a):
 a=pt(a);return ps(a,CF(1)/a[-1]) if a else []
def pgcd(a,b):
 a=pt(a);b=pt(b)
 while b:a,b=b,pd(a,b)[1]
 return pmonic(a)
def pxgcd(a,b):
 a0,b0=pt(a),pt(b)
 a,b=a0[:],b0[:];x0,x1=[CF(1)],[];y0,y1=[],[CF(1)]
 while b:
  q,r=pd(a,b);a,b=b,r
  x0,x1=x1,pn(x0,pm(q,x1));y0,y1=y1,pn(y0,pm(q,y1))
 if not a:
  assert not a0 and not b0;return [],[],[]
 scale=CF(1)/a[-1];g,x0,y0=ps(a,scale),ps(x0,scale),ps(y0,scale)
 assert pa(pm(x0,a0),pm(y0,b0))==g
 return g,x0,y0
def xp(pol):
 assert weight(pol);groups={}
 for ex,v in pol.to_dict().items():
  j,i=int(ex[0]),int(ex[1]);groups.setdefault(i,{})[j]=int(v)%PRIME
 out=[]
 for i in range(max(groups,default=-1)+1):
  di=groups.get(i,{});values=[0]*(max(di,default=-1)+1)
  for j,v in di.items():values[j]=v
  out.append(CF(values))
 return pt(out)
def pprofile(a):
 a=pt(a)
 if CF is FE:data=[[i,v.n,v.d] for i,v in enumerate(a) if v]
 else:data=[[i,v.c] for i,v in enumerate(a) if v]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'kDegree':len(a)-1,'nonzeroKCoefficients':len(data),
  'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def eembed(a):
 return ctx.from_dict({(j,0,0,0,0):int(v)%PRIME for j,v in enumerate(a) if int(v)%PRIME})
def ecoeffs(pol):
 assert pure_e(pol)
 co=[0]*(max((int(ex[0]) for ex in pol.to_dict()),default=-1)+1)
 for ex,v in pol.to_dict().items():co[int(ex[0])]=int(v)%PRIME
 return trim0(co)
def generic_pol_to_R(a):
 assert CF is FE
 return sumR(R(eembed(v.n),eembed(v.d))*R(kp)**i for i,v in enumerate(pt(a)))
def field_pol_lift(a):
 assert CF is K
 return ctx.from_dict({(j,i,0,0,0):int(v)%PRIME
  for i,c0 in enumerate(pt(a)) for j,v in enumerate(c0.c) if int(v)%PRIME})

def pol_to_R(pol):
 if CF is FE:return generic_pol_to_R(pol)
 return R(field_pol_lift(pol))


# NEW direct labelled two-row polynomial module, never scalar-minor gcd.
NCOLS=20
def vz():return [[],[]]
def va2(a,b):return [pa(a[0],b[0]),pa(a[1],b[1])]
def vs2(v,c0):return [pm(c0,v[0]),pm(c0,v[1])]
def vn2(a,b):return [pn(a[0],b[0]),pn(a[1],b[1])]
def lz():return [[] for _ in range(NCOLS)]
def la(a,b):return [pa(x,y) for x,y in zip(a,b)]
def ls(a,c0):return [pm(c0,v) for v in a]
def ln(a,b):return [pn(x,y) for x,y in zip(a,b)]
def csum(labels,cols):
 out=vz()
 for a0,col in zip(labels,cols):out=va2(out,vs2(col,a0))
 return out
def pvprof(v):return [pprofile(v[0]),pprofile(v[1])]
def matpol(A):return [[xp(A[i][j]) for j in range(2)] for i in range(2)]
def pmv(A,v):
 return [pa(pm(A[i][0],v[0]),pm(A[i][1],v[1])) for i in range(2)]
def action_labels(B,labels):
 out=lz()
 for j in range(10):
  pair=pmv(B,[labels[2*j],labels[2*j+1]])
  out[2*j],out[2*j+1]=pair
 return out
def normalize_vector(v,labels,coordinate):
 vv=v[coordinate];assert vv
 scale=[CF(1)/vv[-1]]
 out=vs2(v,scale);lab=ls(labels,scale)
 assert out[coordinate][-1]==1
 return out,lab
def hermite_module(cols,scope):
 assert len(cols)==NCOLS
 pivot=None;plab=None;vertical=[]
 for step,ci in enumerate(COLUMN_ORDER):
  tick();vv=[pt(v) for v in cols[ci]]
  vl=lz();vl[ci]=[CF(1)]
  if not vv[0]:
   if vv[1]:vertical.append((vv,vl))
  elif pivot is None:
   pivot,plab=normalize_vector(vv,vl,0)
  else:
   oldp,oldlab=pivot,plab
   gg,aa0=oldp[0],vv[0]
   if len(gg)==1:
    assert gg==[CF(1)]
    newp,newlab=oldp,oldlab
    zz=vn2(vv,vs2(oldp,aa0));zl=ln(vl,ls(oldlab,aa0))
    assert va2(zz,vs2(oldp,aa0))==vv
   else:
    dd,xx,yy=pxgcd(gg,aa0)
    ag=pexact(aa0,dd);gq=pexact(gg,dd)
    assert pa(pm(xx,gq),pm(yy,ag))==[CF(1)]
    newp=va2(vs2(oldp,xx),vs2(vv,yy))
    newlab=la(ls(oldlab,xx),ls(vl,yy))
    zz=vn2(vs2(vv,gq),vs2(oldp,ag))
    zl=ln(ls(vl,gq),ls(oldlab,ag))
    assert newp[0]==dd and not zz[0]
    assert vn2(vs2(newp,gq),vs2(zz,yy))==oldp
    assert va2(vs2(newp,ag),vs2(zz,xx))==vv
    STAT['newTwoRowUnimodularEdges']+=1
   assert not zz[0]
   pivot,plab=newp,newlab
   if zz[1]:vertical.append((zz,zl))
  say('new_full_twenty_module_first_coordinate_step',scope=scope,
   step=step,column=ci,columnName=source_names[ci//2],
   lambdaBasisMultiply=bool(ci%2),
   pivotFirst=pprofile(pivot[0]) if pivot is not None else None,
   zeroFirstRowsKept=len(vertical),
   noNonconstantKInverse=True,statistics=STAT)
 second=None;slab=None
 for step,(vv,vl) in enumerate(vertical):
  tick();assert not vv[0]
  if second is None:second,slab=normalize_vector(vv,vl,1)
  elif len(second[1])==1:
   assert second[1]==[CF(1)]
   assert vs2(second,vv[1])==vv
  else:
   oldw,oldlab=second,slab
   dd,xx,yy=pxgcd(oldw[1],vv[1])
   second=va2(vs2(oldw,xx),vs2(vv,yy))
   slab=la(ls(oldlab,xx),ls(vl,yy))
   ag=pexact(vv[1],dd);hq=pexact(oldw[1],dd)
   assert pa(pm(xx,hq),pm(yy,ag))==[CF(1)]
   zz=vn2(vs2(vv,hq),vs2(oldw,ag))
   assert zz==vz() and second==[[],dd]
   STAT['newVerticalModuleBezoutEdges']+=1
  say('new_full_twenty_module_second_coordinate_step',scope=scope,
   step=step,verticalPivot=pprofile(second[1]),
   noKRootSelected=True,statistics=STAT)
 if pivot is not None and second is not None:
  qq,rr=pd(pivot[1],second[1])
  oldp=pivot
  pivot=vn2(pivot,vs2(second,qq));plab=ln(plab,ls(slab,qq))
  assert pivot[1]==rr and va2(pivot,vs2(second,qq))==oldp
 rank=int(pivot is not None)+int(second is not None)
 result={'pivot':pivot,'pivotLabel':plab,'vertical':second,
         'verticalLabel':slab,'rank':rank}
 if pivot is not None:assert csum(plab,cols)==pivot
 if second is not None:assert csum(slab,cols)==second
 for vv in cols:
  rem,_=reduce_vec(vv,result)
  assert rem==vz();STAT['allTwentyReverseModuleMemberships']+=1
 say('new_full_twenty_complete_polynomial_module_basis',scope=scope,
  rank=rank,pivot=pvprof(pivot) if pivot is not None else None,
  vertical=pvprof(second) if second is not None else None,
  allTwentyColumnsInReturnedBasis=True,
  returnedBasisInOriginalTwentyColumns=True,
  sourceDefinitionsGlobalBeforeSpecialization=True,
  noFittingAsAnnihilator=True,statistics=STAT)
 return result
def reduce_vec(v,Hm):
 orig=[pt(z) for z in v];out=[z[:] for z in orig];lab=lz()
 used=vz()
 if Hm['pivot'] is not None:
  qq,rr=pd(out[0],Hm['pivot'][0])
  used=va2(used,vs2(Hm['pivot'],qq))
  out=vn2(out,vs2(Hm['pivot'],qq));assert out[0]==rr
  lab=la(lab,ls(Hm['pivotLabel'],qq))
 if Hm['vertical'] is not None:
  qq,rr=pd(out[1],Hm['vertical'][1])
  used=va2(used,vs2(Hm['vertical'],qq))
  out=vn2(out,vs2(Hm['vertical'],qq));assert out[1]==rr
  lab=la(lab,ls(Hm['verticalLabel'],qq))
 assert va2(out,used)==orig
 return out,lab
POWER_CACHE={}
def global_power_return(power):
 assert isinstance(power,int) and power>=0
 if power not in POWER_CACHE:
  full=WPOLY**power
  qq,rr=monic_div(R(full))
  assert qq.d==ONE and rr.d==ONE
  ar,br=coefficient(rr,2,0),coefficient(rr,2,1)
  assert ar.d==ONE and br.d==ONE
  assert weight(ar.n) and weight(br.n)
  # The qd^(3*power) in the literal W power makes this division integral.
  assert R(full)==qq*qL+R(ar.n)+R(br.n)*lam
  POWER_CACHE[power]=(full,qq.n,[ar.n,br.n])
  STAT['unreducedLiteralWPowerMonicReturns']+=1
 return POWER_CACHE[power]
def solve_full_module(cols,scope):
 Hm=hermite_module(cols,scope)
 e0=[[CF(1)],[]]
 rem,labels=reduce_vec(e0,Hm)
 if rem==vz():
  assert csum(labels,cols)==e0
  say('new_full_twenty_first_e0_member',scope=scope,
   targetPower=0,completeTwentyColumnReturn=True,
   ordinaryTwelveTerminalNotYetClaimed=True,statistics=STAT)
  return {'power':0,'labels':labels,'rank':Hm['rank'],'module':Hm}
 say('new_full_twenty_first_e0_not_member',scope=scope,
  residual=pvprof(rem),rank=Hm['rank'],statistics=STAT)
 if Hm['rank']!=2:
  say('new_full_twenty_rank_deficient_entire_module_retained',
   scope=scope,rank=Hm['rank'],allUnpaidKAndLambdaFibersRetained=True,
   noAdditionalTarget=True,statistics=STAT)
  return None
 exponent=len(Hm['pivot'][0])+len(Hm['vertical'][1])-2
 assert exponent>0
 TT=matpol(TMAT);TB=matpol(TBLOCK)
 # Before iteration, e0 = rem + columns*labels. The loop preserves that
 # equality for T^j e0; every X/T action is from the global monic relation.
 for j in range(1,exponent+1):
  tick()
  grown=pmv(TT,rem)
  next_rem,correction=reduce_vec(grown,Hm)
  labels=la(action_labels(TB,labels),correction)
  rem=next_rem
  say('new_full_twenty_fixed_positive_unit_power_step',scope=scope,
   power=j,fixedFinalPower=exponent,residual=pvprof(rem),
   literalUnitUsesOnlyOldWeightsLambdaD=True,statistics=STAT)
 if rem!=vz():
  say('new_full_twenty_positive_unit_target_not_member_entire_module_retained',
   scope=scope,fixedPower=exponent,residual=pvprof(rem),
   allUnpaidKPrimaryComponentsRetained=True,
   noChangedTargetOrFurtherRound=True,statistics=STAT)
  return None
 full,quot,rr=global_power_return(exponent)
 target_vec=[xp(z) for z in rr]
 assert csum(labels,cols)==target_vec
 say('new_full_twenty_fixed_positive_unit_member',scope=scope,
  targetPower=exponent,completeTwentyColumnReturn=True,
  unreducedLiteralWPowerDivisionReturned=True,
  ordinaryTwelveTerminalNotYetClaimed=True,statistics=STAT)
 return {'power':exponent,'labels':labels,'rank':2,'module':Hm}

def build_terminal(hit):
 """Lift actual module coefficients; include the full ordinary qlambda tag."""
 power=hit['power'];full,quot,rr=global_power_return(power)
 lifted=[pol_to_R(v) for v in hit['labels']]
 terminal=[R(quot*QTAG_NUM[j]) for j in range(len(RAW))]
 for ci,coef in enumerate(lifted):
  if not coef:continue
  for j in range(len(RAW)):
   if COLTAGS[ci][j]:
    terminal[j]+=R(DQLAB*COLTAGS[ci][j])*coef
 actualTarget=DQLAB*full
 return actualTarget,terminal

def generic_terminal(hit):
 target,terminal=build_terminal(hit)
 assert all(pure_e(vv.d) for vv in terminal)
 qc(sumR(vv*R(ff) for vv,ff in zip(terminal,RAWNUM)),R(target))
 STAT['genericCompleteOrdinaryTwelveReturn']+=1
 # Only these actual FINAL twelve coefficients create the e-cover.
 den=ONE
 for vv in terminal:den=lcmp(den,vv.d)
 assert pure_e(den)
 ordinary=[exact(den,vv.d)*vv.n for vv in terminal]
 ordinaryTarget=den*target
 assert sum((vv*ff for vv,ff in zip(ordinary,RAWNUM)),ZERO)==ordinaryTarget
 common=ordinaryTarget
 for vv in ordinary:
  if vv:common=common.gcd(vv)
 assert common
 ordinary=[exact(vv,common) for vv in ordinary]
 ordinaryTarget=exact(ordinaryTarget,common)
 assert sum((vv*ff for vv,ff in zip(ordinary,RAWNUM)),ZERO)==ordinaryTarget
 # The remaining common part divides the PROVED literal old-unit target.
 # It is not an arbitrary new head or a geometric norm.
 ce=den.gcd(common);cu=exact(common,ce)
 cover0=exact(den,ce);oldUnit0=exact(target,cu)
 assert pure_e(cover0) and cover0*oldUnit0==ordinaryTarget
 assert cu*oldUnit0==DQLAB*(WPOLY**hit['power'])
 cover,paid,history=strip_paid(cover0)
 finalUnit=oldUnit0*paid
 assert cover*finalUnit==ordinaryTarget and pure_e(cover)
 physical=[ordinary[j]*RAWDEN[j] for j in range(len(RAW))]
 qc(sumR(R(vv)*ff for vv,ff in zip(physical,RAW)),R(ordinaryTarget))
 STAT['genericActualTwelveDenominatorReturn']+=1
 say('new_full_twenty_generic_actual_twelve_original_pure_e_cover',
  targetPower=hit['power'],literalOriginalTarget=prof(target),
  finalTarget=prof(ordinaryTarget),actualTwelveDenominator=prof(den),
  allTwelveCommon=prof(common),cover=prof(cover),
  removedOldWeightLayers=history,
  provedOldUnitDivisor=prof(finalUnit),
  ordinaryTwelveMultipliers=[prof(vv) for vv in ordinary],
  physicalTwelveMultipliers=[prof(vv) for vv in physical],
  completeUnreducedLiteralWPowerAndTwelveReturn=True,
  completeOriginalQlambdaTransport=True,
  noBareNormalFormExclusion=True,noUnpaidUnitNormInverse=True,
  noAutomaticCharacteristicZeroLift=True,statistics=STAT)
 return cover

def field_terminal(hit,phiPoly,field_index,multiplicity):
 target,terminal=build_terminal(hit)
 assert all(vv.d==ONE for vv in terminal)
 tags=[vv.n for vv in terminal]
 difference=sum((vv*ff for vv,ff in zip(tags,RAWNUM)),ZERO)-target
 phiQuotient=exact(difference,phiPoly)
 phiTag=-phiQuotient
 assert sum((vv*ff for vv,ff in zip(tags,RAWNUM)),ZERO)+phiTag*phiPoly==target
 physical=[tags[j]*RAWDEN[j] for j in range(len(RAW))]
 qc(sumR(R(vv)*ff for vv,ff in zip(physical,RAW))+R(phiTag*phiPoly),R(target))
 STAT['wholeFieldOrdinaryTwelvePlusPhiReturns']+=1
 say('new_full_twenty_whole_field_unreduced_old_unit_twelve_original_return',
  field=field_index,fieldDegree=int(phiPoly.degrees()[0]),
  originalCoverMultiplicity=multiplicity,targetPower=hit['power'],
  actualLiteralTarget=prof(target),phiMultiplier=prof(phiTag),
  ordinaryTwelveMultipliers=[prof(vv) for vv in tags],
  physicalTwelveMultipliers=[prof(vv) for vv in physical],
  completeTwelvePlusPhiReturn=True,completeOriginalQlambdaTag=True,
  lambdaAndDUnitsUsed=bool(hit['power']),
  allEmbeddingsAndNonreducedCoverThicknessKept=True,
  noUnknownNormInverse=True,noBareNormalFormExclusion=True,
  statistics=STAT)

CF=FE
generic_columns=[[xp(v) for v in pair] for pair in COLUMNS]
assert all(xp(v) for _,v in PAID)
say('new_full_twenty_generic_module_inputs_ready',
 coefficientField='Fp1009(e)',variable='k',columnCount=20,
 globalOrdinaryDefinitionsOnly=True,fixedColumnOrder=COLUMN_ORDER,
 fixedTargets=['e0','T^(deg(g)+deg(h))*e0_if_e0_not_member_and_rank_two'],
 noFittingOrScalarProjection=True,statistics=STAT)
generic_hit=solve_full_module(generic_columns,'generic_Fp1009(e)')
if generic_hit is None:
 say('new_full_twenty_generic_entire_unpaid_module_retained',
  entireNamedFp1009PhysicalFzeroChartExcluded=False,
  noPureECover=True,noWholeFieldPhaseEntered=True,
  allUnpaidKPrimaryAndLambdaFibersRetained=True,
  noFurtherInputOrBudgetChange=True,statistics=STAT)
 raise SystemExit(0)
cover=generic_terminal(generic_hit)
co=ecoeffs(cover);assert co
if len(co)==1:
 say('new_full_twenty_generic_actual_old_unit_exclusion',
  entireNamedFp1009PhysicalFzeroChartExcluded=True,
  retainedWholeFields=[],allTwelveOriginalConditionsUsedAsCompleteInput=True,
  noAutomaticCharacteristicZeroLift=True,statistics=STAT)
 raise SystemExit(0)
factorUnit,factorList=nmod_poly(co,PRIME).factor()
factors=[];product=[int(factorUnit)%PRIME]
for ff,mm in factorList:
 phi=trim0(ff.coeffs());mm=int(mm)
 factors.append((phi,mm));product=mul0(product,pow0(phi,mm))
assert product==co
factors.sort(key=lambda z:(len(z[0]),tuple(z[0])))
STAT['completeActualPureECoverFactorProducts']+=1
say('new_full_twenty_actual_terminal_pure_e_cover_all_factors',
 cover=up(co),factorUnit=int(factorUnit)%PRIME,
 factors=[{'factor':up(phi),'multiplicity':mm} for phi,mm in factors],
 fullFactorProductReturned=True,noRootSelected=True,
 allFactorsFromActualTwelveTerminalDenominator=True,statistics=STAT)
del generic_columns,generic_hit
absent=[];closed=[];retained=[]
for fi,(phi,multiplicity) in enumerate(factors):
 tick();CF=K;K.mod=sc0(phi,invp(phi[-1]))
 phiPoly=eembed(K.mod);fieldDegree=len(K.mod)-1
 # Whole-field exclusion is permitted only if an ACTUAL old original atom
 # is identically zero as a K_phi[k] polynomial. A zero generic denominator
 # alone is never an exemption, and leading-degree drops are never deleted.
 field_paid=[(name,xp(v)) for name,v in PAID]
 missing=[name for name,v in field_paid if not v]
 if missing:
  name=missing[0];atom=dict(PAID)[name]
  qq=exact(atom,phiPoly)
  assert qq*phiPoly==atom
  absent.append(fi);STAT['wholeFieldOldOriginalUnitPhiReturns']+=1
  say('new_full_twenty_whole_field_absent_by_literal_old_unit',
   field=fi,fieldDegree=fieldDegree,originalCoverMultiplicity=multiplicity,
   wholeZeroOriginalUnits=missing,actualOldUnit=prof(atom),
   ordinaryPhiMultiplier=prof(qq),
   ordinaryZeroTwelvePlusPhiOldUnitReturn=True,
   noGenericPoleExemption=True,allEmbeddingsKept=True,statistics=STAT)
  continue
 assert xp(QD) and xp(D0) and xp(DQLAB) and xp(DD)
 field_columns=[[xp(v) for v in pair] for pair in COLUMNS]
 XX=matpol(XMAT);BB=matpol(XBLOCK);TT=matpol(TMAT);TB=matpol(TBLOCK)
 for j in range(10):
  assert pmv(XX,field_columns[2*j])==field_columns[2*j+1]
  for h in range(2):
   expected=vz()
   for z in range(2):expected=va2(expected,vs2(field_columns[2*j+z],BB[z][h]))
   assert pmv(XX,field_columns[2*j+h])==expected
   expectedT=vz()
   for z in range(2):expectedT=va2(expectedT,vs2(field_columns[2*j+z],TB[z][h]))
   assert pmv(TT,field_columns[2*j+h])==expectedT
   STAT['wholeGlobalColumnActionReturns']+=2
 say('new_full_twenty_whole_field_all_global_columns_specialized',
  field=fi,fieldDegree=fieldDegree,originalCoverMultiplicity=multiplicity,
  fieldColumnProfiles=[pvprof(v) for v in field_columns],
  allTwentyGlobalObjectsSpecialized=True,
  actualDroppedKLeadingTermsKept=True,
  noGenericENewPoleInverted=True,noKRootOrPrimarySelected=True,
  noOldWeightOrGeometryNormInverse=True,statistics=STAT)
 hit=solve_full_module(field_columns,{'whole_e_field':fi,'degree':fieldDegree})
 if hit is None:
  retained=list(range(fi,len(factors)))
  say('new_full_twenty_first_unresolved_field_and_entire_tail_retained',
   firstUnresolvedField=fi,retainedWholeFields=retained,
   absentWholeFields=absent,closedWholeFields=closed,
   entireNamedFp1009PhysicalFzeroChartExcluded=False,
   noFurtherTargetOrFieldResume=True,statistics=STAT)
  raise SystemExit(0)
 field_terminal(hit,phiPoly,fi,multiplicity)
 closed.append(fi)
 del field_columns,hit
say('new_full_twenty_first_complete_input_finished',
 factorCount=len(factors),absentWholeFields=absent,closedWholeFields=closed,
 retainedWholeFields=retained,
 entireNamedFp1009PhysicalFzeroChartExcluded=(
  not retained and len(absent)+len(closed)==len(factors)),
 allOriginalFactorMultiplicitiesRestoredByUnitLifting=True,
 allTwelveOriginalSourcesRetained=True,
 onlyOldWeightsAndAuthorizedLambdaDPositiveTargetUsed=True,
 noAutomaticCharacteristicZeroLift=True,
 noOldFrozenTargetReplayed=True,noAdditionalProjectionOrNormInverse=True,
 statistics=STAT)

