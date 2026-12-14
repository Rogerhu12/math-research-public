"""Fit all physical quartics and one common symmetric target through the
actual control positions. Quantities in this experiment are sampled.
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


class Target:
 def __init__(self,D,N=96,M=112):
  # Coordinates in the frame obtained by Gram-Schmidt on the fixed original central pose.
  # The off-diagonal slot is scaled by sqrt(2). It is odd at each coordinate mirror.
  def powers(x,n,span,mirror):
   i,l,r,v=assemble(x,n,span)
   w=np.arange(len(x)+1)*4
   B=[]
   for odd in [False,True]:
    owner=i.copy()
    z=v[0].copy()
    if odd:
     z[l]*=-1
     z[i==0]=0.
    if mirror:
     q=owner>n//2
     owner[q]=n-owner[q]
     if odd:
      z[q]*=-1
      z[r]*=-1
      z[i==n]=0.
      z[owner==n//2]=0.
     cols=n//2+1
    else:
     z[i>n-4]=0.
     cols=n+1
    U=sp.csr_matrix((z.ravel(),owner.ravel(),w),shape=(len(x),cols))
    U.sum_duplicates();U.eliminate_zeros();B.append(U)
   return B
  f=powers(D.N.v,N,1.,False)
  g=powers(D.N.phi,M,np.pi/2,True)
  R=[sp.kron(a,b,format='csr') for a,b in zip(f,g)]
  self.M=[R[0],R[1],R[0]];self.n=3*R[0].shape[1];self.shape=D.test.geometry
 def field(self,v):
  return np.stack([(u@b).reshape(self.shape) for u,b in zip(self.M,np.split(v,3))])
 def matrix(self,I,J):
  q=I*self.shape[1]+J
  return [a[q] for a in self.M]
def lagrange(s):
 a,b,c=moving(s)
 d=1.-s
 def left(u):return (1.-u)*(1.-2.*u)*(1.-4.*u)*(1.-4.*u/3.)
 return np.array([left(s),a,b,c,left(d)])
class Movie:
 def __init__(self,cfg,source,rest,grid,sites,az,off,fit):
  D=self.D=Family(cfg,source,sites,az,off,rest[1],False)
  self.C=Cart(D,grid,fit,False)
  self.T=Target(D)
  self.X=[]
  for j in range(8):
   Q=set_curve(D,rest,j)
   if self.X:assert np.max(abs(Q.t(0.)-self.X[-1]))<1.e-10
   else:self.X.append(Q.t(0.))
   self.X.extend([Q.t(t) for t in (.25,.5,.75,1.)])
  self.H=self.T.field(np.zeros(self.T.n))
  self.dim=self.C.n*31+self.T.n
  assert len(self.X)==33
 def t(self,j,s):
  if round(4*s)==4*s:return self.X[4*j+round(4*s)]
  return sum(a*X for a,X in zip(lagrange(s),self.X[4*j:4*j+5]))
 def steps(self,x):
  z=x[:31*self.C.n].reshape(31,-1)
  return [None]+[self.C.apply(a) for a in z]+[None],self.T.field(x[31*self.C.n:])
 def update(self,x):
  d,u=self.steps(x)
  self.H+=u
  for i in range(1,32):
   before=gap(self.X[i])
   self.X[i]+=d[i]
   assert abs(gap(self.X[i])-before)<1.e-11
 def check(self,n):
  h=normop(self.H).max();assert h<.5
  mx=np.zeros(8);f=np.zeros(8)
  a=np.zeros(8);b=np.zeros(8)
  rms=0.;nt=0
  for j in range(8):
   for s in np.arange(n+1)/n:
    X=self.t(j,s)
    e=err(*whiten(X,self.D.mult))-self.H
    z=normop(e).max()*1.e6/(1.-h)
    r=frame(self.D.R,X)[0].max()
    if z>mx[j]:mx[j]=z;a[j]=s
    if r>f[j]:f[j]=r;b[j]=s
    rms+=np.sum(e**2);nt+=e[0].size
  return dict(peak=mx.max(),focus=f.max(),per=mx.tolist(),foci=f.tolist(),
    rms=1.e6*np.sqrt(rms/nt),target=h*1.e6,at=a.tolist(),at_focus=b.tolist())
def criterion(p):
 return p['peak']+.24*p['rms']+13000.*max(0.,p['focus']-.998)
def pressure(P,j,s,goal,guard,cap,weight):
 X=P.t(j,s)
 E,F=whiten(X,P.D.mult)
 r=err(E,F)-P.H
 z=normop(r).ravel()*1.e6
 cand=np.argpartition(-z,cap-1)[:cap]
 cand=cand[z[cand]>goal]
 I,J=np.unravel_index(cand,r.shape[1:])
 o=I.size
 a,b,c=r[:,I,J]
 sign=np.where(a+c>=0,1.,-1.)
 t=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u,v=np.cos(t),np.sin(t)
 M=2*sign*(u*E[:,I,J]+v*F[:,I,J])
 A,B,C=P.D.mult
 d=u*A[I,J]+v*B[I,J];e=v*C[I,J]
 W=sum(BB.multiply((m*V)[:,None]) for k,m in [(1,d),(2,e)] for BB,V in zip(selected(P.C,k,I,J),M)).tocsr()
 H=sp.hstack([U.multiply((-sign*vv)[:,None]) for U,vv in zip(P.T.matrix(I,J),[u*u,np.sqrt(2.)*u*v,v*v])],format='csr')
 K,p=focus_rows(P.D.R,P.C,X,guard)
 if len(p)>cap:
  ids=np.argpartition(-p,cap-1)[:cap]
  K=K[ids];p=p[ids]
 take=p>-.001
 K=K[take];p=p[take]
 X=sp.vstack([W,K*weight],format='csr');X.eliminate_zeros()
 L=sp.vstack([H,sp.csr_matrix((len(p),P.T.n))],format='csr')
 cols=[]
 for k,coeff in enumerate(lagrange(s)):
  idx=j*4+k
  if idx==0 or idx==32 or coeff==0.:continue
  T=X.tocoo();cols.append((T.row,T.col+(idx-1)*P.C.n,T.data*coeff))
 T=L.tocoo();cols.append((T.row,T.col+31*P.C.n,T.data))
 rows,columns,vals=[np.concatenate(x) for x in zip(*cols)]
 Y=sp.csr_matrix((vals,(rows,columns)),shape=(X.shape[0],P.dim))
 return Y,np.r_[z[cand]-goal,1.e6*weight*p]
def propose(P,Q,current,decay,mu,w,g,cap,steps,scale):
 rows=[];vec=[]
 for j in range(8):
  for s in sorted(set(list(np.arange(17)/16)+[current['at'][j],current['at_focus'][j]])):
   W,x=pressure(Q,j,s,decay*current['peak'],g,cap,w)
   if len(x):rows.append(W);vec.append(x)
 A=sp.vstack(rows,format='csr');b=np.concatenate(vec)
 G=P.C
 keep=np.ones(G.n)
 keep[G.mark.indices]=0.
 keep[-3]=0.
 S=sp.diags(keep,format='csr')
 lock=sp.diags(1.-keep,format='csr')
 solvers=[];seed=[]
 del rows,vec
 for i in range(1,32):
  Z=P.X[i]
  B=lin(G,Z,G.mult)
  C=A[:,(i-1)*G.n:i*G.n]
  H=sum(U.T@U for U in B)+mu*G.reg+.001*(C.T@C)
  L=factor(S@H@S+lock)
  R=err(*whiten(Z,P.D.mult))-P.H
  seed.append(sum(U.T@v.ravel() for U,v in zip(B,R)))
  solvers.append(lambda x,inv=L:keep*inv(keep*x))
  del B,C,H
 for i,M in enumerate(P.T.M):
  L=factor((M.T@M+sp.eye(M.shape[1])*.1)*scale)
  solvers.append(lambda x,inv=L:inv(x))
  seed.append(np.zeros(M.shape[1]))
 def inv(x):
  a=np.split(x[:31*G.n],31)+np.split(x[31*G.n:],3)
  return np.concatenate([q(b) for q,b in zip(solvers,a)])
 startx=inv(np.concatenate(seed))*(-.065)
 delta,it,violation=find(inv,A,b+A@(startx*1.e6),.0004,steps)
 y=startx+delta
 assert np.max(np.abs(y[:31*G.n].reshape(31,G.n)[:,keep==0]))==0.
 report('ROWS',count=len(b),nnz=A.nnz,it=it,violation=violation,n=P.dim,raw=np.max(abs(y)),elapsed=time.monotonic()-start,mem=memory())
 return y
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src=load_source(cfg)
 grid=design(cfg,src,4,52)
 wide=design(cfg,src,3,80)
 trace,points=restore()
 rest=grid,wide,reload_midpoints(),quarters(),trace,points
 P=Movie(cfg,src,rest,grid,grid['knots'],114,2,True)
 Q=Movie(cfg,src,rest,grid,src[-1],238,1,False)
 z=np.zeros(P.dim)
 current=Q.check(16)
 report('INITIAL',**current,mem=memory(),elapsed=time.monotonic()-start)
 for k,(r,mu,w,g,cap,steps,scale) in enumerate([
   (.765,.005,.001,.9965,260,86,6.),(.77,.0016,.0015,.9972,325,105,4.),
   (.82,.00048,.0016,.9975,420,118,3.),(.86,.00015,.0018,.9978,550,138,3.)]):
  y=propose(P,Q,current,r,mu,w,g,cap,steps,scale)
  best=current;rate=0.;last=0.
  for a in [1.,.64,.36,.19,.09,.04,.015]:
   Q.update(y*(a-last));last=a
   p=Q.check(16)
   if criterion(p)<criterion(best):
    best=p;rate=a
    if a==1.:break
   elif rate:break
  Q.update(y*(rate-last));z+=rate*y;P.update(rate*y)
  current=best
  report('STEP',k=k,rate=rate,**current,mem=memory(),elapsed=time.monotonic()-start)
 del P,Q
 gc.collect()
 np.savez('motion-and-metric.npz',x=z)
 report('HASH',sha=hashlib.sha256(Path('motion-and-metric.npz').read_bytes()).hexdigest())
 V=Movie(cfg,src,rest,grid,src[-1],-480,2,False)
 initial=V.check(24)
 V.update(z)
 final=V.check(24)
 report('VERIFY',initial=initial,final=final,mem=memory(),elapsed=time.monotonic()-start)
 report('DONE',mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
