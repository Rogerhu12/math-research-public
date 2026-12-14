"""One vertical and one horizontal reflection. A generic profile has no ambient half turn.
Numerical experiment only, from a two-three or simple three resonance. Units are chosen for diameter near ten.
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


def modes(t,which):
 # Walk through piecewise constant f''/f blocks from the waist.
 if which==1:
  # Exact two-three limiting block input.
  blocks=[(2.1642,2.1642*.1721),(2.8853,.1842),(4.0369,.2400),
          (-3.9942,.1558),(-2.9395,.0924),(-2.1502,.1098),(-.20105371298148494,.9249)]
  q=.21366684554572735
 else:
  # One negative block followed by a regular pole. Only j=3 resonates.
  d,T=(.66,.31) if which==2 else (1.1,.34)
  q=d*np.tan(3*T)
  blocks=[(-d,T)]
 X=[];f=[];p=[];u=[];v=[];w=[];z=[]
 start=0.
 P=np.array([1.,1.,1.]);Q=np.zeros(3)
 j=np.arange(1.,4.)[:,None]
 for d,T in blocks:
  t0=np.linspace(0,T,601);x=t0/abs(d)
  a,b=(np.cos,np.sin) if d<0 else (np.cosh,np.sinh)
  c=a(j*t0);s=b(j*t0)
  A=P[:,None]*c+Q[:,None]*s/abs(d)
  B=Q[:,None]*c+P[:,None]*s*d
  X.extend(start+x[:-1]);start+=x[-1];P=A[:,-1];Q=B[:,-1]
  for dest,y in zip([f,p,u,v,w,z],[A[0],B[0],A[1],B[1],A[2],B[2]]):dest.extend(y[:-1])
 x=np.linspace(0,13,6001);X.extend(start+x/q)
 f.extend(P[0]*np.cosh(x)+Q[0]*np.sinh(x)/q)
 p.extend(Q[0]*np.cosh(x)+P[0]*np.sinh(x)*q)
 u.extend(P[1]*np.exp(-2*x));v.extend(-q*P[1]*np.exp(-2*x))
 w.extend(P[2]*np.exp(-3*x));z.extend(-q*P[2]*np.exp(-3*x))
 f,p,u,v,w,z=map(np.asarray,(f,p,u,v,w,z))
 r=1/f;h=cumulative_trapezoid(r*r,X,initial=0.)
 arc=cumulative_trapezoid(np.hypot(1.,p)*r*r,X,initial=0.)
 tau=pi/2*(1-arc/arc[-1])
 sample=lambda y:np.interp(t,tau[::-1],y[::-1])
 a=u*r/3;b=w*r/8
 if which!=1:a*=0.;v*=0.
 return [sample(y) for y in (r,h,a,p*a-v/6,b,p*b-z/24)]

class Grid:
 def __init__(self,m,J,n,M):
  self.m=m; self.J=J; self.n=n; self.M=M
  self.t=t=np.arange(1,n+1)*(.5*pi/n)
  assert M%5==0
  self.q=q=np.arange(M+1)*(pi/M)
  self.D=radial(t,m,0)
  self.Z=radial(t,m,0,1)
  self.P=radial(t,m,1)
  self.R=radial(t,m,2)
  self.L=radial(t,m,1,1)
  self.S=radial(t,m,3,1)
  k=np.arange(1,J+1)[:,None]
  self.sa=np.sin(k*q);self.da=k*np.cos(k*q)
  idx=np.arange(1,M)[:,None]
  wt=np.full(M+1,2/M);wt[[0,-1]]*=.5
  self.wt=wt*.5
  self.ix=-(np.sin(idx*q)*wt).T@(np.cos(idx*q)/idx)
  self.iy=(np.cos(idx*q)*wt).T@(np.sin(idx*q)/idx)
 def seed(self,which,odd):
  m=self.m;J=self.J
  t=np.pi*(np.arange(8*m)+.5)/(16*m)
  R,H,u,w,U,W=modes(t,which)
  fit=lambda j,k,y:np.linalg.lstsq(radial(t,m,j,k)[0],y,rcond=1.e-12)[0]
  x=np.zeros((2*J+3,m))
  x[0]=fit(1,0,R);x[1]=fit(0,1,H)
  x[:2]*=4.62/np.max(np.hypot(R,H))
  for f,j,a,b in [(1.,2,u,w),(odd,3,U,W)]:
   eta=(j-1/j)*a/R;beta=-j*b/R
   scale=.072*f/max(1.e-5,np.max(np.hypot(eta,beta)))
   x[2+j]=fit(2,0,eta*scale)
   x[2+J+j]=fit(1 if j==2 else 3,1,beta*scale)
  return x.ravel()
 def evaluate(self,X,target,detail=False):
  m=self.m;J=self.J;n=self.n;M=self.M
  x=np.atleast_2d(X).reshape(-1,3+2*J,m)
  count=x.shape[0]
  P,Pt,Ptt=[(x[:,0]@A.T)[:,:,None] for A in self.P]
  H,Ht,Htt=[(x[:,1]@A.T)[:,:,None] for A in self.Z]
  D,Dt,Dtt=[(x[:,2]@A.T)[:,:,None] for A in self.D]
  def angles(k,spatial=False):
   u=self.R[k]@x[:,3:3+J,:].transpose(0,2,1)
   v=self.S[k]@x[:,3+J:,:].transpose(0,2,1)
   v[:,:,1]=x[:,4+J]@self.L[k].T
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
  # Exact mean removal of the vector integrand. In the one-mirror
  # sector only the y component needs correction.
  for z in (e,etan,ettan):z[...,1]-=(z[...,1]@self.wt)[:,:,None]
  def integrate(y):
   return np.stack([y[...,0]@self.ix,y[...,1]@self.iy,y[...,2]@self.ix],axis=-1)
  Y=integrate(e);Yt=integrate(etan);Ytt=integrate(ettan)
  X=mul(P,Y);X[...,2]+=H;X[...,0]+=D
  Xt=mul(Pt,Y)+mul(P,Yt);Xt[...,2]+=Ht;Xt[...,0]+=Dt
  Xtt=mul(Ptt,Y)+mul(2*Pt,Yt)+mul(P,Ytt);Xtt[...,2]+=Htt;Xtt[...,0]+=Dtt
  G=dot(Xt,Xt);g=(G@self.wt)[:,:,None].clip(.02)
  len2=dot(e,e);speed=np.sqrt(len2.clip(.001))
  h0=dot(Xt,e);h=h0/speed;norm=np.sqrt((G-h*h).clip(.0001))
  N=mul(1/(norm*speed),np.cross(Xt,e))
  aa=G/g-1;z2=h0/np.sqrt(g);cc=len2-1
  l=-dot(N,eu)/(P.clip(.002)*speed*speed)
  m0=-dot(N,etan)/speed
  n0=-dot(N,Xtt)
  mix=(m0-h*l)/norm
  mer=(n0-2*h*m0+h*h*l)/(norm*norm)
  spec=.5*(np.abs(mer+l)+np.hypot(mer-l,2*mix))
  support=dot(X,N);center=X-N;rad=np.sqrt(dot(center,center))
  poles=x[:,1].sum(axis=1)[:,None]
  p0=x[:,0].sum(axis=1)[:,None]
  polepeak=(np.abs((-x[:,1]*(2*np.arange(m)+1)**2).sum(axis=1)[:,None])+np.abs(x[:,4+J].sum(axis=1)[:,None])*np.abs(p0))/(p0*p0).clip(.1)
  z=X[...,2]
  spread=z.max(axis=-1)-z.min(axis=-1)
  if self.odd>0:
   score=z[:,:,0]-z[:,:,2*M//5]
  else:
   score=spread
  idx=np.argmax(score,axis=1);gap=score.max(axis=1)
  crossing=np.abs(N[...,2])-z
  # Necessary test for reflected partners on the same meridian.
  # For any reach-one exact candidate an interior reflected chord of
  # length <2 has intrinsic distance at most 2 asin(z).
  dt=self.t[1]-self.t[0]
  ds=.5*dt*(np.sqrt(g[:,1:])+np.sqrt(g[:,:-1]))
  arctest=np.concatenate((np.cumsum(ds[:,::-1],axis=1)[:,::-1],np.zeros((count,1,1))),axis=1)
  short=np.sin(np.minimum(arctest,pi/2))-z
  err=[]
  def add(value,weight):err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*(M+1))
  add(aa,5*fac);add(z2,8*fac);add(cc,5*fac)
  add(gap-target,2.5)
  hinge(spec-.99,5*fac);hinge(rad-3.98,8*fac)
  hinge(.03-support,1*fac);hinge(polepeak-.99,1.5)
  hinge(crossing,5*fac);hinge(short,3*fac)
  hinge(.3-norm,2*fac)
  hinge(.3-P/np.sin(self.t)[None,:,None],1/np.sqrt(n))
  hinge(np.hypot(poles,x[:,2].sum(axis=1)[:,None])-4.97,1.);hinge(.3-p0,2.)
  add(x*(2*np.arange(m))**2,1.e-6)
  vec=np.hstack(err)
  if not detail:return vec
  i=idx[0]
  obs=dict(gap=gap[0],mark=self.t[i],extrema=[z[0,i].min(),z[0,i].max()],
           fifth=(z[0,:,0]-z[0,:,2*M//5]).max(),range=spread[0].max(),
           clearance=[crossing[0].max(),short[0].max()],
           poles=poles[0].tolist(),peak=max(spec[0].max(),polepeak[0].max()),
           center=rad[0].max(),support=support[0].min(),
           chart=[P[0].min(),norm[0].min(),p0[0].min(),pu[0].min(),speed[0].min()],
           ppm=5.e5*(np.abs(aa[0]+cc[0])+np.hypot(aa[0]-cc[0],2*z2[0])).max(),
           amplitude=gap[0]/(2*np.sqrt(dot(X[0],X[0])).max()))
  return vec,obs
def solve_path(g,check,x,steps):
 mu=.01
 for target in [.085,.3,.6,1.,1.4,1.8,2.2,2.6,2.85,3.025]:
  accepted=0
  for i in range(steps):
   h=5.e-8
   batch=np.vstack((x,x+np.eye(len(x))*h))
   val=np.vstack([g.evaluate(B,target) for B in np.array_split(batch,4)])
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
   if time.monotonic()-start>960:break
  r,obs=g.evaluate(x,target,True)
  _,fine=check.evaluate(x,target,True)
  report('CHECK',target=target,accepted=accepted,elapsed=time.monotonic()-start,loss=r[0]@r[0],obs=obs,fine=fine,
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>960:break


if __name__=='__main__':
 which,m,j,steps=map(int,sys.argv[1:5])
 odd=float(sys.argv[5])
 g=Grid(m,j,2*m+3,5*((2*j+8)//5))
 fine=Grid(m,j,5*m+7,5*((6*j+20)//5))
 g.odd=fine.odd=odd
 x=g.seed(which,abs(odd))
 report('INITIAL',pars=len(x),data=g.evaluate(x,.08,True)[1])
 solve_path(g,fine,x,int(steps))
