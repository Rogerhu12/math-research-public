"""Unit angular tangents, a single prescribed physical angular speed throughout time,
half turn and diagonal exchange of opposite times. Numerical experiments.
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
 def __init__(self,m,J,K,n,M,T,drift):
  self.m=m;self.J=J;self.K=K;self.n=n;self.M=M;self.T=T;self.drift=drift
  t=self.t=np.arange(1,n+1)*(.5*pi/n)
  assert M%2==0
  q=self.q=np.arange(M)*(pi/M)
  self.sin=radial(t,1,1)
  self.sin_squared=[v[:,0] for v in radial(t,1,2)]
  self.P=radial(t,m,1)
  self.Z=radial(t,m,0,1)
  self.R=radial(t,m,2)
  self.L=radial(t,m,1,1)
  self.S=radial(t,m,3,1)
  k=2*np.arange(1,J+1)[:,None]
  self.sa=np.concatenate([np.sin(k*q),np.cos(k*q)])
  self.da=np.concatenate([k*np.cos(k*q),-k*np.sin(k*q)])
  self.sh=np.where((k%4)==0,np.cos(k*q),np.sin(k*q))
  self.tau=np.sin(np.arange(T+1)*pi/(2*T))
  even=np.cos(2*np.arange(K)[:,None]*np.arccos(self.tau))
  odd=np.cos((2*np.arange(K)[:,None]+1)*np.arccos(self.tau));odd[:,0]=0.
  H=[odd if i%2==0 else even for i in range(J)]+[even if i%2==0 else odd for i in range(J)]
  self.time=np.stack([even,odd]+H*2)
  def integ(k):
   a=k*q
   B=(np.cos(a)/k).T@np.sin(a)
   return (B-B.T)*(2/M)
  self.ix=integ(np.arange(1,M,2)[:,None])
  self.iz=integ(np.arange(2,M,2)[:,None])
 def seed(self,k,T):
  m,J,K=self.m,self.J,self.K
  t=np.pi*(np.arange(8*m)+.5)/(16*m)
  R,H,u,w=seed(t,k,T)
  scale=4.55/np.max(np.hypot(R,H));R*=scale;H*=scale
  fit=lambda p,v,q=0:np.linalg.lstsq(radial(t,m,p,q)[0],v,rcond=1.e-11)[0]
  y=np.zeros((1+J,m));x=np.zeros((2+4*J,K,m))
  y[0]=fit(1,R);x[0,0]=fit(0,H,1)
  for i,c in [(2,fit(2,u*.10)),(2+2*J,fit(1,w*.1,1))]:
   x[i,0]=c
   x[i+J,0]=c*.5*self.drift
   x[i+J,1]=-c*.5*self.drift
  return np.r_[y.ravel(),x.ravel()]
 def evaluate(self,X,target,detail=False):
  m,J,K,n,M,T=self.m,self.J,self.K,self.n,self.M,self.T
  X=np.atleast_2d(X)
  count=X.shape[0];base=(1+J)*m
  y=X[:,:base].reshape(count,1+J,m)
  c=X[:,base:].reshape(count,2+4*J,K,m)
  x=np.einsum('bjkm,jks->bsjm',c,self.time)
  x=x.reshape(count*(1+T),2+4*J,m)
  P,Pt,Ptt=[(y[:,0]@A.T)[:,:,None] for A in self.P]
  # The angular speed W is the same at every time and in both orientations.
  a,b,d=[(A@y[:,1:,:].transpose(0,2,1))@self.sh for A in self.R]
  exp=np.exp(a)
  W=exp*P;Wt=exp*(Pt+P*b);Wtt=exp*(Ptt+2*Pt*b+P*(d+b*b))
  W,Wt,Wtt=[np.repeat(v,1+T,axis=0) for v in (W,Wt,Wtt)]
  H,Ht,Htt=[(x[:,0]@A.T)[:,:,None] for A in self.Z]
  def angles(k,spatial=False):
   u=self.R[k]@x[:,2:2+2*J,:].transpose(0,2,1)
   v=self.S[k]@x[:,2+2*J:,:].transpose(0,2,1)
   for j in (0,J):v[:,:,j]=x[:,2+2*J+j]@self.L[k].T
   u0=(x[:,1]@self.R[k].T)[:,:,None]
   if spatial:return u0+u@self.sa,v@self.sa,u@self.da,v@self.da
   return u0+u@self.sa,v@self.sa
  eta,beta,eu,bu=angles(0,True)
  et,bt=angles(1);ett,btt=angles(2)
  # Close the vertical component exactly by a common latitude inclination.
  E=np.exp(1j*beta)
  mean=lambda v:(v*E).mean(axis=-1,keepdims=True)
  c0=mean(W);c1=mean(Wt+1j*W*bt)
  c2=mean(Wtt+2j*Wt*bt+W*(1j*btt-bt*bt))
  beta-=np.angle(c0);bt-=(c1/c0).imag;btt-=(c2/c0-(c1/c0)**2).imag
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
   return np.stack([y[...,0]@self.ix,y[...,1]@self.ix,y[...,2]@self.iz],axis=-1)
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
  p0=np.repeat(y[:,0].sum(axis=1),1+T)
  bp=np.hypot(x[:,2+2*J].sum(axis=1),x[:,2+3*J].sum(axis=1))
  polepeak=(np.abs((-x[:,0]*(2*np.arange(m)+1)**2).sum(axis=1))+bp*np.abs(p0))/(p0*p0).clip(.1)
  G=G.reshape(count,T+1,n,M)
  h=h.reshape(count,T+1,n,M)
  h0=h[:,:1];G0=G[:,:1];f0=(G0-h0*h0).clip(.001)
  # Relative Gram difference in orthonormal coordinates of the middle pose.
  aa=(G-G0-2*h0*(h-h0))/f0;z2=(h-h0)/np.sqrt(f0)
  r2=dot(X[...,:2],X[...,:2])
  gap=(np.sqrt(r2[:,-1,0])-np.sqrt(r2[:,-1,M//2])).reshape(count,1+T)
  err=[]
  def add(value,weight):err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*M*(1+T))
  add(aa,5*fac);add(z2,8*fac)
  add(gap[:,-1]-target,2.5)
  add(gap-target*self.tau,.035/np.sqrt(T))
  hinge(spec-.992,6*fac);hinge(rad-3.985,8*fac)
  hinge(.07-support,1*fac);hinge(polepeak-.992,1.5/np.sqrt(T+1))
  reflection=np.abs(N[...,2])-X[...,2]
  hinge(reflection,2.*fac)
  hinge(np.abs(dot(X[...,:2],N[...,:2]))-r2,2.*fac)
  hinge(.4-np.abs(c0)/W.mean(axis=-1,keepdims=True).clip(.001),2.*fac)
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
           chart=[W.min(),norm.min(),p0.min(),pu.min()],reflection=reflection.max(),closure=np.abs(c0/W.mean(axis=-1,keepdims=True)).min(),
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
 m,j,k,steps=map(int,sys.argv[1:5])
 amp,width,drift=map(float,sys.argv[5:])
 g=Grid(m,j,k,2*m+4,4*j+8,2*k,drift)
 fine=Grid(m,j,k,5*m+7,12*j+16,6*k+1,drift)
 x=g.seed(amp,width)
 report('INITIAL',pars=len(x),data=g.evaluate(x,.15,True)[1])
 solve_path(g,fine,x,steps)
