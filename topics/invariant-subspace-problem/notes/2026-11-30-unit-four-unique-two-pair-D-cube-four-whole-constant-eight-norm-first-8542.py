#!/usr/bin/env python3
"""FIRST / UNEXECUTED: unique 2+2 half graph, WHOLE D^3=4 face.
Whole K=QQ[theta]/(theta^3-2), all three embeddings; sigma^2 is retained.
New actual h/k units give the true free-eight (sigma,h,k) environment.
ALL eight actual dual-valued sources are formed before source Euclid.
For F_i=A_i+sigma B_i, only the ordinary norm A_i^2 is used.
Fixed order: FA0,FA1,FB0,FB1,M1,M2,M3,Nzero.
Entire K[t] extended gcd; sole target 1 or literal W_old^degree(g).
No root splitting, coefficient norm inversion, pilot, or old target replay.
120 sec / 1 GiB from FIRST clock; external limit at most 135 sec.
Root rule 12: known implementation repairs are separately recorded runs.
"""
import hashlib,json,resource,signal,sys,time
START=time.perf_counter()
DEADLINE=START+120.0
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120.0)
from flint import fmpq,fmpq_poly

STAT={'constantInverses':0,'constantOrdinaryBasisReturns':0,
 'polynomialDivisions':0,'linearDenominatorDivisions':0,
 'oldDefinitionInverses':0,'fractionNormalizations':0,
 'basisOrdinaryReturns':0,'freeEightProducts':0,'ordinaryDAGNodes':0,
 'originalIdentityReturns':0,'dualScalarReturns':0,
 'normNumeratorReturns':0,'sourceBezoutReturns':0,
 'positivePowerDivisions':0,'actualOldDenominatorReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 120-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
F0=fmpq(0);F1=fmpq(1)
class C:
 __slots__=('c',)
 def __init__(self,a=0,b=0,c=0):
  if isinstance(a,C):
   assert b==0 and c==0;self.c=a.c
  else:self.c=(fmpq(a),fmpq(b),fmpq(c))
 def __bool__(self):return any(self.c)
 def __neg__(self):return C(*[-v for v in self.c])
 def __add__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  o=C(o);return C(*[a+b for a,b in zip(self.c,o.c)])
 __radd__=__add__
 def __sub__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  return self+(-C(o))
 def __rsub__(self,o):return C(o)-self
 def __mul__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  o=C(o);a,b,c=self.c;d,e,f=o.c
  return C(a*d+2*(b*f+c*e),a*e+b*d+2*c*f,a*f+b*e+c*d)
 __rmul__=__mul__
 def inv(self):
  tick();assert self
  a,b,c=self.c
  norm=a*a*a+2*b*b*b+4*c*c*c-6*a*b*c
  assert norm
  out=C((a*a-2*b*c)/norm,(2*c*c-a*b)/norm,(b*b-a*c)/norm)
  assert self*out==C(1)
  STAT['constantInverses']+=1
  return out
 def __truediv__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  return self*C(o).inv()
 def __rtruediv__(self,o):return C(o)*self.inv()
 def __pow__(self,n):
  n=int(n)
  if n<0:return self.inv()**(-n)
  a,b=self,C(1)
  while n:
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b
 def __eq__(self,o):
  if not isinstance(o,(C,int,fmpq)):return False
  return self.c==C(o).c
CZERO=C(0);CONE=C(1);TH=C(0,1,0);DC=TH**2
assert TH**3==C(2) and DC**3==C(4)

# These nine ordinary products are the COMPLETE constant algebra table.
# For arbitrary polynomials in t, an unreduced theta product has degree
# <=4; its ordinary (theta^3-2) quotient is raw[3]+raw[4]*theta.
CONST_BASIS=[C(1),TH,TH**2]
CONST_QUOTIENTS=[]
for i in range(3):
 row=[]
 for j in range(3):
  raw=[F0]*5;raw[i+j]=F1
  quotient=(raw[3],raw[4])
  rem=C(raw[0]+2*raw[3],raw[1]+2*raw[4],raw[2])
  assert CONST_BASIS[i]*CONST_BASIS[j]==rem
  row.append(quotient);STAT['constantOrdinaryBasisReturns']+=1
 CONST_QUOTIENTS.append(row)

ZZ=fmpq_poly([0]);OO=fmpq_poly([1]);TP=fmpq_poly([0,1])
def upq(x):return x if isinstance(x,fmpq_poly) else fmpq_poly([fmpq(x)])
class KP:
 __slots__=('p',)
 def __init__(self,a=0,b=0,c=0):
  self.p=(upq(a),upq(b),upq(c))
 @staticmethod
 def scalar(x):
  x=C(x);return KP(*[upq(v) for v in x.c])
 @staticmethod
 def coeffs(v):
  if not v:return KP()
  return KP(*[fmpq_poly([x.c[j] for x in v]) for j in range(3)])
 def degree(self):return max(int(p.degree()) for p in self.p)
 def coeff(self,i):return C(*[p[i] for p in self.p])
 def __bool__(self):return any(self.p)
 def __neg__(self):return KP(*[-p for p in self.p])
 def __add__(self,o):
  if not isinstance(o,(KP,C,int,fmpq)):return NotImplemented
  o=kpoly(o);return KP(*[a+b for a,b in zip(self.p,o.p)])
 __radd__=__add__
 def __sub__(self,o):
  if not isinstance(o,(KP,C,int,fmpq)):return NotImplemented
  return self+(-kpoly(o))
 def __rsub__(self,o):return kpoly(o)-self
 def __mul__(self,o):
  if not isinstance(o,(KP,C,int,fmpq)):return NotImplemented
  o=kpoly(o);a,b,c=self.p;d,e,f=o.p
  return KP(a*d+2*(b*f+c*e),a*e+b*d+2*c*f,a*f+b*e+c*d)
 __rmul__=__mul__
 def mulconstant(self,c):return self*KP.scalar(c)
 def monomial(self,c,shift):
  tick();p=self.mulconstant(c)
  if not shift:return p
  return KP(*[fmpq_poly([F0]*shift+[q[i] for i in range(int(q.degree())+1)])
              if q else ZZ for q in p.p])
 def __truediv__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  return self.mulconstant(C(o).inv())
 def __pow__(self,n):
  n=int(n);assert n>=0
  a,b=self,KP.scalar(1)
  while n:
   tick()
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b
 def __eq__(self,o):
  if not isinstance(o,(KP,C,int,fmpq)):return False
  return self.p==kpoly(o).p
def kpoly(x):return x if isinstance(x,KP) else KP.scalar(x)
PZERO=KP();PONE=KP.scalar(1);TT=KP(TP)
def degree(x):return kpoly(x).degree()
def divpoly(a,b):
 tick();assert b
 d=b.degree();r=a
 if d==0:
  out=a/b.coeff(0)
  assert a==out*b
  STAT['polynomialDivisions']+=1
  return out,PZERO
 q=[CZERO]*(max(-1,a.degree()-d)+1)
 invlc=b.coeff(d).inv()
 while r and r.degree()>=d:
  tick();j=r.degree()-d;c=r.coeff(r.degree())*invlc
  q[j]=q[j]+c;r=r-b.monomial(c,j)
 out=KP.coeffs(q)
 assert a==out*b+r
 STAT['polynomialDivisions']+=1
 return out,r
def exdiv(a,b):
 q,r=divpoly(a,b);assert not r
 return q
def divlinear(a,root):
 tick();n=a.degree()
 if n<1:
  return PZERO,a.coeff(0) if n==0 else CZERO
 out=[CZERO]*n;acc=a.coeff(n);out[n-1]=acc
 for j in range(n-1,0,-1):
  acc=a.coeff(j)+root*acc;out[j-1]=acc
 rem=a.coeff(0)+root*acc
 q=KP.coeffs(out)
 assert a==(TT-root)*q+rem
 STAT['linearDenominatorDivisions']+=1
 return q,rem
def profile(p):
 p=kpoly(p)
 seq=[[str(c) for c in p.coeff(i).c] for i in range(p.degree()+1)]
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degree':p.degree(),'terms':sum(bool(p.coeff(i)) for i in range(p.degree()+1)),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}

CD=3*DC-4
assert CD*(CD**2+12*CD+48)==44
ROOTS=[C(0),C(1),C(-1),TH,-TH,C(2)/CD,-C(2)/CD,TH/2,-TH/2]
ATOM_LABELS=['t','t-minus-one','t-plus-one','t-minus-theta','t-plus-theta',
 't-minus-two-over-cD','t-plus-two-over-cD',
 't-minus-theta-over-two','t-plus-theta-over-two']
ATOMS=[TT-r for r in ROOTS]
assert all(ROOTS[i]!=ROOTS[j] for i in range(9) for j in range(i))
EZ=(0,)*9
POWER_CACHE={(i,0):PONE for i in range(9)}
def atom_power(i,n):
 key=(i,n)
 if key not in POWER_CACHE:POWER_CACHE[key]=ATOMS[i]**n
 return POWER_CACHE[key]
def denominator(exp):
 p=PONE
 for i,n in enumerate(exp):
  if n:p=p*atom_power(i,n)
 return p

# Definition arithmetic uses ONLY powers of the nine PROVED linear atoms.
# No K[t] gcd or source ideal calculation occurs here.
class Loc:
 __slots__=('n','e')
 def __init__(self,n=0,e=EZ):
  if isinstance(n,Loc):
   assert e==EZ;self.n,self.e=n.n,n.e;return
  n=kpoly(n);e=list(e)
  if not n:self.n,self.e=PZERO,EZ;return
  for i in range(9):
   while e[i]:
    qq,rr=divlinear(n,ROOTS[i])
    if rr:break
    n=qq;e[i]-=1
  self.n,self.e=n,tuple(e);STAT['fractionNormalizations']+=1
 def __bool__(self):return bool(self.n)
 def __neg__(self):return Loc(-self.n,self.e)
 def __add__(self,o):
  if not isinstance(o,(Loc,KP,C,int,fmpq)):return NotImplemented
  o=loc(o)
  if not self:return o
  if not o:return self
  e=tuple(max(a,b) for a,b in zip(self.e,o.e))
  a=denominator(tuple(c-b for c,b in zip(e,self.e)))
  b=denominator(tuple(c-b for c,b in zip(e,o.e)))
  return Loc(self.n*a+o.n*b,e)
 __radd__=__add__
 def __sub__(self,o):
  if not isinstance(o,(Loc,KP,C,int,fmpq)):return NotImplemented
  return self+(-loc(o))
 def __rsub__(self,o):return loc(o)-self
 def __mul__(self,o):
  if not isinstance(o,(Loc,KP,C,int,fmpq)):return NotImplemented
  o=loc(o)
  if not self or not o:return Loc(0)
  return Loc(self.n*o.n,tuple(a+b for a,b in zip(self.e,o.e)))
 __rmul__=__mul__
 def __truediv__(self,o):
  if not isinstance(o,(C,int,fmpq)):return NotImplemented
  return Loc(self.n/C(o),self.e)
 def __pow__(self,n):
  n=int(n);assert n>=0
  return Loc(self.n**n,tuple(n*v for v in self.e))
 def __eq__(self,o):
  if not isinstance(o,(Loc,KP,C,int,fmpq)):return False
  o=loc(o);return self.n==o.n and self.e==o.e
 def den(self):return denominator(self.e)
def loc(x):return x if isinstance(x,Loc) else Loc(x)
DEFINITION_INV=[]
def old_inverse(poly,label):
 poly=kpoly(poly);assert poly
 r=poly;e=[0]*9
 for i in range(9):
  while r.degree()>0:
   qq,rr=divlinear(r,ROOTS[i])
   if rr:break
   r=qq;e[i]+=1
 assert r.degree()==0,('unpaid definition inverse',label,profile(r))
 c=r.coeff(0)
 assert poly==denominator(e)*c
 out=Loc(KP.scalar(c.inv()),tuple(e))
 assert loc(poly)*out==Loc(1)
 DEFINITION_INV.append((label,poly,tuple(e),c))
 STAT['oldDefinitionInverses']+=1
 return out
def paid_inverse_coefficient(f,label):
 f=loc(f);return old_inverse(f.n,label)*f.den()
def lprofile(f):
 f=loc(f);return {'numerator':profile(f.n),'oldAtomExponents':list(f.e)}

LL=TT**2-1
ETA=TT**2-DC
EM=CD*TT-2
EP=CD*TT+2
IVT=old_inverse(TT,'old-t')
IVL=old_inverse(LL,'old-L')
IVEM=old_inverse(EM,'old-ell-minus')
IVEP=old_inverse(EP,'old-ell-plus')
IVTP=old_inverse(TT+1,'old-t-plus-one')
AH0=-loc((TT+TH)*(2*TT-TH)**2)*IVEM/4
AH1=2*loc(LL*(DC*TT-1))*IVEM**2
BK0=-loc((TT-TH)*(2*TT+TH)**2)*IVEP/4
BK1=2*loc(LL*(DC*TT+1))*IVEP**2
IAH0=paid_inverse_coefficient(AH0,'old-h-square-constant')
IBK0=paid_inverse_coefficient(BK0,'old-k-square-constant')
RH0=8*loc(3*DC-4*TT**2)*IVL
RH1=16*loc(DC)*IVL*IVT
DH0=16*IVL*IVT
DH1=16*IVL*IVT**2
HH0=-loc(ETA*(4*TT**2-DC))*IVL*IVT/2
HH1=loc(DC*(2*TT**2-DC))*IVL*IVT**2/2
XX0=4*loc(EM)*IVL*IVT
XX1=8*loc(DC*TT-1)*IVL*IVT**2
YY0=4*loc(EP)*IVL*IVT
YY1=8*loc(DC*TT+1)*IVL*IVT**2
IX0=paid_inverse_coefficient(XX0,'old-X-constant')
IY0=paid_inverse_coefficient(YY0,'old-Y-constant')

QGEN=[
 {(2,0,0):Loc(1)},
 {(0,2,0):Loc(1),(0,0,0):-AH0,(1,0,0):-AH1},
 {(0,0,2):Loc(1),(0,0,0):-BK0,(1,0,0):-BK1}
]
def clean(p):return {e:c for e,c in p.items() if c}
def pa(a,b):
 r=dict(a)
 for e,c in b.items():r[e]=r.get(e,Loc(0))+c
 return clean(r)
def pn(a):return {e:-c for e,c in a.items()}
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
 r={}
 for e,c in a.items():
  for f,dv in b.items():
   ef=tuple(e[j]+f[j] for j in range(3))
   r[ef]=r.get(ef,Loc(0))+c*dv
 return clean(r)
def reduce_ordinary(a):
 a=clean(a);r=dict(a);qs=[{}, {}, {}]
 # q_h/q_k coefficients depend on sigma; sigma^2 is reduced LAST.
 for j in (2,1,0):
  while True:
   candidates=[e for e in r if e[j]>=2]
   if not candidates:break
   tick();e=max(candidates);c=r[e]
   f=list(e);f[j]-=2;f=tuple(f);mon={f:c}
   qs[j]=pa(qs[j],mon);r=ps(r,pm(mon,QGEN[j]))
 back=dict(r)
 for q,g in zip(qs,QGEN):back=pa(back,pm(q,g))
 assert back==a
 assert all(max(e)<=1 for e in r)
 return r,qs
BITS=[(i&1,(i>>1)&1,(i>>2)&1) for i in range(8)]
def bix(e):
 assert all(v in (0,1) for v in e)
 return e[0]+2*e[1]+4*e[2]
TABLE=[];BASIS_QUOTIENTS=[]
for i in range(8):
 row=[];qrow=[]
 for j in range(8):
  mon=tuple(BITS[i][a]+BITS[j][a] for a in range(3))
  rem,qq=reduce_ordinary({mon:Loc(1)})
  cv=[Loc(0) for _ in range(8)]
  for e,c in rem.items():cv[bix(e)]=c
  row.append(tuple(cv));qrow.append(qq)
  STAT['basisOrdinaryReturns']+=1
 TABLE.append(row);BASIS_QUOTIENTS.append(qrow)

# Every operation retains the ordinary q_sigma/q_h/q_k provenance DAG.
# Coefficient operations use the COMPLETE nine-entry constant table and
# its ordinary (theta^3-2) quotient, never a chosen embedding.
ARENA=[]
class A8:
 __slots__=('c','pid')
 def __init__(self,c,op):
  self.c=tuple(c);self.pid=len(ARENA)
  ARENA.append((op,self.c));STAT['ordinaryDAGNodes']+=1
 @staticmethod
 def scalar(x):
  x=loc(x)
  return A8((x,)+tuple(Loc(0) for _ in range(7)),('scalar',x))
 @staticmethod
 def basis(i):
  return A8(tuple(Loc(int(j==i)) for j in range(8)),('basis',int(i)))
 def __bool__(self):return any(self.c)
 def __neg__(self):return A8(tuple(-x for x in self.c),('neg',self.pid))
 def __add__(self,o):
  o=o if isinstance(o,A8) else A8.scalar(o)
  if not self:return o
  if not o:return self
  return A8(tuple(x+y for x,y in zip(self.c,o.c)),('add',self.pid,o.pid))
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,A8) else -A8.scalar(o))
 def __rsub__(self,o):return A8.scalar(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,A8) else A8.scalar(o)
  if not self or not o:return AZERO
  c=[Loc(0) for _ in range(8)]
  for i,a in enumerate(self.c):
   if a:
    for j,b in enumerate(o.c):
     if b:
      ab=a*b
      for k,v in enumerate(TABLE[i][j]):
       if v:c[k]=c[k]+ab*v
  STAT['freeEightProducts']+=1
  return A8(tuple(c),('mul',self.pid,o.pid))
 __rmul__=__mul__
 def __truediv__(self,o):
  if not isinstance(o,(C,int,fmpq)):
   raise ValueError('no unknown inverse in free-eight algebra')
  return self*A8.scalar(C(o).inv())
 def __pow__(self,n):
  n=int(n);assert n>=0;a,b=self,AONE
  while n:
   tick()
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b
 def __eq__(self,o):
  o=o if isinstance(o,A8) else A8.scalar(o)
  return self.c==o.c
 def dual(self,label):
  assert not any(self.c[2:]),('non-dual original scalar',label)
  STAT['dualScalarReturns']+=1
  return self.c[0],self.c[1]
AZERO=A8.scalar(0);AONE=A8.scalar(1)
ID_RETURNS=[]
def original_return(label,a,b=0):
 a=a if isinstance(a,A8) else A8.scalar(a)
 b=b if isinstance(b,A8) else A8.scalar(b)
 assert a==b,('ordinary original identity',label)
 ID_RETURNS.append((label,a.pid,b.pid))
 STAT['originalIdentityReturns']+=1

ss=A8.basis(1);hh=A8.basis(2);kk=A8.basis(4)
tt=A8.scalar(TT);dc=A8.scalar(DC);ee=A8.scalar(ETA);nn=dc-2
rho=(tt-ss)/DC
invrho=DC*(A8.scalar(IVT)+ss*A8.scalar(IVT**2))
xx=A8.scalar(XX0)+ss*A8.scalar(XX1)
yy=A8.scalar(YY0)+ss*A8.scalar(YY1)
AA=A8.scalar(IX0)-ss*A8.scalar(XX1*IX0**2)
BB=A8.scalar(IY0)-ss*A8.scalar(YY1*IY0**2)
rpar=A8.scalar(RH0)+ss*A8.scalar(RH1)
dpar=A8.scalar(DH0)+ss*A8.scalar(DH1)
Hpar=A8.scalar(HH0)+ss*A8.scalar(HH1)
ih2=A8.scalar(IAH0)-ss*A8.scalar(AH1*IAH0**2)
ik2=A8.scalar(IBK0)-ss*A8.scalar(BK1*IBK0**2)
zz=Hpar*hh*kk*ih2*ik2
ell=(tt**2+ee)/DC
pj=1-2*tt/DC
qj=1+2*tt/DC
CP=4*(tt*(tt+2)+ee)*A8.scalar(IVTP)+ell*(rpar-dpar)/2+8*pj*Hpar
CQ=-4*ell*hh*xx-8*pj*kk*zz
CR=4*ell*kk*yy-8*qj*hh*zz
CS=16*zz
original_return('whole-constant-cubic',dc**3,4)
original_return('whole-sigma-square-zero',ss**2,0)
original_return('sigma-definition',ss,tt-dc*rho)
original_return('whole-rho-quadratic',dc*rho**2-2*tt*rho+1+ee*dc**2/4,0)
original_return('rho-complete-finite-inverse',rho*invrho,1)
original_return('A-X-original',AA*xx,1)
original_return('B-Y-original',BB*yy,1)
original_return('h-square-original',hh**2,(1-16*AA)/4)
original_return('k-square-original',kk**2,(1-16*BB)/4)
original_return('h-square-finite-inverse',hh**2*ih2,1)
original_return('k-square-finite-inverse',kk**2*ik2,1)
original_return('z-original-same-point',hh*kk*zz,Hpar)
original_return('eta-original-definition',4*AA*BB*zz**2,ee)
original_return('r-original',xx+yy-32,rpar)
original_return('d-original',yy-xx,dpar)
original_return('D-original-definition',dc,tt**2-ee)
original_return('r-reciprocal-original',rpar,
 16*tt*A8.scalar(IVL)*invrho-8*(3*tt**2+ee)*A8.scalar(IVL))
original_return('d-reciprocal-original',dpar,4*dc**2*A8.scalar(IVL)*invrho)
original_return('H-reciprocal-original',Hpar,
 (tt**2+ee)*A8.scalar(IVL)*invrho/2
 -tt*(tt**2+3*ee)*A8.scalar(IVL)/2)
original_return('true-mean-J-zero',
 8*dc**2+A8.scalar(LL)*(tt**2+ee)*rpar-32*tt*A8.scalar(LL)*Hpar,0)
original_return('new-general-weighted-trace-linear',
 2*dc**2*(rpar+8*(3*tt**2+ee)*A8.scalar(IVL))
 -8*tt*dpar,0)

WEIGHTS=[AONE/4-hh/2,AONE/4+hh/2,AONE/4-kk/2,AONE/4+kk/2]
original_return('weight-sum',sum(WEIGHTS,AZERO),1)
original_return('first-weight-product',WEIGHTS[0]*WEIGHTS[1],AA)
original_return('second-weight-product',WEIGHTS[2]*WEIGHTS[3],BB)
G=[[AZERO for _ in range(4)] for _ in range(4)]
G[0][1]=G[1][0]=(tt+1)*xx
G[2][3]=G[3][2]=(tt-1)*yy
EA=[WEIGHTS[1],-WEIGHTS[0]]
EB=[WEIGHTS[3],-WEIGHTS[2]]
for i in range(2):
 for j in range(2):
  value=CP+CQ*EA[i]+CR*EB[j]+CS*EA[i]*EB[j]
  G[i][j+2]=G[j+2][i]=value
def tau(v):return sum((WEIGHTS[i]*v[i] for i in range(4)),AZERO)
def Dapply(v):
 return [sum((G[i][j]*WEIGHTS[j]*v[j] for j in range(4)),AZERO) for i in range(4)]
DV=[tau(row) for row in G];FF=tau(DV)/2;DDV=Dapply(DV)
MEAN=[]
for i in range(4):
 value=tau([x*x for x in G[i]])-2*DDV[i]-2*DV[i]**2+4*FF*DV[i]
 MEAN.append(value);original_return('full-original-mean-'+str(i),value,0)
def Pvalue(v):
 m=tau(v)
 return tau([x**3 for x in v])/2-3*m*tau([x*x for x in v])/2+m**3
def Nvalue(v):
 m=tau(v)
 return (tau([(DV[i]-FF)*v[i]**2 for i in range(4)])/2
  -m*tau([DV[i]*v[i] for i in range(4)])+FF*m*m
  +tau([v[i]*x for i,x in enumerate(Dapply(v))])/4)
PN=[Pvalue(row) for row in G]
NN=[Nvalue(row) for row in G]
TN=tau(NN)
A4N=dc**4+(ee+4)*dc**3-2*ee*dc**2-12*dc-24
B3N=-dc**3+4*ee*dc+16*dc+16*ee
PSIN=tt*A4N+3*B3N*rho
EXPECTED_TN=2*nn**2*PSIN*A8.scalar(IVL**2)*invrho**2/DC
original_return('full-weighted-N-original',TN,EXPECTED_TN)
original_return('full-F-original',FF,
 nn*(4*tt*rho-tt**2-ee)*A8.scalar(IVL)*invrho/2)
original_return('new-weighted-node-trace-original',tau(PN)-2*TN,0)
say('complete-whole-cubic-square-zero-original-Gram-and-node-definitions',
 constantFieldDegree=3,sigmaNilpotentExponent=2,
 actualFreeEightDimension=8,ordinaryBasisProducts=64,
 actualFullMeans=4,actualCompletePAndNRows=4,
 samePointZRecoveredByOldHKUnits=True,
 noConstantEmbeddingOrSigmaReductionChosen=True,
 originalIdentityCount=len(ID_RETURNS),definitionOldInverses=len(DEFINITION_INV))

SI=[2*NN[i]**3-TN*PN[i]**2 for i in range(4)]
FA0=(SI[0]+SI[1])/2
FA1=hh*(SI[0]-SI[1])/2
FB0=(SI[2]+SI[3])/2
FB1=kk*(SI[2]-SI[3])/2
LNODE=AONE;PALL=AONE
for n,p in zip(NN,PN):LNODE=LNODE*(2*n);PALL=PALL*p
VV=[];OTHER=[]
for i in range(4):
 prod=AONE
 for j in range(4):
  if j!=i:prod=prod*(2*NN[j])
 OTHER.append(prod);value=PN[i]*prod;VV.append(value)
 original_return('positive-actual-node-ratio-'+str(i),2*NN[i]*value,LNODE*PN[i])
MOMS=[tau([v**j for v in VV])-LNODE**j/2 for j in (1,2,3)]
NZ=Nvalue(VV)
LABELS=['FA0','FA1','FB0','FB1','M1','M2','M3','Nzero']
VALUES=[FA0,FA1,FB0,FB1]+MOMS+[NZ]
DUALS=[v.dual(label) for label,v in zip(LABELS,VALUES)]
RAW=[];SOURCE_DEN=[];NORM_MULT=[];NORM_ID=[]
for label,value,(aa,bb) in zip(LABELS,VALUES,DUALS):
 den=aa.den()**2;raw=aa.n**2
 conj=A8.scalar(aa)-ss*A8.scalar(bb)
 mult=A8.scalar(den)*conj
 original_return('whole-dual-norm-'+label,
  value*conj+A8.scalar(bb**2)*ss**2,A8.scalar(aa**2))
 original_return('actual-norm-numerator-denominator-'+label,
  mult*value+A8.scalar(den)*A8.scalar(bb**2)*ss**2,raw)
 RAW.append(raw);SOURCE_DEN.append(den);NORM_MULT.append(mult)
 NORM_ID.append(ID_RETURNS[-1])
 STAT['normNumeratorReturns']+=1
 STAT['actualOldDenominatorReturns']+=2

OLD_DUAL=[
 ('actual-four-N-product',LNODE),
 ('actual-four-P-product',PALL),
 ('actual-weighted-N-unit',TN)]
OLD_VALUES=[];ZERO_UNITS=[];WOLD=PONE
for atom in ATOMS:WOLD=WOLD*atom
for label,value in OLD_DUAL:
 aa,bb=value.dual(label);OLD_VALUES.append((label,value,aa,bb))
 if not aa:
  original_return('literal-old-unit-square-zero-'+label,value**2,0)
  ZERO_UNITS.append(label)
 WOLD=WOLD*aa.n
 STAT['actualOldDenominatorReturns']+=2
say('all-eight-new-dual-norm-sources-and-full-ordinary-transports',
 sourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
 dualCoefficients=[{'A':lprofile(a),'B':lprofile(b)} for a,b in DUALS],
 actualNormDenominators=[profile(p) for p in SOURCE_DEN],
 provedLinearOldAtoms=[{'label':s,**profile(p)} for s,p in zip(ATOM_LABELS,ATOMS)],
 actualOldUnitConstantTerms=[{'label':s,**lprofile(a)} for s,v,a,b in OLD_VALUES],
 literalOldUnit=profile(WOLD),zeroOriginalUnitImages=ZERO_UNITS,
 allEightSourcesFormedBeforeSourceEuclid=True,
 completeConstantCubicOrdinaryBasisReturns=9,
 completeTriangleOrdinaryBasisReturns=64,
 sigmaSquareZeroNormMultipliersExplicit=True,
 sigmaSetToZero=False,allThreeConstantConjugatesRetained=True,
 positiveScalarSourcesAreNecessaryOnly=True,
 oldUnitConstantTermPaymentByFiniteNilpotentInverse=True,
 completeOriginalLabels='four C_i, four H_i, Ew, Pw, Nw, four means; M=tau(u) is definition',
 allActualParameterDenominatorsUseOnlyProvedLinearAtoms=True,
 noUnknownNormOrFieldEmbeddingSelected=True,
 ordinaryDAGNodes=len(ARENA),originalIdentityCount=len(ID_RETURNS))
if ZERO_UNITS:
 say('complete-named-D-cube-four-scope-excluded-by-old-unit-square-zero',
     zeroOriginalUnitImages=ZERO_UNITS,allEightNormSourcesFormed=True,
     completeOrdinaryOldUnitSquaredReturn=True,
     noSourceIdealEuclideanStepStarted=True,
     noClaimAboutFullUniqueTwoPairOrFullISP=True)
 sys.exit(0)

# ONLY NOW source-ideal arithmetic begins in the ENTIRE K[t].
# No coefficient norm, root embedding, specialization or source reordering.
def bezout(a,b):
 if a and a.degree()==0:
  ia=a.coeff(0).inv();g=PONE;s=KP.scalar(ia);v=PZERO
  assert g==s*a+v*b
  STAT['sourceBezoutReturns']+=1
  return g,s,v
 r0,r1=a,b;s0,s1=PONE,PZERO;t0,t1=PZERO,PONE
 while r1:
  qq,r2=divpoly(r0,r1)
  r0,r1=r1,r2;s0,s1=s1,s0-qq*s1;t0,t1=t1,t0-qq*t1
 if r0:
  lc=r0.coeff(r0.degree());r0,s0,t0=r0/lc,s0/lc,t0/lc
 assert r0==s0*a+t0*b
 STAT['sourceBezoutReturns']+=1
 return r0,s0,t0
GCD=PZERO;TAGS=[PZERO for _ in RAW]
for i,p in enumerate(RAW):
 gg,aa,bb=bezout(GCD,p)
 TAGS=[aa*q for q in TAGS];TAGS[i]=TAGS[i]+bb;GCD=gg
 assert GCD==sum((TAGS[j]*RAW[j] for j in range(8)),PZERO)
 say('fixed-entire-constant-field-eight-source-prefix',
     sourceIndex=i,sourceLabel=LABELS[i],gcd=profile(GCD),
     completeOrdinaryEightNumeratorReturn=True,
     constantFieldDegree=3,allConstantConjugatesRetained=True,
     noRootOrSourceOrderChanged=True)
assert GCD==sum((TAGS[i]*RAW[i] for i in range(8)),PZERO)
# This exact polynomial identity is composed with all EIGHT already
# checked NORM_ID returns.  The ordinary final multipliers are
# TAGS[i]*SOURCE_DEN[i]*(A_i-sigma*B_i), plus the displayed sigma^2
# multipliers.  ARENA and the 64+9 ordinary basis identities return
# q_sigma,q_h,q_k and theta^3-2.  No huge final multiplier is expanded.
FINAL_NORM_DAG=[(TAGS[i],NORM_ID[i],NORM_MULT[i].pid) for i in range(8)]
say('complete-eight-norm-gcd-and-original-denominator-return',
 gcd=profile(GCD),actualEightNumeratorMultipliers=[profile(p) for p in TAGS],
 allEightNormNumeratorIdentitiesAlreadyReturned=True,
 actualDenominatorsComposedThroughExplicitNormMultipliers=True,
 fullOriginalFifteenSourceAndConstantCubicOrdinaryDAGComplete=True,
 noSigmaZeroShortcut=True,allPrimaryThicknessRetained=True,
 largeExpandedFinalOriginalMultipliersComputed=False)
if not GCD:
 say('complete-fixed-input-with-entire-D-cube-four-face-retained',
     reason='all-eight-new-norm-polynomials-identically-zero',
     completeNamedScopeExcluded=False,allConstantEmbeddingsAndNilpotentsRetained=True)
 sys.exit(0)
if GCD.degree()==0:
 assert GCD==PONE
 say('complete-named-D-cube-four-scope-excluded',
     literalOldUnitPower=0,literalTarget='1',
     completeOrdinaryEightNormAndActualDenominatorReturn=True,
     completeOriginalFifteenSourcePlusConstantCubicDAG=True,
     allThreeConstantConjugatesAndWholeSigmaThicknessCovered=True,
     noClaimAboutFullUniqueTwoPairOrFullISP=True)
 sys.exit(0)

# The ONLY positive target is literally WOLD^degree(GCD).
# K products carry their ordinary (theta^3-2) quotients by CONST_QUOTIENTS.
# Thus the power DAG gives the literal full ordinary product, NOT merely
# a canonical constant-field representative mislabeled as an old unit.
POWER=GCD.degree();POW_DAG=[]
def positive_power_mod(n):
 if n==0:return PONE,('zero-quotient',)
 if n==1:
  qq,rrr=divpoly(WOLD,GCD)
  POW_DAG.append(('base',1,qq,rrr));STAT['positivePowerDivisions']+=1
  return rrr,('base-quotient',len(POW_DAG)-1)
 half,qhalf=positive_power_mod(n//2)
 qq,rem=divpoly(half*half,GCD)
 POW_DAG.append(('square',n//2,half,qq,rem,qhalf))
 STAT['positivePowerDivisions']+=1
 qsquare=('square-quotient',n//2,qhalf,half,qq)
 if n%2==0:return rem,qsquare
 qodd,rodd=divpoly(rem*WOLD,GCD)
 POW_DAG.append(('odd',n,rem,qodd,rodd,qsquare))
 STAT['positivePowerDivisions']+=1
 return rodd,('odd-quotient',qsquare,qodd)
REM,QPOWER=positive_power_mod(POWER)
if REM:
 say('complete-fixed-input-with-unpaid-one-variable-scheme-retained',
     necessaryGCD=profile(GCD),attemptedLiteralOldUnitPower=POWER,
     actualPowerRemainder=profile(REM),
     completeOrdinaryEightNormGCDReturn=True,
     allTRootsConstantEmbeddingsAndOriginalMultiplicitiesRetained=True,
     noAdditionalFactorEmbeddingOrTargetStarted=True,
     completeNamedScopeExcluded=False)
 sys.exit(0)
say('complete-named-D-cube-four-scope-excluded',
 gcd=profile(GCD),literalOldUnitPower=POWER,literalOldUnit=profile(WOLD),
 verifiedPositivePowerPolynomialDivisions=len(POW_DAG),
 positivePowerRemainder=profile(REM),
 literalPositivePowerAndConstantCubicOrdinaryDAGReturned=True,
 largeExpandedPositivePowerMultipliersComputed=False,
 completeOriginalFifteenSourceAndActualDenominatorDAG=True,
 allThreeConstantConjugatesAllTRootsAndWholeSigmaThicknessCovered=True,
 noUnknownNormOrAdditionalSourceInverted=True,
 noClaimAboutFullUniqueTwoPairOrFullISP=True)
