"""Unit angular tangents, a single prescribed physical angular speed throughout time,
free meridian speed and shear of the central physical pose. Numerical experiments.
"""
import sys,time,hashlib,json
import numpy as np
from math import pi
from scipy.linalg import solve
from scipy.integrate import cumulative_trapezoid
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)
def radial(t,order,p,odd=0):
 m=2*np.arange(order)+odd
 s=np.sin(t)[:,None];c=np.cos(t)[:,None]
 f=np.cos(np.outer(t,m));fp=-np.sin(np.outer(t,m))*m
 a=s**p;d=p*s**max(0,p-1)*c
 dd=p*(p-1)*s**max(0,p-2)*c*c-p*a
 return [a*f,a*fp+d*f,dd*f+2*d*fp-a*f*m*m]
def dot(a,b):return np.sum(a*b,axis=-1)
def mul(a,b):return a[...,None]*b



def seed(t,k,T):
 # Negative k^2 block from the waist, regular elliptic cap.
 q=k*np.tan(2*T)
 x=np.linspace(0,T/k,900,endpoint=False)
 f=np.cos(k*x);p=-k*np.sin(k*x)
 u=np.cos(2*k*x);v=-k*np.sin(2*k*x)
 y=np.linspace(0,14,7001)
 f=np.r_[f,np.cos(T)*np.cosh(y)-k*np.sin(T)/q*np.sinh(y)]
 p=np.r_[p,q*np.cos(T)*np.sinh(y)-k*np.sin(T)*np.cosh(y)]
 u=np.r_[u,np.cos(2*T)*np.exp(-2*y)]
 v=np.r_[v,-q*np.cos(2*T)*np.exp(-2*y)]
 x=np.r_[x,T/k+y/q]
 r=1/f;z=cumulative_trapezoid(r*r,x,initial=0.)
 arc=cumulative_trapezoid(np.hypot(1.,p)*r*r,x,initial=0.)
 tau=pi/2*(1-arc/arc[-1])
 sample=lambda y:np.interp(t,tau[::-1],y[::-1])
 h=p*u*r/3-v/6
 return tuple(sample(y) for y in (r,z,u*.5,-2*h/r))

def cos2factor(t,data):
 f,d,g=data;c=np.cos(t)[:,None];s=np.sin(t)[:,None]
 return c*c*f,c*c*d-2*c*s*f,c*c*g-4*c*s*d+2*(s*s-c*c)*f

class Grid:
 def __init__(self,m,J,K,n,M,T,locked):
  self.m=m;self.J=J;self.K=K;self.n=n;self.M=M;self.T=T;self.locked=locked
  t=self.t=np.arange(1,n+1)*(.5*pi/n)
  q=self.q=np.arange(M+1)*(pi/2/M)
  self.sin=radial(t,1,1)
  self.sin_squared=[v[:,0] for v in radial(t,1,2)]
  self.P=radial(t,m,1)
  self.Z=radial(t,m,0,1)
  self.R=radial(t,m,2)
  self.L=radial(t,m,1,1)
  self.S=radial(t,m,3,1)
  if locked:
   self.P=cos2factor(t,self.P)
   self.R=cos2factor(t,self.R)
  k=2*np.arange(1,J+1)[:,None]
  self.sa=np.sin(k*q);self.da=k*np.cos(k*q)
  self.sh=np.cos(4*np.arange(1,1+J//2)[:,None]*q)
  self.tau=np.sin(np.arange(T+1)*pi/(2*T))
  even=np.cos(2*np.arange(K)[:,None]*np.arccos(self.tau))
  odd=np.cos((2*np.arange(K)[:,None]+1)*np.arccos(self.tau))
  odd[:,0]=0.
  a=np.stack([even]+[odd if i%2==0 else even for i in range(J)]*2)
  self.time=a
  k=2*np.arange(1,M)[:,None]
  o=(2*np.arange(M)+1)[:,None]
  wt=np.full(M+1,2/M);wt[[0,-1]]*=.5
  self.ix=-(np.sin(o*q)*wt).T@(np.cos(o*q)/o)
  self.iy=(np.cos(o*q)*wt).T@(np.sin(o*q)/o)
  self.iz=-(np.sin(k*q)*wt).T@(np.cos(k*q)/k)
  self.waist=np.zeros((1+T,J))
  b=1.e-9*np.array([1286194120,724720778,250035300,37422756,-1760711,13836,-1126132,-1045207])
  for i,v in enumerate(b[:J]):self.waist[:,i]=v/(2*i+2)*(self.tau if i%2==0 else 1.)
  self.C=5*.70489425
 def seed(self,k,T):
  m,J,K=self.m,self.J,self.K
  t=np.pi*(np.arange(8*m)+.5)/(16*m)
  R,H,u,w=seed(t,k,T)
  scale=(self.C if self.locked else 4.55/np.max(np.hypot(R,H)))
  R*=scale;H*=scale
  s=np.sin(t)
  # Subtract the constant radius at the equator before fitting.
  fit=lambda p,v,q=0:np.linalg.lstsq(radial(t,m,p,q)[0],v,rcond=1.e-11)[0]
  y=np.zeros((1+J//2,m));x=np.zeros((1+2*J,K,m))
  if self.locked:
   y[0]=np.linalg.lstsq(cos2factor(t,radial(t,m,1))[0],R-self.C*s,rcond=1.e-11)[0]
  else:
   y[0]=fit(1,R);x[1,0]=fit(2,u*.10)
  x[0,0]=fit(0,H,1);x[1+J,0]=fit(1,w*.1,1)
  return np.r_[y.ravel(),x.ravel()]
 def evaluate(self,X,target,detail=False):
  m,J,K,n,M,T=self.m,self.J,self.K,self.n,self.M,self.T
  X=np.atleast_2d(X)
  count=X.shape[0];base=(1+J//2)*m
  y=X[:,:base].reshape(count,1+J//2,m)
  c=X[:,base:].reshape(count,1+2*J,K,m)
  x=np.einsum('bjkm,jks->bsjm',c,self.time)
  x=x.reshape(count*(1+T),1+2*J,m)
  P,Pt,Ptt=[(y[:,0]@A.T)[:,:,None] for A in self.P]
  if self.locked:
   for i,v in enumerate((P,Pt,Ptt)):v+=self.C*self.sin[i][None,:,:]
  # The angular speed W is the same at every time and in both orientations.
  a,b,d=[(A@y[:,1:,:].transpose(0,2,1))@self.sh for A in self.R]
  exp=np.exp(a)
  W=exp*P;Wt=exp*(Pt+P*b);Wtt=exp*(Ptt+2*Pt*b+P*(d+b*b))
  W,Wt,Wtt=[np.repeat(v,1+T,axis=0) for v in (W,Wt,Wtt)]
  H,Ht,Htt=[(x[:,0]@A.T)[:,:,None] for A in self.Z]
  def angles(k,spatial=False):
   u=self.R[k]@x[:,1:1+J,:].transpose(0,2,1)
   v=self.S[k]@x[:,1+J:,:].transpose(0,2,1)
   v[:,:,0]=x[:,1+J]@self.L[k].T
   if self.locked:
    # The prescribed signed waist, linearly ramped for continuation.
    y0=self.waist[None,:,:]*np.power(target/3.039,1+np.arange(J)%2)
    u+=self.sin_squared[k][None,:,None]*np.tile(y0,(count,1,1)).reshape(-1,1,J)
   if spatial:return u@self.sa,v@self.sa,u@self.da,v@self.da
   return u@self.sa,v@self.sa
  eta,beta,eu,bu=angles(0,True)
  et,bt=angles(1);ett,btt=angles(2)
  phi=self.q+eta;pu=1+eu
  cv=np.cos(phi);sv=np.sin(phi)
  cb=np.cos(beta);sb=np.sin(beta)
  a=np.stack((-sv,cv,np.zeros_like(sv)),axis=-1)
  d=np.stack((-cv,-sv,np.zeros_like(sv)),axis=-1)
  e=mul(cb,a);e[...,2]=sb
  B=mul(-sb,a);B[...,2]=cb
  etan=mul(cb*et,d)+mul(bt,B)
  eu=mul(cb*pu,d)+mul(bu,B)
  ettan=mul(cb*ett-2*sb*et*bt,d)+mul(btt,B)-mul(cb*et*et,a)-mul(bt*bt,e)
  def integrate(y):
   return np.stack([y[...,0]@self.ix,y[...,1]@self.iy,y[...,2]@self.iz],axis=-1)
  X=integrate(mul(W,e));X[...,2]+=H
  Xt=integrate(mul(Wt,e)+mul(W,etan));Xt[...,2]+=Ht
  Xtt=integrate(mul(Wtt,e)+mul(2*Wt,etan)+mul(W,ettan));Xtt[...,2]+=Htt
  G=dot(Xt,Xt);h=dot(Xt,e);norm=np.sqrt((G-h*h).clip(.0001))
  N=mul(1/norm,np.cross(Xt,e))
  l=-dot(N,eu)/W.clip(.002);m0=-dot(N,etan);n0=-dot(N,Xtt)
  mix=(m0-h*l)/norm
  mer=(n0-2*h*m0+h*h*l)/(norm*norm)
  spec=.5*(np.abs(mer+l)+np.hypot(mer-l,2*mix))
  support=dot(X,N);center=X-N;rad=np.sqrt(dot(center,center))
  poles=x[:,0].sum(axis=1)
  p0=np.repeat(y[:,0].sum(axis=1)+(self.C if self.locked else 0.),1+T)
  polepeak=(np.abs((-x[:,0]*(2*np.arange(m)+1)**2).sum(axis=1))+np.abs(x[:,1+J].sum(axis=1))*np.abs(p0))/(p0*p0).clip(.1)
  G=G.reshape(count,T+1,n,M+1)
  h=h.reshape(count,T+1,n,M+1)
  h0=h[:,:1];G0=G[:,:1];f0=(G0-h0*h0).clip(.001)
  # Relative Gram difference in orthonormal coordinates of the middle pose.
  aa=(G-G0-2*h0*(h-h0))/f0;z2=(h-h0)/np.sqrt(f0)
  gap=(X[:,-1,0,0]-X[:,-1,-1,1]).reshape(count,1+T)
  err=[]
  def add(value,weight):err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*(M+1)*(1+T))
  add(aa,5*fac);add(z2,8*fac)
  if not self.locked:
   add(gap[:,-1]-target,2.5)
   add(gap-target*self.tau,.035/np.sqrt(T))
  hinge(spec-.992,6*fac);hinge(rad-3.985,8*fac)
  hinge(.07-support,1*fac);hinge(polepeak-.992,1.5/np.sqrt(T+1))
  hinge(np.abs(N)-X,2.*fac)
  hinge(.3-norm,2*fac)
  hinge(.45-W/np.sin(self.t)[None,:,None],3*fac)
  hinge(np.abs(poles)-4.975,1.);hinge(.3-p0,2.)
  add(c*(2*np.arange(m))**2,1.5e-6);add(y*(2*np.arange(m))**2,1.5e-6)
  vec=np.hstack(err)
  if not detail:return vec
  ppm=5.e5*(np.abs(aa[0])+np.hypot(aa[0],2*z2[0]))
  size=np.sqrt(dot(X,X)).max(axis=(1,2))
  obs=dict(gap=gap[0,-1],interim=gap[0,T//2],poles=[poles[0],poles[-1]],
           peak=max(spec.max(),polepeak.max()),center=rad.max(),support=support.min(),
           chart=[W.min(),norm.min(),p0.min(),pu.min()],reflection=(np.abs(N)-X).max(),
           ppm=ppm.max(),edgeppm=ppm[-1].max(),amplitude=gap[0,-1]/(2*size[-1]))
  return vec,obs
def solve_path(g,check,x,steps):
 mu=.01
 for target in [.15,.45,.85,1.25,1.65,2.05,2.45,2.75,2.94,3.039]:
  accepted=0
  for i in range(steps):
   h=5.e-8
   batch=np.vstack((x,x+np.eye(len(x))*h))
   val=np.vstack([g.evaluate(B,target) for B in np.array_split(batch,8)])
   r=val[0];A=(val[1:]-r)/h
   active=np.any(A!=0.,axis=0)
   A=A[:,active]
   lhs=A@A.T;rhs=-A@r[active]
   loss=r@r;ok=False
   for k in range(13):
    dx=solve(lhs+mu*np.eye(len(x)),rhs,assume_a='pos')
    if np.linalg.norm(dx)>1.2:
     mu*=4;continue
    v=g.evaluate(x+dx,target)[0]
    if v@v<loss:
     q=(loss-v@v)/max(1.e-22,2*dx@rhs-dx@lhs@dx)
     x+=dx;mu=max(1.e-10,mu*(.34 if q>.7 else .91 if q>.2 else 1.6))
     ok=True;accepted+=1;break
    mu*=4
   if not ok or mu>1.e10:break
   if time.monotonic()-start>1320:break
  r,obs=g.evaluate(x,target,True)
  _,fine=check.evaluate(x,target,True)
  report('CHECK',target=target,accepted=accepted,elapsed=time.monotonic()-start,loss=r[0]@r[0],obs=obs,fine=fine,
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>1320:break


if __name__=='__main__':
 m,j,k,locked,steps=map(int,sys.argv[1:6])
 amp,width=map(float,sys.argv[6:])
 g=Grid(m,j,k,2*m+4,2*j+5,2*k,locked)
 fine=Grid(m,j,k,5*m+7,5*j+11,6*k+1,locked)
 x=g.seed(amp,width)
 report('INITIAL',pars=len(x),data=g.evaluate(x,.15,True)[1])
 solve_path(g,fine,x,steps)
