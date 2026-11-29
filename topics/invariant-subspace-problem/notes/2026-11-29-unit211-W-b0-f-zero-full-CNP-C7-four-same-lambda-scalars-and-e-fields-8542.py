#!/usr/bin/env python3
"""FIRST NEW W/b0/f0 full CNP--C7 SAME-lambda input over Fp1009.
Zero dependencies. Absolute 120 seconds / 1 GiB; outer 135 seconds.
Ten true originals: E1, Be, Bo, E2, centered E3, Ne, No, Pe, Po, Pjet-error.
True dual E1 uses both cross terms. Both complete singleton N/P pairs
retain the SAME sigma. Only necessary old monic-mean definitions are used.
NEW CNP and C7 are transported by their ordinary Pjet difference quotients.
Four new scalar targets, fixed order: norm(CNP), cross(CNP,C7),
mixed(CNP,C7), norm(C7). Every target has a complete ordinary ten-source return.
Joint k gcd over Fp1009(e), followed only by old-weight positive support;
a pure-e cover comes only from actual FINAL ten-source denominators.
Every new irreducible e field is kept whole. Its SAME four k inputs are
processed in the same fixed order; unmatched good-k factors are retained.
No extra projection, free-four matrix, old Nlow/NS target, old 096 tail,
or Gnu-zero 32-minor / same-k computation is run. No root is selected.
UNEXECUTED. No retries, reordered inputs or changed budget.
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
RAW=[E1rho.a,EBrho.a,EBrho.b,E2,E3,FN.a,FN.b,FP.a,FP.b,Perr]
NAMES=['true_dual_E1','true_EB_even','true_EB_odd','raw_E2',
 'raw_centered_E3','complete_Ne','complete_No','complete_Pe',
 'complete_Po','raw_Pjet_error']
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
# No old head determinant, old twelve columns, old 36/47 target is run.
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
 qtag[9]-=gmean[i]*difference_quotient(RAW[i],4,tP)/(3*bc*Phi)
 qL+=gmean[i]*substitute(RAW[i],4,tP)
qc(qL,combo(qtag))
assert degree(qL,2)==2 and coefficient(qL,2,2)==1
assert degree(qL,3)<=0 and degree(qL,4)<=0
qa,qb=coefficient(qL,2,1),coefficient(qL,2,0)
qc(qL,lam*lam+qa*lam+qb)
assert weight(qa.n) and weight(qa.d) and weight(qb.n) and weight(qb.d)

# Genuinely new CNP five-source quartic, on the full free sigma graph.
UT=(T+ell)*gamma**2+delta*(T-3*ell)
Cfull=(6*lam*ell*M*Pe+2*lam*m*M*Po+3*m*M*a0*No
 -6*lam*ell*M*P*a0**3+6*lam*P*UT*D
 +8*lam*P*delta*(T**3-ell**2*B3))
Ctag=[R() for _ in RAW]
Ctag[7]=6*lam*ell*M;Ctag[8]=2*lam*m*M;Ctag[6]=3*m*M*a0
Ctag[3]=-6*lam*ell*P*UT;Ctag[4]=8*lam*P*delta*ell**2
qc(Cfull,combo(Ctag));assert degree(Cfull,3)<=0
# Genuinely new four-NP SAME-sigma cross, never a norm chosen per root.
Ae=a0*Ne-2*lam*Pe;Be=gamma*Ne-delta*No
Ao=a0*No-2*lam*Po;Bo=gamma*No-Ne
Re=Ae+Be*sigma;Ro=Ao+Bo*sigma
retag=ta(ta(ts(unit_tag(5),alpha),ts(unit_tag(6),-delta*sigma)),ts(unit_tag(7),-2*lam))
rotag=ta(ta(ts(unit_tag(6),alpha),ts(unit_tag(5),-sigma)),ts(unit_tag(8),-2*lam))
qc(Re,combo(retag));qc(Ro,combo(rotag))
Zfull=Bo*Ae-Be*Ao
Ztag=ta(ts(retag,Bo),ts(rotag,-Be))
qc(Zfull,combo(Ztag))
qc(Zfull,a0*(delta*No*No-Ne*Ne)+2*lam*((gamma*Ne-delta*No)*Po-(gamma*No-Ne)*Pe))
assert degree(Zfull,3)<=0
# Keep BOTH ordinary Pjet differences, including the full raw t coordinate.
C=substitute(Cfull,4,tP);Z=substitute(Zfull,4,tP)
Ctag[9]-=difference_quotient(Cfull,4,tP)/(3*bc*Phi)
Ztag[9]-=difference_quotient(Zfull,4,tP)/(3*bc*Phi)
qc(C,combo(Ctag));qc(Z,combo(Ztag))
assert degree(C,2)<=4 and degree(Z,2)<=7
assert degree(C,3)<=0 and degree(Z,3)<=0
assert degree(C,4)<=0 and degree(Z,4)<=0
def monic_div(F):
 orig=R(F);rem=orig;quot=R()
 while degree(rem,2)>=2:
  j=degree(rem,2)-2;cf=coefficient(rem,2,j+2)
  term=cf*lam**j;quot+=term;rem-=term*qL
 qc(orig,quot*qL+rem)
 STAT['newCNP_C7MonicDivisions']+=1;return quot,rem
UC,RC=monic_div(C);UZ,RZ=monic_div(Z)
RCtag=ta(Ctag,ts(qtag,-UC));RZtag=ta(Ztag,ts(qtag,-UZ))
qc(RC,combo(RCtag));qc(RZ,combo(RZtag))
AC,BC=coefficient(RC,2,0),coefficient(RC,2,1)
AZ,BZ=coefficient(RZ,2,0),coefficient(RZ,2,1)
for rr,at,bt,tg in [(RC,AC,BC,RCtag),(RZ,AZ,BZ,RZtag)]:
 qc(rr,at+bt*lam)
 qc(-qb*bt+(at-qa*bt)*lam,combo(ta(ts(tg,lam),ts(qtag,-bt))))
 STAT['newFourColumnReturns']+=2
for cc in (AC,BC,AZ,BZ):
 assert weight(cc.n) and weight(cc.d)
NC=AC*AC-qa*AC*BC+qb*BC*BC
NZ=AZ*AZ-qa*AZ*BZ+qb*BZ*BZ
XC=AC*BZ-AZ*BC
YC=AC*AZ-qa*AC*BZ+qb*BC*BZ
normCtag=ta(ts(RCtag,AC-qa*BC-BC*lam),ts(qtag,BC*BC))
normZtag=ta(ts(RZtag,AZ-qa*BZ-BZ*lam),ts(qtag,BZ*BZ))
crossTag=ta(ts(RCtag,BZ),ts(RZtag,-BC))
mixedTag=ta(ta(ts(RZtag,AC),ts(RCtag,-BZ*(lam+qa))),ts(qtag,BC*BZ))
SEED_NAMES=['new_norm_CNP','new_cross_CNP_C7','new_mixed_CNP_C7','new_norm_C7']
SCALARS=[NC,XC,YC,NZ];RATIONAL_TAGS=[normCtag,crossTag,mixedTag,normZtag]
for rr,tg in zip(SCALARS,RATIONAL_TAGS):
 qc(rr,combo(tg));assert weight(rr.n) and weight(rr.d)
 STAT['newFourCompleteTenOriginalReturns']+=1
say('new_CNP_C7_same_lambda_full_true_original_definitions',
 prime=PRIME,originalNames=NAMES,freeSigmaKept=True,trueDualCross=True,
 CNPActualLambdaDegree=degree(C,2),C7ActualLambdaDegree=degree(Z,2),
 fixedScalarOrder=SEED_NAMES,completeTenOriginalReturns=True,
 ordinaryPjetDifferencesReturned=True,noOldNlowOrWeightedNSTarget=True,
 noOld096OrGnuTarget=True,noNewGeometricHeadInverse=True,statistics=STAT)

# Only actual old-weight denominators; no geometry-dependent unit norm.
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
   g=p.gcd(aa0)
   if int(g.total_degree())==0:break
   p=exact(p,g);prod*=g;STAT['oldPaidDenominatorDivisions']+=1
 assert int(p.total_degree())==0 and prod*p==before
 assert int(p.coefficient(0))%PRIME
 paid_seen.add(key)
for _,atom in ATOMS:pay_den(atom.d,FOUNDATIONS)
PAID=[(n,v.n) for n,v in ATOMS]
for den in RAWDEN:pay_den(den,PAID)
def strip_paid(p):
 assert p and weight(p)
 out=p;fac=ONE;hist=[]
 for label,atom in PAID:
  n=0
  while True:
   gg=out.gcd(atom)
   if int(gg.total_degree())==0:break
   out=exact(out,gg);fac*=gg;n+=1
  if n:hist.append({'paidUnit':label,'gcdLayers':n})
 assert out*fac==p;pay_den(fac,PAID)
 return out,fac,hist
SEEDS=[];TARGETS=[];TAGS=[];REMOVED=[]
for index,(rr,ttag) in enumerate(zip(SCALARS,RATIONAL_TAGS)):
 # First change to all TEN actual ordinary raw numerators.
 nt=[ttag[i]/R(RAWDEN[i]) for i in range(len(RAW))]
 den=rr.d
 for vv in nt:
  pay_den(vv.d,PAID);den=lcmp(den,vv.d)
 pay_den(den,PAID)
 target=exact(den,rr.d)*rr.n
 tags=[exact(den,vv.d)*vv.n for vv in nt]
 assert sum((v*f for v,f in zip(tags,RAWNUM)),ZERO)==target
 common=target if target else ONE
 if target:
  for v in tags:
   if v:common=common.gcd(v)
 if not common:common=ONE
 target=exact(target,common);tags=[exact(v,common) for v in tags]
 assert sum((v*f for v,f in zip(tags,RAWNUM)),ZERO)==target
 STAT['ordinaryTenNumeratorReturns']+=1
 if target:normalized,removed,hist=strip_paid(target)
 else:normalized,removed,hist=ZERO,ONE,[]
 assert normalized*removed==target
 SEEDS.append(normalized);TARGETS.append(target);TAGS.append(tags);REMOVED.append(removed)
 say('new_CNP_C7_complete_ordinary_scalar',index=index,name=SEED_NAMES[index],
  primitive=prof(target),allTenMultiplierCommon=prof(common),normalized=prof(normalized),
  removedOldPaid=prof(removed),paidGcdLayers=hist,
  completeOrdinaryTenOriginalReturn=True,allSigmaAndTCoordinatesReturned=True,
  zeroAndDroppedLeadingTermsRetained=True,statistics=STAT)

# Exact univariate Fp arithmetic; coefficient fields Fp(e) and each WHOLE K_phi.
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

# Every input here is one of the FOUR new CNP/C7 targets.
def joint_same_k(polys,scope):
 g=[];tags=[[] for _ in SEEDS]
 for index,pol in enumerate(polys):
  tick();pol=pt(pol)
  if not g:
   if pol:
    c0=CF(1)/pol[-1];g=ps(pol,c0);tags[index]=[c0]
  elif pol:
   ng,x0,y0=pxgcd(g,pol)
   tags=[pm(x0,v) for v in tags];tags[index]=pa(tags[index],y0);g=ng
  back=[]
  for vv,ff in zip(tags,polys):back=pa(back,pm(vv,ff))
  assert back==g;STAT['newFourSameKBezoutReturns']+=1
  say('new_CNP_C7_same_k_step',scope=scope,index=index,
   name=SEED_NAMES[index],gcd=pprofile(g),
   completeFourInputMultipliers=[pprofile(v) for v in tags],
   completeSameKReturn=True,statistics=STAT)
  if len(g)==1:break
 return g,tags
def positive_old_support(g,tags,polys,paid_values,scope):
 if not g:
  say('new_CNP_C7_all_four_zero_retained',scope=scope,statistics=STAT)
  return None
 rem=g[:];sold=[CF(1)];used=[];layers=[]
 for label,atom in paid_values:
  assert atom
  hit=False
  while len(rem)>1:
   gg,xa,xb=pxgcd(rem,atom)
   assert pa(pm(xa,rem),pm(xb,atom))==gg
   if len(gg)==1:break
   quotient,rr=pd(rem,gg);assert not rr and pm(quotient,gg)==rem
   layers.append({'paidUnit':label,'removedDegree':len(gg)-1,
    'remainingDegree':len(quotient)-1})
   rem=quotient;hit=True;STAT['oldWeightPrimaryReturns']+=1
  if hit:sold=pm(sold,atom);used.append(label)
 say('new_CNP_C7_complete_old_weight_primary_check',scope=scope,
  gcd=pprofile(g),unpaidGood=pprofile(rem),selectedOldUnits=used,
  primaryLayers=layers,allMultiplicitiesKept=True,
  noGeometryNormInverted=True,statistics=STAT)
 if len(rem)>1:return None
 exponent=len(g)-1;target=ppow(sold,exponent)
 qg,rr=pd(target,g);assert not rr and pm(qg,g)==target
 betas=[pm(qg,v) for v in tags]
 back=[]
 for beta,pol in zip(betas,polys):back=pa(back,pm(beta,pol))
 assert back==target;STAT['positiveOldSupportReturns']+=1
 return target,betas,exponent,used

CF=FE
generic_inputs=[xp(v) for v in SEEDS]
generic_paid=[(name,xp(v)) for name,v in PAID]
assert all(v for _,v in generic_paid)
g,gtags=joint_same_k(generic_inputs,'generic_Fp1009(e)')
hit=positive_old_support(g,gtags,generic_inputs,generic_paid,'generic_Fp1009(e)')
if hit is None:
 say('new_CNP_C7_generic_unpaid_same_k_curve_retained',
  entireNamedResidueChartExcluded=False,noPureECoverClaim=True,
  noExtraProjectionOrFiniteFourMatrix=True,
  allFourOrdinaryTenSourceReturnsKept=True,statistics=STAT)
 raise SystemExit(0)
target,beta,power,selected=hit
active=[i for i,v in enumerate(beta) if v]
assert active
unitAll=ONE
for i in active:unitAll*=REMOVED[i]
pay_den(unitAll,PAID)
lifted=[generic_pol_to_R(v) for v in beta]
terminal=[R() for _ in RAW]
for i in active:
 other=ONE
 for j in active:
  if j!=i:other*=REMOVED[j]
 for h in range(len(RAW)):terminal[h]+=lifted[i]*R(other*TAGS[i][h])
targetR=generic_pol_to_R(target)*R(unitAll)
assert targetR.d==ONE and weight(targetR.n)
pay_den(targetR.n,PAID)
qc(sumR(v*R(f) for v,f in zip(terminal,RAWNUM)),targetR)
STAT['genericOrdinaryTenReturns']+=1
# Actual FINAL ten multipliers alone determine the exceptional e divisor.
den=ONE
for vv in terminal:
 assert pure_e(vv.d);den=lcmp(den,vv.d)
assert pure_e(den)
ordinary=[exact(den,vv.d)*vv.n for vv in terminal]
ordinaryTarget=den*targetR.n
assert sum((a0*f for a0,f in zip(ordinary,RAWNUM)),ZERO)==ordinaryTarget
common=ordinaryTarget
for aa0 in ordinary:
 if aa0:common=common.gcd(aa0)
assert common and weight(common)
ordinary=[exact(v,common) for v in ordinary]
ordinaryTarget=exact(ordinaryTarget,common)
assert sum((v*f for v,f in zip(ordinary,RAWNUM)),ZERO)==ordinaryTarget
# Split only the proved common factor between pure-e den and old-unit target.
ce=den.gcd(common);cu=exact(common,ce)
cover0=exact(den,ce);oldUnit0=exact(targetR.n,cu)
assert pure_e(cover0) and cover0*oldUnit0==ordinaryTarget
pay_den(oldUnit0,PAID)
cover,paidCover,paidHistory=strip_paid(cover0)
finalUnit=oldUnit0*paidCover
assert pure_e(cover) and cover*finalUnit==ordinaryTarget
pay_den(finalUnit,PAID)
rationalOrdinary=[ordinary[i]*RAWDEN[i] for i in range(len(RAW))]
qc(sumR(R(v)*f for v,f in zip(rationalOrdinary,RAW)),R(ordinaryTarget))
STAT['genericActualTenDenominatorReturns']+=1
say('new_CNP_C7_generic_complete_ten_original_pure_e_cover',
 originalTarget=prof(ordinaryTarget),actualPureEDenominator=prof(den),
 allTenCommon=prof(common),cover=prof(cover),paidCoverLayers=paidHistory,
 actualOldUnitTarget=prof(finalUnit),supportPower=power,
 selectedSupport=selected,activeScalars=active,
 ordinaryTenMultipliers=[prof(v) for v in ordinary],
 actualRationalOriginalMultipliers=[prof(v) for v in rationalOrdinary],
 completeOrdinaryTenOriginalReturn=True,completeActualDenominatorReturn=True,
 allSigmaLambdaTCoordinatesKept=True,noModToQQPromotion=True,statistics=STAT)
co=ecoeffs(cover);assert co
if len(co)==1:
 say('new_CNP_C7_generic_old_unit_full_original_exclusion',
  entireNamedResidueChartExcluded=True,retainedFields=[],
  noExtraProjectionOrFiniteFourMatrix=True,statistics=STAT)
 raise SystemExit(0)
factorUnit,factorList=nmod_poly(co,PRIME).factor()
factors=[];product=[int(factorUnit)%PRIME]
for ff,mm in factorList:
 cf=trim0(ff.coeffs());mm=int(mm)
 factors.append((cf,mm));product=mul0(product,pow0(cf,mm))
assert product==co;STAT['completeFactorProducts']+=1
factors.sort(key=lambda z:(len(z[0]),tuple(z[0])))
say('new_CNP_C7_complete_new_e_cover_factors',cover=up(co),
 factors=[{'factor':up(phi),'multiplicity':mm} for phi,mm in factors],
 fullFactorProductReturned=True,noRootChosen=True,statistics=STAT)

absent=[];closed=[];retained=[]
for fi,(phi,multiplicity) in enumerate(factors):
 tick();CF=K;K.mod=sc0(phi,invp(phi[-1]));fieldDegree=len(K.mod)-1
 phiPoly=eembed(K.mod)
 field_inputs=[xp(v) for v in SEEDS]
 field_paid=[(name,xp(v)) for name,v in PAID]
 missing=[name for name,v in field_paid if not v]
 if missing:
  label=missing[0];atom=dict(PAID)[label]
  qq,rr=divmod(atom,phiPoly);assert not rr and qq*phiPoly==atom
  STAT['wholeFieldOldUnitIdentities']+=1
  absent.append(fi)
  say('new_CNP_C7_whole_e_field_absent_by_old_weight',
   field=fi,fieldDegree=fieldDegree,projectionMultiplicity=multiplicity,
   zeroAsWholeKkPolynomials=missing,ordinaryOldUnitPhiReturned=True,
   allEmbeddingsKept=True,statistics=STAT)
  continue
 # The exact global polynomial identities specialize without any new inverse.
 for index in range(len(SEEDS)):
  assert pm(xp(REMOVED[index]),field_inputs[index])==xp(TARGETS[index])
  err=sum((v*f for v,f in zip(TAGS[index],RAWNUM)),ZERO)-TARGETS[index]
  assert not err;STAT['fieldFourSourceDefinitionReturns']+=1
 fg,ftags=joint_same_k(field_inputs,{'whole_e_field':fi,'degree':fieldDegree})
 fhit=positive_old_support(fg,ftags,field_inputs,field_paid,
  {'whole_e_field':fi,'degree':fieldDegree})
 if fhit is None:
  retained.append(fi)
  say('new_CNP_C7_whole_e_field_unpaid_k_support_retained',
   field=fi,fieldDegree=fieldDegree,projectionMultiplicity=multiplicity,
   allGoodKRootsAndMultiplicitiesKept=True,noAdditionalFieldTarget=True,
   statistics=STAT)
  continue
 ftarget,fbeta,fpower,fselected=fhit
 factive=[i for i,v in enumerate(fbeta) if v];assert factive
 uall=ONE
 for i in factive:uall*=REMOVED[i]
 pay_den(uall,PAID)
 finalTags=[ZERO for _ in RAW]
 for i in factive:
  other=ONE
  for j in factive:
   if j!=i:other*=REMOVED[j]
  coef=field_pol_lift(fbeta[i])*other
  for h in range(len(RAW)):finalTags[h]+=coef*TAGS[i][h]
 literalSupport=ONE
 for label in fselected:literalSupport*=dict(PAID)[label]
 finalTarget=literalSupport**fpower*uall
 pay_den(finalTarget,PAID)
 assert xp(finalTarget)==pm(ftarget,xp(uall))
 difference=sum((v*f for v,f in zip(finalTags,RAWNUM)),ZERO)-finalTarget
 phiTag,rem=divmod(difference,phiPoly)
 assert not rem and phiTag*phiPoly==difference
 assert sum((v*f for v,f in zip(finalTags,RAWNUM)),ZERO)-phiTag*phiPoly==finalTarget
 STAT['wholeFieldOrdinaryTenPlusPhiReturns']+=1
 # Return actual rational originals, not just quotient-ring coordinates.
 rationalTags=[finalTags[i]*RAWDEN[i] for i in range(len(RAW))]
 qc(sumR(R(v)*f for v,f in zip(rationalTags,RAW))-R(phiTag*phiPoly),R(finalTarget))
 STAT['wholeFieldActualDenominatorReturns']+=1
 closed.append(fi)
 say('new_CNP_C7_whole_e_field_ordinary_ten_original_plus_phi_return',
  field=fi,fieldDegree=fieldDegree,projectionMultiplicity=multiplicity,
  supportPower=fpower,selectedOldSupport=fselected,activeScalars=factive,
  actualTarget=prof(finalTarget),phiMultiplier=prof(-phiTag),
  ordinaryTenMultipliers=[prof(v) for v in finalTags],
  actualRationalOriginalMultipliers=[prof(v) for v in rationalTags],
  completeOrdinaryTenPlusPhiReturn=True,completeActualDenominatorReturn=True,
  allEmbeddingsAndOriginalCoverThicknessKept=True,
  noGeometryUnitNormInverse=True,statistics=STAT)
say('new_CNP_C7_first_input_complete',factorCount=len(factors),
 absentFields=absent,closedFields=closed,retainedFields=retained,
 entireNamedResidueChartExcluded=not retained and len(absent)+len(closed)==len(factors),
 necessaryCoverOnlyWhenRetained=True,noAutomaticCharacteristicZeroLift=True,
 noOldFrozenTargetReplayed=True,noExtraProjectionOrFiniteFourMatrix=True,
 statistics=STAT)
