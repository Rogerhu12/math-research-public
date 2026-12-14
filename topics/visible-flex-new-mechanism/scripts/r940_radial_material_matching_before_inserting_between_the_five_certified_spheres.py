"""Transfer interior positions from the seventeen-pose movie into the one-ppm anchors.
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


def minimum(u):
 x=u.x
 return min(np.min(u(x,1)),np.min(u(x[:-1],1)+np.diff(x)*u(x[:-1],2)*.5))

def at_radial(cfg,src,new,knots,u,grid):
 v=new.N.v
 az=len(new.N.phi)-1
 r=CubicSpline(knots,u,bc_type='natural')
 assert minimum(r)>.15
 w=r(v);w[0]=0.
 assert np.min(np.diff(w))>0. and w[-1]<1.
 old=Family(cfg[0],src[0],np.r_[w,1.],az,1,grid,False)
 assert np.max(abs(old.N.v-w))<1.e-12
 return old,r

def remap(old,r,v):
 a=r(v,1)[:,None];b=((1.-r(v))/(1.-v))[:,None]
 g=(r(v,2)/old.N.L)[:,None]
 for X in old.Y:
  X[3]=a*a*X[3]+g*X[1]
  X[4]*=a*b;X[5]*=b*b
  X[1]*=a;X[2]*=b
 return dict(zip(old.ids,old.Y))

def fit_chart(cfg,src,sites,grid):
 knots=np.array(grid['knots'])
 new=Family(cfg[1],src[1],sorted(set(sites[::2])|{1.}),112,1,grid,False)
 v=new.N.v
 assert v[0]==0.
 L=new.N.L
 J=CubicSpline(knots,np.eye(len(knots))[:,1:-1],bc_type='natural')
 P=J(v);Q=J(v,1)
 weights=np.sqrt(1.-v)
 u=knots.copy();N=len(v)
 for step in range(10):
  old,r=at_radial(cfg,src,new,knots,u,grid)
  a=r(v,1)[:,None];b=((1.-r(v))/(1.-v))[:,None]
  C=np.zeros((5,N))
  E=np.zeros((2,N))
  reg=[.0025,.008,.018,.035,.06,.1,.15,.19,.24,.25][step]
  for j,Y in zip(new.ids,new.Y):
   X=old.Y[old.ids.index(j)]
   for k,(base,x,y) in enumerate([(X[0]-Y[0],L*X[1],0.*X[1]),
      (a*X[1]-Y[1],a*L*X[3],X[1]),(b*X[2]-Y[2],b*L*X[4],0.*X[1])]):
    f=1. if not k else reg*reg
    C+=f*np.array([dot(x,x),dot(x,y),dot(y,y),dot(base,x),dot(base,y)]).mean(axis=2)
    E[int(k>0)]+=dot(base,base).mean(axis=1)
  h,i,j,s,t=[x*weights for x in C]
  H=P.T@(h[:,None]*P)+Q.T@(j[:,None]*Q)+P.T@(i[:,None]*Q)+Q.T@(i[:,None]*P)
  B=P.T@s+Q.T@t
  z=np.linalg.solve(H+np.eye(H.shape[0])*1.e-7,-B)
  f=1.
  while f>1.e-5:
   W=u.copy();W[1:-1]+=f*z
   if minimum(CubicSpline(knots,W,bc_type='natural'))>.2:break
   f*=.5
  u=W
  report('CHART',step=step,position=np.sqrt(E[0].mean()/3),derivative=np.sqrt(E[1].mean()/3),
     drift=np.max(abs(u-knots)),min_rate=minimum(CubicSpline(knots,u,bc_type='natural')),elapsed=time.monotonic()-start)
 return u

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
  self.now=new=Family(cfg[1],sources[1],sites,az,off,grid,fit)
  self.old,r=at_radial(cfg,sources,new,grid['knots'],radial,grid)
  old=self.old
  self.A=remap(old,r,new.N.v)
  self.B=dict(zip(new.ids,new.Y))
  assert np.array_equal(new.N.phi,old.N.phi)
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

def main():
 global radial
 cfg=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 src=load_source(cfg[0]),restore(cfg[1])
 all_sites=sorted(set(src[0][-1])|set(src[1][-1]))
 grid=dict(knots=sorted(set(cfg[1]['knots'])|set(src[0][-1][::4])|{1}),angular=52)
 radial=fit_chart(cfg,src,all_sites,grid)
 r=CubicSpline(grid['knots'],radial,bc_type='natural')
 from scipy.optimize import brentq
 moved=[brentq(lambda x:r(x)-s,0.,1.) for s in src[0][-1][1:-1]]
 fixed=sorted(set(src[1][-1])|set(grid['knots']))
 all_sites=sorted(fixed+[v for v in moved if np.min(np.abs(np.asarray(fixed)-v))>1.e-10])
 F=Bridge(cfg,src,grid['knots'],134,2,grid,True)
 D=Bridge(cfg,src,all_sites,207,1,grid,False)
 report('START',M=F.G.n,sites=len(all_sites),memory=memory(),elapsed=time.monotonic()-start)
 for i in D.B:
  p=D.A[i]-D.B[i]
  report('ANCHOR',i=i,old=gap(D.A[i]),new=gap(D.B[i]),metrics=score(D.now,D.B[i]),legacy=score(D.now,D.A[i]),
         shift=np.sqrt(dot(p[0],p[0])).max(),diff=normop(quad(*whiten(p,D.G.mult))).max()**.5)
 ids=[2,4,6,11,14,16];records=[];coeff=[]
 for i in ids:
  T,P,Q=D.point(i)
  choices=[]
  for u,v in [(0.,0.),(1.,0.),(0.,1.),(.5,0.),(.5,.5),(.75,.25),(.25,.75)]:
   p=score(D.now,T+u*P+v*Q);choices.append([cost(p),u,v,p['ppm'],p['focal']])
  options=[min(choices)]
  if options[0][1]!=1.:options.append(choices[1])
  report('INITIAL',i=i,choices=choices)
  win=np.inf
  for ii,(_,u,v,*_) in enumerate(options):
   Y=F.pose(i,u,v)
   X=T+u*P+v*Q
   x=np.zeros(F.G.n)
   p=score(D.now,X);best=cost(p)
   pars=[(.005,.08,18,.024),(.002,.14,22,.018),(.00065,.18,28,.009),(.00016,.29,33,.007),
         (.000057,.44,38,.0048),(.000018,.49,45,.004),(.000006,.58,52,.003),(.0000015,.65,62,.002)]
   for k,(mu,rho,n,w) in enumerate(pars):
    z,steps,cuts=solve(F.G,F.now.R,Y,mu,rho,n,w)
    L=D.G.apply(z)
    alpha=0.
    for s in [1.,.72,.5,.33,.2,.125,.068,.033,.013,.006,.002]:
     q=score(D.now,X+s*L)
     if cost(q)<best:
      alpha=s;p=q;best=cost(q)
      if s==1.:break
     elif alpha:break
    if alpha:
     Y+=alpha*F.G.apply(z);X+=alpha*L;x+=alpha*z
    report('STEP',i=i,option=ii,k=k,a=alpha,**p)
    if not alpha and k>=5:break
   if best<win:
    win=best;select=[u,v];keep=x.copy()
   report('TRAIN',i=i,u=u,v=v,elapsed=time.monotonic()-start,**p)
  records.append(select);coeff.append(keep)
  gc.collect()
 del F,D,Y,X,T,P,Q
 gc.collect()
 np.savez('radial-insertions.npz',radial=radial,ids=np.array(ids),modes=np.array(records),cartesian=np.array(coeff))
 report('HASH',sha=hashlib.sha256(Path('radial-insertions.npz').read_bytes()).hexdigest())
 V=Bridge(cfg,src,all_sites,371,3,grid,False)
 for i,(u,v),x in zip(ids,records,coeff):
  initial=V.pose(i,u,v)
  d=V.G.apply(x)
  report('VERIFY',i=i,u=u,v=v,initial=score(V.now,initial),final=score(V.now,initial+d),shift=np.sqrt(dot(d[0],d[0])).max())
 report('DONE',mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
