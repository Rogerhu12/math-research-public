"""Insert a new intermediate surface in each gap of the actual seventeen positions.
The middle surface metric stays fixed. All tests here use sampled sites.
"""
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
    sp, Sheet, project, Dual, normop, factor, whiten, create, one_apply, quad, err,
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
 if Z.sparse:
  ids=rows*Z.shape[1]+cols
  return [B[ids] for B in Z.maps[i]]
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
 I=np.flatnonzero(f>.983)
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


from scipy.interpolate import CubicSpline
def score(D,Y):
 m=D.N.residual(D.Y[-1],Y,False,False,True)
 return dict(ppm=1.e6*m['peak'][0],rms=1.e6*m['rms'],at=m['peak'][1:],
             focal=m['focus'][0],at_focal=m['focus'][1:],gap=gap(Y),
             height=-m['height'][0],cylinder=-m['cylinder'][0])
def cost(p):
 return p['ppm']+1.8*p['rms']+3.e4*max(0.,p['focal']-.996)+2.e5*max(0.,-p['height']+.015,-p['cylinder']+.02)

def weighted(D,weights):
 out=np.zeros_like(D.Y[0])
 for w,X in zip(weights[8:],D.Y):
  if w:out+=w*X
 for w,X in zip(weights[:8],D.Y[:8]):
  if not w:continue
  R=X[:,[1,0,2],:,::-1].copy()
  R[[2,4]]*=-1.
  out+=w*R
 return out

def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']

def metric(D,X,goal,limit):
 g=D.G[0]
 U,V=whiten(X,D.mult)
 E=err(U,V)
 ppm=normop(E)*1.e6
 high=ppm.ravel();k=min(limit,len(high))
 top=np.argpartition(-high,k-1)[:k]
 ids=top[high[top]>goal]
 I,J=np.unravel_index(ids,ppm.shape)
 a,b,c=E[:,I,J]
 sign=np.where(a+c>=0,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u=np.cos(theta);v=np.sin(theta)
 L=2*sign*(u*U[:,I,J]+v*V[:,I,J])
 a,b,c=D.mult
 dx=u*a[I,J]+v*b[I,J];dy=v*c[I,J]
 M=sum(W.multiply((z*h)[:,None]) for k,z in [(1,dx),(2,dy)] for W,h in zip(selected(g,k,I,J),L)).tocsr()
 M.eliminate_zeros()
 return M,high[ids]-goal

def push(F,D,Y,X,target,mu,w,guard,penalty):
 G=F.G[0];Q=D.G[0]
 E=err(*whiten(Y,F.mult))
 B=lin(G,Y,G.mult)
 L,d=metric(D,X,target,18020)
 T,a=focus_rows(D.R,Q,X,guard)
 W=sp.vstack([L,w*T],format='csr')
 deficit=np.r_[d,1.e6*w*a]
 H=sum(U.T@U for U in B)+mu*G.reg+.026*(W.T@W)
 rhs=sum(U.T@e.ravel() for U,e in zip(B,E))
 del B,L,T
 inv=factor(H)
 del H
 m=G.mark.toarray().ravel()
 u=inv(m);v=u/(u@m)
 def work(y):return inv(y)-v*(u@y)
 ref=(-.34e6)*work(rhs)
 margin=deficit+W@ref
 z,n,r=find(work,W,margin,penalty,125)
 return z+1.e-6*ref,[len(d),len(a),n,r]

def measure(D,X,guard,goal):
 p=score(D,X)
 foc=frame(D.R,X)[0]
 errp=normop(err(*whiten(X,D.mult)))*1.e6
 g=2.1e4*max(0.,p['focal']-guard)
 a=np.linalg.norm(np.maximum(0.,foc-guard))
 b=np.mean(errp**8)**.125
 val=p['ppm']+.34*p['rms']+.22*b+g+.008*2.1e4*a
 return val,p

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg);sites=source[-1]
 weights,old=pin()
 prev=dict(knots=sorted(set(cfg['knots'])|set(sites[::4])|{1}),angular=52)
 grid=dict(knots=sorted(set(cfg['knots'])|set(sites[::3])|{1}),angular=80)
 F=Family(cfg,source,grid['knots'],175,2,grid,True)
 D=Family(cfg,source,sites,-1,3,grid,False)
 P=Cart(F,prev,False,False);S=Cart(D,prev,False,False)
 G=F.G[0];Q=D.G[0]
 report('GRID',m=G.n,shape=G.shape,test=Q.shape,mem=memory(),elapsed=time.monotonic()-start)
 out=[]
 for j,(a,u) in enumerate(zip(weights,old)):
  Y=weighted(F,a)+P.apply(u);X=weighted(D,a)+S.apply(u)
  x=np.zeros(G.n)
  report('INITIAL',link=j,**score(D,X))
  for k in range(6):
   p=score(D,X)
   guard=.9968;goal=max(48.,(.71 if k<4 else .86)*p['ppm'])
   w=[.011,.008,.0048,.0026,.0052,.003][k]
   mu=[.00025,.000053,.000009,.000002,.0000006,.0000001][k]
   z,stats=push(F,D,Y,X,goal,mu,w,guard,.000021)
   shift=Q.apply(z)
   best,select=measure(D,X,guard,goal)
   alpha=0.
   for s in [1.,.72,.5,.31,.17,.09,.046,.02]:
    c,q=measure(D,X+s*shift,guard,goal)
    if c<best:
     alpha=s;select=q;best=c
     if s==1.:break
    elif alpha:break
   if alpha:
    x+=alpha*z;X+=alpha*shift;Y+=alpha*G.apply(z)
   report('STEP',link=j,k=k,scale=alpha,stats=stats,mem=memory(),elapsed=time.monotonic()-start,**select)
  out.append(x)
  report('TRAIN',link=j,**score(D,X))
  gc.collect()
 del F,D,G,Q,S,P
 gc.collect()
 np.save('principal.npy',np.asarray(out),allow_pickle=False)
 report('HASH',sha=hashlib.sha256(Path('principal.npy').read_bytes()).hexdigest())
 V=Family(cfg,source,sites,-389,5,grid,False)
 L=Cart(V,prev,False,False)
 for j,(a,u,x) in enumerate(zip(weights,old,out)):
  M=weighted(V,a)+L.apply(u)
  Z=V.G[0].apply(x)
  report('VERIFY',link=j,base=score(V,M),final=score(V,M+Z),moved=np.sqrt(dot(Z[0],Z[0])).max(),
        elapsed=time.monotonic()-start)
 report('DONE',shape=V.test.geometry,mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
