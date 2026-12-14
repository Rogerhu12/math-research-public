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
class Cartesian:
 def __init__(self,cfg,ref,knots,check=False,custom=None):
  self.cfg=cfg;self.ref=ref;self.knots=np.asarray(knots)
  self.M=int(cfg['position_harmonics']);self.check=check
  if custom is None:
   offsets=cfg['check_offsets'] if check else cfg['offsets']
   xx=np.unique(np.r_[0.,(knots[:-1,None]+np.diff(knots)[:,None]*np.asarray(offsets)).ravel(),ref.X])
   pp=np.unique(np.r_[.0001,.001,.003,.01,np.linspace(.02,1.,cfg['check_pole'] if check else cfg['pole_intervals'])])
   self.x=np.r_[xx,ref.L-ref.cut*pp];self.rho=np.r_[np.full(len(xx),-1.),pp]
   self.theta=np.linspace(0.,pi/2,cfg['check_angles'] if check else cfg['angles'])
  else:self.x,self.rho,self.theta=map(np.asarray,custom)
  self.nr=len(self.x);self.nt=len(self.theta);self.ns=self.nr*self.nt
  self.fields=[];size=0;self.fixed=[];self.fixedvalues=[];self.ang={}
  for n in range(self.M+1):
   for kind,power,even in [('u',2*n+1,True),('v',2*n+1,False),('z',2*n,n%2==1)]:
    D=Radial(ref,knots,even,power,self.x,self.rho)
    sl=slice(size,size+D.n);self.fields.append((kind,n,D,sl));size+=D.n
    if n==0 and kind in ['u','v']:
     self.fixed.append(sl.stop-D.np)
     self.fixedvalues.append(np.sqrt(2)*ref.cut if kind=='u' else 0.)
  self.nfull=size;self.free=np.setdiff1d(np.arange(size),self.fixed);self.npos=len(self.free)
  self.fixedfull=np.zeros(size);self.fixedfull[self.fixed]=self.fixedvalues
  HH,_=base.metric_profiles(ref,self.x,self.rho)
  self.H=np.repeat(HH,self.nt,axis=0);self.nmetric=0 if cfg.get('fixed_metric') is not None else self.H.shape[1]
  self.nz=self.npos+self.nmetric
  g=ref.geometry(self.x,self.rho);self.r=np.repeat(g['r'],self.nt)
  assert np.min(self.r)>0
  self.cached_maps=None
  cfull=np.zeros(size)
  self.marker_x=float(cfg.get('marker_x',.69))
  for kind,n,D,sl in self.fields:
   if kind=='v':cfull[sl]=np.sqrt(2)*D.evaluate(np.array([self.marker_x]),np.array([-1.]))[0].toarray()[0]
  self.crow=np.r_[cfull[self.free],np.zeros(self.nmetric)]
  self.cbase=float(cfull@self.fixedfull)
  log('CART_DESIGN',check=check,radial_points=self.nr,angles=self.nt,position_harmonics=self.M,
      position_coefficients=self.npos,metric_coefficients=self.nmetric,unknowns=self.nz,
      knots=len(knots),seconds=time.monotonic()-START,memory=memory())
 def full(self,z):
  c=self.fixedfull.copy();c[self.free]=z[:self.npos];return c
 def pars(self,z):
  return np.asarray(self.cfg['fixed_metric'],float) if self.nmetric==0 else z[self.npos:]
 def angular_components(self,kind,n,d):
  key=(kind,n,d)
  if key in self.ang:return self.ang[key]
  if kind=='z':
   out=[None,None,angular(self.theta,'cos',2*n,d)]
  else:
   w=2*n+1;s=(-1.)**n*(1. if kind=='u' else -1.)
   out=[angular(self.theta,'cos',w,d)/np.sqrt(2),s*angular(self.theta,'sin',w,d)/np.sqrt(2),None]
  self.ang[key]=out;return out
 def jets(self,z):
  c=self.full(z);keys=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
  out={key:np.zeros((self.nr,self.nt,3)) for key in keys}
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
  height=float(p[0][0]);mean=float(2*p[0][1]/self.ref.cut**2);an=float(2*p[1][0]/self.ref.cut**2) if 1 in p else 0.
  return height,mean+an,mean-an
 def waist_defect(self,z):
  c=self.full(z);err=0.
  for kind,n,D,sl in self.fields:
   P=D.evaluate(np.array([0.]),np.array([-1.]))
   for d in ([1] if D.even else [0,2]):err=max(err,float(abs(P[d]@c[sl]).max()))
  return err
 def chord(self,z):return float(self.cbase+self.crow@z)
 def metric(self,z,jac=False,need_curvature=True):
  jets=self.jets(z);F=jets[0,0];Fx=jets[1,0];Ft=jets[0,1];pars=self.pars(z);h=self.H@pars
  em=np.exp(-h);R=self.r
  A=np.sum(Fx*Fx,axis=1);B=np.sum(Fx*Ft,axis=1)/R;C=np.sum(Ft*Ft,axis=1)/R**2
  aa=A*em**2-1;bb=B*em;cc=C-1
  rr=np.r_[aa,np.sqrt(2)*bb,cc]
  defect=normop(aa,bb,cc);imax=int(np.argmax(defect))
  poleheight,pk1,pk2=self.pole(z)
  radius=max(float(np.linalg.norm(F,axis=1).max()),abs(poleheight))
  det=A*C-B*B
  stats=dict(metric_peak=float(defect[imax]),metric_rms=float(np.sqrt(np.mean(rr*rr))),
      metric_site=[float(self.x[imax//self.nt]),float(self.rho[imax//self.nt]),float(self.theta[imax%self.nt])],
      min_metric_determinant=float(det.min()),hmax=float(abs(h).max()),radius=radius,
      chord=self.chord(z),metric_parameters=pars.tolist(),waist_jet_defect=self.waist_defect(z),
      pole_curvatures=[pk1,pk2])
  context=dict(jets=jets,h=h,A=A,B=B,C=C,det=det)
  if need_curvature:
   normal=np.cross(Ft,Fx);normal/=np.linalg.norm(normal,axis=1)[:,None]
   l=np.sum(normal*jets[2,0],axis=1);v=np.sum(normal*jets[1,1],axis=1)/R;w=np.sum(normal*jets[0,2],axis=1)/R**2
   tr=(l*C+w*A-2*v*B)/det;dd=(l*w-v*v)/det
   kk=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*dd)))
   im=int(np.argmax(kk));kmax=max(float(kk[im]),abs(pk1),abs(pk2))
   stats.update(curvature=kmax,focus=.2*radius*kmax,
       curvature_site=[float(self.x[im//self.nt]),float(self.rho[im//self.nt]),float(self.theta[im%self.nt])])
   context.update(normal=normal,l=l,v=v,w=w,kk=kk)
  if not jac:return rr,stats,context
  DPx,DPt=self.first_maps()
  J0=sum((diag(2*em**2*Fx[:,j])@DPx[j] for j in range(3)),sp.csr_matrix((self.ns,self.npos)))
  J1=sum((diag(np.sqrt(2)*em/R*Ft[:,j])@DPx[j]+diag(np.sqrt(2)*em/R*Fx[:,j])@DPt[j] for j in range(3)),sp.csr_matrix((self.ns,self.npos)))
  J2=sum((diag(2/R**2*Ft[:,j])@DPt[j] for j in range(3)),sp.csr_matrix((self.ns,self.npos)))
  if self.nmetric:
   J0=sp.hstack([J0,sp.csr_matrix(-2*(aa+1)[:,None]*self.H)],format='csr')
   J1=sp.hstack([J1,sp.csr_matrix(-np.sqrt(2)*bb[:,None]*self.H)],format='csr')
   J2=sp.hstack([J2,sp.csr_matrix((self.ns,self.nmetric))],format='csr')
  J=sp.vstack([J0,J1,J2],format='csr')
  return rr,stats,context,J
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
 def valid(self,stats):
  return np.isfinite(list(stats[k] for k in ['metric_peak','focus','hmax','min_metric_determinant'])).all() and stats['focus']<self.cfg.get('focus_ceiling',.985) and stats['min_metric_determinant']>.2 and stats['hmax']<.3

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
 weights=np.ones(len(theta));weights[[0,-1]]=.5;weights*=2/(len(theta)-1)
 c=model.fixedfull.copy();errs=[0.,0.,0.]
 fitweights=np.asarray([1.,cfg.get('fit_first_weight',.02),cfg.get('fit_second_weight',.0002)])
 for kind,n,D,sl in model.fields:
  w=2*n if kind=='z' else 2*n+1
  cc=np.cos(w*theta)*weights;ss=np.sin(w*theta)*weights
  if kind=='z':target=np.array([a[:,:,2]@cc/(2 if n==0 else 1) for a in jets])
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
 else:z=c[model.free]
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
   if kind=='z' and n==1:full[sl.stop-D.np]=sign*2/model.ref.cut**2
  rows.append(np.r_[np.sign(value)*full[model.free],np.zeros(model.nmetric)])
  res.append(abs(value)-soft)
 return sp.csr_matrix(np.asarray(rows).reshape(-1,model.nz)),np.asarray(res)
def checks(model,z):
 rr,stats,ctx,J=model.metric(z,True)
 d=np.sin(.137*np.arange(model.nz));d/=max(1.,float(abs(J@d).max()))
 rows=np.argsort(ctx['kk'])[-19:];CJ,ck=model.curvature_jacobian(z,ctx,rows)
 d/=max(1.,float(abs(CJ@d).max()))
 eps=4.e-7
 rp,sp_,cp=model.metric(z+eps*d);rm,sm,cm=model.metric(z-eps*d)
 je=float(abs((rp-rm)/(2*eps)-J@d).max())
 ce=float(abs((cp['kk'][rows]-cm['kk'][rows])/(2*eps)-CJ@d).max())
 chordfd=(model.chord(z+eps*d)-model.chord(z-eps*d))/(2*eps)
 log('CART_ACTUAL_JACOBIANS',metric=je,curvature=ce,chord=abs(chordfd-model.crow@d),
     direction_metric_effect=float(abs(J@d).max()),direction_curvature_effect=float(abs(CJ@d).max()))
 assert je<2.e-6 and ce<2.e-5 and abs(chordfd-model.crow@d)<2.e-8
 return stats
def save_state(model,z,stage,out,extra):
 path=out/('cart-state-%02d.npz'%stage)
 np.savez_compressed(path,z=z,knots=model.knots,config=json.dumps(model.cfg),extra=json.dumps(extra))
 log('CART_SAVED',stage=stage,sha=sha(path),**extra)
 return sha(path)
def merit(model,z,target,rr=None,stats=None,ctx=None):
 if rr is None:rr,stats,ctx=model.metric(z)
 soft=model.cfg['curvature_soft'];cw=model.cfg['curvature_weight']
 _,p1,p2=model.pole(z)
 curve=np.maximum(0.,ctx['kk']-soft)
 curv=float(np.sum(curve*curve)/model.ns+(max(0.,abs(p1)-soft)**2+max(0.,abs(p2)-soft)**2)/model.ns)
 return float(np.mean(rr*rr)+cw*curv+10*(stats['chord']-target)**2)
def solve(model,z,target,stage,out):
 cfg=model.cfg;damp=float(cfg['damping']);accepted=0
 scale=np.sqrt(3*model.ns);reg=None
 for iteration in range(cfg['iterations']):
  rr,stats,ctx,J=model.metric(z,True)
  log('CART_ITER',stage=stage,iteration=iteration,target=target,stats=stats,damping=damp,
      seconds=time.monotonic()-START,memory=memory())
  if stats['metric_peak']<cfg['tolerance'] and abs(stats['chord']-target)<cfg['marker_tolerance']:break
  active=np.flatnonzero(ctx['kk']>cfg['curvature_soft'])
  CJ,curv=model.curvature_jacobian(z,ctx,active)
  PJ,pr=pole_penalty(model,z,cfg['curvature_soft'])
  weight=np.sqrt(cfg['curvature_weight']/model.ns)
  L=sp.vstack([J/scale,weight*CJ,weight*PJ],format='csr')
  rhs=np.r_[rr/scale,weight*(curv-cfg['curvature_soft']),weight*pr]
  mu=float(cfg.get('physical_regularization',0.))
  if mu and reg is None:
   DX,DT=model.first_maps()
   reg=sum((A.T@A for A in DX),sp.csr_matrix((model.npos,model.npos)))
   for A in DT:
    B=diag(1/model.r)@A;reg+=B.T@B
   reg/=model.ns
   if model.nmetric:reg=sp.block_diag((reg,sp.csr_matrix((model.nmetric,model.nmetric))),format='csr')
  normal=(L.T@L).tocsc()
  if mu:normal+=mu*reg
  dd=np.abs(normal.diagonal());dd=np.maximum(dd,max(float(dd.max())*1.e-12,1.e-20))
  normal+=diag(damp*dd)
  b=-np.asarray(L.T@rhs).ravel()
  ans=base.solve_normal(normal,np.column_stack([b,model.crow]),cfg.get('normal_solver','cholmod'))
  y,v=ans[:,0],ans[:,1];den=float(model.crow@v)
  assert np.isfinite(den) and den>0
  step=y+v*((target-model.chord(z)-model.crow@y)/den)
  before=merit(model,z,target,rr,stats,ctx);success=False
  for power in range(16):
   alpha=2.**(-power);trial=z+alpha*step
   try:
    tr,ts,tc=model.metric(trial)
    after=merit(model,trial,target,tr,ts,tc)
   except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
   if model.valid(ts) and after<before:
    z=trial;accepted+=1;success=True
    damp=max(1.e-13,damp*(.45 if power==0 else 1.5))
    log('CART_STEP',stage=stage,iteration=iteration,alpha=alpha,merit_before=before,merit_after=after,
        metric=ts['metric_peak'],chord=ts['chord'],focus=ts['focus'])
    break
  if not success:
   damp*=30.
   log('CART_DAMPING_RETRY',stage=stage,iteration=iteration,next_damping=damp)
   if damp>1.e7:break
  del L,J,CJ,PJ,normal,ans,rhs,rr,ctx;gc.collect()
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:break
 rr,stats,ctx=model.metric(z)
 return z,stats,accepted
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 ref=Reference(cfg)
 log('CART_RESOURCE',physical_memory_mb=int(os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/1048576),
     cgroup_memory=Path('/sys/fs/cgroup/memory.max').read_text().strip() if Path('/sys/fs/cgroup/memory.max').exists() else None)
 if cfg.get('restore_direct'):
  rd=np.load(cfg['restore_direct']['input'],allow_pickle=False)
  assert sha(cfg['restore_direct']['input'])==cfg['restore_direct']['sha']
  knots=rd['knots'];oldcfg=json.loads(str(rd['config']))
  assert cfg['position_harmonics']==oldcfg['position_harmonics'] and cfg['pole_terms']==oldcfg['pole_terms']
  model=Cartesian(cfg,ref,knots);z=rd['z']
  assert z.shape==(model.nz,)
 else:
  seed=np.load(cfg['seed_state'],allow_pickle=False)
  assert sha(cfg['seed_state'])==cfg['seed_state_sha']
  knots=np.unique(np.r_[seed['knots'],cfg.get('extra_position_knots',[]),cfg.get('waist_width',.2)])
  model=Cartesian(cfg,ref,knots);z=fit_original(model,cfg,out)
 init=model.metric(z)[1]
 save_state(model,z,-1,out,dict(stats=init))
 checks(model,z)
 check=Cartesian(cfg,ref,knots,True)
 independent=check.metric(z)[1]
 log('CART_INDEPENDENT_INITIAL',stats=independent)
 reports=[dict(stage=-1,working=init,independent=independent)]
 initial_chord=model.chord(z)
 for stage,value in enumerate(cfg['chord_targets']):
  target=initial_chord if value=='initial' else float(value)
  z,stats,accepted=solve(model,z,target,stage,out)
  ind=check.metric(z)[1]
  state=save_state(model,z,stage,out,dict(target=target,accepted=accepted,stats=stats,independent=ind))
  reports.append(dict(stage=stage,target=target,accepted=accepted,stats=stats,independent=ind,state=state))
  (out/'cart-report.json').write_text(json.dumps(reports,indent=2))
  log('CART_INDEPENDENT',stage=stage,stats=ind,seconds=time.monotonic()-START)
  if cfg.get('max_seconds') and time.monotonic()-START>=cfg['max_seconds']:
   log('CART_CHUNK_LIMIT',stage=stage,seconds=time.monotonic()-START);break
  if ind['metric_peak']>cfg['advance_tolerance'] or abs(ind['chord']-target)>cfg['marker_tolerance'] or not model.valid(ind):
   log('CART_STOP',stage=stage,reason='actual metric, chord or physical curvature gate');break
 path=out/'cart-report.json';path.write_text(json.dumps(reports,indent=2))
 log('CART_COMPLETE',sha=sha(path),seconds=time.monotonic()-START,memory=memory())
if __name__=='__main__':main()
