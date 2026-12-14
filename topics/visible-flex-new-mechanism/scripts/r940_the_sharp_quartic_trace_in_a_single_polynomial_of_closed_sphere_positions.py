"""A single quartic in actual positions, with the prescribed sharp angular
solution enforced on the entire waist. The old central metric is fixed.
"""
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
    sp, Sheet, gram, operators, matrix_basis, Joint, project, Dual, normop, factor, whiten, create, one_apply, quad, err,
    memory, polar_rows, dot, cross, center_field, flip_e, pencil)
import sys,json,hashlib,time,gc
import numpy as np
from pathlib import Path
from scipy.optimize import minimize
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)
def gap(X):return X[0,0,0,0]-X[0,1,0,-1]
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



from types import SimpleNamespace
nodes=np.cos(np.arange(5)*np.pi/4)
nodes[2]=0.;nodes[-2]=-nodes[1]
def coeff(s):
 return np.array([np.prod([(s-v)/(z-v) for i,v in enumerate(nodes) if i!=j]) for j,z in enumerate(nodes)])
def exchange(Y):
 Q=Y[:,[1,0,2],:,::-1].copy()
 Q[[2,4]]*=-1.
 return Q
def factor_phase(r,s):
 B=np.ones_like(r,dtype=complex)
 E=np.zeros_like(B)
 a=np.cos(np.pi/16)*s
 for j in range(4):
  w=np.exp(-1j*(2*j+1)*np.pi/8)
  c=1.-2*a*w*r+w*w*r*r
  B*=c;E+=(-2*a*w+2*w*w*r)/c
 return B,E
def tangent(state,x,s):
 w,S=state
 f=2*np.arange(1,len(w)+1)
 odd=np.where(np.arange(len(w))%2==0,w,0.)
 even=w-odd
 k=np.outer(x,f)
 m=x+np.sin(k)@(even/f)
 dm=1.+np.cos(k)@even
 half=np.sin(k)@(odd/f)
 dh=np.cos(k)@odd
 r=half/5.
 for _ in range(6):
  B,E=factor_phase(r,1.)
  r+=(half-np.angle(B))/E.imag
 B,E=factor_phase(r,1.)
 assert np.max(abs(np.angle(B)-half))<1.e-12 and np.max(abs(r))<.154
 dr=dh/E.imag
 B,E=factor_phase(r,s)
 T=S*1j*np.exp(1j*m)*B/np.sqrt(1.+r**16)
 dT=T*(1j*dm+dr*(E-8*r**15/(1.+r**16)))
 return T,dT
def waist(state,theta,s):
 x,w=np.polynomial.legendre.leggauss(80)
 T,dT=tangent(state,theta,s)
 f=tangent(state,np.outer(theta,.5*(x+1.)).ravel(),s)[0]
 X=theta*.5*(f.reshape(len(theta),-1)@w)
 X-=X[-1].real
 return np.array([[a.real,a.imag] for a in (X,T,dT)])
def retune(N,Y,obj):
 # e(0)=1, e'(0)=e''(0)=0, triple zero at the pole.
 J=obj.copy()
 for k,b in enumerate([0,2,5]):J[k]-=N.C**k*Y[b,:2,0]
 e=np.polynomial.Polynomial([1.,0.,0.,-10.,15.,-6.])
 Z=Y.copy()
 for k,(i,j) in enumerate(N.pairs):
  p=e.deriv(i)(N.v)/N.L**i
  Z[k,:2]+=p[:,None]*J[j,:,None,:]/(N.C*N.radial)**j
 return Z
def restrictions(grid,N,center,G):
 # Eliminate the exact first order material trace of every position update.
 x=grid['knots'];n=len(x);m=grid['angular']
 B=operators(x,m,center)
 L=matrix_basis(x,np.array([0.]),0)[0]
 assert L[1]>0 and np.max(abs(L[3:]))==0.
 H=sp.eye(G.n,format='lil')
 dep=set()
 for i,V in enumerate(B):
  M=V[:(m+3)*3].toarray().reshape(3,m+3,-1)
  for k in range(m+3):
   if i==2:
    ib=np.flatnonzero(M[2,k])
    if len(ib):H[int(ib[0]),:]=0.;dep.add(int(ib[0]))
   else:
    ib=np.flatnonzero(M[1,k])
    if len(ib):
     ix=int(ib[0])
     z=-(L[0]*M[0,k]+L[2]*M[2,k])/(M[1,k,ix]*L[1])
     assert not z[ix]
     H[ix,:len(z)]=z[None,:]
     dep.add(ix)
 keep=np.setdiff1d(np.arange(G.n),sorted(dep))
 Q=H.tocsr()[:,keep];Q.eliminate_zeros()
 return Q
def shape_maps(D,grid,fit,center):
 M=Cart(D,grid,fit,center)
 Q=restrictions(grid,D.N,center,M)
 return M,Q
def make(cfg,src,grid,az,off,fit,choice=None):
 st=dict(sites=grid['knots'],az=az,off=np.arange(off)/off)
 S=Sheet(cfg,src,grid,st,[],False)
 N=S.N
 D=SimpleNamespace(test=S,N=N,Y=S.base[1:]+S.base[:1],R=cfg['R'])
 old=S.base[1:]+S.base[:1]+[exchange(x) for x in S.base[1:][::-1]]
 assert len(old)==19
 val=.69*gram(old[9])+.31/18*sum((.5 if i in [0,18] else 1.)*gram(z) for i,z in enumerate(old))
 a,b,c=val;det=a*c-b*b
 D.mult=1./np.sqrt(a),-b/np.sqrt(a*det),np.sqrt(a/det)
 # Recover the exact angular coefficients as packed in the unmodified endpoint.
 k=N.ns+N.nw//2+1+(cfg['modes']+1+cfg['modes']//2+1)*N.p
 w=src['x'][k:k+N.nw]
 scale=np.exp(src['x'][0]);state=w,N.C*scale
 J=waist(state,N.phi,1.)
 check=max(np.max(abs(J[l]-old[0][b,:2,0]*N.C**l)) for l,b in enumerate([0,2,5]))
 assert check<1.e-9
 keep=[]
 chosen=[]
 for i in range(1,3):
  H=waist(state,N.phi,nodes[i])
  if choice is None:
   A=np.column_stack([z[2,:2,0].ravel() for z in old])
   if i==2:A=.5*(A+A[:,::-1])
   q=A.T@A
   L=np.zeros(19);L[[4,5] if i==1 else [9]]=1./(2 if i==1 else 1)
   K=q+.05*np.eye(19)
   r=np.linalg.solve(K,A.T@(H[1]/N.C).ravel()+.05*L)
   z=np.linalg.solve(K,np.ones(19))
   r+=z*(1.-sum(r))/sum(z)
   if i==2:r=.5*(r+r[::-1])
  else:r=choice[i-1]
  chosen.append(r)
  X=sum(t*Y for t,Y in zip(r,old))
  Z=retune(N,X,H)
  assert np.max(abs(Z[2,:2,0]*N.C-H[1]))<1.e-12
  if i==2:assert np.max(abs(Z-exchange(Z)))<1.e-8
  keep.append(Z)
 D.poses=[old[0],*keep,exchange(keep[0]),old[-1]]
 D.choice=np.array(chosen)
 D.state=state
 D.controls=[shape_maps(D,grid,fit,b) for b in [False,True]]
 D.n1=D.controls[0][1].shape[1]
 D.n=D.n1+D.controls[1][1].shape[1]
 if fit:
  ((F,U),(T,V))=D.controls
  perm=np.arange(int(np.prod(S.geometry))).reshape(S.geometry)[:,::-1].ravel()
  direct=[];flip=[]
  for k,(M,C) in enumerate(zip(F.maps,T.maps)):
   Z=[A@U for A in M]
   direct.append((Z,[A@V for A in C]))
   sgn=-1. if k in [2,4] else 1.
   flip.append([(sgn*A[perm]).tocsr() for A in [Z[1],Z[0],Z[2]]])
  D.reg=sp.block_diag((U.T@F.reg@U,V.T@T.reg@V),format='csr')
  D.direct=direct;D.flip=flip
  mag=max(np.max(abs(A[:len(N.phi)].data),initial=0.) for k in [0,1] for row in direct[k] for A in row)
  assert mag<1.e-9
 return D
def variation(D,x):
 Z=[g.apply(q@b) for (g,q),b in zip(D.controls,[x[:D.n1],x[D.n1:]])]
 return [np.zeros_like(Z[0]),Z[0],Z[1],exchange(Z[0]),np.zeros_like(Z[0])]
def update(D,x):
 for i,z in enumerate(variation(D,x)):D.poses[i]+=z
def evaluate(Y,t):
 return sum(q*z for q,z in zip(coeff(t),Y))
def jacobian(D,t):
 b,c,d=coeff(t)[1:4]
 maps=[[sp.hstack((b*U+d*R,c*V),format='csr') for U,V,R in zip(A,B,Z)] for (A,B),Z in zip(D.direct,D.flip)]
 return SimpleNamespace(maps=maps,sparse=True,shape=D.test.geometry)

def active(D,x):
 return [x,exchange(x)]
def audit(D,k):
 peak=0.;focus=0.;eq=0.;rms=0.;worst=[0.]*2;lo=10.;yc=10.
 for t in np.arange(k+1)/k:
  F=evaluate(D.poses,t)
  E=err(*whiten(F,D.mult))
  p=normop(E)
  z=p.max()*1.e6
  if z>peak:peak=z;worst[0]=t
  eq=max(eq,p[0].max()*1.e6)
  rms+=np.mean(E**2)*3
  q=frame(D.R,F)[0]
  if q.max()>focus:focus=q.max();worst[1]=t
  X,Y,Z=F[:3]
  N=cross(Z,Y)
  U=dot(X[:2],N[:2])
  lo=min(lo,float(np.min(Y[2]/D.N.radial)))
  yc=min(yc,float(np.min((U-D.R*dot(N[:2],N[:2])/np.sqrt(dot(N,N)))/D.N.radial**2)))
 return dict(peak=peak,rms=np.sqrt(rms/(k+1))*1.e6,focus=focus,when=worst,
             waist=eq,height=lo,cylinder=yc,axis=[gap(x) for x in D.poses[:3]])
def norm(a):
 return .19*a['peak']+a['rms']+17000.*max(0.,a['focus']-.991)+40000.*max(0.,-.001-a['height'],-.001-a['cylinder'])
def step(D,q,mu,weight,k):
 H=mu*D.reg
 b=np.zeros(D.n)
 count=0
 for t in np.sin((np.arange(k)+.5)/k*np.pi/2):
  X=evaluate(D.poses,t)
  J=jacobian(D,t)
  E=err(*whiten(X,D.mult))
  G=lin(J,X,D.mult)
  val=normop(E)
  W=1.+np.minimum(8.,(val/max(1.e-6,q))**2)
  for M,e in zip(G,E):
   V=M.multiply(W.ravel()[:,None]).tocsr()
   H+=M.T@V
   b+=V.T@e.ravel()
  K,y=focus_rows(D.R,J,X,.991)
  if len(y):
   H+=weight**2*(K.T@K)
   b+=weight**2*K.T@y
   count+=len(y)
 H=H+sp.eye(D.n)*1.e-9
 x=-factor(H)(b)
 return x,count
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 p=Path('arrow-1.npz')
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8'
 src=np.load(p,allow_pickle=False)
 grid=dict(knots=sorted(set(cfg['knots'])|{.013,.03,.081,.149,.19,.35,.51,.61,.78,.86,.94,.985}),angular=36)
 D=make(cfg,src,grid,76,2,True)
 Q=make(cfg,src,grid,133,3,False,D.choice)
 now=audit(Q,16);x=np.zeros(D.n)
 report('INITIAL',n=D.n,**now,elapsed=time.monotonic()-start,mem=memory())
 for k in range(13):
  w=[.008,.007,.005,.0045,.004,.003,.002,.002,.003,.004,.005,.003,.002][k]
  y,ct=step(D,max(now['peak']*.23,now['rms'])*1.e-6,.06*(.52**k),w,9)
  a=0.;old=0.;val=now
  for rate in [1.,.65,.35,.16,.07,.03,.01,.004]:
   update(Q,(rate-old)*y);old=rate
   p=audit(Q,16)
   if norm(p)<norm(val):
    a=rate;val=p
    if a==1.:break
   elif a:break
  update(Q,(a-old)*y);update(D,a*y)
  x+=a*y;now=val
  report('STEP',k=k,rate=a,contacts=ct,**now,elapsed=time.monotonic()-start,mem=memory())
 np.savez('quartic-waist.npz',x=x,weights=D.choice)
 report('HASH',sha=hashlib.sha256(Path('quartic-waist.npz').read_bytes()).hexdigest())
 V=make(cfg,src,grid,257,6,False,D.choice)
 initial=audit(V,36)
 update(V,x)
 final=audit(V,36)
 report('VERIFY',initial=initial,final=final,elapsed=time.monotonic()-start,mem=memory())
 report('DONE',elapsed=time.monotonic()-start,mem=memory())
if __name__=='__main__':main()
