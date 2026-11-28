#!/usr/bin/env python3
"""NEW correct Phi B2 entire bN=0, four same-f original conditions.
Use the paid affine f,E chart and the unit E coefficient Q*m/delta to
eliminate E. The four NEW specialized ordinary inputs, in fixed order,
are E2, aN=N1-2(u-1)E1, E3, and complete NV, with f degrees <=2,2,3,3.
Compute one same-f Bezout chain over QQ(u,Q), return every polynomial
division and merged original identity, then transport the final four
multipliers to FIVE original E2/E3/NV/E1/N1 equations.
Only actual reduced FINAL multiplier denominators enter a new cover.
All unknown pure-weight zeros remain; nonconstant gcd is not exclusion.
No old RN norm, five-column matrix, commutator, twelve-column computation,
or frozen projection/gcd is run. No new f/t/D/u/J inverse as a physical unit.
Self-contained; one 120-second /1-GiB budget, outer135; no retries.
"""
import hashlib,json,resource,signal,time
from flint import fmpq_mpoly_ctx
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={'exactPolynomialProducts':0,'oldPaidDenominatorChecks':0,
      'newAffineCoordinateReturns':0,'newOrdinaryJetReturns':0,
      'univariateDivisionCoefficients':0,'pairBezoutCoefficients':0,
      'mergedOriginalCoefficients':0,'finalFiveOriginalIdentityReturns':0,
      'finalDenominatorProducts':0,'finalCommonProducts':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','Q','f','t'),'lex')
up,Qp,fp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);d=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*4,
         'totalDegree':int(v.total_degree()) if v else -1,'terms':len(d),
         'sha256':hashlib.sha256(str(sorted(d.items())).encode()).hexdigest()}
def exact(a,b):
 q,r=divmod(a,b);assert not r and q*b==a
 STAT['exactPolynomialProducts']+=1;return q
class R:
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,R):self.n=n.n;self.d=n.d;return
  n=poly(n);d=ONE if d is None else poly(d);assert d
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
  v=R(v);assert v;return self*R(v.d,v.n,False)
 def __rtruediv__(self,v):return R(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n,False)
 def __eq__(self,v):
  v=R(v);return self.n*v.d==v.n*self.d
def rp(v):
 v=R(v);return {'numerator':pp(v.n),'denominator':pp(v.d)}
def sumR(v):return sum(v,R())
def pureweight(p):return all(not int(e[2]) and not int(e[3]) for e in p.to_dict())
paid_seen=set()
def oldpaid(v):
 v=R(v);assert pureweight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  d=v.d
  while int(d.total_degree())>0:
   tick();g=d.gcd(PAID)
   if int(g.total_degree())==0:break
   d=exact(d,g)
  assert d and int(d.total_degree())==0,('unpaid original denominator',pp(d))
  paid_seen.add(key);STAT['oldPaidDenominatorChecks']+=1
 return v
def ft_degree(v):
 v=R(v);assert pureweight(v.d)
 return max((int(e[2])+int(e[3]) for e in v.n.to_dict()),default=-1)
def f_coefficients(v):
 v=R(v);assert pureweight(v.d)
 d={}
 for ex,c in v.n.to_dict().items():
  assert not int(ex[3]),('unexpected t',pp(v.n))
  j=int(ex[2]);key=(int(ex[0]),int(ex[1]),0,0)
  d.setdefault(j,{})[key]=c
 out=[R(ctx.from_dict(d.get(j,{})),v.d)
      for j in range(max(d,default=-1)+1)]
 return trim(out)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def padd(a,b):
 return trim([(a[i] if i<len(a) else R())+
              (b[i] if i<len(b) else R()) for i in range(max(len(a),len(b)))])
def pneg(a):return [-x for x in a]
def psub(a,b):return padd(a,pneg(b))
def pscale(a,c):return trim([x*c for x in a])
def pshift(a,n):return [R()]*n+a if a else []
def pmul(a,b):
 if not a or not b:return []
 out=[R() for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return trim(out)
def peq(a,b):
 a=trim(a);b=trim(b)
 return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def returned(a,b,stat):
 assert peq(a,b)
 STAT[stat]+=max(len(a),len(b))
def toR(a):return sumR(x*R(fp)**i for i,x in enumerate(a))
def pdiv(a,b):
 a=trim(a);b=trim(b);assert b
 original=a[:];quot=[R() for _ in range(max(0,len(a)-len(b)+1))]
 while a and len(a)>=len(b):
  tick();j=len(a)-len(b);c=a[-1]/b[-1]
  assert pureweight(c.n) and pureweight(c.d)
  quot[j]+=c
  a=psub(a,pshift(pscale(b,c),j))
 quot=trim(quot)
 returned(original,padd(pmul(quot,b),a),'univariateDivisionCoefficients')
 return quot,a
def pair_bezout(a,b):
 r0,r1=a[:],b[:];x0,x1=[R(1)],[];y0,y1=[],[R(1)]
 while r1:
  tick();q,r2=pdiv(r0,r1)
  r0,r1=r1,r2
  x0,x1=x1,psub(x0,pmul(q,x1))
  y0,y1=y1,psub(y0,pmul(q,y1))
 if not r0:return [],[],[]
 c=1/r0[-1];g=pscale(r0,c);aa=pscale(x0,c);bb=pscale(y0,c)
 returned(g,padd(pmul(aa,a),pmul(bb,b)),'pairBezoutCoefficients')
 return g,aa,bb
def merged_return(g,tags,inputs):
 got=[]
 for tag,p in zip(tags,inputs):got=padd(got,pmul(tag,p))
 returned(g,got,'mergedOriginalCoefficients')
 # This equality is also returned in the ordinary four-variable ring.
 assert toR(g)==sumR(toR(tag)*toR(p) for tag,p in zip(tags,inputs))

u,Q,f,t=map(R,(up,Qp,fp,tp))
s=u-1;delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
Lp=Qp-2*(up-1)*(up-2);Mnp=2*up*Lp-Lp*Lp-up*up*Qp
M=R(Mnp)/Q;bc=M/(4*delta);a0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
PAID=Qp*(Qp-1)*(up-1)*(Qp+4*(up-1))*Lp*Mnp*(up*Qp-Lp)*(3*Qp-2*Lp)*(Qp-4*(up-1)**2)

# Entire bN=0 affine graph; only already paid weight inverses.
Bf=2*s*M+Q*(2*ell-1)*m
C0=s*(2*ell*s-u)*T0/2-2*s*s*M
E=-(Bf*f+C0)/(Q*m)
lam=((J-Q)*f+Q*E-s*T0)/P02
Tm=T0*E/P02-ell
sigma=(ell*(lam-R(3)/2)-Tm)/m
w=lam-1-Tm
V0=f-E;W1=T0/2+2*u*f;V2=2*u-ell*Q
x0=(theta*V0-m*W1)/M;y0=(ell*W1-u*V0)/M
j=ell*(lam-R(1)/2)-m*sigma
AFFINE=[
 (E,P02*j/T0),
 (f,(P02*lam-Q*E+s*T0)/(J-Q)),
 (Tm,j-ell),
 (y0,s*(2*u*(s-f)-T0/2)/(Q*m)),
 (x0,2*s-(2*u-3)*y0),
 (Q*m*E+Bf*f+C0,R()),
 (4*bc*(W1-x0-delta*y0-2*s*s),R())]
for left,right in AFFINE:
 assert left==right;STAT['newAffineCoordinateReturns']+=1
for value in [E,lam,Tm,sigma,w,x0,y0]:
 oldpaid(value);assert ft_degree(value)<=1
say('new_bN_zero_entire_affine_f_graph',
    inputNames=['E2','aN=N1-2sE1','E3','completeNV'],
    fixedInputDegreeBounds=[2,2,3,3],coordinateProfiles={
    k:rp(v) for k,v in [('E',E),('lambda',lam),('T',Tm),
                       ('sigma',sigma),('x0',x0),('y0',y0)]},
    paidWeightSupport=pp(PAID),newPhysicalHeadInverse=False,
    preservesAllWeightFibers=True,statistics=STAT)

# Full original isolated moments and full NV at that same affine point.
a=lam-R(3)/2
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
E2=ell*a*a-2*m*a*sigma+ell*delta*sigma*sigma-A2
E3=ell*a**3-3*m*a*a*sigma+3*ell*delta*a*sigma*sigma-m*delta*sigma**3-B3
NV=(2*(-(lam*lam+lam-R(3)/4-delta*sigma*sigma)*f
       +(a*a-delta*sigma*sigma)*E-w*(u*a+theta*sigma))-2*f*E2)

# Full ordinary true dual-germ mean1 and jet1, before taking aN.
x=x0+theta*t/(4*delta);y=y0-u*t/(4*delta)
A1=2*E;d10=f+E-a0*u;d1=d10-bc*t
Wr=W1-a0*V2-2*bc*t
S1=ell*(x*x+delta*y*y)+2*m*x*y-a0*W1-2*bc*t*x
SD=m*(x*x+delta*y*y)+2*ell*delta*x*y-a0*(theta*x+u*delta*y)-2*bc*delta*t*y
S2=S1+SD;PCROSS=2*x-2*delta*y-2*a0*Q-u*t
E1=2*Wr-2*u*A1-2*S1+4*(f-u)*d1
N1=(4*S2-4*f*Wr-4*u*(u*A1+S1)-4*d1*W1+8*f*u*d1
    +2*A1*V2+2*bc*t*PCROSS-4*lam*w*P02)
S10=ell*(x0*x0+delta*y0*y0)+2*m*x0*y0-a0*W1
SD0=m*(x0*x0+delta*y0*y0)+2*ell*delta*x0*y0-a0*(theta*x0+u*delta*y0)
aN=(4*SD0-4*(f+s)*(W1-a0*V2)
    +(-4*W1+8*f+8*s*u)*d10-4*ell*Q*E-4*lam*w*P02)
assert N1-2*s*E1==aN;STAT['newOrdinaryJetReturns']+=1
RAW=[E2,E3,NV,E1,N1]
for value in RAW+[aN]:oldpaid(value)
assert ft_degree(E1)<=2 and ft_degree(N1)<=2
INPUT=[f_coefficients(v) for v in [E2,aN,E3,NV]]
for p,bound in zip(INPUT,[2,2,3,3]):assert len(p)-1<=bound
say('four_new_same_f_original_polynomials',
    degrees=[len(p)-1 for p in INPUT],
    profiles=[rp(toR(p)) for p in INPUT],
    originalOrder=['E2','E3','completeNV','trueE1','completeN1'],
    originalProfiles=[rp(v) for v in RAW],statistics=STAT)

# Fixed one-time Euclidean goal. Intermediate weight poles are temporary
# field denominators, NOT paid physical units. All final poles are retained.
g=[];tags=[[] for _ in INPUT];used=[]
for index,p in enumerate(INPUT):
 tick()
 if not p:
  say('fixed_same_f_seed_zero',index=index);continue
 if not g:
  c=1/p[-1];g=pscale(p,c);tags[index]=[c]
 else:
  gnew,aa,bb=pair_bezout(g,p)
  tags=[pmul(aa,v) for v in tags]
  tags[index]=padd(tags[index],bb);g=gnew
 used.append(index);merged_return(g,tags,INPUT)
 say('fixed_same_f_original_bezout_return',index=index,
     usedInputs=used,monicDegree=len(g)-1,gcdProfile=rp(toR(g)),
     multiplierProfiles=[rp(toR(v)) for v in tags],statistics=STAT)
 if len(g)==1:break

if not g:
 say('all_four_same_f_inputs_zero',unresolvedEntireBNZero=True,statistics=STAT)
else:
 # New terminal five-original multipliers; aN=N1-2sE1 is merged BEFORE
 # denominators are collected. This step does not use the old RN identity.
 beta=list(map(toR,tags))
 omega=[beta[0],beta[2],beta[3],-2*s*beta[1],beta[1]]
 target=toR(g)
 assert target==sumR(v*r for v,r in zip(omega,RAW))
 STAT['finalFiveOriginalIdentityReturns']+=1
 D=ONE
 for value in omega+[target]:
  assert pureweight(value.d)
  D=exact(D,D.gcd(value.d))*value.d
 D=D/D.coefficient(0)
 coeff=[v.n*exact(D,v.d) for v in omega]
 terminal=target.n*exact(D,target.d)
 assert R(terminal)==sumR(R(v)*r for v,r in zip(coeff,RAW))
 STAT['finalDenominatorProducts']+=len(omega)+1
 # Cancel only a factor common to the returned target and ALL five
 # actual ordinary original multipliers, then return the identity again.
 common=terminal
 for v in coeff:common=common.gcd(v)
 common=common/common.coefficient(0)
 terminal=exact(terminal,common);coeff=[exact(v,common) for v in coeff]
 assert R(terminal)==sumR(R(v)*r for v,r in zip(coeff,RAW))
 STAT['finalCommonProducts']+=len(coeff)+1
 say('new_five_original_terminal_identity',
     sameFDegree=len(g)-1,usedInputs=used,
     finalReducedMultipliers=[rp(v) for v in omega],
     actualFinalDenominatorLCM=pp(D),commonActualFactor=pp(common),
     ordinaryTarget=pp(terminal),ordinaryMultipliers=[pp(v) for v in coeff],
     originalOrder=['E2','E3','completeNV','trueE1','completeN1'],
     statistics=STAT)
 if len(g)==1:
  assert pureweight(terminal) and terminal
  cover=terminal;paidProduct=ONE
  while int(cover.total_degree())>0:
   tick();d=cover.gcd(PAID)
   if int(d.total_degree())==0:break
   cover=exact(cover,d);paidProduct*=d
  lc=cover.coefficient(0);cover=cover/lc;paidProduct*=lc
  assert cover*paidProduct==terminal
  final=[R(v,paidProduct) for v in coeff]
  for v in final:oldpaid(v)
  assert R(cover)==sumR(v*r for v,r in zip(final,RAW))
  STAT['finalFiveOriginalIdentityReturns']+=1
  say('new_pure_weight_necessary_support_from_five_originals',
      actualCover=pp(cover),removedOldPaidProduct=pp(paidProduct),
      finalFiveMultiplierProfiles=[rp(v) for v in final],
      clearDenominatorExponent=1,
      excludesEntireBNZero=(int(cover.total_degree())==0),
      preservesEntireUnpaidCoverZero=True,
      factorizationOrOldSupportComparisonPerformed=False,statistics=STAT)
 else:
  assert pureweight(common)
  say('nonconstant_same_f_original_gcd_retained',
      degree=len(g)-1,monicGcd=rp(target),
      denominatorClearedNecessaryPolynomial=pp(terminal),
      unresolvedEntireNewWeightPoles=True,excludesEntireBNZero=False,
      statistics=STAT)
say('completed_new_bN_zero_same_f_original_input',
    noOldNormOrMatrixGoal=True,noPhysicalDInverse=True,
    secondsBudget=120,memoryBudgetBytes=1024**3,statistics=STAT)
