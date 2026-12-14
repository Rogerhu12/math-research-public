"""A whole planar-waist sphere in longitude of the normal.
Prepared for Python 3.12, numpy and scipy. No large data output.
"""
import sys,time,hashlib
import numpy as np
from math import pi
import scipy.sparse as sp
import r940_planar_waist_to_pole_joint_curvature_and_position as ref
from r940_planar_waist_to_pole_joint_curvature_and_position import U,report

def inv(z,minimum=.02):
 v=np.maximum(minimum,z.v)
 return z.func(1/v,-(z.v>minimum).astype(float)/(v*v))
def root(z,minimum=.001):
 v=np.sqrt(np.maximum(minimum,z.v))
 return z.func(v,.5*(z.v>minimum)/v)

class Sphere(ref.Grid):
 def __init__(self,k,t,E,J,size,ratio):
  ref.ratio=ratio
  super().__init__(k,t,E,J,size)
  P,d,K,a,n,m,bl,xl,zl,bs,xs,zs,dl=self.unpack(self.x0,False)
  P,d,K,a,m,xl,zl,dl=[f.v for f in (P,d,K,a,m,xl,zl,dl)]
  self.ratio=ratio
  f=self.freq
  # The original tensor is at material angle. The new coordinates are
  # C=b_v and q=h_v/P^2. At the pole these have regular nonzero limits.
  eta=-a[:,1:]/a[:,0:1]
  R=a[:,0:1]**2
  q=-(f*a[:,0:1]*m+d*R*eta)/(f*f-1)
  C=eta-d*q/R
  Ct=np.gradient(C,np.r_[0,np.cumsum(np.repeat(dl[:,0]/2,2))],axis=0)
  Ct[[0,-1]]=0
  parts=[P,d,K,R,C,q,Ct,xl,zl,xl,zl,dl]
  self.shapes=[v.shape for v in parts]
  self.x0=np.concatenate([v.ravel() for v in parts])
  self.base=sp.eye(len(self.x0),format='csr')
  self.theta=np.linspace(0,pi/2,int(1.6*J)+4)
  self.initial=parts
 def fn(self,x,target,grad=False,reg=.001,strict=1.,fine=False):
  E,J,W=self.E,self.J,self.W
  P,d,K,R,C,q,Ct,xl,zl,xs,zs,dl=self.unpack(x,grad)
  theta=self.theta if not fine else np.linspace(0,pi/2,8*J+5)
  N=len(theta)
  f=self.freq.T
  s=np.sin(f*theta);c=np.cos(f*theta)
  err=[];groups={}
  def add(group,F,w=1.):
   groups[group]=max(groups.get(group,0.),np.max(np.abs(F.v)))
   err.append(F*w)
  def flow(group,u,rhs,w=1.):
   diff=u.left(self.D)
   rhs=rhs.left(self.B)*dl.left(self.T).rep(u.v.shape[1])
   add(group,diff-rhs,w)
  def col(v,j):return v.right(np.eye(v.v.shape[1])[:,j:j+1])
  Jinv=1+C.right(c)
  Q=q.right(c)
  V=q.right(-f*s)
  P2=P*P
  gamma=(d.rep(J)*C-P2.rep(J)*q).right(s/f)
  bt=Ct.right(s/f)
  p=d.rep(N)+P2.rep(N)*Q
  W2=R.rep(N)-Q*(p+d.rep(N))
  W0=root(W2)
  A=W2*gamma.cos()+V*gamma.sin()
  B=V*gamma.cos()-W2*gamma.sin()
  prod=Jinv*W0
  # Undivided scalar closure divided by P^2, also at the regular polar limit.
  D=B-K.rep(N)*Jinv*Jinv*gamma.sin()-P.rep(N)*bt*A
  a=A*inv(prod)
  m=B*inv(prod)
  n=(K.rep(N)+m*m)*inv(a)
  spec=((a+n).abs()+((a-n)*(a-n)+m*m*4).sqrt())*.5
  flow('radius',P,d,4.)
  flow('slope',d,-K*P,4.)
  flow('longitude',C,Ct,2.)
  flow('potential',q*P2.rep(J),-(P*K).rep(J)*C,4.)
  add('latitude',d*d+P2*R-1,2.)
  add('closure',D*inv(prod,.06),3/np.sqrt(N))
  add('curvature',(spec-.994).pos(),2.5/np.sqrt(N))
  add('chart',(.08-Jinv).pos(),2/np.sqrt(N))
  add('chart',(.0025-W2).pos(),2/np.sqrt(N))
  add('chart',(.04-a).pos(),2/np.sqrt(N))
  add('chart',(-P).pos(),3.)
  for j,X,Z in [(0,xs,zs),(N-1,xl,zl)]:
   z=col(p,j)
   w=P*col(W0,j)
   flow('position',X,z,2.)
   flow('position',Z,-w,2.)
   add('pole',X.row(0),4.)
   add('waist',Z.row(-1),4.)
   u=X-w;v=Z-z
   add('centre',((u*u+v*v).sqrt()-3.995).pos(),2.)
  add('pole',zs.row(0)-zl.row(0),5.)
  add('pole',P.row(0),5.)
  add('pole',d.row(0)-1,5.)
  add('pole',R.row(0)-K.row(0),4.)
  add('pole',q.row(0)+C.row(0)*K.row(0).rep(J)*.5,4.)
  # Anisotropic regular polar tangent, Poisson series for the angle derivative.
  E0=np.eye(J)
  add('pole',C.row(0).right(E0[:,1:])-C.row(0).right(E0[:,:-1])*col(C.row(0),0).rep(J-1)*.5,3.)
  add('pole',Ct.row(0),2.)
  add('waist',d.row(-1),5.)
  add('waist',Ct.row(-1),2.)
  add('waist',q.row(-1),6.)
  j=np.arange(1,J+1)[:,None]
  L=P.row(-1)*(1+C.row(-1).right((-1.)**(j+1)/(4*j*j-1)))
  T=P.row(-1)*(1-C.row(-1).right(1./(4*j*j-1)))
  gap=L-T
  add('planar',L-xl.row(-1),2.)
  add('planar',T-xs.row(-1),2.)
  add('amplitude',gap-target,2.)
  add('mesh',(.30*self.mesh-dl).pos(),5.)
  add('mesh',(dl-2.5*self.mesh).pos(),2.)
  if target<.7:
   add('harmonic',col(C.row(-1),self.j-1)-col(C.row(-1),0)*self.ratio,.15)
  add('smoothK',K.left(self.D),reg)
  add('smooth',dl-self.mesh,reg)
  add('smoothC',Ct.left(self.D),.08*reg)
  vec=np.concatenate([e.v.ravel() for e in err])
  mat=sp.vstack([e.J for e in err],format='csc') if grad else None
  obs=dict(gap=gap.v.item(),axes=(L.v.item(),T.v.item()),H=zs.v[0,0],Y=dl.v.sum(),Q=P.v[-1,0],peak=spec.v.max(),a_min=a.v.min(),
           sign_m=(m.v.min(),m.v.max()),signs=int(np.count_nonzero(np.diff(np.sign(K.v.ravel())))),
           chart=(Jinv.v.min(),Jinv.v.max(),W2.v.min()),groups=groups)
  return vec,mat,obs

from scipy.sparse.linalg import splu
start=time.monotonic()
def run(g,steps):
 # Damped Gauss-Newton in a sparse, row-scaled least squares problem.
 x=g.x0
 mu=.002
 targets=[.085,.3,.6,.9,1.2,1.5,1.8,2.1,2.4,2.65,2.85,3.01]
 for target in targets:
  reg=.003 if target<2.9 else .0007
  accepted=0
  for i in range(steps):
   vec,A,obs=g.fn(x,target,True,reg)
   obj=vec@vec
   if i==0 and target==targets[0]:
    rng=np.random.default_rng(37)
    r=rng.standard_normal(len(x))
    h=1.e-7
    # Ignore nonsmooth rows near their kinks for the directional diagnostic.
    g1=g.fn(x+h*r,target,False,reg)[0];g2=g.fn(x-h*r,target,False,reg)[0]
    err=np.minimum(abs((g1-vec)/h-A@r),abs((vec-g2)/h-A@r))
    report('DERIVATIVE',linfty=err.max(),q995=np.quantile(err,.995),n=A.shape[1],rows=A.shape[0],nnz=A.nnz)
   if obj<1.e-11:break
   G=(A.T@A).tocsc()
   b=-A.T@vec
   improved=False
   for it in range(12):
    H=G+sp.eye(len(x),format='csc')*mu
    dx=splu(H,permc_spec='COLAMD').solve(b)
    vec1=g.fn(x+dx,target,False,reg)[0]
    obj1=vec1@vec1
    if obj1<obj:
     pred=2*dx@b-dx@(G@dx)
     rho=(obj-obj1)/max(1.e-25,pred)
     x+=dx
     mu=max(1.e-10,mu*(.3 if rho>.72 else .95 if rho>.18 else 1.8))
     improved=True;accepted+=1
     break
    mu*=5
   if not improved or mu>1.e8:break
   if time.monotonic()-start>950:break
  vec,_,obs=g.fn(x,target,False,reg)
  _,_,extra=g.fn(x,target,False,reg,fine=True)
  report('STEP',target=target,accepted=accepted,sec=time.monotonic()-start,mu=mu,
         loss=vec@vec,obs=obs,check=(extra['peak'],extra['groups']['closure']),
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>950:break
 return x

if __name__=='__main__':
 k,t,size,E,J,steps,ratio=map(float,sys.argv[1:])
 g=Sphere(k,t,int(E),int(J),size,ratio)
 run(g,int(steps))
