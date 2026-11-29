#!/usr/bin/env python3
"""NEW same-Q original norms on the complete irreducible H48 curve.

Necessary H48 coefficients and its old three-original multipliers are defined
from the frozen four-column formula only; their canonical profile is pinned.
No four-column identity, factorization, point, or prior comparison is rerun.
New targets: two positive-leading-power E2/E3 and E2/full-NV norms; their
complete original returns; fixed-order QQ(u)[Q] Bezout with H48; finally all
seven actual numerator multipliers are combined before the sole denominator
cover. Every pure-u pole is retained. No claim of an empty H48 branch follows
from generic rank or a generic unit. ONE absolute 120 s / 1 GiB / outer 135.
The finite pure-u factors, when produced, are parameters for subsequent whole
constant-field fibers, not deletions of those fibers.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'paidDenominatorChecks':0,
 'newNormIdentities':0,'newNormPrimitiveReturns':0,'newQDivisions':0,
 'newQGcdEdges':0,'newQBezoutReturns':0,'newGenericOriginalReturns':0,
 'newUnitOriginalReturns':0,
 'newCoverOriginalReturns':0,'newCoverFactorProducts':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('u','Q','lambda','t'),'lex')
up,Qp,lp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);dd=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*4,
         'totalDegree':int(v.total_degree()) if v else -1,
         'terms':len(dd),
         'sha256':hashlib.sha256(str(sorted(dd.items())).encode()).hexdigest()}
def exact(a,b):
 tick();q,r=divmod(a,b);assert not r and q*b==a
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
def weight(p):return all(not any(map(int,e[2:])) for e in p.to_dict())
paid_seen=set()
def oldpaid(v):
 v=R(v);assert weight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  d=v.d
  while int(d.total_degree())>0:
   tick();g=d.gcd(PAID)
   if int(g.total_degree())==0:break
   d=exact(d,g)
  assert d and int(d.total_degree())==0,('unpaid denominator',pp(d))
  paid_seen.add(key);STAT['paidDenominatorChecks']+=1
 return v
def coeff_t(v):
 v=oldpaid(v);groups={}
 for ex,cc in v.n.to_dict().items():
  k=int(ex[3]);ee=(int(ex[0]),int(ex[1]),int(ex[2]),0)
  groups.setdefault(k,{})[ee]=cc
 return {k:R(ctx.from_dict(dd),v.d) for k,dd in groups.items()}
def at_t(v,k):return coeff_t(v).get(k,R())
def lambda_degree(v):
 v=oldpaid(v);assert all(int(e[3])==0 for e in v.n.to_dict())
 return max((int(e[2]) for e in v.n.to_dict()),default=-1)
def lambda_coeffs(p,bound):
 p=poly(p);groups={}
 for ex,cc in p.to_dict().items():
  assert int(ex[3])==0
  k=int(ex[2]);assert k<=bound
  ee=(int(ex[0]),int(ex[1]),0,0)
  groups.setdefault(k,{})[ee]=cc
 out=[ctx.from_dict(groups.get(k,{})) for k in range(bound+1)]
 assert sum((out[k]*lp**k for k in range(bound+1)),ZERO)==p
 return out
u,Q,lam,t=map(R,(up,Qp,lp,tp))
s=u-1;delta=1-Q;L=Q-2*s*(u-2);ell=L/Q;m=u-ell
Lp=Qp-2*(up-1)*(up-2);Mnp=2*up*Lp-Lp*Lp-up*up*Qp
M=R(Mnp)/Q;bc=M/(4*delta);aw0=1-ell
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
PAID=Qp*(Qp-1)*(up-1)*(Qp+4*(up-1))*Lp*Mnp*(up*Qp-Lp)*(3*Qp-2*Lp)*(Qp-4*(up-1)**2)

# Entire beta=0 affine chart; no old C37 coefficient definition needed.
f=u-u/(2*ell)+(2*Q*m/J)*lam
Er=(P02*lam+4*s*s*f+s*T0)/Q
T=T0*Er/P02-ell
sigma=(ell*(lam-R(3)/2)-T)/m
w=lam-1-T;V=f-Er+bc*t;A1=2*Er
W1=T0/2+2*u*f
x=(theta*V-m*W1)/M;y=(ell*W1-u*V)/M
for value in [f,Er,T,sigma,w,V,A1,W1,x,y]:oldpaid(value)

# True dual-germ multiplication, including the genuine d*d in mean1.
class E:
 def __init__(self,a=0,b=0):
  if isinstance(a,E):self.a=a.a;self.b=a.b;return
  self.a=R(a);self.b=R(b)
 def __bool__(self):return bool(self.a) or bool(self.b)
 def __neg__(self):return E(-self.a,-self.b)
 def __add__(self,v):
  v=E(v);return E(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __sub__(self,v):return self+-E(v)
 def __rsub__(self,v):return E(v)+-self
 def __mul__(self,v):
  v=E(v);return E(self.a*v.a+delta*self.b*v.b,
                 self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=R(v);return E(self.a/v,self.b/v)
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  out=E(1)
  for _ in range(n):out=out*self
  return out
 def __eq__(self,v):
  v=E(v);return self.a==v.a and self.b==v.b
 def conj(self):return E(self.a,-self.b)
bw=E(ell/2,m/(2*delta));cw=bw.conj();aw=E(aw0)
p=E(1,1);q=p.conj();X=E(x,y);Y=X.conj()
rB=X-aw*p-cw*E(t);rC=Y-aw*q-bw*E(t)
rows=[[E(),E(),p,q],[E(),E(A1),rB,rC],
      [p,rB,E(),E(t)],[q,rC,E(t),E()]]
one=[E(1),E(),E(1),E(1)]
def va(v,w):return [v[i]+w[i] for i in range(4)]
def vm(v,w):return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tr(v):return aw*v[0]+v[1]+bw*v[2]+cw*v[3]
def DK(v):return [tr(vm(row,v)) for row in rows]
d=DK(one);F2=tr(d);Kd=DK(d)
def N4(v):
 vv=vm(v,v);tv=tr(v)
 return 2*tr(vm(d,vv))-F2*tr(vv)-4*tv*tr(vm(d,v))+2*F2*tv*tv+tr(vm(v,DK(v)))
def mean(j):
 sq=2*tr(vm(rows[0],rows[1])) if j==1 else tr(vm(rows[j],rows[j]))
 return sq-2*Kd[j]-2*vm(d,d)[j]+2*F2*d[j]
E1e=mean(1);EB=mean(2);EC=mean(3)
assert not E1e.b and EC==EB.conj()
E1=E1e.a;EBe=EB.a;EBo=EB.b
N1e=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1e.b;N1=N1e.a
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
aa=lam-R(3)/2;h=E(lam-R(1)/2,-sigma);k=h.conj()
E2e=bw*(h-1)**2+cw*(k-1)**2-E(A2)
E3e=bw*(h-1)**3+cw*(k-1)**3-E(B3)
NVe=N4([E(1),E(w),h,k])
assert not E2e.b and not E3e.b and not NVe.b
E2,E3,NV=E2e.a,E3e.a,NVe.a
RAW=[oldpaid(v) for v in [E2,E1,N1,E3,NV,EBe,EBo]]
LABELS=['E2','true_E1','complete_N1','E3','complete_NV','EBe','EBo']
RAW_NUM=[v.n for v in RAW]
def ztag():return [R() for _ in RAW]
def unit_tag(i):
 out=ztag();out[i]=R(1);return out
def ts(tag,c):return [c*v for v in tag]
def ta(a,b):return [x+y for x,y in zip(a,b)]
def tm(a,b):return [x-y for x,y in zip(a,b)]
def raw_return(value,tag,key):
 assert value==sumR(c*v for c,v in zip(tag,RAW));STAT[key]+=1
def hat(v):return v[0]+v[1]*t



# These are only necessary coefficient definitions from frozen source 5d2a.
# Do not call its old four-column return, factor, or monic-parameter gate.
def def_lam_vector(p0,bound):
 out=[{} for _ in range(bound+1)]
 for ex,cc in p0.to_dict().items():
  k=int(ex[2])
  if int(ex[3]) or k>bound:raise ValueError('definition lambda degree')
  out[k][(int(ex[0]),int(ex[1]),0,0)]=cc
 return [ctx.from_dict(v0) for v0 in out]
def det3p(a0):
 return (a0[0][0]*(a0[1][1]*a0[2][2]-a0[1][2]*a0[2][1])
       -a0[0][1]*(a0[1][0]*a0[2][2]-a0[1][2]*a0[2][0])
       +a0[0][2]*(a0[1][0]*a0[2][1]-a0[1][1]*a0[2][0]))
def_columns=[def_lam_vector(p0,3) for p0 in
             [RAW[0].n,lp*RAW[0].n,RAW[3].n,RAW[4].n]]
def_B=[[def_columns[j][i] for j in range(4)] for i in range(4)]
def_cof=[(-1 if j%2 else 1)*det3p(
          [[def_B[i][k] for k in range(4) if k!=j] for i in range(1,4)])
         for j in range(4)]
def_left=sum((def_B[0][j]*def_cof[j] for j in range(4)),ZERO)
def_numtags=[ZERO for _ in RAW]
def_numtags[0]=def_cof[0]+lp*def_cof[1]
def_numtags[3]=def_cof[2];def_numtags[4]=def_cof[3]
def_common=def_left
for v0 in def_numtags:
 if v0:def_common=def_common.gcd(v0)
H=exact(def_left,def_common)
def_numtags=[exact(v0,def_common) for v0 in def_numtags]
def_removed=ONE
while int(H.total_degree())>0:
 tick();gg=H.gcd(PAID)
 if int(gg.total_degree())==0:break
 H=exact(H,gg);def_removed=def_removed*gg
Htags=[R(v0,def_removed) for v0 in def_numtags]
assert pp(H)['sha256']=='885c48efda9b506fb492f7d47e5fe21668d131607a3a626fa00d2339489f02b1'
say('necessary_H48_definition_only',H=pp(H),
    originalSourceBlob='5d2a66bcf74b7ed877d30c51068e90c67265bc00',
    oldTargetNotReexecuted=True,oldFactorNotReexecuted=True,
    statistics=STAT)

# New E2/F pseudo-remainder and norm, all lambda heads retained.
# a2^2 F = q*E2 + L0 + L1*lambda is a polynomial identity.
a0,a1,a2=lambda_coeffs(RAW[0].n,2)
NEW_SCALARS=[];NEW_TAGS=[]
for idx,name in [(3,'third_moment'),(4,'complete_NV')]:
 tick()
 e0,e1,e2,e3=lambda_coeffs(RAW[idx].n,3)
 q=(a2*e3)*lp+(a2*e2-a1*e3)
 L0=a2*a2*e0-(a2*e2-a1*e3)*a0
 L1=a2*a2*e1-a2*e3*a0-(a2*e2-a1*e3)*a1
 Lin=L0+lp*L1
 assert a2*a2*RAW[idx].n-q*RAW[0].n==Lin
 conjlin=a2*L0-a1*L1-a2*L1*lp
 norm=a2*L0*L0-a1*L0*L1+a0*L1*L1
 nt=[ZERO for _ in RAW]
 nt[0]=L1*L1-conjlin*q
 nt[idx]=conjlin*a2*a2
 assert norm==sum((v0*f0 for v0,f0 in zip(nt,RAW_NUM)),ZERO)
 STAT['newNormIdentities']+=2
 common=norm
 for v0 in nt:
  if v0:common=common.gcd(v0)
 if not common:common=ONE
 norm=exact(norm,common);nt=[exact(v0,common) for v0 in nt]
 assert norm==sum((v0*f0 for v0,f0 in zip(nt,RAW_NUM)),ZERO)
 STAT['newNormPrimitiveReturns']+=1
 removed=ONE
 while norm and int(norm.total_degree())>0:
  tick();gg=norm.gcd(PAID)
  if int(gg.total_degree())==0:break
  norm=exact(norm,gg);removed=removed*gg
 tags=[oldpaid(R(v0,removed)) for v0 in nt]
 assert R(norm)==sumR(v0*R(f0) for v0,f0 in zip(tags,RAW_NUM))
 STAT['newNormPrimitiveReturns']+=1
 assert weight(norm)
 NEW_SCALARS.append(norm);NEW_TAGS.append(tags)
 say('new_same_lambda_original_norm',source=name,
     leadingPolynomial=pp(a2),linearRemainder=[pp(L0),pp(L1)],
     commonAllSeven=pp(common),oldPaidRemoved=pp(removed),
     normProfile=pp(norm),originalNumeratorTags=[rp(v0) for v0 in tags],
     noLambdaHeadInverted=True,allHeadZeroFibersRetained=True,
     statistics=STAT)

# Exact QQ(u)[Q] arithmetic. Coefficient denominators are only in u.
# It is used to construct an ordinary original cover, never to discard poles.
def pure_u(p0):
 return all(not any(map(int,ex[1:])) for ex in p0.to_dict())
def UFrac(v0):
 v0=R(v0);assert pure_u(v0.n) and pure_u(v0.d);return v0
def trim(a0):
 a0=list(a0)
 while a0 and not a0[-1]:a0.pop()
 return a0
def pzero():return []
def pone():return [R(1)]
def padd(a0,b0):
 out=[R() for _ in range(max(len(a0),len(b0)))]
 for i,v0 in enumerate(a0):out[i]=out[i]+v0
 for i,v0 in enumerate(b0):out[i]=out[i]+v0
 return trim(out)
def pneg(a0):return [-v0 for v0 in a0]
def psub(a0,b0):return padd(a0,pneg(b0))
def pscale(a0,c0):
 c0=UFrac(c0);return trim([UFrac(v0*c0) for v0 in a0])
def pmul(a0,b0):
 if not a0 or not b0:return []
 out=[R() for _ in range(len(a0)+len(b0)-1)]
 for i,x0 in enumerate(a0):
  if not x0:continue
  for j,y0 in enumerate(b0):
   if y0:out[i+j]=out[i+j]+x0*y0
 return trim(out)
def peq(a0,b0):return not psub(a0,b0)
def qpoly(p0):
 out={}
 for ex,cc in p0.to_dict().items():
  assert not int(ex[2]) and not int(ex[3])
  k=int(ex[1]);ee=(int(ex[0]),0,0,0)
  out.setdefault(k,{})[ee]=cc
 if not out:return []
 return trim([UFrac(R(ctx.from_dict(out.get(k,{})))) for k in range(max(out)+1)])
def qvalue(p0):return sumR(v0*Q**i for i,v0 in enumerate(p0))
def qprofile(p0):
 # Only one combined rational profile, no coefficient payload.
 return {'QDegree':len(p0)-1,'value':rp(qvalue(p0))}
def pdiv(a0,b0):
 tick();a0=trim(a0);b0=trim(b0);assert b0
 old=list(a0);quot=[R() for _ in range(max(0,len(a0)-len(b0)+1))]
 while a0 and len(a0)>=len(b0):
  tick();d0=len(a0)-len(b0);c0=UFrac(a0[-1]/b0[-1]);quot[d0]=quot[d0]+c0
  for j,v0 in enumerate(b0):a0[d0+j]=a0[d0+j]-c0*v0
  a0=trim(a0)
 quot=trim(quot)
 assert peq(old,padd(pmul(quot,b0),a0))
 STAT['newQDivisions']+=1
 return quot,a0
def addall(rows0):
 out=[]
 for row0 in rows0:out=padd(out,row0)
 return out
def tagadd(a0,b0):return [padd(x0,y0) for x0,y0 in zip(a0,b0)]
def tagsub(a0,b0):return [psub(x0,y0) for x0,y0 in zip(a0,b0)]
def tagscale(a0,c0):return [pscale(v0,c0) for v0 in a0]
def tagpmul(a0,p0):return [pmul(v0,p0) for v0 in a0]
def normalize(a0,tag0):
 if not a0:return [],tag0
 inv=UFrac(1/a0[-1]);return pscale(a0,inv),tagscale(tag0,inv)
PARAM=[H]+NEW_SCALARS
QP=[qpoly(v0) for v0 in PARAM]
g=QP[0];gt=[pone(),pzero(),pzero()]
g,gt=normalize(g,gt)
say('new_same_Q_original_gcd_start',H=pp(H),QDegree=len(g)-1,
    parameterOrder=['H48','third_moment_norm','complete_NV_norm'],
    allPureUPolesRetained=True,statistics=STAT)
for idx in [1,2]:
 if len(g)==1:break
 h0=QP[idx];ht=[pzero(),pzero(),pzero()];ht[idx]=pone()
 h0,ht=normalize(h0,ht)
 step=0
 while h0:
  q0,r0=pdiv(g,h0)
  rt=tagsub(gt,tagpmul(ht,q0))
  r0,rt=normalize(r0,rt)
  g,gt,h0,ht=h0,ht,r0,rt
  step+=1;STAT['newQGcdEdges']+=1
  say('new_same_Q_original_gcd_edge',sourceIndex=idx,step=step,
      currentDegree=len(g)-1,nextDegree=len(h0)-1,
      allPureUPolesRetained=True,statistics=STAT)
 assert peq(g,addall([pmul(gt[j],QP[j]) for j in range(3)]))
 STAT['newQBezoutReturns']+=1
 say('new_same_Q_original_gcd_checkpoint',sourceIndex=idx,
     gcdProfile=qprofile(g),allPureUPolesRetained=True,statistics=STAT)

if len(g)!=1:
 say('new_same_Q_generic_component_retained',gcdProfile=qprofile(g),
     pureUCoverReturned=False,wholeBetaZeroExcluded=False,
     allH48FibersRetained=True,statistics=STAT)
else:
 assert g[0]==1
 multipliers=[qvalue(v0) for v0 in gt]
 assert R(1)==sumR(c0*R(p0) for c0,p0 in zip(multipliers,PARAM))
 anchor=[Htags]+NEW_TAGS
 terminal=[sumR(multipliers[j]*anchor[j][i] for j in range(3)) for i in range(7)]
 assert R(1)==sumR(v0*R(f0) for v0,f0 in zip(terminal,RAW_NUM))
 STAT['newGenericOriginalReturns']+=1
 den=ONE
 for v0 in terminal:
  gg=den.gcd(v0.d);den=exact(den,gg)*v0.d
 num=[exact(den,v0.d)*v0.n for v0 in terminal]
 assert den==sum((v0*f0 for v0,f0 in zip(num,RAW_NUM)),ZERO)
 STAT['newCoverOriginalReturns']+=1
 common=den
 for v0 in num:
  if v0:common=common.gcd(v0)
 den=exact(den,common);num=[exact(v0,common) for v0 in num]
 assert den==sum((v0*f0 for v0,f0 in zip(num,RAW_NUM)),ZERO)
 STAT['newCoverOriginalReturns']+=1
 cover=den;removed=ONE
 while int(cover.total_degree())>0:
  tick();gg=cover.gcd(PAID)
  if int(gg.total_degree())==0:break
  cover=exact(cover,gg);removed=removed*gg
 assert pure_u(cover)
 outtags=[oldpaid(R(v0,removed)) for v0 in num]
 assert R(cover)==sumR(v0*R(f0) for v0,f0 in zip(outtags,RAW_NUM))
 STAT['newCoverOriginalReturns']+=1
 say('new_same_Q_final_original_pure_u_cover',
     coverProfile=pp(cover),commonAllSeven=pp(common),
     oldPaidRemoved=pp(removed),
     originalNumeratorTags=[rp(v0) for v0 in outtags],
     allPureUCoverZeroFibersRetained=True,
     wholeBetaZeroExcluded=(int(cover.total_degree())==0),
     statistics=STAT)
 if int(cover.total_degree())==0:
  unit=[oldpaid(v0/R(cover)) for v0 in outtags]
  assert R(1)==sumR(v0*R(f0) for v0,f0 in zip(unit,RAW_NUM))
  STAT['newUnitOriginalReturns']+=1
  say('new_same_Q_entire_original_beta_zero_unit',
      originalNumeratorTags=[rp(v0) for v0 in unit],
      wholeBetaZeroExcluded=True,statistics=STAT)
 else:
  constant,factors=cover.factor();rebuilt=poly(constant);fac_rows=[]
  for fac,n0 in factors:
   fac=poly(fac);n0=int(n0);assert pure_u(fac) and n0>=1
   rebuilt=rebuilt*fac**n0;STAT['newCoverFactorProducts']+=1
   fac_rows.append({'profile':pp(fac),'multiplicity':n0,
                    'monicProfile':pp(fac/fac.coefficient(0))})
  assert rebuilt==cover;STAT['newCoverFactorProducts']+=1
  say('new_same_Q_whole_constant_field_parameters',
      coverProfile=pp(cover),factorConstant=str(constant),
      completeQQFactors=fac_rows,allMultiplicitiesRetained=True,
      allConstantFieldFibersRetained=True,
      wholeBetaZeroExcluded=False,statistics=STAT)
