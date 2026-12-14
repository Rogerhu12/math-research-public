"""Hold the sixteen-level inputs and insert actual affine intervals through every anchor.
Both the full-time Bernstein price and the focal tests use sampled spatial labels.
"""
from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear,
 project,Material,controls,lin,advance,price,focal,applied,gc)

from r940_cooptimizing_both_endpoints_of_a_short_interval_at_the_ninth_anchor_with_focal_constraints import gram,face,tensors,envelopes
from scipy.optimize import minimize
def selected(Z,i,rows,cols):
 U,V,_=Z.maps[i][0]
 def sparse4(U,rows):
  q=np.argpartition(-abs(U),3,axis=1)[:,:4][rows]
  return q,U[rows[:,None],q]
 a,w=sparse4(U,rows);b,z=sparse4(V,cols)
 ij=(a[:,:,None]*V.shape[1]+b[:,None,:]).reshape(-1)
 data=(w[:,:,None]*z[:,None,:]).reshape(-1)
 M=sp.csr_matrix((data,ij,np.arange(0,len(data)+1,16)),shape=(len(rows),U.shape[1]*V.shape[1]))
 zero=sp.csr_matrix((len(rows),3))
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


def pressures(Q,X,Z,E):
 B=whiten(Z,Q.mult)
 D=2*bilinear(whiten(X,Q.mult),B)
 F=quad(*B)
 return [E+D+F,E-D+F,E-F]
def score(Q,X,Z,E):
 a=pressures(Q,X,Z,E)
 norm=np.stack([normop(y) for y in a])*1.e6
 return norm.max(),np.sqrt(np.sum(np.maximum(0.,norm-.95)**2))
def cuts(Q,X,Z,E,tau,limit):
 e=np.stack(pressures(Q,X,Z,E),axis=1)
 norm=normop(e)
 high=norm.ravel()
 k=min(limit,len(high))
 far=np.argpartition(-high,k-1)[:k]
 small=far[high[far]>tau*1.e-6]
 if not len(small):return None,None
 ids=small
 tag,I,J=np.unravel_index(ids,norm.shape)
 a,b,c=e[:,tag,I,J]
 sign=np.where(a+c>=0,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u=np.cos(theta);v=np.sin(theta)
 A,B=whiten(X,Q.mult);C,D=whiten(Z,Q.mult)
 t=np.choose(tag,[1.,-1.,0.])
 l=np.choose(tag,[1.,1.,-1.])
 P=t*A[:,I,J]+l*C[:,I,J]
 R=t*B[:,I,J]+l*D[:,I,J]
 L=2*sign*(u*P+v*R)
 a,b,c=Q.mult
 dx=u*a[I,J]+v*b[I,J];dy=v*c[I,J]
 M=sum(W.multiply((z*h)[:,None]) for k,z in [(1,dx),(2,dy)] for W,h in zip(selected(Q,k,I,J),L)).tocsr()
 M.eliminate_zeros()
 return M,high[ids]*1.e6-tau

from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import cross
def focus_rows(G,X):
 P,T,S,B,C,D=X
 a,b,c=create(None,X)
 U,V=whiten(X,(a,b,c))
 n=cross(V,U)
 K=-.298654*n
 A=a*a*dot(B,K)
 L=a*(b*dot(B,K)+c*dot(C,K))
 Z=b*b*dot(B,K)+2*b*c*dot(C,K)+c*c*dot(D,K)
 f=.5*(np.abs(A+Z)+np.hypot(A-Z,2*L))
 I=np.flatnonzero(f>.969)
 def take(x):return x.reshape((-1,f.size))[:,I]
 def arr(x):return x.ravel()[I]
 h=np.sign(arr(A+Z))
 theta=.5*np.arctan2(arr(2*L),arr(A-Z))+(h<0)*np.pi/2
 x=arr(a)*np.cos(theta)+arr(b)*np.sin(theta);y=arr(c)*np.sin(theta)
 Tdir=x*take(T)+y*take(S)
 Hess=x*x*take(B)+2*x*y*take(C)+y*y*take(D)
 coeff=arr(f)
 dU=.298654*h*dot(take(U),Hess)
 dV=.298654*h*dot(take(V),Hess)
 t=(dU*arr(a)+dV*arr(b))*take(n)-2*coeff*x*Tdir
 u=dV*arr(c)*take(n)-2*coeff*y*Tdir
 v=h*take(K)
 J=sum(M.multiply(r[:,None]) for j,q in enumerate([t,u,v*x*x,v*2*x*y,v*y*y],1) for M,r in zip(selected(G,j,*np.unravel_index(I,f.shape)),q)).tocsr()
 return J,.998-coeff

def bound(Y,Z,m):
 u,v=whiten(Y,m)
 p,q=whiten(Z,m)
 N=[np.cross(u,v,axis=0),np.cross(u,q,axis=0)+np.cross(p,v,axis=0),np.cross(p,q,axis=0)]
 a,b,c=m
 def shape(S):
  l,t,r=S[3:]
  return [a*a*l,np.sqrt(2.)*a*(b*l+c*t),b*b*l+2*b*c*t+c*c*r]
 def form(n,H):return np.stack([dot(n,w) for w in H])
 d=shape(Y);e=shape(Z)
 b0=form(N[0],d)
 b1=form(N[0],e)+form(N[1],d)
 b2=form(N[1],e)+form(N[2],d)
 b3=form(N[2],e)
 nn=max(normop(x).max() for x in [b0,b0+b1/3,b0+(2*b1+b2)/3,b0+b1+b2+b3])
 err=0.
 for j in [quad(u,v),bilinear((u,v),(u+p,v+q)),quad(u+p,v+q)]:
  j[0]-=1.;j[2]-=1.
  err=max(err,normop(j).max())
 return .298654*nn/(1.-err)**2

def optimal(Y,it=58):
 # At each material label the tensor matrix entries form (trace/2,deviator).
 # For a prescribed deviator the trace midpoint is an exact minimizer.
 a,b,c=Y.transpose(1,0,2,3)
 h=.5*(a+c);u=.5*(a-c);v=b/np.sqrt(2.)
 x=u.mean(axis=0);y=v.mean(axis=0)
 best=None
 for step in range(it):
  dx=u-x;dy=v-y
  rad=np.sqrt(dx*dx+dy*dy)
  hi=(h+rad).max(axis=0)
  lo=(h-rad).min(axis=0)
  mid=(hi+lo)/2
  value=(hi-lo)/2
  if best is None:
   bx=x.copy();by=y.copy();bt=mid;best=value
  else:
   take=value<best
   bx=np.where(take,x,bx);by=np.where(take,y,by)
   bt=np.where(take,mid,bt);best=np.minimum(value,best)
  eps=.975 if step<it//2 else .993
  a=np.maximum(0.,np.abs(h-mid)+rad-eps*value)
  weight=a/np.maximum(rad,1.e-25)
  n=np.maximum(1.,(a>0.).sum(axis=0))
  x+=(dx*weight).sum(axis=0)/n
  y+=(dy*weight).sum(axis=0)/n
 return np.stack([bt+bx,np.sqrt(2.)*by,bt-bx]),best
def baseline(A,m):
 Y=tensors(A,m)[[0,1,2,5,6]]
 target=Y[0].copy()
 for i in range(0,Y.shape[2],48):
  ix=slice(i,i+48)
  target[:,ix]=optimal(Y[:,:,ix])[0]
 return [q-target for q in Y[:3]],target

def solve(G,Q,Xfit,X,e0,hs,label,weight):
 K0,d=face(G,Xfit)
 B=lin(G,Xfit,G.mult)
 H=sum(w.T@w for w in B)+1.e-5*G.reg+1.e-6*(K0.T@K0)
 del K0,B
 inv=factor(H)
 del H
 m=G.mark.toarray().ravel()
 # Eliminate all three polar jets exactly in the generated field.
 L=np.zeros((4,len(m)))
 L[0]=m
 L[1:,-3:]=np.eye(3)
 XX=np.array([inv(u) for u in L]).T
 response=XX@np.linalg.inv(L@XX)
 z=response[:,0].copy();z[-3:]=0.
 z/=z@m
 def work(y):
  u=inv(y)
  u-=response@(L@u);u[-3:]=0.
  return u
 K,d=focus_rows(Q,X)
 report('FOCUS',label=label,cuts=len(d),rate=gap(Q.apply(z)),mem=memory(),elapsed=time.monotonic()-start)
 V=z.copy()
 def objective(Z,v):
  p,ex=score(Q,X,Z,e0)
  lev=np.abs(K@v)-d
  return max(p,.974+weight*lev.max())+.014*(ex+weight*np.linalg.norm(np.maximum(lev,0.)))
 results=[]
 for h in hs:
  v=h*V
  Z=Q.apply(v)
  cost=objective(Z,v)
  for k in range(13):
   tau=.968 if k<6 else .98
   M,a=cuts(Q,X,Z,e0,tau,4800)
   u=K@v
   delta=np.abs(u)-d
   I=np.flatnonzero(delta>0.)
   if len(I):
    R=K[I].multiply((weight*1.e-6*np.sign(u[I]))[:,None]).tocsr()
    b=weight*delta[I]
    if M is None:M,a=R,b
    else:M,a=sp.vstack([M,R],format='csr'),np.r_[a,b]
   if M is None:break
   y,it,left=find(work,M,a,.00003,65)
   Y=Q.apply(y)
   step=0.
   for c in [1.,.76,.54,.36,.23,.14,.08,.04]:
    f=objective(Z+c*Y,v+c*y)
    if f<cost:step=c;cost=f
   if not step:break
   Z+=step*Y;v+=step*y
  b=bound(X-Z,2*Z,Q.mult)
  p,ex=score(Q,X,Z,e0)
  report('RESULT',label=label,h=h,p=p,ex=ex,bound=b,mem=memory(),elapsed=time.monotonic()-start)
  results.append((h,p,b,v))
  V=v/h
 valid=[(h,v) for h,p,b,v in results if p<.994 and b<.9998]
 h,v=valid[-1] if valid else (results[0][0],results[0][3])
 return h,v

def verify(data,sites,grid,choices,az,n):
 T=Material(data,sites,az,n)
 S=Cart(T,grid,False)
 P=T.fields()
 E,target=baseline(P,S.mult)
 out=[]
 fields=[]
 for i,(h,v) in enumerate(choices):
  X=P[i];Z=S.apply(v)
  p,ex=score(S,X,Z,E[i])
  b=bound(X-Z,2*Z,S.mult)
  out.append([gap(X),gap(Z),p,b])
  fields.append(Z)
 report('CHECK',az=az,rows=out,mem=memory(),elapsed=time.monotonic()-start)
 allmax=0.;peak=[0,0];flip=np.array([1.,-1.,1.])[:,None,None]
 for i in range(0,T.N.v.size,40):
  ix=slice(i,i+40)
  mult=[u[ix] for u in S.mult]
  rows=[]
  for X,Z in zip(P[:3],fields):
   q=gram(X[:,:,ix],mult)
   for r in pressures(Slice(mult),X[:,:,ix],Z[:,:,ix],q):
    rows.extend([r,flip*r[:,:,::-1]])
  Y=np.array(rows)
  center,val=optimal(Y,72)
  center[0]-=1.;center[2]-=1.
  error=val/(1.-normop(center))
  if error.max()>allmax:
   allmax=error.max()
   u,j=np.unravel_index(error.argmax(),error.shape)
   peak=[T.N.v[i+u],T.N.phi[j]]
 report('COMBINED',az=az,ppm=allmax*1.e6,at=peak,mem=memory(),elapsed=time.monotonic()-start)
class Slice:
 def __init__(self,m):self.mult=m
def main():
 data=Five(json.loads(Path(sys.argv[1]).read_text()))
 sites=sorted(set(v for g,_ in data.history for v in g['knots']))
 fit=sorted(set(sites[::3])|set(data.history[0][0]['knots'])|{sites[-1]})
 grid=dict(knots=fit,angular=56)
 D=Material(data,fit,144,2);A=D.fields()
 G=Cart(D,grid,True)
 V=Material(data,sites,360,4);B=V.fields()
 Q=Cart(V,grid,False)
 E,target=baseline(B,Q.mult)
 report('BASE',ppm=max(normop(q).max() for q in E)*1.e6,mem=memory(),elapsed=time.monotonic()-start)
 choices=[];sha=hashlib.sha256()
 for i,hs in enumerate([[4.e-6,8.e-6],[1.5e-5,3.e-5],[2.e-5,4.e-5]]):
  h,v=solve(G,Q,A[i],B[i],E[i],hs,i*9,140.)
  assert np.all(v[-3:]==0.)
  choices.append((h,v))
  sha.update(v.astype('<f8').tobytes())
 vectors=np.asarray([v[:-3] for h,v in choices],dtype='<f8')
 np.save('velocity.npy',vectors,allow_pickle=False)
 report('ARCHIVE',shape=vectors.shape,sha=hashlib.sha256(Path('velocity.npy').read_bytes()).hexdigest())
 report('END',hs=[h for h,_ in choices],digest=sha.hexdigest(),mem=memory(),elapsed=time.monotonic()-start)
 del D,G,A,B,V,Q,E,target
 gc.collect()
 verify(data,sites,grid,choices,490,5)
if __name__=='__main__':main()
