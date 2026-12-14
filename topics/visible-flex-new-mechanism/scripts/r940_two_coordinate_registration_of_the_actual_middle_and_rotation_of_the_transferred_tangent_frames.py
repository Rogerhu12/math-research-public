"""Fit two-coordinate material registration and rotate moving frames between the two real inputs.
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
 I=np.flatnonzero(f>.962)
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
  if normop(z2).max()>.018:
   if not k:X=z
   break
  if k<5 or k%3==0:squared=z2
  X=z
  rate=1.52
  p+=rate*(E+np.array([(P@z).reshape(G.shape) for P in B])+squared-yes)
  q+=rate*(e+J@z-f)
 return X,k+1,len(e)


def restore(f):
 def read(item):
  p=Path('five-data')/item['input']
  assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha']
  return np.load(p,allow_pickle=False)
 p=read(f['sources'][0]);base=read(f['sources'][1])
 history=[]
 for j,w in enumerate(f['corrections']):
  grid=dict(knots=sorted(set(f['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return p,history,np.zeros(8),sites

class Bridge:
 def __init__(self,cfg,sources,sites,az,off,grid,fit):
  self.old=old=Family(cfg[0],sources[0],sites,az,off,grid,False)
  self.now=new=Family(cfg[1],sources[1],sites,az,off,grid,fit)
  self.A=dict(zip(old.ids,old.Y))
  self.B=dict(zip(new.ids,new.Y))
  assert np.array_equal(new.N.phi,old.N.phi) and np.array_equal(old.N.v,new.N.v)
  assert abs(gap(self.B[0])-.89645173269745)<1.e-10
  self.G=new.G[0]
  u=np.array([gap(X) for X in new.Y]);u[-1]=0.
  signed=np.r_[-u[:-1],u]
  order=np.argsort(signed)
  self.spline=CubicSpline(signed[order],np.eye(len(signed))[order],axis=0)
 def point(self,k):
  a,b=((0,9) if k<9 else (9,18))
  lam=(gap(self.A[k])-gap(self.A[b]))/(gap(self.A[a])-gap(self.A[b]))
  def linear(S):return lam*S[a]+(1.-lam)*S[b]
  T=linear(self.B)
  U=self.A[k]-linear(self.A)
  y=gap(T);w=self.spline(y)
  V=sum(z*x for z,x in zip(w[2:],self.now.Y))
  R=sum(z*x for z,x in zip(w[:2],self.now.Y[:2]))
  V+=np.array([1.,1.,-1.,1.,-1.,1.])[:,None,None,None]*R[:,[1,0,2],:,::-1]
  assert abs(gap(U))<1.e-10 and abs(gap(V)-y)<1.e-10
  return T,U,V-T
 def pose(self,k,u,v):
  T,P,Q=self.point(k)
  return T+u*P+v*Q

from scipy.interpolate import RectBivariateSpline

class Table:
 def __init__(self,D,values):
  r,p=D.N.v,D.N.phi
  assert r[0]==p[0]==0
  nr,nc=8,10
  u=np.r_[-r[nr:0:-1],r,2.-r[:-1-nr:-1]]
  t=np.r_[-p[nc:0:-1],p,np.pi-p[-2:-2-nc:-1]]
  self.spl=[]
  for i,a in enumerate(values):
   hi=-1. if i<2 else 1.
   y=np.vstack([(-hi)*a[nr:0:-1],a,hi*a[:-1-nr:-1]])
   ext=np.hstack([(-1. if i==1 else 1.)*y[:,nc:0:-1],y,(-1. if i==0 else 1.)*y[:,-2:-nc-2:-1]])
   self.spl.append(RectBivariateSpline(u,t,ext,s=0))
 def at(self,r,p,i,j):
  return np.array([g.ev(r,p,dx=i,dy=j) for g in self.spl])

def section(T,v,p,target):
 r=T.at(v,p,0,0)-target
 x=T.at(v,p,1,0);y=T.at(v,p,0,1)
 a=dot(x,x)+dot(r,T.at(v,p,2,0))
 b=dot(x,y)+dot(r,T.at(v,p,1,1))
 c=dot(y,y)+dot(r,T.at(v,p,0,2))
 d=a*c-b*b
 assert np.all(a>0) and np.all(d>0)
 def inv(l,m):return np.array([(c*l-b*m)/d,(a*m-b*l)/d])
 return inv(dot(r,x),dot(r,y)),lambda z:inv(dot(x,z),dot(y,z)),r

class Registration:
 def __init__(self,F):
  self.F=F
  N=F.old.N
  X=F.B[18]
  u,p=np.broadcast_arrays(N.v[:,None],N.phi)
  v=u.copy();q=p.copy()
  A=Table(F.old,F.A[18][0])
  for l in range(6):
   du,_,_=section(A,v,q,X[0])
   r=np.maximum(1.-u,1.e-7)
   v=np.clip(v-du[0],0.,1.-.1*r)
   q=np.clip(q-du[1],0.,np.pi/2)
  du,solve,r=section(A,v,q,X[0])
  self.v,self.q=v,q
  self.J=[solve(M) for M in X[1:3]]
  (a,b),(c,d)=self.J
  jac=(a*d-b*c)*(1.-v)*N.L*N.C
  report("MAP",radial=np.max(np.abs(v-u)),angle=np.max(np.abs(q-p)),jac=[jac.min(),jac.max()],
     residual=np.max(np.abs(du)),distance=np.sqrt(dot(r,r)).max())
  D=F.G
  self.D=D
  maps=D.maps
  self.rhs=[]
  H=4.e-3*D.reg
  for k,scale in ((0,2.),(1,1.),(2,1.)):
   for i,A in enumerate(maps[k]):
    H+=scale*(A.T@A)
    self.rhs.append(A.T*scale)
  self.L=factor(H)
  z=D.mark.toarray().ravel();h=self.L(z)
  self.project=lambda x:x-h*((z@x)/(z@h))
 def pull(self,X):
  T=Table(self.F.old,X[0])
  z=T.at(self.v,self.q,0,0)
  x=T.at(self.v,self.q,1,0)
  y=T.at(self.v,self.q,0,1)
  return np.array([z]+[a*x+b*y for a,b in self.J])
 def lift(self,R):
  q=sum(A@x.ravel() for A,x in zip(self.rhs,R.reshape((9,-1))))
  return self.project(self.L(q))

def rotation(X):
 u,v=whiten(X,create(None,X))
 return np.stack([u,v,cross(u,v)],axis=1)
def rotate(A,B,C):
 # A B^T C. Indices run in ambient coordinates, then frame columns.
 return np.einsum("ip...,jp...,jq...->iq...",A,B,C,optimize=True)
def reconstruct(A,m):
 x,y=A[:,0],A[:,1]
 x=x/np.sqrt(dot(x,x))
 y=y-x*dot(x,y)
 y=y/np.sqrt(dot(y,y))
 a,b,c=m
 u=x/a
 return np.array([u,(y-b*u)/c])

def starts(F,R,k):
 a,b=((0,9) if k<9 else (9,18))
 lam=(gap(F.A[k])-gap(F.A[b]))/(gap(F.A[a])-gap(F.A[b]))
 T,P,Q=F.point(k)
 X=T+P
 dP=R.pull(P)
 yield "direct",np.zeros(F.G.n)
 yield "pull",R.lift(dP-P[:3])
 # Two multiplication orders with the same actual new middle metric.
 J=R.pull(F.A[k])
 U=rotation(J)
 pairs=[]
 for i,z in [(a,lam),(b,1.-lam)]:
  Y=rotation(R.pull(F.A[i]))
  W=rotation(F.B[i])
  pairs.append((z,rotate(W,Y,U),rotate(U,Y,W)))
 for j,tag in [(1,"world"),(2,"material")]:
  A=sum(row[0]*row[j] for row in pairs)
  Y=dP-P[:3]
  Y[1:]=reconstruct(A,F.G.mult)-X[1:3]
  yield tag,R.lift(Y)

def main():
 cfg=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 src=load_source(cfg[0]),restore(cfg[1])
 all_sites=sorted(set(src[0][-1])|set(src[1][-1]))
 grid=dict(knots=sorted(set(cfg[1]['knots'])|set(src[0][-1][::3])|{1}),angular=80)
 F=Bridge(cfg,src,grid['knots'],160,2,grid,True)
 D=Bridge(cfg,src,all_sites,254,1,grid,False)
 R=Registration(F)
 report("START",M=F.G.n,sites=len(all_sites),memory=memory(),elapsed=time.monotonic()-start)
 for k in D.B:
  A=R.pull(F.A[k])
  X=F.B[k]
  Y=X.copy();Y[:3]=A
  report("ANCHOR",i=k,before=np.sqrt(normop(quad(*whiten(F.A[k]-X,F.G.mult))).max()),
    after=np.sqrt(normop(quad(*whiten(Y-X,F.G.mult))).max()),
    metric=1.e6*normop(err(*whiten(Y,F.G.mult))).max())
 ids=[2,4,6,11,14,16];records=[];coeff=[]
 for i in ids:
  X=D.pose(i,1.,0.);Y=F.pose(i,1.,0.)
  choices=[]
  for name,w in starts(F,R,i):
   p=score(D.now,X+D.G.apply(w))
   report("INITIAL",i=i,name=name,**p)
   choices.append((cost(p),name,w))
  tag=None
  best=np.inf
  for _,name,w in sorted(choices)[:2]:
   V=X+D.G.apply(w)
   M=Y+F.G.apply(w)
   x=w.copy()
   p=score(D.now,V);current=cost(p)
   pars=[(.004,.09,19,.027),(.001,.13,23,.017),(.00032,.22,27,.013),(.00008,.33,31,.009),
         (.000024,.39,40,.005),(.000008,.51,53,.004),(.000002,.57,62,.003),(.0000006,.65,72,.002)]
   for k,(mu,rho,n,g) in enumerate(pars):
    z,steps,cuts=solve(F.G,F.now.R,M,mu,rho,n,g)
    L=D.G.apply(z)
    alpha=0.
    for s in [1.,.72,.5,.33,.2,.125,.068,.033,.013,.006,.002]:
     q=score(D.now,V+s*L)
     if cost(q)<current:
      alpha=s;p=q;current=cost(q)
      if s==1.:break
     elif alpha:break
    if alpha:
     M+=alpha*F.G.apply(z);V+=alpha*L;x+=alpha*z
    if not alpha and k>=5:break
   if current<best:
    best=current;tag=name;keep=x.copy()
   report("TRAIN",i=i,name=name,elapsed=time.monotonic()-start,**p)
  records.append(tag);coeff.append(keep)
  gc.collect()
 del F,D,Y,X,R,V,M
 gc.collect()
 np.savez("pull-directions.npz",ids=np.array(ids),tag=np.array(records),cartesian=np.array(coeff))
 report('HASH',sha=hashlib.sha256(Path("pull-directions.npz").read_bytes()).hexdigest())
 V=Bridge(cfg,src,all_sites,371,3,grid,False)
 for i,tag,x in zip(ids,records,coeff):
  initial=V.pose(i,1.,0.)
  d=V.G.apply(x)
  report("VERIFY",i=i,choice=tag,initial=score(V.now,initial),final=score(V.now,initial+d),shift=np.sqrt(dot(d[0],d[0])).max())
 report('DONE',mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
