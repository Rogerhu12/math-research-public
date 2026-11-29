#!/usr/bin/env python3
"""UNEXECUTED FIRST new Fp1009 W/b0/f0 first-NV-factor input.
T+u*sigma=0, zeta=u*sigma, inverse_u=1/u. Genuine triangular lambda^4,
inverse_u^2 algebra and the NEW four original seeds W,E1,EB_even,EB_odd.
All 8 basis multiples, all32 columns; targets fixed before execution:
1, then the eighth power of the reduced product of OLD original units.
Every ordinary monic-division multiplier returns to complete raw NV/Lb.
Generic actual terminal pure-zeta denominator, all factors and whole fields.
No norm of old support is inverted, no root is selected, no Bv unit is used.
E1 is EXPLICITLY the true dual coefficient, never singleton mean(1).
No old e207/old F104/old projections or frozen tail is executed.
One absolute120 seconds/1GiB, outer135, no restart or extension.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={key:0 for key in [
'mpolyDivisionReturns','baseInverseReturns','rationalInputIdentities',
'rhoOriginalIdentities','oldDenominatorChecks','paidGcdLayers',
'coefficientDivisionReturns','coefficientBezoutReturns','coefficientInverseReturns',
'monicOrdinaryReturns','columnReturns','gaussianCoordinateReturns',
'targetCoordinateReturns','supportDAGReturns','rawNormalizerReturns',
'genericOriginalReturns','genericActualDenominatorReturns','commonReturns',
'FpPolynomialDivisionReturns','FpBezoutReturns','fieldInverseReturns',
'wholeFieldOriginalReturns','wholeFieldPhiLiftReturns',
'wholeFieldActualDenominatorReturns','factorProductReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('zeta','lam','iv'),PRIME,'lex')
zpoly,lpoly,vpoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(int(v)%PRIME)
def qdiv(a,b):
 tick();q,rem=divmod(a,b);assert not rem and q*b==a
 STAT['mpolyDivisionReturns']+=1;return q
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
 return {'zero':not bool(p),'degrees_zeta_lambda_inverse_u':list(map(int,p.degrees())) if p else [-1,-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}


# New inverse-u recovery. No old scalar, support polynomial, or target is loaded.
zeta,lam,iv=R(zpoly),R(lpoly),R(vpoly)
mu=2*lam-3
Aval=2*lam*lam-2*lam+1
Bval=4*lam**3-6*lam*lam+3*lam-1
Omega=2*Aval*zeta*iv+Bval
Lambda=2*zeta*zeta*iv-Aval
u=1/iv;Q=Omega/(zeta**3*iv**2);ell=zeta*Lambda/Omega
e=(1-iv)/iv;k=Omega/(zeta**3*iv*(1-iv))
delta=1-Q;m=u-ell;M=delta*ell*ell-m*m;bc=M/(4*delta)
aa=1-ell;Vbar=u*k+2;J=2*u*(1-u)+ell*Q
Ast=4*u*Q-J;V2=2*u-ell*Q;V3=2*V2-Q*u
T0=V2-2*u*u;P02=V3-3*u*V2+2*u**3
Phi=T0+4*u-4+Q;theta=u-ell*Q
sigma=zeta*iv;T=-zeta;w=lam-1+zeta
D=ell*Aval-T*T;K3=ell*ell*Bval-3*ell*T*Aval+2*T**3
Theta=Aval-2*zeta*zeta;Pi=2*zeta**3-3*Aval*zeta-Bval
qc(vpoly,1/u);qc(1-iv,e/u);qc(Omega,Q*zeta**3*iv**2)
qc(Q,e*k);qc(V2,Aval/(zeta**2*iv**2))
qc(V3,-Bval/(zeta**3*iv**3))
qc(V2*sigma*sigma-Aval,0);qc(-V3*sigma**3-Bval,0)
qc(T0,Theta/(zeta**2*iv**2));qc(P02,Pi/(zeta**3*iv**3))
W=ell*Q*(u*Q+2*e)-u*((Q+2*e)**2-2*Q*e*e)
qc(ell-u*((k+2)**2-2*e*k)/(k*Vbar),W/(Q*(u*Q+2*e)))
Lb=Ast*T-u*Q*ell*mu
Fquartic=(4*(lam-1)*zeta**3+4*(3-2*lam)*zeta**2
 +(-12*lam**3+8*lam*lam+4*lam-6)*zeta
 -8*lam**4+12*lam**3-8*lam*lam+4*lam-1)
qLambda=-Fquartic/8
qInverse=iv*iv-(9*Aval+2*zeta*zeta+2*mu*zeta)*iv/(4*zeta*zeta)+(mu*Aval-4*Bval)/(4*zeta**3)
G=u*u*(mu*Aval-4*Bval)-u*(9*Aval*zeta+2*zeta**3+2*mu*zeta*zeta)+4*zeta**3
qc(4*zeta**3*u*u*qInverse,G)
qc(u*G,zeta*zeta*Lb)
qc(qInverse,Lb/(4*zeta*u**3))

# Correct original N0/P1 recovery before taking either monic quotient.
S=((1-u)*T0-lam*P02)/Q
tt=-(T0*S+(ell+T)*P02)/(bc*Phi)
V=S+bc*tt;W1=T0/2
xx=(theta*V-m*W1)/M;yy=(ell*W1-u*V)/M
kap=u*Q*ell/Ast
tOld=-((T0-2*kap*Q)*S+P02*ell+kap*(2*(1-u)*T0-3*P02))/(bc*Phi)
qc(tt-tOld,-P02*Lb/(Ast*bc*Phi))
qc((1-u)*T0-Q*V+bc*Q*tt-lam*P02,0)
qc(T0*S+(ell+T)*P02+bc*Phi*tt,0)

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
A1=ER(-2*S);rB=X-aa*pp-cp*tE;rC=Y-aa*qq-bp*tE
rows=[[zero,zero,pp,qq],[zero,A1,rB,rC],
      [pp,rB,zero,tE],[qq,rC,tE,zero]]
def vm(v,z):
 return [v[0]*z[0],v[0]*z[1]+v[1]*z[0],v[2]*z[2],v[3]*z[3]]
def tau(v):return aa*v[0]+v[1]+bp*v[2]+cp*v[3]
def DK(v):return [tau(vm(row,v)) for row in rows]
unit=[one,zero,one,one]
dv=DK(unit);F2=tau(dv);Kd=DK(dv);dSquare=vm(dv,dv)
ec(F2,0);ec(dv[0],u);ec(dv[1],-V-aa*u)
ec(dv[2],X);ec(dv[3],Y);ec(bp*cp,bc);ec(pp*qq,Q)
# TRUE DUAL E1: both cross terms are explicit, not singleton mean(1).
E0=tau(vm(rows[0],rows[0]))-2*Kd[0]-2*dSquare[0]+2*F2*dv[0]
E1rho=2*tau(vm(rows[0],rows[1]))-2*Kd[1]-4*dv[0]*dv[1]+2*F2*dv[1]
EB=tau(vm(rows[2],rows[2]))-2*Kd[2]-2*dSquare[2]+2*F2*dv[2]
EC=tau(vm(rows[3],rows[3]))-2*Kd[3]-2*dSquare[3]+2*F2*dv[3]
ec(E0,0);ec(EC,ER(EB.x,-EB.y));assert not E1rho.y
def N4(v):
 return (2*tau(vm(dv,vm(v,v)))-F2*tau(vm(v,v))
  -4*tau(v)*tau(vm(dv,v))+2*F2*tau(v)**2+tau(vm(v,DK(v))))
hB=one-pp*ER(sigma);hC=one-qq*ER(sigma)
value=[one,ER(w),hB,hC]
ec(tau(value),lam)
ec(bp*(hB-one)**2+cp*(hC-one)**2,Aval)
ec(bp*(hB-one)**3+cp*(hC-one)**3,Bval)
ec(N4(rows[0]),2*lam*P02)
NVrho=N4(value);assert not NVrho.y
NV=NVrho.x
qc(qLambda,-sigma*NV/8)
E1=E1rho.x;Be=EB.x;Bo=EB.y
raw=[W,E1,Be,Bo,NV,Lb]
RAWNAMES=['complete_original_W','true_dual_E1','true_EB_even','true_EB_odd',
          'complete_original_N4_value','original_b0_Lb']
def raw_combo(tag):
 return sum((a*b for a,b in zip(tag,raw)),R())

# Only old original support. Bv and mu+2*zeta*v are deliberately ABSENT.
# Their previously claimed payment from e207 was withdrawn after its bad E1.
foundations=[('zeta_old_u_sigma',zpoly),('inverse_u_old',vpoly),
             ('one_minus_inverse_u_old_e',ONE-vpoly),('Omega_old_Q',Omega.n)]
weightAtoms=[(name,R(value)) for name,value in [
 ('u',u),('e',e),('k',k),('Vbar',Vbar),('Q',Q),('delta',delta),
 ('ell',ell),('M',M),('m',m),('k_plus_two',k+2),('Q_minus_two',Q-2),
 ('Phi',Phi),('k_plus_four',k+4),('T0',T0),('Ast',Ast),
 ('J_minus_Q',J-Q),('two_u_minus_one',2*u-1),('P02',P02)]]
paidSeen=set()
def pay_den(poly,support):
 assert poly
 key=(str(poly),tuple(name for name,_ in support))
 if key in paidSeen:return
 before=poly;back=ONE
 for _,atom in support:
  assert atom
  while True:
   tick();g=poly.gcd(atom)
   if int(g.total_degree())==0:break
   poly=qdiv(poly,g);back*=g;STAT['paidGcdLayers']+=1
 assert int(poly.total_degree())==0 and back*poly==before
 assert int(poly.coefficient(0))%PRIME
 paidSeen.add(key);STAT['oldDenominatorChecks']+=1
for _,value in weightAtoms:pay_den(value.d,foundations)
paidNums=[(name,value.n) for name,value in weightAtoms]+foundations
positiveAtoms=[('D_old',D),('sigma_old',sigma),('K3_old',K3),
 ('lambda_old',lam),('t_old',tt),('mu_first_factor_only',mu)]
for _,value in positiveAtoms:pay_den(value.d,paidNums)
supportFactors=[];seenSupport=set()
for name,atom in paidNums+[(name,value.n) for name,value in positiveAtoms]:
 assert atom
 if int(atom.total_degree())==0:continue
 atom=atom*invp(atom.coefficient(0));key=str(atom)
 if key not in seenSupport:
  seenSupport.add(key);supportFactors.append((name,atom))
origNums=[value.n for value in raw];origDens=[value.d for value in raw]
for value,num,den in zip(raw,origNums,origDens):
 pay_den(den,paidNums);qc(R(num),R(den)*value)
intSeeds=origNums[:4]
# These two exact raw-NUMERATOR coefficients have only old zeta denominators.
# They are retained in every normal-form and terminal return.
alphaLambda=-sigma/(8*R(origDens[4]))
alphaInverse=1/(4*zeta*u**3*R(origDens[5]))
qc(qLambda,alphaLambda*R(origNums[4]))
qc(qInverse,alphaInverse*R(origNums[5]))
STAT['rawNormalizerReturns']+=2
def pure_zeta_coefficients(poly):
 data=poly.to_dict();assert all(int(ex[1])==0 and int(ex[2])==0 for ex in data)
 out=[0]*(max((int(ex[0]) for ex in data),default=-1)+1)
 for ex,cf in data.items():out[int(ex[0])]=int(cf)%PRIME
 while out and not out[-1]:out.pop()
 return out
def zeta_embed(values):
 return ctx.from_dict({(j,0,0):int(cf)%PRIME for j,cf in enumerate(values) if int(cf)%PRIME})
PURE_PAID=[('zeta_old_u_sigma',zpoly)]
def check_zeta_den(poly):
 pure_zeta_coefficients(poly);pay_den(poly,PURE_PAID)
for value in [qLambda,qInverse,alphaLambda,alphaInverse]:
 check_zeta_den(value.d)
say('new_first_NV_inverse_u_complete_original_recovery',
 qLambdaNumerator=qprofile(qLambda.n),qInverseNumerator=qprofile(qInverse.n),
 originalNames=RAWNAMES,originalNumerators=[qprofile(x) for x in origNums],
 originalDenominators=[qprofile(x) for x in origDens],
 fixedSeeds=RAWNAMES[:4],oldSupportAtoms=[name for name,_ in supportFactors],
 trueDualE1CrossTerms=True,completeRawNV=True,
 ordinaryN0P1E0E2E3Returned=True,ordinaryQLambdaQInverseReturned=True,
 noBvSupport=True,noSupportNormInverse=True,statistics=STAT)

# One coefficient field Fp(zeta), later ALL of each K_phi.
# No lambda/inverse-u-dependent rational function is ever inverted here.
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

FPZERO=nmod_poly([],PRIME);FPONE=nmod_poly([1],PRIME)
def nfpp(v):
 if isinstance(v,nmod_poly):return v
 return nmod_poly(v if isinstance(v,(list,tuple)) else [int(v)%PRIME],PRIME)
def fdivex(a,b):
 tick();assert b;q,r=divmod(a,b);assert not r and q*b==a
 STAT['coefficientDivisionReturns']+=1;return q
class F:
 def __init__(self,n=0,d=None):
  if isinstance(n,F):self.n=n.n;self.d=n.d;return
  n=nfpp(n);d=FPONE if d is None else nfpp(d);assert d
  if not n:self.n=FPZERO;self.d=FPONE;return
  tick();g=n.gcd(d);n=fdivex(n,g);d=fdivex(d,g)
  c=invp(d[int(d.degree())]);self.n=n*c;self.d=d*c
 def __bool__(self):return bool(self.n)
 def __neg__(self):return F(-self.n,self.d)
 def __add__(self,v):
  if not isinstance(v,(F,int,list,tuple,nmod_poly)):return NotImplemented
  v=F(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=fdivex(self.d,g);b=fdivex(v.d,g)
  return F(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-F(v)
 def __rsub__(self,v):return F(v)+-self
 def __mul__(self,v):
  if not isinstance(v,(F,int,list,tuple,nmod_poly)):return NotImplemented
  v=F(v)
  if not self or not v:return F()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return F(fdivex(self.n,g)*fdivex(v.n,h),fdivex(self.d,h)*fdivex(v.d,g))
 __rmul__=__mul__
 def inv(self):
  assert self;out=F(self.d,self.n)
  assert self*out==1;STAT['coefficientInverseReturns']+=1;return out
 def __truediv__(self,v):
  if not isinstance(v,(F,int,list,tuple,nmod_poly)):return NotImplemented
  return self*F(v).inv()
 def __rtruediv__(self,v):return F(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return F(self.n**n,self.d**n)
 def __eq__(self,v):
  if not isinstance(v,(F,int,list,tuple,nmod_poly)):return False
  v=F(v);return self.n*v.d==v.n*self.d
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


CF=F
BASIS=[(i,0) for i in range(4)]+[(i,1) for i in range(4)]
def pclean(a):return {tuple(map(int,key)):value for key,value in a.items() if value}
def const(a):
 a=CF(a);return {(0,0):a} if a else {}
def pa(a,b):
 out=dict(a)
 for key,value in b.items():
  out[key]=out.get(key,CF())+value
  if not out[key]:del out[key]
 return out
def ps(a,c):
 c=CF(c)
 return pclean({key:value*c for key,value in a.items()}) if c else {}
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return {}
 tick();out={}
 for (i,j),value in a.items():
  for (k,h),other in b.items():
   key=(i+k,j+h);out[key]=out.get(key,CF())+value*other
 return pclean(out)
def shift(a,i,j):
 assert i>=0 and j>=0
 return {(k+i,h+j):value for (k,h),value in a.items()}
def ppow(a,n):
 assert isinstance(n,int) and n>=0
 out=const(1)
 while n:
  if n&1:out=pm(out,a)
  n//=2
  if n:a=pm(a,a)
 return out
def pfromM(poly):
 groups={}
 for ex,value in poly.to_dict().items():
  z,i,j=map(int,ex);groups.setdefault((i,j),{})[z]=int(value)%PRIME
 out={}
 for key,g in groups.items():
  cf=[0]*(max(g,default=-1)+1)
  for z,value in g.items():cf[z]=value
  v0=CF(cf)
  if v0:out[key]=v0
 return out
def pfromR(value):
 value=R(value);den=CF(pure_zeta_coefficients(value.d));assert den
 return ps(pfromM(value.n),den.inv())
def vec8(poly):
 assert all(key in BASIS for key in poly)
 return [poly.get(key,CF()) for key in BASIS]
def pprofile(poly):
 if CF is F:
  data=[[list(key),up(value.n.coeffs())['sha256'],up(value.d.coeffs())['sha256']]
        for key,value in sorted(poly.items())]
 else:data=[[list(key),value.c] for key,value in sorted(poly.items())]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'degrees_lambda_inverse_u':[max((k[0] for k in poly),default=-1),
 max((k[1] for k in poly),default=-1)],'terms':len(poly),
 'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def integralP(poly):
 assert CF is F;out={}
 for (i,j),value in poly.items():
  assert value.d==FPONE
  for z,cf in enumerate(value.n.coeffs()):
   if int(cf)%PRIME:out[(z,i,j)]=int(cf)%PRIME
 return ctx.from_dict(out)
def liftP(poly):
 assert CF is K
 return ctx.from_dict({(z,i,j):int(cf)%PRIME
  for (i,j),value in poly.items() for z,cf in enumerate(value.c) if int(cf)%PRIME})
def check_column_den(value):
 assert isinstance(value,F)
 cc=tr0(value.d.coeffs());assert cc
 assert sum(bool(c) for c in cc)==1
 # Denominator is an actual nonzero constant times a NONNEGATIVE zeta power.
 # This is only for polynomial input columns/monic arithmetic, not Gaussian denominators.
 STAT['oldDenominatorChecks']+=1
def normal(poly,qL,qV):
 before=dict(poly);work=dict(poly);quoL={};quoV={}
 assert qL.get((4,0),CF())==1 and all(j==0 and i<=4 for i,j in qL)
 assert qV.get((0,2),CF())==1 and all(j<=1 or (i,j)==(0,2) for i,j in qV)
 while work and max(j for i,j in work)>=2:
  tick();height=max(j for i,j in work)
  mult={(i,j-2):value for (i,j),value in work.items() if j==height}
  quoV=pa(quoV,mult);work=pn(work,pm(mult,qV))
  assert not work or max(j for i,j in work)<height
 while work and max(i for i,j in work)>=4:
  tick();height=max(i for i,j in work)
  mult={(i-4,j):value for (i,j),value in work.items() if i==height}
  quoL=pa(quoL,mult);work=pn(work,pm(mult,qL))
  assert not work or max(i for i,j in work)<height
 assert all(key in BASIS for key in work)
 assert pa(pa(pm(quoL,qL),pm(quoV,qV)),work)==before
 STAT['monicOrdinaryReturns']+=1
 return work,quoL,quoV
def build_columns(qL,qV,seeds):
 columns=[];spec=[]
 for i,j in BASIS:
  for seedIndex,seed in enumerate(seeds):
   original=shift(seed,i,j)
   rem,quoL,quoV=normal(original,qL,qV)
   assert pa(pa(pm(quoL,qL),pm(quoV,qV)),rem)==original
   if CF is F:
    for value in rem.values():check_column_den(value)
   columns.append(vec8(rem));spec.append((seedIndex,i,j))
   STAT['columnReturns']+=1
 assert len(columns)==32
 return columns,spec
def mv(comb,columns):
 out=[CF() for _ in range(8)]
 for c,col in zip(comb,columns):
  if c:
   for j in range(8):out[j]+=c*col[j]
 return out
def complete_basis(columns):
 n=len(columns);basis=[]
 for index,column in enumerate(columns):
  tick();vector=column[:];comb=[CF() for _ in range(n)];comb[index]=CF(1)
  for pivot,bv,bt in basis:
   c=vector[pivot]
   if c:
    vector=[x-c*y for x,y in zip(vector,bv)]
    comb=[x-c*y for x,y in zip(comb,bt)]
  if any(vector):
   pivot=next(j for j,x in enumerate(vector) if x)
   inv=CF(1)/vector[pivot]
   vector=[x*inv for x in vector];comb=[x*inv for x in comb]
   assert vector[pivot]==1
   basis.append((pivot,vector,comb));basis.sort(key=lambda row:row[0])
  assert mv(comb,columns)==vector
  STAT['gaussianCoordinateReturns']+=8
 for _,vector,comb in basis:
  assert mv(comb,columns)==vector;STAT['gaussianCoordinateReturns']+=8
 return basis
def solve_target(target,qL,qV,basis,columns):
 rem,_,_=normal(target,qL,qV);vector=vec8(rem);ans=[CF() for _ in columns]
 for pivot,bv,bt in basis:
  c=vector[pivot]
  if c:
   vector=[x-c*y for x,y in zip(vector,bv)]
   ans=[x+c*y for x,y in zip(ans,bt)]
 if any(vector):return None
 assert mv(ans,columns)==vec8(rem)
 STAT['targetCoordinateReturns']+=8;return ans
def support_representative(qL,qV):
 out=const(1);dag=[]
 for name,atom in supportFactors:
  source=pfromM(atom);before=pm(out,source)
  rem,quoL,quoV=normal(before,qL,qV)
  assert before==pa(pa(pm(quoL,qL),pm(quoV,qV)),rem)
  # Keep the actual ordinary chain, not just a squarefree support set.
  dag.append((name,out,source,quoL,quoV,rem))
  out=rem;STAT['supportDAGReturns']+=1
 for _,prev,atom,quoL,quoV,rem in dag:
  assert pm(prev,atom)==pa(pa(pm(quoL,qL),pm(quoV,qV)),rem)
 return out,dag
def choose_target(qL,qV,basis,columns):
 target=const(1);ans=solve_target(target,qL,qV,basis,columns)
 if ans is not None:return 'one',target,ans,[]
 sred,dag=support_representative(qL,qV)
 target=ppow(sred,8);ans=solve_target(target,qL,qV,basis,columns)
 return 'old_support_representative_power_eight',target,ans,dag
def terminal(qL,qV,seeds,columns,spec,target,solution):
 gamma=[{} for _ in range(4)]
 for a0,(i,j,k0) in zip(solution,spec):
  gamma[i]=pa(gamma[i],shift(const(a0),j,k0))
 combined={}
 for tag,seed in zip(gamma,seeds):combined=pa(combined,pm(tag,seed))
 rem,quoL,quoV=normal(pn(combined,target),qL,qV);assert not rem
 # combined-target=quoL*qLambda+quoV*qInverse.
 # Keep BOTH ordinary quotient multipliers, then return to the two raw original numerators.
 tags=gamma+[ps(pm(quoL,pfromR(alphaLambda)),-1),
             ps(pm(quoV,pfromR(alphaInverse)),-1)]
 check={}
 for tag,num in zip(tags,origNums):check=pa(check,pm(tag,pfromM(num)))
 assert check==target
 return tags

# Complete new 8x32 generic calculation; the target order is fixed in advance.
qL=pfromR(qLambda);qV=pfromR(qInverse)
assert qL.get((4,0),F())==1 and qV.get((0,2),F())==1
seeds=[pfromM(poly) for poly in intSeeds]
columns,columnSpec=build_columns(qL,qV,seeds)
basis=complete_basis(columns)
say('new_first_NV_complete_eight_by_thirty_two_generic',
 rankOverFpZeta=len(basis),allThirtyTwoColumnsReturned=True,
 basisOrder=[list(x) for x in BASIS],
 columnOrder=[{'seed':i,'lambdaPower':j,'inverseUPower':k0} for i,j,k0 in columnSpec],
 qLambda=pprofile(qL),qInverse=pprofile(qV),statistics=STAT)
targetKind,target,solution,supportDAG=choose_target(qL,qV,basis,columns)
if solution is None:
 say('new_first_NV_generic_predeclared_targets_not_returned',
  rankOverFpZeta=len(basis),
  testedTargets=['one','old_support_representative_power_eight'],
  noPureZetaCover=True,entireGenericGraphRetained=True,noBvSupport=True,
  statistics=STAT)
 raise SystemExit(0)
tagPolys=terminal(qL,qV,seeds,columns,columnSpec,target,solution)
STAT['genericOriginalReturns']+=1
# Only FINAL actual six-original coefficients contribute new zeta denominators.
# No Gaussian pivot is promoted to an original unit.
den=FPONE
for poly in tagPolys+[target]:
 for cf in poly.values():den=fdivex(den,den.gcd(cf.d))*cf.d
scaledTags=[integralP(ps(poly,F(den))) for poly in tagPolys]
scaledTarget=integralP(ps(target,F(den)))
assert scaledTarget==sum((tag*num for tag,num in zip(scaledTags,origNums)),ZERO)
common=den
for poly in scaledTags+[scaledTarget]:
 for cf in pfromM(poly).values():
  assert cf.d==FPONE
  if cf.n:common=common.gcd(cf.n)
commonPoly=zeta_embed(common.coeffs())
den=fdivex(den,common)
scaledTags=[qdiv(poly,commonPoly) for poly in scaledTags]
scaledTarget=qdiv(scaledTarget,commonPoly)
assert scaledTarget==sum((tag*num for tag,num in zip(scaledTags,origNums)),ZERO)
assert integralP(ps(target,F(den)))==scaledTarget
STAT['commonReturns']+=1
qc(R(scaledTarget),raw_combo([R(tag*dd) for tag,dd in zip(scaledTags,origDens)]))
STAT['genericActualDenominatorReturns']+=1
cover=den;removed=FPONE;paidHistory=[]
for name,atom in PURE_PAID:
 atomF=nmod_poly(pure_zeta_coefficients(atom),PRIME);count=0
 while True:
  tick();g=cover.gcd(atomF)
  if int(g.degree())==0:break
  cover=fdivex(cover,g);removed*=g;count+=1
 if count:paidHistory.append({'name':name,'gcdLayers':count})
assert cover*removed==den
check_zeta_den(zeta_embed(removed.coeffs()))
coverCoefs=tr0(cover.coeffs());assert coverCoefs
say('new_first_NV_complete_six_original_pure_zeta_cover',
 targetKind=targetKind,rankOverFpZeta=len(basis),
 pureZetaCommon=up(common.coeffs()),pureZetaDenominator=up(den.coeffs()),
 normalizedPureZetaCover=up(coverCoefs),removedPaid=up(removed.coeffs()),
 paidLayers=paidHistory,ordinaryTarget=qprofile(scaledTarget),
 originalNumeratorMultipliers=[qprofile(poly) for poly in scaledTags],
 fullSixOriginalAndActualDenominatorReturns=True,
 bothOrdinaryMonicMultipliersReturnedToRawNVAndLb=True,
 supportDAGLength=len(supportDAG),entireUnknownZetaZeroSetRetained=True,
 noBvSupport=True,noSupportNormInverse=True,statistics=STAT)
if len(coverCoefs)==1:
 say('new_first_NV_named_graph_excluded_by_constant_cover',
  wholeNamedResidueGraphExcluded=True,unpaidZetaFactors=[],
  scope='Fp1009 W/b0/f0 with T+u*sigma=0',
  noWholeWEmptinessClaim=True,noQQEmptyClaim=True,statistics=STAT)
 raise SystemExit(0)

# This is the FIRST factorization of this new terminal parameter cover.
tick();unitFactor,fac=nmod_poly(coverCoefs,PRIME).factor()
factors=[];factorBack=[int(unitFactor)%PRIME]
for phi,exponent in fac:
 co=tr0(phi.coeffs());exponent=int(exponent)
 assert co and co[-1]==1 and exponent>=1
 factors.append((co,exponent));factorBack=mul0(factorBack,p0pow(co,exponent))
assert factorBack==coverCoefs;STAT['factorProductReturns']+=1
factors.sort(key=lambda item:(len(item[0]),tuple(item[0])))
say('new_first_NV_complete_new_zeta_cover_factorization',
 pureZetaCover=up(coverCoefs),
 factors=[{'factor':up(co),'multiplicity':exponent} for co,exponent in factors],
 fullFactorProductReturned=True,allNewZetaZerosRetained=True,statistics=STAT)

absent=[];closed=[];retained=[]
for index,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=phi;CF=K
 phiPoly=zeta_embed(phi)
 forbidden=[]
 for name,atom in supportFactors:
  if not pfromM(atom):
   ordinaryMultiplier=qdiv(atom,phiPoly)
   assert ordinaryMultiplier*phiPoly==atom
   forbidden.append({'name':name,'ordinaryPhiMultiplier':qprofile(ordinaryMultiplier)})
 if forbidden:
  absent.append(index)
  say('new_first_NV_whole_zeta_field_forbidden_by_old_unit',
   fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
   identicallyZeroOldUnits=forbidden,ordinaryOldAtomPhiReturns=True,
   allLambdaAndInverseUValuesForbidden=True,statistics=STAT)
  continue
 fieldQL=pfromR(qLambda);fieldQV=pfromR(qInverse)
 assert fieldQL.get((4,0),K())==1 and fieldQV.get((0,2),K())==1
 fieldSeeds=[pfromM(poly) for poly in intSeeds]
 fieldColumns,fieldSpec=build_columns(fieldQL,fieldQV,fieldSeeds)
 fieldBasis=complete_basis(fieldColumns)
 say('new_first_NV_whole_field_complete_eight_by_thirty_two',
  fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
  environmentDimensionOverK=8,environmentDimensionOverFp=8*(len(phi)-1),
  rankOverK=len(fieldBasis),allThirtyTwoColumnsReturned=True,
  entireLambdaQuarticAndInverseUQuadraticMultiplicityRetained=True,
  statistics=STAT)
 kind,targetF,sol,fieldDAG=choose_target(fieldQL,fieldQV,fieldBasis,fieldColumns)
 if sol is None:
  retained.append(index)
  say('new_first_NV_whole_field_targets_unreturned',
   fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
   testedTargets=['one','old_support_representative_power_eight'],
   retainedEntireField=True,noRootSelected=True,statistics=STAT)
  continue
 tagsF=terminal(fieldQL,fieldQV,fieldSeeds,fieldColumns,fieldSpec,targetF,sol)
 STAT['wholeFieldOriginalReturns']+=1
 # Lift every full K coefficient. Both monic quotient terms were ALREADY
 # transported to raw NV/Lb by terminal(); no free normalizer is discarded.
 targetLift=liftP(targetF);tagLift=[liftP(poly) for poly in tagsF]
 difference=targetLift-sum((tag*num for tag,num in zip(tagLift,origNums)),ZERO)
 phiMultiplier=qdiv(difference,phiPoly)
 assert targetLift==sum((tag*num for tag,num in zip(tagLift,origNums)),ZERO)+phiMultiplier*phiPoly
 STAT['wholeFieldPhiLiftReturns']+=1
 qc(R(targetLift),raw_combo([R(tag*dd) for tag,dd in zip(tagLift,origDens)])+R(phiMultiplier*phiPoly))
 STAT['wholeFieldActualDenominatorReturns']+=1
 closed.append(index)
 say('new_first_NV_whole_field_full_six_original_phi_target_return',
  fieldIndex=index,factor=up(phi),multiplicity=multiplicity,
  targetKind=kind,rankOverK=len(fieldBasis),ordinaryTarget=qprofile(targetLift),
  sixOriginalNumeratorMultipliers=[qprofile(poly) for poly in tagLift],
  phiMultiplier=qprofile(phiMultiplier),supportDAGLength=len(fieldDAG),
  ordinarySixOriginalPlusPhiReturned=True,actualOriginalDenominatorsReturned=True,
  ordinaryQlambdaQinverseReturnedToRawNVLb=True,noSupportNormInverse=True,
  fieldClosedOnlyOnOldSupport=True,statistics=STAT)
say('new_first_NV_predeclared_whole_field_task_finished',
 absentFields=absent,closedFields=closed,retainedFields=retained,
 wholeNamedResidueGraphExcluded=not bool(retained),allZetaFactorsProcessed=True,
 scope='Fp1009 W/b0/f0 with T+u*sigma=0',
 noBvSupport=True,noQQEmptyClaim=True,noWholeWEmptinessClaim=True,
 noOldTargetReplayed=True,statistics=STAT)
