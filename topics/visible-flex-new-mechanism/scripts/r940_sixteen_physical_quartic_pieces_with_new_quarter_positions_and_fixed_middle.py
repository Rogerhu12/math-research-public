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

def interpolate(F,D,mid,Fset,Dset,s,j):
 G=F.G[0];Q=D.G[0]
 Y=combination(Fset,s);X=combination(Dset,s)
 p=score(D,X)
 best=cost(p);x=np.zeros(G.n)
 report('INITIAL',link=j,s=s,**p)
 pars=[(.0015,.18,20,.01),(.00024,.25,25,.0085),(.000043,.43,32,.0048),
       (.000009,.55,39,.004),(.000002,.65,48,.002)]
 for k,(mu,rho,n,w) in enumerate(pars):
  z,steps,cuts=solve(G,F.R,Y,mu,rho,n,w)
  L=Q.apply(z)
  alpha=0.
  for a in [1.,.67,.42,.22,.12,.054,.021]:
   trial=score(D,X+a*L)
   if cost(trial)<best:
    alpha=a;p=trial;best=cost(trial)
    if a==1.:break
   elif alpha:break
  if alpha:
   x+=alpha*z;X+=alpha*L;Y+=alpha*G.apply(z)
 report('TRAIN',link=j,s=s,elapsed=time.monotonic()-start,**p)
 return x

def audit(cfg,source,grid,wide,coeff,az,off,corrections,div):
 D=Family(cfg,source,source[-1],az,off,grid,False)
 Q=Triple(D,grid,wide,coeff)
 glob=np.zeros((2,5,4))
 spans=[]
 for j in range(8):
  base=Q.take(j)
  new=[Q.G.apply(x) for x in corrections[j]]
  local=np.zeros_like(glob)
  for k in range(div+1):
   s=k/div
   for mode,V in enumerate([combination(base,s),quarter_value(base,new,s)]):
    p=score(D,V)
    for key,entry in enumerate([p['ppm'],p['focal'],p['ppm'] if 4*k%div==0 else 0.,-p['height']+1.,-p['cylinder']+1.]):
     pos=p['at_focal'] if key==1 else p['at']
     if local[mode,key,0]<entry:local[mode,key]=[entry,j+s,*pos]
     if glob[mode,key,0]<entry:glob[mode,key]=[entry,j+s,*pos]
  if az>300:
   data=control(D,base,new,12);report("CONTROLS",j=j,az=az,price=data,elapsed=time.monotonic()-start)
  report('SPAN',az=az,j=j,quad=local[0,:3,:2].tolist(),quartic=local[1,:3,:2].tolist(),elapsed=time.monotonic()-start)
 report('ALL',az=az,off=off,div=div,quad=glob[0].tolist(),quartic=glob[1].tolist(),
     mem=memory(),elapsed=time.monotonic()-start)

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 source=load_source(cfg)
 coeff=reload_midpoints()
 grid=design(cfg,source,4,52);wide=design(cfg,source,3,80)
 F=Family(cfg,source,grid['knots'],134,2,grid,True)
 D=Family(cfg,source,source[-1],220,2,grid,False)
 P=Triple(F,grid,wide,coeff);Q=Triple(D,grid,wide,coeff)
 result=[]
 for j in range(8):
  X=P.take(j);Y=Q.take(j)
  result.append([interpolate(F,D,coeff,X,Y,s,j) for s in [.25,.75]])
 del F,D,P,Q,X,Y
 gc.collect()
 np.save('quarters.npy',np.asarray(result),allow_pickle=False)
 report('HASH',sha=hashlib.sha256(Path('quarters.npy').read_bytes()).hexdigest())
 for az,off,n in [(180,2,12),(363,3,20)]:
  audit(cfg,source,grid,wide,coeff,az,off,result,n)
  gc.collect()
if __name__=='__main__':main()
