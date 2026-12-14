"""Radially local signed Cartesian movies and common first-form tests.
Arguments: case index, time degree, angular half order, freeze flag. Case zero rebuilds the baseline.
"""
import sys, hashlib, time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from math import pi
import r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric as core
from r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric import dot,cross,curvature,log
start=time.monotonic()

def splines(n,m,d):
 # Independent controls. Equatorial order two imposed on the vertical field.
 p=4
 grid=np.linspace(0,1,n+1)
 grid=(grid+.23*np.sin(pi*grid))*pi/2
 if n==23:
  old=np.linspace(0,1,16)
  old=(old+.23*np.sin(pi*old))*pi/2
  grid=np.sort(np.r_[old,.5*(old[5:13]+old[6:14])])
 knots=np.r_[[0.]*p,grid,[pi/2]*p]
 N=n+p
 coef=[]
 mode=[]
 def put(j,h,k,vert,c=None):
  mode.append((h,k,int(vert)))
  v=np.zeros(N);v[j]=1.
  if c is not None:v[j+1]=c
  coef.append(v)
 for k in range(0,d+1,2):put(0,0,k,True,1.)
 for k in range(d+1):put(2,k%2,k,True)
 ratio=(grid[-2]-grid[-3])/(grid[-1]-grid[-2])
 for j in range(3,N-1):
  for i in range(m+1):
   for k in range(d+1):
    put(j,i,k,False,1. if j==N-2 else None)
    if (i+k)%2==0 and j<N-2:
     put(j,i,k,True,1./(2+ratio) if j==N-3 else None)
 return grid,BSpline(knots,np.array(coef).T,p),np.array(mode)

class Panel:
 fixed=None
 boost=0.
 def __init__(self,model,t,last):
  self.t,self.q=t,model.q
  self.ns=model.ns
  self.M=np.empty((6,3,len(t),len(self.q),1))
  model.load(self)
  # Reference enters exactly once. This basis moves heights at the pole freely.
  self.base[0,2]+=self.height*np.cos(t)[:,None]
  self.base[1,2]-=self.height*np.sin(t)[:,None]
  self.base[3,2]-=self.height*np.cos(t)[:,None]
  self.R,self.last=model.R,last
  self.sint=np.sin(t)[:,None,None]
  self.samples=len(t)*len(self.q)*(self.ns+1)
  sx=model.bs(t)
  self.cols=np.flatnonzero(np.max(np.abs(sx),axis=0)>0.)
  ix=self.cols
  hf,k,vert=model.mode[ix].T
  self.time=np.cos(model.phase[:,None]*k)
  self.M=np.zeros((6,3,len(t),len(self.q),len(ix)))
  for u in range(3):
   mask=vert==(u==2)
   jx=np.flatnonzero(mask); h=2*hf[jx]+int(u!=2)
   z=self.q[:,None]*h
   sig=(-1.)**(hf[jx]+k[jx]) if u==1 else 1.
   ah=np.sin(z) if u==1 else np.cos(z)
   bh=(np.cos(z) if u==1 else -np.sin(z))*h
   for a,(l,w) in enumerate(((0,ah),(1,ah),(0,bh),(2,ah),(1,bh),(0,-ah*h*h))):
    self.M[a,u][...,jx]=(model.bs(t,l)[:,ix[jx]][:,None,:]*(sig*w)[None,:,:])
 def set_amplitude(self,v):self.eta=v
 def at(self,x):
  z=np.moveaxis(self.M@((self.time*x[self.cols]).T),-1,2)
  return (z+self.base[:,:,None]+self.eta*self.linear[:,:,None]*self.tau[:,None,None])[...,None]
 def mean(self,y,p):
  q=y.sum(axis=0)-.5*(y[0]+y[-1])
  return (q+p*q[:,::-1])/(2*self.ns)
 def eval(self,x,target,curv,full,gauge):
  v=self.at(x)
  X,T,Q,TT,TQ,QQ=v
  R=self.R
  U=Q/self.ref_r
  D=self.M.shape[-1]
  rows=[]
  parts=[]
  if full:
   M=self.M[:,:,None]
   dT,dU=M[1],M[2]/self.ref_r
   weight=self.time[:,None,None,:]

  # Local orthonormalization in the evolving mean tensor.
  a,b,c=dot(T,T),dot(T,U),dot(U,U)
  e,f,g=self.mean(a,1),self.mean(b,-1),self.mean(c,1)
  if self.fixed is not None:e,f,g=self.fixed
  line=f/e
  h=g-line*f
  A=a/e-1.
  B=np.sqrt(2.)*(b-line*a)/np.sqrt(e*h)
  C=(c-2*line*b+line**2*a)/h-1.
  imp=np.sqrt(1+self.boost*(A*A+B*B+C*C))
  parts.extend([imp*A,imp*B,imp*C,gauge*(e-1),gauge*f])
  if full:
   da=2*dot(T,dT)*weight
   db=(dot(T,dU)+dot(U,dT))*weight
   dc=2*dot(U,dU)*weight
   de,df,dg=self.mean(da,1),self.mean(db,-1),self.mean(dc,1)
   if self.fixed is not None:de*=0;df*=0;dg*=0
   dl=(df-line*de)/e
   dh=dg-2*line*df+line**2*de
   dA=(da-(1+A)*de)/e
   dB=np.sqrt(2.)*(db-line*da-a*dl)/np.sqrt(e*h)-.5*B*(de/e+dh/h)
   dC=(dc-2*line*db+line**2*da-2*(b-line*a)*dl-(1+C)*dh)/h
   di=(self.boost/imp)*(A*dA+B*dB+C*dC)
   rows.extend([imp*dA+di*A,imp*dB+di*B,imp*dC+di*C,gauge*de,gauge*df])
   del da,db,dc
  for i,z in enumerate((e,h)):
   for sign,limit in ((-1.,-.625),(1.,1.62)):
    mask=sign*z[...,0]>limit
    if mask.any():
     parts.append(.09*(sign*z[mask]-limit))
     if full:rows.append(.09*sign*((de if i==0 else dh)[mask]))
  # At time +1 bound the whole radius. Axis exchange covers time -1.
  rr=np.sqrt(dot(X[:,0],X[:,0]))
  mask=rr[:,:,0]>.997*R
  if mask.any():
   parts.append(curv*(rr[mask]-.997*R))
   if full:rows.append(curv*dot(X[:,0][:,mask],self.M[0][:,mask])/rr[mask])
  if self.last:
   d=X[0,0,-1,0,0]-X[1,0,-1,-1,0]
   parts.append(np.array([self.wt*(d-2*R*target)]))
   if full:rows.append(self.wt*(self.M[0,0,-1,0]-self.M[0,1,-1,-1]))
  k,l=curvature(v)
  for sign,f in ((1,k),(-1,l)):
   mask=sign*f[...,0]*R/5>.958
   if mask.any():
    parts.append(curv*(sign*R*f[mask]/5-.958))
    if full:
     i,j,q=np.nonzero(mask)
     A=self.M[:,:,j,q,:]*self.time[i]
     zz=v[:,:,mask]+1.e-24j*A
     df=curvature(zz)[int(sign<0)].imag/1.e-24
     rows.append(curv*sign*R/5*df)
  def support(u,H,s):
   n=cross(H[0],H[1])
   r=np.sqrt(dot(n,n))
   e=n[0]**2+n[1]**2
   return ((u[0]*n[0]+u[1]*n[1])*r-.202*R*e)/(s**4+e)
  J=support(X,(T,Q),self.sint)
  mask=J[...,0]<.008
  if mask.any():
   parts.append(curv*(.008-J[mask]))
   if full:
    i,j,q=np.nonzero(mask)
    A=self.M[:3,:,j,q,:]*self.time[i]
    zz=v[:3,:,mask]+1.e-24j*A
    dJ=support(zz[0],zz[1:3],self.sint[j,0,:]).imag/1.e-24
    rows.append(-curv*dJ)
  y=np.concatenate([p.ravel() for p in parts])
  if full:return y,np.vstack([r.reshape(-1,D) for r in rows])
  return y

class Model:
 fixed=None
 def impose(self,x):
  for p in self.panels:
   z=p.at(x)
   T,Q=z[1],z[2]/p.ref_r
   p.fixed=(p.mean(dot(T,T),1),p.mean(dot(T,Q),-1),p.mean(dot(Q,Q),1))
  self.fixed=[np.concatenate([p.fixed[j] for p in self.panels]) for j in range(3)]
 def __init__(self,b,d,n,m,check=False):
  self.d,self.n,self.m=d,n,m
  self.R=1.055
  self.check=check
  self.ns=4*d+4 if check else d+1
  self.phase=pi*np.arange(self.ns+1)/(2*self.ns)
  self.z=np.cos(self.phase)
  self.q=core.integ(3*m+5 if check else 2*m+1)[0]
  _,self.load=core.seed(b,d,n,m)
  grid,self.bs,self.mode=splines(n,m,d)
  if check:
   # A distinct grid in every span, denser in all three variables.
   self.panels=[]
   for j in range(n):
    t=grid[j]+(grid[j+1]-grid[j])*(.5+np.arange(8))/8
    if j==n-1:t=np.r_[t,grid[j+1]]
    p=Panel(self,t,j==n-1);p.tau=self.z
    self.panels.append(p)
   self.t=np.concatenate([p.t for p in self.panels])
   self.sint=np.sin(self.t)[:,None,None]
   self.ref_r=np.concatenate([p.ref_r for p in self.panels])
   return
  self.panels=[]
  for i in range(n):
   t=grid[i]+(grid[i+1]-grid[i])*np.array([.081,.33,.67,.919,1.])
   t[-1]=grid[i+1]
   p=Panel(self,t,i==n-1)
   p.tau=self.z
   a,b=np.tril_indices(len(p.cols))
   p.band=(p.cols[a]-p.cols[b],p.cols[b])
   p.tri=(a,b)
   self.panels.append(p)
  self.samples=sum(p.samples for p in self.panels)
  p.wt=2*np.sqrt(self.samples)
  self.u0=p.linear[0,0,-1,0]
  self.bw=1+max((p.cols[-1]-p.cols[0]) for p in self.panels)
  self.scale=(1+.2*self.mode[:,0]**2+.05*self.mode[:,1]**2)*np.sqrt(self.samples)
  self.dim=len(self.mode)
 def set_amplitude(self,eta):
  for p in self.panels:p.set_amplitude(eta)
 def eval(self,x,target,mu,curv,full,gauge):
  reg=(mu*self.scale)**2
  y=x@(reg*x)
  if full:
   A=np.zeros((self.bw,self.dim))
   g=x*reg
   A[0]=reg
  for p in self.panels:
   v=p.eval(x,target,curv,full,gauge)
   if full:
    v,J=v
    A[p.band]+=(J.T@J)[p.tri]
    g[p.cols]+=J.T@v
   y+=v@v
  if full:return y,A,g
  return y
 def run(self,x,target,mu,curv,gauge,steps):
  damp=2.e-6
  for i in range(steps):
   old,A,g=self.eval(x,target,mu,curv,True,gauge)
   diag=np.maximum(A[0],1.e-6)
   while damp<1.e7:
    B=A.copy()
    B[0]+=damp*diag
    dx=solveh_banded(B,-g,lower=True,overwrite_ab=True)
    new=x+dx
    err=self.eval(new,target,mu,curv,False,gauge)
    if err<old:
     quality=(old-err)/max(1.e-35,-dx@(g-damp*diag*dx))
     damp=max(1.e-14,damp*(.25 if quality>.75 else 1 if quality>.25 else 3))
     x=new
     break
    damp*=6
   if damp>=1.e7 or old-err<old*1.e-9 or np.linalg.norm(dx)<1.e-13:break
  return x
 def macro(self,x,V,full=False):
  X=V[0][0]
  return X[0,-1,0,0]-X[1,-1,-1,0],max(np.sqrt(dot(X,X).max()),self.H[0])
 def v(self,x,i):return self.V[i]
 mean=core.Grid.mean
 ref=core.Grid.ref
 strains=core.Grid.strains
 def inspect(self,x):
  self.V=np.moveaxis(np.concatenate([p.at(x) for p in self.panels],axis=3),2,0)
  r=self.d//2+1
  self.H=self.panels[0].height+np.cos(self.phase[:,None]*np.arange(0,self.d+1,2))@x[:r]
  data=core.Grid.calc(self,x)
  result=time_test(self,x)
  data["free_avg"]=data['ppm']
  data['ppm']=result.pop("measured")
  return dict(**data,**result)

def time_test(grid,x):
 # Time estimates (2) and (3), at spatial sites only.
 ns=grid.ns
 d=grid.d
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
 if grid.fixed is not None:e,f,g=grid.fixed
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
 H=grid.H[:,None,None,None]-rho
 Hdd=np.max(np.abs(second(H,1,d)),axis=0)/np.cos(.5*d*h)
 return dict(measured=1.e6*raw.max(),clock_ppm=1.e6*err,cylinder=pair(J,Jdd),curvature_margin=min(shape),polar=pair(H,Hdd))

def run(b,d,n,m):
 g=Model(b,d,n,m)
 check=Model(b,d,n,m,True)
 x=np.zeros(g.dim)
 log('AIM',dim=g.dim,bandwidth=int(g.bw),gain=g.u0)
 test=np.cos(np.arange(len(x)))
 g.set_amplitude(.065*g.R/g.u0)
 old,A,grad=g.eval(x,.06,1.e-5,.3,True,.01)
 def q(u):return g.eval(x+u*test,.06,1.e-5,.3,False,.01)
 h=2.e-8
 val=(q(h)-q(-h))/(4*h)
 log("CHECK",rel=abs(val-test@grad)/max(1.e-12,abs(val)))
 last=0;sec=np.zeros_like(x)
 sha=hashlib.sha256()
 for target in [.045,.085,.125,.16,.185,.21,.23,.25,.267,.28,.292,.302]:
  eta=target*g.R/g.u0
  g.set_amplitude(eta);check.set_amplitude(eta)
  prev=x
  x=g.run(x+.88*sec*(target-last),target,1.e-5,.6,.02,18)
  x=g.run(x,target,2.e-7,.9,.008,22)
  sec=.85*(x-prev)/(target-last)+.15*sec
  last=target
  sha.update(x.astype('<f8').tobytes())
  data=check.inspect(x)
  log('STEP',goal=target,time=time.monotonic()-start,**data)
  if data['minD']<.01 or data['focal']>5:break
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
 np.save("six.npy",x,allow_pickle=False)

def lift(x0,g):
 _,old,mode=splines(15,8,7)
 def keys(bs,md):
  return [(int(j),int(h),int(k),int(v)) for j,(h,k,v) in zip(bs.c.argmax(axis=0),md)]
 before=keys(old,mode)
 after=keys(g.bs,g.mode)
 out=dict(zip(after,range(len(after))))
 assert len(set(before))==len(x0)
 assert len(out)==len(after)
 x=np.zeros(g.dim)
 x[[out[k] for k in before]]=x0
 return x

def more(d,m,frozen):
 g=Model(6,d,15,m)
 check=Model(6,d,15,m,True)
 x=lift(np.load("six.npy",allow_pickle=False),g)
 target=.302
 g.set_amplitude(target*g.R/g.u0)
 check.set_amplitude(target*g.R/g.u0)
 if frozen:
  g.impose(x)
  check.impose(x)
 log('AIM',dim=g.dim,bandwidth=int(g.bw),gain=g.u0)
 test=np.cos(np.arange(len(x)))
 old,A,grad=g.eval(x,target,1.e-7,.95,True,.0018)
 def q(u):return g.eval(x+u*test,target,1.e-7,.95,False,.0018)
 h=1.e-9
 val=(q(h)-q(-h))/(4*h)
 log("CHECK",rel=abs(val-test@grad)/max(1.e-12,abs(val)),seed=check.inspect(x))
 sha=hashlib.sha256()
 for i,(b,c,u,n) in enumerate(((0.,.95,.0018,20),(.4e6,1.1,.0007,18),(4.e6,2.,.0001,22))):
  for p in g.panels:p.boost=b
  x=g.run(x,target,1.e-7,c,u,n)
  sha.update(x.astype('<f8').tobytes())
  data=check.inspect(x)
  log('STEP',goal=i+1,time=time.monotonic()-start,**data)
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
 np.save("ten.npy",x,allow_pickle=False)

def expand(x,g):
 _,bs,mode=splines(15,10,10)
 p=g.bs.k
 points=np.array([np.mean(g.bs.t[j+1:j+1+p]) for j in range(len(g.bs.c))])
 dense=BSpline(g.bs.t,np.eye(len(g.bs.c)),p)
 ordered=sorted(set(tuple(a) for a in g.mode))
 where={a:i for i,a in enumerate(ordered)}
 def control(B,M,X):
  arr=np.zeros((len(B.c),len(ordered)))
  for j,a in enumerate(M):
   arr[:,where[tuple(a)]]+=X[j]*B.c[:,j]
  return arr
 before=control(bs,mode,x)
 interp=BSpline(bs.t,before,p)
 after=np.linalg.solve(dense(points),interp(points))
 y=np.zeros(g.dim)
 for j,a in enumerate(g.mode):
  y[j]=after[np.argmax(g.bs.c[:,j]),where[tuple(a)]]
 rebuilt=control(g.bs,g.mode,y)
 assert np.max(np.abs(rebuilt-after))<1.e-11
 return y

def next_fit(d,m,n,frozen):
 g=Model(6,d,n,m)
 check=Model(6,d,n,m,True)
 x=expand(np.load("ten.npy",allow_pickle=False),g)
 target=.302
 g.set_amplitude(target*g.R/g.u0)
 check.set_amplitude(target*g.R/g.u0)
 if frozen:
  g.impose(x);check.impose(x)
 log("LIFT",d=d,m=m,n=n,frozen=frozen,dim=g.dim,bw=int(g.bw),seed=check.inspect(x))
 sha=hashlib.sha256()
 for i,(b,c,u,k) in enumerate(((3.e6,2.,.0004,18),(3.e7,4.,.0001,18),(3.e8,8.,.00005,18))):
  for p in g.panels:p.boost=b
  x=g.run(x,target,3.e-8,c,u,k)
  sha.update(x.astype('<f8').tobytes())
  data=check.inspect(x)
  log('STEP',goal=i+1,time=time.monotonic()-start,**data)
 log('DONE',digest=sha.hexdigest(),time=time.monotonic()-start)
if __name__=="__main__":
 idx=int(sys.argv[1])
 if idx==0:run(6,7,15,8)
 elif idx==1:more(10,10,0)
 else:next_fit(*(int(y) for y in sys.argv[2:]))
