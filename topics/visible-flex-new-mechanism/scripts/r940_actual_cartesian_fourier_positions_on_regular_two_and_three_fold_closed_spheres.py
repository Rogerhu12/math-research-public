"""Actual Cartesian Fourier fields on the ninth alternating-waist sphere.

The unknowns are positions, not independent second fundamental forms.
The finite ansatz has exact C2 reflection jets and a regular polar chart.
Finite grids in this executable are diagnostics, not interval certificates.
"""
import sys,os,json,time,hashlib,resource,gc,importlib.util
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from math import pi
START=time.monotonic()
def log(tag,**data): print(tag,json.dumps(data),flush=True)
def memory(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024
spec=importlib.util.spec_from_file_location('pinned_gc_source','inputs/gc_source.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
Reference=base.Reference
Radial=base.Radial
def diag(x): return sp.diags(x,format='csr')
def normop(a,b,c): return .5*(np.abs(a+c)+np.sqrt((a-c)**2+4*b*b))
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def angular(theta,kind,w,d):
 q=np.cos(w*theta+d*pi/2) if kind=='cos' else np.sin(w*theta+d*pi/2)
 q[np.abs(q)<3.e-14]=0.
 return (w**d)*q


def prepare_frozen_position_background(ref,cfg):
 if not cfg.get('frozen_axis_position_base'):return
 from scipy.integrate import solve_ivp
 assert cfg.get('fixed_metric') is not None and cfg.get('reference_position_base')
 pars=np.asarray(cfg['fixed_metric'],float)
 ref.position_metric=dict(parameters=pars[:-1].tolist(),h2=float(pars[-1]))
 ref.position_parameters=pars
 def rhs(x,value):
  rho=(ref.L-x)/ref.cut if x>=ref.X else -1.
  xx=np.array([x]);pp=np.array([rho])
  g=ref.geometry(xx,pp);aa,nn,ax,h,K=base.frozen_axis(ref,xx,pp,ref.position_metric)
  return [float(np.exp(h[0])*g['r'][0]*aa[0])]
 sol=solve_ivp(rhs,[0.,ref.L],[0.],method='DOP853',rtol=2.5e-14,atol=3.e-16,max_step=.002,dense_output=True)
 assert sol.success
 ref.position_solution=sol
 ref.position_height=float(sol.y[0,-1])
 ref.position_pole_curvature=float(np.sqrt(ref.kappa**2+2*pars[-1]/ref.cut**2))
 log('CART_FROZEN_ROTATIONAL_BASE',height=ref.position_height,pole_curvature=ref.position_pole_curvature,
     evaluations=sol.nfev,metric_parameters=pars.tolist(),seconds=time.monotonic()-START)

def reference_position_jets(ref,x,rho,theta):
 g=ref.geometry(x,rho);ct=np.cos(theta);st=np.sin(theta)
 if hasattr(ref,'position_solution'):
  actual_x=np.where(rho<0,x,ref.L-ref.cut*rho)
  aa,nn,ax,h,K=base.frozen_axis(ref,x,rho,ref.position_metric)
  hx=base.metric_profiles(ref,x,rho)[1]@ref.position_parameters
  g['z']=ref.position_solution.sol(actual_x)[0]
  g['zx']=np.exp(h)*g['r']*aa
  g['zxx']=np.exp(h)*(hx*g['r']*aa+g['rx']*nn)

 nr=len(x);nt=len(theta)
 def vector(a,b,c):
  v=np.empty((nr,nt,3));v[:,:,0]=a;v[:,:,1]=b;v[:,:,2]=c;return v.reshape(-1,3)
 r=g['r'][:,None];z=g['z'][:,None];rx=g['rx'][:,None];zx=g['zx'][:,None]
 rxx=g['rxx'][:,None];zxx=g['zxx'][:,None];zero=np.zeros((nr,nt))
 return {(0,0):vector(r*ct,r*st,np.broadcast_to(z,(nr,nt))),
         (1,0):vector(rx*ct,rx*st,np.broadcast_to(zx,(nr,nt))),
         (0,1):vector(-r*st,r*ct,zero),
         (2,0):vector(rxx*ct,rxx*st,np.broadcast_to(zxx,(nr,nt))),
         (1,1):vector(-rx*st,rx*ct,zero),
         (0,2):vector(-r*ct,-r*st,zero)}

def prepare_frozen_mean_source(ref,cfg):
 item=cfg.get('frozen_full_mean_metric')
 if not item:return
 path=Path(item['input']);assert sha(path)==item['sha']
 rd=np.load(path,allow_pickle=False);old=json.loads(str(rd['config']))
 assert old.get('free_meridian_average') and old.get('free_angular_average')
 assert not old.get('frozen_axis_position_base') and not old.get('frozen_full_mean_metric')
 for key in ['fundamental_mode','reference_position_base','reference_profile','shoot_bracket',
             'polar_cut','metric_profiles','ramp','tail_length']:
  assert old.get(key)==cfg.get(key), 'changed geometry of the frozen source: '+key
 source_ref=Reference(old);prepare_frozen_position_background(source_ref,old)
 ref.frozen_mean_source=(old,source_ref,rd['knots'].copy(),rd['z'].copy(),item['sha'])
 log('CART_FROZEN_MEAN_SOURCE',state_sha=item['sha'],source_harmonics=old['position_harmonics'],
     source_knots=len(rd['knots']),source_metric='complete exact Fourier means of the fixed source position')

class Cartesian:
 def __init__(self,cfg,ref,knots,check=False,custom=None):
  self.cfg=cfg;self.ref=ref;self.knots=np.asarray(knots)
  self.M=int(cfg['position_harmonics']);self.mode=int(cfg.get('fundamental_mode',2));self.check=check;self.marker_sign=float(cfg.get('marker_sign',1.))
  if custom is None:
   offsets=cfg['check_offsets'] if check else cfg['offsets']
   xx=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*np.asarray(offsets)).ravel(),ref.X])
   pp=np.unique(np.r_[.0001,.001,.003,.01,np.linspace(.02,1.,cfg['check_pole'] if check else cfg['pole_intervals'])])
   self.x=np.r_[xx,ref.L-ref.cut*pp];self.rho=np.r_[np.full(len(xx),-1.),pp]
   self.theta=np.linspace(0.,pi/self.mode,cfg['check_angles'] if check else cfg['angles'])
  else:self.x,self.rho,self.theta=map(np.asarray,custom)
  self.nr=len(self.x);self.nt=len(self.theta);self.ns=self.nr*self.nt
  self.fields=[];size=0;self.fixed=[];self.fixedvalues=[];self.ang={}
  if self.mode==2:
   definitions=[(kind,n,power,even) for n in range(self.M+1) for kind,power,even in [('u',2*n+1,True),('v',2*n+1,False),('z',2*n,n%2==1)]]
  else:
   assert self.mode==3
   definitions=[('w',k,abs(1+self.mode*k),k%2==0) for k in range(-self.M,self.M+1)]
   definitions += [('z',n,self.mode*n,n%2==1) for n in range(self.M+1)]
  for kind,n,power,even in definitions:
   D=Radial(ref,knots,even,power,self.x,self.rho)
   sl=slice(size,size+D.n);self.fields.append((kind,n,D,sl));size+=D.n
   if n==0 and kind in ['u','v','w']:
    self.fixed.append(sl.stop-D.np)
    val=np.sqrt(2)*ref.cut if kind=='u' else (ref.cut if kind=='w' else 0.)
    self.fixedvalues.append(0. if cfg.get('reference_position_base') else val)
  self.nfull=size;self.free=np.setdiff1d(np.arange(size),self.fixed);self.npos=len(self.free)
  self.fixedfull=np.zeros(size);self.fixedfull[self.fixed]=self.fixedvalues
  HH,_=base.metric_profiles(ref,self.x,self.rho)
  self.H=np.repeat(HH,self.nt,axis=0);self.nmetric=0 if cfg.get('fixed_metric') is not None or cfg.get('free_meridian_average') or cfg.get('frozen_full_mean_metric') else self.H.shape[1]
  self.nz=self.npos+self.nmetric
  g=ref.geometry(self.x,self.rho);self.r=np.repeat(g['r'],self.nt)
  assert np.min(self.r)>0
  self.cached_maps=None
  self.reference_jets=reference_position_jets(ref,self.x,self.rho,self.theta) if cfg.get('reference_position_base') else None
  self.frozen_q=None;self.frozen_Q=None
  if cfg.get('frozen_full_mean_metric'):
   source_cfg,source_ref,source_knots,source_z,source_sha=ref.frozen_mean_source
   source=Cartesian(source_cfg,source_ref,source_knots,custom=(self.x,self.rho,np.array([0.])))
   self.frozen_q=source.meridian_mean(source_z)
   self.frozen_Q=source.angular_length_mean(source_z)
   log('CART_FROZEN_MEAN_GRID',check=check,source_sha=source_sha,radial_points=self.nr,
       q_range=[float(self.frozen_q.min()),float(self.frozen_q.max())],
       Q_range=[float(self.frozen_Q.min()),float(self.frozen_Q.max())])
   del source;gc.collect()
  cfull=np.zeros(size)
  self.marker_x=float(cfg.get('marker_x',.69))
  for kind,n,D,sl in self.fields:
   if kind=='v':cfull[sl]=np.sqrt(2)*D.evaluate(np.array([self.marker_x]),np.array([-1.]))[0].toarray()[0]
  self.crow=np.r_[cfull[self.free],np.zeros(self.nmetric)]
  self.cbase=float(cfull@self.fixedfull)
  if self.mode==3:
   M0=np.zeros((3,size));M1=np.zeros((3,size));angle=pi/self.mode
   for kind,n,D,sl in self.fields:
    row=D.evaluate(np.array([self.marker_x]),np.array([-1.]))[0].toarray()[0]
    if kind=='w':
     M0[0,sl]=row;M1[0,sl]=(-1.)**n*np.cos(angle)*row;M1[1,sl]=(-1.)**n*np.sin(angle)*row
    elif kind=='z':
     M0[2,sl]=row;M1[2,sl]=(-1.)**n*row
   self.marker_matrices=[np.c_[A[:,self.free],np.zeros((3,self.nmetric))] for A in [M0,M1]]
   self.marker_bases=[A@self.fixedfull for A in [M0,M1]]
   if cfg.get('reference_position_base'):
    P=reference_position_jets(ref,np.array([self.marker_x]),np.array([-1.]),np.array([0.,angle]))[0,0]
    self.marker_bases=[b+p for b,p in zip(self.marker_bases,P)]

  log('CART_DESIGN',check=check,radial_points=self.nr,angles=self.nt,position_harmonics=self.M,
      position_coefficients=self.npos,metric_coefficients=self.nmetric,unknowns=self.nz,
      knots=len(knots),seconds=time.monotonic()-START,memory=memory())
 def full(self,z):
  c=self.fixedfull.copy();c[self.free]=z[:self.npos];return c
 def pars(self,z):
  if self.cfg.get('free_meridian_average') or self.cfg.get('frozen_full_mean_metric'):return np.zeros(self.H.shape[1])
  return np.asarray(self.cfg['fixed_metric'],float) if self.nmetric==0 else z[self.npos:]

 def meridian_mean(self,z,jac=False):
  c=self.full(z);q=np.zeros(self.nr);blocks=[]
  background=None if self.reference_jets is None else self.reference_jets[1,0].reshape(self.nr,self.nt,3)[:,0,:]
  for kind,n,D,sl in self.fields:
   p=np.asarray(D.P[1]@c[sl]).ravel()
   factor=(1. if n==0 else .5) if kind=='z' else (1. if kind=='w' else .5)
   if background is not None and n==0:
    if kind=='u':p=p+np.sqrt(2)*background[:,0]
    elif kind=='w':p=p+background[:,0]
    elif kind=='z':p=p+background[:,2]
   q+=factor*p*p
   if jac:blocks.append(diag(2*factor*p)@D.P[1])
  assert np.min(q)>0 and np.isfinite(q).all()
  if not jac:return q
  return q,sp.hstack(blocks,format='csr')[:,self.free]


 def angular_length_mean(self,z,jac=False):
  c=self.full(z);q=np.zeros(self.nr);blocks=[]
  background=None if self.reference_jets is None else self.reference_jets[0,0].reshape(self.nr,self.nt,3)[:,0,:]
  for kind,n,D,sl in self.fields:
   p=np.asarray(D.P[0]@c[sl]).ravel()
   if kind=='z':freq=self.mode*n;factor=.5 if n else 1.
   elif kind=='w':freq=1+self.mode*n;factor=1.
   else:freq=2*n+1;factor=.5
   if background is not None and n==0:
    if kind=='u':p=p+np.sqrt(2)*background[:,0]
    elif kind=='w':p=p+background[:,0]
    elif kind=='z':p=p+background[:,2]
   q+=factor*freq**2*p*p
   if jac:blocks.append(diag(2*factor*freq**2*p)@D.P[0])
  assert np.min(q)>0 and np.isfinite(q).all()
  if not jac:return q
  return q,sp.hstack(blocks,format='csr')[:,self.free]

 def angular_components(self,kind,n,d):
  key=(kind,n,d)
  if key in self.ang:return self.ang[key]
  if kind=='z':
   out=[None,None,angular(self.theta,'cos',self.mode*n,d)]
  elif kind=='w':
   w=1+self.mode*n;out=[angular(self.theta,'cos',w,d),angular(self.theta,'sin',w,d),None]
  else:
   w=2*n+1;s=(-1.)**n*(1. if kind=='u' else -1.)
   out=[angular(self.theta,'cos',w,d)/np.sqrt(2),s*angular(self.theta,'sin',w,d)/np.sqrt(2),None]
  self.ang[key]=out;return out
 def jets(self,z):
  c=self.full(z);keys=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
  out={key:(self.reference_jets[key].reshape(self.nr,self.nt,3).copy() if self.reference_jets is not None else np.zeros((self.nr,self.nt,3))) for key in keys}
  for kind,n,D,sl in self.fields:
   rv=[D.P[j]@c[sl] for j in range(3)]
   for dx,dt in keys:
    for comp,a in enumerate(self.angular_components(kind,n,dt)):
     if a is not None:out[dx,dt][:,:,comp]+=rv[dx][:,None]*a[None,:]
  return {key:v.reshape(-1,3) for key,v in out.items()}
 def position_map(self,dx,dt,comp,rows=None):
  blocks=[]
  for kind,n,D,sl in self.fields:
   a=self.angular_components(kind,n,dt)[comp]
   if a is None:blocks.append(sp.csr_matrix((self.ns if rows is None else len(rows),D.n)));continue
   if rows is None:
    block=sp.kron(D.P[dx],sp.csr_matrix(a[:,None]),format='csr')
   else:
    block=D.P[dx][rows//self.nt].multiply(a[rows%self.nt,None]).tocsr()
   blocks.append(block)
  return sp.hstack(blocks,format='csr')[:,self.free]
 def first_maps(self):
  if self.cached_maps is None:
   self.cached_maps=([self.position_map(1,0,j) for j in range(3)],[self.position_map(0,1,j) for j in range(3)])
   log('CART_FIRST_MAPS',nonzeros=sum(A.nnz for group in self.cached_maps for A in group),memory=memory(),seconds=time.monotonic()-START)
  return self.cached_maps
 def pole(self,z):
  c=self.full(z);p={}
  for kind,n,D,sl in self.fields:
   if kind=='z' and n in [0,1]:
    p[n]=c[sl][-D.np:]
  height=float(p[0][0]);mean=float(2*p[0][1]/self.ref.cut**2);an=float(2*p[1][0]/self.ref.cut**2) if self.mode==2 and 1 in p else 0.
  if self.cfg.get('reference_position_base'):height+=getattr(self.ref,'position_height',self.ref.H);mean-=getattr(self.ref,'position_pole_curvature',self.ref.kappa)
  return height,mean+an,mean-an
 def waist_defect(self,z):
  c=self.full(z);err=0.
  for kind,n,D,sl in self.fields:
   P=D.evaluate(np.array([0.]),np.array([-1.]))
   for d in ([1] if D.even else [0,2]):err=max(err,float(abs(P[d]@c[sl]).max()))
  return err
 def raw_chord(self,z):
  P=[A@z+b for A,b in zip(self.marker_matrices,self.marker_bases)]
  return float(np.linalg.norm(P[0])-np.linalg.norm(P[1]))
 def chord(self,z):
  return self.marker_sign*self.raw_chord(z) if self.mode==3 else float(self.cbase+self.crow@z)
 def chord_gradient(self,z):
  if self.mode==2:return self.crow
  P=[A@z+b for A,b in zip(self.marker_matrices,self.marker_bases)]
  return self.marker_sign*sum((sgn*(p/np.linalg.norm(p))@A for sgn,p,A in zip([1.,-1.],P,self.marker_matrices)),np.zeros(self.nz))

 def metric(self,z,jac=False,need_curvature=True):
  jets=self.jets(z);F=jets[0,0];Fx=jets[1,0];Ft=jets[0,1];pars=self.pars(z);h=self.H@pars
  if self.cfg.get('free_meridian_average'):
   qmean=self.meridian_mean(z);h=.5*np.log(np.repeat(qmean,self.nt))
  elif self.frozen_q is not None:h=.5*np.log(np.repeat(self.frozen_q,self.nt))
  em=np.exp(-h);R=self.r
  A=np.sum(Fx*Fx,axis=1);B=np.sum(Fx*Ft,axis=1)/R;C=np.sum(Ft*Ft,axis=1)/R**2
  aa=A*em**2-1;bb=B*em;cc=C-1
  if self.cfg.get('free_angular_average') or self.frozen_Q is not None:
   qangle=self.angular_length_mean(z) if self.frozen_Q is None else self.frozen_Q
   angle_scale=np.repeat(qangle,self.nt)/R**2
   bb/=np.sqrt(angle_scale);cc=C/angle_scale-1
  rr=np.r_[aa,np.sqrt(2)*bb,cc]
  defect=normop(aa,bb,cc);imax=int(np.argmax(defect))
  poleheight,pk1,pk2=self.pole(z)
  radius=max(float(np.linalg.norm(F,axis=1).max()),abs(poleheight))
  det=A*C-B*B
  stats=dict(metric_peak=float(defect[imax]),metric_rms=float(np.sqrt(np.mean(rr*rr))),
      metric_site=[float(self.x[imax//self.nt]),float(self.rho[imax//self.nt]),float(self.theta[imax%self.nt])],
      min_metric_determinant=float(det.min()),hmax=float(abs(h).max()),radius=radius,
      chord=self.chord(z),metric_parameters=None if self.cfg.get('free_meridian_average') or self.frozen_q is not None else pars.tolist(),
      metric_model=('frozen complete source angular mean' if self.frozen_q is not None else ('full physical angular mean' if self.cfg.get('free_meridian_average') else 'profile parameters')),waist_jet_defect=self.waist_defect(z),
      pole_curvatures=[pk1,pk2])
  if self.cfg.get('free_angular_average') or self.frozen_Q is not None:stats['angular_metric_log_ratio']=float(.5*abs(np.log(angle_scale)).max())
  context=dict(jets=jets,h=h,A=A,B=B,C=C,det=det,radius=radius,residual=rr)
  if need_curvature:
   normal=np.cross(Ft,Fx);normal/=np.linalg.norm(normal,axis=1)[:,None]
   l=np.sum(normal*jets[2,0],axis=1);v=np.sum(normal*jets[1,1],axis=1)/R;w=np.sum(normal*jets[0,2],axis=1)/R**2
   tr=(l*C+w*A-2*v*B)/det;dd=(l*w-v*v)/det
   kk=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*dd)))
   im=int(np.argmax(kk));kmax=max(float(kk[im]),abs(pk1),abs(pk2))
   stats.update(curvature=kmax,focus=.2*radius*kmax,
       curvature_site=[float(self.x[im//self.nt]),float(self.rho[im//self.nt]),float(self.theta[im%self.nt])])
   support=min(float(np.sum(F*normal,axis=1).min()),poleheight)
   stats.update(radial_support=support,radial_support_ratio=support/radius,radial_tube_margin=support-.2*radius)
   context.update(normal=normal,l=l,v=v,w=w,kk=kk)
  if not jac:return rr,stats,context
  return rr,stats,context,self.metric_rows_jacobian(z,context)
 def metric_rows_jacobian(self,z,context,rows=None):
  count=self.ns if rows is None else len(rows)
  select=slice(None) if rows is None else rows
  radial=np.repeat(np.arange(self.nr),self.nt) if rows is None else rows//self.nt
  jets=context['jets'];Fx=jets[1,0][select];Ft=jets[0,1][select]
  em=np.exp(-context['h'][select]);R=self.r[select]
  aa=context['A'][select]*em**2-1;bb=context['B'][select]*em;cc=context['C'][select]-1
  if self.cfg.get('free_angular_average') or self.frozen_Q is not None:
   if self.frozen_Q is None:
    if '_angular_mean_jacobian' not in context:context['_angular_mean_jacobian']=self.angular_length_mean(z,True)
    qangle,Dangle=context['_angular_mean_jacobian']
   else:qangle=self.frozen_Q
   angle_scale=qangle[radial]/R**2
   bb=bb/np.sqrt(angle_scale);cc=(cc+1)/angle_scale-1
  if rows is None:DPx,DPt=self.first_maps()
  else:
   DPx=[self.position_map(1,0,j,rows) for j in range(3)]
   DPt=[self.position_map(0,1,j,rows) for j in range(3)]
  J0=sum((diag(2*em**2*Fx[:,j])@DPx[j] for j in range(3)),sp.csr_matrix((count,self.npos)))
  J1=sum((diag(np.sqrt(2)*em/R*Ft[:,j])@DPx[j]+diag(np.sqrt(2)*em/R*Fx[:,j])@DPt[j] for j in range(3)),sp.csr_matrix((count,self.npos)))
  J2=sum((diag(2/R**2*Ft[:,j])@DPt[j] for j in range(3)),sp.csr_matrix((count,self.npos)))
  del DPx,DPt
  if self.cfg.get('free_angular_average') or self.frozen_Q is not None:
   J1=diag(1/np.sqrt(angle_scale))@J1
   J2=diag(1/angle_scale)@J2
   if self.frozen_Q is None:
    dq=Dangle[radial];iangle=1./qangle[radial]
    J1-=diag(.5*np.sqrt(2)*bb*iangle)@dq
    J2-=diag((cc+1)*iangle)@dq
  if self.cfg.get('free_meridian_average'):
   if '_meridian_mean_jacobian' not in context:context['_meridian_mean_jacobian']=self.meridian_mean(z,True)
   qmean,Dq=context['_meridian_mean_jacobian'];dq=Dq[radial];iq=1./qmean[radial]
   J0-=diag((aa+1)*iq)@dq
   J1-=diag(.5*np.sqrt(2)*bb*iq)@dq
  if self.nmetric:
   H=self.H[select]
   J0=sp.hstack([J0,sp.csr_matrix(-2*(aa+1)[:,None]*H)],format='csr')
   J1=sp.hstack([J1,sp.csr_matrix(-np.sqrt(2)*bb[:,None]*H)],format='csr')
   J2=sp.hstack([J2,sp.csr_matrix((count,self.nmetric))],format='csr')
  return sp.vstack([J0,J1,J2],format='csr')

 def angular_metric_normal(self,z,context,residual,build=True):
  assert self.nmetric==0, 'angular-moment assembly currently expects a fixed or mean-defined metric'
  nf=len(self.fields);factor=1./(3*self.ns)
  if not hasattr(self,'moment_basis'):
   P0=[];P1=[]
   for kind,n,D,sl in self.fields:
    local=np.array([j for j in range(D.n) if sl.start+j not in self.fixed])
    P0.append(D.P[0][:,local].tocsr());P1.append(D.P[1][:,local].tocsr())
   self.moment_basis=(P0,P1)
  P0,P1=self.moment_basis
  if '_angular_metric_arrays' not in context:
   T=[]
   for derivative in [0,1]:
    arrays=[]
    for kind,n,D,sl in self.fields:
     arrays.append(np.column_stack([np.zeros(self.nt) if a is None else a
         for a in self.angular_components(kind,n,derivative)]))
    T.append(np.stack(arrays,axis=2))
   Fx=context['jets'][1,0].reshape(self.nr,self.nt,3)
   Ft=context['jets'][0,1].reshape(self.nr,self.nt,3)
   em=np.exp(-context['h']).reshape(self.nr,self.nt)[:,0]
   if self.frozen_Q is not None:Q=self.frozen_Q
   elif self.cfg.get('free_angular_average'):Q=self.angular_length_mean(z)
   else:Q=self.r.reshape(self.nr,self.nt)[:,0]**2
   iq=em**2;iQ=1./Q;cross=np.sqrt(2)*em/np.sqrt(Q)
   a10=2*iq[:,None,None]*np.einsum('rtj,tjf->rtf',Fx,T[0],optimize=True)
   a11=cross[:,None,None]*np.einsum('rtj,tjf->rtf',Ft,T[0],optimize=True)
   a01=cross[:,None,None]*np.einsum('rtj,tjf->rtf',Fx,T[1],optimize=True)
   a02=2*iQ[:,None,None]*np.einsum('rtj,tjf->rtf',Ft,T[1],optimize=True)
   if self.cfg.get('free_meridian_average') or self.cfg.get('free_angular_average'):
    c=self.full(z);dq=np.empty((self.nr,nf));dQ=np.empty_like(dq)
    bg0=None if self.reference_jets is None else self.reference_jets[0,0].reshape(self.nr,self.nt,3)[:,0,:]
    bg1=None if self.reference_jets is None else self.reference_jets[1,0].reshape(self.nr,self.nt,3)[:,0,:]
    for f,(kind,n,D,sl) in enumerate(self.fields):
     p0=np.asarray(D.P[0]@c[sl]).ravel();p1=np.asarray(D.P[1]@c[sl]).ravel()
     if kind=='z':freq=self.mode*n;weight=1. if n==0 else .5
     elif kind=='w':freq=1+self.mode*n;weight=1.
     else:freq=2*n+1;weight=.5
     if bg0 is not None and n==0:
      if kind=='u':p0=p0+np.sqrt(2)*bg0[:,0];p1=p1+np.sqrt(2)*bg1[:,0]
      elif kind=='w':p0=p0+bg0[:,0];p1=p1+bg1[:,0]
      elif kind=='z':p0=p0+bg0[:,2];p1=p1+bg1[:,2]
     dq[:,f]=2*weight*p1;dQ[:,f]=2*weight*freq**2*p0
    rr=context['residual'].reshape(3,self.nr,self.nt)
    if self.cfg.get('free_meridian_average'):
     a10-=(rr[0]+1)[:,:,None]*(dq*iq[:,None])[:,None,:]
     a11-=.5*rr[1][:,:,None]*(dq*iq[:,None])[:,None,:]
    if self.cfg.get('free_angular_average'):
     a01-=.5*rr[1][:,:,None]*(dQ*iQ[:,None])[:,None,:]
     a02-=(rr[2]+1)[:,:,None]*(dQ*iQ[:,None])[:,None,:]
   context['_angular_metric_arrays']=(a10,a11,a01,a02)
   log('CART_ANGULAR_MOMENT_ARRAYS',radial_points=self.nr,angles=self.nt,fields=nf,
       bytes=sum(a.nbytes for a in [a10,a11,a01,a02]),memory=memory())
  a10,a11,a01,a02=context['_angular_metric_arrays']
  rr=residual.reshape(3,self.nr,self.nt)
  b1=factor*(np.einsum('rtf,rt->rf',a10,rr[0],optimize=True)+np.einsum('rtf,rt->rf',a11,rr[1],optimize=True))
  b0=factor*(np.einsum('rtf,rt->rf',a01,rr[1],optimize=True)+np.einsum('rtf,rt->rf',a02,rr[2],optimize=True))
  gradient=np.concatenate([np.asarray(P1[f].T@b1[:,f]+P0[f].T@b0[:,f]).ravel() for f in range(nf)])
  if not build:return None,gradient
  q11=factor*(a10.transpose(0,2,1)@a10+a11.transpose(0,2,1)@a11)
  q00=factor*(a01.transpose(0,2,1)@a01+a02.transpose(0,2,1)@a02)
  q10=factor*(a11.transpose(0,2,1)@a01)
  blocks=[[None]*nf for _ in range(nf)]
  for f in range(nf):
   for g in range(f,nf):
    block=P1[f].T@P1[g].multiply(q11[:,f,g,None]).tocsr()
    block+=P0[f].T@P0[g].multiply(q00[:,f,g,None]).tocsr()
    block+=P1[f].T@P0[g].multiply(q10[:,f,g,None]).tocsr()
    block+=P0[f].T@P1[g].multiply(q10[:,g,f,None]).tocsr()
    if f==g:block=.5*(block+block.T)
    blocks[f][g]=block.tocsr()
    if f!=g:blocks[g][f]=block.T.tocsr()
  normal=sp.bmat(blocks,format='csc')
  assert gradient.shape==(self.nz,) and normal.shape==(self.nz,self.nz)
  return normal,gradient

 def streamed_metric_normal(self,z,context,residual,build=True,block_radial=None):
  if self.cfg.get('normal_assembly')=='angular_moments':return self.angular_metric_normal(z,context,residual,build)
  block=int(block_radial or self.cfg.get('normal_radial_block',32));assert block>0
  normal=sp.csr_matrix((self.nz,self.nz)) if build else None
  gradient=np.zeros(self.nz);factor=1./(3*self.ns)
  for start in range(0,self.nr,block):
   rows=np.arange(start*self.nt,min(self.nr,start+block)*self.nt)
   J=self.metric_rows_jacobian(z,context,rows)
   rhs=np.r_[residual[rows],residual[self.ns+rows],residual[2*self.ns+rows]]
   gradient+=factor*np.asarray(J.T@rhs).ravel()
   if build:normal+=factor*(J.T@J)
   del J,rhs
  return (None if normal is None else normal.tocsc()),gradient

 def curvature_jacobian(self,z,context,rows):
  if len(rows)==0:return sp.csr_matrix((0,self.nz)),np.empty(0)
  R=self.r[rows];j=context['jets'];N=context['normal'][rows]
  u0=j[1,0][rows];u1=j[0,1][rows]/R[:,None]
  G=np.empty((len(rows),2,2));G[:,0,0]=context['A'][rows];G[:,0,1]=G[:,1,0]=context['B'][rows];G[:,1,1]=context['C'][rows]
  B=np.empty_like(G);B[:,0,0]=context['l'][rows];B[:,0,1]=B[:,1,0]=context['v'][rows];B[:,1,1]=context['w'][rows]
  IL=np.linalg.inv(np.linalg.cholesky(G));S=IL@B@IL.transpose(0,2,1)
  val,vec=np.linalg.eigh(S);sel=np.argmax(abs(val),axis=1);lam=val[np.arange(len(rows)),sel]
  q=vec[np.arange(len(rows)),:,sel];v=(IL.transpose(0,2,1)@q[:,:,None])[:,:,0]
  Tv=v[:,0,None]*u0+v[:,1,None]*u1
  Dv=v[:,0,None]**2*j[2,0][rows]+2*(v[:,0]*v[:,1]/R)[:,None]*j[1,1][rows]+(v[:,1]/R)[:,None]**2*j[0,2][rows]
  cov=np.c_[np.sum(Dv*u0,axis=1),np.sum(Dv*u1,axis=1)]
  coef=(np.linalg.inv(G)@cov[:,:,None])[:,:,0]
  J=sp.csr_matrix((len(rows),self.npos))
  sign=np.sign(lam)
  for comp in range(3):
   J+=diag(sign*N[:,comp]*v[:,0]**2)@self.position_map(2,0,comp,rows)
   J+=diag(sign*N[:,comp]*2*v[:,0]*v[:,1]/R)@self.position_map(1,1,comp,rows)
   J+=diag(sign*N[:,comp]*(v[:,1]/R)**2)@self.position_map(0,2,comp,rows)
   J+=diag(sign*(-coef[:,0]*N[:,comp]-2*lam*Tv[:,comp]*v[:,0]))@self.position_map(1,0,comp,rows)
   J+=diag(sign*(-coef[:,1]*N[:,comp]-2*lam*Tv[:,comp]*v[:,1])/R)@self.position_map(0,1,comp,rows)
  if self.nmetric:J=sp.hstack([J,sp.csr_matrix((len(rows),self.nmetric))],format='csr')
  return J,abs(lam)
 def physical_regularizer(self,mu1,mu2):
  from numpy.polynomial.legendre import leggauss
  q,w=leggauss(5);left=self.knots[:-1];right=self.knots[1:]
  x=((left+right)[:,None]/2+(right-left)[:,None]*q/2).ravel()
  weights=((right-left)[:,None]*w/2).ravel()
  degree=max(D.power+2*(D.np-1) for kind,n,D,sl in self.fields)
  qp,wp=leggauss(degree+2);rho=(1+qp)/2
  xx=np.r_[x,self.ref.L-self.ref.cut*rho];pp=np.r_[np.full(len(x),-1.),rho]
  ww=np.r_[weights,self.ref.cut*wp/2]/self.ref.L
  rad=self.ref.geometry(xx,pp)['r'];blocks=[]
  for kind,n,D,sl in self.fields:
   P=D.evaluate(xx,pp)
   if kind=='z':freq=self.mode*n;factor=1. if n==0 else .5
   elif kind=='w':freq=1+self.mode*n;factor=1.
   else:freq=2*n+1;factor=.5
   Q=sp.csr_matrix((D.n,D.n))
   if mu1:
    Q+=mu1*(P[1].T@diag(ww)@P[1])
    if freq:Q+=mu1*freq**2*(P[0].T@diag(ww/rad**2)@P[0])
   if mu2:
    Q+=mu2*(P[2].T@diag(ww)@P[2])
    if freq:
     Q+=2*mu2*freq**2*(P[1].T@diag(ww/rad**2)@P[1])
     Q+=mu2*freq**4*(P[0].T@diag(ww/rad**4)@P[0])
   blocks.append(factor*Q)
  R=sp.block_diag(blocks,format='csr')[self.free][:,self.free]
  if self.nmetric:R=sp.block_diag((R,sp.csr_matrix((self.nmetric,self.nmetric))),format='csr')
  log('CART_PHYSICAL_REGULARIZER',first=mu1,second=mu2,radial_quadrature=len(xx),
      angular_integration='exact Fourier orthogonality',nonzeros=R.nnz)
  return R


 def radius_gradient(self,z,context):
  F=context['jets'][0,0];length=np.linalg.norm(F,axis=1);i=int(np.argmax(length))
  height=self.pole(z)[0]
  if abs(height)>length[i]:
   full=np.zeros(self.nfull)
   for kind,n,D,sl in self.fields:
    if kind=='z' and n==0:full[sl.stop-D.np]=np.sign(height)
   row=sp.csr_matrix(full[self.free][None,:])
  else:
   unit=F[i]/length[i];indices=np.array([i])
   row=sum((unit[j]*self.position_map(0,0,j,indices) for j in range(3)),sp.csr_matrix((1,self.npos)))
  if self.nmetric:row=sp.hstack([row,sp.csr_matrix((1,self.nmetric))],format='csr')
  return row

 def valid(self,stats):
  return np.isfinite(list(stats[k] for k in ['metric_peak','focus','hmax','min_metric_determinant'])).all() and stats['focus']<self.cfg.get('focus_ceiling',.985) and stats['min_metric_determinant']>.2 and stats['hmax']<self.cfg.get('max_meridian_log_scale',.3) and stats.get('radial_support_ratio',0.)>=self.cfg.get('min_radial_support_ratio',-1.e10) and self.cfg.get('chord_window',[-1.e10,1.e10])[0]<=stats['chord']<=self.cfg.get('chord_window',[-1.e10,1.e10])[1]

def fit_original(model,cfg,out):
 path=Path(cfg['seed_state']);assert sha(path)==cfg['seed_state_sha']
 data=np.load(path,allow_pickle=False);oldcfg=json.loads(str(data['config']))
 oldcfg['_restore_only']=True;oldcfg['_skip_regularization']=True
 old=base.GCSystem(oldcfg,Reference(oldcfg),data['knots'])
 oldz=data['z'];old.e=float(old.control@oldz);oldu=old.full(oldz)
 pd=Path(cfg['seed_positions']);assert sha(pd)==cfg['seed_positions_sha']
 pos=np.load(pd,allow_pickle=False);theta=pos['theta'];nt=len(theta)
 rec=base.FrameRecovery(old,oldz,nt)
 assert np.max(abs(rec.theta-theta))<1.e-14
 zx=pos['interior'];zp=pos['polar'];xgrid=pos['x'];pgrid=pos['rho'];center=float(pos['zcenter'])
 rec.waist_correction(zx[-1],center)
 assert abs(rec.delta-pos['waist_delta']).max()<1.e-13
 x=np.r_[xgrid,model.ref.L-model.ref.cut*pgrid];rho=np.r_[np.full(len(xgrid),-1.),pgrid]
 jets=[[],[],[]]
 for pole,grid,arr in [(False,xgrid,zx),(True,pgrid,zp)]:
  factor=-1/model.ref.cut if pole else 1.
  for s,W in zip(grid,arr):
   a,m,n,mt,nt_,mtt,ntt,r,speed,speedp=rec.shape(float(s),pole)
   F=W[0,0].copy();F[:,2]-=center
   Fx=factor*speed*W[0,2]
   Fxx=factor**2*(speedp*W[0,2]-speed**2*n[:,None]*W[0,3])
   if not pole:
    F+=rec.corrected(float(s),0,0);Fx+=rec.corrected(float(s),1,0);Fxx+=rec.corrected(float(s),2,0)
   for bucket,value in zip(jets,[F,Fx,Fxx]):bucket.append(value)
 jets=list(map(np.asarray,jets))
 if cfg.get('reference_position_base'):
  refjets=reference_position_jets(model.ref,x,rho,theta)
  jets=[q-refjets[j,0].reshape(len(x),len(theta),3) for j,q in enumerate(jets)]
 weights=np.ones(len(theta));weights[[0,-1]]=.5;weights*=2/(len(theta)-1)
 c=model.fixedfull.copy();errs=[0.,0.,0.]
 fitweights=np.asarray([1.,cfg.get('fit_first_weight',.02),cfg.get('fit_second_weight',.0002)])
 for kind,n,D,sl in model.fields:
  w=model.mode*n if kind=='z' else (1+model.mode*n if kind=='w' else 2*n+1)
  cc=np.cos(w*theta)*weights;ss=np.sin(w*theta)*weights
  if kind=='z':target=np.array([a[:,:,2]@cc/(2 if n==0 else 1) for a in jets])
  elif kind=='w':target=np.array([.5*(a[:,:,0]@cc+a[:,:,1]@ss) for a in jets])
  else:
   X=np.array([a[:,:,0]@cc for a in jets]);Y=np.array([a[:,:,1]@ss for a in jets])
   target=(X+(1 if kind=='u' else -1)*(-1.)**n*Y)/np.sqrt(2)
  P=D.evaluate(x,rho);A=np.vstack([fitweights[j]*P[j].toarray() for j in range(3)])
  b=(fitweights[:,None]*target).ravel()
  fixedlocal=[j-sl.start for j in model.fixed if sl.start<=j<sl.stop]
  free=np.setdiff1d(np.arange(D.n),fixedlocal);co=c[sl].copy()
  rhs=b-A@co
  scales=np.linalg.norm(A[:,free],axis=0);scales=np.maximum(scales,1.e-15)
  co[free]=np.linalg.lstsq(A[:,free]/scales[None,:],rhs,rcond=1.e-13)[0]/scales
  c[sl]=co
  for j in range(3):errs[j]=max(errs[j],float(abs(P[j]@co-target[j]).max()))
 pars=oldu[old.metric_free+[old.hi]]
 assert len(pars)==model.H.shape[1]
 if model.nmetric:z=np.r_[c[model.free],pars]
 elif cfg.get('free_meridian_average'):z=c[model.free]
 else:
  assert np.max(abs(pars-np.asarray(cfg['fixed_metric'])))<1.e-12
  z=c[model.free]
 log('CART_INITIAL_FIT',radial_fourier_jet_errors=errs,old_amplitude=old.e,
     old_metric_parameters=pars.tolist(),chord=model.chord(z),
     waist_jet_defect=model.waist_defect(z),seconds=time.monotonic()-START,memory=memory())
 del old,rec,pos,data,jets;gc.collect()
 return z
def pole_penalty(model,z,soft):
 c=model.full(z);_,k1,k2=model.pole(z);rows=[];res=[]
 for sign,value in [(1.,k1),(-1.,k2)]:
  if abs(value)<=soft:continue
  full=np.zeros(model.nfull)
  for kind,n,D,sl in model.fields:
   if kind=='z' and n==0:full[sl.stop-D.np+1]=2/model.ref.cut**2
   if kind=='z' and n==1 and model.mode==2:full[sl.stop-D.np]=sign*2/model.ref.cut**2
  rows.append(np.r_[np.sign(value)*full[model.free],np.zeros(model.nmetric)])
  res.append(abs(value)-soft)
 return sp.csr_matrix(np.asarray(rows).reshape(-1,model.nz)),np.asarray(res)
def checks(model,z):
 if model.cfg.get('streamed_normal'):
  smallcfg=dict(model.cfg);smallcfg['streamed_normal']=False
  xx=np.r_[0.,.44272928175247916,.9368353197661147,model.ref.X,
           model.ref.L-model.ref.cut*np.array([.001,.31,.93])]
  pp=np.r_[np.full(4,-1.),[.001,.31,.93]]
  small=Cartesian(smallcfg,model.ref,model.knots,custom=(xx,pp,model.theta))
  checks(small,z)
  rr,stats,ctx,J=small.metric(z,True)
  normal,gradient=small.streamed_metric_normal(z,ctx,rr,True,block_radial=2)
  direct=(J.T@J)/(3*small.ns);expected=np.asarray(J.T@rr).ravel()/(3*small.ns)
  diff=normal-direct
  error=(float(abs(diff.data).max()) if diff.nnz else 0.)/max(float(abs(direct.data).max()),1.e-30)
  gradient_error=float(abs(gradient-expected).max())/max(float(abs(expected).max()),1.e-30)
  directions=[]
  for phase in [.137,.293,.619]:
   v=np.sin(phase*np.arange(model.nz))
   a=normal@v;b=J.T@(J@v)/(3*small.ns)
   directions.append(float(abs(a-b).max())/max(float(abs(b).max()),1.e-30))
  log('CART_STREAMED_NORMAL_CHECK',radial_points=len(xx),angles=small.nt,
      matrix_relative=error,gradient_relative=gradient_error,direction_relative=directions,
      full_position_unknowns=model.npos,memory=memory())
  assert max([error,gradient_error]+directions)<3.e-11
  del small,J,normal,direct,ctx;gc.collect()
  return model.metric(z)[1]
 rr,stats,ctx,J=model.metric(z,True)
 if model.cfg.get('free_meridian_average'):
  weights=np.ones(model.nt);weights[[0,-1]]=.5;weights/=model.nt-1
  sampled=ctx['A'].reshape(model.nr,model.nt)@weights
  exact=model.meridian_mean(z)
  discrepancy=float(abs(sampled-exact).max())
  log('CART_MERIDIAN_METRIC',minimum=float(exact.min()),maximum=float(exact.max()),fourier_average_discrepancy=discrepancy)
  assert discrepancy<2.e-12*max(1.,float(exact.max()))
  if model.cfg.get('free_angular_average'):
   sampled=(ctx['C']*model.r**2).reshape(model.nr,model.nt)@weights
   exact=model.angular_length_mean(z);discrepancy=float(abs(sampled-exact).max())
   log('CART_ANGULAR_METRIC',minimum=float(exact.min()),maximum=float(exact.max()),fourier_average_discrepancy=discrepancy)
   assert discrepancy<2.e-12*max(1.,float(exact.max()))
 d=np.sin(.137*np.arange(model.nz));d/=max(1.,float(abs(J@d).max()))
 rows=np.argsort(ctx['kk'])[-19:];CJ,ck=model.curvature_jacobian(z,ctx,rows)
 d/=max(1.,float(abs(CJ@d).max()))
 eps=4.e-7
 rp,sp_,cp=model.metric(z+eps*d);rm,sm,cm=model.metric(z-eps*d)
 je=float(abs((rp-rm)/(2*eps)-J@d).max())
 ce=float(abs((cp['kk'][rows]-cm['kk'][rows])/(2*eps)-CJ@d).max())
 if model.cfg.get('focus_soft'):
  RJ=model.radius_gradient(z,ctx)
  radiusfd=(sp_['radius']-sm['radius'])/(2*eps)
  radius_error=abs(radiusfd-float(np.asarray(RJ@d).ravel()[0]))
  log('CART_RADIUS_JACOBIAN',defect=radius_error,direction_effect=float(np.asarray(RJ@d).ravel()[0]))
  assert radius_error<2.e-7
 chordfd=(model.chord(z+eps*d)-model.chord(z-eps*d))/(2*eps)
 log('CART_ACTUAL_JACOBIANS',metric=je,curvature=ce,chord=abs(chordfd-model.chord_gradient(z)@d),
     direction_metric_effect=float(abs(J@d).max()),direction_curvature_effect=float(abs(CJ@d).max()))
 assert je<2.e-6 and ce<2.e-5 and abs(chordfd-model.chord_gradient(z)@d)<2.e-8
 return stats
def save_state(model,z,stage,out,extra):
 path=out/('cart-state-%02d.npz'%stage)
 np.savez_compressed(path,z=z,knots=model.knots,config=json.dumps(model.cfg),extra=json.dumps(extra))
 log('CART_SAVED',stage=stage,sha=sha(path),**extra)
 return sha(path)
def merit(model,z,target,rr=None,stats=None,ctx=None,physical_ctx=None):
 if rr is None:rr,stats,ctx=model.metric(z)
 soft=model.cfg['curvature_soft'];cw=model.cfg['curvature_weight']
 _,p1,p2=model.pole(z)
 pc=ctx if physical_ctx is None else physical_ctx
 if model.cfg.get('focus_soft'):
  factor=.2*pc['radius'];soft=model.cfg['focus_soft']
  curve=np.maximum(0.,factor*pc['kk']-soft);count=len(curve)
  curv=float((np.sum(curve*curve)+max(0.,factor*abs(p1)-soft)**2+max(0.,factor*abs(p2)-soft)**2)/count)
 else:
  curve=np.maximum(0.,pc['kk']-soft);count=len(curve)
  curv=float(np.sum(curve*curve)/count+(max(0.,abs(p1)-soft)**2+max(0.,abs(p2)-soft)**2)/count)
 radius_error=pc['radius']-model.cfg['radius_target'] if model.cfg.get('preserve_radius') else 0.
 return float(np.mean(rr*rr)+cw*curv+10*radius_error**2+(10*(stats['chord']-target)**2 if model.cfg.get('chord_constraint',True) else 0.))
def solve(model,z,target,stage,out):
 cfg=model.cfg;damp=float(cfg['damping']);accepted=0
 scale=np.sqrt(3*model.ns);reg=None;cache=None
 physical=getattr(model,'physical_check',model)
 for iteration in range(cfg['iterations']):
  rr,stats,ctx=model.metric(z)
  if physical is model:pstats,pctx=stats,ctx
  else:_,pstats,pctx=physical.metric(z)
  log('CART_ITER',stage=stage,iteration=iteration,target=target,stats=stats,damping=damp,
      physical_stats=pstats,seconds=time.monotonic()-START,memory=memory())
  radius_good=not cfg.get('preserve_radius') or abs(pstats['radius']-cfg['radius_target'])<cfg.get('radius_tolerance',2.e-9)
  if max(stats['metric_peak'],pstats['metric_peak'])<cfg['tolerance'] and (not cfg.get('chord_constraint',True) or abs(stats['chord']-target)<cfg['marker_tolerance']) and radius_good:break
  focal=bool(cfg.get('focus_soft'));radius=pctx['radius']
  soft=cfg['focus_soft']/(.2*radius) if focal else cfg['curvature_soft']
  active=np.flatnonzero(pctx['kk']>soft)
  PJ,pr=pole_penalty(model,z,soft)
  if focal:
   RJ=physical.radius_gradient(z,pctx)
   PJ=.2*(radius*PJ+sp.csr_matrix((pr+soft)[:,None])@RJ)
   pr=.2*radius*pr
  rebuild=cache is None or iteration-cache['iteration']>=cfg.get('normal_rebuild_every',4)
  if cache is not None and (not np.array_equal(active,cache['active']) or len(pr)!=cache['pole_rows']):rebuild=True
  if rebuild:
   stamp=time.monotonic()
   CJ,curv=physical.curvature_jacobian(z,pctx,active)
   if focal:CJ=.2*(radius*CJ+sp.csr_matrix(curv[:,None])@RJ)
   weight=np.sqrt(cfg['curvature_weight']/physical.ns)
   mu=float(cfg.get('physical_regularization',0.));mu2=float(cfg.get('second_derivative_regularization',0.))
   if (mu or mu2) and reg is None:reg=model.physical_regularizer(mu,mu2)
   if cfg.get('streamed_normal'):
    normal,metric_gradient=model.streamed_metric_normal(z,ctx,rr,True)
    L=sp.vstack([weight*CJ,weight*PJ],format='csr')
    normal+=(L.T@L).tocsc()
   else:
    rr,stats,ctx,J=model.metric(z,True)
    L=sp.vstack([J/scale,weight*CJ,weight*PJ],format='csr')
    normal=(L.T@L).tocsc();del J
   if reg is not None:normal+=reg
   dd=np.abs(normal.diagonal());dd=np.maximum(dd,max(float(dd.max())*1.e-12,1.e-20))
   cache=dict(L=L,normal=normal,diag=dd,iteration=iteration,active=active.copy(),pole_rows=len(pr),weight=weight)
   if cfg.get('streamed_normal'):
    cache.update(linearization=z.copy(),metric_context=ctx)
   log('CART_NORMAL_BUILD',stage=stage,iteration=iteration,nonzeros=normal.nnz,seconds=time.monotonic()-stamp,memory=memory(),
       streamed=bool(cfg.get('streamed_normal')))
   del CJ,L,normal;gc.collect()
  else:log('CART_NORMAL_REUSE',stage=stage,iteration=iteration,age=iteration-cache['iteration'])
  weight=cache['weight']
  cres=.2*radius*pctx['kk'][active]-cfg['focus_soft'] if focal else pctx['kk'][active]-cfg['curvature_soft']
  if cfg.get('streamed_normal'):
   if not rebuild:
    _,metric_gradient=model.streamed_metric_normal(cache['linearization'],cache['metric_context'],rr,False)
   rhs=np.r_[weight*cres,weight*pr]
  else:rhs=np.r_[rr/scale,weight*cres,weight*pr]
  L=cache['L'];normal=cache['normal']+diag(damp*cache['diag'])
  b=-np.asarray(L.T@rhs).ravel()
  if cfg.get('streamed_normal'):b-=metric_gradient
  constraint_rows=[];constraint_rhs=[]
  if cfg.get('chord_constraint',True):
   constraint_rows.append(model.chord_gradient(z));constraint_rhs.append(target-model.chord(z))
  if cfg.get('preserve_radius'):
   constraint_rows.append(physical.radius_gradient(z,pctx).toarray()[0])
   constraint_rhs.append(cfg['radius_target']-pstats['radius'])
  if constraint_rows:
   B=np.asarray(constraint_rows)
   ans=base.solve_normal(normal,np.column_stack([b,B.T]),cfg.get('normal_solver','cholmod'))
   y,V=ans[:,0],ans[:,1:];schur=B@V
   assert np.isfinite(schur).all() and np.linalg.eigvalsh(.5*(schur+schur.T)).min()>0
   step=y+V@np.linalg.solve(schur,np.asarray(constraint_rhs)-B@y)
  else:
   ans=base.solve_normal(normal,b,cfg.get('normal_solver','cholmod'));step=ans
  before=merit(model,z,target,rr,stats,ctx,pctx);success=False
  for power in range(16):
   alpha=2.**(-power);trial=z+alpha*step
   try:
    tr,ts,tc=model.metric(trial)
    if physical is model:fs,fc=ts,tc
    else:_,fs,fc=physical.metric(trial)
    after=merit(model,trial,target,tr,ts,tc,fc)
   except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
   if model.valid(ts) and physical.valid(fs) and max(ts['metric_peak'],fs['metric_peak'])<cfg.get('trial_metric_limit',1.) and after<before:
    z=trial;accepted+=1;success=True
    damp=max(1.e-13,damp*(.45 if power==0 else 1.5))
    log('CART_STEP',stage=stage,iteration=iteration,alpha=alpha,merit_before=before,merit_after=after,
        metric=ts['metric_peak'],physical_metric=fs['metric_peak'],chord=ts['chord'],focus=fs['focus'])
    break
  if not success:
   damp*=30.;cache=None
   log('CART_DAMPING_RETRY',stage=stage,iteration=iteration,next_damping=damp)
   if damp>1.e7:break
  del L,PJ,normal,ans,rhs,rr,ctx;gc.collect()
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:break
 rr,stats,ctx=model.metric(z)
 return z,stats,accepted

def metric_spectrum(model,z):
 rr,stats,ctx=model.metric(z)
 weights=np.ones(model.nt);weights[[0,-1]]=.5;weights*=2/(model.nt-1)
 count=2*model.M+2
 blocks=[]
 for j,kind in enumerate(['cos','sin','cos']):
  a=rr[j*model.ns:(j+1)*model.ns].reshape(model.nr,model.nt)
  ang=np.array([angular(model.theta,kind,model.mode*n,0) for n in range(count)])
  coefficients=a@(ang*weights).T
  if kind=='cos':coefficients[:,0]*=.5
  peaks=np.max(abs(coefficients),axis=0)
  order=np.argsort(peaks)[-14:][::-1];rows=[]
  for n in order:
   ix=int(np.argmax(abs(coefficients[:,n])))
   rows.append(dict(frequency=model.mode*int(n),coefficient=float(coefficients[ix,n]),
       x=float(model.x[ix]),rho=float(model.rho[ix])))
  blocks.append(dict(equation=j,kind=kind,modes=rows))
  log('CART_METRIC_SPECTRUM',equation=j,kind=kind,modes=rows)
 return dict(stats=stats,blocks=blocks)


def restore_nested_position(cfg,ref,rd,knots):
 oldcfg=json.loads(str(rd['config']))
 if oldcfg.get('frozen_full_mean_metric'):assert oldcfg['frozen_full_mean_metric']==cfg.get('frozen_full_mean_metric')
 for key in ['fundamental_mode','reference_position_base','frozen_axis_position_base','extra_metric_degrees',
             'fixed_metric','reference_profile','shoot_bracket','polar_cut','metric_profiles']:
  assert cfg.get(key)==oldcfg.get(key), 'changed restored position background or metric: '+key
 assert cfg['position_harmonics']>=oldcfg['position_harmonics']
 assert cfg['pole_terms']>=oldcfg['pole_terms']
 oldref=Reference(oldcfg);prepare_frozen_position_background(oldref,oldcfg)
 prepare_frozen_mean_source(oldref,oldcfg)
 custom=(np.array([0.,oldref.X]),np.array([-1.,-1.]),np.array([0.,pi/(2*oldref.mode),pi/oldref.mode]))
 old=Cartesian(oldcfg,oldref,rd['knots'],custom=custom)
 oldz=rd['z'];oc=old.full(oldz)
 model=Cartesian(cfg,ref,knots);nc=model.fixedfull.copy()
 lookup={(kind,n):(D,sl) for kind,n,D,sl in old.fields}
 errs=np.zeros(3);raw_error=0.;new_knots=np.setdiff1d(knots,rd['knots'])
 for kind,n,D,sl in model.fields:
  if (kind,n) not in lookup:continue
  OD,osl=lookup[kind,n];a=oc[osl]
  raw=np.asarray(OD.Q@a).ravel();tt=OD.B.t.copy();degree=5
  for u in new_knots:
   k=int(np.searchsorted(tt,u,side='right')-1)
   v=np.empty(len(raw)+1)
   v[:k-degree+1]=raw[:k-degree+1]
   for i in range(k-degree+1,k+1):
    alpha=(u-tt[i])/(tt[i+degree]-tt[i])
    v[i]=(1-alpha)*raw[i-1]+alpha*raw[i]
   v[k+1:]=raw[k:]
   tt=np.insert(tt,k+1,u);raw=v
  assert np.array_equal(tt,D.B.t)
  nb=len(tt)-degree-1
  piv=([1] if D.even else [0,2])+[nb-3,nb-2,nb-1]
  free=np.array([j for j in range(nb) if j not in piv])
  co=np.zeros(D.n);co[:len(free)]=raw[free]
  co[-D.np:-D.np+OD.np if OD.np<D.np else None]=a[-OD.np:]
  nc[sl]=co
  raw_error=max(raw_error,float(abs(D.Q@co-raw).max()))
  P=OD.evaluate(model.x,model.rho)
  for j in range(3):errs[j]=max(errs[j],float(abs(D.P[j]@co-P[j]@a).max()))
 assert raw_error<1.e-11
 assert errs[0]<3.e-13 and errs[1]<2.e-11 and errs[2]<2.e-7
 assert np.max(abs(nc[model.fixed]-model.fixedfull[model.fixed]))<1.e-13
 if cfg.get('free_meridian_average'):z=nc[model.free]
 elif model.nmetric:
  assert not oldcfg.get('free_meridian_average') and model.nmetric==old.nmetric
  z=np.r_[nc[model.free],old.pars(oldz)]
 else:z=nc[model.free]
 log('CART_EXACT_KNOT_INSERTION',old_knots=len(rd['knots']),new_knots=len(knots),added=len(new_knots),
     old_harmonics=old.M,new_harmonics=model.M,raw_coefficient_error=raw_error,
     position_jet_roundoff=errs.tolist(),old_chord=old.chord(oldz),new_chord=model.chord(z),
     fixed_metric_unchanged=bool(cfg.get('fixed_metric') is not None or cfg.get('frozen_full_mean_metric')),seconds=time.monotonic()-START)
 del old,oldref,oc;gc.collect()
 return model,z


def restore_predictor_states(model,cfg):
 history=[]
 for item in cfg.get('predictor_states',[]):
  assert sha(item['input'])==item['sha']
  rd=np.load(item['input'],allow_pickle=False);oldcfg=json.loads(str(rd['config']))
  nested=(not np.array_equal(rd['knots'],model.knots) or cfg['position_harmonics']!=oldcfg['position_harmonics'] or cfg['pole_terms']!=oldcfg['pole_terms'])
  assert cfg['position_harmonics']>=oldcfg['position_harmonics'] and cfg['pole_terms']>=oldcfg['pole_terms']
  for key in ['fundamental_mode','reference_position_base','frozen_axis_position_base',
              'reference_profile','shoot_bracket','polar_cut','metric_profiles','extra_metric_degrees','fixed_metric']:
   assert oldcfg.get(key)==cfg.get(key), 'different physical predictor basis: '+key
  if nested:
   temporary,z=restore_nested_position(cfg,model.ref,rd,model.knots);del temporary;gc.collect()
  else:
   z=rd['z']
   if cfg.get('free_meridian_average'):z=z[:model.npos]
  assert z.shape==(model.nz,)
  history.append(z.copy())
 return history

def polynomial_position_predictor(model,check,history,target):
 cfg=model.cfg;limit=int(cfg.get('position_predictor_degree',2))+1
 hist=history[-limit:];current=model.chord(hist[-1]);xs=np.array([model.chord(a) for a in hist])
 if len(hist)<2 or target<=current+cfg['marker_tolerance']:return None,target
 assert np.all(np.diff(xs)>1.e-9)
 for backoff in range(cfg.get('predictor_backoffs',6)+1):
  q=current+(target-current)*2.**(-backoff)
  ratio=(q-current)/(xs[-1]-xs[-2])
  if ratio>cfg.get('max_predictor_step_ratio',2.5):continue
  weights=np.array([np.prod([(q-xs[j])/(xs[i]-xs[j]) for j in range(len(xs)) if j!=i]) for i in range(len(xs))])
  candidate=sum((a*w for a,w in zip(hist,weights)),np.zeros(model.nz))
  try:
   ps=check.metric(candidate)[1]
   good=check.valid(ps) and ps['metric_peak']<cfg.get('trial_metric_limit',1.)
  except (ValueError,FloatingPointError,np.linalg.LinAlgError):
   ps=None;good=False
  log('CART_POLYNOMIAL_PREDICTOR',degree=len(hist)-1,requested=target,actual_target=q,
      from_chord=current,abscissae=xs.tolist(),weights=weights.tolist(),backoff=backoff,stats=ps,used=bool(good))
  if good:return candidate,q
 return None,target

def phase_orbit_diagnostic(model,z):
 from scipy.optimize import linprog
 c=model.full(z);phase=pi/model.mode
 def positions(theta):
  F=np.zeros((model.nr,len(theta),3))
  if model.reference_jets is not None:
   background=model.reference_jets[0,0].reshape(model.nr,model.nt,3)
   r=model.r.reshape(model.nr,model.nt)[:,0]
   F[:,:,0]=r[:,None]*np.cos(theta)[None,:]
   F[:,:,1]=r[:,None]*np.sin(theta)[None,:]
   F[:,:,2]=background[:,0,2,None]
  for kind,n,D,sl in model.fields:
   p=np.asarray(D.P[0]@c[sl]).ravel()
   if kind=='z':F[:,:,2]+=p[:,None]*np.cos(model.mode*n*theta)[None,:]
   elif kind=='w':
    w=1+model.mode*n
    F[:,:,0]+=p[:,None]*np.cos(w*theta)[None,:]
    F[:,:,1]+=p[:,None]*np.sin(w*theta)[None,:]
   else:
    w=2*n+1;sgn=(-1.)**n*(1. if kind=='u' else -1.)
    F[:,:,0]+=p[:,None]*np.cos(w*theta)[None,:]/np.sqrt(2)
    F[:,:,1]+=p[:,None]*sgn*np.sin(w*theta)[None,:]/np.sqrt(2)
  return F.reshape(-1,3)
 F=positions(model.theta);G=positions(model.theta+phase)
 cs,sn=np.cos(phase),np.sin(phase)
 G=G@np.array([[cs,-sn,0.],[sn,cs,0.],[0.,0.,1.]])
 pole=np.array([[0.,0.,model.pole(z)[0]]])
 F=np.vstack([F,pole]);G=np.vstack([G,pole])
 signpairs=[(1.,1.),(1.,-1.),(-1.,1.),(-1.,-1.)]
 losses=np.array([np.sum((F-G*np.array([a,a,b]))**2,axis=1) for a,b in signpairs])
 active=[len(F)-1,int(np.argmax(losses[0]))]
 active=list(dict.fromkeys(active))
 for iteration in range(40):
  L=losses[:,active];N=len(active)
  lp=linprog(np.r_[np.zeros(N),-1.],A_ub=np.c_[-L,np.ones(4)],b_ub=np.zeros(4),
      A_eq=np.array([np.r_[np.ones(N),0.]]),b_eq=[1.],bounds=[(0.,None)]*N+[(None,None)],method='highs')
  assert lp.success,lp.message
  weights=lp.x[:N];value=float(np.min(L@weights))
  dual=-lp.ineqlin.marginals;pricing=dual@losses;index=int(np.argmax(pricing))
  gap=float(pricing[index]-value)
  if gap<1.e-10 or index in active:break
  active.append(index)
 selected=[]
 for index,w in zip(active,weights):
  if w<=1.e-12:continue
  is_pole=index==len(F)-1
  selected.append(dict(weight=float(w),x=float(model.ref.L if is_pole else model.x[index//model.nt]),
      rho=float(0. if is_pole else model.rho[index//model.nt]),
      theta=float(0. if is_pole else model.theta[index%model.nt]),
      first=F[index].tolist(),last_in_rotated_frame=G[index].tolist()))
 radius=float(max(np.linalg.norm(F,axis=1).max(),np.linalg.norm(G,axis=1).max()))
 # Check the actual finite orbit covariance, including orientation-reversing rigid competitors.
 explicit=[]
 for point in selected:
  a=np.asarray(point['first']);b=np.asarray(point['last_in_rotated_frame'])
  A=[];B=[]
  for j in range(2*model.mode):
   angle=j*phase;cs,sn=np.cos(angle),np.sin(angle)
   S=np.array([[cs,-sn,0.],[sn,cs,0.],[0.,0.,(-1.)**j]])
   for mirror in [np.eye(3),np.diag([1.,-1.,1.])]:
    A.append(S@mirror@a);B.append(S@mirror@b)
  A=np.array(A);B=np.array(B)
  target=np.diag([.5*np.dot(a[:2],b[:2]),.5*np.dot(a[:2],b[:2]),a[2]*b[2]])
  err=max(float(abs(A.mean(axis=0)).max()),float(abs(B.mean(axis=0)).max()),float(abs(A.T@B/len(A)-target).max()))
  assert err<2.e-12*max(1.,radius**2)
  explicit.append(err)
 return dict(mode=model.mode,phase=phase,grid_points=len(F),chord=model.chord(z),
     raw_maximum=float(np.sqrt(losses[0].max())),finite_orbit_lower=float(np.sqrt(max(0.,value))),
     grid_dual_upper=float(np.sqrt(max(0.,value+max(0.,gap)))),dual_gap_squared=gap,
     diagnostic_radius=radius,diagnostic_ratio=float(np.sqrt(max(0.,value))/(2*radius)),
     selected_orbits=selected,orbit_covariance_checks=explicit,
     limitation='finite-grid rigid-registration lower bound for a static angular movement; image distance is zero; no continuous radius certificate')

def phase_diagnostic_suite(cfg,out):
 reports=[]
 for case in cfg['phase_cases']:
  assert sha(case['input'])==case['sha']
  rd=np.load(case['input'],allow_pickle=False);cc=json.loads(str(rd['config']))
  cc['check_angles']=int(case.get('angles',193));cc['check_offsets']=case.get('offsets',[.073,.287,.531,.713,.933])
  cc['check_pole']=101
  ref=Reference(cc);prepare_frozen_position_background(ref,cc);prepare_frozen_mean_source(ref,cc)
  model=Cartesian(cc,ref,rd['knots'],True);z=rd['z']
  report=phase_orbit_diagnostic(model,z);report['label']=case['label'];report['source_state_sha']=case['sha']
  reports.append(report);log('CART_PHASE_ORBITS',**report)
  del model,ref,rd;gc.collect()
 path=out/'phase-orbit-report.json';path.write_text(json.dumps(reports,indent=2))
 log('CART_COMPLETE',sha=sha(path),seconds=time.monotonic()-START,memory=memory())


def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 if cfg.get('phase_cases'):
  phase_diagnostic_suite(cfg,out);return
 assert not(cfg.get('free_meridian_average') and cfg.get('fixed_metric') is not None)
 assert not(cfg.get('frozen_full_mean_metric') and (cfg.get('free_meridian_average') or cfg.get('free_angular_average')))
 if cfg.get('frozen_full_mean_metric'):assert cfg.get('restore_direct') and cfg.get('fixed_metric') is None
 assert not cfg.get('free_angular_average') or cfg.get('free_meridian_average')
 ref=Reference(cfg)
 prepare_frozen_position_background(ref,cfg)
 prepare_frozen_mean_source(ref,cfg)
 log('CART_RESOURCE',physical_memory_mb=int(os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/1048576),
     cgroup_memory=Path('/sys/fs/cgroup/memory.max').read_text().strip() if Path('/sys/fs/cgroup/memory.max').exists() else None)
 if cfg.get('restore_direct'):
  rd=np.load(cfg['restore_direct']['input'],allow_pickle=False)
  assert sha(cfg['restore_direct']['input'])==cfg['restore_direct']['sha']
  knots=rd['knots'];oldcfg=json.loads(str(rd['config']))
  if oldcfg.get('frozen_full_mean_metric'):assert oldcfg['frozen_full_mean_metric']==cfg.get('frozen_full_mean_metric')
  if (cfg.get('nested_position_ranges') or cfg.get('nested_max_span')) or cfg['position_harmonics']!=oldcfg['position_harmonics'] or cfg['pole_terms']!=oldcfg['pole_terms']:
   mids=.5*(knots[:-1]+knots[1:]);chosen=np.zeros(len(mids),dtype=bool)
   for left,right in cfg.get('nested_position_ranges',[]):chosen|=(mids>=left)&(mids<=right)
   knots=np.unique(np.r_[knots,mids[chosen]])
   if cfg.get('nested_max_span'):
    limit=float(cfg['nested_max_span']);assert limit>0
    while np.any(np.diff(knots)>limit*(1+1.e-12)):
     mids=.5*(knots[:-1]+knots[1:]);knots=np.unique(np.r_[knots,mids[np.diff(knots)>limit*(1+1.e-12)]])
   model,z=restore_nested_position(cfg,ref,rd,knots)
  else:
   for key in ['fundamental_mode','reference_position_base','frozen_axis_position_base','extra_metric_degrees','fixed_metric',
               'reference_profile','shoot_bracket','polar_cut','metric_profiles']:assert cfg.get(key)==oldcfg.get(key)
   model=Cartesian(cfg,ref,knots);z=rd['z']
   if cfg.get('free_meridian_average'):z=z[:model.npos]
   else:assert not oldcfg.get('free_meridian_average') or cfg.get('frozen_full_mean_metric')
  assert z.shape==(model.nz,)
 else:
  seed=np.load(cfg['seed_state'],allow_pickle=False)
  assert sha(cfg['seed_state'])==cfg['seed_state_sha']
  knots=np.unique(np.r_[seed['knots'],cfg.get('extra_position_knots',[]),cfg.get('waist_width',.2)])
  model=Cartesian(cfg,ref,knots);z=fit_original(model,cfg,out)
 if cfg.get('frozen_axis_position_base'):
  rstats=model.metric(np.zeros(model.nz))[1]
  log('CART_ROTATIONAL_BASELINE',stats=rstats)
  assert rstats['metric_peak']<5.e-12 and abs(rstats['chord'])<1.e-13
 previous_z=None
 if cfg.get('predictor'):
  pcfg=dict(cfg);pcfg.update(cfg['predictor']);previous_z=fit_original(model,pcfg,out)
 if model.mode==3 and cfg.get('marker_sign') is None:
  cfg['marker_sign']=float(np.sign(model.raw_chord(z))) or 1.;model.marker_sign=cfg['marker_sign']
 if cfg.get('preserve_chord_window_fraction'):
  q=model.chord(z);d=abs(q)*cfg['preserve_chord_window_fraction'];cfg['chord_window']=[q-d,q+d]
 if cfg.get('metric_diagnostic_only'):
  check=Cartesian(cfg,ref,knots,True)
  data=metric_spectrum(check,z)
  path=out/'metric-spectrum.json';path.write_text(json.dumps(data,indent=2))
  log('CART_COMPLETE',sha=sha(path),seconds=time.monotonic()-START,memory=memory())
  return
 if cfg.get('require_frozen_source_reproduction'):
  assert model.frozen_q is not None
  errors=[float(abs(model.meridian_mean(z)/model.frozen_q-1).max()),
          float(abs(model.angular_length_mean(z)/model.frozen_Q-1).max())]
  log('CART_FROZEN_MEAN_REPRODUCTION',relative_errors=errors,source_sha=cfg['frozen_full_mean_metric']['sha'])
  assert max(errors)<2.e-11
 init=model.metric(z)[1]
 save_state(model,z,-1,out,dict(stats=init))
 checks(model,z)
 check=Cartesian(cfg,ref,knots,True)
 if cfg.get('check_curvature_during_search'):model.physical_check=check
 independent=check.metric(z)[1]
 log('CART_INDEPENDENT_INITIAL',stats=independent)
 if cfg.get('preserve_radius'):
  cfg.setdefault('radius_target',independent['radius'])
  log('CART_RADIUS_TARGET',radius=cfg['radius_target'],tolerance=cfg.get('radius_tolerance',2.e-9))
 reports=[dict(stage=-1,working=init,independent=independent)]
 initial_chord=model.chord(z)
 history=restore_predictor_states(model,cfg) if cfg.get('position_predictor_degree') else []
 if cfg.get('position_predictor_degree'):history.append(z.copy())
 targets=list(cfg['chord_targets'])
 for stage,value in enumerate(targets):
  target=initial_chord if value=='initial' else float(value)
  old_z=z.copy()
  if cfg.get('position_predictor_degree') and abs(target-model.chord(z))>cfg['marker_tolerance']:
   candidate,next_target=polynomial_position_predictor(model,check,history,target)
   if candidate is not None:
    if abs(next_target-target)>1.e-12:targets.insert(stage+1,target)
    z=candidate;target=next_target
  elif previous_z is not None and abs(target-model.chord(z))>cfg['marker_tolerance']:
   delta=model.chord(z)-model.chord(previous_z)
   if abs(delta)>1.e-9:
    alpha=(target-model.chord(z))/delta
    if 0.<alpha<2.1:
     candidate=z+alpha*(z-previous_z);ps=check.metric(candidate)[1]
     good=check.valid(ps) and ps['metric_peak']<cfg.get('trial_metric_limit',1.)
     log('CART_SECANT_PREDICTOR',stage=stage,alpha=alpha,from_chord=model.chord(z),
         previous_chord=model.chord(previous_z),stats=ps,used=bool(good))
     if good:z=candidate
  z,stats,accepted=solve(model,z,target,stage,out)
  ind=check.metric(z)[1]
  radius_good=not cfg.get('preserve_radius') or abs(ind['radius']-cfg['radius_target'])<cfg.get('radius_tolerance',2.e-9)
  if cfg.get('position_predictor_degree') and ind['metric_peak']<=cfg['advance_tolerance'] and abs(ind['chord']-target)<=cfg['marker_tolerance'] and check.valid(ind) and radius_good:
   if abs(model.chord(history[-1])-ind['chord'])<1.e-9:history[-1]=z.copy()
   else:history.append(z.copy())
   history=history[-(int(cfg['position_predictor_degree'])+1):]
  state=save_state(model,z,stage,out,dict(target=target,accepted=accepted,stats=stats,independent=ind))
  reports.append(dict(stage=stage,target=target,accepted=accepted,stats=stats,independent=ind,state=state))
  if abs(model.chord(z)-model.chord(old_z))>1.e-9:previous_z=old_z
  (out/'cart-report.json').write_text(json.dumps(reports,indent=2))
  log('CART_INDEPENDENT',stage=stage,stats=ind,seconds=time.monotonic()-START)
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:
   log('CART_CHUNK_LIMIT',stage=stage,seconds=time.monotonic()-START);break
  if ind['metric_peak']>cfg['advance_tolerance'] or (cfg.get('chord_constraint',True) and abs(ind['chord']-target)>cfg['marker_tolerance']) or not model.valid(ind) or not radius_good:
   log('CART_STOP',stage=stage,reason='actual metric, chord or physical curvature gate');break
 if cfg.get('report_metric_spectrum'):
  specpath=out/'final-metric-spectrum.json';specpath.write_text(json.dumps(metric_spectrum(check,z),indent=2))
  log('CART_SPECTRUM_FILE',sha=sha(specpath))
 path=out/'cart-report.json';path.write_text(json.dumps(reports,indent=2))
 log('CART_COMPLETE',sha=sha(path),seconds=time.monotonic()-START,memory=memory())
if __name__=='__main__':main()
