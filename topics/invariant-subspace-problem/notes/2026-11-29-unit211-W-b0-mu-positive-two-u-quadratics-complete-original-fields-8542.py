#!/usr/bin/env python3
"""NEW W/b0 positive-mu valuation boundary, p=1009, AFTER full integrality.
mu=0 in the residue field, hence T=0 and lambda=3/2. The original q2/R6
force A=98u-25 to be a unit, with y=ell/u and k=250/(A*y).
Two NEW u-quadratics encode original W and R6, with their full scales.
Full original N5 becomes ell^2*(25*m*z2star-7*M*ell)/2.
ONE fixed 4-row u projection of the two quadratics; all y factors,
then ONE same-u gcd chain of all THREE original necessary polynomials
in every whole y field. Only previously paid weight supports removed.
No old F18, 372/403 QQ projection, G36, native Gram, scalar replay,
new pivot open set, additional projection, roots or coefficient cache.
Unique first execution: 120 seconds /1 GiB, outer135.
"""
import hashlib,json,math,resource,signal,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_poly
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={k:0 for k in ['qqDivisionReturns','qqOriginalIdentities',
 'baseInverseReturns','FpPolynomialDivisionReturns','FpBezoutReturns',
 'factorProductReturns','fieldInverseReturns','residueRDivisionReturns',
 'residueRBezoutReturns','newProjectionAdjugateCoordinates',
 'sameUOriginalCoordinateReturns','paidDivisorReturns','oldPaidDenominatorChecks','rawRationalOriginalReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','y'),'lex')
up,yp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def qdiv(a,b):
 q,rem=divmod(a,b);assert not rem and q*b==a
 STAT['qqDivisionReturns']+=1;return q
def primitive_integer_pair(n,d):
 data=[Fraction(str(c)) for p in (n,d) for c in p.to_dict().values()]
 den=1
 for c in data:den=math.lcm(den,c.denominator)
 if den!=1:n=n*den;d=d*den
 content=0
 for p in (n,d):
  for c in p.to_dict().values():
   t=Fraction(str(c));assert t.denominator==1
   content=math.gcd(content,abs(t.numerator))
 assert content
 if content!=1:n=qdiv(n,ctx.constant(content));d=qdiv(d,ctx.constant(content))
 if Fraction(str(d.coefficient(0)))<0:n=-n;d=-d
 return n,d
class R:
 def __init__(self,n=0,d=None):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=polynomial(n);d=ONE if d is None else polynomial(d);assert d
  if not n:self.n=ZERO;self.d=ONE;return
  tick();g=n.gcd(d);n=qdiv(n,g);d=qdiv(d,g)
  self.n,self.d=primitive_integer_pair(n,d)
 def __bool__(self):return bool(self.n)
 def __neg__(self):return R(-self.n,self.d)
 def __add__(self,v):
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=qdiv(self.d,g);b=qdiv(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  v=R(v)
  if not self or not v:return R()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return R(qdiv(self.n,g)*qdiv(v.n,h),
           qdiv(self.d,h)*qdiv(v.d,g))
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);assert v
  return self*R(v.d,v.n)
 def __rtruediv__(self,v):return R(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n)
 def __eq__(self,v):
  v=R(v);return self.n*v.d==v.n*self.d

def qc(a,b):
 assert R(a)==R(b);STAT['qqOriginalIdentities']+=1
def qp(p):
 d=[[list(map(int,e)),str(c)] for e,c in sorted(p.to_dict().items())]
 raw=json.dumps(d,separators=(',',':')).encode()
 return {'degrees_u_y':list(map(int,p.degrees())) if p else [-1,-1],
 'totalDegree':int(p.total_degree()) if p else -1,'terms':len(d),
 'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
u,y=R(up),R(yp);e=u-1;A=98*u-25
ell=u*y;k=250/(A*y);Q=e*k;Vbar=u*k+2;delta=1-Q;m=u-ell
M=ell*ell*delta-m*m;bc=M/(4*delta)
T0=2*u-ell*Q-2*u*u;J=2*u*(1-u)+ell*Q
Phi=T0+4*u-4+Q;Ast=4*u*Q-J;theta=u-ell*Q
P02=(2-3*u)*(2*u-ell*Q)-Q*u+2*u**3
lam=R(3)/2;T=R();mu=R();Aval=R(5)/2;Bval=R(7)/2
D=ell*Aval;K3=ell*ell*Bval
Cst=Ast*m*m+J*delta*ell*ell
q2=5*Cst-6*M*ell*Q;R6=M*K3*K3-4*m*m*D**3
rCore=49*M*ell-250*m*m;H=A*ell*Q-250*u*e
W=ell*k*Vbar-u*((k+2)**2-2*e*k)
FR=(2646*u*u+14700*u-6250)*y*y+A*(49*u-500)*y+250*A
FW=4*A*A*y**3-500*A*y*y+(500*A*(3-u)-62500*u)*y+62500
qc(H,0);qc(R6,ell**3*rCore/4)
qc(25*q2+2*u*Q*rCore,M*H)
qc(FR,-A*rCore/(u*u));qc(FW,-A*A*y*y*W/u)
qc(FR,u*u*(2646*y*y+4802*y)+u*(14700*y*y-50225*y+24500)-6250*(y-1)**2)
qc(FW,u*u*(38416*y**3-49000*y)+u*(-19600*y**3-49000*y*y+97000*y)+2500*y**3+12500*y*y-37500*y+62500)
# Exact f-CONSTANT coefficients of the complete original NV identity.
# No physical f=0 is imposed and no original NV term is discarded.
G=lam*P02-(1-u)*T0;Pc=Q*P02*ell-G*T0
ts=-Pc/(bc*Q*Phi);Vs=-G/Q-Pc/(Q*Phi);Ws=T0/2;A1s=2*G/Q
xs=(theta*Vs-m*Ws)/M;ys=(ell*Ws-u*Vs)/M
z1=-ell;z2=2*(ell*xs-m*ys-bc*ts)
Z0=ell*ell*A1s+2*Vs*ell*ell-2*bc*ts*ell*ell
qc(A1s,-2*Vs+2*bc*ts);qc(Z0,0)
N5=2*m*D*(Z0+D*z2)+M*K3*z1
Ncore=25*m*z2-7*M*ell;qc(N5,ell*ell*Ncore/2)
qc(T0,-4*u*e*(49*u+50)/A)
assert FR.d==ONE and FW.d==ONE
rawInputs=[FR.n,FW.n,Ncore.n]
originalRaw=[R6,W,N5]
originalScales=[-4*A/(u*u*ell**3),-A*A*y*y/u,2*R(Ncore.d)/(ell*ell)]
for v,scale,raw in zip(rawInputs,originalScales,originalRaw):qc(R(v),scale*raw)
assert int(FR.n.degrees()[0])==2 and int(FW.n.degrees()[0])==2
# All supports refer to the CURRENT 1009 units, not bare char-zero units.
units=[('u',u),('e',e),('y_equals_ell_over_u',y),('A_forced_by_q2_R6',A),
 ('k',k),('Q',Q),('Vbar',Vbar),('delta',delta),('ell',ell),('m',m),
 ('M',M),('Phi',Phi),('k_plus_four',k+4),('k_plus_two',k+2),('Q_minus_two',Q-2),
 ('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),('two_u_minus_one',2*u-1),('P02',P02)]
PAID=ONE
for _,v in units:PAID*=v.n
seen=set()
def paid_den(v):
 v=R(v);key=str(v.d)
 if key in seen:return
 d=v.d
 while int(d.total_degree())>0:
  tick();g=d.gcd(PAID)
  if int(g.total_degree())==0:break
  d=qdiv(d,g)
 assert d and int(d.total_degree())==0
 c=Fraction(str(d.coefficient(0)));assert c.numerator%PRIME and c.denominator%PRIME
 seen.add(key);STAT['oldPaidDenominatorChecks']+=1
for _,v in units:paid_den(v)
for v in originalRaw+originalScales:paid_den(v)
for v in [FR,FW,Ncore,N5,q2,R6,rCore,W,ts,Vs,xs,ys,z1,z2,1/A,1/y]:paid_den(v)
say('new_mu_positive_original_two_quadratic_chart_and_full_N5',
 residueMu=0,residueLambda='3/2',AForcedBeforeDivision=True,
 originals=['scaled_R6','scaled_original_W','scaled_COMPLETE_N5'],
 ordinaryNumerators=[qp(p) for p in rawInputs],
 fullN5Denominator=qp(Ncore.d),
 rawSourceIdentities='FR=-4*A*R6/(u^2*ell^3); FW=-A^2*y^2*W/u; N5=ell^2*Ncore/2',
 fullN5OriginalSource='2*m*D*ell^2*NV+M*z1_full*Hvalue-2*m*D*z2_full*qvalue-(2*f/(M*Q))*C4',
 noPhysicalFZero=True,noOldF18OrQQProjection=True,statistics=STAT)
def inv0(a):
 a=int(a)%PRIME;assert a
 z=pow(a,PRIME-2,PRIME);assert a*z%PRIME==1
 STAT['baseInverseReturns']+=1;return z
def tr0(a):
 a=[int(x)%PRIME for x in a]
 while a and not a[-1]:a.pop()
 return a
def add0(a,b):
 z=[0]*max(len(a),len(b))
 for i,x in enumerate(a):z[i]=(z[i]+x)%PRIME
 for i,x in enumerate(b):z[i]=(z[i]+x)%PRIME
 return tr0(z)
def sc0(a,b):return tr0([int(b)*x for x in a])
def sub0(a,b):return add0(a,sc0(b,-1))
def mul0(a,b):
 if not a or not b:return []
 tick();z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]=(z[i+j]+x*y)%PRIME
 return tr0(z)
def div0(a,b):
 a=tr0(a);b=tr0(b);assert b;orig=a[:]
 q=[0]*max(0,len(a)-len(b)+1);iv=inv0(b[-1])
 while a and len(a)>=len(b):
  j=len(a)-len(b);c=a[-1]*iv%PRIME;q[j]=c
  a=sub0(a,[0]*j+sc0(b,c))
 q=tr0(q);assert add0(mul0(q,b),a)==orig
 STAT['FpPolynomialDivisionReturns']+=1;return q,a
def xg0(a,b):
 aa,bb=tr0(a),tr0(b);r0,r1=aa[:],bb[:]
 s0,s1=[1],[];t0,t1=[],[1]
 while r1:
  q,r=div0(r0,r1);r0,r1=r1,r
  s0,s1=s1,sub0(s0,mul0(q,s1));t0,t1=t1,sub0(t0,mul0(q,t1))
  assert add0(mul0(s0,aa),mul0(t0,bb))==r0
  STAT['FpBezoutReturns']+=1
 if not r0:return [],[],[]
 iv=inv0(r0[-1]);g,s,t=sc0(r0,iv),sc0(s0,iv),sc0(t0,iv)
 assert add0(mul0(s,aa),mul0(t,bb))==g
 STAT['FpBezoutReturns']+=1;return g,s,t
def pow0(a,n):
 z=[1]
 while n:
  if n&1:z=mul0(z,a)
  n//=2
  if n:a=mul0(a,a)
 return z
class UPoly:
 def __init__(self,v=0):
  self.c=v.c[:] if isinstance(v,UPoly) else tr0(v if isinstance(v,(list,tuple)) else [v])
 def __bool__(self):return bool(self.c)
 def __neg__(self):return UPoly(sc0(self.c,-1))
 def __add__(self,v):return UPoly(add0(self.c,UPoly(v).c))
 __radd__=__add__
 def __sub__(self,v):return self+-UPoly(v)
 def __rsub__(self,v):return UPoly(v)+-self
 def __mul__(self,v):return UPoly(mul0(self.c,UPoly(v).c))
 __rmul__=__mul__
 def __pow__(self,n):return UPoly(pow0(self.c,n))
 def __eq__(self,v):return self.c==UPoly(v).c
def up(a):
 a=UPoly(a);raw=json.dumps(a.c,separators=(',',':')).encode()
 return {'degree':len(a.c)-1,'terms':sum(bool(x) for x in a.c),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}



def qcoef(c):
 c=Fraction(str(c));assert c.denominator%PRIME
 return c.numerator*inv0(c.denominator)%PRIME

def by_u(p):
 out=[]
 for ex,c in p.to_dict().items():
  i,j=map(int,ex)
  while len(out)<=i:out.append(UPoly())
  v=[0]*(j+1);v[j]=qcoef(c);out[i]+=UPoly(v)
 while out and not out[-1]:out.pop()
 return out
def ue(a,b):
 q,r=div0(UPoly(a).c,UPoly(b).c);assert not r
 return UPoly(q)
def det(mat):
 n=len(mat)
 if not n:return UPoly(1)
 a=[row[:] for row in mat];prev=UPoly(1);sign=1
 for j in range(n-1):
  h=next((i for i in range(j,n) if a[i][j]),None)
  if h is None:return UPoly()
  if h!=j:a[h],a[j]=a[j],a[h];sign=-sign
  p=a[j][j]
  for i in range(j+1,n):
   for c in range(j+1,n):a[i][c]=ue(p*a[i][c]-a[i][j]*a[j][c],prev)
   a[i][j]=UPoly()
  prev=p
 return sign*a[-1][-1]
modInputs=[by_u(p) for p in rawInputs]
a,b=modInputs[:2];assert len(a)<=3 and len(b)<=3
a=a+[UPoly()]*(3-len(a));b=b+[UPoly()]*(3-len(b))
mat=[a+[UPoly()],[UPoly()]+a,b+[UPoly()],[UPoly()]+b]
projection=det(mat);cof=[]
for i in range(4):cof.append(((-1)**i)*det([[mat[j][c] for c in range(1,4)] for j in range(4) if j!=i]))
for j in range(4):
 assert sum((cof[i]*mat[i][j] for i in range(4)),UPoly())==(projection if j==0 else UPoly())
 STAT['newProjectionAdjugateCoordinates']+=1
say('new_mu_positive_only_fixed_four_row_original_projection',
 fixedRows=['FR','u*FR','FW','u*FW'],projection=up(projection),
 cofactorProfiles=[up(v) for v in cof],fullFourColumnsReturned=True,
 entireUHeadZerosRetained=True,noPaidProjectionFactorStripped=True,statistics=STAT)
if not projection:
 say('new_mu_positive_zero_projection_whole_y_family_retained',entireNamedBoundaryExcluded=False,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 say('new_mu_positive_nonzero_constant_original_projection',entireNamedBoundaryExcluded=True,statistics=STAT)
 raise SystemExit(0)
un,ff=nmod_poly(projection.c,PRIME).factor();factors=[];product=UPoly(int(un))
for ph,ex in ff:
 coeff=[int(ph[j]) for j in range(int(ph.degree())+1)];ex=int(ex)
 factors.append((coeff,ex));product*=UPoly(coeff)**ex
assert product==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda v:(len(v[0]),tuple(v[0])))
say('new_mu_positive_complete_y_projection_factorization',
 factorProfiles=[{'factor':up(c),'multiplicity':m} for c,m in factors],
 fullProductReturned=True,allYEmbeddingsAndMultiplicitiesRecorded=True,statistics=STAT)
class K:
 mod=None
 def __init__(self,v=0):
  if isinstance(v,K):self.c=v.c[:];return
  a=tr0(v if isinstance(v,(list,tuple)) else [v])
  if self.mod is not None and len(a)>=len(self.mod):a=div0(a,self.mod)[1]
  self.c=a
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
  if len(self.c)==1:z=K(inv0(self.c[0]))
  else:
   gg,s,_=xg0(self.c,self.mod);assert len(gg)==1
   z=K(sc0(s,inv0(gg[0])))
  assert self*z==1;STAT['fieldInverseReturns']+=1;return z
 def __truediv__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return self*K(v).inv()
 def __rtruediv__(self,v):return K(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=K(1);a=self
  while n:
   if n&1:z=z*a
   n//=2
   if n:a=a*a
  return z
 def __eq__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return False
  return self.c==K(v).c
 def coeff(self,j):return self.c[j] if j<len(self.c) else 0
def trim(a):
 a=[K(x) for x in a]
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 z=[K() for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):z[i]+=x
 for i,x in enumerate(b):z[i]+=x
 return trim(z)
def ps(a,c):return trim([x*c for x in a])
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return []
 z=[K() for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return trim(z)
def pd(a,b):
 a=trim(a);b=trim(b);assert b;orig=a[:]
 out=[K() for _ in range(max(0,len(a)-len(b)+1))]
 iv=b[-1].inv()
 while a and len(a)>=len(b):
  j=len(a)-len(b);c=a[-1]*iv;out[j]+=c
  a=pn(a,[K()]*j+ps(b,c))
 out=trim(out);assert pa(pm(out,b),a)==orig
 STAT['residueRDivisionReturns']+=1;return out,a
def px(a,b):
 aa,bb=trim(a),trim(b);r0,r1=aa[:],bb[:]
 s0,s1=[K(1)],[];t0,t1=[],[K(1)]
 while r1:
  q,r=pd(r0,r1);r0,r1=r1,r
  s0,s1=s1,pn(s0,pm(q,s1));t0,t1=t1,pn(t0,pm(q,t1))
  assert pa(pm(s0,aa),pm(t0,bb))==r0
  STAT['residueRBezoutReturns']+=1
 if not r0:return [],[],[]
 iv=r0[-1].inv();g,s,t=ps(r0,iv),ps(s0,iv),ps(t0,iv)
 assert pa(pm(s,aa),pm(t,bb))==g
 STAT['residueRBezoutReturns']+=1;return g,s,t
def kp(a):
 data=[K(x).c for x in trim(a)]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'uDegree':len(data)-1,'yFieldDegree':len(K.mod)-1,
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

def kpow(a,n):
 z=[K(1)]
 while n:
  if n&1:z=pm(z,a)
  n//=2
  if n:a=pm(a,a)
 return z
def combine(tags,values):
 z=[]
 for t,v in zip(tags,values):z=pa(z,pm(t,v))
 return z


def eval_y(p,y):
 z=K()
 for c in reversed(UPoly(p).c):z=z*y+c
 return z
def in_u(p,y):return trim([eval_y(c,y) for c in p])
unitInputs=[(name,by_u(v.n)) for name,v in units]
rawNumInputs=[by_u(v.n) for v in originalRaw]
rawDenInputs=[by_u(v.d) for v in originalRaw]
scaleNumInputs=[by_u(v.n) for v in originalScales]
scaleDenInputs=[by_u(v.d) for v in originalScales]
closed=[];absent=[];retained=[]
for fi,(h,multiplicity) in enumerate(factors):
 tick();K.mod=sc0(h,inv0(h[-1]));yv=K([0,1])
 vals=[in_u(p,yv) for p in modInputs]
 paid=[(name,in_u(p,yv)) for name,p in unitInputs]
 forbidden=[name for name,p in paid if not p]
 if forbidden:
  absent.append(fi)
  say('new_mu_positive_whole_y_field_absent_by_paid_unit',factorIndex=fi,
   yFieldDegree=len(K.mod)-1,projectionMultiplicity=multiplicity,
   identicallyZeroPaidNumerators=forbidden,allYEmbeddingsCovered=True,statistics=STAT)
  continue
 rawNums=[in_u(p,yv) for p in rawNumInputs]
 rawDens=[in_u(p,yv) for p in rawDenInputs]
 scaleNums=[in_u(p,yv) for p in scaleNumInputs]
 scaleDens=[in_u(p,yv) for p in scaleDenInputs]
 for i in range(3):
  assert rawDens[i] and scaleDens[i]
  assert pm(pm(vals[i],scaleDens[i]),rawDens[i])==pm(scaleNums[i],rawNums[i])
  STAT['rawRationalOriginalReturns']+=1
 g=[];tags=[[],[],[]]
 for j,F in enumerate(vals):
  ng,s,t=px(g,F);tags=[pm(s,v) for v in tags];tags[j]=pa(tags[j],t);g=ng
  assert combine(tags,vals)==g
  STAT['sameUOriginalCoordinateReturns']+=1
  say('new_mu_positive_same_u_original_chain_return',factorIndex=fi,inputIndex=j,
   inputLabel=['FR_from_R6','FW_from_W','Ncore_from_complete_N5'][j],
   gcd=kp(g),threeOrdinaryMultipliers=[kp(v) for v in tags],
   fullOrdinarySameUReturn=True,statistics=STAT)
 if not g:
  retained.append({'factor':fi,'wholeUFamily':True})
  say('new_mu_positive_all_three_zero_whole_u_family_retained',factorIndex=fi,
   yFieldDegree=len(K.mod)-1,entireNamedBoundaryExcluded=False,statistics=STAT)
  continue
 Sden=[K(1)];Rden=[K(1)]
 for v in scaleDens:Sden=pm(Sden,v)
 for v in rawDens:Rden=pm(Rden,v)
 originalTarget=pm(g,Sden);originalTags=[]
 for i in range(3):
  other=[K(1)]
  for j in range(3):
   if j!=i:other=pm(other,scaleDens[j])
  originalTags.append(pm(pm(tags[i],scaleNums[i]),other))
 returned=[]
 for i in range(3):
  other=[K(1)]
  for j in range(3):
   if j!=i:other=pm(other,rawDens[j])
  returned=pa(returned,pm(pm(originalTags[i],rawNums[i]),other))
 assert returned==pm(originalTarget,Rden)
 STAT['rawRationalOriginalReturns']+=1
 remainder=g[:];removed=[K(1)];history=[]
 for name,p in paid:
  while len(remainder)>1:
   d,_,_=px(remainder,p)
   if len(d)<=1:break
   qr,rr=pd(remainder,d);qp0,rp0=pd(p,d)
   assert not rr and not rp0 and pm(d,qr)==remainder and pm(d,qp0)==p
   remainder=qr;removed=pm(removed,d)
   history.append({'paidUnit':name,'factorUDegree':len(d)-1})
   STAT['paidDivisorReturns']+=2
 assert pm(removed,remainder)==g and combine(tags,vals)==g
 STAT['sameUOriginalCoordinateReturns']+=1
 if len(remainder)==1:
  closed.append(fi)
  say('new_mu_positive_complete_same_u_original_paid_unit_return',factorIndex=fi,
   yFieldDegree=len(K.mod)-1,projectionMultiplicity=multiplicity,
   ordinaryIdentityTarget=kp(g),threeOrdinaryMultipliers=[kp(v) for v in tags],
   rawOriginalTarget=kp(originalTarget),rawOriginalMultipliers=[kp(v) for v in originalTags],
   actualOriginalDenominatorProduct=kp(Rden),completeRawRationalReturn=True,
   exactPaidDivisorHistory=history,removedPaidProduct=kp(removed),
   residualConstant=kp(remainder),allYAndUEmbeddingsCovered=True,
   oneInPaidLocalizedOriginalIdeal=True,unlocalizedPolynomialOne=(len(g)==1),statistics=STAT)
 else:
  retained.append({'factor':fi,'uGcd':kp(remainder)})
  say('new_mu_positive_complete_unpaid_u_gcd_retained',factorIndex=fi,
   yFieldDegree=len(K.mod)-1,projectionMultiplicity=multiplicity,
   remainingNecessaryU=kp(remainder),ordinaryIdentityTarget=kp(g),
   exactPaidDivisorHistory=history,allRootsRetained=True,statistics=STAT)
say('completed_new_mu_positive_all_y_factors_and_same_u_original_returns',
 absentWholeFields=absent,closedWholeFields=closed,retained=retained,
 entireNamedBoundaryExcluded=(not retained),newFixedProjections=1,
 completeOriginalInputs=3,noOldLambdaThreeHalvesReplay=True,
 noAdditionalProjectionOrPrime=True,noPhysicalFOrGeometryInverse=True,
 pointwiseResidueBoundaryClaimOnly=True,noQQEmptyClaimFromUnboundedCoordinates=True,
 secondsBudget=120,memoryBudgetBytes=1024**3,
 sourceSHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),statistics=STAT)
