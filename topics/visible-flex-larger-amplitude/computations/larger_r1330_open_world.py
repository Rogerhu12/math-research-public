"""Open-time co-design for the authenticated R1330 core with exact end jets on each shoulder.
The material chart is P(t,u)=(v,q); the target phase coordinate is q-tau.
"""
from pathlib import Path
import numpy as np,argparse,json
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.interpolate import BSpline
from larger_r1330_cartesian_basis import SurfaceBasis,v
class Odd(SurfaceBasis):
 def tables(self,t,u):
  r,aa=super().tables(t,u);ang=[]
  for k in range(3):
   fr=2*np.arange(self.modes)+(k!=0);tr=np.cos if k==1 else np.sin
   ang.append([tr(u[:,None]*fr+np.pi*d/2)*fr**d for d in range(3)])
  return r,ang
class Open:
 def __init__(self,fn,J,ref,M,hm,T,skip,qs,pre=False,fixed_metric_joins=False):
  d=np.load(fn);self.t=t=d['t'][::skip];self.u=u=d['u'][::qs];self.P=d['P'][::skip,::qs];self.W=d['W'][::skip,::qs];self.X=d['X'][:,::skip,::qs];self.b=SurfaceBasis(J,ref);self.o=Odd(J,ref);self.nx=self.b.size
  knots=np.r_[np.zeros(3),np.linspace(0,1,M),np.ones(3)];bs=BSpline(knots,np.eye(len(knots)-4)[:,3 if fixed_metric_joins else 0:-3],3);self.vc=bs(self.P[...,0].ravel());self.h=q=self.P[...,1].ravel();self.ii,self.jj=np.indices((len(t),len(u))).reshape(2,-1);self.n=len(q);self.ms=hm;self.hs=np.linspace(-np.pi/4,np.pi/4,T);self.c=[]
  for k in self.hs:
   ca=sparse.hstack([sparse.csr_matrix(self.vc*np.cos(2*i*(q-k))[:,None]) for i in range(hm+1)],format='csr');ss=sparse.hstack([sparse.csr_matrix(self.vc*np.sin(2*i*(q-k))[:,None]) for i in range(1,hm+1)],format='csr');self.c.append((ca,ss))
  self.ng=self.c[0][0].shape[1];self.nf=self.c[0][1].shape[1];self.size=3*self.nx+2*self.ng+self.nf;self.fixed=pre
  if pre:self.sh=[bf.cardinal(t,u,self.ii,self.jj) for bf in (self.b,self.o)]
 def states(self,p):
  A,B,C,E,F,G=np.split(p,[self.nx,2*self.nx,3*self.nx,3*self.nx+self.ng,3*self.nx+self.ng+self.nf]);Z0=self.X+self.b.jets(self.t,self.u,A);Y0=self.b.jets(self.t,self.u,B);Y1=self.o.jets(self.t,self.u,C)
  for i,(h,(ca,ss)) in enumerate(zip(self.hs,self.c)):
   v0=np.cos(2*h)-1;v1=np.sin(2*h)
   yield i,Z0+v0*Y0+v1*Y1,1+ca@E,ss@F,1+ca@G,v0,v1
 def evaluate(self,p,jac=False,weight=None,geom=(.05,1.5,3.890,1.2850),mode=None):
  parts=[];allJ=[];errs=[];Cs=[];Ds=[];rat=[];Karm,Rarm,KK,Rmax=geom;info=-1;N=self.n;i,j=self.ii,self.jj
  for it,X,e,f,h,ce,si in self.states(p):
   Z=X[:,i,j];W=self.W[i,j];ca,ss=self.c[it];ze=sparse.csr_matrix(ca.shape);zf=sparse.csr_matrix(ss.shape);I,B,_,_=v.local_matrices(Z,W);a,b,d=I[:,0,0]-e,I[:,0,1]-f,I[:,1,1]-h;det=e*h-f*f;tr=(h*a-2*f*b+e*d)/det;er=.5*abs(tr)+np.sqrt(np.maximum(0,tr*tr/4-(a*d-b*b)/det));errs.append(er)
   if er.max()>info:info=er.max();ic=int(np.argmax(er));loc=[float(self.hs[it]),float(self.t[i[ic]]),float(self.u[j[ic]])]
   w=np.ones(N) if weight is None else weight[it];cl=np.linalg.inv(np.linalg.cholesky(I));k,ev=np.linalg.eigh(cl@B@cl.swapaxes(-1,-2));vv=cl.swapaxes(-1,-2)@ev;radius=np.linalg.norm(Z[0],axis=-1);Cs.append(np.max(abs(k)));Ds.append(2*radius.max());rat.append((min(e.min(),h.min()),max(e.max(),h.max())))
   rows=[a*w,b*w*np.sqrt(2),d*w,Karm*np.maximum(0,abs(k[:,0])-KK),Karm*np.maximum(0,abs(k[:,1])-KK),Rarm*np.maximum(0,radius-Rmax)];parts.extend(rows)
   if jac:
    J0=[];J1=[]
    for sh in self.sh:
     _,_,DI,DB,DR=v.jacobian(Z,W,sh);J=[ DI[0].multiply(w[:,None]),DI[1].multiply((w*np.sqrt(2))[:,None]),DI[2].multiply(w[:,None]) ]
     for o in range(2):
      kv=k[:,o];x,y=vv[:,0,o],vv[:,1,o];mat=sum((g-f.multiply(kv[:,None])).multiply(s[:,None]) for g,f,s in zip(DB,DI,(x*x,2*x*y,y*y)));J.append(mat.multiply((Karm*np.sign(kv)*(abs(kv)>KK))[:,None]))
     J.append(DR.multiply((Rarm*(radius>Rmax)/(2*radius))[:,None]));(J0 if sh is self.sh[0] else J1).extend(J)
    met=[(-ca.multiply(w[:,None]),zf,ze),(ze,-ss.multiply((w*np.sqrt(2))[:,None]),ze),(ze,zf,-ca.multiply(w[:,None]))]+[(ze,zf,ze)]*3
    allJ.extend(sparse.hstack((u,ce*u,si*v1,*gs),format='csr') for u,v1,gs in zip(J0,J1,met))
  err=np.stack(errs);report=dict(peak=float(np.max(err)),rms=float(np.mean(err*err)**.5),D0=float(max(Ds[0],Ds[-1])),Dmax=float(max(Ds)),Cmax=float(max(Cs)),CD0=float(max(Cs)*max(Ds[0],Ds[-1])),location=loc,metric_limits=[float(np.min(rat)),float(np.max(rat))])
  return np.concatenate(parts),report,err,(sparse.vstack(allJ,format='csr') if jac else None)
def main():
 pp=argparse.ArgumentParser();pp.add_argument('grid');pp.add_argument('--test');pp.add_argument('--modes',type=int,default=5);pp.add_argument('--ref',type=int,default=0);pp.add_argument('--metric',type=int,default=20);pp.add_argument('--harm',type=int,default=3);pp.add_argument('--T',type=int,default=5);pp.add_argument('--ts',type=int,default=5);pp.add_argument('--us',type=int,default=3);pp.add_argument('--steps',type=int,default=10);pp.add_argument('--kw',type=float,default=.1);pp.add_argument('--rw',type=float,default=2);pp.add_argument('--KK',type=float,default=3.890);pp.add_argument('--RR',type=float,default=1.2855);pp.add_argument('--alpha',type=float,default=3);pp.add_argument('--prior');pp.add_argument('--out',default='open_state.npz');pp.add_argument('--auditT',type=int,default=9);pp.add_argument('--auditS',type=int,default=2);a=pp.parse_args();ar=(a.modes,a.ref,a.metric,a.harm);g=Open(a.grid,*ar,a.T,a.ts,a.us,True);h=Open(a.test or a.grid,*ar,a.auditT,a.auditS,1);p=np.load(a.prior)['controls'].copy() if a.prior else np.zeros(g.size);go=(a.kw,a.rw,a.KK,a.RR);rows=[];lm=.003
 def save(r):np.savez_compressed(a.out,controls=p,design=ar,audit=json.dumps(rows))
 print('base',h.evaluate(p)[1],flush=True)
 for it in range(a.steps):
  _,r,er,_=g.evaluate(p);w=np.sqrt(.10+(er/max(1e-8,er.max()))**a.alpha);r,_,_,J=g.evaluate(p,True,w,go);loss=r@r;H=(J.T@J).tocsc();diag=np.maximum(.0008,H.diagonal());rhs=J.T@r
  for attempt in range(10):
   change=spsolve(H+sparse.diags(lm*diag),rhs);y=p-change;rr=g.evaluate(y,False,w,go)[0];v0=rr@rr
   if v0<loss:p=y;lm=max(1e-7,lm*.65);break
   lm*=3.2
  met=h.evaluate(p,False,None,go)[1];print(it,lm,met,flush=True);rows.append(met);save(met)
if __name__=='__main__':main()
