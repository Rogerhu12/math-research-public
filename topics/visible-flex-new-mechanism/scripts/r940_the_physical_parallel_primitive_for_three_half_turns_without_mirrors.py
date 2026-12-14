"""Two physical position fields with three half turns, without any mirror requirement.
Tests at finite resolution only. Arguments b diagonal_height radial_order even_mode_count.
"""
import sys, hashlib, json, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve
from math import pi
start=time.monotonic()
SHEAR=float(sys.argv[2])

def log(tag,**kw):
 print(sys.argv[2],tag,json.dumps(kw,separators=(',',':')),flush=True)
def basis(n,m,t,q):
 # Trigonometric radial products and derivatives. Last slot is affine.
 nr=2*n*(2*m+1)+1
 out=np.zeros((12,len(t),len(q),nr+1))
 def put(field,idx,harm,p,r,j,coeff=1.):
  # rho or z, s^p c^r cos(2jt) cos(2 harmonic q)
  s=np.sin(t); c=np.cos(t)
  def power(p,r):return s**max(p,0)*c**max(r,0)
  a=power(p,r); au=p*power(p-1,r+1)-r*power(p+1,r-1)
  auu=p*(p-1)*power(p-2,r+2)+r*(r-1)*power(p+2,r-2)-(2*p*r+r+p)*a
  f=np.cos(2*j*t); g=-2*j*np.sin(2*j*t)
  h=np.cos(2*harm*q); dh=-2*harm*np.sin(2*harm*q)
  if harm<0:h,dh=np.sin(-2*harm*q),-2*harm*np.cos(2*harm*q)
  X=a*f; Y=au*f+a*g; Z=auu*f+2*au*g-4*j*j*X
  for k,(y,z) in enumerate(((X,h),(Y,h),(Z,h),(X,dh),(X,-4*harm*harm*h),(Y,dh))):
   out[6*field+k,:,:,idx]+=coeff*y[:,None]*z[None,:]
 put(0,-1,0,1,0,0);put(1,-1,0,2,1,0);put(1,-2,0,0,3,0)
 for i in range(m+1):
  for j in range(n):
   put(0,i*n+j,i,3,0,j)
   put(1,(2*m+1+i)*n+j,i,2 if i<=1 else 4,1,j)
   if i:
    put(0,(m+i)*n+j,-i,3,1,j)
    put(1,(3*m+1+i)*n+j,-i,2 if i<=1 else 4,0,j)
 return out

def seed(b,e,n,m):
 # Resonance for the physical mode-two radial displacement.
 tail=[b,.16 if b<-.3 else .06]
 freq=2*np.arange(2,2+len(tail))
 def shoot(d,full=False):
  eps=2.e-5
  def rhs(t,y):
   R,z,u,w=y
   a=t+d*np.sin(2*t)+np.dot(tail,np.sin(freq*t))
   c=np.cos(a);s=np.sin(a)
   f=(4*w-3*c/s*u)/R
   return [c,s,s*f,c*f]
  k=1+2*d+np.dot(tail,freq)
  ini=[eps-k*k*eps**3/6,k*eps**2/2,k*2./3*eps**3,eps**2]
  sol=solve_ivp(rhs,(eps,pi/2),ini,method='DOP853',rtol=1.e-12,atol=1.e-18,dense_output=full,max_step=.015)
  assert sol.success
  return sol if full else sol.y[3,-1]
 d=brentq(shoot,.03,.89,xtol=1.e-13)
 sol=shoot(d,True)
 R,H,ut,wt=sol.y[:,-1]
 t=(np.arange(n*2)+.5)*pi/(4*n)
 r,h,u,w=sol.sol(t);s=np.sin(t);c=np.cos(t)
 C=np.cos(2*t[:,None]*np.arange(n))
 inv=np.linalg.pinv(C)
 init=np.zeros(2*n*(2*m+1)+1);dir=init.copy()
 k=(2*m+1)*n;init[-1]=H
 init[:n]=inv@((r-s)/s**3)
 init[k:k+n]=inv@((H-h-s*s*c-H*c**3)/(s*s*c))
 dir[n:2*n]=inv@(u/s**3)/(2*ut)
 dir[k+n:k+2*n]=inv@(w/(s*s*c))/(2*ut)
 dir[(3*m+2)*n]=e*.5
 log("SEED",b=b,e=e,d=d,n=n,m=m,R=R,H=H,u=ut,w=wt)
 return init,dir

def integ(N):
 # Uniform angular quadrature over the half-turn and zero-mean primitive.
 N=2*((N+1)//2)
 q=np.arange(N)*pi/N
 k=2*np.arange(1,N//2)
 w=np.ones(N)/N
 I=(np.sin(q[:,None]*k)/k)@np.cos(k[:,None]*q)
 return q,w,2*(I-I.T)/N

def field(U,w,I):
 r,rt,rtt,rq,rqq,rtq,z,zt,ztt,zq,zqq,ztq=U
 E=rt**2+zt**2; F=rt*rq+zt*zq; G=r**2+rq**2+zq**2
 L=np.sqrt(G); Lt=(rt*r+rtq*rq+ztq*zq)/L
 A=E-F**2/G
 W=np.einsum('ij,tjk->tik',I,Lt-L*((w@Lt)/(w@L))[:,None,:])-F/L
 # Outward normal components in world cylindrical coordinates.
 area=np.sqrt(A*G)
 a,b,c=-zt*r/area,(zt*rq-rt*zq)/area,rt*r/area
 ll=-(a*rtt+c*ztt)
 mm=-(a*rtq+b*rt+c*ztq)
 nn=-(a*(rqq-r)+b*2*rq+c*zqq)
 T=(G*ll+E*nn-2*F*mm)/(A*G)
 K=(ll*nn-mm**2)/(A*G)
 d=np.sqrt(T*T-4*K+1.e-12)
 return A,W-W.mean(axis=1,keepdims=True),(T+d)/2,(T-d)/2,r,z,z*rt-r*zt

class Grid:
 def __init__(self,n,m,nt,nq):
  self.t=np.arange(1,nt+1)*pi/(2*nt)
  self.q,self.w,self.I=integ(nq)
  self.M=basis(n,m,self.t,self.q)
  self.n,self.m=n,m
  self.scale=np.tile((1+np.arange(n)**2)/6,(2,2*m+1,1)).reshape(2,2*m+1,n)
  self.scale=self.scale+.3*np.r_[0:m+1,1:m+1][None,:,None]**2
  self.scale=np.r_[self.scale.ravel(),.05]
  self.samples=nt*len(self.q)
  self.axis=len(self.q)//2
  self.diag=np.array([np.sin(i*pi/2) for i in range(1,m+1)])
  self.slope=np.zeros(self.M.shape[-1]-1)
  self.slope[(3*m+2)*n:(4*m+2)*n]=np.repeat(self.diag,n)*np.tile((-1.)**np.arange(n),m)
 def diff(self,r,z):return r[-1,0]-r[-1,self.axis]
 def at(self,x):
  return (self.M@np.r_[x,1.])[...,None]
 def calc(self,x):
  v=self.at(x)
  A,W,k,l,r,z,j=field(v,self.w,self.I)
  R=max(x[-1],np.sqrt((r*r+z*z).max()))
  h=np.abs(self.diff(r,z))
  d=A+W*W-1
  err=.5*(np.abs(d)+np.hypot(d,2*W))
  return dict(tilt=self.slope@x/R,R=R,H=x[-1],r0=r[-1,0,0],r1=r[-1,self.axis,0],
              waist=h[0]/(2*R),mark=h[0]/(2*R),
              ppm=1.e6*err.max(),rms=1.e6*np.sqrt(np.mean(d*d+2*W*W)),
              A=np.abs(A-1).max(),W=np.abs(W).max(),focal=max(k.max(),-l.min())*R/5,
              support=j.min(),minrho=(r[:,:,0]/np.sin(self.t)[:,None]).min())
 def residual(self,x,target,mu,x0,curv,full=False):
  v=self.at(x)
  if full: v=v+1.e-24j*self.M[:,:,:,:-1]
  A,W,k,l,r,z,j=field(v,self.w,self.I)
  radius2=r*r+z*z
  a,b=np.unravel_index(np.argmax(radius2[:,:,0].real),r.shape[:2])
  R=np.sqrt(radius2[a,b])
  if x[-1]>R[0].real:
   R=np.full_like(R,x[-1])
   if full:R[-1]+=1.e-24j
  macro=self.diff(r,z)-2*target*R
  parts=[(A-1),np.sqrt(2)*W]
  shear=self.slope@x-SHEAR*target*R
  if full:shear+=1.e-24j*self.slope
  parts.append(shear[None,:]*np.sqrt(self.samples)*.75)
  for e in (k*R/5-.974,-l*R/5-.974,.07-j,.08-r/np.sin(self.t)[:,None,None]):
   mask=e[:,:,0].real>0
   if mask.any():parts.append(curv*e[mask])
  P=np.concatenate([u.reshape(-1,u.shape[-1]) for u in parts]+[macro[None,:]*np.sqrt(self.samples)*2],axis=0)
  reg=mu*np.sqrt(self.samples)*self.scale
  f=np.r_[P[:,0].real,(x-x0)*reg]
  if full:return f,np.vstack([P.imag/1.e-24,np.diag(reg)])
  return f
 def residual_fast(self,x,target,mu,x0,curv,full=False):
  if not full:return self.residual(x,target,mu,x0,curv)
  V=self.at(x)
  A,W,k,l,r,z,j=field(V,self.w,self.I)
  r,rt,rtt,rq,rqq,rtq,z,zt,ztt,zq,zqq,ztq=V
  M=self.M[...,:-1]
  dr,drt,drtt,drq,drqq,drtq,dz,dzt,dztt,dzq,dzqq,dztq=M
  L=np.sqrt(r*r+rq*rq+zq*zq)
  F=rt*rq+zt*zq
  Lt=(r*rt+rq*rtq+zq*ztq)/L
  dL=(r*dr+rq*drq+zq*dzq)/L
  dF=rq*drt+rt*drq+zt*dzq+zq*dzt
  dLt=(rt*dr+r*drt+rq*drtq+rtq*drq+zq*dztq+ztq*dzq-Lt*dL)/L
  dsig=(dF-F/L*dL)/L
  dA=2*(rt*drt+zt*dzt-F/L*dsig)
  V1=dLt-((self.w@Lt)/(self.w@L))[:,None,:]*dL
  dW=self.I@(V1-L*((self.w@V1)/(self.w@L))[:,None,:])-dsig
  dW=dW-dW.mean(axis=1,keepdims=True)
  radius2=r*r+z*z
  a,b=np.unravel_index(np.argmax(radius2[:,:,0]),r.shape[:2])
  R=np.sqrt(radius2[a,b,0])
  dR=(r[a,b]*dr[a,b]+z[a,b]*dz[a,b])/R
  if x[-1]>R:
   R=x[-1];dR=np.zeros(len(x));dR[-1]=1
  dmacro=self.diff(dr,dz)-2*target*dR
  parts=[dA.reshape(-1,len(x)),np.sqrt(2)*dW.reshape(-1,len(x)),(self.slope-SHEAR*target*dR)[None,:]*np.sqrt(self.samples)*.75]
  for sign,kap in [(1,k),(-1,l)]:
   mask=(sign*kap[:,:,0]*R/5>.974)
   if not mask.any():continue
   U=V[:,mask]+1.e-24j*M[:,mask]
   r0,rt0,rtt0,rq0,rqq0,rtq0,z0,zt0,ztt0,zq0,zqq0,ztq0=U
   E=rt0**2+zt0**2; F=rt0*rq0+zt0*zq0; G=r0**2+rq0**2+zq0**2
   area=np.sqrt(E*G-F*F)
   a,b,c=-zt0*r0/area,(zt0*rq0-rt0*zq0)/area,rt0*r0/area
   ll=-(a*rtt0+c*ztt0);mm=-(a*rtq0+b*rt0+c*ztq0)
   nn=-(a*(rqq0-r0)+b*2*rq0+c*zqq0)
   T=(G*ll+E*nn-2*F*mm)/area**2;K=(ll*nn-mm**2)/area**2
   dcurv=(T+sign*np.sqrt(T*T-4*K+1.e-12)).imag/(2.e-24)
   parts.append(curv*sign/5*(dR*kap[mask]+R*dcurv))
  mask=(j[:,:,0]<.07)
  if mask.any():parts.append(curv*((r[mask]*dzt[mask]+zt[mask]*dr[mask])-(z[mask]*drt[mask]+rt[mask]*dz[mask])))
  sin=np.sin(self.t)[:,None,None]
  mask=(r[:,:,0]<.08*sin[:,:,0])
  if mask.any():parts.append(-curv*(dr/sin)[mask])
  parts.extend([dmacro[None,:]*np.sqrt(self.samples)*2,np.diag(mu*np.sqrt(self.samples)*self.scale)])
  return self.residual(x,target,mu,x0,curv),np.vstack(parts)
 def run(self,x,x0,target,mu,curv,steps):
  damp=1.e-5
  for it in range(steps):
   f,J=self.residual_fast(x,target,mu,x0,curv,True)
   A=J.T@J; g=J.T@f
   old=f@f
   diag=np.maximum(np.diag(A),1.e-3)
   while damp<1.e7:
    dx=solve(A+np.diag(damp*diag),-g,assume_a='pos')
    new=x+dx
    v=self.residual(new,target,mu,x0,curv)
    err=v@v
    if err<old:
     quality=(old-err)/max(1.e-35,-dx@(g-damp*diag*dx))
     damp=max(1.e-15,damp*(.25 if quality>.75 else 1 if quality>.25 else 3))
     x=new
     break
    damp*=6
   if damp>=1.e7 or old-err<old*1.e-9 or np.linalg.norm(dx)<1.e-13:break
  return x

def run(b,e,n,m):
 init,direction=seed(b,e,n,m)
 g=Grid(n,m,n+max(3,n//3),3*m+4)
 check=Grid(n,m,3*n+1,8*m+4)
 u0=1
 x=init.copy()
 y=init+.05*direction/u0
 test=np.cos(np.arange(len(x)))
 f,J=g.residual_fast(y,.02,1.e-5,init,.2,True)
 h=1.e-6
 def q(t):return g.residual(y+t*test,.02,1.e-5,init,.2)
 diff=(q(h)-q(-h))/(2*h)
 log('CHECK',rel=np.linalg.norm(diff-J@test)/np.linalg.norm(diff),seed=check.calc(init))
 last=0;sec=direction*2*init[-1]/u0
 sha=hashlib.sha256()
 for target in [.008,.02,.04,.065,.09,.115,.14,.165,.19,.215,.24,.265,.285,.302]:
  xprev=x
  x=g.run(x+(target-last)*sec,init,target,5.e-6,.4,24)
  x=g.run(x,init,target,3.e-8,.45,22)
  delta=(x-xprev)/(target-last)
  sec=.85*delta+.15*sec
  last=target
  coarse=g.calc(x);fine=check.calc(x)
  sha.update(x.astype('<f8').tobytes())
  log('STEP',goal=target,fit=coarse['ppm'],fitfocus=coarse['focal'],time=time.monotonic()-start,**fine)
  if fine['support']<-.15 or fine['minrho']<0:break
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
if __name__=="__main__":
 run(float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
