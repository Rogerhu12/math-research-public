#!/usr/bin/env python3
"""NEW W/b0 entire D-positive residue chart, fixed p=1009.
All normalized original coordinates are now integral; P02 and the paid
weights are units. D=0 forces sigma=0 at a residue point, without a
physical rank assumption. Original D/K/q2/b0 identities give the entire
single-mu parameterization below. Only its original W weight numerator
is factored, once, over Fp. Every whole field is visited, no mu or rho
root is selected. In each allowed field, the same f and actual dual
Gram define all twelve original polynomials. Fixed-order same-f gcd
returns all twelve ordinary coefficients, or retains its entire gcd.
No old projection/norm target, no second projection, no QQ emptiness.
120 seconds /1 GiB, absolute clock, zero source dependencies.
"""
import hashlib,json,math,resource,signal,time
from fractions import Fraction
from flint import fmpq_mpoly_ctx,nmod_poly
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={k:0 for k in ['qqDivisionReturns','qqOriginalIdentities',
 'baseInverseReturns','FpPolynomialDivisionReturns','FpBezoutReturns',
 'factorProductReturns','fieldInverseReturns','residueRDivisionReturns',
 'residueRBezoutReturns','rawOriginalReturns','sameFOriginalReturns',
 'finalOriginalReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('mu',),'lex')
mp,=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
def qprofile(p):
 p=polynomial(p)
 data=[[list(map(int,ex)),str(c)] for ex,c in sorted(p.to_dict().items())]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'zero':not bool(p),'degrees_mu':list(map(int,p.degrees())) if p else [-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

mu=R(mp)
A2=(mu*mu+4*mu+5)/2
B3=(mu**3+6*mu*mu+12*mu+7)/2
ell=A2**3/B3**2;T=A2*A2/B3;kap=A2*A2/(mu*B3)
u=-A2*(2*mu+3)/(mu*B3);e=u-1
L=(4*u-ell)*T-u*ell*mu
Q=-2*u*e*T/L;k=Q/e;Vbar=u*k+2;delta=1-Q
m=u-ell;M=delta*ell*ell-m*m
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
lam=(mu+3)/2
W=ell*k*Vbar-u*((k+2)**2-2*e*k)
D=ell*A2-T*T;Kv=ell*ell*B3-3*ell*A2*T+2*T**3
Cst=Ast*m*m+J*delta*ell*ell
q2=2*Cst*A2+2*M*ell*Q*(3-4*lam)-8*u*Q*delta*ell*T*T
qc(D,0);qc(Kv,0);qc(Ast*T-u*Q*ell*mu,0);qc(q2,0)
qc(Q*L,-2*u*e*T);qc(T,kap*mu)
qc(Ast*A2+ell*Q*(2*mu+3),0)
say('new_D_zero_entire_mu_parameter_from_D_K_q2_b0',
    rawNecessaryW=qprofile(W.n),originalWDenominator=qprofile(W.d),
    parameterProfiles={name:{'num':qprofile(v.n),'den':qprofile(v.d)}
       for name,v in [('u',u),('ell',ell),('T',T),('kappa',kap),
                      ('Q',Q),('L',L)]},
    noDInverse=True,noNewPhysicalRankAssumption=True,
    allSevenOriginalParameterIdentitiesReturned=True,statistics=STAT)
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
def tofp(p):
 out=[]
 for ex,co in p.to_dict().items():
  j=int(ex[0])
  if len(out)<=j:out.extend([0]*(j+1-len(out)))
  out[j]=qcoef(co)
 return tr0(out)
projection=UPoly(tofp(W.n));projectionDen=UPoly(tofp(W.d))
assert projectionDen
say('new_D_zero_only_original_W_univariate_input',
    projection=up(projection),denominator=up(projectionDen),
    noPaidFactorStripped=True,noAdditionalProjection=True,statistics=STAT)
if not projection:
 say('new_D_zero_original_W_zero_entire_chart_retained',
     entireNamedChartExcluded=False,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 say('new_D_zero_original_W_constant_entire_chart_excluded',
     entireNamedChartExcluded=True,statistics=STAT)
 raise SystemExit(0)
un,ffac=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(un))
for ph,exponent in ffac:
 coeff=[int(ph[j]) for j in range(int(ph.degree())+1)]
 exponent=int(exponent);factors.append((coeff,exponent))
 back*=UPoly(coeff)**exponent
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_D_zero_complete_original_W_factorization',
    factors=[{'factor':up(c),'multiplicity':a} for c,a in factors],
    fullFactorProductReturned=True,allMuEmbeddingsRetained=True,
    noQQFactorOrLengthClaim=True,statistics=STAT)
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
 assert r0
 iv=r0[-1].inv();g,s,t=ps(r0,iv),ps(s0,iv),ps(t0,iv)
 assert pa(pm(s,aa),pm(t,bb))==g
 STAT['residueRBezoutReturns']+=1;return g,s,t
def kp(a):
 data=[K(x).c for x in trim(a)]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'fDegree':len(data)-1,'muFieldDegree':len(K.mod)-1,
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

class P:
 def __init__(self,v=0):
  if isinstance(v,P):self.c=v.c[:]
  elif isinstance(v,(list,tuple)):self.c=trim(v)
  else:self.c=trim([K(v)])
 def __bool__(self):return bool(self.c)
 def __neg__(self):return P(ps(self.c,-1))
 def __add__(self,v):
  if not isinstance(v,(P,K,int,list,tuple)):return NotImplemented
  return P(pa(self.c,P(v).c))
 __radd__=__add__
 def __sub__(self,v):
  if not isinstance(v,(P,K,int,list,tuple)):return NotImplemented
  return self+-P(v)
 def __rsub__(self,v):return P(v)+-self
 def __mul__(self,v):
  if not isinstance(v,(P,K,int,list,tuple)):return NotImplemented
  return P(pm(self.c,P(v).c))
 __rmul__=__mul__
 def __truediv__(self,v):
  if not isinstance(v,(P,K,int,list,tuple)):return NotImplemented
  v=P(v);assert len(v.c)==1
  return P(ps(self.c,v.c[0].inv()))
 def __rtruediv__(self,v):
  assert len(self.c)==1
  return P(v)/self.c[0]
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return P(kpow(self.c,n))
 def __eq__(self,v):
  if not isinstance(v,(P,K,int,list,tuple)):return False
  return self.c==P(v).c
 def degree(self):return len(self.c)-1
def pp(v):return kp(P(v).c)
def check(a,b):
 assert P(a)==P(b);STAT['rawOriginalReturns']+=1
class Rho:
 delta=None
 def __init__(self,a=0,b=0):
  if isinstance(a,Rho):self.a=a.a;self.b=a.b
  else:self.a=P(a);self.b=P(b)
 def __bool__(self):return bool(self.a) or bool(self.b)
 def __neg__(self):return Rho(-self.a,-self.b)
 def __add__(self,v):
  v=Rho(v);return Rho(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __sub__(self,v):return self+-Rho(v)
 def __rsub__(self,v):return Rho(v)+-self
 def __mul__(self,v):
  v=Rho(v)
  return Rho(self.a*v.a+self.delta*self.b*v.b,
             self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=Rho(v);assert not v.b and len(v.a.c)==1
  return Rho(self.a/v.a,self.b/v.a)
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=Rho(1);a=self
  while n:
   if n&1:z=z*a
   n//=2
   if n:a=a*a
  return z
 def __eq__(self,v):
  v=Rho(v);return self.a==v.a and self.b==v.b
 def conjugate(self):return Rho(self.a,-self.b)
def rc(a,b):
 assert Rho(a)==Rho(b);STAT['rawOriginalReturns']+=1
def real(a):
 a=Rho(a);assert not a.b;return a.a
def evalfp(p,x):
 z=K()
 for c in reversed(UPoly(p).c):z=z*x+c
 return z

closed=[];absent=[];retained=[]
for fi,(phi,exponent) in enumerate(factors):
 tick();K.mod=sc0(phi,inv0(phi[-1]));mu=K([0,1])
 A2=(mu*mu+4*mu+5)/2
 B3=(mu**3+6*mu*mu+12*mu+7)/2
 early=[name for name,v in [('mu_forced_by_D',mu),
          ('A2_forced_by_D',A2),('B3_forced_by_K',B3),
          ('2mu_plus_3_forced_by_q2',2*mu+3)] if not v]
 if early:
  absent.append(fi)
  say('new_D_zero_whole_mu_field_absent_by_original_forced_unit',
      factor=fi,fieldDegree=len(K.mod)-1,projectionMultiplicity=exponent,
      originalForcedUnits=early,allEmbeddingsCovered=True)
  continue
 ell=A2**3/B3**2;T=A2*A2/B3;kap=A2*A2/(mu*B3)
 u=-A2*(2*mu+3)/(mu*B3);e=u-1
 if not e:
  absent.append(fi)
  say('new_D_zero_whole_mu_field_absent_by_old_e_unit',
      factor=fi,fieldDegree=len(K.mod)-1,projectionMultiplicity=exponent,
      allEmbeddingsCovered=True)
  continue
 L=(4*u-ell)*T-u*ell*mu
 if not L:
  absent.append(fi)
  say('new_D_zero_whole_mu_field_absent_by_b0_original_L_unit',
      factor=fi,fieldDegree=len(K.mod)-1,projectionMultiplicity=exponent,
      source='Q*L=-2*u*e*T and the right side is a unit',
      allEmbeddingsCovered=True)
  continue
 Q=-2*u*e*T/L;k=Q/e;Vbar=u*k+2;delta=1-Q
 m=u-ell;M=delta*ell*ell-m*m
 J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
 T0=2*u-ell*Q-2*u*u;Phi=T0+4*u-4+Q
 P02=(2-3*u)*(2*u-ell*Q)-Q*u+2*u**3
 supports=[('e',e),('k',k),('u',u),('Q',Q),('delta',delta),
   ('Vbar',Vbar),('ell',ell),('M',M),('m',m),('k_plus_two',k+2),
   ('Q_minus_two',Q-2),('Phi',Phi),('k_plus_four',k+4),
   ('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),('two_u_minus_one',2*u-1),
   ('P02_after_whole_mu_integrality',P02)]
 zero=[name for name,v in supports if not v]
 if zero:
  absent.append(fi)
  say('new_D_zero_whole_mu_field_absent_by_old_integral_weight_units',
      factor=fi,fieldDegree=len(K.mod)-1,projectionMultiplicity=exponent,
      zeroUnits=zero,allEmbeddingsCovered=True)
  continue
 for _,v in supports:assert v*v.inv()==1
 assert evalfp(projectionDen,mu)
 assert not evalfp(projection,mu)
 assert ell*k*Vbar==u*((k+2)**2-2*e*k)
 assert kap==u*Q*ell/Ast and T==kap*mu
 lam=(mu+3)/2;w=lam-1-T;aw=1-ell;bc=M/(4*delta)
 assert ell*A2-T*T==0
 assert ell*ell*B3-3*ell*A2*T+2*T**3==0
 Cst=Ast*m*m+J*delta*ell*ell
 q2=P(2*Cst*A2+2*M*ell*Q*(3-4*lam)-8*u*Q*delta*ell*T*T)
 assert not q2
 Rho.delta=delta;rho=Rho(0,1)
 p=1+rho;q=1-rho
 b=(Rho(ell)+m*rho/delta)/2
 c=(Rho(ell)-m*rho/delta)/2
 rc(rho*rho,delta);rc(b*c,bc);rc(b*p+c*q,u);rc(b+c,ell)
 f=Rho(P([0,1]))
 G=lam*P02-(1-u)*T0;Pf=T0*(J-Q)
 Pc=Q*P02*(ell+T)-G*T0
 tt=-(Pf*f+Pc)/(bc*Q*Phi)
 V=(J*f+bc*Q*tt-G)/Q;W1=2*u*f+T0/2
 X=(W1-q*V)*c*rho/(2*bc*delta)
 Y=(p*V-W1)*b*rho/(2*bc*delta)
 A1=2*f-2*V+2*bc*tt
 rs=X-aw*p-c*tt;sc=Y-aw*q-b*tt
 rc(b*(p-q)*X,W1-q*V);rc(c*(p-q)*Y,p*V-W1)
 rawrows=[[Rho(),Rho(),p,q],[Rho(),A1,rs,sc],
          [p,rs,Rho(),tt],[q,sc,tt,Rho()]]
 one=[Rho(1),Rho(),Rho(1),Rho(1)]
 def va(x,y):return [x[i]+y[i] for i in range(4)]
 def vs(c0,v):return [c0*x for x in v]
 def vm(x,y):return [x[0]*y[0],x[0]*y[1]+x[1]*y[0],
                     x[2]*y[2],x[3]*y[3]]
 def trc(x):return aw*x[0]+x[1]+b*x[2]+c*x[3]
 def DK(v):return [trc(vm(row,v)) for row in rawrows]
 dv=DK(one);F2=trc(dv);Kd=DK(dv)
 def N4(v):
  vv=vm(v,v);tv=trc(v)
  return (2*trc(vm(dv,vv))-F2*trc(vv)-4*tv*trc(vm(dv,v))
          +2*F2*tv*tv+trc(vm(v,DK(v))))
 def P2(v):
  z=va(v,vs(-trc(v),one));return trc(vm(vm(z,z),z))
 def mean(j):
  sq=2*trc(vm(rawrows[0],rawrows[1])) if j==1 else trc(vm(rawrows[j],rawrows[j]))
  return sq-2*Kd[j]-2*vm(dv,dv)[j]+2*F2*dv[j]
 rc(F2,2*f);rc(dv[0],u);rc(dv[1],2*f-V-aw*u)
 rc(dv[2],X);rc(dv[3],Y);rc(mean(0),0)
 rc(P2(rawrows[0]),P02);rc(N4(rawrows[0]),2*lam*P02)
 v0=va(rawrows[0],vs(-u,one));v1=va(rawrows[1],vs(-trc(rawrows[1]),one))
 rc(3*trc(vm(vm(v0,v0),v1)),3*w*P02)
 hv=Rho(1+T/ell);kv=hv
 vphys=[Rho(1),Rho(w),hv,kv]
 E2=real(b*(hv-1)**2+c*(kv-1)**2-A2)
 E3=real(b*(hv-1)**3+c*(kv-1)**3-B3)
 rc(trc(vphys),lam);check(E2,0);check(E3,0)
 E1=real(mean(1));EB=mean(2);EC=mean(3);rc(EC,EB.conjugate())
 N1=real(N4(va(rawrows[0],rawrows[1]))-N4(rawrows[0])-N4(rawrows[1])-4*lam*w*P02)
 NB=N4(rawrows[2])-2*lam*P02*hv*hv
 NC=N4(rawrows[3])-2*lam*P02*kv*kv
 PB=P2(rawrows[2])-P02*hv**3
 PC=P2(rawrows[3])-P02*kv**3
 NV=real(N4(vphys))
 rc(NC,NB.conjugate());rc(PC,PB.conjugate())
 originals=[q2,E2,E3,E1,EB.a,EB.b,N1,NB.a,NB.b,PB.a,PB.b,NV]
 labels=['original_q2','complete_centered_E2','complete_centered_E3',
         'true_dual_E1','complete_EB_even','complete_EB_odd',
         'complete_N1','complete_NB_even','complete_NB_odd',
         'complete_PB_even','complete_PB_odd','complete_NV']
 say('new_D_zero_whole_mu_field_true_same_f_originals',
     factor=fi,fieldDegree=len(K.mod)-1,projectionMultiplicity=exponent,
     originalNames=labels,profiles=[pp(v) for v in originals],
     sigmaResidueZeroFromOriginalSquare=True,
     noRhoRootChosen=True,allOriginalValueCollisionsKept=True,statistics=STAT)
 g=P();tags=[P() for _ in originals];used=[]
 for oi,orig in enumerate(originals):
  if not orig:continue
  if not g:
   lc=orig.c[-1];g=orig/lc;tags[oi]=P(lc.inv())
  else:
   gg,aa,bb=px(g.c,orig.c);g=P(gg)
   tags=[P(aa)*v for v in tags];tags[oi]+=P(bb)
  assert sum((tags[j]*originals[j] for j in range(12)),P())==g
  STAT['sameFOriginalReturns']+=1;used.append(oi)
  if g.degree()==0:break
 assert sum((tags[j]*originals[j] for j in range(12)),P())==g
 if g==1:
  closed.append(fi);STAT['finalOriginalReturns']+=1
  stage='new_D_zero_whole_mu_field_complete_twelve_original_unit'
 else:
  retained.append(fi);stage='new_D_zero_whole_mu_field_full_same_f_gcd_retained'
 say(stage,factor=fi,fieldDegree=len(K.mod)-1,
     projectionMultiplicity=exponent,fullGcd=pp(g),usedOriginalIndices=used,
     finalTwelveMultipliers=[pp(v) for v in tags],
     ordinaryKfIdentityReturned=True,allMuEmbeddingsCovered=True,
     allFMultiplicityRetained=True,noPhysicalRankInverse=True,statistics=STAT)
say('new_D_zero_entire_original_residue_input_complete',
    factorCount=len(factors),absentFields=absent,closedFields=closed,
    retainedFields=retained,entireNamedResidueChartExcluded=not retained,
    noGeneralWEmptinessClaim=True,noOldMathematicalTargetReplayed=True,
    statistics=STAT)
