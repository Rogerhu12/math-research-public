#!/usr/bin/env python3
"""FIRST NEW complete original N1 norm on W/b0/f0/Bv0.

Fixed Fp1009, zero dependencies, one absolute120 seconds / 1 GiB.
The sole generic matrix is the NEW original N1 numerator times 1,xi,xi^2
in the published monic xi-cubic. Its fixed determinant and first adjugate
column return N1 plus the ordinary W3 multiplier. Only the final actual
raw multipliers are denominator-cleared and simultaneously content-cancelled.
If the new norm is zero, stop with the entire named graph retained.
If it is nonzero, factor this NEW pure-mu support once. For each complete
factor field retain the whole monic xi cubic and use the six true seeds
N1,E_star,Nhat,true_dual_E1,EB_even,EB_odd times all three basis elements.
Fixed targets are 1, then S_old cubed, with ordinary raw+W3+phi returns.

There is NO old five-seed generic 3x15 matrix, no C124 regeneration or old
14-field continuation, no old C14/C17/C20 or F104, no support norm inverse,
and no use of a Bv unit or the withdrawn E1=ordinary_mean(row1) formula.
All new and old units are restricted to this already defined Bv0 graph.
The newly published f0/Bv0 unit mu+2*sigma is used only in the positive
support target, never inverted. N1 is built from the full raw polar
and the W-specific -lambda*Phi term is returned independently.
UNEXECUTED source. No retries, point changes, reordering, or budget extension.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={key:0 for key in [
'bivariateDivisionReturns','baseInverseReturns','rationalInputIdentities',
'rhoOriginalIdentities','W3OrdinaryRemainderReturns','rawRowBridges',
'oldDenominatorChecks','paidGcdLayers','xiDivisionReturns','columnReturns',
'gaussianCoordinateReturns','targetCoordinateReturns','supportDAGReturns',
'genericOriginalReturns','genericActualDenominatorReturns','commonReturns',
'FpPolynomialDivisionReturns','FpBezoutReturns','fieldInverseReturns',
'wholeFieldOriginalReturns','wholeFieldPhiLiftReturns',
'wholeFieldActualDenominatorReturns','factorProductReturns',
'newN1NormColumnReturns','newN1AdjugateCoordinateReturns',
'newN1NormOrdinaryReturn','newN1NormRawDenominatorReturn',
'newN1NormPolynomialReturn','newTrueN1TraceReturns',
'wholeFieldForbiddenOrdinaryReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('mu','xi'),PRIME,'lex')
mupoly,xipoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(int(v)%PRIME)
def qdiv(a,b):
 tick();q,rem=divmod(a,b);assert not rem and q*b==a
 STAT['bivariateDivisionReturns']+=1;return q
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
 return {'zero':not bool(p),'degrees_mu_xi':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}


# New pure-paper parameterization. No prior scalar coefficients are loaded.
mu,xi=R(mupoly),R(xipoly)
bmu=2*mu**2+7*mu+7;ymu=2*mu+3;nmu=mu**3-9*mu-14
cJ=2-xi;Ckap=nmu-xi*bmu
kap=Ckap/(2*mu**3)
u=Ckap*ymu/(mu**2*cJ*bmu);ell=kap*(xi+2)
e=u-1;s=2*u-1;Bw=s-xi;Cw=u*xi-s;Nw=(2-xi)*Bw+Cw
k=2*Bw/Cw;Q=e*k;Vbar=u*k+2;delta=1-Q;m=u-ell
M=delta*ell**2-m*m;bc=M/(4*delta);aa=1-ell
V2=2*u-ell*Q;T0=V2-2*u*u;J=2*u*(1-u)+ell*Q
Ast=4*u*Q-J;Phi=T0+4*u-4+Q
P02=(2-3*u)*V2-Q*u+2*u**3;theta=u-ell*Q
EW=(ell/u-2+xi)*Bw-Cw
W3=2*ymu*Ckap*((xi+2)*bmu-mu*ymu)-mu**2*(xi+1)*(4-xi**2)*bmu**2-2*mu**3*bmu*ymu*(xi**2-xi-1)
assert W3.d==ONE
W3poly=W3.n;leading3=(mu**2*bmu**2).n
qc(W3,2*mu**3*bmu*ymu*EW)
qc(ell*Bw-u*Nw,u*EW)
qc(J/(u*Q)-cJ,EW/Bw)
qc(Ast/(u*Q)-(xi+2),-EW/Bw)
F3=(2*kap-1)*mu**3+2*xi*mu**2+(7*xi+9)*mu+7*(xi+2)
RH=cJ*bmu-(2*kap/u)*mu*ymu
qc(F3,0);qc(RH,0)
WREMAINDER_TAGS=[]
def w_remainder(value):
 value=R(value)
 if not value:return R()
 # Cancel only exact common polynomial factors. Any remaining W3 factor
 # in this candidate denominator MUST be paid by the old-unit check below.
 # No inverse of an unpaid W3 component is retained.
 gg=value.n.gcd(W3poly)
 out=R(qdiv(value.n,gg),value.d*qdiv(W3poly,gg))
 assert value.n*out.d==out.n*W3poly*value.d
 qc(value,out*W3);WREMAINDER_TAGS.append(out)
 STAT['W3OrdinaryRemainderReturns']+=1
 return out
# W and kappa are identities modulo W3, not false bare-field equalities.
w_remainder(ell-u*((k+2)**2-2*e*k)/(k*Vbar))
w_remainder(kap*Ast-u*Q*ell)

lam=(mu+3)/2;T=kap*mu;sigma=kap*xi*mu/(2*m)
AV=2*lam**2-2*lam+1;BV=4*lam**3-6*lam**2+3*lam-1
D=ell*AV-T*T;K3=ell**2*BV-3*ell*T*AV+2*T**3
H0=T0-2*kap*Q
L0=P02*ell+kap*(2*(1-u)*T0-3*P02)
ss=((1-u)*T0-P02*lam)/Q
tt=-(H0*ss+L0)/(bc*Phi)
V=ss+bc*tt;W1=T0/2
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
w=lam-1-T
hB=one+ER((T+m*sigma)/ell)-rho*ER(sigma)
hC=one+ER((T+m*sigma)/ell)+rho*ER(sigma)
vv=[one,ER(w),hB,hC]
ec(tau(vv),ER(lam))
qc((ell*(3-2*lam)+2*T+2*m*sigma)/ell,0)
E2rho=bp*(hB-one)**2+cp*(hC-one)**2-ER(AV)
E3rho=bp*(hB-one)**3+cp*(hC-one)**3-ER(BV)
NVrho=N4(vv);E1rho=true_E1_dual();Bmean=singleton_mean(2);Cmean=singleton_mean(3)
N1rho=N4([rows[0][j]+rows[1][j] for j in range(4)])-N4(rows[0])-N4(rows[1])-ER(4*lam*w*P02)
assert not E2rho.y and not E3rho.y and not NVrho.y and not E1rho.y and not N1rho.y
ec(Cmean,ER(Bmean.x,-Bmean.y))
E2=E2rho.x;E3c=E3rho.x;NV=NVrho.x
E1=E1rho.x;Be=Bmean.x;Bo=Bmean.y;N1=N1rho.x
H=K3-2*m*D*sigma
qc(E2,(M*sigma*sigma-D)/ell)
qc(H,ell*(2*m*sigma+3*T)*E2-ell**2*E3c)
qc(H,0)
Cstar=Ast*m*m+J*delta*ell**2
ad=M*ell**2*Q*(3-4*lam)+M*Ast*T*T+2*M*u*Q*(3-2*lam)*ell*T+D*Cstar
q2=2*ad/ell
Rv=(T*T+2*m*T*sigma-M*sigma*sigma)/ell**2
Gv=(-u*T-(u*u-ell**2*Q)*sigma)/ell
qc(NV,2*(-Rv*ss+w*Gv))
# NEW complete original N1: independently return the three-trace compact
# identity and the full W-specific linear combination N1-2e*E1.
U2rho=bp*X**2+cp*Y**2
S2rho=bp*pp*X**2+cp*qq*Y**2
assert not U2rho.y and not S2rho.y
U2,S2=U2rho.x,S2rho.x
newN1compact=4*(S2-u*U2+aa*Q*V-V*T0/2+aa*e*T0+
 bc*tt*(T0+(2*u-1)*xx-3*delta*yy-aa*Q-u*tt/2))-4*lam*w*P02
qc(N1,newN1compact)
qc(E1,ell*T0+8*u*V-2*U2+4*bc*tt*(xx-u-1))
x0=(theta*ss-m*W1)/M;y0=(ell*W1-u*ss)/M
U20=(V2*ss*ss-2*u*W1*ss+ell*W1*W1)/M
S20=(u*Q*ss*ss-2*ell*Q*W1*ss+(2*ell-u)*W1*W1)/M
w0=lam-1+ell+T0*ss/P02
cE=ell*T0+8*u*ss-2*U20
cN=4*(S20-u*U20+aa*Q*ss-ss*W1+aa*e*T0-lam*w0*P02)
AN=cN-2*e*cE
BN=4*bc*(W1-x0-delta*y0-2*e*e-lam*Phi)
qc(N1-2*e*E1,AN+BN*tt)
STAT['newTrueN1TraceReturns']+=3
raw=[q2,E2,H,NV,E1,Be,Bo,N1]
RAWNAMES=['raw_q2','raw_centered_E2','raw_same_sigma_H','raw_complete_N4_V',
 'true_dual_E1','true_EB_even','true_EB_odd','new_complete_original_N1']
def raw_combo(tag):
 return sum((a0*b0 for a0,b0 in zip(tag,raw)),R())
Estar=kap*kap*mu*mu*(4*m*m+M*xi*xi)-4*m*m*ell*AV
Nhat=ymu*ss+u*cJ*w*Gv
qBtag=[-R(1)/(u*Q*M),-8*m*m/M,R(),R(),R(),R(),R(),R()]
qBraw=raw_combo(qBtag)
tagE=[R(),4*m*m*ell,R(),R(),R(),R(),R(),R()]
tagN=[(u*ss/(2*ell))*v0 for v0 in qBtag]
tagN[1]-=u*cJ*ss/ell;tagN[3]+=u*cJ/2
def standard_tag(i):
 out=[R() for _ in raw];out[i]=R(1);return out
seeds=[N1,Estar,Nhat,E1,Be,Bo]
SEED_NAMES=['new_complete_N1','E_star','Nhat','true_dual_E1','true_EB_even','true_EB_odd']
seedTags=[standard_tag(7),tagE,tagN,standard_tag(4),standard_tag(5),standard_tag(6)]
seedWTags=[w_remainder(v0-raw_combo(tag)) for v0,tag in zip(seeds,seedTags)]
qc(Estar,4*m*m*ell*E2)

# All atoms are units on the original named graph, not on the bare new ring.
# Their xi-dependent norms are NEVER inverted. Geometric units below enter
# only the positive support target; there is no D/sigma/lambda/t division.
foundations=[('mu',mupoly),('b_mu',bmu.n),('y_mu',ymu.n),
 ('cJ_Bv_only',cJ.n),('C_kappa',Ckap.n),('Bw',Bw.n),('Cw',Cw.n)]
weightAtoms=[(name,R(value)) for name,value in [
 ('u',u),('e',e),('s',s),('Bw',Bw),('Cw',Cw),('xi',xi),
 ('xi_plus_two',xi+2),('u_minus_xi',u-xi),('Nw',Nw),
 ('cJ_Bv_only',cJ),('mu_Bv_only',mu),('b_mu_Bv_only',bmu),
 ('y_mu_Bv_only',ymu),('C_kappa',Ckap),('k',k),('Vbar',Vbar),
 ('Q',Q),('delta',delta),('ell',ell),('M',M),('m',m),
 ('k_plus_two',k+2),('Q_minus_two',Q-2),('Phi',Phi),
 ('k_plus_four',k+4),('T0',T0),('Ast',Ast),
 ('J_minus_Q',J-Q),('P02',P02)]]
paidSeen=set()
def pay_den(poly,support):
 assert poly
 key=(str(poly),tuple(name for name,_ in support))
 if key in paidSeen:return
 old=poly;back=ONE
 for _,factor in support:
  assert factor
  while True:
   tick();g=poly.gcd(factor)
   if int(g.total_degree())==0:break
   poly=qdiv(poly,g);back*=g;STAT['paidGcdLayers']+=1
 assert int(poly.total_degree())==0 and back*poly==old
 assert int(poly.coefficient(0))%PRIME
 paidSeen.add(key);STAT['oldDenominatorChecks']+=1
for _,v0 in weightAtoms:pay_den(v0.d,foundations)
paidNums=[(name,v0.n) for name,v0 in weightAtoms]+foundations
for wtag in WREMAINDER_TAGS:pay_den(wtag.d,paidNums)
positiveAtoms=[('D_old',D),('sigma_old',sigma),('K_old',K3),
               ('lambda_old',lam),('t_old',tt),
               ('mu_plus_two_sigma_f0_Bv_after2890',mu+2*sigma)]
for _,v0 in positiveAtoms:pay_den(v0.d,paidNums)
supportFactors=[];seenSupport=set()
for name,poly in paidNums+[(name,v0.n) for name,v0 in positiveAtoms]:
 assert poly
 if int(poly.total_degree())==0:continue
 monic=poly*invp(poly.coefficient(0))
 key=str(monic)
 if key not in seenSupport:
  seenSupport.add(key);supportFactors.append((name,monic))
def lcm_poly(a,b):return qdiv(a,a.gcd(b))*b
origDens=[v0.d for v0 in raw];origNums=[v0.n for v0 in raw]
for v0,num,den in zip(raw,origNums,origDens):
 pay_den(den,paidNums);qc(R(num),R(den)*v0)
intSeeds=[];bridge=[];bridgeW=[];rowScales=[]
for value,tag,wtag in zip(seeds,seedTags,seedWTags):
 ordinary=[tag[j]/R(origDens[j]) for j in range(len(raw))]
 scale=value.d
 for v0 in ordinary+[wtag]:scale=lcm_poly(scale,v0.d)
 pay_den(scale,paidNums)
 poly=qdiv(scale,value.d)*value.n
 tags=[qdiv(scale,v0.d)*v0.n for v0 in ordinary]
 wt=qdiv(scale,wtag.d)*wtag.n
 assert poly==sum((tags[j]*origNums[j] for j in range(len(raw))),ZERO)+wt*W3poly
 qc(R(poly),R(scale)*value)
 intSeeds.append(poly);bridge.append(tags);bridgeW.append(wt);rowScales.append(scale)
 STAT['rawRowBridges']+=1
say('new_Bv_N1_norm_six_seed_complete_ordinary_original_definitions',
 W3=qprofile(W3poly),monicXiHead=qprofile(leading3),
 seedNames=SEED_NAMES,
 seedProfiles=[qprofile(p) for p in intSeeds],
 originalNames=RAWNAMES,originalNumeratorProfiles=[qprofile(p) for p in origNums],
 rowScales=[qprofile(p) for p in rowScales],oldSupportAtoms=[name for name,_ in supportFactors],
 fullRawNV=True,trueDualE1TwoCrosses=True,newRawN1FullPolar=True,
 newN1Minus2eE1IncludesMinusLambdaPhi=True,allWDependentIdentitiesKeepW3=True,
 noOldWeightScalarRecreated=True,statistics=STAT)

# Ordinary xi-polynomials; coefficient arithmetic is Fp(mu), then a whole K_phi.
# CF is changed only after the generic terminal has been finalized.
CF=R
def mu_coefficients(poly):
 d=poly.to_dict();assert all(int(ex[1])==0 for ex in d)
 out=[0]*(max((int(ex[0]) for ex in d),default=-1)+1)
 for ex,v0 in d.items():out[int(ex[0])]=int(v0)%PRIME
 while out and not out[-1]:out.pop()
 return out
def mu_embed(values):
 return ctx.from_dict({(j,0):int(v0)%PRIME for j,v0 in enumerate(values) if int(v0)%PRIME})
def pt(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 out=[CF() for _ in range(max(len(a),len(b)))]
 for i,v0 in enumerate(a):out[i]+=v0
 for i,v0 in enumerate(b):out[i]+=v0
 return pt(out)
def ps(a,c):return pt([v0*c for v0 in a])
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return []
 tick();out=[CF() for _ in range(len(a)+len(b)-1)]
 for i,v0 in enumerate(a):
  for j,w0 in enumerate(b):out[i+j]+=v0*w0
 return pt(out)
def ppow(a,n):
 assert isinstance(n,int) and n>=0
 out=[CF(1)]
 while n:
  if n&1:out=pm(out,a)
  n//=2
  if n:a=pm(a,a)
 return out
def pd(a,b):
 a=pt(a);b=pt(b);assert b;before=a[:]
 out=[CF() for _ in range(max(0,len(a)-len(b)+1))]
 while a and len(a)>=len(b):
  j=len(a)-len(b);c=a[-1]/b[-1];out[j]+=c
  a=pn(a,[CF() for _ in range(j)]+ps(b,c))
 out=pt(out);assert pa(pm(out,b),a)==before
 STAT['xiDivisionReturns']+=1;return out,a
def xp(poly):
 groups={}
 for ex,v0 in poly.to_dict().items():
  j,i=map(int,ex);groups.setdefault(i,{})[j]=int(v0)%PRIME
 out=[]
 for i in range(max(groups,default=-1)+1):
  g=groups.get(i,{})
  if CF is R:out.append(R(ctx.from_dict({(j,0):v0 for j,v0 in g.items()})))
  else:
   values=[0]*(max(g,default=-1)+1)
   for j,v0 in g.items():values[j]=v0
   out.append(CF(values))
 return pt(out)
def pad3(a):
 a=pt(a);assert len(a)<=3
 return a+[CF() for _ in range(3-len(a))]
def polynomial_profile(a):
 if CF is R:
  data=[[i,qprofile(v0.n)['sha256'],qprofile(v0.d)['sha256']]
        for i,v0 in enumerate(pt(a)) if v0]
 else:data=[[i,v0.c] for i,v0 in enumerate(pt(a)) if v0]
 rawbytes=json.dumps(data,separators=(',',':')).encode()
 return {'xiDegree':len(pt(a))-1,'nonzeroXiCoefficients':len(data),
         'bytes':len(rawbytes),'sha256':hashlib.sha256(rawbytes).hexdigest()}
def integral_xp(a):
 assert CF is R
 data={}
 for i,v0 in enumerate(pt(a)):
  assert v0.d==ONE
  for ex,cc in v0.n.to_dict().items():
   assert int(ex[1])==0
   data[(int(ex[0]),i)]=int(cc)%PRIME
 return ctx.from_dict(data)
def field_lift(a):
 assert CF is K
 return ctx.from_dict({(j,i):int(c)%PRIME
  for i,v0 in enumerate(pt(a)) for j,c in enumerate(v0.c) if int(c)%PRIME})
PURE_PAID=[('mu_Bv',mupoly),('b_mu_Bv',bmu.n),('y_mu_Bv',ymu.n)]
def check_mu_den(poly):
 mu_coefficients(poly);pay_den(poly,PURE_PAID)
def build_columns(qx,seedpolys):
 columns=[];spec=[]
 for power in range(3):
  for i,poly in enumerate(seedpolys):
   shifted=[CF() for _ in range(power)]+poly
   quo,rem=pd(shifted,qx)
   assert pa(pm(quo,qx),rem)==pt(shifted)
   col=pad3(rem)
   if CF is R:
    for v0 in col:check_mu_den(v0.d)
   columns.append(col);spec.append((i,power));STAT['columnReturns']+=1
 assert len(columns)==18
 return columns,spec
def mv(comb,columns):
 out=[CF(),CF(),CF()]
 for c,col in zip(comb,columns):
  for j in range(3):out[j]+=c*col[j]
 return out
def complete_basis(columns):
 n=len(columns);basis=[]
 for idx,col in enumerate(columns):
  tick();vec=col[:];comb=[CF() for _ in range(n)];comb[idx]=CF(1)
  for p0,bv,bc0 in basis:
   c=vec[p0]
   if c:
    vec=[v0-c*w0 for v0,w0 in zip(vec,bv)]
    comb=[v0-c*w0 for v0,w0 in zip(comb,bc0)]
  if any(vec):
   p0=next(j for j,x0 in enumerate(vec) if x0);lead=vec[p0]
   vec=[v0/lead for v0 in vec];comb=[v0/lead for v0 in comb]
   assert vec[p0]==1
   basis.append((p0,vec,comb));basis.sort(key=lambda z:z[0])
  assert mv(comb,columns)==vec
  STAT['gaussianCoordinateReturns']+=3
 for _,vec,comb in basis:
  assert mv(comb,columns)==vec;STAT['gaussianCoordinateReturns']+=3
 return basis
def solve_target(target,qx,basis,columns):
 _,rem=pd(target,qx);vec=pad3(rem)
 ans=[CF() for _ in columns]
 for p0,bv,bc0 in basis:
  c=vec[p0]
  if c:
   vec=[v0-c*w0 for v0,w0 in zip(vec,bv)]
   ans=[v0+c*w0 for v0,w0 in zip(ans,bc0)]
 if any(vec):return None
 assert mv(ans,columns)==pad3(rem)
 STAT['targetCoordinateReturns']+=3;return ans
def support_representative(qx):
 out=[CF(1)]
 for name,factor in supportFactors:
  atom=xp(factor);before=pm(out,atom);quo,out=pd(before,qx)
  assert pa(pm(quo,qx),out)==before
  if CF is R:
   for v0 in out:check_mu_den(v0.d)
  STAT['supportDAGReturns']+=1
 return out
def choose_target(qx,basis,columns):
 target=[CF(1)];ans=solve_target(target,qx,basis,columns)
 if ans is not None:return 'one',target,ans
 sred=support_representative(qx)
 target=ppow(sred,3);ans=solve_target(target,qx,basis,columns)
 return 'paid_support_representative_cubed',target,ans
def terminal(qx,lead,seedpolys,columns,spec,target,solution):
 # All ordinary q_xi quotient terms are preserved, including W-dependent bridges.
 gamma=[[] for _ in seeds]
 for a0,(i,j) in zip(solution,spec):
  gamma[i]=pa(gamma[i],[CF() for _ in range(j)]+[a0])
 combined=[]
 for a0,p0 in zip(gamma,seedpolys):combined=pa(combined,pm(a0,p0))
 quo,rem=pd(pn(combined,target),qx);assert not rem
 tags=[[] for _ in raw];wt=[]
 for i in range(len(seeds)):
  for j in range(len(raw)):tags[j]=pa(tags[j],pm(gamma[i],xp(bridge[i][j])))
  wt=pa(wt,pm(gamma[i],xp(bridgeW[i])))
 wt=pn(wt,ps(quo,CF(1)/lead))
 check=pm(wt,xp(W3poly))
 for tag,num in zip(tags,origNums):check=pa(check,pm(tag,xp(num)))
 assert check==pt(target)
 return tags,wt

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


# The only GENERIC matrix is the new complete N1 multiplication, 3x3.
# The six original seed matrices are constructed only over the NEW support
# fields below; the withdrawn five-seed generic target is never constructed.
qXi=ps(xp(W3poly),R(1)/R(leading3))
assert len(qXi)==4 and qXi[-1]==1
for cf in qXi:check_mu_den(cf.d)
assert intSeeds[0]==origNums[7]
newN1pol=xp(origNums[7])
normColumns=[];normColumnQuotients=[]
for power in range(3):
 shifted=[R() for _ in range(power)]+newN1pol
 quo,rem=pd(shifted,qXi)
 assert pa(pm(quo,qXi),rem)==pt(shifted)
 for cf in rem:check_mu_den(cf.d)
 normColumns.append(pad3(rem));normColumnQuotients.append(quo)
 STAT['newN1NormColumnReturns']+=1
newMatrix=[[normColumns[j][i] for j in range(3)] for i in range(3)]
def matrix_profile(A):
 data=[[[mu_coefficients(x.n),mu_coefficients(x.d)] for x in row] for row in A]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'rows':len(A),'columns':len(A[0]) if A else 0,
  'nonzeroEntries':sum(bool(x) for row in A for x in row),
  'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def determinant_fixed(A):
 if not A:return R(1)
 if len(A)==1:return A[0][0]
 out=R()
 for j in range(len(A)):
  out+=((-1)**j)*A[0][j]*determinant_fixed([row[:j]+row[j+1:] for row in A[1:]])
 return out
normN=determinant_fixed(newMatrix)
adjN=[((-1)**j)*determinant_fixed(
 [row[:j]+row[j+1:] for row in newMatrix[1:]]) for j in range(3)]
for i in range(3):
 assert sum((newMatrix[i][j]*adjN[j] for j in range(3)),R())==(normN if i==0 else R())
 STAT['newN1AdjugateCoordinateReturns']+=1
for cf in adjN+[normN]:check_mu_den(cf.d)
def cfprofile(a):
 return {'numerator':up(mu_coefficients(a.n)),
         'denominator':up(mu_coefficients(a.d))}
say('new_complete_N1_threefold_norm_and_all_adjugate_coordinates',
 ordinaryNewN1Columns=3,matrix=matrix_profile(newMatrix),
 norm=cfprofile(normN),firstAdjugateColumn=[cfprofile(a) for a in adjN],
 allThreeOrdinaryColumnsReturned=True,allThreeAdjugateCoordinatesReturned=True,
 noOldFiveSeedGenericMatrix=True,noOldC124LoadedOrRegenerated=True,
 noSupportNormInverse=True,statistics=STAT)
if not normN:
 say('new_Bv_N1_norm_zero_entire_graph_retained',
  wholeNamedResidueGraphExcluded=False,entireBvZeroGraphRetained=True,
  noAlternativeGenericTarget=True,noNewMuFactorization=True,
  noOldTargetReplayed=True,statistics=STAT)
 raise SystemExit(0)

Cnew=pt(adjN)
quoN,remN=pd(pn(pm(newN1pol,Cnew),[normN]),qXi)
assert not remN
normNumeratorTags=[[] for _ in raw];normNumeratorTags[7]=Cnew
normWeightTag=ps(quoN,-R(1)/R(leading3))
normCheck=pm(normWeightTag,xp(W3poly))
for tag,num in zip(normNumeratorTags,origNums):
 normCheck=pa(normCheck,pm(tag,xp(num)))
assert normCheck==[normN]
STAT['newN1NormOrdinaryReturn']+=1

# Actual raw-original multipliers FIRST, then their complete common
# denominator. The zero old raw multipliers introduce no fake denominator.
normActualPolys=[pm(tag,xp(den)) for tag,den in zip(normNumeratorTags,origDens)]
terminalDen=ONE
for pol in normActualPolys+[normWeightTag,[normN]]:
 for cf in pol:
  check_mu_den(cf.d);terminalDen=lcm_poly(terminalDen,cf.d)
check_mu_den(terminalDen)
normActualTags=[integral_xp(ps(pol,R(terminalDen))) for pol in normActualPolys]
normWeight=integral_xp(ps(normWeightTag,R(terminalDen)))
normTarget=integral_xp(ps([normN],R(terminalDen)))
mu_coefficients(normTarget)
qc(R(normTarget),raw_combo([R(tag) for tag in normActualTags])+R(normWeight)*W3)
STAT['newN1NormRawDenominatorReturn']+=1
common=normTarget
for pol in normActualTags+[normWeight]:common=common.gcd(pol)
assert common;mu_coefficients(common)
normActualTags=[qdiv(pol,common) for pol in normActualTags]
normWeight=qdiv(normWeight,common);normTarget=qdiv(normTarget,common)
qc(R(normTarget),raw_combo([R(tag) for tag in normActualTags])+R(normWeight)*W3)
STAT['commonReturns']+=1;STAT['newN1NormRawDenominatorReturn']+=1

actualIndices=[j for j,tag in enumerate(normActualTags) if tag]
denProduct=ONE
for j in actualIndices:denProduct*=origDens[j]
ordinaryNormTags=[(tag*qdiv(denProduct,origDens[j]) if tag else ZERO)
                  for j,tag in enumerate(normActualTags)]
ordinaryNormWeight=normWeight*denProduct
assert normTarget*denProduct==sum(
 (tag*num for tag,num in zip(ordinaryNormTags,origNums)),ZERO)+ordinaryNormWeight*W3poly
STAT['newN1NormPolynomialReturn']+=1
cover=normTarget;removed=ONE;paidHistory=[]
for name,atom in PURE_PAID:
 layers=0
 while True:
  tick();g=cover.gcd(atom)
  if int(g.total_degree())==0:break
  cover=qdiv(cover,g);removed*=g;layers+=1
 if layers:paidHistory.append({'oldPureMuUnit':name,'gcdLayers':layers})
assert cover*removed==normTarget
check_mu_den(removed)
coverCoefs=mu_coefficients(cover);assert coverCoefs
say('new_complete_N1_norm_ordinary_raw_and_W3_pure_mu_support',
 actualFinalPureMuDenominator=qprofile(terminalDen),
 simultaneousActualCommon=qprofile(common),
 ordinaryPureMuTarget=qprofile(normTarget),
 actualRawNonzeroMultiplierIndices=actualIndices,
 allEightActualRawMultiplierProfiles=[qprofile(a) for a in normActualTags],
 ordinaryW3Multiplier=qprofile(normWeight),
 allOriginalDenominatorProduct=qprofile(denProduct),
 ordinaryPolynomialTarget=qprofile(normTarget*denProduct),
 allEightOrdinaryNumeratorMultiplierProfiles=[qprofile(a) for a in ordinaryNormTags],
 finalOrdinaryPolynomialW3Multiplier=qprofile(ordinaryNormWeight),
 allEightRawAndW3OrdinaryReturns=True,allActualOriginalDenominatorsReturned=True,
 normalizedNewPureMuSupport=qprofile(cover),removedOnlyOldPureMuUnits=qprofile(removed),
 removedPaidLayers=paidHistory,noOldC124LoadedOrRegenerated=True,
 noOldFifteenColumnGenericComputation=True,noXiDependentNormInverse=True,
 allUnknownMuZeroFibersRetained=True,statistics=STAT)
if len(coverCoefs)==1:
 say('new_complete_N1_norm_constant_original_Bv_zero_exclusion',
  namedFp1009BvZeroFZeroExcluded=True,wholeGeneralWExcluded=False,
  noQQEmptyClaim=True,noBvUnitUsed=True,noOldTargetReplayed=True,
  entireUnknownXiRootsCovered=True,statistics=STAT)
 raise SystemExit(0)

# Complete factorization of this new N1 norm support only.
un,fact=nmod_poly(coverCoefs,PRIME).factor()
factors=[];factorBack=[int(un)%PRIME]
for phi,exponent in fact:
 tick();co=tr0(phi.coeffs());exponent=int(exponent)
 assert co and co[-1]==1 and exponent>=1
 factors.append((co,exponent));factorBack=mul0(factorBack,p0pow(co,exponent))
assert factorBack==coverCoefs
STAT['factorProductReturns']+=1
factors.sort(key=lambda item:(len(item[0]),tuple(item[0])))
say('new_complete_N1_norm_mu_support_all_factors',
 pureMuSupport=up(coverCoefs),
 factors=[{'factor':up(co),'multiplicity':ex} for co,ex in factors],
 fullFactorProductReturned=True,allOriginalMultiplicitiesRetained=True,
 noOldC124OrOldFactorCoefficients=True,statistics=STAT)

# Every complete factor field of the NEW support. No root choice, no
# xi-primary simplification, and no continuation of any old field target.
absent=[];closed=[];retained=[]
for index,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=phi;CF=K;phiPoly=mu_embed(phi)
 forbidden=[]
 for name,pol in supportFactors:
  if not xp(pol):
   phiMultiplier=qdiv(pol,phiPoly)
   assert phiMultiplier*phiPoly==pol
   forbidden.append({'oldUnit':name,'ordinaryTarget':qprofile(pol),
                     'ordinaryPhiMultiplier':qprofile(phiMultiplier)})
   STAT['wholeFieldForbiddenOrdinaryReturns']+=1
 if forbidden:
  absent.append(index)
  say('new_Bv_N1_norm_whole_mu_field_old_unit_ordinary_return',
   fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
   fullOrdinaryOldUnitPhiIdentities=forbidden,
   entireXiFiberExcludedByOriginalOldSupport=True,
   noOldFieldOrChosenRoot=True,statistics=STAT)
  continue
 fieldLead=K(mu_coefficients(leading3));assert fieldLead
 fieldQ=ps(xp(W3poly),fieldLead.inv())
 assert len(fieldQ)==4 and fieldQ[-1]==1
 fieldSeeds=[xp(pol) for pol in intSeeds]
 fieldColumns,fieldSpec=build_columns(fieldQ,fieldSeeds)
 fieldBasis=complete_basis(fieldColumns)
 say('new_Bv_N1_norm_whole_field_six_original_seeds_eighteen_columns',
  fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
  fixedSeedNames=SEED_NAMES,environmentDimensionOverK=3,
  environmentDimensionOverFp=3*(len(phi)-1),
  rankOverK=len(fieldBasis),allEighteenColumnsReturned=True,
  entireXiCubicAndAllMultiplicitiesRetained=True,
  noXiDependentNormInverse=True,statistics=STAT)
 beforeDAG=STAT['supportDAGReturns']
 kind,targetF,sol=choose_target(fieldQ,fieldBasis,fieldColumns)
 newDAGSteps=STAT['supportDAGReturns']-beforeDAG
 if sol is None:
  retained.append(index)
  say('new_Bv_N1_norm_whole_field_targets_not_returned',
   fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
   testedTargets=['one','paid_support_representative_cubed'],
   paidAtomOrdinaryDAGSteps=newDAGSteps,entireFieldRetained=True,
   noRootSelected=True,noAlternativeTargetOrOrder=True,statistics=STAT)
  continue
 tagsF,weightF=terminal(fieldQ,fieldLead,fieldSeeds,fieldColumns,fieldSpec,targetF,sol)
 STAT['wholeFieldOriginalReturns']+=1
 targetLift=field_lift(targetF)
 tagLift=[field_lift(pol) for pol in tagsF]
 weightLift=field_lift(weightF)
 difference=targetLift-sum(
  (tag*num for tag,num in zip(tagLift,origNums)),ZERO)-weightLift*W3poly
 phiMultiplier=qdiv(difference,phiPoly)
 assert targetLift==sum(
  (tag*num for tag,num in zip(tagLift,origNums)),ZERO)+weightLift*W3poly+phiMultiplier*phiPoly
 STAT['wholeFieldPhiLiftReturns']+=1
 ordinaryRaw=[R(tag*den) for tag,den in zip(tagLift,origDens)]
 qc(R(targetLift),raw_combo(ordinaryRaw)+R(weightLift)*W3+R(phiMultiplier)*R(phiPoly))
 STAT['wholeFieldActualDenominatorReturns']+=1
 closed.append(index)
 say('new_Bv_N1_norm_whole_field_full_eight_raw_W3_phi_return',
  fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
  targetKind=kind,rankOverK=len(fieldBasis),
  paidAtomOrdinaryDAGSteps=newDAGSteps,
  ordinaryTarget=qprofile(targetLift),
  eightOriginalNumeratorMultipliers=[qprofile(pol) for pol in tagLift],
  W3Multiplier=qprofile(weightLift),phiMultiplier=qprofile(phiMultiplier),
  fullOrdinaryEightRawPlusW3PlusPhiReturned=True,
  actualAllEightOriginalDenominatorsReturned=True,
  positiveSupportTargetUsesDAGCongruenceNotNormInverse=True,
  fieldClosedOnDeclaredOriginalSupport=True,
  noChoiceOfXiRootOrReducedXiScheme=True,statistics=STAT)
say('new_Bv_N1_norm_predeclared_complete_task_outcome',
 absentFields=absent,closedFields=closed,retainedFields=retained,
 allNewMuFactorsProcessed=True,
 namedFp1009BvZeroFZeroExcluded=not bool(retained),
 allOriginalMuPowersKeptUntilOrdinaryFieldUnitLifts=True,
 noOldFiveSeedGenericOrC124Reconstruction=True,
 noOldFourteenFieldContinuation=True,noOldTargetReplayed=True,
 noQQEmptyClaim=True,noWholeGeneralWClaim=True,noGeneralISPClaim=True,
 statistics=STAT)
