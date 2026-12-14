"""Form a continuous 16-piece movie with independent corrections at all quarter times.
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

def solve(G,R,Y,mu,rho,cycles,w):
 E=err(*whiten(Y,G.mult))
 B=lin(G,Y,G.mult)
 K,d=focus_rows(R,G,Y,.996)
 J=w*K
 e=w*d
 H=sum(P.T@P for P in B)+J.T@J+mu*G.reg
 inv=factor(H)
 del H
 m=G.mark.toarray().ravel()
 l=inv(m);r=l/(l@m)
 WT=J.T.tocsr()
 def adj(z):
  return sum(P.T@q.ravel() for P,q in zip(B,z))
 # Re-evaluate the exact squared metric of the proposed increment.
 p=E.copy();q=e.copy();squared=np.zeros_like(E)
 target=rho*normop(E).max()
 X=np.zeros(G.n)
 for k in range(cycles):
  yes=project(p,target);f=np.minimum(q,0.)
  z=inv(adj(2*yes-p-E-squared)+WT@(2*f-q-e))
  z-=r*(m@z)
  Z=G.apply(z)
  z2=quad(*whiten(Z,G.mult))
  if normop(z2).max()>.004:
   if not k:X=z
   break
  if k<5 or k%3==0:squared=z2
  X=z
  rate=1.52
  p+=rate*(E+np.array([(P@z).reshape(G.shape) for P in B])+squared-yes)
  q+=rate*(e+J@z-f)
 return X,k+1,len(e)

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
def control(D,base,new,div):
 t,W=transfer(16,div)
 glob=np.array([0.,0.,0.,0.,-1.e30,-1.e30]);where=[];coarse=np.zeros(2)
 for first in range(0,D.N.v.size,8):
  sl=slice(first,first+8)
  rho=D.N.radial[sl]
  a,b,c=[v[sl] for v in D.mult]
  B=[v[:,:,sl] for v in base];Q=[v[:,:,sl] for v in new]
  items=[]
  for u in t:
   Y=quarter_value(B,Q,u)
   P,T,S,H,M,J=Y
   E,F=whiten(Y,(a,b,c))
   N=cross(F,E)
   d,e,f=[-D.R*dot(N,v) for v in (H,M,J)]
   form=np.stack([a*a*d,np.sqrt(2.)*a*(b*d+c*e),b*b*d+2*b*c*e+c*c*f])
   height=-T[2]/rho
   support=-dot(P[:2],N[:2])/rho**2
   expense=D.R*dot(N[:2],N[:2])/rho**2
   items.append(np.concatenate([err(E,F),form,np.stack([height,support,expense])]))
  data=np.asarray(items)
  def hull(mincol,maxcol,op):
   Z=(W@data[:,mincol:maxcol].reshape(len(t),-1)).reshape(len(W),maxcol-mincol,*a.shape)
   return Z.transpose(1,0,2,3) if op else Z[:,0].max(axis=0)
  M=hull(0,3,True);delta=normop(M)
  assert delta.max()<.25
  T=hull(3,6,True);numer=normop(T)
  prev=numer.max(axis=0)/(1.-delta.max(axis=0))**2
  simple=numer/(1.-2.*delta)
  # Time-indexed affine lower supports to sqrt(det(G)) G.
  # Packed symmetric rows use (xx,sqrt(2) xy,yy).
  h=.5*(M[0]+M[2])
  c0=1.+h-(1.+delta)*delta**2/(1.+np.sqrt(1.-delta**2))
  a1=M[0]+c0;b1=M[1]/np.sqrt(2.);d1=M[2]+c0
  den=a1*d1-b1*b1
  assert np.min(a1)>0. and np.min(den)>0.
  m0=(T[0]*d1+T[2]*a1-T[1]*M[1])/(2.*den)
  e0=T[0]/a1
  f0=(T[1]/np.sqrt(2.)-e0*b1)/np.sqrt(den)
  focal=np.abs(m0)+np.hypot(e0-m0,f0)
  del M,T,den,c0,a1,b1,d1,m0,e0,f0
  coarse=np.maximum(coarse,[delta[:,::2].max()*1.e6,focal[:,::2].max()])
  if focal.max()>glob[1]:
   it,iv,ia=np.unravel_index(np.argmax(focal),focal.shape)
   where=[it//17,it%17,D.N.v[first+iv],D.N.phi[ia]]
  del numer
  height=hull(6,7,False)
  support=hull(7,8,False)+hull(8,9,False)/(1.-delta.max(axis=0))
  glob=np.maximum(glob,[delta.max()*1.e6,focal.max(),simple.max(),prev.max(),height.max(),support.max()])
 return dict(hull=glob.tolist(),where=where,half=coarse.tolist())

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

def merit(D,sites,fields=None,step=0.):
 peak=0.;focal=0.;rms=0.;fp=0.;cnt=0
 where=[0.,0.];obj=0.
 for s in sites:
  X=D.t(s)
  if fields:
   for a,F in zip(moving(s),fields):X+=(step*a)*F
  q=score(D.D,X)
  if q['ppm']>peak:peak=q['ppm'];where[0]=s
  if q['focal']>focal:focal=q['focal'];where[1]=s
  rms+=q['rms']**2;cnt+=1
  fp+=max(0.,q['focal']-.996)**2
 rms=np.sqrt(rms/cnt)
 penalty=np.sqrt(fp/cnt)+max(0.,focal-.996)
 return peak+.29*rms+1.5e4*penalty,dict(peak=peak,focal=focal,rms=rms,where=where)
def pressures(F,D,times,target,w,mu,guard):
 rows=[]
 rhs=[]
 G=F.C;C=D.C
 # Reuse the sparse material row evaluator for this particular grid.
 C.G=[C]
 cE=[]
 for s in times:
  X=D.t(s)
  M,a=metric(C,X,target,5500)
  K,b=focus_rows(D.D.R,C,X,guard)
  if len(b)>9600:
   idx=np.argpartition(-b,9599)[:9600]
   K=K[idx];b=b[idx]
  block=sp.vstack([M,w*K],format='csr')
  rows.append(sp.hstack([z*block for z in moving(s)],format='csr'))
  rhs.append(np.r_[a,1.e6*w*b])
 A=sp.vstack(rows,format='csr');A.eliminate_zeros()
 b=np.concatenate(rhs)
 del rows
 work=[]
 residual=[]
 p=G.mark.toarray().ravel()
 for k,s in enumerate([.25,.5,.75]):
  Y=F.t(s)
  B=lin(G,Y,G.mult)
  Z=A[:,G.n*k:G.n*(k+1)]
  H=sum(M.T@M for M in B)+mu*G.reg+.012*(Z.T@Z)
  L=factor(H)
  E=err(*whiten(Y,F.D.mult))
  residual.append(sum(U.T@v.ravel() for U,v in zip(B,E)))
  del H,B,Z
  v=L(p)
  work.append(lambda x,inv=L,z=v,o=v/(v@p):inv(x)-o*(z@x))
 def inv(x):
  return np.concatenate([fn(z) for fn,z in zip(work,np.split(x,3))])
 seed=-.13*inv(np.concatenate(residual))
 y,k,r=find(inv,A,b+A@(1.e6*seed),.000025,109)
 return (y+seed).reshape(3,-1),[A.shape[0],A.nnz,k,r]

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

def key(D,Q,n,m):
 def nearest(u,x):
  k=np.minimum(np.searchsorted(x,u),len(x)-1)
  return np.where((k>0)&(np.abs(x[k]-u)>np.abs(x[k-1]-u)),k-1,k)
 I=nearest(np.arange(n+1)/n,D.N.v)
 J=nearest(np.arange(m+1)*(np.pi/2/m),D.N.phi)
 H=[]
 for s in [.25,.5,.75]:
  X=Q.t(s)
  R,S=X[1][:,I,:][:,:,J],X[2][:,I,:][:,:,J]
  V=cross(S,R)
  V/=np.sqrt(dot(V,V))
  V[2,0,:]=0.;V[1,:,0]=0.;V[0,:,-1]=0.
  V[:,n-2:]=0.;V[:,int(.265*n):]=0.;V[:,0,0]=0.;V[:,0,m]=0.
  H.append(V)
 return np.asarray(H)*(D.N.L/n)**2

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

def compact_bound():
 from itertools import product
 from fractions import Fraction
 from math import comb
 # Exact Bernstein norm bound for the sum of the absolute interior cardinals.
 leb=0
 for h in range(8):
  for i in range(5):
   tot=0
   for j in [1,2,3]:
    a=0
    for pick in product([0,1],repeat=4):
     if sum(pick)!=i:continue
     b=Fraction(1)
     for r,k in zip(pick,[k for k in range(5) if k!=j]):
      b*=(Fraction(h+r,2)-k)/(j-k)
     a+=b
    tot+=abs(a)/comb(4,i)
   leb=max(leb,tot)
 assert leb<2
 report("CARDINAL",upper=str(leb))
 sums=np.zeros((8,8))
 for path,sha,n,m,mode,keys in [["physical-local-foci.npz","b28ec752e68f9e0544162985e8c9a0d1beb9dd1f1b4c3c7e63d70d2ea08d20e6",384,240,1,[2,7]],["incremental-local-foci.npz","38793bb79b36b5401e52e3fc4016fab11c313fcd941a3c1b0e707cd036c1f6a9",384,240,0,[2,7]],["six-local-foci.npz","ea655421e7affd66b4b310bfc4375dff3032a3a7e5607d5527192801b3b14b3a",384,240,0,[0,1,3,4,5,6]],["corner-foci.npz","03b8f48b2c7bb7ede535521aa3ede507ac3021100f08715319bf273958dbba55",768,480,2,[7]],["paired-foci.npz","8428dcb3f650fea4f61cfd211508de9fdac491146a2e1c2a0ee2e8e397ee19a3",768,480,2,[1,7]]]:
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  d=np.load(p,allow_pickle=False)
  for j in keys:
   ix=d['ix'+str(j)]
   assert len(ix)==len(np.unique(ix))
   x=d['x'+str(j)]
   h=d['orientation'+str(j)]
   assert x.dtype==h.dtype==np.float64 and np.all(abs(x)<20) and np.all(abs(h)<.001)
   f=np.zeros((3*(n+1)*(m+1),3))
   f[ix,:]=x[:,None]*h
   F=f.reshape(3,n+1,m+1,3).transpose(0,3,1,2)
   if mode==1:
    F[:,:,:2,:2]=0.;F[:,:,:2,-2:]=0.
   if mode==2:
    for axis,col,r in [(0,0,1),(1,-1,-1)]:
     F[:,axis,0,col]=-.5*(F[:,axis,0,col+r]+F[:,axis,1,col])-.25*F[:,axis,1,col+r]
   def has_zero_product(mask):
    # Verify vanishing by checking factors, independently of any floating product.
    for k,l in zip(*np.nonzero(mask.reshape((-1,3))[ix])):
     assert x[k]==0. or h[k,l]==0.
   mask=np.zeros_like(F,dtype=bool)
   mask[:,:,n-2:,:]=True
   mask[:,2,0,:]=True;mask[:,0,:,-1]=True;mask[:,1,:,0]=True
   if mode==0:
    mask[:,:,:2,:2]=True;mask[:,:,:2,-2:]=True
   has_zero_product(mask.transpose(0,2,3,1))
   assert np.max(abs(F))<.001
   # Mirror differences have the same absolute value as the closest one here.
   # If row i is active then rho >= (n-i-2)/n.
   def rate(A,p):
    t=np.max(abs(A[:,:n-2,:]),axis=(0,2))+1.e-16
    r=(n-2-np.arange(n-2,dtype=float))/n
    return np.max(t/r**p)*(1.+1.e-10)
   vals=[rate(F[:,k],1) for k in [0,1]]
   vals+=[n/2*rate(np.diff(F[:,k],axis=1),int(k==2)) for k in range(3)]
   vals+=[2.*m/3*rate(np.diff(F[:,k],axis=2),1+int(k==2)) for k in range(3)]
   sums[j]+=2*np.array(vals)
 report("COMPACT",maxima=[float(v.max()+1.e-12) for v in sums],
    upper=float(np.max(sums)+1.e-12))
 assert np.max(sums)+1.e-12<.010

def main():
 compact_bound()
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg)
 coeff=reload_midpoints()
 q=quarters()
 grid=design(cfg,source,4,52)
 wide=design(cfg,source,3,80)
 trace,points=restore()
 controls=grid,wide,coeff,q,trace,points
 sites=sorted(set(source[-1])|set((np.arange(769)/768).tolist()))
 V=Family(cfg,source,sites,-480,2,wide,False)
 report('GRID',shape=V.test.geometry,mem=memory(),elapsed=time.monotonic()-start)
 for j in [7,6,1,2,0,3,4,5]:
  Q=set_curve(V,controls,j)
  p,q0=packed(Q)
  e=control(V,p,q0,24)
  report('VERIFY',j=j,check=e,mem=memory(),elapsed=time.monotonic()-start)
  del Q,p,q0
  gc.collect()
 report('DONE',mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
