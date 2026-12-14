"""Near-isometric polynomial frame fields and their circulation over complete physical caps."""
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
 I=np.flatnonzero(f>.974)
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
nodes=np.linspace(-1,1,5)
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
def five(cfg):
 def raw(p,src):
  p=Path(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==src['sha']
  return np.load(p,allow_pickle=False)
 A=raw('annulus/pivot-1.npz',cfg['sources'][0])
 B=raw('annulus/local-16.npz',cfg['sources'][1])
 return A,[(dict(knots=sorted(set(cfg['knots']+row['add'])),angular=row['angular']),B['level'+str(k)]) for k,row in enumerate(cfg['corrections'])]
def endpoint(D,N):
 T=D[2,0,0]*N.C+1j*D[2,1,0]*N.C
 S=D[5,0,0]*N.C**2+1j*D[5,1,0]*N.C**2
 return T,S
def phase(N,A,B,s):
 T,U=endpoint(A,N);Q,V=endpoint(B,N)
 g=U/T;h=V/Q
 m=.5*np.angle(Q/T)
 dm=.5*(h.imag-g.imag)
 assert np.max(abs(m))<np.pi/4.
 r=m/5.
 for _ in range(6):
  x,w=factor_phase(r,1.)
  r+=(m-np.angle(x))/w.imag
 _,e=factor_phase(r,1.)
 dr=dm/e.imag
 x,w=factor_phase(r,s)
 C=.5*(abs(T)+abs(Q))
 dC=.5*(abs(T)*g.real+abs(Q)*h.real)
 P=C*(T/abs(T))*np.exp(1j*m)*x/np.sqrt(1.+r**16)
 Z=P*(dC/C+1j*(g.imag+dm)+dr*(w-8*r**15/(1.+r**16)))
 for D,H,W in [(T,g,.25*(1-s)**2),(Q,h,.25*(1+s)**2)]:
  P+=W*D*(1.-C/abs(D))
  Z+=W*D*(H*(1.-C/abs(D))-(dC-C*H.real)/abs(D))
 # Composite Hermite primitive. This is a sampled calculation.
 d=np.diff(N.phi)
 X=np.r_[0.,np.cumsum(.5*d*(P[1:]+P[:-1])+d*d*(Z[:-1]-Z[1:])/12.)]
 X-=X[-1].real
 return np.array([[q.real,q.imag] for q in [X,P,Z]])
def make(cfg,data,coarse,src,sites,az,off,grid,fit):
 old=Family(coarse,src,sites,az,off,grid,False)
 F=Sheet(cfg,data[0],grid,dict(sites=sites,az=az,off=np.arange(off)/off),data[1],False)
 N=F.N
 D=SimpleNamespace(test=F,N=N,Y=F.base[1:]+F.base[:1],R=cfg['R'])
 a,b,c=sum(gram(z) for z in (D.Y+[exchange(u) for u in D.Y[:2]]))*.2
 det=a*c-b*b
 D.mult=1./np.sqrt(a),-b/np.sqrt(a*det),np.sqrt(a/det)
 D.ids=sorted(old.ids);D.X=[old.Y[old.ids.index(j)] for j in D.ids]
 assert D.ids==[0,2,4,6,9,11,14,16,18]
 return D
def initialize(D,j,mode):
 A,B=D.Y[j:j+2];N=D.N
 old=D.X[4*j:4*j+5]
 assert len(old)==5
 Y=[A]
 for t,W in zip(nodes[1:4],old[1:-1]):
  M=.5*((1.-t)*A+(1.+t)*B)
  Z=W+.5*(1.-t)*(A-old[0])+.5*(1.+t)*(B-old[4])
  if mode>=1:
   H=phase(N,A,B,t)
   Z=retune(N,Z if mode==1 else M,H)
  Y.append(Z)
 return Y+[B]
def evaluate(Y,t):
 return sum(q*z for q,z in zip(coeff(t),Y))
def audit(D,Y,k):
 peak=0.;focus=0.;eq=0.;rms=0.;worst=[0.]*2;lo=10.;yc=10.;node=0.
 for i,t in enumerate(np.linspace(-1.,1.,k+1)):
  F=evaluate(Y,t)
  E=err(*whiten(F,D.mult))
  p=normop(E)
  z=p.max()*1.e6
  if i%(k//4)==0:node=max(node,z)
  if z>peak:peak=z;worst[0]=t
  eq=max(eq,p[0].max()*1.e6)
  rms+=np.mean(E**2)*3
  q=frame(D.R,F)[0]
  if q.max()>focus:focus=q.max();worst[1]=t
  X,W,Z=F[:3]
  n=cross(Z,W)
  U=dot(X[:2],n[:2])
  lo=min(lo,float(np.min(W[2]/D.N.radial)))
  yc=min(yc,float(np.min((U-D.R*dot(n[:2],n[:2])/np.sqrt(dot(n,n)))/D.N.radial**2)))
 return dict(peak=peak,node=node,rms=np.sqrt(rms/(k+1))*1.e6,focus=focus,when=worst,
             waist=eq,height=lo,cylinder=yc,axis=[gap(x) for x in Y])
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
   for a in range(3):
    for j in np.flatnonzero(M[a,k]):
     H[int(j),:]=0.;dep.add(int(j))
 keep=np.setdiff1d(np.arange(G.n),sorted(dep))
 Q=H.tocsr()[:,keep];Q.eliminate_zeros()
 return Q
def shape_maps(D,grid,fit,center):
 M=Cart(D,grid,fit,center)
 Q=restrictions(grid,D.N,center,M)
 return M,Q
from scipy.interpolate import BSpline
def stations(cfg,data,travel,N):
 raw,layers=data
 supports=[]
 for grid,x in layers+[(travel[0],travel[1].ravel())]:
  count=len(supports)
  k=grid['knots'];m=grid['angular']
  rows=[]
  for i in ([18,0,9] if count<16 else [0,9,18]):
   a,b=k[1:3]
   axes=operators(k,m,count<16 and i==18)
   L=axes[0].shape[1]
   W=np.stack([(P@x[:L]).reshape(len(k)+2,m+3) for P in axes[:2]])
   x=x[L:]
   h=W[:,1]*(b/(a+b))+W[:,0]*(a/(a+b))
   B=W[:,0]-W[:,1]
   knots=np.arange(-3,m+4)*np.pi/(2*m)
   curve=BSpline(knots,h[0]+1j*h[1],3)
   z=BSpline(knots,(B[0]+1j*B[1])*6./(a*(a+b)),3)
   rows.append((curve,z))
  assert not len(x)
  supports.append(rows[1:]+rows[:1] if count<16 else rows)
 # Recover the exact analytic core from the same independent positions.
 obj=Joint(cfg,dict(off=[0.],az=32,shift=.5,sites=np.array([0.,1.])),raw['rows'],float(raw['K']))
 A=[o.header(v) for o,v in zip(obj.ims,obj.unpack(raw['x']))]
 alpha=[p[N.ns:N.ns+N.nw] for p in A[1:]+A[:1]]
 k=raw['x'][1:N.ns-1]
 scale=np.exp(raw['x'][0]);S=scale*N.C
 assert len(k)==cfg['seam_order']+1
 def rawjet(x,j):
  n=np.arange(1,len(alpha[j])+1)*2
  waves=x[:,None]*n
  an=x+np.sin(waves)@(alpha[j]/n)
  v=1.+np.cos(waves)@alpha[j]
  vp=-np.sin(waves)@(n*alpha[j])
  vpp=-np.cos(waves)@(n*n*alpha[j])
  p=np.arange(len(k))*4
  D=np.cos(x[:,None]*p)@k/v
  Dp=(-np.sin(x[:,None]*p)@(k*p)-D*vp)/v
  Dpp=(-np.cos(x[:,None]*p)@(k*p*p)-D*vpp-2*Dp*vp)/v
  n=np.exp(1j*an)
  T=S*1j*n;T1=-S*v*n
  Z=-N.L*N.L*S*n*np.stack([D,Dp+1j*v*D,Dpp+2j*v*Dp+(1j*vp-v*v)*D])
  for layer in supports[:-1]:
   U,W=layer[j]
   T+=U(x,1);T1+=U(x,2)
   for r in range(3):Z[r]+=W(x,r)
  V=supports[-1][j][0]
  return T,T1,Z,V(x,1),V(x,2)
 return rawjet
def planar(s):
 return np.asarray([s.real,s.imag])
def trace_state(raw,x):
 direct=[raw(x,j) for j in range(3)]
 alljets=direct+[raw(np.pi/2-x,j) for j in range(3)]
 low=[];high=[]
 for j,(T,P,Z,V,U) in enumerate(alljets):
  tc=np.clip(-np.real(np.conj(T)*V)/np.maximum(1.e-32,abs(V)**2),-.5,.5)
  tau=np.where(np.real(np.conj(T)*V)>=0.,.5,-.5)
  for A,u in [(high,tau),(low,tc)]:
   h=T+u*V;v=P+u*U
   A.append([abs(h),(1 if j<3 else -1)*np.real(v*np.conj(h))/abs(h)])
 def pick(X,op):
  z=np.array(X)
  ix=op(z[:,0],axis=0)
  return z[ix,:,np.arange(len(x))].T
 L=pick(high,np.argmax)/np.sqrt(1.+1.e-6)
 H=pick(low,np.argmin)/np.sqrt(1.-1.e-6)
 return direct,.5*(H+L),np.min(H[0]-L[0])
def smooth_speed(raw,x):
 # The exact comparison is not needed away from an envelope contact.
 # Convolve its angular speed with the uniform interval of width 2e-7.
 A,mean,gap=trace_state(raw,x)
 h=1.e-7
 def evaluate(q):
  q=np.abs(q)
  q=np.minimum(q,np.pi-q)
  return trace_state(raw,q)[1][0]
 mean[1]=(evaluate(x+h)-evaluate(x-h))/(2*h)
 y,w=np.polynomial.legendre.leggauss(4)
 mean[0]=sum(.5*v*evaluate(x+h*r) for r,v in zip(y,w))
 return A,mean,gap
def true_trace(A,j,t):
 # Evaluate the unsmoothed envelope and its branch derivative.
 states,(C,dC),_=A
 T,U=states[j][:2];Q,V=states[j+1][:2]
 g=U/T;h=V/Q
 m=.5*np.angle(Q/T)
 dm=.5*(h.imag-g.imag)
 r=m/5.
 for _ in range(6):
  x,w=factor_phase(r,1.)
  r+=(m-np.angle(x))/w.imag
 dr=dm/w.imag
 x,w=factor_phase(r,t)
 P=C*(T/abs(T))*np.exp(1j*m)*x/np.sqrt(1.+r**16)
 Z=P*(dC/C+1j*(g.imag+dm)+dr*(w-8*r**15/(1.+r**16)))
 for D,H,W in [(T,g,.25*(1-t)**2),(Q,h,.25*(1+t)**2)]:
  P+=W*D*(1.-C/abs(D))
  Z+=W*D*(H*(1.-C/abs(D))-(dC-C*H.real)/abs(D))
 return P,Z
def full_trace(cfg,data,travel,D):
 N=D.N;raw=stations(cfg,data,travel,N)
 phi=N.phi
 S=smooth_speed(raw,phi)
 for k,A in enumerate(D.Y):
  T,V,Z,*_=S[0][k]
  check=max(np.max(abs(u-v)) for u,v in zip([planar(T),planar(V),planar(Z[0])],[N.C*A[2,:2,0],N.C**2*A[5,:2,0],N.L**2*A[3,:2,0]]))
  assert check<1.e-7,(k,check)
 mods=sorted(set([512,56,len(phi)-1]+[g['angular'] for g,x in data[1]]))
 q=np.unique(np.concatenate([np.linspace(0.,np.pi/2,m+1) for m in mods]))
 ix=np.searchsorted(q,phi);assert np.max(abs(q[ix]-phi))<1.e-13
 u,w=np.polynomial.legendre.leggauss(6)
 sites=(q[:-1,None]+np.diff(q)[:,None]*(.5+.5*u)).ravel()
 R=smooth_speed(raw,sites)
 def curve(j,t):
  T,V=true_trace(S,j,t)
  U,_=true_trace(R,j,t)
  X=np.r_[0.,np.cumsum((U.reshape(-1,len(w))@w)*.5*np.diff(q))][ix]
  X-=X[-1].real
  H=.25*((1-t)**2+(1+t)**2)
  return np.asarray([planar(z) for z in (X,T,V)])
 D.dwaist=min(S[2],R[2])
 D.trace=S
 D.curve=curve
def lift(D,j,width):
 A,B=D.Y[j:j+2]
 N=D.N
 out=[A]
 for t in nodes[1:4]:
  s=.5*(t+1.)
  M=(1.-s)*A+s*B
  Y=retune(N,M,D.curve(j,t))
  if width:
   Z=((1.-s)**4-(1.-s))*D.trace[0][j][2]+(s**4-s)*D.trace[0][j+1][2]
   h=1.e-6
   r=N.v
   a=np.polynomial.Polynomial([0.,0.,.5,-1./(6*h)])
   e=np.polynomial.Polynomial([1.,0.,0.,-10.,15.,-6.])
   f=np.polynomial.Polynomial([0.,1.,0.,-6.,8.,-3.])
   p0=e*h*h/3+f*h*(width-h)/2
   for p,(l,k) in enumerate(N.pairs):
    q=np.clip((r-h)/(width-h),0.,1.)
    w=np.where(r<h,a.deriv(l)(r),p0.deriv(l)(q)/(width-h)**l)/N.L**l
    w=np.where(r<width,w,0.)
    Y[p,:2]+=w[:,None]*planar(Z[k])[:,None,:]/(N.C*N.radial)**k
  out.append(Y)
 return out+[B]
def loadvel(cfg,data):
 points=sorted(set(q for g,x in data[1] for q in g['knots']))
 v=sorted(set(points[::3])|set(cfg['knots'])|set(data[1][0][0]['knots'])|{1.})
 W=np.load('velocity.npy')
 assert len(v)==142 and W.shape==(3,23603)
 return dict(knots=v,angular=56),W
def paired_targets(D,travel,n=16):
 # Finite pointwise targets. Include all three temporal controls at every label.
 st=D.test;Y=D.Y
 original=st.ids
 st.ids=[0,0,0]
 W=st.jets(travel[1].ravel(),st.basis(travel[0],False))
 st.ids=original
 H=[]
 for V,A in zip(W,Y):
  H.extend([gram(A+.5*V),gram(A)-.25*gram(V),gram(A-.5*V)])
 H+= [z[:, :,::-1]*np.array([1.,-1.,1.])[:,None,None] for z in H]
 G=np.stack(H)
 X=G.mean(axis=0)
 for k in range(n):
  a,b,c=X
  m=(1./np.sqrt(a),-b/np.sqrt(a*(a*c-b*b)),np.sqrt(a/(a*c-b*b)))
  q,v,r=m
  e,f,g=G.transpose(1,0,2,3)
  P=np.stack([q*q*e-1.,np.sqrt(2.)*q*(v*e+r*f),v*v*e+2*v*r*f+r*r*g-1.])
  d=normop(P)
  if k==n-1:D.target=float(np.max(d)*1.e6);break
  selected=np.argmax(d,axis=0)
  s1,s2=np.indices(a.shape)
  Z=P[:,selected,s1,s2]
  h,k0,l=Z-project(Z,.999999e-6)
  k0=k0/np.sqrt(2.)
  a=1./q;c=1./r;b=-v*a*c
  X+=.97*np.stack([a*a*h,a*(h*b+k0*c),b*b*h+2*b*c*k0+c*c*l])
 X[:,0]=np.stack([X[0,0],np.zeros_like(X[0,0]),(D.trace[1][0]/D.N.C)**2])
 a,b,c=X;det=a*c-b*b
 D.mult=1./np.sqrt(a),-b/np.sqrt(a*det),np.sqrt(a/det)
 D.peak=max(np.max(normop(err(*whiten(F,D.mult))))*1.e6 for F in Y)
def config(D,grid,fit):
 D.G,D.Q=shape_maps(D,grid,fit,False)
 if not fit:return
 D.map=SimpleNamespace(sparse=True,shape=D.test.geometry,maps=[[A@D.Q for A in X] for X in D.G.maps])
 D.reg=(D.Q.T@D.G.reg@D.Q).tocsr()
 D.fair=sp.csr_matrix(D.reg.shape)
 for a,r in zip(D.map.maps[3:],(1.,2.,1.)):
  for m in a:D.fair+=r*(m.T@m)
 D.reg=D.reg.tocsr()
def update(D,Z,x):
 for Y,y in zip(Z[1:-1],x):Y+=D.G.apply(D.Q@y)
def pressure(D,Y,Q,W,mu,w,cut):
 n=D.Q.shape[1]
 H=sp.kron(sp.eye(3),mu*D.reg+np.sqrt(mu)*1.e-5*D.fair,format='csr')
 b=np.zeros((3,n))
 for t in np.arange(-3,4)/4:
  Z=evaluate(Y,t);v=coeff(t)[1:4]
  E=err(*whiten(Z,D.mult));G=lin(D.map,Z,D.mult)
  s=1.+np.minimum(12.,(normop(E)/cut)**1.7)
  L=sp.csr_matrix((n,n));r=np.zeros(n)
  for M,u in zip(G,E):
   K=M.multiply(s.ravel()[:,None]).tocsr()
   L+=M.T@K;r+=K.T@u.ravel()
  H+=sp.kron(np.outer(v,v),L,format='csr')
  b+=np.outer(v,r)
 R=[];p=[]
 for t in np.arange(-7,8)/8:
  K,a=focus_rows(D.R,Q.G,evaluate(W,t),.992)
  if not a.size:continue
  R.append(sp.kron(coeff(t)[None,1:4],K@Q.Q,format='csr'));p.append(a)
 b=b.ravel()
 delta=-factor(H)(b)
 if not p:return delta.reshape(3,n),0
 N=sp.vstack(R,format='csr');c=np.concatenate(p)
 active=np.zeros(c.shape,dtype=bool)
 for i in range(2):
  mask=N@delta+c>0.
  if not np.any(mask&~active):break
  active|=mask
  A=N[active]
  delta=-factor(H+w*w*(A.T@A))(b+w*w*(A.T@c[active]))
 return delta.reshape(3,n),int(active.sum())
def assess(D,Y,k):
 d=audit(D,Y,k)
 u=0.
 for t in np.arange(-7,8)/8:
  y=frame(D.R,evaluate(Y,t))[0]
  u+=np.mean(np.maximum(y-.997,0.)**2)
 d['focal_rms']=np.sqrt(u/15)
 return d
def cost(d,r):
 return .04*d['peak']+d['rms']+r*1.e6*(d['focal_rms']+.025*max(0.,d['focus']-.998))
from scipy.integrate import cumulative_trapezoid
def ortho(Y,m):
 U,V=whiten(Y,m)
 # Exact polar normalization of a two-frame with the positive square root.
 a=dot(U,U);b=dot(U,V);c=dot(V,V);d=np.sqrt(a*c-b*b)
 h=d*np.sqrt(a+c+2*d)
 A=((c+d)*U-b*V)/h;B=((a+d)*V-b*U)/h
 return A,B,cross(A,B)
def interpolate(D,j):
 L,M=D.Y[j:j+2]
 A=ortho(L,D.mult);B=ortho(M,D.mult)
 O=.5*sum(cross(a,b) for a,b in zip(A,B))
 sn=np.sqrt(dot(O,O));cs=.5*(sum(dot(a,b) for a,b in zip(A,B))-1.)
 angle=np.arctan2(sn,cs)
 assert angle.max()<2.
 Z=O/np.maximum(sn,1.e-29)
 Z[:,sn<1.e-29]=np.array([1.,0.,0.])[:,None]
 m=angle*.5
 r=m/5.
 for _ in range(7):
  u,z=factor_phase(r,1.);r+=(m-np.angle(u))/z.imag
 H=[]
 for a,b,p,q in zip(A,B,whiten(L,D.mult),whiten(M,D.mult)):
  g=dot(a,Z)*Z
  h=np.cos(m)*(a-g)+np.sin(m)*cross(Z,a)
  H.append((g,h,cross(Z,h),p-a,q-b))
 def act(t):
  v=factor_phase(r,t)[0]/np.sqrt(1.+r**16)
  return np.stack([g+v.real*h+v.imag*k+(.5-.5*t)**2*P+(.5+.5*t)**2*Q for g,h,k,P,Q in H])
 for t,Y in zip([-1.,1.],[L,M]):
  assert np.max(abs(act(t)-whiten(Y,D.mult)))<3.e-12
 return act,angle
def gradient(D):
 a,b,c=D.mult
 for i in range(2):
  for p,q in zip(*D.map.maps[1:3]):
   yield (p.multiply(a.ravel()[:,None]) if i==0 else p.multiply(b.ravel()[:,None])+q.multiply(c.ravel()[:,None])).tocsr()
def pressure_frame(D,Y,take):
 G=list(gradient(D))
 H=sum(M.T@M for M in G)+1.e-7*D.fair+1.e-5*D.reg
 work=factor(H);X=[]
 for t,Z in zip(nodes[1:4],Y[1:4]):
  H=(take(t)-np.array(whiten(Z,D.mult))).reshape(6,-1)
  X.append(work(sum(M.T@u for M,u in zip(G,H))))
 return np.stack(X)
def circulation(D,P):
 a,b,c=D.mult
 U,V=P
 W=U/a;Z=(V-b*W)/c
 I=cumulative_trapezoid(W,D.N.v,axis=1,initial=0.)*D.N.L
 J=cumulative_trapezoid(Z,D.N.phi,axis=2,initial=0.)*(D.N.C*D.N.radial)
 def ab(X):return np.sqrt(dot(X,X))
 F=ab(I-I[:,:,:1]+J[:,:1]-J)
 k,l=np.unravel_index(np.argmax(F),F.shape)
 return F[k,l],D.N.v[k],D.N.phi[l]
def target_audit(D,j):
 take,angle=interpolate(D,j)
 i,q=np.unravel_index(np.argmax(angle),angle.shape)
 data=dict(angle=angle.max(),v=D.N.v[i],phi=D.N.phi[q],trace=angle[0].max())
 hi=0.
 for t in np.arange(-15,16)/16:
  A=take(t)
  hi=max(hi,normop(err(*A)).max()*1.e6)
 data['formal_ppm']=hi
 data['circuits']=[circulation(D,take(t)) for t in [-1.,-.5,0.,.5,1.]]
 report('PRICE',j=j,**data)
 return take
def main():
 cfg,coarse=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 src=load_source(coarse);data=five(cfg);travel=loadvel(cfg,data)
 extra=[.00000025,.0000005,.000001,.000002,.00005,.0005,.00125,.0025,.005]
 sites=sorted(set(v for g,x in data[1] for v in g['knots'])|set(extra))
 grid=dict(knots=sorted(set(cfg['knots']+[z for z in sites if z>=.004][::19]+[.002,.004,.006,.01,.015,.022,.032,1.])),angular=24)
 def setup(ss,az,off,fit):
  D=make(cfg,data,coarse,src,ss,az,off,grid,fit)
  full_trace(cfg,data,travel,D)
  paired_targets(D,travel,20)
  config(D,grid,fit)
  report('GRID',max_cost=D.target,centers=D.peak,speed_margin=D.dwaist,n=D.Q.shape[1],geom=D.test.geometry,elapsed=time.monotonic()-start)
  return D
 D=setup(grid['knots'],64,2,True)
 Q=setup(sorted(set(grid['knots']+sites[::3]+extra)),110,1,False)
 result=[]
 width=.005
 for j in range(2):
  Y=lift(D,j,width);W=lift(Q,j,width)
  take=target_audit(D,j)
  x=pressure_frame(D,Y,take)
  update(D,Y,x);update(Q,W,x)
  info=assess(Q,W,16)
  report('INITIAL',j=j,**info,mem=memory(),elapsed=time.monotonic()-start)
  nu=.005;rate=.013
  for k in range(9):
   y,ct=pressure(D,Y,Q,W,nu,rate,max(info['rms']*2.,info['peak']*.36)*1.e-6)
   mv=prior=0.;best=info
   for a in [1.,.65,.4,.2,.1,.044,.017,.006]:
    update(Q,W,(a-prior)*y);prior=a
    z=assess(Q,W,16)
    if cost(z,rate)<cost(best,rate):
     mv=a;best=z
     if a==1.:break
    elif mv:break
   update(D,Y,mv*y);update(Q,W,(mv-prior)*y)
   x+=mv*y;info=best
   report('STEP',j=j,k=k,move=mv,nu=nu,rate=rate,active=ct,**info,elapsed=time.monotonic()-start,mem=memory())
   if mv>.4:nu=max(nu*.28,3.e-9)
   elif mv<.08:nu*=3.
   if info['focus']>1.02:rate=min(.6,rate*1.33)
  result.append(x)
 np.savez('transfer.npz',x=np.array(result))
 report('HASH',sha=hashlib.sha256(Path('transfer.npz').read_bytes()).hexdigest())
 del D,Q;gc.collect()
 V=setup(sites,211,1,False)
 for j,x in enumerate(result):
  Y=lift(V,j,width)
  take=target_audit(V,j)
  initial=audit(V,Y,32)
  update(V,Y,x)
  final=audit(V,Y,32)
  report('VERIFY',j=j,initial=initial,final=final,elapsed=time.monotonic()-start,mem=memory())
if __name__=='__main__':main()
