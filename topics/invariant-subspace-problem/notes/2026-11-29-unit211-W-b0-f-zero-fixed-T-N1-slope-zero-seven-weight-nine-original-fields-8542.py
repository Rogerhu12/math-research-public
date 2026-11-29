#!/usr/bin/env python3
"""FIRST NEW true W/b0/f0 fixed-T N1-slope-zero input, Fp1009.
One absolute 120 seconds / 1 GiB, zero dependencies, outer 135 seconds.
B=mP*lambda+C_N=0 has OLD unit head mP. D_N is a unit ONLY
on this branch by D-D_N=B*Q_D/(mP). H fixes the same sigma.
Seven new same-point pure-weight values, in the fixed order
hatAN(lambda_N), q2_N, E2_N, true_E1_N, EB_even_N, EB_odd_N, NV_N,
are returned to nine TRUE originals before any same-k elimination.
Only this family is used over Fp1009(e)[k]; all new e factors retain
the entire k fiber. Final actual multipliers alone give the new cover.
Conditional old-unit images are accompanied by ordinary raw witnesses.
No JN/C29/old projection, mu0 input, frozen tail, norm inverse or replay.
UNEXECUTED. No retries, reordering, alternate input or budget extension.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={key:0 for key in [
'ordinaryExactDivisions','rationalIdentities','rhoIdentities',
'oldDenominatorChecks','oldPaidLayers','trueTraceReturns',
'ordinaryDifferenceReturns','conditionalUnitImageReturns',
'newNineOriginalSeedReturns','FpPolynomialDivisions','FpBezoutReturns',
'baseFractionInverses','wholeFieldInverses','kPolynomialDivisions',
'sameKOriginalReturns','completePaidPrimaryDivisions','positiveSupportReturns',
'genericNineMultiplierReturns','genericPureEDenominatorReturns',
'genericCommonReturns','newCoverFactorProducts',
'wholeFieldNineOriginalReturns','wholeFieldPhiReturns',
'wholeFieldForbiddenReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('e','k','lam','sig'),PRIME,'lex')
ep,kp,lp,sp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
 return {'degrees_e_k_lambda_sigma':list(map(int,p.degrees())) if p else [-1]*4,
  'totalDegree':int(p.total_degree()) if p else -1,
  'terms':len(data),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def rp(a):
 a=R(a);return {'numerator':prof(a.n),'denominator':prof(a.d)}
def lcmp(a,b):return exact(a,a.gcd(b))*b

e,k,lam,sigma=map(R,(ep,kp,lp,sp))
u=e+1;s=2*u-1;Q=e*k;Vbar=u*k+2
Nw=(k+2)**2-2*e*k
ell=u*Nw/(k*Vbar);m=u-ell;delta=1-Q
M=delta*ell**2-m*m;bc=M/(4*delta);aa=1-ell
V2=2*u-ell*Q;T0=V2-2*u*u;J=2*u*(1-u)+ell*Q
Ast=4*u*Q-J;kap=u*Q*ell/Ast
Phi=T0+4*u-4+Q;theta=u-ell*Q
P02=(2-3*u)*V2-Q*u+2*u**3
mu=2*lam-3;T=kap*mu;w=lam-1-T
AV=2*lam**2-2*lam+1;BV=4*lam**3-6*lam**2+3*lam-1
D=ell*AV-T*T;K3=ell**2*BV-3*ell*T*AV+2*T**3
H=K3-2*m*D*sigma
ss=((1-u)*T0-lam*P02)/Q;W1=T0/2
gP=P02*(T+ell)+T0*ss
tt=-gP/(bc*Phi);V=ss+bc*tt
xx=(theta*V-m*W1)/M;yy=(ell*W1-u*V)/M
class ER:
 def __init__(self,x=0,y=0):
  if isinstance(x,ER):self.x=R(x.x);self.y=R(x.y);return
  self.x=R(x);self.y=R(y)
 def __bool__(self):return bool(self.x) or bool(self.y)
 def __neg__(self):return ER(-self.x,-self.y)
 def __add__(self,v):
  v=ER(v);return ER(self.x+v.x,self.y+v.y)
 __radd__=__add__
 def __sub__(self,v):return self+-ER(v)
 def __rsub__(self,v):return ER(v)+-self
 def __mul__(self,v):
  v=ER(v);return ER(self.x*v.x+self.y*v.y*delta,self.x*v.y+self.y*v.x)
 __rmul__=__mul__
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=ER(1);v=self
  while n:
   if n&1:out=out*v
   n//=2
   if n:v=v*v
  return out
 def __eq__(self,v):
  v=ER(v);return self.x==v.x and self.y==v.y
def ec(a,b):
 assert ER(a)==ER(b);STAT['rhoIdentities']+=1
one=ER(1);zero=ER();rho=ER(0,1)
bp=ER(ell/2,m/(2*delta));cp=ER(ell/2,-m/(2*delta))
pp=one+rho;qq=one-rho;X=ER(xx,yy);Y=ER(xx,-yy);tE=ER(tt)
A1=ER(-2*ss);rB=X-aa*pp-cp*tE;rC=Y-aa*qq-bp*tE
rows=[[zero,zero,pp,qq],[zero,A1,rB,rC],
      [pp,rB,zero,tE],[qq,rC,tE,zero]]
def vm(v,w):
 return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tau(v):return aa*v[0]+v[1]+bp*v[2]+cp*v[3]
def DK(v):return [tau(vm(row,v)) for row in rows]
dd=DK([one,zero,one,one]);F2=tau(dd);ec(F2,0)
def singleton_mean(j):
 assert j in (2,3)
 row=rows[j]
 return tau(vm(row,row))-2*tau(vm(dd,row))-2*dd[j]**2+2*F2*dd[j]
def true_E1_dual():
 # Both dual cross terms are essential, including at f=0.
 return 2*tau(vm(rows[0],rows[1]))-2*tau(vm(dd,rows[1]))-4*dd[0]*dd[1]+2*F2*dd[1]
def N4(v):
 return 2*tau(vm(dd,vm(v,v)))-F2*tau(vm(v,v))-4*tau(v)*tau(vm(dd,v))+2*F2*tau(v)**2+tau(vm(v,DK(v)))
ec(tau(vm(rows[0],rows[0]))-2*tau(vm(dd,rows[0]))-2*dd[0]**2+2*F2*dd[0],0)
ec(N4(rows[0]),ER(2*lam*P02))
hB=one+ER((T+m*sigma)/ell)-rho*ER(sigma)
hC=one+ER((T+m*sigma)/ell)+rho*ER(sigma)
vv=[one,ER(w),hB,hC]
ec(tau(vv),ER(lam))
E2rho=bp*(hB-one)**2+cp*(hC-one)**2-ER(AV)
E3rho=bp*(hB-one)**3+cp*(hC-one)**3-ER(BV)
NVrho=N4(vv);E1rho=true_E1_dual();Bmean=singleton_mean(2);Cmean=singleton_mean(3)
N1rho=N4([rows[0][j]+rows[1][j] for j in range(4)])-N4(rows[0])-N4(rows[1])-ER(4*lam*w*P02)
assert not E2rho.y and not E3rho.y and not NVrho.y and not E1rho.y and not N1rho.y
ec(Cmean,ER(Bmean.x,-Bmean.y))
E2=E2rho.x;E3c=E3rho.x;NV=NVrho.x
E1=E1rho.x;Be=Bmean.x;Bo=Bmean.y;N1=N1rho.x
qc(E2,(M*sigma*sigma-D)/ell)
qc(H,ell*(2*m*sigma+3*T)*E2-ell**2*E3c)
Cstar=Ast*m*m+J*delta*ell**2
ad=M*ell**2*Q*(3-4*lam)+M*Ast*T*T+2*M*u*Q*(3-2*lam)*ell*T+D*Cstar
q2=2*ad/ell
qc(q2,2*Cstar*AV+2*M*ell*Q*(3-4*lam)-8*u*Q*delta*ell*T*T)

# Complete fixed-T NV and N1, with the P-jet equation already solved
# by its OLD coefficient bc*Phi. The full +4lambda*LP bridge is kept
# in the defining identity before substituting the affine tt.
Av=T+u*sigma;Bv=2*T+2*m*sigma-ell*mu
Rv=(T*T+2*m*T*sigma-M*sigma*sigma)/ell**2
Gv=(-u*T-(u*u-ell**2*Q)*sigma)/ell
cv=2*bc*Av*Bv/ell**2
dv=2*(-Rv*ss+w*Gv+(Bv/ell)*(u*w-W1*sigma+Av*ss/ell))
qc(NV,cv*tt+dv)
x0=(theta*ss-m*W1)/M;y0=(ell*W1-u*ss)/M
U20=(V2*ss*ss-2*u*W1*ss+ell*W1*W1)/M
S20=(u*Q*ss*ss-2*ell*Q*W1*ss+(2*ell-u)*W1*W1)/M
cE=ell*T0+8*u*ss-2*U20
hatAN=4*(S20-u*U20+aa*Q*ss-ss*W1+aa*e*T0-lam*w*P02)-2*e*cE
hatBN=4*bc*(W1-x0-delta*y0-2*e*e)
CN=(u*e+(1-ell)*ell*Q)*T0/2-2*e*e*M
qc(delta*hatBN,m*P02*lam+CN)
qc(N1-2*e*E1,hatAN+hatBN*tt)
qc(E1,-bc*ell*Q/(2*delta)*tt**2+4*bc*(y0+e)*tt+cE)


# Complete true P-jet is checked in the same point, with general lambda.
PjetOver3=(tau(vm(vm(rows[0],rows[0]),rows[1]))
 -tau(rows[1])*tau(vm(rows[0],rows[0]))
 -2*ER(u)*tau(vm(rows[0],rows[1]))+2*ER(u*u)*tau(rows[1]))
Perr=PjetOver3-ER(w*P02);ec(Perr,0)
Bflat=m*P02*lam+CN
qc(Bflat,delta*hatBN)
qc(Bflat,(M-delta*ell+m)*W1-2*e*e*M-Q*m*ss)
STAT['trueTraceReturns']+=8

RAW=[E1,Be,Bo,q2,E2,H,NV,N1,Bflat]
NAMES=['true_dual_E1','true_EB_even','true_EB_odd','raw_q2',
 'raw_centered_E2','raw_same_sigma_H','raw_complete_NV',
 'raw_complete_N1','delta_times_true_fixed_T_N1_slope']
RAWNUM=[a0.n for a0 in RAW];RAWDEN=[a0.d for a0 in RAW]
def unit_tag(i):
 out=[R() for _ in RAW];out[i]=R(1);return out
def ta(a,b):return [x+y for x,y in zip(a,b)]
def ts(a,c):return [x*c for x in a]
def combo(a):return sumR(x*y for x,y in zip(a,RAW))

OLD_ATOMS=[(name,R(value)) for name,value in [
 ('e',e),('u',u),('s',s),('k',k),('Vbar',Vbar),('Q',Q),
 ('delta',delta),('ell',ell),('M',M),('m',m),('k_plus_two',k+2),
 ('Q_minus_two',Q-2),('Phi',Phi),('k_plus_four',k+4),
 ('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),('P02',P02)]]
OLD_SUPPORT=[(name,a0.n) for name,a0 in OLD_ATOMS]
DEN_SUPPORT=OLD_SUPPORT[:];DEN_CACHE=set()
def paid_den(pol):
 assert pol and weight(pol)
 key=str(pol)
 if key in DEN_CACHE:return
 rem=pol;back=ONE
 for name,atom in DEN_SUPPORT:
  while True:
   tick();g=rem.gcd(atom)
   if int(g.total_degree())==0:break
   rem=exact(rem,g);back*=g;STAT['oldPaidLayers']+=1
 assert int(rem.total_degree())==0 and rem*back==pol
 DEN_CACHE.add(key);STAT['oldDenominatorChecks']+=1
for _,a0 in OLD_ATOMS:paid_den(a0.d)
for a0 in RAW+[hatAN,hatBN,CN]:paid_den(a0.d)

# The actual old-unit lambda head, and its ordinary same-point image.
lambdaN=-CN/(m*P02);h=lam-lambdaN
qc(h,Bflat/(m*P02));paid_den(lambdaN.d)
def divided_difference(F,axis,v):
 # Ordinary polynomial quotient, no inversion of the vanishing difference.
 F=R(F);v=R(v);X=R((ep,kp,lp,sp)[axis])
 assert degree(v,axis)<=0
 value=substitute(F,axis,v);q=R()
 for j in range(1,degree(F,axis)+1):
  q+=coefficient(F,axis,j)*sumR(X**(j-1-r)*v**r for r in range(j))
 qc(F-value,(X-v)*q);STAT['ordinaryDifferenceReturns']+=1
 return value,q
DN,QD=divided_difference(D,2,lambdaN)
KN,QK=divided_difference(K3,2,lambdaN)
qc(QD,(2*ell-4*kap**2)*(lam+lambdaN)-2*ell+12*kap**2)
qc(D-DN,Bflat*QD/(m*P02))
paid_den(DN.d);paid_den(KN.d)
if not DN:
 qc(D,Bflat*QD/(m*P02))
 say('hatBN_entire_branch_forbidden_by_original_D_unit',
  originalUnitTarget=rp(D),ordinaryBflatMultiplier=rp(QD/(m*P02)),
  noD_NInverseMade=True,fullOriginalReturn=True,
  namedFp1009Wb0FzeroHatBNzeroExcluded=True,
  noQQEmptyClaim=True,statistics=STAT)
 raise SystemExit(0)
# DN.n is unit only by this ordinary image of the previously paid D.
DN_UNIT_TAG=ts(unit_tag(8),-R(DN.d)*QD/(m*P02))
qc(R(DN.n),R(DN.d)*D+combo(DN_UNIT_TAG))
DEN_SUPPORT.append(('D_N_original_branch_unit',DN.n))
sigmaN=KN/(2*m*DN);paid_den(sigmaN.d)
QH=QK-2*m*sigma*QD
qc(H,h*QH-2*m*DN*(sigma-sigmaN))
SN=substitute(ss,2,lambdaN);tN=substitute(tt,2,lambdaN)
VN=substitute(V,2,lambdaN)
qc(SN,((M-delta*ell+m)*W1-2*e*e*M)/(Q*m))
STAT['ordinaryDifferenceReturns']+=2

def image_and_correction(F):
 F0,QL=divided_difference(F,2,lambdaN)
 val,QS=divided_difference(F0,3,sigmaN)
 correction=ta(ts(unit_tag(5),QS/(2*m*DN)),
  ts(unit_tag(8),-(QL+QH*QS/(2*m*DN))/(m*P02)))
 qc(val,F+combo(correction))
 assert weight(val.n) and weight(val.d)
 return val,correction
def image_original(F,originalTag):
 qc(F,combo(originalTag))
 val,correction=image_and_correction(F)
 tag=ta(originalTag,correction);qc(val,combo(tag))
 return val,tag

# Seven new pure-weight original values, exactly this predetermined order.
AN,QAN=divided_difference(hatAN,2,lambdaN)
anTag=ta(unit_tag(7),ta(ts(unit_tag(0),-2*e),
 ts(unit_tag(8),-tt/delta-QAN/(m*P02))))
qc(AN,combo(anTag));assert weight(AN.n) and weight(AN.d)
SEED_NAMES=['hatAN_at_lambdaN','same_point_q2','same_point_E2',
 'same_point_true_E1','same_point_EB_even','same_point_EB_odd','same_point_full_NV']
seedValues=[AN];seedTags=[anTag]
for index in (3,4,0,1,2,6):
 val,tag=image_original(RAW[index],unit_tag(index))
 seedValues.append(val);seedTags.append(tag)
qc(seedValues[2],(M*sigmaN*sigmaN-DN)/ell)
qc(4*m*m*ell*DN*DN*seedValues[2],M*KN*KN-4*m*m*DN**3)

# Conditional old geometric-unit images, ordinary witnesses kept.
# None is a new whole-weight unit or an inverted norm.
UNIT_WITNESSES=[]
for name,atom in OLD_SUPPORT:
 UNIT_WITNESSES.append((name,atom,R(atom),[R() for _ in RAW]))
UNIT_WITNESSES.append(('D_N_original_branch_unit',DN.n,R(DN.d)*D,DN_UNIT_TAG))
for name,oldValue in [
 ('lambda_original_image',lam),('t_original_image',tt),
 ('sigma_original_image',sigma),('K3_original_image',K3),
 ('A_first_NV_original_image',Av),('Bv_second_NV_original_image',Bv)]:
 val,correction=image_and_correction(oldValue)
 tr=ts(correction,R(val.d));target=R(val.d)*oldValue
 qc(R(val.n),target+combo(tr))
 for a0 in tr+[target]:paid_den(a0.d)
 STAT['conditionalUnitImageReturns']+=1
 if not val:
  qc(target,-combo(tr))
  say('hatBN_entire_branch_forbidden_by_zero_old_unit_image',
   oldUnit=name,originalUnitTarget=rp(target),
   nineRationalMultipliers=[rp(-a0) for a0 in tr],
   fullOrdinaryOriginalUnitReturn=True,
   namedFp1009Wb0FzeroHatBNzeroExcluded=True,
   noOtherInputExecuted=True,noQQEmptyClaim=True,statistics=STAT)
  raise SystemExit(0)
 UNIT_WITNESSES.append((name,val.n,target,tr))
for value,tag in zip(seedValues,seedTags):
 paid_den(value.d)
 for a0 in tag:paid_den(a0.d)

SEEDS=[];DI=[];BRIDGE=[];Dall=ONE
for i,(value,tag) in enumerate(zip(seedValues,seedTags)):
 ordinary=[tag[j]*R(value.d)/R(RAWDEN[j]) for j in range(9)]
 Di=ONE
 for a0 in ordinary:paid_den(a0.d);Di=lcmp(Di,a0.d)
 paid_den(Di)
 row=[exact(Di,a0.d)*a0.n for a0 in ordinary]
 assert Di*value.n==sum((row[j]*RAWNUM[j] for j in range(9)),ZERO)
 SEEDS.append(value.n);DI.append(Di);BRIDGE.append(row);Dall=lcmp(Dall,Di)
 STAT['newNineOriginalSeedReturns']+=1
 say('hatBN_new_pure_weight_seed_complete_nine_originals',
  seedIndex=i,seedName=SEED_NAMES[i],weightNumerator=prof(value.n),
  actualRationalDenominator=prof(value.d),actualOrdinaryDi=prof(Di),
  nineOrdinaryMultipliers=[prof(a0) for a0 in row],
  allNineOrdinaryReturned=True,
  lambdaDifferenceAndSigmaDifferenceKept=True,statistics=STAT)
paid_den(Dall)
BRIDGE_ALL=[[exact(Dall,DI[i])*a0 for a0 in BRIDGE[i]] for i in range(7)]
for i in range(7):
 assert Dall*SEEDS[i]==sum((BRIDGE_ALL[i][j]*RAWNUM[j] for j in range(9)),ZERO)
SUPPORT_FACTORS=[];SUPPORT_WITNESSES=[];seen=set()
for name,atom,target,tr in UNIT_WITNESSES:
 assert atom and weight(atom)
 if int(atom.total_degree())==0:continue
 scalar=invp(atom.coefficient(0));atom*=scalar
 target=R(scalar)*target;tr=ts(tr,R(scalar))
 qc(R(atom),target+combo(tr))
 key=str(atom)
 if key in seen:continue
 seen.add(key);SUPPORT_FACTORS.append((name,atom))
 SUPPORT_WITNESSES.append((name,atom,target,tr))
SUPPORT=ONE
for _,atom in SUPPORT_FACTORS:SUPPORT*=atom
say('hatBN_complete_new_original_same_point_input_ready',
 seedNames=SEED_NAMES,originalNames=NAMES,
 originalNumerators=[prof(a0) for a0 in RAWNUM],
 originalDenominators=[prof(a0) for a0 in RAWDEN],
 lambdaN=rp(lambdaN),DN=rp(DN),sigmaN=rp(sigmaN),SN=rp(SN),tN=rp(tN),
 Dall=prof(Dall),supportAtoms=[name for name,_ in SUPPORT_FACTORS],
 trueE1TwoCrosses=True,fullPjetTrace=True,fullNVBothF2Terms=True,
 fixedTCorrectSlope=True,allConditionalImagesOrdinaryReturned=True,
 noMuUnitUsed=True,noJNOrC29OrOldTargetLoaded=True,statistics=STAT)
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

def joint_seven(polys,scope):
 g=[];tags=[[] for _ in range(7)]
 for index,pol in enumerate(polys):
  tick();pol=pt(pol)
  if not g:
   if pol:
    inv=CF(1)/pol[-1];g=ps(pol,inv);tags=[[] for _ in range(7)]
    tags[index]=[inv]
  elif pol:
   ng,a0,b0=pxgcd(g,pol)
   tags=[pm(a0,v) for v in tags];tags[index]=pa(tags[index],b0);g=ng
  check=[]
  for tag,p0 in zip(tags,polys):check=pa(check,pm(tag,p0))
  assert check==g;STAT['sameKOriginalReturns']+=1
  say('hatBN_seven_original_same_k_step',scope=scope,seedIndex=index,
   seedName=SEED_NAMES[index],monicGcd=pprofile(g),
   allSevenSeedMultiplierProfiles=[pprofile(v) for v in tags],
   completeSameKOriginalReturn=True,statistics=STAT)
  if len(g)==1:break
 return g,tags

def paid_positive_target(g,tags,support,scope):
 # Fixed targets: 1 if the gcd is constant; otherwise the COMPLETE old
 # support to the original gcd degree, only if all primary factors divide it.
 g=pt(g)
 if not g:return None,None,None,'all_seven_zero'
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
  say('hatBN_nonpaid_same_k_component_retained',scope=scope,
   originalGcd=pprofile(g),completePaidRemovalLayers=layers,
   fullUnpaidRemainder=pprofile(good),allMultiplicityRetained=True,
   noKPolynomialInverted=True,statistics=STAT)
  return None,None,None,'nonpaid_k_component'
 exponent=len(g)-1;target=ppow(support,exponent);quo=pexact(target,g)
 out=[pm(quo,v) for v in tags]
 STAT['positiveSupportReturns']+=1
 say('hatBN_complete_paid_primary_positive_target',scope=scope,
  gcdBefore=pprofile(g),completePaidRemovalLayers=layers,
  targetPower=exponent,positiveTarget=pprofile(target),
  actualFullGcdDividesOldSupportPower=True,
  conditionalImagesUseOrdinaryOriginalWitnesses=True,statistics=STAT)
 return target,exponent,out,'paid_support_power'

# One new generic same-k input, never a continuation of the JN curve.
GENPOLYS=[xp(pol) for pol in SEEDS];GENSUPPORT=xp(SUPPORT)
say('hatBN_generic_seven_new_same_k_inputs',
 fixedSeedOrder=SEED_NAMES,inputProfiles=[pprofile(pol) for pol in GENPOLYS],
 coefficientField='Fp1009(e)',noJNOrC29OrOldTargetRecreated=True,statistics=STAT)
g,gTags=joint_seven(GENPOLYS,'generic_Fp1009_e')
target,power,targetTags,kind=paid_positive_target(g,gTags,GENSUPPORT,'generic_Fp1009_e')
if target is None:
 say('hatBN_generic_target_not_completed_entire_graph_retained',
  reason=kind,fullGcd=pprofile(g),noNewPureECover=True,
  noNewFieldFactorization=True,namedSlopeZeroGraphExcluded=False,
  noAlternativeInputOrderOrTarget=True,statistics=STAT)
 raise SystemExit(0)
check=[]
for tag,pol in zip(targetTags,GENPOLYS):check=pa(check,pm(tag,pol))
assert check==pt(target)
gamma=[generic_pol_to_R(tag) for tag in targetTags]
targetP=Dall*SUPPORT**power
actual=[]
for j in range(9):
 a0=sumR(gamma[i]*R(BRIDGE_ALL[i][j]) for i in range(7))
 assert pure_e(a0.d);actual.append(a0)
qc(R(targetP),sumR(actual[j]*R(RAWNUM[j]) for j in range(9)))
STAT['genericNineMultiplierReturns']+=1
terminalDen=ONE
for a0 in actual:terminalDen=lcmp(terminalDen,a0.d)
assert pure_e(terminalDen)
tags=[exact(terminalDen,a0.d)*a0.n for a0 in actual]
left=terminalDen*targetP
assert left==sum((tags[j]*RAWNUM[j] for j in range(9)),ZERO)
STAT['genericPureEDenominatorReturns']+=1
common=left
for pol in tags:common=common.gcd(pol)
assert common and weight(common)
left=exact(left,common);tags=[exact(pol,common) for pol in tags]
assert left==sum((tags[j]*RAWNUM[j] for j in range(9)),ZERO)
qc(R(left),sumR(R(tags[j]*RAWDEN[j])*RAW[j] for j in range(9)))
STAT['genericCommonReturns']+=1;STAT['genericNineMultiplierReturns']+=1
cover=left;removed=ONE;removedHistory=[]
for name,atom in SUPPORT_FACTORS:
 count=0
 while True:
  tick();bad=cover.gcd(atom)
  if int(bad.total_degree())==0:break
  cover=exact(cover,bad);removed*=bad;count+=1
 if count:removedHistory.append({'originalUnitOrImage':name,'layers':count})
assert cover*removed==left and cover and pure_e(cover)
coverCoeffs=ecoeffs(cover)
say('hatBN_generic_final_nine_original_pure_e_cover',
 targetKind=kind,oldSupportTargetPower=power,fullGenericGcd=pprofile(g),
 finalActualPureEDenominator=prof(terminalDen),
 commonAcrossTargetAndNineOriginals=prof(common),
 ordinaryTarget=prof(left),
 allNineOrdinaryNumeratorMultipliers=[prof(a0) for a0 in tags],
 actualRationalOriginalMultipliers=[prof(tags[j]*RAWDEN[j]) for j in range(9)],
 removedOnlyOriginalUnitsAndTheirBranchImages=prof(removed),
 removedUnitLayers=removedHistory,newPureECover=up(coverCoeffs),
 allNineOrdinaryReturns=True,DNUnitOnlyOnOriginalSlopeBranch=True,
 allLambdaAndSigmaDifferenceMultipliersKept=True,
 noMuOrUnknownNormInverse=True,noOldTargetRecreated=True,statistics=STAT)
if len(coverCoeffs)==1:
 say('hatBN_whole_named_residue_graph_excluded',
  genericCoverConstant=True,allWholeEFibersCovered=True,
  namedFp1009Wb0FzeroHatBNzeroExcluded=True,
  wholeGeneralFzeroOrWExcluded=False,noQQEmptyClaim=True,
  noOrdinaryISPClaim=True,statistics=STAT)
 raise SystemExit(0)

# Only the new terminal pure-e polynomial is factored, once.
unit,fac=nmod_poly(coverCoeffs,PRIME).factor()
factors=[];back=[int(unit)%PRIME]
for phi,mult in fac:
 co=trim0(phi.coeffs());mult=int(mult)
 assert len(co)>=2 and co[-1]==1 and mult>=1
 factors.append((co,mult));back=mul0(back,pow0(co,mult))
assert back==coverCoeffs
factors.sort(key=lambda item:(len(item[0]),tuple(item[0])))
STAT['newCoverFactorProducts']+=1
say('hatBN_terminal_cover_complete_Fp_factorization',
 cover=up(coverCoeffs),unit=int(unit)%PRIME,
 factors=[{'factor':up(co),'multiplicity':mult} for co,mult in factors],
 completeFactorProductReturned=True,noOldFactorLoaded=True,
 allOriginalPrimaryMultiplicitiesPreserved=True,statistics=STAT)

def forbidden_field_return(atom,oldTarget,witness,phiP):
 # atom = oldTarget + sum(witness_i*raw_i), with oldTarget a genuine
 # old unit times old/branch-unit denominators. No norm is inverted.
 phiQuot=exact(atom,phiP)
 qc(R(atom),oldTarget+combo(witness))
 ordinary=[-witness[j]/R(RAWDEN[j]) for j in range(9)]
 L=oldTarget.d
 for a0 in ordinary:paid_den(a0.d);L=lcmp(L,a0.d)
 paid_den(L)
 targetI=exact(L,oldTarget.d)*oldTarget.n
 tagsI=[exact(L,a0.d)*a0.n for a0 in ordinary]
 phiTag=L*phiQuot
 assert targetI==sum((tagsI[j]*RAWNUM[j] for j in range(9)),ZERO)+phiTag*phiP
 qc(R(targetI),sumR(R(tagsI[j]*RAWDEN[j])*RAW[j] for j in range(9))+R(phiTag*phiP))
 STAT['wholeFieldForbiddenReturns']+=1
 return {'ordinaryOriginalUnitTarget':prof(targetI),
  'allNineOrdinaryMultipliers':[prof(a0) for a0 in tagsI],
  'allNineActualRationalMultipliers':[prof(tagsI[j]*RAWDEN[j]) for j in range(9)],
  'ordinaryPhiMultiplier':prof(phiTag),
  'fullOriginalUnitAndPhiReturn':True}

absent=[];closed=[];retained=[]
for index,(phi,mult) in enumerate(factors):
 tick();K.mod=phi;CF=K;phiP=eembed(phi)
 scope='whole_e_field_'+str(index)
 forbidden=None
 # DN is listed before all images involving it, and its ordinary unit
 # witness uses only Bflat and the already paid original D.
 for name,atom,oldTarget,witness in SUPPORT_WITNESSES:
  if not xp(atom):
   returned=forbidden_field_return(atom,oldTarget,witness,phiP)
   forbidden=(name,returned);break
 if forbidden is not None:
  name,returned=forbidden;absent.append(index)
  say('hatBN_whole_e_field_original_unit_or_image_forbidden',
   fieldIndex=index,factor=up(phi),multiplicity=mult,
   forbiddenOldUnitOrItsOriginalImage=name,ordinaryReturn=returned,
   entireKFieldAndAllKValuesCovered=True,noRootChosen=True,
   noBareConditionalImageAssumedGloballyUnit=True,statistics=STAT)
  continue
 fields=[xp(pol) for pol in SEEDS];support=xp(SUPPORT)
 assert support and xp(Dall)
 say('hatBN_whole_e_field_seven_same_k_inputs',
  fieldIndex=index,factor=up(phi),multiplicity=mult,
  coefficientFieldDegree=len(phi)-1,seedNames=SEED_NAMES,
  actualInputProfiles=[pprofile(pol) for pol in fields],
  allSevenActualKLeadingZerosTrimmed=True,noKPolynomialInverted=True,
  allFieldEmbeddingsAndMultiplicitiesPreserved=True,statistics=STAT)
 gf,tf=joint_seven(fields,scope)
 targetF,rf,ansf,kindf=paid_positive_target(gf,tf,support,scope)
 if targetF is None:
  retained.append(index)
  say('hatBN_whole_e_field_original_target_not_returned',
   fieldIndex=index,factor=up(phi),multiplicity=mult,reason=kindf,
   fullNecessaryGcd=pprofile(gf),entireRemainingKFiberRetained=True,
   noAlternativeOrderInputOrBudget=True,statistics=STAT)
  continue
 check=[]
 for tag,pol in zip(ansf,fields):check=pa(check,pm(tag,pol))
 assert check==pt(targetF)
 lifts=[field_pol_lift(tag) for tag in ansf]
 ordinary=[]
 for j in range(9):
  pol=sum((lifts[i]*BRIDGE_ALL[i][j] for i in range(7)),ZERO)
  quotient,remainder=divmod(pol,phiP)
  assert quotient*phiP+remainder==pol
  ordinary.append(remainder)
 targetOrdinary=Dall*SUPPORT**rf
 difference=targetOrdinary-sum((ordinary[j]*RAWNUM[j] for j in range(9)),ZERO)
 phiTag=exact(difference,phiP)
 assert targetOrdinary==sum((ordinary[j]*RAWNUM[j] for j in range(9)),ZERO)+phiP*phiTag
 qc(R(targetOrdinary),sumR(R(ordinary[j]*RAWDEN[j])*RAW[j]
                         for j in range(9))+R(phiP*phiTag))
 STAT['wholeFieldNineOriginalReturns']+=1;STAT['wholeFieldPhiReturns']+=1
 closed.append(index)
 say('hatBN_whole_e_field_full_nine_original_plus_phi',
  fieldIndex=index,factor=up(phi),multiplicity=mult,
  targetKind=kindf,oldSupportPower=rf,
  ordinaryOriginalUnitTarget=prof(targetOrdinary),
  allNineOrdinaryNumeratorMultipliers=[prof(a0) for a0 in ordinary],
  allNineRationalOriginalMultipliers=[prof(ordinary[j]*RAWDEN[j]) for j in range(9)],
  ordinaryPhiMultiplier=prof(phiTag),fullOrdinaryNineAndPhiReturn=True,
  allKValuesCovered=True,allConditionalUnitImagesUseOriginalDifferences=True,
  allOriginalMultiplicitiesRetainedForUnitLift=True,
  noUnknownKHeadOrNormInverse=True,statistics=STAT)
say('hatBN_all_whole_fields_outcome',
 newCover=up(coverCoeffs),wholeFieldCount=len(factors),
 absentWholeFields=absent,closedWholeFields=closed,retainedWholeFields=retained,
 allCompletedPrimaryMultiplicitiesKept=True,
 namedFp1009Wb0FzeroHatBNzeroExcluded=not retained,
 wholeGeneralFzeroOrWExcluded=False,noQQEmptyClaim=True,noOrdinaryISPClaim=True,
 noMuUnitDependency=True,noJNOrC29OrOldProjectionInput=True,
 noOldFrozenTailReplayed=True,statistics=STAT)
