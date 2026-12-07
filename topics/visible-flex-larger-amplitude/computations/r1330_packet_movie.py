"""R1330 packet experiment with a common angular-dependent material metric.

Reconstruct the actual signed Cartesian/material jets from the two pinned
R1330 packets. Optimizers start from zero world and metric controls. Scalar
values in control files are outputs of the current run. Mesh-point maxima
and phase checks are sampled diagnostics; they do not certify the full tube.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline, CubicSpline
from scipy.optimize import linprog
from r1330_packet_points import Points

def angular(q,J,der,even0,even1):
 v=q*(2*J/np.pi);lo=np.floor(v).astype(int);rows=[];cols=[];data=[];start=0 if even0 else 1;end=J+1 if even1 else J
 for ii in (-1,0,1,2):
  k=lo+ii;x=v-k;b=abs(x)
  if der==0:w=np.where(b<=1,2/3-b*b+b**3/2,np.maximum(0,2-b)**3/6)
  elif der==1:w=np.where(b<=1,(-2*b+1.5*b*b)*np.sign(x),-.5*np.maximum(0,2-b)**2*np.sign(x))*2*J/np.pi
  else:w=np.where(b<=1,-2+3*b,np.maximum(0,2-b))*(2*J/np.pi)**2
  j=np.where(k<0,-k,np.where(k>J,2*J-k,k));sg=np.where(k<0,1 if even0 else -1,np.where(k>J,1 if even1 else -1,1));ok=(j>=start)&(j<end);rows.extend(np.flatnonzero(ok));cols.extend(j[ok]-start);data.extend(sg[ok]*w[ok])
 M=sparse.csr_matrix((data,(rows,cols)),shape=(len(q),end-start));M.eliminate_zeros();return M


def fold_world(tab,j):
 n=tab.shape[1]-1
 z=np.mod(j,4*n)
 quadrant=z//n
 k=z%n
 k=np.where(quadrant%2,n-k,k)
 signs=np.array([[1,1,1],[1,1,-1],[1,-1,-1],[1,-1,1]])[quadrant]
 y=tab[:,k]*signs[None,:,None,:]
 y[:,:,[2,4],:]*=np.where(quadrant%2,-1,1)[None,:,None,None]
 return y

def metric(t,q):
 return np.stack(((t*t).sum(1),(t*q).sum(1),(t*q).sum(1),(q*q).sum(1)),axis=1).reshape(-1,2,2)

def spectra(B,G):
 L=np.linalg.inv(np.linalg.cholesky(G))
 eig,Z=np.linalg.eigh(L@B@L.swapaxes(1,2))
 return eig,L.swapaxes(1,2)@Z

def cap_rad(kn,style):
 I=np.eye(len(kn)-4);ids=np.arange(len(I)-3)
 if style=='odd':
  use=np.r_[1,ids[3:]];C=I[:,use];C[2,0]=1+kn[5]/kn[4]
 elif style=='free_even':
  use=np.r_[0,ids[2:]];C=I[:,use];C[1,0]=1
 else:use=ids[2:];C=I[:,use]
 return BSpline(kn,C,3),use

class Movie:
 def __init__(self,fn,nr,J,nt,Jg,stride=1):
  z=np.load(fn);self.tab=z['X'];self.v=z['v'];self.full=z['q'];self.n=len(self.full)-1;self.ids=np.unique(np.r_[np.arange(0,self.n+1,stride),self.n]);self.q=self.full[self.ids];self.nq=len(self.q);self.nv=len(self.v);self.m=self.nq*self.nv;self.A,self.R=[np.repeat(z['AR'][:,0,j],self.nq) for j in (0,1)]
  marks=[0,.002,.005,.01,.019,.034,.06,.09,.13,.18,.24,.31,.4,.49,.6,.72,.83,.92,.971,.994,.998];b=np.interp(np.linspace(0,1,nr),np.linspace(0,1,len(marks)),marks);self.kn=np.r_[np.zeros(3),b,np.full(3,b[-1])];self.nt=nt;self.groups=[];self.sz=[];self.sc=[];self.J=J
  old={}
  def group(style,e0,e1,J,full):
   key=(style,e0,e1,J,full)
   if key not in old:
    sp,ind=cap_rad(self.kn,style);v=np.clip(self.v,0,b[-1]);pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)) if full else ((0,0),);C=[]
    for i,j in pairs:
     rad=sparse.csr_matrix(sp(v,i)*(self.v<=b[-1])[:,None]);a=angular(self.q,J,j,e0,e1);C.append(sparse.kron(rad,a,format='csr').multiply((1/(self.A**i*self.R**j))[:,None]).tocsr())
    width=(self.kn[ind+4]-self.kn[ind])/4;scale=np.repeat(np.clip(width/.04,.025,1) if full else np.ones_like(width)*3.5,C[0].shape[1]//len(width));old[key]=(C,scale)
   C,sc=old[key];self.groups.append(C);self.sz.append(C[0].shape[1]);self.sc.extend(sc)
  for l in range(nt):
   parity=((True,True),(False,True),(True,False)) if not l%2 else ((False,False),(True,False),(False,True))
   for k,(e0,e1) in enumerate(parity):group('odd' if k==0 else 'even',e0,e1,J,True)
  for style,even in (('free_even',True),('odd',False),('even',True)):group(style,even,even,Jg,False)
  self.nvar=sum(self.sz);self.sc=np.asarray(self.sc);self.off=np.cumsum(self.sz)[:-1]
 def hdata(self,ix):
  u=2*float(ix)/self.n;z=2*u/(1+u*u);return np.polynomial.chebyshev.chebvander(z,self.nt-1).ravel()
 def state(self,p,ix,need=False):
  parts=np.split(p,self.off);Tz=[np.stack([G[a]@w for a in range(6)],axis=1) for G,w in zip(self.groups[:3*self.nt],parts)];fields=np.stack(Tz).reshape(self.nt,3,self.m,6).transpose(0,2,3,1);tensors=[G[0]@x for G,x in zip(self.groups[-3:],parts[-3:])];M=np.stack((1+tensors[0],tensors[1],tensors[1],1+tensors[2]),axis=1).reshape(-1,2,2)+getattr(self,'fixed_metric_shift',0);ans=[];E=[];r=[];kmax=[];loc=[];minSPD=np.linalg.eigvalsh(M)[:,0].min()
  for h in ix:
   t=self.hdata(h);U=np.einsum('l,lmjk->mjk',t,fields);X0=fold_world(self.tab,self.ids+h).reshape(-1,6,3).copy()
   if getattr(self,'align',0):
    a=-h*np.pi/(2*self.n)*self.align;c,si=np.cos(a),np.sin(a);y,z=X0[:,:,1].copy(),X0[:,:,2].copy();X0[:,:,1]=c*y-si*z;X0[:,:,2]=si*y+c*z
   for a,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):X0[:,a]/=(self.A**i*self.R**j)[:,None]
   Y=X0+U;x,ds,dq=Y[:,0],Y[:,1],Y[:,2];F=np.stack((ds,dq),axis=2);G=metric(ds,dq);N=np.cross(ds,dq);N/=np.linalg.norm(N,axis=1)[:,None];H=Y[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pi,pabi->pab',N,H);K,W=spectra(B,G);err,V=spectra(G-M,M);e=abs(err).max(1);rad=np.linalg.norm(x,axis=1);i=e.argmax();loc.append((h,float(self.v[i//self.nq]),float(self.q[i%self.nq])));E.append(e);r.append(rad.max());kmax.append(abs(K).max())
   if need:ans.append(dict(h=h,t=t,x=x,F=F,G=G,N=N,H=H,K=K,W=W,err=err,V=V,e=e,r=rad))
  hi=np.argmax([a.max() for a in E]);C=float(max(kmax));D=float(2*max(r));rr=dict(peak=float(E[hi].max()),rms=float(np.mean(np.array(E)**2)**.5),C=C,D=D,CD=C*D,minSPD=float(minSPD),where=loc[hi]);return rr,ans
 def selected(self,score,num,nv=7,nq=5):
  ids=[np.argpartition(score,-min(num,len(score)))[-min(num,len(score)):]];M=score.reshape(self.nv,self.nq)
  for a in np.array_split(np.arange(self.nv),nv):
   for b in np.array_split(np.arange(self.nq),nq):
    i,j=np.unravel_index(M[np.ix_(a,b)].argmax(),(len(a),len(b)));ids.append([a[i]*self.nq+b[j]])
  return np.unique(np.concatenate(ids))
 def op(self,s,ids,coeff,gcoef):
  out=[]
  for j,G in enumerate(self.groups[:-3]):
   k=j%3;mu=s['t'][j//3];out.append(sum(G[a][ids].multiply((mu*u[:,k])[:,None]) for a,u in coeff.items()))
  for i,G in enumerate(self.groups[-3:]):out.append(G[0][ids].multiply(gcoef[i][:,None]) if gcoef is not None else sparse.csr_matrix((len(ids),G[0].shape[1])))
  return sparse.hstack(out,format='csr')
 def step(self,p,ix,trust,dhat,cut,history):
  obs,S=self.state(p,ix,True);size=self.sc*trust;n=len(p);peak=obs['peak'];r0=obs['D']/2;c0=dhat/(2*r0);dr=.0004;Rows=[];rhs=[];fresh=[]
  def add(J,rhs1,y=0,rd=0):
   m=J.shape[0];Rows.append(sparse.hstack((J.multiply(size[None,:]),sparse.csr_matrix(np.broadcast_to(y,(m,))[:,None]),sparse.csr_matrix(np.broadcast_to(rd,(m,))[:,None])),format='csr'));rhs.append(np.broadcast_to(rhs1,(m,)))
  for j,s in enumerate(S):
   keep=self.selected(s['e'],cut);keep=np.union1d(keep,history[j][0]) if history else keep;hs=[keep]
   for a in (0,1):
    w=s['V'][keep,:,a];v=s['err'][keep,a];u,f=w.T;Fw=(s['F'][keep]@w[...,None])[...,0];op=self.op(s,keep,{1:2*Fw*u[:,None],2:2*Fw*f[:,None]},[-(1+v)*u*u,-(1+v)*2*u*f,-(1+v)*f*f]);add(op/peak,-v/peak,-1);add(-op/peak,v/peak,-1)
   for a in (0,1):
    k=s['K'][:,a];ii=self.selected(abs(k),max(20,cut//2),5,4);ii=np.union1d(ii,history[j][1+a]) if history else ii;hs.append(ii);w=s['W'][ii,:,a];u,f=w.T;F=s['F'][ii];Fw=(F@w[...,None])[...,0];Hw=np.einsum('pa,pb,pabi->pi',w,w,s['H'][ii]);tau=np.linalg.solve(s['G'][ii],(F.swapaxes(1,2)@Hw[...,None]))[...,0];N=s['N'][ii];K=k[ii,None]
    C={1:-N*tau[:,0,None]-2*K*Fw*u[:,None],2:-N*tau[:,1,None]-2*K*Fw*f[:,None],3:N*(u*u)[:,None],4:N*(2*u*f)[:,None],5:N*(f*f)[:,None]};op=self.op(s,ii,C,None);add(op,c0-k[ii],rd=c0/r0*dr);add(-op,c0+k[ii],rd=c0/r0*dr)
   ii=self.selected(s['r'],20,3,2);ii=np.union1d(ii,history[j][3]) if history else ii;hs.append(ii);op=self.op(s,ii,{0:s['x'][ii]/s['r'][ii,None]},None);add(op,r0-s['r'][ii],rd=-dr);fresh.append(hs)
  A=sparse.vstack(Rows,format='csr');I=sparse.eye(n,format='csr');P=sparse.csr_matrix((n,2));AA=sparse.vstack((sparse.hstack((A,sparse.csr_matrix((A.shape[0],n)))),sparse.hstack((I,P,-I)),sparse.hstack((-I,P,-I))),format='csr');bb=np.r_[*rhs,np.zeros(2*n)]
  res=linprog(np.r_[np.zeros(n),1,0,np.full(n,.1/n)],A_ub=AA,b_ub=bb,bounds=[(-1,1)]*n+[(0,1.5),(-1,1)]+[(0,1)]*n,method='highs-ds',options={'threads':1,'parallel':False,'time_limit':65})
  if not res.success:print('LP',res.message,flush=True);return None
  dp=size*res.x[:n];_,nextS=self.state(p+dp,ix,True);more=[[self.selected(s['e'],cut),self.selected(abs(s['K'][:,0]),35),self.selected(abs(s['K'][:,1]),35),self.selected(s['r'],24)] for s in nextS]
  return dp,more,res.x[n]*peak

class Static(Movie):
 def __init__(self,fn,nr,J,_nt=1,_jg=1,stride=1):
  super().__init__(fn,nr,J,1,1,stride);self.sc=list(self.sc[:sum(self.sz[:-3])]);self.sz=self.sz[:-3];self.groups=self.groups[:-3]
  for j,style in enumerate(('free_even','odd','even')):
   sp,ind=cap_rad(self.kn,style);v=np.clip(self.v,0,self.kn[-1]);rad=sparse.csr_matrix(sp(v)*(self.v<=self.kn[-1])[:,None]);mat=sparse.kron(rad,np.ones((self.nq,1)),format='csr') if j!=1 else sparse.csr_matrix((self.m,0));self.groups.append([mat]);self.sz.append(mat.shape[1]);self.sc.extend([4.0]*mat.shape[1])
  self.nvar=sum(self.sz);self.sc=np.array(self.sc);self.off=np.cumsum(self.sz)[:-1]
class Union:
 step=Movie.step
 def __init__(self,solvers):
  self.solvers=solvers;self.off=np.r_[0,np.cumsum([s.m for s in solvers])];self.sc=solvers[0].sc;self.nvar=len(self.sc);self.m=self.off[-1]
 def state(self,p,ix,need=False):
  ref=self.solvers[0].n; phases=[[int(round(h*g.n/ref)) for h in ix] for g in self.solvers]
  if any(any(abs(j-h*g.n/ref)>1e-10 for j,h in zip(js,ix)) for g,js in zip(self.solvers,phases)):raise ValueError('time phases must exactly align on all training grids')
  res=[g.state(p,js,need) for g,js in zip(self.solvers,phases)];obs=[x[0] for x in res];i=np.argmax([x['peak'] for x in obs]);r=obs[i].copy();r['rms']=float((sum(x['rms']**2*g.m for x,g in zip(obs,self.solvers))/self.m)**.5);r['D']=max(x['D'] for x in obs);r['C']=max(x['C'] for x in obs);r['CD']=r['C']*r['D'];r['grid']=int(i);out=[]
  if need:
   for j,h in enumerate(ix):
    v=[x[1][j] for x in res];out.append({k:(v[0][k] if k in ('t','h') else np.concatenate([a[k] for a in v])) for k in v[0]})
  return r,out
 def selected(self,e,num,nv=7,nq=5):
  return np.concatenate([g.selected(e[a:b],num,nv,nq)+a for g,a,b in zip(self.solvers,self.off[:-1],self.off[1:])])
 def op(self,s,ids,c,gc):
  out=[];order=[]
  for g,a,b in zip(self.solvers,self.off[:-1],self.off[1:]):
   sel=np.flatnonzero((ids>=a)&(ids<b))
   if len(sel):
    order.extend(sel);out.append(g.op(s,ids[sel]-a,{k:x[sel] for k,x in c.items()},None if gc is None else [x[sel] for x in gc]))
  return sparse.vstack(out,format='csr')[np.argsort(order)]
def install(g,fn,src,factor):
 d=np.load(src);o=json.loads(str(d['options']));sp=Static(fn,o['nr'],o['J']);parts=np.split(d['p']*factor,sp.off);A,R=sp.A,sp.R
 for k in range(3):
  for j,(i,l) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):g.tab[:,:,j,k]+=((sp.groups[k][j]@parts[k])*A**i*R**l).reshape(sp.nv,sp.nq)
 a,b,c=[(sp.groups[k+3][0]@parts[k+3]).reshape(sp.nv,sp.nq)[:,g.ids].ravel() for k in (0,1,2)];g.fixed_metric_shift=np.stack((a,b,b,c),axis=1).reshape(-1,2,2)
def guess(seed,v,q):
 P,t,u=seed;rows=[]
 for i,p in enumerate(P):
  h=p[:,1];l=h>1e-9;r=h<np.pi/2-1e-9;H=np.r_[-h[l][::-1],h,(np.pi-h[r])[::-1]];U=np.r_[-u[l][::-1],u,(np.pi-u[r])[::-1]];V=np.r_[p[l,0][::-1],p[:,0],p[r,0][::-1]];rows.append(CubicSpline(H,np.stack((V,U),axis=1))(q))
 rows=np.stack(rows);off=[]
 for j in range(len(q)):
  V,U=rows[:,j].T;ok=np.r_[True,np.diff(V)>1e-13];assert np.diff(V).min()>-1e-10;off.append(CubicSpline(V[ok],np.stack((t[ok],U[ok]),axis=1))(v))
 s=np.stack(off,axis=1);return np.clip(s[...,0],0,1),np.clip(s[...,1],0,np.pi/2)
def canonical(X,P):
 J=P[...,1:3,:].swapaxes(-1,-2);B=np.linalg.inv(J);V=np.swapaxes(X[...,1:3,:],-1,-2)@B;rx=X[...,0,:];H=X[...,[3,4,4,5],:].reshape(rx.shape[:-1]+(2,2,3));Hp=P[...,[3,4,4,5],:].reshape(rx.shape[:-1]+(2,2,2));U=H-np.einsum('...ki,...abi->...abk',V,Hp);h=np.einsum('...ai,...abk,...bj->...ijk',B,U,B);return np.stack((rx,V[...,0],V[...,1],h[...,0,0,:],h[...,0,1,:],h[...,1,1,:]),axis=-2)

BODY = "d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1"
MATERIAL = "03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e"
def diagnostic_grid(pp,seed,folder,name,spec):
 n,nq,nr,offset=spec
 marks=np.array([0,.002,.005,.01,.019,.034,.06,.09,.13,.18,.24,.31,.4,.49,.6,.72,.83,.92,.971,.994,.998])
 kn=np.interp(np.linspace(0,1,nr),np.linspace(0,1,len(marks)),marks)
 fractions=(.12,.36,.65,.89) if offset else (0,.24,.53,.81,1)
 v=np.unique(np.r_[0,(np.arange(n)+offset)/(n if offset else n-1),1.,np.concatenate([kn[:-1]+s*np.diff(kn) for s in fractions]),.995,.9965,.9971,.998])
 v=v[np.r_[True,np.diff(v)>1e-10]];q=np.linspace(0,np.pi/2,nq);t,u=guess(seed,v,q);xs=[];rs=[];err=0.
 for j in range(0,len(v),13):
  sl=slice(j,j+13);goal=np.stack(np.broadcast_arrays(v[sl,None],q[None,:]),axis=-1)
  for i in range(9):
   P=pp(t[sl],u[sl],world=False,profile=False)[1];difference=P[...,0,:]-goal
   if abs(difference).max()<7e-13:break
   slope=P[...,1:3,:].swapaxes(-1,-2);step=np.linalg.solve(slope,difference[...,None])[...,0];t[sl]=np.clip(t[sl]-step[...,0],0,1);u[sl]=np.clip(u[sl]-step[...,1],0,np.pi/2)
  X,P,R=pp(t[sl],u[sl]);local=float(abs(P[...,0,:]-goal).max());err=max(err,local)
  if local>5e-11:raise ArithmeticError(('inverse material point',name,j,local))
  xs.append(canonical(X,P));rs.append(R)
 out=folder/(name+'.npz');np.savez_compressed(out,v=v,q=q,X=np.concatenate(xs),AR=np.concatenate(rs),t=t,u=u)
 print('canonical',name,len(v),len(q),err,flush=True)
 return out
def train(g,p,ix,steps,trust,cut,cd,out,settings):
 history=[];log=[]
 for j in range(steps):
  base=g.state(p,ix)[0];past=[[np.unique(np.concatenate([s[z][k] for s in history])) for k in range(4)] for z in range(len(ix))] if history else None
  proposal=g.step(p,ix,trust,max(cd,base['CD']+2e-6),cut,past)
  if proposal is None:log.append({'step':j,'status':'no feasible step'});print(log[-1],flush=True);break
  dp,newcuts,target=proposal;history=(history+[newcuts])[-3:];best=(float('inf'),0,base)
  for frac in (1,.68,.42,.25,.15,.09,.05,.025,.012,.006,.002,0):
   row=g.state(p+frac*dp,ix)[0];loss=row['peak']+.04*row['rms']+.12*max(0,row['CD']-max(cd,base['CD']))
   if loss<best[0]:best=(loss,frac,row)
  _,frac,row=best;p+=frac*dp
  log.append({'step':j,'fraction':frac,'linear_peak':target,'measure':row});print(out.stem,j,frac,target,row,flush=True)
  np.savez_compressed(out,p=p,options=json.dumps(settings),measurement=json.dumps(log,default=lambda x:x.item()))
 if not out.exists():np.savez_compressed(out,p=p,options=json.dumps(settings),measurement='[]')
 return p
def positive_radius_certificate(s,p):
 parts=np.split(p,s.off);bounds=[]
 for j in (-3,-2,-1):
  co=parts[j];bounds.append(float(abs(co).max(initial=0)))
 # Odd radial shear has the first nonzero control tied to its neighbor.
 if len(parts[-2]):bounds[1]*=1+s.kn[5]/s.kn[4]
 return 1-max(bounds[0],bounds[2])-bounds[1]
def main():
 a=argparse.ArgumentParser();a.add_argument('body');a.add_argument('material');a.add_argument('library');a.add_argument('work');a.add_argument('--smoke',action='store_true');a.add_argument('--static-steps',type=int,default=9);a.add_argument('--movie-steps',type=int,default=9);a.add_argument('--cut',type=int,default=55);a.add_argument('--time-phases',type=int,default=9);o=a.parse_args()
 for f,sha in ((o.body,BODY),(o.material,MATERIAL)):
  if hashlib.sha256(Path(f).read_bytes()).hexdigest()!=sha:raise ValueError(('packet SHA256',f))
 folder=Path(o.work);folder.mkdir(parents=True,exist_ok=True);pp=Points(o.library,o.body,o.material)
 t=np.unique(np.r_[np.linspace(0,1,259),.992,.995,.9965,.9971,.998]);u=np.linspace(0,np.pi/2,65)
 P=pp(t[:,None],u[None,:],world=False,profile=False)[1][...,0,:];seed=(P,t,u)
 specs=([(13,17,7,0),(19,33,9,.411),(23,49,9,.673),(27,65,11,.271)] if o.smoke else [(49,49,19,0),(101,97,23,.411),(149,145,25,.673),(191,193,26,.271)])
 paths=[diagnostic_grid(pp,seed,folder,name,spec) for name,spec in zip(('train-a','train-b','validation','independent'),specs)]
 train_files=paths[:2];valid=paths[2];hold=paths[3];report={};s_nr,sJ=(9,5) if o.smoke else (16,12)
 stationary=[Static(f,s_nr,sJ) for f in train_files];sg=Union(stationary);p=np.zeros(sg.nvar);st_file=folder/'static-controls.npz';sp=train(sg,p,[0],o.static_steps,.00016,o.cut,9.99955,st_file,dict(nr=s_nr,J=sJ))
 guard=Static(valid,s_nr,sJ);options=[]
 for f in (1,.75,.5,.25,0):
  b=sg.state(f*sp,[0])[0];v=guard.state(f*sp,[0])[0];loss=max(b['peak'],v['peak'])+.07*max(0,max(b['CD'],v['CD'])-9.99965);options.append((loss,f,b,v))
 _,ratio,trainrow,valrow=min(options,key=lambda x:x[0]);report['stationary']={'ratio':ratio,'training':trainrow,'validation':valrow,'unused_grid':Static(hold,s_nr,sJ).state(ratio*sp,[0])[0]}
 print('stationary selection',report['stationary'],flush=True)
 del guard,sg,stationary
 nr,J,nt,Jg=(8,4,3,4) if o.smoke else (12,7,3,7)
 def new(f):
  g=Movie(f,nr,J,nt,Jg);g.align=1.;install(g,f,st_file,ratio);return g
 models=[new(f) for f in train_files];mg=Union(models);phase=np.rint(np.linspace(-models[0].n/2,models[0].n/2,o.time_phases)).astype(int);phase=np.unique(phase).tolist()
 options=dict(nr=nr,J=J,Jg=Jg,nt=nt,align=1.,static_ratio=ratio);ctl=folder/'movie-controls.npz';p=train(mg,np.zeros(mg.nvar),phase,o.movie_steps,.00008,o.cut,9.99965,ctl,options)
 del models,mg
 for name,f in zip(('train_a','train_b','validation','independent'),paths):
  g=new(f);ix=np.rint(np.linspace(-g.n/2,g.n/2,17 if o.smoke else 49)).astype(int).tolist();ix=list(dict.fromkeys(ix));initial=g.state(p*0,ix)[0];actual=g.state(p,ix)[0];base_spd=positive_radius_certificate(Static(f,s_nr,sJ),ratio*sp);dynamic_spd=positive_radius_certificate(g,p)
  report[name]={'phases':len(ix),'initial':initial,'actual':actual,'global_material_multiplier_lower':base_spd+dynamic_spd-1};print(name,report[name],flush=True)
 (folder/'observations.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
if __name__=='__main__':main()
