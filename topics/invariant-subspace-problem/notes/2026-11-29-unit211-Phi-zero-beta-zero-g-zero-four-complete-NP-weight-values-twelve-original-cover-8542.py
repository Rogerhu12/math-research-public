#!/usr/bin/env python3
"""NEW g=0 complete singleton NP, four pure-weight seeds and twelve originals.

Fixed new seed order: complete_P_even, complete_P_odd,
complete_N_even, complete_N_odd. No old six-seed target is constructed.
Each new numerator is first returned against all twelve original numerators.
Only factors supported by OLD_W*H are removed from that NEW numerator,
with a full polynomial G=Dh-H*zeta identity and its actual D_i retained.
There is one generic QQ(s)[Q] combination and one actual pure-s cover.
All final twelve multipliers are merged before taking pure-s denominators.
The new cover is factored once, and only degree/canonical-profile
nonidentity is compared with the already published two remaining factors.
A matching profile remains a candidate; no old factor coefficient is read
or regenerated, no old whole-field tail is entered, no old target is run.
ONE absolute 120 seconds / 1 GiB before flint import; outer 135.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx
STAT={'exactPolynomialProducts':0,'oldPaidDenominatorChecks':0,
 'newCoordinateReturns':0,'newSingletonTraceReturns':0,
 'newFullSingletonErrorReturns':0,'newMonicTDivisionReturns':0,
 'newTwelveSourceWeightReturns':0,'newReverseIdentityReturns':0,
 'newSeedOrdinaryReturns':0,'newSeedDenominatorProducts':0,
 'newWHFactorDivisions':0,'newWHNormalizedTwelveReturns':0,
 'baseFieldInverses':0,'QPolynomialDivisions':0,
 'newFourSeedBezoutReturns':0,'newCompletePrimaryDivisions':0,
 'newPositiveTargetReturns':0,'newOrdinaryTwelveReturns':0,
 'newFinalPureSLCMProducts':0,'newFinalCommonProducts':0,
 'newOldSupportProducts':0,'newCoverFactorProducts':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=fmpq_mpoly_ctx.get(('s','Q','zeta','t'),'lex')
sp,Qp,zp,tp=ctx.gens();ONE=ctx.constant(1);ZERO=ctx.constant(0)
def poly(v):return v if hasattr(v,'to_dict') else ctx.constant(v)
def pp(v):
 v=poly(v);dd=v.to_dict()
 return {'degrees':list(map(int,v.degrees())) if v else [-1]*4,
  'totalDegree':int(v.total_degree()) if v else -1,'terms':len(dd),
  'sha256':hashlib.sha256(str(sorted(dd.items())).encode()).hexdigest()}
def up(p):
 d=int(p.degree());data=[(i,str(p[i])) for i in range(d+1) if p[i]]
 return {'degree':d,'terms':len(data),
  'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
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
  return R(exact(self.n,g)*exact(v.n,h),exact(self.d,h)*exact(v.d,g),False)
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
def pure_s(p):return all(not any(map(int,e[1:])) for e in p.to_dict())
paid_seen=set()
def paid(v):
 v=R(v);assert weight(v.d)
 key=str(v.d)
 if key not in paid_seen:
  dd=v.d
  while int(dd.total_degree())>0:
   tick();g=dd.gcd(OLD_W)
   if int(g.total_degree())==0:break
   dd=exact(dd,g)
  assert dd and int(dd.total_degree())==0,('unpaid weight denominator',pp(dd))
  paid_seen.add(key);STAT['oldPaidDenominatorChecks']+=1
 return v
def coeff(v,axis,power):
 v=R(v);assert all(not int(e[axis]) for e in v.d.to_dict())
 out={}
 for ex,c in v.n.to_dict().items():
  if int(ex[axis])==power:
   e=list(map(int,ex));e[axis]=0;out[tuple(e)]=c
 return R(ctx.from_dict(out),v.d)
def degree(v,axis):
 v=R(v);assert all(not int(e[axis]) for e in v.d.to_dict())
 return max((int(e[axis]) for e in v.n.to_dict()),default=-1)
def ztag():return [R() for _ in range(12)]
def tagunit(i):
 out=ztag();out[i]=R(1);return out
def tscale(a,c):return [v*c for v in a]
def tadd(a,b):return [a[i]+b[i] for i in range(12)]
def ordinary(v,tag):
 assert sumR(tag[i]*RAW12[i] for i in range(12))==v
def unip(p):
 p=poly(p);assert pure_s(p)
 d=max((int(e[0]) for e in p.to_dict()),default=-1)
 a=[fmpq(0)]*(d+1)
 for e,c in p.to_dict().items():a[int(e[0])]=c
 out=fmpq_poly(a)
 assert sum((poly(out[i])*sp**i for i in range(int(out.degree())+1)),ZERO)==p
 return out
def mp_uni(p):
 return ctx.from_dict({(i,0,0,0):p[i] for i in range(int(p.degree())+1) if p[i]})

s,Q,zeta,t=R(sp),R(Qp),R(zp),R(tp)
u=s+1;delta=1-Q;L=Q-2*s*(s-1);ell=L/Q;m=u-ell
M=2*u*ell-ell*ell*Q-u*u;bc=M/(4*delta)
T0=-Q-4*s;J=Q-4*s*s;P02=2*s*L;theta=u-ell*Q
Kq=Q+2*s-2;v=2*u-3
PDelta=J*L-2*s*v*T0;Pplus=Q+2*s*s
BM=-Qp**2+(3*sp**2-4*sp+1)*Qp-4*sp*(sp-1)*(sp**2+1)
OLD_W=(sp*(sp+1)*Qp*(Qp-1)*(Qp+4*sp)*(Qp-2*sp*(sp-1))*
       BM*(Qp+2*sp-2)*(Qp+4*sp*(sp-1))*(Qp-4*sp**2)*
       (Qp+2*sp**2)*(Qp**2-2*sp**2*Qp+8*sp**2*(sp**2+sp-1)))
for value in [s,u,Q,delta,ell,m,M,bc,T0,J,P02,3-2*ell,PDelta,Pplus]:
 paid(value);paid(1/value)
assert Q*M==R(BM)
assert PDelta==Q*Q-2*s*s*Q+8*s*s*(s*s+s-1)

# Centered beta=0 chart. Every denominator has the declared old support.
h0=u-R(1)/2;c=Kq/(2*u)
lamstar=J/(4*ell*Q);klam=J/(4*u*s);lam=lamstar-klam*zeta
f=h0-c*zeta
x=h0-v*zeta+theta*t/(4*delta)
y=R(1)/2+zeta-u*t/(4*delta)
V=ell*x+m*y;Er=f-V+bc*t;A1=2*Er
T=T0*Er/P02-ell;sigma=(ell*(lam-R(3)/2)-T)/m;w=lam-1-T
W1=T0/2+2*u*f
for value in [f,x,y,V,Er,A1,T,sigma,w,W1,lam,klam]:paid(value)
assert f==u-u/(2*ell)+(2*Q*m/J)*lam
assert Er==(P02*lam+4*s*s*f+s*T0)/Q
assert x==(theta*V-m*W1)/M and y==(ell*W1-u*V)/M
assert degree(f,3)<=0 and degree(Er,3)<=0 and degree(sigma,3)<=0
STAT['newCoordinateReturns']+=5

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
  v=E(v);return E(self.a*v.a+delta*self.b*v.b,self.a*v.b+self.b*v.a)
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
bw=E(ell/2,m/(2*delta));cw=bw.conj();aw=E(1-ell)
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
def N4(vv):
 sq=vm(vv,vv);tv=tr(vv)
 return (2*tr(vm(d,sq))-F2*tr(sq)-4*tv*tr(vm(d,vv))
         +2*F2*tv*tv+tr(vm(vv,DK(vv))))
# Do not call an ordinary mean(row1). This is the true dual coefficient:
E1rho=(2*tr(vm(rows[0],rows[1]))-2*Kd[1]
       -4*d[0]*d[1]+2*F2*d[1])
EB=tr(vm(rows[2],rows[2]))-2*Kd[2]-2*vm(d,d)[2]+2*F2*d[2]
EC=tr(vm(rows[3],rows[3]))-2*Kd[3]-2*vm(d,d)[3]+2*F2*d[3]
assert not E1rho.b and EC==EB.conj()
E1,EBe,EBo=E1rho.a,EB.a,EB.b
N1rho=N4(va(rows[0],rows[1]))-N4(rows[0])-N4(rows[1])-E(4*lam*w*P02)
assert not N1rho.b;N1=N1rho.a
A2=2*lam*lam-2*lam+1;B3=4*lam**3-6*lam*lam+3*lam-1
hv=E(lam-R(1)/2,-sigma);kv=hv.conj()
E2rho=bw*(hv-1)**2+cw*(kv-1)**2-E(A2)
E3rho=bw*(hv-1)**3+cw*(kv-1)**3-E(B3)
NVrho=N4([E(1),E(w),hv,kv])
assert not E2rho.b and not E3rho.b and not NVrho.b
E2,E3,NV=E2rho.a,E3rho.a,NVrho.a
RAW=[paid(a) for a in [E2,E1,N1,E3,NV,EBe,EBo]]
LABELS=['E2','true_dual_E1','complete_N1','E3','complete_NV','EBe','EBo']
for a,cap in [(E2,2),(E3,3),(NV,3)]:
 assert degree(a,3)<=0 and degree(a,2)<=cap

# Original centered means: only necessary definitions for four NEW full NP inputs.
aE=paid(-bc*ell*Q/(2*delta));oStar=paid(ell*s*s/delta)
kO=paid(m*Pplus/(4*delta**2));paid(1/aE);paid(1/oStar);paid(1/kO)
cE=paid(-2*bc*T0/u)
A=[-(2*ell-1)*(Q-2*u*s)/2,
   ((s+3)*Q**2-4*s*u*(s-1)*Q+16*s*s*(s-1)*(s+2))/(u*Q),
   2*(u*u*(ell-1)*J+2*u*Kq*(u-s*ell)+Kq*Kq)/(u*u)]
B=[R(),4*s*(1-ell)+J/u,-2*J/u]
assert E1==aE*t*t+cE*zeta*t+sumR(A[i]*zeta**i for i in range(3))
assert EBo==(kO*t*t+(oStar+(J-4*s*m)*zeta/(2*delta))*t+
             sumR(B[i]*zeta**i for i in range(3)))
STAT['newCoordinateReturns']+=2
Hpoly=(-(3*sp+1)*Qp**3+2*sp*(3*sp**2-2*sp+1)*Qp**2
       -8*sp**2*(sp+1)*(2*sp**2-1)*Qp
       -16*sp**3*(sp-1)*(sp**2+2*sp-1))
hden=paid(2*u*ell**2*Q**2*s**2);hcoef=paid(R(Hpoly)/hden)
assert Q*(2*m*Pplus*T0+ell*Q*u*(4*s*m-J))==R(Hpoly)
rStar=paid(-kO/aE);gamma=paid(cE/aE)
ppoly=sumR(paid((B[i]+rStar*A[i])/oStar)*zeta**i for i in range(3))
dpoly=sumR(paid(A[i]/aE)*zeta**i for i in range(3))
qE=paid(E1/aE);Lcal=paid((EBo+rStar*E1)/oStar)
assert qE==t*t+gamma*zeta*t+dpoly
assert Lcal==(1-hcoef*zeta)*t+ppoly
rR=paid(2*s*v/(ell*Q));cR=paid(-2*bc*PDelta/(u*ell*Q));paid(1/cR)
Rcal=paid(-bc*s*v*t*t/delta+4*bc*(f-(h0-v*zeta))*t-4*(f-u)*Er)
assert 2*Rcal+E1-ell*EBe-m*EBo==R()
Mcal=paid((Rcal-rR*E1)/cR)
qpoly=Mcal-zeta*t
assert degree(qpoly,3)<=0 and degree(qpoly,2)<=2
e0=s*(R(1)/2-ell);e1=2*s*ell-u-c
Rcoeff=[2*e0,2*e1+4*c*e0,4*c*e1]
assert qpoly==sumR(paid((Rcoeff[i]-rR*A[i])/cR)*zeta**i for i in range(3))

# NEW complete singleton traces and their conjugates. Never mean(row1).
def P2(vv):
 sq=vm(vv,vv);tv=tr(vv)
 return tr(vm(sq,vv))-3*tv*tr(sq)+2*tv**3
B2=aw*p*p+2*p*rB+cw*E(t)**2
B3short=aw*p**3+3*p*p*rB+cw*E(t)**3
DB=(aw*E(u)+d[1])*p+E(u)*rB+cw*Y*E(t)
DB2=(aw*E(u)+d[1])*p*p+2*E(u)*p*rB+cw*Y*E(t)**2
KB=E(A1)*p*p+2*cw*E(t)*(p*Y+q*X-aw*E(Q)-E(u*t))
assert B2==tr(vm(rows[2],rows[2]))
assert B3short==tr(vm(vm(rows[2],rows[2]),rows[2]))
assert DB==tr(vm(d,rows[2]))
assert DB2==tr(vm(d,vm(rows[2],rows[2])))
assert KB==tr(vm(rows[2],DK(rows[2])))
STAT['newSingletonTraceReturns']+=5
NB=N4(rows[2]);NC=N4(rows[3]);PB=P2(rows[2]);PC=P2(rows[3])
assert NB==2*DB2-2*E(f)*B2-4*X*DB+4*E(f)*X*X+KB
assert PB==B3short-3*X*B2+2*X**3
assert NC==NB.conj() and PC==PB.conj()
STAT['newSingletonTraceReturns']+=4
alpha=lam-R(1)/2
NEWF=[
 paid(NB.a-2*lam*P02*(alpha*alpha+delta*sigma*sigma)),
 paid(NB.b+4*lam*P02*alpha*sigma),
 paid(PB.a-P02*(alpha**3+3*alpha*delta*sigma*sigma)),
 paid(PB.b+P02*(3*alpha*alpha*sigma+delta*sigma**3))]
assert E(NEWF[0],NEWF[1])==NB-E(2*lam*P02)*hv**2
assert E(NEWF[0],-NEWF[1])==NC-E(2*lam*P02)*kv**2
assert E(NEWF[2],NEWF[3])==PB-E(P02)*hv**3
assert E(NEWF[2],-NEWF[3])==PC-E(P02)*kv**3
STAT['newFullSingletonErrorReturns']+=4
for F in NEWF:
 assert weight(F.d)
 assert all(int(e[2])+int(e[3])<=3 for e in F.n.to_dict())

# Unnormalized ordinary geometric numerator, plus the four NEW raw errors.
assert hden.d==ONE
Dh=hden.n;G=Dh-Hpoly*zp;gR=R(G,Dh)
assert gR==1-hcoef*zeta
RAW12=RAW+[gR]+NEWF
RAWNUM=[a.n for a in RAW]+[G]+[a.n for a in NEWF]
RAWDEN=[a.d for a in RAW]+[Dh]+[a.d for a in NEWF]
RAWLABELS=LABELS+['geometric_G_over_Dh',
 'complete_N_even','complete_N_odd','complete_P_even','complete_P_odd']
for a,n,dn in zip(RAW12,RAWNUM,RAWDEN):
 assert a==R(n,dn);paid(R(1,dn))
Tq=tscale(tagunit(1),1/aE)
TM=tadd(tscale(tagunit(1),-(1+2*rR)/(2*cR)),
 tadd(tscale(tagunit(5),ell/(2*cR)),tscale(tagunit(6),m/(2*cR))))
ordinary(qE,Tq);ordinary(Mcal,TM)
qcf=[coeff(qpoly,2,i) for i in range(3)]
Qh=paid(qcf[2]+hcoef*qcf[1]+hcoef*hcoef*qcf[0])
Vcal=paid(hcoef*t+Qh)
Kcal=paid(hcoef*t+qcf[2]*(hcoef*zeta+1)+hcoef*qcf[1])
assert Vcal==hcoef*hcoef*Mcal+gR*Kcal
# This source does NOT construct old P_h,E_h,E2_h,aN_h,E3_h,NV_h.
HP=[hcoef**i for i in range(5)]
def geom_eta(n):
 return sumR((hcoef*zeta)**j for j in range(n))
fixed_new_order=[2,3,0,1]
SEED_NAMES=[RAWLABELS[8+i] for i in fixed_new_order]
SEED_NUM=[];SEED_D=[];SEED_A=[]
Dall=ONE
for new_index in fixed_new_order:
 tick();F=NEWF[new_index]
 aa=[coeff(F,3,i) for i in range(4)]
 for i,a0 in enumerate(aa):assert degree(a0,2)<=3-i
 quotient=paid(aa[3]*t+aa[2]-aa[3]*gamma*zeta)
 AF=paid(aa[0]-aa[2]*dpoly+aa[3]*gamma*zeta*dpoly)
 BF=paid(aa[1]-aa[2]*gamma*zeta+aa[3]*gamma**2*zeta*zeta-aa[3]*dpoly)
 assert F==quotient*qE+AF+BF*t
 assert degree(AF,3)<=0 and degree(AF,2)<=3
 assert degree(BF,3)<=0 and degree(BF,2)<=2
 STAT['newMonicTDivisionReturns']+=1
 ac=[coeff(AF,2,i) for i in range(4)]
 bcf=[coeff(BF,2,i) for i in range(3)]
 Ah=paid(sumR(ac[i]*HP[3-i] for i in range(4)))
 Bh=paid(sumR(bcf[i]*HP[2-i] for i in range(3)))
 RA=sumR(ac[i]*HP[3-i]*geom_eta(i) for i in range(4))
 RB=sumR(bcf[i]*HP[2-i]*geom_eta(i) for i in range(3))
 assert Ah==HP[3]*AF+gR*RA and Bh==HP[2]*BF+gR*RB
 RF=paid(RA-RB*Qh-HP[2]*BF*Kcal)
 TF=paid(Ah-Bh*Qh)
 tt=tadd(tscale(tagunit(8+new_index),HP[3]),
  tadd(tscale(Tq,-HP[3]*quotient),tscale(TM,-HP[4]*BF)))
 tt[7]=tt[7]+RF
 ordinary(TF,tt);STAT['newTwelveSourceWeightReturns']+=1
 eta=hcoef*zeta
 reverse=(zeta**3*TF+eta**3*quotient*qE+hcoef*eta**3*BF*Mcal+
          gR*((1+eta+eta**2)*F-zeta**3*RF))
 assert reverse==F
 STAT['newReverseIdentityReturns']+=1
 assert weight(TF.n) and weight(TF.d)
 # First produce the genuine ordinary twelve-source Di*Ni identity.
 initial_num=TF.n
 ni_tags=[paid(tt[j]*R(TF.d)/R(RAWDEN[j])) for j in range(12)]
 Di=ONE
 for a0 in ni_tags:Di=exact(Di,Di.gcd(a0.d))*a0.d
 paid(R(1,Di))
 Ai=[exact(Di,a0.d)*a0.n for a0 in ni_tags]
 assert sum((Ai[j]*RAWNUM[j] for j in range(12)),ZERO)==Di*initial_num
 STAT['newSeedOrdinaryReturns']+=1;STAT['newSeedDenominatorProducts']+=12
 # Normalize ONLY this new numerator by exact OLD_W*H support.
 # For N=B*N', B | (W*H)^k, C=(W*H)^k/B:
 # Di*(W*Dh)^k*N' = C*zeta^k*sum(Aj*rawj)
 #                +Di*W^k*N'*G*sum(Dh^(k-1-i)*(H*zeta)^i).
 WHpoly=OLD_W*Hpoly
 newnum=initial_num;removed=ONE;steps=[]
 if newnum:
  while int(newnum.total_degree())>0:
   bad=newnum.gcd(WHpoly)
   if int(bad.total_degree())==0:break
   newnum=exact(newnum,bad);removed=removed*bad
   steps.append(pp(bad));STAT['newWHFactorDivisions']+=1
 k=len(steps)
 assert removed*newnum==initial_num
 if k:
  complement=exact(WHpoly**k,removed)
  geosum=sum((Dh**(k-1-i)*(Hpoly*zp)**i for i in range(k)),ZERO)
  assert G*geosum==Dh**k-(Hpoly*zp)**k
  # Reduced rational coefficients retain Di explicitly; each denominator
  # is checked against OLD_W before the new ordinary return.
  common_scale=R(complement*zp**k,Di*(OLD_W*Dh)**k)
  ordinary_tags=[paid(common_scale*R(a0)) for a0 in Ai]
  ordinary_tags[7]=paid(ordinary_tags[7]+R(newnum*geosum,Dh**k))
  assert sumR(ordinary_tags[j]*R(RAWNUM[j]) for j in range(12))==R(newnum)
  NewD=ONE
  for a0 in ordinary_tags:NewD=exact(NewD,NewD.gcd(a0.d))*a0.d
  paid(R(1,NewD))
  NewA=[exact(NewD,a0.d)*a0.n for a0 in ordinary_tags]
  assert sum((NewA[j]*RAWNUM[j] for j in range(12)),ZERO)==NewD*newnum
 else:
  NewD,NewA=Di,Ai
 STAT['newWHNormalizedTwelveReturns']+=1
 SEED_NUM.append(newnum);SEED_D.append(NewD);SEED_A.append(NewA)
 Dall=exact(Dall,Dall.gcd(NewD))*NewD
 say('new_full_NP_geometric_pure_weight_and_twelve_ordinary_return',
  newSingletonIndex=new_index,newName=RAWLABELS[8+new_index],
  completeRawProfile=rp(F),monicTQuotient=rp(quotient),
  shortAProfile=rp(AF),shortBProfile=rp(BF),
  newReverseWeightProfile=rp(TF),allTwelveRawTagsReturned=True,
  ordinaryInitialNumerator=pp(initial_num),ordinaryInitialDi=pp(Di),
  ordinaryInitialTwelveTags=[pp(a0) for a0 in Ai],
  newWHSupportFactorSteps=steps,completeRemovedProduct=pp(removed),
  actualNewNumerator=pp(newnum),actualNewDi=pp(NewD),
  actualNormalizedTwelveTags=[pp(a0) for a0 in NewA],
  retainedDiInEveryGeometricTransport=True,
  reverseOrdinaryIdentityReturned=True,noHInverse=True,
  noOldSixSeedsConstructed=True)
assert weight(Dall);paid(R(1,Dall))
Dquot=[exact(Dall,Di) for Di in SEED_D]
say('new_full_NP_four_seed_input_ready',
 fixedNewSeedOrder=SEED_NAMES,originalTwelveOrder=RAWLABELS,
 actualFourNumeratorProfiles=[pp(a0) for a0 in SEED_NUM],
 actualFourOldPaidDi=[pp(a0) for a0 in SEED_D],
 actualOldPaidLCM=pp(Dall),allFourByTwelveOrdinaryIdentitiesReturned=True,
 unknownAllLeadingZeroFacesPreserved=True,noDInverse=True,
 noOldC126OrSixSeedOrDegree16Or55TailGenerated=True)

class RatS:
 """The generic coefficient field QQ(s), with actual reduced fractions."""
 def __init__(self,n=0,d=None,reduce=True):
  if isinstance(n,RatS):self.n=n.n;self.d=n.d;return
  n=n if isinstance(n,fmpq_poly) else fmpq_poly([n])
  d=fmpq_poly([1]) if d is None else (d if isinstance(d,fmpq_poly) else fmpq_poly([d]))
  assert d
  if not n:self.n=fmpq_poly();self.d=fmpq_poly([1]);return
  if reduce:
   g=n.gcd(d);nn,r=divmod(n,g);dd,rr=divmod(d,g)
   assert not r and not rr and nn*g==n and dd*g==d;n,d=nn,dd
  lc=d[int(d.degree())];self.n=n*(fmpq(1)/lc);self.d=d*(fmpq(1)/lc)
 def __bool__(self):return bool(self.n)
 def __neg__(self):return RatS(-self.n,self.d,False)
 def __add__(self,v):
  v=RatS(v)
  if not self:return v
  if not v:return self
  g=self.d.gcd(v.d);a,r=divmod(self.d,g);b,rr=divmod(v.d,g)
  assert not r and not rr
  return RatS(self.n*b+v.n*a,a*v.d)
 __radd__=__add__
 def __sub__(self,v):return self+-RatS(v)
 def __rsub__(self,v):return RatS(v)+-self
 def __mul__(self,v):
  v=RatS(v)
  if not self or not v:return RatS()
  g=self.n.gcd(v.d);h=v.n.gcd(self.d)
  a,r=divmod(self.n,g);b,rr=divmod(v.n,h)
  c,rrr=divmod(self.d,h);d,rrrr=divmod(v.d,g)
  assert not r and not rr and not rrr and not rrrr
  return RatS(a*b,c*d,False)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=RatS(v);assert v;STAT['baseFieldInverses']+=1
  return self*RatS(v.d,v.n,False)
 def __rtruediv__(self,v):return RatS(v)/self
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  return RatS(self.n**n,self.d**n,False)
 def __eq__(self,v):
  v=RatS(v);return self.n*v.d==v.n*self.d


def run_new_four_NP_same_Q():
 """The sole new generic QQ(s)[Q] target, with all twelve ordinary sources."""
 Base=RatS
 B0,B1=Base(),Base(1);BS=Base(fmpq_poly([0,1]))
 def btoken(a):
  a=Base(a)
  return (str(a.n),str(a.d))
 def trim(a):
  a=[Base(c) for c in a]
  while a and not a[-1]:a.pop()
  return a
 def pa(a,b):
  n=max(len(a),len(b));out=[B0]*n
  for i in range(n):out[i]=(a[i] if i<len(a) else B0)+(b[i] if i<len(b) else B0)
  return trim(out)
 def pn(a):return [-c for c in a]
 def ps(a,b):return pa(a,pn(b))
 def pc(a,c):return trim([v*Base(c) for v in a])
 def pm(a,b):
  if not a or not b:return []
  out=[B0]*(len(a)+len(b)-1)
  for i,c in enumerate(a):
   if c:
    for j,d in enumerate(b):
     if d:out[i+j]=out[i+j]+c*d
  return trim(out)
 def ppower(a,n):
  assert isinstance(n,int) and n>=0
  out=[B1]
  while n:
   if n&1:out=pm(out,a)
   n//=2
   if n:a=pm(a,a)
  return out
 def pd(a,b):
  tick();a=trim(a);b=trim(b);assert b;before=list(a)
  if len(a)<len(b):
   STAT['QPolynomialDivisions']+=1;return [],a
  out=[B0]*max(0,len(a)-len(b)+1);ilc=B1/b[-1]
  while a and len(a)>=len(b):
   shift=len(a)-len(b);c=a[-1]*ilc;out[shift]=out[shift]+c
   a=ps(a,[B0]*shift+pc(b,c))
  out=trim(out);assert pa(pm(out,b),a)==before
  STAT['QPolynomialDivisions']+=1;return out,a
 def pe(a,b):
  q,r=pd(a,b);assert not r and pm(q,b)==trim(a);return q
 def pmonic(a):
  a=trim(a);return pc(a,B1/a[-1]) if a else []
 def pgcd(a,b):
  a,b=trim(a),trim(b)
  while b:
   _,r=pd(a,b);a,b=b,r
  return pmonic(a)
 def pxgcd(a,b):
  a,b=trim(a),trim(b);oa,ob=list(a),list(b)
  s0,s1=[B1],[];t0,t1=[],[B1]
  while b:
   q,r=pd(a,b);a,b=b,r
   s0,s1=s1,ps(s0,pm(q,s1));t0,t1=t1,ps(t0,pm(q,t1))
  if not a:return [],[],[]
  c=B1/a[-1];a,s0,t0=pc(a,c),pc(s0,c),pc(t0,c)
  assert pa(pm(s0,oa),pm(t0,ob))==a
  return a,s0,t0
 def pprofile(a):
  a=trim(a);data=[(i,btoken(c)) for i,c in enumerate(a) if c]
  return {'Qdegree':len(a)-1,'Qterms':len(data),
   'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 class MP:
  """Ordinary Base[Q,zeta,t]; no formal Q-rational coefficients."""
  def __init__(self,v=0):
   if isinstance(v,MP):self.c=dict(v.c);return
   if isinstance(v,dict):
    self.c={tuple(map(int,e)):Base(c) for e,c in v.items() if Base(c)}
   else:
    c=Base(v);self.c={(0,0,0):c} if c else {}
  def __bool__(self):return bool(self.c)
  def __neg__(self):return MP({e:-c for e,c in self.c.items()})
  def __add__(self,v):
   v=MP(v);out=dict(self.c)
   for e,c in v.c.items():out[e]=out.get(e,B0)+c
   return MP(out)
  __radd__=__add__
  def __sub__(self,v):return self+-MP(v)
  def __rsub__(self,v):return MP(v)+-self
  def __mul__(self,v):
   v=MP(v);out={}
   for e,c in self.c.items():
    for f,d in v.c.items():
     ee=tuple(e[i]+f[i] for i in range(3))
     out[ee]=out.get(ee,B0)+c*d
   return MP(out)
  __rmul__=__mul__
  def __pow__(self,n):
   assert isinstance(n,int) and n>=0
   out=MP(1);a=self
   while n:
    if n&1:out=out*a
    n//=2
    if n:a=a*a
   return out
  def __eq__(self,v):
   v=MP(v);return self.c.keys()==v.c.keys() and all(c==v.c[e] for e,c in self.c.items())
 def msum(a):return sum(a,MP())
 def mprofile(a):
  a=MP(a);data=[(e,btoken(c)) for e,c in sorted(a.c.items())]
  return {'degrees':[max((e[i] for e in a.c),default=-1) for i in range(3)],
   'terms':len(data),'sha256':hashlib.sha256(str(data).encode()).hexdigest()}
 sPowers=[B1]
 def cvpoly(p):
  out={}
  for e,c in poly(p).to_dict().items():
   si,qi,zi,ti=map(int,e)
   while len(sPowers)<=si:sPowers.append(sPowers[-1]*BS)
   ee=(qi,zi,ti);out[ee]=out.get(ee,B0)+Base(c)*sPowers[si]
  return MP(out)
 def wp(p):
  assert weight(p);a=cvpoly(p);out=[]
  for (qi,zi,ti),c in a.c.items():
   assert not zi and not ti
   while len(out)<=qi:out.append(B0)
   out[qi]=out[qi]+c
  return trim(out)
 def mq(a):return MP({(i,0,0):c for i,c in enumerate(a) if c})
 Z=MP({(0,1,0):B1})
 Wq,Hq=wp(OLD_W),wp(Hpoly)

 rows=[wp(a0) for a0 in SEED_NUM]
 fpoly=[cvpoly(a0) for a0 in RAWNUM]
 di=[cvpoly(a0) for a0 in SEED_D]
 amat=[[cvpoly(a0) for a0 in row] for row in SEED_A]
 dall=cvpoly(Dall);dq=[cvpoly(a0) for a0 in Dquot]
 dh=cvpoly(Dh);wm=cvpoly(OLD_W);hm=cvpoly(Hpoly);gm=fpoly[7]
 assert dall and dh and gm and Wq and Hq and all(di)
 assert hm*Z+gm==dh
 for i in range(4):
  assert msum(amat[i][j]*fpoly[j] for j in range(12))==di[i]*mq(rows[i])
  assert dq[i]*di[i]==dall
 say('new_full_NP_same_Q_four_original_inputs',
  fixedNewSeedOrder=SEED_NAMES,actualFourQProfiles=[pprofile(a0) for a0 in rows],
  allActualLeadingZeroCoefficientsTrimmed=True,
  allFourByTwelveOrdinaryIdentitiesReturned=True,
  noQPolynomialInverse=True,noOldSixSeedOrConstantFieldTailEntered=True)
 gcdQ=[];gTags=[[] for _ in range(4)];processed=[]
 for i,row in enumerate(rows):
  tick()
  if not row:
   say('new_full_NP_same_Q_zero_seed_preserved',seedIndex=i,
    seedName=SEED_NAMES[i],entireZeroSeedPreserved=True)
   continue
  old_degree=len(gcdQ)-1
  if not gcdQ:
   inv=B1/row[-1];gcdQ=pc(row,inv);gTags[i]=[inv]
  else:
   new,a0,b0=pxgcd(gcdQ,row)
   gTags=[pm(a0,tt) for tt in gTags]
   gTags[i]=pa(gTags[i],b0);gcdQ=new
  actual=[]
  for tt,rr in zip(gTags,rows):actual=pa(actual,pm(tt,rr))
  assert actual==gcdQ
  processed.append(i);STAT['newFourSeedBezoutReturns']+=1
  say('new_full_NP_same_Q_complete_four_source_step',
   seedIndex=i,seedName=SEED_NAMES[i],previousQDegree=old_degree,
   completeNewGcd=pprofile(gcdQ),
   allFourMultiplierProfiles=[pprofile(a0) for a0 in gTags],
   allFourNewOriginalNumeratorsReturned=True)
  if len(gcdQ)==1:break
 if not gcdQ:
  say('new_full_NP_all_four_Q_polynomials_zero_retained',
   entireQFiberAndAllPureSPolesRetained=True)
  return {'status':'retained','reason':'all-four-new-Q-seeds-zero'}
 WH=pm(Wq,Hq);assert WH
 residual=list(gcdQ);removals=[]
 while len(residual)>1:
  bad=pgcd(residual,WH)
  if len(bad)<=1:break
  before=list(residual);residual=pe(residual,bad)
  assert pm(residual,bad)==before
  removals.append(pprofile(bad));STAT['newCompletePrimaryDivisions']+=1
 if len(residual)>1:
  say('new_full_NP_nonpaid_whole_Q_gcd_retained',
   completeNewGcd=pprofile(gcdQ),completeResidualQPolynomial=pprofile(residual),
   oldWOrGeometricHCompleteRemovalSteps=removals,
   allResidualQMultiplicitiesAndAllPureSPolesRetained=True,
   noAlternativeTargetOrOrderUsed=True)
  return {'status':'retained','reason':'whole-nonpaid-new-Q-gcd',
          'Qdegree':len(residual)-1}
 exponent=max(0,len(gcdQ)-1)
 power=ppower(WH,exponent);quotient=pe(power,gcdQ)
 beta=[pm(quotient,tt) for tt in gTags]
 actual=[]
 for tt,rr in zip(beta,rows):actual=pa(actual,pm(tt,rr))
 assert actual==power
 STAT['newPositiveTargetReturns']+=1
 Btags=[MP() for _ in range(12)]
 for i in range(4):
  factor=mq(beta[i])*dq[i]
  Btags=[Btags[j]+factor*amat[i][j] for j in range(12)]
 assert msum(Btags[j]*fpoly[j] for j in range(12))==dall*mq(power)
 final=[Z**exponent*a0 for a0 in Btags]
 geosum=msum(dh**(exponent-1-j)*(hm*Z)**j for j in range(exponent))
 final[7]=final[7]+dall*wm**exponent*geosum
 left=dall*wm**exponent*dh**exponent
 assert msum(final[j]*fpoly[j] for j in range(12))==left
 STAT['newOrdinaryTwelveReturns']+=1
 left_global=Dall*OLD_W**exponent*Dh**exponent
 assert cvpoly(left_global)==left
 paid(R(1,left_global))
 say('new_full_NP_positive_H_power_removed_twelve_ordinary',
  completeNewGcd=pprofile(gcdQ),fullNewGcdDividesWHExponent=exponent,
  completePrimaryRemovalSteps=removals,
  positiveOldPaidTarget=pp(left_global),
  allTwelveMergedOrdinarySourceProfiles=[mprofile(a0) for a0 in final],
  noHInverseUsedInIdentity=True,noQPolynomialInverse=True)
 # Only denominators of the fully merged twelve original multipliers.
 DEN=fmpq_poly([1])
 for a0 in final:
  for cc in a0.c.values():
   gd=DEN.gcd(cc.d);quot,rr=divmod(DEN,gd);assert not rr
   DEN=quot*cc.d
 DEN=DEN*(fmpq(1)/DEN[int(DEN.degree())])
 def clear_generic(a0):
  out={}
  for (qi,zi,ti),cc in a0.c.items():
   quot,rr=divmod(DEN,cc.d);assert not rr and quot*cc.d==DEN
   nn=quot*cc.n
   for si in range(int(nn.degree())+1):
    if nn[si]:out[(si,qi,zi,ti)]=out.get((si,qi,zi,ti),fmpq(0))+nn[si]
  return ctx.from_dict(out)
 omegas=[clear_generic(a0) for a0 in final]
 before_left=mp_uni(DEN)*left_global
 assert sum((omegas[j]*RAWNUM[j] for j in range(12)),ZERO)==before_left
 STAT['newOrdinaryTwelveReturns']+=1;STAT['newFinalPureSLCMProducts']+=12
 common=before_left
 for a0 in omegas:common=common.gcd(a0)
 newleft=exact(before_left,common);omegas=[exact(a0,common) for a0 in omegas]
 assert sum((omegas[j]*RAWNUM[j] for j in range(12)),ZERO)==newleft
 STAT['newOrdinaryTwelveReturns']+=1;STAT['newFinalCommonProducts']+=13
 cover=newleft;removed=ONE
 while int(cover.total_degree())>0:
  fac=cover.gcd(OLD_W)
  if int(fac.total_degree())==0:break
  cover=exact(cover,fac);removed=removed*fac
  STAT['newOldSupportProducts']+=1
 assert pure_s(cover) and cover
 cs=unip(cover);lc=cs[int(cs.degree())]
 cs=cs*(fmpq(1)/lc);cover=mp_uni(cs);removed=removed*lc
 assert newleft==cover*removed
 paid(R(1,removed))
 say('new_full_NP_generic_final_twelve_original_pure_s_cover',
  fixedNewSeedOrder=SEED_NAMES,processedNewSeedIndices=processed,
  actualFinalPureSDenominatorLCM=up(DEN),
  commonAcrossTargetAndAllTwelve=pp(common),ordinaryPositiveTarget=pp(newleft),
  finalTwelveOrdinaryMultipliers=[pp(a0) for a0 in omegas],
  removedOnlyOldPaidSupport=pp(removed),actualNewPureSCover=up(cs),
  allUnpaidPureSZeroFibersRetained=True,
  noHOrQHeadDiscarded=True,noDInverse=True)
 return {'status':'cover','cover':cs,'profile':up(cs)}

generic=run_new_four_NP_same_Q()
if generic['status']!='cover':
 say('new_full_NP_geometric_head_outcome',newGenericResult=generic,
  entireGeometricHeadWithCompleteNPExcluded=False,
  retained=['all-old-degree16-and55-fibers-with-the-new-conditions'],
  oldI7GeometricHeadExcluded=False,wholeBetaZeroExcluded=False,
  noOldTargetReplayed=True)
 raise SystemExit(0)
Cs=generic['cover'];assert Cs
if int(Cs.degree())==0:
 say('new_full_NP_geometric_head_outcome',actualNewPureSCover=up(Cs),
  entireGeometricHeadWithCompleteNPExcluded=True,retained=[],
  constantNewCover=True,oldI7GeometricHeadExcluded=False,
  wholeBetaZeroExcluded=False,noDInverse=True,noOldTargetReplayed=True)
 raise SystemExit(0)
facconst,factor_list=Cs.factor()
factors=sorted([(p0,int(e)) for p0,e in factor_list],
 key=lambda pe0:(int(pe0[0].degree()),
                 tuple(str(pe0[0][i]) for i in range(int(pe0[0].degree())+1))))
product=fmpq_poly([facconst])
for phi,mult in factors:
 product*=phi**mult;STAT['newCoverFactorProducts']+=1
assert product==Cs
STAT['newCoverFactorProducts']+=1
say('new_full_NP_pure_s_cover_complete_QQ_factor_return',
 actualNewPureSCover=up(Cs),factorConstant=str(facconst),
 completeNewFactors=[{'profile':up(phi),'multiplicity':mult} for phi,mult in factors],
 allOriginalMultiplicitiesRetained=True,noCoefficientPayloadFetched=True)
# Prior published support only. No old polynomial, gcd, factorization,
# matrix or field-tail is regenerated here.
# up() is exactly the prior ascending (index,str(fmpq)) protocol.
# Degree16 has an explicitly published monic profile.
# Degree55 uses the same fmpq_poly.factor() QQ primitive-factor protocol,
# from a monic QQ polynomial, on pinned python-flint 0.9.0.
OLD16_MONIC='8f6df86b9136cf741493887f94f585d07ebadd36143106c28d50b9861b7eb7e6'
OLD55_FACTOR='f636a1d77f7d12acca7ea96125f0f14f78a20a36239740869d5a0c0ef70badc0'
comparisons=[];retained=[]
for index,(phi,mult) in enumerate(factors):
 tick();degree_phi=int(phi.degree())
 if degree_phi not in (16,55):
  comparisons.append({'newIndex':index,'degree':degree_phi,
   'reason':'different-from-both-old-irreducible-degrees','canShareOldFactor':False})
  continue
 if degree_phi==16:
  normalized=phi*(fmpq(1)/phi[degree_phi])
  profile=up(normalized);old_sha=OLD16_MONIC
  protocol='monic-QQ-polynomial-ascending-index-str-fmpq'
 else:
  profile=up(phi);old_sha=OLD55_FACTOR
  protocol='same-flint0.9.0-primitive-QQ-factor-ascending-index-str-fmpq'
 candidate=profile['sha256']==old_sha
 item={'newIndex':index,'degree':degree_phi,'newMultiplicity':mult,
       'newNormalizedProfile':profile,'oldProfileSHA256':old_sha,
       'protocol':protocol,'canShareOldFactor':candidate,
       'reason':'matching-profile-retained-not-asserted-equal' if candidate
                else 'different-canonical-hash-proves-different-factor'}
 comparisons.append(item)
 if candidate:retained.append(item)
say('new_full_NP_geometric_head_outcome',actualNewPureSCover=up(Cs),
 comparisonWithAlreadyPublishedOldDegrees16And55=comparisons,
 retained=retained,entireGeometricHeadWithCompleteNPExcluded=not retained,
 matchingHashesNeverUsedToAssertPolynomialEquality=True,
 unequalCanonicalHashesOnlyUsedContrapositively=True,
 oldSupportCoefficientPayloadFetched=False,
 oldSixSeedTargetOrDegree16Or55TailEntered=False,
 oldI7GeometricHeadExcluded=False,wholeBetaZeroExcluded=False,
 noDInverse=True,noOldTargetReplayed=True)
