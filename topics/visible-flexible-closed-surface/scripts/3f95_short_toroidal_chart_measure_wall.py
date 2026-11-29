#!/usr/bin/env python3
"""Optimize actual C2 tensor-spline positions using a small coupled-strain subspace."""
from pathlib import Path
import argparse,importlib.util,json,os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from scipy.optimize import linprog
D0=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('torchart',D0/'3f95_short_toroidal_chart_strain.py')
X=importlib.util.module_from_spec(sp);sp.loader.exec_module(X)
A,B,D=X.A,X.B,X.D
def masks(co):
 nr,nc=co.shape;n=nr+1;m=(nc-2)//3
 knots=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
 t=np.array([knots[i+1:i+6].mean() for i in range(len(knots)-6)])[3:-3]
 k=np.array([k for k in range(m+1) for j in range(3) if k or j!=1])
 def parts(x,axis):
  out=[]
  for i,v in enumerate(axis):
   h=np.zeros(len(axis));h[i]=1.;out.append(np.interp(x,axis,h))
  return out
 out=[]
 for r in parts(t,[0,.045,.09,.14,.19,.25,.36,.50,.69,.85,1.]):
  for v in parts(k,[0.,3.,10.,22.,40.,65.,92.]):
   q=r[:,None]*v[None,:]*co
   if np.linalg.norm(q)>1e-11:out.append(q)
 return out
def calcm(A0,ch,t,u,L):
 n=len(A0)+1;factors={}
 for a,b in A.K:
  r=D.base.radial(t,n,a)/L**a;angular=D.base.angular(ch,u,b)
  factors[a,b]=r,angular
 return factors
class Mesh:
 def __init__(self,p,t,u,shape,name):
  self.p,self.t,self.u,self.name,self.shape=p,t,u,name,(len(t),len(u));self.old=X.field(p,t,u);self.g=p.frozen(t)
  m=(shape[1]-2)//3;self.ch=[(a,3*k) for k in range(m+1) for a in range(3) if a!=1 or k]
  self.fac=calcm(np.empty(shape),self.ch,t,u,p.port.length)
 def vals(self,c,keys):
  ret={}
  for a,b in keys:
   r,ang=self.fac[a,b];j=A.K.index((a,b));ret[a,b]=self.old[j]+np.einsum('tk,uik->tui',r@c,ang,optimize=True)
  return ret
 def observe(self,c):
  j=self.vals(c,A.K);q=B.torus.observe_field(self.p.port,A.JetView(self.t,self.u,j),None,self.g,.115)
  return [float(q['gram']),float(max(q['geometry_violations'].values())),float(q['k']),float(q['support']),list(map(float,q['peak']))]
 def constraints(self,c,directions,threshold):
  vals=self.vals(c,[(1,0),(0,1)]);tabs=X.Z.S.spectral.spectral(vals[1,0],vals[0,1],self.g)
  G={};nr,channels,dirs=directions.shape
  for a,b in ((1,0),(0,1)):
   r,ang=self.fac[a,b];G[a,b]=r,ang
  stages=[];levels=[]
  for branch,(absval,p,q) in enumerate(tabs):
   ids=np.flatnonzero(absval>=threshold)
   if len(ids)>1200:ids=ids[np.argsort(absval.ravel()[ids])[-1200:]]
   ids=np.unique(np.r_[ids,np.ravel_multi_index((np.arange(len(self.t)),np.argmax(absval,axis=1)),absval.shape)])
   i0,j0=np.unravel_index(ids,absval.shape)
   for l in range(0,len(ids),24):
    ii,jj=i0[l:l+24],j0[l:l+24];res=0.
    for (a,b),z in (((1,0),p),((0,1),q)):
     r,ang=G[a,b];ab=np.einsum('si,sik->sk',z[ii,jj],ang[jj],optimize=True)
     small=(r[ii]@directions.reshape(nr,-1)).reshape(len(ii),channels,dirs)
     res=res+np.einsum('sk,skd->sd',ab,small,optimize=True)
    stages.append(res);levels.append(absval[ii,jj])
  return np.vstack(stages),np.concatenate(levels)
 def curvature_planes(self,c,directions,limit):
  jets=self.vals(c,A.K);V,U,AA,BB,DD=[jets[q] for q in A.K[1:]]
  cross=np.cross(V,U);area=np.linalg.norm(cross,axis=-1);normal=cross/area[...,None]
  dot=X.dot;E,F,G=dot(V,V),dot(V,U),dot(U,U);e=np.sqrt(E);g=np.sqrt(G-F*F/E)
  l,m,n=[dot(j,normal) for j in (AA,BB,DD)]
  rows=[];rhs=[];nr,nc,nd=directions.shape
  rad_cache={}
  for off in (0.,np.pi/2):
   angle=.5*np.arctan2(2*(m-F*l/E)/(e*g),l/E-(n-2*F*m/E+(F/E)**2*l)/g**2)+off
   z=np.sin(angle)/g;y=np.cos(angle)/e-F*z/E
   speed=y[...,None]*V+z[...,None]*U;acc=(y*y)[...,None]*AA+(2*y*z)[...,None]*BB+(z*z)[...,None]*DD
   speed2=dot(speed,speed);kn=dot(acc,normal);k=kn/speed2
   ids=np.flatnonzero(abs(k)>8.04)
   if not len(ids):continue
   if len(ids)>300:ids=ids[np.argsort(abs(k).ravel()[ids])[-300:]]
   ii,jj=np.unravel_index(ids,k.shape)
   N=normal[ii,jj];K=k[ii,jj];yy=y[ii,jj];zz=z[ii,jj];S=speed[ii,jj];sg=(np.sign(K)/speed2[ii,jj])[:,None]
   tang=(acc[ii,jj]-kn[ii,jj,None]*N)/area[ii,jj,None]
   cov=[sg*(np.cross(U[ii,jj],tang)-2*(K*yy)[:,None]*S),sg*(np.cross(tang,V[ii,jj])-2*(K*zz)[:,None]*S),sg*(yy*yy)[:,None]*N,sg*(2*yy*zz)[:,None]*N,sg*(zz*zz)[:,None]*N]
   table=np.zeros((len(ii),nd))
   for key,w in zip(A.K[1:],cov):
    a,b=key;r,ang=self.fac[key]
    
    for l0 in range(0,len(ii),20):
     jj0=jj[l0:l0+20];ii0=ii[l0:l0+20];ab=np.einsum('si,sik->sk',w[l0:l0+20],ang[jj0],optimize=True)
     small=(r[ii0]@directions.reshape(nr,-1)).reshape(len(ii0),nc,nd)
     table[l0:l0+20]+=np.einsum('sk,skd->sd',ab,small,optimize=True)
   rows.append(table);rhs.append(limit-abs(K))
  return (np.vstack(rows),np.concatenate(rhs)) if rows else (np.empty((0,nd)),np.empty(0))
class Invariants:
 """Actual-position area, radial Dirichlet upper and optimized radial-flux lower estimates."""
 def __init__(self,p,shape):
  self.t=np.linspace(0.,1.,257);self.u=np.linspace(0.,np.pi/3,145);self.p=p
  g=p.frozen(self.t);ds=p.port.length/(len(self.t)-1);du=(np.pi/3)/(len(self.u)-1)
  def rule(n,h):
   v=np.full(n,2.);v[1:-1:2]=4.;v[0]=v[-1]=1.;return v*h/3.
  self.ws=rule(len(self.t),ds);self.wu=6*rule(len(self.u),du)
  self.area_g=2*np.pi*(self.ws@np.sqrt(g[:,0]*g[:,1]));self.cap_g=2*np.pi/(self.ws@np.sqrt(g[:,0]/g[:,1]))
  j=X.field(p,self.t,self.u);self.V,self.U=j[1],j[2];n=shape[0]+1;m=(shape[1]-2)//3
  ch=[(i,3*k) for k in range(m+1) for i in range(3) if i!=1 or k]
  self.factors={k:(D.base.radial(self.t,n,k[0])/p.port.length**k[0],D.base.angular(ch,self.u,k[1])) for k in ((1,0),(0,1))}
 def values(self,c,dirs=None):
  Y=[]
  for key,base in (((1,0),self.V),((0,1),self.U)):
   r,ang=self.factors[key];Y.append(base+np.einsum('tk,uik->tui',r@c,ang,optimize=True))
  V,U=Y;dot=X.dot;E=dot(V,V);F=dot(V,U);G=dot(U,U);delta=np.sqrt(E*G-F*F)
  ws,wu=self.ws,self.wu;dwa=ws[:,None]*wu[None,:]
  A=ws@delta@wu;H=(G/delta)@wu;cup=1/(ws@(1/H));T=ws@(E/delta);cdown=wu@(1/T)
  val=np.array([A/self.area_g,cup/self.cap_g,cdown/self.cap_g])-1.
  if dirs is None:return val
  va=(G[...,None]*V-F[...,None]*U)/delta[...,None];ua=(E[...,None]*U-F[...,None]*V)/delta[...,None]
  reg=[(va/self.area_g,ua/self.area_g)]
  factor=cup**2/H[:,None]**2/self.cap_g
  inv=G/delta**2
  reg.append(((-inv*factor)[...,None]*va,factor[...,None]*(2*U/delta[...,None]-inv[...,None]*ua)))
  factor=-1./(T[None,:]**2*self.cap_g);inv=E/delta**2
  reg.append((factor[...,None]*(2*V/delta[...,None]-inv[...,None]*va),(-factor*inv)[...,None]*ua))
  rows=[]
  for p,q in reg:
   v=0.
   for key,z in (((1,0),p),((0,1),q)):
    r,ang=self.factors[key];temp=np.einsum('tu,tui,uik->tk',dwa,z,ang,optimize=True)
    v+=np.einsum('rk,rkj->j',r.T@temp,dirs,optimize=True)
   rows.append(v)
  return val,np.stack(rows)
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for key in ('archive','manifest','data','out'):ap.add_argument('--'+key,type=Path,required=True)
 ap.add_argument('--positions',type=Path,nargs='+',required=True);ap.add_argument('--steps',type=int,default=16)
 o=ap.parse_args();o.kind='pairs';o.out.mkdir(exist_ok=False);p=X.init(o);dirs=[]
 for pack in o.positions:
  with np.load(pack) as z:
   if str(z['target'])!=p.frozen.identity or str(z['parent'])!=p.result['selected_field']:raise ValueError('different fixed source')
   q=z['c'];dirs.extend(masks(q))
 ds=np.stack(dirs,axis=-1);del dirs
 t1=np.unique(np.r_[0.,1.,(np.arange(169)+.31)/169,np.linspace(0,.25,61)])
 u1=(np.arange(109)+.381)*np.pi/(3*109)
 t2=np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)])
 u2=np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)])
 # Include selected genuine source peaks and their neighboring dense circles.
 t3=np.unique(np.r_[.045906474820143886,.16101438848920863,*[v['peak'][0] for v in p.result['after']],*[v['peak'][0] for v in p.result['before']]])
 u3=(np.arange(421)+.29)*np.pi/(3*421)
 grids=[Mesh(p,t,u,q.shape,name) for name,t,u in [('physical_train',t1,u1),('staggered',t2,u2),('dense_peaks',t3,u3)]]
 inv=Invariants(p,q.shape)
 z=np.zeros(ds.shape[-1]);co=np.zeros_like(q);vals,G0=inv.values(co,ds)
 dx=np.cos(np.arange(len(z))*.813+.7);dpos=np.einsum('rcs,s->rc',ds,dx,optimize=True);hh=.0001
 fd=(8*(inv.values(co+hh*dpos)-inv.values(co-hh*dpos))-(inv.values(co+2*hh*dpos)-inv.values(co-2*hh*dpos)))/(12*hh)
 if max(abs(fd-G0@dx))>1.5e-9:raise ArithmeticError(('Actual physical integral Jacobian',fd,G0@dx))
 print(json.dumps(dict(stage='three_physical_integrals',baseline=vals.tolist(),fd_error=float(max(abs(fd-G0@dx))))),flush=True)
 rows=[g.observe(co) for g in grids];base=np.array([r[0] for r in rows])
 history=[];trust=.04
 for step in range(o.steps):
  pools=[];bounds=[]
  for j,g in enumerate(grids):
   mat,cur=g.constraints(co,ds,.88*rows[j][0]);pools.append(mat/base[j]);bounds.append(-cur/base[j])
  M=np.vstack(pools);bd=np.concatenate(bounds);G=np.column_stack((M,-np.ones(len(M))))
  walls=[g.curvature_planes(co,ds,max(8.55,old[2]-.034)) for g,old in zip(grids,rows)]
  for a,b in walls:
   if len(a):G=np.vstack((G,np.column_stack((a,np.zeros(len(a))))));bd=np.r_[bd,b]
  val,J=inv.values(co,ds)
  paid=np.maximum(7.5e-7,.77*abs(val))
  G=np.vstack((G,np.column_stack((2.e4*J,np.zeros(3))),np.column_stack((-2.e4*J,np.zeros(3)))))
  bd=np.r_[bd,2.e4*(paid-val),2.e4*(paid+val)]
  sol=linprog(np.r_[np.zeros(len(z)),1.],A_ub=G,b_ub=bd,bounds=[(-trust,trust)]*len(z)+[(0,None)],method='highs')
  if not sol.success:
   trust=min(.18,trust*1.55);print(json.dumps(dict(step=step+1,unavailable=sol.message,trust=trust)),flush=True);continue
  dz=sol.x[:-1];cc=np.einsum('rcs,s->rc',ds,dz,optimize=True)
  selected=None
  for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
   yc=co+alpha*cc;obs=[g.observe(yc) for g in grids]
   if all(v[0]<w[0] and v[1]==0. and v[2]<=max(8.615,w[2]-.000015) for v,w in zip(obs,rows)) and np.all(abs(inv.values(yc))<np.maximum(1e-6,abs(val))):
    selected=(alpha,yc,obs);break
  if selected is None:
   trust*=.3
   if trust<8e-5:break
   continue
  alpha,co,rows=selected;z+=alpha*dz;trust=min(.08,trust*(1.3 if alpha>.5 else .85))
  hist=dict(step=step+1,alpha=alpha,trust=trust,predicted=float(sol.x[-1]),grids=rows,true_integrals=inv.values(co).tolist())
  history.append(hist); print(json.dumps(hist),flush=True)
  np.savez(o.out/'accepted.npz',c=co,parameters=z,base=p.result['selected_field'],target=p.frozen.identity)
 result=dict(target=p.frozen.identity,parent=p.result['selected_field'],basis=[A.sha(f) for f in o.positions],dimension=len(z),before=base.tolist(),after=rows,history=history,source=A.sha(Path(__file__)))
 (o.out/'result.json').write_text(json.dumps(result)+'\n')
if __name__=='__main__':main()
