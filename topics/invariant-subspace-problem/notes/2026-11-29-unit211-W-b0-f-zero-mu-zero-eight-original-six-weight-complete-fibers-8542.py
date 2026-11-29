#!/usr/bin/env python3
"""FIRST NEW W/b0/f0/mu0: fixed original eight-to-six weight input.
Fp1009, zero dependencies, 120 seconds / 1 GiB, outer 135 seconds.
lambda=3/2, T=0, w=1/2. Hplus fixes sigma0; full NV fixes tstar.
Five TRUE original geometric values plus Rmu are transported to eight
ordinary originals before any elimination. Fixed seed order:
N1, Pjet_error/3, true_dual_E1, EB_even, EB_odd, Rmu.
The only generic target is these six NEW same-point values in Fp(e)[k].
Only its final actual eight multipliers determine the pure-e denominator.
All factors of the new cover are processed over whole finite fields.
No old free-f mu0, F_R/F_W/N5, u/y projection, or old frozen tail is loaded.
UNEXECUTED. No retries, reordering, alternate target, or budget extension.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={k:0 for k in [
'ordinaryExactDivisions','rationalIdentities','rhoIdentities',
'oldDenominatorChecks','oldPaidLayers','trueTraceReturns',
'sigmaAndTOrdinaryReturns','newEightOriginalSeedReturns',
'FpPolynomialDivisions','FpBezoutReturns','baseFractionInverses',
'wholeFieldInverses','kPolynomialDivisions','sameKOriginalReturns',
'completePaidPrimaryDivisions','positiveSupportReturns',
'genericEightMultiplierReturns','genericPureEDenominatorReturns',
'genericCommonReturns','newCoverFactorProducts',
'wholeFieldEightOriginalReturns','wholeFieldPhiReturns',
'wholeFieldForbiddenReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('e','k','sigma','t'),PRIME,'lex')
ep,kp,sp,tp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
def weight(p):return all(int(ex[2])==int(ex[3])==0 for ex in p.to_dict())
def pure_e(p):return all(int(ex[1])==int(ex[2])==int(ex[3])==0 for ex in p.to_dict())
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
 return {'degrees_e_k_sigma_t':list(map(int,p.degrees())) if p else [-1]*4,
  'totalDegree':int(p.total_degree()) if p else -1,
  'terms':len(data),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def rp(a):
 a=R(a);return {'numerator':prof(a.n),'denominator':prof(a.d)}
def lcmp(a,b):return exact(a,a.gcd(b))*b

# Only original W weight definitions, with e=u-1. No old output is read.
e,k,sigma,t=map(R,(ep,kp,sp,tp))
u=e+1;sw=2*u-1;Q=e*k;Vbar=u*k+2
Nw=(k+2)**2-2*e*k;ell=u*Nw/(k*Vbar)
delta=1-Q;m=u-ell;M=delta*ell**2-m*m;bc=M/(4*delta)
aa=1-ell;V2=2*u-ell*Q;T0=V2-2*u*u
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
P02=(2-3*u)*V2-Q*u+2*u**3;Phi=T0+4*u-4+Q
theta=u-ell*Q;lam=R(3)/2;T=R();w=R(1)/2
D=R(5)*ell/2;K3=R(7)*ell**2/2
S=((1-u)*T0-lam*P02)/Q;W1=T0/2
V=S+bc*t;x=(theta*V-m*W1)/M;y=(ell*W1-u*V)/M
A1=-2*S

# rho is a whole quadratic algebra; no root or embedding is selected.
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
E0=tau(vm(rows[0],rows[0]))-2*Kd[0]-2*d[0]**2+2*F2*d[0]
ec(E0,0);ec(N4(rows[0]),2*lam*P02)
# This literal formula is the true dual coefficient, never mean(row1).
E1rho=2*tau(vm(rows[0],rows[1]))-2*Kd[1]-4*d[0]*d[1]+2*F2*d[1]
EB=tau(vm(rows[2],rows[2]))-2*Kd[2]-2*d[2]**2+2*F2*d[2]
EC=tau(vm(rows[3],rows[3]))-2*Kd[3]-2*d[3]**2+2*F2*d[3]
N1rho=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-ER(3*P02)
PjetOver3=(tau(vm(vm(rows[0],rows[0]),rows[1]))
 -tau(rows[1])*tau(vm(rows[0],rows[0]))
 -2*ER(u)*tau(vm(rows[0],rows[1]))+2*ER(u*u)*tau(rows[1]))
Perrrho=3*PjetOver3-ER(3*w*P02)
hB=one+ER(m*sigma/ell)-rho*ER(sigma);hC=hB.conj()
vv=[one,ER(w),hB,hC]
E2rho=b*(hB-one)**2+c*(hC-one)**2-ER(R(5)/2)
E3rho=b*(hB-one)**3+c*(hC-one)**3-ER(R(7)/2)
NVrho=N4(vv)
for a0 in (E1rho,N1rho,Perrrho,E2rho,E3rho,NVrho):assert not a0.b
ec(EC,EB.conj());ec(tau(vv),lam)
E1,N1,Perr,E2,E3,NV=[a0.a for a0 in (E1rho,N1rho,Perrrho,E2rho,E3rho,NVrho)]
Be,Bo=EB.a,EB.b
LP=P02*ell+T0*S+bc*Phi*t
qc(Perr,3*LP)
qc(E2,(M*sigma*sigma-D)/ell)
Hplus=2*m*D*sigma-K3
qc(Hplus,ell**2*E3-2*m*ell*sigma*E2)
STAT['trueTraceReturns']+=7

# Entire mu0 ordinary sigma and t elimination; every divisor is old-paid.
sigma0=7*ell/(10*m);U2=u*u-ell*ell*Q;Zmu=U2*S-m*ell*T0
qc(U2,M+2*u*m)
qc(NV,2*sigma*sigma*(Zmu+2*m*u*bc*t)/ell**2-M*sigma/ell)
cv0=49*bc*u/(25*m);dv0=R(7)*(7*Zmu-5*m*M)/(50*m*m)
tstar=(5*m*M-7*Zmu)/(14*bc*u*m)
Qv=2*(sigma+sigma0)*(Zmu+2*m*u*bc*t)/ell**2-M/ell
qc(Hplus,5*m*ell*(sigma-sigma0))
Nv0=substitute(NV,2,sigma0)
qc(Nv0,cv0*t+dv0);qc(dv0,-cv0*tstar)
qc(NV-Nv0,(sigma-sigma0)*Qv)
Rmu=49*M*ell-250*m*m
qc(Rmu,100*m*m*E2-(20*m*M/ell**2)*(sigma+sigma0)*Hplus)
STAT['sigmaAndTOrdinaryReturns']+=5

# Final labels are true originals, with Hplus and LP already replaced.
RAW=[E2,E3,NV,N1,Perr,E1,Be,Bo]
NAMES=['raw_E2','raw_centered_E3','raw_complete_NV','raw_complete_N1',
       'raw_Pjet_error','true_dual_E1','true_EB_even','true_EB_odd']
def unit_tag(i):
 out=[R() for _ in RAW];out[i]=R(1);return out
def ta(a,b):return [x+y for x,y in zip(a,b)]
def ts(a,c):return [x*c for x in a]
def combo(a):return sumR(x*y for x,y in zip(a,RAW))
HT=ta(ts(unit_tag(1),ell**2),ts(unit_tag(0),-2*m*ell*sigma))
qc(Hplus,combo(HT))
rawF=[N1,LP,E1,Be,Bo]
rawFT=[unit_tag(3),ts(unit_tag(4),R(1)/3),unit_tag(5),unit_tag(6),unit_tag(7)]
SEED_NAMES=['same_point_N1','same_point_Pjet_error_over_three',
 'same_point_true_E1','same_point_EB_even','same_point_EB_odd','R_mu']
seedValues=[];seedTags=[]
for F,ftag in zip(rawF,rawFT):
 assert degree(F,2)<=0 and degree(F,3)<=2
 qc(F,combo(ftag))
 fv=substitute(F,3,tstar)
 Qt=coefficient(F,3,1)+coefficient(F,3,2)*(t+tstar)
 qc(F-fv,Qt*(t-tstar))
 tag=ta(ftag,ta(ts(unit_tag(2),-Qt/cv0),ts(HT,Qt*Qv/(cv0*5*m*ell))))
 qc(fv,combo(tag));assert weight(fv.n) and weight(fv.d)
 seedValues.append(fv);seedTags.append(tag)
 STAT['sigmaAndTOrdinaryReturns']+=1
rtag=ta(ts(unit_tag(0),100*m*m),ts(HT,-(20*m*M/ell**2)*(sigma+sigma0)))
qc(Rmu,combo(rtag));seedValues.append(Rmu);seedTags.append(rtag)
# The image of the old physical t unit is proved in this same original ideal.
TSTAR_UNIT_TAG=ta(ts(unit_tag(2),-R(tstar.d)/cv0),
                  ts(HT,R(tstar.d)*Qv/(cv0*5*m*ell)))
qc(R(tstar.n)-R(tstar.d)*t,combo(TSTAR_UNIT_TAG))

OLD_ATOMS=[(name,R(v0)) for name,v0 in [
 ('u',u),('e',e),('k',k),('Q',Q),('Vbar',Vbar),('delta',delta),
 ('ell',ell),('m',m),('M',M),('Phi',Phi),('k_plus_two',k+2),
 ('k_plus_four',k+4),('Q_minus_two',Q-2),('T0',T0),('Astar',Ast),
 ('J_minus_Q',J-Q),('two_u_minus_one',sw),('P02',P02)]]
for _,a0 in OLD_ATOMS:assert weight(a0.n) and weight(a0.d) and a0
OLD_SUPPORT=[(name,a0.n) for name,a0 in OLD_ATOMS]
DEN_CACHE=set()
def paid_den(pol):
 assert pol and weight(pol)
 key=str(pol)
 if key in DEN_CACHE:return
 rem=pol;back=ONE
 for name,atom in OLD_SUPPORT:
  while True:
   tick();g=rem.gcd(atom)
   if int(g.total_degree())==0:break
   rem=exact(rem,g);back*=g;STAT['oldPaidLayers']+=1
 assert int(rem.total_degree())==0 and rem*back==pol
 DEN_CACHE.add(key);STAT['oldDenominatorChecks']+=1
for _,a0 in OLD_ATOMS:paid_den(a0.d)
for a0 in RAW+[sigma0,cv0,1/cv0,tstar,Qv,Rmu]+sum(seedTags,[])+TSTAR_UNIT_TAG:
 paid_den(a0.d)
RAWNUM=[a0.n for a0 in RAW];RAWDEN=[a0.d for a0 in RAW]
SEEDS=[];DI=[];BRIDGE=[];Dall=ONE
for index,(value,tag) in enumerate(zip(seedValues,seedTags)):
 paid_den(value.d)
 ordinary=[tag[j]*R(value.d)/R(RAWDEN[j]) for j in range(8)]
 Di=ONE
 for a0 in ordinary:paid_den(a0.d);Di=lcmp(Di,a0.d)
 paid_den(Di)
 row=[exact(Di,a0.d)*a0.n for a0 in ordinary]
 assert Di*value.n==sum((row[j]*RAWNUM[j] for j in range(8)),ZERO)
 SEEDS.append(value.n);DI.append(Di);BRIDGE.append(row);Dall=lcmp(Dall,Di)
 STAT['newEightOriginalSeedReturns']+=1
 say('new_mu0_same_point_weight_seed_eight_true_originals',
  seedIndex=index,seedName=SEED_NAMES[index],weightNumerator=prof(value.n),
  originalRationalDenominator=prof(value.d),actualOrdinaryDi=prof(Di),
  eightOrdinaryMultipliers=[prof(a0) for a0 in row],
  allEightOrdinaryReturned=True,noSigmaTOrDInverse=True,statistics=STAT)
paid_den(Dall)
BRIDGE_ALL=[[exact(Dall,DI[i])*a0 for a0 in BRIDGE[i]] for i in range(6)]
for i in range(6):
 assert Dall*SEEDS[i]==sum((BRIDGE_ALL[i][j]*RAWNUM[j] for j in range(8)),ZERO)
SUPPORT_FACTORS=[];seen=set()
for name,atom in OLD_SUPPORT+[('same_point_image_of_old_t_unit',tstar.n)]:
 assert atom and weight(atom)
 if int(atom.total_degree())==0:continue
 atom=atom*invp(atom.coefficient(0));key=str(atom)
 if key not in seen:seen.add(key);SUPPORT_FACTORS.append((name,atom))
SUPPORT=ONE
for _,atom in SUPPORT_FACTORS:SUPPORT*=atom
say('new_mu0_complete_original_input_ready',
 seedNames=SEED_NAMES,originalNames=NAMES,
 originalNumerators=[prof(a0) for a0 in RAWNUM],
 originalDenominators=[prof(a0) for a0 in RAWDEN],
 sigma0=rp(sigma0),cv0=rp(cv0),tstar=rp(tstar),
 Rmu=rp(Rmu),Dall=prof(Dall),supportAtoms=[name for name,_ in SUPPORT_FACTORS],
 trueE1TwoCrosses=True,fullPjetTrace=True,fullNVTrace=True,
 HplusReplacedByRawE2E3=True,LPReplacedByRawPjetOverThree=True,
 imageOfOldTUnitOriginalIdentityReturned=True,
 noOldFreeFMuZeroOrN5Input=True,noOldProjectionOrFrozenTail=True,statistics=STAT)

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
 return ctx.from_dict({(j,0,0,0):int(v)%PRIME for j,v in enumerate(a) if int(v)%PRIME})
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
 return ctx.from_dict({(j,i,0,0):int(v)%PRIME
  for i,c0 in enumerate(pt(a)) for j,v in enumerate(c0.c) if int(v)%PRIME})
def joint_six(polys,scope):
 g=[];tags=[[] for _ in range(6)]
 for index,pol in enumerate(polys):
  tick();pol=pt(pol)
  if not g:
   if pol:
    inv=CF(1)/pol[-1];g=ps(pol,inv);tags=[[] for _ in range(6)]
    tags[index]=[inv]
  elif pol:
   ng,a0,b0=pxgcd(g,pol);tags=[pm(a0,v) for v in tags]
   tags[index]=pa(tags[index],b0);g=ng
  check=[]
  for v,p0 in zip(tags,polys):check=pa(check,pm(v,p0))
  assert check==g;STAT['sameKOriginalReturns']+=1
  say('new_mu0_six_original_same_k_step',scope=scope,seedIndex=index,
   seedName=SEED_NAMES[index],monicGcd=pprofile(g),
   allSixSeedMultiplierProfiles=[pprofile(v) for v in tags],
   completeSameKOriginalReturn=True,statistics=STAT)
  if len(g)==1:break
 return g,tags

def paid_positive_target(g,tags,support,scope):
 """Return S^r with all six sources only after actual complete divisibility."""
 g=pt(g)
 if not g:
  if not support:
   return [],1,[[] for _ in range(6)],'zero_old_support'
  return None,None,None,'all_six_zero'
 if len(g)==1:
  assert g==[CF(1)]
  return [CF(1)],0,tags,'one'
 good=g[:];layers=[]
 while len(good)>1:
  bad=pgcd(good,support)
  if len(bad)<=1:break
  pexact(support,bad);good=pexact(good,bad);good=pmonic(good)
  layers.append({'divisor':pprofile(bad),'remaining':pprofile(good)})
  STAT['completePaidPrimaryDivisions']+=1
 if len(good)>1:
  say('new_mu0_nonpaid_same_k_component_retained',scope=scope,
   originalGcd=pprofile(g),completePaidRemovalLayers=layers,
   fullUnpaidRemainder=pprofile(good),allMultiplicityRetained=True,
   noKPolynomialInverted=True,statistics=STAT)
  return None,None,None,'nonpaid_k_component'
 r=len(g)-1;target=ppow(support,r);quo=pexact(target,g)
 out=[pm(quo,v) for v in tags]
 STAT['positiveSupportReturns']+=1
 say('new_mu0_complete_paid_primary_positive_target',scope=scope,
  gcdBefore=pprofile(g),completePaidRemovalLayers=layers,
  targetPower=r,positiveTarget=pprofile(target),
  actualFullGcdDividesOldSupportPower=True,statistics=STAT)
 return target,r,out,'paid_support_power'

# The sole generic same-k target. All six originals were already constructed.
GENPOLYS=[xp(pol) for pol in SEEDS];GENSUPPORT=xp(SUPPORT)
say('new_mu0_generic_same_k_six_inputs',
 fixedSeedOrder=SEED_NAMES,inputProfiles=[pprofile(pol) for pol in GENPOLYS],
 coefficientField='Fp1009(e)',noOldTargetRecreated=True,statistics=STAT)
g,gTags=joint_six(GENPOLYS,'generic_Fp1009_e')
target,power,targetTags,kind=paid_positive_target(g,gTags,GENSUPPORT,'generic_Fp1009_e')
if target is None:
 say('new_mu0_generic_target_not_completed_entire_graph_retained',
  reason=kind,fullGcd=pprofile(g),
  noNewPureECover=True,noNewFieldFactorization=True,
  namedMuZeroResidueGraphExcluded=False,noAlternateTarget=True,statistics=STAT)
 raise SystemExit(0)
check=[]
for tag,pol in zip(targetTags,GENPOLYS):check=pa(check,pm(tag,pol))
assert check==pt(target)
gamma=[generic_pol_to_R(tag) for tag in targetTags]
targetP=Dall*SUPPORT**power
actual=[]
for j in range(8):
 a0=sumR(gamma[i]*R(BRIDGE_ALL[i][j]) for i in range(6))
 assert pure_e(a0.d);actual.append(a0)
qc(R(targetP),sumR(actual[j]*R(RAWNUM[j]) for j in range(8)))
STAT['genericEightMultiplierReturns']+=1
terminalDen=ONE
for a0 in actual:terminalDen=lcmp(terminalDen,a0.d)
assert pure_e(terminalDen)
tags=[exact(terminalDen,a0.d)*a0.n for a0 in actual]
left=terminalDen*targetP
assert left==sum((tags[j]*RAWNUM[j] for j in range(8)),ZERO)
STAT['genericPureEDenominatorReturns']+=1
common=left
for pol in tags:common=common.gcd(pol)
assert common and weight(common)
left=exact(left,common);tags=[exact(pol,common) for pol in tags]
assert left==sum((tags[j]*RAWNUM[j] for j in range(8)),ZERO)
qc(R(left),sumR(R(tags[j]*RAWDEN[j])*RAW[j] for j in range(8)))
STAT['genericCommonReturns']+=1;STAT['genericEightMultiplierReturns']+=1
cover=left;removed=ONE;removedHistory=[]
for name,atom in SUPPORT_FACTORS:
 count=0
 while True:
  tick();bad=cover.gcd(atom)
  if int(bad.total_degree())==0:break
  cover=exact(cover,bad);removed*=bad;count+=1
 if count:removedHistory.append({'oldUnit':name,'layers':count})
assert cover*removed==left and cover and pure_e(cover)
coverCoeffs=ecoeffs(cover)
say('new_mu0_generic_final_eight_original_pure_e_cover',
 targetKind=kind,oldSupportTargetPower=power,fullGenericGcd=pprofile(g),
 finalActualPureEDenominator=prof(terminalDen),
 commonAcrossTargetAndEightOriginals=prof(common),
 ordinaryTarget=prof(left),allEightOrdinaryNumeratorMultipliers=[prof(a0) for a0 in tags],
 actualRationalOriginalMultipliers=[prof(tags[j]*RAWDEN[j]) for j in range(8)],
 removedOnlyOriginalUnits=prof(removed),removedUnitLayers=removedHistory,
 newPureECover=up(coverCoeffs),allEightOrdinaryReturns=True,
 HplusAlreadyReturnedToRawE2E3=True,PjetReturnedWithoutScaleLoss=True,
 oldTImageUsedOnlyWithItsOriginalNVHIdentity=True,
 noIntermediatePoleDiscarded=True,noDInverse=True,
 noOldFreeFMuZeroOrProjectionOrFrozenTail=True,statistics=STAT)
if len(coverCoeffs)==1:
 say('new_f0_mu_zero_whole_named_residue_graph_excluded',
  genericCoverConstant=True,allWholeEFibersCovered=True,
  namedFp1009Wb0FzeroMuZeroExcluded=True,wholeGeneralWExcluded=False,
  noQQEmptyClaim=True,noOrdinaryISPClaim=True,statistics=STAT)
 raise SystemExit(0)

# Factor only this newly returned terminal pure-e support, once, with multiplicity.
unit,fac=nmod_poly(coverCoeffs,PRIME).factor()
factors=[];back=[int(unit)%PRIME]
for phi,mult in fac:
 co=trim0(phi.coeffs());mult=int(mult)
 assert len(co)>=2 and co[-1]==1 and mult>=1
 factors.append((co,mult));back=mul0(back,pow0(co,mult))
assert back==coverCoeffs
factors.sort(key=lambda it:(len(it[0]),tuple(it[0])))
STAT['newCoverFactorProducts']+=1
say('new_mu0_terminal_cover_complete_Fp_factorization',
 cover=up(coverCoeffs),unit=int(unit)%PRIME,
 factors=[{'factor':up(co),'multiplicity':mu0} for co,mu0 in factors],
 completeFactorProductReturned=True,noOldFactorLoaded=True,
 allOriginalPrimaryMultiplicitiesPreserved=True,statistics=STAT)

absent=[];closed=[];retained=[]
for index,(phi,mult) in enumerate(factors):
 tick();K.mod=phi;CF=K;phiP=eembed(phi)
 scope='whole_e_field_'+str(index)
 forbidden=[]
 for name,atom in SUPPORT_FACTORS:
  if not xp(atom):
   qt=exact(atom,phiP)
   assert atom==qt*phiP
   forbidden.append({'oldUnit':name,'ordinaryTarget':prof(atom),
                     'ordinaryPhiMultiplier':prof(qt)})
   STAT['wholeFieldForbiddenReturns']+=1
 if forbidden:
  absent.append(index)
  say('new_mu0_whole_e_field_original_unit_forbidden',
   fieldIndex=index,factor=up(phi),multiplicity=mult,
   ordinaryOldUnitPhiReturns=forbidden,allEightOriginalMultipliersZero=True,
   entireKFieldAndAllKValuesCovered=True,noRootChosen=True,
   primaryLiftIsAlgebraicOriginalUnitLift=True,statistics=STAT)
  continue
 fields=[xp(pol) for pol in SEEDS];support=xp(SUPPORT)
 assert support and xp(Dall)
 say('new_mu0_whole_e_field_six_same_k_inputs',
  fieldIndex=index,factor=up(phi),multiplicity=mult,
  coefficientFieldDegree=len(phi)-1,seedNames=SEED_NAMES,
  actualInputProfiles=[pprofile(pol) for pol in fields],
  allSixActualKLeadingZerosTrimmed=True,noKPolynomialInverted=True,
  allFieldEmbeddingsAndMultiplicitiesPreserved=True,statistics=STAT)
 gf,tf=joint_six(fields,scope)
 targetF,rf,ansf,kindf=paid_positive_target(gf,tf,support,scope)
 if targetF is None:
  retained.append(index)
  say('new_mu0_whole_e_field_original_target_not_returned',
   fieldIndex=index,factor=up(phi),multiplicity=mult,reason=kindf,
   fullNecessaryGcd=pprofile(gf),entireRemainingKFiberRetained=True,
   noAlternativeOrderTargetOrBudget=True,statistics=STAT)
  continue
 check=[]
 for tag,pol in zip(ansf,fields):check=pa(check,pm(tag,pol))
 assert check==pt(targetF)
 lifts=[field_pol_lift(tag) for tag in ansf]
 ordinary=[]
 for j in range(8):
  pol=sum((lifts[i]*BRIDGE_ALL[i][j] for i in range(6)),ZERO)
  quotient,remainder=divmod(pol,phiP)
  assert quotient*phiP+remainder==pol
  ordinary.append(remainder)
 targetOrdinary=Dall*SUPPORT**rf
 difference=targetOrdinary-sum((ordinary[j]*RAWNUM[j] for j in range(8)),ZERO)
 phiTag=exact(difference,phiP)
 assert targetOrdinary==sum((ordinary[j]*RAWNUM[j] for j in range(8)),ZERO)+phiP*phiTag
 qc(R(targetOrdinary),sumR(R(ordinary[j]*RAWDEN[j])*RAW[j]
                         for j in range(8))+R(phiP*phiTag))
 STAT['wholeFieldEightOriginalReturns']+=1;STAT['wholeFieldPhiReturns']+=1
 closed.append(index)
 say('new_mu0_whole_e_field_full_eight_original_plus_phi',
  fieldIndex=index,factor=up(phi),multiplicity=mult,
  targetKind=kindf,oldSupportPower=rf,
  ordinaryOriginalUnitTarget=prof(targetOrdinary),
  allEightOrdinaryNumeratorMultipliers=[prof(a0) for a0 in ordinary],
  allEightRationalOriginalMultipliers=[prof(ordinary[j]*RAWDEN[j]) for j in range(8)],
  ordinaryPhiMultiplier=prof(phiTag),
  fullOrdinaryEightAndPhiReturn=True,allKValuesCovered=True,
  HplusAlreadyReplacedByRawE2E3=True,PjetScaleThreeKept=True,
  allOriginalMultiplicitiesRetainedForNilpotentUnitLift=True,
  noDOrUnknownKHeadInverse=True,statistics=STAT)
say('new_mu0_all_whole_fields_outcome',
 newCover=up(coverCoeffs),wholeFieldCount=len(factors),
 absentWholeFields=absent,closedWholeFields=closed,retainedWholeFields=retained,
 allCompletedPrimaryMultiplicitiesKept=True,
 namedFp1009Wb0FzeroMuZeroExcluded=not retained,
 wholeGeneralWExcluded=False,noQQEmptyClaim=True,noOrdinaryISPClaim=True,
 noOldFreeFMuZeroOrFRFWN5Input=True,noOldUOrYProjection=True,
 noOldFrozenTailReplayed=True,statistics=STAT)
