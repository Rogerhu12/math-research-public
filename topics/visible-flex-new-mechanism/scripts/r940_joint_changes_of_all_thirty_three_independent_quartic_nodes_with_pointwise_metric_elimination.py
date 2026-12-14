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
import ctypes,subprocess
source=r"""
#include <cmath>
#include <algorithm>
#include <cstddef>
extern "C" void centers(int n,int m,const double *A,int it,double *out){
 for(int i=0;i<n;i++){
  const double *v=A+3*i*m;
  double x=0,y=0,D=1.,upper=1.e100,lower=0.;
  for(int j=0;j<m;j++) D=std::max(D,v[3*j+1]*v[3*j+1]+v[3*j+2]*v[3*j+2]);
  double a=D,b=0,c=D;
  double *w=out+9*i;
  for(int k=0;k<it;k++){
   double hi=-1.e100,lo=-1.e100;
   int p=0,q=0;
   for(int j=0;j<m;j++){
    double X=x-v[3*j+1],Y=y-v[3*j+2],r=std::sqrt(X*X+Y*Y);
    if(r+v[3*j]>hi) {hi=r+v[3*j];p=j;}
    if(r-v[3*j]>lo) {lo=r-v[3*j];q=j;}
   }
   if(upper>(hi+lo)*.5){
    upper=(hi+lo)*.5;
    w[0]=.5*(hi-lo);w[1]=x;w[2]=y;w[3]=upper;
   }
   double L=(v[3*p]-v[3*q]+std::hypot(v[3*p+1]-v[3*q+1],v[3*p+2]-v[3*q+2]))*.5;
   if(L>=lower){lower=L;w[4]=L;w[5]=p;w[6]=q;}
   w[7]=k;w[8]=upper-lower;
   if(upper-lower<.0001) break;
   double gx=0,gy=0;
   for(int j:{p,q}){
    double X=x-v[3*j+1],Y=y-v[3*j+2],r=std::sqrt(X*X+Y*Y);
    if(r>1.e-13){gx+=X/r;gy+=Y/r;}
   }
   double u=a*gx+b*gy,t=b*gx+c*gy;
   double d=gx*u+gy*t;
   if(d<1.e-23)break;
   d=std::sqrt(d);u/=d;t/=d;
   x-=u/3.;y-=t/3.;
   a=4./3.*(a-2./3.*u*u);
   b=4./3.*(b-2./3.*u*t);
   c=4./3.*(c-2./3.*t*t);
  }
 }
}
"""
def library():
 Path("centers.cpp").write_text(source)
 subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-fno-fast-math","centers.cpp","-o","centers.so"],check=True)
 f=ctypes.CDLL("./centers.so").centers
 f.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
 f.restype=None
 return f
solve=library()
def minimax(E,steps=54):
 n,w=E.shape[-2:]
 h=(w+1)//2
 Y=E[:,:,:,:h]
 Z=E[:,:,:,::-1][:,:,:,:h].copy()
 Z[:,1]*=-1.
 A,B,C=np.concatenate([Y,Z],axis=0).transpose(1,0,2,3)
 M=np.ascontiguousarray(np.stack([.5*(A+C),.5*(A-C),B/np.sqrt(2.)],axis=3).transpose(1,2,0,3))
 out=np.zeros((n,h,9))
 solve(n*h,len(A),M.ctypes.data,steps,out.ctypes.data)
 L=out[:,:,0];X=out[:,:,1];Y=out[:,:,2]
 T=np.stack([L+X,np.sqrt(2.)*Y,L-X])
 H=np.zeros((3,n,w));H[:,:,:h]=T
 if w%2:T[1,:,-1]=0.
 H[:,:,w-h:]=T[:,:,::-1]*np.array([1.,-1.,1.])[:,None,None]
 if w%2:H[1,:,h-1]=0.
 return H,out
def audit(P,n,div,steps=54):
 if div>0:t,U=transfer(8,div)
 else:t=np.arange(n+1)/n;U=np.eye(n+1)
 E=[];W=[]
 for j in range(8):
  a=np.stack([P.energy(P.t(j,s)) for s in t])
  E.extend((U@a.reshape(len(t),-1)).reshape((-1,)+a.shape[1:]))
  W.extend([j]*len(U))
 E=np.array(E)
 H,O=minimax(E,steps)
 p=normop(H).max();D=np.stack([normop(e-H) for e in E])/(1.-p*1.e-6)
 W=np.array(W)
 lo=O[:,:,4].max()
 i,r,l=np.unravel_index(np.argmax(D),D.shape)
 r1,l1=np.unravel_index(np.argmax(O[:,:,4]),O.shape[:2])
 def loc(r,l):return [P.N.v[r],P.N.phi[l]]
 def pos(i):return [W[i%len(E)],i%len(U),int(i>=len(E))]
 at=[pos(int(q)) for q in O[r1,l1,5:7]]
 d=dict(peak=D.max(),common=p,raw=max(normop(e).max() for e in E),lower=lo,
   at=pos(i)+loc(r,l),lower_at=loc(r1,l1)+at,
   per=[D[W==j].max() for j in range(8)],
   count=[int((D.max(axis=0)>cut).sum()) for cut in [80,100,120,150,180,200]],
   n=len(U),div=div,sites=P.shape,mem=memory(),elapsed=time.monotonic()-start)
 return H,d
def state(Q,n,full=False):
 D=np.array([Q.energy(Q.t(j,s)) for j in range(8) for s in np.arange(n)/n]+[Q.energy(Q.X[-1])])
 center,O=minimax(D,38 if full else 27)
 norm=normop(center).max()
 delta=D-center
 mag=np.stack([normop(e) for e in delta])
 peak=mag.max()/(1.-norm*1.e-6)
 rms=np.sqrt(np.sum(delta**2)/mag.size)
 crit=np.unravel_index(np.argmax(mag),mag.shape)
 return dict(peak=peak,rms=rms,at=[crit[0]/n,Q.N.v[crit[1]],Q.N.phi[crit[2]]],tg=norm,lower=O[:,:,4].max(),
   lit=[int((mag>cut*peak).sum()) for cut in [.55,.65,.75,.85,.95]]),delta,center,mag
def neighbors(k,n):
 j=min(7,k//n);s=k/n-j
 return [(j*4+i,c) for i,c in enumerate(lagrange(s)) if c!=0.]
def costs(Q,n,skip=1):
 f=0.
 for k in range(0,8*n+1,skip):
  j=min(7,k//n);s=k/n-j;X=Q.t(j,s)
  z=frame(Q.R,X)[0]
  if z.max()>f:
   r,l=np.unravel_index(np.argmax(z),z.shape)
   f=z[r,l];at=[k/n,Q.N.v[r],Q.N.phi[l]]
 r=np.sqrt(dot(Q.X[-1][0],Q.X[-1][0])).max()
 return dict(focus=f,f_at=at,radius=r,gap=gap(Q.X[-1]))
def measure(Q,n,full=False):
 d,*_=state(Q,n,full)
 d.update(costs(Q,n))
 return d
def constraint(G,X,mult,E,cand):
 p=E.shape[1:]
 I,J=np.unravel_index(cand,p)
 a,b,c=E[:,I,J]
 sign=np.where(a+c>=0,1.,-1.)
 t=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u,v=np.cos(t),np.sin(t)
 W,Z=whiten(X,mult);K=2*sign*(u*W[:,I,J]+v*Z[:,I,J])
 A,B,C=mult
 d=u*A[I,J]+v*B[I,J];e=v*C[I,J]
 R=sum(BB.multiply((w*Y)[:,None]) for k,w in [(1,d),(2,e)] for BB,Y in zip(selected(G,k,I,J),K)).tocsr()
 P=np.stack([-sign*u*u,-np.sqrt(2.)*sign*u*v,-sign*v*v],axis=-1)
 return R,P
def lock(G):
 keep=np.ones(G.n)
 keep[G.mark.indices]=0.
 keep[-G.np]=0.
 return keep
def search(Q,n,goal,guard,w,budget,quota):
 d,delta,center,mag=state(Q,n)
 total=8*n+1
 slots=np.cumsum([0]+[G.n for G in Q.operators])
 nr,nl=Q.shape
 half=(nl+1)//2
 RA=[];CA=[];VA=[];rhs=[];setpts=[];offset=0
 focus=0.;fm=np.zeros(8);cm=np.zeros(8)
 for k in range(total):
  j=min(k//n,7);s=k/n-j
  X=Q.t(j,s)
  z=mag[k].ravel()
  cand=np.flatnonzero(z>goal)
  if len(cand)>budget:cand=cand[np.argpartition(-z[cand],budget-1)[:budget]]
  cache={}
  for i,h in neighbors(k,n):
   key=(i==0)
   if key not in cache:
    G=Q.operators[i];A,p=constraint(G,X,Q.mult,delta[k],cand)
    K,b=focus_rows(Q.R,G,X,guard)
    keep=np.flatnonzero(b>-.0025)
    if len(keep)>quota:keep=keep[np.argpartition(-b[keep],quota-1)[:quota]]
    K=K[keep];b=b[keep]
    M=sp.vstack([A,w*K],format='coo');M.eliminate_zeros()
    cache[key]=(M,b,p)
   M,b,p=cache[key]
   RA.append(M.row+offset);CA.append(M.col+slots[i]);VA.append(M.data*h)
  if len(cand):
   r,l=np.unravel_index(cand,Q.shape)
   p[:,1]*=np.where(2*l<nl,1.,-1.)
   p[2*l==nl-1,1]=0.
   columns=(r*half+np.minimum(l,nl-l-1))[:,None]*3+np.arange(3)[None,:]+slots[-1]
   RA.append(offset+np.repeat(np.arange(len(cand)),3));CA.append(columns.ravel());VA.append(p.ravel())
   setpts.extend(columns.ravel())
  if len(b):
   fm[j]+=len(b)
   if b.max()+guard>focus:focus=b.max()+guard
  cm[j]+=len(cand)
  rhs.append(np.r_[z[cand]-goal,w*1.e6*b]);offset+=len(b)+len(cand)
 B=sp.csr_matrix((np.concatenate(VA),(np.concatenate(RA),np.concatenate(CA))),shape=(offset,slots[-1]+3*nr*half))
 B.eliminate_zeros()
 md=np.unique(setpts).astype(np.int64)
 A=sp.hstack([B[:,:slots[-1]],B[:,md]],format='csr')
 del B,RA,CA,VA
 report('ACTIVE',pressure=cm.tolist(),focal=fm.tolist(),nnz=A.nnz,shape=A.shape,free=len(md),focus=focus,goal=goal,old=d['peak'],
     elapsed=time.monotonic()-start,mem=memory())
 return A,np.concatenate(rhs),slots
def proposal(P,Q,n,goal,guard,w,budget,quota,mu,nit,target):
 A,b,slots=search(Q,n,goal,guard,w,budget,quota)
 # Cartesian regularizers are evaluated on the denser fit mesh. The contact
 # directions themselves come from each actual active off-node position.
 solvers=[]
 for i,(G,X) in enumerate(zip(P.operators,P.X)):
  E=lin(G,X,P.mult)
  H=sum(M.T@M for M in E)+mu*G.reg
  keep=lock(G)
  S=sp.diags(keep);L=factor(S@H@S+sp.diags(1.-keep))
  solvers.append(lambda v,Q=L,z=keep:z*Q(z*v))
  del E,H,S
 def inv(y):
  u=np.split(y[:slots[-1]],slots[1:-1])
  return np.concatenate([L(v) for v,L in zip(u,solvers)]+[y[slots[-1]:]/target])
 d,it,res=find(inv,A,b,.001,nit)
 pred=A@(d*1.e6)+b
 report('LINE',max_y=np.abs(d).max(),steps=it,linear=res,remaining=int(np.sum(pred>1.)),
     elapsed=time.monotonic()-start,mem=memory())
 return np.split(d[:slots[-1]],slots[1:-1])
def merit(d):
 return d['peak']+.01*d['rms']+1.3e4*max(0.,d['focus']-.99935)+3.e5*max(0.,d['radius']-1.4934)
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src,rest=restore_proven(cfg)
 grid=design(cfg,src,5,34)
 P=Physical(cfg,src,rest,grid['knots'],72,2,grid,True)
 Q=Physical(cfg,src,rest,src[-1],192,1,grid,False)
 n=16
 d=measure(Q,n)
 report('INITIAL',**d,cols=P.operators[1].n,mem=memory(),elapsed=time.monotonic()-start)
 x=[np.zeros(G.n) for G in P.operators]
 for k,(rate,mu,weight,guard,cap,nit,targ) in enumerate([
   (.84,.012,.0025,.9983,500,64,.75),(.83,.005,.003,.9984,720,80,.75),
   (.86,.0017,.004,.9985,820,85,.5),(.89,.0008,.005,.9986,900,88,.4)]):
  y=proposal(P,Q,n,d['peak']*rate,guard,weight,cap,300,mu,nit,targ)
  gain=0.;last=0.;best=d
  for h in [1.,.55,.28,.14,.065,.03,.01]:
   Q.update(y,h-last);last=h
   test=measure(Q,n)
   if merit(test)<merit(best):
    gain=h;best=test
    if h==1.:break
   elif gain:break
  Q.update(y,gain-last);P.update(y,gain)
  x=[u+gain*v for u,v in zip(x,y)]
  d=best
  report('STEP',**d,k=k,step=gain,mem=memory(),elapsed=time.monotonic()-start)
 del P,Q;gc.collect()
 path=Path('motion-and-metric.npz')
 np.savez(path,**{'node'+str(k):u for k,u in enumerate(x)})
 report('HASH',sha=hashlib.sha256(path.read_bytes()).hexdigest())
 V=Physical(cfg,src,rest,src[-1],255,2,grid,False)
 a=measure(V,20,True);V.update(x);b=measure(V,20,True)
 report('VERIFY',initial=a,final=b,elapsed=time.monotonic()-start,mem=memory())
if __name__=='__main__':main()
