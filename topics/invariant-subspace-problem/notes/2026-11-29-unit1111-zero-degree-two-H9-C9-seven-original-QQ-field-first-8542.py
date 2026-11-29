#!/usr/bin/env python3
"""FIRST: unit 1^4, zero-degree-two, H9/C9 and seven original QQ fields.

No mathematical-file dependency. No old unit211 target is imported or run.
One fixed 12-column resultant, its first adjugate column only, all QQ
factors, all roots of the original monic x^6, fixed seven-original order.
For a nonconstant joint gcd, the only closing target is a literal product
of listed old unit polynomials to power 6. A whole field on which an old
unit polynomial vanishes identically closes directly with that literal unit.
No support norm is inverted. Every terminal
is an ordinary QQ[nu,x] seven-numerator-plus-phi identity and is returned
again through every actual original denominator.
All unreturned work stays unreturned. No replacement pair or retries.
120 seconds / 1 GiB from this first clock; external driver 135 seconds.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter()
DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT={
 'exactMPProducts':0,'paidDenominatorChecks':0,
 'originalDefinitionReturns':0,'oldUnitImageReturns':0,
 'bareissExactDivisions':0,'firstAdjugateCoordinates':0,
 'projectionOriginalReturns':0,'factorProductReturns':0,
 'wholeFieldInverses':0,'fieldPolynomialDivisions':0,
 'fieldSevenTagReturns':0,'fieldSupportPrimaryDivisions':0,
 'fieldOrdinarySevenPlusPhiReturns':0,'fieldActualDenReturns':0
}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('nu','x'),'lex')
np,xpvar=ctx.gens()
ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v)
 data=[(list(map(int,e)),str(c)) for e,c in sorted(v.to_dict().items())]
 return {'degrees':list(map(int,v.degrees())) if v else [-1,-1],
         'totalDegree':int(v.total_degree()) if v else -1,
         'terms':len(data),'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
def up(v):
 d=int(v.degree())
 data=[(i,str(v[i])) for i in range(d+1) if v[i]]
 return {'degree':d,'terms':len(data),
         'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
def exact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
 STAT['exactMPProducts']+=1
 return q
class R:
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=poly(n);d=ONE if d is None else poly(d)
  assert d
  if not n:self.n=ZERO;self.d=ONE;return
  if reduce:
   g=n.gcd(d);n=exact(n,g);d=exact(d,g)
  lc=d.coefficient(0);self.n=n/lc;self.d=d/lc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return R(-self.n,self.d,False)
 def __add__(self,v):
  v=R(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a=exact(self.d,g);b=exact(v.d,g)
  return R(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-R(v)
 def __rsub__(self,v):return R(v)+-self
 def __mul__(self,v):
  v=R(v)
  if not self or not v:return R()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  return R(exact(self.n,g)*exact(v.n,h),
           exact(self.d,h)*exact(v.d,g),False)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);assert v
  return self*R(v.d,v.n,False)
 def __rtruediv__(self,v):return R(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n,False)
 def __eq__(self,v):
  v=R(v);return self.n*v.d==v.n*self.d
def rp(v):
 v=R(v);return {'numerator':pp(v.n),'denominator':pp(v.d)}
def sumR(vals):return sum(vals,R())
def check(a,b):
 assert R(a)==R(b)
 STAT['originalDefinitionReturns']+=1
def pure_nu(p):return all(not int(e[1]) for e in p.to_dict())
def to_u(p):
 p=poly(p);assert pure_nu(p)
 d=max((int(e[0]) for e in p.to_dict()),default=-1)
 c=[fmpq(0)]*(d+1)
 for e,a in p.to_dict().items():c[int(e[0])]=a
 out=fmpq_poly(c)
 assert from_u(out)==p
 return out
def from_u(p):
 return ctx.from_dict({(i,0):p[i] for i in range(int(p.degree())+1) if p[i]})
def coeff_x(p,j):
 return ctx.from_dict({(int(e[0]),0):c for e,c in p.to_dict().items()
                       if int(e[1])==j})

# Complete new two-parameter definitions; these are not cached coefficients.
nu=R(np);xx=R(xpvar)
Om=np+xpvar+1
vv=np-2
AA=2*xpvar+np+2
B0=2*(np+2)*xpvar+(np-2)**2
BB=(np+2)*B0
NN=BB+4*AA
VV=(np+4)*xpvar+(np+2)**2
DD=np*BB-AA*xpvar*VV
MM=3*np*BB+4*np*AA*xpvar-2*AA*xpvar*Om*(np+2)
XX=np*(np-2)+2*xpvar*(Om+np)
CC=np**2*(np-2)+np*(2*np+1)*xpvar-2*xpvar*Om
H9=(MM**2-(5*np*BB+4*DD)*MM+15*np*BB*DD+8*np*AA*xpvar*DD+
    np*AA*vv**2*DD+np*AA*xpvar*vv*MM+AA*BB*XX*CC)
C9=(-6*MM**2+24*DD*MM+2*np*BB*DD-32*DD**2+
    3*np*AA*BB*XX**2+np*AA*vv**2*(np+4)*DD)
Wc=3*BB*(np+1)-AA*vv**2
Gt=(12*np*DD*(2*DD-MM)+AA*BB*XX**3+
    3*np*AA*DD*XX*vv*(np+2))
BASE_DEN=[('nu',np),('A',AA),('B',BB),('N',NN),('D',DD)]
PAID=[
 ('nu',np),('x',xpvar),('nu_minus_2',np-2),
 ('nu_plus_2',np+2),('nu_plus_4',np+4),
 ('A_Delta1',AA),('B0',B0),('B',BB),('N',NN),('D',DD),
 ('Omega',Om),('V_h',VV),('x_plus_nu_Delta2',xpvar+np),
 ('Wc_actual_wC_wD',Wc),('Gtilde_actual_gamma_cube',Gt)
]
paid_cache=set()
def pay_den(d):
 d=poly(d);assert d
 key=str(d)
 if key in paid_cache:return
 left=d
 for _,a in BASE_DEN:
  while int(left.total_degree())>0:
   tick();g=left.gcd(a)
   if int(g.total_degree())==0:break
   left=exact(left,g)
 assert left and int(left.total_degree())==0,('unpaid actual denominator',pp(left))
 paid_cache.add(key);STAT['paidDenominatorChecks']+=1
def paid_rf(v):
 v=R(v);pay_den(v.d);return v

alpha=R(np*BB,4*DD)
nn=R(BB,NN);pi=R(AA,NN);chi=R(AA,BB)
rr=R(2*AA*xpvar*Om,np*BB)
Z=R(np*NN*xpvar,2*DD)
TB=alpha*(nu-2)
LB=R(BB*xpvar*Om,2*DD)
XB=R(BB*XX,4*DD)
Kc=-alpha*rr*(nu+2)
M=R(MM,4*DD)
F=2*alpha+pi*Z
hh=4*alpha-1
J=5*alpha+1+4*pi*Z-3*M
wprod=alpha**2*(nn*(nu+4)**2-(nu-2)**2)/(4*nn)
G=-R(1)/2*(3*alpha*(R(1)/2-M)+chi*XB*(XB**2+3*TB+3*TB**2/(4*alpha)))

# Every listed image is an old unit, with its actual conditional source.
# Gtilde is paid by gamma^3=G and the original gamma unit, not in the bare mean ring.
UNIT_IMAGES=[
 ('alpha',alpha,R(np*BB,4*DD)),
 ('n',nn,R(BB,NN)),('pi',pi,R(AA,NN)),
 ('Z',Z,R(np*NN*xpvar,2*DD)),
 ('delta_T',TB,R(np*BB*vv,4*DD)),
 ('delta_L',LB,R(BB*xpvar*Om,2*DD)),
 ('K',Kc,R(-AA*xpvar*Om*(np+2),2*DD)),
 ('h',hh,R(AA*xpvar*VV,DD)),
 ('S2',TB+2*alpha,alpha*nu),
 ('S6',TB+6*alpha,alpha*(nu+4)),
 ('Delta1',nn*Z+TB+4*alpha,alpha*R(AA)),
 ('Delta2',nn*Z+2*TB+4*alpha,2*alpha*(xx+nu)),
 ('h_plus_2piZ',hh+2*pi*Z,R(AA*xpvar*(np+4)*Om,DD)),
 ('J',J,R(AA*vv*xpvar*Om,2*DD)),
 ('wC_wD',wprod,R(np**2*BB*Wc,16*DD**2)),
 ('G_gamma_cube',G,R(-BB*Gt,128*DD**3))
]
for label,left,right in UNIT_IMAGES:
 check(left,right)
 for value in [left,right]:
  paid_rf(value)
 STAT['oldUnitImageReturns']+=1

# The genuine normalized original quadratic in U,Y=aD,W,Vbar=delta V.
def nq(p):
 U,Y,W,Vb=p
 return (U*((Kc+pi*Z)*Y+alpha*W/2+chi*TB*Vb/2)+
  (R(1)/4-M+F)*Y**2+(alpha-M/2)*Y*W+
  chi*(LB-TB-nn*Z)*Y*Vb/2-alpha*W**2/2+
  pi*Z*W*Vb/2+chi*(alpha+TB+nn*Z)*Vb**2/2)
def polar(p,q):
 return (nq([p[i]+q[i] for i in range(4)])-nq(p)-nq(q))/2
pAB=[R(1)/2,R(),M,XB]
hAB=[R(),R(-1),R(3)/2,TB/(2*alpha)]
pCD=[M+XB/2,3*alpha+TB/2,Z/2,R()]
hCD=[XB/(2*nn),TB/(2*nn),Z/2,-Z]
Hminus=4*polar(pAB,hAB)
Hplus=2*nq(pAB)+2*alpha*nq(hAB)
HCplus=2*nq(pCD)+2*nn*nq(hCD)
HCminus=4*nn*polar(pCD,hCD)
FA=(-3*M**2+3*M+alpha/4-1+
    3*chi*nu*XB**2/2+chi*TB**2*(nu+4)/(8*alpha))
# Both true peripheral cubics are kept as epsilon=1/delta conjugates.
w0=alpha*(nu+4)/2;w1=alpha*(nu-2)/2
k0=Kc+LB/2;k1=LB/2
even=R(3)/2*(w0*(k0**2+k1**2/nn-pi*Z**2)+2*w1*k0*k1/nn)
even-=hh/(8*alpha)*(w0**3+3*w0*w1**2/nn)
odd=R(3)/2*(w1*(k0**2+k1**2/nn-pi*Z**2)+2*w0*k0*k1)
odd-=hh/(8*alpha)*(3*w0**2*w1+w1**3/nn)
odd-=pi*nn*Z**3/2
FS=2*even/alpha**3
FD=2*odd/alpha**3
LABELS=['H_AB_difference_over_a','C_A_minus_C_B_over_a',
        'H_AB_sum','H_CD_sum','delta_H_CD_difference','C_CD_sum_over_alpha3',
        'delta_C_CD_difference_over_alpha3']
RAW=[Hminus,FA,Hplus,HCplus,HCminus,FS,FD]
for value in RAW:paid_rf(value)
RAW_NUM=[v.n for v in RAW];RAW_DEN=[v.d for v in RAW]
check(R(H9),16*R(DD)**2*RAW[0])
check(R(C9),32*R(DD)**2*RAW[1])
Hmult=exact(16*DD**2,RAW_DEN[0])
Cmult=exact(32*DD**2,RAW_DEN[1])
assert Hmult*RAW_NUM[0]==H9 and Cmult*RAW_NUM[1]==C9
STAT['originalDefinitionReturns']+=2
assert tuple(map(int,H9.degrees()))==(9,6)
assert tuple(map(int,C9.degrees()))==(9,6)
assert int(H9.total_degree())==9 and int(C9.total_degree())==9
assert coeff_x(H9,6)==-32*(np+2)*(np+4)
assert coeff_x(C9,6)==16*(np-2)*(3*np**2+16*np+28)
say('new_seven_true_original_definitions',
 labels=LABELS,raw=[rp(v) for v in RAW],H9=pp(H9),C9=pp(C9),
 H9ActualOriginalMultiplier=pp(Hmult),C9ActualOriginalMultiplier=pp(Cmult),
 unitImages=[{'label':name,'actualImage':rp(value)} for name,value,_ in UNIT_IMAGES],
 literalOldAtoms=[{'label':name,'profile':pp(a)} for name,a in PAID],
 fullFifteenNodeBridgeByPublishedOrdinaryIdentities=True,
 completePhysicalHAndHighestRemainImposed=True,
 gammaCubeRelationAndGammaUnitRetained=True,noMUnit=True,
 noOldUnit211Target=True,noNumericalPilot=True)

# One fixed 12x12 matrix; compute only det and adj(M)e0, never full adj.
hc=[to_u(coeff_x(H9,j)) for j in range(7)]
cc=[to_u(coeff_x(C9,j)) for j in range(7)]
UZ=fmpq_poly([]);UO=fmpq_poly([1])
cols=[]
for values in [hc,cc]:
 for shift in range(6):
  cols.append([values[i-shift] if 0<=i-shift<=6 else UZ for i in range(12)])
SM=[[cols[j][i] for j in range(12)] for i in range(12)]
aug=[list(SM[i])+[UO if i==0 else UZ] for i in range(12)]
prev=UO;sgn=1
def uexact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
 STAT['bareissExactDivisions']+=1
 return q
for k in range(11):
 tick()
 pivot=next((i for i in range(k,12) if aug[i][k]),None)
 assert pivot is not None,'fixed new resultant unexpectedly zero'
 if pivot!=k:
  aug[k],aug[pivot]=aug[pivot],aug[k];sgn=-sgn
 p=aug[k][k]
 for i in range(k+1,12):
  aik=aug[i][k]
  for j in range(k+1,13):
   aug[i][j]=uexact(p*aug[i][j]-aik*aug[k][j],prev)
  aug[i][k]=UZ
 prev=p
detPerm=aug[11][11];assert detPerm
first=[UZ for _ in range(12)]
for i in range(11,-1,-1):
 tick()
 rhs=detPerm*aug[i][12]-sum((aug[i][j]*first[j] for j in range(i+1,12)),UZ)
 first[i]=uexact(rhs,aug[i][i])
Res=detPerm*sgn
first=[a*sgn for a in first]
for i in range(12):
 assert sum((SM[i][j]*first[j] for j in range(12)),UZ)==(Res if i==0 else UZ)
 STAT['firstAdjugateCoordinates']+=1
AH=sum((from_u(first[j])*xpvar**j for j in range(6)),ZERO)
AC=sum((from_u(first[j+6])*xpvar**j for j in range(6)),ZERO)
Rmp=from_u(Res)
assert AH*H9+AC*C9==Rmp
proj=[AH*Hmult,AC*Cmult]+[ZERO]*5
assert sum((proj[i]*RAW_NUM[i] for i in range(7)),ZERO)==Rmp
assert sumR(R(proj[i]*RAW_DEN[i])*RAW[i] for i in range(7))==R(Rmp)
STAT['projectionOriginalReturns']+=3
assert int(Res.degree())<=72
say('new_fixed_12_resultant_first_adjugate_original_return',
 fixedCapacity=[6,6],fixedColumnOrder=['x^j H9 j=0..5','x^j C9 j=0..5'],
 resultant=up(Res),firstAdjugateColumn=[up(a) for a in first],
 HMultiplier=pp(AH),CMultiplier=pp(AC),
 allSevenOrdinaryNumeratorMultipliers=[pp(a) for a in proj],
 allSevenActualDenominatorMultipliers=[pp(proj[i]*RAW_DEN[i]) for i in range(7)],
 complete12CoordinatesReturned=True,ordinarySevenNumeratorsReturned=True,
 allActualOriginalDenominatorsReturned=True,fullAdjugateNotComputed=True)
if int(Res.degree())==0:
 assert Res[0]
 say('new_entire_degree_two_original_unit',resultantConstant=str(Res[0]),
     entireNamedDegreeTwoChartExcluded=True,allPhysicalBranchesExcluded=False)
 raise SystemExit(0)

# Full QQ factorization of the one actual R, no factor/root selection.
lead=Res[int(Res.degree())]
Rmonic=Res*(fmpq(1)/lead)
facconst,ff=Rmonic.factor()
factors=[];factorScalar=facconst
for f,mul in ff:
 mul=int(mul);lc=f[int(f.degree())]
 phi=f*(fmpq(1)/lc);factorScalar*=lc**mul
 factors.append((phi,mul))
factors.sort(key=lambda fm:(int(fm[0].degree()),str(fm[0])))
rebuild=fmpq_poly([factorScalar])
for phi,mul in factors:
 rebuild*=phi**mul;STAT['factorProductReturns']+=1
assert rebuild==Rmonic and rebuild*lead==Res
STAT['factorProductReturns']+=1
say('new_resultant_complete_QQ_factors',resultant=up(Res),
 monicResultant=up(Rmonic),factorScalar=str(factorScalar),originalLeading=str(lead),
 factors=[{'index':i,'factor':up(f),'multiplicity':m} for i,(f,m) in enumerate(factors)],
 allOriginalPrimaryMultiplicitiesRetained=True)

def solve_field(phi,multiplicity,index):
 """One whole irreducible QQ field and all x roots, never an embedding."""
 tick();nd=int(phi.degree());assert nd>0 and phi[nd]==1
 def K(v=0):
  return (v if isinstance(v,fmpq_poly) else fmpq_poly([v]))%phi
 KZ=K();KO=K(1);KN=K(fmpq_poly([0,1]))
 def ka(a,b):return (a+b)%phi
 def km(a,b):return (a*b)%phi
 inverses={}
 def ki(v):
  tick();v=K(v);assert v;key=str(v)
  if key in inverses:return inverses[key]
  a,b=phi,v;s0,s1=KZ,KO
  while b:
   q,r=divmod(a,b);assert a==q*b+r
   a,b=b,r;s0,s1=s1,(s0-q*s1)%phi
  assert int(a.degree())==0 and a[0]
  ans=(s0*(fmpq(1)/a[0]))%phi
  assert km(ans,v)==KO
  inverses[key]=ans;STAT['wholeFieldInverses']+=1
  return ans
 def pn(a):
  a=list(a)
  while a and not a[-1]:a.pop()
  return a
 def pa(a,b):
  out=[KZ]*max(len(a),len(b))
  for i in range(len(out)):
   out[i]=ka(a[i] if i<len(a) else KZ,b[i] if i<len(b) else KZ)
  return pn(out)
 def pneg(a):return [-v for v in a]
 def ps(a,b):return pa(a,pneg(b))
 def scale(a,c):return pn([km(v,c) for v in a])
 def pm(a,b):
  if not a or not b:return []
  out=[KZ]*(len(a)+len(b)-1)
  for i,u in enumerate(a):
   if not u:continue
   for j,v in enumerate(b):
    if v:out[i+j]=ka(out[i+j],km(u,v))
  return pn(out)
 def ppow(a,n):
  assert n>=0;out=[KO];a=pn(a)
  while n:
   tick()
   if n&1:out=pm(out,a)
   n//=2
   if n:a=pm(a,a)
  return out
 def pdiv(a,b):
  a=pn(a);b=pn(b);assert b
  before=list(a);v=list(a);q=[KZ]*max(0,len(a)-len(b)+1)
  ilc=ki(b[-1])
  while v and len(v)>=len(b):
   tick();d=len(v)-len(b);c=km(v[-1],ilc);q[d]=ka(q[d],c)
   for j,bj in enumerate(b):
    v[j+d]=ka(v[j+d],-km(c,bj))
   v=pn(v)
  q=pn(q)
  assert pa(pm(q,b),v)==before
  STAT['fieldPolynomialDivisions']+=1
  return q,v
 def gcd_plain(a,b):
  a=pn(a);b=pn(b)
  while b:
   _,r=pdiv(a,b);a,b=b,r
  return scale(a,ki(a[-1])) if a else []
 nu_powers=[KO]
 def xp(p):
  out={}
  for e,c in poly(p).to_dict().items():
   en,ex=map(int,e)
   while len(nu_powers)<=en:nu_powers.append(km(nu_powers[-1],KN))
   out[ex]=ka(out.get(ex,KZ),km(K(c),nu_powers[en]))
  if not out:return []
  arr=[KZ]*(max(out)+1)
  for j,c in out.items():arr[j]=c
  return pn(arr)
 def lift(a):
  out={}
  for j,c in enumerate(pn(a)):
   for i in range(int(c.degree())+1):
    if c[i]:out[(i,j)]=c[i]
  return ctx.from_dict(out)
 def kp(a):
  a=pn(a)
  data=[(j,[(i,str(c[i])) for i in range(int(c.degree())+1) if c[i]])
        for j,c in enumerate(a) if c]
  return {'xDegree':len(a)-1,'xTerms':len(data),
          'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 rawnum=[xp(p) for p in RAW_NUM]
 atom_values=[xp(p) for _,p in PAID]
 phiMP=from_u(phi)
 def ztags():return [[] for _ in range(7)]
 def unit_tag(j):
  out=ztags();out[j]=[KO];return out
 def addtag(a,b):return [pa(a[i],b[i]) for i in range(7)]
 def multag(a,b):return [pm(v,b) for v in a]
 def negtag(a):return [pneg(v) for v in a]
 def ret(value,tags):
  assert pn(value)==pn(sum_polys([pm(tags[i],rawnum[i]) for i in range(7)]))
  STAT['fieldSevenTagReturns']+=1
 def sum_polys(values):
  out=[]
  for v in values:out=pa(out,v)
  return out
 def finish(value,tags,literalTarget,status,reason,selected,power):
  ret(value,tags)
  assert xp(literalTarget)==pn(value)
  lifted=[lift(v) for v in tags]
  difference=literalTarget-sum((lifted[i]*RAW_NUM[i] for i in range(7)),ZERO)
  phiTag=exact(difference,phiMP)
  assert sum((lifted[i]*RAW_NUM[i] for i in range(7)),ZERO)+phiTag*phiMP==literalTarget
  STAT['fieldOrdinarySevenPlusPhiReturns']+=1
  rawtags=[lifted[i]*RAW_DEN[i] for i in range(7)]
  assert sumR(R(rawtags[i])*RAW[i] for i in range(7))+R(phiTag*phiMP)==R(literalTarget)
  STAT['fieldActualDenReturns']+=7
  say('new_whole_QQ_field_literal_old_unit_original_return',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,wholeFieldDegree=nd,
   status=status,reason=reason,targetPower=power,selectedLiteralOldAtoms=selected,
   fieldTarget=kp(value),literalTarget=pp(literalTarget),
   originalNumeratorMultipliers=[pp(v) for v in lifted],
   actualOriginalDenominatorMultipliers=[pp(v) for v in rawtags],
   fieldMultiplier=pp(phiTag),
   ordinarySevenPlusPhiIdentityReturned=True,allSevenActualDenominatorsReturned=True,
   allFieldEmbeddingsAndAllXRootsRetained=True,
   oldUnitLiteralNotMerelyCanonicalResidue=True,
   originalFactorMultiplicityRetainedForPrimaryLift=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':status,'reason':reason,'selectedOldAtoms':selected,'targetPower':power}

 # Entire fields forbidden by an actual old unit are handled without
 # constructing a quotient whose paid constant leading coefficient is zero.
 for j,((label,atom),value) in enumerate(zip(PAID,atom_values)):
  if not value:
   return finish([],ztags(),atom,'paid-forbidden','whole-old-unit-polynomial-zero',[label],1)
 hfield=xp(H9)
 assert len(hfield)==7
 assert hfield[-1]==km(K(-32),km(KN+K(2),KN+K(4)))
 qmonic=scale(hfield,ki(hfield[-1]))
 assert len(qmonic)==7 and qmonic[-1]==KO
 say('new_whole_QQ_field_complete_x_six_environment',
  factorIndex=index,factor=up(phi),multiplicity=multiplicity,wholeFieldDegree=nd,
  monicXPolynomial=kp(qmonic),freeXDimension=6,
  oldAtoms=[{'label':name,'value':kp(v)} for (name,_),v in zip(PAID,atom_values)],
  noSupportNormInverse=True,allXRootsAndMultiplicitiesRetained=True)

 # Fixed order, no reordering from observed values. All numerators are
 # equivalent to the seven true originals on the already-paid denominators.
 g=[];gt=ztags();used=[]
 for j in range(7):
  b=list(rawnum[j]);bt=unit_tag(j)
  while b:
   q,r=pdiv(g,b)
   rt=addtag(gt,negtag(multag(bt,q)));ret(r,rt)
   g,b=b,r;gt,bt=bt,rt
  if g:
   iv=ki(g[-1]);g=scale(g,iv);gt=[scale(a,iv) for a in gt]
   ret(g,gt)
  used.append(j)
  say('new_whole_QQ_field_fixed_original_gcd_checkpoint',
   factorIndex=index,originalIndex=j,originalLabel=LABELS[j],
   gcd=kp(g),wholeFieldDegree=nd,allXRootsAndMultiplicitiesRetained=True)
  if g and len(g)==1:break
 assert g and len(g)-1<=6
 if len(g)==1:
  assert g==[KO]
  return finish(g,gt,ONE,'closed','fixed-seven-original-gcd-one',[],0)

 # The one prescribed positive support target. Only needed literal old
 # atoms are selected, in their declared order; exponent is always 6.
 rem=list(g);selected=[];selected_values=[];selected_polys=[]
 for (label,atom),value in zip(PAID,atom_values):
  first=True
  while rem and len(rem)>1:
   d=gcd_plain(rem,value)
   if len(d)<=1:break
   rem,rrr=pdiv(rem,d);assert not rrr
   STAT['fieldSupportPrimaryDivisions']+=1
   if first:
    selected.append(label);selected_values.append(value);selected_polys.append(atom);first=False
  if len(rem)<=1:break
 if len(rem)>1:
  say('new_whole_QQ_field_unpaid_fiber_retained',
   factorIndex=index,factor=up(phi),multiplicity=multiplicity,wholeFieldDegree=nd,
   allSevenOriginalsUsed=used,completeJointGcd=kp(g),unpaidRemainder=kp(rem),
   usedOldAtoms=selected,allRemainingXRootsAndPrimaryMultiplicityRetained=True,
   noReplacementTargetOrTail=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'retained','unpaidGcd':kp(rem)}
 assert rem and len(rem)==1
 fieldProduct=[KO];literalProduct=ONE
 for value,atom in zip(selected_values,selected_polys):
  fieldProduct=pm(fieldProduct,value);literalProduct*=atom
 assert xp(literalProduct)==fieldProduct
 target=ppow(fieldProduct,6)
 literalTarget=literalProduct**6
 assert xp(literalTarget)==target
 multiplier,remainder=pdiv(target,g);assert not remainder
 tags=multag(gt,multiplier);ret(target,tags)
 return finish(target,tags,literalTarget,'closed',
               'complete-joint-gcd-supported-on-literal-old-units',selected,6)

outcomes=[]
for index,(phi,multiplicity) in enumerate(factors):
 tick();outcomes.append(solve_field(phi,multiplicity,index))
retained=[v['index'] for v in outcomes if v['status']=='retained']
closed=[v['index'] for v in outcomes if v['status']=='closed']
absent=[v['index'] for v in outcomes if v['status']=='paid-forbidden']
remaining=fmpq_poly([1])
for j in retained:
 remaining*=factors[j][0]**factors[j][1]
say('new_degree_two_seven_original_complete_outcome',
 sourceScope='characteristic-zero unit1^4 zero-degree-two exact published chart',
 resultantsComputed=1,factorCount=len(factors),closed=closed,paidForbidden=absent,
 retained=retained,remainingNecessaryNuCover=up(remaining),
 allFactorsAndOriginalMultiplicitiesAccountedFor=True,
 entireNamedDegreeTwoChartExcluded=not retained,
 wholeR150OrISPExcluded=False,
 noMathematicalFileDependencies=True,noOldFrozenTargetResumed=True,
 allTerminalReturnsAreOrdinarySevenPlusPhiAndActualRawDenominators=True)
