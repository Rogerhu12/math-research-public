"""Three independent Cartesian position fields on an alternating sphere.
Tests at finite resolution only. Arguments reference_index marked_latitude radial_order even_mode_count.
"""
import sys, hashlib, json, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve
from math import pi
start=time.monotonic()
def log(tag,**kw):
 print(sys.argv[1],tag,json.dumps(kw,separators=(',',':')),flush=True)

REFS=[[0.085176241,0.471167933,-0.302285593,-0.031568479,0.067113319,-0.023831492,-0.005226514,-0.034339333,-0.028411453],[0.046396785,0.506034582,-0.155318971,-0.11243046,0.05372148,-0.001669727,-0.000329692,0.009154871,-0.005262072],[0.063579421,0.450208802,-0.253290579,-0.110013725,0.087797613,0.000678975,0.00245374,0.000022211,-0.01947486],[0.31987047,0.421539145,-0.299416555,-0.014746222,0.066754286,-0.025400786,0.001218146,-0.009614125,-0.009864297],[0.048871177,0.497899178,-0.142489925,-0.100297504,0.04487368,0.018960722,-0.055802028,-0.054382046,-0.00303344],[0.051146648,0.452507289,-0.230131107,-0.11868533,0.088669158,-0.002106448,0.000961574,0.013075423,-0.001589019],[0.088039969,0.454407564,-0.3123267,0.029824113,0.072338215,-0.062663286,-0.006385951,-0.004426797,-0.011337792],[0.077549578,0.473835753,-0.289475476,-0.018766685,0.0946517,0.005421387,-0.003054617,-0.018951907,-0.010640103]]

def basis(n,m,t,q):
 # Coordinates, t, q, tt, tq, qq. Only the last column is affine.
 dim=3*n*(m+1)+1
 M=np.zeros((6,3,len(t),len(q),dim+1))
 def put(field,idx,harm,p,r,j,coeff=1.):
  s=np.sin(t); c=np.cos(t)
  def power(p,r):return s**max(p,0)*c**max(r,0)
  a=power(p,r)
  au=p*power(p-1,r+1)-r*power(p+1,r-1)
  auu=p*(p-1)*power(p-2,r+2)+r*(r-1)*power(p+2,r-2)-(2*p*r+r+p)*a
  f=np.cos(2*j*t); g=-2*j*np.sin(2*j*t)
  h=np.cos(harm*q);dh=-harm*np.sin(harm*q)
  if field==1:h=np.sin(harm*q);dh=harm*np.cos(harm*q)
  X=a*f; Y=au*f+a*g; Z=auu*f+2*au*g-4*j*j*X
  for k,(y,z) in enumerate(((X,h),(Y,h),(X,dh),(Z,h),(Y,dh),(X,-harm*harm*h))):
   M[k,field,:,:,idx]+=coeff*y[:,None]*z[None,:]
 put(0,-1,1,1,0,0);put(1,-1,1,1,0,0)
 put(2,-2,0,0,1,0)
 B=n*(m+1)
 for i in range(m+1):
  for j in range(n):
   put(0,i*n+j,2*i+1,3,0,j)
   put(1,i*n+j,2*i+1,3,0,j,(-1.)**i)
   put(0,B+i*n+j,2*i+1,3,1,j)
   put(1,B+i*n+j,2*i+1,3,1,j,-(-1.)**i)
   put(2,2*B+i*n+j,2*i,2 if i<=1 else 4,1-i%2,j)
 return M

def seed(b,e,n,m):
 # Resonance for the physical mode-two radial displacement.
 ref=REFS[int(b)-1]
 freq=2*np.arange(2,10)
 tail=ref[1:]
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
  return sol if full else sol.y[2,-1]
 d=brentq(shoot,ref[0]-1.e-6,ref[0]+1.e-6,xtol=1.e-13)
 sol=shoot(d,True)
 R,H,ut,wt=sol.y[:,-1]
 B=n*(m+1)
 init=np.zeros(3*B+1)
 init[-1]=H
 def load(g):
  tt=g.t
  r,h,u,w=sol.sol(tt)
  a=tt+d*np.sin(2*tt)+np.sin(tt[:,None]*freq)@tail
  k=1+2*d*np.cos(2*tt)+np.cos(tt[:,None]*freq)@(freq*tail)
  c=np.cos(a);s=np.sin(a)
  f=(4*w-3*c/s*u)/r
  fp=3*k*u/(r*s*s)
  v=np.sin(tt);o=np.cos(tt)
  base=np.zeros(g.M.shape[:-1]);mode=base.copy()
  def put(out,index,y,dy,ddy,m,fac=1.):
   q=g.q
   if index==1:Q=np.sin(m*q);dQ=m*np.cos(m*q)
   else:Q=np.cos(m*q);dQ=-m*np.sin(m*q)
   for j,(a,b) in enumerate(((y,Q),(dy,Q),(y,dQ),(ddy,Q),(dy,dQ),(y,-m*m*Q))):
    out[j,index]+=fac*a[:,None]*b[None,:]
  for i in range(2):
   put(base,i,r,c,-s*k,1)
   put(mode,i,u,s*f,c*k*f+s*fp,1,.75 if i==0 else -.75)
   put(mode,i,u,s*f,c*k*f+s*fp,3,.25)
  put(base,2,H-h-H*o,-s+H*v,-c*k+H*o,0)
  put(mode,2,w,c*f,-s*k*f+c*fp,2)
  g.base=base;g.linear=mode;g.radius=np.sqrt((r*r+(H-h)**2).max())
  g.polar=1+2*d+np.dot(freq,tail)
  g.ref_r=r[:,None,None]
  g.height=H
  g.set_amplitude(0.)
 log("SEED",b=b,e=e,d=d,n=n,m=m,R=R,H=H,u=ut,w=wt)
 return init,load

def integ(N):
 # DCT-I interpolant integrated from zero, omitting its mean.
 q=np.arange(N+1)*pi/(2*N)
 k=2*np.arange(1,N+1)
 kos=np.cos(q[:,None]*k)
 w=np.ones(N+1)/N; w[[0,-1]]*=.5
 I=np.sin(q[:,None]*k)/k
 I[:,-1]*=.5
 return q,w,(I@(2*kos.T))*w


def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def curvature(v):
 X,T,Q,TT,TQ,QQ=v
 E,F,G=dot(T,T),dot(T,Q),dot(Q,Q)
 N=cross(T,Q)
 D=dot(N,N)
 N=N/np.sqrt(D)
 a=-dot(TT,N);b=-dot(TQ,N);c=-dot(QQ,N)
 h=(a*G+c*E-2*b*F)/D
 K=(a*c-b*b)/D
 d=np.sqrt(h*h-4*K+1.e-12)
 return (h+d)/2,(h-d)/2
class Grid:
 def __init__(self,n,m,nt,nq):
  self.t=np.arange(1,nt+1)*pi/(2*nt)
  self.q,self.w,self.I=integ(nq)
  self.M=basis(n,m,self.t,self.q)
  self.n,self.m=n,m
  self.scale=np.tile((1+np.arange(n)**2)/6,(3,m+1,1))
  self.scale=self.scale+.3*np.arange(m+1)[None,:,None]**2
  self.scale=np.r_[self.scale.ravel(),.05]
  self.samples=nt*(nq+1)
 def set_amplitude(self,eta):
  self.eta=eta
  self.M[...,-1]=self.base+eta*self.linear
 def aim(self,e):
  self.line=np.argmin(np.abs(self.t-e))
  X=self.linear[0,:,self.line]
  v=np.array([X[0,0]-X[1,-1], X[2,0]-X[2,-1]])
  self.axis=v/np.linalg.norm(v)
  return np.linalg.norm(v)
 def diff(self,X):
  i=self.line
  return (X[0,i,0]-X[1,i,-1])*self.axis[0]+(X[2,i,0]-X[2,i,-1])*self.axis[1]
 def at(self,x):return (self.M@np.r_[x,1.])[...,None]
 def pde(self,v):
  X,T,Q,TT,TQ,QQ=v
  F=dot(T,Q)
  L=np.sqrt(dot(Q,Q)); Lt=dot(Q,TQ)/L
  s=F/L
  A=dot(T,T)-s*s
  U=((self.w@Lt)/(self.w@L))[:,None,:]
  W=self.I@(Lt-L*U)-s
  N=cross(T,Q)
  sint=np.sin(self.t)[:,None,None]
  J=dot(X,N)/sint
  rr=dot(X,X)
  i,j=np.unravel_index(rr[:,:,0].argmax(),rr.shape[:2])
  return A,W,L,Lt,U,s,J,N,i,j,np.sqrt(rr[i,j,0])
 def calc(self,x):
  v=self.at(x)
  X=v[0];r0=X[0,-1,0,0];r1=X[1,-1,-1,0]
  A,W,L,Lt,U,s,J,N,i,j,R=self.pde(v)
  k,l=curvature(v);R=max(R,x[-1])
  d=A+W*W-1
  err=.5*(np.abs(d)+np.hypot(d,2*W))
  u=np.unravel_index(err.argmax(),err.shape)
  f=np.maximum(k,-l)
  p=np.unravel_index(f.argmax(),f.shape)
  a,b=X[0,:,0,0],X[1,:,-1,0]
  dz=(X[2,:,0,0]-X[2,:,-1,0])**2
  L0=(a-b)**2;C=a*b+dz*.5;H2=2*x[-1]**2
  B1=L0+np.minimum(2*a*b,dz)
  B2=np.maximum(L0,H2*(L0+2*C)/(H2+C))
  mark=np.sqrt(max(0.,min(B1.max(),B2.max())))
  pole=self.polar+x[-1]-self.height-2*(x[2*(self.m+1)*self.n:2*(self.m+1)*self.n+self.n].sum())
  anis=2*abs(self.eta+x[2*(self.m+1)*self.n+self.n:2*(self.m+1)*self.n+2*self.n].sum())
  G=L**2
  P=np.sqrt((self.w@G)[:,None,:])
  E=dot(v[1],v[1])-1;F=dot(v[1],v[2])/P;G=G/P**2-1
  rho=np.max(.5*(np.abs(E+G)+np.hypot(E-G,2*F)))
  return dict(direct=1.e6*rho,R=R,H=x[-1],mean=pole,anis=anis,mark=mark/(2*R),where=self.t[np.argmax(B1)],ppm=1.e6*err.max(),
              rms=1.e6*np.sqrt(np.mean(d*d+2*W*W)),focal=f.max()*R/5,
              support=J.min(),minL=(L[:,:,0]/np.sin(self.t)[:,None]).min(),
              peak=[self.t[u[0]],self.q[u[1]]],at=[self.t[p[0]],self.q[p[1]]])
 def residual(self,x,target,mu,x0,curv,full=False):
  v=self.at(x)
  A,W,L,Lt,U,s,J,N,i,j,R=self.pde(v)
  X,T,Q,TT,TQ,QQ=v
  k,l=curvature(v)
  sint=np.sin(self.t)[:,None,None]
  pole=x[-1]>R
  if pole:R=x[-1]
  sh=np.sqrt(self.samples)
  reg=mu*sh*self.scale
  macro=self.diff(X)[0]-2*target*R
  G=L**2
  denom=self.ref_r
  parts=[dot(T,T)-1,np.sqrt(2)*dot(T,Q)/denom,(G-(self.w@G)[:,None,:])/denom**2]
  rows=[]
  if full:
   M=self.M[...,:-1]
   dX,dT,dQ,dTT,dTQ,dQQ=M
   dR=dot(X[:,i,j],dX[:,i,j])/R
   if pole:dR=np.r_[np.zeros(len(x)-1),1.]
   dL=dot(Q,dQ)/L
   dG=2*L*dL
   dF=dot(T,dQ)+dot(Q,dT)
   rows=[2*dot(T,dT),np.sqrt(2)*dF/denom,(dG-(self.w@dG)[:,None,:])/denom**2]
   dmacro=self.diff(dX)-2*target*dR
  for sign,f in [(1,k),(-1,l)]:
   mask=sign*f[:,:,0]*R/5>.974
   if mask.any():
    parts.append(curv*(sign*R*f[mask]/5-.974))
    if full:
     z=v[:,:,mask]+1.e-24j*M[:,:,mask]
     df=curvature(z)[int(sign<0)].imag/1.e-24
     rows.append(curv*sign/5*(f[mask]*dR+R*df))
  mask=J[:,:,0]<.035
  if mask.any():
   parts.append(curv*(.035-J[mask]))
   if full:
    dJ=(dot(N,dX)+dot(cross(Q,X),dT)+dot(cross(X,T),dQ))/sint
    rows.append(-curv*dJ[mask])
  mask=(L/sint)[:,:,0]<.26
  if mask.any():
   parts.append(curv*(.26-(L/sint)[mask]))
   if full:rows.append(-curv*(dL/sint)[mask])
  f=np.concatenate([v.ravel() for v in parts]+[np.array([2*sh*macro]),reg*(x-x0)])
  if not full:return f
  return f,np.vstack([v.reshape(-1,len(x)) for v in rows]+[2*sh*dmacro,np.diag(reg)])
 def run(self,x,x0,target,mu,curv,steps):
  damp=1.e-5
  for it in range(steps):
   f,J=self.residual(x,target,mu,x0,curv,True)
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
 init,load=seed(b,e,n,m)
 g=Grid(n,m,2*n,2*m+2)
 check=Grid(n,m,3*n+1,4*m+3)
 load(g);load(check)
 u0=g.aim(e)
 log('AIM',gain=u0,t=g.t[g.line],x=g.axis[0],z=g.axis[1])
 x=init.copy()
 g.set_amplitude(.05/u0)
 y=init.copy()
 test=np.cos(np.arange(len(x)))
 f,J=g.residual(y,.02,1.e-5,init,.2,True)
 h=1.e-7
 def q(t):return g.residual(y+t*test,.02,1.e-5,init,.2)
 diff=(q(h)-q(-h))/(2*h)
 log('CHECK',rel=np.linalg.norm(diff-J@test)/np.linalg.norm(diff),seed=check.calc(init))
 last=0;sec=np.zeros_like(x)
 sha=hashlib.sha256()
 for target in [.008,.02,.04,.065,.09,.115,.14,.17,.205,.24,.27,.302]:
  eta=target*2*g.radius/u0
  g.set_amplitude(eta);check.set_amplitude(eta)
  xprev=x
  x=g.run(x+(target-last)*sec,init,target,1.e-5,.32,18)
  x=g.run(x,init,target,2.e-7,.35,20)
  delta=(x-xprev)/(target-last)
  sec=.85*delta+.15*sec
  last=target
  coarse=g.calc(x);fine=check.calc(x)
  sha.update(x.astype('<f8').tobytes())
  log('STEP',goal=target,work_direct=coarse['direct'],fit=coarse['ppm'],fitfocus=coarse['focal'],time=time.monotonic()-start,**fine)
  if fine['support']<-.1 or fine['minL']<.025 or fine['focal']>10:break
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
if __name__=="__main__":
 run(float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
