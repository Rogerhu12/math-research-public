"""Signed time polynomials with exact axis exchange on a shared free first form.
Tests at finite resolution only. Arguments reference_index signed_time_degree radial_order even_mode_count.
"""
import sys, hashlib, json, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve
from math import pi
start=time.monotonic()
def log(tag,**kw):
 print(int(sys.argv[1])+10,tag,json.dumps(kw,separators=(',',':')),flush=True)

REFS=[[0.3572532479,-0.433848721,0.1014074326,0.0711790919,0.0161208266,0.0176546693,-0.0020871837,0.0036830869,-0.0267047797],[0.3572634515,-0.3886191715,0.1410971847,0.0163356001,-0.0263654554,0.0223173344,0.0021538089,0.0151508382,-0.0190368895],[0.3171332897,-0.3991356506,0.1699651157,0.0047914712,-0.0178048254,0.0307542707,-0.0331231955,0,-0.0140906002],[0.3198156079,-0.3953714506,0.1615554052,0.0063896525,-0.0063853672,0.0027141163,-0.0130012922,0.0207746091,-0.0325302039]]

REFS.extend([[.2956578,-.40,.18,0,0,0,0,0,0],[.332376,-.38,.16,0,0,0,0,0,0]])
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
 put(2,-2,0,0,3,0)
 B=n*(m+1)
 for i in range(m+1):
  for j in range(n):
   put(0,i*n+j,2*i+1,3,2,j)
   put(1,B+i*n+j,2*i+1,3,2,j)
   put(2,2*B+i*n+j,2*i,2 if i<=1 else 4,3,j)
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
  return sol if full else sol.y[3,-1]
 d=brentq(shoot,ref[0]-.005,ref[0]+.005,xtol=1.e-13)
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
  put(base,2,H-h-H*o**3,-s+3*H*o**2*v,-c*k+3*H*(o**3-2*v*v*o),0)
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
 def __init__(self,n,m,d,nt,nq,ns):
  self.t=np.arange(1,nt+1)*pi/(2*nt)
  self.q,self.w,self.I=integ(nq)
  self.M=basis(n,m,self.t,self.q)
  self.ns,self.n,self.m,self.d=ns,n,m,d
  self.phase=np.arange(ns+1)*pi/(2*ns)
  self.W=np.cos(self.phase[:,None]*np.arange(d+1))
  self.z=np.cos(self.phase)
  self.samples=(ns+1)*nt*(nq+1)
  B=n*(m+1)
  self.V=[]
  self.scale=[]
  # Odd horizontal frequencies are paired across axes.
  # Vertical frequency 2i occurs only for k+i even.
  for k in range(d+1):
   P=np.eye(3*B+1)
   P[B:2*B,:B]=np.diag(np.repeat((-1.)**(k+np.arange(m+1)),n))
   indices=[*range(B)]
   for i in range(k%2,m+1,2):
    indices.extend(range((2*(m+1)+i)*n,(2*(m+1)+i+1)*n))
   if k%2==0:indices.append(3*B)
   self.V.append(P[:,indices])
   scales=np.tile((1+np.arange(n)**2)[None,:]/12+.22*np.arange(m+1)[:,None]**2,(3,1))
   self.scale.extend((np.r_[scales.ravel(),.12][indices]+.03*k*k))
  self.scale=np.array(self.scale)
  self.cols=[np.hstack([p*f for p,f in zip(self.V,row)]) for row in self.W]
  self.idx=self.V[0].shape[1]-1
  self.sint=np.sin(self.t)[:,None,None]

 # Planar geodesic waist. Prescribe all real positions, their q and qq derivatives.
 def set_amplitude(self,lam):
  amps=np.array([1.28619412,.724720778,.2500353,.037422756,-.001760711,.000013836,-.001126132,-.001045207])
  idx=np.arange(1,len(amps)+1)
  coeff=amps*lam**idx
  n=2*idx
  R=self.ref_r[-1,0,0]
  C=R+lam*lam*(.70489425*self.radius-R)
  self.eta=C*coeff[0]/(3*self.linear[0,0,-1,0])
  integr=np.polynomial.legendre.leggauss(40)
  def normal(q):
   u=q[...,None]*n
   val=np.sin(u)*coeff/n; grad=np.cos(u)*coeff
   even=q+val[...,1::2].sum(axis=-1)
   odd=val[...,0::2].sum(axis=-1)
   de=1+grad[...,1::2].sum(axis=-1)
   do=grad[...,0::2].sum(axis=-1)
   t=1j*self.z.reshape((-1,)+(1,)*q.ndim)
   f=1
   for k in range(12,0,-1):f=1+t*odd*f/k
   from math import factorial
   df=f-(t*odd)**12/factorial(12)
   a=np.exp(1j*even)
   return a*f,a*(1j*de*f+t*do*df)
  q=self.q
  def intg(lo,hi):
   z,w=integr
   p=(hi+lo)[...,None]*.5+(hi-lo)[...,None]*(.5*z)
   return .5*(hi-lo)*(normal(p)[0]@w)
  x=intg(q,pi/2).imag
  y=intg(0,q).real
  N,Nq=normal(q)
  value=C*np.array([[x,y],[-N.imag,N.real],[-Nq.imag,Nq.real]])
  # All corrections vanish at the waist. The mean s^3 extension is C^2 at the pole.
  basis=self.base[None]+self.eta*self.z[:,None,None,None,None]*self.linear[None]
  D=value.transpose(2,0,1,3)-basis[:,[0,2,5]][:,:,:2,-1,:]
  sn=np.sin(self.t);cs=np.cos(self.t)
  f1=sn**3;f2=3*sn**2*cs;f3=6*sn*cs**2-3*sn**3
  self.goal=.995*(x[0,0]-y[0,-1])*C/(2*self.radius)
  for k,(l,f) in enumerate([(0,f1),(0,f2),(1,f1),(0,f3),(1,f2),(2,f1)]):
   basis[:,k,:2]+=D[:,l,:,None,:]*f[:,None]
  self.path=basis
 def v(self,x,j):
  return (self.path[j]+self.M[...,:-1]@(self.cols[j]@x))[...,None]
 def ref(self,q,sign):
  return sign*q[:,::-1,:]
 def mean(self,values,sign):
  # Quadrature mean over the full Chebyshev period by axis exchange.
  q=sum(values)-.5*(values[0]+values[-1])
  return (q+self.ref(q,sign))/(2*self.ns)
 def macro(self,x,v,full):
  X=v[0][0]
  c=self.cols[0]
  d=X[0,-1,0,0]-X[1,-1,-1,0]
  rr=dot(X,X)
  i,j=np.unravel_index(rr[:,:,0].argmax(),rr.shape[:2])
  R=np.sqrt(rr[i,j,0])
  H=(c@x)[-1]
  if full:
   dX=self.M[0,...,:-1]
   dd=(dX[0,-1,0]-dX[1,-1,-1])@c
   dR=dot(X[:,i,j],dX[:,i,j])@c/R
   if H>R:dR=c[-1]
   return d,max(H,R),dd,dR
  return d,max(H,R)
 def strains(self,v):
  T,Q=v[1],v[2]/self.ref_r
  return [dot(T,T),dot(T,Q),dot(Q,Q)]
 def calc(self,x):
  V=[self.v(x,i) for i in range(self.ns+1)]
  d,R=self.macro(x,V,False)
  A=np.array([self.strains(v) for v in V])
  E,F,G=[self.mean(A[:,i],j) for i,j in enumerate((1,-1,1))]
  D=E*G-F*F
  data=[]
  for j,v in enumerate(V):
   a,b,c=A[j]-[E,F,G]
   T=.5*(a*G+c*E-2*b*F)/D
   err=np.abs(T)+np.sqrt(np.maximum(0,T*T-(a*c-b*b)/D))
   k,l=curvature(v)
   X,U,W=v[:3]
   support=dot(X,cross(U,W))/self.sint
   peak=np.unravel_index(err.argmax(),err.shape)
   data.append([err.max(),max(k.max(),-l.min()),support.min(),self.t[peak[0]],self.q[peak[1]]])
  data=np.array(data)
  i=data[:,0].argmax()
  return dict(R=R,mark=d/(2*R),ppm=1.e6*data[i,0],peak=[self.z[i],*data[i,3:]],focal=data[:,1].max()*R/5,support=data[:,2].min(),minD=D.min(),dev=np.max(np.abs(E-1)))
 def residual(self,x,target,mu,x0,curv,full=False):
  target=min(target,self.goal)
  V=[self.v(x,i) for i in range(self.ns+1)]
  if full:d,R,dd,dR=self.macro(x,V,True)
  else:d,R=self.macro(x,V,False)
  sh=np.sqrt(self.samples)
  reg=mu*sh*self.scale
  A=np.array([self.strains(v) for v in V])
  parts=[np.array([2*sh*(min(0,d-2*target*R))]),reg*(x-x0)]
  if full:
   rows=[2*sh*((dd-2*target*dR)*(d<2*target*R)),np.diag(reg)]
   M=self.M[...,:-1]
   dX,dT,dQ=M[:3]; dQ=dQ/self.ref_r
  for side,sign,fac in [(0,1,1.),(1,-1,np.sqrt(2)),(2,1,1.)]:
   avg=self.mean(A[:,side],sign)
   parts.append(fac*(A[:,side]-avg))
   # Control the common material gauge near degeneration, weakly pin E,F.
   if side<2:parts.append((.024 if side==0 else .012)*(avg-(1-side)))
   if full:
    aux=[]
    for v,col in zip(V,self.cols):
     U=v[1];W=v[2]/self.ref_r
     y=[lambda:2*dot(U,dT),lambda:dot(U,dQ)+dot(W,dT),lambda:2*dot(W,dQ)][side]()
     aux.append(y@col)
    aux=np.array(aux)
    avg1=self.mean(aux,sign)
    rows.append(fac*(aux-avg1))
    if side<2:rows.append((.024 if side==0 else .012)*avg1)
  for v,col in zip(V,self.cols):
   X,T,Q=v[:3]
   k,l=curvature(v)
   for sign,f in [(1,k),(-1,l)]:
    mask=sign*f[:,:,0]*R/5>.98
    if mask.any():
     parts.append(curv*(sign*R*f[mask]/5-.98))
     if full:
      w=v[:,:,mask]+1.e-24j*M[:,:,mask]
      df=(curvature(w)[int(sign<0)].imag/1.e-24)@col
      rows.append(curv*sign/5*(f[mask]*dR+R*df))

   N=cross(T,Q)
   def support(x,w,r,a):
    l=np.sqrt(dot(w,w))
    e=w[0]**2+w[1]**2
    return ((x[0]*w[0]+x[1]*w[1])*l-.203*r*e)/(a**4+e)
   J=support(X,N,R,self.sint)
   mask=J[:,:,0]<.002
   if mask.any():
    parts.append(curv*(.002-J[mask]))
    if full:
     dN=cross(M[1],Q)+cross(T,M[2])
     hc=1.e-24j
     dJ=support(X[:,mask]+hc*(dX[:,mask]@col),
                N[:,mask]+hc*(dN[:,mask]@col),R+hc*dR,np.broadcast_to(self.sint,J.shape)[mask]).imag/hc.imag
     rows.append(-curv*dJ)
  f=np.concatenate([v.ravel() for v in parts])
  if not full:return f
  return f,np.vstack([v.reshape(-1,len(x)) for v in rows])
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



def time_test(grid,x):
 # Time estimates (2) and (3) in R940-one-common-time-moment, at spatial sites only.
 ns=grid.ns
 d=max(12,grid.d)
 N=ns*2
 h=pi/N
 assert N>4*d
 j=np.arange(N+1)
 W=np.cos(h*np.outer(j,j))
 w=np.ones(N+1);w[[0,-1]]=.5
 def second(y,parity,m):
  assert m<N
  full=np.concatenate((y,parity*y[ns-1::-1,:,::-1]))
  D=(W[:ns+1,:m+1]*(-j[:m+1]**2*w[:m+1]))@(W[:m+1]*(2*w/N))
  return (D@full.reshape(N+1,-1)).reshape(y.shape)
 v=np.array([grid.v(x,i) for i in range(ns+1)])
 _,radius=grid.macro(x,v,False)
 X,T,Q,U,B,Y=np.moveaxis(v,0,2)
 Q=Q/grid.ref_r
 B=B/grid.ref_r
 Y=Y/(grid.ref_r**2)
 a,b,c=dot(T,T),dot(T,Q),dot(Q,Q)
 e,f,g=[grid.mean(z,p) for z,p in zip((a,b,c),(1,-1,1))]
 det=e*g-f*f
 C=cross(T,Q)/np.sqrt(det)
 def eig(A,B,C):
  t=.5*(A*g+C*e-2*B*f)/det
  gap=np.sqrt(np.maximum(0,t*t-(A*C-B*B)/det))
  return [t-gap,t+gap]
 def norm(a,b,c):return np.maximum(*[s*z for s,z in zip((-1,1),eig(a,b,c))])
 def cost(arr,m):
  return np.max(norm(*[second(y,sign,m) for y,sign in zip(arr,(1,-1,1))]),axis=0)/np.cos(m*h/2)
 def pressure(low,dd):
  return np.min(low)-np.max(dd)*(h*h/8)
 res=[a-e,b-f,c-g]
 raw=np.max(norm(*res),axis=0)
 err=np.max(np.minimum(raw/np.cos(d*h),raw+h*h*cost(res,2*d)/8))
 def pair(low,dd):
  # Condition (3), with the support scaled by positive sin(t)^2.
  root=np.sqrt(np.maximum(0,low))
  return min(low.min(),.25*np.min((root[1:]+root[:-1])**2-h*h*dd/2))
 rho=radius/5
 ru=(1-err)*a
 rv=(1-err)*b
 rw=(1-err)*c
 shape=[]
 for s in (-rho,rho):
  arr=[ru+s*dot(C,U),rv+s*dot(C,B),rw+s*dot(C,Y)]
  shape.append(pair(eig(*arr)[0],cost(arr,3*d)))
 C[2]=0
 J=((1-err)*dot(C,X)-rho*dot(C,C))/(grid.sint**2)
 Jdd=np.max(np.abs(second(J,1,4*d)),axis=0)/np.cos(2*d*h)
 H=np.array([(z@x)[-1] for z in grid.cols])[:,None,None,None]-rho
 Hdd=np.max(np.abs(second(H,1,d)),axis=0)/np.cos(.5*d*h)
 return dict(clock_ppm=1.e6*err,cylinder=pair(J,Jdd),curvature_margin=min(shape),polar=pair(H,Hdd))

def run(b,d,n,m):
 _,load=seed(b,d,n,m)
 g=Grid(n,m,d,2*n,2*m+2,max(d+1,7))
 check=Grid(n,m,d,3*n+1,3*m+3,48)
 load(g);load(check);check.radius=g.radius
 u0=g.linear[0,0,-1,0]-g.linear[0,1,-1,-1]
 x=np.zeros(len(g.scale))
 x[g.idx]=g.height
 init=x.copy()
 log('AIM',gain=u0,d=d,dim=len(x))
 g.set_amplitude(.05/u0)
 test=np.cos(np.arange(len(x)))
 f,J=g.residual(x,.02,1.e-5,init,.2,True)
 h=1.e-7
 def q(t):return g.residual(x+t*test,.02,1.e-5,init,.2)
 diff=(q(h)-q(-h))/(2*h)
 log('CHECK',rel=np.linalg.norm(diff-J@test)/np.linalg.norm(diff),seed=check.calc(init))
 last=0;sec=np.zeros_like(x)
 sha=hashlib.sha256()
 for target in [.025,.06,.09,.115,.14,.17,.205,.24,.27,.302]:
  eta=target/.302
  g.set_amplitude(eta);check.set_amplitude(eta)
  xprev=x
  x=g.run(x+.9*(target-last)*sec,init,target,1.e-5,.56,20)
  x=g.run(x,init,target,2.e-7,.9,30)
  delta=(x-xprev)/(target-last)
  sec=.85*delta+.15*sec
  last=target
  coarse=g.calc(x);fine=check.calc(x)
  sha.update(x.astype('<f8').tobytes())
  log('STEP',goal=target,fit=coarse['ppm'],fitfocus=coarse['focal'],time=time.monotonic()-start,**fine,**time_test(check,x))
  if fine['minD']<.008 or fine['focal']>10:break
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
if __name__=="__main__":
 run(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
