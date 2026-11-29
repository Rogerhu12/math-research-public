#!/usr/bin/env python3
"""NEW entire A1=0 original chart: monic eta mean and unimodular linear mean.

This graph has never been run. Use the proved A1-only units r0 and Dmean,
full E0/A1 affine eta recovery, N0/Pjet recovery, and retain b0 as L.
Original sources: EBe,EBo,L,full-general-T q2,R6. The general q2 includes
the 4*M*Ast*T*L/ell term, with its full original EDelta/E2/E3 tags.
The new four seeds are the unimodular linear mean, L, q2, R6. Their eight
columns and sixteen representative minors return all FIVE originals.
Fixed first projection pair: cross(linear mean,L), norm(L). Never switch.
Native Fp univariate arithmetic is chosen for this new A1 target only;
no frozen f0 47/120 target, or old norm pair, is executed or resumed.
All original u fields, same k embeddings and support powers are retained.
Only complete ordinary original and actual denominator returns close a field.
ONE FIRST source run, fixed Fp1009, absolute120s/1GiB/outer135, self-contained.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx,nmod_poly
STAT={k:0 for k in ['FpBivariateDivisionReturns','newInputIdentities',
 'paidDenominatorProducts','paidInputRemovals','baseInverseReturns',
 'FpPolynomialDivisionReturns','FpBezoutReturns','BareissDivisionReturns',
 'backSubstitutionReturns','projectionCoordinates','factorProductReturns',
 'fieldInverseReturns','residueRDivisionReturns','residueRBezoutReturns',
 'supportSaturationReturns','rationalDenominatorReturns',
 'ordinaryEtaPolynomialReturns','ordinaryRhoEtaReturns',
 'newOriginalValueSourceCoordinates','newMonicEtaSourceReturns',
 'newEtaReductions','newEightOriginalColumnReturns',
 'newSixteenRationalOriginalMinorReturns','newPrimitiveMinorReturns',
 'sameKOriginalReturns','ordinaryFiveSourceReturns']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('u','k'),PRIME,'lex')
upoly,kpoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
def polynomial(v):return v if hasattr(v,'to_dict') else ctx.constant(int(v)%PRIME)
def qdiv(a,b):
 tick();q,rem=divmod(a,b);assert not rem and q*b==a
 STAT['FpBivariateDivisionReturns']+=1;return q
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
 assert R(a)==R(b);STAT['newInputIdentities']+=1
def qprofile(p):
 p=polynomial(p)
 data=[[list(map(int,ex)),int(c)%PRIME] for ex,c in sorted(p.to_dict().items())]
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
kap=u*Q*ell/Ast;theta=u-ell*Q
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
 assert VP(a)==VP(b);STAT['ordinaryEtaPolynomialReturns']+=1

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
 assert ER(a)==ER(b);STAT['ordinaryRhoEtaReturns']+=1



# Entire A1 graph: r0 and Dmean are units by complete original zero-face proofs.
rzero=e+a*Q
Dmean=1-2*ell+4*bc
Zmean=u*m-a*theta
Hmean=a*delta*u-m*theta
ac=u*(R(1)/2-ell)+2*bc
Ah=Zmean*Zmean+Hmean*Hmean/delta
Bh=2*Zmean*Hmean
Kmean=-(rzero*rzero)/(2*delta*delta*Q*Q*Dmean**3)
Umean=rzero*rzero*M*M/(2*delta*Dmean)
eta=VP([0,1]);ff=eta+u
xi=(eta*Dmean+ac)*(u/(4*bc*rzero))
vv=(eta*Zmean-theta*ac)/(bc*rzero)
tt=vv+2;xx=ff+tt/4;yy=xi+R(1)/2
lam=(ff*(J-Q)+(1-u)*T0)/P02
T=-VP(ell)-tt*(bc*Phi/P02)
mu=2*lam-3
Lb=T-mu*kap
rho=ER(0,1);one=ER(1);zero=ER()
bp=ER(ell/2,m/(2*delta));cp=ER(ell/2,-m/(2*delta))
pp=one+rho;qq=one-rho;XX=ER(xx,yy);YY=ER(xx,-yy);tE=ER(tt)
rB=XX-a*pp-cp*tE;rC=YY-a*qq-bp*tE
rows=[[zero,zero,pp,qq],[zero,zero,rB,rC],
      [pp,rB,zero,tE],[qq,rC,tE,zero]]
unit=[one,zero,one,one]
def vm(v,w):return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tau(v):return a*v[0]+v[1]+bp*v[2]+cp*v[3]
def DK(v):return [tau(vm(row,v)) for row in rows]
dv=DK(unit);F2=tau(dv);Kd=DK(dv);dd=vm(dv,dv)
def mean(j):
 tr=2*tau(vm(rows[0],rows[1])) if j==1 else tau(vm(rows[j],rows[j]))
 return tr-2*Kd[j]-2*dd[j]+2*F2*dv[j]
E0,E1,EB,EC=[mean(j) for j in range(4)]
ec(F2,2*ff);ec(E0,0);ec(EC,ER(EB.x,-EB.y));assert not E1.y
ec(E1,bp*EB+cp*EC)
# NEW complete value sources; b0 has not been set to zero.
Aval=2*lam*lam-2*lam+1
Bval=4*lam**3-6*lam*lam+3*lam-1
D=Aval*ell-T*T
Kval=Bval*(ell*ell)-Aval*T*(3*ell)+2*T**3
Cst=Ast*m*m+J*delta*ell*ell
ad=(3-4*lam)*(M*ell*ell*Q)+T*T*(M*Ast)+(3-2*lam)*T*(2*M*u*Q*ell)+D*Cst
q2=2*ad/ell
q2short=Aval*(2*Cst)+(3-4*lam)*(2*M*ell*Q)-T*T*(8*u*Q*delta*ell)
vc(q2,q2short+T*Lb*(4*M*Ast/ell))
qc(M*Ast+Cst,4*u*Q*delta*ell*ell)
vc(T*Ast+(3-2*lam)*(u*Q*ell),Lb*Ast)
R6=Kval*Kval*M-D**3*(4*m*m)
# Original sigma-source identity of R6, retaining all three coordinates.
vc(Kval*Kval*M-D**3*(4*m*m),R6)
vc((Kval*D-D*Kval)*(2*m*M),0)
vc(D*D*(-4*m*m*M)+D*D*(4*m*m*M),0)
STAT['newOriginalValueSourceCoordinates']+=6
original=[EB.x,EB.y,Lb,q2,R6];NORIGINAL=5
originalNames=['true_EB_even','true_EB_odd','original_b0_div_2mAst',
               'full_general_T_original_q2','original_R6']
assert all(len(f.c)-1<=n for f,n in zip(original,[2,2,1,2,6]))
def original_combination(tag):
 return sum((tag[i]*original[i] for i in range(NORIGINAL)),VP())
qtags=[VP(Kmean*Ah),VP(-Kmean*Bh),VP(),VP(),VP()]
qL=original_combination(qtags)
assert len(qL.c)==3 and qL.coeff(2)==1
qzero,qone=qL.coeff(0),qL.coeff(1)
vc(qL,eta*eta+eta*qone+qzero)
STAT['newMonicEtaSourceReturns']+=1
rtags=[VP(Bh),VP(-delta*Ah),VP(),VP(),VP()]
rmean=original_combination(rtags)
assert len(rmean.c)<=2
vc(original[0],(-qL*(delta*Ah)+rmean*(Kmean*Bh))/Umean)
vc(original[1],(-qL*Bh+rmean*(Kmean*Ah))/Umean)
say('new_A1_values_complete_mean_linear_and_general_T_inputs',
    prime=PRIME,originalNames=originalNames,
    etaDegrees=[len(f.c)-1 for f in original],linearMeanDegree=len(rmean.c)-1,
    qEtaConstantNumerator=qprofile(qzero.n),qEtaConstantDenominator=qprofile(qzero.d),
    qEtaLinearNumerator=qprofile(qone.n),qEtaLinearDenominator=qprofile(qone.d),
    rMeanNumeratorProfiles=[qprofile(c.n) for c in rmean.c],
    LbNumeratorProfiles=[qprofile(c.n) for c in Lb.c],
    q2NumeratorProfiles=[qprofile(c.n) for c in q2.c],
    R6NumeratorProfiles=[qprofile(c.n) for c in R6.c],
    monicOriginalProofBlob='ebc3cd8ef141667eb5f31b39857d9aa5ff6dea16',
    unimodularOriginalProofBlob='8e2792f3e2645f9d01add870eadcc1c2d0f1b748',
    A1OnlyUnitProofBlobs=['3ac4d1420b9efbe809d60cbd0f6fb21a98789ce4',
                         '90c864951685affdf7a176b155fee1c655b90dc1'],
    generalTq2LbTermRetained=True,noFrozenF0TargetReplayed=True,
    noZOrHOrThetaOrLinearHeadInverse=True,noMuInverse=True,noG36Inverse=True,
    statistics=STAT)
def divide_qL(value):
 value=VP(value);rem=VP(value);quot=VP()
 while len(rem.c)>2:
  j=len(rem.c)-3;cf=rem.c[-1];term=VP([R()]*j+[cf])
  quot+=term;rem-=term*qL
 vc(quot*qL+rem,value);STAT['newEtaReductions']+=1
 return quot,rem
def utag(i):
 tag=[VP() for _ in range(NORIGINAL)];tag[i]=VP(1);return tag
seeds=[rmean,Lb,q2,R6]
seedTags=[rtags,utag(2),utag(3),utag(4)]
columns=[];columnTags=[]
for seed,sourceTag in zip(seeds,seedTags):
 for shift in [0,1]:
  mult=VP(1) if not shift else eta
  quot,rem=divide_qL(mult*seed)
  tag=[sourceTag[n]*mult-quot*qtags[n] for n in range(NORIGINAL)]
  vc(original_combination(tag),rem)
  STAT['newEightOriginalColumnReturns']+=1
  columns.append([rem.coeff(0),rem.coeff(1)]);columnTags.append(tag)
for i in [0,2,4,6]:
 aa,bb=columns[i]
 assert columns[i+1]==[-qzero*bb,aa-qone*bb]
# All 28 minors of eight genuine columns are generated by these 16.
# First pair is fixed before any source execution: mean/L cross, norm L.
spec=[('fixed_cross_linear_mean_Lb',0,2),('fixed_norm_Lb',2,3),
      ('norm_linear_mean',0,1),('norm_q2',4,5),('norm_R6',6,7),
      ('cross_mean_q2',0,4),('cross_mean_R6',0,6),
      ('cross_Lb_q2',2,4),('cross_Lb_R6',2,6),('cross_q2_R6',4,6),
      ('mixed_mean_eta_Lb',0,3),('mixed_mean_eta_q2',0,5),
      ('mixed_mean_eta_R6',0,7),('mixed_Lb_eta_q2',2,5),
      ('mixed_Lb_eta_R6',2,7),('mixed_q2_eta_R6',4,7)]
scalars=[];tags=[];scalarNames=[]
for name,i,j in spec:
 ai,bi=columns[i];aj,bj=columns[j]
 scalar=ai*bj-aj*bi
 tag=[columnTags[i][n]*bj-columnTags[j][n]*bi for n in range(NORIGINAL)]
 vc(original_combination(tag),scalar)
 STAT['newSixteenRationalOriginalMinorReturns']+=1
 scalars.append(scalar);tags.append(tag);scalarNames.append(name)

foundations=[('u',upoly),('e',upoly-1),('k',kpoly),('Vbar',upoly*kpoly+2)]
atoms=[(name,R(p)) for name,p in foundations]+[
 ('Q',Q),('delta',delta),('ell',ell),('M',M),('m',m),
 ('k_plus_two',k+2),('Q_minus_two',Q-2),('Phi',Phi),
 ('k_plus_four',k+4),('T0',T0),('Ast',Ast),('J_minus_Q',J-Q),
 ('two_u_minus_one',2*u-1),('P02',P02)]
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
 assert int(p.coefficient(0))%PRIME
 paid_seen.add(key)
for _,aa in atoms:pay_den(aa.d,foundations)
oldpaidnums=[(label,aa.n) for label,aa in atoms]
pay_den(rzero.d,oldpaidnums);pay_den(Dmean.d,oldpaidnums)
# Numerators of the two proved A1-only units are themselves units because
# the displayed actual denominators have just been returned on old support.
atoms += [('A1_r0_numerator',R(rzero.n)),('A1_Dmean_numerator',R(Dmean.n))]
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
 rationalTag=[tag[j]/R(originalDens[j]) for j in range(NORIGINAL)]
 den=scalar.d
 for vv in rationalTag:den=qlcm(den,whole_poly_den(vv))
 pay_den(den,paidnums)
 target=qdiv(den,scalar.d)*scalar.n
 polyTag=[VP([R(qdiv(den,cf.d)*cf.n) for cf in vv.c]) for vv in rationalTag]
 assert all(cf.d==ONE for vv in polyTag for cf in vv.c)
 vc(sum((polyTag[j]*originalNumerators[j] for j in range(NORIGINAL)),VP()),R(target))
 # Only common content of the target and ALL actual five multiplier
 # coefficients may cancel. This is a polynomial identity, not localization.
 common=target
 for vv in polyTag:
  for cf in vv.c:
   if cf.n:common=common.gcd(cf.n)
 if not common:common=ONE
 target=qdiv(target,common)
 polyTag=[VP([R(qdiv(cf.n,common)) for cf in vv.c]) for vv in polyTag]
 vc(sum((polyTag[j]*originalNumerators[j] for j in range(NORIGINAL)),VP()),R(target))
 STAT['newPrimitiveMinorReturns']+=1
 ordinaryTargets.append(target);ordinaryTags.append(polyTag)
 p0=target;unit0=ONE;hist=[]
 if p0:
  for label,aa in paidnums:
   count=0
   while True:
    gg=p0.gcd(aa)
    if int(gg.total_degree())==0:break
    p0=qdiv(p0,gg);unit0*=gg;count+=1;STAT['paidInputRemovals']+=1
   if count:hist.append({'paidSupport':label,'gcdLayers':count})
 assert p0*unit0==target;pay_den(unit0,paidnums)
 normalized.append(p0);removed.append(unit0)
 say('new_A1_values_complete_five_original_primitive_scalar',
     index=ii,name=scalarNames[ii],commonAllFive=qprofile(common),
     ordinaryTarget=qprofile(target),normalized=qprofile(p0),
     removedPaid=qprofile(unit0),paidLayers=hist,
     completeFiveOriginalEtaPolynomialReturned=True,
     noSeparateRootSufficiencyClaim=True,statistics=STAT)
say('new_A1_values_eight_original_columns_and_sixteen_complete_minors',
    newColumnCount=8,newScalarCount=16,oldF0ColumnsNotBuilt=True,
    fixedProjectionScalarIndices=[0,1],fixedProjectionLabels=scalarNames[:2],
    frozenF0GatesNotBuilt=True,noNewGeometricHeadInverse=True,
    statistics=STAT)
def kdegree(p):return max((int(ex[1]) for ex in p.to_dict()),default=-1)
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
 tick()
 value=nmod_poly(a,PRIME)*nmod_poly(b,PRIME)
 return tr0([int(value[i]) for i in range(int(value.degree())+1)])
def div0(a,b):
 a=tr0(a);b=tr0(b);assert b;tick()
 qq,rr=divmod(nmod_poly(a,PRIME),nmod_poly(b,PRIME))
 q=tr0([int(qq[i]) for i in range(int(qq.degree())+1)])
 r=tr0([int(rr[i]) for i in range(int(rr.degree())+1)])
 assert add0(mul0(q,b),r)==a
 STAT['FpPolynomialDivisionReturns']+=1;return q,r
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

def qcoef_mod(c):return int(c)%PRIME
def fp_rows(p):
 out=[UPoly() for _ in range(kdegree(p)+1)]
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
dq=kdegree(normalized[0]);dr=kdegree(normalized[1])
say('new_A1_values_fixed_first_pair_parameters',fixedFpKCapacities=[dq,dr],
    fixedLabels=scalarNames[:2],projectionReturned=False,statistics=STAT)
if dq<0 or dr<0:
 say('new_A1_values_fixed_first_pair_zero_retained',
     retainedWholeChart=True,fixedFpKCapacities=[dq,dr],statistics=STAT)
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
 projectionKind='fixed_new_A1_mean_Lb_cross_and_Lb_norm'
say('new_A1_values_only_first_k_projection',kind=projectionKind,
    fixedFpKCapacities=[dq,dr],matrixSize=len(matrix),projection=up(projection),
    allOriginalCoordinatesReturned=bool(projection),
    allLeadingZeroFacesPreserved=True,statistics=STAT)
if not projection:
 say('new_A1_values_projection_zero_entire_chart_retained',
     entireNamedResidueChartExcluded=False,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 assert projection.c[0]*inv0(projection.c[0])%PRIME==1
 if matrix:
  aa=ZERO;bb=ZERO
  for j in range(dr):
   aa+=ctx.from_dict({(i,j):int(c) for i,c in enumerate(adj[j].c) if c})
  for j in range(dq):
   bb+=ctx.from_dict({(i,j):int(c) for i,c in enumerate(adj[dr+j].c) if c})
  assert aa*normalized[0]+bb*normalized[1]==ctx.constant(projection.c[0])
  finalTarget=ctx.constant(projection.c[0])*removed[0]*removed[1]
  terminal=[ordinaryTags[0][j]*R(aa*removed[1])+ordinaryTags[1][j]*R(bb*removed[0])
            for j in range(NORIGINAL)]
 else:
  finalTarget=ordinaryTargets[use];terminal=ordinaryTags[use]
 vc(sum((terminal[j]*originalNumerators[j] for j in range(NORIGINAL)),VP()),R(finalTarget))
 rationalTerminal=[terminal[j]*R(originalDens[j]) for j in range(NORIGINAL)]
 vc(original_combination(rationalTerminal),R(finalTarget))
 STAT['ordinaryFiveSourceReturns']+=1;STAT['rationalDenominatorReturns']+=1
 say('new_A1_values_original_first_pair_unit',
     actualPositiveOldUnitTarget=qprofile(finalTarget),
     entireNamedResidueChartExcluded=True,completeFiveOriginalReturn=True,
     noSecondProjectionRun=True,statistics=STAT)
 raise SystemExit(0)
un,ff=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(un))
for ph,mul in ff:
 co=[int(ph[j]) for j in range(int(ph.degree())+1)]
 mul=int(mul);factors.append((co,mul));back*=UPoly(co)**mul
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_A1_values_complete_Fp_u_factorization',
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
 return {'etaDegree':len(a)-1,'maximumKDegree':max((len(x)-1 for x in a),default=-1),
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
  say('new_A1_values_whole_u_field_absent_by_paid_unit',factor=fi,uFieldDegree=dk,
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
  STAT['sameKOriginalReturns']+=1;STAT['ordinaryFiveSourceReturns']+=1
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
  say('new_A1_values_all_same_k_inputs_zero_retained',factor=fi,uFieldDegree=dk,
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
 say('new_A1_values_whole_K_same_k_complete_minor_gcd',factor=fi,uFieldDegree=dk,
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
 actualTags=[[] for _ in range(NORIGINAL)]
 for i in active:
  for j in range(NORIGINAL):actualTags[j]=vadd(actualTags[j],vscale(scalarTags[i][j],gammas[i]))
 assert voriginal_combination(actualTags,originals)==vtrim([finalTarget])
 STAT['ordinaryFiveSourceReturns']+=1
 # These five ordinary original numerators were formed by paid weight
 # denominators only. Return those actual rational denominators as well.
 rationalTags=[vscale(actualTags[i],origDens[i]) for i in range(NORIGINAL)]
 Den=[K(1)]
 for dd in origDens:Den=pm(Den,dd)
 returned=[]
 for i in range(NORIGINAL):
  other=[K(1)]
  for j in range(NORIGINAL):
   if i!=j:other=pm(other,origDens[j])
  returned=vadd(returned,vscale(vmul(rationalTags[i],originals[i]),other))
 assert returned==vtrim([pm(finalTarget,Den)])
 STAT['rationalDenominatorReturns']+=1
 closed.append(fi)
 say('new_A1_values_whole_K_ordinary_five_original_positive_unit_support',
     factor=fi,uFieldDegree=dk,projectionMultiplicity=multiplicity,
     supportPower=power,actualTarget=kp(finalTarget),
     originalDenominatorProduct=kp(Den),activeScalars=active,
     ordinaryOriginalMultipliers=[vprofile(t) for t in actualTags],
     rationalOriginalMultipliers=[vprofile(t) for t in rationalTags],
     completeOrdinaryKkEtaReturn=True,completeActualDenominatorReturn=True,
     noRemovedKDependentUnitInverted=True,allEmbeddingsCovered=True,
     noModNilpotenceToQQPromotion=True,statistics=STAT)
say('new_A1_values_entire_original_residue_input_complete',factorCount=len(factors),
    absentFields=absent,closedFields=closed,retainedFields=retained,
    entireNamedResidueChartExcluded=not retained and len(absent)+len(closed)==len(factors),
    noGeneralWEmptinessClaim=True,noOldMathematicalTargetReplayed=True,noOld36Or47GateReplayed=True,
    noMuUnit=True,noG36Unit=True,statistics=STAT)
