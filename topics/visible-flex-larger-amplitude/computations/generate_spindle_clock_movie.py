"""Regenerate a complete spindle quarter-clock comparison movie from the two spindle constants
and deterministic optimization settings. Runtime JSON files contain fitted coefficients.
No common-metric or geometric reach certificate is implied by the sampled reports.
"""
from pathlib import Path
from scipy.optimize import minimize
from scipy.linalg import lstsq
import argparse,json
import numpy as np
from scipy.special import ellipeinc
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import least_squares
A0=.675;R=1.15
def spindle(a, s, q):
    u = np.arcsin(np.sin(s)*np.sin(q))
    psi = np.arctan2(np.sin(s)*np.cos(q), np.cos(s))/a
    d = np.cos(u)
    return np.stack((a*d*np.cos(psi), a*d*np.sin(psi), ellipeinc(u,a*a)),axis=-1)

def north_jet(a, s, q):
    u = np.arcsin(np.sin(s)*np.sin(q)); d = np.cos(u)
    psi = np.arctan2(np.sin(s)*np.cos(q),np.cos(s))/a
    e = np.sqrt(1-a*a*np.sin(u)**2)
    su = np.array([-a*np.sin(u)*np.cos(psi), -a*np.sin(u)*np.sin(psi), e])
    sf = np.array([-d*np.sin(psi),d*np.cos(psi),0.])
    return su*(np.cos(s)*np.sin(q)/d)+sf*np.cos(q)/d**2

A=.675; R=1.15; e=np.sqrt(1-A*A*np.sin(R)**2)
starts=[(A*np.cos(R/A),A*np.sin(R/A),np.pi/2+R/A,1/A),(A*np.cos(R),ellipeinc(R,A*A),np.arctan2(e,-A*np.sin(R)),A*np.cos(R)/e)]
def mp(par,k=6,n=64):
    W,xc,D,C=par[:4];ts=np.linspace(0,1,k+1);t=np.linspace(0,1,2*n+1);out=[]
    for j,(x0,y0,th0,k0) in enumerate(starts):
        vi=np.r_[th0,par[4+j*k:4+(j+1)*k-1],np.pi];dv=np.empty(k+1);dv[0]=W*k0;dv[-1]=W*par[4+(j+1)*k-1];dv[1:-1]=(vi[2:]-vi[:-2])*k/2
        h=CubicHermiteSpline(ts,vi,dv);ang=h(t);cur=h(t,1)/W
        c,s=np.cos(ang),np.sin(ang)
        x=x0+np.r_[0,np.cumsum((c[:-2:2]+4*c[1::2]+c[2::2])*W/(6*n))]
        y=y0+np.r_[0,np.cumsum((s[:-2:2]+4*s[1::2]+s[2::2])*W/(6*n))]
        co,si=c[::2],s[::2];dist=np.hypot(x-xc,y)
        supp=(x-xc)*si-y*co
        out.append([x,y,ang,cur,dist,supp])
    return out
def hb(t):
 return np.stack((1-10*t**3+15*t**4-6*t**5,t-6*t**3+8*t**4-3*t**5,.5*(t**2-3*t**3+3*t**4-t**5),10*t**3-15*t**4+6*t**5,-4*t**3+7*t**4-3*t**5,.5*(t**3-2*t**4+t**5)),axis=-1)
class Jet:
 def __init__(self,x,d=0.,e=0.):self.x=x;self.d=d;self.e=e
 def __add__(self,q):
  if not isinstance(q,Jet):q=Jet(q)
  return Jet(self.x+q.x,self.d+q.d,self.e+q.e)
 __radd__=__add__
 def __neg__(self):return Jet(-self.x,-self.d,-self.e)
 def __sub__(self,q):return self+-q
 def __rsub__(self,q):return (-self)+q
 def __mul__(self,q):
  if not isinstance(q,Jet):q=Jet(q)
  return Jet(self.x*q.x,self.d*q.x+self.x*q.d,self.e*q.x+2*self.d*q.d+self.x*q.e)
 __rmul__=__mul__
 def __truediv__(self,q):
  if not isinstance(q,Jet):q=Jet(q)
  return self*Jet(1/q.x,-q.d/q.x**2,2*q.d**2/q.x**3-q.e/q.x**2)
 def __rtruediv__(self,q):return Jet(q)/self
def fun(x,y,f1,f2):return Jet(y,f1*x.d,f1*x.e+f2*x.d**2)
def sin(x):return fun(x,np.sin(x.x),np.cos(x.x),-np.sin(x.x))
def cos(x):return fun(x,np.cos(x.x),-np.sin(x.x),-np.cos(x.x))
def root(x):z=np.sqrt(x.x);return fun(x,z,.5/z,-.25/z**3)
def asin(x):d=np.sqrt(1-x.x**2);return fun(x,np.arcsin(x.x),1/d,x.x/d**3)
def atan(y,x):
 d=x.x**2+y.x**2;t=x.x*y.d-y.x*x.d
 return Jet(np.arctan2(y.x,x.x),t/d,(x.x*y.e-y.x*x.e)/d-2*t*(x.x*x.d+y.x*y.d)/d**2)
def cap(q,a):
 s=Jet(R,1.,0.);cq,sq=Jet(np.cos(q)),Jet(np.sin(q));sr,cr=sin(s),cos(s)
 su=sr*sq;d=root(1-su*su);e=root(1-su*su*(a*a));v=atan(sr*cq,cr)/a
 cv,sv=cos(v),sin(v);cu=cq/d;cf=-cr*sq/(d*d)
 tx=(-a*su*cv)*cu+(-d*sv)*cf
 ty=(-a*su*sv)*cu+(d*cv)*cf
 tz=e*cu
 th=atan(-ty,tz);th.x=np.angle(np.exp(1j*(th.x-q)))
 ps=asin(tx);xx=a*d*cv
 return np.array([th.x,th.d,th.e]),np.array([ps.x,ps.d,ps.e]),np.array([np.mean(xx.x),np.mean(xx.d),np.mean(xx.e)])
def prim(x,axis=-2):
 n=x.shape[axis];f=np.fft.rfft(x,axis=axis);freq=np.arange(f.shape[axis]);b=np.zeros(len(freq),dtype=complex);b[1:]=1/(1j*freq[1:]);b[-1]=0.
 sh=[1]*x.ndim;sh[axis]=len(freq)
 return np.fft.irfft(f*b.reshape(sh),n=n,axis=axis)
def hjet(t):
 h=hb(t)
 c=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
 hp=np.column_stack([np.polynomial.polynomial.polyval(t,np.arange(1,len(z))*z[1:]) for z in c]);return h,hp
def bubble(t,m):
 if m>=7:
  scale=[24.,65.,150.,-30.,-82.,-180.][(m-7)%6];z=3/(abs(scale)+6);z=z if scale>0 else 1-z;g=64*t**3*(1-t)**3;gp=192*t*t*(1-t)**2*(1-2*t);weight=np.exp(-scale*(t-z))/(64*z**3*(1-z)**3);return g*weight,(gp-scale*g)*weight
 from numpy.polynomial.chebyshev import chebval,chebder
 c=np.zeros(m+1);c[-1]=1.;x=2*t-1.;g=64*t**3*(1-t)**3;gp=192*t**2*(1-t)**2*(1-2*t)
 return g*chebval(x,c),gp*chebval(x,c)+2*g*chebval(x,chebder(c))
def hsecond(t):
 c=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
 return np.column_stack([np.polynomial.polynomial.polyval(t,np.arange(2,6)*np.arange(1,5)*z[2:]) for z in c])
def bsecond(t,m):
 if m>=7:
  scale=[24.,65.,150.,-30.,-82.,-180.][(m-7)%6];z=3/(abs(scale)+6);z=z if scale>0 else 1-z;g=64*t**3*(1-t)**3;gp=192*t*t*(1-t)**2*(1-2*t);gpp=384*t*(1-t)*(1-5*t+5*t*t);weight=np.exp(-scale*(t-z))/(64*z**3*(1-z)**3);return (gpp-2*scale*gp+scale*scale*g)*weight
 from numpy.polynomial.chebyshev import chebval,chebder
 c=np.zeros(m+1);c[-1]=1.;x=2*t-1.;g=64*t**3*(1-t)**3;gp=192*t**2*(1-t)**2*(1-2*t);gpp=384*t*(1-t)*(1-5*t+5*t*t)
 return gpp*chebval(x,c)+4*gp*chebval(x,chebder(c))+4*g*chebval(x,chebder(c,2))
class Shoulder:
 def __init__(self,axis,J,M,nt,nq,a=A0,W=None,times=None,offset=0.):
  self.a=a;self.J=J;self.M=M;self.nt=nt;self.nq=nq;self.t=t=np.asarray(times) if times is not None else ((1-np.cos(np.linspace(0,np.pi,nt+1)))/2 if M>=8 else np.linspace(0,1,nt+1));self.q=q=2*np.pi*np.arange(nq)/nq+offset
  self.W=W if W is not None else axis['p'][0];W=self.W;self.h,self.hp=hjet(t);self.si=np.sin(2*q[:,None]*np.arange(1,J+1));self.ax=axis
  u,n,c0=cap(q,a);self.xycap=(u,n,c0)
  def base(c):
   return (self.h[:,:3]@(np.multiply(c.T,[1,W,W**2]).T)),(self.hp[:,:3]@(np.multiply(c.T,[1,W,W**2]).T))
  self.th0,self.dth0=base(u);self.ps0,self.dps0=base(n);self.th0+=q
  self.c0,self.dc0=base(c0);self.c0-=W*self.h[:,4];self.dc0-=W*self.hp[:,4]
  self.r0,self.dr0=base(np.array([np.sin(R),np.cos(R),-np.sin(R)]))
  b=np.stack([bubble(t,m) for m in range(M)],axis=0);self.B=np.column_stack((self.h[:,3],self.h[:,5],b[:,0,:].T));self.Bd=np.column_stack((self.hp[:,3],self.hp[:,5],b[:,1,:].T));self.Bp=b[:,0,:].T;self.Bpd=b[:,1,:].T
  self.Bc=self.B[:,[0]+list(range(2,M+2))];self.Bcd=self.Bd[:,[0]+list(range(2,M+2))]
  hh=hsecond(t);bc=np.column_stack([bsecond(t,m) for m in range(M)]);self.Bdd=np.column_stack([hh[:,3],hh[:,5],bc]);self.Bpdd=bc;self.Bcdd=self.Bdd[:,[0]+list(range(2,M+2))]
  hcap=hh[:,:3]*[1,W,W*W];self.tdd0=hcap@u;self.pdd0=hcap@n;self.cdd0=hcap@c0-hh[:,4]*W;self.rdd0=hcap@np.array([np.sin(R),np.cos(R),-np.sin(R)])
  self.kinds=[('a',i,k) for i in range(M+2) for k in range(J)]+[('b',i,k) for i in range(M) for k in range(J)]+[('c',i,0) for i in range(M+1)]+[('r',i,0) for i in range(M+2)]
  v=mp(axis['p'],(len(axis['p'])-4)//2,640);xf=[]
  for x,y,th,cu,dist,sup in v:
   grid=np.linspace(0,1,len(x));xf.extend([np.interp(t,grid,x),np.interp(t,grid,y)])
  self.xax=np.array(xf)
 def components(self,p):
  p=np.asarray(p);M=self.M;J=self.J;h=(M+2)*J;b=M*J;A=p[:h].reshape((M+2,J));B=p[h:h+b].reshape((M,J));c=p[h+b:h+b+M+1];r=p[h+b+M+1:]
  ang=self.th0+self.B@A@self.si.T;psi=self.ps0+self.Bp@B@self.si.T
  return ang,psi,self.dth0+self.Bd@A@self.si.T,self.dps0+self.Bpd@B@self.si.T,self.c0+self.Bc@c,self.dc0+self.Bcd@c,self.r0+self.B@r,self.dr0+self.Bd@r
 def calc(self,p):
  th,ps,dt,dp,c,dc,r,dr=self.components(p);st,ct,sp,cp=np.sin(th),np.cos(th),np.sin(ps),np.cos(ps)
  T=np.stack((sp,-st*cp,ct*cp),axis=-1);Ta=np.stack((0*sp,-ct*cp,-st*cp),axis=-1);Tb=np.stack((cp,st*sp,-ct*sp),axis=-1)
  Taa=np.stack((0*sp,st*cp,-ct*cp),axis=-1);Tab=np.stack((0*sp,ct*sp,st*sp),axis=-1)
  U=prim(T);Ut=prim(Ta*dt[...,None]+Tb*dp[...,None]);X=r[:,None,None]*U;X[:,:,0]+=c[:,None];X_t=dr[:,None,None]*U+r[:,None,None]*Ut;X_t[:,:,0]+=dc[:,None];S=X_t/self.W
  M=self.M;J=self.J;ha=(M+2)*J;hb=M*J;p=np.asarray(p);A=p[:ha].reshape(M+2,J);B=p[ha:ha+hb].reshape(M,J);C=p[ha+hb:ha+hb+M+1];Rvar=p[ha+hb+M+1:];ddt=self.tdd0+self.Bdd@A@self.si.T;ddp=self.pdd0+self.Bpdd@B@self.si.T;ddr=self.rdd0+self.Bdd@Rvar;ddc=self.cdd0+self.Bcdd@C;Tt=Ta*dt[...,None]+Tb*dp[...,None]
  Ttt=Ta*ddt[...,None]+Tb*ddp[...,None]+Taa*(dt*dt)[...,None]+Tab*(2*dt*dp)[...,None]-T*(dp*dp)[...,None];Utt=prim(Ttt);SS=(ddr[:,None,None]*U+2*dr[:,None,None]*Ut+r[:,None,None]*Utt);SS[:,:,0]+=ddc[:,None];SS/=self.W**2
  Taab=np.stack((0*sp,-st*sp,ct*sp),axis=-1)
  Ta_tt=Taa*ddt[...,None]+Tab*ddp[...,None]-Ta*(dt*dt+dp*dp)[...,None]+Taab*(2*dt*dp)[...,None]
  Tb_tt=Tab*ddt[...,None]-T*ddp[...,None]+Taab*(dt*dt)[...,None]-Ta*(2*dt*dp)[...,None]-Tb*(dp*dp)[...,None]
  return dict(X=X,S=S,T=T,Ta=Ta,Tb=Tb,Taa=Taa,Tab=Tab,U=U,Ut=Ut,Utt=Utt,dt=dt,dp=dp,r=r,dr=dr,ddr=ddr,Tt=Tt,SS=SS,Ta_tt=Ta_tt,Tb_tt=Tb_tt)
 def residual(self,p,aw=0,jac=False):
  o=self.calc(p);X,S,T=o['X'],o['S'],o['T'];e=np.sum(S*S,axis=-1)-1;f=np.sum(S*T,axis=-1);j=self.nq//4
  def axes(x):return np.stack((x[:,0,0],x[:,0,1],x[:,j,0],x[:,j,2]))
  reg=getattr(self,'periodic_reg',0.)
  project=(lambda y:np.concatenate((.5*(y-np.roll(y,-self.nq//4,axis=1)),reg*y),axis=0)) if getattr(self,'periodic',False) and reg else ((lambda y:.5*(y-np.roll(y,-self.nq//4,axis=1))) if getattr(self,'periodic',False) else (lambda y:y))
  rs=[project(e).ravel(),np.sqrt(2)*project(f).ravel()]
  if aw:rs.append((aw*np.sqrt(self.nq)*(axes(X)-self.xax)).ravel())
  extra=self.extra(o) if hasattr(self,'extra') else None
  if extra:rs.extend(extra[0])
  if not jac:return np.concatenate(rs)
  col=[];dt,dp,r,dr=[o[k] for k in ('dt','dp','r','dr')];Ta,Tb,Taa,Tab=[o[k] for k in ('Ta','Tb','Taa','Tab')]
  for who,i,k in self.kinds:
   if who in ('a','b'):
    h,dh=(self.B[:,i],self.Bd[:,i]) if who=='a' else (self.Bp[:,i],self.Bpd[:,i]);g=h[:,None]*self.si[:,k];gd=dh[:,None]*self.si[:,k];Q=Ta if who=='a' else Tb;Qt=(Taa*dt[...,None]+Tab*dp[...,None]) if who=='a' else (Tab*dt[...,None]-T*dp[...,None]);dT=g[...,None]*Q;dU=prim(dT);dUt=prim(g[...,None]*Qt+gd[...,None]*Q)
    dX=r[:,None,None]*dU;dS=(dr[:,None,None]*dU+r[:,None,None]*dUt)/self.W
   elif who=='r':
    h,dh=self.B[:,i],self.Bd[:,i];dX=h[:,None,None]*o['U'];dS=(dh[:,None,None]*o['U']+h[:,None,None]*o['Ut'])/self.W;dT=0.
   else:
    h,dh=self.Bc[:,i],self.Bcd[:,i];dX=np.zeros_like(X);dX[:,:,0]=h[:,None];dS=np.zeros_like(S);dS[:,:,0]=dh[:,None]/self.W;dT=0.
   z=[project(2*np.sum(S*dS,axis=-1)).ravel(),(np.sqrt(2)*project(np.sum(T*dS+S*dT,axis=-1))).ravel()]
   if aw:z.append((aw*np.sqrt(self.nq)*axes(dX)).ravel())
   if extra:
    if who in ('a','b'):
     hdd=self.Bdd[:,i] if who=='a' else self.Bpdd[:,i];Qtt=o['Ta_tt'] if who=='a' else o['Tb_tt'];dUtt=prim(Qtt*g[...,None]+2*Qt*gd[...,None]+Q*(hdd[:,None]*self.si[:,k])[...,None]);dSS=(o['ddr'][:,None,None]*dU+2*dr[:,None,None]*dUt+r[:,None,None]*dUtt)/self.W**2
    elif who=='r':
     dSS=(self.Bdd[:,i,None,None]*o['U']+2*dh[:,None,None]*o['Ut']+h[:,None,None]*o['Utt'])/self.W**2
    else:
     dSS=np.zeros_like(S);dSS[:,:,0]=self.Bcdd[:,i,None]/self.W**2
    z.extend(extra[1](dX,dS,dT,self.B[:,i] if who=='r' else np.zeros(len(r)),dSS))
   col.append(np.concatenate(z))
  return np.stack(col,axis=1)
 def initial(self):
  t=self.t;W=self.W;J=self.J;M=self.M;jq=self.nq//4;q=self.q;x0,y,x1,z=self.xax
  angles=np.zeros((len(t),J));tilts=np.zeros_like(angles);cm=[];rm=[]
  for k in range(len(t)):
   th=self.th0[k];ps=self.ps0[k];target=np.array([y[k],z[k],x1[k]-x0[k]])
   def ev(p):
    r,a,b=p;T=np.stack((np.sin(ps+b*np.sin(2*q)),-np.sin(th+a*np.sin(2*q))*np.cos(ps+b*np.sin(2*q)),np.cos(th+a*np.sin(2*q))*np.cos(ps+b*np.sin(2*q))),axis=-1);U=prim(T,axis=0);mesh=r*U
    return np.array([mesh[0,1],mesh[jq,2],mesh[jq,0]-mesh[0,0]])-target,mesh[0,0]
   p=least_squares(lambda p:ev(p)[0],[max(.7,np.mean(target[:2])),.1,0],max_nfev=32).x
   rm.append(p[0]);cm.append(x0[k]-ev(p)[1]);angles[k,0]=p[1];tilts[k,0]=p[2]
  return np.r_[np.linalg.lstsq(self.B,angles,rcond=1e-11)[0].ravel(),np.linalg.lstsq(self.Bp,tilts,rcond=1e-11)[0].ravel(),np.linalg.lstsq(self.Bc,np.array(cm)-self.c0,rcond=1e-11)[0],np.linalg.lstsq(self.B,np.array(rm)-self.r0,rcond=1e-11)[0]]
 def audit(self,p):
  o=self.calc(p);e=np.sum(o['S']**2,axis=-1)-1;f=np.sum(o['S']*o['T'],axis=-1);g=np.sum(o['T']**2,axis=-1)-1;gram=.5*np.abs(e+g)+np.hypot(.5*(e-g),f);X=o['X'];xc=X[-1,0,0];rr=np.linalg.norm(X-[xc,0,0],axis=-1);Q=np.roll(X,-self.nq//4,axis=1);mark=np.hypot(np.abs(X[:,:,0]-xc)-np.abs(Q[:,:,0]-xc),np.linalg.norm(X[:,:,1:],axis=2)-np.linalg.norm(Q[:,:,1:],axis=2));return dict(gram=float(gram.max()),rms=float(np.sqrt(np.mean(e*e+2*f*f))),ring_gram=float(np.max(np.abs(g))),D=2*max(abs(A0-xc),float(rr.max())),mark=float(mark.max()),xc=float(xc),minR=float(o['r'].min()))
def curv(s,p):
 o=s.calc(p);T,S,X=o['T'],o['S'],o['X'];r=o['r'][:,None];q=s.q
 E=np.sum(S*S,axis=2);F=r*np.sum(S*T,axis=2);G=r*r;V=np.cross(S,T)*r[:,:,None];g=np.linalg.norm(V,axis=2);normal=V/g[:,:,None]
 def dq(o):
  f=np.fft.rfft(o,axis=1);return np.fft.irfft(f*(1j*np.arange(f.shape[1]))[None,:,None],n=len(q),axis=1)
 SS=o['SS'];Sq=dq(S);Xqq=r[:,:,None]*dq(T)
 L=np.sum(SS*normal,axis=2);B=np.sum(Sq*normal,axis=2);N=np.sum(Xqq*normal,axis=2)
 det=g*g;H=(L*G+N*E-2*B*F)/(2*det);cur=np.abs(H)+np.sqrt(np.maximum(0,H*H-(L*N-B*B)/det))
 xc=np.mean(X[-1,:,0]);center=np.array([xc,0,0]);sup=np.sum((X-center)*normal,axis=2)
 cap=spindle(s.a,np.linspace(0,R,48)[:,None],q[None,:]);D=2*max(np.max(np.linalg.norm(cap-center,axis=2)),np.max(np.linalg.norm(X-center,axis=2)))
 Ebar=(E+np.roll(E,-s.nq//4,axis=1))/2;Fb=F/r;Fbar=(Fb+np.roll(Fb,-s.nq//4,axis=1))/2;dpE=E-Ebar;dpF=Fb-Fbar;gdet=Ebar-Fbar*Fbar;tg=(dpE-2*Fbar*dpF)/gdet;per=.5*abs(tg)+np.sqrt(.25*tg*tg+dpF*dpF/gdet)
 v=s.audit(p);v['periodic_error']=float(np.max(per));v.update(D=float(D),curvature=float(np.max(cur)),CD=float(np.max(cur)*D),support=float(np.min(sup)),markrel=v['mark']/D,maxloc=np.unravel_index(np.argmax(cur),cur.shape));v['maxloc']=list(map(int,v['maxloc']));v['hoop_range']=[float(np.min(N/G)),float(np.max(N/G))];return v
def dq(x):
 f=np.fft.rfft(x,axis=1);return np.fft.irfft(f*(1j*np.arange(f.shape[1]))[None,:,None],n=x.shape[1],axis=1)
def dot(x,y):return np.sum(x*y,axis=-1)
class Controlled(Shoulder):
 def extra(self,o):
  X,S,T=o['X'],o['S'],o['T'];r=o['r'][:,None,None];E=dot(S,S);F=dot(S,T);det=np.maximum(1e-14,E-F*F);nu=np.cross(S,T)/np.sqrt(det)[...,None];xc=X[-1,0,0];vec=X-[xc,0,0];rad=np.linalg.norm(vec,axis=2);sup=dot(vec,nu);D,C,cw,rw,sw,mw=self.controls;rr=np.maximum(0,rad-D/2);hs=np.minimum(0,sup-.1*D)
  cap=spindle(self.a,np.linspace(0,R,24)[:,None],self.q[None,:]);capvec=cap-[xc,0,0];cr=np.linalg.norm(capvec,axis=-1);caperr=np.maximum(0,cr-D/2)
  def ds(x):return np.gradient(x,self.W/self.nt,axis=0,edge_order=2)
  ss=o['SS'];sq=dq(S)/r;tq=dq(T)/r
  L=dot(nu,ss);B=dot(nu,sq);N=dot(nu,tq);H=(L+N*E-2*B*F)/(2*det);dk=np.sqrt(np.maximum(0,H*H-(L*N-B*B)/det));ks=[H-dk,H+dk]
  residual=[rw*rr.ravel(),rw*caperr.ravel(),sw*hs.ravel()]
  def proj(y):
   u=dot(S,y);v=dot(T,y);return (u-F*v)/det,(E*v-F*u)/det
  asup,bsup=proj(vec);eigs=[]
  for k in ks:
   a=B-k*F;b=-L+k*E;m=np.abs(a)+np.abs(b)<1e-7;a=np.where(m,N-k,a);b=np.where(m,-B+k*F,b);m=np.abs(a)+np.abs(b)<1e-12;a=np.where(m,1.,a);b=np.where(m,0.,b)
   scale=np.sqrt(np.maximum(1e-18,E*a*a+2*F*a*b+b*b));a=a/scale;b=b/scale
   U=a[...,None]*S+b[...,None]*T;V=(a*a)[...,None]*ss+(2*a*b)[...,None]*sq+(b*b)[...,None]*tq;ax,bx=proj(V);err=np.maximum(0,np.abs(k)-C);residual.append(cw*err.ravel());eigs.append((k,a,b,U,ax,bx,err>0))
  im=np.argmin(np.abs(self.t-.17));j=self.nq//4;pd=np.array([X[im,0,0]-X[im,j,0],X[im,0,1]-X[im,j,2]]);md=np.linalg.norm(pd);me=min(0,md-.202*D);markw=mw*np.sqrt(self.nt*self.nq);residual.append(np.array([markw*me]))
  def derivative(dX,dS,dT,dr,dSS):
   if np.isscalar(dT):dT=np.zeros_like(T)
   dc=dX[-1,0,0];dvec=dX.copy();dvec[:,:,0]-=dc;Drr=(rr>0)*dot(vec,dvec)/rad
   Dsup=(hs<0)*(dot(nu,dvec)-asup*dot(nu,dS)-bsup*dot(nu,dT))
   values=[rw*Drr.ravel(),rw*(-dc*(caperr>0)*capvec[:,:,0]/cr).ravel(),sw*Dsup.ravel()]
   dss=dSS;dsq=dq(dS)/r-sq*dr[:,None,None]/r;dtq=dq(dT)/r-tq*dr[:,None,None]/r
   for k,a,b,U,ax,bx,mask in eigs:
    dval=(a*a)*dot(nu,dss)+2*a*b*dot(nu,dsq)+(b*b)*dot(nu,dtq)-ax*dot(nu,dS)-bx*dot(nu,dT)-2*k*(a*dot(U,dS)+b*dot(U,dT))
    values.append(cw*(mask*np.sign(k)*dval).ravel())
   axis=np.array([dX[im,0,0]-dX[im,j,0],dX[im,0,1]-dX[im,j,2]])
   values.append(np.array([markw*(me<0)*np.dot(pd,axis)/max(1e-12,md)]));return values
  return residual,derivative
def lift(s,p,t):
 # Radial bubble modes and angular frequencies have stable ordinal labels.
 ids={v:i for i,v in enumerate(s.kinds)};return np.array([p[ids[v]] if v in ids else 0. for v in t.kinds])
def rjets(t,j,M):
 if M<8:return np.stack((*bubble(t,j),bsecond(t,j)))
 from scipy.interpolate import BSpline
 k=5;u=np.arange(1,M+1)/(M+1);node=.7*u+.15*(1-np.cos(np.pi*u));knots=np.r_[np.zeros(6),node,np.ones(6)];v=np.zeros(M+6);v[j+3]=1;fun=BSpline(knots,v,k)
 return np.stack([fun(t,nu) for nu in range(3)])
def qder(v,axis=1):
 n=v.shape[axis];f=np.fft.rfft(v,axis=axis);z=np.arange(f.shape[axis])*1j;z[-1]=0;sh=[1]*v.ndim;sh[axis]=-1;return np.fft.irfft(f*z.reshape(sh),n=n,axis=axis)
def quarter(v):
 z=np.roll(v,-v.shape[1]//4,axis=1);return np.stack((z[:,:,0],z[:,:,2],-z[:,:,1]),axis=-1)
def project(v,s):return (v+s*quarter(v))/2
def inner(a,b):return np.sum(a*b,axis=-1)
def capjets(q,a):
 s=R;r=np.sin(s);b=np.cos(s);z=np.sin(q);c=np.cos(q);d=np.sqrt(1-r*r*z*z);e=np.sqrt(1-a*a*r*r*z*z);v=np.arctan2(r*c,b)/a
 nx=np.stack((e*np.cos(v),e*np.sin(v),a*r*z),axis=-1);ell=-(a*b*b*z*z/(d*e)+e*c*c/(a*d**3))
 return np.stack((spindle(a,s,q),np.stack([north_jet(a,s,p) for p in q]),ell[:,None]*nx))
class C4:
 def __init__(self,a,W,J,M,nt,nq,seed,times=None,offset=0.,fullmode=False):
  self.a=a;self.W=W;self.J=J;self.M=M;self.fullmode=fullmode;self.t=t=np.asarray(times) if times is not None else ((1-np.cos(np.linspace(0,np.pi,nt+1)))/2 if M>=8 else np.linspace(0,1,nt+1));self.q=q=2*np.pi*np.arange(nq)/nq+offset;self.nt=nt;self.nq=nq
  h,hp=hjet(t);hh=hsecond(t);B=[];Bt=[];Btt=[]
  for j in range(M):y,v,w=rjets(t,j,M);B.append(y);Bt.append(v);Btt.append(w)
  # X, X_t, X_q and second derivatives can all be assembled with these basis jets.
  hh0=np.stack((h[:,3],hp[:,3],hh[:,3]));hh2=np.stack((h[:,5],hp[:,5],hh[:,5]));ints=[np.stack((B[j],Bt[j],Btt[j])) for j in range(M)]
  cp=capjets(q,a)*np.array([1,W,W**2])[:,None,None]
  base=[]
  for h0 in [h,hp,hh]:
   y=np.einsum('tk,kqc->tqc',h0[:,:3],cp);y[:,:,0]-=W*h0[:,4,None];base.append(y)
  self.base={v:np.stack([project(x,v) for x in base]) for v in (1,-1)}
  self.basis={};self.ids={};self.info={}
  for v in (1,-1):
   cols=[];desc=[];jets=[]
   def add(rad,fr,hori,tag):
    if hori:om=np.stack((0*q,np.cos(fr*q),np.sin(fr*q)),axis=-1)
    else:om=np.stack((np.cos(fr*q),0*q,0*q),axis=-1)
    jets.append((rad,om,hori,fr));desc.append((hori,fr,tag))
   if v==1:add(hh0,0,False,'waist')
   for k in range(J+1):
    if (1 if k%2==0 else -1)==v:
      for j in range(M):add(ints[j],2*k,False,'b'+str(j))
   for k in range(-2*J-1,2*J+2,2):
    if (1 if (k-1)%4==0 else -1)!=v:continue
    add(hh0,k,True,'waist');add(hh2,k,True,'waistdd')
    for j in range(M):add(ints[j],k,True,'b'+str(j))
   if fullmode:
    for (ra,om,ho,fr),tag in list(zip(jets,desc)):
     if not ho and fr==0:continue
     extra=np.stack((0*q,-np.sin(fr*q),np.cos(fr*q)),axis=-1) if ho else np.stack((np.sin(fr*q),0*q,0*q),axis=-1);jets.append((ra,extra,ho,fr));desc.append((tag[0],tag[1],tag[2]+'imag'))
   self.basis[v]=None;self.info[v]=jets;self.ids[v]=desc
  self.rnorm=np.maximum(.55,seed.calc(seed.p)['r']) if seed else np.ones(len(t))
 def cols(self,v):
  return np.array([r[0,:,None,None]*om[None] for r,om,_,_ in self.info[v]])
 def wedge(self,v,idx):
  bs=self.base[v];out=[bs[0],bs[1],qder(bs[0]),bs[2],qder(bs[1]),qder(qder(bs[0]))];gr=[[] for _ in range(6)]
  for ra,om,_,_ in self.info[v]:
   omq=qder(om,axis=0);omqq=qder(omq,axis=0);b=[(0,om),(1,om),(0,omq),(2,om),(1,omq),(0,omqq)]
   for j,(l,w) in enumerate(b):gr[j].append((ra[l,:,None,None]*w[None,idx,:]).reshape(-1,3))
  return [x[:,idx,:] for x in out],[np.array(x) for x in gr]
 def matrices(self,v,all=False):
  bs=self.base[v];P=self.cols(v);us=self.info[v];pt=np.array([ra[1,:,None,None]*om[None,:,:] for ra,om,_,_ in us]);pq=qder(P,axis=2)
  zz=[bs[0],bs[1],qder(bs[0]),P,pt,pq]
  if all:
   zz += [bs[2],np.array([ra[2,:,None,None]*om[None,:,:] for ra,om,_,_ in us])]
  return zz
 def sampled(self,v,p,all=False):
  bs=self.base[v];Y=bs[0].copy();Yt=bs[1].copy();Ytt=bs[2].copy()
  for c,(ra,om,_,_) in zip(p,self.info[v]):
   Y+=c*ra[0,:,None,None]*om[None];Yt+=c*ra[1,:,None,None]*om[None]
   if all:Ytt+=c*ra[2,:,None,None]*om[None]
  return [Y,Yt,qder(Y),Ytt] if all else [Y,Yt,qder(Y)]
 def fitworld(self,v,X):
  A=self.cols(v);target=project(X,v)-self.base[v][0];return lstsq(A.reshape(len(A),-1).T,target.ravel(),cond=1e-10,lapack_driver='gelsy')[0]
 def mat(self,v,x,other,anchor=0):
  # Returns residual and derivative with respect to the v coefficients, at fixed other.
  m=self.matrices(v);_,bt,bq,A,At,Aq=m;Y,Yt,Yq=other;wn=self.W;rn=self.rnorm[:,None];bt=bt/wn;bq=bq/rn[:,:,None];Yt=Yt/wn;Yq=Yq/rn[:,:,None];At=At/wn;Aq=Aq/rn[None,:,:,None]
  D=np.concatenate((2*np.sum(At*Yt[None,...],axis=-1).reshape(len(A),-1),np.sqrt(2)*(np.sum(Aq*Yt[None,...]+At*Yq[None,...],axis=-1)).reshape(len(A),-1),2*np.sum(Aq*Yq[None,...],axis=-1).reshape(len(A),-1)),axis=1).T
  f=np.r_[2*inner(bt,Yt).ravel(),np.sqrt(2)*(inner(bt,Yq)+inner(bq,Yt)).ravel(),2*inner(bq,Yq).ravel()]
  return f,D
 def audit(self,p,u):
  S=self.sampled(1,p,True);U=self.sampled(-1,u,True);X,Xt,Xq,Xtt=[a+b for a,b in zip(S,U)];Y,Yt,Yq,Ytt=[a-b for a,b in zip(S,U)];cross=np.cross(Xt,Xq);n=cross/np.linalg.norm(cross,axis=-1)[...,None];E=inner(Xt,Xt);F=inner(Xt,Xq);G=inner(Xq,Xq);det=E*G-F*F
  e=inner(Yt,Yt);f=inner(Yt,Yq);g=inner(Yq,Yq);ea=(E+e)/2;fa=(F+f)/2;ga=(G+g)/2;de=E-ea;df=F-fa;dg=G-ga;adt=ea*ga-fa*fa;tr=(ga*de+ea*dg-2*fa*df)/adt;disc=np.maximum(0,tr*tr/4-(de*dg-df*df)/adt);err=np.abs(tr)/2+np.sqrt(disc)
  L=inner(n,Xtt);B=inner(n,qder(Xt));N=inner(n,qder(Xq));H=(L*G+N*E-2*B*F)/(2*det);cv=np.abs(H)+np.sqrt(np.maximum(0,H*H-(L*N-B*B)/det))
  xc=np.mean(X[-1,:,0]);center=np.array([xc,0,0]);rr=np.linalg.norm(X-center,axis=-1);q=self.q;cap=spindle(self.a,np.linspace(0,R,36)[:,None],q[None,:]);D=2*max(np.max(rr),np.max(np.linalg.norm(cap-center,axis=-1)));sup=inner(X-center,n);roll=np.roll(X,-len(q)//4,axis=1);mark=np.hypot(np.abs(X[:,:,0]-xc)-np.abs(roll[:,:,0]-xc),np.linalg.norm(X[:,:,1:],axis=-1)-np.linalg.norm(roll[:,:,1:],axis=-1))
  return {k:float(v) for k,v in dict(maxerr=np.max(err),rms=np.sqrt(np.mean(err**2)),C=np.max(cv),D=D,CD=np.max(cv)*D,support=np.min(sup),mark=np.max(mark),markrel=np.max(mark)/D,rankF=np.min(np.linalg.norm(cross,axis=-1)),rankS=np.min(np.linalg.norm(np.cross(S[1],S[2]),axis=-1)),xc=xc).items()}

class Joint:
 def __init__(self,g,S0,U0,Dgoal,budget):
  self.g=g;self.p0=np.r_[S0,U0];self.ns=len(S0);self.Dgoal=Dgoal;self.budget=budget;self.shapes=[];self.base=[];self.parts=[]
  idx=np.arange(len(g.q)//2) if g.fullmode else np.arange(len(g.q)//4+1);self.card=len(g.q)//4;self.idx=idx;self.g=type('Wedge',(),{'t':g.t,'q':g.q[idx],'W':g.W})();self.gridsize=len(g.t)*len(idx)
  for u in [1,-1]:
   base,shapes=g.wedge(u,idx);self.base.append(base);self.shapes.append(shapes)
  self.ref=self.geos(self.p0);X0=self.ref[0];self.rlist=np.sqrt(np.mean(np.sum(X0[2]**2,axis=-1),axis=1))[:,None]
  ret=[];idx=len(g.t[-1:]);self.dxc=np.r_[self.shapes[0][0][:,-len(self.g.q),0],self.shapes[1][0][:,-len(self.g.q),0]];self.sig=self.ref[1]
 def geos(self,p):
  v=[p[:self.ns],p[self.ns:]];Y=[]
  for j in range(2):Y.append([b+np.tensordot(v[j],A,axes=(0,0)).reshape(b.shape) for A,b in zip(self.shapes[j],self.base[j])])
  return [a+b for a,b in zip(*Y)],Y
 def eval(self,p,jac=False):
  g=self.g;xs,Y=self.geos(p);x,u,v,uu,uv,vv=xs;size=self.gridsize;ns=self.ns;npv=len(p);w=g.W;rn=self.rlist;rows=[];J=[]
  dot=inner
  def put(value,partA,partB,sd=0):
   flat=value.ravel();rows.append(flat)
   if not jac:return
   columns=[]
   for shape,co0 in zip(self.shapes,[partA,partB]):
    js=np.zeros((len(shape[0]),len(flat)))
    for j,vec in co0:
     t=np.broadcast_to(vec,x.shape).reshape(-1,3)
     if len(flat)==size:js+=np.einsum('pnc,nc->pn',shape[j],t,optimize=True)
     else:raise ValueError('bad length')
    columns.append(js)
   acc=np.concatenate(columns,axis=0);acc-=self.dxc[:,None]*np.broadcast_to(sd,value.shape).ravel();J.append(acc.T)
  ge,gf,gg=self.gref;al=np.sqrt(ge)[...,None];be=(gf/ge)[...,None];ga=np.sqrt(np.maximum(1e-12,gg-gf*gf/ge))[...,None];at=u/al;aq=(v-be*u)/ga;fx=np.sqrt(2)
  co=[(1,2*at/al)];put(dot(at,at)-1,co,co)
  co=[(1,fx*(aq/al-be*at/ga)),(2,fx*at/ga)];put(fx*dot(at,aq),co,co)
  co=[(1,-2*be*aq/ga),(2,2*aq/ga)];put(dot(aq,aq)-1,co,co)
  xc=x[-1,0,0];vec=x-[xc,0,0];rad=np.linalg.norm(vec,axis=2);vecu=vec/rad[...,None];cd=self.Dgoal;targetC=self.budget/cd;rw,sw,cw,mw=self.weights
  rr=rad-cd/2;co=rw*(rr>0)[...,None]*vecu;put(rw*np.maximum(0,rr),[(0,co)],[(0,co)],co[:,:,0])
  cap=self.cap;cv=cap-[xc,0,0];capr=np.linalg.norm(cv,axis=2);rr=capr-cd/2;rows.append((rw*np.maximum(rr,0)).ravel())
  if jac:J.append((-rw*(rr>0)*cv[:,:,0]/capr).ravel()[:,None]*self.dxc[None,:])
  E,F,G=dot(u,u),dot(u,v),dot(v,v);normal=np.cross(u,v);det=dot(normal,normal);nu=normal/np.sqrt(np.maximum(1e-18,det))[...,None]
  def proj(s):a,b=dot(s,u),dot(s,v);return (G*a-F*b)/det,(E*b-F*a)/det
  h=dot(vec,nu)-cd*.1;hn=sw*(h<0)[...,None]*nu;sa,sb=proj(vec);co=[(0,hn),(1,-sa[...,None]*hn),(2,-sb[...,None]*hn)];put(sw*np.minimum(0,h),co,co,hn[:,:,0])
  L,B,N=dot(uu,nu),dot(uv,nu),dot(vv,nu);H=(L*G+N*E-2*B*F)/(2*det);D=np.sqrt(np.maximum(0,H*H-(L*N-B*B)/det))
  for c,sg in [(H-D,False),(H+D,False),(H-D,True)]:
   a=B-c*F;b=-L+c*E;mask=np.abs(a)+np.abs(b)<1e-8;a=np.where(mask,N-c*G,a);b=np.where(mask,-B+c*F,b)
   mask=np.abs(a)+np.abs(b)<1e-12;a=np.where(mask,1.,a);b=np.where(mask,0.,b)
   sh=np.sqrt(np.maximum(1e-18,E*a*a+2*F*a*b+G*b*b));a/=sh;b/=sh
   xd=a[...,None]*u+b[...,None]*v;xdd=(a*a)[...,None]*uu+(2*a*b)[...,None]*uv+(b*b)[...,None]*vv;va,vb=proj(xdd)
   er=c if sg else np.abs(c)-targetC;wt=self.sign_weight if sg else cw;mask=wt*(er>0)*(1 if sg else np.sign(c));hn=mask[...,None]*nu;co=[(1,-va[...,None]*hn-(2*c*a*mask)[...,None]*xd),(2,-vb[...,None]*hn-(2*c*b*mask)[...,None]*xd),(3,(a*a)[...,None]*hn),(4,(2*a*b)[...,None]*hn),(5,(b*b)[...,None]*hn)]
   put(wt*np.maximum(0,er),co,co)
  # Fixed positive signed area for the midpoint and for both endpoint images.
  for vv0,ww0,rr0,ss0 in [(Y[0][1],Y[0][2],self.sig[0][1],self.sig[0][2]),(u,v,self.ref[0][1],self.ref[0][2])]:
   nr=np.cross(rr0,ss0);mr=np.linalg.norm(nr,axis=2);nr/=mr[...,None];vcur=dot(np.cross(vv0,ww0),nr);er=vcur-.35*mr;ad=.7*(er<0)[...,None]/mr[...,None];co=[(1,ad*np.cross(ww0,nr)),(2,ad*np.cross(nr,vv0))]
   put(.7*np.minimum(0,er)/mr,co,co if vv0 is u else [])
  i=np.argmin(abs(g.t-.17));k=self.card;dif=np.array([x[i,0,0]-x[i,k,0],x[i,0,1]-x[i,k,2]]);md=np.linalg.norm(dif);den=max(1e-10,md);wmark=np.sqrt(size)*mw;rows.append(np.array([wmark*min(0,md-.202*cd)]))
  if jac:
   idx=i*len(g.q);jz=np.concatenate([(dif[0]*(A[0][:,idx,0]-A[0][:,idx+k,0])+dif[1]*(A[0][:,idx,1]-A[0][:,idx+k,2]))/den for A in self.shapes]);J.append((wmark*(md<.202*cd)*jz)[None,:])
  return np.concatenate(J,axis=0) if jac else np.concatenate(rows)


def base(g):
 a=g.base[1]+g.base[-1];return [a[0],a[1],qder(a[0]),a[2],qder(a[1]),qder(qder(a[0]))]
def raw(g,p,u):
 s=g.sampled(1,p,True);d=g.sampled(-1,u,True);x,t,q,tt=[a+b for a,b in zip(s,d)];return [x,t,q,tt,qder(t),qder(q)]
def reduced(r,n,t,off):
 g=C4(r['a'],r['W'],r['J'],r['M'],len(t)-1,n,None,times=t,offset=off,fullmode=r['full']);z=raw(g,r['p'],r['u']);b=base(g);even=[a-bb for a,bb in zip(z,b)];odd=[np.zeros_like(y) for y in z]
 if r['full']:
  p=np.array(r['p'])*[not k[2].endswith('imag') for k in g.ids[1]];u=np.array(r['u'])*[not k[2].endswith('imag') for k in g.ids[-1]];f=raw(g,p,u);odd=[a-bb for a,bb in zip(z,f)];even=[a-bb for a,bb in zip(f,b)]
 return even,odd
def at(rows,n,t,tau,off=0.):
 a=A0+np.sin(2*tau)**2/4096;g=C4(a,rows[0]['W'],1,2,len(t)-1,n,None,times=t,offset=off);z=base(g);c=np.cos(4*tau);w=[.5*c*(c+1),1-c*c,.5*c*(c-1)]
 for i,(val,r) in enumerate(zip(w,rows)):
  y,o=reduced(r,n,t,off)
  for b in range(6):z[b]+=val*y[b]+(np.sin(4*tau)*o[b] if i==1 else 0.)
 return z
def metric(y):
 x,u,v=y[:3];return np.array([inner(u,u),inner(u,v),inner(v,v)])
def average(rows,n,t,steps=8,off=0.):
 z=0
 for j in range(steps):
  u=np.pi/2*j/steps;z+=metric(at(rows,n,t,u,off+u))
 return (z+np.roll(z,-n//4,axis=2))/(2*steps)
def error(z,g):
 e,f,h=g;a,b,c=z-g;dt=e*h-f*f;tr=(h*a+e*c-2*f*b)/dt;return abs(tr)/2+np.sqrt(np.maximum(0,tr*tr/4-(a*c-b*b)/dt))
def measure(y,g,a,q):
 x,t,v,tt,tv,vv=y;gg=metric(y);e,f,h=gg;dt=e*h-f*f;nn=np.cross(t,v);nn/=np.sqrt(dt)[...,None];l,m,b=inner(tt,nn),inner(tv,nn),inner(vv,nn);H=(h*l+e*b-2*f*m)/(2*dt);K=(l*b-m*m)/dt;C=np.max(abs(H)+np.sqrt(np.maximum(0,H*H-K)));x0=x[-1,0,0];xx=x-[x0,0,0];cap=spindle(a,np.linspace(0,R,48)[:,None],q[None,:]);D=2*max(np.max(np.linalg.norm(xx,axis=2)),np.max(np.linalg.norm(cap-[x0,0,0],axis=2)));r=np.roll(x,-len(q)//4,axis=1);mark=np.hypot(abs(x[:,:,0]-x0)-abs(r[:,:,0]-x0),np.linalg.norm(x[:,:,1:],axis=2)-np.linalg.norm(r[:,:,1:],axis=2));err=error(gg,g)
 shoulderC=C;capC=np.sqrt(1-a*a*np.sin(R)**2)/(a*np.cos(R));C=max(C,capC)
 return {k:float(v) for k,v in dict(gram=np.max(err),rms=np.sqrt(np.mean(err**2)),CD=C*D,D=D,C=C,shoulderC=shoulderC,analyticCapC=capC,shoulderSupport=np.min(inner(xx,nn)),mark=np.max(mark),markrel=np.max(mark)/D,rim=np.max(abs(x[-1,:,0]-x0)),rim1=np.max(abs(t[-1,:,1:])),rim2=np.max(abs(tt[-1,:,0]))).items()}

def mesh(rows,path,tau,nr,n):
 if n%4:raise ValueError('angles must be a multiple of four')
 q=np.arange(n)*2*np.pi/n+tau;a=A0+np.sin(2*tau)**2/4096;t=np.linspace(0,1,nr+1);cap=spindle(a,np.linspace(0,R,nr+1)[1:,None],q[None,:]);sh=at(rows,n,t,tau,tau)[0];north=np.concatenate((cap,sh[1:]),axis=0);xc=sh[-1,0,0];south=north[-2::-1].copy();south[:,:,0]=2*xc-south[:,:,0];rings=np.concatenate((north,south));xyz=np.vstack(([a,0,0],rings.reshape(-1,3),[2*xc-a,0,0]));faces=[]
 for j in range(n):faces.append((1,2+j,2+(j+1)%n))
 for i in range(len(rings)-1):
  for j in range(n):
   b=2+i*n+j;c=2+i*n+(j+1)%n;faces.extend(((b,b+n,c+n),(b,c+n,c)))
 for j in range(n):faces.append((len(xyz),2+(len(rings)-1)*n+(j+1)%n,2+(len(rings)-1)*n+j))
 with open(path,'w',encoding='ascii') as f:
  for x in xyz:f.write('v %.13g %.13g %.13g\n'%tuple(x))
  for tri in faces:f.write('f %d %d %d\n'%tri)
 return [len(xyz),len(faces)]

def ax_res(par,k,n=28):
 W,xc,D,C=par[:4];v=mp(par,k,n);scale=np.sqrt(n)
 rr=[np.array([30*(z[0][-1]-xc) for z in v]),[max(0,D*C-9.9),10*max(0,D-2.63),10*max(0,2*(A-xc)-D),.003*W]]
 for x,y,a,c,d,h in v:rr.extend([4*np.maximum(0,abs(c)-C)/scale,20*np.maximum(0,2*d-D)/scale,12*np.maximum(0,.26-h)/scale,15*np.maximum(0,xc-x)/scale,10*np.maximum(0,.09-y)/scale,.0003*c/scale])
 return np.concatenate(rr)
def make_axis(quick):
 k=6;rg=np.random.default_rng(2207);best=np.inf;bp=None
 lo=np.r_[.40,-.9,2.,2.86,np.tile(np.r_[np.full(k-1,-1.5),-9],2)];hi=np.r_[3.5,-.095,3.6,9.,np.tile(np.r_[np.full(k-1,8.),9],2)]
 for i in range(3 if quick else 9):
  W=rg.uniform(.84,2.4);xc=rg.uniform(-.62,-.26);s=[W,xc,2.62,3.8]
  for j,(_,_,a0,_) in enumerate(starts):
   t=np.arange(1,k)/k;c=a0+(np.pi-a0)*t
   if j==0:c+=rg.uniform(-2.4,2.4)*np.sin(np.pi*t)+rg.uniform(-1.5,1.5)*np.sin(2*np.pi*t)
   else:c+=rg.uniform(-1.2,1.2)*np.sin(np.pi*t)
   s.extend(c);s.append(rg.uniform(-2,2))
  if i>2 and rg.random()<.5:s=np.array(bp)+rg.normal(0,.14,len(bp))
  fit=least_squares(ax_res,np.clip(s,lo+.001,hi-.001),args=(k,),bounds=(lo,hi),max_nfev=45 if quick else 150,ftol=1e-8,xtol=1e-8,gtol=1e-8);score=np.linalg.norm(fit.fun)
  if score<best:bp=fit.x.copy();best=score
 p=bp;k=8;start=[]
 for j in range(2):
  old=np.r_[mp(p,6)[j][2][0],p[4+j*6:4+(j+1)*6-1],np.pi];start.extend(np.interp(np.arange(1,k)/k,np.arange(7)/6,old));start.append(p[4+(j+1)*6-1])
 p=np.r_[p[:4],start]
 def constraint(p):
  W,xc,D,C=p[:4];z=mp(p,k,24);s=np.linspace(0,R,25);Dk=np.hypot(A*np.cos(s)-xc,ellipeinc(s,A*A));ineq=[D/2-Dk,[C-2.867]];eq=[]
  for x,y,ang,cur,rad,sup in z:
   eq.append(x[-1]-xc);ineq.extend([C-cur,C+cur,D/2-rad,y-.1*D,x[:-1]-xc,sup-.1*D])
  return np.asarray(eq),np.concatenate(ineq)
 lo=np.r_[.35,-1.3,2.0,2.86,np.tile(np.r_[np.full(k-1,-2),-12],2)];hi=np.r_[4.,-.09,4.2,12.,np.tile(np.r_[np.full(k-1,8.5),12],2)]
 fit=minimize(lambda w:w[2]*w[3]+1e-5*w[0],p,method='SLSQP',bounds=list(zip(lo,hi)),constraints=[dict(type='eq',fun=lambda w:constraint(w)[0]),dict(type='ineq',fun=lambda w:constraint(w)[1])],options=dict(maxiter=65 if quick else 240,ftol=1e-8));row=dict(p=fit.x.tolist(),success=bool(fit.success),residual=constraint(fit.x)[0].tolist());print('axis',row['success'],row['p'][:4],flush=True);return row
def make_unit(axis,quick):
 W=axis['p'][0];g=Shoulder(axis,3,4,18,48,W=W);x=g.initial();fit=least_squares(lambda v:g.residual(v,1.),x,jac=lambda v:g.residual(v,1.,True),max_nfev=8 if quick else 30,ftol=1e-11,gtol=1e-10,xtol=1e-11);x=fit.x;stages=[]
 for j,m,nt,nq,weights,budget,steps in [(3,4,20,48,[.03,.10,.25],9.85,25),(4,7,30,64,[.35,.75,1.5],9.60,27),(4,7,40,80,[.85,2.5],9.48,28)]:
  if quick:nt=16;nq=32;steps=5;weights=weights[-1:]
  new=Controlled(axis,j,m,nt,nq,W=W);new.periodic=False;new.periodic_reg=0.;x=lift(g,x,new);g=new
  for cw in weights:
   g.controls=[3.24,budget/3.24,cw,3.,.8,1.5];sol=least_squares(lambda y:g.residual(y,.02),x,jac=lambda y:g.residual(y,.02,True),max_nfev=steps,ftol=1e-11,gtol=1e-10,xtol=1e-11);x=sol.x
  st=dict(J=j,M=m,W=W,p=x.tolist());stages.append(st);print('unit',j,m,curv(g,x)['gram'],flush=True)
 return stages
def fixed_unit(axis,rec,n,t,tau):
 g=Shoulder(axis,rec['J'],rec['M'],len(t)-1,n,W=rec['W'],times=t,offset=-tau);z=g.calc(rec['p']);a=z['S']*g.W;b=z['T']*z['r'][:,None,None];v=np.array([inner(a,a),inner(a,b),inner(b,b)]);return .5*np.mean(v,axis=2,keepdims=True)+.25*(v+np.roll(v,-n//4,axis=2))
def phase(axis,unit,frac,quick):
 J,M,nt,n,weights,steps={0.:(4,6,25,48,[.18,.62],32),.25:(4,6,24,40,[.14,.48],27),.5:(5,8,40,56,[.1,.5,1.3],38)}[frac]
 if quick:J,M,nt,n,weights,steps=3,4,16,32,[.3],6
 W=unit['W'];tau=frac*np.pi/2;ap=A0+np.sin(2*tau)**2/4096;full=(frac==.25);g=C4(ap,W,J,M,nt,n,None,fullmode=full);start=Shoulder(axis,unit['J'],unit['M'],nt,n,a=ap,W=W,times=g.t).calc(unit['p'])['X'];p0=g.fitworld(1,start);u0=g.fitworld(-1,start);goal=3.22 if frac==.5 else 3.20;fit=Joint(g,p0,u0,goal,9.70);fit.sign_weight=.1;fit.cap=spindle(ap,np.linspace(0,R,24)[:,None],fit.g.q[None,:]);fit.gref=fixed_unit(axis,unit,n,g.t,tau)[:,:,fit.idx];p=fit.p0
 for w in weights:
  fit.weights=(3.,1.05,w,0.);sol=least_squares(lambda x:fit.eval(x),p,jac=lambda x:fit.eval(x,True),method='lm',max_nfev=steps,ftol=1e-10,xtol=1e-10,gtol=1e-10);p=sol.x
 s=len(p0);print('phase fit',frac,len(p),flush=True);return dict(J=J,M=M,W=W,a=ap,full=full,p=p[:s].tolist(),u=p[s:].tolist())
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',default='spindle-clock-run');p.add_argument('--quick',action='store_true');p.add_argument('--rows',help='audit a prior runtime JSON produced by this generator');p.add_argument('--nt',type=int,default=60);p.add_argument('--nq',type=int,default=80);p.add_argument('--around',type=int,default=16);p.add_argument('--steps',type=int,default=8);p.add_argument('--phase',type=float,default=.25);p.add_argument('--rings',type=int,default=32);p.add_argument('--obj',default='frame.obj');args=p.parse_args();root=Path(args.output);root.mkdir(parents=True,exist_ok=True)
 if args.rows:rows=json.loads(Path(args.rows).read_text())
 else:
  axis=make_axis(args.quick);(root/'axis.json').write_text(json.dumps(axis));unit=make_unit(axis,args.quick);(root/'unit.json').write_text(json.dumps(unit));rows=[phase(axis,unit[-1],q,args.quick) for q in [0.,.25,.5]];(root/'rows.json').write_text(json.dumps(rows))
 n=args.nq
 if n%4 or n<8:raise ValueError('nq must be a multiple of four and at least eight')
 t=np.linspace(0,1,args.nt+1);q=2*np.pi*np.arange(n)/n;g=average(rows,n,t,args.steps);out=[]
 for i in range(args.around+1):
  tau=np.pi/2*i/args.around;v=measure(at(rows,n,t,tau,tau),g,A0+np.sin(2*tau)**2/4096,q+tau);v['phase']=i/args.around;out.append(v)
 D0=out[0]['D']
 for v in out:v['CD0']=v['C']*D0
 ans=dict(quick=args.quick,phases=out,max_gram=max(v['gram'] for v in out),max_D=max(v['D'] for v in out),initial_centered_proxy=D0,max_CD0=max(v['CD0'] for v in out),max_phase_CD=max(v['CD'] for v in out),min_shoulder_support=min(v['shoulderSupport'] for v in out),start_quarter_mark=out[0]['mark'])
 if args.obj:ans['mesh_VF']=mesh(rows,root/args.obj,args.phase*np.pi/2,args.rings,n)
 (root/'receipt.json').write_text(json.dumps(ans,indent=2)+'\n');print('summary',json.dumps({k:v for k,v in ans.items() if k!='phases'}),flush=True)
if __name__=='__main__':main()
