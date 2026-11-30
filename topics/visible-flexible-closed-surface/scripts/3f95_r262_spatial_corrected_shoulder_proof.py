"""All-angle, all-phase metric and normal tube for the 18-step R394 shoulder position."""
import hashlib, importlib.util
from fractions import Fraction as Q
from pathlib import Path
import json,sys
import numpy as np
from mpmath import iv
from mpmath.libmp import to_rational
iv.dps=42

def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
 def __init__(self,a,b=None):
  if b is None:
   if isinstance(a,I):self.l,self.h=a.l,a.h;return
   if isinstance(a,Q):
    f=float(a);r=Q.from_float(f)
    self.l=f if r<=a else dn(f);self.h=f if r>=a else up(f);return
  self.l=a;self.h=a if b is None else b
 def __add__(self,v):
  z=I(v);return I(dn(self.l+z.l),up(self.h+z.h))
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,v):return self+(-I(v))
 def __rsub__(self,v):return I(v)+(-self)
 def __mul__(self,v):
  z=I(v);a=self.l*z.l;b=self.h*z.l;c=self.l*z.h;d=self.h*z.h
  return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
 __rmul__=__mul__
 def __truediv__(self,v):
  z=I(v)
  if np.any(z.l<=0) and np.any(z.h>=0):raise ValueError('denom')
  return self*I(dn(1./z.h),up(1./z.l))
 def absup(self):return np.maximum(-self.l,self.h)
 def sq(self):
  return I(dn(np.maximum(0.,np.maximum(self.l,-self.h))**2),up(self.absup()**2))
 def half(self):return self*.5

def rat(a):return iv.mpf(a.numerator)/a.denominator if isinstance(a,Q) else iv.mpf(a)
def ivbox(x):
 q1=Q(*to_rational(x._mpi_[0]));q2=Q(*to_rational(x._mpi_[1]));return I(I(q1).l,I(q2).h)
def angles(a,b):
 pi=iv.pi;l=rat(a)*pi;h=rat(b)*pi
 return iv.mpf([l.a,h.b])
def tensor(v):return I(np.array([x.l for x in v]),np.array([x.h for x in v]))
def column(v,ix):return I(v.l[ix,None],v.h[ix,None])
def row(v,ix):return I(v.l[None,ix],v.h[None,ix])

def interval_pos_pow(q,n):
 base=I(np.maximum(q.l,0.),np.maximum(q.h,0.));val=I(1)
 for i in range(n):val=val*base
 return val

def meridian(s):
 s=min(s,1-s);e=Q(1,50);v=s/e
 return (e*v**4*(Q(5,2)-3*v+v*v) if v<1 else s-e/2)/(1-e)
def smoothq(v):return 0 if v<=0 else 1 if v>=1 else v**3*(10-15*v+6*v*v)
def src_ranges(ns,na,nm):
 ir=[Q(j,ns) for j in range(ns+1)]
 a0=[rat(meridian(s))*iv.pi for s in ir]
 sn=[ivbox(iv.sin(v)) for v in a0];cs=[ivbox(iv.cos(v)) for v in a0]
 sin=[];cos=[];k=[]
 for j in range(ns):
  ss=I(min(sn[j].l,sn[j+1].l),max(sn[j].h,sn[j+1].h));sin.append(ss)
  xx=I(min(cs[j].l,cs[j+1].l),max(cs[j].h,cs[j+1].h))
  cos.append(xx if j<ns//2 else -xx)
  k0,k1=[smoothq(min(x,1-x)*50) for x in ir[j:j+2]];k.append(ivbox(iv.pi/rat(Q(49,50))*iv.mpf([rat(min(k0,k1)).a,rat(max(k0,k1)).b])))
 # r=integral from .5 to s; integrate in a much finer mesh for tightness.
 nint=64*ns;f=[ivbox(iv.sin(rat(meridian(Q(j,nint)))*iv.pi)) for j in range(nint//2+1)]
 circ=[I(0) for j in range(nint//2+1)]
 for j in range(nint//2-1,-1,-1):circ[j]=circ[j+1]+I(f[j].l,f[j+1].h)*Q(1,nint)
 rnode=[-circ[j*64] if j<=ns//2 else circ[(ns-j)*64] for j in range(ns+1)]
 rr=[I(rnode[j].l,rnode[j+1].h) for j in range(ns)]
 def raw_mom(j):return Q(15,8)*(Q(1,2*j+1)-Q(2,2*j+3)+Q(1,2*j+5))
 import math
 e=Q(1,40);term=lambda j:(-1)**j*e**(2*j)*raw_mom(j)/math.factorial(2*j)
 z=sum(term(j) for j in range(9));km=iv.mpf([rat(z+term(9)).a,rat(z).b])
 a,b,c=map(rat,[Q(49,200),Q(161,200),Q(259,200)])
 rate=(iv.cos(a)-iv.cos(b))/iv.cos(c);pp=1/(km*(iv.sin(b)-iv.sin(a))-rate*(1-km*iv.sin(c)));mm=pp*rate
 def envelope(v,at):
  z=(v-at)/rat(e)
  if z.b<=-1:return iv.mpf(0),iv.mpf(0)
  if z.a>=1:return iv.mpf(1),v-at
  # Endpoint calls are narrow exact multiples of pi; none crosses a breakpoint.
  assert z.a>=-1 and z.b<=1
  return (rat(Q(1,2))+rat(Q(15,16))*(z-2*z**3/3+z**5/5),rat(e)*(z/2+rat(Q(15,16))*(z*z/2-z**4/6+z**6/30)+rat(Q(5,32))))
 def speed(v,at):
  z=(v-at)/rat(e)
  if z.b<=-1 or z.a>=1:return iv.mpf(0)
  return rat(Q(15,16))/rat(e)*(1-z*z)**2
 def p_s(v):
  z=[envelope(v,x) for x in (a,b,c)]
  return [pp*(z[0][k]-z[1][k])-mm*z[2][k] for k in range(2)]
 half=p_s(iv.pi/2)[1]; ppbox=[];ssbox=[];angs=[]
 dPbox=[]
 for j in range(na):
  sector=j//(na//4);u0=Q(j,na//4)-sector;u1=u0+Q(4,na)
  if sector%2:u0,u1=1-u1,1-u0
  l,h=rat(u0)*iv.pi/2,rat(u1)*iv.pi/2
  # Pulse transitions are separated. Check all exact joins inside the box.
  pv=[ivbox(p_s(l)[0]),ivbox(p_s(h)[0])]
  for x,leftval,rightval in ((a,I(0),ivbox(pp)),(b,ivbox(pp),I(0)),(c,I(0),ivbox(-mm))):
   for join,val in ((x-rat(e),leftval),(x+rat(e),rightval)):
    if join.b>=l.a and join.a<=h.b:pv.append(val)
  px=I(min(v.l for v in pv),max(v.h for v in pv));ppbox.append(-px if sector<2 else px)
  ds=[ivbox(pp*(speed(x,a)-speed(x,b))-mm*speed(x,c)) for x in [l,h]]
  for cc,wt in ((a,pp),(b,-pp),(c,-mm)):
   if cc.b>=l.a and cc.a<=h.b:ds.append(ivbox(wt*rat(Q(15,16))/rat(e)))
   if (cc-rat(e)).b>=l.a and (cc-rat(e)).a<=h.b or (cc+rat(e)).b>=l.a and (cc+rat(e)).a<=h.b:ds.append(I(0))
  dpv=I(min(x.l for x in ds),max(x.h for x in ds))
  dPbox.append(-dpv if sector in (0,3) else dpv)
  f0=p_s((l+h)/2)[1];rad=ivbox(abs(h-l)/2*max(pp.b,mm.b));sv=ivbox(-f0 if sector in (0,3) else f0-2*half)
  ssbox.append(sv+I(-rad.h,rad.h));angs.append(angles(Q(2*j,na),Q(2*(j+1),na)))
 trig=[tensor([ivbox((iv.cos if n<=nm else iv.sin)((n if n<=nm else n-nm)*v)) for v in angs]) for n in range(2*nm+1)]
 dt=[tensor([ivbox((-n*iv.sin(n*v)) if n<=nm else ((n-nm)*iv.cos((n-nm)*v))) for v in angs]) for n in range(2*nm+1)]
 # z on the upper cap grows monotonically up to its middle.
 cvals=[ivbox(iv.cos(rat(meridian(Q(j,nint)))*iv.pi)) for j in range(nint//2+1)]
 zint=[I(Q(3,10))]
 for j in range(nint//2):zint.append(zint[-1]+I(cvals[j+1].l,cvals[j].h)*Q(1,nint))
 zn=[zint[min(j,ns-j)*64] for j in range(ns+1)]
 zz=tensor([I(min(v.l,u.l),max(v.h,u.h)) for v,u in zip(zn,zn[1:])])
 # kappa' uses the derivative of S5 on the two short end intervals.
 kp=[]
 for low,high in zip(ir,ir[1:]):
  u,v=min(low,1-low)*50,min(high,1-high)*50
  l,h=sorted([u,v]);l=min(l,1);h=min(h,1)
  dg=lambda x:30*x*x*(1-x)**2
  vv=[dg(l),dg(h)]+([dg(Q(1,2))] if l<Q(1,2)<h else [])
  kv=ivbox(iv.pi/rat(Q(49,50))*50*iv.mpf([rat(min(vv)).a,rat(max(vv)).b]))
  kp.append(kv if high<=Q(1,2) else -kv)
 return ir,tensor(rr),tensor(sin),tensor(cos),tensor(k),tensor(ppbox),tensor(ssbox),tensor(dPbox),zz,tensor(kp),trig,dt


def spatial_frame_checks(root):
    path=Path(root)/'3f95_r262_spatial_pulse_descent.py'
    if hashlib.sha256(path.read_bytes()).hexdigest()!='2f0700c583c4a062d66838e2c91a66ba666bedb21b3674519b057418827c8d47':raise ValueError('R394 source input')
    diameter=Path(root)/'3f95_short_capsule_diameter.py'
    if hashlib.sha256(diameter.read_bytes()).hexdigest()!='e1499a78c894b31f977c0c77981f95a051d928e019c313611c20d903aa7d8232':raise ValueError('initial diameter input')
    spec=importlib.util.spec_from_file_location('initial_capsule_diameter',diameter)
    dm=importlib.util.module_from_spec(spec);spec.loader.exec_module(dm)
    table=dm.proof(2048)
    assert table[0]['L']=='1' and Q(table[0]['D_squared_upper'])<Q('2.7180887')**2
    entry=importlib.util.spec_from_file_location('r394_pulse',path)
    P=importlib.util.module_from_spec(entry);entry.loader.exec_module(P)
    M=P.M
    a=Q(1,2**19);dt=[2**j*a+5**j*a*a/(2*(1-Q(3,2)**4*a/3)) for j in range(5)]
    one=[Q(1)]*3;unit=M.constant(1)
    sq=M.difference_of_product(one,dt[1:4],one,dt[1:4]);inv=M.power_one(sq,-Q(1,2));K=M.power_one(sq,Q(1,2))
    dN=M.difference_of_product(one,dt[1:4],unit,inv)
    dB=M.difference_of_product(one,dt[:3],one,dN)
    det=M.difference_of_product(unit,M.difference_of_product(one,dt[:3],one,dt[1:4]),one,dt[2:5])
    h=M.product(det,M.add(unit,M.power_one(sq,-Q(3,2))))
    in0=P.model(P.pulse());J=in0['J'];b=in0['w'];z=in0['z'];xi=in0['c'];D=Q(3,20);uu=Q(44,7)
    # K^2=cos(lambda)^2+lambda_theta^2. Divide |K^2-1| by K+1>1.
    kap=5*a*a;kb=1+kap;fmin=1-b*kb;u_def=2*uu*kap
    # Bound the centered primitive of P and that of P - xi Q.
    S=P.pulse()['Bsup'];axis=Q(159,250)
    mm=D*xi+(z+b*J)*h[1]+b*(kap+(1+kap)*h[0]**2)
    A0=u_def/fmin+kb*(z+b*J)*h[0]/fmin
    # F-F_plan <= b*kap. Consequently Kbar/F-1/F_plan =
    # (Kbar-1)/(F*F_plan); this also controls the reciprocal case.
    W=u_def/fmin+kb*(z+b*J)*h[0]/fmin+(1+J)*h[0]
    W+=D*((S+axis)*kap/fmin**2+kb*xi*uu/fmin)
    vnat=dN[0]+J+(1+J)*(dB[0]+h[0])
    tau=M.product(h,M.add(unit,K));Jjet=[uu*tau[0],tau[0],tau[1]]
    dv=M.add(dB,M.product(h,M.add(one,dt[:3])))
    un=M.add(dN,M.product(Jjet,M.add(unit,dv)))
    pulse=P.pulse();d1=(1+D*pulse['m'])*dt[0]+D*xi
    d2=D*pulse['slope']*dt[0]+(1+D*pulse['m'])*dt[1]+D*xi*(5+dt[1])
    ph1=d1+b*un[1]+z*dv[1];ph2=d2+b*un[2]+z*dv[2]
    es=un[0]+dv[0];es1=un[1]+dv[1];es2=Q(355,113)/Q(49,50)*es
    # The exact reference E residual uses k in [1-J,1+J] by triangle inequality.
    # All sampled tensors in the interpreter independently verify m/den <=2.
    assert mm<Q('.00066') and b*kap<Q('1e-10') and W<Q('.00004')
    assert A0<Q('.00032') and J<Q('.000084')
    assert vnat/(1-J)<Q('.00017') and 2*dt[0]/(1-J)<Q('.000004')
    # m T is closer to its planar counterpart than the homogeneous product bound ph1.
    eu0=mm+(1+b+D*pulse['m']+mm)*dt[0]
    assert eu0<Q('.00006') and es<Q('.000138') and es1<Q('.001') and es2<Q('.0005') and ph2<Q('.002')
    assert 1-D*pulse['m']>Q('.652') and 1+D*pulse['m']<Q('1.348')
    assert (in0['D']-Q('2.93'))/2<Q('.000070720')
    # Literal supplied controls give a uniform position bound, hence an O(3)-quotient witness.
    extent=sum(abs(Q.from_float(x)) for x in COEFFICIENTS[0].flat)
    assert extent<Q('.011041') and in0['quotient']-extent>Q('.0064')
    # At terminal native theta_*=pi/2, I=J=h=0 and the true pulse primitive is zero.
    # The original interior meridian arc attains r'/F_alpha>1.052 (R394 bound()).
    P.bound(in0,Q(1),True)
    wlow=(D*axis*(1-kap)*Q('1.052')-A0)/(1+J)
    delta=1-1/(1+J)**2
    target=Q('.10533')
    assert wlow*wlow*(1+target+delta)>(target+delta)**2
    # The true two sleeves use R394 curvature and share the planar-spine projection.
    ns=2*(Q('1.67')*Q('.000138')+Q('.00006')+Q('.000138')*Q('.00006'))/(Q('.33')-Q('.0004'))
    assert ns<Q('.0018')
    dx=Q('.000071');rad=Q('.273');rp=Q('.652');Rp=Q('1.348');bu=Q('.319')
    assert Q('.311')-ns*(bu+Q('.3'))-dx-Rp*dx/(rp-bu-dx)>rad
    gap=rp-bu-dx-rad;assert rp*(ns+(dx+rad*ns)/gap)**2/gap < 2
    return {k:float(v) for k,v in dict(natural_theta=ph1,natural_tt=ph2,natural_s_theta=es1,natural_ss=es2,radius_min=1-D*pulse['m'],radius_max=1+D*pulse['m'],m=mm,w=W,ref_cross=A0,natural_radial_error=vnat,angular_error=dt[0],uniform_J=J,hprime=h[1]).items()}

def gram_cover(c,ns,na,nt,ij,goal):
 
 assert ns%2==0 and na%4==0 and c.shape[0]==2 and c.shape[1]==9
 nm=(c.shape[2]-1)//2
 nodes,r,sinp,cosp,k,P,S,dP,Z,kp,tr,dt=src_ranges(ns,na,nm)
 if ij is None:
  ii,jj=np.indices((ns,na));ii,jj=ii.ravel(),jj.ravel()
 else:ii,jj=ij
 take=lambda x,ix:I(x.l[ix],x.h[ix])
 outer=lambda x,y:take(x,ii)*take(y,jj)
 blob=[[],[]]
 for i in range(2):
  out=[I(0),I(0),I(0)]
  for j,center in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   half=min(.17,center,1-center)
   y=tensor([I(I(a).l,I(b).h) for a,b in zip(nodes,nodes[1:])]);u=(y-center)/half;v=I(1)-u.sq()
   B=interval_pos_pow(v,4);Bs=(I(-8)/half)*u*interval_pos_pow(v,3)
   f=I(0);d=I(0)
   for x,a,b in zip(c[i,j],tr,dt):
    f=f+x*a;d=d+x*b
   for h,(rad,an) in enumerate([(B,f),(Bs,f),(B,d)]):out[h]=out[h]+outer(rad,an)
  blob[i]=out
 R=take(r,ii);F=1-R;rs=take(sinp,ii);zs=take(cosp,ii);k=take(k,ii)
 P=take(P,jj);S=take(S,jj);peak=0;allmax=np.zeros(len(ii))
 # Conservative uniform spatial frame errors; source of each constant is
 # explained and independently checked in the signed-input geometry module.
 J=I(Q(84,10**6)).h;klo=(1-I(J));khi=(1+I(J));k2=I(klo.l,khi.h).sq()
 al=I(-0.00032,.00032);merr=I(-.00066,.00066);Fe=F+I(-1e-10,1e-10)
 W0=I(-.00004,.00004)
 for j in range(nt):
  t=I(I(Q(j,nt)).l,I(Q(j+1,nt)).h)
  b,bs,ba=(t*v for v in blob[0]);ph,phs,pha=(t*v for v in blob[1])
  w=(I(-Q(3,20))*t*rs*(S+Q(159,250))/F)+W0
  m=(F+Q(3,20)*t*P)+merr;den=m+Fe*pha
  if np.min(den.l)<=.28:raise ValueError('nonpositive chart')
  g=(zs*b-Fe*pha)/den;A=1+g;B=ba/den
  assert np.max((m/den).h)<2 and np.max((A.sq()+B.sq()).h)<1.44
  W=w-Fe*phs-al
  f=bs+W*B;e0=k*b;h=W*A
  E=(2*e0+e0.sq()+f.sq()+h.sq()-(k2-1))/k2
  Fm=(f*B+h*A)/I(klo.l,khi.h)
  G=2*g+g.sq()+B.sq()
  extraV=I(Q(17,100000));extraU=I(Q(4,10**6))
  if max((1+e0).absup().max(),f.absup().max(),h.absup().max())>1.1:raise ValueError('uniform tangent transfer')
  ve=extraV+extraU*float(W.absup().max());vu=extraU;vnorm=I(Q(2));unorm=I(Q(6,5))
  de=(2*vnorm*ve+ve.sq()).h;dg=(2*unorm*vu+vu.sq()).h;df=(vnorm*vu+unorm*ve+vu*ve).h
  ee=E+I(-de,de);ff=Fm+I(-df,df);gg=G+I(-dg,dg)
  ss=(ee-gg).sq()+4*ff.sq()
  # sqrt is correctly rounded by IEEE-754 on the supported host.
  v=up(up((ee+gg).absup()+up(np.sqrt(ss.h)))*.5);allmax=np.maximum(allmax,v);peak=max(peak,float(v.max()))
 bad=(allmax>=goal);print('WHOLE',ns,na,nt,len(ii),int(bad.sum()),peak,'passed',allmax[~bad].max(initial=0),flush=True);return (ii[bad],jj[bad]),allmax[~bad].max(initial=0)

def geometry_cover(c,ns,na,nt,ij,goal):
 
 assert ns%2==0 and na%4==0 and c.shape[0]==2 and c.shape[1]==9
 nm=(c.shape[2]-1)//2
 nodes,r,sinp,cosp,k,P,S,dP,Z,kp,tr,dt=src_ranges(ns,na,nm)
 if ij is None:
  ii,jj=np.indices((ns,na));ii,jj=ii.ravel(),jj.ravel()
 else:ii,jj=ij
 take=lambda x,ix:I(x.l[ix],x.h[ix])
 outer=lambda x,y:take(x,ii)*take(y,jj)
 blob=[[],[]]
 for i in range(2):
  out=[I(0) for _ in range(6)]
  for j,center in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   half=min(.17,center,1-center)
   y=tensor([I(I(a).l,I(b).h) for a,b in zip(nodes,nodes[1:])]);u=(y-center)/half;v=I(1)-u.sq()
   B=interval_pos_pow(v,4);Bs=(I(-8)/half)*u*interval_pos_pow(v,3)
   Bss=(-8*interval_pos_pow(v,3)+48*u.sq()*interval_pos_pow(v,2))/(I(half).sq())
   f=I(0);d=I(0);dd=I(0)
   for l,(x,a,b) in enumerate(zip(c[i,j],tr,dt)):
    mode=l if l<=nm else l-nm
    f=f+x*a;d=d+x*b;dd=dd-(I(x)*(mode*mode))*a
   for h,(rad,an) in enumerate([(B,f),(Bs,f),(B,d),(Bss,f),(Bs,d),(B,dd)]):out[h]=out[h]+outer(rad,an)
  blob[i]=out
 R=take(r,ii);F=1-R;rs=take(sinp,ii);zs=take(cosp,ii);k=take(k,ii)
 P=take(P,jj);dP=take(dP,jj);Z=take(Z,ii);kp=take(kp,ii);peak=0;allmax=np.zeros(len(ii));support=2.;ratio=0.
 I0=lambda o:I(0,o)
 sqrth=lambda v:I(dn(np.sqrt(np.maximum(v.l,0.))),up(np.sqrt(v.h)))
 norm=lambda *vec:sqrth(sum((v.sq() for v in vec),I(0)))
 BUD=I(Q(1000,273));RAD=I(Q(273,1000));rp=I(Q(652,1000));Rp=I(Q(1348,1000))
 dx=I(Q(71,10**6));ev=I(Q(138,10**6));eu=I(Q(60,10**6));eaa=I(Q(2,1000));esa=I(Q(1,1000));ess=I(Q(5,10000))
 for j in range(nt):
  t=I(I(Q(j,nt)).l,I(Q(j+1,nt)).h)
  b,bs,ba,bss,bsa,baa=(t*v for v in blob[0]);m=F+Q(3,20)*t*P;ma=Q(3,20)*t*dP
  v0=1+k*b;ut=m+zs*b
  if np.min(v0.l)<=0 or np.min(ut.l)<=0:raise ValueError('nonpositive natural factors')
  ne=-bs/v0;na0=-ba/ut;div=norm(I(1),ne,na0);ne=ne/div;nn=I(1)/div;na0=na0/div
  cn=v0*ut;vn=norm(v0,bs);un=norm(ut,ba)
  dc=un*ev+vn*eu+eu*ev
  en=2*dc/(cn-dc);en=I(0,en.h)
  vv=v0.sq()+bs.sq();uu=ut.sq()+ba.sq();vu=bs*ba
  ey=2*vn*ev+ev.sq();gy=2*un*eu+eu.sq();fy=vn*eu+un*ev+ev*eu
  raw=[(kp*b+2*k*bs,bss-k*v0,I(0),ess),
       (k*ba,bsa,-rs*v0+zs*bs,esa),
       (ut*rs,baa-ut*zs,ma+2*zs*ba,eaa)]
  II=[]
  for aa,bb,cc,err in raw:
   pad=err+en*norm(aa,bb,cc)
   II.append(aa*ne+bb*nn+cc*na0+I(-pad.h,pad.h))
  es=vv+I(-ey.h,ey.h);gs=uu+I(-gy.h,gy.h);fs=vu+I(-fy.h,fy.h)
  bad=np.zeros(len(ii),bool)
  for sign in [-1,1]:
   x=BUD*es+sign*II[0];y=BUD*gs+sign*II[2];z=BUD*fs+sign*II[1];sd=x*y-z.sq()
   bad|=(x.l<=0)|(y.l<=0)|(sd.l<=0)
  # Curved spine C(theta) has true radius-of-curvature in [rp,Rp].
  # Correct normal projection foot under a Cartesian tangential perturbation.
  dh0=I(0,R.absup())+I(0,b.absup())+dx
  foot0=dx/(rp-dh0)
  supp=(R*rs+Z*zs)*ne+(-R*zs+Z*rs+b)*nn
  val=supp-dx-en*(norm(R,Z)+I(0,b.absup()))-Rp*foot0
  D=dh0+RAD;gap=rp-D
  if np.min(gap.l)<=0:raise ValueError('planar projection radius')
  nt0=I(0,na0.absup())+en
  tang=nt0+(dx+RAD*nt0)/gap
  scale=rp*tang.sq()/gap
  bad|=(val.l<=RAD.h)|(scale.h>=2)
  support=min(support,float(np.min(val.l)));ratio=max(ratio,float(np.max(scale.h)))
  allmax=np.maximum(allmax,bad)
 bad=(allmax>0)
 print('GEOMETRY',ns,na,nt,len(ii),int(bad.sum()),'support',support,'offset derivative deficit',ratio,flush=True)
 return (ii[bad],jj[bad]),0.

COEFFICIENTS=np.array([[[0.00007654314873907123,0.000015615684213365427,0.00002681122461624999,-0.000012371822892352513,-0.0001174363080978055,0.00006785812311801681,0.0001471803546851149,0.00006623493266999869,0.00009116251198138995,0.000047585208764468724,0.00007476100469299919,0.00007374162562759025,0.00010431012487233245],[0.00031466414709570897,0.00023083207251938821,0.000018260252229358545,0.000015211121403808782,-0.00009526387057942268,0.00016537003252453187,0.0001692345966726438,0.0001308321358723916,0.00008478294356229232,-0.00005025507607001125,0.0000037475658287653083,0.00021421487347806457,0.00016921302649441152],[0.00023497412233126533,0.00007552023784812647,0.00004593202372771237,0.00002300018567461705,0.00010512479102449302,0.00009098490923387559,-0.000028670620311653217,0.00006334812426458067,0.00005658656173091489,-0.0001667048519959279,0.0001171645146752502,0.00027998828495623667,0.00006250000000000001],[0.00021758876089813785,0.00012567892799295266,0.00002448439286296878,0.00006382232064357885,0.00006539604882435497,0.00003300037877618231,0.0002747117303289168,0.000024266952784193327,-0.00009795811484928755,-0.00039062500000000013,-0.000030447433456601878,0.00015080327503614016,0.000005006856854525829],[-0.00019305922830124605,0.00008237617126913617,0.00007063639975727305,0.0000758448349198886,0.00004018535428063682,0.00005681038068637978,0.0000434938700609619,-0.000007141622346879909,0.0000075274245183124174,-0.00037790184449978254,0.000050987402469350265,0.00024570002726368806,-0.00009695392802663121],[-0.00027342873362278723,0.00005876762728029884,0.000060306050084324656,-0.00000838806329910335,-0.00002267609391402109,0.000004187081533230311,0.000050505669055654105,0.00006240850330893594,0.000036622949545330334,-0.00012343795916438505,0.0000032137991774419745,0.00014977296425809595,-0.000010260828992565769],[-0.0001116895287096752,0.000036121050932507955,0.00012744749529893253,0.000017963150434893753,0.000022077648143513044,0.00003531469663603621,0.00002214401189401455,-0.00009232036419544447,-0.0000642230729465067,0.00039062500000000013,-0.000011375791178336632,0.000032066906165132156,0.0001293329868145827],[0.00007804259407928579,-0.000171875,-0.000015295962057290754,0.00018909899599808252,0.00006300463186079111,0.000020980294137968782,0.0001396258878374232,-0.00013202981983864037,-0.00006399820090692309,0.00039062500000000013,-0.00005461751179747332,-0.000005058796658078886,-0.000015625],[0.0000656877182049643,-0.0000743533871211967,0.0001448822729005844,0.000027114634497238785,-0.00011636802829042904,0.000007966617519746839,0.0001771838313484279,0.00005511597795646535,0.00004943644867656909,0.00010555175201527299,0.00004659300049632125,0.000060901488210054786,0.0000268861806079706]],[[-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375,-0.00034375],[-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998,-0.00018749999999999998],[-0.00017902453978840282,0.00009251736514715502,-0.00015586446112400275,0.00034375,-0.000007665852630624018,0.00003125,-0.00026878866505295954,0.000005161934928426818,-0.0001875,0.00024264190405879583,-0.0001096399859526241,0.00020855845008225862,-0.00003125],[0.00002957684276767726,-0.00005296540781821012,0.00007821073334270633,0.0007812500000000003,-0.000027982614275929484,-0.00016359249436010822,0.00002640436354932034,0.00006350722182487324,0.000033379011445120134,0.000050782925093712344,-0.00003294898094520271,0.000003188863958712166,0.0003947650160793502],[-0.0000011234985632101568,-0.000035328791976930845,0.00001786477932218258,0.0007812500000000003,0.000019833880385967512,-0.00008283858485087762,0.00006685181761261142,0.00004413557908467054,-0.0000017985750639886934,0.00004513427150093429,-5.163008533501067e-7,0.00002889948099360294,0.0002981716619893426],[0.000010830991708732381,-0.000034616459783259814,0.000022332083158999624,0.00008382218735947037,-0.000007704032021374079,-0.0000830548099549438,0.000018383574999176904,0.00003904148179123701,-0.00001550651715240294,0.000022617165054106413,-0.000021350486041076297,0.000008155824938715007,0.00024333253344095595],[0.00005690120100982015,-0.00001822340151907886,0.000019444734677194405,-0.0007812500000000003,-0.000028298650992528946,-0.00007532632677080451,-0.00006971017090797612,0.00005825062535359834,0.00003134653764199381,0.00004812055266328645,0.000016752769155309032,-2.139538272654994e-7,0.000356819094581881],[-0.0000568158292844732,-0.000018311274082715113,-0.0001040483021243128,-0.0007812500000000003,-0.00003462601082897108,-0.00011249155042246022,-0.00007266784560873073,0.00009166630924037545,-0.00012472317710503645,-0.00000783420730082171,-0.00008214817573442006,0.00005390767806792268,0.0005997686681289773],[-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005,-0.0005]]],dtype='<f8')
COEFFICIENT_HASH='89d791dd5a573fd50040ce7c6fd253a9b8f4782ccc843197a069cb878d4bd324'
def point(root,phase,s,material,sign):
 """Evaluate the cap position at fixed material coordinates; sign is +1 for the upper cap."""
 from scipy.optimize import brentq
 import math
 if not (0<=s<=1 and 0<=phase<=1 and sign in (-1,1)):raise ValueError('cap coordinates')
 path=Path(root)/'3f95_r262_spatial_pulse_jets.py';sp=importlib.util.spec_from_file_location('real_R394',path)
 module=importlib.util.module_from_spec(sp);sp.loader.exec_module(module);body=module.PulseCapsule()
 q,zu,qs,zs=body.body.meridian(.6+s);r=-q;rs=-qs
 F=1-r*body.kbar;FH=1-body.body.width*body.kbar;k=(-159/250)*(1-F/FH)
 def local(angle):
  value=[0.,0.]
  for j,c in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
   h=min(.17,c,1-c);b=max(0.,1-((s-c)/h)**2)**4
   for group in (0,1):
    a=COEFFICIENTS[group,j];m=6
    val=sum(a[k]*math.cos(k*angle) for k in range(m+1))+sum(a[m+k]*math.sin(k*angle) for k in range(1,m+1))
    value[group]+=phase*b*val
  return value
 def data(angle):
  theta=angle+body.lo;I0,J,S,*rest=body.primitive(theta);T,N,B,K,h,hp=body.frame(theta)
  amp,phi=local(angle);Z=sign*zu-r*J
  chart=(angle+.15*phase*(S-k)+Z*h-r*I0)/F+phi
  center=body.anchor+rest[:3]+.15*phase*np.array(rest[3:6])
  normal=np.array([zs*math.cos(theta),zs*math.sin(theta),sign*rs])
  return chart,center+r*N+Z*(B+h*T)+amp*normal
 lo=data(0.)[0];tau=2*math.pi;target=(material-lo)%tau+lo
 a=0. if abs(lo-target)<1e-15 else brentq(lambda v:data(v)[0]-target,0,tau,xtol=1e-14)
 return data(a)[1]

def main():
 from argparse import ArgumentParser
 p=ArgumentParser(description=__doc__)
 p.add_argument('--mode',choices=('all','gram','geometry'),default='all')
 p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
 p.add_argument('--point',type=float,nargs=4,metavar=('PHASE','CAP_S','ANGLE','SIGN'))
 args=p.parse_args()
 if args.point:
  t,s,u,sign=args.point;print(json.dumps(point(args.scripts,t,s,u,sign).tolist()));return
 if hashlib.sha256(COEFFICIENTS.tobytes()).hexdigest()!=COEFFICIENT_HASH:raise ValueError('control inputs')
 print('SPATIAL',spatial_frame_checks(args.scripts),flush=True)
 for name,fn,t0 in [('gram',gram_cover,24),('geometry',geometry_cover,12)]:
  if args.mode not in (name,'all'):continue
  n,m,nt=128,192,t0;ij=None;bound=0.;goal=.105
  for level in range(5):
   ij,b=fn(COEFFICIENTS,n,m,nt,ij,goal);bound=max(bound,b)
   if not len(ij[0]):break
   a,b=ij
   ij=(np.concatenate((2*a,2*a,2*a+1,2*a+1)),np.concatenate((2*b,2*b+1,2*b,2*b+1)))
   n*=2;m*=2;nt*=2
  if len(ij[0]):raise RuntimeError('unresolved cells')
  if name=='gram':print('COMPLETE',name,'upper',bound,'parent_lower',.10533,flush=True)
  else:print('COMPLETE',name,'whole_reach',.273,'initial_diameter_upper',2.718230140,flush=True)
if __name__=='__main__':main()
