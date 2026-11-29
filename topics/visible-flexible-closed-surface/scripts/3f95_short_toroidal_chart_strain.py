#!/usr/bin/env python3
"""Fit coupled tangential and normal corrections to the genuine a3da69 composite field."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):os.environ[key]="1"
from pathlib import Path
from types import SimpleNamespace
import argparse,importlib.util,json,hashlib
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.linalg import solve
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('nativeLocal',HERE/'3f95_short_toroidal_local_harmonics.py')
Z=importlib.util.module_from_spec(spec);spec.loader.exec_module(Z)
A,B,D=Z.A,Z.B,Z.DESIGN
dot=lambda a,b:np.einsum('...i,...i->...',a,b)
def read(p):return json.loads(p.read_bytes())
def init(o):
 d=o.archive
 met=d/'base-pairs/complete-frozen-metric.npz';base=read(d/'base-pairs/physical-toroidal-solve.json')
 n=read(d/'native-pairs/native-atom-result.json');l=read(d/'local72/localized-torus-result.json')
 npack=d/'native-pairs/native-atom-field.npz';lp=d/'local72/local-spectral-selected.npz'
 if A.sha(met)!=base['metric_archive'] or A.sha(npack)!=n['extended_field'] or A.sha(lp)!=l['selected_field'] or l['physical_parent']!=n['extended_field'] or l['target']!=n['parent'][0]:raise ValueError('Inputs changed')
 with np.load(met) as q:
  ref=q['x'].copy();sp0=tuple(map(int,q['space']));shape0=q['shape'].copy();sel=str(q['selected_design_field']);info=json.loads(str(q['definition']))
 with np.load(npack) as q:x=q['x'].copy();atoms=q['atoms'].copy();shape=q['shape'].copy()
 with np.load(lp) as q:y=q['x'].copy();modes=q['frequencies'].copy();size=tuple(map(int,q['space']))
 if D.arrsha(y)!=l['selected_coefficients'] or D.arrsha(x)!=n['parent'][2] or D.arrsha(atoms)!=n['atom_sha']:raise ValueError('Wrong coefficient selection')
 src=B.torus.inc.IncomingCuts(o.manifest,o.data);o.decay=info['rate'];o.threshold=info['threshold']
 port=B.Modal(src.at(B.TRUE_CUT,0),o,shape,{})
 frozen=B.Frozen(B.Modal(src.at(B.TRUE_CUT,0),o,shape0,{}),sp0,ref,sel,o.out)
 if frozen.identity!=l['target'] or frozen.packet['sha']!=A.sha(met):raise ValueError('Original goal changed')
 return SimpleNamespace(source=src,port=port,x=x,atoms=atoms,frozen=frozen,frequencies=modes,archive=A.sha(npack),y=y,size=size,result=l)
def field(p,t,u):
 J={k:[] for k in A.K}
 for lo in range(0,len(t),12):
  m=Z.LocalField(p,t[lo:lo+12],u,*p.size)
  for k,v in zip(A.K,m.jets(p.y,A.K)):J[k].append(v.reshape(*m.shape,3))
  p.port.modal_cache.clear()
 return [np.concatenate(J[k]) for k in A.K]
class Strain:
 def __init__(self,p,t,u,rt,au):
  self.L=p.port.length;self.rt=rt;self.au=au
  P,V,U,AA,BB,DD=field(p,t,u);e,g=p.frozen(t).T
  self.N=np.cross(V,U);self.N/=np.linalg.norm(self.N,axis=-1)[...,None]
  E,F,G=dot(V,V),dot(V,U),dot(U,U)
  es,eu,fs,fu,gs,gu=2*dot(V,AA),2*dot(V,BB),dot(AA,U)+dot(V,BB),dot(BB,U)+dot(V,DD),2*dot(U,BB),2*dot(U,DD)
  L,M,N=(dot(self.N,z) for z in (AA,BB,DD))
  den=np.stack(np.broadcast_arrays(1/e[:,None],np.sqrt(2)/np.sqrt(e[:,None]*g[:,None]),1/g[:,None]),axis=-1)
  self.b=-np.stack((E-e[:,None],F,G-g[:,None]),axis=-1)*den
  z=np.zeros_like(E)
  self.stencils=[]
  for i,d,vals in [(0,(0,0),(es,fs,gs)),(0,(1,0),(2*E,F,z)),(0,(0,1),(z,E,2*F)),(1,(0,0),(eu,fu,gu)),(1,(1,0),(2*F,G,z)),(1,(0,1),(z,F,2*G)),(2,(0,0),(-2*L,-2*M,-2*N))]:
   self.stencils.append((i,d,np.stack(vals,axis=-1)*den))
  self.scales=[np.sqrt(rt)/(1.+np.arange(au+1)*3+rt/self.L),np.sqrt(rt)/(1.+np.arange(au+1)*3+rt/self.L),np.sqrt(rt)*np.ones(au+1)]
  self.scales[1][0]=0
  self.R,self.C=self.matrices(t,u)
  self.shape=(3,rt-1,au+1)
  eig=Z.S.spectral.spectral(V,U,np.column_stack((e,g)))
  f=np.maximum(eig[0][0],eig[1][0])
  self.weight=np.ones_like(f)
  if POWER<=0:
   self.weight=.5+1.5*(f/f.max())**1.5
   return
  mat=-np.stack([self.b[...,0],self.b[...,1]/np.sqrt(2),self.b[...,1]/np.sqrt(2),self.b[...,2]],axis=-1).reshape(*f.shape,2,2)
  lam,vec=np.linalg.eigh(mat)
  v0=vec[...,0,0];u0=vec[...,1,0];v1=vec[...,0,1];u1=vec[...,1,1]
  TV=np.stack([np.stack([v0*v0,np.sqrt(2)*v0*u0,u0*u0],axis=-1),np.stack([v1*v1,np.sqrt(2)*v1*u1,u1*u1],axis=-1),np.stack([np.sqrt(2)*v0*v1,v0*u1+v1*u0,np.sqrt(2)*u0*u1],axis=-1)],axis=-2)
  W=np.stack([.04+(abs(lam[...,0])/f.max())**POWER,.04+(abs(lam[...,1])/f.max())**POWER,.10*np.ones_like(f)],axis=-1)
  self.b=W*np.einsum('...ij,...j->...i',TV,self.b)
  self.stencils=[(i,d,W*np.einsum('...ij,...j->...i',TV,z)) for i,d,z in self.stencils]
 def matrices(self,t,u):
  k=3*np.arange(self.au+1);a=u[:,None]*k
  return [D.base.radial(t,self.rt,j)/self.L**j for j in (0,1)],[[[np.cos(a),-k*np.sin(a)],[np.sin(a),k*np.cos(a)]][i] for i in (0,1)]
 def vals(self,c,t,u):
  R,C=self.matrices(t,u);co=c.reshape(self.shape)
  return [R[0]@(co[i]*self.scales[i])@C[int(i==1)][0].T for i in range(3)]
 def forward(self,c):
  co=c.reshape(self.shape);out=np.zeros_like(self.b)
  for i,(a,b),w in self.stencils:out+=(self.R[a]@(co[i]*self.scales[i])@self.C[int(i==1)][b].T)[...,None]*w
  return (out*self.weight[...,None]).ravel()
 def adjoint(self,f):
  f=f.reshape(self.b.shape)*self.weight[...,None];out=np.zeros(self.shape)
  for i,(a,b),w in self.stencils:out[i]+=(self.R[a].T@np.sum(f*w,axis=-1)@self.C[int(i==1)][b])*self.scales[i]
  return out.ravel()
 def solution(self,iterations):
  M=LinearOperator((self.b.size,np.prod(self.shape)),matvec=self.forward,rmatvec=self.adjoint,dtype=float)
  rng=np.random.default_rng(327);v=rng.normal(size=M.shape[1]);u=rng.normal(size=M.shape[0])
  err=abs(np.dot(M@v,u)-np.dot(v,self.adjoint(u)))/max(abs(np.dot(M@v,u)),1.)
  if err>2e-10:raise ArithmeticError(('adjoint',err))
  y=lsmr(M,(self.b*self.weight[...,None]).ravel(),damp=RIDGE,atol=1e-9,btol=1e-9,maxiter=iterations)
  return y[0],dict(adjoint=err,iterations=y[2],residual=y[3],condition=y[6],initial=np.linalg.norm(self.b*self.weight[...,None]))
def correction(p,model,c,n,m):
 knots=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
 t=np.array([np.mean(knots[i+1:i+6]) for i in range(len(knots)-6)])[3:-3]
 nb=2**int(np.ceil(np.log2(4*m+4)));u=2*np.pi*np.arange(nb//2+1)/(3*nb)
 emitted=[];parity=np.array([1.,-1.,1.])
 for lo in range(0,len(t),6):
  part=t[lo:lo+6];_,V,U,*_=field(p,part,u);N=np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[...,None]
  a,b,h=model.vals(c,part,u)
  delta=a[...,None]*V+b[...,None]*U+h[...,None]*N
  zy=np.concatenate((delta,delta[:,-2:0:-1]*parity),axis=1)
  zz=np.fft.rfft(zy,axis=1)[:,:m+1]*2/nb;zz[:,0]*=.5
  emitted.append(np.stack([(zz[:,k,j].real if j!=1 else -zz[:,k,j].imag) for k in range(m+1) for j in range(3) if k or j!=1],axis=-1))
 coeff=solve(D.base.radial(t,n,0),np.concatenate(emitted))
 return coeff
def eval_delta(co,L,t,u):
 n=1+len(co);m=(co.shape[1]-2)//3;chs=[(j,3*k) for k in range(m+1) for j in range(3) if k or j!=1]
 J={}
 for a,b in A.K:
  Y=D.base.radial(t,n,a)@co/L**a
  J[a,b]=np.einsum('rk,ujk->ruj',Y,D.base.angular(chs,u,b),optimize=True)
 return J
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for name in ('archive','manifest','data','out'):ap.add_argument('--'+name,type=Path,required=True)
 ap.add_argument('--radial',type=int,default=44);ap.add_argument('--modes',type=int,default=34)
 ap.add_argument('--nfit',type=int,default=176);ap.add_argument('--mfit',type=int,default=92)
 ap.add_argument('--power',type=float,default=0.);ap.add_argument('--ridge',type=float,default=.007);ap.add_argument('--iterations',type=int,default=450);o=ap.parse_args();o.kind='pairs';global POWER,RIDGE;POWER=o.power;RIDGE=o.ridge;o.out.mkdir(parents=True,exist_ok=False)
 p=init(o);rng=np.random.default_rng(302);t=np.unique(np.r_[0.,1.,(np.arange(169)+.31)/169,np.linspace(0,.25,61)]);u=(np.arange(109)+.381)*np.pi/(3*109)
 st=Strain(p,t,u,o.radial,o.modes);c,diagnostic=st.solution(o.iterations)
 print(json.dumps(dict(stage='true_normal_chart_solve',**diagnostic)),flush=True)
 co=correction(p,st,c,o.nfit,o.mfit);np.savez(o.out/'position.npz',c=co,x=c,target=p.frozen.identity,parent=p.result['selected_field'])
 al=[0.,1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125];obs={}
 rg=[('true_training',t,u),('staggered',np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)]),np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)]))]
 for name,ts,us in rg:
  stats=[[0.,0.,0.,1e10] for _ in al]
  for start in range(0,len(ts),16):
   t=ts[start:start+16];old=field(p,t,us);dj=eval_delta(co,p.port.length,t,us);g=p.frozen(t)
   for j,alpha in enumerate(al):
    jv={k:v+alpha*dj[k] for k,v in zip(A.K,old)}
    r=B.torus.observe_field(p.port,A.JetView(t,us,jv),None,g,.115)
    v=[r['gram'],max(r['geometry_violations'].values()),r['k'],r['support']]
    stats[j]=[max(a,b) if i<3 else min(a,b) for i,(a,b) in enumerate(zip(stats[j],v))]
  obs[name]=stats;print(json.dumps(dict(stage='actual_added_position_sweep',grid=name,rows=list(zip(al,stats)))),flush=True)
 receipt=dict(target=p.frozen.identity,parent=p.result['selected_field'],position=A.sha(o.out/'position.npz'),coef=D.arrsha(co),source=A.sha(Path(__file__)),sampling=rg[0][0],alphas=al,rows=obs,diagnostic=diagnostic)
 (o.out/'result.json').write_text(json.dumps(receipt)+'\n')
if __name__=='__main__':main()
