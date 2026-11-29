#!/usr/bin/env python3
"""UNEXECUTED FIRST new W/b0/f0/Bv0 complete-NV monic-mu quadratic input.
The entire Bv0/J0 intersection was excluded by an original paper proof.
Use the exact (u,xi) weight chart, xi=ell/kappa-2, and the original
four same-point values (q2,E2,H,complete N4(V)). Complete N4 is rebuilt
with true dual multiplication at sigma=kappa*xi*mu/(2m); no old qLambda,
old full-four adjugate, old mean minors, old projection or old domain tail.
The new quadratics N2,QB,RH,E_sigma have full four-original tags.
N2's mu^2 head 4*m*ell*P02/Q is an old unit. Only THREE predeclared
3x3 first-adjugates (N2,QB,RH), (N2,QB,E_sigma), (N2,RH,E_sigma).
All four actual multipliers are combined before their common content
is divided, followed by complete ordinary-original denominator return.
Only already paid support is stripped; every unknown zero face stays.
No resultant, factorization, selection, retries or target after the three.
Fixed Fp1009, one first120-second/1GiB source; outer135. No execution yet.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter();DEADLINE=START+120;PRIME=1009
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
signal.setitimer(signal.ITIMER_REAL,120)
from flint import nmod_mpoly_ctx
STAT={k:0 for k in ['FpBivariateDivisionReturns','baseInverseReturns',
 'newInputIdentities','ordinaryMuPolynomialReturns','ordinaryRhoMuReturns',
 'newRawValueReturns','newFourOriginalRowReturns',
 'newRowDenominatorReturns','newAdjugateCoordinates',
 'newUncancelledFourOriginalReturns','newPrimitiveFourOriginalReturns',
 'actualOriginalDenominatorReturns','paidDenominatorProducts','paidInputRemovals']}
def tick():
 if time.perf_counter()>=DEADLINE:raise TimeoutError('absolute120')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START)
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)
ctx=nmod_mpoly_ctx.get(('u','xi'),PRIME,'lex')
upoly,xipoly=ctx.gens();ZERO=ctx.constant(0);ONE=ctx.constant(1)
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
 return {'zero':not bool(p),'degrees_u_xi':list(map(int,p.degrees())) if p else [-1,-1],
         'totalDegree':int(p.total_degree()) if p else -1,'terms':len(data),
         'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}

# A genuinely new Bv=0 subgraph. These chart identities are independent of mu.
u,xi=R(upoly),R(xipoly)
e=u-1;s=2*u-1
Bw=s-xi;Cw=u*xi-s;Nw=(2-xi)*Bw+Cw
k=2*Bw/Cw;Q=e*k;Vbar=u*k+2;delta=1-Q
ell=u*Nw/Bw;m=u-ell;M=delta*ell**2-m**2
bc=M/(4*delta);a=1-ell
V2=2*u-ell*Q;T0=V2-2*u*u
J=2*u*(1-u)+ell*Q;Ast=4*u*Q-J
Phi=T0+4*u-4+Q;P02=(2-3*u)*V2-Q*u+2*u**3
kap=ell/(xi+2);theta=u-ell*Q;cJ=2-xi
qc(ell,u*((k+2)**2-2*e*k)/(k*Vbar))
qc(Cw,2*s*e/Vbar);qc(Bw,k*Cw/2)
qc(xi,s*(k+2)/Vbar);qc(kap,u*Q*ell/Ast)
qc(m,u*xi*(u-xi)/Bw);qc(cJ,J/(u*Q))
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
 assert VP(a)==VP(b);STAT['ordinaryMuPolynomialReturns']+=1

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
 assert ER(a)==ER(b);STAT['ordinaryRhoMuReturns']+=1




mu=VP([0,1]);lam=(mu+3)/2;T=mu*kap
H0=T0-2*kap*Q
L0=P02*ell+kap*(2*(1-u)*T0-3*P02)
ss=VP((1-u)*T0/Q)-lam*(P02/Q)
tt=-(ss*H0+L0)/(bc*Phi)
V=ss+tt*bc;W1=T0/2
xx=(V*theta-m*W1)/M;yy=(VP(ell*W1)-V*u)/M
sigma=mu*(kap*xi/(2*m))
rho=ER(0,1);one=ER(1);zero=ER()
bw=ER(ell/2,m/(2*delta));cw=ER(ell/2,-m/(2*delta))
p=one+rho;q=one-rho;X=ER(xx,yy);Y=ER(xx,-yy);tE=ER(tt)
A1=ER(-2*ss);rB=X-a*p-cw*tE;rC=Y-a*q-bw*tE
rows=[[zero,zero,p,q],[zero,A1,rB,rC],
      [p,rB,zero,tE],[q,rC,tE,zero]]
def vm(v,w):
 return [v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[2]*w[2],v[3]*w[3]]
def tau(v):return a*v[0]+v[1]+bw*v[2]+cw*v[3]
def DK(v):return [tau(vm(row,v)) for row in rows]
d=DK([one,zero,one,one]);F2=tau(d);ec(F2,0)
w=lam-1-T
hB=one+ER((T+m*sigma)/ell)-rho*ER(sigma)
hC=one+ER((T+m*sigma)/ell)+rho*ER(sigma)
vv=[one,ER(w),hB,hC]
ec(tau(vv),ER(lam))
Bvalue=(VP(ell)*(3-2*lam)+2*T+2*m*sigma)/ell
vc(Bvalue,0)
AV=2*lam**2-2*lam+1
BV=4*lam**3-6*lam**2+3*lam-1
D=AV*ell-T*T
K=BV*ell**2-3*ell*T*AV+2*T**3
E2raw=bw*(hB-one)**2+cw*(hC-one)**2-ER(AV)
E3craw=bw*(hB-one)**3+cw*(hC-one)**3-ER(BV)
assert not E2raw.y and not E3craw.y
E2=E2raw.x;H=K-2*m*D*sigma
vc(E2,(M*sigma*sigma-D)/ell)
vc(H,ell*(2*m*sigma+3*T)*E2-ell**2*E3craw.x)
Cstar=Ast*m*m+J*delta*ell**2
ad=M*ell**2*Q*(3-4*lam)+M*Ast*T*T+2*M*u*Q*(3-2*lam)*ell*T+D*Cstar
q2=2*ad/ell
vc(q2/(2*u*Q*ell),4*delta*D-(M/kap)*AV-(M/u)*(2*mu+3))
dv2=vm(vv,vv)
NVraw=(2*tau(vm(d,dv2))-F2*tau(dv2)
       -4*tau(vv)*tau(vm(d,vv))+2*F2*tau(vv)**2+tau(vm(vv,DK(vv))))
assert not NVraw.y
NV=NVraw.x
Rv=(T*T+2*m*T*sigma-M*sigma*sigma)/ell**2
Gv=(-u*T-(u*u-ell**2*Q)*sigma)/ell
vc(NV,2*(-Rv*ss+w*Gv))
STAT['newRawValueReturns']+=4
original=[q2,E2,H,NV]
ONAMES=['original_q2','true_centered_E2','same_sigma_H','complete_raw_N4_V']
def combo(tag,vals=original):
 return sum((VP(a0)*VP(b0) for a0,b0 in zip(tag,vals)),VP())
def unit_tag(i):
 out=[VP() for _ in original];out[i]=VP(1);return out
def vp_profile(value):
 value=VP(value);arr=[];nt=dt=0
 for j,cf in enumerate(value.c):
  if not cf:continue
  pn,pd=qprofile(cf.n),qprofile(cf.d)
  arr.append([j,pn['sha256'],pd['sha256']]);nt+=pn['terms'];dt+=pd['terms']
 raw=json.dumps(arr,separators=(',',':')).encode()
 return {'muDegree':len(value.c)-1,'nonzeroCoefficients':len(arr),
 'numeratorTermsSum':nt,'denominatorTermsSum':dt,
 'coefficientProfileSHA256':hashlib.sha256(raw).hexdigest()}
ak=2*kap-1;Cr=u*u-ell**2*Q;Cbig=2*m*u+Cr*xi
QB=(mu*mu*ak-4*mu-5)*cJ+(2*mu+3)*(2*ell/u)
QBtag=[VP(-1/(u*Q*M)),VP(-8*m*m/M),VP(),VP()]
F3=mu**3*ak+mu*mu*(2*xi)+mu*(7*xi+9)+7*(xi+2)
F3tag=[VP(),VP(),VP(2/(ell*kap)),VP()]
RH=mu*mu*(2*(cJ-2*kap/u))+mu*(7*cJ-6*kap/u)+7*cJ
RHtag=[(F3tag[j]*cJ-mu*QBtag[j])/(xi+2) for j in range(4)]
N3=(mu*mu*ak-4*mu-5)*ss*m+kap*mu*w*Cbig
N3tag=[VP(),2*m*ss,VP(),VP(-m*ell)]
Z=2*m*ss-kap*Cbig
N2=-4*m*ell*(2*mu+3)*ss+kap*Cbig*(-u*cJ*(3*mu+5)+2*ell*(2*mu+3))
N2tag=[2*u*cJ*N3tag[j]-u*Z*QBtag[j] for j in range(4)]
Esigma=(mu*mu*(kap*kap/ell*(1+M*xi*xi/(4*m*m))-R(1)/2)-2*mu-R(5)/2)
vc(QB,combo(QBtag));vc(F3,combo(F3tag));vc(N3,combo(N3tag))
vc(RH,combo(RHtag));vc(N2,combo(N2tag));vc(Esigma,E2)
dV=4*m*ell*P02/Q
assert len(N2.c)==3 and N2.coeff(2)==dV
qV=N2/dV;qVtag=[tag/dV for tag in N2tag]
vc(qV,combo(qVtag));assert qV.coeff(2)==1
rowSpecs=[('N2',N2,N2tag),('QB',QB,QBtag),('RH',RH,RHtag),
          ('E_sigma',Esigma,unit_tag(1))]
for _,v0,tag in rowSpecs:
 assert len(v0.c)<=3;vc(v0,combo(tag));STAT['newFourOriginalRowReturns']+=1
say('new_Bvzero_f0_four_same_mu_quadratics_complete_original',
    originalNames=ONAMES,originalProfiles=[vp_profile(v) for v in original],
    rowProfiles={label:vp_profile(v) for label,v,_ in rowSpecs},
    monicMuTwo=vp_profile(qV),headOldUnit=True,
    JunitOnlyOnEntireBvZeroByPaper=True,
    noOldQlambdaOrFourColumnOrProjection=True,statistics=STAT)

# All derived chart supports are backed by the exact inverse chart above.
# cJ is a unit only on this entire Bv0 original value graph, by the paper proof.
foundations=[('u',upoly),('e',upoly-1),('s',2*upoly-1),
 ('Bw',2*upoly-1-xipoly),('Cw',upoly*xipoly-2*upoly+1),
 ('xi_plus_two',xipoly+2)]
atoms=[(label,R(v)) for label,v in foundations]+[
 ('xi',xi),('u_minus_xi',u-xi),('Nw',Nw),('cJ_Bv_only',cJ),
 ('k',k),('Vbar',Vbar),('Q',Q),('delta',delta),
 ('ell',ell),('M',M),('m',m),('k_plus_two',k+2),('Q_minus_two',Q-2),
 ('Phi',Phi),('k_plus_four',k+4),('T0',T0),('Ast',Ast),
 ('J_minus_Q',J-Q),('P02',P02)]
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
def whole_den(value):
 out=ONE
 for cf in VP(value).c:out=qlcm(out,cf.d)
 pay_den(out,paidnums);return out
def scale_to_polynomial(value,den):
 out=VP([R(qdiv(den,cf.d)*cf.n) for cf in VP(value).c])
 assert all(cf.d==ONE for cf in out.c)
 vc(out,VP(value)*R(den));return out
origDens=[whole_den(v) for v in original]
origNums=[scale_to_polynomial(v,d0) for v,d0 in zip(original,origDens)]
intRows=[];intTags=[];rowScales=[]
for label,v0,tag in rowSpecs:
 ordinary=[tag[j]/R(origDens[j]) for j in range(4)]
 scale=whole_den(v0)
 for v1 in ordinary:scale=qlcm(scale,whole_den(v1))
 pay_den(scale,paidnums)
 rp=scale_to_polynomial(v0,scale)
 rt=[scale_to_polynomial(v1,scale) for v1 in ordinary]
 vc(combo(rt,origNums),rp)
 coords=[rp.coeff(i) for i in range(3)];assert all(cf.d==ONE for cf in coords)
 intRows.append([cf.n for cf in coords]);intTags.append(rt);rowScales.append(scale)
 STAT['newRowDenominatorReturns']+=1
say('new_Bvzero_four_quadratics_old_unit_row_denominators',
    rowScales=[qprofile(p0) for p0 in rowScales],
    originalDenominators=[qprofile(p0) for p0 in origDens],
    allActualFourOriginalTagsPaid=True,statistics=STAT)
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def one_fixed_triple(label,ids):
 mat=[[intRows[j][i] for j in ids] for i in range(3)]
 cof=[((-1)**j)*det2([[mat[i][c] for c in range(3) if c!=j]
                      for i in [1,2]]) for j in range(3)]
 target=sum((mat[0][j]*cof[j] for j in range(3)),ZERO)
 for i in range(3):
  tick()
  assert sum((mat[i][j]*cof[j] for j in range(3)),ZERO)==(target if i==0 else ZERO)
  STAT['newAdjugateCoordinates']+=1
 say('new_Bvzero_fixed_three_adjugate_coordinates',
     label=label,rowIds=ids,target=qprofile(target),
     fourOriginalTerminalNotYetReturned=True,statistics=STAT)
 tag=[VP() for _ in range(4)]
 for j,rowid in enumerate(ids):
  for i in range(4):tag[i]+=intTags[rowid][i]*R(cof[j])
 vc(combo(tag,origNums),R(target))
 STAT['newUncancelledFourOriginalReturns']+=1
 common=target
 for mult in tag:
  for cf in mult.c:
   assert cf.d==ONE
   if cf.n:common=common.gcd(cf.n)
 if not common:common=ONE
 target=qdiv(target,common)
 tag=[VP([R(qdiv(cf.n,common)) for cf in v0.c]) for v0 in tag]
 vc(combo(tag,origNums),R(target))
 STAT['newPrimitiveFourOriginalReturns']+=1
 rawtag=[tag[j]*R(origDens[j]) for j in range(4)]
 vc(combo(rawtag),R(target));STAT['actualOriginalDenominatorReturns']+=1
 normalized=target;removed=ONE;hist=[]
 if normalized:
  for name,aa in paidnums:
   count=0
   while True:
    gg=normalized.gcd(aa)
    if int(gg.total_degree())==0:break
    normalized=qdiv(normalized,gg);removed*=gg;count+=1
    STAT['paidInputRemovals']+=1
   if count:hist.append({'paidSupport':name,'gcdLayers':count})
 assert normalized*removed==target;pay_den(removed,paidnums)
 say('new_Bvzero_full_NV_same_mu_four_original_scalar_complete',
     label=label,rowIds=ids,commonAllFour=qprofile(common),
     ordinaryTarget=qprofile(target),removedPaid=qprofile(removed),
     normalized=qprofile(normalized),paidLayers=hist,
     actualMultipliers=[vp_profile(v0) for v0 in rawtag],
     allFourOrdinaryOriginalsReturned=True,allActualDenominatorsReturned=True,
     unknownZeroFacesRetained=True,noProjectionOrFactorization=True,
     entireBvZeroF0GraphExcluded=bool(normalized) and int(normalized.total_degree())==0,
     statistics=STAT)
# Predeclared once; each new target contains complete NV through N2.
for label,ids in [('N2_QB_RH',[0,1,2]),('N2_QB_Esigma',[0,1,3]),
                 ('N2_RH_Esigma',[0,2,3])]:
 one_fixed_triple(label,ids)
say('new_Bvzero_full_NV_three_fixed_targets_finished',
    threeTargetsOnly=True,noOldTailReplayed=True,statistics=STAT)
