#!/usr/bin/env python3
"""NEW W/b0 entire f-minus-u positive valuation boundary, p=1009.
This is a new same-v complete original model after t was proved a unit.
No old characteristic-zero fu projection or its two final QQ eliminations
is executed. The new true mean identity forces x=u+t/4; theta,rzero,hcoef
are units on this entire residue branch, by the companion pure proof.
The new monic v^2 rule has an explicit original EB-odd multiplier.
A pure weight mean F plus all 28 true 2x8 minors return to six ordinary
original sources. One fixed k projection F/Norm(L) is followed by all
Fp[u] factors and complete same-k gcds; no root, new head, mu or G36 inverse.
Original rational denominators are returned after every final six-source
ordinary K[k,v] identity. A nonunit residue or zero projection is retained.
120 seconds /1 GiB from first entry, zero execution dependencies.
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
 'ordinaryRawNumeratorReturns','rationalDenominatorReturns','ordinaryVPolynomialReturns','newMonicVReductions','ordinaryRhoVReturns','conjugateOddZeroReturns','sameKOriginalReturns','ordinarySixSourceReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','k'),'lex')
upoly,kpoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
  if not (isinstance(v,(R,int,Fraction)) or hasattr(v,'to_dict') or type(v).__name__=='fmpq'):return NotImplemented
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=qdiv(self.d,g);b=qdiv(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  if not (isinstance(v,(R,int,Fraction)) or hasattr(v,'to_dict') or type(v).__name__=='fmpq'):return NotImplemented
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
 return {'zero':not bool(p),'degrees_u_k':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

u,k=R(upoly),R(kpoly)
e=u-1;Q=e*k;Vbar=u*k+2;delta=1-Q
ell=u*((k+2)**2-2*e*k)/(k*Vbar);m=u-ell
M=delta*ell**2-m**2;bc=M/(4*delta);a=1-ell
V2=2*u-ell*Q;T0=V2-2*u*u
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
Phi=T0+4*u-4+Q;P02=(2-3*u)*V2-Q*u+2*u**3
kap=u*Q*ell/Ast
theta=u-ell*Q;rzero=e+a*Q
pcoef=(2*ell-1)*theta**2+2*m*u*theta-delta*u*u
hcoef=a*delta*u-m*theta
F=rzero*pcoef-2*theta*(rzero-Q/2)*hcoef
qc(rzero,theta-delta)
qc(F,2*(2*u-1)*theta**3+delta*(1-4*u)*theta**2
   +delta*u*(1+delta-2*u)*theta+delta**2*u*u)
cquad=4*theta*rzero/hcoef
ac=u*(R(1)/2-ell)+2*bc;av=bc*rzero/theta
lamc=(T0+Q*(u*(ell-R(1)/2)+2*bc))/P02
lamv=Q*av/P02
Tc=(T0*ac-ell*P02-2*bc*Phi)/P02
Tv=(T0*av-bc*Phi)/P02

class VP:
 def __init__(self,v=0):
  if isinstance(v,VP):self.c=v.c[:];return
  self.c=[R(x) for x in (v if isinstance(v,(list,tuple)) else [v])]
  while self.c and not self.c[-1]:self.c.pop()
 def __bool__(self):return bool(self.c)
 def __neg__(self):return VP([-x for x in self.c])
 def __add__(self,v):
  if type(v).__name__=='ER':return NotImplemented
  v=VP(v);out=[R() for _ in range(max(len(self.c),len(v.c)))]
  for i,c in enumerate(self.c):out[i]+=c
  for i,c in enumerate(v.c):out[i]+=c
  return VP(out)
 __radd__=__add__
 def __sub__(self,v):return self+-VP(v)
 def __rsub__(self,v):return VP(v)+-self
 def __mul__(self,v):
  if type(v).__name__=='ER':return NotImplemented
  v=VP(v)
  if not self or not v:return VP()
  out=[R() for _ in range(len(self.c)+len(v.c)-1)]
  for i,c in enumerate(self.c):
   for j,d in enumerate(v.c):out[i+j]+=c*d
  return VP(out)
 __rmul__=__mul__
 def __truediv__(self,v):return VP([c/R(v) for c in self.c])
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=VP(1);base=self
  while n:
   if n&1:out=out*base
   n//=2
   if n:base=base*base
  return out
 def __eq__(self,v):return self.c==VP(v).c
 def coeff(self,i):return self.c[i] if i<len(self.c) else R()
def vc(a,b):
 assert VP(a)==VP(b);STAT['ordinaryVPolynomialReturns']+=1
qv=VP([cquad,0,1]);vv=VP([0,1]);tt=vv+2
def vdiv(a):
 original=VP(a);r=VP(a);q=VP()
 while len(r.c)>2:
  j=len(r.c)-3;c=r.c[-1]
  term=VP([R()]*j+[c]);q+=term;r-=term*qv
 assert q*qv+r==original
 STAT['newMonicVReductions']+=1
 return q,r

class ER:
 def __init__(self,x=0,y=0):
  if isinstance(x,ER):self.x=VP(x.x);self.y=VP(x.y);return
  self.x=VP(x);self.y=VP(y)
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
  out=ER(1);base=self
  while n:
   if n&1:out=out*base
   n//=2
   if n:base=base*base
  return out
 def __eq__(self,v):
  v=ER(v);return self.x==v.x and self.y==v.y
def ec(a,b):
 assert ER(a)==ER(b);STAT['ordinaryRhoVReturns']+=1
rho=ER(0,1);one=ER(1);zero=ER()
bp=ER(ell/2,m/(2*delta));cp=ER(ell/2,-m/(2*delta))
pp=one+rho;qq=one-rho
xx=VP(u)+tt/4;yy=VP(R(1)/2)-vv*u/(4*theta)
XX=ER(xx,yy);YY=ER(xx,-yy);tE=ER(tt)
scalarV=bp*XX+cp*YY
A1=ER(2*u)-2*scalarV+2*bc*tE
rB=XX-a*pp-cp*tE;rC=YY-a*qq-bp*tE
rows=[[zero,zero,pp,qq],[zero,A1,rB,rC],
      [pp,rB,zero,tE],[qq,rC,tE,zero]]
unit=[one,zero,one,one]
def va(v,w):return [x+y for x,y in zip(v,w)]
def vs(s,v):return [s*x for x in v]
def vm(v,w):return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tau(v):return a*v[0]+v[1]+bp*v[2]+cp*v[3]
def DK(v):return [tau(vm(row,v)) for row in rows]
dv=DK(unit);F2=tau(dv);Kd=DK(dv);dd=vm(dv,dv)
ec(F2,2*u);ec(dv[0],u);ec(scalarV,VP(u*(ell+R(1)/2))+vv*M/(4*theta))
ec(A1,2*(VP(ac)+vv*av));ec(bp*cp,bc);ec(pp*qq,Q)
def mean(j):
 tr=2*tau(vm(rows[0],rows[1])) if j==1 else tau(vm(rows[j],rows[j]))
 return tr-2*Kd[j]-2*dd[j]+2*F2*dv[j]
def centered(v):return va(v,vs(-tau(v),unit))
def P2(v):
 c=centered(v);return tau(vm(vm(c,c),c))
def N4(v):
 tv=tau(v);v2=vm(v,v)
 return 2*tau(vm(dv,v2))-F2*tau(v2)-4*tv*tau(vm(dv,v))+2*F2*tv*tv+tau(vm(v,DK(v)))
E0,E1,EB,EC=[mean(j) for j in range(4)]
ec(E0,0);ec(EB,ER(EB.x,EB.y));ec(EC,ER(EB.x,-EB.y))
ec(E1-(bp*EB+cp*EC)+a*E0,2*bc*tE*(4*ER(xx)-4*u-tE))
vc(EB.x,VP(rzero-Q/2)+vv*vv*(2*ell-1)/8-vv*(yy-R(1)/2)*m-2*(yy-R(1)/2)**2*delta)
vc(EB.y*delta,VP(rzero)-vv*(yy-R(1)/2)*a*delta-vv*vv*m/4)
vc(EB.y*(4*theta*delta/hcoef),qv)
vc(EB.y*(delta*pcoef)-EB.x*(2*theta*hcoef),F)
lam=VP(lamc)+vv*lamv;T=VP(Tc)+vv*Tv;mu=2*lam-3;w=lam-1-T
Al=2*lam*lam-2*lam+1;Bl=4*lam**3-6*lam*lam+3*lam-1
Nzero=N4(rows[0]);Npolar=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])
v0c=centered(rows[0]);v1c=centered(rows[1]);Pjet=3*tau(vm(vm(v0c,v0c),v1c))
ec(Nzero,2*lam*P02);ec(Pjet,3*w*P02);ec(P2(rows[0]),P02)
N1=Npolar-4*lam*w*P02
NS=bp*N4(rows[2])+cp*N4(rows[3])-2*lam*P02*(VP(ell)+2*T+Al)
PS=bp*P2(rows[2])+cp*P2(rows[3])-P02*(VP(ell)+3*T+3*Al+Bl)
for name,z in [('N1',N1),('NS',NS),('PS',PS)]:
 assert not z.y;STAT['conjugateOddZeroReturns']+=1
b0=2*m*(T*Ast+u*Q*ell*(3-2*lam))
L=T-mu*kap;vc(b0,L*(2*m*Ast))
original=[EB.x,EB.y,b0,N1.x,NS.x,PS.x]
originalNames=['true_EB_even','true_EB_odd','original_b0',
 'full_original_N1','full_original_NS','full_original_PS']
originalRowsForModule=[L,N1.x,NS.x,PS.x]
sourceMap=[(2,R(1)/(2*m*Ast)),(3,R(1)),(4,R(1)),(5,R(1))]
columns=[];columnQuotients=[];columnRawTags=[]
for j,rawValue in enumerate(originalRowsForModule):
 for shift in [0,1]:
  mult=VP(1) if not shift else vv
  quotient,rem=vdiv(mult*rawValue)
  columns.append([rem.coeff(0),rem.coeff(1)])
  columnQuotients.append(quotient)
  tag=[VP() for _ in range(6)];oi,scale=sourceMap[j]
  tag[oi]=mult*scale;columnRawTags.append(tag)
def original_combination(tag):
 return sum((tag[i]*original[i] for i in range(6)),VP())
scalars=[F]
tags=[[VP(-2*theta*hcoef),VP(delta*pcoef),VP(),VP(),VP(),VP()]]
scalarNames=['new_complete_mean_weight_F']
vc(original_combination(tags[0]),F)
for i in range(8):
 for j in range(i+1,8):
  alpha=columns[j][1];beta=columns[i][1]
  scalar=columns[i][0]*alpha-columns[j][0]*beta
  tag=[columnRawTags[i][n]*alpha-columnRawTags[j][n]*beta for n in range(6)]
  tag[1]-=(columnQuotients[i]*alpha-columnQuotients[j]*beta)*(4*theta*delta/hcoef)
  vc(original_combination(tag),scalar)
  scalars.append(scalar);tags.append(tag);scalarNames.append('new_two_by_eight_minor_%d_%d'%(i,j))
assert len(scalars)==29
qc(scalars[1],L.coeff(0)**2+cquad*L.coeff(1)**2)

foundations=[('u',upoly),('e',upoly-1),('k',kpoly),('Vbar',upoly*kpoly+2)]
atoms=[(name,R(p)) for name,p in foundations]+[
 ('Q',Q),('delta',delta),('ell',ell),('M',M),('m',m),
 ('k_plus_two',k+2),('Q_minus_two',Q-2),('Phi',Phi),
 ('k_plus_four',k+4),('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),
 ('two_u_minus_one',2*u-1),('P02',P02),
 ('fu_theta_from_true_means',theta),('fu_rzero_from_true_means',rzero),
 ('fu_hcoef_from_true_means',hcoef)]
paid_seen=set()
def pay_den(p,support):
 assert p
 key=(str(p),tuple(label for label,_ in support))
 if key in paid_seen:return
 before=p;back=ONE
 for _,aa in support:
  assert aa
  while True:
   gg=p.gcd(aa)
   if int(gg.total_degree())==0:break
   p=qdiv(p,gg);back*=gg;STAT['paidDenominatorProducts']+=1
 assert int(p.total_degree())==0 and back*p==before
 cc=Fraction(str(p.coefficient(0)))
 if not cc.numerator%PRIME or not cc.denominator%PRIME:
  say('new_fu_parameter_integral_model_unavailable',retainedWholeChart=True)
  raise SystemExit(0)
 paid_seen.add(key)
for _,aa in atoms:pay_den(aa.d,foundations)
paidnums=[(label,aa.n) for label,aa in atoms]
def qlcm(a,b):return qdiv(a,a.gcd(b))*b
def whole_poly_den(v):
 out=ONE
 for cf in v.c:out=qlcm(out,cf.d)
 pay_den(out,paidnums);return out
originalDens=[whole_poly_den(v) for v in original]
originalNumerators=[]
for den,v in zip(originalDens,original):
 numer=VP([R(qdiv(den,cf.d)*cf.n) for cf in v.c])
 vc(numer,v*R(den));assert all(cf.d==ONE for cf in numer.c)
 originalNumerators.append(numer)
ordinaryTargets=[];ordinaryTags=[];normalized=[];removed=[]
for ii,(scalar,tag) in enumerate(zip(scalars,tags)):
 rationalTag=[tag[j]/R(originalDens[j]) for j in range(6)]
 den=scalar.d
 for v in rationalTag:den=qlcm(den,whole_poly_den(v))
 pay_den(den,paidnums)
 target=qdiv(den,scalar.d)*scalar.n
 polyTag=[VP([R(qdiv(den,cf.d)*cf.n) for cf in v.c]) for v in rationalTag]
 assert all(cf.d==ONE for v in polyTag for cf in v.c)
 vc(sum((polyTag[j]*originalNumerators[j] for j in range(6)),VP()),R(target))
 ordinaryTargets.append(target);ordinaryTags.append(polyTag)
 pp=target;unit=ONE;hist=[]
 if pp:
  for label,aa in paidnums:
   count=0
   while True:
    gg=pp.gcd(aa)
    if int(gg.total_degree())==0:break
    pp=qdiv(pp,gg);unit*=gg;count+=1;STAT['paidInputRemovals']+=1
   if count:hist.append({'paidSupport':label,'gcdLayers':count})
 assert pp*unit==target;pay_den(unit,paidnums)
 normalized.append(pp);removed.append(unit)
 say('new_fu_complete_ordinary_six_source_scalar',index=ii,
     name=scalarNames[ii],ordinaryTarget=qprofile(target),
     normalized=qprofile(pp),removedPaid=qprofile(unit),paidLayers=hist,
     fullOrdinarySixSourceVPolynomialReturned=True,statistics=STAT)
say('new_fu_true_means_monic_v_two_complete_value_columns',
    originalNames=originalNames,sourceVDegrees=[len(v.c)-1 for v in original],
    columnCount=8,scalarCount=29,newMeanWeightF=qprofile(F.n),
    newMonicVConstantNumerator=qprofile(cquad.n),
    newMonicVConstantDenominator=qprofile(cquad.d),
    noMuUnit=True,noG36Unit=True,noUnpaidLinearHeadInverse=True,
    noOldFuProjectionReplayed=True,statistics=STAT)
def udegree(p):return max((int(ex[1]) for ex in p.to_dict()),default=-1)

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
  say('new_fu_nonintegral_definition_retained',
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

normrows=[fp_rows(p) for p in normalized]
targetrows=[fp_rows(p) for p in ordinaryTargets]
removedrows=[fp_rows(p) for p in removed]
paidrows=[(label,fp_rows(aa.n)) for label,aa in atoms]
originalrows=[[fp_rows(cf.n) for cf in v.c] for v in originalNumerators]
originaldenrows=[fp_rows(d) for d in originalDens]
tagrows=[[[fp_rows(cf.n) for cf in v.c] for v in tag] for tag in ordinaryTags]
dq=udegree(normalized[0]);dr=udegree(normalized[1])
if dq<0 or dr<0:
 say('new_fu_fixed_F_and_normL_zero_retained',
     retainedWholeChart=True,qqKCapacities=[dq,dr],statistics=STAT)
 raise SystemExit(0)
if dq==0 or dr==0:
 use=0 if dq==0 else 1
 projection=normrows[use][0] if normrows[use] else UPoly()
 matrix=[];adj=[];projectionKind='new_original_pure_u_input'
 STAT['projectionCoordinates']+=1
else:
 nn=dq+dr;matrix=[]
 for row,cap,number in [(normrows[0],dq,dr),(normrows[1],dr,dq)]:
  assert len(row)<=cap+1
  pad=row+[UPoly()]*(cap+1-len(row))
  for j in range(number):
   matrix.append([UPoly()]*j+pad+[UPoly()]*(nn-j-len(pad)))
 projection,adj=determinant_and_e0(matrix)
 projectionKind='fixed_new_complete_mean_F_and_same_v_normL'
say('new_fu_only_first_k_projection',kind=projectionKind,
    qqKCapacities=[dq,dr],matrixSize=len(matrix),projection=up(projection),
    allOriginalCoordinatesReturned=bool(projection),
    allLeadingZeroFacesPreserved=True,statistics=STAT)
if not projection:
 say('new_fu_projection_zero_entire_chart_retained',
     entireNamedResidueChartExcluded=False,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 assert projection.c[0]*inv0(projection.c[0])%PRIME==1
 say('new_fu_original_first_pair_unit',entireNamedResidueChartExcluded=True,
     noSecondProjectionRun=True,statistics=STAT)
 raise SystemExit(0)
un,ff=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(un))
for ph,mul in ff:
 co=[int(ph[j]) for j in range(int(ph.degree())+1)]
 mul=int(mul);factors.append((co,mul));back*=UPoly(co)**mul
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_fu_complete_Fp_u_factorization',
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
 return {'kDegree':len(data)-1,'uFieldDegree':len(K.mod)-1,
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

def vtrim(a):
 a=[trim(x) for x in a]
 while a and not a[-1]:a.pop()
 return a
def vadd(a,b):
 out=[[] for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):out[i]=pa(out[i],x)
 for i,x in enumerate(b):out[i]=pa(out[i],x)
 return vtrim(out)
def vmul(a,b):
 if not a or not b:return []
 out=[[] for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]=pa(out[i+j],pm(x,y))
 return vtrim(out)
def vscale(a,c):return vtrim([pm(x,c) for x in a])
def vprofile(a):
 a=vtrim(a);data=[[x.c for x in row] for row in a]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'vDegree':len(a)-1,'maximumKDegree':max((len(x)-1 for x in a),default=-1),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def voriginal_combination(tags,originals):
 out=[]
 for tag,orig in zip(tags,originals):out=vadd(out,vmul(tag,orig))
 return out
absent=[];closed=[];retained=[]
for fi,(phi,multiplicity) in enumerate(factors):
 tick();K.mod=sc0(phi,inv0(phi[-1]));dk=len(K.mod)-1
 inputs=[specialized(row) for row in normrows]
 scalarTargets=[specialized(row) for row in targetrows]
 rems=[specialized(row) for row in removedrows]
 paidValues=[(label,specialized(row)) for label,row in paidrows]
 missing=[label for label,v in paidValues if not v]
 if missing:
  absent.append(fi)
  say('new_fu_whole_u_field_absent_by_paid_unit',factor=fi,uFieldDegree=dk,
      projectionMultiplicity=multiplicity,zeroAsEntireKkPolynomial=missing,
      allEmbeddingsCovered=True,statistics=STAT)
  continue
 originals=[vtrim([specialized(row) for row in v]) for v in originalrows]
 origDens=[specialized(row) for row in originaldenrows]
 scalarTags=[[vtrim([specialized(row) for row in v]) for v in tag] for tag in tagrows]
 assert all(origDens)
 for i in range(len(inputs)):
  assert rems[i] and pm(inputs[i],rems[i])==scalarTargets[i]
  assert voriginal_combination(scalarTags[i],originals)==vtrim([scalarTargets[i]])
  STAT['sameKOriginalReturns']+=1;STAT['ordinarySixSourceReturns']+=1
 g=[];tags=[[] for _ in inputs];used=[]
 for oi,orig in enumerate(inputs):
  if not orig:continue
  if not g:
   iv=orig[-1].inv();g=ps(orig,iv);tags[oi]=[iv]
  else:
   gg,aa,bb=px(g,orig);tags=[pm(aa,t) for t in tags]
   tags[oi]=pa(tags[oi],bb);g=gg
  assert combine(tags,inputs)==g
  STAT['sameKOriginalReturns']+=1;used.append(oi)
  if len(g)==1:break
 if not g:
  retained.append(fi)
  say('new_fu_all_same_k_inputs_zero_retained',factor=fi,uFieldDegree=dk,
      projectionMultiplicity=multiplicity,statistics=STAT)
  continue
 remaining=g[:];S=[K(1)];selected=[];layers=[]
 for label,aa in paidValues:
  usedSupport=False
  while len(remaining)>1:
   gg,ca,cb=px(remaining,aa)
   assert pa(pm(ca,remaining),pm(cb,aa))==gg
   if len(gg)==1:break
   quotient,rem=pd(remaining,gg)
   assert not rem and pm(quotient,gg)==remaining
   layers.append({'paidUnit':label,'removedDegree':len(gg)-1,
                  'remainingDegree':len(quotient)-1})
   remaining=quotient;usedSupport=True;STAT['supportSaturationReturns']+=1
  if usedSupport:S=pm(S,aa);selected.append(label)
 say('new_fu_whole_K_same_k_complete_minor_gcd',factor=fi,uFieldDegree=dk,
     projectionMultiplicity=multiplicity,jointGcd=kp(g),
     usedScalarIndices=used,selectedPaidSupports=selected,saturationLayers=layers,
     unpaidRemaining=kp(remaining),allKMultiplicitiesKept=True,statistics=STAT)
 if len(remaining)>1:
  retained.append(fi);continue
 power=len(g)-1;target=kpow(S,power)
 qg,rem=pd(target,g);assert not rem and pm(qg,g)==target
 beta=[pm(qg,t) for t in tags]
 assert combine(beta,inputs)==target;STAT['sameKOriginalReturns']+=1
 active=[i for i,bb in enumerate(beta) if bb]
 Uall=[K(1)]
 for i in active:Uall=pm(Uall,rems[i])
 finalTarget=pm(target,Uall);gammas=[[] for _ in inputs]
 for i in active:
  other=[K(1)]
  for j in active:
   if i!=j:other=pm(other,rems[j])
  gammas[i]=pm(beta[i],other)
 assert combine(gammas,scalarTargets)==finalTarget
 actualTags=[[] for _ in range(6)]
 for i in active:
  for j in range(6):actualTags[j]=vadd(actualTags[j],vscale(scalarTags[i][j],gammas[i]))
 assert voriginal_combination(actualTags,originals)==vtrim([finalTarget])
 STAT['ordinarySixSourceReturns']+=1
 # These six ordinary original numerators were formed by paid weight
 # denominators only. Return those actual rational denominators as well.
 rationalTags=[vscale(actualTags[i],origDens[i]) for i in range(6)]
 Den=[K(1)]
 for dd in origDens:Den=pm(Den,dd)
 returned=[]
 for i in range(6):
  other=[K(1)]
  for j in range(6):
   if i!=j:other=pm(other,origDens[j])
  returned=vadd(returned,vscale(vmul(rationalTags[i],originals[i]),other))
 assert returned==vtrim([pm(finalTarget,Den)])
 STAT['rationalDenominatorReturns']+=1
 closed.append(fi)
 say('new_fu_whole_K_ordinary_six_original_positive_unit_support',
     factor=fi,uFieldDegree=dk,projectionMultiplicity=multiplicity,
     supportPower=power,actualTarget=kp(finalTarget),
     originalDenominatorProduct=kp(Den),activeScalars=active,
     ordinaryOriginalMultipliers=[vprofile(t) for t in actualTags],
     rationalOriginalMultipliers=[vprofile(t) for t in rationalTags],
     completeOrdinaryKkVReturn=True,completeActualDenominatorReturn=True,
     noRemovedKDependentUnitInverted=True,allEmbeddingsCovered=True,
     noModNilpotenceToQQPromotion=True,statistics=STAT)
say('new_fu_entire_original_residue_input_complete',factorCount=len(factors),
    absentFields=absent,closedFields=closed,retainedFields=retained,
    entireNamedResidueChartExcluded=not retained and len(absent)+len(closed)==len(factors),
    noGeneralWEmptinessClaim=True,noOldMathematicalTargetReplayed=True,
    noMuUnit=True,noG36Unit=True,statistics=STAT)
