"""Direct contact pressure from physical placements at all seventeen positions.
A common metric is re-priced after every step. All tests here use sampled sites.
"""
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
    sp, Sheet, Dual, normop, factor, whiten, create, one_apply, quad, err,
    memory, polar_rows, dot, cross, center_field, flip_e, pencil)
import sys,json,hashlib,time,gc
import numpy as np
from pathlib import Path
from scipy.optimize import minimize
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)
def gap(X):return X[0,0,0,0]-X[0,1,0,-1]
def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites


class Cart:
 def __init__(self,D,grid,fit,center):
  self.N=D.N;self.X=D.Y[-1];self.shape=D.test.geometry
  self.mult=create(self.N,self.X);self.sparse=fit
  self.np=2 if center else 3
  self.pol=polar_rows(self.N)[...,:self.np]
  S=D.test;codes=S.ids;S.ids=[18 if center else 0]
  self.maps=S.basis(grid,fit)[0];S.ids=codes
  self.n=(self.maps[0][0] if fit else self.maps[0][0][2]).shape[1]+self.np
  if not fit:return
  M=self.maps
  n=M[0][0].shape[0]
  self.reg=sp.eye(self.n,format='csr')*1.e-9
  for j,block in enumerate(M):
   for i,A in enumerate(block):
    q=sp.csr_matrix(self.pol[j].reshape(n,self.np)) if i==2 else sp.csr_matrix((n,self.np))
    block[i]=sp.hstack([A,q],format='csr')
    self.reg+=[.0001,1.,1.,.000025,.00005,.000025][j]*(block[i].T@block[i])
  self.mark=M[0][0][0]-M[0][1][len(self.N.phi)-1]
 def apply(self,x):
  if self.sparse:return one_apply(self.maps,x,self.shape)
  G=one_apply(self.maps,x[:-self.np],self.shape)
  G[:,2]+=self.pol@x[-self.np:]
  return G

class Family:
 def __init__(self,cfg,source,sites,az,off,grid,fit):
  parent,history,ancient,all_sites=source
  st=dict(sites=sites,az=az,off=np.arange(off)/off)
  if az<0:
   from fractions import Fraction
   numbers=sorted(set([grid['angular']]+[g['angular'] for g,x in history]+([-az] if az<-1 else [])))
   nodes=sorted(set(Fraction(i,m) for m in numbers for i in range(m+1)))
   st['angles']=np.array([float(x)*np.pi/2 for x in nodes]);st['az']=len(nodes)-1
  self.test=Sheet(cfg,parent,grid,st,history,False)
  self.N=N=self.test.N
  R0=polar_rows(N)
  offset=0
  for k,body in enumerate(self.test.base):
   r=2 if k==0 else 3
   body[:,2]+=R0[:,:,:,:r]@ancient[offset:offset+r]
   offset+=r
  assert offset==len(ancient)
  self.Y=self.test.base[1:]+self.test.base[:1]
  self.ids=cfg['ids'][1:]+cfg['ids'][:1]
  assert self.ids[0]==0 and self.ids[-1]==18
  G=Cart(self,grid,fit,False);C=Cart(self,grid,fit,True)
  self.G=[G]*(len(self.Y)-1)+[C]
  self.mult=G.mult
  self.R=cfg['R']
  self.split=np.cumsum([0]+[g.n for g in self.G])
  self.block=lambda x:np.split(x,self.split[1:-1])
  self.all=lambda x:[g.apply(z) for g,z in zip(self.G,self.block(x))]
 def update(self,x):
  for g,q,F in zip(self.G,self.block(x),self.Y):F+=g.apply(q)

def lin(G,X,m,center=False):
 a,b,c=m
 E,F=whiten(X,m)
 n=E.shape[1]*E.shape[2]
 mats=G.maps
 if center:
  perm=np.arange(n).reshape(E.shape[1:])[:,::-1].ravel()
  mats=[None]+[[.5*(z+sign*mats[k][h][perm]) for z,h in zip(mats[k],[1,0,2])]
     for k,sign in [(1,1.),(2,-1.)]]
 def row(u,v):
  return sum(P.multiply(w.ravel()[:,None]) for dd,L in [(1,u),(2,v)] for P,w in zip(mats[dd],L)).tocsr()
 return [row(2*a*E,np.zeros_like(E)),row(np.sqrt(2.)*(a*F+b*E),np.sqrt(2.)*c*E),row(2*b*F,2*c*F)]


def selected(Z,i,rows,cols):
 U,V,_=Z.maps[i][0]
 def sparse4(U,rows):
  q=np.argpartition(-abs(U),3,axis=1)[:,:4][rows]
  return q,U[rows[:,None],q]
 a,w=sparse4(U,rows);b,z=sparse4(V,cols)
 ij=(a[:,:,None]*V.shape[1]+b[:,None,:]).reshape(-1)
 data=(w[:,:,None]*z[:,None,:]).reshape(-1)
 M=sp.csr_matrix((data,ij,np.arange(0,len(data)+1,16)),shape=(len(rows),U.shape[1]*V.shape[1]))
 zero=sp.csr_matrix((len(rows),Z.np))
 out=[]
 for k,(_,_,P) in enumerate(Z.maps[i]):
  polar=sp.csr_matrix(Z.pol[i,rows,cols]) if k==2 else zero
  J=sp.hstack([M@P,polar],format='csr');J.eliminate_zeros();out.append(J)
 return out

def find(work,W,margin,penalty,steps):
 def obj(lam):
  a=work(W.T@lam)
  z=W@a+penalty*lam
  return lam@(.5*z-margin),z-margin
 x=minimize(obj,np.zeros(len(margin)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(margin),
            options=dict(ftol=1.e-12,gtol=1.e-6,maxiter=steps,maxcor=9))
 d=-work(W.T@x.x)
 return d*1.e-6,int(x.nit),np.max(margin+W@d)





def frame(R,X):
 # Values and derivative ingredients for the actual extremal normal curvatures.
 F,T,S,B,C,D=X
 a,b,c=create(None,X)
 U,V=whiten(X,(a,b,c))
 n=cross(V,U);K=-R*n
 A=a*a*dot(B,K)
 L=a*(b*dot(B,K)+c*dot(C,K))
 Z=b*b*dot(B,K)+2*b*c*dot(C,K)+c*c*dot(D,K)
 f=.5*(np.abs(A+Z)+np.hypot(A-Z,2*L))
 return f,(A,L,Z,K,U,V,n,a,b,c)

def focus_rows(R,G,X,guard):
 P,T,S,B,C,D=X
 f,(A,L,Z,K,U,V,n,a,b,c)=frame(R,X)
 I=np.flatnonzero(f>.9939)
 def take(x):return x.reshape((-1,f.size))[:,I]
 def arr(x):return x.ravel()[I]
 h=np.sign(arr(A+Z))
 theta=.5*np.arctan2(arr(2*L),arr(A-Z))+(h<0)*np.pi/2
 x=arr(a)*np.cos(theta)+arr(b)*np.sin(theta);y=arr(c)*np.sin(theta)
 Tdir=x*take(T)+y*take(S)
 Hess=x*x*take(B)+2*x*y*take(C)+y*y*take(D)
 coeff=arr(f)
 dU=R*h*dot(take(U),Hess)
 dV=R*h*dot(take(V),Hess)
 t=(dU*arr(a)+dV*arr(b))*take(n)-2*coeff*x*Tdir
 u=dV*arr(c)*take(n)-2*coeff*y*Tdir
 v=h*take(K)
 J=sum(M.multiply(r[:,None]) for j,q in enumerate([t,u,v*x*x,v*2*x*y,v*y*y],1) for M,r in zip(selected(G,j,*np.unravel_index(I,f.shape)),q)).tocsr()
 J.eliminate_zeros()
 return J,coeff-guard

def radius_rows(G,X,limit):
 F=X[0]
 rho=np.sqrt(dot(F,F))
 I,J=np.where(rho>limit-.00135)
 r=rho[I,J]
 T=sum(M.multiply((z[I,J]/r)[:,None]) for M,z in zip(selected(G,0,I,J),F)).tocsr()
 T.eliminate_zeros()
 return T,r-limit
def caution(D,Y,steps=40):
 errs=[err(*whiten(F,D.mult)) for F in Y]
 c=center_field(errs,steps)
 scale=1.-normop(c).max()
 peaks=np.maximum.reduce([normop(p-c) for p in errs])/scale*1.e6
 f=[frame(D.R,x)[0] for x in Y]
 focal=max(q.max() for q in f)
 rad=np.sqrt(dot(Y[0][0],Y[0][0]))
 v,w=np.unravel_index(peaks.argmax(),peaks.shape)
 return dict(ppm=peaks.max(),focal=focal,radius=rad.max(),gap=gap(Y[0]),
             rms=np.sqrt(np.mean(peaks**2)),seventh=np.mean(peaks**7)**(1./7),at=[D.N.v[v],D.N.phi[w]]),f
def price(D,Y,guard,w,go,steps=35):
 p,f=caution(D,Y,steps)
 flux=np.sqrt(sum(np.sum(np.maximum(0.,a-guard)**2) for a in f))
 r=1.e6*max(0.,p['radius']-1.49341,.89611-p['gap'])
 g=w*max(0.,p['focal']-guard)
 cost=max(p['ppm'],g+go*.67)+.004*w*flux+.4*g+1.5*r+.08*p['seventh']
 return cost,p


def best(E,c,I,J):
 # Search both two-term and genuine four-term stresses. The returned rows
 # are relative ratio derivatives with the current frame held fixed.
 F=np.stack([e[:,I,J] for e in E])
 n=len(I);i=np.arange(n)
 a,b,d=F.transpose(1,0,2)
 h=.5*(a+d);x=.5*(a-d);y=b*np.sqrt(.5)
 g=np.full(n,-1.);p=np.zeros(n,int);q=np.zeros(n,int)
 for k in range(len(F)):
  for l in range(k):
   r=np.abs(h[k]-h[l])+np.hypot(x[k]-x[l],y[k]-y[l])
   seen=r>g
   pos=h[k]>h[l]
   p[seen]=np.where(pos[seen],k,l);q[seen]=np.where(pos[seen],l,k)
   g=np.maximum(g,r)
 angle=np.arctan2(y[p,i]-y[q,i],x[p,i]-x[q,i])
 U=np.stack([p,p,q,q]);O=np.stack([angle]*4);W=np.zeros((4,n))
 W[0]=W[2]=1.
 def values():
  a=1.+h[U,i]+x[U,i]*np.cos(O)+y[U,i]*np.sin(O)
  A=(W[:2]*a[:2]).sum(axis=0)
  B=(W[2:]*a[2:]).sum(axis=0)
  return A,B,(A-B)/(A+B)
 A,B,g=values()
 plus=h.copy();minus=-h
 V=c[:,I,J]
 bx=.5*(V[0]-V[2]);by=V[1]*np.sqrt(.5)
 L=x-bx;K=y-by
 r=np.hypot(L,K)
 R=np.arctan2(K,L)
 jp=np.argpartition(-(plus+r),2,axis=0)[:3]
 jm=np.argpartition(-(minus+r),2,axis=0)[:3]
 for a,b in [(0,1),(1,2),(0,2)]:
  p=jp[[a,b]]
  t=R[p,i]
  A=np.cos(t);B=np.sin(t)
  for u,v in [(0,1),(1,2),(0,2)]:
   q=jm[[u,v]]
   s=R[q,i]+np.pi
   C=np.cos(s);D=np.sin(s)
   ax=A[0]-A[1];ay=B[0]-B[1]
   cx=C[0]-C[1];cy=D[0]-D[1]
   kx=C[1]-A[1];ky=D[1]-B[1]
   det=ax*cy-cx*ay
   safe=np.where(np.abs(det)<1.e-7,1.,det)
   f=(kx*cy-ky*cx)/safe
   z=(kx*ay-ky*ax)/safe
   ok=(np.abs(det)>1.e-7)&(f>1.e-7)&(f<.9999999)&(z>1.e-7)&(z<.9999999)
   if not np.any(ok):continue
   l=np.vstack([p,q]);d=np.vstack([t,s])
   m=np.stack([f,1.-f,z,1.-z])
   val=1.+h[l,i]+x[l,i]*np.cos(d)+y[l,i]*np.sin(d)
   H=(m[:2]*val[:2]).sum(axis=0);T=(m[2:]*val[2:]).sum(axis=0)
   high=(H-T)/np.maximum(H+T,1.e-15)
   take=ok&(high>g+1.e-14)
   U[:,take]=l[:,take];W[:,take]=m[:,take];O[:,take]=d[:,take]
   g[take]=high[take]
 A,B,g=values()
 W[:2]*=2*B/(A+B)**2
 W[2:]*=-2*A/(A+B)**2
 return U,O/2,W,g*1.e6

def witness(D,Y,tau,bins):
 A=[err(*whiten(F,D.mult)) for F in Y]
 c=center_field(A,62)
 E=A+[flip_e(q) for q in A[:-1]]
 half=(A[0].shape[-1]+1)//2
 score=np.maximum.reduce([normop(x-c)[:,:half] for x in E])*1.e6
 a=(D.N.phi[:half]*(4*bins/np.pi)).astype(int)
 starts=np.r_[0,1+np.flatnonzero(a[1:]!=a[:-1])]
 ids=np.broadcast_to(np.arange(half),score.shape)
 high=np.maximum.reduceat(score,starts,axis=1)
 I,Q=np.where(high>tau)
 if not len(I):return sp.csr_matrix((0,D.split[-1])),np.empty(0),[0,0.,0.]
 hold=np.repeat(high,np.diff(np.r_[starts,half]),axis=1)
 J=np.minimum.reduceat(np.where(hold==score,ids,half),starts,axis=1)[I,Q]
 U,O,W,g=best(E,c,I,J)
 nz=g>tau
 stat=[np.count_nonzero(W[1]),float(g.max()),float(score.max())]
 U=U[:,nz];O=O[:,nz];W=W[:,nz];g=g[nz]
 I=I[nz];J=J[nz]
 n=len(A);out=[]
 a,b,c=D.mult
 for k,(X,G) in enumerate(zip(Y,D.G)):
  j,z=np.where((U%n==k)&(np.abs(W)>0.))
  if not len(z):
   out.append(sp.csr_matrix((len(g),G.n)))
   continue
  s=np.where(U[j,z]<n,1.,-1.)
  r=I[z];q=np.where(s<0,X.shape[-1]-1-J[z],J[z])
  u=np.cos(O[j,z]);v=np.sin(O[j,z])
  x=u*a[r,q]+s*v*b[r,q]
  y=s*v*c[r,q]
  L=(x*X[1,:,r,q].T+y*X[2,:,r,q].T)*2*W[j,z]
  M=sum(B.multiply((g*t)[:,None]) for order,g in [(1,x),(2,y)] for B,t in zip(selected(G,order,r,q),L)).tocsr()
  M.eliminate_zeros()
  R=sp.csr_matrix((np.ones(len(z)),(z,np.arange(len(z)))),shape=(len(g),len(z)))
  out.append(R@M)
 return sp.hstack(out,format='csr'),g-tau,stat


def prepare(F,D,Y,guard,w,goal,mu,bins,previous):
 A,d,stat=witness(D,Y,goal,bins)
 W=[];deficit=[];work=[]
 for k,(X,G,Y0,J) in enumerate(zip(Y,D.G,F.Y,F.G)):
  T,z=focus_rows(D.R,G,X,guard)
  T*=w*1.e-6;z*=w
  if not k:
   L,r=radius_rows(G,X,1.49341)
   T=sp.vstack([T,.66*L],format='csr')
   z=np.r_[z,6.6e5*r]
  W.append(T);deficit.append(z)
 B=sp.vstack([A,sp.block_diag(W,format='csr')],format='csr')
 b=np.concatenate([d]+deficit)
 block=B
 if previous:
  block=sp.vstack([B]+[q for q,r in previous],format='csr')
 for k,(X,J) in enumerate(zip(F.Y,F.G)):
  T=block[:,F.split[k]:F.split[k+1]]
  H=sum(B.T@B for B in lin(J,X,F.mult))+mu*J.reg+.031*(T.T@T)
  inv=factor(H)
  if not k:
   m=J.mark.toarray().ravel()
   a=inv(m)
   work.append(lambda y,inv=inv,key=a/(m@a):inv(y)-key*(a@y))
  else:work.append(inv)
 def apply(y):return np.concatenate([fn(s) for s,fn in zip(F.block(y),work)])
 report('CONTACT',four=stat[0],best=stat[1],upper=stat[2],metric=len(d),count=len(b),N=block.shape[0],
        max_b=b.max(),cols=B.shape[1],nonzeros=block.nnz,mem=memory(),elapsed=time.monotonic()-start)
 return B,b,apply,block

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg)
 sites=source[-1]
 grid=dict(knots=sorted(set(cfg['knots'])|set(sites[::4])|{1}),angular=52)
 F=Family(cfg,source,grid['knots'],126,2,grid,True)
 D=Family(cfg,source,sites,-1,3,grid,False)
 assert np.array_equal(D.split,F.split)
 report('GRID',ids=D.ids,radial=len(sites)-1,shape=D.test.geometry,fit=len(grid['knots']),
        n=D.split[-1],mem=memory(),elapsed=time.monotonic()-start)
 guard=.9975
 x=np.zeros(D.split[-1])
 w=1700.;goal=18.6
 base,_=price(D,D.Y,guard,w,goal,52)
 previous=[];keep=x.copy()
 for k in range(8):
  Y=[a+b for a,b in zip(D.Y,D.all(x))]
  score,p=price(D,Y,guard,w,goal,52)
  report('BASE',k=k,cost=score,**p)
  A,d,inv,B=prepare(F,D,Y,guard,w,goal,1.2e-5,60+k%3*8,previous)
  del Y
  b=d-A@(x*1.e6)
  y,it,res=find(inv,B,np.concatenate([b]+[u for t,u in previous]),.00001,119)
  previous=([(A,b)]+previous)[:3]
  del inv,B
  peak=np.max(abs(y))
  if peak>8.e-4:y*=8.e-4/peak
  step=0.;select=None
  for a in [1.,.65,.36,.17,.075]:
   z=x+a*(y-x)
   q,r=price(D,[X+t for X,t in zip(D.Y,D.all(z))],guard,w,goal,48)
   report('TRY',k=k,a=a,cost=q,**r)
   if select is None or q<select[0]:select=(q,r,a)
   if q<base:base=q;keep=z.copy()
   if q<score*.9:break
  q,r,a=select
  x+=max(a,.36)*(y-x)
  report('STEP',k=k,its=it,res=res,peak=peak,alpha=max(a,.36),best=base,
         mem=memory(),elapsed=time.monotonic()-start,**r)
  gc.collect()
 x=keep
 D.update(x)
 report('TRAIN',**caution(D,D.Y,62)[0])
 np.save('contact.npy',x,allow_pickle=False)
 report('FILE',sha=hashlib.sha256(Path('contact.npy').read_bytes()).hexdigest())
 del F,D,previous
 gc.collect()
 B=Family(cfg,source,sites,-509,5,grid,False)
 report('INITIAL',shape=B.test.geometry,**caution(B,B.Y,52)[0])
 B.update(x)
 report('FINAL',**caution(B,B.Y,52)[0],mem=memory(),elapsed=time.monotonic()-start)
 report('PLACEMENTS',stats=[B.N.residual(B.Y[-1],Y,j==0,j==8,True) for j,Y in enumerate(B.Y)])
if __name__=='__main__':main()
