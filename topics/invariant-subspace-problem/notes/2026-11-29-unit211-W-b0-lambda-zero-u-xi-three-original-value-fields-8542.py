#!/usr/bin/env python3
"""NEW W/b0 lambda-residue-zero (mu=-3), fixed p=1009.
Whole current integral weight chart after the proved D-positive exclusion.
A new birational (u,xi) weight map, xi=ell/kappa-2, is used.
This imposes no old mu-pole relation kappa=(4-xi^2)/6. xi-2 and every
new geometric leading coefficient remain. Only the new specialized original
q2/R6 fixed Sylvester is projected. Complete Fp xi factors and the same u
joint gcd with full N5; final old-unit positive powers return to all three
ordinary original numerators and their actual rational denominators.
No old mu-pole or D=0 target, no second projection, no QQ emptiness inference.
120 seconds /1 GiB, absolute deadline, zero execution dependencies.
"""
import hashlib,json,math,resource,signal,time
from fractions import Fraction
from flint import fmpq_mpoly_ctx,nmod_poly
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={k:0 for k in ['qqDivisionReturns','qqOriginalIdentities',
 'paidDenominatorProducts','paidInputRemovals','baseInverseReturns',
 'FpPolynomialDivisionReturns','FpBezoutReturns','BareissDivisionReturns',
 'backSubstitutionReturns','projectionCoordinates','factorProductReturns',
 'fieldInverseReturns','residueRDivisionReturns','residueRBezoutReturns',
 'sameUOriginalReturns','supportSaturationReturns',
 'ordinaryRawNumeratorReturns','rationalDenominatorReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('xi','u'),'lex')
xipoly,upoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
 return {'zero':not bool(p),'degrees_xi_u':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

xi,u=R(xipoly),R(upoly)
e=u-1;s=2*u-1
B=s-xi;C=u*xi-s;N=xi*xi-(u+1)*xi+s
k=2*B/C;Q=e*k;Vbar=u*k+2;delta=1-Q
ell=u*N/B;m=u-ell
kap=ell/(xi+2);T=-3*kap;lam=R(0);mu=R(-3)
M=delta*ell*ell-m*m;bc=M/(4*delta)
V2=2*u-ell*Q;theta=u-ell*Q
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
T0=V2-2*u*u;Phi=T0+4*u-4+Q
P02=(2-3*u)*V2-Q*u+2*u**3
Pf=T0*(J-Q)
qc(Vbar,2*s*e/C)
qc(ell,u*((k+2)**2-2*e*k)/(k*Vbar))
qc(m,u*xi*(u-xi)/B)
qc(xi,s*(k+2)/Vbar)
qc(delta,((3*u-2)*xi-s*s)/C)
qc(kap,u*Q*ell/Ast)
qc(Ast,u*Q*(xi+2))
qc(Phi,2*e*(1-xi))
qc(T0,-2*u*e*xi*(xi-1)/C)
qc(J-Q,-2*e*B)
qc(M,ell*V2-u*u)
qc(C,2*s*e/Vbar);qc(B,k*C/2);qc(N,ell*B/u)
qc(u-xi,m*B/(u*xi))
Aval=2*lam*lam-2*lam+1
Bval=4*lam**3-6*lam*lam+3*lam-1
cval=3-2*lam;w=lam-1-T
D=ell*Aval-T*T
Kv=ell*ell*Bval-3*ell*Aval*T+2*T**3
Cst=Ast*m*m+J*delta*ell*ell
ad=(M*ell*ell*Q*(3-4*lam)+M*Ast*T*T+
    2*M*u*Q*cval*ell*T+D*Cst)
b0=2*m*(Ast*T+u*Q*cval*ell)
qc(b0,0)
q2=2*ad/ell
R6=M*Kv*Kv-4*m*m*D**3
qc(q2,2*Cst*Aval+2*M*ell*Q*(3-4*lam)-8*u*Q*delta*ell*T*T)
qshort=4*u*kap*delta*D-M*(u-3*kap)
gshort=(xi+2)**2-9*ell
hshort=(xi+2)**2*(7-xi)-54*ell
rshort=M*ell*hshort*hshort-4*m*m*gshort**3
qc(q2,2*ell*Q*qshort/kap)
qc(D,ell*gshort/(xi+2)**2)
qc(Kv,ell**2*hshort/(xi+2)**3)
qc(R6,ell**3*rshort/(xi+2)**6)
# Exact f-constant coefficients in the full original N4 identity.
# This does not restrict the physical f to zero.
G=lam*P02-(1-u)*T0
Pc=Q*P02*(ell+T)-G*T0
ts=-Pc/(bc*Q*Phi);Vs=-G/Q-Pc/(Q*Phi)
Ws=T0/2;A1s=2*G/Q
xs=(theta*Vs-m*Ws)/M;ys=(ell*Ws-u*Vs)/M
qc(A1s,-2*Vs+2*bc*ts)
z1=-2*(ell*cval+2*T)*ys-2*ell*w+m*T*ts/delta
z2=2*(ell*xs-m*ys-bc*ts)
Z0=(ell*ell*A1s+2*ell*u*w*(ell*cval+T)+
    2*Vs*(ell*ell+ell*cval*T+T*T)+
    2*bc*ts*(T*T-ell*ell))
N5=2*m*D*(Z0+D*z2)+M*Kv*z1
C4=2*m*D*ad+M*Kv*b0
qc(C4,m*D*ell*q2)
raw=[q2,R6,N5];names=['complete_original_q2_lambda_zero',
 'complete_original_R6_lambda_zero','complete_original_N5_lambda_zero']
def udegree(p):return max((int(ex[1]) for ex in p.to_dict()),default=-1)
foundations=[('u',upoly),('e',upoly-1),('two_u_minus_one',2*upoly-1),
 ('xi',xipoly),('xi_minus_one',xipoly-1),('xi_plus_two',xipoly+2),
 ('B_from_k_C',2*upoly-1-xipoly),
 ('C_from_2se_over_Vbar',upoly*xipoly-2*upoly+1),
 ('N_from_ell_B_over_u',xipoly*xipoly-(upoly+1)*xipoly+2*upoly-1),
 ('u_minus_xi_from_m',upoly-xipoly)]
atoms=[(name,R(p)) for name,p in foundations]+[
 ('k',k),('Q',Q),('delta',delta),('Vbar',Vbar),('ell',ell),
 ('M',M),('m',m),('k_plus_two',k+2),('Q_minus_two',Q-2),
 ('Phi',Phi),('k_plus_four',k+4),('T0',T0),('Ast',Ast),
 ('J_minus_Q',J-Q),('P02_after_entire_mu_integrality',P02),
 ('D_after_entire_D_positive_exclusion',D),
 ('K_after_D_and_sigma_units',Kv)]
paid_seen=set()
def pay_den(p,support):
 assert p
 key=(str(p),tuple(label for label,_ in support))
 if key in paid_seen:return
 before=p;back=ONE
 for _,a in support:
  assert a
  while True:
   gg=p.gcd(a)
   if int(gg.total_degree())==0:break
   p=qdiv(p,gg);back*=gg;STAT['paidDenominatorProducts']+=1
 assert int(p.total_degree())==0 and back*p==before
 cc=Fraction(str(p.coefficient(0)))
 if not cc.numerator%PRIME or not cc.denominator%PRIME:
  say('new_lambda_zero_parameter_integral_model_unavailable',
      originalChartRetained=True,reason='A required numerical scalar is not a 1009 unit')
  raise SystemExit(0)
 paid_seen.add(key)
for _,a in atoms:pay_den(a.d,foundations)
paidnums=[(name,a.n) for name,a in atoms]
for a in [k,Q,Vbar,delta,ell,m,kap,T,M,bc,J,Ast,T0,Phi,P02,
          D,Kv,G,Pc,ts,Vs,xs,ys,z1,z2,Z0]+raw:
 pay_den(a.d,paidnums)
say('new_lambda_zero_whole_u_xi_original_definition',
    prime=PRIME,rawNames=names,
    rawNumerators=[qprofile(v.n) for v in raw],
    rawDenominators=[qprofile(v.d) for v in raw],
    wholeOldWeightChartReturned=True,xiMinusTwoNotInverted=True,
    noPhysicalFZeroRestriction=True,
    DUnitOnlyFromPreviouslyEntireDPositiveExclusion=True,
    noOldMuPoleOrDZeroComputation=True,statistics=STAT)
normalized=[];removed=[]
for i,val in enumerate(raw):
 pp=val.n;unit=ONE;hist=[]
 for label,a in paidnums:
  count=0
  while pp:
   gg=pp.gcd(a)
   if int(gg.total_degree())==0:break
   pp=qdiv(pp,gg);unit*=gg;count+=1;STAT['paidInputRemovals']+=1
  if count:hist.append({'oldPaidSupport':label,'gcdLayers':count})
 assert pp*unit==val.n
 qc(R(pp),R(val.d,unit)*val)
 pay_den(unit,paidnums)
 normalized.append(pp);removed.append(unit)
 say('new_lambda_zero_only_old_unit_input_normalization',
     input=i,label=names[i],polynomial=qprofile(pp),
     removed=qprofile(unit),oldPaidLayers=hist,
     allOriginalUnitScalesReturned=True,
     noUnknownGeometricHeadRemoved=True,statistics=STAT)
def inv0(a):
 a=int(a)%PRIME;assert a
 xi=pow(a,PRIME-2,PRIME);assert a*xi%PRIME==1
 STAT['baseInverseReturns']+=1;return xi
def tr0(a):
 a=[int(x)%PRIME for x in a]
 while a and not a[-1]:a.pop()
 return a
def add0(a,b):
 xi=[0]*max(len(a),len(b))
 for i,x in enumerate(a):xi[i]=(xi[i]+x)%PRIME
 for i,x in enumerate(b):xi[i]=(xi[i]+x)%PRIME
 return tr0(xi)
def sc0(a,b):return tr0([int(b)*x for x in a])
def sub0(a,b):return add0(a,sc0(b,-1))
def mul0(a,b):
 if not a or not b:return []
 tick();xi=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):xi[i+j]=(xi[i+j]+x*y)%PRIME
 return tr0(xi)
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
 xi=[1]
 while n:
  if n&1:xi=mul0(xi,a)
  n//=2
  if n:a=mul0(a,a)
 return xi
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
 if not c.denominator%PRIME:
  say('new_lambda_zero_nonintegral_definition_retained',
      originalChartRetained=True,reason='A necessary QQ coefficient is not 1009 integral')
  raise SystemExit(0)
 return (c.numerator%PRIME)*inv0(c.denominator)%PRIME
def fp_rows(p):
 out=[UPoly() for _ in range(udegree(p)+1)]
 for (iz,iu),co in p.to_dict().items():
  iz=int(iz);iu=int(iu);cc=qcoef_mod(co)
  row=out[iu].c[:]
  if len(row)<=iz:row.extend([0]*(iz+1-len(row)))
  row[iz]=(row[iz]+cc)%PRIME;out[iu]=UPoly(row)
 while out and not out[-1]:out.pop()
 return out
normrows=[fp_rows(p) for p in normalized]
rawnumrows=[fp_rows(v.n) for v in raw]
rawdenrows=[fp_rows(v.d) for v in raw]
removedrows=[fp_rows(v) for v in removed]
paidrows=[(label,fp_rows(a.n)) for label,a in atoms]
# Capacities are the exact QQ degrees of the newly defined first pair.
# They are fixed before any modular determinant or factor test.
dq=udegree(normalized[0]);dr=udegree(normalized[1])
if dq<0 or dr<0:
 say('new_lambda_zero_first_original_pair_zero_retained',
     originalChartRetained=True,qqUCapacities=[dq,dr],statistics=STAT)
 raise SystemExit(0)
def exdiv(a,b,back=False):
 q,r=div0(a.c,b.c);assert not r and UPoly(q)*b==a
 STAT['backSubstitutionReturns' if back else 'BareissDivisionReturns']+=1
 return UPoly(q)
def determinant_and_e0(C):
 n=len(C);assert n
 # Solve transpose(C) x=det(C)e0 fraction-free, then return all
 # original coordinates. Temporary polynomial pivots are never units.
 A=[[C[j][i] for j in range(n)]+[UPoly(int(i==0))] for i in range(n)]
 den=UPoly(1);sg=1
 for j in range(n-1):
  tick();pivot=next((i for i in range(j,n) if A[i][j]),None)
  if pivot is None:return UPoly(),[UPoly() for _ in range(n)]
  if pivot!=j:A[pivot],A[j]=A[j],A[pivot];sg=-sg
  pv=A[j][j]
  for i in range(j+1,n):
   for c in range(j+1,n+1):
    A[i][c]=exdiv(pv*A[i][c]-A[i][j]*A[j][c],den)
   A[i][j]=UPoly()
  den=pv
 determinant=sg*A[-1][n-1]
 if not determinant:return determinant,[UPoly() for _ in range(n)]
 out=[UPoly() for _ in range(n)]
 for i in range(n-1,-1,-1):
  rhs=determinant*A[i][n]
  for j in range(i+1,n):rhs-=A[i][j]*out[j]
  out[i]=exdiv(rhs,A[i][i],True)
 for j in range(n):
  assert sum((out[i]*C[i][j] for i in range(n)),UPoly())==(determinant if j==0 else UPoly())
  STAT['projectionCoordinates']+=1
 return determinant,out
if dq==0 or dr==0:
 use=0 if dq==0 else 1
 projection=normrows[use][0] if normrows[use] else UPoly()
 matrix=[];adj=[];projectionKind='first_original_pure_xi_input'
 # This is the actual selected original equation, with multiplier1.
 STAT['projectionCoordinates']+=1
else:
 nn=dq+dr;matrix=[]
 for row,cap,number in [(normrows[0],dq,dr),(normrows[1],dr,dq)]:
  assert len(row)<=cap+1
  pad=row+[UPoly()]*(cap+1-len(row))
  for j in range(number):
   matrix.append([UPoly()]*j+pad+[UPoly()]*(nn-j-len(pad)))
 projection,adj=determinant_and_e0(matrix)
 projectionKind='fixed_new_q2_R6_u_Sylvester'
say('new_lambda_zero_only_first_original_projection',
    kind=projectionKind,qqUCapacities=[dq,dr],matrixSize=len(matrix),
    projection=up(projection),allOriginalProjectionCoordinatesReturned=bool(projection),
    allLeadingZeroFacesPreserved=True,statistics=STAT)
if not projection:
 say('new_lambda_zero_projection_zero_entire_chart_retained',
     entireNamedResidueChartExcluded=False,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 assert projection.c[0]*inv0(projection.c[0])%PRIME==1
 say('new_lambda_zero_first_pair_original_unit',
     entireNamedResidueChartExcluded=True,
     noSecondProjectionOrSameFieldTargetRun=True,statistics=STAT)
 raise SystemExit(0)
un,ff=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(un))
for ph,mul in ff:
 co=[int(ph[j]) for j in range(int(ph.degree())+1)]
 mul=int(mul);factors.append((co,mul));back*=UPoly(co)**mul
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_lambda_zero_complete_Fp_xi_factorization',
    factors=[{'factor':up(c),'multiplicity':a} for c,a in factors],
    fullFactorProductReturned=True,noQQFactorOrLengthClaim=True,statistics=STAT)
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
  if len(self.c)==1:xi=K(inv0(self.c[0]))
  else:
   gg,s,_=xg0(self.c,self.mod);assert len(gg)==1
   xi=K(sc0(s,inv0(gg[0])))
  assert self*xi==1;STAT['fieldInverseReturns']+=1;return xi
 def __truediv__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return self*K(v).inv()
 def __rtruediv__(self,v):return K(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  xi=K(1);a=self
  while n:
   if n&1:xi=xi*a
   n//=2
   if n:a=a*a
  return xi
 def __eq__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return False
  return self.c==K(v).c
 def coeff(self,j):return self.c[j] if j<len(self.c) else 0
def trim(a):
 a=[K(x) for x in a]
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 xi=[K() for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):xi[i]+=x
 for i,x in enumerate(b):xi[i]+=x
 return trim(xi)
def ps(a,c):return trim([x*c for x in a])
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return []
 xi=[K() for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):xi[i+j]+=x*y
 return trim(xi)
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
 return {'uDegree':len(data)-1,'xiFieldDegree':len(K.mod)-1,
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

def kpow(a,n):
 xi=[K(1)]
 while n:
  if n&1:xi=pm(xi,a)
  n//=2
  if n:a=pm(a,a)
 return xi
def combine(tags,values):
 xi=[]
 for t,v in zip(tags,values):xi=pa(xi,pm(t,v))
 return xi

def specialized(rows):return trim([K(x.c) for x in rows])
absent=[];closed=[];retained=[]
for fi,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=sc0(phi,inv0(phi[-1]));dk=len(K.mod)-1
 inputs=[specialized(row) for row in normrows]
 rawNums=[specialized(row) for row in rawnumrows]
 rawDens=[specialized(row) for row in rawdenrows]
 rems=[specialized(row) for row in removedrows]
 paidValues=[(label,specialized(row)) for label,row in paidrows]
 missing=[label for label,v in paidValues if not v]
 if missing:
  absent.append(fi)
  say('new_lambda_zero_whole_xi_field_absent_by_old_unit',
      factor=fi,xiFieldDegree=dk,projectionMultiplicity=multiplicity,
      zeroAsEntireKuPolynomial=missing,allEmbeddingsCovered=True,statistics=STAT)
  continue
 for i in range(3):
  assert rems[i] and rawDens[i]
  assert pm(inputs[i],rems[i])==rawNums[i]
  STAT['sameUOriginalReturns']+=1
 g=[];tags=[[],[],[]];used=[]
 for oi,orig in enumerate(inputs):
  if not orig:continue
  if not g:
   iv=orig[-1].inv();g=ps(orig,iv);tags[oi]=[iv]
  else:
   gg,a,b=px(g,orig);tags=[pm(a,t) for t in tags]
   tags[oi]=pa(tags[oi],b);g=gg
  assert combine(tags,inputs)==g
  STAT['sameUOriginalReturns']+=1;used.append(oi)
  if len(g)==1:break
 if not g:
  retained.append(fi)
  say('new_lambda_zero_all_three_same_u_originals_zero_retained',
      factor=fi,xiFieldDegree=dk,projectionMultiplicity=multiplicity,
      noExtraProjectionOrRootChoice=True,statistics=STAT)
  continue
 assert g[-1]==1
 remaining=g[:];S=[K(1)];selected=[];layers=[]
 for label,a in paidValues:
  usedSupport=False
  while len(remaining)>1:
   gg,ca,cb=px(remaining,a)
   assert pa(pm(ca,remaining),pm(cb,a))==gg
   if len(gg)==1:break
   quotient,rem=pd(remaining,gg)
   assert not rem and pm(quotient,gg)==remaining
   layers.append({'oldUnit':label,'removedDegree':len(gg)-1,
                  'remainingDegree':len(quotient)-1})
   remaining=quotient;usedSupport=True;STAT['supportSaturationReturns']+=1
  if usedSupport:S=pm(S,a);selected.append(label)
 say('new_lambda_zero_whole_K_same_u_three_original_gcd',
     factor=fi,xiFieldDegree=dk,projectionMultiplicity=multiplicity,
     originalUDegrees=[len(a)-1 for a in inputs],jointGcd=kp(g),
     usedOriginalIndices=used,threeMultipliers=[kp(a) for a in tags],
     selectedPaidSupports=selected,saturationLayers=layers,
     unpaidRemaining=kp(remaining),allUMultiplicitiesKept=True,statistics=STAT)
 if len(remaining)>1:
  retained.append(fi);continue
 power=len(g)-1;target=kpow(S,power)
 qg,rem=pd(target,g);assert not rem and pm(qg,g)==target
 beta=[pm(qg,t) for t in tags]
 assert combine(beta,inputs)==target;STAT['sameUOriginalReturns']+=1
 # Removed old units may depend on u. Do NOT invert them in K[u].
 # Multiply their full product and return a positive old-unit target.
 Uall=[K(1)]
 for aa in rems:Uall=pm(Uall,aa)
 finalTarget=pm(target,Uall);rawtags=[]
 for i in range(3):
  other=[K(1)]
  for j in range(3):
   if j!=i:other=pm(other,rems[j])
  rawtags.append(pm(beta[i],other))
 assert combine(rawtags,rawNums)==finalTarget
 STAT['ordinaryRawNumeratorReturns']+=1
 ratTags=[pm(rawtags[i],rawDens[i]) for i in range(3)]
 Den=[K(1)]
 for a in rawDens:Den=pm(Den,a)
 returned=[]
 for i in range(3):
  other=[K(1)]
  for j in range(3):
   if i!=j:other=pm(other,rawDens[j])
  returned=pa(returned,pm(pm(ratTags[i],rawNums[i]),other))
 assert returned==pm(finalTarget,Den)
 STAT['rationalDenominatorReturns']+=1
 closed.append(fi)
 say('new_lambda_zero_whole_K_complete_three_original_unit_support',
     factor=fi,xiFieldDegree=dk,projectionMultiplicity=multiplicity,
     supportPower=power,actualTarget=kp(finalTarget),
     removedOldUnitProduct=kp(Uall),originalDenominatorProduct=kp(Den),
     rawNumeratorMultipliers=[kp(a) for a in rawtags],
     originalRationalMultipliers=[kp(a) for a in ratTags],
     completeOrdinaryKuReturn=True,completeRationalDenominatorReturn=True,
     noRemovedUDependentUnitInverted=True,allEmbeddingsCovered=True,
     noBareModNilpotenceToQQPromotion=True,statistics=STAT)
say('new_lambda_zero_entire_original_value_input_complete',
    factorCount=len(factors),absentFields=absent,closedFields=closed,
    retainedFields=retained,
    entireNamedResidueChartExcluded=not retained and len(absent)+len(closed)==len(factors),
    fullOriginalMeanAndValueSystemNotClaimedEquivalent=True,
    noGeneralWEmptinessClaim=True,noOldMathematicalTargetReplayed=True,
    statistics=STAT)

