#!/usr/bin/env python3
"""FIRST / UNEXECUTED: unique two-pair-half, alpha=beta, full eight-source model.
All eight new ordinary parameter numerators are formed BEFORE any generic gcd.
Order: E0,E1,O0,O1,M1,M2,M3,Nzero.  Both weight roots and both signs in each
block are preserved by complete ordinary monic-quadratic and node quotients.
Definitions use QQ[eta^+-1,rho] only; there is NO rho-dependent inverse.
The positive denominator L is exactly the product of the four actual N_i,
times 4096*(t-16)*(s-16); it is not an unknown norm declared invertible.
QQ(eta)[rho] target: 1 if gcd is constant, otherwise W^deg_rho(g).
Every actual terminal pure-eta denominator factor, with original multiplicity,
then enters its whole QQ constant field and the SAME eight originals.
No rho root or embedding, pilot, changed order, or additional target.
120 s / 1 GiB from the first clock below; outer driver at most 135 s.
Any known implementation repair must be a separately recorded run, root rule 12.
"""
import hashlib,json,resource,signal,sys,time
START=time.perf_counter()
DEADLINE=START+120.0
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120.0)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT={'ordinaryDivisions':0,'LaurentNormalizations':0,'TDivisions':0,
      'fullNodeQuotientReturns':0,'twoRootCoefficientReturns':0,
      'quadraticProductReturns':0,'symmetricScalarReturns':0,
      'actualDenominatorReturns':0,'rationalPolynomialGCDs':0,
      'univariateDivisions':0,'univariateExactDivisions':0,
      'wholeFieldInverses':0,'fieldCoefficientReductions':0,
      'XDivisions':0,'twoSourceBezoutReturns':0,
      'eightSourceReturns':0,'finalOrdinaryReturns':0,'formedConstantFields':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 120-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)

ctx=fmpq_mpoly_ctx.get(('rho','eta'),'lex')
X,t=ctx.gens()                 # X=rho and t=eta in the generic Euclid engine.
ZERO,ONE=ctx.constant(0),ctx.constant(1)
def Q(a,b=1):return ctx.constant(fmpq(a,b))
def rawpoly(p):return p if hasattr(p,'to_dict') else ctx.constant(p)
def profile(p):
 p=rawpoly(p)
 seq=[(list(map(int,e)),str(a)) for e,a in sorted(p.to_dict().items())]
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degrees':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,
         'terms':len(seq),'bytes':len(bb),
         'sha256':hashlib.sha256(bb).hexdigest()}
def ordinary_div(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['ordinaryDivisions']+=1
 return q,r
def exact_raw(a,b):
 q,r=ordinary_div(a,b)
 assert not r
 return q

# A Laurent polynomial, n / eta^k.  This definition layer has NO field gcd
# and cannot invert any non-monomial parameter polynomial.
class LP:
 __slots__=('n','k')
 def __init__(self,n=0,k=0):
  if isinstance(n,LP):
   self.n,self.k=n.n,n.k+int(k)
  else:self.n,self.k=rawpoly(n),int(k)
  if not self.n:self.k=0
  elif self.k<0:
   self.n=self.n*t**(-self.k);self.k=0
  elif self.k:
   j=min(int(e[1]) for e in self.n.to_dict())
   j=min(j,self.k)
   if j:self.n=exact_raw(self.n,t**j);self.k-=j
  STAT['LaurentNormalizations']+=1
 def __bool__(self):return bool(self.n)
 def __neg__(self):return LP(-self.n,self.k)
 def __add__(self,o):
  o=o if isinstance(o,LP) else LP(o)
  k=max(self.k,o.k)
  return LP(self.n*t**(k-self.k)+o.n*t**(k-o.k),k)
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,LP) else -LP(o))
 def __rsub__(self,o):return LP(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,LP) else LP(o)
  return LP(self.n*o.n,self.k+o.k)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=o if isinstance(o,LP) else LP(o)
  dd=o.n.to_dict()
  if len(dd)!=1:raise ValueError('definition attempted a nonmonomial inverse')
  (ex,c),=dd.items()
  if int(ex[0])!=0:raise ValueError('definition attempted a rho inverse')
  return LP(self.n/c,self.k+int(ex[1])-o.k)
 def __rtruediv__(self,o):return LP(o)/self
 def __pow__(self,n):
  n=int(n)
  if n<0:return (LP(1)/self)**(-n)
  return LP(self.n**n,self.k*n)
 def __eq__(self,o):
  o=o if isinstance(o,LP) else LP(o)
  return self.k==o.k and self.n==o.n
def lp_profile(x):
 x=x if isinstance(x,LP) else LP(x)
 return {'numerator':profile(x.n),'etaDenominatorPower':x.k}

rho,eta=LP(X),LP(t)
delta=1-eta
v=(8*delta**2-(1-3*eta)*rho)/(8*eta)
H=(v-4*(1+eta))/4
PI=16*rho-256+64*H**2/eta
DISC=rho**2-4*PI
Q16=PI-16*rho+256
assert Q16==64*H**2/eta
CC=2*delta**2+(eta-3)*v
TN=(rho**2-2*PI+CC*rho)/4

# Ordinary polynomials in an abstract T=1/A over the Laurent coefficient ring.
# No root, sign, eigenvalue or embedding is selected.
def ttrim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def ta(a,b):
 c=[LP(0) for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):c[i]=c[i]+x
 for i,x in enumerate(b):c[i]=c[i]+x
 return ttrim(c)
def tn(a):return [-x for x in a]
def ts(a,b):return ta(a,tn(b))
def tm(a,b):
 if not a or not b:return []
 c=[LP(0) for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]=c[i+j]+x*y
 return ttrim(c)
def tc(a,x):return ttrim([z*x for z in a])
def tp(a,n):
 b=[LP(1)]
 while n:
  tick()
  if n&1:b=tm(b,a)
  n//=2
  if n:a=tm(a,a)
 return b
def td(a,b):
 a,b=ttrim(a),ttrim(b)
 if not b:raise ZeroDivisionError('zero ordinary T divisor')
 q=[LP(0) for _ in range(max(0,len(a)-len(b)+1))]
 r=list(a)
 while len(r)>=len(b):
  tick();j=len(r)-len(b);c=r[-1]/b[-1]
  q[j]=q[j]+c
  for i,x in enumerate(b):r[i+j]=r[i+j]-c*x
  r=ttrim(r)
 assert ta(tm(q,b),r)==a
 STAT['TDivisions']+=1
 return ttrim(q),r
def te(a,b):
 q,r=td(a,b);assert not r;return q
def subst(a,b):
 r=[]
 for c in reversed(a):r=ta(tm(r,b),[c])
 return r
def coeff(a,i):return a[i] if i<len(a) else LP(0)
TT=[LP(0),LP(1)]
SS=[rho,LP(-1)]
CT=[LP(-16),LP(1)]
QWEIGHT=[PI,-rho,LP(1)]
assert subst(QWEIGHT,SS)==QWEIGHT
N0=[4*v**2+eta*PI,8*(delta**2-v),LP(2)]
N2=[32*eta*v+16*H*v,16-2*eta*v+8*H,LP(-1)]
P0=[LP(0),-6*delta*v,3*delta]
P1=[16*(1+3*eta)+8*(eta+3)*H,-(1+3*eta)]

E=ts(ta(tm(CT,tp(N0,3)),tc(tm(TT,tm(N0,tp(N2,2))),12)),
     tc(ta(tm(CT,tp(P0,2)),tm(tp(TT,3),tp(P1,2))),16*TN))
O=ts(ta(tc(tm(CT,tm(tp(N0,2),N2)),3),tc(tm(TT,tp(N2,3)),4)),
     tc(tm(CT,tm(P0,tm(TT,P1))),16*TN))
assert len(E)<=8 and len(O)<=8

# The FULL two nodes, with a formal h and 4*T*h^2-(T-16).
# Nc=8*(T-16)*n, Pc=8*(T-16)*p.  All even/odd terms are returned.
def htrim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def ha(a,b):
 c=[[] for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):c[i]=ta(c[i],x)
 for i,x in enumerate(b):c[i]=ta(c[i],x)
 return htrim(c)
def hn(a):return [tn(x) for x in a]
def hs(a,b):return ha(a,hn(b))
def hm(a,b):
 if not a or not b:return []
 c=[[] for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ta(c[i+j],tm(x,y))
 return htrim(c)
def hc(a,x):return htrim([tm(z,x) for z in a])
def hp(a,n):
 b=[[LP(1)]]
 for _ in range(n):b=hm(b,a)
 return b
def hcoef(a,i):return a[i] if i<len(a) else []
Nc=[tm(CT,N0),tc(tm(TT,N2),4)]
Pc=[tc(tm(CT,P0),2),tc(tm(tp(TT,2),P1),4)]
Sc=hs(hc(hp(Nc,3),[LP(2)]),
      hc(hp(Pc,2),tc(CT,8*TN)))
QH=[tn(CT),[],tc(TT,4)]
expected=[tc(tm(tp(CT,2),E),2),tc(tm(TT,tm(CT,O)),8)]
QSc=[te(hcoef(Sc,2),tc(TT,4)),te(hcoef(Sc,3),tc(TT,4))]
assert hs(Sc,expected)==hm(QH,QSc)
STAT['fullNodeQuotientReturns']+=1

DT=ts(tm(CT,tp(N0,2)),tc(tm(TT,tp(N2,2)),4))
VT=ts(tm(CT,tm(P0,N0)),tc(tm(tp(TT,2),tm(P1,N2)),2))
BT=ts(tm(TT,tm(P1,N0)),tc(tm(P0,N2),2))
DPT=ts(tm(CT,tp(P0,2)),tm(tp(TT,3),tp(P1,2)))
for val,target in ((Nc,tm(CT,DT)),(Pc,tc(tm(CT,DPT),4))):
 product=hm(val,[val[0],tn(val[1])])
 qh=[te(hcoef(product,2),tc(TT,4))]
 assert hs(product,[target])==hm(QH,qh)
 STAT['fullNodeQuotientReturns']+=1

COEFFS=[]
for name,poly in (('E',E),('O',O)):
 quotient,rem=td(poly,QWEIGHT)
 a0,a1=coeff(rem,0),coeff(rem,1)
 other=subst(poly,SS);otherq=subst(quotient,SS)
 difference=ts(ts(poly,other),tc(ts(TT,SS),a1))
 assert difference==tm(ts(quotient,otherq),QWEIGHT)
 constant=ts(ts(tm(TT,other),tm(SS,poly)),tc(ts(TT,SS),a0))
 assert constant==tm(ts(tm(TT,otherq),tm(SS,quotient)),QWEIGHT)
 STAT['twoRootCoefficientReturns']+=2
 COEFFS.extend([a0,a1])
 assert int(a0.n.degrees()[0])<=7 if a0 else True
 assert int(a1.n.degrees()[0])<=6 if a1 else True

# Whole monic quadratic algebra.  Every product returns its ORDINARY q
# quotient.  There is no inversion in this algebra.
Q_DAG=[]
def qr(a):
 q,r=td(a,QWEIGHT)
 Q_DAG.append(('reduce',a,q,r))
 return r
def qa(a,b):return ttrim(ta(a,b))
def qn(a):return tn(a)
def qs(a,b):return ts(a,b)
def qm(a,b):
 full=tm(a,b);quotient,red=td(full,QWEIGHT)
 assert full==ta(tm(quotient,QWEIGHT),red)
 Q_DAG.append(('product',a,b,quotient,red))
 STAT['quadraticProductReturns']+=1
 return red
def qc(a,x):return tc(a,x)
def qp(a,n):
 r=[LP(1)]
 while n:
  tick()
  if n&1:r=qm(r,a)
  n//=2
  if n:a=qm(a,a)
 return r
def conj(a):
 a0,a1=coeff(a,0),coeff(a,1)
 ans=ttrim([a0+rho*a1,-a1])
 assert subst(a,SS)==ans
 return ans
def scalar(a,label):
 a=ttrim(a)
 assert len(a)<=1,('non-pure symmetric scalar',label)
 STAT['symmetricScalarReturns']+=1
 return coeff(a,0)
tq=TT;sq=SS;cq=CT;csq=conj(cq)
d=qr(DT);ds=conj(d);VV=qr(VT);BB=qr(BT)
L=scalar(qm(d,ds),'actual four-N product')
LPnode=scalar(qm(qr(DPT),conj(qr(DPT))),'actual four-P product')
R=qm(VV,ds);BB=qm(BB,ds)
Rb=conj(R);Bb=conj(BB)
F1=qs(R,qm(cq,BB))
F2=qa(qs(qp(R,2),qc(qm(cq,qm(R,BB)),2)),qm(tq,qm(cq,qp(BB,2))))
F3=qs(qa(qs(qp(R,3),qc(qm(cq,qm(qp(R,2),BB)),3)),
         qc(qm(tq,qm(cq,qm(R,qp(BB,2)))),3)),
       qm(tq,qm(qp(cq,2),qp(BB,3))))
MOM=[]
for j,fj in enumerate((F1,F2,F3),1):
 z=qc(qs(qa(fj,conj(fj)),[L**j]),LP(fmpq(1,2)))
 MOM.append(scalar(z,'positive moment '+str(j)))
# These are L^j*(tau(upsilon^j)-1/2), same upsilon for all three j.
x0=F1;y0=conj(F1)
Nstar=qc(qp(qs(x0,y0),2),LP(fmpq(1,2)))
Nstar=qa(Nstar,qc(qm(qs(cq,[4*H]),qm(x0,BB)),2))
Nstar=qs(Nstar,qm(cq,qm(y0,BB)))
Nstar=qa(Nstar,qc(qm(qs(csq,[4*H]),qm(y0,Bb)),2))
Nstar=qs(Nstar,qm(csq,qm(x0,Bb)))
Nstar=qa(Nstar,qm(cq,qm(ta(tc(tq,2),[-28+4*eta-8*H]),qp(BB,2))))
Nstar=qa(Nstar,qm(csq,qm(ta(tc(sq,2),[-28+4*eta-8*H]),qp(Bb,2))))
Nstar=qa(Nstar,qc(qm(BB,Bb),128*H))
assert Nstar==conj(Nstar)
Nscalar=scalar(Nstar,'positive complete original N')
# The displayed Nstar is L^2*N(upsilon)/g, including all quadratic terms.
FRACTIONS=COEFFS+MOM+[Nscalar]
LABELS=['E0','E1','O0','O1','M1','M2','M3','Nzero']
RAW=[x.n for x in FRACTIONS]
SOURCE_DEN=[t**x.k for x in FRACTIONS]
for p,dd,f in zip(RAW,SOURCE_DEN,FRACTIONS):
 assert LP(p)/LP(dd)==f
 STAT['actualDenominatorReturns']+=1
ATOM_VALUES=[('eta',eta),('delta',delta),('Pi',PI),
 ('discriminant',DISC),('H_hkz',H),('T_N',TN),
 ('L_actual_four_N_product',L),('LP_actual_four_P_product',LPnode)]
ATOMS=[(label,a.n) for label,a in ATOM_VALUES]
W0=ONE
for label,a in ATOMS:
 if not a:
  say('literal-original-unit-identically-zero-in-parameter-model',
      zeroUnitLabel=label,fullEightDefinitionsCompleted=True,
      normalizedEightProfiles=[profile(p) for p in RAW],
      sourceEtaDenominatorPowers=[x.k for x in FRACTIONS],
      noGenericOrFieldStageStarted=True,
      originalTransportByDisplayedNodeAndMeanIdentities=True)
  sys.exit(0)
 W0=W0*a
# L=4096*Q16*product(n_i), LPnode=256*Q16*product(p_i).
# All eight raw numerators have only eta-monomial denominator transports.
say('all-eight-original-parameter-numerators-and-positive-transports',
 sourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
 sourceEtaDenominatorPowers=[x.k for x in FRACTIONS],
 momentPositiveLMultipliers=[1,2,3],NzeroPositiveLMultiplier=2,
 oldUnitAtoms=[{'label':label,**lp_profile(a)} for label,a in ATOM_VALUES],
 literalOldUnit=profile(W0),quadraticOrdinaryDAGSteps=len(Q_DAG),
 fullFourNodeEvenOddOrdinaryReturn=True,
 allTwoBlockRootsAndBothNodeSignsPreserved=True,
 allThreeMomentsUseSameActualPOverTwoN=True,
 fullOriginalNNotOnlyItsLeadingPart=True,
 noRhoDependentInverseInDefinition=True,
 finalRawScope='eight displayed parameter numerators; original labels via recorded ordinary DAG')
UZ,U1,UT=fmpq_poly([0]),fmpq_poly([1]),fmpq_poly([0,1])
def up(x):
 return x if isinstance(x,fmpq_poly) else fmpq_poly([fmpq(x)])
def udiv(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['univariateDivisions']+=1
 return q,r
def uexact(a,b):
 q,r=udiv(a,b)
 assert not r
 STAT['univariateExactDivisions']+=1
 return q
def ugcd(a,b):
 tick();STAT['rationalPolynomialGCDs']+=1
 g=a.gcd(b)
 if g:g=g/g[int(g.degree())]
 return g
def ulcm(a,b):
 if not a or not b:return UZ
 q=uexact(a,ugcd(a,b))*b
 return q/q[int(q.degree())]
def uprofile(p):
 p=up(p)
 seq=[str(p[j]) for j in range(int(p.degree())+1)] if p else []
 bb=json.dumps(seq,separators=(',',':')).encode()
 return {'degree':int(p.degree()),
         'terms':sum(bool(p[j]) for j in range(int(p.degree())+1)),
         'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
def raw_u(p):
 return ctx.from_dict({(0,j):p[j] for j in range(int(p.degree())+1) if p[j]})
def xcoeffs(p):
 dd={}
 for ex,a in p.to_dict().items():
  i,j=map(int,ex)
  d=dd.setdefault(i,{})
  d[j]=d.get(j,fmpq(0))+a
 out=[]
 for i in range(max(dd,default=-1)+1):
  d=dd.get(i,{})
  out.append(fmpq_poly([d.get(j,fmpq(0)) for j in range(max(d,default=-1)+1)]))
 return out

# QQ(eta), with polynomial numerators and denominators.  All denominator
# cancellation is exact.  No rho-dependent element is inverted here.
class Fr:
 __slots__=('n','d')
 def __init__(self,n=0,d=1):
  if isinstance(n,Fr):
   if d!=1:raise TypeError('unexpected rational-field denominator')
   self.n,self.d=n.n,n.d;return
  n,d=up(n),up(d)
  if not d:raise ZeroDivisionError('zero pure-eta denominator')
  if not n:self.n,self.d=UZ,U1;return
  g=ugcd(n,d)
  n,d=uexact(n,g),uexact(d,g)
  lc=d[int(d.degree())]
  self.n,self.d=n/lc,d/lc
 def __bool__(self):return bool(self.n)
 def __neg__(self):return Fr(-self.n,self.d)
 def __add__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return Fr(self.n*o.d+o.n*self.d,self.d*o.d)
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,Fr) else -Fr(o))
 def __rsub__(self,o):return Fr(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return Fr(self.n*o.n,self.d*o.d)
 __rmul__=__mul__
 def inv(self):
  if not self.n:raise ZeroDivisionError('zero rational-field element')
  return Fr(self.d,self.n)
 def __truediv__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self*o.inv()
 def __rtruediv__(self,o):return Fr(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,Fr) else Fr(o)
  return self.n==o.n and self.d==o.d
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  a,b=self,Fr(1)
  while n:
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b

def ubezout(a,b):
 # Complete QQ[eta] inverse certificate, including every conjugate.
 r0,r1=a,b
 s0,s1=U1,UZ
 t0,t1=UZ,U1
 while r1:
  q,r2=udiv(r0,r1)
  r0,r1=r1,r2
  s0,s1=s1,s0-q*s1
  t0,t1=t1,t0-q*t1
 if r0:
  lc=r0[int(r0.degree())]
  r0,s0,t0=r0/lc,s0/lc,t0/lc
 assert r0==s0*a+t0*b
 return r0,s0,t0

MOD=None
class K:
 __slots__=('n',)
 def __init__(self,n=0):
  if isinstance(n,K):self.n=n.n;return
  if MOD is None:raise RuntimeError('constant field not initialized')
  _,self.n=udiv(up(n),MOD)
  STAT['fieldCoefficientReductions']+=1
 def __bool__(self):return bool(self.n)
 def __neg__(self):return K(-self.n)
 def __add__(self,o):
  o=o if isinstance(o,K) else K(o)
  return K(self.n+o.n)
 __radd__=__add__
 def __sub__(self,o):return self+(-o if isinstance(o,K) else -K(o))
 def __rsub__(self,o):return K(o)-self
 def __mul__(self,o):
  o=o if isinstance(o,K) else K(o)
  return K(self.n*o.n)
 __rmul__=__mul__
 def inv(self):
  if not self.n:raise ZeroDivisionError('zero complete constant-field element')
  g,s,tt=ubezout(self.n,MOD)
  assert g==U1
  out=K(s)
  assert self.n*out.n+MOD*(tt+uexact(s-out.n,MOD)*self.n)==U1
  STAT['wholeFieldInverses']+=1
  return out
 def __truediv__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self*o.inv()
 def __rtruediv__(self,o):return K(o)/self
 def __eq__(self,o):
  o=o if isinstance(o,K) else K(o)
  return self.n==o.n
 def __pow__(self,n):
  if n<0:return self.inv()**(-n)
  a,b=self,K(1)
  while n:
   if n&1:b=b*a
   n//=2
   if n:a=a*a
  return b

# Ordinary polynomial Euclid in rho.  CO is Fr or the entire field K.
CO=Fr
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pzero():return []
def pone():return [CO(1)]
def pa(a,b):
 c=[CO(0) for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):c[i]=c[i]+x
 for i,x in enumerate(b):c[i]=c[i]+x
 return trim(c)
def pn(a):return [-x for x in a]
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
 if not a or not b:return []
 c=[CO(0) for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  if not x:continue
  for j,y in enumerate(b):
   if y:c[i+j]=c[i+j]+x*y
 return trim(c)
def pc(a,c):return trim([x*c for x in a])
def ppow(a,n):
 b=pone()
 while n:
  tick()
  if n&1:b=pm(b,a)
  n//=2
  if n:a=pm(a,a)
 return b
def pdiv(a,b):
 tick()
 a,b=trim(a),trim(b)
 if not b:raise ZeroDivisionError('zero rho polynomial divisor')
 q=[CO(0) for _ in range(max(0,len(a)-len(b)+1))]
 r=list(a)
 while len(r)>=len(b):
  tick()
  j=len(r)-len(b)
  v=r[-1]/b[-1]
  q[j]=q[j]+v
  for i,x in enumerate(b):r[i+j]=r[i+j]-v*x
  r=trim(r)
 assert trim(pa(pm(q,b),r))==a
 STAT['XDivisions']+=1
 return trim(q),r
def xpoly(p):return trim([CO(c) for c in xcoeffs(p)])
def sumproducts(tags,polys):
 out=[]
 for a,b in zip(tags,polys):out=pa(out,pm(a,b))
 return out
def pbezout(a,b):
 r0,r1=trim(a),trim(b)
 s0,s1=pone(),[]
 t0,t1=[],pone()
 while r1:
  q,r2=pdiv(r0,r1)
  r0,r1=r1,r2
  s0,s1=s1,ps(s0,pm(q,s1))
  t0,t1=t1,ps(t0,pm(q,t1))
 if r0:
  ilc=r0[-1].inv()
  r0,s0,t0=pc(r0,ilc),pc(s0,ilc),pc(t0,ilc)
 assert trim(pa(pm(s0,a),pm(t0,b)))==r0
 STAT['twoSourceBezoutReturns']+=1
 return r0,s0,t0
def joint_eight(polys,where):
 g=[]
 tags=[[] for _ in range(len(RAW))]
 for i,f in enumerate(polys):
  gg,s,b=pbezout(g,f)
  tags=[pm(s,z) for z in tags]
  tags[i]=pa(tags[i],b)
  g=gg
  assert sumproducts(tags,polys)==g
  STAT['eightSourceReturns']+=1
  say('fixed-eight-source-gcd-prefix',scope=where,sourceIndex=i,
      sourceLabel=LABELS[i],inputRhoDegree=len(f)-1,gcdRhoDegree=len(g)-1,
      completeEightSourceIdentity=True)
 return g,tags
def target_for(g,wp):
 if not g:return None,None,None
 power=0 if len(g)==1 else len(g)-1
 target=pone() if not power else ppow(wp,power)
 q,r=pdiv(target,g)
 if r:return power,target,None
 assert pm(q,g)==target
 return power,target,q
def cleared_generic(p,den):
 ans=ZERO
 for i,a in enumerate(p):
  if a:ans=ans+raw_u(uexact(a.n*den,a.d))*X**i
 return ans
def lift_field(p):
 ans=ZERO
 for i,a in enumerate(p):
  if a:ans=ans+raw_u(a.n)*X**i
 return ans


# All eight COMPLETE new numerators precede the first generic Euclid.
POLYS=[xpoly(p) for p in RAW]
WGEN=xpoly(W0)
g,gtags=joint_eight(POLYS,'QQ(eta)[rho]')
power,target,multiple=target_for(g,WGEN)
if multiple is None:
 say('generic-target-not-returned',
     gcdRhoDegree=len(g)-1,attemptedUnitPower=power,
     allEightSourcesReturned=True,genericScopeRetained=True,
     noPureParameterCoverClaimed=True,noFactorOrFieldStageStarted=True)
 sys.exit(0)
tags=[pm(multiple,z) for z in gtags]
assert sumproducts(tags,POLYS)==target
DEN=U1
for tag in tags:
 for a in tag:
  if a:DEN=ulcm(DEN,a.d)
ORD=[cleared_generic(tag,DEN) for tag in tags]
literal=W0**power
assert raw_u(DEN)*literal==sum((ORD[i]*RAW[i] for i in range(len(RAW))),ZERO)
STAT['finalOrdinaryReturns']+=1
# Only a common PURE-eta factor of the actual denominator and all eight
# actual multipliers may be cancelled.  No earlier denominator is a cover.
COMMON=DEN
for z in ORD:
 for zc in xcoeffs(z):
  COMMON=ugcd(COMMON,zc)
  if int(COMMON.degree())==0:break
 if int(COMMON.degree())==0:break
assert COMMON
DEN=uexact(DEN,COMMON)
ORD=[exact_raw(z,raw_u(COMMON)) for z in ORD]
lc=DEN[int(DEN.degree())]
DEN=DEN/lc
ORD=[z/fmpq(lc) for z in ORD]
assert raw_u(DEN)*literal==sum((ORD[i]*RAW[i] for i in range(len(RAW))),ZERO)
POSITIVE=[ORD[i]*SOURCE_DEN[i] for i in range(len(RAW))]
returned=sum((LP(POSITIVE[i])*FRACTIONS[i] for i in range(len(RAW))),LP(0))
assert returned==LP(raw_u(DEN)*literal)
STAT['finalOrdinaryReturns']+=2
say('generic-complete-ordinary-eight-original-parameter-return',
    genericGCDRhoDegree=len(g)-1,targetUnitPower=power,
    literalTarget=profile(literal),actualPureEtaDenominator=uprofile(DEN),
    commonPureEtaFactor=uprofile(COMMON),
    finalNumeratorMultipliers=[profile(z) for z in ORD],
    actualPositiveSourceMultipliers=[profile(z) for z in POSITIVE],
    allEightOrdinaryErrorsZero=True,
    allActualEtaDenominatorsMultipliedBack=True,
    momentLPositivePowers=[1,2,3],NzeroLPositivePower=2,
    noRhoDependentCoefficientDenominator=True,
    originalNodeMeanZeroTransportDAGPreserved=True,
    unknownEtaZerosRetained=True)

if int(DEN.degree())==0:
 say('complete-named-equal-internal-edges-scope-excluded',
     returnedGenericUnitPower=power,parameterCoverDegree=0,
     factors=[],closedFields=[],retainedFields=[],
     ordinaryEightParameterNumeratorReturnComplete=True,
     fullOriginalSourcesByDisplayedOrdinaryTransportDAG=True,
     noClaimAboutAlphaMinusBetaNonzeroOrFullISP=True)
 sys.exit(0)

tick()
content,factors=DEN.factor()
FACTORS=[(f/f[int(f.degree())],int(e)) for f,e in factors]
FACTORS.sort(key=lambda fe:(int(fe[0].degree()),
                           tuple(str(fe[0][j]) for j in range(int(fe[0].degree())+1))))
product=fmpq_poly([content])
for f,e in factors:product=product*f**int(e)
assert product==DEN
MONICPRODUCT=U1
for f,e in FACTORS:MONICPRODUCT=MONICPRODUCT*f**e
factorContent=DEN[int(DEN.degree())]/MONICPRODUCT[int(MONICPRODUCT.degree())]
assert DEN==factorContent*MONICPRODUCT
say('entire-QQ-pure-eta-factorization',
    cover=uprofile(DEN),content=str(factorContent),
    factors=[{'index':i,'multiplicity':e,**uprofile(f)} for i,(f,e) in enumerate(FACTORS)],
    productReturned=True,allFactorsAndMultiplicitiesPreserved=True,
    noEmbeddingOrRhoRootSelected=True)

CLOSED=[]
RETAINED=[]
CERTIFICATES=[]
GLOBAL_POWER=power
for fi,(phi,multiplicity) in enumerate(FACTORS):
 tick()
 MOD=phi
 CO=K
 STAT['formedConstantFields']+=1
 fp=[xpoly(p) for p in RAW]
 fw=xpoly(W0)
 say('whole-constant-field-input',
     fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
     modulus=uprofile(phi),allEightRhoDegrees=[len(p)-1 for p in fp],
     originalUnitRhoDegree=len(fw)-1,
     allEtaConjugatesAndAllRhoRootsPreserved=True,
     noSourceReconstructionOrNewInverseAfterSpecialization=True)
 if not fw:
  quotient,remainder=ordinary_div(W0,raw_u(phi))
  assert not remainder and W0==raw_u(phi)*quotient
  STAT['finalOrdinaryReturns']+=1
  CLOSED.append(fi)
  CERTIFICATES.append({'phi':phi,'multiplicity':multiplicity,
                       'power':1,'tags':[ZERO]*len(RAW),'quotient':quotient})
  GLOBAL_POWER+=multiplicity
  say('whole-field-literal-old-unit-zero-return',
      fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
      literalTarget=profile(W0),unitPower=1,
      finalNumeratorMultipliers=[profile(ZERO) for _ in RAW],
      phiMultiplier=profile(quotient),
      ordinaryEightNumeratorsPlusPhiErrorZero=True,
      allUnitImagesFromActualOriginalProducts=True)
  continue
 fg,ftags=joint_eight(fp,'whole-field-'+str(fi))
 fpower,ftarget,fmultiple=target_for(fg,fw)
 if fmultiple is None:
  RETAINED.append(fi)
  say('whole-field-retained',
      fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
      gcdRhoDegree=len(fg)-1,attemptedUnitPower=fpower,
      reason='all-eight-zero' if not fg else 'unpaid-gcd-factor',
      noRhoRootSelected=True,noFurtherTargetOrAlgorithmAttempted=True)
  continue
 mtags=[pm(fmultiple,z) for z in ftags]
 assert sumproducts(mtags,fp)==ftarget
 lifted=[lift_field(z) for z in mtags]
 # Exact ordinary representative: the literal old W^power, never a
 # coefficient-reduced representative declared to be a global old unit.
 literalTarget=W0**fpower
 assert xpoly(literalTarget)==ftarget
 difference=literalTarget-sum((lifted[i]*RAW[i] for i in range(len(RAW))),ZERO)
 phiq,phir=ordinary_div(difference,raw_u(phi))
 assert not phir
 assert literalTarget==sum((lifted[i]*RAW[i] for i in range(len(RAW))),ZERO)+raw_u(phi)*phiq
 positive=[lifted[i]*SOURCE_DEN[i] for i in range(len(RAW))]
 ret=sum((LP(positive[i])*FRACTIONS[i] for i in range(len(RAW))),LP(0))
 assert LP(literalTarget)==ret+LP(raw_u(phi)*phiq)
 STAT['finalOrdinaryReturns']+=2
 CLOSED.append(fi)
 CERTIFICATES.append({'phi':phi,'multiplicity':multiplicity,
                      'power':fpower,'tags':lifted,'quotient':phiq})
 GLOBAL_POWER+=multiplicity*fpower
 say('whole-field-complete-ordinary-eight-plus-phi-return',
     fieldIndex=fi,fieldDegree=int(phi.degree()),multiplicity=multiplicity,
     gcdRhoDegree=len(fg)-1,unitPower=fpower,
     literalTarget=profile(literalTarget),
     finalNumeratorMultipliers=[profile(z) for z in lifted],
     actualPositiveSourceMultipliers=[profile(z) for z in positive],
     phiMultiplier=profile(phiq),
     ordinaryEightNumeratorsPlusPhiErrorZero=True,
     allActualEtaDenominatorsMultipliedBack=True,
     originalNodeMeanZeroTransportDAGPreserved=True,
     noUnknownNormOrRhoRootInverted=True)

if RETAINED:
 say('complete-fixed-input-with-retained-fields',
     parameterCover=uprofile(DEN),closedFields=CLOSED,
     retainedFields=RETAINED,
     retainedFactorProfiles=[{'index':i,'multiplicity':FACTORS[i][1],
                             **uprofile(FACTORS[i][0])} for i in RETAINED],
     completeNamedScopeExcluded=False,
     noUnreturnedFieldOrAdditionalInputClaim=True)
else:
 assert len(CERTIFICATES)==len(FACTORS)
 # Every verified ordinary certificate is W^r=I+phi*B.
 # Multiply with ORIGINAL factor multiplicities.  Together with
 # DEN=kappa*product(phi^e) and DEN*W^power in I, this defines a finite
 # ordinary product DAG returning kappa*W^GLOBAL_POWER in I.
 # No radical reduction, CRT root selection or rerun of a fiber is used.
 say('complete-named-equal-internal-edges-scope-excluded',
     parameterCover=uprofile(DEN),closedFields=CLOSED,retainedFields=[],
     multiplicities=[e for _,e in FACTORS],
     globalLiteralOldUnitPower=GLOBAL_POWER,
     globalNonzeroRationalMultiplier=str(factorContent),
     globalProductDAGDefinedFromVerifiedOrdinaryIdentities=True,
     globalExpandedMultipliersComputed=False,
     allPrimaryThicknessPreserved=True,
     ordinaryEightParameterNumeratorScopeOnly=True,
     fullOriginalSourcesByDisplayedOrdinaryTransportDAG=True,
     noClaimAboutAlphaMinusBetaNonzeroOrFullISP=True)
