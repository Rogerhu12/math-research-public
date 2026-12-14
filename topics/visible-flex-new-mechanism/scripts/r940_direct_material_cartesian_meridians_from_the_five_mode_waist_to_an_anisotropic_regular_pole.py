"""A genuine alternating-height static sphere, fitted to one rotational metric."""
import os,sys,json,time,hashlib,resource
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
def smooth(t):
 if t<=0:return 0.
 if t>=1:return 1.
 a=np.exp(-1/t);b=np.exp(-1/(1-t));return a/(a+b)
def normop(a,b,c):return .5*(np.abs(a+c)+np.sqrt((a-c)**2+4*b*b))
def dot(a,b):return np.sum(a*b,axis=0)
def cross(a,b):return np.cross(a.T,b.T).T
class Reference:
 def __init__(self,cfg):
  self.cfg=cfg;self.width=cfg['ramp']
  self.breaks=np.cumsum([1.06/1.43,.545/.627,(2*pi*217*np.sqrt(2)/2000-.545)/.311])
  self.X=float(self.breaks[-1]+cfg['tail_length'])
  def shoot(q,full=False):
   def rhs(x,y):
    f,p,z,Y,W=y;B=self.B(x,q)
    return [p,B*f,1/f**2,2*W,2*B*Y]
   sol=solve_ivp(rhs,[0,self.X],[1.,0.,0.,0.,1.],method='DOP853',rtol=2.4e-13,atol=4.e-14,
                 max_step=min(.015,self.width/3),dense_output=True)
   assert sol.success
   if full:return sol
   F,P,Z,Y,W=sol.y[:,-1];return W+q*Y
  self.q=brentq(lambda q:shoot(q),.18,.36,xtol=2.e-14)
  self.sol=shoot(self.q,True)
  F,P,Z,Y,W=self.sol.y[:,-1]
  self.C=(F+P/self.q)/2;self.D=(F-P/self.q)/2
  self.Z=Z+1/(2*self.q*self.C*F);self.Y=Y
  assert self.C>0 and self.D>0 and abs(W+self.q*Y)<2.e-11
  log('REFERENCE',q=self.q,X=self.X,C=self.C,D=self.D,pole_height=self.Z,terminal=[F,P,Z,Y,W],
      seconds=time.monotonic()-START)
 def B(self,x,q):
  a=1.43**2
  for c,delta in zip(self.breaks,[-.627**2-1.43**2,-.311**2+.627**2,q*q+.311**2]):
   a+=delta*smooth((x-c)/self.width+.5)
  return a
 def pole(self,rho,power):
  S=self.C+self.D*rho*rho;v=rho**power/S
  w=2*self.D*rho*rho/S
  return [v,-self.q*v*(power-w),self.q**2*v*((power-w)**2-4*self.C*self.D*rho*rho/S**2)]
 def values(self,x,rho):
  n=len(x);r=np.empty(n);z=r.copy();rp=r.copy();zp=r.copy();rpp=r.copy();zpp=r.copy();U=r.copy();V=r.copy()
  inside=rho<0
  if inside.any():
   f,p,zz,Y,W=self.sol.sol(x[inside]);B=np.array([self.B(t,self.q) for t in x[inside]])
   r[inside]=1/f;z[inside]=zz;rp[inside]=-p/f**2;zp[inside]=1/f**2
   rpp[inside]=2*p*p/f**3-B/f;zpp[inside]=-2*p/f**3
   U[inside]=Y/(3*f);V[inside]=p*U[inside]-W/6
  h=~inside
  if h.any():
   t=rho[h];S=self.C+self.D*t*t
   rr,rrp,rrpp=self.pole(t,1)
   r[h]=rr;rp[h]=rrp;rpp[h]=rrpp
   z[h]=self.Z-t*t/(2*self.q*self.C*S)
   zp[h]=t*t/S**2
   zpp[h]=-2*self.q*t*t*(self.C-self.D*t*t)/S**3
   U[h]=self.Y*t**3/(3*S)
   V[h]=self.q*self.Y*t*t*(3*self.C-self.D*t*t)/(6*S)
  return r,z,rp,zp,rpp,zpp,U,V
 def basis(self,rho,power,kind=None):
  if kind!='a':
   v=rho**power;return [v,-self.q*power*v,self.q**2*power*power*v]
  t=rho*rho;S=self.C+self.D*t;T=t+self.q**2*(self.C-self.D*t)**2
  Tp=1-2*self.q**2*self.D*(self.C-self.D*t);Tpp=2*self.q**2*self.D**2
  L=self.D/S-.5*Tp/T
  LL=-self.D**2/S**2-.5*(Tpp/T-(Tp/T)**2)
  u=-2*self.q*t*L
  v=self.q*S/np.sqrt(T)*rho**power
  return [v,v*(u-self.q*power),v*((u-self.q*power)**2+4*self.q**2*t*(L+t*LL))]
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
class GCSystem:
 def __init__(self,cfg,ref,knots,check=False):
  self.cfg=cfg;self.ref=ref;self.knots=knots;self.e=0.
  off=np.array(cfg['check_offsets'] if check else cfg['offsets'])
  xi=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*off).ravel(),ref.X])
  pr=np.unique(np.r_[np.linspace(0.,1.,cfg['check_pole'] if check else cfg['pole_intervals']),.0001,.001,.01,.03])
  self.x=np.r_[xi,np.zeros(len(pr))];self.rho=np.r_[np.full(len(xi),-1.),pr]
  self.nr=len(self.x);self.na=cfg['check_angles'] if check else cfg['angles']
  self.theta=np.linspace(0.,pi/2,self.na)
  self.nsites=self.nr*self.na;self.fields=[];at=0
  for kind,n in [('a',j) for j in range(cfg['harmonics']+1)]+[('m',j) for j in range(1,cfg['harmonics']+1)]+[('h',0)]:
   even=(n%2==0) if kind=='a' else (n%2==1 if kind=='m' else True)
   power=2*max(0,n-1) if kind!='h' else 2
   D=Radial(ref,knots,even,power,self.x,self.rho,'a' if kind=='a' else None)
   self.fields.append((kind,n,D,slice(at,at+D.n)));at+=D.n
  self.nv=at
  self.a0=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='a' and n==0)
  self.a1=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='a' and n==1)
  self.m1=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='m' and n==1)
  self.hi=next(sl.stop-D.np for k,n,D,sl in self.fields if k=='h')
  self.free=np.array([j for j in range(at) if j not in [self.m1,self.hi]])
  self.rev={int(v):i for i,v in enumerate(self.free)}
  rows=list(self.free)+[self.m1];cols=list(range(len(self.free)))+[self.rev[self.a1]]
  vals=[1.]*len(self.free)+[-1.]
  self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
  self.nz=len(self.free);self.control_full=np.zeros(at)
  for k,n,D,sl in self.fields:
   if k=='m' and n==1:self.control_full[sl]=D.waist
  self.control=np.asarray(self.control_full@self.T0).ravel()
  self.mu=self.rev[self.a0];self.nu=self.rev[self.a1]
  inside=self.rho<0;ar=np.empty(self.nr);arp=ar.copy();kr=ar.copy();vv=ar.copy();E0=ar.copy()
  if inside.any():
   f,p,z,Y,W=ref.sol.sol(self.x[inside]);B=np.array([ref.B(t,ref.q) for t in self.x[inside]])
   ar[inside]=f/np.sqrt(1+p*p);kr[inside]=B*ar[inside]**4
   vv[inside]=-p/f;E0[inside]=(1+p*p)/f**4
   arp[inside]=(p/f)*ar[inside]*(1-B*ar[inside]**2)
  t=self.rho[~inside];S=ref.C+ref.D*t*t;T=t*t+ref.q**2*(ref.C-ref.D*t*t)**2
  ar[~inside]=S/np.sqrt(T);kr[~inside]=ref.q**2*ar[~inside]**4
  vv[~inside]=-ref.q*(ref.C-ref.D*t*t)/S
  E0[~inside]=t*t*T/S**4
  arp[~inside]=ref.basis(t,0,'a')[1]/ref.q
  self.ar=np.repeat(ar,self.na);self.arp=np.repeat(arp,self.na)
  self.kr=np.repeat(kr,self.na);self.v=np.repeat(vv,self.na)

  self.mean_profile=None;self.mean_free=[]
  if cfg.get('mean_profile_gauge'):
   D0=next(D for k,n,D,sl in self.fields if k=='a' and n==0)
   sl0=next(sl for k,n,D,sl in self.fields if k=='a' and n==0)
   fitx=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*np.array([0.,.13,.31,.5,.69,.87,1.])).ravel()])
   fitrho=np.full(len(fitx),-1.);PP=D0.evaluate(fitx,fitrho)[0]
   ff,pp,zz,YY,WW=ref.sol.sol(fitx);wanted=ref.q*ff/np.sqrt(1+pp*pp)
   pol=np.zeros(D0.np);pol[0]=1.
   mu_fit=np.linalg.lstsq(PP[:,:D0.n-D0.np].toarray(),wanted-PP[:,-D0.np:]@pol,rcond=1.e-13)[0]
   self.mean_profile=np.r_[mu_fit,pol]
   centers=np.array([np.mean(D0.B.t[j+1:j+6]) for j in range(D0.Q.shape[0])])
   centers=(centers@(D0.Q[:,:-D0.np]**2))/np.sum(D0.Q[:,:-D0.np]**2,axis=0)
   self.mean_free=[sl0.start+int(np.argmin(abs(centers-p))) for p in cfg['mean_control_stations']]
   assert len(set(self.mean_free))==len(self.mean_free)
   allowed=set(self.mean_free+[self.a0])
   self.free=np.array([j for j in range(at) if j not in [self.m1,self.hi] and (j<sl0.start or j>=sl0.stop or j in allowed)])
   self.rev={int(v):i for i,v in enumerate(self.free)}
   rows=list(self.free)+[self.m1];cols=list(range(len(self.free)))+[self.rev[self.a1]]
   vals=[1.]*len(self.free)+[-1.]
   for j,c in enumerate(self.mean_profile):
    fullj=sl0.start+j
    if fullj!=self.a0 and c!=0:rows.append(fullj);cols.append(self.rev[self.a0]);vals.append(c)
   self.T0=sp.csr_matrix((vals,(rows,cols)),shape=(at,len(self.free)))
   self.nz=len(self.free);self.control=np.asarray(self.control_full@self.T0).ravel()
   self.mu=self.rev[self.a0];self.nu=self.rev[self.a1]

  maps={}
  for name,kind,dx,dt in [('A','a',0,0),('Ax','a',1,0),('At','a',0,1),
                         ('M','m',0,0),('Mx','m',1,0),('Mt','m',0,1),('H','h',0,0)]:
   blocks=[]
   for k,n,D,sl in self.fields:
    if k!=kind:blocks.append(sp.csr_matrix((self.nsites,D.n)));continue
    w=2*n
    if k=='a':tr=np.cos(w*self.theta) if dt==0 else -w*np.sin(w*self.theta)
    elif k=='m':tr=np.sin(w*self.theta) if dt==0 else w*np.cos(w*self.theta)
    else:tr=np.ones(self.na)
    blocks.append(sp.kron(D.P[dx],sp.csr_matrix(tr[:,None]),format='csr'))
   maps[name]=sp.hstack(blocks,format='csr')
  self.maps=maps

  blocks=[]
  for k,n,D,sl in self.fields:
   if k!='h':blocks.append(sp.csr_matrix((self.nsites,D.n)));continue
   P=np.zeros((self.nr,D.n));P[inside]=D.P[1][inside].toarray()*(vv[inside]/E0[inside])[:,None]
   for j in range(D.np):
    power=2+2*j
    P[~inside,-D.np+j]=ref.q**2*power*(ref.C-ref.D*t*t)*S**3*t**(power-2)/T
   blocks.append(sp.kron(sp.csr_matrix(P),sp.csr_matrix(np.ones((self.na,1))),format='csr'))
  self.KL=sp.hstack(blocks,format='csr')
  self.scale=1/(1+self.ar)
  reg=[maps['A'],maps['M'],.15*maps['Ax'],.15*maps['Mx'],.15*maps['At'],.15*maps['Mt'],maps['H'],.03*self.KL]
  self.Reg=sp.vstack(reg,format='csr')/np.sqrt(self.nsites)
  self.RegFull=(self.Reg.T@self.Reg).tocsc()
  self.linear=self.linear_mode()
  unit=self.T0@self.linear
  A=np.zeros(self.nr);Ax=A.copy();M=A.copy();Mx=A.copy()
  f,p,z,Y,W=ref.sol.sol(self.x[inside]);BB=np.array([ref.B(t,ref.q) for t in self.x[inside]])
  tt=np.sqrt(1+p*p)
  A[inside]=f*tt*Y;Ax[inside]=p*tt*Y+BB*f*f*p*Y/tt+2*f*tt*W
  M[inside]=f*f*W;Mx[inside]=2*f*p*W+2*BB*f*f*Y
  ap=ref.Y*np.array([ref.q*ref.C**2,1/ref.q-2*ref.q*ref.C*ref.D,ref.q*ref.D**2])
  mp=-ref.q*ref.Y*np.array([ref.C**2,2*ref.C*ref.D,ref.D**2])
  for j in range(3):
   AA=ref.basis(t,2*j,'a');MM=ref.basis(t,2*j)
   A[~inside]+=ap[j]*AA[0];Ax[~inside]+=ap[j]*AA[1]
   M[~inside]+=mp[j]*MM[0];Mx[~inside]+=mp[j]*MM[1]
  co=np.tile(np.cos(2*self.theta),self.nr);si=np.tile(np.sin(2*self.theta),self.nr)
  exact={'A':np.repeat(A,self.na)*co,'Ax':np.repeat(Ax,self.na)*co,'At':-2*np.repeat(A,self.na)*si,
         'M':np.repeat(M,self.na)*si,'Mx':np.repeat(Mx,self.na)*si,'Mt':2*np.repeat(M,self.na)*co}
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
  ref=self.ref;u=self.T0@z;mu=z[self.mu];nu=z[self.nu]
  u[self.hi]=(2*mu/ref.q+mu*mu-nu*nu)/(2*ref.C**2)
  if not tangent:return u
  T=self.T0+sp.csr_matrix(([(1/ref.q+mu)/ref.C**2,-nu/ref.C**2],([self.hi,self.hi],[self.mu,self.nu])),shape=self.T0.shape)
  return u,T
 def linear_mode(self):
  ref=self.ref;u=np.zeros(self.nv);inside=self.rho<0
  fitx=self.x[inside]
  if self.cfg.get('canonical_fit'):
   fitx=np.unique(np.r_[0.,(self.knots[:-1,None]+np.diff(self.knots)[:,None]*np.array([0.,.13,.31,.5,.69,.87,1.])).ravel()])
  fitrho=np.full(len(fitx),-1.)
  f,p,z,Y,W=ref.sol.sol(fitx)
  for k,n,D,sl in self.fields:
   if n!=1 or k not in ['a','m']:continue
   target=f*np.sqrt(1+p*p)*Y if k=='a' else f*f*W
   pol=np.zeros(D.np)
   if k=='a':pol[:3]=ref.Y*np.array([ref.q*ref.C**2,1/ref.q-2*ref.q*ref.C*ref.D,ref.q*ref.D**2])
   else:pol[:3]=-ref.q*ref.Y*np.array([ref.C**2,2*ref.C*ref.D,ref.D**2])
   PP=D.evaluate(fitx,fitrho)[0]
   A=PP[:,:D.n-D.np].toarray()
   rhs=target-PP[:,-D.np:]@pol
   fit=np.linalg.lstsq(A,rhs,rcond=1.e-13)[0]
   if k=='m':
    row=D.waist[:-D.np];want=1.-D.waist[-D.np:]@pol
    fit+=row*(want-row@fit)/(row@row)
   u[sl]=np.r_[fit,pol]
  z=u[self.free]
  return z
 def values(self,z,jac=False):
  if jac:u,T=self.full(z,True)
  else:u=self.full(z)
  P=self.maps;d=self.defects;e=self.e
  a=self.ar+P['A']@u+e*d['A'];ax=self.arp+P['Ax']@u+e*d['Ax'];at=P['At']@u+e*d['At']
  m=P['M']@u+e*d['M'];mx=P['Mx']@u+e*d['Mx'];mt=P['Mt']@u+e*d['Mt'];h=P['H']@u
  eh=np.exp(-2*h);kb=self.kr+self.KL@u;K=eh*kb;w=np.exp(h)/self.ar
  n=(K+m*m)/a;nt=(2*m*mt-n*at)/a
  f0=ax+self.v*(a-n)-w*mt;f1=mx+2*self.v*m-w*nt
  residual=np.r_[self.scale*f0,self.scale*f1]
  disc=np.sqrt((a-n)**2+4*m*m)
  lp=(a+n+disc)/2;lm=(a+n-disc)/2;curv=np.maximum(abs(lp),abs(lm))
  stats=dict(peak=float(np.max(abs(residual))),rms=float(np.sqrt(np.mean(residual**2))),amin=float(a.min()),
             curvature=float(curv.max()),hmax=float(abs(h).max()),control=float(self.control@z),
             pole_mean=float(1/self.ref.q+z[self.mu]),pole_anisotropy=float(z[self.nu]))
  cache=(a,m,n,at,mt,nt,h,K,lp,lm)
  if not jac:return residual,stats,cache
  DK=diag(eh)@(self.KL-2*diag(kb)@P['H'])
  DN=diag(1/a)@(DK+2*diag(m)@P['M']-diag(n)@P['A'])
  DNt=diag(1/a)@(2*diag(mt)@P['M']+2*diag(m)@P['Mt']-diag(at)@DN-diag(n)@P['At']-diag(nt)@P['A'])
  J0=P['Ax']+diag(self.v)@(P['A']-DN)-diag(w)@P['Mt']-diag(w*mt)@P['H']
  J1=P['Mx']+2*diag(self.v)@P['M']-diag(w)@DNt-diag(w*nt)@P['H']
  J=sp.vstack([diag(self.scale)@J0,diag(self.scale)@J1],format='csr')@T
  threshold=self.cfg['curvature_soft'];active=curv>threshold
  if active.any():
   ia=np.flatnonzero(active);aa=a[ia];mm=m[ia];nn=n[ia]
   choose=abs(lp[ia])>=abs(lm[ia]);lam=np.where(choose,lp[ia],lm[ia])
   diff=aa-nn;dd=np.maximum(np.sqrt(diff*diff+4*mm*mm),1.e-14);sign=np.where(choose,1.,-1.)
   u2=(1+sign*diff/dd)/2;v2=1-u2;uv=sign*mm/dd
   CJ=diag(np.sign(lam))@(diag(u2)@P['A'][ia]+2*diag(uv)@P['M'][ia]+diag(v2)@DN[ia])@T
   cr=abs(lam)-threshold
  else:CJ=sp.csr_matrix((0,self.nz));cr=np.zeros(0)
  return residual,stats,cache,J,T,CJ,cr
 def valid(self,stats):
  return np.isfinite(stats['peak']) and stats['amin']>.025 and stats['hmax']<1.5 and stats['pole_mean']>abs(stats['pole_anisotropy'])+.025

 def solve(self,z,target,stage,out):
  self.e=target
  direction=self.linear;z=z+(target-self.control@z)*direction
  damping=self.cfg['damping'];accepted=0
  for it in range(self.cfg['iterations']):
   r,st,cache,J,T,CJ,cr=self.values(z,True)
   log('GC_ITER',stage=stage,iteration=it,stats=st,damping=damping,seconds=time.monotonic()-START,memory=memory())
   if not self.valid(st) or st['peak']<self.cfg['tolerance']:break
   nrow=len(r);J=J/np.sqrt(nrow);rr=r/np.sqrt(nrow)
   if len(cr):
    weight=np.sqrt(self.cfg['curvature_weight']/self.nsites)
    J=sp.vstack([J,weight*CJ],format='csr');rr=np.r_[rr,weight*cr]
   reg=self.cfg['regularization'][min(it,len(self.cfg['regularization'])-1)]
   RG=(T.T@self.RegFull@T).tocsc()
   A=(J.T@J+reg*RG).tocsc();b=-(J.T@rr);dd=np.maximum(A.diagonal(),1.e-10)
   oldmerit=float(rr@rr);ok=False
   for trial in range(8):
    SS=sp.diags(1/np.sqrt(dd),format='csc')
    lu=splu((SS@(A+sp.diags(damping*dd,format='csc'))@SS).tocsc(),permc_spec='COLAMD')
    sol=SS@lu.solve(SS@np.column_stack([b,self.control]))
    step=sol[:,0]-sol[:,1]*(self.control@sol[:,0])/(self.control@sol[:,1])
    for j in range(10):
     frac=2.**(-j);zz=z+frac*step;zz+=(target-self.control@zz)*direction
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
   if not ok:break
  res,st,cache=self.values(z)
  path=out/('gc-state-%02d.npz'%stage)
  np.savez_compressed(path,z=z,u=self.full(z),linear=self.T0@self.linear,e=self.e,knots=self.knots,config=np.array(json.dumps(self.cfg)))
  sha=hashlib.sha256(path.read_bytes()).hexdigest()
  log('GC_SAVED',stage=stage,target=target,stats=st,accepted=accepted,sha=sha,seconds=time.monotonic()-START)
  return z,st,sha

class FrameRecovery:
 def __init__(self,system,z,ntheta):
  self.sys=system;self.ref=system.ref;self.theta=np.linspace(0.,pi/2,ntheta)
  u=system.full(z);cols=[];self.pol=[]
  for k,n,D,sl in system.fields:
   cols.append(D.Q@u[sl]);self.pol.append(u[sl][-D.np:])
  self.B=BSpline(system.fields[0][2].B.t,np.column_stack(cols),5)
  linear=system.T0@system.linear
  self.LB=BSpline(system.fields[0][2].B.t,np.column_stack([D.Q@linear[sl] for k,n,D,sl in system.fields]),5)
  self.polar_mean=float(u[system.a0]);self.MB=None
  if system.mean_profile is not None:
   D0=next(D for k,n,D,sl in system.fields if k=='a' and n==0)
   self.MB=BSpline(D0.B.t,D0.Q@system.mean_profile,5)
  self.nt=ntheta
 def scalar(self,t,pole):
  ref=self.ref
  if not pole:
   v=self.B(t);vp=self.B(t,1)
   f,p,z,Y,W=ref.sol.sol(t);B=ref.B(t,ref.q)
   lv=self.LB(t)
   for j,(kind,n,D,sl) in enumerate(self.sys.fields):
    if n==1 and kind in ['a','m']:
     exact=f*np.sqrt(1+p*p)*Y if kind=='a' else f*f*W
     v[j]+=self.sys.e*(exact-lv[j])
   if self.MB is not None:v[0]+=self.polar_mean*(ref.q*f/np.sqrt(1+p*p)-self.MB(t))
   r=1/f;rp=-p/f**2;zp=1/f**2;rpp=2*p*p/f**3-B/f;zpp=-2*p/f**3
   E0=(1+p*p)/f**4;ar=f/np.sqrt(1+p*p);kr=B*ar**4
   h=v[-1];hp=vp[-1];KL=rp/(r*E0)*hp
   speed=np.sqrt(E0)*np.exp(h)
   speedp=speed*((rp*rpp+zp*zpp)/E0+hp)
  else:
   rho=t;S=ref.C+ref.D*t*t;T=t*t+ref.q**2*(ref.C-ref.D*t*t)**2
   ar=S/np.sqrt(T);kr=ref.q**2*ar**4
   v=[];vp=[]
   for (kind,n,D,sl),pol in zip(self.sys.fields,self.pol):
    pp=D.power+2*np.arange(D.np)
    value=float(np.dot(pol,rho**pp))
    deriv=float(sum(c*p*rho**(p-1) for c,p in zip(pol,pp) if p>0))
    if kind=='a':value*=ref.q*ar
    v.append(value);vp.append(deriv)
   v=np.asarray(v);vp=np.asarray(vp);h=v[-1];hp=vp[-1]
   hD=self.sys.fields[-1][2];hpol=self.pol[-1]
   pp=hD.power+2*np.arange(hD.np)
   KL=sum(c*ref.q**2*p*(ref.C-ref.D*t*t)*S**3*t**(p-2)/T for c,p in zip(hpol,pp))
   r=t/S
   c=np.sqrt(T)/(ref.q*S*S)*np.exp(h)
   Tp=2*t-4*ref.q**2*ref.D*t*(ref.C-ref.D*t*t)
   cp=c*(.5*Tp/T-4*ref.D*t/S+hp)
   speed=-c;speedp=-cp
  return v,ar,kr,KL,h,r,speed,speedp
 def shape(self,t,pole):
  v,ar,kr,KL,h,r,speed,speedp=self.scalar(t,pole)
  th=self.theta;a=np.full(self.nt,ar);m=np.zeros(self.nt)
  at=m.copy();att=m.copy();mt=m.copy();mtt=m.copy()
  for val,(kind,n,D,sl) in zip(v,self.sys.fields):
   w=2*n
   if kind=='a':
    a+=val*np.cos(w*th);at-=w*val*np.sin(w*th);att-=w*w*val*np.cos(w*th)
   elif kind=='m':
    m+=val*np.sin(w*th);mt+=w*val*np.cos(w*th);mtt-=w*w*val*np.sin(w*th)
  K=np.exp(-2*h)*(kr+KL);n=(K+m*m)/a
  nt=(2*m*mt-n*at)/a
  ntt=(2*mt*mt+2*m*mtt-2*nt*at-n*att)/a
  return a,m,n,mt,nt,mtt,ntt,r,speed,speedp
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
 old=GCSystem(oldcfg,system.ref,data['knots'])
 oldz=data['z'];e=float(old.control@oldz);old.e=e
 oldu=old.full(oldz);oldlin=old.T0@old.linear
 newu=system.T0@(e*system.linear)
 lookup={(kind,n):(D,sl) for kind,n,D,sl in old.fields}
 for kind,n,D,sl in system.fields:
  if (kind,n) not in lookup:continue
  OD,osl=lookup[kind,n];corr=oldu[osl]-e*oldlin[osl]
  val=OD.evaluate(system.x,system.rho)[0]@corr
  pol=np.zeros(D.np);pol[:min(D.np,OD.np)]=corr[-OD.np:][:D.np]
  A=D.P[0][:,:D.n-D.np].toarray()
  rhs=val-D.P[0][:,-D.np:]@pol
  fit=np.linalg.lstsq(A,rhs,rcond=1.e-13)[0]
  if kind=='m' and n==1:
   row=D.waist[:-D.np];want=-D.waist[-D.np:]@pol
   fit+=row*(want-row@fit)/(row@row)
  newu[sl]+=np.r_[fit,pol]
 z=system.reduce(newu);system.e=e
 mismatch=float(abs(system.full(z)-newu).max())
 log('GC_RESTORED',amplitude=e,old_stats=old.values(oldz)[1],new_stats=system.values(z)[1],
     polar_parameterization_mismatch=mismatch,old_variables=old.nz,new_variables=system.nz,seconds=time.monotonic()-START)
 return z

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 ref=Reference(cfg)
 knots=np.unique(np.r_[np.linspace(0.,ref.X,cfg['radial_intervals']+1),
                      *[b+cfg['ramp']*np.linspace(-.5,.5,cfg.get('ramp_knots',13)) for b in ref.breaks]])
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
 zt=.008*sys0.linear;rt,st,cache,J,T,CJ,cr=sys0.values(zt,True)
 direction=np.sin(.123*np.arange(sys0.nz));direction-=sys0.linear*(sys0.control@direction)
 effect=J@direction;direction/=max(1.,float(abs(effect).max()))
 eps=1.e-6
 plus=sys0.values(zt+eps*direction)[0];minus=sys0.values(zt-eps*direction)[0]
 defect=float(abs((plus-minus)/(2*eps)-J@direction).max())
 log('GC_JACOBIAN',central_step=eps,defect=defect,effect=float(abs(J@direction).max()))
 assert defect<2.e-6
 baseline=FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(-1,out)
 reports=[dict(stage=-1,linearized_residual=linear_error,recovery=baseline)]
 if cfg.get('restore'):z=restore_coefficients(sys0,cfg)
 for stage,target in enumerate(cfg['amplitudes']):
  log('GC_START',stage=stage,target=target,seconds=time.monotonic()-START)
  z,stats,sha=sys0.solve(z,target,stage,out)
  recovered=FrameRecovery(sys0,z,cfg['recovery_angles']).integrate(stage,out)
  reports.append(dict(stage=stage,target=target,stats=stats,sha=sha,recovery=recovered))
  (out/'gc-report.json').write_text(json.dumps(reports,indent=2))
  if stats['peak']>cfg['advance_tolerance'] or not sys0.valid(stats):
   log('GC_STOP',stage=stage,reason='finite collocation accuracy or positive-a coordinate limit')
   break
 check=GCSystem(cfg,ref,knots,True);check.e=float(sys0.e)
 residual,stats,cache=check.values(z)
 log('GC_INDEPENDENT',stats=stats,seconds=time.monotonic()-START)
 reports.append(dict(independent=stats))
 path=out/'gc-report.json';path.write_text(json.dumps(reports,indent=2))
 log('GC_COMPLETE',sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-START,memory=memory())
if __name__=='__main__':main()
