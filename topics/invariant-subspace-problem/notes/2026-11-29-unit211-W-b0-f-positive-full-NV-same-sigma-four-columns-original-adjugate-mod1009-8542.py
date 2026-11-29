#!/usr/bin/env python3
"""FIRST new W/b0 f=0 full-NV SAME-sigma original input, fixed Fp1009.

The new original conditions retain qSigma=sigma^2-D/M, H=K-2mD*sigma,
and complete N4(V), not separate norms or roots. The published qLambda
is a necessary coefficient definition only. The true free-four algebra
has basis (1,lambda,sigma,lambda*sigma); only four predeclared columns
(q2,H,NV,sigma*NV) and ONE 4x4 first-adjugate target are computed.
The complete original rho-Gram NV and its three-term identity return
before reduction. Full qSigma/E2 and H/E2/E3 identities use the same sigma.
All seven actual ordinary multipliers return; only their joint content
and the target may cancel. Actual original denominators are old units.
No Bv, D, sigma, mu, G36 or unknown coefficient-head inverse.
No old f0 36/47 or four-norm/120 projection, no A1 tail, no resultant.
Only this first 120-second/1GiB self-contained source; outer135.
All unknown zero faces remain. This source has not been executed.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx
STAT={k:0 for k in ['FpBivariateDivisionReturns','newInputIdentities',
 'paidDenominatorProducts','paidInputRemovals','baseInverseReturns',
 'ordinaryLambdaPolynomialReturns','ordinaryRhoLambdaReturns',
 'ordinaryLambdaSigmaReturns','ordinaryRhoLambdaSigmaReturns',
 'newRawNVReturns','newMomentSourceReturns','newTriangularDivisionReturns',
 'newFourColumnReturns','newColumnDenominatorReturns',
 'newFourAdjugateCoordinates','newSevenOriginalReturn',
 'newPrimitiveOriginalReturn','actualRationalDenominatorReturn']}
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
H=T0-2*kap*Q
Lzero=P02*ell+kap*(2*(1-u)*T0-3*P02)
class VP:
 def __init__(self,v=0):
  if isinstance(v,VP):self.c=v.c[:];return
  self.c=[R(x) for x in (v if isinstance(v,(list,tuple)) else [v])]
  while self.c and not self.c[-1]:self.c.pop()
 def __bool__(self):return bool(self.c)
 def __neg__(self):return VP([-x for x in self.c])
 def __add__(self,v):
  if type(v).__name__ in ('ER','BP','XR'):return NotImplemented
  v=VP(v);out=[R() for _ in range(max(len(self.c),len(v.c)))]
  for i,c in enumerate(self.c):out[i]+=c
  for i,c in enumerate(v.c):out[i]+=c
  return VP(out)
 __radd__=__add__
 def __sub__(self,v):return self+-VP(v)
 def __rsub__(self,v):return VP(v)+-self
 def __mul__(self,v):
  if type(v).__name__ in ('ER','BP','XR'):return NotImplemented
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
 assert VP(a)==VP(b);STAT['ordinaryLambdaPolynomialReturns']+=1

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
 assert ER(a)==ER(b);STAT['ordinaryRhoLambdaReturns']+=1



# Necessary three true mean definitions in the NEW lambda chart.
lam=VP([0,1]);mu=2*lam-3;T=mu*kap
ss=VP((1-u)*T0/Q)-lam*(P02/Q)
tt=-(ss*H+Lzero)/(bc*Phi)
V=ss+tt*bc;W1=T0/2
xx=(V*theta-m*W1)/M;yy=(VP(ell*W1)-V*u)/M
rho=ER(0,1);one=ER(1);zero=ER()
bp=ER(ell/2,m/(2*delta));cp=ER(ell/2,-m/(2*delta))
pp=one+rho;qq=one-rho;XX=ER(xx,yy);YY=ER(xx,-yy);tE=ER(tt)
A1=ER(-2*ss);rB=XX-a*pp-cp*tE;rC=YY-a*qq-bp*tE
rows=[[zero,zero,pp,qq],[zero,A1,rB,rC],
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
ec(F2,0);ec(E0,0);ec(EC,ER(EB.x,-EB.y));assert not E1.y
means=[E1.x,EB.x,EB.y]
# qS's existing unit head is only used to DEFINE its three multipliers.
# No old nine-head/adjugate audit or old twelve/36 target is executed.
BH=[
 [-2*V2/M,theta/delta,R()],
 [-2*(theta*theta+delta*u*u)/(M*M),R(-1),ell/2],
 [4*theta*u/(M*M),-1/delta,-m/(2*delta)]]
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
adj=[[((-1)**(i+j))*det2([[BH[r][c] for c in range(3) if c!=i]
                          for r in range(3) if r!=j])
      for j in range(3)] for i in range(3)]
knownDet=-Q/(delta*delta);desired=[R(1),-2*bc,bc*bc]
gamma=[sum((desired[i]*adj[i][j] for i in range(3)),R())/knownDet
       for j in range(3)]
lambdaScale=(Q/P02)**2
qLmeanTags=[VP(g*lambdaScale) for g in gamma]
qL=sum((qLmeanTags[i]*means[i] for i in range(3)),VP())
assert len(qL.c)==3 and qL.coeff(2)==1
qzero,qone=qL.coeff(0),qL.coeff(1)


# Ordinary bivariate lambda/sigma polynomials; no quotient is assumed here.
class BP:
 def __init__(self,v=0):
  if isinstance(v,BP):self.c=[VP(a) for a in v.c];return
  self.c=[VP(a) for a in (v if isinstance(v,(list,tuple)) else [v])]
  while self.c and not self.c[-1]:self.c.pop()
 def __bool__(self):return bool(self.c)
 def __neg__(self):return BP([-a for a in self.c])
 def __add__(self,v):
  if type(v).__name__=='XR':return NotImplemented
  v=BP(v);out=[VP() for _ in range(max(len(self.c),len(v.c)))]
  for i,a in enumerate(self.c):out[i]+=a
  for i,a in enumerate(v.c):out[i]+=a
  return BP(out)
 __radd__=__add__
 def __sub__(self,v):
  if type(v).__name__=='XR':return NotImplemented
  return self+-BP(v)
 def __rsub__(self,v):return BP(v)+-self
 def __mul__(self,v):
  if type(v).__name__=='XR':return NotImplemented
  v=BP(v)
  if not self or not v:return BP()
  out=[VP() for _ in range(len(self.c)+len(v.c)-1)]
  for i,a in enumerate(self.c):
   for j,b in enumerate(v.c):out[i+j]+=a*b
  return BP(out)
 __rmul__=__mul__
 def __truediv__(self,v):return BP([a/R(v) for a in self.c])
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=BP(1);base=self
  while n:
   if n&1:out=out*base
   n//=2
   if n:base=base*base
  return out
 def __eq__(self,v):return self.c==BP(v).c
 def coeff(self,i):return self.c[i] if i<len(self.c) else VP()
def pc(a,b):
 assert BP(a)==BP(b);STAT['ordinaryLambdaSigmaReturns']+=1
def bp_profile(value):
 value=BP(value);rows=[];nt=dt=0
 for j,aa in enumerate(value.c):
  for i,cf in enumerate(aa.c):
   if not cf:continue
   pn,pd=qprofile(cf.n),qprofile(cf.d)
   rows.append([i,j,pn['sha256'],pd['sha256']])
   nt+=pn['terms'];dt+=pd['terms']
 raw=json.dumps(rows,separators=(',',':')).encode()
 return {'lambdaDegree':max((len(a.c)-1 for a in value.c),default=-1),
         'sigmaDegree':len(value.c)-1,'nonzeroCoefficients':len(rows),
         'numeratorTermsSum':nt,'denominatorTermsSum':dt,
         'coefficientProfileSHA256':hashlib.sha256(raw).hexdigest()}

class XR:
 def __init__(self,x=0,y=0):
  if isinstance(x,XR):self.x=BP(x.x);self.y=BP(x.y);return
  self.x=BP(x);self.y=BP(y)
 def __bool__(self):return bool(self.x) or bool(self.y)
 def __neg__(self):return XR(-self.x,-self.y)
 def __add__(self,v):
  v=XR(v);return XR(self.x+v.x,self.y+v.y)
 __radd__=__add__
 def __sub__(self,v):return self+-XR(v)
 def __rsub__(self,v):return XR(v)+-self
 def __mul__(self,v):
  v=XR(v);return XR(self.x*v.x+self.y*v.y*delta,
                   self.x*v.y+self.y*v.x)
 __rmul__=__mul__
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=XR(1);base=self
  while n:
   if n&1:out=out*base
   n//=2
   if n:base=base*base
  return out
 def __eq__(self,v):
  v=XR(v);return self.x==v.x and self.y==v.y
def xc(a,b):
 assert XR(a)==XR(b);STAT['ordinaryRhoLambdaSigmaReturns']+=1

sigma=BP([0,1])
xrows=[[XR(a0.x,a0.y) for a0 in row] for row in rows]
xdv=[XR(a0.x,a0.y) for a0 in dv]
xb,xcw=XR(bp.x,bp.y),XR(cp.x,cp.y)
xp,xq=XR(pp.x,pp.y),XR(qq.x,qq.y)
def xvm(v,w):
 return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def xtau(v):return a*v[0]+v[1]+xb*v[2]+xcw*v[3]
def xDK(v):return [xtau(xvm(row,v)) for row in xrows]
w=lam-1-T
hb0=BP(1)+(BP(T)+sigma*m)/ell
hB=XR(hb0,-sigma);hC=XR(hb0,sigma)
value=[XR(1),XR(w),hB,hC]
xc(xb*hB+xcw*hC,ell+T)
xc(xtau(value),lam)
# COMPLETE raw Gram N4, including the identically zero F2 term.
vv=xvm(value,value)
rawNV=2*xtau(xvm(xdv,vv))-4*xtau(value)*xtau(xvm(xdv,value))
rawNV-=XR(F2.x,F2.y)*xtau(vv)
rawNV+=2*XR(F2.x,F2.y)*xtau(value)*xtau(value)
rawNV+=xtau(xvm(value,xDK(value)))
assert not rawNV.y
NV=rawNV.x

Aval=2*lam*lam-2*lam+1
Bval=4*lam**3-6*lam*lam+3*lam-1
D=Aval*ell-T*T
Kval=Bval*(ell*ell)-Aval*T*(3*ell)+2*T**3
Cst=Ast*m*m+J*delta*ell*ell
ad=(3-4*lam)*(M*ell*ell*Q)+T*T*(M*Ast)
ad+=(3-2*lam)*T*(2*M*u*Q*ell)+D*Cst
q2=2*ad/ell
qSigma=sigma*sigma-BP(D/M)
Hv=BP(Kval)-sigma*BP(D)*(2*m)
# Same-sigma original E2 and the published uncentered E3 convention.
originalE2=xb*(hB-1)**2+xcw*(hC-1)**2-XR(Aval)
originalE3c=xb*(hB-1)**3+xcw*(hC-1)**3-XR(Bval)
originalE3=originalE3c+3*originalE2
assert not originalE2.y and not originalE3.y
pc(qSigma*M,originalE2.x*ell)
pc(Hv,(sigma*(2*m)+BP(3*ell+3*T))*originalE2.x*ell
      -originalE3.x*(ell*ell))
STAT['newMomentSourceReturns']+=2

# New full three-term NV identity. No qSigma, H or moment is imposed.
Rvalue=(BP(T*T)+sigma*BP(T)*(2*m)-sigma*sigma*M)/(ell*ell)
Bvalue=(BP(ell*(3-2*lam)+2*T)+sigma*(2*m))/ell
Gvalue=-(BP(u*T)+sigma*(u*u-ell*ell*Q))/ell
Avalue=BP(u*w)+(BP(T*V)-sigma*BP(yy)*M)/ell
NVthree=2*(-Rvalue*BP(ss)+Gvalue*BP(w)+Bvalue*Avalue)
pc(NV,NVthree);STAT['newRawNVReturns']+=1
# Keep the full constant, linear and quadratic sigma coefficients.
Z0=BP(2*ell*u*w*(ell*(3-2*lam)+T)+
      2*T*V*(ell*(3-2*lam)+T)+2*bc*tt*T*T)
z1=-2*(ell*(3-2*lam)+2*T)*yy-2*ell*w+(m/delta)*T*tt
z2=2*(ell*xx-m*yy-bc*tt)
pc(NV*(ell*ell),Z0+sigma*BP(z1)*M+sigma*sigma*BP(z2)*M)
STAT['newRawNVReturns']+=1
original=[BP(v) for v in means]+[BP(q2),qSigma,Hv,NV]
NORIGINAL=7
originalNames=['true_E1','true_EB_even','true_EB_odd',
               'original_q2','original_qSigma','original_H','complete_raw_N4_V']
qLtags=[BP(v) for v in qLmeanTags]+[BP() for _ in range(4)]
def combination(tags,values=original):
 return sum((tags[j]*values[j] for j in range(len(values))),BP())
pc(combination(qLtags),qL)
say('new_f0_full_NV_same_sigma_complete_raw_seven_input',
    prime=PRIME,originalNames=originalNames,
    originalProfiles=[bp_profile(v) for v in original],
    trueFourGramRowsUsed=True,sameSigmaE2E3Returned=True,
    centeredE3ThenUncenteredE3EqualsCenteredPlus3E2=True,
    rawNVThreeTermsReturned=True,allThreeSigmaCoefficientsReturned=True,
    fullNVPaperBlob='7ddd3cda89ede473f784a024425ce5ffd29d9f6b',
    noOldNormOrProjectionTarget=True,noDOrBvalueInverse=True,
    noMuOrG36Inverse=True,statistics=STAT)

# Ordinary triangular division: first sigma, then lambda. Every full
# polynomial difference returns before any quotient coordinate is used.
def divide_lambda(poly):
 value=VP(poly);rem=VP(poly);quot=VP()
 while len(rem.c)>2:
  tick();j=len(rem.c)-3
  term=VP([R()]*j+[rem.c[-1]])
  quot+=term;rem-=term*qL
 vc(quot*qL+rem,value)
 return quot,rem
def reduce_four(value):
 value=BP(value);rem=BP(value);QS=BP()
 while len(rem.c)>2:
  tick();j=len(rem.c)-3
  term=BP([VP()]*j+[rem.c[-1]])
  QS+=term;rem-=term*qSigma
 pc(QS*qSigma+rem,value)
 qls=[];rems=[]
 for c0 in rem.c:
  qi,ri=divide_lambda(c0);qls.append(qi);rems.append(ri)
 QL,out=BP(qls),BP(rems)
 pc(QS*qSigma+QL*BP(qL)+out,value)
 assert len(out.c)<=2 and all(len(c0.c)<=2 for c0 in out.c)
 STAT['newTriangularDivisionReturns']+=1
 return out,QL,QS
def tagunit(i):
 out=[BP() for _ in range(NORIGINAL)];out[i]=BP(1);return out
seedSpecs=[('q2',original[3],tagunit(3)),
           ('same_sigma_H',original[5],tagunit(5)),
           ('complete_NV',original[6],tagunit(6)),
           ('sigma_complete_NV',sigma*original[6],
            [sigma*x0 for x0 in tagunit(6)])]
reduced=[];rawTags=[]
for label,value,tag in seedSpecs:
 rem,QL,QS=reduce_four(value)
 out=[tag[j]-QL*qLtags[j] for j in range(NORIGINAL)]
 out[4]-=QS
 pc(combination(out),rem)
 reduced.append(rem);rawTags.append(out)
 STAT['newFourColumnReturns']+=1
say('new_f0_full_NV_four_same_sigma_original_columns',
    fixedColumns=[a0[0] for a0 in seedSpecs],
    basis=['1','lambda','sigma','lambda*sigma'],
    completeSevenOriginalReturn=True,onlyFourColumnsExpanded=True,
    complete28ColumnModelIsPaperOnly=True,
    noNewValueHeadInverse=True,statistics=STAT)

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
paidnums=[(label,aa.n) for label,aa in atoms]
def qlcm(a,b):return qdiv(a,a.gcd(b))*b
def whole_den(poly):
 out=ONE
 for row in BP(poly).c:
  for cf in row.c:out=qlcm(out,cf.d)
 pay_den(out,paidnums);return out
def scale_to_polynomial(poly,den):
 out=BP([VP([R(qdiv(den,cf.d)*cf.n) for cf in row.c])
         for row in BP(poly).c])
 assert all(cf.d==ONE for row in out.c for cf in row.c)
 pc(out,BP(poly)*R(den));return out

originalDens=[whole_den(v) for v in original]
originalNumerators=[scale_to_polynomial(v,dd) for v,dd in zip(original,originalDens)]
columnScales=[];columnOrdinaryTags=[];matrixColumns=[]
for rem,tag in zip(reduced,rawTags):
 ordinaryRational=[tag[j]/R(originalDens[j]) for j in range(NORIGINAL)]
 scale=whole_den(rem)
 for v0 in ordinaryRational:scale=qlcm(scale,whole_den(v0))
 pay_den(scale,paidnums)
 rempoly=scale_to_polynomial(rem,scale)
 tags=[scale_to_polynomial(v0,scale) for v0 in ordinaryRational]
 pc(combination(tags,originalNumerators),rempoly)
 coords=[rempoly.coeff(0).coeff(0),rempoly.coeff(0).coeff(1),
         rempoly.coeff(1).coeff(0),rempoly.coeff(1).coeff(1)]
 assert all(v0.d==ONE for v0 in coords)
 matrixColumns.append([v0.n for v0 in coords])
 columnScales.append(scale);columnOrdinaryTags.append(tags)
 STAT['newColumnDenominatorReturns']+=1
say('new_f0_full_NV_four_column_old_denominators',
    columnScales=[qprofile(v) for v in columnScales],
    originalDenominators=[qprofile(v) for v in originalDens],
    allColumnAndActualTagDenominatorsPaid=True,statistics=STAT)

# One fixed polynomial 4x4 first adjugate. Columns stay q2,H,NV,sigmaNV.
# Column clearing used only old units, no new pivot or head is inverted.
Mat=[[matrixColumns[j][i] for j in range(4)] for i in range(4)]
def pdet3(A):
 tick()
 return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
        -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
        +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
cof=[((-1)**j)*pdet3([[Mat[i][c] for c in range(4) if c!=j]
                       for i in [1,2,3]]) for j in range(4)]
target=sum((Mat[0][j]*cof[j] for j in range(4)),ZERO)
for i in range(4):
 tick()
 assert sum((Mat[i][j]*cof[j] for j in range(4)),ZERO)==(target if i==0 else ZERO)
 STAT['newFourAdjugateCoordinates']+=1
say('new_f0_full_NV_only_fixed_four_adjugate_coordinates',
    fixedColumns=[a0[0] for a0 in seedSpecs],target=qprofile(target),
    allFourCoordinatesReturned=True,
    sevenOriginalTerminalNotYetReturned=True,statistics=STAT)

terminal=[BP() for _ in range(NORIGINAL)]
for j in range(4):
 for i in range(NORIGINAL):
  terminal[i]+=columnOrdinaryTags[j][i]*R(cof[j])
pc(combination(terminal,originalNumerators),R(target))
STAT['newSevenOriginalReturn']+=1
say('new_f0_full_NV_complete_seven_original_uncancelled_scalar',
    target=qprofile(target),multipliers=[bp_profile(v) for v in terminal],
    noNewDenominatorOrHeadInverse=True,statistics=STAT)
common=target
for tag in terminal:
 for row in tag.c:
  for cf in row.c:
   assert cf.d==ONE
   if cf.n:common=common.gcd(cf.n)
if not common:common=ONE
target=qdiv(target,common)
terminal=[BP([VP([R(qdiv(cf.n,common)) for cf in row.c]) for row in tag.c])
          for tag in terminal]
pc(combination(terminal,originalNumerators),R(target))
STAT['newPrimitiveOriginalReturn']+=1
# Return actual rational originals themselves after the ordinary identity.
rationalTags=[terminal[i]*R(originalDens[i]) for i in range(NORIGINAL)]
pc(combination(rationalTags),R(target))
STAT['actualRationalDenominatorReturn']+=1
normalized=target;removed=ONE;hist=[]
if normalized:
 for label,aa in paidnums:
  count=0
  while True:
   gg=normalized.gcd(aa)
   if int(gg.total_degree())==0:break
   normalized=qdiv(normalized,gg);removed*=gg;count+=1
   STAT['paidInputRemovals']+=1
  if count:hist.append({'paidSupport':label,'gcdLayers':count})
assert normalized*removed==target
pay_den(removed,paidnums)
say('new_f0_full_NV_same_sigma_original_scalar_complete',
    commonAllSeven=qprofile(common),ordinaryTarget=qprofile(target),
    normalized=qprofile(normalized),removedPaid=qprofile(removed),paidLayers=hist,
    ordinaryMultipliers=[bp_profile(v) for v in terminal],
    actualRationalMultipliers=[bp_profile(v) for v in rationalTags],
    completeSevenOrdinarySourcesReturned=True,actualDenominatorsReturned=True,
    unknownZeroFacesRetained=True,BvalueZeroPreserved=True,
    noSeparateNormRootsCombined=True,noOldTargetOrFrozenTailReplayed=True,
    noProjectionOrFactorizationPerformed=True,
    entireNamedResidueChartExcluded=bool(normalized) and int(normalized.total_degree())==0,
    statistics=STAT)
