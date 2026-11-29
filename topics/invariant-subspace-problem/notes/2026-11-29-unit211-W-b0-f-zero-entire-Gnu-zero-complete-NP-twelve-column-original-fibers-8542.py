#!/usr/bin/env python3
"""FIRST NEW W/b0/f0/Gnu-zero complete singleton-NP original input.
Fp1009. Zero dependencies. Absolute 120 s / 1 GiB, outer 135 s.
Nine originals: Gnu, Pjet-error, E2, centered E3, full NV,
Ne, No, Pe, Po. Six SAME-nu linear rows and all twelve base columns.
Only 32 fixed minors containing a NEW singleton NP row enter the
same-k weight gcd. Its entire good-k quotient, if needed, uses ALL six
rows and both basis multiples, then fixed targets 1 and nu^(2*d).
Only FINAL ordinary nine-source multipliers create a pure-e cover.
Every irreducible cover factor is processed in its WHOLE constant
field, with complete old-unit primary deletion, both nu roots,
nilpotents and all original cover multiplicities retained.
No old mu0, JN, hatBN, Phi, Gnu computation or payload is read.
UNEXECUTED. No retries, reordered targets or enlarged budget.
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
ctx=nmod_mpoly_ctx.get(('e','k','mu','sigma','t'),PRIME,'lex')
ep,kp,mp,sp,tp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
 return {'degrees_e_k_mu_sigma_t':list(map(int,p.degrees())) if p else [-1]*5,
  'totalDegree':int(p.total_degree()) if p else -1,
  'terms':len(data),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def rp(a):
 a=R(a);return {'numerator':prof(a.n),'denominator':prof(a.d)}
def lcmp(a,b):return exact(a,a.gcd(b))*b


# Pure W weights. All new geometry is retained as ordinary mu,sigma,t.
e,k,mu,sigma,t=map(R,(ep,kp,mp,sp,tp))
u=e+1;sw=2*u-1;Q=e*k;Vbar=u*k+2
Nw=(k+2)**2-2*e*k;ell=u*Nw/(k*Vbar)
delta=1-Q;m=u-ell;M=delta*ell**2-m*m;bc=M/(4*delta)
aa=1-ell;V2=2*u-ell*Q;T0=V2-2*u*u;W=T0/2
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
P=(2-3*u)*V2-Q*u+2*u**3;Phi=T0+4*u-4+Q
theta=u-ell*Q;kappa=u*Q*ell/Ast
lam=(mu+3)/2;T=kappa*mu;w=lam-1-T
S=((1-u)*T0-lam*P)/Q
LP=P*(T+ell)+T0*S+bc*Phi*t
tP=-(P*(T+ell)+T0*S)/(bc*Phi)
xi0=u*(kappa-ell)/M;Gnu=M*sigma-u*mu*(kappa-ell)
nu=R(1)/mu;xi=sigma/mu
a=R(4)/5;beta=R(1)/5-2*(M*xi0**2+kappa**2)/(5*ell)
qnu=nu**2+a*nu+beta
V=S+bc*t;x=(theta*V-m*W)/M;y=(ell*W-u*V)/M;A1=-2*S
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

def P3(v):
 sq=vm(v,v);tv=tau(v)
 return tau(vm(sq,v))-3*tv*tau(sq)+2*tv**3
E0=tau(vm(rows[0],rows[0]))-2*Kd[0]-2*d[0]**2+2*F2*d[0]
ec(E0,0);ec(N4(rows[0]),2*lam*P)
# Literal TRUE dual cross; never mean(row1).
E1rho=2*tau(vm(rows[0],rows[1]))-2*Kd[1]-4*d[0]*d[1]+2*F2*d[1]
PjetOver3=(tau(vm(vm(rows[0],rows[0]),rows[1]))
 -tau(rows[1])*tau(vm(rows[0],rows[0]))
 -2*ER(u)*tau(vm(rows[0],rows[1]))+2*ER(u*u)*tau(rows[1]))
Perrrho=3*PjetOver3-ER(3*w*P)
hB=one+ER((T+m*sigma)/ell)-rho*ER(sigma);hC=hB.conj()
vv=[one,ER(w),hB,hC]
A2=2*lam**2-2*lam+1;B3=4*lam**3-6*lam**2+3*lam-1
E2rho=b*(hB-one)**2+c*(hC-one)**2-ER(A2)
E3rho=b*(hB-one)**3+c*(hC-one)**3-ER(B3)
NVrho=N4(vv)
NBrho=N4(rows[2]);NCrho=N4(rows[3])
PBrho=P3(rows[2]);PCrho=P3(rows[3])
FN=NBrho-ER(2*lam*P)*hB**2
FP=PBrho-ER(P)*hB**3
ec(NCrho-ER(2*lam*P)*hC**2,FN.conj())
ec(PCrho-ER(P)*hC**3,FP.conj())
for rr in (Perrrho,E2rho,E3rho,NVrho,E1rho):assert not rr.b
Perr,E2,E3,NV=[rr.a for rr in (Perrrho,E2rho,E3rho,NVrho)]
qc(Perr,3*LP);qc(LP,bc*Phi*(t-tP))
qc(E2,(T*T+M*sigma*sigma)/ell-A2)
qc(E3,(T**3+3*T*M*sigma*sigma+2*m*M*sigma**3)/ell**2-B3)
qc(mu**2*qnu,-R(2)*E2/5+2*(sigma+mu*xi0)*Gnu/(5*ell))
RAW=[Gnu,Perr,E2,E3,NV,FN.a,FN.b,FP.a,FP.b]
NAMES=['new_Gnu','raw_Pjet_error','raw_E2','raw_centered_E3',
 'raw_complete_NV','complete_Ne','complete_No','complete_Pe','complete_Po']
RAWNUM=[rr.n for rr in RAW];RAWDEN=[rr.d for rr in RAW]
def unit_tag(i):
 out=[R() for _ in RAW];out[i]=R(1);return out
def ta(x,y):return [p0+q0 for p0,q0 in zip(x,y)]
def ts(x,c0):return [p0*c0 for p0 in x]
def combo(tag):return sumR(v*rr for v,rr in zip(tag,RAW))
qtag=ta(ts(unit_tag(2),-R(2)/(5*mu**2)),
        ts(unit_tag(0),2*(sigma+mu*xi0)/(5*ell*mu**2)))
qc(qnu,combo(qtag))
def difference_quotient(F,axis,z0):
 F=R(F);z=R(ctx.gens()[axis]);assert degree(F,axis)>=-1
 out=R()
 for j in range(1,degree(F,axis)+1):
  out+=coefficient(F,axis,j)*sumR(z**(j-1-h)*R(z0)**h for h in range(j))
 qc(F-substitute(F,axis,z0),(z-R(z0))*out)
 return out
def same_point(F,raw_index):
 Dt=difference_quotient(F,4,tP)
 Ft=substitute(F,4,tP)
 Qs=difference_quotient(Ft,3,mu*xi0)
 Fstar=substitute(Ft,3,mu*xi0)
 tag=ta(unit_tag(raw_index),ta(ts(unit_tag(1),-Dt/(3*bc*Phi)),
                                 ts(unit_tag(0),-Qs/M)))
 qc(Fstar,combo(tag));assert degree(Fstar,2)<=3
 assert all(int(ex[2])==int(ex[3])==int(ex[4])==0 for ex in Fstar.d.to_dict())
 co=[coefficient(Fstar,2,3-j) for j in range(4)]
 for cc in co:assert weight(cc.n) and weight(cc.d)
 qc(Fstar,mu**3*sumR(co[j]*nu**j for j in range(4)))
 STAT['samePointNineOriginalReturns']+=1
 return co,ts(tag,R(1)/mu**3)
# Six actual same-nu rows. Their order remains NV,E3,Ne,No,Pe,Po.
LIN=[];LT=[];L_NAMES=['full_NV','centered_E3','new_Ne','new_No','new_Pe','new_Po']
for index,raw_index in enumerate([4,3,5,6,7,8]):
 co,tag=same_point(RAW[raw_index],raw_index)
 Qq=co[3]*nu+co[2]-a*co[3]
 A=co[0]-beta*co[2]+a*beta*co[3]
 B=co[1]-a*co[2]+(a*a-beta)*co[3]
 lin=A+B*nu;lt=ta(tag,ts(qtag,-Qq))
 qc(sumR(co[j]*nu**j for j in range(4)),lin+Qq*qnu)
 qc(lin,combo(lt))
 if index==0:assert not co[3] and not co[2] and not Qq
 if index==1:
  KK=(kappa**3+3*kappa*M*xi0**2+2*m*M*xi0**3)/ell**2
  qc(A,KK-R(1)/2+R(16)*beta/5);qc(B,R(7)*beta/2-R(11)/25)
 LIN.append((A,B));LT.append(lt)
 STAT['sixLinearOriginalReturns']+=1

# Explicit independent full NV branch coefficients; no n1 inverse.
s0=-P/(2*Q);s1=((1-u)*T0-R(3)*P/2)/Q
tau0=-(P*kappa+T0*s0)/(bc*Phi);tau1=-(P*ell+T0*s1)/(bc*Phi)
ab=kappa+u*xi0;bb=2*kappa+2*m*xi0-ell
rr=(kappa*kappa+2*m*kappa*xi0-M*xi0*xi0)/ell**2
gg=-(u*kappa+(u*u-ell*ell*Q)*xi0)/ell
qc(gg+u*bb/ell,0)
qc(LIN[0][0],2*(ab*bb*(s0+bc*tau0)/ell**2-rr*s0))
qc(LIN[0][1],2*(ab*bb*(s1+bc*tau1)/ell**2-rr*s1-bb*W*xi0/ell))
STAT['completeNVLinearCoefficientReturns']+=3

OLD_ATOMS=[(name,R(v0)) for name,v0 in [
 ('u',u),('e',e),('k',k),('Q',Q),('Vbar',Vbar),('delta',delta),
 ('ell',ell),('m',m),('M',M),('Phi',Phi),('k_plus_two',k+2),
 ('k_plus_four',k+4),('Q_minus_two',Q-2),('T0',T0),('Astar',Ast),
 ('J_minus_Q',J-Q),('two_u_minus_one',sw),('P02',P)]]
OLD_SUPPORT=[(name,v.n) for name,v in OLD_ATOMS]
ORIGINAL_UNITS=OLD_SUPPORT+[('old_f0_mu_unit',mp)]
def no_sigma_t(pol):return all(int(ex[3])==int(ex[4])==0 for ex in pol.to_dict())
DEN_CACHE=set()
def paid_den(pol):
 assert pol and no_sigma_t(pol)
 key=str(pol)
 if key in DEN_CACHE:return
 rem=pol;back=ONE
 for name,atom in ORIGINAL_UNITS:
  while True:
   tick();h=rem.gcd(atom)
   if int(h.total_degree())==0:break
   rem=exact(rem,h);back*=h;STAT['oldPaidLayers']+=1
 assert int(rem.total_degree())==0 and rem*back==pol
 DEN_CACHE.add(key);STAT['oldDenominatorChecks']+=1
for _,v in OLD_ATOMS:assert v and weight(v.n) and weight(v.d);paid_den(v.d)
for v in RAW+[qnu,xi0,tP]+sum(LT,[])+qtag:paid_den(v.d)
def ordinary_bridge(value,tag,primitive=False):
 """D*seed=sum B_j*raw_numerator_j, with D only old-weight/mu units."""
 value=R(value);qc(value,combo(tag));paid_den(value.d)
 cc=[tag[j]*R(value.d)/R(RAWDEN[j]) for j in range(9)]
 D0=ONE
 for v in cc:paid_den(v.d);D0=lcmp(D0,v.d)
 out=[exact(D0,v.d)*v.n for v in cc];seed=value.n
 assert D0*seed==sum((out[j]*RAWNUM[j] for j in range(9)),ZERO)
 common=ONE
 if primitive and seed:
  common=D0*seed
  for p0 in out:common=common.gcd(p0)
  unitpart=common.gcd(D0)
  D0=exact(D0,unitpart);out=[exact(p0,unitpart) for p0 in out]
  common=exact(common,unitpart)
  assert weight(common)
  seed=exact(seed,common);out=[exact(p0,common) for p0 in out]
  STAT['completeNineMultiplierCommonReturns']+=1
 paid_den(D0)
 assert D0*seed==sum((out[j]*RAWNUM[j] for j in range(9)),ZERO)
 return seed,D0,out,common
# Complete twelve columns are verified, including their qnu quotients.
COL_PROFILES=[]
for i,((A,B),tag) in enumerate(zip(LIN,LT)):
 for basis in [0,1]:
  if not basis:value=A+B*nu;ct=tag
  else:
   value=-beta*B+(A-a*B)*nu
   ct=ta(ts(tag,nu),ts(qtag,-B))
   qc(nu*(A+B*nu),value+B*qnu)
  pn0,di,row,common=ordinary_bridge(value,ct)
  COL_PROFILES.append({'row':i,'basisNuPower':basis,'numerator':prof(pn0),
   'ordinaryDi':prof(di),'allNineMultipliers':[prof(p0) for p0 in row]})
  STAT['completeTwelveColumnOrdinaryReturns']+=1
say('new_Gnu_six_same_nu_rows_and_twelve_complete_original_columns',
 originalNames=NAMES,lineNames=L_NAMES,
 rawNumerators=[prof(p0) for p0 in RAWNUM],rawDenominators=[prof(p0) for p0 in RAWDEN],
 xi0=rp(xi0),qnuConstant=rp(beta),
 actualLinearCoefficients=[{'A':rp(A),'B':rp(B)} for A,B in LIN],
 twelveCompleteColumns=COL_PROFILES,
 trueDualCrossFormulaExplicit=True,wholeRhoAlgebra=True,
 noNewSlopeInverse=True,noXi0OrQnuConstantInverse=True,
 noOriginalRootChosen=True,noOldTargetRead=True,statistics=STAT)

# 32 fixed NEW necessary minors: each contains a singleton NP row.
# These are not declared equal to the full annihilator or physical ideal.
HALF_A=a/2;omega=nu+HALF_A;dd=HALF_A**2-beta
FIXED_PAIRS=[(2,3),(2,4),(2,5),(3,4),(3,5),(4,5),
             (0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5)]
FIXED=[('norm',i,i) for i in [4,5,2,3]]
FIXED += [('cross',i,j) for i,j in FIXED_PAIRS]
FIXED += [('mixed',i,j) for i,j in FIXED_PAIRS]
assert len(FIXED)==32 and all(i>=2 or j>=2 for _,i,j in FIXED)
SEEDS=[];DI=[];BRIDGE=[];SEED_NAMES=[];Dall=ONE
for index,(kind,i,j) in enumerate(FIXED):
 Ai,Bi=LIN[i];Aj,Bj=LIN[j];Ci=Ai-HALF_A*Bi;Cj=Aj-HALF_A*Bj
 if kind=='norm':
  val=Ci*Ci-dd*Bi*Bi
  tag=ta(ts(LT[i],Ci-Bi*omega),ts(qtag,Bi*Bi))
 elif kind=='cross':
  val=Ci*Bj-Cj*Bi;tag=ta(ts(LT[i],Bj),ts(LT[j],-Bi))
 else:
  val=Ci*Cj-dd*Bi*Bj
  tag=ta(ta(ts(LT[j],Ci),ts(LT[i],-Bj*omega)),ts(qtag,Bi*Bj))
 assert weight(val.n) and weight(val.d)
 seed,di,row,common=ordinary_bridge(val,tag,primitive=True)
 assert weight(seed)
 SEEDS.append(seed);DI.append(di);BRIDGE.append(row)
 name=kind+'_'+L_NAMES[i]+'_'+L_NAMES[j];SEED_NAMES.append(name)
 Dall=lcmp(Dall,di);STAT['newNPNecessaryMinorNineReturns']+=1
 say('new_Gnu_NP_minor_complete_nine_ordinary_return',
  index=index,kind=kind,rows=[i,j],name=name,
  necessaryWeightNumerator=prof(seed),ordinaryDi=prof(di),
  commonAcrossTargetAndNineMultipliers=prof(common),
  ordinaryNineMultipliers=[prof(p0) for p0 in row],
  containsNewCompleteSingletonNP=True,allHeadZeroRetained=True,
  ordinaryIdentityReturned=True,statistics=STAT)
paid_den(Dall)
BRIDGE_ALL=[[exact(Dall,di)*v for v in row] for di,row in zip(DI,BRIDGE)]
for i in range(len(SEEDS)):
 assert Dall*SEEDS[i]==sum((BRIDGE_ALL[i][j]*RAWNUM[j] for j in range(9)),ZERO)
SUPPORT_FACTORS=[];seen=set()
for name,atom in OLD_SUPPORT:
 assert atom and weight(atom)
 if int(atom.total_degree())==0:continue
 atom=atom*invp(atom.coefficient(0));key=str(atom)
 if key not in seen:seen.add(key);SUPPORT_FACTORS.append((name,atom))
SUPPORT=ONE
for _,atom in SUPPORT_FACTORS:SUPPORT*=atom
# Polynomials in formal nu before any quotient. Their scales are old-paid.
LINE_SCALES=[];LINE_POLYS=[]
for A,B in LIN:
 dl=lcmp(A.d,B.d);paid_den(dl)
 LINE_SCALES.append(dl)
 LINE_POLYS.append([exact(dl,A.d)*A.n,exact(dl,B.d)*B.n])
DQ=beta.d;paid_den(DQ)
QPOL=[beta.n,DQ*invp(5)*4,DQ]
assert all(weight(v) for row in LINE_POLYS for v in row)
assert all(weight(v) for v in QPOL)
qc(R(DQ)*qnu,sumR(R(QPOL[j])*nu**j for j in range(3)))
say('new_Gnu_complete_NP_weight_inputs_ready',
 fixedOrder=SEED_NAMES,necessaryMinorCount=len(SEEDS),
 fullSixLineRowsKept=True,fullTwelveColumnsKept=True,
 actualOrdinaryDall=prof(Dall),oldWeightSupport=[name for name,_ in SUPPORT_FACTORS],
 genericKCoefficientField='Fp1009(e)',
 finiteQuotientTargets=['one','nu^(2*degree_good_k)'],
 noKRootChosen=True,noQnuConstantInverse=True,
 noTOrSigmaUnitNeededForTargets=True,noOldGcdOrPayloadLoaded=True,statistics=STAT)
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
def joint_new_np(polys,scope):
 g=[];tags=[[] for _ in SEEDS]
 for index,pol in enumerate(polys):
  tick();pol=pt(pol)
  if not g:
   if pol:
    c0=CF(1)/pol[-1];g=ps(pol,c0);tags=[[] for _ in SEEDS];tags[index]=[c0]
  elif pol:
   ng,x0,y0=pxgcd(g,pol)
   tags=[pm(x0,v) for v in tags];tags[index]=pa(tags[index],y0);g=ng
  check=[]
  for v,p0 in zip(tags,polys):check=pa(check,pm(v,p0))
  assert check==g;STAT['sameKNewNPReturns']+=1
  say('new_Gnu_NP_same_k_complete_step',scope=scope,index=index,
   seed=SEED_NAMES[index],gcd=pprofile(g),
   allNewMinorMultipliers=[pprofile(v) for v in tags],
   completeSameKReturn=True,statistics=STAT)
  if len(g)==1:break
 return g,tags

# Formal nu polynomials over CF[k], with ordinary quotient bookkeeping.
def bt(P):
 P=[pt(v) for v in P]
 while P and not P[-1]:P.pop()
 return P
def ba(P,Q0):
 out=[[] for _ in range(max(len(P),len(Q0)))]
 for i,v in enumerate(P):out[i]=pa(out[i],v)
 for i,v in enumerate(Q0):out[i]=pa(out[i],v)
 return bt(out)
def bs(P,c0):return bt([ps(v,c0) for v in P])
def bn(P,Q0):return ba(P,bs(Q0,-1))
def bk(P,pol):return bt([pm(v,pol) for v in P])
def bm(P,Q0):
 if not P or not Q0:return []
 out=[[] for _ in range(len(P)+len(Q0)-1)]
 for i,v in enumerate(P):
  for j,w0 in enumerate(Q0):out[i+j]=pa(out[i+j],pm(v,w0))
 return bt(out)
def bmono(kpower,nupower):
 return [[] for _ in range(nupower)]+[[CF() for _ in range(kpower)]+[CF(1)]]
def bprofile(P):
 bb=json.dumps([pprofile(v) for v in bt(P)],sort_keys=True,separators=(',',':')).encode()
 return {'nuDegree':len(bt(P))-1,'maximumKDegree':max((len(v)-1 for v in P),default=-1),
  'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def b_to_R(P):return sumR(pol_to_R(v)*nu**j for j,v in enumerate(bt(P)))
def bdivide_nu(P,mono):
 assert len(mono)==3 and mono[-1]==[CF(1)]
 A=bt(P);before=bt(P);q0=[[] for _ in range(max(0,len(A)-2))]
 while len(A)>=3:
  shift=len(A)-3;lc=A[-1];q0[shift]=pa(q0[shift],lc)
  A=bn(A,[[] for _ in range(shift)]+bk(mono,lc))
 q0=bt(q0);assert ba(A,bm(q0,mono))==before
 STAT['ordinaryNuMonicDivisions']+=1;return q0,A
def bred(P,mono,good):
 qq,rem=bdivide_nu(P,mono);red=[];gg=[]
 for co in rem:
  gq,gr=pd(co,good);gg.append(gq);red.append(gr)
 red=bt(red);gg=bt(gg)
 assert ba(ba(red,bm(qq,mono)),bk(gg,good))==bt(P)
 STAT['finiteBivariateOrdinaryReturns']+=1
 return red,qq,gg
def vec(P,dim):
 assert len(P)<=2 and all(len(v)<=dim for v in P)
 return [P[b][j] if b<len(P) and j<len(P[b]) else CF()
         for b in range(2) for j in range(dim)]
def vadd(x,y):return [p0+q0 for p0,q0 in zip(x,y)]
def vscale(x,c0):return [v*c0 for v in x]
def vsub(x,y):return vadd(x,vscale(y,-1))
def rref_columns(columns):
 # Fixed left-to-right column order, first nonzero coordinate pivot.
 size=len(columns[0]);count=len(columns);basis={}
 for index,col in enumerate(columns):
  tick();v=col[:];rep=[CF() for _ in range(count)];rep[index]=CF(1)
  for pivot in sorted(basis):
   bvec,btag=basis[pivot]
   if v[pivot]:
    c0=v[pivot];v=vsub(v,vscale(bvec,c0));rep=vsub(rep,vscale(btag,c0))
  if not any(v):continue
  pivot=next(j for j,x0 in enumerate(v) if x0)
  inv=CF(1)/v[pivot];v=vscale(v,inv);rep=vscale(rep,inv)
  check=[CF() for _ in range(size)]
  for c0,cvec in zip(rep,columns):
   if c0:check=vadd(check,vscale(cvec,c0))
  assert check==v;basis[pivot]=(v,rep);STAT['fullModulePivotReturns']+=1
  if len(basis)==size:break
 return basis
def solve_columns(target,basis,columns):
 v=target[:];out=[CF() for _ in columns]
 for pivot in sorted(basis):
  bvec,btag=basis[pivot]
  if v[pivot]:
   c0=v[pivot];v=vsub(v,vscale(bvec,c0));out=vadd(out,vscale(btag,c0))
 if any(v):return None
 check=[CF() for _ in target]
 for c0,col in zip(out,columns):
  if c0:check=vadd(check,vscale(col,c0))
 assert check==target;return out

def gcd_original_tags(gTags):
 gamma=[pol_to_R(v) for v in gTags]
 out=[sumR(gamma[i]*R(BRIDGE_ALL[i][j])*R(RAWDEN[j])/R(Dall)
           for i in range(len(SEEDS))) for j in range(9)]
 return out

def whole_original_target(g,gTags,support,scope):
 """Return actual rational original tags, or keep the entire unresolved block."""
 if not g:
  return None,None,{'reason':'all_new_NP_minors_zero_no_finite_k_claim'}
 if len(g)==1:
  assert g==[CF(1)]
  return R(1),gcd_original_tags(gTags),{'kind':'same_k_one','oldSupportPower':0,'nuPower':0}
 original=g[:];good=g[:];layers=[]
 while len(good)>1:
  badstep=pgcd(good,support)
  if len(badstep)<=1:break
  # Each step is an actual whole-polynomial divisor, with multiplicity.
  pexact(support,badstep);good=pmonic(pexact(good,badstep))
  layers.append({'divisor':pprofile(badstep),'remaining':pprofile(good)})
  STAT['completePaidPrimaryDivisions']+=1
 bad=pexact(original,good)
 old_power=(len(original)-1) if len(bad)>1 else 0
 support_power=ppow(support,old_power);paid_quotient=pexact(support_power,bad)
 assert pm(bad,good)==original
 say('new_Gnu_complete_same_k_primary_decomposition',scope=scope,
  originalGcd=pprofile(original),wholeGoodK=pprofile(good),wholePaidK=pprofile(bad),
  completeOldUnitLayers=layers,oldSupportPower=old_power,
  actualSupportPowerDividedPaidPart=pprofile(paid_quotient),
  allGoodKMultiplicityRetained=True,statistics=STAT)
 if len(good)==1:
  assert good==[CF(1)]
  gamma=[pm(paid_quotient,v) for v in gTags]
  return R(SUPPORT)**old_power,gcd_original_tags(gamma),{
   'kind':'complete_old_support_power','oldSupportPower':old_power,'nuPower':0}

 # Whole finite algebra CF[k]/good [nu]/qnu. Never treat CF[k]/good as a field.
 dim=len(good)-1
 dpol=xp(DQ);qraw=[xp(p0) for p0 in QPOL]
 gd,invd,_=pxgcd(dpol,good);assert gd==[CF(1)]
 invd=pd(invd,good)[1]
 assert pd(pm(invd,dpol),good)[1]==[CF(1)]
 beta_red=pd(pm(invd,qraw[0]),good)[1]
 mono=[beta_red,[CF(4)*CF(5).inv()],[CF(1)]]
 # qmono = inv(DQ) * ordinary_qpoly + qgood * good, as a POLYNOMIAL identity.
 qgood=[]
 diff=bn(mono,bk(qraw,invd))
 for pol in diff:qgood.append(pexact(pol,good))
 qgood=bt(qgood)
 assert ba(bk(qraw,invd),bk(qgood,good))==mono
 rows=[[xp(p0) for p0 in row] for row in LINE_POLYS]
 columns=[];qcols=[];gcols=[];column_ids=[]
 # All NP rows first; all six and all 2*dim basis multiples are still returned.
 for index in [4,5,2,3,0,1]:
  for nupower in [0,1]:
   for kpower in range(dim):
    mb=bmono(kpower,nupower);poly=bm(rows[index],mb)
    red,qr,gr=bred(poly,mono,good)
    columns.append(vec(red,dim));qcols.append(qr);gcols.append(gr)
    column_ids.append((index,kpower,nupower))
 assert len(columns)==12*dim
 basis=rref_columns(columns)
 say('new_Gnu_whole_same_k_nu_full_module_returned',scope=scope,
  goodK=pprofile(good),goodKDegree=dim,coefficientField=('Fp1009(e)' if CF is FE else 'whole_Kphi'),
  qnu=[pprofile(v) for v in mono],qnuOriginalScale=pprofile(dpol),
  numberOfRows=2*dim,numberOfColumns=len(columns),rank=len(basis),
  allSixLineRowsAndAllBasisMultiplesReturned=True,
  polynomialQnuAndGoodKQuotientsReturned=True,
  noGoodKRootSelected=True,noQnuConstantInverse=True,statistics=STAT)
 for power in [0,2*dim]:
  target_b=bmono(0,power);red,qt,gt=bred(target_b,mono,good)
  ans=solve_columns(vec(red,dim),basis,columns)
  if ans is None:
   say('new_Gnu_fixed_nu_target_not_in_complete_column_span',scope=scope,
    nuPower=power,entireGoodKAndBothNuRootsRetained=True,statistics=STAT)
   continue
  multipliers=[[] for _ in LIN];qtag_b=qt;gtag_b=gt
  for c0,(index,kpower,nupower),qr,gr in zip(ans,column_ids,qcols,gcols):
   if not c0:continue
   multipliers[index]=ba(multipliers[index],bs(bmono(kpower,nupower),c0))
   qtag_b=bn(qtag_b,bs(qr,c0));gtag_b=bn(gtag_b,bs(gr,c0))
  check=[]
  for mt,row in zip(multipliers,rows):check=ba(check,bm(mt,row))
  check=ba(check,ba(bm(qtag_b,mono),bk(gtag_b,good)))
  assert check==target_b
  # Return from qmono to the ordinary old-denominator qnu polynomial.
  rawqtag=bk(qtag_b,invd)
  rawgoodtag=ba(gtag_b,bm(qtag_b,qgood))
  check=[]
  for mt,row in zip(multipliers,rows):check=ba(check,bm(mt,row))
  check=ba(check,ba(bm(rawqtag,qraw),bk(rawgoodtag,good)))
  assert check==target_b
  # S^r good = (S^r/bad) original_g, with all original_g tags kept.
  actual=[R() for _ in RAW]
  for mt,dl,lt in zip(multipliers,LINE_SCALES,LT):
   coefficient=b_to_R(bk(mt,support_power))*R(dl)
   actual=ta(actual,ts(lt,coefficient))
  actual=ta(actual,ts(qtag,b_to_R(bk(rawqtag,support_power))*R(DQ)))
  actual=ta(actual,ts(gcd_original_tags(gTags),
                     b_to_R(bk(rawgoodtag,paid_quotient))))
  target_value=R(SUPPORT)**old_power*nu**power
  STAT['completeFiniteModuleOriginalTargets']+=1
  say('new_Gnu_full_same_k_nu_target_polynomial_return',scope=scope,
   nuPower=power,oldSupportPower=old_power,fullGoodK=pprofile(good),
   sixOrdinaryLineMultipliers=[bprofile(mt) for mt in multipliers],
   ordinaryQnuMultiplier=bprofile(rawqtag),ordinaryGoodKMultiplier=bprofile(rawgoodtag),
   allPolynomialIdentitiesReturned=True,ordinaryNineFinalReturnStillRequired=True,
   statistics=STAT)
  return target_value,actual,{'kind':'complete_two_root_module','oldSupportPower':old_power,
                             'nuPower':power,'goodKDegree':dim}
 return None,None,{'reason':'both_fixed_targets_unreturned_in_complete_good_k_nu_algebra',
                  'goodKDegree':dim,'rank':len(basis),'oldSupportPower':old_power}

# Only the NEW necessary NP minors form the generic same-k weight support.
GENPOLYS=[xp(p0) for p0 in SEEDS];GENSUPPORT=xp(SUPPORT)
say('new_Gnu_generic_new_NP_same_k_inputs',
 fixedOrder=SEED_NAMES,inputs=[pprofile(v) for v in GENPOLYS],
 completeSixLineModuleAvailableIfGoodKRemains=True,
 coefficientField='Fp1009(e)',statistics=STAT)
g,gTags=joint_new_np(GENPOLYS,'generic_Fp1009_e')
target,actual,info=whole_original_target(g,gTags,GENSUPPORT,'generic_Fp1009_e')
if target is None:
 say('new_Gnu_generic_target_unreturned_entire_named_graph_retained',
  information=info,necessaryFullGcd=pprofile(g),
  noNewPureECover=True,noCoverFactorization=True,
  namedFp1009GnuZeroExcluded=False,
  noAlternateOrderTargetOrBudget=True,statistics=STAT)
 raise SystemExit(0)
# Only the FINAL actual NINE original multipliers determine the cover.
qc(target,combo(actual));STAT['genericNineOriginalRationalReturns']+=1
ordinary=[actual[j]*R(target.d)/R(RAWDEN[j]) for j in range(9)]
terminalDen=ONE
for v in ordinary:terminalDen=lcmp(terminalDen,v.d)
assert no_sigma_t(terminalDen)
tags=[exact(terminalDen,v.d)*v.n for v in ordinary]
left=terminalDen*target.n
assert left==sum((tags[j]*RAWNUM[j] for j in range(9)),ZERO)
common=left
for p0 in tags:common=common.gcd(p0)
assert common and no_sigma_t(common)
left=exact(left,common);tags=[exact(v,common) for v in tags]
assert left==sum((tags[j]*RAWNUM[j] for j in range(9)),ZERO)
qc(R(left),sumR(R(tags[j]*RAWDEN[j])*RAW[j] for j in range(9)))
STAT['genericFinalNineOrdinaryReturns']+=1
cover=left;removed=ONE;removedHistory=[]
for name,atom in ORIGINAL_UNITS:
 count=0
 while True:
  tick();h=cover.gcd(atom)
  if int(h.total_degree())==0:break
  cover=exact(cover,h);removed*=h;count+=1
 if count:removedHistory.append({'originalUnit':name,'layers':count})
assert cover and pure_e(cover) and cover*removed==left
coverCoeffs=ecoeffs(cover)
say('new_Gnu_final_nine_original_pure_e_cover',
 targetInformation=info,necessaryGenericGcd=pprofile(g),
 finalActualTerminalDenominator=prof(terminalDen),
 commonAcrossTargetAndNineOriginals=prof(common),
 finalOrdinaryOriginalUnitTimesCover=prof(left),
 allNineOrdinaryNumeratorMultipliers=[prof(v) for v in tags],
 allNineRationalOriginalMultipliers=[prof(tags[j]*RAWDEN[j]) for j in range(9)],
 onlyAlreadyPaidUnitProductRemoved=prof(removed),removedUnitLayers=removedHistory,
 newPureECover=up(coverCoeffs),fullNineOriginalReturn=True,
 allPureEDenominatorZerosKept=True,noTOrSigmaOrNewHeadInverse=True,
 noOldMuZeroOrJNOrHatBNOrPhiTarget=True,statistics=STAT)
if len(coverCoeffs)==1:
 say('new_Gnu_zero_entire_named_Fp_graph_excluded',
  genericCoverConstant=True,namedFp1009Wb0FzeroGnuZeroExcluded=True,
  wholeFzeroExcluded=False,wholeGeneralWExcluded=False,noQQEmptyClaim=True,
  noOrdinaryISPClaim=True,statistics=STAT)
 raise SystemExit(0)

# Only this newly returned necessary pure-e cover is factored, once.
unit,fac=nmod_poly(coverCoeffs,PRIME).factor()
factors=[];back=[int(unit)%PRIME]
for phi,mult in fac:
 co=trim0(phi.coeffs());mult=int(mult)
 assert len(co)>=2 and co[-1]==1 and mult>=1
 factors.append((co,mult));back=mul0(back,pow0(co,mult))
assert back==coverCoeffs
factors.sort(key=lambda it:(len(it[0]),tuple(it[0])))
STAT['newPureECoverFactorProductReturns']+=1
say('new_Gnu_new_cover_complete_factorization',
 cover=up(coverCoeffs),unit=int(unit)%PRIME,
 factors=[{'factor':up(phi),'multiplicity':mult} for phi,mult in factors],
 completeFactorProductReturned=True,allMultiplicitiesKept=True,
 noOldCoverOrFactorReconstructed=True,statistics=STAT)

absent=[];closed=[];retained=[]
for index,(phi,mult) in enumerate(factors):
 tick();K.mod=phi;CF=K;phiP=eembed(phi)
 scope='whole_e_field_'+str(index);forbidden=[]
 for name,atom in SUPPORT_FACTORS:
  if not xp(atom):
   qt=exact(atom,phiP);assert atom==qt*phiP
   forbidden.append({'oldUnit':name,'ordinaryUnitTarget':prof(atom),
                     'ordinaryPhiMultiplier':prof(qt)})
   STAT['wholeFieldForbiddenOriginalReturns']+=1
 if forbidden:
  absent.append(index)
  say('new_Gnu_whole_e_field_old_unit_forbidden',
   fieldIndex=index,factor=up(phi),multiplicity=mult,
   ordinaryUnitPhiReturns=forbidden,entireFieldAndAllKValuesCovered=True,
   noEmbeddingChosen=True,primaryThicknessPreserved=True,statistics=STAT)
  continue
 fields=[xp(p0) for p0 in SEEDS];support=xp(SUPPORT)
 assert support
 say('new_Gnu_whole_e_field_complete_new_inputs',
  fieldIndex=index,factor=up(phi),multiplicity=mult,fieldDegree=len(phi)-1,
  inputs=[pprofile(v) for v in fields],fixedOrder=SEED_NAMES,
  actualKDegreesTrimmed=True,allKAndNuRootsAndThicknessKept=True,
  statistics=STAT)
 gf,gfTags=joint_new_np(fields,scope)
 targetF,actualF,infoF=whole_original_target(gf,gfTags,support,scope)
 if targetF is None:
  retained.append(index)
  say('new_Gnu_whole_e_field_target_unreturned',
   fieldIndex=index,factor=up(phi),multiplicity=mult,information=infoF,
   necessaryFullGcd=pprofile(gf),entireUnreturnedKAndNuFiberKept=True,
   noNumericalRootOrDegreeGapDiscarded=True,statistics=STAT)
  continue
 # Field representatives are lifted; only an ordinary plus-phi identity closes.
 ordinary=[actualF[j]*R(targetF.d)/R(RAWDEN[j]) for j in range(9)]
 den=ONE
 for v in ordinary:paid_den(v.d);den=lcmp(den,v.d)
 paid_den(den)
 rows=[exact(den,v.d)*v.n for v in ordinary]
 left=den*targetF.n
 difference=left-sum((rows[j]*RAWNUM[j] for j in range(9)),ZERO)
 phiTag=exact(difference,phiP)
 assert left==sum((rows[j]*RAWNUM[j] for j in range(9)),ZERO)+phiP*phiTag
 qc(R(left),sumR(R(rows[j]*RAWDEN[j])*RAW[j] for j in range(9))+R(phiP*phiTag))
 # This left side is a genuine unit using ONLY old weights and the old mu unit.
 paid_den(left)
 STAT['wholeFieldNineOrdinaryReturns']+=1;STAT['wholeFieldPhiReturns']+=1
 closed.append(index)
 say('new_Gnu_whole_e_field_complete_nine_original_plus_phi',
  fieldIndex=index,factor=up(phi),multiplicity=mult,
  targetInformation=infoF,actualFinalOldUnitDenominator=prof(den),
  ordinaryOriginalUnitTarget=prof(left),
  allNineOrdinaryMultipliers=[prof(v) for v in rows],
  allNineRationalOriginalMultipliers=[prof(rows[j]*RAWDEN[j]) for j in range(9)],
  ordinaryPhiMultiplier=prof(phiTag),
  completeOrdinaryNineAndPhiReturn=True,
  allConstantFieldEmbeddingsAndKAndNuRootsCovered=True,
  originalCoverMultiplicityKeptForNilpotentUnitLift=True,
  noTOrSigmaOrUnknownSlopeInverse=True,statistics=STAT)
say('new_Gnu_all_whole_fields_outcome',
 newPureECover=up(coverCoeffs),wholeFieldCount=len(factors),
 absentWholeFields=absent,closedWholeFields=closed,retainedWholeFields=retained,
 allCoverMultiplicitiesPreserved=True,
 namedFp1009Wb0FzeroGnuZeroExcluded=not retained,
 wholeFzeroExcluded=False,wholeGeneralWExcluded=False,noQQEmptyClaim=True,
 noOrdinaryISPClaim=True,noOldMuZeroJNOrHatBNTargetReplayed=True,
 statistics=STAT)
