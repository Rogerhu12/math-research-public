#!/usr/bin/env python3
"""FIRST: four reduced unit points, two-half weights, degree-four zero node.
Seven complete original necessities on the whole two-parameter mean chart.
No mathematical-file dependency, coefficient cache, pilot or old frozen tail.
The only generic order and all field orders are fixed below.
All v roots, zeta=0, zero heads and original cover multiplicities are retained.
The closing targets are 1 or literal old-unit products to the fixed power 24.
120 s / 1 GiB from this first clock; the external driver has 135 s.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter()
DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

POWER=24
STAT={'exactMPProducts':0,'exactUPProducts':0,'baseDenPayments':0,
 'rawMeanReturns':0,'rawNodeReturns':0,'quadraticMatrixReturns':0,
 'pairInverseReturns':0,'pureParameterReturns':0,
 'originalTwelveBridgeReturns':0,'clearedTwelveBridgeReturns':0,
 'genericDivisions':0,'genericSevenReturns':0,
 'genericOrdinarySevenReturn':0,'factorProductReturns':0,
 'wholeFieldInverses':0,'fieldDivisions':0,'fieldSevenReturns':0,
 'supportPrimaryDivisions':0,'ordinarySevenPlusPhiReturns':0,
 'actualRawDenominatorReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('omega','v'),'lex')
wp,vp=ctx.gens()
ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(z):return z if hasattr(z,'to_dict') else ctx.constant(z)
def pp(z):
 z=poly(z)
 data=[(list(map(int,e)),str(c)) for e,c in sorted(z.to_dict().items())]
 return {'degrees':list(map(int,z.degrees())) if z else [-1,-1],
  'totalDegree':int(z.total_degree()) if z else -1,'terms':len(data),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
def up(z):
 data=[(i,str(z[i])) for i in range(int(z.degree())+1) if z[i]]
 return {'degree':int(z.degree()),'terms':len(data),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
def exact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
 STAT['exactMPProducts']+=1
 return q
def uexact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
 STAT['exactUPProducts']+=1
 return q
def pure_omega(p):return all(not int(e[1]) for e in poly(p).to_dict())
def from_u(p):
 return ctx.from_dict({(i,0):p[i] for i in range(int(p.degree())+1) if p[i]})
def to_u(p):
 p=poly(p);assert pure_omega(p)
 n=max((int(e[0]) for e in p.to_dict()),default=-1)
 c=[fmpq(0)]*(n+1)
 for e,a in p.to_dict().items():c[int(e[0])]=a
 out=fmpq_poly(c);assert from_u(out)==p
 return out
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
 def __add__(self,z):
  if isinstance(z,(E,L)):return NotImplemented
  z=R(z)
  if not self:return z
  if not z:return self
  g=self.d.gcd(z.d);a=exact(self.d,g);b=exact(z.d,g)
  return R(self.n*b+z.n*a,a*z.d)
 __radd__=__add__
 def __sub__(self,z):
  if isinstance(z,(E,L)):return NotImplemented
  return self+-R(z)
 def __rsub__(self,z):return R(z)+-self
 def __mul__(self,z):
  if isinstance(z,(E,L)):return NotImplemented
  z=R(z)
  if not self or not z:return R()
  g=self.n.gcd(z.d);h=z.n.gcd(self.d)
  return R(exact(self.n,g)*exact(z.n,h),exact(self.d,h)*exact(z.d,g),False)
 __rmul__=__mul__
 def __truediv__(self,z):
  z=R(z);assert z
  return self*R(z.d,z.n,False)
 def __rtruediv__(self,z):return R(z)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return R(self.n**n,self.d**n,False)
 def __eq__(self,z):
  if isinstance(z,(E,L)):return NotImplemented
  z=R(z);return self.n*z.d==z.n*self.d
def sumR(seq):return sum(seq,R())

# The free four-dimensional coefficient algebra is not treated as a field.
# a^2=omega, zeta^2=omega*v*(v-2)+1/4; zeta is NEVER inverted.
class E:
 def __init__(self,z=0):
  if isinstance(z,E):self.c=z.c;return
  if isinstance(z,(tuple,list)):
   assert len(z)==4;self.c=tuple(R(c) for c in z)
  else:self.c=(R(z),R(),R(),R())
 def __bool__(self):return any(self.c)
 def __neg__(self):return E(tuple(-c for c in self.c))
 def __add__(self,z):
  if isinstance(z,L):return NotImplemented
  z=E(z);return E(tuple(self.c[i]+z.c[i] for i in range(4)))
 __radd__=__add__
 def __sub__(self,z):
  if isinstance(z,L):return NotImplemented
  return self+-E(z)
 def __rsub__(self,z):return E(z)+-self
 def __mul__(self,z):
  if isinstance(z,L):return NotImplemented
  z=E(z)
  if not self or not z:return E()
  out=[R() for _ in range(4)]
  for i,ci in enumerate(self.c):
   if not ci:continue
   for j,cj in enumerate(z.c):
    if not cj:continue
    t=ci*cj
    if i&j&1:t=t*OMEGA
    if i&j&2:t=t*DZ
    out[i^j]=out[i^j]+t
  return E(out)
 __rmul__=__mul__
 def __truediv__(self,z):
  z=E(z);assert not any(z.c[1:]) and z.c[0]
  return E(tuple(c/z.c[0] for c in self.c))
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=E(1);b=self
  while n:
   if n&1:out=out*b
   n//=2
   if n:b=b*b
  return out
 def __eq__(self,z):
  if isinstance(z,L):return NotImplemented
  z=E(z);return all(self.c[i]==z.c[i] for i in range(4))
 def base(self):
  assert not any(self.c[1:])
  return self.c[0]
 def conj_a(self):return E((self.c[0],-self.c[1],self.c[2],-self.c[3]))
 def conj_z(self):return E((self.c[0],self.c[1],-self.c[2],-self.c[3]))

# A small ordinary U-polynomial / Laurent-m module, ONLY for original tags.
# Its coefficient algebra is E. Negative U exponents are never allowed.
class L:
 def __init__(self,z=0):
  if isinstance(z,L):self.t=z.t;return
  if isinstance(z,dict):
   self.t={tuple(e):E(c) for e,c in z.items() if E(c)}
  else:
   z=E(z);self.t={(0,0,0,0,0):z} if z else {}
 def __bool__(self):return bool(self.t)
 def __neg__(self):return L({e:-c for e,c in self.t.items()})
 def __add__(self,z):
  z=L(z);out=dict(self.t)
  for e,c in z.t.items():
   out[e]=out.get(e,E())+c
   if not out[e]:del out[e]
  return L(out)
 __radd__=__add__
 def __sub__(self,z):return self+-L(z)
 def __rsub__(self,z):return L(z)+-self
 def __mul__(self,z):
  z=L(z);out={}
  for e,c in self.t.items():
   for f,d in z.t.items():
    h=tuple(e[i]+f[i] for i in range(5))
    out[h]=out.get(h,E())+c*d
    if not out[h]:del out[h]
  return L(out)
 __rmul__=__mul__
 def __truediv__(self,z):
  z=E(z);assert not any(z.c[1:]) and z.c[0]
  return L({e:c/z for e,c in self.t.items()})
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=L(1);b=self
  while n:
   if n&1:out=out*b
   n//=2
   if n:b=b*b
  return out
 def __eq__(self,z):
  z=L(z);keys=set(self.t)|set(z.t)
  return all(self.t.get(e,E())==z.t.get(e,E()) for e in keys)
 def shift_m(self,n):
  return L({e[:4]+(e[4]+n,):c for e,c in self.t.items()})
def lp(z):
 z=L(z)
 data=[]
 for e,c in sorted(z.t.items()):
  cc=[]
  for j,r in enumerate(c.c):
   if r:
    cc.append((j,pp(r.n),pp(r.d)))
  data.append((list(e),cc))
 return {'termsInUAndM':len(data),
  'lowestMExponent':min((e[4] for e in z.t),default=0),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}

OMEGA=R(wp);VV=R(vp);DELTA=1-4*OMEGA
DZ=OMEGA*VV*(VV-2)+R(1)/4
aa=E((0,1,0,0));zz=E((0,0,1,0));ia=aa/OMEGA
assert aa*ia==1
gg=1-2*aa;hh=1+2*aa
assert gg*hh==DELTA
Dzero=6*OMEGA*VV-(VV+1)/2
PAID=[('omega_a_squared',wp),('Delta',DELTA.n),('v_cycle_excluded',vp),
      ('v_minus_1_CD_excluded',vp-1),('D0_opposite_N_sum',Dzero.n)]
paid_cache=set()
def pay_den(d):
 d=poly(d);assert d
 key=str(d)
 if key in paid_cache:return
 left=d
 for _,atom in PAID:
  while int(left.total_degree())>0:
   tick();g=left.gcd(atom)
   if int(g.total_degree())==0:break
   left=exact(left,g)
 assert left and int(left.total_degree())==0,('unpaid denominator',pp(left))
 paid_cache.add(key);STAT['baseDenPayments']+=1
def pay_e(z):
 for r in E(z).c:pay_den(r.d)

# x=AB has been divided out homogeneously. It is an original paid unit.
weights=[aa,-aa,E(R(1)/2),E(R(1)/2)]
eta=aa*(VV-1)
G=[[E() for _ in range(4)] for _ in range(4)]
def edge(i,j,z):G[i][j]=E(z);G[j][i]=E(z)
edge(0,1,1)
edge(2,3,-DELTA*(VV-1)/4)
edge(0,2,hh*(eta+zz)/2+hh**2/4)
edge(0,3,hh*(eta-zz)/2+hh**2/4)
edge(1,2,-gg*(eta+zz)/2+gg**2/4)
edge(1,3,-gg*(eta-zz)/2+gg**2/4)
def tau(X):return sum((weights[i]*X[i] for i in range(4)),0)
def act(X):return [sum((G[i][j]*weights[j]*X[j] for j in range(4)),0) for i in range(4)]
d=act([E(1)]*4);F=tau(d)/2;Dd=act(d)
MEANS=[]
for i in range(4):
 e=sum((weights[j]*G[i][j]**2 for j in range(4)),E())
 f=e-2*Dd[i]-2*d[i]**2+4*F*d[i]
 assert not f;MEANS.append(f);STAT['rawMeanReturns']+=1
def Nfun(X):
 mu=tau(X);DX=act(X)
 return (tau([(d[i]-F)*X[i]**2 for i in range(4)])/2
  -mu*tau([d[i]*X[i] for i in range(4)])+F*mu**2
  +tau([X[i]*DX[i] for i in range(4)])/4)
def Pfun(X):
 mu=tau(X)
 return tau([z**3 for z in X])/2-3*mu*tau([z**2 for z in X])/2+mu**3

# Original compact node table, checked against the complete original N and P.
c=aa*DELTA
HH=6*OMEGA*VV-1;YY=3*aa*VV
Xstar=aa*((3+4*OMEGA)*VV-1)
kp=aa*(VV+1)+zz;km=aa*(VV+1)-zz
Ptable=[c*(HH+YY)/8,-c*(HH-YY)/8,
 c*kp*(4*kp**2+3*DELTA*VV)/32,c*km*(4*km**2+3*DELTA*VV)/32]
Ntable=[c*(Dzero+Xstar)/16,-c*(Dzero-Xstar)/16,
 c*(8*aa*VV*kp**2+DELTA*(3*VV+1)*kp-2*aa*DELTA*VV)/64,
 c*(8*aa*VV*km**2+DELTA*(3*VV+1)*km-2*aa*DELTA*VV)/64]
Pnodes=[];Nnodes=[]
for i in range(4):
 p=Pfun(G[i]);n=Nfun(G[i])
 assert p==Ptable[i] and n==Ntable[i]
 Pnodes.append(p);Nnodes.append(n);STAT['rawNodeReturns']+=2
Nmat=[[E() for _ in range(4)] for _ in range(4)]
basis=[]
for i in range(4):
 z=[E() for _ in range(4)];z[i]=E(1);basis.append(z)
for i in range(4):
 Nmat[i][i]=Nfun(basis[i])
 for j in range(i):
  z=[basis[i][k]+basis[j][k] for k in range(4)]
  Nmat[i][j]=(Nfun(z)-Nmat[i][i]-Nmat[j][j])/2
  Nmat[j][i]=Nmat[i][j]
for i in range(4):
 assert sum((Nmat[j][k]*G[i][j]*G[i][k] for j in range(4) for k in range(4)),E())==Nnodes[i]
 STAT['quadraticMatrixReturns']+=1

# Only conjugate products of ACTUAL original node units are inverted.
pair_inverse={}
PAIR_PROFILE=[]
for name,values in [('P',Pnodes),('N',Nnodes)]:
 for i,j,label in [(0,1,'AB'),(2,3,'CD')]:
  pr=(values[i]*values[j]).base();assert pr
  pay_den(pr.d)
  PAID.append((name+'_'+label+'_actual_node_product',pr.n))
  pair_inverse[(name,i)]=values[j]/pr
  pair_inverse[(name,j)]=values[i]/pr
  assert values[i]*pair_inverse[(name,i)]==1
  assert values[j]*pair_inverse[(name,j)]==1
  STAT['pairInverseReturns']+=2
  PAIR_PROFILE.append({'label':name+label,'numerator':pp(pr.n),'denominator':pp(pr.d)})
ip=[pair_inverse[('P',i)] for i in range(4)]
inn=[pair_inverse[('N',i)] for i in range(4)]
rat=[Pnodes[i]*inn[i] for i in range(4)]
normscale=64*ia/DELTA
nval=[normscale*Nnodes[i]**3*ip[i]**2 for i in range(4)]
RAW_E=[
 (nval[0]-nval[1])*ia,
 tau(rat)-1,
 (nval[2]-nval[3])*zz*ia,
 nval[0]+nval[1]-nval[2]-nval[3],
 tau([r**2 for r in rat])-2,
 tau([r**3 for r in rat])-4,
 Nfun(rat)]
LABELS=['same_m_cube_AB_div_a','zero_first_moment',
 'same_m_cube_CD_times_zeta_div_a','same_m_cube_pair_sum',
 'zero_second_moment','zero_third_moment','original_zero_N_value']
RAW=[r.base() for r in RAW_E]
RAW_NUM=[r.n for r in RAW];RAW_DEN=[r.d for r in RAW]
for r in RAW:
 pay_den(r.d)
 assert int(r.n.degrees()[1])<=POWER
 STAT['pureParameterReturns']+=1

# Exact original-source bridge in E[U_A,U_B,U_C,U_D,m,m^-1].
# The 12 originals are C_i=P_i+U_i^3, H_i=N_i+tau(U) U_i^2,
# the TRUE Ew, P(U), N(U), and the defining equation m-tau(U).
# Every substitution of m for tau(U) retains its ordinary TDEF multiplier.
U=[]
for i in range(4):
 e=[0]*5;e[i]=1;U.append(L({tuple(e):E(1)}))
mm=L({(0,0,0,0,1):E(1)})
im=L({(0,0,0,0,-1):E(1)})
Cs=[L(Pnodes[i])+U[i]**3 for i in range(4)]
mass=tau(U);TDEF=mm-mass
Hs=[L(Nnodes[i])+mass*U[i]**2 for i in range(4)]
U2=tau([z**2 for z in U])
EW=U2-2*mass**2
CW=Pfun(U)
JP=mm**2+mm*mass+mass**2-3*U2/2
assert mm**3-3*mm*U2/2+tau([z**3 for z in U])/2==CW+TDEF*JP
NW=sum((Nmat[i][j]*U[i]*U[j] for i in range(4) for j in range(4)),L())
assert NW==Nfun(U)
ORIGINAL=Cs+Hs+[EW,CW,NW,TDEF]
for original in ORIGINAL:
 for ec in original.t.values():
  for rc in ec.c:assert rc.d==ONE
ORIGINAL_LABELS=['C_A','C_B','C_C','C_D','H_A','H_B','H_C','H_D',
                'Ew','Pw','Nw','m_minus_tau_U']
def tzero():return [L() for _ in range(12)]
def tadd(a,b):return [a[i]+b[i] for i in range(12)]
def tsub(a,b):return [a[i]-b[i] for i in range(12)]
def tscale(a,z):return [t*z for t in a]
def tsum(seq):
 out=tzero()
 for a in seq:out=tadd(out,a)
 return out
def tret(value,tags):
 assert sum((tags[i]*ORIGINAL[i] for i in range(12)),L())==L(value)
 STAT['originalTwelveBridgeReturns']+=1
Ztags=[];Dtags=[];Ftags=[];Ntags=[]
for i in range(4):
 z=tzero();z[i]=-mm;z[4+i]=U[i];z[11]=U[i]**3
 Zi=U[i]*Hs[i]-mm*Cs[i]+TDEF*U[i]**3
 assert Zi==U[i]*Nnodes[i]-mm*Pnodes[i]
 tret(Zi,z);Ztags.append(z)
 dt=tscale(z,-im*inn[i])
 tret(L(rat[i])-im*U[i],dt);Dtags.append(dt)
 ft=tscale(z,-mm*(U[i]*Nnodes[i]+mm*Pnodes[i]))
 ft[4+i]=ft[4+i]+Nnodes[i]**2
 ft[11]=ft[11]+U[i]**2*Nnodes[i]**2
 tret(L(Nnodes[i]**3)+mm**3*Pnodes[i]**2,ft)
 Ftags.append(ft)
 nt=tscale(ft,normscale*ip[i]**2)
 tret(L(nval[i])+mm**3*normscale,nt);Ntags.append(nt)
M1=tsum(tscale(Dtags[i],weights[i]) for i in range(4))
M1[11]=M1[11]-im
M2=tsum(tscale(Dtags[i],weights[i]*(L(rat[i])+im*U[i])) for i in range(4))
M2[8]=M2[8]+im**2;M2[11]=M2[11]-2*im**2*(mm+mass)
M3=tsum(tscale(Dtags[i],weights[i]*(L(rat[i]**2)+rat[i]*im*U[i]+im**2*U[i]**2))
        for i in range(4))
M3[8]=M3[8]+3*im**2;M3[9]=M3[9]+2*im**3
M3[11]=M3[11]+2*im**3*JP-6*im**2*(mm+mass)
MN=tzero();MN[10]=im**2
for i in range(4):
 pol=sum((Nmat[i][j]*(L(rat[j])+im*U[j]) for j in range(4)),L())
 MN=tadd(MN,tscale(Dtags[i],pol))
BRIDGE=[
 tscale(tsub(Ntags[0],Ntags[1]),ia),M1,
 tscale(tsub(Ntags[2],Ntags[3]),zz*ia),
 tsub(tadd(Ntags[0],Ntags[1]),tadd(Ntags[2],Ntags[3])),M2,M3,MN]
BRIDGE_DEN=[];BRIDGE_META=[]
for j,tags in enumerate(BRIDGE):
 tick();tret(RAW_E[j],tags)
 den=RAW_DEN[j]
 for tag in tags:
  for e,ec in tag.t.items():
   assert all(q>=0 for q in e[:4]) and e[4]>=-3
   for rc in ec.c:
    if rc:
     pay_den(rc.d);den=exact(den,den.gcd(rc.d))*rc.d
 pay_den(den)
 cleared=[(tag*E(R(den))).shift_m(3) for tag in tags]
 for tag in cleared:
  for e,ec in tag.t.items():
   assert all(q>=0 for q in e)
   for rc in ec.c:assert rc.d==ONE
 left=L(RAW_E[j]*R(den)).shift_m(3)
 assert sum((cleared[i]*ORIGINAL[i] for i in range(12)),L())==left
 STAT['clearedTwelveBridgeReturns']+=1
 BRIDGE_DEN.append(den)
 BRIDGE_META.append({'label':LABELS[j],'oldUnitDenominator':pp(den),
  'powerOfOriginalM':3,'ordinaryTwelveMultipliers':[lp(q) for q in cleared]})
say('complete_two_half_definitions_and_seven_original_bridges',
 originalScope='characteristic-zero unit1^4, zero-degree-four m nonzero, weights a,-a,1/2,1/2',
 scaleABNormalizedByOldUnit=True,zetaNeverInverted=True,
 coefficientAlgebraRelations=['a^2=omega','zeta^2=omega*v*(v-2)+1/4'],
 originalLabels=ORIGINAL_LABELS,pairUnitProducts=PAIR_PROFILE,
 oldAtoms=[{'label':label,'polynomial':pp(atom)} for label,atom in PAID],
 seven=[{'index':j,'label':LABELS[j],'numerator':pp(RAW_NUM[j]),
         'actualDenominator':pp(RAW_DEN[j])} for j in range(7)],
 originalBridge=BRIDGE_META,fixedLiteralPositiveTargetPower=POWER,
 allVNumeratorDegreesAtMost24=True,allZetaZeroAndPrimaryThicknessRetained=True)

# Rational functions of omega only. These generic arithmetic inverses
# are not paid units: their ACTUAL terminal denominators form the cover.
class Q:
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,Q):self.n=n.n;self.d=n.d;return
  n=n if isinstance(n,fmpq_poly) else fmpq_poly([n])
  d=fmpq_poly([1]) if d is None else (d if isinstance(d,fmpq_poly) else fmpq_poly([d]))
  assert d
  if not n:self.n=fmpq_poly([]);self.d=fmpq_poly([1]);return
  if reduce:
   g=n.gcd(d);n=uexact(n,g);d=uexact(d,g)
  lc=d[int(d.degree())];self.n=n*(fmpq(1)/lc);self.d=d*(fmpq(1)/lc)
 def __bool__(self):return bool(self.n)
 def __neg__(self):return Q(-self.n,self.d,False)
 def __add__(self,z):
  z=Q(z)
  if not self:return z
  if not z:return self
  g=self.d.gcd(z.d);a=uexact(self.d,g);b=uexact(z.d,g)
  return Q(self.n*b+z.n*a,a*z.d)
 __radd__=__add__
 def __sub__(self,z):return self+-Q(z)
 def __rsub__(self,z):return Q(z)+-self
 def __mul__(self,z):
  z=Q(z)
  if not self or not z:return Q()
  g=self.n.gcd(z.d);h=z.n.gcd(self.d)
  return Q(uexact(self.n,g)*uexact(z.n,h),uexact(self.d,h)*uexact(z.d,g),False)
 __rmul__=__mul__
 def __truediv__(self,z):
  z=Q(z);assert z
  return self*Q(z.d,z.n,False)
 def __eq__(self,z):
  z=Q(z);return self.n*z.d==z.n*self.d

# One polynomial engine, with exact quotient/remainder product return
# in either QQ(omega)[v] or an entire irreducible QQ field [v].
class UP:
 def __init__(self,zero,one,add,mul,inv,stat):
  self.z=zero;self.o=one;self.ca=add;self.cm=mul;self.ci=inv;self.stat=stat
 def norm(self,a):
  a=list(a)
  while a and not a[-1]:a.pop()
  return a
 def add(self,a,b):
  return self.norm([self.ca(a[i] if i<len(a) else self.z,b[i] if i<len(b) else self.z)
                    for i in range(max(len(a),len(b)))])
 def neg(self,a):return [-v for v in a]
 def sub(self,a,b):return self.add(a,self.neg(b))
 def scale(self,a,c):return self.norm([self.cm(v,c) for v in a])
 def mul(self,a,b):
  if not a or not b:return []
  out=[self.z]*(len(a)+len(b)-1)
  for i,u in enumerate(a):
   if not u:continue
   for j,v in enumerate(b):
    if v:out[i+j]=self.ca(out[i+j],self.cm(u,v))
  return self.norm(out)
 def power(self,a,n):
  assert n>=0;out=[self.o];a=self.norm(a)
  while n:
   tick()
   if n&1:out=self.mul(out,a)
   n//=2
   if n:a=self.mul(a,a)
  return out
 def div(self,a,b):
  tick();a=self.norm(a);b=self.norm(b);assert b
  before=list(a);v=list(a);q=[self.z]*max(0,len(a)-len(b)+1)
  ilc=self.ci(b[-1])
  while v and len(v)>=len(b):
   tick();shift=len(v)-len(b);c=self.cm(v[-1],ilc);q[shift]=self.ca(q[shift],c)
   for j,bj in enumerate(b):v[j+shift]=self.ca(v[j+shift],-self.cm(c,bj))
   v=self.norm(v)
  q=self.norm(q)
  assert self.add(self.mul(q,b),v)==before
  STAT[self.stat]+=1
  return q,v
 def gcd(self,a,b):
  a=self.norm(a);b=self.norm(b)
  while b:
   _,r=self.div(a,b);a,b=b,r
  return self.scale(a,self.ci(a[-1])) if a else []
 def sum(self,seq):
  out=[]
  for a in seq:out=self.add(out,a)
  return out

class TaggedGCD:
 def __init__(self,polys,ops,stat):
  assert len(polys)==7
  self.raw=polys;self.p=ops;self.stat=stat
 def zero(self):return [[] for _ in range(7)]
 def unit(self,j):
  t=self.zero();t[j]=[self.p.o];return t
 def add(self,a,b):return [self.p.add(a[i],b[i]) for i in range(7)]
 def scale(self,a,b):return [self.p.mul(t,b) for t in a]
 def sub(self,a,b):return [self.p.sub(a[i],b[i]) for i in range(7)]
 def ret(self,value,tags):
  assert self.p.norm(value)==self.p.sum(self.p.mul(tags[i],self.raw[i]) for i in range(7))
  STAT[self.stat]+=1
 def run(self,checkpoint):
  g=[];gt=self.zero();used=[]
  for j in range(7):
   b=list(self.raw[j]);bt=self.unit(j)
   while b:
    q,r=self.p.div(g,b)
    rt=self.sub(gt,self.scale(bt,q))
    g,b=b,r;gt,bt=bt,rt
   if g:
    iv=self.p.ci(g[-1]);g=self.p.scale(g,iv)
    gt=[self.p.scale(t,iv) for t in gt]
   self.ret(g,gt);used.append(j);checkpoint(j,g)
   # Later ORIGINALS are already fully constructed and returned; a unit
   # gcd needs no further divisions. No alternate order or target is used.
   if len(g)==1:break
  return g,gt,used

def select_support(g,ops,atoms):
 rem=list(g);selected=[]
 for j,value in enumerate(atoms):
  first=True
  while len(rem)>1:
   tick();d=ops.gcd(rem,value)
   if len(d)<=1:break
   rem,rr=ops.div(rem,d);assert not rr
   STAT['supportPrimaryDivisions']+=1
   if first:selected.append(j);first=False
  if len(rem)<=1:break
 return rem,selected

GOPS=UP(Q(),Q(1),lambda a,b:a+b,lambda a,b:a*b,lambda a:Q(1)/a,'genericDivisions')
def generic_image(p):
 p=poly(p)
 degree=max((int(e[1]) for e in p.to_dict()),default=-1)
 out=[]
 for j in range(degree+1):
  c=ctx.from_dict({(int(e[0]),0):z for e,z in p.to_dict().items() if int(e[1])==j})
  out.append(Q(to_u(c)))
 return GOPS.norm(out)
def generic_lift(a):
 out=R()
 for j,c in enumerate(a):
  if c:out=out+R(from_u(c.n)*vp**j,from_u(c.d))
 assert pure_omega(out.d)
 return out
def gp(a):
 data=[(j,up(c.n),up(c.d)) for j,c in enumerate(a) if c]
 return {'vDegree':len(a)-1,'vTerms':len(data),
         'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
def generic_stage():
 raws=[generic_image(p) for p in RAW_NUM]
 atoms=[generic_image(p) for _,p in PAID]
 tg=TaggedGCD(raws,GOPS,'genericSevenReturns')
 def checkpoint(j,g):
  say('fixed_generic_original_gcd_checkpoint',originalIndex=j,originalLabel=LABELS[j],
      gcd=gp(g),notAnEntireParameterConclusion=True)
 g,gt,used=tg.run(checkpoint)
 if not g:
  say('generic_all_seven_zero_entire_parameter_space_retained',usedOriginals=used,
      noPureOmegaCoverClaimed=True,noReplacementTargetOrTail=True)
  return None
 assert len(g)-1<=POWER
 selected=[];power=0
 if len(g)==1:
  assert g==[Q(1)];literalTarget=ONE;target=g;tags=gt
 else:
  rem,selected=select_support(g,GOPS,atoms)
  if len(rem)>1:
   say('generic_unpaid_curve_and_all_special_parameters_retained',
       completeGcd=gp(g),unpaidRemainder=gp(rem),usedOriginals=used,
       oldAtomsUsed=[PAID[j][0] for j in selected],
       noPureOmegaCoverClaimed=True,noReplacementTargetOrTail=True)
   return None
  assert rem and len(rem)==1
  literalProduct=ONE;product=[Q(1)]
  for j in selected:literalProduct*=PAID[j][1];product=GOPS.mul(product,atoms[j])
  assert generic_image(literalProduct)==product
  power=POWER;literalTarget=literalProduct**power;pay_den(literalTarget)
  target=GOPS.power(product,power)
  assert generic_image(literalTarget)==target
  multiplier,remainder=GOPS.div(target,g);assert not remainder
  tags=tg.scale(gt,multiplier);tg.ret(target,tags)
 lifted=[generic_lift(t) for t in tags]
 assert sumR(lifted[i]*R(RAW_NUM[i]) for i in range(7))==R(literalTarget)
 cover=ONE
 for value in lifted:
  assert pure_omega(value.d)
  cover=exact(cover,cover.gcd(value.d))*value.d
 assert pure_omega(cover) and cover
 ordinary=[exact(cover,value.d)*value.n for value in lifted]
 assert sum((ordinary[i]*RAW_NUM[i] for i in range(7)),ZERO)==cover*literalTarget
 rawtags=[ordinary[i]*RAW_DEN[i] for i in range(7)]
 assert sumR(R(rawtags[i])*RAW[i] for i in range(7))==R(cover*literalTarget)
 STAT['genericOrdinarySevenReturn']+=1
 STAT['actualRawDenominatorReturns']+=7
 cp=to_u(cover)
 say('generic_actual_terminal_denominators_ordinary_seven_cover',
  fixedUsedOriginalOrder=used,pureOmegaCover=up(cp),literalOldUnitTarget=pp(literalTarget),
  targetPower=power,selectedOldAtoms=[PAID[j][0] for j in selected],
  ordinaryNumeratorMultipliers=[pp(p) for p in ordinary],
  actualRawDenominatorMultipliers=[pp(p) for p in rawtags],
  allSevenOriginalBridgeDAGsRetained=True,
  onlyActualTerminalPureOmegaDenominatorsEnterCover=True,
  allNewOmegaZerosToBeHandledByCompleteQQFields=True,
  noUnknownLeadingCoefficientIsDeclaredUnit=True)
 return cp

COVER=generic_stage()
if COVER is None:
 say('complete_first_input_without_generic_cover',
  entireNamedTwoHalfChartExcluded=False,allParametersRetained=True,
  allUnreturnedWorkFrozen=True,noRetriesOrReplacementTargets=True)
 raise SystemExit(0)
assert COVER
if int(COVER.degree())==0:
 say('complete_two_half_original_unit_return',
  pureOmegaCover=up(COVER),allFieldsAccountedFor=True,
  entireNamedTwoHalfDegreeFourChartExcluded=True,
  generalUnit1111OrISPExcluded=False,noOldFrozenTargetResumed=True)
 raise SystemExit(0)

# Full QQ factorization, fixed degree/lexicographic-string order, all powers.
lead=COVER[int(COVER.degree())]
monicCover=COVER*(fmpq(1)/lead)
scalar,ff=monicCover.factor();scalar=fmpq(scalar)
FACTORS=[]
for f,mul in ff:
 mul=int(mul);lc=f[int(f.degree())]
 phi=f*(fmpq(1)/lc);scalar*=lc**mul;FACTORS.append((phi,mul))
FACTORS.sort(key=lambda fm:(int(fm[0].degree()),str(fm[0])))
rebuild=fmpq_poly([scalar])
for phi,mul in FACTORS:
 rebuild*=phi**mul;STAT['factorProductReturns']+=1
assert rebuild==monicCover and rebuild*lead==COVER
STAT['factorProductReturns']+=1
say('complete_new_pure_omega_QQ_factorization',
 cover=up(COVER),monicCover=up(monicCover),originalLeading=str(lead),factorScalar=str(scalar),
 factors=[{'index':i,'factor':up(f),'multiplicity':m} for i,(f,m) in enumerate(FACTORS)],
 allOriginalCoverPowersRetained=True,
 noIndividualEmbeddingOrVRootChosen=True)

def solve_field(phi,multiplicity,index):
 """The entire QQ[omega]/phi and all v roots, with no root choice."""
 tick();nd=int(phi.degree());assert nd>0 and phi[nd]==1
 def K(z=0):
  return (z if isinstance(z,fmpq_poly) else fmpq_poly([z]))%phi
 KZ=K();KO=K(1);KW=K(fmpq_poly([0,1]))
 def ca(a,b):return (a+b)%phi
 def cm(a,b):return (a*b)%phi
 inv_cache={}
 def ci(z):
  tick();z=K(z);assert z;key=str(z)
  if key in inv_cache:return inv_cache[key]
  a,b=phi,z;s0,s1=KZ,KO
  while b:
   q,r=divmod(a,b);assert a==q*b+r
   a,b=b,r;s0,s1=s1,(s0-q*s1)%phi
  assert int(a.degree())==0 and a[0]
  ans=(s0*(fmpq(1)/a[0]))%phi
  assert cm(ans,z)==KO
  inv_cache[key]=ans;STAT['wholeFieldInverses']+=1
  return ans
 ops=UP(KZ,KO,ca,cm,ci,'fieldDivisions')
 omega_powers=[KO]
 def image(p):
  out={}
  for e,c0 in poly(p).to_dict().items():
   ew,ev=map(int,e)
   while len(omega_powers)<=ew:omega_powers.append(cm(omega_powers[-1],KW))
   out[ev]=ca(out.get(ev,KZ),cm(K(c0),omega_powers[ew]))
  if not out:return []
  arr=[KZ]*(max(out)+1)
  for j,c0 in out.items():arr[j]=c0
  return ops.norm(arr)
 def lift(a):
  data={}
  for j,c0 in enumerate(a):
   for i in range(int(c0.degree())+1):
    if c0[i]:data[(i,j)]=c0[i]
  return ctx.from_dict(data)
 def profile(a):
  a=ops.norm(a)
  data=[(j,[(i,str(c0[i])) for i in range(int(c0.degree())+1) if c0[i]])
        for j,c0 in enumerate(a) if c0]
  return {'vDegree':len(a)-1,'vTerms':len(data),
          'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 rawnum=[image(p) for p in RAW_NUM]
 atom_values=[image(p) for _,p in PAID]
 tg=TaggedGCD(rawnum,ops,'fieldSevenReturns')
 phiMP=from_u(phi)
 def finish(target,tags,literalTarget,status,reason,selected,power,used):
  tick();tg.ret(target,tags)
  assert image(literalTarget)==ops.norm(target)
  pay_den(literalTarget)
  lifted=[lift(t) for t in tags]
  difference=literalTarget-sum((lifted[j]*RAW_NUM[j] for j in range(7)),ZERO)
  phiTag=exact(difference,phiMP)
  assert sum((lifted[j]*RAW_NUM[j] for j in range(7)),ZERO)+phiTag*phiMP==literalTarget
  STAT['ordinarySevenPlusPhiReturns']+=1
  rawtags=[lifted[j]*RAW_DEN[j] for j in range(7)]
  assert sumR(R(rawtags[j])*RAW[j] for j in range(7))+R(phiTag*phiMP)==R(literalTarget)
  STAT['actualRawDenominatorReturns']+=7
  say('whole_QQ_field_literal_old_unit_seven_original_return',
   factorIndex=index,fieldDegree=nd,factor=up(phi),originalCoverMultiplicity=multiplicity,
   status=status,reason=reason,usedOriginalIndices=used,
   selectedLiteralOldAtoms=selected,targetPower=power,
   fieldTarget=profile(target),literalOldUnitTarget=pp(literalTarget),
   ordinaryNumeratorMultipliers=[pp(t) for t in lifted],
   actualRawDenominatorMultipliers=[pp(t) for t in rawtags],
   ordinaryPhiMultiplier=pp(phiTag),
   ordinarySevenPlusPhiReturned=True,allActualSevenDenominatorsReturned=True,
   checkedTwelveOriginalBridgeDAGRetained=True,
   allFieldEmbeddingsAndAllVRootsAndZetaZeroRetained=True,
   literalTargetNotOnlyItsResidueRepresentative=True,
   coverMultiplicityRetainedInGlobalProduct=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
   'status':status,'reason':reason,'selectedOldAtoms':selected,'targetPower':power}

 # No generic pivot or generic polynomial degree is assumed on this field.
 for (label,atom),value in zip(PAID,atom_values):
  if not value:
   return finish([],tg.zero(),atom,'paid-forbidden',
                 'whole-literal-old-unit-polynomial-zero',[label],1,[])
 say('whole_QQ_field_original_polynomials_all_heads_retained',
  factorIndex=index,fieldDegree=nd,factor=up(phi),originalCoverMultiplicity=multiplicity,
  originalNumerators=[{'label':LABELS[j],'value':profile(rawnum[j])} for j in range(7)],
  oldAtoms=[{'label':label,'value':profile(value)}
            for (label,_),value in zip(PAID,atom_values)],
  allActualSpecializedHeadsRetained=True,
  noNormOfSupportInverted=True,noSelectedVOrZetaRoot=True)
 def checkpoint(j,g):
  say('whole_QQ_field_fixed_original_gcd_checkpoint',
   factorIndex=index,fieldDegree=nd,originalIndex=j,originalLabel=LABELS[j],
   gcd=profile(g),allVRootsAndMultiplicitiesRetained=True)
 g,gt,used=tg.run(checkpoint)
 if not g:
  say('whole_QQ_field_all_seven_zero_retained',
   factorIndex=index,fieldDegree=nd,factor=up(phi),originalCoverMultiplicity=multiplicity,
   allFiniteVAndAllZetaFibersRetained=True,usedOriginalIndices=used,
   noReplacementTargetOrTail=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'retained','reason':'all-seven-zero'}
 assert len(g)-1<=POWER
 if len(g)==1:
  assert g==[KO]
  return finish(g,gt,ONE,'closed','complete-original-gcd-one',[],0,used)
 rem,selected=select_support(g,ops,atom_values)
 if len(rem)>1:
  say('whole_QQ_field_unpaid_joint_roots_retained',
   factorIndex=index,fieldDegree=nd,factor=up(phi),originalCoverMultiplicity=multiplicity,
   usedOriginalIndices=used,completeJointGcd=profile(g),unpaidRemainder=profile(rem),
   oldAtomsUsed=[PAID[j][0] for j in selected],
   allRemainingVRootsAndPrimaryMultiplicityRetained=True,
   noReplacementTargetOrTail=True)
  return {'index':index,'factor':up(phi),'multiplicity':multiplicity,
          'status':'retained','reason':'unpaid-v-gcd','unpaidGcd':profile(rem)}
 assert rem and len(rem)==1
 fieldProduct=[KO];literalProduct=ONE
 for j in selected:
  fieldProduct=ops.mul(fieldProduct,atom_values[j]);literalProduct*=PAID[j][1]
 assert image(literalProduct)==fieldProduct
 target=ops.power(fieldProduct,POWER);literalTarget=literalProduct**POWER
 assert image(literalTarget)==target
 multiplier,remainder=ops.div(target,g);assert not remainder
 tags=tg.scale(gt,multiplier);tg.ret(target,tags)
 return finish(target,tags,literalTarget,'closed',
  'complete-joint-gcd-supported-on-old-unit-polynomials',
  [PAID[j][0] for j in selected],POWER,used)

OUTCOMES=[]
for index,(phi,multiplicity) in enumerate(FACTORS):
 tick();OUTCOMES.append(solve_field(phi,multiplicity,index))
retained=[r['index'] for r in OUTCOMES if r['status']=='retained']
closed=[r['index'] for r in OUTCOMES if r['status']=='closed']
absent=[r['index'] for r in OUTCOMES if r['status']=='paid-forbidden']
remaining=fmpq_poly([1])
for j in retained:remaining*=FACTORS[j][0]**FACTORS[j][1]
say('complete_two_half_seven_original_first_outcome',
 sourceScope='characteristic-zero unit1^4 isolated zero degree4 m nonzero, two-half weights',
 fixedSevenOrder=LABELS,fixedLiteralPositiveTargetPower=POWER,
 originalCover=up(COVER),completeFactorCount=len(FACTORS),
 closed=closed,paidForbidden=absent,retained=retained,
 remainingNecessaryOmegaCover=up(remaining),
 allOriginalCoverMultiplicitiesAccountedFor=True,
 entireNamedTwoHalfDegreeFourChartExcluded=not retained,
 otherDegreeFourWeightFamiliesAndISPExcluded=False,
 allTerminalReturnsOrdinarySevenPlusPhiAndActualOriginalDenominators=True,
 allSevenTwelveOriginalBridgeDAGsRetained=True,
 globalReturnByProductOfLiteralTargetsAndAllCoverPowers=True,
 noMathematicalFileDependencies=True,noOldFrozenTargetResumed=True,
 noPilotNoReorderNoBudgetExtensionNoRetry=True)
