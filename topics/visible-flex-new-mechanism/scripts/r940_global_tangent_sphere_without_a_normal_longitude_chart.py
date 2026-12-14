"""Regular tangent of each actual parallel. Exact angular speed, no chart
in the normal sphere. Quadratures and all diagnostics are numerical.
"""
import sys,time,hashlib,json
import numpy as np
from math import pi
from scipy.linalg import solve
from r940_the_entire_asymmetric_two_pole_mode_and_the_off_center_material_shift import seed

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

def best_at_lats(G,h):
 # Sampled minimax for both diagonal target coefficients. Return the two
 # largest latitude costs, with and without the angular radius restriction.
 u=G[:,:,None];v=G[:,None,:]
 a=(h*h)[:,:,None];b=(h*h)[:,None,:]
 D=u-v-a+b
 fixed=np.max((D+np.sqrt(D*D+4*(u+v)*(a+b)))/(2*(u+v)),axis=(1,2))
 g=G/G.mean(axis=1,keepdims=True)
 q=(h*h)/G.mean(axis=1,keepdims=True)
 row=np.arange(len(g))
 l=np.zeros_like(fixed);r=fixed.copy()
 for _ in range(32):
  ep=((l+r)*.5).clip(1.e-13)[:,None]
  low=1/(1+ep);high=1/(1-ep)
  for j in range(29):
   m=(low+high)*.5
   A=(1-(1-ep)*m).clip(1.e-16);B=((1+ep)*m-1).clip(1.e-16)
   left=(g+q/B)/(1+ep);right=(g-q/A)/(1-ep)
   i=np.argmax(left,axis=1);k=np.argmin(right,axis=1)
   need=(q[row,i][:,None]*A*A>q[row,k][:,None]*B*B)
   low=np.where(need,m,low);high=np.where(need,high,m)
  ok=left[row,i]<=right[row,k]
  l,r=np.where(ok,l,ep[:,0]),np.where(ok,ep[:,0],r)
 return float(fixed.max()*1.e6),float(r.max()*1.e6)

class Grid:
 def __init__(self,m,J,n,M):
  self.m=m; self.J=J; self.n=n; self.M=M
  self.t=t=(np.arange(n)+.5)*pi/n
  self.q=q=np.arange(M+1)*(pi/2/M)
  self.Z=radial(t,m,0)
  self.P=radial(t,m,1)
  self.R=radial(t,m,2)
  self.H=radial(t,m,3)
  k=2*np.arange(1,J+1)[:,None]
  self.sa=np.sin(k*q)
  self.da=k*np.cos(k*q)
  e=2*np.arange(1,M)[:,None]
  o=(2*np.arange(M)+1)[:,None]
  wt=np.full(M+1,2/M);wt[[0,-1]]*=.5
  self.wt=wt*.5
  self.ix=-(np.sin(o*q)*wt).T@(np.cos(o*q)/o)
  self.iy=(np.cos(o*q)*wt).T@(np.sin(o*q)/o)
  self.iz=-(np.sin(e*q)*wt).T@(np.cos(e*q)/e)
  self.poles=np.cos(np.outer([0,pi],np.arange(m)))
 def seed(self,which):
  m=self.m;J=self.J
  # The published asymmetric reference is evaluated on a dense meridian.
  D=52
  init,delta=seed(which,0,D,1)
  t=np.pi*(np.arange(4*m)+.5)/(4*m)
  c=np.cos(np.outer(t,np.arange(D)))
  s=np.sin(t)
  radius=s+s**3*(c@init[:D])
  height=init[-1]*np.cos(t)+s**2*(c@init[2*D:3*D])
  u=s**3*(c@delta[D:2*D]);w=s**2*(c@delta[3*D:4*D])
  fit=lambda p,y:np.linalg.lstsq(radial(t,m,p)[0],y,rcond=1.e-12)[0]
  x=np.zeros((2*J+2,m))
  x[0]=fit(1,radius);x[1]=fit(0,height)
  # For a first variation u cos 2q of radius and w cos 2q of height,
  # the unit tangent at arclength angle has changes 3u/(2r), -2w/r.
  y=np.zeros_like(x)
  y[2]=fit(2,1.5*u/radius)
  y[2+J]=fit(1,-2*w/radius)
  x[:2]*=4.50/np.max(np.hypot(radius,height))
  y*=.065/np.maximum(1.e-6,np.max(np.hypot(1.5*u,2*w)/radius))
  return np.r_[(x+y).ravel(),np.zeros(2*m+J*m)]
 def evaluate(self,X,target,detail=False):
  m=self.m;J=self.J;n=self.n;M=self.M
  allvars=np.atleast_2d(X).reshape(-1,4+3*J,m)
  x=allvars[:,:2+2*J,:];count=x.shape[0]
  radius=[(x[:,0]@A.T)[:,:,None] for A in self.P]
  height=[(x[:,1]@A.T)[:,:,None] for A in self.Z]
  P,Pt,Ptt=radius
  H,Ht,Htt=height
  def angles(k):
   u=self.R[k]@x[:,2:2+J,:].transpose(0,2,1)
   v=np.concatenate((self.P[k]@x[:,2+J,:,None],self.H[k]@x[:,3+J:,:].transpose(0,2,1)),axis=-1)
   return u@self.sa,v@self.sa
  def field(k):
   u=self.R[k]@x[:,2:2+J,:].transpose(0,2,1)
   v=np.concatenate((self.P[k]@x[:,2+J,:,None],self.H[k]@x[:,3+J:,:].transpose(0,2,1)),axis=-1)
   return u@self.sa,v@self.sa,u@self.da,v@self.da
  eta,beta,eu,bu=field(0)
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
  Y=integrate(e);Yt=integrate(etan);Ytt=integrate(ettan)
  X=mul(P,Y);X[...,2]+=H
  Xt=mul(Pt,Y)+mul(P,Yt);Xt[...,2]+=Ht
  Xtt=mul(Ptt,Y)+mul(2*Pt,Yt)+mul(P,Ytt);Xtt[...,2]+=Htt
  G=dot(Xt,Xt);g=(G@self.wt)[:,:,None].clip(.02)
  h=dot(Xt,e);norm=np.sqrt((G-h*h).clip(.0001))
  N=mul(1/norm,np.cross(Xt,e))
  # Independent material angle, identity at poles and on the mirrors.
  # The angle speed and the desired radial speed may each vary with latitude.
  free=allvars[:,2+2*J:,:]
  j=1+(self.R[0]@free[:,2:,:].transpose(0,2,1))@self.da
  shift=(self.R[1]@free[:,2:,:].transpose(0,2,1))@self.sa
  jclip=j.clip(.45)
  hh=h-P*shift/jclip
  gg=G-h*h+hh*hh
  # Both extra relative coefficients vanish to second order at the poles.
  rfit=1+free[:,0]@self.R[0].T
  afit=1+free[:,1]@self.R[0].T
  radial_target=g*rfit[:,:,None].clip(.45)
  angular_target=afit[:,:,None].clip(.45)
  aa=gg/radial_target-1
  z2=hh/(jclip*np.sqrt(radial_target*angular_target))
  cc=1/(jclip**2*angular_target)-1
  l=-dot(N,eu)/P.clip(.002)
  m0=-dot(N,etan)
  n0=-dot(N,Xtt)
  mix=(m0-h*l)/norm
  mer=(n0-2*h*m0+h*h*l)/(norm*norm)
  spec=.5*(np.abs(mer+l)+np.hypot(mer-l,2*mix))
  support=dot(X,N)
  center=X-N;rad=np.sqrt(dot(center,center))
  poles=x[:,1]@self.poles.T
  # Polar limits from z'' and the first vertical tangent coefficient.
  p0=x[:,0]@self.poles.T
  polepeak=(np.abs((-x[:,1]*np.arange(m)**2)@self.poles.T)+np.abs(x[:,2+J]@self.poles.T)*np.abs(p0))/(p0*p0).clip(.1)
  Xs=X[:,:,0,0];Xl=X[:,:,-1,1]
  delta=X[:,:,0,2]-X[:,:,-1,2]
  prod=Xs*Xl;L=(Xs-Xl)**2
  H2=((poles[:,0]-poles[:,1])/2)[:,None]**2
  C=prod+delta**2/2
  proper=L+np.minimum(2*prod,delta**2)
  improper=np.maximum(L,2*H2*(L+2*C)/np.maximum(1.e-5,2*H2+C))
  score=np.sqrt(np.maximum(1.e-17,np.minimum(proper,improper)))
  idx=np.argmax(score,axis=1)
  gap=score.max(axis=1)
  err=[]
  def add(value,weight):err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*(M+1))
  add(aa,5*fac);add(z2,8*fac);add(cc,5*fac)
  hinge(.55-j,5*fac)
  hinge(.55-rfit,2*fac);hinge(.55-afit,2*fac)
  add(gap-target,2.5)
  hinge(spec-.99,5*fac);hinge(rad-3.98,8*fac)
  hinge(.03-support,1*fac);hinge(polepeak-.99,1.5)
  hinge(.3-norm,2*fac)
  hinge(.3-P/np.sin(self.t)[None,:,None],1/np.sqrt(n))
  hinge(np.abs(poles)-4.97,1.)
  hinge(.3-p0,2.)
  add(allvars*np.arange(m)**2,2.e-6)
  vec=np.hstack(err)
  if not detail:return vec
  i=idx[0]
  obs=dict(old_targets=best_at_lats(G[0],h[0]),gap=gap[0],mark=self.t[i],r=[Xs[0,i],Xl[0,i]],height=delta[0,i],
           poles=poles[0].tolist(),peak=max(spec[0].max(),polepeak[0].max()),
           center=rad[0].max(),support=support[0].min(),
           chart=[P[0].min(),norm[0].min(),p0[0].min(),pu[0].min()],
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
   val=g.evaluate(batch,target)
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
 which,m,j,steps=map(int,sys.argv[1:])
 g=Grid(m,j,2*m+3,2*j+5)
 fine=Grid(m,j,5*m+7,6*j+11)
 x=g.seed(which)
 report('INITIAL',pars=len(x),data=g.evaluate(x,.08,True)[1])
 solve_path(g,fine,x,int(steps))
