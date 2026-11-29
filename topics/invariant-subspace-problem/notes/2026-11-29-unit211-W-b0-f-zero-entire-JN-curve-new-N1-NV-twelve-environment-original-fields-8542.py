#!/usr/bin/env python3
"""FIRST whole J_N=0 input on the true Fp1009 W/b0/f0 graph.

One absolute 120 seconds / 1 GiB; zero source dependencies.
New parameter: F_N(e,k)/e^2 is monic cubic in k. The original mean
monic lambda quadratic and original E2 sigma quadratic give a triangular
environment of size at most 12. The seven fixed seeds are the NEW R_N
ordinary N1/E1/NV combination, full NV, H, q2 and the three true means.
The generic matrix uses every seed times every basis element; only
target 1 is tried. If unavailable, the entire named graph is retained.
Actual terminal pure-e denominators give a new cover. Every complete
factor field retains all k/lambda/sigma roots and their multiplicities.
Old weight primary components are removed only with explicit ordinary
support-power returns; remaining targets are 1 then S_old^12.
Unknown weight norms are NEVER inverted as old pure-e units.

No old 71bf/096/e207/C124/C130/first-NV or other frozen target is replayed.
No Bv/NV factorization shortcut. Both true dual crosses are explicit.
No generic rank, factor, field exclusion or emptiness is preclaimed.
This source has NOT been executed before its unique first dispatch.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={key:0 for key in [
'multivariateDivisionReturns','baseInverseReturns','rationalInputIdentities',
'rhoOriginalIdentities','oldDenominatorChecks','paidGcdLayers',
'FpPolynomialDivisionReturns','FpBezoutReturns','fieldInverseReturns',
'coefficientPolynomialDivisionReturns','coefficientBezoutReturns',
'monicOrdinaryDivisionReturns','rawSeedBridges','monicRawBridges',
'columnReturns','gaussianCoordinateReturns','targetCoordinateReturns',
'genericOriginalReturns','genericActualDenominatorReturns','commonReturns',
'paidPrimaryDivisionReturns','paidPrimaryPowerReturns',
'supportDAGReturns','factorProductReturns','fieldOriginalReturns',
'fieldPhiLiftReturns','fieldActualDenominatorReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('e','k','lam','sig'),PRIME,'lex')
epoly,kpoly,lpoly,spoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(int(v)%PRIME)
def qdiv(a,b):
 tick();q,rem=divmod(a,b);assert not rem and q*b==a
 STAT['multivariateDivisionReturns']+=1;return q
def invp(a):
 a=int(a)%PRIME;assert a
 out=pow(a,PRIME-2,PRIME);assert a*out%PRIME==1
 STAT['baseInverseReturns']+=1;return out
class R:
 def __init__(self,n=0,d=None):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=polynomial(n);d=ONE if d is None else polynomial(d);assert d
  if not n:self.n=ZERO;self.d=ONE;return
  tick();g=n.gcd(d);n=qdiv(n,g);d=qdiv(d,g)
  cc=invp(d.coefficient(0));self.n=n*cc;self.d=d*cc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return R(-self.n,self.d)
 def __add__(self,v):
  if not (isinstance(v,(R,int)) or hasattr(v,'to_dict')):return NotImplemented
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=qdiv(self.d,g);b=qdiv(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  if not (isinstance(v,(R,int)) or hasattr(v,'to_dict')):return NotImplemented
  v=R(v)
  if not self or not v:return R()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return R(qdiv(self.n,g)*qdiv(v.n,h),qdiv(self.d,h)*qdiv(v.d,g))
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
 assert R(a)==R(b);STAT['rationalInputIdentities']+=1
def qprofile(p):
 p=polynomial(p)
 data=[[list(map(int,ex)),int(c)%PRIME] for ex,c in sorted(p.to_dict().items())]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'zero':not bool(p),'degrees_e_k_lambda_sigma':list(map(int,p.degrees())) if p else [-1,-1,-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}



e,k,lam,sigma=map(R,(epoly,kpoly,lpoly,spoly))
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
JN=m*P02-M*Phi
FN=e**2*k**3+(4*e**2-5*e-1)*k**2+(8*e**2-16*e-2)*k-16*e
JNfactor=2*u*e**2*ell/(Vbar**2)
qc(JN,JNfactor*FN)
qc(FN,k*Vbar*(e*(k+2)-1)-e*Nw*(k+4))
qc(P02,2*u*e**2*(Nw+k+4)/Vbar)
qc(Phi,-2*e**2*(k+4)/Vbar)
assert FN.d==ONE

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
 assert ER(a)==ER(b);STAT['rhoOriginalIdentities']+=1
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
qc(delta*(hatBN-4*lam*bc*Phi),JN*lam+CN)
RN=cv*hatAN-hatBN*dv
qc(RN,cv*N1-2*e*cv*E1-hatBN*NV)
qc(E1,-bc*ell*Q/(2*delta)*tt**2+4*bc*(y0+e)*tt+cE)

# The previous monic-two theorem supplies only its original definition;
# no old columns, minors, projections, field targets or old scalars.
HH=[
 [-2*V2/M,theta/delta,R()],
 [-2*(theta**2+delta*u*u)/(M*M),R(-1),ell/2],
 [4*theta*u/(M*M),-R(1)/delta,-m/(2*delta)]]
def det_small(A):
 if not A:return R(1)
 if len(A)==1:return A[0][0]
 return sum(((-1)**j*A[0][j]*det_small([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A))),R())
targetHeads=[R(1),-2*bc,bc**2]
detH=-Q/(delta**2)
gamma=[]
for j in range(3):
 gamma.append(sum((targetHeads[i]*((-1)**(i+j))*det_small(
  [row[:i]+row[i+1:] for h,row in enumerate(HH) if h!=j])
  for i in range(3)),R())/detH)
# gamma_j = sum_i target_i (H^{-1})_{ij}.
for col in range(3):
 qc(sum((gamma[j]*HH[j][col] for j in range(3)),R()),targetHeads[col])
qLambda=(Q/P02)**2*(gamma[0]*E1+gamma[1]*Be+gamma[2]*Bo)
assert qLambda.d and all(int(ex[2])<=2 and int(ex[3])==0 for ex in qLambda.n.to_dict())
qlHead=ctx.from_dict({(int(ex[0]),int(ex[1]),0,0):int(c)%PRIME
 for ex,c in qLambda.n.to_dict().items() if int(ex[2])==2})
assert qlHead==qLambda.d

raw=[E1,Be,Bo,q2,E2,H,NV,N1,FN]
RAWNAMES=['true_dual_E1','true_EB_even','true_EB_odd','raw_q2',
 'raw_centered_E2','raw_same_sigma_H','raw_complete_NV',
 'raw_complete_N1','FN_branch_equivalent_to_JN']
trueRaw=raw[:8]+[JN]
def st(i):
 out=[R() for _ in raw];out[i]=R(1);return out
def rcombo(tag):return sum((a0*b0 for a0,b0 in zip(tag,raw)),R())
tagRN=st(7)
tagRN=[cv*v0 for v0 in tagRN];tagRN[0]-=2*e*cv;tagRN[6]-=hatBN
seeds=[RN,NV,H,q2,E1,Be,Bo]
SEEDNAMES=['new_RN_quartic','complete_NV','same_sigma_H','raw_q2',
 'true_dual_E1','true_EB_even','true_EB_odd']
seedTags=[tagRN,st(6),st(5),st(3),st(0),st(1),st(2)]
for f,tag in zip(seeds,seedTags):qc(f,rcombo(tag))
qlTag=[R() for _ in raw]
for j in range(3):qlTag[j]=(Q/P02)**2*gamma[j]
qc(qLambda,rcombo(qlTag))

weightAtoms=[(name,R(value)) for name,value in [
 ('e',e),('u',u),('s',s),('k',k),('Vbar',Vbar),('Q',Q),
 ('delta',delta),('ell',ell),('M',M),('m',m),('k_plus_two',k+2),
 ('Q_minus_two',Q-2),('Phi',Phi),('k_plus_four',k+4),
 ('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),('P02',P02)]]
foundations=[('e',epoly),('k',kpoly),('Vbar',Vbar.n)]
paidSeen=set()
def pay_den(poly,support):
 assert poly
 key=str(poly)
 if key in paidSeen:return
 old0=poly;back=ONE
 for _,factor in support:
  assert factor
  while True:
   tick();g=poly.gcd(factor)
   if int(g.total_degree())==0:break
   poly=qdiv(poly,g);back*=g;STAT['paidGcdLayers']+=1
 assert int(poly.total_degree())==0 and back*poly==old0
 paidSeen.add(key);STAT['oldDenominatorChecks']+=1
for _,a0 in weightAtoms:pay_den(a0.d,foundations)
paidNums=[(name,a0.n) for name,a0 in weightAtoms]+foundations
for a0 in [JNfactor,R(1)/JNfactor,qLambda]+seeds+raw+trueRaw:
 pay_den(a0.d,paidNums)
positiveAtoms=[('D_old',D),('sigma_old',sigma),('K_old',K3),
 ('lambda_old',lam),('t_old',tt),
 ('A_first_NV_true_f0',Av),('Bv_second_NV_true_f0',Bv)]
for _,a0 in positiveAtoms:pay_den(a0.d,paidNums)
def unique_factors(items):
 out=[];seen=set()
 for name,pol in items:
  assert pol
  if int(pol.total_degree())==0:continue
  if items is paidNums:assert all(int(ex[2])==int(ex[3])==0 for ex in pol.to_dict())
  monic=pol*invp(pol.coefficient(0));key=str(monic)
  if key not in seen:out.append((name,monic));seen.add(key)
 return out
weightFactors=unique_factors(paidNums)
supportFactors=unique_factors(paidNums+[(name,a0.n) for name,a0 in positiveAtoms])
origNums=[a0.n for a0 in raw];origDens=[a0.d for a0 in raw]
for a0,num,den in zip(raw,origNums,origDens):qc(R(num),R(den)*a0)
def lcm_poly(a,b):return qdiv(a,a.gcd(b))*b
def integer_row(value,tag):
 ordinary=[a0/R(den) for a0,den in zip(tag,origDens)]
 scale=value.d
 for a0 in ordinary:scale=lcm_poly(scale,a0.d)
 pay_den(scale,paidNums)
 poly=qdiv(scale,value.d)*value.n
 tr=[qdiv(scale,a0.d)*a0.n for a0 in ordinary]
 assert poly==sum((a0*b0 for a0,b0 in zip(tr,origNums)),ZERO)
 qc(R(poly),R(scale)*value)
 STAT['rawSeedBridges']+=1
 return poly,tr,scale
intSeeds=[];seedBridge=[];rowScales=[]
for value,tag in zip(seeds,seedTags):
 poly,tr,sc=integer_row(value,tag)
 intSeeds.append(poly);seedBridge.append(tr);rowScales.append(sc)
QLint,QLbridge,QLscale=integer_row(qLambda,qlTag)
QLhead=ctx.from_dict({(int(ex[0]),int(ex[1]),0,0):int(c)%PRIME
 for ex,c in QLint.to_dict().items() if int(ex[2])==2})
assert QLhead==QLscale
pay_den(QLhead,paidNums)
QSint=origNums[4]
QShead=ctx.from_dict({(int(ex[0]),int(ex[1]),0,0):int(c)%PRIME
 for ex,c in QSint.to_dict().items() if int(ex[3])==2})
assert QShead
pay_den(QShead,paidNums)
say('JN_whole_curve_new_raw_definitions_and_original_quartic',
 rawNames=RAWNAMES,rawNumerators=[qprofile(p) for p in origNums],
 seedNames=SEEDNAMES,seedProfiles=[qprofile(p) for p in intSeeds],
 monicKOrdinaryNumerator=qprofile(FN.n),
 qLambdaNumerator=qprofile(QLint),qLambdaOldHead=qprofile(QLhead),
 qSigmaNumerator=qprofile(QSint),qSigmaOldHead=qprofile(QShead),
 newRNCompleteN1E1NVTagReturned=True,trueDualE1TwoCrosses=True,
 completeNVBothF2Terms=True,fixedTPlusFourLambdaLPKept=True,
 allRawActualNumeratorDenominatorIdentitiesReturned=True,
 noOldScalarOrMatrixRecreated=True,statistics=STAT)

def tr0(a):
 a=[int(x)%PRIME for x in a]
 while a and not a[-1]:a.pop()
 return a
def add0(a,b):
 out=[0]*max(len(a),len(b))
 for i,v0 in enumerate(a):out[i]=(out[i]+v0)%PRIME
 for i,v0 in enumerate(b):out[i]=(out[i]+v0)%PRIME
 return tr0(out)
def sc0(a,c):return tr0([int(c)*v0 for v0 in a])
def sub0(a,b):return add0(a,sc0(b,-1))
def mul0(a,b):
 if not a or not b:return []
 tick();v=nmod_poly(a,PRIME)*nmod_poly(b,PRIME)
 return tr0(v.coeffs())
def div0(a,b):
 a=tr0(a);b=tr0(b);assert b;tick()
 A=nmod_poly(a,PRIME);B=nmod_poly(b,PRIME)
 q,r=divmod(A,B);assert q*B+r==A
 out=tr0(q.coeffs());rem=tr0(r.coeffs())
 assert add0(mul0(out,b),rem)==a
 STAT['FpPolynomialDivisionReturns']+=1;return out,rem
def xg0(a,b):
 tick();A=nmod_poly(a,PRIME);B=nmod_poly(b,PRIME)
 g,s0,t0=A.xgcd(B);assert s0*A+t0*B==g
 gg,ss0,tt0=tr0(g.coeffs()),tr0(s0.coeffs()),tr0(t0.coeffs())
 assert add0(mul0(ss0,a),mul0(tt0,b))==gg
 STAT['FpBezoutReturns']+=1;return gg,ss0,tt0
def p0pow(a,n):
 out=[1]
 while n:
  if n&1:out=mul0(out,a)
  n//=2
  if n:a=mul0(a,a)
 return out
def up(a):
 a=tr0(a);bb=json.dumps(a,separators=(',',':')).encode()
 return {'degree':len(a)-1,'terms':sum(bool(v0) for v0 in a),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
class K:
 mod=None
 def __init__(self,v=0):
  if isinstance(v,K):self.c=v.c[:];return
  vals=tr0(v if isinstance(v,(list,tuple)) else [v])
  if len(vals)>=len(self.mod):vals=div0(vals,self.mod)[1]
  self.c=vals
 def __bool__(self):return bool(self.c)
 def __neg__(self):return K(sc0(self.c,-1))
 def __add__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return K(add0(self.c,K(v).c))
 __radd__=__add__
 def __sub__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return self+-K(v)
 def __rsub__(self,v):return K(v)+-self
 def __mul__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return K(mul0(self.c,K(v).c))
 __rmul__=__mul__
 def inv(self):
  assert self
  if len(self.c)==1:out=K(invp(self.c[0]))
  else:
   gg,ss0,_=xg0(self.c,self.mod);assert len(gg)==1
   out=K(sc0(ss0,invp(gg[0])))
  assert self*out==1;STAT['fieldInverseReturns']+=1;return out
 def __truediv__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return self*K(v).inv()
 def __rtruediv__(self,v):return K(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=K(1);a0=self
  while n:
   if n&1:out=out*a0
   n//=2
   if n:a0=a0*a0
  return out
 def __eq__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return False
  return self.c==K(v).c



# CF is Fp(e), represented by R with pure-e numerator and denominator,
# then a COMPLETE Fp[e]/phi. No root or embedding is selected.
CF=R
def ecf():return R(epoly) if CF is R else K([0,1])
def base_values(poly):
 dd=poly.to_dict();assert all(int(ex[1])==int(ex[2])==int(ex[3])==0 for ex in dd)
 out=[0]*(max((int(ex[0]) for ex in dd),default=-1)+1)
 for ex,cc in dd.items():out[int(ex[0])]=int(cc)%PRIME
 return tr0(out)
def base_embed(a):
 return ctx.from_dict({(j,0,0,0):int(c)%PRIME for j,c in enumerate(a) if int(c)%PRIME})
def ct(a):
 if CF is R:
  a=R(a);base_values(a.n);base_values(a.d);return a
 return K(a)
def cp(a):
 a=ct(a);return {(0,0,0):a} if a else {}
def trim(a):return {tuple(map(int,x)):ct(c) for x,c in a.items() if c}
def xp(poly):
 groups={}
 for ex,c in poly.to_dict().items():
  j,k0,l0,s0=map(int,ex);g=groups.setdefault((k0,l0,s0),{})
  g[j]=int(c)%PRIME
 out={}
 for ex,g in groups.items():
  coeff=[0]*(max(g,default=-1)+1)
  for j,c in g.items():coeff[j]=c
  val=R(base_embed(coeff)) if CF is R else K(coeff)
  if val:out[ex]=val
 return out
def pa(a,b):
 out=a.copy()
 for ex,c in b.items():
  out[ex]=out.get(ex,ct(0))+c
  if not out[ex]:del out[ex]
 return out
def ps(a,c):
 c=ct(c)
 return {ex:v*c for ex,v in a.items() if v*c}
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return {}
 tick();out={}
 for x,c in a.items():
  for y,d0 in b.items():
   ex=tuple(x[j]+y[j] for j in range(3))
   out[ex]=out.get(ex,ct(0))+c*d0
 return trim(out)
def sh(a,ex):
 return {tuple(x[j]+ex[j] for j in range(3)):c for x,c in a.items()}
def ppower(a,n):
 assert isinstance(n,int) and n>=0
 out=cp(1)
 while n:
  if n&1:out=pm(out,a)
  n//=2
  if n:a=pm(a,a)
 return out
def pdegree(a,axis):return max((x[axis] for x in a),default=-1)
def pdiv_monic(a,b,axis):
 assert b
 degree=pdegree(b,axis);assert degree>0
 lead={x:c for x,c in b.items() if x[axis]==degree}
 expected=[0,0,0];expected[axis]=degree
 assert lead=={tuple(expected):ct(1)}
 before=a;out={};rem=a.copy()
 while True:
  candidates=[x for x in rem if x[axis]>=degree]
  if not candidates:break
  tick();ex=max(candidates,key=lambda x:(x[axis],x))
  qex=list(ex);qex[axis]-=degree;qex=tuple(qex)
  c=rem[ex];out=pa(out,{qex:c});rem=pn(rem,ps(sh(b,qex),c))
 assert pa(pm(out,b),rem)==before
 STAT['monicOrdinaryDivisionReturns']+=1
 return out,rem
def uf(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def ua(a,b):
 out=[ct(0) for _ in range(max(len(a),len(b)))]
 for i,c in enumerate(a):out[i]+=c
 for i,c in enumerate(b):out[i]+=c
 return uf(out)
def us(a,c):return uf([x*c for x in a])
def un(a,b):return ua(a,us(b,ct(-1)))
def um(a,b):
 if not a or not b:return []
 tick();out=[ct(0) for _ in range(len(a)+len(b)-1)]
 for i,c in enumerate(a):
  for j,d0 in enumerate(b):out[i+j]+=c*d0
 return uf(out)
def ud(a,b):
 a=uf(a);b=uf(b);assert b;before=a[:]
 out=[ct(0) for _ in range(max(0,len(a)-len(b)+1))]
 while a and len(a)>=len(b):
  j=len(a)-len(b);c=a[-1]/b[-1];out[j]+=c
  a=un(a,[ct(0) for _ in range(j)]+us(b,c))
 out=uf(out);assert ua(um(out,b),a)==before
 STAT['coefficientPolynomialDivisionReturns']+=1
 return out,a
def uxg(a,b):
 originalA,originalB=a[:],b[:]
 sa,sb=[ct(1)],[];ta,tb=[],[ct(1)]
 while b:
  q,r=ud(a,b);a,b=b,r
  sa,sb=sb,un(sa,um(q,sb));ta,tb=tb,un(ta,um(q,tb))
 if a:
  inv=ct(1)/a[-1];a=us(a,inv);sa=us(sa,inv);ta=us(ta,inv)
 assert ua(um(sa,originalA),um(ta,originalB))==a
 STAT['coefficientBezoutReturns']+=1;return a,sa,ta
def upower(a,n):
 out=[ct(1)]
 while n:
  if n&1:out=um(out,a)
  n//=2
  if n:a=um(a,a)
 return out
def ku(poly):
 pp=xp(poly) if hasattr(poly,'to_dict') else poly
 assert all(ex[1]==ex[2]==0 for ex in pp)
 out=[ct(0) for _ in range(max((ex[0] for ex in pp),default=-1)+1)]
 for ex,c in pp.items():out[ex[0]]=c
 return uf(out)
def kp(a):return {(j,0,0):c for j,c in enumerate(uf(a)) if c}
def cf_profile(c):
 if CF is R:return [base_values(c.n),base_values(c.d)]
 return c.c
def pprofile(a):
 data=[[list(ex),cf_profile(c)] for ex,c in sorted(a.items())]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'degrees_k_lambda_sigma':[pdegree(a,j) for j in range(3)],
  'coefficients':len(data),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def ulprofile(a):return pprofile(kp(a))
def integer_lift(a):
 dd={}
 for ex,c in a.items():
  if CF is R:
   assert c.d==ONE;vals=base_values(c.n)
  else:vals=c.c
  for j,v0 in enumerate(vals):
   if v0:dd[(j,)+ex]=int(v0)%PRIME
 return ctx.from_dict(dd)
def ordinary_reduce(a,env):
 first=a
 qs,r=pdiv_monic(a,env['qs'],2)
 ql,r=pdiv_monic(r,env['ql'],1)
 qk,r=pdiv_monic(r,env['qk'],0)
 assert pa(pa(pa(pm(qs,env['qs']),pm(ql,env['ql'])),pm(qk,env['qk'])),r)==first
 return [qs,ql,qk],r
def make_environment(qk):
 # qk is the full cubic generically, and the complete paid-primary-good
 # factor in each field. ALL its roots and nilpotents are retained.
 qu=ku(qk);dk=len(qu)-1;assert 1<=dk<=3 and qu[-1]==1
 inverses=[]
 for name,head in [('lambda',QLhead),('sigma',QShead)]:
  hu=ku(head);g,I,J=uxg(hu,qu)
  if g!=[ct(1)]:
   return None,{'head':name,'gcd':ulprofile(g)}
  assert ua(um(I,hu),um(J,qu))==[ct(1)]
  inverses.append(kp(I))
 il,is0=inverses
 qlk,ql=pdiv_monic(pm(il,xp(QLint)),qk,0)
 qsk,qs=pdiv_monic(pm(is0,xp(QSint)),qk,0)
 assert {ex:c for ex,c in ql.items() if ex[1]==2}=={(0,2,0):ct(1)}
 assert pdegree(ql,2)==0 and pdegree(ql,1)==2
 assert {ex:c for ex,c in qs.items() if ex[2]==2}=={(0,0,2):ct(1)}
 assert pdegree(qs,2)==2
 qlraw=[pm(il,xp(p)) for p in QLbridge]
 check=ps(pm(qlk,qk),-1)
 for tr,num in zip(qlraw,origNums):check=pa(check,pm(tr,xp(num)))
 assert check==ql
 check=pn(pm(is0,xp(origNums[4])),pm(qsk,qk));assert check==qs
 STAT['monicRawBridges']+=2
 basis=[(i,j,h) for h in range(2) for j in range(2) for i in range(dk)]
 env={'qk':qk,'ql':ql,'qs':qs,'qlraw':qlraw,
      'qsraw':is0,'qlk':qlk,'qsk':qsk,'basis':basis,'dim':len(basis)}
 return env,None
def vector(rem,env):
 assert all(ex in env['basis'] for ex in rem)
 return [rem.get(ex,ct(0)) for ex in env['basis']]
def matrix_vector(c,columns,dim):
 ans=[ct(0) for _ in range(dim)]
 for a0,col in zip(c,columns):
  if a0:
   for j in range(dim):ans[j]+=a0*col[j]
 return ans
def all_columns(env):
 columns=[];spec=[];seedpolys=[xp(p) for p in intSeeds]
 for ex in env['basis']:
  for i,poly in enumerate(seedpolys):
   original=sh(poly,ex);quot,rem=ordinary_reduce(original,env)
   col=vector(rem,env)
   columns.append(col);spec.append((i,ex))
   STAT['columnReturns']+=1
 assert len(columns)==len(seeds)*env['dim']
 return columns,spec
def gaussian(columns,dim):
 pivots=[];nc=len(columns)
 for idx,col in enumerate(columns):
  tick();vec=col[:];combo=[ct(0) for _ in range(nc)];combo[idx]=ct(1)
  for p0,bv,bc0 in pivots:
   c=vec[p0]
   if c:
    vec=[x-c*y for x,y in zip(vec,bv)]
    combo=[x-c*y for x,y in zip(combo,bc0)]
  if any(vec):
   p0=next(j for j,x in enumerate(vec) if x);lead=vec[p0]
   vec=[x/lead for x in vec];combo=[x/lead for x in combo]
   pivots.append((p0,vec,combo));pivots.sort(key=lambda item:item[0])
  assert matrix_vector(combo,columns,dim)==vec
  STAT['gaussianCoordinateReturns']+=dim
 return pivots
def solve(target,env,pivots,columns):
 _,rem=ordinary_reduce(target,env);vec=vector(rem,env)
 ans=[ct(0) for _ in columns]
 for p0,bv,bc0 in pivots:
  c=vec[p0]
  if c:
   vec=[x-c*y for x,y in zip(vec,bv)]
   ans=[x+c*y for x,y in zip(ans,bc0)]
 if any(vec):return None
 assert matrix_vector(ans,columns,env['dim'])==vector(rem,env)
 STAT['targetCoordinateReturns']+=env['dim'];return ans
def terminal_tags(target,comb,env,spec):
 # Returned last coordinate multiplies the current monic qk, not FN yet.
 rowtags=[{} for _ in seeds]
 for c,(i,ex) in zip(comb,spec):
  if c:rowtags[i]=pa(rowtags[i],{ex:c})
 remainder=target
 for a0,num in zip(rowtags,intSeeds):remainder=pn(remainder,pm(a0,xp(num)))
 quot,rem=ordinary_reduce(remainder,env);assert not rem
 qs,ql,qk=quot
 tags=[{} for _ in raw]
 for a0,tr in zip(rowtags,seedBridge):
  for j,p in enumerate(tr):tags[j]=pa(tags[j],pm(a0,xp(p)))
 for j,tr in enumerate(env['qlraw']):tags[j]=pa(tags[j],pm(ql,tr))
 tags[4]=pa(tags[4],pm(qs,env['qsraw']))
 qktag=pn(pn(qk,pm(qs,env['qsk'])),pm(ql,env['qlk']))
 check=pm(qktag,env['qk'])
 for tr,num in zip(tags,origNums):check=pa(check,pm(tr,xp(num)))
 assert check==target
 return tags,qktag
def support_residue(env):
 residue=cp(1)
 for name,atom in supportFactors:
  before=pm(residue,xp(atom));quot,residue=ordinary_reduce(before,env)
  assert pa(pa(pa(pm(quot[0],env['qs']),pm(quot[1],env['ql'])),
             pm(quot[2],env['qk'])),residue)==before
  STAT['supportDAGReturns']+=1
 return residue
def actual_denominator_return(target,tags,phiMultiplier=ZERO,phiPoly=ZERO):
 # Ordinary tags refer to the nine exact cleared raw numerators.
 # The FN tag is changed back to the original J_N by its OLD unit factor.
 trueMultipliers=[R(tag)*R(den) for tag,den in zip(tags,origDens)]
 trueMultipliers[8]=R(tags[8])/JNfactor
 L=ONE
 for a0 in trueMultipliers:
  pay_den(a0.d,paidNums);L=lcm_poly(L,a0.d)
 commonDen=ONE
 for a0 in trueRaw:commonDen*=a0.d
 left=L*commonDen*target
 returned=L*commonDen*phiMultiplier*phiPoly
 actualTags=[]
 for a0,rr in zip(trueMultipliers,trueRaw):
  tr=qdiv(L,a0.d)*a0.n*qdiv(commonDen,rr.d)
  actualTags.append(tr);returned+=tr*rr.n
 assert returned==left
 return {'target':qprofile(left),
         'actualOriginalNumeratorMultipliers':[qprofile(p) for p in actualTags],
         'allActualDenominatorsReturned':True}


def ordinary_check(target,tags):
 check={}
 for tr,num in zip(tags,origNums):check=pa(check,pm(tr,xp(num)))
 assert check==target
def generic_terminal(target,tags):
 assert CF is R
 ordinary_check(target,tags)
 scale=ONE
 for pol in tags+[target]:
  for coeff in pol.values():
   base_values(coeff.d);scale=lcm_poly(scale,coeff.d)
 scaleC=R(scale)
 targetI=integer_lift(ps(target,scaleC))
 tagsI=[integer_lift(ps(pol,scaleC)) for pol in tags]
 assert targetI==sum((a0*b0 for a0,b0 in zip(tagsI,origNums)),ZERO)
 assert not targetI or all(int(ex[1])==int(ex[2])==int(ex[3])==0 for ex in targetI.to_dict())
 common=targetI
 for pol in tagsI:common=common.gcd(pol)
 assert common
 targetI=qdiv(targetI,common);tagsI=[qdiv(pol,common) for pol in tagsI]
 assert targetI==sum((a0*b0 for a0,b0 in zip(tagsI,origNums)),ZERO)
 unit=invp(targetI.coefficient(0));targetI*=unit;tagsI=[p*unit for p in tagsI]
 STAT['commonReturns']+=1
 STAT['genericOriginalReturns']+=1
 actual=actual_denominator_return(targetI,tagsI)
 STAT['genericActualDenominatorReturns']+=1
 cover=targetI;paidMultiplier=ONE;layers=[]
 for name,atom in weightFactors:
  count=0
  while True:
   g=cover.gcd(atom)
   if int(g.total_degree())==0:break
   cover=qdiv(cover,g);paidMultiplier*=g;count+=1
  if count:layers.append({'atom':name,'gcdLayers':count})
 assert paidMultiplier*cover==targetI
 coverUnit=invp(cover.coefficient(0));cover*=coverUnit
 paidMultiplier*=invp(coverUnit)
 assert paidMultiplier*cover==targetI
 coverValues=base_values(cover)
 say('JN_new_generic_one_complete_nine_original_terminal_and_e_cover',
  originalTarget=qprofile(targetI),actualCommon=qprofile(common),
  actualPureEDenominator=qprofile(scale),
  allNineOriginalNumeratorMultipliers=[qprofile(p) for p in tagsI],
  paidMultiplier=qprofile(paidMultiplier),paidGcdLayers=layers,
  newPureECover=up(coverValues),actualDenominatorReturn=actual,
  noUnknownNormPaidAsUnit=True,noNewZeroFiberDiscarded=True,statistics=STAT)
 return coverValues

qkFull=ps(xp(FN.n),R(1)/(e**2))
assert qkFull[(3,0,0)]==1
env,failure=make_environment(qkFull)
if env is None:
 say('JN_generic_required_old_head_not_invertible_complete_curve_retained',
  obstruction=failure,entireJNZeroGraphRetained=True,
  noAlternativeGenericTarget=True,noFactorOrFieldExecuted=True,statistics=STAT)
 raise SystemExit(0)
say('JN_generic_true_triangular_twelve_environment',
 dimension=env['dim'],qk=pprofile(env['qk']),
 qLambda=pprofile(env['ql']),qSigma=pprofile(env['qs']),
 fullOrdinaryRawMonicBridgesReturned=True,
 noAssumptionOfKFieldOrSquareFreeK=True,statistics=STAT)
columns,spec=all_columns(env)
pivots=gaussian(columns,env['dim'])
answer=solve(cp(1),env,pivots,columns)
say('JN_new_generic_all_seven_seed_basis_columns',
 dimension=env['dim'],columnCount=len(columns),rank=len(pivots),
 fixedTargetOneReached=answer is not None,
 allColumnsOrdinaryReturned=True,noPositiveAlternativeGenericTarget=True,
 seedNames=SEEDNAMES,statistics=STAT)
if answer is None:
 say('JN_generic_target_one_unreached_entire_curve_retained',
  entireJNZeroGraphRetained=True,noCoverClaim=True,
  noAlternativeOrAdditionalTarget=True,statistics=STAT)
 raise SystemExit(0)
tags,qktag=terminal_tags(cp(1),answer,env,spec)
tags[8]=pa(tags[8],ps(qktag,R(1)/(e**2)))
ordinary_check(cp(1),tags)
cover=generic_terminal(cp(1),tags)
if len(cover)==1:
 say('JN_whole_curve_closed_by_new_original_constant',
  namedFp1009JNZeroFZeroExcluded=True,noFieldsNeeded=True,
  noQQEmptyClaim=True,noWholeFZeroOrWEmptyClaim=True,statistics=STAT)
 raise SystemExit(0)

newPoly=nmod_poly(cover,PRIME)
unit,factorpairs=newPoly.factor()
factors=[(tr0(pol.coeffs()),int(mult)) for pol,mult in factorpairs]
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
back=[int(unit)%PRIME]
for coeff,mult in factors:back=mul0(back,p0pow(coeff,mult))
assert back==cover
STAT['factorProductReturns']+=1
say('JN_new_pure_e_complete_Fp_factorization',
 cover=up(cover),
 factors=[{'index':i,'multiplicity':mult,'profile':up(coeff)}
          for i,(coeff,mult) in enumerate(factors)],
 completeFactorProductReturned=True,
 allOriginalMultiplicityKeptForFinalUnitLift=True,statistics=STAT)

closed=[];absent=[];retained=[]
CF=K
for fi,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=phi
 phiPoly=base_embed(phi)
 forbidden=None
 for name,atom in weightFactors:
  if not xp(atom):
   quotient=qdiv(atom,phiPoly)
   assert atom==quotient*phiPoly
   forbidden=(name,atom,quotient);break
 if forbidden is not None:
  name,atom,quotient=forbidden
  absent.append(fi)
  say('JN_complete_e_field_forbidden_by_original_weight_unit',
   fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
   forbiddenOldUnit=name,oldUnitNumerator=qprofile(atom),
   ordinaryPhiMultiplier=qprofile(quotient),
   fullOrdinaryUnitNumeratorPhiReturn=True,
   noKLambdaSigmaRootSelected=True,statistics=STAT)
  continue
 eK=ecf();assert eK
 full=ps(xp(FN.n),ct(1)/(eK**2));fullU=ku(full)
 assert len(fullU)==4 and fullU[-1]==1
 goodU=fullU[:];badU=[ct(1)];primaryLayers=[]
 for name,atom in weightFactors:
  aU=ku(atom);assert aU
  count=0
  while len(goodU)>1:
   g,sa,sb=uxg(goodU,aU)
   if len(g)==1:break
   newgood,rr=ud(goodU,g);assert not rr
   assert um(newgood,g)==goodU
   goodU=newgood;badU=um(badU,g);count+=1
   STAT['paidPrimaryDivisionReturns']+=1
  if count:primaryLayers.append({'atom':name,'gcdLayers':count})
 assert um(badU,goodU)==fullU
 coprime,bezBad,bezGood=uxg(badU,goodU);assert coprime==[ct(1)]
 # A short representative of the COMPLETE old weight product, with
 # each ordinary k-division retained as a support DAG edge.
 weightResidue=[ct(1)]
 for name,atom in weightFactors:
  before=um(weightResidue,ku(atom));quo,weightResidue=ud(before,fullU)
  assert ua(um(quo,fullU),weightResidue)==before
  STAT['supportDAGReturns']+=1
 weightPower=upower(weightResidue,3)
 weightQuot,remBad=ud(weightPower,badU);assert not remBad
 assert um(weightQuot,badU)==weightPower
 STAT['paidPrimaryPowerReturns']+=1
 say('JN_complete_e_field_whole_k_primary_structure',
  fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
  fullKDegree=3,goodKDegree=len(goodU)-1,
  completePaidPrimaryLayers=primaryLayers,
  badK=ulprofile(badU),goodK=ulprofile(goodU),
  fullOldWeightProductResidue=ulprofile(weightResidue),
  cubicPositiveSupportPower=ulprofile(weightPower),
  allKMultiplicitiesRetainedOrPaidByOrdinaryPower=True,statistics=STAT)
 if len(goodU)==1:
  # Only for a wholly forbidden field, explicitly return the full
  # old-weight product cubed to the original FN numerator.
  fullProduct=[ct(1)]
  for _,atom in weightFactors:fullProduct=um(fullProduct,ku(atom))
  positiveTarget=upower(fullProduct,3)
  quo,rr=ud(positiveTarget,fullU);assert not rr
  tr=[{} for _ in raw];tr[8]=ps(kp(quo),ct(1)/(eK**2))
  targ=kp(positiveTarget);ordinary_check(targ,tr)
  targetLift=integer_lift(targ);tagLift=[integer_lift(p) for p in tr]
  diff=targetLift-sum((a0*b0 for a0,b0 in zip(tagLift,origNums)),ZERO)
  phiTag=qdiv(diff,phiPoly)
  assert targetLift==sum((a0*b0 for a0,b0 in zip(tagLift,origNums)),ZERO)+phiTag*phiPoly
  actual=actual_denominator_return(targetLift,tagLift,phiTag,phiPoly)
  absent.append(fi)
  STAT['fieldOriginalReturns']+=1;STAT['fieldPhiLiftReturns']+=1
  STAT['fieldActualDenominatorReturns']+=1
  say('JN_complete_e_field_all_k_primary_components_originally_forbidden',
   fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
   positiveWholeOldWeightTarget=qprofile(targetLift),
   allNineOriginalMultipliers=[qprofile(p) for p in tagLift],
   phiMultiplier=qprofile(phiTag),actualDenominatorReturn=actual,
   noLambdaSigmaMatrixEntered=True,fieldClosedOnOriginalSupport=True,
   statistics=STAT)
  continue
 env,failure=make_environment(kp(goodU))
 if env is None:
  retained.append(fi)
  say('JN_complete_e_field_retained_required_head_nonunit',
   fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
   obstruction=failure,allRemainingKLambdaSigmaRootsRetained=True,
   noAlternateFactorSplitOrTarget=True,statistics=STAT)
  continue
 fieldColumns,fieldSpec=all_columns(env)
 fieldPivots=gaussian(fieldColumns,env['dim'])
 target=cp(1);comb=solve(target,env,fieldPivots,fieldColumns);kind='one'
 beforeDAG=STAT['supportDAGReturns']
 if comb is None:
  support=support_residue(env);target=ppower(support,12)
  comb=solve(target,env,fieldPivots,fieldColumns);kind='S_old_representative_power_12'
 say('JN_complete_e_field_new_all_seed_columns_and_fixed_targets',
  fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
  dimensionOverWholeField=env['dim'],
  dimensionOverFp=(len(phi)-1)*env['dim'],
  columns=len(fieldColumns),rank=len(fieldPivots),fixedTargetKind=kind,
  reached=comb is not None,
  supportDAGSteps=STAT['supportDAGReturns']-beforeDAG,
  allOriginalColumnsAndTargetCoordinatesReturned=True,
  noKLambdaSigmaRootSelected=True,statistics=STAT)
 if comb is None:
  retained.append(fi)
  say('JN_complete_e_field_all_unreached_original_points_retained',
   fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
   noThirdTargetOrReordering=True,statistics=STAT)
  continue
 fieldTags,goodTag=terminal_tags(target,comb,env,fieldSpec)
 # bad | (old-weight residue)^3. This transports the GOOD-k identity
 # back to the FULL original cubic, with no bad component silently lost.
 weightP=kp(weightPower)
 fieldTags=[pm(weightP,tr) for tr in fieldTags]
 fieldTags[8]=pa(fieldTags[8],ps(pm(kp(weightQuot),goodTag),ct(1)/(eK**2)))
 finalTarget=pm(weightP,target)
 ordinary_check(finalTarget,fieldTags)
 targetLift=integer_lift(finalTarget)
 tagLift=[integer_lift(p) for p in fieldTags]
 difference=targetLift-sum((a0*b0 for a0,b0 in zip(tagLift,origNums)),ZERO)
 phiTag=qdiv(difference,phiPoly)
 assert targetLift==sum((a0*b0 for a0,b0 in zip(tagLift,origNums)),ZERO)+phiTag*phiPoly
 actual=actual_denominator_return(targetLift,tagLift,phiTag,phiPoly)
 closed.append(fi)
 STAT['fieldOriginalReturns']+=1;STAT['fieldPhiLiftReturns']+=1
 STAT['fieldActualDenominatorReturns']+=1
 say('JN_complete_e_field_full_nine_original_phi_and_denominator_return',
  fieldIndex=fi,fieldDegree=len(phi)-1,originalMultiplicity=multiplicity,
  goodKDegree=len(goodU)-1,dimensionOverWholeField=env['dim'],
  rank=len(fieldPivots),fixedTargetKind=kind,
  oldWeightMultiplierPower=3,geometricSupportPower=12 if kind!='one' else 0,
  ordinaryTarget=qprofile(targetLift),
  allNineOriginalNumeratorMultipliers=[qprofile(p) for p in tagLift],
  phiMultiplier=qprofile(phiTag),actualDenominatorReturn=actual,
  oldSupportUnitFollowsOrdinaryDAGNotNormInverse=True,
  allOriginalKAndEFactorMultiplicityKeptUntilUnitLift=True,
  fieldClosedOnDeclaredOriginalSupport=True,statistics=STAT)
say('JN_new_whole_curve_predeclared_task_outcome',
 absentFields=absent,closedFields=closed,retainedFields=retained,
 allNewPureEFactorsProcessed=True,
 namedFp1009JNZeroFZeroExcluded=not bool(retained),
 noUnknownWeightNormPaidAsUnit=True,
 noOldMinorProjectionOrFrozenFieldContinuation=True,
 noQQEmptyClaim=True,noWholeFZeroOrWEmptyClaim=True,
 noGeneralISPClaim=True,statistics=STAT)
