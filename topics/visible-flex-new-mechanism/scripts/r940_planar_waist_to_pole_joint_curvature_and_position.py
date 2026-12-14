"""Planar negative waist. Solve the first and second form equations jointly
on a full polar quadrant, including physical meridian position and tube bounds.
No arrays are written. Arguments choose the seed, angular order and radial mesh.
"""
import os,sys,time,hashlib,json
import numpy as np
from math import pi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import scipy.sparse as sp
from scipy.sparse.linalg import splu

start=time.monotonic()
def report(event,**kw):
 print(event,json.dumps(kw,default=float),flush=True)
def arr(x):return np.array(x,dtype=float)
def scale(J,a):return J.multiply(np.broadcast_to(a,(J.shape[0],1))).tocsr()
class U:
 __array_priority__=1000
 def __init__(self,v,J=None):self.v=v;self.J=J
 def __mul__(self,b):
  if not isinstance(b,U):return self.func(self.v*b,b)
  v=self.v*b.v
  if self.J is None:return U(v)
  if self.v.shape!=b.v.shape:raise ValueError('shape')
  return U(v,scale(self.J,b.v.reshape(-1,1))+scale(b.J,self.v.reshape(-1,1)))
 __rmul__=__mul__
 def __add__(self,b):
  if not isinstance(b,U):return U(self.v+b,self.J)
  return U(self.v+b.v,None if self.J is None else self.J+b.J)
 __radd__=__add__
 def __neg__(self):return U(-self.v,None if self.J is None else -self.J)
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return (-self)+b
 def func(self,v,d):
  if self.J is None:return U(v)
  return U(v,scale(self.J,np.broadcast_to(d,self.v.shape).reshape(-1,1)))
 def op(self,m,shape):
  return U((m@self.v.ravel()).reshape(shape),None if self.J is None else m@self.J)
 def left(self,m):
  return self.op(sp.kron(m,sp.eye(self.v.shape[1]),format='csr'),(m.shape[0],self.v.shape[1]))
 def right(self,m):
  return self.op(sp.kron(sp.eye(self.v.shape[0]),m.T,format='csr'),(self.v.shape[0],m.shape[1]))
 def rep(self,n):return self.right(np.ones((1,n)))
 def row(self,i):
  a=self.v.shape[1];i%=self.v.shape[0]
  return U(self.v[i:i+1],None if self.J is None else self.J[a*i:a*i+a])
 def pos(self):return self.func(np.maximum(self.v,0),self.v>0)
 def cos(self):return self.func(np.cos(self.v),-np.sin(self.v))
 def sin(self):return self.func(np.sin(self.v), np.cos(self.v))
 def abs(self):return self.func(np.abs(self.v),np.sign(self.v))
 def sqrt(self):
  a=np.sqrt(np.maximum(self.v,0)+1e-24)
  return self.func(a,.5/a)

def seed(k,t,E,J,size):
 # Smooth both changes of impedance. Tune the decay of both polar modes.
 from scipy.optimize import root
 nmode=6 if k<.57 else 8
 T,b0,c0=(.30,1.018,1.331) if nmode==6 else (.28,1.029,1.326)
 width=.045;center=t/k
 def cut(b):return center+T/b+.5*width
 def B(x,b,c):
  def blend(t):
   q=np.clip(t+.5,0.,1.)
   return q*q*(3-2*q)
  return (-k*k+(k*k-b*b)*blend((x-center)/width)+
          (b*b+c*c)*blend((x-cut(b))/width+.5))
 def integrate(pair,full=False):
  b,c=pair
  def rhs(x,y):
   f,p,z,w,H,L,v,m=y;coef=B(x,b,c)
   return [p,coef*f,w,4*coef*z,1/f**2,np.hypot(1,p)/f**2,m,nmode*nmode*coef*v]
  u=solve_ivp(rhs,(0,cut(b)),[1,0,1,0,0,0,1,0],rtol=2e-11,atol=1e-13,max_step=.004,dense_output=True)
  f,p,z,w,H,L,v,m=u.y[:,-1]
  if not full:return [w+2*c*z,m+nmode*c*v]
  return u
 sol=root(integrate,[b0,c0],tol=1.e-9)
 assert max(abs(v) for v in integrate(sol.x))<2.e-7
 b,c=sol.x
 u=integrate(sol.x,True)
 ft,pt,zt,wt,ht,lt,z2,w2=u.y[:,-1]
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
 eb=max(3,round(E*.30));ea=E-eb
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
 eta2=np.r_[z2*m*m*r**(nmode-2),w[6,1:]*(1+w[1,1:]**2)]
 mix2=np.r_[c*z2*v*v*r**(nmode-2),-w[7,1:]*w[0,1:]**2/nmode]
 j=nmode//2
 A[:,j]=-eps*ratio*f(a*eta2)[:,0]
 N[:,j]=eps*ratio*f(n*eta2)[:,0]
 M[:,j-1]=eps*ratio*f(mix2)[:,0]
 beta=np.arccos(np.clip(-f(d),-1,1))
 report('SEED',k=k,t=t,c=c,b=b,mode=nmode,ratio=ratio,H=H*size,L=L*size,waist=lt*size,mesh=E,modes=J)
 return [f(P)*size,-f(d),f(a*n)/size**2,A/size,N/size,M/size,
         beta,f(P)*size,f(h)*size,beta,f(P)*size,f(h)*size,
         -np.diff(nodes[::2])[:,None]*size]

class Grid:
 def __init__(self,k,t,E,J,scale0):
  self.j=3 if k<.57 else 4;self.E=E;self.J=J;self.W=2*E+1
  parts=seed(k,t,E,J,scale0)
  self.shapes=[v.shape for v in parts]
  self.x0=np.concatenate([v.ravel() for v in parts])
  self.mesh=parts[-1]
  self.base=sp.eye(len(self.x0),format='csr')
  D=np.zeros((2*E,self.W))
  A=np.zeros_like(D);B=np.zeros_like(D)
  for j in range(E):
   D[2*j,2*j:2*j+3]=[-1,1,0]
   D[2*j+1,2*j:2*j+3]=[0,-1,1]
   A[2*j,2*j:2*j+3]=np.array([5,8,-1])/24
   A[2*j+1,2*j:2*j+3]=np.array([-1,8,5])/24
  self.D=sp.csr_matrix(D);self.B=sp.csr_matrix(A)
  self.T=sp.csr_matrix(np.repeat(np.eye(E),2,axis=0))
  self.g=np.eye(J+1)[:,0:1]; self.cut=np.eye(J+1)[:,1:]
  self.freq=2*np.arange(1,J+1)[None,:]
  self.theta=np.linspace(0,pi/2,2*J+3)
  self.sign=np.ones((self.W,1));self.sign[parts[2].ravel()<0]=-1
 def unpack(self,x,grad):
  a=0;parts=[]
  for s in self.shapes:
   d=int(np.prod(s));parts.append(U(x[a:a+d].reshape(s),self.base[a:a+d] if grad else None));a+=d
  return parts
 def fn(self,x,target,grad=False,reg=.001,strict=1.,fine=False):
  E,J,W=self.E,self.J,self.W
  P,d,K,a,n,m,bl,xl,zl,bs,xs,zs,dl=self.unpack(x,grad)
  theta=self.theta if not fine else np.linspace(0,pi/2,8*J+5)
  C=np.cos(2*np.outer(np.arange(J+1),theta));S=np.sin(2*np.outer(np.arange(1,J+1),theta))
  N=len(theta)
  err=[];groups={}
  def add(group,f,w=1.):
   groups[group]=max(groups.get(group,0.),np.max(np.abs(f.v)))
   err.append(f*w)
  def flow(group,u,rhs,w=1.):
   change=u.left(self.D)
   rhs=rhs.left(self.B)*dl.left(self.T).rep(u.v.shape[1])
   add(group,change-rhs,w)
  A=a.right(C);M=m.right(S);F=n.right(C)
  flow('P',P,d,4.)
  flow('d',d,-K*P,5.)
  flow('Pa',a*P.rep(J+1),n*d.rep(J+1)-(m*self.freq).right(self.cut.T),3.)
  flow('M',m*(P*P).rep(J),n.right(self.cut)*self.freq*P.rep(J),1.6)
  # Project Gauss on resolved cosines. Retain a weaker monitor on all angles.
  errdet=A*F-M*M-K.rep(N)
  weights=np.ones((N,1))/(N-1)
  weights[[0,-1]]*=.5
  add('low',errdet.right(C.T*weights),4.)
  add('det',errdet,.18/np.sqrt(N))
  if target<=1.31:
   test=np.zeros((J+1,1));test[1,0]=-ratio;test[self.j,0]=1.
   add('harmonic',a.row(-1).right(test),.4)
  for j,b,X,Z in [(0,bs,xs,zs),(N-1,bl,xl,zl)]:
   flow('angle',b,n.right(C[:,j:j+1]),2.)
   flow('x',X,b.cos(),2.)
   flow('z',Z,-b.sin(),2.)
   add('pole',b.row(0),5.)
   add('pole',X.row(0),5.)
   add('waist',b.row(-1)-pi/2,4.)
   add('waist',Z.row(-1),5.)
   # Inward centres are within 4, and the sphere is within 5, by the desired symmetry.
   u=X-b.sin();v=Z-b.cos()
   add('centre',((u*u+v*v).sqrt()-3.995).pos(),2.)
  add('pole',zs.row(0)-zl.row(0),5.)
  add('pole',P.row(0),5.)
  add('pole',d.row(0)-1,5.)
  add('pole',a.row(0).right(self.g)-n.row(0).right(self.g),4.)
  add('pole',a.row(0).right(self.cut)+m.row(0),4.)
  add('pole',n.row(0).right(self.cut)-m.row(0),4.)
  add('pole',m.row(0).right(np.eye(J)[:,1:]),4.)
  add('waist',d.row(-1),5.)
  add('waist',m.row(-1),5.)
  add('waist',P.row(-1)*a.row(-1).right(self.g)-1,4.)
  angle_grid=np.linspace(0,pi/2,64)
  integral=np.vstack([angle_grid,np.sin(self.freq.T*angle_grid)/self.freq.T])
  beta=(P.row(-1).rep(J+1)*a.row(-1)).right(integral)
  weights=np.ones((64,1))*(pi/126);weights[0]*=.5;weights[-1]*=.5
  L=P.row(-1)*beta.cos().right(weights)
  T=P.row(-1)*beta.sin().right(weights)
  gap=L-T
  add('planar',L-xl.row(-1),.8)
  add('planar',T-xs.row(-1),.8)
  add('amplitude',gap-target,2.)
  spec=((A+F).abs()+((A-F)*(A-F)+M*M*4).sqrt())*.5
  add('curvature',(spec-.995).pos(),strict*2/np.sqrt(N))
  add('angular',(0.002-A).pos(),strict/np.sqrt(N))
  add('mesh',(.33*self.mesh-dl).pos(),5.)
  add('mesh',(dl-2.4*self.mesh).pos(),2.)
  add('radius',(-P).pos(),4.)
  add('smoothK',K.left(self.D),reg)
  add('smoothN',n.left(self.D),reg*.6)
  add('positivity',(-K*self.sign).pos(),.12)
  add('smooth',dl-self.mesh,reg)
  vec=np.concatenate([e.v.ravel() for e in err])
  mat=sp.vstack([e.J for e in err],format='csc') if grad else None
  obs=dict(gap=gap.v.item(),axes=(L.v.item(),T.v.item()),H=zs.v[0,0],Y=dl.v.sum(),Q=P.v[-1,0],peak=spec.v.max(),a_min=A.v.min(),
           sign_m=(M.v.min(),M.v.max()),signs=int(np.count_nonzero(np.diff(np.sign(K.v.ravel())))),groups=groups)
  return vec,mat,obs

def run(g,steps):
 # Damped Gauss-Newton in a sparse, row-scaled least squares problem.
 x=g.x0
 mu=.002
 targets=[.085,.22,.4,.6,.8,1,1.15,1.30,1.45,1.6,1.75,1.9,2.1,2.3,2.5,2.7,2.9,3.01]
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
         loss=vec@vec,obs=obs,check=(extra['peak'],extra['groups']['det']),
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>950:break
 return x

if __name__=='__main__':
 k,t,size,E,J,steps,ratio=map(float,sys.argv[1:])
 g=Grid(k,t,int(E),int(J),size)
 run(g,int(steps))
