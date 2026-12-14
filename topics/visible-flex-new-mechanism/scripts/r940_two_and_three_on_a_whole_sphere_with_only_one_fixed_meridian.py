"""One vertical reflection. A generic profile has no ambient half turn.
Numerical experiment only, in a larger geometry class than the local
single-negative-belt theorem. Units are chosen for diameter near ten.
"""
import sys,time,hashlib,json
import numpy as np
from math import pi
from scipy.linalg import solve
from scipy.integrate import solve_ivp
from scipy.optimize import root
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)
def radial(t,order,p):
 m=np.arange(order)
 s=np.sin(t)[:,None];c=np.cos(t)[:,None]
 f=np.cos(np.outer(t,m));fp=-np.sin(np.outer(t,m))*m
 a=s**p;d=p*s**max(0,p-1)*c
 dd=p*(p-1)*s**max(0,p-2)*c*c-p*a
 return [a*f,a*fp+d*f,dd*f+2*d*fp-a*f*m*m]
def dot(a,b):return np.sum(a*b,axis=-1)
def mul(a,b):return a[...,None]*b


PROFILES=[
 [.168559867357,-.242713327315,.328295228348,.175477796813],
 [.164445347455,.183478596620,.239014375447,-.369691706006],
 [.256112523116,.235420590616,.391198443848,-.187713851594],
]
def start_modes(which,t):
 # Shoot two regular modes to their even equatorial conditions.
 sig=2*np.arange(1,5);c=np.array(PROFILES[which-1])
 def integrate(v,full=False):
  c[:2]=v
  def rhs(t,y):
   R,h,u,v,U,V=y
   a=t+c@np.sin(sig*t)
   s,C=np.sin(a),np.cos(a)
   B=(4*v-3*C*u/s)/R;D=(9*V-8*C*U/s)/R
   return [C,s,s*B,C*B,s*D,C*D]
  e=1.e-4;k=1+c@sig
  y=[e-k*k*e**3/6,k*e**2/2,2*k/3*e**3,e**2,3*k/4*e**4,e**3]
  s=solve_ivp(rhs,(e,pi/2),y,method='DOP853',rtol=2.e-12,atol=2.e-20,max_step=.008,dense_output=full)
  assert s.success
  if full:return s
  return s.y[[3,5],-1]/np.hypot(s.y[[2,4],-1],s.y[[3,5],-1])
 c[:2]=root(integrate,c[:2].copy(),tol=1.e-11).x
 assert np.linalg.norm(integrate(c[:2]))<1.e-8
 sol=integrate(c[:2],True); R,h,u,v,U,V=sol.sol(np.minimum(t,pi-t))
 H=sol.y[1,-1]; sign=np.sign(pi/2-t)
 flips=np.sum(np.diff(np.sign(1+(c*sig)@np.cos(np.outer(sig,np.linspace(0,pi/2,3001)))))!=0)
 report('RADIAL',p=c.tolist(),height=H,waist=sol.y[0,-1],turns=float(flips))
 return R,sign*(H-h),u,sign*v,U,sign*V

def score4(X,poles,detail):
 # Quarter-cycle q=0,pi/2,pi,3pi/2 plus fixed poles. Center first.
 # The horizontal x coordinate of either pole can be nonzero.
 a=X[:,:,0,::2];c=X[:,:,-1,::2];b=X[:,:,X.shape[2]//2,::2]
 d=X[:,:,X.shape[2]//2,1]
 p=(a-c)*.5;r=(a+c-2*b)*.25;o=b+r
 h=(poles[:,0]-poles[:,1])[:,None,:]*.5
 y=o-poles.mean(axis=1)[:,None,:]
 V=(dot(p,p)+d*d)*.5+dot(r,r)
 bestp=np.zeros_like(V);bestm=np.zeros_like(V)
 for u in ([0,.04,.08,.12,.16,.2,.25,.3,.4,.5,.6,.7] if detail else [0,.18,.4]):
  v=1-u
  def entry(i,j):
   return -v*r[...,i]*r[...,j]+u*h[...,i]*h[...,j]+u*v*y[...,i]*y[...,j]
  S=entry(0,0);T=entry(1,1);Z=2*entry(0,1)
  k=-v*p[...,1]*d;l=v*p[...,0]*d
  K=np.stack((S+T,k,l,k,S-T,Z,l,Z,T-S),axis=-1).reshape(*S.shape,3,3)
  eig=np.linalg.eigvalsh(K)
  variance=v*V+u*dot(h,h)+u*v*dot(y,y)
  bestp=np.maximum(bestp,2*(variance-np.maximum(eig[...,2],-S-T)))
  bestm=np.maximum(bestm,2*(variance+np.minimum(eig[...,0],-S-T)))
 return np.sqrt(np.maximum(1.e-15,np.minimum(bestp,bestm))),r

class Grid:
 def __init__(self,m,J,n,M):
  self.m=m; self.J=J; self.n=n; self.M=M
  self.t=t=(np.arange(n)+.5)*pi/n
  assert M%2==0
  self.q=q=np.arange(M+1)*(pi/M)
  self.Z=radial(t,m,0)
  self.P=radial(t,m,1)
  self.R=radial(t,m,2)
  k=np.arange(1,J+1)[:,None]
  self.sa=np.sin(k*q);self.da=k*np.cos(k*q)
  idx=np.arange(1,M)[:,None]
  wt=np.full(M+1,2/M);wt[[0,-1]]*=.5
  self.wt=wt*.5
  self.ix=-(np.sin(idx*q)*wt).T@(np.cos(idx*q)/idx)
  self.iy=(np.cos(idx*q)*wt).T@(np.sin(idx*q)/idx)
  self.poles=np.cos(np.outer([0,pi],np.arange(m)))
 def seed(self,which,odd):
  m=self.m;J=self.J
  t=np.pi*(np.arange(4*m)+.5)/(4*m)
  R,H,u,w,U,W=start_modes(which,t)
  fit=lambda j,y:np.linalg.lstsq(radial(t,m,j)[0],y,rcond=1.e-12)[0]
  x=np.zeros((2*J+3,m))
  x[0]=fit(1,R);x[1]=fit(0,H)
  x[:2]*=4.54/np.max(np.hypot(R,H))
  for f,j,a,b in [(1,2,u,w),(odd,3,U,W)]:
   eta=(j-1/j)*a/R;beta=-j*b/R
   scale=.062*f/np.max(np.hypot(eta,beta))
   x[2+j]=fit(2,eta*scale)
   x[2+J+j]=fit(1 if j==2 else 2,beta*scale)
  return x.ravel()
 def evaluate(self,X,target,detail=False):
  m=self.m;J=self.J;n=self.n;M=self.M
  x=np.atleast_2d(X).reshape(-1,3+2*J,m)
  count=x.shape[0]
  P,Pt,Ptt=[(x[:,0]@A.T)[:,:,None] for A in self.P]
  H,Ht,Htt=[(x[:,1]@A.T)[:,:,None] for A in self.Z]
  D,Dt,Dtt=[(x[:,2]@A.T)[:,:,None] for A in self.Z]
  def angles(k,spatial=False):
   u=self.R[k]@x[:,3:3+J,:].transpose(0,2,1)
   v=self.R[k]@x[:,3+J:,:].transpose(0,2,1)
   v[:,:,1]=x[:,4+J]@self.P[k].T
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
  poles=np.stack((x[:,2]@self.poles.T,x[:,1]@self.poles.T),axis=-1)
  p0=x[:,0]@self.poles.T
  polepeak=(np.abs((-x[:,1]*np.arange(m)**2)@self.poles.T)+np.abs(x[:,4+J]@self.poles.T)*np.abs(p0))/(p0*p0).clip(.1)
  score,r=score4(X,poles,detail)
  idx=np.argmax(score,axis=1);gap=score.max(axis=1)
  err=[]
  def add(value,weight):err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*(M+1))
  add(aa,5*fac);add(z2,8*fac);add(cc,5*fac)
  add(gap-target,2.5)
  hinge(spec-.99,5*fac);hinge(rad-3.98,8*fac)
  hinge(.03-support,1*fac);hinge(polepeak-.99,1.5)
  hinge(.3-norm,2*fac)
  hinge(.3-P/np.sin(self.t)[None,:,None],1/np.sqrt(n))
  hinge(np.sqrt(dot(poles,poles))-4.97,1.);hinge(.3-p0,2.)
  add(x*np.arange(m)**2,2.e-6)
  if self.odd>0:
   hinge(.10*self.odd*target-np.max(np.abs(r[:,:,0]),axis=1),.4)
  vec=np.hstack(err)
  if not detail:return vec
  i=idx[0]
  obs=dict(gap=gap[0],mark=self.t[i],r=r[0,i].tolist(),odd=np.abs(r[0,:,0]).max(),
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
 g=Grid(m,j,2*m+3,2*j+6)
 fine=Grid(m,j,5*m+7,6*j+16)
 g.odd=fine.odd=odd
 x=g.seed(which,abs(odd))
 report('INITIAL',pars=len(x),data=g.evaluate(x,.08,True)[1])
 solve_path(g,fine,x,int(steps))
