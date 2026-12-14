"""A shared free target on original corrected positions and the true affine interval.
Floating-grid exploration with Bernstein controls for the entire extra interval.
"""
from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear,
 project,Material,controls,lin,advance,price,focal,applied,gc)

def prox(Y,tau,center,steps):
 # The center is measured from the actual central tensor, whose residual is zero.
 # Project to its allowed ball and the exact exchange symmetry after each update.
 flip=np.array([1.,-1.,1.])[:,None,None]
 for _ in range(steps):
  r=Y-center[:,None]
  delta=r-project(r,tau)
  grad=delta.sum(axis=1)
  active=(normop(r)>tau).sum(axis=0)
  raw=center+(grad+flip*grad[:,:,::-1])/np.maximum(1,active+active[:,::-1])
  center=project(raw,tau)
 return project(Y-center[:,None],tau)+center[:,None],center


from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import gram,tensors,reflect
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import cross
def price(A,m):
 Y=tensors(A,m)
 center=Y.mean(axis=0)
 n=np.array([normop(e-center) for e in Y])
 top=n.max()
 peak=n.max(axis=0)
 I,J=np.where(peak>.92e-6)
 old=.92e-6
 best=0.
 for l in range(0,len(I),32768):
  sel=slice(l,l+32768)
  X=Y[:,:,I[sel],J[sel]].transpose(1,0,2)
  z=center[:,I[sel],J[sel]]
  for _ in range(58):
   e=X-z[:,None,:]
   u=normop(e)
   r=.983*u.max(axis=0)
   d=e-project(e,r[None,:])
   z+=d.sum(axis=1)/np.maximum(1,(u>r[None,:]).sum(axis=0))
  best=max(best,normop(X-z[:,None,:]).max())
 return [max(old,best)*1.e6,top*1.e6,len(I),np.sqrt(np.mean(n*n))*1.e6]

def envelopes(A,m):
 # The base frame is fixed at the old middle. It is independent of segment time.
 P,X,C,W=A
 rel=price(A,m)
 cent=gram(C,m)
 cent[0]-=1.;cent[2]-=1.
 center_drift=normop(cent).max()
 upper=rel[0]/(1.-center_drift-rel[0]*1.e-6)
 def bound(Y,Z):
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
 x=focal(A)
 return dict(drift=center_drift,relative=upper,static_and_midjet=x,affine_bound=bound(X,W),
     initial_radius=np.sqrt(dot(P[0],P[0])).max(),gaps=[gap(Y) for Y in A])

def face(G,X):
 P,T,S,B,C,D=X
 a,b,c=create(None,X)
 U,V=whiten(X,(a,b,c))
 n=cross(V,U)
 K=-.298654*n
 A=a*a*dot(B,K)
 L=a*(b*dot(B,K)+c*dot(C,K))
 Z=b*b*dot(B,K)+2*b*c*dot(C,K)+c*c*dot(D,K)
 f=.5*(np.abs(A+Z)+np.hypot(A-Z,2*L))
 I=np.flatnonzero(f>.982)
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
 J=sum(M[I].multiply(r[:,None]) for j,q in enumerate([t,u,v*x*x,v*2*x*y,v*y*y],1) for M,r in zip(G.maps[j],q)).tocsr()
 return J,.997-coeff

def base(G,A):
 P,X,C,_=A
 m=G.mult
 e=np.stack([gram(Y,m)-gram(C,m) for Y in [P,X,X,X,X]],axis=1)
 return e
def run(data,ang,mu,cycles):
 sites=sorted(set(v for g,_ in data.history for v in g['knots']))
 fit=sorted(set(sites[::3])|set(data.history[0][0]['knots'])|{sites[-1]})
 D=Material(data,fit,ang*3,2)
 grid=dict(knots=fit,angular=ang)
 G=Cart(D,grid,True)
 A=D.fields()
 P,X,C,_=A
 e=base(G,A)
 B=lin(G,X,G.mult)
 H=sum(x.T@x for x in B)+mu*G.reg
 K,r=face(G,X)
 alpha=.00013
 K=alpha*K;r=alpha*r
 inv=factor(H+K.T@K)
 m=G.mark.toarray().ravel()
 z=inv(m);z/=z@m
 report('FOCUS',sites=len(sites),fit=len(fit),ang=ang,mu=mu,dims=G.n,cuts=K.shape[0],
      mem=memory(),elapsed=time.monotonic()-start)
 def solve(rhs,u,h):
  v=inv(sum(x.T@q.ravel() for x,q in zip(B,rhs))+K.T@u)
  return v+z*(h-m@v)
 def field(v):return np.stack([(x@v).reshape(G.shape) for x in B])
 V=Material(data,sites,216,2)
 Q=Cart(V,grid,False)
 A0=V.fields()
 digest=hashlib.sha256()
 def output(Q,A0,vs):
  U,W=[Q.apply(v) for v in vs]
  P,X,C,_=A0
  b=[P,X+U,C,W-U]
  return envelopes(b,Q.mult)
 report('BASE',**output(Q,A0,[m*0.,m*0.]))
 best=None
 for h,tau in [(.000075,.937),(.000135,.966),(.000205,1.02)]:
  center=e.mean(axis=1)
  Y=e.copy()
  T=[r*0.,r*0.]
  D2=np.zeros_like(e)
  for k in range(cycles):
   target,center=prox(Y,tau*1.e-6,center,10 if k==0 else 4)
   q=2*target-Y-e-D2
   vs=[solve(.5*(q[:,j]+q[:,j+2]),2*np.minimum(T[l],r)-T[l],h*(2*l-1)) for l,j in enumerate([1,2])]
   xyz=[field(v) for v in vs]
   raw=e.copy()
   for j,out in enumerate(xyz,1):
    raw[:,j]+=out;raw[:,j+2]+=out
   if k%3==0 or k==cycles-1:
    U,W=[G.apply(v) for v in vs]
    Z=.5*gram(W-U,G.mult)
    D2[:,1]=gram(U,G.mult);D2[:,2]=gram(W,G.mult)
    D2[:,3]=D2[:,1]-Z;D2[:,4]=D2[:,2]-Z
   Y+=1.42*(raw+D2-target)
   for j,v in enumerate(vs):
    T[j]+=1.42*(K@v-np.minimum(T[j],r))
  digest.update(np.array(vs,dtype='<f8').tobytes())
  out=output(Q,A0,vs)
  report('RESULT',h=h,tau=tau,mem=memory(),elapsed=time.monotonic()-start,**out)
  if best is None or out['relative']<best[0]:best=(out['relative'],h,vs)
 report('END',digest=digest.hexdigest(),mem=memory(),elapsed=time.monotonic()-start)
 del G,Q,D,V,A,A0,H,K,B,inv
 gc.collect()
 T=Material(data,sites,438,4)
 S=Cart(T,grid,False)
 report('VERIFY',h=best[1],mem=memory(),elapsed=time.monotonic()-start,**output(S,T.fields(),best[2]))

if __name__=='__main__':
 data=Five(json.loads(Path(sys.argv[1]).read_text()))
 run(data,46,1.e-5,64)
