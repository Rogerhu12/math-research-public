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
class Radial:
 def __init__(self,ref,knots,even,power,x,rho):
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
  ending=np.array([ref.pole(np.array([1.]),power+2*j) for j in range(nt)]).reshape(nt,3).T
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
   for j in range(self.np):P[~inside,-self.np+j]=self.ref.pole(rho[~inside],self.power+2*j)[order]
   P[np.abs(P)<2.e-15]=0.
   result.append(sp.csr_matrix(P))
  return result
class Sphere:
 pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
 def __init__(self,cfg,ref,knots,check=False):
  self.cfg=cfg;self.ref=ref;self.knots=knots
  off=np.array(cfg['check_offsets'] if check else cfg['offsets'])
  xi=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*off).ravel(),ref.X])
  pn=cfg['check_pole'] if check else cfg['pole_intervals']
  pr=np.unique(np.r_[np.linspace(.0001,1.,pn+1),.00001,.00003,.0001,.0003,.001,.003,.01,.03])
  self.x=np.r_[xi,np.zeros(len(pr))];self.rho=np.r_[np.full(len(xi),-1.),pr]
  self.nr=len(self.x);self.na=cfg['check_angles']+1 if check else cfg['angles']+1
  self.theta=np.linspace(0.,pi/2,self.na)
  wt=np.ones(self.na)
  wt[[0,-1]]=.5
  wt/=wt.sum();self.wt=wt
  self.nsites=self.nr*self.na
  self.mean=sp.kron(sp.eye(self.nr,format='csr'),sp.csr_matrix(wt[None,:]),format='csr')
  self.repeat=sp.kron(sp.eye(self.nr,format='csr'),sp.csr_matrix(np.ones((self.na,1))),format='csr')
  self.fields=[];at=0
  h=cfg['harmonics']
  for kind,m in [('w',j) for j in range(-2*h+1,2*h,2)]+[('z',2*j) for j in range(h+1)]:
   even=(m%4==1) if kind=='w' else (m%4==2)
   power=max(3,abs(m)) if kind=='w' and m!=1 else (1 if kind=='w' else m)
   D=Radial(ref,knots,even,power,self.x,self.rho)
   self.fields.append((kind,m,D,at));at+=D.n
  self.n=at;self.maps=[]
  for da,db in self.pairs:
   axes=[]
   for axis in range(3):
    mats=[]
    for kind,m,D,start in self.fields:
     if (kind=='w' and axis<2) or (kind=='z' and axis==2):
      phase=-pi/2 if axis==1 else 0.
      a=np.cos(m*self.theta+phase+db*pi/2)*m**db
      if m==0 and db==0:a=np.ones(self.na)
      mats.append(sp.kron(D.P[da],sp.csr_matrix(a[:,None]),format='csr'))
     else:mats.append(sp.csr_matrix((self.nsites,D.n)))
    axes.append(sp.hstack(mats,format='csr'))
   self.maps.append(axes)
  r,z,rp,zp,rpp,zpp,U,V=ref.values(self.x,self.rho)
  self.radial_base=(r,z,rp,zp,rpp,zpp)
  c=np.cos(self.theta);s=np.sin(self.theta);zero=np.zeros((self.nr,self.na))
  self.base=np.array([
   [r[:,None]*c,r[:,None]*s,np.broadcast_to(z[:,None],zero.shape)],
   [rp[:,None]*c,rp[:,None]*s,np.broadcast_to(zp[:,None],zero.shape)],
   [-r[:,None]*s,r[:,None]*c,zero],
   [rpp[:,None]*c,rpp[:,None]*s,np.broadcast_to(zpp[:,None],zero.shape)],
   [-rp[:,None]*s,rp[:,None]*c,zero],
   [-r[:,None]*c,-r[:,None]*s,zero]]).reshape(6,3,-1)
  self.E0=rp*rp+zp*zp;self.G0=r*r
  self.eu=np.repeat(np.sqrt(self.E0),self.na);self.ev=np.repeat(r,self.na)
  self.DU=[M.multiply((1/self.eu)[:,None]).tocsr() for M in self.maps[1]]
  self.DV=[M.multiply((1/self.ev)[:,None]).tocsr() for M in self.maps[2]]
  self.U0=self.base[1]/self.eu;self.V0=self.base[2]/self.ev
  self.amplitude=np.zeros(self.n);self.linear=np.zeros(self.n)
  for kind,m,D,start in self.fields:
   target=None
   if kind=='w' and m==3:target=.25*U
   if kind=='w' and m==-1:target=.75*U
   if kind=='z' and m==2:
    target=V;self.amplitude[start:start+D.n]=D.waist
   if target is not None:
    self.linear[start:start+D.n]=np.linalg.lstsq(D.P[0].toarray(),target,rcond=1.e-13)[0]
  self.waist_amplitude=self.amplitude.copy()
  self.control_rows=np.zeros((4,self.n))
  xr=np.array([cfg['control_x']]);rr=np.array([-1.])
  R0,Z0,_,_,_,_,U0,V0=ref.values(xr,rr)
  direction=np.array([U0[0],V0[0]]);direction/=np.linalg.norm(direction)
  self.control_direction=direction
  self.control_base=np.array([R0[0],R0[0],Z0[0],Z0[0]])
  for kind,m,D,start in self.fields:
   u=D.B(cfg['control_x'])@D.Q
   sl=slice(start,start+D.n)
   if kind=='w':
    self.control_rows[0,sl]=u;self.control_rows[1,sl]=np.sin(m*pi/2)*u
   else:
    self.control_rows[2,sl]=u;self.control_rows[3,sl]=np.cos(m*pi/2)*u
  row=direction[0]*(self.control_rows[0]-self.control_rows[1])+direction[1]*(self.control_rows[2]-self.control_rows[3])
  self.amplitude=-row/6
  self.linear/=(-6*float(self.amplitude@self.linear))
  log('CONTROL',site=cfg['control_x'],direction=direction.tolist(),base=self.control_base.tolist(),check=check)
  self.reg=None
  if not check:
   connection=(rp*rpp+zp*zpp)/self.E0
   h1=np.repeat(connection,self.na);h2=np.repeat(rp/r,self.na);h3=np.repeat(r*rp/self.E0,self.na)
   self.reg=sp.csc_matrix((self.n,self.n))
   for axis in range(3):
    xx=(self.maps[3][axis]-self.maps[1][axis].multiply(h1[:,None])).multiply((1/self.eu**2)[:,None]).tocsr()
    xy=(self.maps[4][axis]-self.maps[2][axis].multiply(h2[:,None])).multiply((1/(self.eu*self.ev))[:,None]).tocsr()
    yy=(self.maps[5][axis]+self.maps[1][axis].multiply(h3[:,None])).multiply((1/self.ev**2)[:,None]).tocsr()
    self.reg=self.reg+xx.T@xx+2*(xy.T@xy)+yy.T@yy
   self.reg=self.reg.tocsc()
  log('DESIGN',check=check,variables=self.n,sites=self.nsites,radial=self.nr,angles=self.na,
      linear_amplitude=float(self.amplitude@self.linear),seconds=time.monotonic()-START,memory=memory())
 def derivatives(self,x):
  return self.base+np.array([[M@x for M in row] for row in self.maps])
 def residual(self,x,jac=False):
  U=self.U0+np.array([M@x for M in self.DU])
  V=self.V0+np.array([M@x for M in self.DV])
  a,b,c=dot(U,U),dot(U,V),dot(V,V)
  am=np.asarray(self.mean@a).ravel();av=self.repeat@am
  r=np.r_[a-av,np.sqrt(2)*b,c-1.]
  e=normop((a-av)/av,b/np.sqrt(av),c-1.)
  report=dict(peak=float(e.max()),rms=float(np.sqrt(np.mean(r*r))),
    controlled_projection=float(-6*self.amplitude@x),waist_control=float(-6*self.waist_amplitude@x),metric_min=float(am.min()),metric_max=float(am.max()))
  if not jac:return report
  J0=sum(M.multiply((2*u)[:,None]) for M,u in zip(self.DU,U))
  J0=J0-self.repeat@(self.mean@J0)
  J1=np.sqrt(2)*sum(M.multiply(u[:,None])+N.multiply(v[:,None]) for M,N,u,v in zip(self.DU,self.DV,V,U))
  J2=sum(M.multiply((2*v)[:,None]) for M,v in zip(self.DV,V))
  J=sp.vstack([J0,J1,J2],format='csr')
  return r,J,report
 def geometry(self,x):
  F,A,B,C,E,G=self.derivatives(x)
  a,b,c=dot(A,A),dot(A,B),dot(B,B);det=a*c-b*b
  if det.min()<=0:return dict(immersed=False,focus=1.e20)
  N=cross(A,B)/np.sqrt(det)
  ii=[dot(N,V) for V in (C,E,G)];p,q,r=ii
  aa=p/a;bb=(q-p*b/a)/np.sqrt(det);cc=(r*a-2*q*b+p*b*b/a)/det
  k=.5*(abs(aa+cc)+np.sqrt((aa-cc)**2+4*bb*bb))
  radius=np.sqrt(dot(F,F));ii=int(np.argmax(k))
  # The rotational comparison is induced by the angular average of E and fixed G0.
  exactE=np.asarray(self.mean@a).ravel()
  exactEp=np.asarray(self.mean@(2*dot(A,C))).ravel()
  rr,zz,rp,zp,rpp,zpp=self.radial_base
  Kg=(rp*exactEp/2-rpp*exactE)/(rr*exactE**2)
  return dict(immersed=True,focus=float(.2*radius.max()*k.max()),curvature=float(k.max()),radius=float(radius.max()),
    focal_site=[float(self.x[ii//self.na]),float(self.rho[ii//self.na]),float(self.theta[ii%self.na])],
    Krot_min=float(Kg.min()),Krot_max=float(Kg.max()),control=(self.control_base+self.control_rows@x).tolist(),seconds=time.monotonic()-START)
 def focal_rows(self,x):
  F,A,B,C,E,G=self.derivatives(x)
  a,b,c=dot(A,A),dot(A,B),dot(B,B);det=a*c-b*b
  assert det.min()>0
  N=cross(A,B)/np.sqrt(det)
  p,q,r=[dot(N,V) for V in (C,E,G)]
  xx=p/a;xy=(q-p*b/a)/np.sqrt(det);yy=(r*a-2*q*b+p*b*b/a)/det
  mean=.5*(xx+yy);rad=np.sqrt(.25*(xx-yy)**2+xy*xy)
  angle=.5*np.arctan2(2*xy,xx-yy)
  plus=mean>=0
  alpha=np.where(plus,np.cos(angle),-np.sin(angle))
  beta=np.where(plus,np.sin(angle),np.cos(angle))
  lam=mean+np.where(plus,rad,-rad)
  radii=np.sqrt(dot(F,F));jr=int(np.argmax(radii));R=.2*radii[jr]
  pressure=R*abs(lam);hit=np.flatnonzero(pressure>self.cfg['focal_active'])
  if not len(hit):return sp.csr_matrix((0,self.n)),np.zeros(0)
  w0=alpha/np.sqrt(a)-beta*b/np.sqrt(a*det)
  w1=beta*np.sqrt(a/det)
  T=w0*A+w1*B;H=w0*w0*C+2*w0*w1*E+w1*w1*G
  h0=dot(A,H);h1=dot(B,H)
  q0=(c*h0-b*h1)/det;q1=(a*h1-b*h0)/det
  sign=np.where(lam>=0,1.,-1.)
  W=sp.csr_matrix((len(hit),self.n))
  for axis in range(3):
   second=(self.maps[3][axis][hit].multiply((w0[hit]**2)[:,None])
      +self.maps[4][axis][hit].multiply((2*w0[hit]*w1[hit])[:,None])
      +self.maps[5][axis][hit].multiply((w1[hit]**2)[:,None])
      -self.maps[1][axis][hit].multiply(q0[hit,None])
      -self.maps[2][axis][hit].multiply(q1[hit,None]))
   tangent=(self.maps[1][axis][hit].multiply(w0[hit,None])
      +self.maps[2][axis][hit].multiply(w1[hit,None]))
   W+=second.multiply((R*sign[hit]*N[axis,hit])[:,None])-tangent.multiply((2*R*abs(lam[hit])*T[axis,hit])[:,None])
  dr=sum(self.maps[0][axis].getrow(jr)*(.2*F[axis,jr]/radii[jr]) for axis in range(3))
  W+=sp.csr_matrix(abs(lam[hit])[:,None])@dr
  return W.tocsr(),pressure[hit]-self.cfg['focal_target']

 def marks(self,x):
  # Evaluate complete four-label orbits at the two vertical meridians.
  a0=np.zeros((3,self.nr));a1=a0.copy()
  r,z,*_=self.radial_base
  a0[0]=r;a0[2]=z;a1[1]=r;a1[2]=z
  for kind,m,D,start in self.fields:
   y=D.P[0]@x[start:start+D.n]
   if kind=='w':
    a0[0]+=y;a1[0]+=np.cos(m*pi/2)*y;a1[1]+=np.sin(m*pi/2)*y
   else:
    a0[2]+=y;a1[2]+=np.cos(m*pi/2)*y
  v=np.sqrt((abs(a0[0])-abs(a1[1]))**2+(abs(a0[2])-abs(a1[2]))**2)
  j=int(np.argmax(v))
  return dict(marked=float(v[j]),at=[float(self.x[j]),float(self.rho[j])],
      meridian0=a0[:,j].tolist(),meridian1=a1[:,j].tolist())
def solve(M,x,goal,cfg,stage):
 current=-6*float(M.amplitude@x)
 x=x+(goal-current)*M.linear
 report=M.residual(x);geo=M.geometry(x)
 log('STATIC_START',stage=stage,goal=goal,metric=report,geometry=geo,marks=M.marks(x))
 mu=cfg['damping'];accepted=0
 for it in range(cfg['iterations']):
  r,J,report=M.residual(x,True)
  oldgeo=M.geometry(x)
  if report['peak']<cfg['tolerance'] and oldgeo['focus']<cfg['focal_target']:break
  oldcost=report['rms']**2+cfg['merit_weight']*max(0.,oldgeo['focus']-cfg['focal_target'])**2
  # Equal Frobenius weights preserve the exact angular projection.
  lam=cfg['curvature_regularization'][min(it,len(cfg['curvature_regularization'])-1)]
  W,v=M.focal_rows(x);gw=cfg['focal_weight']
  H=((J.T@J)+lam*M.reg+gw*(W.T@W)).tocsc();diag=np.maximum(H.diagonal(),1.e-10)
  right=-J.T@r-gw*(W.T@v)
  got=False
  for trial in range(5):
   A=H+sp.diags(mu*diag+1.e-13,format='csc')
   S=sp.diags(1/np.sqrt(diag),format='csc')
   solver=splu((S@A@S).tocsc(),permc_spec='COLAMD')
   def inv(v):return S@solver.solve(S@v)
   response=inv(M.amplitude);strength=float(M.amplitude@response)
   assert strength>1.e-20
   dx=inv(right);dx-=response*(float(M.amplitude@dx)/strength)
   assert abs(float(M.amplitude@dx))<2.e-9
   for fac in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
    z=x+fac*dx;q=M.residual(z)
    g=M.geometry(z)
    if not g['immersed'] or g['focus']>max(cfg['focal_ceiling'],oldgeo['focus']*(1-1.e-7)):continue
    co=g['control']
    if co[0]*co[1]<=0 or co[2]*co[3]<=0:continue
    cost=q['rms']**2+cfg['merit_weight']*max(0.,g['focus']-cfg['focal_target'])**2
    if cost>=oldcost*(1-1.e-8):continue
    if q['metric_min']<.05 or q['metric_max']>20:continue
    x=z;got=True;accepted+=1;mu=max(cfg['minimum_damping'],mu*.4)
    log('STATIC_STEP',stage=stage,iteration=it,trial=trial,fraction=fac,damping=mu,curvature_regularization=lam,metric=q,geometry=g,
        marks=M.marks(x),seconds=time.monotonic()-START,memory=memory())
    break
   if got:break
   mu*=12
  if not got:
   log('STATIC_STOP',stage=stage,iteration=it,metric=report,damping=mu,reason='no accepted constrained Newton step')
   break
 return x,accepted
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
 ref=Reference(cfg)
 knots=np.unique(np.r_[np.linspace(0,ref.X,cfg['radial_intervals']+1),
   np.concatenate([c+np.linspace(-cfg['ramp'],cfg['ramp'],13) for c in ref.breaks])])
 knots=knots[(knots>=0)&(knots<=ref.X)]
 M=Sphere(cfg,ref,knots);x=np.zeros(M.n)
 r0,J0,_=M.residual(x,True)
 probe=np.random.default_rng(428).normal(size=M.n)*1.e-7
 finite=M.residual(probe,True)[0]-r0
 predicted=J0@probe
 log('JET_AUDIT',linear_null=float(abs(J0@M.linear).max()),derivative_defect=float(abs(finite-predicted).max()),
     probe_effect=float(abs(predicted).max()),linear_regularizer=float(M.linear@(M.reg@M.linear)))
 log('STATIC_ZERO',metric=M.residual(x),geometry=M.geometry(x),marks=M.marks(x))
 records=[]
 if cfg.get('restore'):
  p=Path(cfg['restore']['input']);assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg['restore']['sha']
  old=np.load(p,allow_pickle=False)
  assert np.array_equal(old['knots'],knots) and old['x'].shape==(M.n,)
  x=old['x'].copy()
  log('RESTORED',metric=M.residual(x),geometry=M.geometry(x),marks=M.marks(x))
 for stage,e in enumerate(cfg['targets']):
  x,accepted=solve(M,x,e,cfg,stage)
  D=M.residual(x);G=M.geometry(x);V=M.marks(x)
  p=out/('static-%d.npz'%stage)
  np.savez_compressed(p,x=x,knots=knots,config=json.dumps(cfg),q=ref.q,reference=[ref.C,ref.D,ref.Z,ref.X],
                       metric=json.dumps(D),geometry=json.dumps(G),marks=json.dumps(V))
  rec=dict(stage=stage,target=e,metric=D,geometry=G,marks=V,accepted=accepted,
           sha=hashlib.sha256(p.read_bytes()).hexdigest())
  records.append(rec);log('STATIC_SAVED',**rec)
  if D['peak']>cfg['advance_tolerance'] or G['focus']>cfg['focal_ceiling']:
   break
 count=M.n
 del M
 C=Sphere(cfg,ref,knots,True)
 assert C.n==count
 D=C.residual(x);G=C.geometry(x);V=C.marks(x)
 log('STATIC_AUDIT',metric=D,geometry=G,marks=V,seconds=time.monotonic()-START)
 p=out/'report.json';p.write_text(json.dumps(dict(records=records,audit=dict(metric=D,geometry=G,marks=V))))
 log('STATIC_COMPLETE',sha=hashlib.sha256(p.read_bytes()).hexdigest(),seconds=time.monotonic()-START,memory=memory())
if __name__=='__main__':main()
