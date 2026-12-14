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
  self.mode=int(cfg.get('fundamental_mode',2));assert self.mode>=2
  self.eps=1.e-6
  base=np.array(cfg['reference_profile'],float)
  self.freq=2*np.arange(1,len(base)+1,dtype=float)
  def shoot(p0,full=False):
   self.p=base.copy();self.p[0]=p0
   self.kappa=1+np.dot(self.freq,self.p)
   self.a3=-np.dot(self.freq**3,self.p)/6
   self.a5=np.dot(self.freq**5,self.p)/120
   k=self.kappa;a3=self.a3;t=self.eps;j=self.mode
   b1=j*a3/(2*k)+(j-2)*k*k/12
   b2=(j-1)*(j+2)*a3/(2*(j+1)*k)+(j-1)*(j+4)*k*k/(12*(j+1))
   initial=[1-k*k*t*t/6,k/2+(a3-k**3/6)*t*t/4,1+b1*t*t,1+b2*t*t]
   def rhs(t,y):
    R,Z,V1,V2=y;alpha,ap,app=self.angle(t);c=np.cos(alpha);s=np.sin(alpha)
    return [(c-R)/t,(s/t-2*Z)/t,
            (-(j+1)*V1+(j+1)*s/(k*t)*V2)/t,
            ((j-1)*k*t*t*ap/(R*s*s)*V1-(j-1)*V2)/t]
   sol=solve_ivp(rhs,[self.eps,self.L],initial,method='DOP853',rtol=1.8e-13,atol=2.e-14,
                 max_step=.004,dense_output=True)
   assert sol.success
   if full:return sol
   return j*k*self.L**(j+1)*sol.y[2,-1]/(j+1)
  bracket=cfg['shoot_bracket']
  p0=brentq(lambda p:shoot(p),*bracket,xtol=3.e-15)
  self.solution=shoot(p0,True);self.q=1/self.kappa;self.C=1/self.cut
  self.H=self.L*self.L*self.solution.y[1,-1]
  grid=np.linspace(0.,self.L,4097);aa=self.angle(grid)[1]
  turns=[brentq(lambda t:self.angle(t)[1],a,b,xtol=2.e-14) for a,b,fa,fb in zip(grid[:-1],grid[1:],aa[:-1],aa[1:]) if fa*fb<0]
  self.breaks=np.sort([self.L-t for t in turns if self.L-t<self.X])
  gg=self.geometry(np.array([0.]),np.array([-1.]))
  self.waist_M=float(gg['M'][0])
  log('REFERENCE',profile=self.p.tolist(),fundamental_mode=self.mode,kappa=self.kappa,cut=self.cut,X=self.X,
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
  regular=t>=self.eps;k=self.kappa;a3=self.a3;a5=self.a5;j=self.mode;J=j*j-1
  R=np.empty_like(t);Z=R.copy();V1=R.copy();V2=R.copy()
  if regular.any():R[regular],Z[regular],V1[regular],V2[regular]=self.solution.sol(t[regular])
  h=~regular;s=t[h]
  R[h]=1-k*k*s*s/6+(-k*a3+k**4/24)*s**4/5
  Z[h]=k/2+(a3-k**3/6)*s*s/4+(a5-k*k*a3/2+k**5/120)*s**4/6
  V1[h]=1+(j*a3/(2*k)+(j-2)*k*k/12)*s*s
  V2[h]=1+((j-1)*(j+2)*a3/(2*(j+1)*k)+(j-1)*(j+4)*k*k/(12*(j+1)))*s*s
  r=t*R;drop=t*t*Z;u=j*k/(j+1)*t**(j+1)*V1;f=j*t**(j-1)*V2
  alpha,ap,app=self.angle(t);si=np.sin(alpha);co=np.cos(alpha)
  ar=np.empty_like(t);art=ar.copy();artt=ar.copy();A=ar.copy();Ax=ar.copy();M=ar.copy();Mx=ar.copy();w=ar.copy()
  large=t>=1.e-5
  rr=r[large];ss=si[large];cc=co[large];uu=u[large];ff=f[large];kk=ap[large];kkp=app[large]
  ww=(rr*ff+J*uu*cc/ss)/(j*j);w[large]=ww
  D=kk*rr-ss
  ar[large]=ss/rr;art[large]=cc*D/rr**2
  artt[large]=-ss*kk*D/rr**2+cc*kkp/rr-2*cc*cc*D/rr**3
  A[large]=J*uu/(rr*rr*ss)
  Ax[large]=-J*(ss*ff-uu*(2*cc/rr+kk*cc/ss))/(rr*rr*ss)
  M[large]=J/j*(uu*cc/ss-rr*ff)/rr**2
  Mx[large]=J/j*(j*j*uu*kk/(ss*ss)+2*cc/rr*(uu*cc/ss-rr*ff))/rr**2
  small=~large;ss=t[small];a4=a5-2*k*k*a3/15
  ar[small]=k+a3*ss**2+a4*ss**4;art[small]=2*a3*ss+4*a4*ss**3;artt[small]=2*a3+12*a4*ss**2
  ca=(j-2)*a3/(2*k)+(j+4)*k*k/12
  cm=j*a3/(2*k)+(j+4)*k*k/12
  leading=(j-2)*ss**(j-3) if j>2 else np.zeros_like(ss)
  A[small]=j*(j-1)*ss**(j-2)*(1+ca*ss*ss)
  Ax[small]=-j*(j-1)*(leading+j*ca*ss**(j-1))
  M[small]=-j*(j-1)*ss**(j-2)*(1+cm*ss*ss)
  Mx[small]=j*(j-1)*(leading+j*cm*ss**(j-1))
  cw=j*(j-1)*a3/(2*(j+1)*k)+j*(j-5)*k*k/(12*(j+1))
  w[small]=ss**j*(1+cw*ss*ss)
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
def metric_profiles(ref,x,rho,second=False):
 inside=rho<0
 degrees=ref.cfg.get('extra_metric_degrees',[])
 H=np.zeros((len(x),4+len(degrees)));Hx=H.copy();Hxx=H.copy()
 def step(z):
  out=np.zeros_like(z);der=out.copy();sec=out.copy();out[z>=1]=1.
  mask=(z>0)&(z<1);q=z[mask]
  a=np.exp(-1/q);b=np.exp(-1/(1-q));s=a/(a+b)
  D=q**-2+(1-q)**-2
  out[mask]=s;der[mask]=s*(1-s)*D
  sec[mask]=s*(1-s)*((1-2*s)*D*D-2/q**3+2/(1-q)**3)
  return out,der,sec
 xx=x[inside]
 for j,(center,width) in enumerate(ref.cfg['metric_profiles']):
  z=(xx-center)/width;mask=abs(z)<1;u=z[mask];value=np.exp(1-1/(1-u*u))
  vals=np.zeros_like(xx);ders=vals.copy();secs=vals.copy();vals[mask]=value
  lp=-2*u/(width*(1-u*u)**2)
  lpp=-2*(1+3*u*u)/(width**2*(1-u*u)**3)
  ders[mask]=value*lp;secs[mask]=value*(lp*lp+lpp)
  H[inside,j]=vals;Hx[inside,j]=ders;Hxx[inside,j]=secs
 q,dq,ddq=step((xx-.95)/.4)
 H[inside,2]=1-q;Hx[inside,2]=-dq/.4;Hxx[inside,2]=-ddq/.4**2
 t=(ref.L-xx)/ref.cut;q,dq,ddq=step((t-1)/1.8)
 H[inside,-1]=t*t*(1-q);Hx[inside,-1]=(-2*t*(1-q)+t*t*dq/1.8)/ref.cut
 Hxx[inside,-1]=(2*(1-q)-4*t*dq/1.8-t*t*ddq/1.8**2)/ref.cut**2
 H[~inside,-1]=rho[~inside]**2;Hx[~inside,-1]=-2*rho[~inside]/ref.cut;Hxx[~inside,-1]=2/ref.cut**2
 center,width=ref.cfg['metric_profiles'][0];z=(xx-center)/width
 for j,degree in enumerate(degrees):
  assert isinstance(degree,int) and degree>=1
  coeff=np.zeros(degree+1);coeff[-1]=1.
  p=np.polynomial.chebyshev.chebval(z,coeff)
  dp=np.polynomial.chebyshev.chebval(z,np.polynomial.chebyshev.chebder(coeff))/width
  ddp=np.polynomial.chebyshev.chebval(z,np.polynomial.chebyshev.chebder(coeff,2))/width**2
  H[inside,3+j]=H[inside,0]*p
  Hx[inside,3+j]=Hx[inside,0]*p+H[inside,0]*dp
  Hxx[inside,3+j]=Hxx[inside,0]*p+2*Hx[inside,0]*dp+H[inside,0]*ddp
 return (H,Hx,Hxx) if second else (H,Hx)

def frozen_axis(ref,x,rho,fm):
 pars=np.array(fm['parameters']+[fm['h2']],dtype=float)
 assert np.isfinite(pars).all()
 H,Hx=metric_profiles(ref,x,rho);h=H@pars;hx=Hx@pars
 g=ref.geometry(x,rho);inside=rho<0;polar=~inside
 kl=np.zeros(len(x));kl[inside]=g['rx'][inside]*hx[inside]/g['r'][inside]
 kl[polar]=2*fm['h2']*g['cos'][polar]/(ref.cut**2*g['R'][polar])
 K=np.exp(-2*h)*(g['K']+kl)
 a2=g['ar']**2
 a2[inside]-=g['rx'][inside]**2*np.expm1(-2*h[inside])/g['r'][inside]**2
 arg=-2*h[polar];rel=np.ones_like(arg)
 np.divide(np.expm1(arg),arg,out=rel,where=arg!=0)
 a2[polar]+=2*fm['h2']*g['rx'][polar]**2*rel/(ref.cut**2*g['R'][polar]**2)
 if not ref.cfg.get('dynamic_free_axis'):assert np.min(a2)>0
 a=np.sqrt(a2);n=K/a;ax=np.zeros(len(x));valid=g['r']>0
 ax[valid]=-g['rx'][valid]*(a[valid]-n[valid])/g['r'][valid]
 n[~valid]=a[~valid]
 return a,n,ax,h,K

class GCSystem:
 def __init__(self,cfg,ref,knots,check=False):
  self.cfg=cfg;self.ref=ref;self.knots=knots;self.e=0.;self.base_mode=ref.mode
  off=np.array(cfg['check_offsets'] if check else cfg['offsets'])
  xi=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*off).ravel(),ref.X])
  pr=np.unique(np.r_[np.linspace(0.,1.,cfg['check_pole'] if check else cfg['pole_intervals']),.0001,.001,.01,.03])
  self.x=np.r_[xi,np.zeros(len(pr))];self.rho=np.r_[np.full(len(xi),-1.),pr]
  self.nr=len(self.x);self.na=cfg['check_angles'] if check else cfg['angles']
  if cfg.get('_restore_only'):self.na=min(9,self.na)
  self.theta=np.linspace(0.,pi/self.base_mode,self.na)
  self.nsites=self.nr*self.na;self.fields=[];at=0;radial_cache={}
  for kind,n in [('a',j) for j in range(cfg['harmonics']+1)]+[('m',j) for j in range(1,cfg['harmonics']+1)]+[('n',j) for j in range(cfg['harmonics']+1)]+[('h',0)]:
   even=(n%2==0) if kind in ['a','n'] else (n%2==1 if kind=='m' else True)
   power=max(0,self.base_mode*n-2) if kind!='h' else 2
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
   self.metric_free=[slh.start+j for j in range(3+len(cfg.get('extra_metric_degrees',[])))]
   assert self.metric_free[-1]<self.hi and len(set(cfg.get('extra_metric_degrees',[])))==len(cfg.get('extra_metric_degrees',[]))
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

  self.frozen_metric=cfg.get('frozen_metric')
  if self.frozen_metric:
   assert self.metric_profiles and self.mean_profile is None
   slh=self.h_slice
   excluded={self.a0,self.m1,self.n0,self.n1}
   self.free=np.array([j for j in range(at) if j not in excluded and (j<slh.start or j>=slh.stop)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1,self.n1]
   cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.,-1.]
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=None;self.nu=self.rev[self.a1]

  self.dynamic_free_axis=bool(cfg.get('dynamic_free_axis'))
  if self.dynamic_free_axis:
   assert self.metric_profiles and not self.frozen_metric
   slh=self.h_slice;active_metric=set(self.metric_free+[self.hi])
   excluded={self.a0,self.m1,self.n0,self.n1}
   self.free=np.array([j for j in range(at) if j not in excluded and (j<slh.start or j>=slh.stop or j in active_metric)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1,self.n1]
   cols=list(range(len(self.free)))+[self.rev[self.a1],self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.,-1.]
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=None;self.nu=self.rev[self.a1];self.hparam=self.rev[self.hi]

  maps={}
  for name,kind,dx,dt in [('A','a',0,0),('Ax','a',1,0),('At','a',0,1),
                         ('M','m',0,0),('Mx','m',1,0),('Mt','m',0,1),('N','n',0,0),('Nt','n',0,1),('Nx','n',1,0),('H','h',0,0)]:
   if name=='Nx' and not any(cfg['regularization']) and not cfg.get('cofactor_gauss'):
    maps[name]=sp.csr_matrix((self.nsites,self.nv));continue
   blocks=[]
   for k,n,D,sl in self.fields:
    if k!=kind:blocks.append(sp.csr_matrix((self.nsites,D.n)));continue
    w=self.base_mode*n
    if k in ['a','n']:tr=np.cos(w*self.theta) if dt==0 else -w*np.sin(w*self.theta)
    elif k=='m':tr=np.sin(w*self.theta) if dt==0 else w*np.cos(w*self.theta)
    else:tr=np.ones(self.na)
    if k=='h' and self.metric_profiles:
     PP=np.zeros((self.nr,D.n));PP[:,[j-sl.start for j in self.metric_free]+[self.hi-sl.start]]=self.Hprofile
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
    V=np.zeros((self.nr,len(self.metric_free)+1))
    V[inside]=self.Hxprofile[inside]*(vv[inside]/gg['r'][inside])[:,None]
    V[~inside,-1]=2*gg['cos'][~inside]/(ref.cut**2*gg['R'][~inside])
    P[:,[j-sl.start for j in self.metric_free]+[self.hi-sl.start]]=V
   else:
    P[inside]=D.P[1][inside].toarray()*(vv[inside]/(gg['r'][inside]*E0[inside]))[:,None]
    for j in range(D.np):
     power=2+2*j
     P[~inside,-D.np+j]=power*gg['cos'][~inside]*t**(power-2)/(ref.cut**2*gg['R'][~inside])
   blocks.append(sp.kron(sp.csr_matrix(P),sp.csr_matrix(np.ones((self.na,1))),format='csr'))
  self.KL=sp.hstack(blocks,format='csr')
  self.scale=1/(1+self.ar)
  self.RegFull=sp.csc_matrix((self.nv,self.nv))
  if not check and not cfg.get('_skip_regularization'):
   reg=[(maps['A'],1.),(maps['M'],1.),(maps['Ax'],.15),(maps['Mx'],.15),(maps['At'],.15),(maps['Mt'],.15),(maps['N'],1.),(maps['Nt'],.15),(maps['Nx'],.15),(maps['H'],1.),(self.KL,.03)]
   for P,weight in reg:
    if not P.nnz:continue
    term=(P.T@P).tocsc();term.data*=weight*weight/self.nsites
    self.RegFull=self.RegFull+term
    del term
  self.axis_base=bool(cfg.get('axisymmetric_metric_base'))
  self.pole_base=1/ref.q
  if self.axis_base:
   assert self.frozen_metric and not cfg.get('rational_gauss')
   aa,nn,axx,hh,kk=frozen_axis(ref,self.x,self.rho,self.frozen_metric)
   self.base_a=np.repeat(aa,self.na);self.base_n=np.repeat(nn,self.na);self.base_ax=np.repeat(axx,self.na)
   self.pole_base=np.sqrt(1/ref.q**2+2*self.frozen_metric['h2']*ref.C**2)
  else:self.base_a=self.ar;self.base_n=self.nref;self.base_ax=self.arp
  self.linear=self.linear_mode()
  unit=self.T0@self.linear
  gg=ref.geometry(self.x,self.rho);A=gg['A'];Ax=gg['Ax'];M=gg['M'];Mx=gg['Mx'];N=gg['N']
  co=np.tile(np.cos(self.base_mode*self.theta),self.nr);si=np.tile(np.sin(self.base_mode*self.theta),self.nr)
  exact={'A':np.repeat(A,self.na)*co,'Ax':np.repeat(Ax,self.na)*co,'At':-self.base_mode*np.repeat(A,self.na)*si,
         'M':np.repeat(M,self.na)*si,'Mx':np.repeat(Mx,self.na)*si,'Mt':self.base_mode*np.repeat(M,self.na)*co,
         'N':np.repeat(N,self.na)*co,'Nt':-self.base_mode*np.repeat(N,self.na)*si}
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
  ref=self.ref;u=self.T0@z;nu=z[self.nu];polar_factor=1. if self.base_mode==2 else 0.
  if self.dynamic_free_axis:
   kap=np.sqrt(1/ref.q**2+2*ref.C**2*u[self.hi])
   physical=np.sqrt(kap*kap+polar_factor*nu*nu)
   mu=physical-kap;u[self.a0]=mu;u[self.n0]=mu
   if not tangent:return u
   dv=polar_factor*nu/physical;dh=ref.C**2*(1/physical-1/kap)
   T=self.T0+sp.csr_matrix(([dv,dv,dh,dh],([self.a0,self.n0,self.a0,self.n0],[self.nu,self.nu,self.hparam,self.hparam])),shape=self.T0.shape)
   return u,T
  if self.frozen_metric:
   fm=self.frozen_metric;h2=fm['h2'];kap=self.pole_base
   extra=0. if self.axis_base else 2*ref.C**2*h2
   mu=np.sqrt(kap*kap+polar_factor*nu*nu+extra)-kap
   u[self.a0]=mu;u[self.n0]=mu
   u[self.metric_free]=fm['parameters'];u[self.hi]=h2
   if not tangent:return u
   deriv=polar_factor*nu/(kap+mu)
   T=self.T0+sp.csr_matrix(([deriv,deriv],([self.a0,self.n0],[self.nu,self.nu])),shape=self.T0.shape)
   return u,T
  mu=z[self.mu]
  u[self.hi]=(2*mu/ref.q+mu*mu-polar_factor*nu*nu)/(2*ref.C**2)
  if not tangent:return u
  T=self.T0+sp.csr_matrix(([(1/ref.q+mu)/ref.C**2,-polar_factor*nu/ref.C**2],([self.hi,self.hi],[self.mu,self.nu])),shape=self.T0.shape)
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
   pol=np.zeros(D.np);pol[0]=(1. if k=='a' else -1.)*self.base_mode*(self.base_mode-1)*ref.cut**(self.base_mode-2)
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
  ac=P['A']@u+e*d['A'];axc=P['Ax']@u+e*d['Ax'];at=P['At']@u+e*d['At']
  nc=P['N']@u+e*d['N'];nt=P['Nt']@u+e*d['Nt'];h=P['H']@u
  a=self.base_a+ac;ax=self.base_ax+axc;n=self.base_n+nc
  m=P['M']@u+e*d['M'];mx=P['Mx']@u+e*d['Mx'];mt=P['Mt']@u+e*d['Mt']
  eh=np.exp(-2*h);kb=self.kr+self.KL@u;K=eh*kb;w=np.exp(h)
  if self.dynamic_free_axis:
   fm=dict(parameters=[float(u[j]) for j in self.metric_free],h2=float(u[self.hi]))
   ra,rn,rx_,rh,rk=frozen_axis(self.ref,self.x,self.rho,fm)
   ba=np.repeat(ra,self.na);bn=np.repeat(rn,self.na)
   a=ba+ac;n=bn+nc
   f0=self.r*axc+self.v*(ac-nc)-w*mt
   f2=ba*nc+bn*ac+ac*nc-m*m
  else:
   f0=self.r*ax+self.v*(a-n)-w*mt
   f2=a*n-m*m-K
  f1=self.r*mx+2*self.v*m-w*nt
  gs=1/(1+self.ar*self.ar)
  residual=np.r_[self.scale*f0,self.scale*f1,gs*f2]
  disc=np.sqrt((a-n)**2+4*m*m)
  lp=(a+n+disc)/2;lm=(a+n-disc)/2;curv=np.maximum(abs(lp),abs(lm))
  stats=dict(peak=float(np.max(abs(residual))),rms=float(np.sqrt(np.mean(residual**2))),
             codazzi_peak=float(np.max(abs(residual[:2*self.nsites]))),gauss_peak=float(abs(gs*f2).max()),
             amin=float(a.min()),curvature=float(curv.max()),hmax=float(abs(h).max()),
             control=float(self.control@z),pole_mean=float(self.pole_base+u[self.a0]),pole_anisotropy=float(z[self.nu]) if self.base_mode==2 else 0.,leading_mode_coefficient=float(z[self.nu]))
  if self.dynamic_free_axis:
   stats['pole_mean']=float(np.sqrt(1/self.ref.q**2+2*self.ref.C**2*u[self.hi])+u[self.a0])
   stats['axis_min_squared']=float(np.min(ra*ra))
   stats['polar_metric_parameter']=float(u[self.hi])
  if self.metric_profiles:stats['metric_parameters']=[float(u[j]) for j in self.metric_free]
  cache=(a,m,n,at,mt,nt,h,K,lp,lm)
  if not jac:return residual,stats,cache
  DK=diag(eh)@(self.KL-2*diag(kb)@P['H'])
  DN=P['N'];DNt=P['Nt']
  J0=diag(self.r)@P['Ax']+diag(self.v)@(P['A']-DN)-diag(w)@P['Mt']-diag(w*mt)@P['H']
  J1=diag(self.r)@P['Mx']+2*diag(self.v)@P['M']-diag(w)@DNt-diag(w*nt)@P['H']
  DA=P['A']
  if self.dynamic_free_axis:
   rr=np.divide(self.v*self.v,self.r*self.r,out=np.zeros(self.nsites),where=self.r>0)
   DBa=diag(rr*eh/ba)@P['H']
   origins=np.flatnonzero(self.r==0)
   if len(origins):
    DBa=DBa+sp.csr_matrix((self.ref.C**2/ba[origins],(origins,np.full(len(origins),self.hi))),shape=P['H'].shape)
   DBn=diag(1/ba)@DK-diag(bn/ba)@DBa
   J2=diag(n)@P['A']+diag(a)@P['N']-2*diag(m)@P['M']+diag(nc)@DBa+diag(ac)@DBn
   DA=P['A']+DBa;DN=P['N']+DBn
  else:J2=diag(n)@P['A']+diag(a)@P['N']-2*diag(m)@P['M']-DK
  J=sp.vstack([diag(self.scale)@J0,diag(self.scale)@J1,diag(gs)@J2],format='csr')@T
  if self.cfg.get('free_amplitude'):
   f0e=self.r*d['Ax']+self.v*(d['A']-d['N'])-w*d['Mt']
   f1e=self.r*d['Mx']+2*self.v*d['M']-w*d['Nt']
   f2e=n*d['A']+a*d['N']-2*m*d['M']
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
    ce=np.sign(lam)*(u2*d['A'][ia]+2*uv*d['M'][ia]+v2*d['N'][ia])
    CJ=CJ+sp.csr_matrix(ce[:,None])@sp.csr_matrix(self.control[None,:])
   cr=abs(lam)-threshold
  else:CJ=sp.csr_matrix((0,self.nz));cr=np.zeros(0)
  return residual,stats,cache,J,T,CJ,cr
 def valid(self,stats):
  window=self.cfg.get('amplitude_window',[-np.inf,np.inf])
  return np.isfinite(stats['peak']) and stats['hmax']<1.5 and stats['pole_mean']>abs(stats['pole_anisotropy'])+.025 and window[0]<=stats['control']<=window[1]

 def solve(self,z,target,stage,out):
  direction=self.linear;current=float(self.control@z)
  window=self.cfg.get('amplitude_window',[target,target])
  if hasattr(self,'marker'):self.e=current
  elif self.cfg.get('free_amplitude') and window[0]<=current<=window[1]:self.e=current
  else:self.e=target;z=z+(target-current)*direction
  damping=self.cfg['damping'];accepted=0
  cached_A=None;cached_dd=None;build_iteration=-100000;cached_reg=None;force_rebuild=False
  for it in range(self.cfg['iterations']):
   r,st,cache,J,T,CJ,cr=self.values(z,True)
   log('GC_ITER',stage=stage,iteration=it,stats=st,damping=damping,seconds=time.monotonic()-START,memory=memory())
   if self.cfg.get('max_seconds') and time.monotonic()-START>=self.cfg['max_seconds']:
    log('GC_CHUNK_LIMIT',stage=stage,iteration=it,seconds=time.monotonic()-START);break
   mark=None;crow=None
   if hasattr(self,'marker'):
    mark,crow=self.marker.evaluate(z,True);st['material_chord']=mark;st['material_chord_target']=target
    log('GC_MARKER_ITER',stage=stage,iteration=it,value=mark,target=target)
   if not self.valid(st) or (st['peak']<self.cfg['tolerance'] and (mark is None or abs(mark-target)<self.cfg.get('marker_tolerance',1.e-8))):break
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
   oldmerit=float(rr@rr)+(self.cfg.get('marker_weight',10.)*(mark-target)**2 if mark is not None else 0.);ok=False
   for trial in range(8):
    SS=sp.diags(1/np.sqrt(dd),format='csc')
    MM=(SS@(A+sp.diags(damping*dd,format='csc'))@SS).tocsc()
    if crow is not None:
     sol=SS@solve_normal(MM,SS@np.column_stack([b,crow]),self.cfg.get('normal_solver'))
     denom=float(crow@sol[:,1]);assert denom>0
     step=sol[:,0]+sol[:,1]*(target-mark-crow@sol[:,0])/denom
    elif self.cfg.get('free_amplitude'):step=SS@solve_normal(MM,SS@b,self.cfg.get('normal_solver'))
    else:
     sol=SS@solve_normal(MM,SS@np.column_stack([b,self.control]),self.cfg.get('normal_solver'))
     step=sol[:,0]-sol[:,1]*(self.control@sol[:,0])/(self.control@sol[:,1])
    for j in range(10):
     frac=2.**(-j);zz=z+frac*step
     if not self.cfg.get('free_amplitude'):zz+=(target-self.control@zz)*direction
     nr,ns,nc=self.values(zz)
     cc=np.maximum(np.maximum(abs(nc[-2]),abs(nc[-1]))-self.cfg['curvature_soft'],0.)
     merit=float(np.mean(nr*nr)+self.cfg['curvature_weight']*np.mean(cc*cc))
     if mark is not None:
      if not self.valid(ns):continue
      nm=self.marker.evaluate(zz);merit+=self.cfg.get('marker_weight',10.)*(nm-target)**2
      ns['material_chord']=nm;ns['material_chord_target']=target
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
  if hasattr(self,'marker'):st['material_chord']=self.marker.evaluate(z);st['material_chord_target']=target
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
   if k=='h':continue
   val=np.asarray(D.P[0]@u[sl])
   if n==1:val+=self.e*(gg[{'a':'A','m':'M','n':'N'}[k]]-D.P[0]@lin[sl])
   j=int(np.argmax(abs(val)))
   fields.append(dict(kind=k,mode=self.base_mode*n,peak=float(abs(val[j])),x=float(self.x[j]),rho=float(self.rho[j])))
  log('GC_FIELD_MODES',stage=label,modes=fields)
  res=self.values(z)[0].reshape(3,self.nr,self.na)
  weights=np.ones(self.na);weights[[0,-1]]=.5
  mm=np.arange(2*self.cfg['harmonics']+5)
  co=np.cos(self.base_mode*mm[:,None]*self.theta[None,:]);si=np.sin(self.base_mode*mm[:,None]*self.theta[None,:])
  rows=[]
  for i,name in enumerate(['codazzi_a','codazzi_m','gauss']):
   tr=si if i==1 else co
   coeff=(res[i]*weights[None,:])@tr.T*2/(self.na-1)
   if i!=1:coeff[:,0]*=.5
   peak=np.max(abs(coeff),axis=0)
   order=np.argsort(-peak)[:12]
   row=dict(equation=name,modes=[dict(mode=int(self.base_mode*j),peak=float(peak[j]),x=float(self.x[np.argmax(abs(coeff[:,j]))]),rho=float(self.rho[np.argmax(abs(coeff[:,j]))])) for j in order])
   rows.append(row)
  log('GC_RESIDUAL_MODES',stage=label,blocks=rows)

def cofactor3(B):
 return np.stack((B[2],-B[1],B[0]))
def symdot3(A,B):return A[0]*B[0]+2*A[1]*B[1]+A[2]*B[2]
def determinant3(B):return B[0]*B[2]-B[1]*B[1]
def calibrated_shape(B,K,Bx=None,Kx=None,Bt=None,Btt=None):
 C=cofactor3(B);d=determinant3(B);S=symdot3(B,B);E=K-d
 D=S*S+4*d*E
 with np.errstate(invalid='ignore',divide='ignore'):
  root=np.sqrt(D);lam=2*E/(S+root);P=B+lam*C;CP=cofactor3(P)
  den=symdot3(CP,C)
  def derivative(V,Kv):
   U=V+lam*cofactor3(V)
   lv=(Kv-symdot3(CP,U))/den
   return U+C*lv,lv
  Px=None;Pt=None;Ptt=None
  if Bx is not None:Px,_=derivative(Bx,Kx)
  if Bt is not None:
   Pt,lt=derivative(Bt,0.)
   if Btt is not None:
    V=Btt+lam*cofactor3(Btt)+2*lt*cofactor3(Bt)
    ltt=-(symdot3(CP,V)+2*determinant3(Pt))/den
    Ptt=V+C*ltt
 return P,Px,Pt,Ptt

BasicGCSystem=GCSystem
class CofactorGCSystem(BasicGCSystem):
 def __init__(self,cfg,ref,knots,check=False):
  assert cfg.get('dynamic_free_axis') and not cfg.get('rational_gauss')
  super().__init__(cfg,ref,knots,check)
  gg=ref.geometry(self.x,self.rho);t=gg['t'];alpha,ap,app=ref.angle(t)
  H,Hx,Hxx=metric_profiles(ref,self.x,self.rho,True)
  w=np.divide(gg['rx'],gg['r'],out=np.zeros(self.nr),where=gg['r']>0)
  wx=np.divide(gg['rxx'],gg['r'],out=np.zeros(self.nr),where=gg['r']>0)-w*w
  kxlin=wx[:,None]*Hx+w[:,None]*Hxx
  polar=self.rho>=0
  Rt=np.zeros(self.nr);large=t>=1.e-5
  Rt[large]=(gg['cos'][large]-gg['R'][large])/t[large]
  small=~large;tt=t[small];kap=ref.kappa
  Rt[small]=-kap*kap*tt/3+4*(-kap*ref.a3+kap**4/24)*tt**3/5
  kxlin[polar]=0.
  kxlin[polar,-1]=2/ref.cut**2*(np.sin(alpha[polar])*ap[polar]/gg['R'][polar]+gg['cos'][polar]*Rt[polar]/gg['R'][polar]**2)
  self.K0x=np.repeat(gg['arx']*ap-gg['ar']*app,self.na)
  def metricmap(V):
   rows=np.repeat(np.arange(self.nr),len(self.metric_free)+1)
   cols=np.tile(self.metric_free+[self.hi],self.nr)
   X=sp.csr_matrix((V.ravel(),(rows,cols)),shape=(self.nr,self.nv))
   return sp.kron(X,sp.csr_matrix(np.ones((self.na,1))),format='csr')
  self.HX=metricmap(Hx);self.KXL=metricmap(kxlin)
  Nx=app*gg['A']/gg['ar']-ap*gg['Ax']/gg['ar']+ap*gg['A']*gg['arx']/gg['ar']**2
  desired=np.repeat(Nx,self.na)*np.tile(np.cos(self.base_mode*self.theta),self.nr)
  self.defects['Nx']=desired-self.maps['Nx']@(self.T0@self.linear)
  self.cof_rr=np.divide(self.v*self.v,self.r*self.r,out=np.zeros(self.nsites),where=self.r>0)
  self.cof_w=np.divide(self.v,self.r,out=np.zeros(self.nsites),where=self.r>0)
  self.cof_origin=self.r==0

 def pointwise(self,U):
  ac,m,nc,axc,mx,nxc,at,mt,nt,h,K,Kx=U
  a2=self.ar*self.ar-self.cof_rr*np.expm1(-2*h)
  a2=np.where(self.cof_origin,K,a2)
  with np.errstate(invalid='ignore',divide='ignore'):
   ba=np.sqrt(a2);bn=K/ba;bax=-self.cof_w*(ba-bn)
   bnx=(Kx-bn*bax)/ba
   bax=np.where(self.cof_origin,0.,bax);bnx=np.where(self.cof_origin,0.,bnx)
   B=np.stack((ba+ac,m,bn+nc))
   Bx=np.stack((bax+axc,mx,bnx+nxc));Bt=np.stack((at,mt,nt))
   P,Px,Pt,_=calibrated_shape(B,K,Bx,Kx,Bt)
   speed=np.exp(h)
   f0=self.r*Px[0]+self.v*(P[0]-P[2])-speed*Pt[1]
   f1=self.r*Px[1]+2*self.v*P[1]-speed*Pt[2]
  return np.concatenate((np.stack((f0,f1)),P),axis=0),Pt

 def values(self,z,jac=False):
  if self.cfg.get('free_amplitude'):self.e=float(self.control@z)
  if jac:u,T=self.full(z,True)
  else:u=self.full(z)
  P=self.maps;d=self.defects;e=self.e
  names=['A','M','N','Ax','Mx','Nx','At','Mt','Nt']
  U=[P[name]@u+e*d[name] for name in names]
  h=P['H']@u;hx=self.HX@u;eh=np.exp(-2*h);kb=self.kr+self.KL@u;kxb=self.K0x+self.KXL@u
  K=eh*kb;Kx=eh*(kxb-2*hx*kb)
  U=np.stack(U+[h,K,Kx])
  V,Pt=self.pointwise(U);a,m,n=V[2:]
  gs=1/(1+self.ar*self.ar);f2=a*n-m*m-K
  residual=np.r_[self.scale*V[0],self.scale*V[1],gs*f2]
  disc=np.sqrt((a-n)**2+4*m*m);lp=(a+n+disc)/2;lm=(a+n-disc)/2
  curv=np.maximum(abs(lp),abs(lm))
  stats=dict(peak=float(abs(residual).max()),rms=float(np.sqrt(np.mean(residual**2))),
             codazzi_peak=float(abs(residual[:2*self.nsites]).max()),gauss_peak=float(abs(gs*f2).max()),
             amin=float(a.min()),curvature=float(curv.max()),hmax=float(abs(h).max()),
             control=float(self.control@z),pole_mean=float(np.sqrt(1/self.ref.q**2+2*self.ref.C**2*u[self.hi])+u[self.a0]),
             pole_anisotropy=float(z[self.nu]) if self.base_mode==2 else 0.,leading_mode_coefficient=float(z[self.nu]),
             polar_metric_parameter=float(u[self.hi]),metric_parameters=[float(u[j]) for j in self.metric_free],
             cofactor_gauss=True,axis_min_squared=float(np.nanmin(self.ar*self.ar-self.cof_rr*np.expm1(-2*h))))
  cache=(a,m,n,Pt[0],Pt[1],Pt[2],h,K,lp,lm)
  if not jac:return residual,stats,cache
  DK=diag(eh)@(self.KL-2*diag(kb)@P['H'])
  DKx=diag(eh)@(self.KXL-2*diag(kb)@self.HX-2*diag(hx)@self.KL-2*diag(kxb-2*hx*kb)@P['H'])
  inputmaps=[P[name] for name in names]+[P['H'],DK,DKx]
  coeff=np.empty((5,len(U),self.nsites));eps=1.e-30
  for j in range(len(U)):
   pert=U.astype(complex);pert[j]+=1j*eps
   coeff[:,j]=np.imag(self.pointwise(pert)[0])/eps
  del pert
  derivatives=[]
  for b in range(5 if np.any(curv>self.cfg['curvature_soft']) else 2):
   row=sp.csr_matrix((self.nsites,self.nv))
   for j,mat in enumerate(inputmaps):
    if mat.nnz:row=row+diag(coeff[b,j])@mat
   row=row@T
   if self.cfg.get('free_amplitude'):
    de=sum(coeff[b,j]*d[name] for j,name in enumerate(names))
    row=row+sp.csr_matrix(de[:,None])@sp.csr_matrix(self.control[None,:])
   derivatives.append(row)
  del coeff,inputmaps,DK,DKx,U
  J=sp.vstack([diag(self.scale)@derivatives[0],diag(self.scale)@derivatives[1],sp.csr_matrix((self.nsites,self.nz))],format='csr')
  active=curv>self.cfg['curvature_soft']
  if active.any():
   ia=np.flatnonzero(active);choose=abs(lp[ia])>=abs(lm[ia]);lam=np.where(choose,lp[ia],lm[ia])
   diff=a[ia]-n[ia];dd=np.maximum(np.sqrt(diff*diff+4*m[ia]*m[ia]),1.e-14);sign=np.where(choose,1.,-1.)
   u2=(1+sign*diff/dd)/2;v2=1-u2;uv=sign*m[ia]/dd
   CJ=diag(np.sign(lam))@(diag(u2)@derivatives[2][ia]+2*diag(uv)@derivatives[3][ia]+diag(v2)@derivatives[4][ia])
   cr=abs(lam)-self.cfg['curvature_soft']
  else:CJ=sp.csr_matrix((0,self.nz));cr=np.zeros(0)
  return residual,stats,cache,J,T,CJ,cr

def GCSystem(cfg,ref,knots,check=False):
 return CofactorGCSystem(cfg,ref,knots,check) if cfg.get('cofactor_gauss') else BasicGCSystem(cfg,ref,knots,check)


class FrameRecovery:
 def __init__(self,system,z,ntheta):
  self.sys=system;self.ref=system.ref;self.theta=np.linspace(0.,pi/system.base_mode,ntheta)
  a=pi/system.base_mode;c=np.cos(a);s=np.sin(a)
  self.reflection=np.array([[c,s,0.],[s,-c,0.],[0.,0.,-1.]])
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
  if self.sys.axis_base or self.sys.dynamic_free_axis:
   fm=self.sys.frozen_metric
   if self.sys.dynamic_free_axis:fm=dict(parameters=self.metric_parameters[:-1].tolist(),h2=float(self.metric_parameters[-1]))
   aa,nn,axx,hh,kk=frozen_axis(ref,np.array([0. if pole else t]),np.array([t if pole else -1.]),fm)
   ar=float(aa[0]);kr=float(kk[0]);KL=0.
  return v,ar,kr,KL,h,r,speed,speedp

 def shape(self,t,pole):
  v,ar,kr,KL,h,r,speed,speedp=self.scalar(t,pole)
  th=self.theta;a=np.full(self.nt,ar);m=np.zeros(self.nt);nn=np.full(self.nt,kr/ar)
  at=m.copy();att=m.copy();mt=m.copy();mtt=m.copy();nt=m.copy();ntt=m.copy()
  for val,(kind,n,D,sl) in zip(v,self.sys.fields):
   w=self.sys.base_mode*n
   if kind=='a':
    a+=val*np.cos(w*th);at-=w*val*np.sin(w*th);att-=w*w*val*np.cos(w*th)
   elif kind=='m':
    m+=val*np.sin(w*th);mt+=w*val*np.cos(w*th);mtt-=w*w*val*np.sin(w*th)
   elif kind=='n':
    nn+=val*np.cos(w*th);nt-=w*val*np.sin(w*th);ntt-=w*w*val*np.cos(w*th)
  if self.sys.cfg.get('cofactor_gauss'):
   K=kr if self.sys.axis_base or self.sys.dynamic_free_axis else np.exp(-2*h)*(kr+KL)
   P,_,Pt,Ptt=calibrated_shape(np.stack((a,m,nn)),K,Bt=np.stack((at,mt,nt)),Btt=np.stack((att,mtt,ntt)))
   a,m,nn=P;mt=Pt[1];nt=Pt[2];mtt=Ptt[1];ntt=Ptt[2]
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
    reflected=(J[i,j,::-1]@self.reflection.T)*(-1.)**j
    delta[i,j]=.5*((-1.)**i*reflected-J[i,j])
  self.delta=delta
  self.width=self.sys.cfg.get('waist_width',.3)
  self.hp=[np.array([1.,0.,0.,-10.,15.,-6.]),np.array([0.,1.,0.,-6.,8.,-3.]),np.array([0.,0.,.5,-1.5,1.5,-.5])]
  corrected=J+delta
  mismatch=[]
  for i in range(3):
   c=corrected[i,0];reflection=c[::-1]@self.reflection.T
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
  xgrid=np.unique(np.r_[np.linspace(0.,ref.X,cfg['recovery_radial']),self.sys.knots,([cfg['material_marker']['x']] if cfg.get('material_marker') else []),
                         *[b+cfg['ramp']*np.linspace(-.6,.6,31) for b in ref.breaks]])[::-1]
  xgrid=xgrid[(xgrid>=0)&(xgrid<=ref.X)]
  xs=solve_ivp(lambda t,y:self.rhs(t,y,False),[ref.X,0.],ps.y[:,-1],method='DOP853',
      rtol=cfg['ode_rtol'],atol=cfg['ode_atol'],max_step=.015,t_eval=xgrid)
  assert xs.success
  zp=ps.y.T.reshape(-1,3,4,self.nt,3);zx=xs.y.T.reshape(-1,3,4,self.nt,3)
  zcenter=float(np.mean(zx[-1,0,0,:,2]))
  corrected_waist=self.waist_correction(zx[-1],zcenter)
  radius=0.;peak=0.;kmax=0.;normalerr=0.;fsite=None;metric_site=None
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
    defect=normop(aa-1,bb,cc-1);mi=int(np.argmax(defect))
    if defect[mi]>peak:peak=float(defect[mi]);metric_site=[bool(pole),float(t),float(th[mi])]
    NN=np.cross(Ft,Fu)*np.sign(s);NN/=np.linalg.norm(NN,axis=1)[:,None]
    normalerr=max(normalerr,float(np.linalg.norm(NN-VV[0,3],axis=1).max()))
    l=-np.sum(NN*Fuu,axis=1)/(s*s);v=-np.sum(NN*Fut,axis=1)/(abs(s)*r);w=-np.sum(NN*Ftt,axis=1)/(r*r)
    det=aa*cc-bb*bb;tr=(l*cc+w*aa-2*v*bb)/det;dd=(l*w-v*v)/det
    kk=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*dd)))
    j=int(np.argmax(kk))
    if kk[j]>kmax:kmax=float(kk[j]);fsite=[bool(pole),float(t),float(th[j])]
  W=zx[-1];F=W[0,0].copy();F[:,2]-=zcenter
  mismatch0=float(abs(F-F[::-1]@self.reflection.T).max())
  V=W[0,2];mismatch1=float(abs(V+V[::-1]@self.reflection.T).max())
  a,m,n,mt,nt,mtt,ntt,r,s,sp_=self.shape(0.,False)
  D2=sp_*W[0,2]-s*s*n[:,None]*W[0,3]
  mismatch2=float(abs(D2-D2[::-1]@self.reflection.T).max())
  marked=0.;marksite=None
  for pole,grid,arr in [(True,pgrid,zp),(False,xgrid,zx)]:
   for t,VV in zip(grid,arr):
    FF=VV[0,0].copy();FF[:,2]-=zcenter
    if not pole:FF+=self.corrected(t,0,0)
    F0=FF[0];F1=FF[-1]
    if self.sys.base_mode==2:value=float(np.hypot(abs(F0[0])-abs(F1[1]),abs(F0[2])-abs(F1[2])))
    elif self.sys.base_mode%2:value=float(abs(np.linalg.norm(F0)-np.linalg.norm(F1)))
    else:value=0.
    if value>marked:marked=value;marksite=[bool(pole),float(t)]
  path=out/('gc-positions-%02d.npz'%stage)
  np.savez_compressed(path,theta=th,x=xgrid,rho=pgrid,interior=zx,polar=zp,zcenter=zcenter,waist_delta=self.delta,waist_width=self.width)
  ans=dict(stage=stage,metric_peak=peak,metric_site=metric_site,radius=radius,curvature=kmax,focus=.2*radius*kmax,
      focal_site=fsite,normal_mismatch=normalerr,waist_position_mismatch=mismatch0,
      waist_tangent_mismatch=mismatch1,waist_second_jet_mismatch=mismatch2,
      candidate_four_label=marked if self.sys.base_mode==2 else None,candidate_antipodal_chord=marked if self.sys.base_mode%2 else None,marked_site=marksite,corrected_waist_mismatches=corrected_waist,waist_correction_jet_max=float(abs(self.delta).max()),
      sha=hashlib.sha256(path.read_bytes()).hexdigest(),ode_evaluations=ps.nfev+xs.nfev,seconds=time.monotonic()-START)
  log('GC_RECOVERY',**ans);return ans


def restore_coefficients(system,cfg):
 spec=cfg['restore'];path=Path(spec['input'])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==spec['sha']
 data=np.load(path,allow_pickle=False);oldcfg=json.loads(str(data['config']))
 assert oldcfg.get('fundamental_mode',2)==cfg.get('fundamental_mode',2)
 assert not oldcfg.get('local_angular') and not oldcfg.get('rational_gauss'), 'restore the complete polynomial shape state'
 oldcfg['_skip_regularization']=True;oldcfg['_restore_only']=True
 old=GCSystem(oldcfg,Reference(oldcfg),data['knots'])
 oldz=data['z'];e=float(old.control@oldz);old.e=e
 oldu=old.full(oldz);oldlin=old.T0@old.linear
 newu=system.T0@(e*system.linear)
 lookup={(kind,n):(D,sl) for kind,n,D,sl in old.fields}
 oldpars=oldu[old.metric_free+[old.hi]]
 newpars=np.zeros(len(system.metric_free)+1);newpars[:3]=oldpars[:3];newpars[-1]=oldpars[-1]
 olddegrees=oldcfg.get('extra_metric_degrees',[]);newdegrees=cfg.get('extra_metric_degrees',[])
 for j,degree in enumerate(olddegrees):
  assert degree in newdegrees,'do not discard an old metric direction'
  newpars[3+newdegrees.index(degree)]=oldpars[3+j]
 for kind,n,D,sl in system.fields:
  if (kind,n) not in lookup:continue
  OD,osl=lookup[kind,n]
  if kind=='h' and system.metric_profiles:
   assert old.metric_profiles and oldcfg['metric_profiles']==cfg['metric_profiles']
   newu[system.metric_free+[system.hi]]=newpars
   continue
  corr=oldu[osl]-e*oldlin[osl]
  val=OD.evaluate(system.x,system.rho)[0]@corr
  pol=np.zeros(D.np);pol[:min(D.np,OD.np)]=corr[-OD.np:][:D.np]
  if kind in ['a','n'] and n==0 and (system.axis_base or old.axis_base or system.dynamic_free_axis or old.dynamic_free_axis):
   def pars_for(model):return oldpars if model is old else newpars
   def metric(model):
    pars=pars_for(model)
    return dict(parameters=pars[:-1].tolist(),h2=float(pars[-1])) if model.dynamic_free_axis else model.frozen_metric
   def polebase(model):
    pars=pars_for(model)
    return np.sqrt(1/model.ref.q**2+2*model.ref.C**2*pars[-1]) if model.dynamic_free_axis else model.pole_base
   def shift(model,x,rho):
    g=model.ref.geometry(x,rho)
    if not model.axis_base and not model.dynamic_free_axis:return np.zeros(len(x))
    aa,nn,axx,hh,kk=frozen_axis(model.ref,x,rho,metric(model))
    return aa-g['ar'] if kind=='a' else nn-g['K']/g['ar']
   val+=shift(old,system.x,system.rho)-shift(system,system.x,system.rho)
   pr=.5*(1-np.cos(np.linspace(0.,pi,81)));px=np.zeros(len(pr))
   target=OD.evaluate(px,pr)[0]@corr+shift(old,px,pr)-shift(system,px,pr)
   PB=D.evaluate(px,pr)[0][:,-D.np:].toarray()
   pol[0]=corr[-OD.np]+polebase(old)-polebase(system)
   pol[1:]=np.linalg.lstsq(PB[:,1:],target-PB[:,0]*pol[0],rcond=1.e-13)[0]
  A=D.P[0][:,:D.n-D.np].toarray()
  rhs=val-D.P[0][:,-D.np:]@pol
  fit=np.linalg.lstsq(A,rhs,rcond=1.e-13)[0]
  if kind=='m' and n==1:
   row=D.waist[:-D.np];want=-D.waist[-D.np:]@pol
   fit+=row*(want-row@fit)/(row@row)
  newu[sl]+=np.r_[fit,pol]
 z=system.reduce(newu);system.e=e
 mismatch=float(abs(system.full(z)-newu).max())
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

def cofactor_algebra_gate():
 B=np.array([[0.,.7,1.2,1.],[.8,.2,-.3,.0],[-.5,-.4,1.7,.0]])
 K=determinant3(B)+np.array([.001,-.002,.003,-.004])
 V=np.array([[.3,-.2,.2,.4],[-.1,.4,.1,.3],[.2,.1,-.3,.2]])
 W=np.array([[-.2,.3,.1,-.1],[.2,.2,-.2,.1],[.1,-.2,.3,.2]])
 P,_,Pt,Ptt=calibrated_shape(B,K,Bt=V,Btt=W)
 ep=2.e-5
 plus=calibrated_shape(B+ep*V+.5*ep*ep*W,K)[0]
 minus=calibrated_shape(B-ep*V+.5*ep*ep*W,K)[0]
 first=float(abs((plus-minus)/(2*ep)-Pt).max())
 second=float(abs((plus+minus-2*P)/(ep*ep)-Ptt).max())
 gauss=float(abs(determinant3(P)-K).max())
 log('COFACTOR_ALGEBRA_GATE',gauss=gauss,first=first,second=second,zero_a=float(P[0,0]),parabolic_input=True)
 assert gauss<2.e-14 and first<2.e-8 and second<1.e-5

class MeridianChord:
 """An adjoint for actual radii on two mirror meridians, away from the closing collar."""
 def __init__(self,system):
  self.sys=system;self.cfg=system.cfg['material_marker'];ref=system.ref
  assert system.dynamic_free_axis and system.base_mode==2
  self.x=float(self.cfg['x']);assert system.cfg.get('waist_width',.3)<self.x<ref.X
  self.end=ref.L-self.x;self.sign=float(self.cfg.get('sign',1.));self.last=None
  breaks=np.unique(np.r_[0.,np.linspace(0.,ref.cut,25),ref.L-system.knots,self.end])
  breaks=breaks[(breaks>=0)&(breaks<=self.end)];breaks=np.unique(np.r_[breaks,self.end])
  nodes,weights=np.polynomial.legendre.leggauss(self.cfg.get('quadrature_order',12))
  half=.5*np.diff(breaks);center=.5*(breaks[1:]+breaks[:-1])
  self.t=(center[:,None]+half[:,None]*nodes).ravel();self.weights=(half[:,None]*weights).ravel()
  pole=self.t<ref.cut;self.px=np.where(pole,0.,ref.L-self.t);self.rho=np.where(pole,self.t/ref.cut,-1.)
  self.geom=ref.geometry(self.px,self.rho);N=len(self.t);blocks=[[],[]];ablocks=[[],[]]
  for kind,n,D,sl in system.fields:
   P=D.evaluate(self.px,self.rho)[0] if kind=='n' else sp.csr_matrix((N,D.n))
   blocks[0].append(P);blocks[1].append(P*((-1.)**n) if kind=='n' else P)
   A=D.evaluate(self.px,self.rho)[0] if kind=='a' else sp.csr_matrix((N,D.n))
   ablocks[0].append(A);ablocks[1].append(A*((-1.)**n) if kind=='a' else A)
  self.PN=[sp.hstack(b,format='csr') for b in blocks]
  self.PA=[sp.hstack(b,format='csr') for b in ablocks]
  linear=system.T0@system.linear
  self.dN=[self.geom['N']-self.PN[0]@linear,-self.geom['N']-self.PN[1]@linear]
  self.dA=[self.geom['A']-self.PA[0]@linear,-self.geom['A']-self.PA[1]@linear]
  H,Hx=metric_profiles(ref,self.px,self.rho);cols=system.metric_free+[system.hi]
  def embed(v):
   Q=sp.csr_matrix((v.ravel(),(np.repeat(np.arange(N),len(cols)),np.tile(cols,N))),shape=(N,system.nv))
   Q.eliminate_zeros();return Q
  self.PH=embed(H);self.PK=embed(Hx*(self.geom['rx']/self.geom['r'])[:,None])
 def evaluate(self,z,jac=False):
  system=self.sys;ref=system.ref;system.e=float(system.control@z)
  if self.last is None or not np.array_equal(z,self.last['z']):
   frame=FrameRecovery(system,z,2)
   signs=np.array([1.,-1.])
   def rhs(t,Y):
    pole=t<ref.cut;coordinate=t/ref.cut if pole else ref.L-t
    shape=frame.shape(coordinate,pole);n=shape[2]
    speed=abs(shape[8])/(ref.cut if pole else 1.)
    return np.r_[speed*n,speed*np.cos(Y[:2]),speed*np.sin(Y[:2])]
   sol=solve_ivp(rhs,[0.,self.end],np.zeros(6),method='DOP853',rtol=4.e-14,atol=3.e-16,max_step=.004,dense_output=True)
   assert sol.success
   end=sol.y[:,-1];self.last=dict(z=z.copy(),solution=sol,end=end,raw=float(end[2]-end[3]))
  value=self.sign*self.last['raw']
  if not jac:return value
  u,T=system.full(z,True);h=np.asarray(self.PH@u);eh=np.exp(-2*h)
  pars=u[system.metric_free+[system.hi]]
  fm=dict(parameters=pars[:-1].tolist(),h2=float(pars[-1]))
  ba,bn,ax,hh,kk=frozen_axis(ref,self.px,self.rho,fm)
  kb=self.geom['K']+self.PK@u
  DK=diag(eh)@(self.PK-2*diag(kb)@self.PH)
  DA=diag(self.geom['rx']**2*eh/(self.geom['r']**2*ba))@self.PH
  DN=diag(1/ba)@DK-diag(bn/ba)@DA
  nn=np.column_stack([bn+P@u+system.e*d for P,d in zip(self.PN,self.dN)])
  aa=np.column_stack([ba+P@u+system.e*d for P,d in zip(self.PA,self.dA)])
  ca=np.zeros_like(nn);cn=np.ones_like(nn);ck=np.zeros_like(nn)
  if system.cfg.get('cofactor_gauss'):
   raw=np.stack((aa,np.zeros_like(aa),nn))
   cal=calibrated_shape(raw,kk[:,None])[0]
   aphys=cal[0];nphys=cal[2];C=cofactor3(raw)
   den=symdot3(cofactor3(cal),C)
   E=kk[:,None]-aa*nn;S=aa*aa+nn*nn
   lam=2*E/(S+np.sqrt(S*S+4*aa*nn*E))
   ca=lam-aa*(nphys+aphys*lam)/den
   cn=1-aa*(nphys*lam+aphys)/den
   ck=aa/den
   nn=nphys
  Y=self.last['solution'].sol(self.t);psi=Y[:2].T;Q=self.last['end'][None,4:6]-Y[4:6].T
  speed=np.exp(h);wn=-self.weights[:,None]*speed[:,None]*Q
  wh=self.weights[:,None]*speed[:,None]*(np.cos(psi)-nn*Q)
  row=np.asarray((wh[:,0]-wh[:,1])@self.PH).ravel();ed=0.
  for j,sgn in enumerate([1.,-1.]):
   Dphys=diag(ca[:,j])@(self.PA[j]+DA)+diag(cn[:,j])@(self.PN[j]+DN)+diag(ck[:,j])@DK
   row+=sgn*np.asarray(wn[:,j]@Dphys).ravel()
   ed+=sgn*(wn[:,j]@(ca[:,j]*self.dA[j]+cn[:,j]*self.dN[j]))
  gradient=np.asarray(row@T).ravel()+ed*system.control
  return value,self.sign*gradient

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 if cfg.get('cofactor_gauss'):cofactor_algebra_gate()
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
 sys0.e=float(sys0.control@z)
 baseline=None if cfg.get('frozen_metric') else FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(-1,out)
 if cfg.get('expect_linear_kernel'):assert baseline is not None and baseline['metric_peak']<5.e-9
 reports=[dict(stage=-1,linearized_residual=linear_error,recovery=baseline)]
 if cfg.get('dynamic_free_axis'):
  za=np.zeros(sys0.nz)
  testpars=[.01,-.002,.005]+[.0003*np.sin(j+1) for j in range(len(sys0.metric_free)-3)]+[.00001]
  for j,v in zip(sys0.metric_free+[sys0.hi],testpars):za[sys0.rev[j]]=v
  astats=sys0.values(za)[1]
  arec=FrameRecovery(sys0,za,13).integrate(-2,out)
  log('GC_AXIS_BASELINE',stats=astats,recovery=arec)
  assert astats['peak']<2.e-12 and arec['metric_peak']<5.e-9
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
 if cfg.get('material_marker'):
  sys0.marker=MeridianChord(sys0)
  value,grad=sys0.marker.evaluate(z,True)
  if cfg['material_marker'].get('auto_sign'):
   sign=1. if sys0.marker.last['raw']>=0 else -1.;sys0.marker.sign=sign;cfg['material_marker']['sign']=sign
   value,grad=sys0.marker.evaluate(z,True)
  checks=[]
  for kind in ['all','metric']:
   direction=np.cos(.119*np.arange(sys0.nz)) if kind=='all' else np.zeros(sys0.nz)
   if kind=='metric':
    for j,column in enumerate(sys0.metric_free):direction[sys0.rev[column]]=np.sin(j+1)
    direction[sys0.hparam]=.001
   direction/=max(1.,float(abs(grad@direction)))
   eps=1.e-5;plus=sys0.marker.evaluate(z+eps*direction);minus=sys0.marker.evaluate(z-eps*direction)
   error=float(abs((plus-minus)/(2*eps)-grad@direction))
   checks.append(dict(kind=kind,derivative=float(grad@direction),defect=error));assert error<3.e-6
  sys0.marker.evaluate(z)
  details=dict(value=value,sign=sys0.marker.sign,x=sys0.marker.x,checks=checks,actual_radii=sys0.marker.last['end'][2:4].tolist(),amplitude=float(sys0.control@z))
  check_frame=FrameRecovery(sys0,z,2).integrate(-3,out)
  check_data=np.load(out/('gc-positions-%02d.npz'%-3),allow_pickle=False)
  ix=int(np.argmin(abs(check_data['x']-sys0.marker.x)))
  assert abs(check_data['x'][ix]-sys0.marker.x)<1.e-14
  points=check_data['interior'][ix,0,0]
  frame_value=float(sys0.marker.sign*(points[0,0]-points[-1,1]))
  details['frame_value']=frame_value;details['frame_difference']=abs(frame_value-value)
  assert details['frame_difference']<2.e-9
  log('GC_MATERIAL_MARKER',**details)
  if cfg.get('marker_diagnostic_only'):
   path=out/'material-marker.json';path.write_text(json.dumps(details,indent=2))
   log('GC_MARKER_COMPLETE',sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-START,memory=memory());return
 targets=cfg['marker_targets'] if hasattr(sys0,'marker') else cfg['amplitudes']
 for stage,target in enumerate(targets):
  log('GC_START',stage=stage,target=target,seconds=time.monotonic()-START)
  z,stats,sha=sys0.solve(z,target,stage,out)
  recovered=FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(stage,out)
  reports.append(dict(stage=stage,target=target,stats=stats,sha=sha,recovery=recovered))
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:
   log('GC_CHUNK_LIMIT',stage=stage,seconds=time.monotonic()-START);break
  (out/'gc-report.json').write_text(json.dumps(reports,indent=2))
  if stats['peak']>cfg['advance_tolerance'] or not sys0.valid(stats) or ('material_chord' in stats and abs(stats['material_chord']-target)>cfg.get('marker_tolerance',1.e-8)):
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
