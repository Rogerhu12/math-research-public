#!/usr/bin/env python3
"""FIRST, never executed here.
R150 four-reduced/unit-four/isolated-zero/four-neighbor/unique-single-half.
Entire A_chi=1-2chi+2chi^2 closed face of the new true D-node quartic.
Fixed whole QQ field of dimension four; no selected root or embedding.
Form all three true peripheral A_i coefficients before any selection.
Only the first nonzero whole-field image in index order 0,1,2 is inverted.
If all vanish, retain the entire field.  No extra seed, gcd, factor or tail.
30 seconds / 256 MiB from first clock; external driver at most 35 seconds.
Corrected r0 from original mean L0/L2, not the superseded plus-sign text.
"""
import hashlib,json,resource,signal,time
START=time.perf_counter()
DEADLINE=START+30.0
resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
signal.setitimer(signal.ITIMER_REAL,30.0)
from flint import fmpq,fmpq_mpoly_ctx

STAT={'ordinaryDivisions':0,'traceReturns':0,'rawNodeDefinitions':0,
      'peripheralRemainderReturns':0,'fieldNormalFormReturns':0,
      'inverseCoordinates':0,'ordinaryConditionalReturns':0}
def tick():
 if time.perf_counter()>=DEADLINE:
  raise TimeoutError('fixed absolute 30-second source deadline')
def say(stage,**kw):
 kw.update(stage=stage,seconds=time.perf_counter()-START,statistics=dict(STAT))
 print(json.dumps(kw,sort_keys=True,separators=(',',':')),flush=True)

ctx=fmpq_mpoly_ctx.get(('X','Y','theta','chi'),'lex')
X,Y,theta,chi=ctx.gens()
ZERO=ctx.constant(0)
ONE=ctx.constant(1)
def Q(a,b=1):return ctx.constant(fmpq(a,b))
def rawpoly(z):return z if hasattr(z,'to_dict') else ctx.constant(z)
def profile(z):
 z=rawpoly(z)
 seq=[(list(map(int,e)),str(a)) for e,a in sorted(z.to_dict().items())]
 bs=json.dumps(seq,separators=(',',':')).encode()
 return {'degrees':list(map(int,z.degrees())) if z else [-1]*4,
         'totalDegree':int(z.total_degree()) if z else -1,
         'terms':len(seq),'bytes':len(bs),
         'sha256':hashlib.sha256(bs).hexdigest()}
def ordinary_div(a,b):
 tick()
 q,r=divmod(a,b)
 assert a==q*b+r
 STAT['ordinaryDivisions']+=1
 return q,r
def exact(a,b):
 q,r=ordinary_div(a,b)
 assert not r
 return q
def axis_coefficient(p,axis,index):
 d={}
 for ex,a in p.to_dict().items():
  ex=tuple(map(int,ex))
  if ex[axis]==index:
   ee=list(ex);ee[axis]=0;ee=tuple(ee)
   d[ee]=d.get(ee,fmpq(0))+a
 return ctx.from_dict({e:a for e,a in d.items() if a})
def pure_base(p):
 return all(not int(e[0]) and not int(e[1]) for e in p.to_dict())

# Global corrected mean/weighted-trace chart.  No A_chi relation imposed yet.
dchi=1-4*chi
Hchi=1+theta*chi*(1-chi)
eps=theta*chi
L=theta*(1-chi)
n=1+L
z=theta*dchi
k=z*(1+eps)
c=theta**2*dchi*Hchi*Q(1,8)
q=(k+n*n-1)*Q(1,4)
r2=eps
r1=(L-n*eps)*Q(1,2)
r0=(-L*L+(k+L)*eps)*Q(1,4)
assert 8*c==n*k-z
assert z*z-(n+2)*z+3*k==ZERO
assert r0==(-L*L+(4*q-n*L)*eps)*Q(1,4)
fX=X**3-n*X**2+q*X-c
fY=Y**3-n*Y**2+q*Y-c
FX=fY*0+fX

TRACE_QUOTIENTS=[]
def sig(p,axis):
 f=fX if axis==0 else fY
 quo,rem=ordinary_div(p,f)
 assert all(int(e[axis])<3 for e in rem.to_dict())
 out=axis_coefficient(rem,axis,0)
 TRACE_QUOTIENTS.append((axis,quo,rem-out))
 STAT['traceReturns']+=1
 return out

AY=4*c-2*q*Y+L*Y**2
BY=-2*q+2*(n+1)*Y-2*Y**2
CY=L-2*Y
h=AY*Q(1,2)
RY=r0+r1*Y+r2*Y**2
RX=r0+r1*X+r2*X**2
Fbar=c*Q(1,2)+r0*Q(1,4)
kernel=4*c-2*q*(X+Y)+L*(X**2+Y**2)+2*(n+1)*X*Y-2*X*Y*(X+Y)
assert kernel==(X-Y)**2*(2*X+2*Y-n-1)-2*fX-2*fY
assert r0+(-(L+k)*Q(1,4))*eps+L*L*Q(1,4)==ZERO

def Bop(x):
 return (AY*sig(x,1)+BY*sig(Y*x,1)+CY*sig(Y**2*x,1))*Q(1,2)
def P_original(x,zd):
 ax=sig(x,1)
 x2=sig(x*x,1)
 x3=sig(x*x*x,1)
 ans=(2*x3-3*ax*x2+ax**3-3*zd*(x2-ax*ax))*Q(1,8)
 STAT['rawNodeDefinitions']+=1
 return ans
def N_original(x,zd):
 ax=sig(x,1)
 ans=(2*sig(h*x*x,1)+sig(RY*x*x,1)-2*Fbar*sig(x*x,1)
      -2*ax*sig(h*x,1)-ax*sig(RY*x,1)+2*Fbar*ax*ax
      +sig(x*Bop(x),1))*Q(1,8)
 ans+=zd*(c*ax-sig(h*x,1))*Q(1,4)
 STAT['rawNodeDefinitions']+=1
 return ans

# These are the complete original P and N; ordinary f3 quotients are retained.
Praw=P_original(kernel,RX)
Nraw=N_original(kernel,RX)
QP,PP=ordinary_div(Praw,fX)
QN,NN=ordinary_div(Nraw,fX)
assert all(int(e[0])<3 and not int(e[1]) for e in PP.to_dict())
assert all(int(e[0])<3 and not int(e[1]) for e in NN.to_dict())
PD=P_original(RY,ZERO)
ND=N_original(RY,ZERO)
TN=(sig(Nraw,0)+ND)*Q(1,2)
assert pure_base(PD) and pure_base(ND) and pure_base(TN)

# Fixed true D-node quartic, with the whole leading face still literal.
Ach=1-2*chi+2*chi**2
pc=1+3*theta*chi**2*Ach
bc=-1+8*chi-10*chi**2+6*chi**3
nc=4+theta*bc
tc=64*chi+6*(3-12*chi+32*chi**2)*theta+6*chi*dchi**2*theta**2-chi*dchi**3*theta**3
assert PD==c*theta**3*pc*Q(1,32)
assert ND==c*theta**3*chi*nc*Q(1,64)
assert TN==c*theta**3*chi**2*tc*Q(1,128)
assert pc-dchi*Hchi==chi*nc
F4=exact(chi*nc**3-tc*pc**2,theta)
AD=2*ND**3-TN*PD**2
Vold=c**3*theta**10*chi**2
assert Vold*F4==Q(2**17)*AD
assert pure_base(AD)
say('complete-original-node-definitions',
    Praw=profile(Praw),Nraw=profile(Nraw),
    f3PQuotient=profile(QP),f3NQuotient=profile(QN),
    PD=profile(PD),ND=profile(ND),weightedN=profile(TN),
    trueDQuartic=profile(F4),
    correctedRzero=True,noSelectedRoot=True)

# Form ALL three fixed new peripheral coefficients before testing their images.
AR=2*NN**3-TN*PP**2
QA,AREM=ordinary_div(AR,fX)
Acoeff=[axis_coefficient(AREM,0,jj) for jj in range(3)]
assert AREM==sum((Acoeff[jj]*X**jj for jj in range(3)),ZERO)
assert all(pure_base(a) for a in Acoeff)
# Exact raw peripheral identity is the displayed difference-of-powers DAG:
# 2*Nraw^3-TN*Praw^2 =
#   AREM + fX*[QA+2*QN*(Nraw^2+Nraw*NN+NN^2)-TN*QP*(Praw+PP)].
# Its three constituent ordinary divisions above have all been multiplied back.
STAT['peripheralRemainderReturns']+=1
say('all-three-new-peripheral-coefficients',
    coefficients=[profile(a) for a in Acoeff],
    ordinaryF3Remainder=profile(QA),
    fullDifferenceOfPowersDAG=True,
    order=[0,1,2],noOtherPeripheralTarget=True)

# Whole QQ field; exact primitive equations, not a residue-point computation.
Amon=chi**2-chi+Q(1,2)
Hhead=74*chi-21
Jhead=(53-74*chi)*Q(1,1625)
Ctheta=24*(6*chi+1)
Dtheta=24*(9-4*chi)
Qtheta=Hhead*theta**2+Ctheta*theta+Dtheta
QfromF=exact(4*F4-Qtheta,Ach)
assert Jhead*Hhead==ONE-Q(5476,1625)*Amon
qtA,ctA=ordinary_div(Jhead*Ctheta,Amon)
qtB,ctB=ordinary_div(Jhead*Dtheta,Amon)
Qmon=theta**2+ctA*theta+ctB
Uhead=Q(5476,1625)*theta**2-qtA*theta-qtB
assert Qmon==Jhead*Qtheta+Uhead*Amon
assert all(not int(e[0]) and not int(e[1]) for e in Qmon.to_dict())

def nf_with_tags(p):
 assert pure_base(p)
 qt,rem=ordinary_div(p,Qmon)
 qa,rr=ordinary_div(rem,Amon)
 assert all(int(e[2])<2 and int(e[3])<2 for e in rr.to_dict())
 assert p==qt*Qmon+qa*Amon+rr
 STAT['fieldNormalFormReturns']+=1
 return rr,qt,qa
def nf(p):return nf_with_tags(p)[0]
basis=[ONE,chi,theta,chi*theta]
def coords(p):
 p=nf(p)
 out=[fmpq(0)]*4
 for ex,a in p.to_dict().items():
  ex=tuple(map(int,ex))
  assert not ex[0] and not ex[1]
  out[ex[3]+2*ex[2]]+=a
 return out
images=[nf(a) for a in Acoeff]
say('whole-four-dimensional-field',
    parameters={'chiEquation':'2*chi^2-2*chi+1',
      'thetaEquation':'(74*chi-21)*theta^2+24*(6*chi+1)*theta+24*(9-4*chi)',
      'QQDimension':4,
      'irreducibilityPaperWitness':'p=17, chi=7: 4*theta^2+12*theta+3 has nonsquare discriminant 11'},
    images=[profile(a) for a in images],
    zeroImages=[j for j,a in enumerate(images) if not a],
    noEmbeddingSelection=True,
    ordinaryQthetaFromDQuartic=True)

nonzero=[j for j,a in enumerate(images) if a]
if not nonzero:
 say('retained-entire-constant-field',
     retainedQQDimension=4,
     reason='all three predefined peripheral images are exactly zero',
     noExtraTarget=True,noRestart=True,namedClosed=False)
else:
 selected=nonzero[0]
 a=images[selected]
 columns=[coords(a*b) for b in basis]
 M=[[columns[j][i] for j in range(4)] for i in range(4)]
 aug=[list(M[i])+[fmpq(1 if i==0 else 0)] for i in range(4)]
 det=fmpq(1)
 for col in range(4):
  tick()
  piv=next((rr for rr in range(col,4) if aug[rr][col]),None)
  assert piv is not None
  if piv!=col:
   aug[piv],aug[col]=aug[col],aug[piv]
   det=-det
  pv=aug[col][col];det*=pv
  aug[col]=[v/pv for v in aug[col]]
  for rr in range(4):
   if rr==col:continue
   aa=aug[rr][col]
   if aa:aug[rr]=[aug[rr][jj]-aa*aug[col][jj] for jj in range(5)]
 sol=[aug[i][4] for i in range(4)]
 for i in range(4):
  assert sum((M[i][j]*sol[j] for j in range(4)),fmpq(0))==fmpq(1 if i==0 else 0)
  STAT['inverseCoordinates']+=1
 inv=sum((basis[i]*ctx.constant(sol[i]) for i in range(4)),ZERO)
 assert nf(inv*a)==ONE and det

 # Ordinary QQ[chi,theta] return, not just its four coordinates.
 remainder,qt,qa=nf_with_tags(inv*Acoeff[selected]-ONE)
 assert not remainder
 tagQ=-qt*Jhead
 tagA=-(qa+qt*Uhead)*Q(1,2)
 assert inv*Acoeff[selected]+tagQ*Qtheta+tagA*Ach==ONE
 STAT['ordinaryConditionalReturns']+=1

 # Replace the theta relation by the TRUE D-node A_D, with literal old units.
 tagCond=tagA-tagQ*QfromF
 pureTarget=Vold
 tagPeripheral=Vold*inv
 tagD=Q(2**19)*tagQ
 tagCondition=Vold*tagCond
 assert (tagPeripheral*Acoeff[selected]+tagD*AD+
         tagCondition*Ach)==pureTarget
 STAT['ordinaryConditionalReturns']+=1

 say('complete-ordinary-original-node-conditional-return',
     selectedIndex=selected,
     allThreeWereFormed=True,
     entireQQFieldDegree=4,
     multiplicationDeterminant=str(det),
     fieldInverse=profile(inv),
     ordinaryTarget=profile(pureTarget),
     targetLiteral='c^3*theta^10*chi^2',
     multiplierPeripheral=profile(tagPeripheral),
     multiplierTrueDNode=profile(tagD),
     multiplierClosedFace=profile(tagCondition),
     actualScalarDenominators='nonzero rational constants only',
     ordinarySourceNames=['coefficient A_'+str(selected),
                          '2*ND^3-TN*PD^2','1-2*chi+2*chi^2'],
     originalComposition='published full Ci/Hi/Ew/mean and f3 ordinary tags',
     rawRootExpandedOriginalMultipliersNotClaimed=True,
     retainedFields=[],
     wholeNamedAchiZeroFaceExcluded=True,
     noClaimWholeUniqueHalfExcluded=True)
say('completed-fixed-first-target',noGcd=True,noFactor=True,
    noSelectedEmbedding=True,noExtraTarget=True,sourceMathematicalAttempts=1)
