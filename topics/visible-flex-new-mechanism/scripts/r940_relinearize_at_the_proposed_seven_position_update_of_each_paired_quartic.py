"""Couple seven interior poses of two genuine quartics, fixing both ends and the three axial intercepts.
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
 glob=np.array([0.,0.,-1.e30,-1.e30])
 for first in range(0,D.N.v.size,16):
  sl=slice(first,first+16)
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
   return normop(Z.transpose(1,0,2,3)).max(axis=0) if op else Z[:,0].max(axis=0)
  delta=hull(0,3,True)
  assert delta.max()<.25
  focal=hull(3,6,True)/(1.-delta)**2
  height=hull(6,7,False)
  support=hull(7,8,False)+hull(8,9,False)/(1.-delta)
  glob=np.maximum(glob,[delta.max()*1.e6,focal.max(),height.max(),support.max()])
 return glob.tolist()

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
   for a,F in zip(extension(s),fields):X+=(step*a)*F
  q=score(D.D,X)
  if q['ppm']>peak:peak=q['ppm'];where[0]=s
  if q['focal']>focal:focal=q['focal'];where[1]=s
  rms+=q['rms']**2;cnt+=1
  fp+=max(0.,q['focal']-.996)**2
 rms=np.sqrt(rms/cnt)
 penalty=np.sqrt(fp/cnt)+max(0.,focal-.996)
 return peak+.46*rms+3400.*penalty,dict(peak=peak,focal=focal,rms=rms,where=where)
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

def extension(s):
 a=0 if s<=.5 else 1
 t=2*s-a
 # Interior Lagrange cardinals on one half. The midpoint is shared.
 def w(t):return (1.-t)*(1.-2.*t)*(1.-4.*t)*(1.-4.*t/3.)
 v=np.zeros(9)
 v[4*a:4*a+5]=np.r_[w(t),moving(t),w(1.-t)]
 assert abs(np.sum(v)-1)<1.e-9
 return v[1:-1]

class Joined:
 def __init__(self,D,controls,j,shape,fit):
  grid,wide,coeff,q,trace,points=controls
  self.Q=Curve(D,grid,wide,coeff,q,wide,j,False)
  self.Q.update(trace[j])
  self.Q.anchor(points)
  self.D=D
  self.C=Cart(D,shape,fit,False)
  self.extra=[np.zeros_like(self.Q.base[0]) for _ in range(7)]
 def t(self,s):
  X=self.Q.t(s)
  for a,Y in zip(extension(s),self.extra):
   if a:X+=a*Y
  return X
 def update(self,z,a=1.):
  for v,x in zip(self.extra,z):v+=a*self.C.apply(x)
 def at(self,z):
  return [self.C.apply(x) for x in z]

def stage(J,D,times,target,w,mu,guard):
 G=J.C;C=D.C
 C.G=[C]
 def new(mat,step,limit,count,iteration):
  rows=[];rhs=[]
  for s in times:
   X=D.t(s)
   if mat is not None:
    for c,Y in zip(extension(s),mat):
     if c:X+=c*Y
   M,a=metric(C,X,target,limit)
   K,b=focus_rows(D.D.R,C,X,guard)
   if len(b)>count:
    idx=np.argpartition(-b,count-1)[:count]
    K=K[idx];b=b[idx]
   if iteration and len(b):
    take=b>-.0004;K=K[take];b=b[take]
   block=sp.vstack([M,w*K],format='csr')
   mx=sp.hstack([z*block if z else sp.csr_matrix(block.shape) for z in extension(s)],format='csr')
   rows.append(mx)
   err0=np.r_[a,1.e6*w*b]
   if mat is not None:err0-=mx@step
   rhs.append(err0)
  A=sp.vstack(rows,format='csr');A.eliminate_zeros()
  return A,np.concatenate(rhs)
 A,b=new(None,None,1800,1800,0)
 work=[]
 residual=[]
 keep=np.ones(G.n)
 keep[G.mark.indices]=0.
 keep[-3]=0.
 sel=sp.diags(keep,format='csr')
 lock=sp.diags(1.-keep,format='csr')
 for i,s in enumerate(np.arange(1,8)/8.):
  Y=J.t(s)
  B=lin(G,Y,G.mult)
  Z=A[:,G.n*i:G.n*(i+1)]
  H=sum(M.T@M for M in B)+mu*G.reg+.02*(Z.T@Z)
  L=factor(sel@H@sel+lock)
  E=err(*whiten(Y,J.D.mult))
  residual.append(sum(U.T@v.ravel() for U,v in zip(B,E)))
  del H,B,Z
  work.append(lambda x,inv=L:keep*inv(keep*x))
 def inv(x):
  return np.concatenate([fn(z) for fn,z in zip(work,np.split(x,7))])
 seed=-1.e6*.045*inv(np.concatenate(residual))
 bestscore,p=merit(D,times)
 best=np.zeros((7,G.n))
 for iteration in range(4):
  y,it,res=find(inv,A,b+A@seed,.0025,80)
  v=y.reshape(7,-1)+1.e-6*seed.reshape(7,-1)
  assert np.all(v[:,keep==0]==0.)
  fields=D.at(v)
  merit0=None
  use=0.
  for alpha in [1.,.65,.38,.21,.10,.04]:
   score,r=merit(D,times,fields,alpha)
   if alpha==1.:merit0=r
   if score<bestscore:
    bestscore=score;p=r;best=alpha*v;use=alpha
    if alpha==1.:break
   elif use:break
  report("TRY",k=iteration,outcome=p,raw=merit0,alpha=use,count=len(b),res=res,mem=memory(),elapsed=time.monotonic()-start)
  if iteration==3 or (use==1. and merit0['peak']<=1.05*target):break
  E,e=new(fields,1.e6*v.ravel(),600,520,iteration+1)
  A=sp.vstack((A,E),format='csr')
  b=np.r_[b,e]
  del E,fields
  gc.collect()
 return best,p

def piece(D,j):
 def z(s):return D.t((j+s)*.5)
 a,b,c=z(0.),z(.5),z(1.)
 ans=[a,b,c],[z(.25)-(.375*a+.75*b-.125*c),z(.75)-(.375*c+.75*b-.125*a)]
 assert np.max(abs(quarter_value(*ans,.52)-z(.52)))<1.e-9
 return ans

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg)
 coeff=reload_midpoints()
 q=quarters()
 grid=design(cfg,source,4,52)
 wide=design(cfg,source,3,80)
 trace,points=restore()
 controls=grid,wide,coeff,q,trace,points
 new=wide
 coarse=Family(cfg,source,new['knots'],159,2,new,True)
 train=Family(cfg,source,source[-1],274,2,new,False)
 out=[]
 use=[7,2]
 for j in use:
  F=Joined(coarse,controls,j,new,True)
  D=Joined(train,controls,j,new,False)
  Z=np.zeros((7,F.C.n))
  trials=np.arange(1,24)/24.
  cost,p=merit(D,trials)
  report('INITIAL',j=j,**p)
  for k in range(3):
   target=max(34.,p['peak']*(.85 if k<2 else .89))
   w=[.004,.002,.003][k]
   sites=np.arange(1,20)/20.
   sites=np.unique(np.r_[sites,p['where']])
   y,p=stage(F,D,sites,target,w,[.004,.001,.00024][k],.9972)
   del cost
   D.update(y);F.update(y);Z+=y
   cost,p=merit(D,trials)
   report('STEP',j=j,k=k,mem=memory(),elapsed=time.monotonic()-start,**p)
  out.append(Z)
  del D,F
  gc.collect()
 del coarse,train
 gc.collect()
 np.savez('future-contacts.npz',ids=np.array(use),coeff=np.asarray(out))
 report('HASH',sha=hashlib.sha256(Path('future-contacts.npz').read_bytes()).hexdigest())
 V=Family(cfg,source,source[-1],-269,2,new,False)
 for j,z in zip(use,out):
  Q=Joined(V,controls,j,new,False)
  times=np.arange(49)/48.
  before=merit(Q,times)[1]
  Q.update(z)
  after=merit(Q,times)[1]
  hull=[control(V,*piece(Q,h),12) for h in [0,1]]
  report('VERIFY',j=j,before=before,after=after,hull=hull,elapsed=time.monotonic()-start)
  del Q
  gc.collect()
 report('DONE',mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
