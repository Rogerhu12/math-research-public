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
 I=np.flatnonzero(f>.975)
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
 cost=max(p['ppm'],g+go*.67)+.011*w*flux+.4*g+1.5*r+.08*p['seventh']
 return cost,p
def witness(D,limit,tau):
 # Each selected (i,j) gives an actual necessary contact between poses,
 # with no auxiliary unknown trial tensor.
 A=[err(*whiten(F,D.mult)) for F in D.Y]
 half=(A[0].shape[-1]+1)//2
 E=[a[:,:,:half]*.5e6 for a in A+[flip_e(q) for q in A[:-1]]]
 rows=[]
 for i,e in enumerate(E):
  for j in range(i):
   d=normop(e-E[j])
   a,b=np.where(d>tau)
   if len(a):
    v=np.full(len(a),i);u=np.full(len(a),j)
    rows.append(np.column_stack([d[a,b],a,b,v,u]))
 if not rows:return sp.csr_matrix((0,D.split[-1])),np.empty(0),0.
 W=np.concatenate(rows)
 if len(W)>limit:W=W[np.argpartition(-W[:,0],limit-1)[:limit]]
 I,J,P,Q=W[:,1:].astype(int).T
 h=np.array(E)
 a,b,c=h[P,:,I,J].T-h[Q,:,I,J].T
 sign=np.where(a+c>=0,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u=np.cos(theta);v=np.sin(theta)
 n=len(A);out=[]
 a,b,c=D.mult
 for i,(X,G) in enumerate(zip(D.Y,D.G)):
  # Repeated labels at both sides add into one row if the same pose reappears.
  z=np.r_[np.flatnonzero(P%n==i),np.flatnonzero(Q%n==i)]
  col=np.r_[P[P%n==i],Q[Q%n==i]]
  s=np.where(col<n,1.,-1.)
  middle=np.count_nonzero(P%n==i)
  if not len(z):
   out.append(sp.csr_matrix((len(W),G.n)))
   continue
  r=I[z];q=np.where(s<0,X.shape[-1]-1-J[z],J[z])
  x=u[z]*a[r,q]+s*v[z]*b[r,q]
  y=s*v[z]*c[r,q]
  L=(x*X[1,:,r,q].T+y*X[2,:,r,q].T)*sign[z]
  L[:,middle:]*=-1.
  M=sum(B.multiply((g*t)[:,None]) for order,g in [(1,x),(2,y)] for B,t in zip(selected(G,order,r,q),L)).tocsr()
  M.eliminate_zeros()
  R=sp.csr_matrix((np.ones(len(z)),(z,np.arange(len(z)))),shape=(len(W),len(z)))
  out.append(R@M)
 return sp.hstack(out,format='csr'),W[:,0]-tau,float(W[:,0].max())


def propose(F,D,guard,w,goal,mu,limit,cycles):
 A,d,pair=witness(D,limit,goal)
 W=[];deficit=[];work=[]
 for k,(X,G,Y,J) in enumerate(zip(D.Y,D.G,F.Y,F.G)):
  T,z=focus_rows(D.R,G,X,guard)
  T*=w*1.e-6;z*=w
  if not k:
   L,r=radius_rows(G,X,1.49341)
   T=sp.vstack([T,.66*L],format='csr')
   z=np.r_[z,6.6e5*r]
  H=sum(B.T@B for B in lin(J,Y,F.mult))+mu*J.reg+.016*(T.T@T)
  inv=factor(H)
  if not k:
   m=J.mark.toarray().ravel()
   a=inv(m)
   work.append(lambda y,inv=inv,k=a/(m@a):inv(y)-k*(a@y))
  else:work.append(inv)
  W.append(T)
  deficit.append(z)
 def apply(y):
  return np.concatenate([fn(s) for s,fn in zip(F.block(y),work)])
 B=sp.vstack([A,sp.block_diag(W,format='csr')],format='csr')
 b=np.concatenate([d]+deficit)
 report('CONTACT',pair=pair,metric=len(d),N=len(b),max_b=b.max(),cols=B.shape[1],
        nonzeros=B.nnz,mem=memory(),elapsed=time.monotonic()-start)
 x,it,residual=find(apply,B,b,.00005,cycles)
 return x,it,residual

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg)
 sites=source[-1]
 grid=dict(knots=sorted(set(cfg['knots'])|set(sites[::4])|{1}),angular=52)
 F=Family(cfg,source,grid['knots'],126,2,grid,True)
 D=Family(cfg,source,sites,328,3,grid,False)
 assert np.array_equal(D.split,F.split)
 report('GRID',ids=D.ids,radial=len(sites)-1,shape=D.test.geometry,fit=len(grid['knots']),
        n=D.split[-1],mem=memory(),elapsed=time.monotonic()-start)
 guard=.9975
 x=np.zeros(D.split[-1])
 digest=hashlib.sha256()
 fine0=None
 for k in range(8):
  w=1500. if k<4 else 2540.
  score,p=price(D,D.Y,guard,w,0.,51)
  goal=(.79 if k<3 else .868)*p['ppm']
  score,_=price(D,D.Y,guard,w,goal)
  if fine0 is None:fine0=p
  report('BASE',k=k,cost=score,**p)
  mu=[1.e-4,4.e-5,1.8e-5,3.e-6][min(3,k)]
  v,it,resid=propose(F,D,guard,w,goal,mu,16000,87)
  L=D.all(v)
  alpha=0.;select=p
  for a in [1.,.69,.45,.28,.17,.106,.066,.038,.017,.008,.003]:
   q,r=price(D,[Y+a*t for Y,t in zip(D.Y,L)],guard,w,goal)
   report('TRY',k=k,a=a,score=q,**r)
   if q<score:
    alpha=a;score=q;select=r
    if a==1.:break
   elif alpha:break
  del L
  report('STEP',k=k,its=it,res=resid,peak=np.max(abs(v)),alpha=alpha,
         mem=memory(),elapsed=time.monotonic()-start,**select)
  if not alpha:break
  x+=alpha*v
  F.update(alpha*v);D.update(alpha*v)
  digest.update((alpha*v).astype('<f8').tobytes())
  gc.collect()
 report('TRAIN',sha=digest.hexdigest(),**caution(D,D.Y,55)[0])
 np.save('contact.npy',x,allow_pickle=False)
 report('FILE',sha=hashlib.sha256(Path('contact.npy').read_bytes()).hexdigest())
 del F,D
 gc.collect()
 B=Family(cfg,source,sites,531,5,grid,False)
 report('INITIAL',**caution(B,B.Y,52)[0])
 B.update(x)
 report('FINAL',**caution(B,B.Y,52)[0],mem=memory(),elapsed=time.monotonic()-start)
 report('PLACEMENTS',stats=[B.N.residual(B.Y[-1],Y,j==0,j==8,True) for j,Y in enumerate(B.Y)])
if __name__=='__main__':main()
