"""A genuine alternating-height static sphere, fitted to one rotational metric."""
import os,sys,json,time,hashlib,resource,gc
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.sparse.linalg import splu
from math import pi
START=time.monotonic()
def log(t,**d):print(t,json.dumps(d),flush=True)
def memory():return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024
def solve_normal(M,B,method):
 stamp=time.monotonic();vector=(np.ndim(B)==1)
 rhs=np.asarray(B,dtype=float).reshape((M.shape[0],-1))
 chosen='SuperLU'
 if method=='cholmod':
  from cvxopt import matrix as cmatrix,spmatrix as cspmatrix,cholmod
  L=sp.tril(M,format='coo')
  C=cspmatrix(cmatrix(L.data),cmatrix(L.row.astype(np.int64)),cmatrix(L.col.astype(np.int64)),M.shape)
  X=cmatrix(rhs)
  try:
   cholmod.linsolve(C,X,uplo='L')
   sol=np.array(X);chosen='CHOLMOD'
  except ArithmeticError:
   sol=splu(M,permc_spec='COLAMD').solve(rhs);chosen='SuperLU after nonpositive Cholesky pivot'
 else:sol=splu(M,permc_spec='COLAMD').solve(rhs)
 defect=M@sol-rhs
 denom=float(np.max(np.asarray(abs(M).sum(axis=1))))*float(abs(sol).max())+float(abs(rhs).max())
 backward=float(abs(defect).max())/max(denom,1.e-300)
 assert np.isfinite(sol).all() and backward<1.e-9
 log('GC_LINEAR_SOLVE',method=chosen,order=M.shape[0],nonzeros=M.nnz,backward_error=backward,seconds=time.monotonic()-stamp)
 return sol[:,0] if vector else sol

def smooth(t):
 if t<=0:return 0.
 if t>=1:return 1.
 a=np.exp(-1/t);b=np.exp(-1/(1-t));return a/(a+b)
def normop(a,b,c):return .5*(np.abs(a+c)+np.sqrt((a-c)**2+4*b*b))
def dot(a,b):return np.sum(a*b,axis=0)
def cross(a,b):return np.cross(a.T,b.T).T

class Reference:
 def __init__(self,cfg):
  self.cfg=cfg;self.L=pi/2;self.cut=cfg.get('polar_cut',.12);self.X=self.L-self.cut
  self.eps=1.e-6
  base=np.array(cfg['reference_profile'],float)
  self.freq=2*np.arange(1,len(base)+1,dtype=float)
  def shoot(p0,full=False):
   self.p=base.copy();self.p[0]=p0
   self.kappa=1+np.dot(self.freq,self.p)
   self.a3=-np.dot(self.freq**3,self.p)/6
   self.a5=np.dot(self.freq**5,self.p)/120
   k=self.kappa;a3=self.a3;t=self.eps
   initial=[1-k*k*t*t/6,k/2+(a3-k**3/6)*t*t/4,
            1+a3/k*t*t,1+(2*a3/(3*k)+k*k/6)*t*t]
   def rhs(t,y):
    R,Z,V1,V2=y;alpha,ap,app=self.angle(t);c=np.cos(alpha);s=np.sin(alpha)
    return [(c-R)/t,(s/t-2*Z)/t,
            (-3*V1+3*s/(k*t)*V2)/t,
            (k*t*t*ap/(R*s*s)*V1-V2)/t]
   sol=solve_ivp(rhs,[self.eps,self.L],initial,method='DOP853',rtol=1.8e-13,atol=2.e-14,
                 max_step=.004,dense_output=True)
   assert sol.success
   if full:return sol
   return 2*k*self.L**3*sol.y[2,-1]/3
  bracket=cfg.get('shoot_bracket',[.088039969084,.088039969086])
  p0=brentq(lambda p:shoot(p),*bracket,xtol=3.e-15)
  self.solution=shoot(p0,True);self.q=1/self.kappa;self.C=1/self.cut
  self.H=self.L*self.L*self.solution.y[1,-1]
  grid=np.linspace(0.,self.L,4097);aa=self.angle(grid)[1]
  turns=[brentq(lambda t:self.angle(t)[1],a,b,xtol=2.e-14) for a,b,fa,fb in zip(grid[:-1],grid[1:],aa[:-1],aa[1:]) if fa*fb<0]
  self.breaks=np.sort([self.L-t for t in turns if self.L-t<self.X])
  gg=self.geometry(np.array([0.]),np.array([-1.]))
  self.waist_M=float(gg['M'][0])
  log('REFERENCE',profile=self.p.tolist(),kappa=self.kappa,cut=self.cut,X=self.X,
      height=self.H,waist_radius=float(gg['r'][0]),waist_M=self.waist_M,
      waist_u=float(gg['u'][0]),waist_w=float(gg['w'][0]),turns=turns,seconds=time.monotonic()-START)
 def angle(self,t):
  t=np.asarray(t);shape=t.shape
  x=np.outer(self.freq,t.ravel())
  a=t.ravel()+self.p@np.sin(x)
  ap=1+(self.p*self.freq)@np.cos(x)
  app=-(self.p*self.freq**2)@np.sin(x)
  return [z.reshape(shape) for z in [a,ap,app]]
 def geometry(self,x,rho):
  x=np.asarray(x);rho=np.asarray(rho);t=np.where(rho<0,self.L-x,self.cut*rho)
  regular=t>=self.eps;k=self.kappa;a3=self.a3;a5=self.a5
  R=np.empty_like(t);Z=R.copy();V1=R.copy();V2=R.copy()
  if regular.any():R[regular],Z[regular],V1[regular],V2[regular]=self.solution.sol(t[regular])
  h=~regular;s=t[h]
  R[h]=1-k*k*s*s/6+(-k*a3+k**4/24)*s**4/5
  Z[h]=k/2+(a3-k**3/6)*s*s/4+(a5-k*k*a3/2+k**5/120)*s**4/6
  V1[h]=1+a3/k*s*s
  V2[h]=1+(2*a3/(3*k)+k*k/6)*s*s
  r=t*R;drop=t*t*Z;u=2*k*t**3*V1/3;f=2*t*V2
  alpha,ap,app=self.angle(t);si=np.sin(alpha);co=np.cos(alpha)
  ar=np.empty_like(t);art=ar.copy();artt=ar.copy();A=ar.copy();Ax=ar.copy();M=ar.copy();Mx=ar.copy();w=ar.copy()
  large=t>=1.e-5
  rr=r[large];ss=si[large];cc=co[large];uu=u[large];ff=f[large];kk=ap[large];kkp=app[large]
  ww=(rr*ff+3*uu*cc/ss)/4;w[large]=ww
  D=kk*rr-ss
  ar[large]=ss/rr;art[large]=cc*D/rr**2
  artt[large]=-ss*kk*D/rr**2+cc*kkp/rr-2*cc*cc*D/rr**3
  A[large]=3*uu/(rr*rr*ss)
  Ax[large]=-3*(ss*ff-uu*(2*cc/rr+kk*cc/ss))/(rr*rr*ss)
  M[large]=6*(uu*cc/ss-ww)/rr**2
  Mx[large]=6*(uu*kk/(ss*ss)+2*cc/rr*(uu*cc/ss-ww))/rr**2
  small=~large;ss=t[small];a4=a5-2*k*k*a3/15
  ar[small]=k+a3*ss**2+a4*ss**4;art[small]=2*a3*ss+4*a4*ss**3;artt[small]=2*a3+12*a4*ss**2
  A[small]=2+k*k*ss**2;Ax[small]=-2*k*k*ss
  M[small]=-2-(k*k+2*a3/k)*ss**2;Mx[small]=2*(k*k+2*a3/k)*ss
  w[small]=ss*ss+(a3/(3*k)-k*k/6)*ss**4
  return dict(t=t,r=r,z=self.H-drop,rx=-co,zx=si,rxx=-si*ap,zxx=-co*ap,
              ar=ar,arx=-art,arxx=artt,K=ar*ap,R=R,cos=co,u=u,w=w,A=A,Ax=Ax,M=M,Mx=Mx,N=-ap*A/ar)
 def basis(self,rho,power,kind=None):
  rho=np.asarray(rho);v=rho**power
  dx=np.zeros_like(rho) if power==0 else -power/self.cut*rho**(power-1)
  dxx=np.zeros_like(rho) if power<2 else power*(power-1)/self.cut**2*rho**(power-2)
  if kind!='a':return [v,dx,dxx]
  g=self.geometry(np.zeros(len(rho)),rho);a=self.q*g['ar'];ax=self.q*g['arx'];axx=self.q*g['arxx']
  return [a*v,ax*v+a*dx,axx*v+2*ax*dx+a*dxx]

class Radial:
 def __init__(self,ref,knots,even,power,x,rho,kind=None):
  self.kind=kind
  self.even=even;self.power=power;self.knots=knots
  tt=np.r_[np.repeat(0.,6),knots[1:-1],np.repeat(ref.X,6)]
  nb=len(tt)-6;B=BSpline(tt,np.eye(nb),5)
  start=[1] if even else [0,2]
  L=np.vstack([B(0,j) for j in start]+[B(ref.X,j) for j in range(3)])
  piv=([1] if even else [0,2])+[nb-3,nb-2,nb-1]
  free=np.array([j for j in range(nb) if j not in piv])
  self.np=ref.cfg['pole_terms'];nt=self.np
  self.n=len(free)+nt
  Q=np.zeros((nb,self.n));Q[free,np.arange(len(free))]=1.
  Q[piv,:len(free)]=-np.linalg.solve(L[:,piv],L[:,free])
  ending=np.array([ref.basis(np.array([1.]),power+2*j,kind) for j in range(nt)]).reshape(nt,3).T
  Z=np.vstack([np.zeros((len(start),nt)),ending])
  Q[piv,-nt:]=np.linalg.solve(L[:,piv],Z)
  assert np.max(abs(L@Q-np.c_[np.zeros((len(start)+3,len(free))),Z]))<2.e-7
  self.Q=Q;self.B=B;self.ref=ref
  self.P=self.evaluate(x,rho)
  self.waist=np.asarray(B(0,0)@Q)
 def evaluate(self,x,rho):
  result=[];inside=rho<0
  for order in range(3):
   P=np.zeros((len(x),self.n))
   P[inside]=self.B(x[inside],order)@self.Q
   for j in range(self.np):P[~inside,-self.np+j]=self.ref.basis(rho[~inside],self.power+2*j,self.kind)[order]
   P[np.abs(P)<2.e-15]=0.
   result.append(sp.csr_matrix(P))
  return result
def diag(v):return sp.diags(v,format='csr')
def metric_profiles(ref,x,rho):
 inside=rho<0
 H=np.zeros((len(x),4));Hx=H.copy()
 def step(z):
  out=np.zeros_like(z);der=out.copy();out[z>=1]=1.
  mask=(z>0)&(z<1);q=z[mask]
  a=np.exp(-1/q);b=np.exp(-1/(1-q));s=a/(a+b)
  out[mask]=s;der[mask]=s*(1-s)*(q**-2+(1-q)**-2)
  return out,der
 xx=x[inside]
 for j,(center,width) in enumerate(ref.cfg['metric_profiles']):
  z=(xx-center)/width;mask=abs(z)<1;u=z[mask];value=np.exp(1-1/(1-u*u))
  vals=np.zeros_like(xx);ders=vals.copy();vals[mask]=value
  ders[mask]=-2*u*value/(width*(1-u*u)**2)
  H[inside,j]=vals;Hx[inside,j]=ders
 q,dq=step((xx-.95)/.4);H[inside,2]=1-q;Hx[inside,2]=-dq/.4
 t=(ref.L-xx)/ref.cut;q,dq=step((t-1)/1.8)
 H[inside,3]=t*t*(1-q);Hx[inside,3]=(-2*t*(1-q)+t*t*dq/1.8)/ref.cut
 H[~inside,3]=rho[~inside]**2;Hx[~inside,3]=-2*rho[~inside]/ref.cut
 if ref.cfg.get('belt_metric_polynomials'):
  center,width=ref.cfg['metric_profiles'][0];v=(xx-center)/width
  base=H[inside,0].copy();der=Hx[inside,0].copy()
  H[inside,1]=base*v;Hx[inside,1]=der*v+base/width
  H[inside,2]=base*(2*v*v-1);Hx[inside,2]=der*(2*v*v-1)+4*base*v/width
 return H,Hx


class LocalAngular:
 def __init__(self,cfg,ref,x,rho,theta):
  spec=cfg['local_angular'];lo,hi=spec['radial_range'];nr=spec['radial_spans'];na=spec['angular_spans']
  assert 0.<cfg.get('waist_width',.3)<lo<hi<ref.X
  self.lo=lo;self.hi=hi
  rk=np.r_[np.repeat(lo,6),np.linspace(lo,hi,nr+1)[1:-1],np.repeat(hi,6)]
  nb=len(rk)-6;self.RB=BSpline(rk,np.eye(nb)[:,3:-3],5,extrapolate=False)
  self.nr=nb-6;self.TB={};self.nt={};self.sl={};self.maps={}
  R=[]
  inside=(rho<0)&(x>=lo)&(x<=hi)
  for order in range(3):
   P=np.zeros((len(x),self.nr));P[inside]=self.RB(x[inside],order);R.append(sp.csr_matrix(P))
  ak=np.r_[np.repeat(0.,6),np.linspace(0.,pi/2,na+1)[1:-1],np.repeat(pi/2,6)]
  nb=len(ak)-6;B=BSpline(ak,np.eye(nb),5);at=0
  for kind in ['a','m']:
   if kind=='m':
    L=np.vstack([B(0.,0),B(0.,2),B(pi/2,0),B(pi/2,2)])
    piv=[0,2,nb-3,nb-1]
   else:
    L=np.vstack([B(0.,1),B(pi/2,1)])
    piv=[1,nb-2]
   free=np.array([j for j in range(nb) if j not in piv])
   Q=np.zeros((nb,len(free)));Q[free,np.arange(len(free))]=1.
   Q[piv]=-np.linalg.solve(L[:,piv],L[:,free])
   assert np.max(abs(L@Q))<1.e-7
   T=BSpline(ak,Q,5);self.TB[kind]=T;self.nt[kind]=len(free)
   count=self.nr*len(free);self.sl[kind]=slice(at,at+count);at+=count
   for dx,dt in [(0,0),(1,0),(0,1),(0,2)]:
    self.maps[kind,dx,dt]=sp.kron(R[dx],sp.csr_matrix(T(theta,dt)),format='csr')
  self.nv=at
  log('GC_LOCAL_ANGULAR_DESIGN',radial_range=[lo,hi],radial_spans=nr,angular_spans=na,
      variables=at,radial_basis=self.nr,angular_basis=self.nt)
 def recovery_setup(self,u,theta):
  self.coeff={k:u[sl].reshape(self.nr,self.nt[k]) for k,sl in self.sl.items()}
  self.evaltheta={k:[self.TB[k](theta,dt).T for dt in range(3)] for k in self.sl}
 def recovered(self,x):
  if not self.lo<=x<=self.hi:return None
  row=self.RB(x)
  return {k:[(row@self.coeff[k])@v for v in self.evaltheta[k]] for k in self.sl}


class GCSystem:
 def __init__(self,cfg,ref,knots,check=False):
  self.cfg=cfg;self.ref=ref;self.knots=knots;self.e=0.
  off=np.array(cfg['check_offsets'] if check else cfg['offsets'])
  xi=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*off).ravel(),ref.X])
  pr=np.unique(np.r_[np.linspace(0.,1.,cfg['check_pole'] if check else cfg['pole_intervals']),.0001,.001,.01,.03])
  self.x=np.r_[xi,np.zeros(len(pr))];self.rho=np.r_[np.full(len(xi),-1.),pr]
  self.nr=len(self.x);self.na=cfg['check_angles'] if check else cfg['angles']
  if cfg.get('_restore_only'):self.na=min(9,self.na)
  self.theta=np.linspace(0.,pi/2,self.na)
  self.nsites=self.nr*self.na;self.fields=[];at=0;radial_cache={}
  for kind,n in [('a',j) for j in range(cfg['harmonics']+1)]+[('m',j) for j in range(1,cfg['harmonics']+1)]+[('n',j) for j in range(cfg['harmonics']+1)]+[('h',0)]:
   even=(n%2==0) if kind in ['a','n'] else (n%2==1 if kind=='m' else True)
   power=2*max(0,n-1) if kind!='h' else 2
   factor='a' if kind in ['a','n'] else None;key=(even,power,factor)
   if key not in radial_cache:radial_cache[key]=Radial(ref,knots,even,power,self.x,self.rho,factor)
   D=radial_cache[key]
   self.fields.append((kind,n,D,slice(at,at+D.n)));at+=D.n
  self.nv=at
  self.a0=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='a' and n==0)
  self.a1=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='a' and n==1)
  self.m1=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='m' and n==1)
  self.n0=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='n' and n==0)
  self.n1=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='n' and n==1)
  self.hi=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='h')
  self.free=np.array([j for j in range(at) if j not in [self.m1,self.hi,self.n0,self.n1]])
  self.rev={int(v):i for i,v in enumerate(self.free)}
  rows=list(self.free)+[self.m1,self.n0,self.n1];cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a0],self.rev[self.a1]]
  vals=[1.]*len(self.free)+[-1.,1.,-1.]
  self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
  self.nz=len(self.free);self.control_full=np.zeros(at)
  for k,n,D,sl in self.fields:
   if k=='m' and n==1:self.control_full[sl]=D.waist/ref.waist_M
  self.control=np.asarray(self.control_full@self.T0).ravel()
  self.mu=self.rev[self.a0];self.nu=self.rev[self.a1]
  inside=self.rho<0;gg=ref.geometry(self.x,self.rho)
  ar=gg['ar'];arp=gg['arx'];kr=gg['K'];vv=gg['rx'];E0=np.ones(self.nr)
  t=self.rho[~inside]
  self.ar=np.repeat(ar,self.na);self.arp=np.repeat(arp,self.na)
  self.kr=np.repeat(kr,self.na);self.nref=self.kr/self.ar;self.v=np.repeat(vv,self.na);self.r=np.repeat(gg['r'],self.na)
  self.mean_profile=None;self.mean_free=[]
  if cfg.get('mean_profile_gauge'):
   D0=next(D for k,n,D,sl in self.fields if k=='a' and n==0)
   sl0=next(sl for k,n,D,sl in self.fields if k=='a' and n==0)
   fitx=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*np.array([0.,.13,.31,.5,.69,.87,1.])).ravel()])
   fitrho=np.full(len(fitx),-1.);PP=D0.evaluate(fitx,fitrho)[0]
   wanted=ref.q*ref.geometry(fitx,fitrho)['ar']
   pol=np.zeros(D0.np);pol[0]=1.
   mu_fit=np.linalg.lstsq(PP[:,:D0.n-D0.np].toarray(),wanted-PP[:,-D0.np:]@pol,rcond=1.e-13)[0]
   self.mean_profile=np.r_[mu_fit,pol]
   centers=np.array([np.mean(D0.B.t[j+1:j+6]) for j in range(D0.Q.shape[0])])
   centers=(centers@(D0.Q[:,:-D0.np]**2))/np.sum(D0.Q[:,:-D0.np]**2,axis=0)
   self.mean_free=[sl0.start+int(np.argmin(abs(centers-p))) for p in cfg['mean_control_stations']]
   assert len(set(self.mean_free))==len(self.mean_free)
   allowed=set(self.mean_free+[self.a0])
   self.free=np.array([j for j in range(at) if j not in [self.m1,self.hi,self.n0,self.n1] and (j<sl0.start or j>=sl0.stop or j in allowed)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1,self.n0,self.n1];cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a0],self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.,1.,-1.]
   for j,c in enumerate(self.mean_profile):
    fullj=sl0.start+j
    if fullj!=self.a0 and c!=0:rows.append(fullj);cols.append(self.rev[self.a0]);vals.append(c)
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=self.rev[self.a0];self.nu=self.rev[self.a1]

  self.metric_profiles=bool(cfg.get('metric_profile_family'))
  if self.metric_profiles:
   assert self.mean_profile is None
   self.h_slice=next(sl for k,n,D,sl in self.fields if k=='h')
   slh=self.h_slice
   self.metric_free=[slh.start+j for j in range(3)]
   allowed=set(self.metric_free)
   self.free=np.array([j for j in range(at) if j not in [self.m1,self.hi,self.n0,self.n1] and (j<slh.start or j>=slh.stop or j in allowed)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1,self.n0,self.n1]
   cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a0],self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.,1.,-1.]
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=self.rev[self.a0];self.nu=self.rev[self.a1]
   self.Hprofile,self.Hxprofile=metric_profiles(ref,self.x,self.rho)

  self.frozen_metric=cfg.get('frozen_metric') or cfg.get('partial_metric')
  if self.frozen_metric:
   assert self.metric_profiles and self.mean_profile is None
   slh=self.h_slice
   active_metric={j for j,v in zip(self.metric_free,self.frozen_metric['parameters']) if v is None}
   assert self.frozen_metric['h2'] is not None
   excluded={self.a0,self.m1,self.n0,self.n1}
   self.free=np.array([j for j in range(at) if j not in excluded and (j<slh.start or j>=slh.stop or j in active_metric)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1,self.n1]
   cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.,-1.]
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=None;self.nu=self.rev[self.a1]

  self.dynamic_axis=bool(cfg.get('dynamic_axis_base'))
  if self.dynamic_axis:
   assert cfg.get('rational_gauss') and self.frozen_metric and self.frozen_metric['h2']==0
  self.rational=bool(cfg.get('rational_gauss'))
  if self.rational:
   nslots={j for k,n,D,sl in self.fields if k=='n' for j in range(sl.start,sl.stop)}
   keep=np.array([q for q,j in enumerate(self.free) if j not in nslots])
   self.free=self.free[keep];self.T0=self.T0[:,keep].tocsr()
   self.rev={int(v):i for i,v in enumerate(self.free)};self.nz=len(self.free)
   self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=self.rev.get(self.a0);self.nu=self.rev[self.a1]
  maps={}
  for name,kind,dx,dt in [('A','a',0,0),('Ax','a',1,0),('At','a',0,1),
                         ('M','m',0,0),('Mx','m',1,0),('Mt','m',0,1),('N','n',0,0),('Nt','n',0,1),('Nx','n',1,0),('H','h',0,0)]:
   blocks=[]
   for k,n,D,sl in self.fields:
    if k!=kind or (self.rational and kind=='n'):blocks.append(sp.csr_matrix((self.nsites,D.n)));continue
    w=2*n
    if k in ['a','n']:tr=np.cos(w*self.theta) if dt==0 else -w*np.sin(w*self.theta)
    elif k=='m':tr=np.sin(w*self.theta) if dt==0 else w*np.cos(w*self.theta)
    else:tr=np.ones(self.na)
    if k=='h' and self.metric_profiles:
     PP=np.zeros((self.nr,D.n));PP[:,[0,1,2,self.hi-sl.start]]=self.Hprofile
     radial=sp.csr_matrix(PP)
    else:radial=D.P[dx]
    blocks.append(sp.kron(radial,sp.csr_matrix(tr[:,None]),format='csr'))
   maps[name]=sp.hstack(blocks,format='csr')
  self.maps=maps

  blocks=[]
  for k,n,D,sl in self.fields:
   if k!='h':blocks.append(sp.csr_matrix((self.nsites,D.n)));continue
   P=np.zeros((self.nr,D.n))
   if self.metric_profiles:
    V=np.zeros((self.nr,4))
    V[inside]=self.Hxprofile[inside]*(vv[inside]/gg['r'][inside])[:,None]
    V[~inside,3]=2*gg['cos'][~inside]/(ref.cut**2*gg['R'][~inside])
    P[:,[0,1,2,self.hi-sl.start]]=V
   else:
    P[inside]=D.P[1][inside].toarray()*(vv[inside]/(gg['r'][inside]*E0[inside]))[:,None]
    for j in range(D.np):
     power=2+2*j
     P[~inside,-D.np+j]=power*gg['cos'][~inside]*t**(power-2)/(ref.cut**2*gg['R'][~inside])
   blocks.append(sp.kron(sp.csr_matrix(P),sp.csr_matrix(np.ones((self.na,1))),format='csr'))
  self.KL=sp.hstack(blocks,format='csr')
  self.local=None;self.local_start=self.nv
  if cfg.get('local_angular'):
   self.local=LocalAngular(cfg,ref,self.x,self.rho,self.theta)
   loc=self.local;oldnv=self.nv;oldnz=self.nz;ne=loc.nv
   names={'A':('a',0,0),'Ax':('a',1,0),'At':('a',0,1),
          'M':('m',0,0),'Mx':('m',1,0),'Mt':('m',0,1),
          'N':('n',0,0),'Nx':('n',1,0),'Nt':('n',0,1)}
   for name in list(maps):
    extra=[]
    for kind in loc.sl:
     key=names.get(name);count=loc.sl[kind].stop-loc.sl[kind].start
     extra.append(loc.maps[key] if key and key[0]==kind else sp.csr_matrix((self.nsites,count)))
    maps[name]=sp.hstack([maps[name],*extra],format='csr')
   self.KL=sp.hstack([self.KL,sp.csr_matrix((self.nsites,ne))],format='csr')
   self.T0=sp.block_diag([self.T0,sp.eye(ne,format='csr')],format='csr')
   self.free=np.r_[self.free,np.arange(oldnv,oldnv+ne)]
   self.rev.update({oldnv+j:oldnz+j for j in range(ne)})
   self.nv+=ne;self.nz+=ne
   self.control_full=np.r_[self.control_full,np.zeros(ne)]
   self.control=np.r_[self.control,np.zeros(ne)]
   del loc.maps
  self.scale=1/(1+self.ar)
  self.RegFull=sp.csc_matrix((self.nv,self.nv))
  if not check and not cfg.get('_skip_regularization') and any(cfg['regularization']):
   reg=[(maps['A'],1.),(maps['M'],1.),(maps['Ax'],.15),(maps['Mx'],.15),(maps['At'],.15),(maps['Mt'],.15),(maps['N'],1.),(maps['Nt'],.15),(maps['Nx'],.15),(maps['H'],1.),(self.KL,.03)]
   for P,weight in reg:
    if not P.nnz:continue
    term=(P.T@P).tocsc();term.data*=weight*weight/self.nsites
    self.RegFull=self.RegFull+term
    del term
  self.linear=self.linear_mode()
  log('METRIC_CONTROLS',fixed=self.frozen_metric,free_metric_coefficients=[int(j) for j in self.metric_free if j in self.rev])
  unit=self.T0@self.linear
  gg=ref.geometry(self.x,self.rho);A=gg['A'];Ax=gg['Ax'];M=gg['M'];Mx=gg['Mx'];N=gg['N']
  co=np.tile(np.cos(2*self.theta),self.nr);si=np.tile(np.sin(2*self.theta),self.nr)
  exact={'A':np.repeat(A,self.na)*co,'Ax':np.repeat(Ax,self.na)*co,'At':-2*np.repeat(A,self.na)*si,
         'M':np.repeat(M,self.na)*si,'Mx':np.repeat(Mx,self.na)*si,'Mt':2*np.repeat(M,self.na)*co,
         'N':np.repeat(N,self.na)*co,'Nt':-2*np.repeat(N,self.na)*si}
  self.defects={k:v-self.maps[k]@unit for k,v in exact.items()}
  log('GC_DESIGN',check=check,variables=self.nz,sites=self.nsites,radial=self.nr,angles=self.na,
      linear_control=float(self.control@self.linear),memory=memory(),seconds=time.monotonic()-START)
 def reduce(self,u):
  z=u[self.free].copy()
  if self.mean_profile is not None:
   mu=u[self.a0];sl0=next(sl for k,n,D,sl in self.fields if k=='a' and n==0)
   for j in self.mean_free:z[self.rev[j]]-=mu*self.mean_profile[j-sl0.start]
  return z
 def full(self,z,tangent=False):
  ref=self.ref;u=self.T0@z;nu=z[self.nu]
  if self.frozen_metric:
   fm=self.frozen_metric;h2=fm['h2'];kap=1/ref.q
   mu=np.sqrt(kap*kap+nu*nu+2*ref.C**2*h2)-kap
   u[self.a0]=mu;u[self.n0]=mu
   for j,v in zip(self.metric_free,fm['parameters']):
    if v is not None:u[j]=v
   u[self.hi]=h2
   if not tangent:return u
   deriv=nu/(kap+mu)
   T=self.T0+sp.csr_matrix(([deriv,deriv],([self.a0,self.n0],[self.nu,self.nu])),shape=self.T0.shape)
   return u,T
  mu=z[self.mu]
  u[self.hi]=(2*mu/ref.q+mu*mu-nu*nu)/(2*ref.C**2)
  if not tangent:return u
  T=self.T0+sp.csr_matrix(([(1/ref.q+mu)/ref.C**2,-nu/ref.C**2],([self.hi,self.hi],[self.mu,self.nu])),shape=self.T0.shape)
  return u,T
 def linear_mode(self):
  ref=self.ref;u=np.zeros(self.nv)
  fitx=np.unique(np.r_[0.,(self.knots[:-1,None]+np.diff(self.knots)[:,None]*np.array([0.,.13,.31,.5,.69,.87,1.])).ravel()])
  fitrho=np.full(len(fitx),-1.);gf=ref.geometry(fitx,fitrho)
  pr=.5*(1-np.cos(np.linspace(0.,pi,65)));gp=ref.geometry(np.zeros(len(pr)),pr)
  for k,n,D,sl in self.fields:
   if n!=1 or k not in ['a','m','n']:continue
   name={'a':'A','m':'M','n':'N'}[k];target=gf[name]
   PB=D.evaluate(np.zeros(len(pr)),pr)[0][:,-D.np:].toarray()
   pol=np.zeros(D.np);pol[0]=2. if k=='a' else -2.
   pol[1:]=np.linalg.lstsq(PB[:,1:],gp[name]-PB[:,0]*pol[0],rcond=1.e-13)[0]
   PP=D.evaluate(fitx,fitrho)[0];AA=PP[:,:D.n-D.np].toarray()
   rhs=target-PP[:,-D.np:]@pol
   fit=np.linalg.lstsq(AA,rhs,rcond=1.e-13)[0]
   if k=='m':
    row=D.waist[:-D.np];want=ref.waist_M-D.waist[-D.np:]@pol
    fit+=row*(want-row@fit)/(row@row)
   u[sl]=np.r_[fit,pol]
  return self.reduce(u)

 def values(self,z,jac=False):
  if self.cfg.get('free_amplitude'):self.e=float(self.control@z)
  if jac:u,T=self.full(z,True)
  else:u=self.full(z)
  P=self.maps;d=self.defects;e=self.e
  ac=P['A']@u+e*d['A'];acx=P['Ax']@u+e*d['Ax']
  a=self.ar+ac;ax=self.arp+acx;at=P['At']@u+e*d['At']
  m=P['M']@u+e*d['M'];mx=P['Mx']@u+e*d['Mx'];mt=P['Mt']@u+e*d['Mt']
  n=self.nref+P['N']@u+e*d['N'];nt=P['Nt']@u+e*d['Nt'];h=P['H']@u
  eh=np.exp(-2*h);kb=self.kr+self.KL@u;K=eh*kb;w=np.exp(h)
  if self.dynamic_axis:
   rr=np.divide(self.v*self.v,self.r*self.r,out=np.zeros(self.nsites),where=self.r>0)
   a2=self.ar*self.ar-rr*np.expm1(-2*h);ah=np.sqrt(np.maximum(a2,1.e-30));nh=K/ah
   a=ah+ac;dn=(m*m-nh*ac)/a;n=nh+dn;nt=(2*m*mt-n*at)/a
   f0=self.r*acx+self.v*(ac-dn)-w*mt
  else:
   if self.rational:n=(K+m*m)/a;nt=(2*m*mt-n*at)/a
   f0=self.r*ax+self.v*(a-n)-w*mt
  f1=self.r*mx+2*self.v*m-w*nt
  f2=a*n-m*m-K;gs=1/(1+self.ar*self.ar)
  residual=np.r_[self.scale*f0,self.scale*f1,gs*f2]
  disc=np.sqrt((a-n)**2+4*m*m)
  lp=(a+n+disc)/2;lm=(a+n-disc)/2;curv=np.maximum(abs(lp),abs(lm))
  stats=dict(peak=float(np.max(abs(residual))),rms=float(np.sqrt(np.mean(residual**2))),
             codazzi_peak=float(np.max(abs(residual[:2*self.nsites]))),gauss_peak=float(abs(gs*f2).max()),
             amin=float(a.min()),curvature=float(curv.max()),hmax=float(abs(h).max()),
             control=float(self.control@z),pole_mean=float(1/self.ref.q+u[self.a0]),pole_anisotropy=float(z[self.nu]))
  if self.metric_profiles:stats['metric_parameters']=[float(u[j]) for j in self.metric_free]
  if self.dynamic_axis:stats['axis_min_squared']=float(a2.min())
  cache=(a,m,n,at,mt,nt,h,K,lp,lm)
  if not jac:return residual,stats,cache
  DK=diag(eh)@(self.KL-2*diag(kb)@P['H'])
  DA=P['A'];DN=P['N'];DNt=P['Nt']
  if self.dynamic_axis:
   Dah=diag(rr*np.exp(-2*h)/ah)@P['H'];Dnh=diag(1/ah)@DK-diag(nh/ah)@Dah
   DA=DA+Dah
  if self.rational:
   DN=diag(1/a)@(DK+2*diag(m)@P['M']-diag(n)@DA)
   DNt=diag(1/a)@(2*diag(mt)@P['M']+2*diag(m)@P['Mt']-diag(at)@DN-diag(n)@P['At']-diag(nt)@DA)
  if self.dynamic_axis:
   J0=diag(self.r)@P['Ax']+diag(self.v)@(P['A']-DN+Dnh)-diag(w)@P['Mt']-diag(w*mt)@P['H']
  else:J0=diag(self.r)@P['Ax']+diag(self.v)@(P['A']-DN)-diag(w)@P['Mt']-diag(w*mt)@P['H']
  J1=diag(self.r)@P['Mx']+2*diag(self.v)@P['M']-diag(w)@DNt-diag(w*nt)@P['H']
  J2=sp.csr_matrix((self.nsites,self.nv)) if self.rational else diag(n)@P['A']+diag(a)@P['N']-2*diag(m)@P['M']-DK
  J=sp.vstack([diag(self.scale)@J0,diag(self.scale)@J1,diag(gs)@J2],format='csr')@T
  if self.cfg.get('free_amplitude'):
   dne=d['N'];dnte=d['Nt']
   if self.rational:
    dne=(2*m*d['M']-n*d['A'])/a
    dnte=(2*d['M']*mt+2*m*d['Mt']-dne*at-n*d['At']-nt*d['A'])/a
   f0e=self.r*d['Ax']+self.v*(d['A']-dne)-w*d['Mt']
   f1e=self.r*d['Mx']+2*self.v*d['M']-w*dnte
   f2e=n*d['A']+a*dne-2*m*d['M']
   de=np.r_[self.scale*f0e,self.scale*f1e,gs*f2e]
   J=J+sp.csr_matrix(de[:,None])@sp.csr_matrix(self.control[None,:])
  threshold=self.cfg['curvature_soft'];active=curv>threshold
  if active.any():
   ia=np.flatnonzero(active);aa=a[ia];mm=m[ia];nn=n[ia]
   choose=abs(lp[ia])>=abs(lm[ia]);lam=np.where(choose,lp[ia],lm[ia])
   diff=aa-nn;dd=np.maximum(np.sqrt(diff*diff+4*mm*mm),1.e-14);sign=np.where(choose,1.,-1.)
   u2=(1+sign*diff/dd)/2;v2=1-u2;uv=sign*mm/dd
   CJ=diag(np.sign(lam))@(diag(u2)@DA[ia]+2*diag(uv)@P['M'][ia]+diag(v2)@DN[ia])@T
   if self.cfg.get('free_amplitude'):
    ce=np.sign(lam)*(u2*d['A'][ia]+2*uv*d['M'][ia]+v2*dne[ia])
    CJ=CJ+sp.csr_matrix(ce[:,None])@sp.csr_matrix(self.control[None,:])
   cr=abs(lam)-threshold
  else:CJ=sp.csr_matrix((0,self.nz));cr=np.zeros(0)
  return residual,stats,cache,J,T,CJ,cr
 def valid(self,stats):
  window=self.cfg.get('amplitude_window',[-np.inf,np.inf])
  return np.isfinite(stats['peak']) and (not self.rational or stats['amin']>.025) and stats.get('axis_min_squared',1.)>1.e-8 and stats['hmax']<1.5 and stats['pole_mean']>abs(stats['pole_anisotropy'])+.025 and window[0]<=stats['control']<=window[1]

 def solve(self,z,target,stage,out):
  direction=self.linear;current=float(self.control@z)
  window=self.cfg.get('amplitude_window',[target,target])
  if self.cfg.get('free_amplitude') and window[0]<=current<=window[1]:self.e=current
  else:self.e=target;z=z+(target-current)*direction
  damping=self.cfg['damping'];accepted=0
  cached_A=None;cached_dd=None;build_iteration=-100000;cached_reg=None;force_rebuild=False
  for it in range(self.cfg['iterations']):
   r,st,cache,J,T,CJ,cr=self.values(z,True)
   log('GC_ITER',stage=stage,iteration=it,stats=st,damping=damping,seconds=time.monotonic()-START,memory=memory())
   if self.cfg.get('max_seconds') and time.monotonic()-START>=self.cfg['max_seconds']:
    log('GC_CHUNK_LIMIT',stage=stage,iteration=it,seconds=time.monotonic()-START);break
   if not self.valid(st) or st['peak']<self.cfg['tolerance']:break
   nrow=len(r);J=J/np.sqrt(nrow);rr=r/np.sqrt(nrow)
   if len(cr):
    weight=np.sqrt(self.cfg['curvature_weight']/self.nsites)
    J=sp.vstack([J,weight*CJ],format='csr');rr=np.r_[rr,weight*cr]
   reg=self.cfg['regularization'][min(it,len(self.cfg['regularization'])-1)]
   rebuild=(cached_A is None or force_rebuild or reg!=cached_reg or it-build_iteration>=self.cfg.get('normal_rebuild_every',1))
   if rebuild:
    A=None;cached_A=None;gc.collect()
    assembly=time.monotonic();A=(J.T@J).tocsc()
    if reg:A=A+reg*(T.T@self.RegFull@T).tocsc()
    cached_A=A;cached_dd=np.maximum(A.diagonal(),1.e-10);build_iteration=it;cached_reg=reg;force_rebuild=False
    log('GC_NORMAL_BUILD',seconds=time.monotonic()-assembly,order=A.shape[0],nonzeros=A.nnz)
   else:log('GC_NORMAL_REUSE',age=it-build_iteration)
   A=cached_A;dd=cached_dd;b=-(J.T@rr)
   del J,T,CJ;gc.collect()
   oldmerit=float(rr@rr);ok=False
   for trial in range(8):
    SS=sp.diags(1/np.sqrt(dd),format='csc')
    MM=(SS@(A+sp.diags(damping*dd,format='csc'))@SS).tocsc()
    if self.cfg.get('free_amplitude'):step=SS@solve_normal(MM,SS@b,self.cfg.get('normal_solver'))
    else:
     sol=SS@solve_normal(MM,SS@np.column_stack([b,self.control]),self.cfg.get('normal_solver'))
     step=sol[:,0]-sol[:,1]*(self.control@sol[:,0])/(self.control@sol[:,1])
    for j in range(10):
     frac=2.**(-j);zz=z+frac*step
     if not self.cfg.get('free_amplitude'):zz+=(target-self.control@zz)*direction
     nr,ns,nc=self.values(zz)
     cc=np.maximum(np.maximum(abs(nc[-2]),abs(nc[-1]))-self.cfg['curvature_soft'],0.)
     merit=float(np.mean(nr*nr)+self.cfg['curvature_weight']*np.mean(cc*cc))
     ceiling=max(self.cfg['curvature_ceiling'],st['curvature']*(1+1.e-10))
     if self.valid(ns) and ns['curvature']<=ceiling and merit<oldmerit*(1-1.e-6*frac):
      z=zz;ok=True;accepted+=1;damping=max(1.e-12,damping*.35)
      log('GC_STEP',stage=stage,iteration=it,fraction=frac,trial=trial,regularization=reg,stats=ns,seconds=time.monotonic()-START)
      break
    if ok:break
    damping*=10
   if not ok:
    if not rebuild:force_rebuild=True;continue
    break
  res,st,cache=self.values(z)
  path=out/('gc-state-%02d.npz'%stage)
  np.savez_compressed(path,z=z,u=self.full(z),linear=self.T0@self.linear,e=self.e,knots=self.knots,config=np.array(json.dumps(self.cfg)))
  sha=hashlib.sha256(path.read_bytes()).hexdigest()
  log('GC_SAVED',stage=stage,target=target,stats=st,accepted=accepted,sha=sha,seconds=time.monotonic()-START)
  self.diagnostics(z,stage)
  return z,st,sha

 def diagnostics(self,z,label):
  u=self.full(z);lin=self.T0@self.linear;gg=self.ref.geometry(self.x,self.rho)
  fields=[]
  for k,n,D,sl in self.fields:
   if k=='h' or (self.rational and k=='n'):continue
   val=np.asarray(D.P[0]@u[sl])
   if n==1:val+=self.e*(gg[{'a':'A','m':'M','n':'N'}[k]]-D.P[0]@lin[sl])
   j=int(np.argmax(abs(val)))
   fields.append(dict(kind=k,mode=2*n,peak=float(abs(val[j])),x=float(self.x[j]),rho=float(self.rho[j])))
  log('GC_FIELD_MODES',stage=label,modes=fields)
  res=self.values(z)[0].reshape(3,self.nr,self.na)
  weights=np.ones(self.na);weights[[0,-1]]=.5
  count=max(2*self.cfg['harmonics']+5,2*self.cfg.get('local_angular',{}).get('angular_spans',0)+9)
  mm=np.arange(min(count,self.na))
  co=np.cos(2*mm[:,None]*self.theta[None,:]);si=np.sin(2*mm[:,None]*self.theta[None,:])
  rows=[]
  for i,name in enumerate(['codazzi_a','codazzi_m','gauss']):
   tr=si if i==1 else co
   coeff=(res[i]*weights[None,:])@tr.T*2/(self.na-1)
   if i!=1:coeff[:,0]*=.5
   peak=np.max(abs(coeff),axis=0)
   order=np.argsort(-peak)[:12]
   row=dict(equation=name,modes=[dict(mode=int(2*j),peak=float(peak[j]),x=float(self.x[np.argmax(abs(coeff[:,j]))]),rho=float(self.rho[np.argmax(abs(coeff[:,j]))])) for j in order])
   rows.append(row)
  log('GC_RESIDUAL_MODES',stage=label,blocks=rows)

class FrameRecovery:
 def __init__(self,system,z,ntheta):
  self.sys=system;self.ref=system.ref;self.theta=np.linspace(0.,pi/2,ntheta)
  u=system.full(z);cols=[];self.pol=[]
  for k,n,D,sl in system.fields:
   cols.append(D.Q@u[sl]);self.pol.append(u[sl][-D.np:])
  self.B=BSpline(system.fields[0][2].B.t,np.column_stack(cols),5)
  linear=system.T0@system.linear
  self.lin_pol=[linear[sl][-D.np:] for k,n,D,sl in system.fields]
  self.LB=BSpline(system.fields[0][2].B.t,np.column_stack([D.Q@linear[sl] for k,n,D,sl in system.fields]),5)
  self.polar_mean=float(u[system.a0]);self.MB=None
  if system.mean_profile is not None:
   D0=next(D for k,n,D,sl in system.fields if k=='a' and n==0)
   self.MB=BSpline(D0.B.t,D0.Q@system.mean_profile,5)
  self.nt=ntheta
  if system.local is not None:system.local.recovery_setup(u[system.local_start:],self.theta)
  if system.metric_profiles:self.metric_parameters=u[system.metric_free+[system.hi]]

 def scalar(self,t,pole):
  ref=self.ref
  gg=ref.geometry(np.array([0. if pole else t]),np.array([t if pole else -1.]))
  g={k:float(v[0]) for k,v in gg.items()}
  if not pole:
   v=self.B(t);vx=self.B(t,1);lv=self.LB(t)
   if self.MB is not None:v[0]+=self.polar_mean*(ref.q*g['ar']-self.MB(t))
  else:
   v=[];vx=[];lv=[]
   for (kind,n,D,sl),pol,lpol in zip(self.sys.fields,self.pol,self.lin_pol):
    pp=D.power+2*np.arange(D.np)
    powers=t**pp
    deriv=np.array([0. if p==0 else -p/ref.cut*t**(p-1) for p in pp])
    value=float(pol@powers);valuex=float(pol@deriv);lvalue=float(lpol@powers)
    if kind in ['a','n']:
     vx.append(ref.q*(g['arx']*value+g['ar']*valuex));v.append(ref.q*g['ar']*value);lv.append(ref.q*g['ar']*lvalue)
    else:v.append(value);vx.append(valuex);lv.append(lvalue)
   v=np.asarray(v);vx=np.asarray(vx);lv=np.asarray(lv)
  for j,(kind,n,D,sl) in enumerate(self.sys.fields):
   if n==1 and kind in ['a','m','n']:
    v[j]+=self.sys.e*(g[{'a':'A','m':'M','n':'N'}[kind]]-lv[j])
  if self.sys.metric_profiles:
   HH,HX=metric_profiles(ref,np.array([0. if pole else t]),np.array([t if pole else -1.]))
   v[-1]=float(HH[0]@self.metric_parameters);vx[-1]=float(HX[0]@self.metric_parameters)
  h=v[-1];hx=vx[-1];ar=g['ar'];kr=g['K'];r=g['r']
  if not pole:
   KL=g['rx']/r*hx;speed=np.exp(h);speedp=speed*hx
  else:
   D=self.sys.fields[-1][2];pol=self.pol[-1]
   KL=sum(c*p*g['cos']*t**(p-2)/(ref.cut**2*g['R']) for c,p in zip(pol,D.power+2*np.arange(D.np)))
   speed=-ref.cut*np.exp(h);speedp=ref.cut**2*np.exp(h)*hx
  if self.sys.dynamic_axis and r>0:
   ar=float(np.sqrt(ar*ar-g['rx']**2*np.expm1(-2*h)/(r*r)))
  return v,ar,kr,KL,h,r,speed,speedp

 def shape(self,t,pole):
  v,ar,kr,KL,h,r,speed,speedp=self.scalar(t,pole)
  th=self.theta;a=np.full(self.nt,ar);m=np.zeros(self.nt);nn=np.full(self.nt,kr/ar)
  at=m.copy();att=m.copy();mt=m.copy();mtt=m.copy();nt=m.copy();ntt=m.copy()
  for val,(kind,n,D,sl) in zip(v,self.sys.fields):
   w=2*n
   if kind=='a':
    a+=val*np.cos(w*th);at-=w*val*np.sin(w*th);att-=w*w*val*np.cos(w*th)
   elif kind=='m':
    m+=val*np.sin(w*th);mt+=w*val*np.cos(w*th);mtt-=w*w*val*np.sin(w*th)
   elif kind=='n':
    nn+=val*np.cos(w*th);nt-=w*val*np.sin(w*th);ntt-=w*w*val*np.cos(w*th)
  if self.sys.local is not None and not pole:
   addition=self.sys.local.recovered(t)
   if addition is not None:
    a+=addition['a'][0];at+=addition['a'][1];att+=addition['a'][2]
    m+=addition['m'][0];mt+=addition['m'][1];mtt+=addition['m'][2]
  if self.sys.rational:
   K=np.exp(-2*h)*(kr+KL);nn=(K+m*m)/a
   nt=(2*m*mt-nn*at)/a
   ntt=(2*mt*mt+2*m*mtt-2*nt*at-nn*att)/a
  return a,m,nn,mt,nt,mtt,ntt,r,speed,speedp
 def rhs(self,t,Y,pole):
  Z=Y.reshape(3,4,self.nt,3);out=np.zeros_like(Z)
  a,m,n,mt,nt,mtt,ntt,r,s,sp_=self.shape(t,pole)
  mm=[m,mt,mtt];nn=[n,nt,ntt]
  for j in range(3):
   out[j,0]=s*Z[j,2]
   for k in range(j+1):
    c=2 if j==2 and k==1 else 1
    out[j,1]-=s*c*mm[k][:,None]*Z[j-k,3]
    out[j,2]-=s*c*nn[k][:,None]*Z[j-k,3]
    out[j,3]+=s*c*(mm[k][:,None]*Z[j-k,1]+nn[k][:,None]*Z[j-k,2])
  return out.ravel()

 def waist_correction(self,W,zcenter):
  a,m,n,mt,nt,mtt,ntt,r,s,sx=self.shape(0.,False)
  J=np.zeros((3,3,self.nt,3));nn=[n,nt,ntt]
  for j in range(3):
   J[0,j]=W[j,0];J[1,j]=s*W[j,2];J[2,j]=sx*W[j,2]
   for k in range(j+1):
    choose=2 if j==2 and k==1 else 1
    J[2,j]-=s*s*choose*nn[k][:,None]*W[j-k,3]
  J[0,0,:,2]-=zcenter
  delta=np.zeros_like(J)
  for i in range(3):
   for j in range(3):
    reflected=J[i,j,::-1][:,[1,0,2]]*np.array([1.,1.,-1.])*(-1.)**j
    delta[i,j]=.5*((-1.)**i*reflected-J[i,j])
  self.delta=delta
  self.width=self.sys.cfg.get('waist_width',.3)
  self.hp=[np.array([1.,0.,0.,-10.,15.,-6.]),np.array([0.,1.,0.,-6.,8.,-3.]),np.array([0.,0.,.5,-1.5,1.5,-.5])]
  corrected=J+delta
  mismatch=[]
  for i in range(3):
   c=corrected[i,0];reflection=c[::-1][:,[1,0,2]]*np.array([1.,1.,-1.])
   mismatch.append(float(abs(c-(-1.)**i*reflection).max()))
  return mismatch
 def corrected(self,x,dx,dt):
  if x>=self.width:return np.zeros((self.nt,3))
  u=x/self.width;out=np.zeros((self.nt,3))
  for i in range(3):
   coeff=np.polynomial.polynomial.polyder(self.hp[i],m=dx)
   out+=self.width**(i-dx)*np.polynomial.polynomial.polyval(u,coeff)*self.delta[i,dt]
  return out

 def integrate(self,stage,out):
  th=self.theta;Z=np.zeros((3,4,self.nt,3))
  Z[0,1,:,0]=-np.sin(th);Z[0,1,:,1]=np.cos(th)
  Z[0,2,:,0]=-np.cos(th);Z[0,2,:,1]=-np.sin(th);Z[0,3,:,2]=1.
  Z[1,1,:,0]=-np.cos(th);Z[1,1,:,1]=-np.sin(th)
  Z[1,2,:,0]=np.sin(th);Z[1,2,:,1]=-np.cos(th)
  Z[2,1]=-Z[0,1];Z[2,2]=-Z[0,2]
  cfg=self.sys.cfg;ref=self.ref
  pgrid=np.unique(np.r_[0.,.0001,.001,.003,.01,np.linspace(.02,1.,cfg['recovery_pole'])])
  ps=solve_ivp(lambda t,y:self.rhs(t,y,True),[0.,1.],Z.ravel(),method='DOP853',
      rtol=cfg['ode_rtol'],atol=cfg['ode_atol'],max_step=.025,t_eval=pgrid)
  assert ps.success
  xgrid=np.unique(np.r_[np.linspace(0.,ref.X,cfg['recovery_radial']),self.sys.knots,
                         *[b+cfg['ramp']*np.linspace(-.6,.6,31) for b in ref.breaks]])[::-1]
  xgrid=xgrid[(xgrid>=0)&(xgrid<=ref.X)]
  xs=solve_ivp(lambda t,y:self.rhs(t,y,False),[ref.X,0.],ps.y[:,-1],method='DOP853',
      rtol=cfg['ode_rtol'],atol=cfg['ode_atol'],max_step=.015,t_eval=xgrid)
  assert xs.success
  zp=ps.y.T.reshape(-1,3,4,self.nt,3);zx=xs.y.T.reshape(-1,3,4,self.nt,3)
  zcenter=float(np.mean(zx[-1,0,0,:,2]))
  corrected_waist=self.waist_correction(zx[-1],zcenter)
  radius=0.;peak=0.;kmax=0.;normalerr=0.;fsite=None
  for pole,grid,arr in [(True,pgrid,zp),(False,xgrid,zx)]:
   for t,VV in zip(grid,arr):
    F=VV[0,0].copy();F[:,2]-=zcenter
    if not pole:F+=self.corrected(t,0,0)
    radius=max(radius,float(np.linalg.norm(F,axis=1).max()))
    if pole and t==0:continue
    a,m,n,mt,nt,mtt,ntt,r,s,sp_=self.shape(t,pole)
    Fu=s*VV[0,2];Ft=VV[1,0]
    Fuu=sp_*VV[0,2]-s*s*n[:,None]*VV[0,3]
    Fut=s*VV[1,2];Ftt=VV[2,0].copy()
    if not pole:
     Fu=Fu+self.corrected(t,1,0);Ft=Ft+self.corrected(t,0,1)
     Fuu=Fuu+self.corrected(t,2,0);Fut=Fut+self.corrected(t,1,1);Ftt=Ftt+self.corrected(t,0,2)
    aa=np.sum(Fu*Fu,axis=1)/(s*s);bb=np.sum(Fu*Ft,axis=1)/(abs(s)*r);cc=np.sum(Ft*Ft,axis=1)/(r*r)
    defect=normop(aa-1,bb,cc-1);peak=max(peak,float(defect.max()))
    NN=np.cross(Ft,Fu)*np.sign(s);NN/=np.linalg.norm(NN,axis=1)[:,None]
    normalerr=max(normalerr,float(np.linalg.norm(NN-VV[0,3],axis=1).max()))
    l=-np.sum(NN*Fuu,axis=1)/(s*s);v=-np.sum(NN*Fut,axis=1)/(abs(s)*r);w=-np.sum(NN*Ftt,axis=1)/(r*r)
    det=aa*cc-bb*bb;tr=(l*cc+w*aa-2*v*bb)/det;dd=(l*w-v*v)/det
    kk=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*dd)))
    j=int(np.argmax(kk))
    if kk[j]>kmax:kmax=float(kk[j]);fsite=[bool(pole),float(t),float(th[j])]
  W=zx[-1];F=W[0,0].copy();F[:,2]-=zcenter
  mismatch0=max(float(abs(F[:,0]-F[::-1,1]).max()),float(abs(F[:,2]+F[::-1,2]).max()))
  V=W[0,2];mismatch1=max(float(abs(V[:,0]+V[::-1,1]).max()),float(abs(V[:,2]-V[::-1,2]).max()))
  a,m,n,mt,nt,mtt,ntt,r,s,sp_=self.shape(0.,False)
  D2=sp_*W[0,2]-s*s*n[:,None]*W[0,3]
  mismatch2=max(float(abs(D2[:,0]-D2[::-1,1]).max()),float(abs(D2[:,2]+D2[::-1,2]).max()))
  marked=0.;marksite=None
  for pole,grid,arr in [(True,pgrid,zp),(False,xgrid,zx)]:
   for t,VV in zip(grid,arr):
    FF=VV[0,0].copy();FF[:,2]-=zcenter
    if not pole:FF+=self.corrected(t,0,0)
    F0=FF[0];F1=FF[-1]
    value=float(np.hypot(abs(F0[0])-abs(F1[1]),abs(F0[2])-abs(F1[2])))
    if value>marked:marked=value;marksite=[bool(pole),float(t)]
  path=out/('gc-positions-%02d.npz'%stage)
  np.savez_compressed(path,theta=th,x=xgrid,rho=pgrid,interior=zx,polar=zp,zcenter=zcenter,waist_delta=self.delta,waist_width=self.width)
  ans=dict(stage=stage,metric_peak=peak,radius=radius,curvature=kmax,focus=.2*radius*kmax,
      focal_site=fsite,normal_mismatch=normalerr,waist_position_mismatch=mismatch0,
      waist_tangent_mismatch=mismatch1,waist_second_jet_mismatch=mismatch2,
      candidate_four_label=marked,marked_site=marksite,corrected_waist_mismatches=corrected_waist,waist_correction_jet_max=float(abs(self.delta).max()),
      sha=hashlib.sha256(path.read_bytes()).hexdigest(),ode_evaluations=ps.nfev+xs.nfev,seconds=time.monotonic()-START)
  log('GC_RECOVERY',**ans);return ans


def restore_coefficients(system,cfg):
 spec=cfg['restore'];path=Path(spec['input'])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==spec['sha']
 data=np.load(path,allow_pickle=False);oldcfg=json.loads(str(data['config']))
 assert not oldcfg.get('axisymmetric_metric_base'), 'restore this legacy exact-background state with its own source'
 oldcfg['_skip_regularization']=True;oldcfg['_restore_only']=True
 old=GCSystem(oldcfg,Reference(oldcfg),data['knots'])
 assert not old.rational or system.rational, 'rational shape recovery into a polynomial third field needs an explicit refit'
 oldz=data['z'];e=float(old.control@oldz);old.e=e
 oldu=old.full(oldz);oldlin=old.T0@old.linear
 newu=system.T0@(e*system.linear)
 lookup={(kind,n):(D,sl) for kind,n,D,sl in old.fields}
 for kind,n,D,sl in system.fields:
  if system.rational and kind=='n':continue
  if (kind,n) not in lookup:continue
  OD,osl=lookup[kind,n]
  if kind=='h' and system.metric_profiles:
   assert old.metric_profiles and oldcfg['metric_profiles']==cfg['metric_profiles']
   if bool(oldcfg.get('belt_metric_polynomials'))!=bool(cfg.get('belt_metric_polynomials')):
    assert np.array_equal(oldu[osl.start+1:osl.start+3],np.zeros(2)), 'different metric bases require zero changed input coefficients'
   newu[sl.start:sl.start+3]=oldu[osl.start:osl.start+3]
   newu[system.hi]=oldu[old.hi]
   continue
  corr=oldu[osl]-e*oldlin[osl]
  val=OD.evaluate(system.x,system.rho)[0]@corr
  if kind=='a' and n==0 and (old.dynamic_axis or system.dynamic_axis):
   pars=oldu[old.metric_free+[old.hi]]
   def shift(model):
    if not model.dynamic_axis:return np.zeros(system.nr)
    g=model.ref.geometry(system.x,system.rho);H,Hx=metric_profiles(model.ref,system.x,system.rho);h=H@pars
    rr=np.divide(g['rx']**2,g['r']**2,out=np.zeros(system.nr),where=g['r']>0)
    return np.sqrt(g['ar']**2-rr*np.expm1(-2*h))-g['ar']
   val+=shift(old)-shift(system)
  pol=np.zeros(D.np);pol[:min(D.np,OD.np)]=corr[-OD.np:][:D.np]
  A=D.P[0][:,:D.n-D.np].toarray()
  rhs=val-D.P[0][:,-D.np:]@pol
  fit=np.linalg.lstsq(A,rhs,rcond=1.e-13)[0]
  if kind=='m' and n==1:
   row=D.waist[:-D.np];want=-D.waist[-D.np:]@pol
   fit+=row*(want-row@fit)/(row@row)
  newu[sl]+=np.r_[fit,pol]
 if old.local is not None:
  assert system.local is not None and oldcfg['local_angular']==cfg['local_angular']
  newu[system.local_start:]=oldu[old.local_start:]
 z=system.reduce(newu);system.e=e
 active=np.ones(system.nv,dtype=bool)
 if system.rational:
  for kind,n,D,sl in system.fields:
   if kind=='n':active[sl]=False
 mismatch=float(abs(system.full(z)[active]-newu[active]).max())
 log('GC_RESTORED',amplitude=e,old_stats_on_restore_grid=old.values(oldz)[1],restore_angles=old.na,new_stats=system.values(z)[1],
     polar_parameterization_mismatch=mismatch,old_variables=old.nz,new_variables=system.nz,seconds=time.monotonic()-START)
 return z


def angular_spectrum(ref):
 ts=np.linspace(ref.eps,ref.L,641);g=ref.geometry(ref.L-ts,np.full(len(ts),-1.))
 alpha,ap,app=ref.angle(ts);r=g['r'];sn=np.sin(alpha);cs=np.cos(alpha)
 rows=[]
 for j in range(4,33,2):
  def rhs(t,V):
   alpha,ap,app=ref.angle(t);s=np.sin(alpha);R=ref.solution.sol(t)[0]
   return [(-(j+1)*V[0]+(j+1)*s/(ref.kappa*t)*V[1])/t,
           ((j-1)*ref.kappa*t*t*ap/(R*s*s)*V[0]-(j-1)*V[1])/t]
  sol=solve_ivp(rhs,[ref.eps,ref.L],[1.,1.],method='DOP853',rtol=4.e-11,atol=3.e-12,max_step=.006,t_eval=ts)
  assert sol.success
  u=j*ref.kappa/(j+1)*ts**(j+1)*sol.y[0]
  f=j*ts**(j-1)*sol.y[1]
  A=(j*j-1)*u/(r*r*sn)
  M=(j*j-1)/j*(u*cs/sn-r*f)/(r*r)
  size=float(np.max(np.hypot(A,M)))
  residual=float(A[-1] if j%4==2 else M[-1])
  row=dict(harmonic=j,return_ratio=residual/size,maximum_shape=size,return_value=residual)
  rows.append(row);log('ANGULAR_SPECTRUM',**row)
 return rows

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 ref=Reference(cfg)
 log('RESOURCE_LIMIT',physical_memory_mb=int(os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/1048576),
     cgroup_memory=Path('/sys/fs/cgroup/memory.max').read_text().strip() if Path('/sys/fs/cgroup/memory.max').exists() else None)
 if cfg.get('spectrum'):angular_spectrum(ref)
 knots=np.unique(np.r_[np.linspace(0.,ref.X,cfg['radial_intervals']+1),
                      *[b+cfg['ramp']*np.linspace(-.5,.5,cfg.get('ramp_knots',13)) for b in ref.breaks],cfg.get('extra_radial_knots',[])])
 if cfg.get('refinement_ranges'):
  centers=.5*(knots[:-1]+knots[1:]);choose=np.zeros(len(centers),dtype=bool)
  for lo,hi in cfg['refinement_ranges']:choose|=(centers>=lo)&(centers<=hi)
  added=centers[choose&(np.diff(knots)>1.e-8)]
  knots=np.unique(np.r_[knots,added]);log('GC_NESTED_RADIAL',added=len(added),ranges=cfg['refinement_ranges'])
 sys0=GCSystem(cfg,ref,knots)
 z=np.zeros(sys0.nz);r,st,cache,J,T,CJ,cr=sys0.values(z,True)
 linear_fit_error=float(abs(J@sys0.linear).max())
 sys0.e=1.e-6
 rr=sys0.values(1.e-6*sys0.linear)[0]
 sys0.e=-1.e-6
 rl=sys0.values(-1.e-6*sys0.linear)[0]
 sys0.e=0.
 linear_error=float(abs((rr-rl)/2.e-6).max())
 log('GC_ZERO',stats=st,linearized_residual=linear_error,fitted_linear_residual=linear_fit_error,seconds=time.monotonic()-START)
 if cfg.get('expect_linear_kernel'):assert linear_error<5.e-8
 zt=.008*sys0.linear;rt,st,cache,J,T,CJ,cr=sys0.values(zt,True)
 direction=np.sin(.123*np.arange(sys0.nz))
 if not cfg.get('free_amplitude'):direction-=sys0.linear*(sys0.control@direction)
 effect=J@direction;direction/=max(1.,float(abs(effect).max()))
 eps=1.e-6
 plus=sys0.values(zt+eps*direction)[0];minus=sys0.values(zt-eps*direction)[0]
 defect=float(abs((plus-minus)/(2*eps)-J@direction).max())
 log('GC_JACOBIAN',central_step=eps,defect=defect,effect=float(abs(J@direction).max()))
 assert defect<2.e-6
 del J,T,CJ,cache,rt,rr,rl,plus,minus,direction,effect
 gc.collect()
 baseline=None if cfg.get('frozen_metric') else FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(-1,out)
 if cfg.get('expect_linear_kernel'):assert baseline is not None and baseline['metric_peak']<5.e-9
 reports=[dict(stage=-1,linearized_residual=linear_error,recovery=baseline)]
 if cfg.get('restore'):
  z=restore_coefficients(sys0,cfg)
  rr,st,cache,J,T,CJ,cr=sys0.values(z,True)
  direction=np.sin(.137*np.arange(sys0.nz))
  if not cfg.get('free_amplitude'):direction-=sys0.linear*(sys0.control@direction)
  direction/=max(1.,float(abs(J@direction).max()))
  ep=1.e-6;plus=sys0.values(z+ep*direction)[0];minus=sys0.values(z-ep*direction)[0]
  err=float(abs((plus-minus)/(2*ep)-J@direction).max())
  log('GC_RESTORED_JACOBIAN',defect=err);assert err<2.e-6
  del J,T,CJ,rr,cache,plus,minus,direction;gc.collect()
 for stage,target in enumerate(cfg['amplitudes']):
  log('GC_START',stage=stage,target=target,seconds=time.monotonic()-START)
  z,stats,sha=sys0.solve(z,target,stage,out)
  recovered=FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(stage,out)
  reports.append(dict(stage=stage,target=target,stats=stats,sha=sha,recovery=recovered))
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:
   log('GC_CHUNK_LIMIT',stage=stage,seconds=time.monotonic()-START);break
  (out/'gc-report.json').write_text(json.dumps(reports,indent=2))
  if stats['peak']>cfg['advance_tolerance'] or not sys0.valid(stats):
   log('GC_STOP',stage=stage,reason='finite collocation accuracy or polar admissibility limit')
   break
 final_e=float(sys0.e)
 del sys0;gc.collect()
 check=GCSystem(cfg,ref,knots,True);check.e=final_e
 residual,stats,cache=check.values(z)
 check.diagnostics(z,'independent')
 log('GC_INDEPENDENT',stats=stats,seconds=time.monotonic()-START)
 reports.append(dict(independent=stats))
 path=out/'gc-report.json';path.write_text(json.dumps(reports,indent=2))
 log('GC_COMPLETE',sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-START,memory=memory())
if __name__=='__main__':main()
