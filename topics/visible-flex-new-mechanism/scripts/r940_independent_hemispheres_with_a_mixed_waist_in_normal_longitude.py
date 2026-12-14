"""Independent upper and lower mirror disks in longitude of the normal.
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

def seed(k,t,E,J,size):
 # A mixed even and odd field through a geodesic with zero radial slope.
 from scipy.optimize import brentq
 from scipy.integrate import solve_ivp
 b,T,mix0=seam_parameters
 width=.04;center=t/k
 def cut(b):return center+T/b+.5*width
 def B(x,b,c):
  def blend(t):
   q=np.clip(t+.5,0.,1.)
   return q*q*(3-2*q)
  return (-k*k+(k*k-b*b)*blend((x-center)/width)+
          (b*b+c*c)*blend((x-cut(b))/width+.5))
 def integrate(c,full=False):
  def rhs(x,y):
   f,p,z,w,H,L=y;coef=B(x,b,c)
   return [p,coef*f,w,4*coef*z,1/f**2,np.hypot(1,p)/f**2]
  u=solve_ivp(rhs,(0,cut(b)),[1,0,1,2*mix0,0,0],rtol=2e-11,atol=1e-13,max_step=.004,dense_output=True)
  f,p,z,w,H,L=u.y[:,-1]
  if not full:return w+2*c*z
  return u
 c=brentq(integrate,.25,5.)
 u=integrate(c,True)
 ft,pt,zt,wt,ht,lt=u.y[:,-1]
 C=.5*(ft+pt/c);D=ft-C
 assert min(C,D)>0
 def tail(r,Y):
  v=C+D*r*r
  return [-r/(c*v*v),-np.hypot(r,c*(C-D*r*r))/(c*v*v)]
 cap=solve_ivp(tail,(1.,0.),[ht,lt],dense_output=True,rtol=1e-11,atol=1e-13,max_step=.005)
 H,L=cap.y[:,-1]
 r=np.linspace(0,1,9001)
 x=np.linspace(cut(b),0,1801)
 hf,lf=cap.sol(r)
 w=u.sol(x)
 l=np.r_[lf,w[5,1:]]; h=np.r_[hf,w[4,1:]]
 # Align a small polar mesh and a finer waist mesh.
 eb=max(3,round(E*.40));ea=E-eb
 nodes=np.r_[np.linspace(L,lt,2*ea+1),np.linspace(lt,0,2*eb+1)[1:]]
 # Interpolate radius and curvature invariants directly in arclength.
 v=C+D*r*r;g=c*(C-D*r*r);m=np.hypot(r,g)
 P=np.r_[r/v,1/w[0,1:]]
 d=np.r_[-g/m,-w[1,1:]/np.hypot(1,w[1,1:])]
 a=np.r_[v/m,w[0,1:]/np.hypot(1,w[1,1:])]
 eta=np.r_[zt*m*m,w[2,1:]*(1+w[1,1:]**2)]
 mix=np.r_[c*zt*v*v,-w[3,1:]*w[0,1:]**2/2]
 bval=np.r_[np.full(len(r),c*c),B(x[1:],b,c)]
 n=bval*a**3
 def f(z):return np.interp(-nodes,-l,z)[:,None]
 W=len(nodes)
 A=np.zeros((W,J+1));M=np.zeros((W,J));N=A.copy()
 eps=.055
 A[:,0]=f(a)[:,0];A[:,1]=-eps*f(a*eta)[:,0]
 N[:,0]=f(n)[:,0];N[:,1]=eps*f(n*eta)[:,0]
 M[:,0]=eps*f(mix)[:,0]
 beta=np.arccos(np.clip(-f(d),-1,1))
 report('SEED',k=k,t=t,c=c,b=b,mode=2,time=T,H=H*size,L=L*size,waist=lt*size,mesh=E,modes=J)
 return [f(P)*size,-f(d),f(a*n)/size**2,A/size,N/size,M/size,
         beta,f(P)*size,f(h)*size,beta,f(P)*size,f(h)*size,
         -np.diff(nodes[::2])[:,None]*size]

class Sphere(ref.Grid):
 def __init__(self,k,t,E,J,size,ratio):
  ref.seed=seed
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
  Ct[0]=0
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
  # Longitude primitive of the scalar closure defect. The angular metric
  # is exact for the reconstructed immersion on an exact differential chart.
  freq=2*np.arange(1,N-1)[:,None]
  sine=np.sin(freq*theta).T*(2/(N-1))
  mx=sine@((np.cos((freq+1)*theta)/(freq+1)+np.cos((freq-1)*theta)/(freq-1))*.5)
  my=sine@((np.sin((freq+1)*theta)/(freq+1)-np.sin((freq-1)*theta)/(freq-1))*.5)
  mz=sine@(np.cos(freq*theta)/freq)
  ex=P2.rep(N)*D.right(mx)
  ey=P2.rep(N)*D.right(my)
  ez=P.rep(N)*(D*p*inv(W0,.03)).right(mz)
  er=ex*np.cos(theta)[None,:]+ey*np.sin(theta)[None,:]
  et=ey*np.cos(theta)[None,:]-ex*np.sin(theta)[None,:]
  ea=p*er-P.rep(N)*W0*ez
  dx=ea*gamma.cos()+et*gamma.sin()
  dy=et*gamma.cos()-ea*gamma.sin()
  diag=dx*2+ex*ex+ey*ey+ez*ez
  add('diag',diag,3/np.sqrt(N))
  add('shear',dy,5/np.sqrt(N))
  add('closure',D*inv(prod,.06),.28/np.sqrt(N))

  add('curvature',(spec-.994).pos(),2.5/np.sqrt(N))
  add('chart',(.08-Jinv).pos(),2/np.sqrt(N))
  add('chart',(.0025-W2).pos(),2/np.sqrt(N))
  add('chart',(.025-a).pos(),2/np.sqrt(N))
  add('chart',(-P).pos(),3.)
  for j,X,Z in [(0,xs,zs),(N-1,xl,zl)]:
   z=col(p,j)
   w=P*col(W0,j)
   flow('position',X,z+col(ex if j==0 else ey,j),2.)
   flow('position',Z,-w+col(ez,j),2.)
   add('pole',X.row(0),4.)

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
  # A general orbit replaces the geodesic. Only the reflected slopes must agree.
  # The independently integrated meridians must also close against every orbit.
  # One-sided fourth order endpoint corrections to the trapezoidal rule.
  wt=np.ones((N,1))*pi/(2*(N-1));wt[[0,-1]]*=.5
  wt[[0,-1]]-=pi/(2*(N-1))*11/72
  wt[[1,-2]]+=pi/(2*(N-1))*18/72
  wt[[2,-3]]-=pi/(2*(N-1))*9/72
  wt[[3,-4]]+=pi/(2*(N-1))*2/72
  rx=p*gamma.sin()*np.cos(theta)[None,:]+gamma.cos()*np.sin(theta)[None,:]
  ry=gamma.cos()*np.cos(theta)[None,:]-p*gamma.sin()*np.sin(theta)[None,:]
  add('orbits',P*(Jinv*rx).right(wt)-xs,.3)
  add('orbits',P*(Jinv*ry).right(wt)-xl,.3)
  add('orbits',P2*(Jinv*W0*gamma.sin()).right(wt)+zs-zl,.3)
  # The horizontal and vertical components of one geodesic quadrant.
  phi=np.linspace(0,pi/2,101)
  sx=np.sin(f*phi);cx=np.cos(f*phi)
  weights=np.ones((101,1))*pi/200
  weights[[0,-1]]*=.5
  weights[[0,-1]]-=pi/200*11/72
  weights[[1,-2]]+=pi/200*18/72
  weights[[2,-3]]-=pi/200*9/72
  weights[[3,-4]]+=pi/200*2/72
  Pe=P.row(-1)
  Jb=1+C.row(-1).right(cx)
  he=q.row(-1)*P2.row(-1).rep(J)
  zeta=he.right(cx)+d.row(-1).rep(len(phi))
  gam=(d.row(-1).rep(J)*C.row(-1)-he).right(sx/f)
  x1=zeta*gam.sin()*np.cos(phi)[None,:]+gam.cos()*np.sin(phi)[None,:]
  x2=gam.cos()*np.cos(phi)[None,:]-zeta*gam.sin()*np.sin(phi)[None,:]
  S=Pe*(Jb*x1).right(weights)
  L=Pe*(Jb*x2).right(weights)
  T=Pe*(Jb*root(1-zeta*zeta)*(-gam.sin())).right(weights)
  add('equator',S-xs.row(-1),2.)
  add('equator',L-xl.row(-1),2.)
  add('equator',T-zs.row(-1)+zl.row(-1),2.)
  add('mesh',(.27*self.mesh-dl).pos(),3.)
  add('mesh',(dl-3.5*self.mesh-.25).pos(),2.)

  add('smoothK',K.left(self.D),reg)
  add('smooth',dl-self.mesh,reg)
  add('smoothC',Ct.left(self.D),.08*reg)
  links=[Pe,K.row(-1),C.row(-1),Ct.row(-1),q.row(-1),zs.row(-1),zl.row(-1),d.row(-1)]
  return err,groups,links,(S,L,T,zs.row(0)),dict(H=zs.v[0,0],Y=dl.v.sum(),peak=spec.v.max(),a_min=a.v.min(),
           sign_m=(m.v.min(),m.v.max()),signs=int(np.count_nonzero(np.diff(np.sign(K.v.ravel())))),
           chart=(Jinv.v.min(),Jinv.v.max(),W2.v.min()))

class Pair:
 def __init__(self,k,t1,t2,mix,E,J,size):
  global seam_parameters
  # A single constant negative block on each side with a common waist curvature.
  seam_parameters=(k,t1*.5,mix)
  self.n=Sphere(k,t1*.5,E,J,size,0)
  seam_parameters=(k,t2*.5,-mix)
  self.s=Sphere(k,t2*.5,E,J,size,0)
  self.mix=mix
  self.nn=len(self.n.x0);self.ss=len(self.s.x0)
  self.n.base=sp.hstack([self.n.base,sp.csr_matrix((self.nn,self.ss))],format='csr')
  self.s.base=sp.hstack([sp.csr_matrix((self.ss,self.nn)),self.s.base],format='csr')
  self.x0=np.r_[self.n.x0,self.s.x0]
  shift=.5*(self.n.initial[8][0,0]-self.s.initial[8][0,0])
  for g,idx,sgn in [(self.n,0,-1),(self.s,self.nn,1)]:
   for k,shape in enumerate(g.shapes):
    if k in (8,10):self.x0[idx:idx+int(np.prod(shape))]+=sgn*shift
    idx+=int(np.prod(shape))
 def fn(self,x,target,grad=False,reg=.001,strict=1.,fine=False):
  e,g,u,v,A=self.n.fn(x[:self.nn],target,grad,reg,strict,fine)
  f,h,w,south,B=self.s.fn(x[self.nn:],target,grad,reg,strict,fine)
  err=e+f
  groups={key:max(g[key],h[key]) for key in g}
  def add(group,F,weight):
   groups[group]=max(groups.get(group,0.),np.max(np.abs(F.v)))
   err.append(F*weight)
  for y,z,sgn in zip(u,w,[1,1,1,-1,-1,-1,-1,-1]):
   add('join',y-z*sgn,4.)
  S,L,T,H=v
  gap=((L-S)*(L-S)+T*T).sqrt()
  add('amplitude',gap-target,2.)
  if target<1.1:
   add('mixed',T-(L-S)*(.5*self.mix),.08)
  add('witness',(T*T*.5-L*S).pos(),1.)
  add('witness',(gap*1.415-H-south[3]).pos(),1.)
  vec=np.concatenate([z.v.ravel() for z in err])
  mat=sp.vstack([z.J for z in err],format='csc') if grad else None
  obs=dict(gap=gap.v.item(),slope=u[-1].v.item(),axes=(L.v.item(),S.v.item(),T.v.item()),H=(A['H'],B['H']),
        peak=max(A['peak'],B['peak']),signs=(A['signs'],B['signs']),chart=(A['chart'],B['chart']),groups=groups)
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
         loss=vec@vec,obs=obs,check=(extra['peak'],extra['groups']['closure'],extra['groups']['diag'],extra['groups']['shear']),
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>950:break
 return x

if __name__=='__main__':
 k,t1,t2,mix,size,E,J,steps=map(float,sys.argv[1:])
 g=Pair(k,t1,t2,mix,int(E),int(J),size)
 run(g,int(steps))
