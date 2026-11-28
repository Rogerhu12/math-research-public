#!/usr/bin/env python3
"""NEW W/b0 v(J-Q)>0 (u residue 1/2), all complete residue fields.
p=1009 is fixed before every original construction. The accompanying
paper proves mu/f/sigma and all Gram coordinates integral; it does not
invert J-Q, lambda, D or a new mu head. New fixed 2+6 mu Sylvester has
all eight adjugate coordinates returned. Every full irreducible L
factor is kept unless an already proved valuation unit vanishes.
For each entire K_phi: actual same-mu gcd; a genuine rho^2=delta
algebra for raw Gram; true E1 monic f2 and full E2 monic sigma2;
twelve complete original conditions, only target 1.
All final multipliers return in the ordinary K_phi[mu,f,sigma] ring.
No old Q=2 or k=-2 input, no old projection/factor/gate is executed.
120 seconds /1GiB, zero source dependencies, no coefficient payload.
"""
import hashlib,itertools,json,resource,signal,time
from flint import nmod_poly
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
STAT={'baseInverseReturns':0,'FpPolynomialDivisionReturns':0,
      'FpBezoutReturns':0,'projectionCoordinates':0,'BareissDivisionReturns':0,
      'factorProductReturns':0,'fieldInverseReturns':0,
      'muDivisionReturns':0,'muBezoutReturns':0,
      'rawDefinitionReturns':0,'monicOriginalReturns':0,
      'quotientDivisionReturns':0,'originalColumnReturns':0,
      'GaussianVectorReturns':0,'finalOriginalReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
def inv0(a):
 a=int(a)%PRIME;assert a
 z=pow(a,PRIME-2,PRIME);assert a*z%PRIME==1
 STAT['baseInverseReturns']+=1;return z
def tr0(a):
 a=[int(x)%PRIME for x in a]
 while a and not a[-1]:a.pop()
 return a
def add0(a,b):
 z=[0]*max(len(a),len(b))
 for i,x in enumerate(a):z[i]=(z[i]+x)%PRIME
 for i,x in enumerate(b):z[i]=(z[i]+x)%PRIME
 return tr0(z)
def sc0(a,b):return tr0([int(b)*x for x in a])
def sub0(a,b):return add0(a,sc0(b,-1))
def mul0(a,b):
 if not a or not b:return []
 tick();z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]=(z[i+j]+x*y)%PRIME
 return tr0(z)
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
 z=[1]
 while n:
  if n&1:z=mul0(z,a)
  n//=2
  if n:a=mul0(a,a)
 return z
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

L=UPoly([0,1]);rr=L-1
qco=[2*L**2-9*L+5,4*rr**2,-rr*(2*L**2-2*L+1)]
kco=[UPoly(14),UPoly(9),UPoly(),rr]
dco=[UPoly(10),UPoly(8),2-L]
def conv(a,b):
 z=[UPoly() for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return z
k2=conv(kco,kco);d3=conv(dco,conv(dco,dco))
rco=[L*(3*L-1)*k2[i]-rr*(2*L-1)*d3[i] for i in range(7)]
rows=[]
for co,shifts in [(qco,range(6)),(rco,range(2))]:
 for j in shifts:rows.append([UPoly()]*j+co+[UPoly()]*(8-j-len(co)))
assert len(rows)==8 and all(len(r)==8 for r in rows)
def exdiv(a,b):
 q,r=div0(a.c,b.c);assert not r and UPoly(q)*b==a
 STAT['BareissDivisionReturns']+=1;return UPoly(q)
def det(C):
 n=len(C)
 if not n:return UPoly(1)
 A=[r[:] for r in C];den=UPoly(1);sg=1
 for j in range(n-1):
  pivot=next((i for i in range(j,n) if A[i][j]),None)
  if pivot is None:return UPoly()
  if pivot!=j:A[pivot],A[j]=A[j],A[pivot];sg=-sg
  pv=A[j][j]
  for i in range(j+1,n):
   for k in range(j+1,n):
    num=pv*A[i][k]-A[i][j]*A[j][k]
    A[i][k]=exdiv(num,den)
   A[i][j]=UPoly()
  den=pv
 return sg*A[-1][-1]
projection=det(rows)
adj=[((-1)**i)*det([[rows[r][c] for c in range(1,8)]
                    for r in range(8) if r!=i]) for i in range(8)]
for j in range(8):
 assert sum((adj[i]*rows[i][j] for i in range(8)),UPoly())==(projection if j==0 else UPoly())
 STAT['projectionCoordinates']+=1
assert len(projection.c)-1<=28
say('new_JminusQ_positive_fixed_eight_original_mu_projection',
    prime=PRIME,fixedCapacity=[2,6],projection=up(projection),
    allEightCoordinatesReturned=True,allMuHeadsRetained=True,
    degreeBound=28,statistics=STAT)
if not projection:
 say('new_JminusQ_projection_zero_entire_chart_retained',
     noFiniteWeightClaim=True,statistics=STAT)
 raise SystemExit(0)
if len(projection.c)==1:
 assert projection.c[0]*inv0(projection.c[0])%PRIME==1
 say('new_JminusQ_original_q2_R6_unit_projection',
     entireNamedResidueChartExcluded=True,
     fullMomentOriginIsPaperIdentity=True,statistics=STAT)
 raise SystemExit(0)
unit,nf=nmod_poly(projection.c,PRIME).factor()
factors=[];back=UPoly(int(unit))
for phi,exponent in nf:
 pc=[int(phi[i]) for i in range(int(phi.degree())+1)]
 exponent=int(exponent);back*=UPoly(pc)**exponent
 factors.append((pc,exponent))
assert back==projection;STAT['factorProductReturns']+=1
factors.sort(key=lambda x:(len(x[0]),tuple(x[0])))
say('new_JminusQ_complete_Fp_weight_factorization',
    factors=[{'factor':up(c),'multiplicity':e} for c,e in factors],
    allFactorProductReturned=True,
    purpose='All residue embeddings, not QQ factors or scheme length',
    statistics=STAT)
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
  if len(self.c)==1:z=K(inv0(self.c[0]))
  else:
   gg,s,_=xg0(self.c,self.mod);assert len(gg)==1
   z=K(sc0(s,inv0(gg[0])))
  assert self*z==1;STAT['fieldInverseReturns']+=1;return z
 def __truediv__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return NotImplemented
  return self*K(v).inv()
 def __rtruediv__(self,v):return K(v)*self.inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=K(1);a=self
  while n:
   if n&1:z=z*a
   n//=2
   if n:a=a*a
  return z
 def __eq__(self,v):
  if not isinstance(v,(K,int,list,tuple)):return False
  return self.c==K(v).c
 def coeff(self,j):return self.c[j] if j<len(self.c) else 0
def trim(a):
 a=[K(x) for x in a]
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 z=[K() for _ in range(max(len(a),len(b)))]
 for i,x in enumerate(a):z[i]+=x
 for i,x in enumerate(b):z[i]+=x
 return trim(z)
def ps(a,c):return trim([x*c for x in a])
def pn(a,b):return pa(a,ps(b,-1))
def pm(a,b):
 if not a or not b:return []
 z=[K() for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return trim(z)
def pd(a,b):
 a=trim(a);b=trim(b);assert b;orig=a[:]
 out=[K() for _ in range(max(0,len(a)-len(b)+1))]
 iv=b[-1].inv()
 while a and len(a)>=len(b):
  j=len(a)-len(b);c=a[-1]*iv;out[j]+=c
  a=pn(a,[K()]*j+ps(b,c))
 out=trim(out);assert pa(pm(out,b),a)==orig
 STAT['muDivisionReturns']+=1;return out,a
def px(a,b):
 aa,bb=trim(a),trim(b);r0,r1=aa[:],bb[:]
 s0,s1=[K(1)],[];t0,t1=[],[K(1)]
 while r1:
  q,r=pd(r0,r1);r0,r1=r1,r
  s0,s1=s1,pn(s0,pm(q,s1));t0,t1=t1,pn(t0,pm(q,t1))
  assert pa(pm(s0,aa),pm(t0,bb))==r0
  STAT['muBezoutReturns']+=1
 assert r0
 iv=r0[-1].inv();g,s,t=ps(r0,iv),ps(s0,iv),ps(t0,iv)
 assert pa(pm(s,aa),pm(t,bb))==g
 STAT['muBezoutReturns']+=1;return g,s,t
def kp(a):
 data=[K(x).c for x in trim(a)]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'muDegree':len(data)-1,'LFieldDegree':len(K.mod)-1,
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
class P:
 # Ordinary K[mu,f,sigma]; only the constant field L relation is reduced.
 def __init__(self,v=0):
  if isinstance(v,P):self.c=v.c.copy();return
  if isinstance(v,dict):
   self.c={tuple(map(int,k)):K(c) for k,c in v.items() if K(c)}
  else:
   z=K(v);self.c={} if not z else {(0,0,0):z}
  assert all(len(k)==3 and min(k)>=0 for k in self.c)
 def __bool__(self):return bool(self.c)
 def __neg__(self):return P({k:-c for k,c in self.c.items()})
 def __add__(self,v):
  v=P(v);z=self.c.copy()
  for k,c in v.c.items():z[k]=z.get(k,K())+c
  return P(z)
 __radd__=__add__
 def __sub__(self,v):return self+-P(v)
 def __rsub__(self,v):return P(v)+-self
 def __mul__(self,v):
  v=P(v);tick();z={}
  for a,c in self.c.items():
   for b,d in v.c.items():
    k=tuple(a[i]+b[i] for i in range(3));z[k]=z.get(k,K())+c*d
  return P(z)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=P(v);assert len(v.c)==1 and (0,0,0) in v.c
  return self*v.c[(0,0,0)].inv()
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=P(1);a=self
  while n:
   if n&1:z=z*a
   n//=2
   if n:a=a*a
  return z
 def __eq__(self,v):return self.c==P(v).c
 def coeff(self,i,j=0,k=0):return self.c.get((i,j,k),K())
 def deg(self,axis):return max((x[axis] for x in self.c),default=-1)
def embed(a):return P({(i,0,0):K(c) for i,c in enumerate(a) if K(c)})
def pp(v):
 v=P(v);data=[[list(k),c.c] for k,c in sorted(v.c.items())]
 raw=json.dumps(data,separators=(',',':')).encode()
 return {'muDegree':v.deg(0),'fDegree':v.deg(1),'sigmaDegree':v.deg(2),
         'terms':len(data),'LFieldDegree':len(K.mod)-1,'bytes':len(raw),
         'sha256':hashlib.sha256(raw).hexdigest()}
def check(a,b):
 assert P(a)==P(b);STAT['rawDefinitionReturns']+=1

class Rho:
 # Exactly P[rho]/(rho^2-delta); no rho-root selection or norm inverse.
 delta=None
 def __init__(self,a=0,b=0):
  if isinstance(a,Rho):self.a=P(a.a);self.b=P(a.b)
  else:self.a=P(a);self.b=P(b)
 def __neg__(self):return Rho(-self.a,-self.b)
 def __add__(self,v):
  v=Rho(v);return Rho(self.a+v.a,self.b+v.b)
 __radd__=__add__
 def __sub__(self,v):return self+-Rho(v)
 def __rsub__(self,v):return Rho(v)+-self
 def __mul__(self,v):
  v=Rho(v);return Rho(self.a*v.a+self.b*v.b*self.delta,
                      self.a*v.b+self.b*v.a)
 __rmul__=__mul__
 def __truediv__(self,v):
  v=Rho(v);assert not v.b
  assert len(v.a.c)==1 and (0,0,0) in v.a.c
  iv=v.a.c[(0,0,0)].inv();return Rho(self.a*iv,self.b*iv)
 def __pow__(self,n):
  assert isinstance(n,int) and n>=0
  z=Rho(1);a=self
  while n:
   if n&1:z=z*a
   n//=2
   if n:a=a*a
  return z
 def __eq__(self,v):
  v=Rho(v);return self.a==v.a and self.b==v.b
 def conjugate(self):return Rho(self.a,-self.b)
def rqcheck(a,b):
 assert Rho(a)==Rho(b);STAT['rawDefinitionReturns']+=1
def real(a):
 a=Rho(a);assert not a.b;return a.a
closed=[];retained=[];paid=[]
for fi,(phi,exponent) in enumerate(factors):
 tick();K.mod=sc0(phi,inv0(phi[-1]));du=len(K.mod)-1
 ell=K([0,1]);rr=ell-1
 supports=[('ell_integral_unit',ell),('one_over_k_integral_unit',rr),
           ('delta_integral_unit',2*ell-1),
           ('M_integral_unit',3*ell-1),
           ('Vbar_integral_unit',4*ell-3)]
 absent=[name for name,z in supports if not z]
 if absent:
  paid.append(fi)
  say('new_JminusQ_whole_residue_field_absent_by_old_units',
      factor=fi,profile=up(phi),projectionMultiplicity=exponent,
      supports=absent,allEmbeddingsCovered=True)
  continue
 for _,z in supports:assert z*z.inv()==1
 qa=[K(c.c) for c in qco];ra=[K(c.c) for c in rco]
 assert qa[1]
 g,gq,gr=px(qa,ra);assert len(g)<=3 and g[-1]==1
 say('new_JminusQ_whole_residue_field_same_mu_Bezout',
     factor=fi,LFieldDegree=du,projectionMultiplicity=exponent,
     actualQDegree=len(trim(qa))-1,actualR6Degree=len(trim(ra))-1,
     muGcd=kp(g),qMultiplier=kp(gq),rMultiplier=kp(gr),
     noSelectedMuRoot=True,statistics=STAT)
 um=P({(1,0,0):1});ff=P({(0,1,0):1});ss=P({(0,0,1):1})
 u=K(1)/2;Qw=-K(1)/(2*rr);delta=(2*ell-1)/(2*rr)
 m=u-ell;M=(2*ell-1)*(3*ell-1)/(4*rr);bc=(3*ell-1)/8
 aw=1-ell;J=Qw;Ast=Qw;kap=ell/2
 lamP=(um+3)/2;TP=kap*um;wP=lamP-1-TP
 A2P=(um**2+4*um+5)/2
 B3P=(um**3+6*um**2+12*um+7)/2
 DP=ell*A2P-TP*TP;KP=ell*ell*B3P-3*ell*A2P*TP+2*TP**3
 Cst=Qw*(m*m+delta*ell*ell)
 q2=2*Cst*A2P+2*M*ell*Qw*(3-4*lamP)-8*u*Qw*delta*ell*TP*TP
 R6=M*KP*KP-4*m*m*DP**3
 qscale=Qw*(2*ell-1)/(4*rr)
 rscale=ell**3*(2*ell-1)/(64*rr)
 check(q2,qscale*embed(qa));check(R6,rscale*embed(ra))
 for z in [u,Qw,delta,ell,m,M,bc,Ast,qscale,rscale]:
  assert z*z.inv()==1
 Rho.delta=delta;rho=Rho(0,1)
 p=1+rho;q=1-rho
 b=(Rho(ell)+m*rho/delta)/2
 c=(Rho(ell)-m*rho/delta)/2
 rqcheck(rho*rho,delta);rqcheck(b*c,bc)
 rqcheck(b*p+c*q,u);rqcheck(b+c,ell)
 mu=Rho(um);f=Rho(ff);sig=Rho(ss)
 lam=Rho(lamP);Tm=Rho(TP);w=Rho(wP);D=Rho(DP);Kv=Rho(KP)
 T0=delta;Phi=K(-1);P02=delta
 G=lam*P02-(1-u)*T0;Pf=K()
 Pc=Qw*P02*(ell+Tm)-G*T0
 tt=-(Pf*f+Pc)/(bc*Qw*Phi)
 V=(J*f+bc*Qw*tt-G)/Qw;W1=2*u*f+T0/2
 # Explicit inverses b^-1=c/bc and rho^-1=rho/delta only.
 X=(W1-q*V)*c*rho/(2*bc*delta)
 Y=(p*V-W1)*b*rho/(2*bc*delta)
 A1=2*f-2*V+2*bc*tt
 rs=X-aw*p-c*tt;sc=Y-aw*q-b*tt
 rqcheck(b*(p-q)*X,W1-q*V)
 rqcheck(c*(p-q)*Y,p*V-W1)
 assert real(tt).deg(1)<=0
 rqcheck(V-f,real(V-f))
 assert real(V-f).deg(1)<=0
 rawrows=[[Rho(),Rho(),p,q],[Rho(),A1,rs,sc],
          [p,rs,Rho(),tt],[q,sc,tt,Rho()]]
 one=[Rho(1),Rho(),Rho(1),Rho(1)]
 def va(x,y):return [x[i]+y[i] for i in range(4)]
 def vs(c0,v):return [c0*x for x in v]
 def vm(x,y):return [x[0]*y[0],x[0]*y[1]+x[1]*y[0],
                     x[2]*y[2],x[3]*y[3]]
 def trc(x):return aw*x[0]+x[1]+b*x[2]+c*x[3]
 def DK(v):return [trc(vm(row,v)) for row in rawrows]
 dv=DK(one);F2=trc(dv);Kd=DK(dv)
 def N4(v):
  vv=vm(v,v);tv=trc(v)
  return (2*trc(vm(dv,vv))-F2*trc(vv)-4*tv*trc(vm(dv,v))
          +2*F2*tv*tv+trc(vm(v,DK(v))))
 def P2(v):
  z=va(v,vs(-trc(v),one));return trc(vm(vm(z,z),z))
 def mean(j):
  sq=2*trc(vm(rawrows[0],rawrows[1])) if j==1 else trc(vm(rawrows[j],rawrows[j]))
  return sq-2*Kd[j]-2*vm(dv,dv)[j]+2*F2*dv[j]
 rqcheck(F2,2*f);rqcheck(mean(0),0)
 rqcheck(P2(rawrows[0]),P02);rqcheck(N4(rawrows[0]),2*lam*P02)
 v0=va(rawrows[0],vs(-u,one));v1=va(rawrows[1],vs(-trc(rawrows[1]),one))
 rqcheck(3*trc(vm(vm(v0,v0),v1)),3*w*P02)
 hv=1+(Tm-m*sig)/ell+rho*sig
 kv=1+(Tm-m*sig)/ell-rho*sig
 vphys=[Rho(1),w,hv,kv]
 E2=real(b*(hv-1)**2+c*(kv-1)**2-Rho(A2P))
 E3=real(b*(hv-1)**3+c*(kv-1)**3-Rho(B3P))
 rqcheck(trc(vphys),lam)
 check(ell*E2,M*ss*ss-DP)
 HH=KP+2*m*DP*ss
 check(HH,ell*(3*TP-2*m*ss)*E2-ell*ell*E3)
 rtE2=M*(KP-2*m*DP*ss)*ell*(3*TP-2*m*ss)+4*m*m*DP*DP*ell
 rtE3=-M*(KP-2*m*DP*ss)*ell*ell
 check(R6,rtE2*E2+rtE3*E3)
 E1=real(mean(1));EB=mean(2);EC=mean(3)
 rqcheck(EC,EB.conjugate())
 head=4*(2*ell-1)/(3*ell-1)
 assert E1.deg(1)==2 and E1.deg(2)<=0
 assert E1.coeff(0,2,0)==head
 assert all(not(ex[1]==2 and (ex[0] or ex[2])) for ex in E1.c)
 N1=real(N4(va(rawrows[0],rawrows[1]))-N4(rawrows[0])-N4(rawrows[1])-4*lam*w*P02)
 NB=N4(rawrows[2])-2*lam*P02*hv*hv
 NC=N4(rawrows[3])-2*lam*P02*kv*kv
 PB=P2(rawrows[2])-P02*hv**3
 PC=P2(rawrows[3])-P02*kv**3
 NV=real(N4(vphys))
 rqcheck(NC,NB.conjugate());rqcheck(PC,PB.conjugate())
 originals=[q2,E2,E3,E1,EB.a,EB.b,N1,NB.a,NB.b,PB.a,PB.b,NV]
 labels=['original_q2','complete_centered_E2','complete_centered_E3',
         'true_dual_E1','complete_EB_even','complete_EB_odd',
         'complete_N1','complete_NB_even','complete_NB_odd',
         'complete_PB_even','complete_PB_odd','complete_NV']
 gg=embed(g);bq=embed(gq);br=embed(gr)
 tg=[P() for _ in originals]
 tg[0]=bq/qscale;tg[1]=(br/rscale)*rtE2;tg[2]=(br/rscale)*rtE3
 assert gg==sum((tg[i]*originals[i] for i in range(12)),P())
 STAT['monicOriginalReturns']+=1
 if len(g)==1:
  assert gg==1
  STAT['finalOriginalReturns']+=1;closed.append(fi)
  say('new_JminusQ_entire_residue_field_original_moment_unit',
      factor=fi,LFieldDegree=du,projectionMultiplicity=exponent,
      finalTwelveOriginalMultipliers=[pp(z) for z in tg],
      completeOrdinaryKMuFSigmaReturn=True,statistics=STAT)
  continue
 dm=len(g)-1
 qf=E1/head;qs=ss*ss-DP/M
 tf=[P() for _ in originals];ts=[P() for _ in originals]
 tf[3]=P(head.inv());ts[1]=P(ell/M)
 assert qf==sum((tf[i]*originals[i] for i in range(12)),P())
 assert qs==sum((ts[i]*originals[i] for i in range(12)),P())
 assert qf.coeff(0,2,0)==1 and qs.coeff(0,0,2)==1
 STAT['monicOriginalReturns']+=2
 def reduce(v):
  original=P(v);r=P(v);af=P();asig=P();ag=P()
  while True:
   ks=[ex for ex in r.c if ex[1]>=2]
   if not ks:break
   i,j,k=max(ks);z=P({(i,j-2,k):r.c[(i,j,k)]})
   r-=z*qf;af+=z
  while True:
   ks=[ex for ex in r.c if ex[2]>=2]
   if not ks:break
   i,j,k=max(ks);z=P({(i,j,k-2):r.c[(i,j,k)]})
   r-=z*qs;asig+=z
  while True:
   ks=[ex for ex in r.c if ex[0]>=dm]
   if not ks:break
   i,j,k=max(ks);z=P({(i-dm,j,k):r.c[(i,j,k)]})
   r-=z*gg;ag+=z
  assert original==r+af*qf+asig*qs+ag*gg
  assert all(i<dm and j<2 and k<2 for i,j,k in r.c)
  STAT['quotientDivisionReturns']+=1;return r,af,asig,ag
 positions=[(mi,ff,ss) for ff in range(2) for ss in range(2) for mi in range(dm)]
 basis=[P({ex:ell**ui}) for ex in positions for ui in range(du)]
 NN=4*dm*du;assert len(basis)==NN and NN<=224
 def flat(v):
  v=P(v);assert all(ex in positions for ex in v.c)
  return [v.c.get(ex,K()).coeff(ui) for ex in positions for ui in range(du)]

 columns=[];coltags=[];piv={};sol=None
 target=[1]+[0]*(NN-1)
 def target_solution():
  vv=target[:];out={}
  for pivot in sorted(piv):
   pv,pr=piv[pivot];c0=vv[pivot]
   if not c0:continue
   vv=[(x-c0*y)%PRIME for x,y in zip(vv,pv)]
   for j,z in pr.items():
    out[j]=(out.get(j,0)+c0*z)%PRIME
    if not out[j]:del out[j]
  return None if any(vv) else out
 for oi,F in enumerate(originals):
  for mon in basis:
   rem,af,asig,ag=reduce(mon*F)
   tags=[-af*tf[i]-asig*ts[i]-ag*tg[i] for i in range(12)]
   tags[oi]+=mon
   assert rem==sum((tags[i]*originals[i] for i in range(12)),P())
   col=flat(rem);ci=len(columns)
   columns.append(col);coltags.append(tags);STAT['originalColumnReturns']+=1
   v=col[:];rep={ci:1}
   for pivot in sorted(piv):
    pv,pr=piv[pivot];c0=v[pivot]
    if not c0:continue
    v=[(x-c0*y)%PRIME for x,y in zip(v,pv)]
    for j,z in pr.items():
     rep[j]=(rep.get(j,0)-c0*z)%PRIME
     if not rep[j]:del rep[j]
   nz=next((i for i,x in enumerate(v) if x),None)
   if nz is not None:
    iv=inv0(v[nz]);v=[x*iv%PRIME for x in v];rep={j:x*iv%PRIME for j,x in rep.items()}
    assert [sum(c0*columns[j][r] for j,c0 in rep.items())%PRIME for r in range(NN)]==v
    STAT['GaussianVectorReturns']+=1;piv[nz]=(v,rep)
    sol=target_solution()
   if sol is not None:break
  if sol is not None:break
 say('new_JminusQ_complete_same_point_finite_original_model',
     factor=fi,LFieldDegree=du,projectionMultiplicity=exponent,
     muDegree=dm,dimension=NN,constructedOriginalColumns=len(columns),
     maximumOriginalColumns=12*NN,rank=len(piv),
     stoppedOnlyAfterActualUnitTarget=(sol is not None),
     monicF=pp(qf),monicSigma=pp(qs),muGcd=kp(g),
     allRawLabels=labels,allRawProfiles=[pp(z) for z in originals],
     retainsAllMuFAndSigmaMultiplicities=True,
     noJminusQOrDOrLambdaOrNewHeadInverse=True,
     entireRhoQuadraticAlgebraAndBothSingletonLabels=True,statistics=STAT)
 if sol is not None:
  assert [sum(c0*columns[j][r] for j,c0 in sol.items())%PRIME for r in range(NN)]==target
  Omega=[P() for _ in originals]
  for j,z in sol.items():
   for i in range(12):Omega[i]+=z*coltags[j][i]
  assert sum((Omega[i]*originals[i] for i in range(12)),P())==1
  STAT['finalOriginalReturns']+=1;closed.append(fi)
  say('new_JminusQ_whole_residue_field_twelve_original_unit',
      factor=fi,LFieldDegree=du,projectionMultiplicity=exponent,
      dimension=NN,rank=len(piv),target='1',
      originalMultipliers=[pp(z) for z in Omega],
      fullUnquotientedKMuFSigmaPolynomialReturned=True,
      allResidueEmbeddingsCovered=True,statistics=STAT)
 else:
  assert len(columns)==12*NN
  retained.append(fi)
  say('new_JminusQ_whole_residue_field_retained',
      factor=fi,LFieldDegree=du,projectionMultiplicity=exponent,
      dimension=NN,rank=len(piv),muGcd=kp(g),
      allOriginalColumnsVisited=True,allUnreturnedFibersKept=True,
      noPositiveTargetOrQQLift=True,statistics=STAT)
say('new_JminusQ_positive_original_input_complete',
    factorCount=len(factors),paidAbsentFields=paid,closedFields=closed,
    retainedFields=retained,
    excludesEntireNamedResidueChart=(len(paid)+len(closed)==len(factors) and not retained),
    purpose='Original 1009 valuation boundary, not QQ generic emptiness or scheme length',
    noOldGateReplayed=True,statistics=STAT)
