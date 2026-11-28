#!/usr/bin/env python3
"""NEW W/b0 general mu-pole remaining (z,r) chart, p=1009.
QQ[z,r] is used only for new original parameter definitions and returned
scales. kappa=(4-z^2)/6, ell=kappa(z+2), r=m; z itself is NOT inverted.
A=kappa*Astar-u*Q*ell, W=the original W weight relation, H=the complete
mu^5 coefficient of the original N5. In particular ALL P02=0 stays.
Only old paid pure-z factors are removed from these three inputs.
The only projection is the NEW fixed 3+5 A/W Sylvester, with every one
of its eight original coefficient coordinates returned. Complete Fp
factorization; every whole K_phi, no chosen r root, joint actual A/W/H
gcd, then ONLY old paid support saturation with an ordinary three-source
S^a return. No second N5 resultant, no QQ-generic emptiness inference.
120 seconds /1GiB, zero execution dependencies. Metadata/SHA only.
"""
import hashlib,json,math,resource,signal,time
from fractions import Fraction
from flint import fmpq_mpoly_ctx,nmod_poly
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={'qqDivisionReturns':0,'qqOriginalIdentities':0,
      'paidDenominatorProducts':0,'pureZPaidRemovals':0,
      'baseInverseReturns':0,'FpPolynomialDivisionReturns':0,
      'FpBezoutReturns':0,'BareissDivisionReturns':0,
      'projectionCoordinates':0,'factorProductReturns':0,
      'fieldInverseReturns':0,'residueRDivisionReturns':0,
      'residueRBezoutReturns':0,'sameRThreeSourceReturns':0,
      'supportSaturationReturns':0,'ordinaryRawNumeratorReturns':0,
      'rationalDenominatorReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('z','r'),'lex')
zp,rp=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
 return {'zero':not bool(p),'degrees_z_r':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def rdegree(p):return max((int(ex[1]) for ex in p.to_dict()),default=-1)
z,r=R(zp),R(rp)
kap=(4-z*z)/6;ell=kap*(z+2);d=kap*(z+1)*(z+2)/6
m=r;delta=r*r/(2*kap**3);Q=1-delta;u=ell+r;e=u-1
k=Q/e;Vbar=u*k+2
M=delta*ell*ell-r*r;bc=M/(4*delta)
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
T0=2*u-ell*Q-2*u*u;Phi=T0+4*u-4+Q
P02=(2-3*u)*(2*u-ell*Q)-Q*u+2*u**3
K3=ell*ell/2-3*ell*kap/2+2*kap**3
A=kap*Ast-u*Q*ell
W=ell*Q*(u*Q+2*e)-u*((Q+2*e)**2-2*Q*e*e)
Pc1=P02*(Q*kap-T0/2)
t1=-Pc1/(bc*Q*Phi)
V1=-P02/(2*Q)-Pc1/(Q*Phi)
y1=-u*V1/M
Z3=2*(kap-ell)*kap*V1+2*bc*t1*kap*kap
z21=-P02/Q-4*m*y1
z12=2*(ell-2*kap)*y1+m*kap*t1/delta
H=2*m*d*(Z3+d*z21)+M*K3*z12
F=m*Phi*(z+2)-kap*(u+2*m)*(Q*(2*kap+1)+4*e)
Cst=Ast*m*m+J*delta*ell*ell
qhead=Cst-8*u*Q*delta*ell*kap*kap
Rhead=M*K3*K3-4*m*m*d**3
qc(d,ell/2-kap*kap);qc(M,8*delta*kap*d);qc(K3,kap*d)
qc(ell*ell-4*ell*kap+6*kap**3,0)
qc(qhead,-8*delta*d*A);qc(Rhead,0)
qc(W,e*e*(ell*k*Vbar-u*((k+2)**2-2*e*k)))
qc(H,d*P02*kap*(1-z)*F/(Q*Phi))
qc(V1,-P02*(Q*(2*kap+1)+4*e)/(2*Q*Phi))
qc(bc*t1,V1+P02/(2*Q))
Alead=ctx.from_dict({(int(ex[0]),0):co for ex,co in A.n.to_dict().items() if int(ex[1])==3})
assert rdegree(A.d)==0
qc(R(Alead,A.d),(z-2)/(2*kap*kap))
raw=[A,W,H];rawnames=['original_kappa_binding_A','original_W_weight_relation',
                     'complete_original_N5_mu5_H']
assert rdegree(A.n)==3 and rdegree(W.n)<=5 and rdegree(H.n)<=6
say('new_mu_pole_z_r_QQ_original_parameter_definitions',
    prime=PRIME,rawNames=rawnames,
    numerators=[qprofile(v.n) for v in raw],
    denominators=[qprofile(v.d) for v in raw],
    rCapacity=[3,5,6],fullN5LeadingCoefficientReturned=True,
    HFullP02FactorKept=True,noZOrP02Inverse=True,
    qheadIsMinusEightDelta_d_A=True,RheadIdenticallyZero=True,
    statistics=STAT)

purez=[('z_minus_two',zp-2),('z_plus_two',zp+2),
       ('z_minus_one',zp-1),('z_plus_one',zp+1)]
atoms=[(lab,R(p)) for lab,p in purez]+[
 ('m_equals_r',r),('e',e),('k',k),('u',u),('Q',Q),
 ('delta',delta),('Vbar',Vbar),('ell',ell),('M',M),
 ('old_k_plus_two',k+2),('old_Q_minus_two',Q-2),
 ('Phi',Phi),('old_k_plus_four',k+4),('T0',T0),('Astar',Ast)]
# Every unit atom's actual denominator is first paid using only the
# basic pure-z units and the numerator of e, whose own denominator is
# pure-z. This avoids a circular declaration of arbitrary numerators.
foundations=purez+[('numerator_of_e_already_pure_z_denominator',e.n)]
denkeys=set()
def pay_den(pp,supports):
 assert pp
 key=(str(pp),tuple(name for name,_ in supports))
 if key in denkeys:return
 before=pp;removed=ONE
 for _,atom in supports:
  assert atom
  while True:
   gg=pp.gcd(atom)
   if int(gg.total_degree())==0:break
   pp=qdiv(pp,gg);removed*=gg
   STAT['paidDenominatorProducts']+=1
 assert int(pp.total_degree())==0 and removed*pp==before
 c=Fraction(str(pp.coefficient(0)))
 if c.numerator%PRIME==0 or c.denominator%PRIME==0:
  say('new_mu_pole_integral_parameter_unavailable_retained',
      reason='A required numerical denominator/support scalar is not a 1009 unit',
      profile=qprofile(before),entireNamedChartRetained=True)
  raise SystemExit(0)
 denkeys.add(key)
pay_den(e.d,purez)
for _,atom in atoms:pay_den(atom.d,foundations)
paidnums=[(name,atom.n) for name,atom in atoms]
allparams=[kap,ell,d,delta,Q,u,e,k,Vbar,M,bc,J,Ast,T0,Phi,P02,
           Pc1,t1,V1,y1,Z3,z21,z12,F]+raw
for val in allparams:pay_den(val.d,paidnums)
normalized=[];removed=[]
for i,val in enumerate(raw):
 pp=val.n;unit=ONE;hist=[]
 for label,atom in purez:
  n=0
  while pp:
   gg=pp.gcd(atom)
   if int(gg.total_degree())==0:break
   pp=qdiv(pp,gg);unit*=gg;n+=1
   STAT['pureZPaidRemovals']+=1
  if n:hist.append({'paidPureZ':label,'gcdLayers':n})
 assert pp*unit==val.n and rdegree(unit)==0
 pay_den(unit,purez)
 qc(R(pp),R(val.d,unit)*val)
 normalized.append(pp);removed.append(unit)
 say('new_mu_pole_only_paid_pure_z_input_normalization',
     input=i,label=rawnames[i],polynomial=qprofile(pp),
     removed=qprofile(unit),gcdLayers=hist,
     actualRationalScale={'numerator':qprofile(val.d),'denominator':qprofile(unit)},
     completeQQOriginalScaleReturned=True,
     noRContentOrP02FactorRemoved=True,statistics=STAT)
assert rdegree(normalized[0])==3 and rdegree(normalized[1])<=5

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


def qcoef_mod(c):
 c=Fraction(str(c))
 if c.denominator%PRIME==0:
  say('new_mu_pole_modular_parameter_unavailable_retained',
      reason='A QQ parameter coefficient is not 1009-integral',
      entireNamedChartRetained=True)
  raise SystemExit(0)
 return (c.numerator%PRIME)*inv0(c.denominator)%PRIME
def fp_rows(p):
 out=[UPoly() for _ in range(rdegree(p)+1)]
 for (iz,ir),co in p.to_dict().items():
  iz=int(iz);ir=int(ir);cc=qcoef_mod(co)
  row=out[ir].c[:]
  if len(row)<=iz:row.extend([0]*(iz+1-len(row)))
  row[iz]=(row[iz]+cc)%PRIME;out[ir]=UPoly(row)
 while out and not out[-1]:out.pop()
 return out
normrows=[fp_rows(p) for p in normalized]
rawnumrows=[fp_rows(v.n) for v in raw]
rawdenrows=[fp_rows(v.d) for v in raw]
removedrows=[fp_rows(p) for p in removed]
paidrows=[(lab,fp_rows(atom.n)) for lab,atom in atoms]
assert len(normrows[0])==4 and len(normrows[1])<=6
capacities=[3,5];matrix=[]
for co,capacity,number in [(normrows[0],3,5),(normrows[1],5,3)]:
 padded=co+[UPoly()]*(capacity+1-len(co))
 for j in range(number):
  matrix.append([UPoly()]*j+padded+[UPoly()]*(8-j-len(padded)))
assert len(matrix)==8 and all(len(row)==8 for row in matrix)

def exdiv(a,b):
 q,r=div0(a.c,b.c);assert not r and UPoly(q)*b==a
 STAT['BareissDivisionReturns']+=1;return UPoly(q)
def det(C):
 n=len(C)
 if not n:return UPoly(1)
 A=[r[:] for r in C];den=UPoly(1);sg=1
 for j in range(n-1):
  pivot=next((i for i in range(j,n) if A[i][j]),None)
  if pivot is None:return UPoly()
  if pivot!=j:A[pivot],A[j]=A[j],A[pivot];sg=-sg
  pv=A[j][j]
  for i in range(j+1,n):
   for k in range(j+1,n):
    num=pv*A[i][k]-A[i][j]*A[j][k]
    A[i][k]=exdiv(num,den)
   A[i][j]=UPoly()
  den=pv
 return sg*A[-1][-1]

projection=det(matrix)
adj=[((-1)**i)*det([[matrix[j][c] for c in range(1,8)]
                   for j in range(8) if j!=i]) for i in range(8)]
for c in range(8):
 assert sum((adj[i]*matrix[i][c] for i in range(8)),UPoly())==(projection if c==0 else UPoly())
 STAT['projectionCoordinates']+=1
dza=max((int(ex[0]) for ex in normalized[0].to_dict()),default=-1)
dzw=max((int(ex[0]) for ex in normalized[1].to_dict()),default=-1)
projectionBound=5*max(0,dza)+3*max(0,dzw)
assert len(projection.c)-1<=projectionBound
say('new_mu_pole_fixed_A_W_eight_original_projection',
    prime=PRIME,fixedCapacity=capacities,projection=up(projection),
    projectedVariable='r',remainingVariable='z',
    zDegreeBound=projectionBound,actualInputZDegrees=[dza,dzw],
    allEightOriginalCoordinatesReturned=True,
    originalInputScalesReturnedEarlier=True,
    everyLeadingZeroKeptByFixedCapacity=True,statistics=STAT)
if not projection:
 say('new_mu_pole_A_W_projection_zero_all_remaining_chart_retained',
     noFiniteWeightOrExclusionClaim=True,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 assert projection.c[0]*inv0(projection.c[0])%PRIME==1
 say('new_mu_pole_A_W_constant_original_unit',
     entireNamedResidueChartExcluded=True,
     HNotNeededAfterActualUnit=True,statistics=STAT)
 raise SystemExit(0)
un,ff=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(un))
for ph,exponent in ff:
 coeff=[int(ph[j]) for j in range(int(ph.degree())+1)]
 exponent=int(exponent);factors.append((coeff,exponent))
 back*=UPoly(coeff)**exponent
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_mu_pole_complete_Fp_z_factorization',
    factors=[{'factor':up(c),'multiplicity':a} for c,a in factors],
    fullFactorProductReturned=True,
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
 return {'rDegree':len(data)-1,'zFieldDegree':len(K.mod)-1,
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
def specialized(rows):return trim([K(x.c) for x in rows])
paidFields=[];closedFields=[];retainedFields=[]
for fi,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=sc0(phi,inv0(phi[-1]));dk=len(K.mod)-1
 inputRows=[specialized(x) for x in normrows]
 rawNums=[specialized(x) for x in rawnumrows]
 rawDens=[specialized(x) for x in rawdenrows]
 rems=[specialized(x) for x in removedrows]
 paidValues=[(lab,specialized(rows)) for lab,rows in paidrows]
 absent=[lab for lab,val in paidValues if not val]
 if absent:
  paidFields.append(fi)
  say('new_mu_pole_entire_z_field_absent_by_old_unit',
      factor=fi,zFieldDegree=dk,projectionMultiplicity=multiplicity,
      zeroAsEntireKRPolynomial=absent,allResidueEmbeddingsCovered=True,
      noRRootSelected=True,statistics=STAT)
  continue
 assert len(inputRows[0])==4 and inputRows[0][-1]
 for i in range(3):
  assert len(rems[i])==1 and rems[i][0] and rawDens[i]
  assert ps(inputRows[i],rems[i][0])==rawNums[i]
  STAT['sameRThreeSourceReturns']+=1
 g,qa,qw=px(inputRows[0],inputRows[1])
 tags=[qa,qw,[]]
 assert combine(tags,inputRows)==g
 STAT['sameRThreeSourceReturns']+=1
 gnew,aa,hh=px(g,inputRows[2])
 tags=[pm(aa,qa),pm(aa,qw),hh];g=gnew
 assert combine(tags,inputRows)==g and g[-1]==1 and len(g)<=4
 STAT['sameRThreeSourceReturns']+=1
 # Visit EVERY old support in frozen order. Only supports that actually
 # remove a primary factor enter S. This keeps the final ordinary
 # S^deg(g) certificate small without discarding any remaining root.
 S=[K(1)];selectedPaid=[];remaining=g[:];layers=[]
 for lab,v in paidValues:
  used=False
  while len(remaining)>1:
   gg,sg,ss=px(remaining,v)
   assert pa(pm(sg,remaining),pm(ss,v))==gg
   if len(gg)==1:break
   quotient,rem=pd(remaining,gg)
   assert not rem and pm(quotient,gg)==remaining
   layers.append({'oldUnit':lab,'removedDegree':len(gg)-1,
                  'remainingDegree':len(quotient)-1})
   remaining=quotient;used=True;STAT['supportSaturationReturns']+=1
  if used:S=pm(S,v);selectedPaid.append(lab)
 assert S
 say('new_mu_pole_whole_K_three_original_same_r_gcd',
     factor=fi,zFieldDegree=dk,projectionMultiplicity=multiplicity,
     originalRDegrees=[len(t)-1 for t in inputRows],
     jointGcd=kp(g),threeOriginalMultipliers=[kp(t) for t in tags],
     paidSupport=kp(S),selectedPaidSupports=selectedPaid,
     saturationLayers=layers,unpaidRemaining=kp(remaining),
     allRMultiplicitiesKept=True,
     P02NotInPaidSupport=True,zNotInPaidSupport=True,
     statistics=STAT)
 if len(remaining)>1:
  retainedFields.append(fi)
  say('new_mu_pole_unpaid_entire_same_r_fiber_retained',
      factor=fi,zFieldDegree=dk,unpaidRemaining=kp(remaining),
      noNewRootInverseOrExclusionClaim=True,statistics=STAT)
  continue
 power=max(0,len(g)-1)
 target=kpow(S,power)
 qg,rem=pd(target,g)
 assert not rem and pm(qg,g)==target
 fulltags=[pm(qg,t) for t in tags]
 assert combine(fulltags,inputRows)==target
 STAT['sameRThreeSourceReturns']+=1
 # Because only pure-z unit factors were removed, the three inverse
 # removed scales are TRUE CONSTANTS of this whole K_phi, not r inverses.
 rawtags=[ps(fulltags[i],rems[i][0].inv()) for i in range(3)]
 assert combine(rawtags,rawNums)==target
 STAT['ordinaryRawNumeratorReturns']+=1
 rationaltags=[pm(rawtags[i],rawDens[i]) for i in range(3)]
 denProduct=[K(1)]
 for dd in rawDens:denProduct=pm(denProduct,dd)
 assert denProduct
 returned=[]
 for i in range(3):
  other=[K(1)]
  for j in range(3):
   if j!=i:other=pm(other,rawDens[j])
  returned=pa(returned,pm(pm(rationaltags[i],rawNums[i]),other))
 assert returned==pm(target,denProduct)
 STAT['rationalDenominatorReturns']+=1
 closedFields.append(fi)
 say('new_mu_pole_whole_K_original_positive_unit_support_return',
     factor=fi,zFieldDegree=dk,projectionMultiplicity=multiplicity,
     targetPaidSupportPower=power,actualTarget=kp(target),
     normalizedThreeMultipliers=[kp(t) for t in fulltags],
     rawNumeratorMultipliers=[kp(t) for t in rawtags],
     originalRationalMultipliers=[kp(t) for t in rationaltags],
     commonOriginalDenominator=kp(denProduct),
     completeOrdinaryKRThreeSourceReturn=True,
     completeDenominatorMultipliedOriginalRationalReturn=True,
     allResidueEmbeddingsCovered=True,
     noBareModNilpotenceToQQPromotion=True,statistics=STAT)
say('new_mu_pole_z_r_original_input_complete',
    factorCount=len(factors),paidAbsentFields=paidFields,
    closedFields=closedFields,retainedFields=retainedFields,
    excludesEntireNamedResidueChart=(len(paidFields)+len(closedFields)==len(factors) and not retainedFields),
    purpose='Only the original fixed-1009 mu-pole residue boundary',
    noJminusQIntegralityUsed=True,noOldInputReplayed=True,
    noQQGenericOrSchemeLengthClaim=True,statistics=STAT)
