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
def map_shape(D,grid,fit):
 G,H=shape_maps(D,grid,fit,False)
 if sys.argv[3]=='intercepts':
  # Free all angular and vertical jets except at the two intercepts.
  c=grid['knots'];h=c[1];k=c[2]
  m=grid['angular']
  B=operators(c,m,False)
  P=sp.eye(G.n,format='lil')
  remove=[]
  for axis,id in [(0,1),(1,m+1)]:
   row=B[axis].tocsr()
   q=sum(roundr*row[(m+3)*v+w]*coef for v,roundr in enumerate([h/(2*(h+k)),k/(h+k),h/(2*(h+k))]) for w,coef in ((id-1,1./6),(id,4./6),(id+1,1./6)))
   b=q.toarray().ravel()
   ind=np.argmax(abs(b));assert ind not in remove
   remove.append(ind)
   b/=-b[ind];b[ind]=0.
   P[ind,:G.n-G.np]=b[None,:]
  H=P.tocsr()[:,np.setdiff1d(np.arange(G.n),remove)]
 D.G=G;D.H=H
 if fit:
  D.M=SimpleNamespace(sparse=True,shape=D.test.geometry,maps=[[A@H for A in X] for X in G.maps])
  D.reg=(H.T@G.reg@H).tocsr()
  D.fair=sum(r*(m.T@m) for a,r in zip(D.M.maps[3:],(1.,2.,1.)) for m in a)
def diff(D,y):return D.G.apply(D.H@y)
def test(D,X):
 e=err(*whiten(X,D.mult))
 uv=normop(e)*1.e6
 p=frame(D.R,X)[0]
 q=np.unravel_index(np.argmax(uv),uv.shape)
 j=np.unravel_index(np.argmax(p),p.shape)
 def loc(i):return [D.N.v[i[0]],D.N.phi[i[1]]]
 return dict(peak=np.max(uv),rms=np.sqrt(np.mean(e**2)*3)*1.e6,
  focus=p.max(),above=np.sqrt(np.mean(np.maximum(p-.996,0.)**2)),
  eq=np.max(uv[0]),point=loc(q),hot=loc(j),axis=gap(X))
def merit(a,weight):
 return a['rms']+.022*a['peak']+weight*(a['above']+.003*max(0.,a['focus']-.996))*1.e6
def solve(D,Z,cut,mu,rate):
 H=mu*D.reg+np.sqrt(mu)*1.e-5*D.fair
 E=err(*whiten(Z,D.mult));G=lin(D.M,Z,D.mult)
 b=np.zeros(H.shape[0])
 u=normop(E)
 q=1.+np.minimum(5.,(u/max(1.e-6,cut))**1.4)
 for A,tensor in zip(G,E):
  row=A.multiply(q.ravel()[:,None]).tocsr()
  H+=A.T@row;b+=row.T@tensor.ravel()
 K,p=focus_rows(D.R,D.M,Z,.991)
 # Linearized inequalities added when the updated image approaches
 # the wall. Safely interior sites are left free.
 y=-factor(H)(b)
 for j in range(3):
  v=K@y+p
  active=np.flatnonzero(v>0.)
  if not active.size:break
  if not j:need=set()
  need.update(active)
  I=sorted(need)
  J=K[I]
  y=-factor(H+(rate*rate)*(J.T@J))(b+(rate*rate)*(J.T@p[I]))
 return y,p.size
def main():
 cfg,coarse=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 src=load_source(coarse);data=five(cfg)
 original=sorted(set(v for g,_ in data[1] for v in g['knots']))
 widths=[24,40,64]
 grids=[dict(knots=sorted(set(cfg['knots'])|set(original[::step])),angular=n) for n,step in zip(widths,[25,9,5])]
 coeffs={}
 def build(ds,az,rad,stage,fit=False):
  D=make(cfg,data,coarse,src,ds,az,rad,grids[stage],fit)
  Z=initialize(D,j,2)[2]
  for k in range(stage):
   map_shape(D,grids[k],False)
   Z+=diff(D,coeffs['gap%d_layer%d'%(j,k)])
  map_shape(D,grids[stage],fit)
  return D,Z
 for j in [0,1]:
  for k,grid in enumerate(grids):
   D,Y=build(grid['knots'],[70,114,160][k],2,k,True)
   Q,W=build(sorted(set(cfg['knots'])|set(original[::2])),[109,169,241][k],1,k)
   x=np.zeros(D.H.shape[1]);q=test(Q,W)
   report('INITIAL',j=j,k=k,n=len(x),**q,elapsed=time.monotonic()-start,mem=memory())
   nu=[.008,.00018,1.8e-5][k];rate=[.012,.016,.021][k]
   for l in range([12,10,7][k]):
    y,n=solve(D,Y,max(2.*q['rms'],.30*q['peak'])*1.e-6,nu,rate)
    U=diff(Q,y)
    best=q;move=0.
    for a in [1.,.73,.45,.22,.12,.06,.025,.011]:
     r=test(Q,W+a*U)
     if merit(r,rate)<merit(best,rate):
      best=r;move=a
      if a==1.:break
     elif move:break
    q=best;x+=move*y;W+=move*U;Y+=move*diff(D,y)
    report('STEP',j=j,k=k,l=l,move=move,nu=nu,rate=rate,active=n,**q,elapsed=time.monotonic()-start,mem=memory())
    if move>.4:nu=max(nu*.28,3.e-9)
    elif move<.08:nu*=3.
    if q['focus']>1.02:rate=min(.15,rate*1.25)
   coeffs['gap%d_layer%d'%(j,k)]=x
   del D,Q;gc.collect()
 p=Path('transfer.npz')
 np.savez(p,**coeffs)
 report('HASH',sha=hashlib.sha256(p.read_bytes()).hexdigest())
 for j in [0,1]:
  D,Y=build(original,317,1,2)
  Y+=diff(D,coeffs['gap%d_layer2'%j])
  report('VERIFY',j=j,**test(D,Y),mem=memory(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
