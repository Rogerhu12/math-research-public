#!/usr/bin/env python3
"""UNEXECUTED FIRST new true N1 multiplication norm on W/b0/f0 first NV factor.
One fixed 8x8 matrix: all eight basis multiples of the NEW complete raw N1.
No W/E1/EBe/EBo columns, old C102/C63 reconstruction, or old field tail.
The two ordinary triangular quotients always return to raw NV and Lb.
Only if this new norm is nonzero: its FIRST full Fp1009 factorization, then
degree/canonical-SHA inequality with the already certified irreducible C63.
A matching SHA is RETAINED, never used to prove polynomial equality.
No Bv support, no support norm inverse, no alternate N/P target or restart.
One absolute120 seconds/1GiB, outer135. No mathematical execution yet.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={key:0 for key in [
'mpolyDivisionReturns','baseInverseReturns','rationalInputIdentities',
'rhoOriginalIdentities','oldDenominatorChecks','paidGcdLayers',
'coefficientDivisionReturns','coefficientInverseReturns','monicOrdinaryReturns',
'newN1ColumnReturns','newMatrixCoordinateReturns','newDeterminantPivots',
'newOrdinaryNumeratorReturns','newActualDenominatorReturns',
'newPolynomialDenominatorReturns','commonReturns','factorProductReturns']}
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


# Only necessary first-factor inverse-u definitions. No old mean columns or cover is regenerated.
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

# NEW complete polar original. No mean(1), mean row or old mean seed is formed.
E0=tau(vm(rows[0],rows[0]))-2*Kd[0]-2*dSquare[0]+2*F2*dv[0]
ec(E0,0)
def va(v,z):return [a+b for a,b in zip(v,z)]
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

U2=ell*(xx*xx+delta*yy*yy)+2*m*xx*yy
S2=u*(xx*xx+delta*yy*yy)+2*theta*xx*yy
ec(bp*X*X+cp*Y*Y,U2)
ec(bp*pp*X*X+cp*qq*Y*Y,S2)
ec(tau(vm(dv,vm(rows[0],rows[1]))),
   S2-aa*(2*W1-Q*V)-bc*tt*(2*xx+2*delta*yy))
ec(tau(vm(dv,rows[1])),
   -2*u*S+U2-aa*W1-2*bc*tt*xx)
ec(tau(vm(rows[0],DK(rows[1]))),
   -2*S*V2+bc*tt*(2*xx-2*delta*yy-2*aa*Q-u*tt))
polar=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])
compactPolar=4*(S2-u*U2+aa*Q*V-V*T0/2+aa*(u-1)*T0
 +bc*tt*(T0+(2*u-1)*xx-3*delta*yy-aa*Q-u*tt/2))
ec(polar,compactPolar)
N1rho=polar-4*lam*w*P02
assert not N1rho.y
N1=N1rho.x
qc(N1,compactPolar-4*lam*w*P02)
raw=[N1,NV,Lb]
RAWNAMES=['complete_original_N1','complete_original_N4_value','original_b0_Lb']
origNums=[value.n for value in raw]
origDens=[value.d for value in raw]
def raw_combo(tag):return sum((a*b for a,b in zip(tag,raw)),R())

# Denominator evidence uses only the existing original unit graph.
# Bv and mu+2*zeta*v do not occur; no norm of any support is inverted.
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
for value,num,den in zip(raw,origNums,origDens):
 pay_den(den,paidNums);qc(R(num),R(den)*value)
alphaLambda=-sigma/(8*R(origDens[1]))
alphaInverse=1/(4*zeta*u**3*R(origDens[2]))
qc(qLambda,alphaLambda*R(origNums[1]))
qc(qInverse,alphaInverse*R(origNums[2]))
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
for value in [qLambda,qInverse,alphaLambda,alphaInverse]:check_zeta_den(value.d)
say('new_N1_complete_polar_and_original_triangular_recovery',
 originalNames=RAWNAMES,
 originalNumerators=[qprofile(x) for x in origNums],
 originalDenominators=[qprofile(x) for x in origDens],
 completeRawPolarReturned=True,threeCompactTraceIdentitiesReturned=True,
 ordinaryN0P1E0E2E3Returned=True,ordinaryQLambdaQInverseReturned=True,
 noMeanSeedsFormed=True,noBvSupport=True,noOldCoverReconstruction=True,
 noSupportNormInverse=True,statistics=STAT)

def tr0(a):
 a=[int(x)%PRIME for x in a]
 while a and not a[-1]:a.pop()
 return a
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
def integralP(poly):
 assert CF is F;out={}
 for (i,j),value in poly.items():
  assert value.d==FPONE
  for z,cf in enumerate(value.n.coeffs()):
   if int(cf)%PRIME:out[(z,i,j)]=int(cf)%PRIME
 return ctx.from_dict(out)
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

def coefficient_profile(v0):
 assert isinstance(v0,F)
 return {'numerator':up(v0.n.coeffs()),'denominator':up(v0.d.coeffs())}
def pprofile(poly):
 data=[[list(key),up(value.n.coeffs())['sha256'],up(value.d.coeffs())['sha256']]
       for key,value in sorted(poly.items())]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'degrees_lambda_inverse_u':[max((k[0] for k in poly),default=-1),
 max((k[1] for k in poly),default=-1)],'terms':len(poly),
 'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def matrix_profile(matrix):
 # Hash only; do not print or persist reconstructible entry coefficients.
 data=[[[tr0(x.n.coeffs()),tr0(x.d.coeffs())] for x in row] for row in matrix]
 bb=json.dumps(data,separators=(',',':')).encode()
 return {'rows':len(matrix),'columns':len(matrix[0]) if matrix else 0,
         'nonzeroEntries':sum(bool(x) for row in matrix for x in row),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}

# The only new matrix: the eight basis multiples of complete original N1.
qL=pfromR(qLambda);qV=pfromR(qInverse);newSeed=pfromM(origNums[0])
assert qL.get((4,0),F())==1 and qV.get((0,2),F())==1
columns=[];ordinaryColumnQuotients=[]
for i,j in BASIS:
 before=shift(newSeed,i,j)
 rem,QL,QV=normal(before,qL,qV)
 assert pa(pa(pm(QL,qL),pm(QV,qV)),rem)==before
 for cf in rem.values():check_column_den(cf)
 columns.append(vec8(rem));ordinaryColumnQuotients.append((QL,QV))
 STAT['newN1ColumnReturns']+=1
assert len(columns)==8
matrix=[[columns[j][i] for j in range(8)] for i in range(8)]
say('new_complete_N1_eight_basis_multiplication_matrix',
 matrix=matrix_profile(matrix),basisOrder=[list(x) for x in BASIS],
 newSeed=pprofile(newSeed),allEightOrdinaryColumnsReturned=True,
 noOldMeanMatrixOrC63FieldEntered=True,statistics=STAT)

# Fixed 8x8 determinant and first adjugate column. Every division is in
# Fp(zeta) internally; NONE of its pivots becomes an original unit.
aug=[row[:]+[F(1 if i==0 else 0)] for i,row in enumerate(matrix)]
det=F(1);zeroPivot=None
for k0 in range(8):
 tick();chosen=next((i for i in range(k0,8) if aug[i][k0]),None)
 if chosen is None:
  zeroPivot=k0;det=F();break
 if chosen!=k0:
  aug[k0],aug[chosen]=aug[chosen],aug[k0];det=-det
 pivot=aug[k0][k0];det*=pivot;inverse=pivot.inv()
 aug[k0]=[x*inverse for x in aug[k0]]
 assert aug[k0][k0]==1
 for i in range(8):
  if i==k0 or not aug[i][k0]:continue
  c0=aug[i][k0];aug[i]=[a-c0*b for a,b in zip(aug[i],aug[k0])]
  assert not aug[i][k0]
 STAT['newDeterminantPivots']+=1
if not det:
 say('new_N1_eightfold_norm_is_zero',
  zeroPivotColumn=zeroPivot,zeroNorm=True,
  entireOldC63FieldRetained=True,noAlternateTargetAttempted=True,
  noPureZetaCover=True,noBvSupport=True,statistics=STAT)
 raise SystemExit(0)
assert all(aug[i][j]==(1 if i==j else 0) for i in range(8) for j in range(8))
adjugateColumn=[det*aug[j][8] for j in range(8)]
for i in range(8):
 actual=sum((matrix[i][j]*adjugateColumn[j] for j in range(8)),F())
 assert actual==(det if i==0 else 0)
 STAT['newMatrixCoordinateReturns']+=1
for cf in adjugateColumn+[det]:check_column_den(cf)
say('new_N1_nonzero_norm_and_full_first_adjugate_return',
 norm=coefficient_profile(det),
 firstAdjugateColumn=[coefficient_profile(cf) for cf in adjugateColumn],
 allEightMatrixCoordinatesReturned=True,
 onlyOldZetaDenominatorsInActualNormAndAdjugate=True,statistics=STAT)

C={}
for cf,(i,j) in zip(adjugateColumn,BASIS):C=pa(C,shift(const(cf),i,j))
normTarget=const(det)
remainder,QL,QV=normal(pn(pm(newSeed,C),normTarget),qL,qV)
assert not remainder
# N*C-det=QL*qLambda+QV*qInverse. Return BOTH ordinary quotient multipliers.
numeratorTags=[C,ps(pm(QL,pfromR(alphaLambda)),-1),
                ps(pm(QV,pfromR(alphaInverse)),-1)]
check={}
for tag,num in zip(numeratorTags,origNums):check=pa(check,pm(tag,pfromM(num)))
assert check==normTarget
STAT['newOrdinaryNumeratorReturns']+=1

# Form the THREE ACTUAL RAW-ORIGINAL coefficients before simultaneous
# denominator clearing/common cancellation. Only their final denominators count.
actualTagPolys=[pm(tag,pfromM(dd)) for tag,dd in zip(numeratorTags,origDens)]
terminalDen=FPONE
for poly in actualTagPolys+[normTarget]:
 for cf in poly.values():
  check_column_den(cf)
  terminalDen=fdivex(terminalDen,terminalDen.gcd(cf.d))*cf.d
check_zeta_den(zeta_embed(terminalDen.coeffs()))
actualTags=[integralP(ps(poly,F(terminalDen))) for poly in actualTagPolys]
targetPoly=integralP(ps(normTarget,F(terminalDen)))
pure_zeta_coefficients(targetPoly)
qc(R(targetPoly),raw_combo([R(x) for x in actualTags]))
STAT['newActualDenominatorReturns']+=1
common=targetPoly
for poly in actualTags:
 tick();common=common.gcd(poly)
assert common
pure_zeta_coefficients(common)
actualTags=[qdiv(poly,common) for poly in actualTags]
targetPoly=qdiv(targetPoly,common)
qc(R(targetPoly),raw_combo([R(x) for x in actualTags]))
STAT['commonReturns']+=1
STAT['newActualDenominatorReturns']+=1

# A final ordinary polynomial identity, including every ACTUAL original
# denominator. This is not a quotient-ring or rational-only certificate.
denProduct=ONE
for dd in origDens:denProduct*=dd
ordinaryNumTags=[tag*qdiv(denProduct,dd) for tag,dd in zip(actualTags,origDens)]
assert targetPoly*denProduct==sum((tag*num for tag,num in zip(ordinaryNumTags,origNums)),ZERO)
STAT['newPolynomialDenominatorReturns']+=1
cover=nmod_poly(pure_zeta_coefficients(targetPoly),PRIME);assert cover
removed=FPONE;removedLayers=0;zetaUnivariate=nmod_poly([0,1],PRIME)
while True:
 tick();gg=cover.gcd(zetaUnivariate)
 if int(gg.degree())==0:break
 cover=fdivex(cover,gg);removed*=gg;removedLayers+=1
assert cover*removed==nmod_poly(pure_zeta_coefficients(targetPoly),PRIME)
check_zeta_den(zeta_embed(removed.coeffs()))
coverCoefs=tr0(cover.coeffs())
say('new_N1_norm_three_complete_originals_pure_zeta_support',
 rawNorm=coefficient_profile(det),terminalPureZetaDenominator=up(terminalDen.coeffs()),
 simultaneousActualCommon=qprofile(common),
 ordinaryPureZetaTarget=qprofile(targetPoly),removedOldZeta=up(removed.coeffs()),
 removedOldZetaGcdLayers=removedLayers,normalizedNewSupport=up(coverCoefs),
 threeActualRawMultipliers=[qprofile(x) for x in actualTags],
 threeOrdinaryNumeratorMultipliers=[qprofile(x) for x in ordinaryNumTags],
 ordinaryAllOriginalDenominatorsTarget=qprofile(targetPoly*denProduct),
 fullThreeOriginalAndOrdinaryDenominatorReturns=True,
 bothOrdinaryTriangularQuotientsReturnedToRawNVLb=True,
 noGaussianPivotPaid=True,noBvSupport=True,noSupportNormInverse=True,
 allUnpaidNewZetaZerosRetained=True,statistics=STAT)

OLD_C63={'degree':63,'multiplicity':1,'terms':64,'bytes':252,
 'sha256':'d833dd23363a57fb25c36bf1ec3011ea96a46ad090c436c27302ffa756ba92f0'}
OLD_C63_FORMAL='R150-appendix-unit211-W-b0-f-zero-first-NV-factor-C63-original-cover-and-504-parameter-length.md'
if len(coverCoefs)==1:
 say('new_N1_norm_constant_support_original_exclusion',
  newNormSupportIsConstant=True,
  wholeNamedFirstFactorExcludedByNewOriginalIdentity=True,
  scope='Fp1009 W/b0/f0 with T+u*sigma=0',
  noOldC63CoefficientsLoaded=True,noQQEmptinessClaim=True,
  noWholeWEmptinessClaim=True,statistics=STAT)
 raise SystemExit(0)

# FIRST factorization of THIS new N1 support, no old parameter regeneration.
tick();unitFactor,fac=nmod_poly(coverCoefs,PRIME).factor()
factorBack=nmod_poly([int(unitFactor)%PRIME],PRIME);factors=[]
for phi,exponent in fac:
 tick();co=tr0(phi.coeffs());exponent=int(exponent)
 assert co and co[-1]==1 and exponent>=1
 factorBack*=phi**exponent
 factors.append((co,exponent))
assert tr0(factorBack.coeffs())==coverCoefs
STAT['factorProductReturns']+=1
factors.sort(key=lambda pair:(len(pair[0]),tuple(pair[0])))
profiles=[{'factor':up(co),'multiplicity':exponent} for co,exponent in factors]
possibleMatches=[]
for index,item in enumerate(profiles):
 pp0=item['factor']
 if pp0['degree']==OLD_C63['degree'] and pp0['sha256']==OLD_C63['sha256']:
  possibleMatches.append(index)
say('new_N1_support_complete_factorization_and_old_C63_comparison',
 newSupport=up(coverCoefs),completeNewFactors=profiles,
 fullNewFactorProductReturned=True,oldEstablishedC63Profile=OLD_C63,
 oldEstablishedC63Formal=OLD_C63_FORMAL,
 comparison='degree_or_canonical_SHA_inequality_proves_distinct; equality_is_retained',
 possibleCommonFactorIndices=possibleMatches,
 coprimeToEstablishedIrreducibleC63=not bool(possibleMatches),
 entireOldC63RetainedIfPossibleMatch=bool(possibleMatches),
 namedFirstFactorExclusionIsLogicalConsequence=not bool(possibleMatches),
 noOldC63CoefficientsLoadedOrRegenerated=True,
 noOldMeanColumnsOrFrozenFieldTailEntered=True,
 noNewComputedUnitCertificateAgainstC63Claim=True,
 noBvSupport=True,noSupportNormInverse=True,
 scope='Fp1009 W/b0/f0 with T+u*sigma=0',
 noQQEmptinessClaim=True,noWholeWEmptinessClaim=True,statistics=STAT)
