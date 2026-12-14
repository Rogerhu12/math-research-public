"""Radially local signed Cartesian movies and common first-form tests.
Arguments: reference_index, free_time_degree, radial_spans, even_mode_count, target_waist_gauss_magnitude_times_radius_squared.
"""
import sys, hashlib, time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from math import pi
import r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric as core
from r940_a_time_polynomial_of_actual_mirrored_spheres_with_shared_free_metric import dot,cross,curvature,log
start=time.monotonic()


def prescription(model,lam):
 # Fourier evaluation of the paired waist and inverse-curvature normal acceleration.
 # Constant K on the waist; all angular derivatives here are analytic.
 C0=model.C0
 C=C0+lam*lam*(.70489425*model.R-C0)
 q=model.q
 z=model.z
 idx=np.arange(1,9); n=2*idx
 amps=np.array([1.28619412,.724720778,.2500353,.037422756,-.001760711,.000013836,-.001126132,-.001045207])
 coeff=amps*lam**idx
 K=model.n0/C0/(1+lam**2*((-model.n0/C0)*model.R**2/model.budget-1))
 eta=C*coeff[0]/(3*model.u0)

 # The analytic pairing in R940-degree-seven-normal-curvature.
 # Expand the new rate on a uniform period grid before differentiating in q.
 nt=1024
 phi=np.arange(nt)*pi/nt
 raw=np.cos(phi[:,None]*n)*coeff
 avg=1+raw[:,1::2].sum(axis=-1)
 odd=raw[:,0::2].sum(axis=-1)
 ratio=(avg+odd)/(avg-odd)
 def F(L):
  B=(1+L)/(1-L)
  for j in range(1,4):
   y=2*L*np.cos(j*pi/7)
   B*=(1+L*L+y)/(1+L*L-y)
  M=(1-L**14)/np.sqrt(1+L**28)
  return (1+M*B)/(1+M/B)
 l,u=np.full(nt,-.3005),np.full(nt,.3005)
 for _ in range(52):
  mid=.5*(l+u)
  less=F(mid)<ratio
  l=np.where(less,mid,l);u=np.where(less,u,mid)
 L=(l+u)/2
 assert np.max(np.abs(F(L)-ratio))<1.e-11
 def pack(t):
  a=1-2*t[:,None]*L/(1+L**2)
  for j in range(1,4):
   w=np.exp(1j*j*pi/7)
   a*=np.abs(1-2*t[:,None]*L/(w+L*L/w))**2
  return a*(1+L**14)/np.sqrt(1+L**28)
 x=pack(z);y=pack(-z)
 Pgrid=2*avg*(1+y)/(2+x+y)
 assert np.max(np.abs(Pgrid.mean(axis=-1)-1))<1.e-12
 rel=np.max(np.abs((1+x)*Pgrid/(2*avg)-1))
 assert rel<2.5e-8
 model.reciprocal=rel
 transform=np.fft.rfft(Pgrid,axis=1)/nt
 model.tail=np.max(np.abs(transform[:,97:]))
 b=2*transform[:,1:97].real
 def turn(v):
  w=2*np.arange(1,97)
  h=w[:,None]*v
  s,c=np.sin(h),np.cos(h)
  A=v+(b/w)@s
  return np.exp(1j*A),1+b@c,-(b*w)@s,-(b*w**2)@c
 N,P,Q,U=turn(q)
 assert P.min()>.12
 Ngrid=turn(phi)[0]
 world=np.fft.fft(np.concatenate((Ngrid,-Ngrid),axis=-1),axis=1)/(2*nt)
 freq=np.arange(-193,194,2)
 gamma0=C*(world[:,freq]/freq)@np.exp(1j*np.outer(freq,q))
 gamma=[gamma0,C*1j*N,-C*P*N]
 acc=[N/P,(1j-Q/P**2)*N,(-P-1j*Q/P-U/P**2+2*Q**2/P**3)*N]
 out=[]
 for j in range(3):
  e=1j**j*np.exp(1j*q)
  p=(3*(-1j)**j*np.exp(-1j*q)+(3j)**j*np.exp(3j*q))/4
  D=gamma[j]-C0*e-eta*model.u0*z[:,None]*p
  E=-K*C*acc[j]+model.n0*e-eta*model.v0*z[:,None]*p+3*D
  F=(K*C/P)**2*[1,-2*Q/P,6*(Q/P)**2-2*U/P][j]
  F=F-(model.n0**2 if j==0 else 0)+2*eta*model.n0*model.v0*z[:,None]*(2**j*np.cos(2*q+j*pi/2))
  out.append((D,E,F))
 model.keq=K
 model.Ceq=C
 return eta,out

def splines(n,m,d):
 # Independent controls. Equatorial order two imposed on the vertical field.
 p=4
 grid=np.linspace(0,1,n+1)
 grid=(grid+.23*np.sin(pi*grid))*pi/2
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
 for j in range(3,N-3):
  for i in range(m+1):
   for k in range(d+1):
    put(j,i,k,False)
    if (i+k)%2==0 and j<N-4:
     put(j,i,k,True)
 adj=np.zeros(N)
 adj[-3]=(grid[-1]-grid[-2])*(grid[-1]-grid[-3])/(p*(p-1))
 adj3=np.zeros(N)
 adj3[-4]=-(grid[-1]-grid[-2])*(grid[-1]-grid[-3])*(grid[-1]-grid[-4])/(p*(p-1)*(p-2))
 return grid,BSpline(knots,np.array(coef).T,p),np.array(mode),BSpline(knots,adj,p),BSpline(knots,adj3,p)

class Panel:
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
  return (z+self.adjust+self.base[:,:,None]+self.eta*self.linear[:,:,None]*self.tau[:,None,None])[...,None]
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
  line=f/e
  h=g-line*f
  A=a/e-1.
  B=np.sqrt(2.)*(b-line*a)/np.sqrt(e*h)
  C=(c-2*line*b+line**2*a)/h-1.
  parts.extend([A,B,C,gauge*(e-1),gauge*f])
  if full:
   da=2*dot(T,dT)*weight
   db=(dot(T,dU)+dot(U,dT))*weight
   dc=2*dot(U,dU)*weight
   de,df,dg=self.mean(da,1),self.mean(db,-1),self.mean(dc,1)
   dl=(df-line*de)/e
   dh=dg-2*line*df+line**2*de
   dA=(da-(1+A)*de)/e
   dB=np.sqrt(2.)*(db-line*da-a*dl)/np.sqrt(e*h)-.5*B*(de/e+dh/h)
   dC=(dc-2*line*db+line**2*da-2*(b-line*a)*dl-(1+C)*dh)/h
   rows.extend([dA,dB,dC,gauge*de,gauge*df])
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
 def __init__(self,b,d,n,m,check=False):
  self.d,self.n,self.m=d,n,m
  self.R=1.055
  self.budget=float(sys.argv[5])
  self.check=check
  self.ns=4*d+4 if check else d+3
  self.phase=pi*np.arange(self.ns+1)/(2*self.ns)
  self.z=np.cos(self.phase)
  self.q=core.integ(3*m+5 if check else 2*m+1)[0]
  _,self.load=core.seed(b,d,n,m)
  grid,self.bs,self.mode,self.lift,self.lift3=splines(n,m,d)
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
   self.end_data()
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
  self.end_data()
  self.bw=1+max((p.cols[-1]-p.cols[0]) for p in self.panels)
  self.scale=(1+.2*self.mode[:,0]**2+.05*self.mode[:,1]**2)*np.sqrt(self.samples)
  self.dim=len(self.mode)

 def set_amplitude(self,lam):
  eta,V=prescription(self,lam)
  for p in self.panels:
   p.set_amplitude(eta)
   sn,cs=np.sin(p.t),np.cos(p.t)
   phi=[sn**3,3*sn**2*cs,6*sn*cs**2-3*sn**3]
   p.adjust=np.zeros((6,3,len(self.phase),len(p.t),len(p.q)))
   for j,(k,l) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
    D,E,F=V[l]
    a=phi[k][:,None]*D[:,None]+self.lift(p.t,k)[:,None]*E[:,None]
    p.adjust[j,0]=a.real
    p.adjust[j,1]=a.imag
    p.adjust[j,2]=self.lift3(p.t,k)[:,None]*F[:,None]
 def end_data(self):
  p=self.panels[-1]
  self.u0=p.linear[0,0,-1,0]
  self.v0=p.linear[3,0,-1,0]
  self.n0=-p.base[3,0,-1,0]
  self.C0=p.ref_r[-1,0,0]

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
  k,l=curvature(np.moveaxis(self.V,0,2))
  data['waist_K']=self.keq
  data['reciprocal']=self.reciprocal
  data['tail']=self.tail
  data['waist_error']=np.max(np.abs((k*l)[:,-1,:]-self.keq))
  return data

def run(b,d,n,m):
 g=Model(b,d,n,m)
 check=Model(b,d,n,m,True)
 x=np.zeros(g.dim)
 log('AIM',dim=g.dim,bandwidth=int(g.bw),gain=g.u0,normal=g.n0,budget=g.budget)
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
  eta=target/.302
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
if __name__=="__main__":
 run(*(int(y) for y in sys.argv[1:5]))
