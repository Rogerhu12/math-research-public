"""The corrected physical sixteen-piece sphere, including every compact field. Numerical search."""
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
   numbers=sorted(set([grid['angular'],52,240]+[g['angular'] for g,x in history]+([-az] if az<-1 else [])))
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
 I=np.flatnonzero(f>.992)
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

def matrix(F,s):
 # Basis order matches F.Y, first the reflected noncentral placements,
 # then every unreflected placement including the center.
 t=np.array([gap(Y) for Y in F.Y]);t[-1]=0.
 signed=np.r_[-t[:-1],t]
 order=np.argsort(signed)
 u=signed[order]
 d=np.eye(len(u))[order]
 target=(u[8:-1]+u[9:])*.5
 X=CubicSpline(u,d,axis=0)(target)
 Y=(d[8:-1]+d[9:])*.5
 assert np.max(abs(X@signed-target))<1.e-12
 return target,Y+s*(X-Y)

def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']


def transfer(degree,div):
 # Change from nodal values at Lobatto sites to Bernstein controls
 # over each subinterval. This is a floating spatial diagnostic.
 from math import comb
 n=degree
 t=.5-.5*np.cos(np.arange(n+1)*np.pi/n)
 C=np.polynomial.chebyshev.chebvander(2*t-1,n)
 B=np.column_stack([comb(n,j)*(1.-t)**(n-j)*t**j for j in range(n+1)])
 assert np.linalg.cond(B)<1.e6
 steps=[]
 for a in range(div):
  x=(a+t)/div
  T=np.polynomial.chebyshev.chebvander(2*x-1.,n)
  W=np.linalg.solve(B,T)@np.linalg.inv(C)
  assert np.max(abs(W.sum(axis=1)-1.))<1.e-8
  steps.append(W)
 return t,np.vstack(steps)
def reload_midpoints():
 w,v=pin()
 q=Path('principal.npy')
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='05bf3c4f742320d7b9108e1d5da51333f7177b740ec40f97802db4062b9a0b68'
 z=np.load(q,allow_pickle=False)
 return w,v,z

def design(cfg,source,n,m):
 sites=source[-1]
 return dict(knots=sorted(set(cfg['knots'])|set(sites[::n])|{1}),angular=m)

def combination(X,s):
 # Lagrange basis on 0, .5, 1. The endpoints do not move.
 if s==0.:return X[0].copy()
 if s==1.:return X[2].copy()
 return ((1.-2*s)*(1.-s))*X[0]+(4.*s*(1.-s))*X[1]+(s*(2.*s-1.))*X[2]
def quarter_value(X,new,s):
 q=combination(X,s)
 def cardinal(t):return (128./3.)*t*(1.-t)*(.5-t)*(.75-t)
 return q+cardinal(s)*new[0]+cardinal(1.-s)*new[1]
class Triple:
 def __init__(self,D,grid,wide,coeff):
  self.D=D
  self.G=Cart(D,grid,False,False)
  self.P=Cart(D,wide,False,False)
  self.weights,self.old,self.new=coeff
  self.mask=np.argsort([gap(Y) for Y in D.Y])
 def take(self,j):
  B=weighted(self.D,self.weights[j])+self.G.apply(self.old[j])+self.P.apply(self.new[j])
  x=self.D.Y[self.mask[j]]
  y=self.D.Y[self.mask[j+1]]
  assert abs(2*gap(B)-gap(x)-gap(y))<1.e-10
  return [x,B,y]

def moving(s):
 x=128./3.
 return np.array([x*s*(1.-s)*(.5-s)*(.75-s),
   -64.*s*(1.-s)*(s-.25)*(s-.75),
   x*s*(1.-s)*(s-.5)*(s-.25)])

class Curve:
 def __init__(self,D,grid,wide,coeff,quarters,shape,j,fit):
  self.D=D
  P=Triple(D,grid,wide,coeff)
  self.base=P.take(j)
  self.J=[P.G.apply(x) for x in quarters[j]]
  self.C=Cart(D,shape,fit,False)
  self.left,self.right=P.mask[j:j+2]
  self.delta=([P.G.apply(x) for x in coarse_trace[j]] if j in coarse_trace else
              [np.zeros_like(self.base[0]) for _ in range(3)])
 def anchor(self,points):
  D=self.D
  def at(k):return D.G[k].apply(points['pose'+str(D.ids[k])])
  x,z=at(self.left),at(self.right)
  self.base[0]=self.base[0]+x
  self.base[2]=self.base[2]+z
  self.J[0]+=.125*z-.375*x
  self.J[1]+=.125*x-.375*z
 def t(self,s):
  v=quarter_value(self.base,self.J,s)
  for w,F in zip(moving(s),self.delta):v+=w*F
  return v
 def update(self,z,a=1.):
  for v,x in zip(self.delta,z):v+=a*self.C.apply(x)
 def at(self,z):
  return [self.C.apply(x) for x in z]

def quarters():
 p=Path("quarters.npy")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='00ccda230d9f7a4e04bb983ac7b1bccb5296a6fc575bdb308e56880ec3c79fbf'
 return np.load(p,allow_pickle=False)
def packed(D):
 x,y,z=D.base
 a,b=D.J
 h,g,k=D.delta
 return [x,y+g,z],[a+h-.75*g,b+k-.75*g]

def restore():
 global coarse_trace
 def read(path,sha):
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 a=read('quartic-traces.npz','5d3cbb7fb7b7b0fe1fce11bc70c07f9d9413713f6538901113506911f76920bf')
 b=read('all-intervals.npz','509bd65b161499f8e6cadcf9f44971785a620d3576faea49268d983dfae2ed6a')
 c=read('endpoints.npz','9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650')
 coarse_trace=dict(zip(a['ids'],a['coeff']))
 trace=dict(zip(b['ids'],b['coeff']))
 return trace,c


# Use physical local normal displacements at cubic control sites. Fields
# use a fresh regular tensor grid, independent of all existing knot sets.
def cubic(x):
 r=np.abs(x)
 a=np.maximum(0.,2.-r);b=np.maximum(0.,1.-r)
 return [(a**3-4.*b**3)/6.,-.5*np.sign(x)*(a**2-4.*b**2),a-4.*b]
def assemble(y,n,span):
 q=y*n/span
 i=np.floor(q).astype(int)[:,None]+np.arange(-1,3)
 left=i<0;right=i>n
 owners=np.abs(np.where(right,2*n-i,i))
 vals=[p*(n/span)**a for a,p in enumerate(cubic(q[:,None]-i))]
 return owners,left,right,vals

class Normal:
 def __init__(self,D,h,project=False):
  self.project=project
  self.D=D;self.H=h
  _,_,n,m=h.shape;n-=1;m-=1
  self.shape=(3,n+1,m+1)
  self.n=(n+1)*(m+1)
  N=D.N
  self.rad=assemble(N.v,n,1.)
  self.ang=assemble(N.phi,m,np.pi/2)
  self.pairs=N.pairs
  def matrix(table,l,k,dim,axis):
   ix,lt,rt,v=table
   r=np.arange(ix.shape[0]+1)*4
   z=v[k].copy()
   if axis==0 and l==2:z[lt]*=-1
   if axis==1:
    if l==1:z[lt]*=-1
    if l==0:z[rt]*=-1
   return sp.csr_matrix((z.ravel(),ix.ravel(),r),shape=(len(ix),dim))
  self.maps=[]
  for l in range(3):
   self.maps.append(([matrix(self.rad,l,i,n+1,0) for i in range(3)],[matrix(self.ang,l,i,m+1,1) for i in range(3)]))
 def fields(self,x):
  A=x.reshape(self.shape)[:,None,:,:]*self.H
  if self.project:
   for axis,col,d in [(0,0,1),(1,-1,-1)]:
    A[:,axis,0,col]=-.5*(A[:,axis,0,col+d]+A[:,axis,1,col])-.25*A[:,axis,1,col+d]
  N=self.D.N
  def one(k):
   Y=np.empty_like(self.D.Y[0])
   for l,(R,W) in enumerate(self.maps):
    T=[u@A[k,l] for u in R]
    for q,(i,j) in enumerate(self.pairs):
     Y[q,l]=(W[j]@T[i].T).T/(N.L**i*(N.radial*N.C)**j)
   return Y
  return [one(k) for k in range(3)]

def preserve(Q,D,j):
 p=Path('physical-local-foci.npz')
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='b28ec752e68f9e0544162985e8c9a0d1beb9dd1f1b4c3c7e63d70d2ea08d20e6'
 data=np.load(p,allow_pickle=False)
 n,m=384,240
 idx=data['ix'+str(j)]
 x=np.zeros(3*(n+1)*(m+1));x[idx]=data['x'+str(j)]
 a=np.zeros((len(x),3));a[idx]=data['orientation'+str(j)]
 h=a.reshape(3,n+1,m+1,3).transpose(0,3,1,2).copy()
 old=max(abs(h[:,:,:2,:2]).max(),abs(h[:,:,:2,-2:]).max())
 h[:,:,:2,:2]=0.;h[:,:,:2,-2:]=0.
 report('LOCK',j=j,old=old)
 for v,u in zip(Q.delta,Normal(D,h).fields(x)):v+=u

def set_curve(D,controls,j):
 grid,wide,coeff,q,trace,points=controls
 Q=Curve(D,grid,wide,coeff,q,wide,j,False)
 Q.update(trace[j])
 Q.anchor(points)
 def apply(file,sha,n,m,use):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  d=np.load(p,allow_pickle=False)
  ix=d['ix'+str(j)]
  x=np.zeros(3*(n+1)*(m+1));x[ix]=d['x'+str(j)]
  h=np.zeros((len(x),3));h[ix]=d['orientation'+str(j)]
  h=h.reshape(3,n+1,m+1,3).transpose(0,3,1,2).copy()
  for v,u in zip(Q.delta,Normal(D,h,use).fields(x)):v+=u
 if j in [2,7]:
  preserve(Q,D,j)
  apply('incremental-local-foci.npz','38793bb79b36b5401e52e3fc4016fab11c313fcd941a3c1b0e707cd036c1f6a9',384,240,False)
  if j==7:apply('corner-foci.npz','03b8f48b2c7bb7ede535521aa3ede507ac3021100f08715319bf273958dbba55',768,480,True)
 else:
  apply('six-local-foci.npz','ea655421e7affd66b4b310bfc4375dff3032a3a7e5607d5527192801b3b14b3a',384,240,False)
 if j in [1,7]:apply('paired-foci.npz','8428dcb3f650fea4f61cfd211508de9fdac491146a2e1c2a0ee2e8e397ee19a3',768,480,True)
 return Q


def lagrange(s):
 a,b,c=moving(s)
 d=1.-s
 def left(u):return (1.-u)*(1.-2.*u)*(1.-4.*u)*(1.-4.*u/3.)
 return np.array([left(s),a,b,c,left(d)])
bumps=[[3,12,33,[[0,0,0],[20068,1082,-306],[20068,1082,-306],[20068,1082,-306],[0,0,0]]],[7,6,5,[[0,0,0],[-2362,-42,-13],[-2362,-42,-13],[-2362,-42,-13],[0,0,0]]],[7,134,37,[[0,0,0],[34238,8321,-6006],[34238,8321,-6006],[34238,8321,-6006],[0,0,0]]],[6,92,185,[[0,0,0],[0,0,0],[0,0,0],[1868,4012,-1328],[1868,4012,-1328]]],[7,92,185,[[1868,4012,-1328],[1868,4012,-1328],[0,0,0],[0,0,0],[0,0,0]]],[2,15,457,[[0,0,0],[322,46473,-808],[322,46473,-808],[322,46473,-808],[0,0,0]]],[6,106,295,[[0,0,0],[0,0,0],[0,0,0],[-5939,-17041,13195],[-5939,-17041,13195]]],[7,106,295,[[-5939,-17041,13195],[-5939,-17041,13195],[0,0,0],[0,0,0],[0,0,0]]]]
def repair(D,Z,j):
 from math import comb
 N=D.N
 for q,r,w,M in bumps:
  if j!=q:continue
  V=cubic(768*N.v-r)
  W=cubic(960/np.pi*N.phi-w)
  for i,s in enumerate(np.arange(5)/4):
   a=np.asarray([comb(4,k)*s**k*(1-s)**(4-k) for k in range(5)])@np.asarray(M)*1.e-12
   if not np.any(a):continue
   for d,(l,k) in enumerate(N.pairs):
    T=np.outer(V[l],W[k])*(768/N.L)**l*(960/(np.pi*N.C*N.radial))**k
    Z[i][d]+=a[:,None,None]*T
def restore_proven(cfg):
 src=load_source(cfg)
 trace,points=restore()
 rest=design(cfg,src,4,52),design(cfg,src,3,80),reload_midpoints(),quarters(),trace,points
 return src,rest
class Physical:
 def __init__(self,cfg,src,rest,sites,az,off,grid,fit):
  D=self.D=Family(cfg,src,sites,az,off,rest[1],False)
  C=Cart(D,grid,fit,False)
  M=Cart(D,grid,fit,True)
  self.operators=[M]+[C]*32
  self.N=D.N;self.shape=D.test.geometry
  self.R=D.R;self.mult=D.mult
  self.X=[]
  for j in range(8):
   Q=set_curve(D,rest,j)
   Z=[Q.t(t) for t in (0.,.25,.5,.75,1.)]
   repair(D,Z,j)
   if self.X:assert np.max(abs(self.X[-1]-Z[0]))<1.e-10
   else:self.X.append(Z[0])
   self.X.extend(Z[1:])
  assert len(self.X)==33
 def t(self,j,s):
  if round(4*s)==4*s:return self.X[4*j+int(4*s)]
  return sum(a*X for a,X in zip(lagrange(s),self.X[4*j:4*j+5]))
 def update(self,Y,step=1.):
  for X,G,y in zip(self.X,self.operators,Y,strict=True):
   F=G.apply(y)
   assert abs(gap(F))<1.e-9
   X+=step*F
 def energy(self,X):return err(*whiten(X,self.mult))*1.e6
from scipy.fft import dct,dst
def transform(E):
 D=np.zeros_like(E)
 D[:,[0,2]]=dct(E[:,[0,2]],type=1,axis=3,norm='ortho',orthogonalize=False)
 D[:,1,:,1:-1]=dst(E[:,1,:,1:-1],type=1,axis=2,norm='ortho')
 T=dct(D,type=1,axis=0,norm='ortho',orthogonalize=False)
 T[0]/=np.sqrt(2.);T[-1]/=np.sqrt(2.)
 return T
def series(Q):
 n=16;t=.5*(1.-np.cos(np.pi*np.arange(n+1)/n))
 w=np.ones(17);w[[0,-1]]=.5
 R=[np.stack([Q.energy(Q.t(j,s)) for s in t]) for j in range(8)]
 C=sum(np.tensordot(w,E,(0,0)) for E in R)/(8*n)
 C=.5*(C+flip_e(C));P=[]
 for j,E in enumerate(R):
  H=E-C
  W=transform(H)
  T=.5*W**2/(n*(len(Q.N.phi)-1))
  T[:,:,:,[0,-1]]*=.5
  log=[]
  for a,b in [(0.,.07),(.07,.25),(.25,.5),(.5,1.)]:
   good=(Q.N.v>=a)&(Q.N.v<b)
   K=T[:,:,good,:].mean(axis=2)
   P0=np.sqrt(K.sum())
   V=K.sum(axis=(0,1));S=K.sum(axis=(1,2))
   log.append(dict(lo=a,hi=b,rms=P0,components=np.sqrt(K.sum(axis=(0,2))).tolist(),
    time=np.sqrt(S[:9]).tolist(),tails=[np.sqrt(V[k:].sum()) for k in [3,8,16,24,40,60,80,128,200,240]],
    max_band=int(V.argmax()),beyond_8=np.sqrt(S[9:].sum())))
  report('PRICE',j=j,sections=log)
  P.append(log)
 return P
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src,rest=restore_proven(cfg)
 grid=design(cfg,src,5,48)
 P=Physical(cfg,src,rest,src[-1],384,1,grid,False)
 report('GRID',shape=P.shape,elapsed=time.monotonic()-start)
 Z=series(P)
 path=Path('motion-and-metric.npz')
 np.savez(path,sections=np.array(json.dumps(Z,default=float)))
 report('HASH',sha=hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=='__main__':main()
