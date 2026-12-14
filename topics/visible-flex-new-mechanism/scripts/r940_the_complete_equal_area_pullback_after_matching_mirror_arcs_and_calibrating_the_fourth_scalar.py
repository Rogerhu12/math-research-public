"""Physical areas, shear of the cumulative area transport, and
an independent two-grid comparison on actual calibrated spheres.
These are numerical tests of a specific material choice.
"""
from r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,factor,basis,pack,ambient,witness,ThreadPoolExecutor)
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import kernel,blend


def compute(setup,grid,plan,controls,n,az,steps):
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False)
 # Open radial end at the polar chart. Integrate each radial
 # interpolation polynomial on the left n labels of the fine span.
 m,p=V.shape
 a=np.arange(n,dtype=float)
 wt=np.linalg.solve((a[None,:]/n)**a[:,None],1./(a+1.))
 dr=np.kron(np.diff(setup.sites),wt)*D.N.L
 # Each original angular span uses a full closed Newton-Cotes
 # rule. Combine endpoint weights at the common knots.
 div=az//240
 assert div*240==az
 a=np.arange(div+1,dtype=float)
 co=np.linalg.solve((a[None,:]/div)**a[:,None],1./(a+1.))
 da=np.zeros(az+1)
 for j in range(240):da[j*div:j*div+div+1]+=co
 da*=D.N.C*np.pi/480.
 edges=[(np.arange(m),np.zeros(m,dtype=int),1,dr),
        (np.arange(m),np.full(m,p-1),1,dr),
        (np.zeros(p,dtype=int),np.arange(p),2,da)]


 dr=np.asarray(dr)*D.N.radial[:,0]
 for k,(l,t,F,Z) in enumerate(corrected(D,V,plan,controls,steps)):
  speeds=[(F[q][:,i,j]**2,w) for i,j,q,w in edges]
  if k==0:
   target=np.array([2.286706,2.286706,da@np.sqrt(speeds[2][0].sum(axis=0))])
  z=np.zeros(3)
  for rep in range(4):
   rows=[];error=[]
   scales=np.exp(2.*z)
   for goal,(P,w) in zip(target,speeds):
    A=scales[:,None]*P;v=np.sqrt(A.sum(axis=0))
    length=w@v
    rows.append(A@(w/v)/length)
    error.append(np.log(goal/length))
   z+=np.linalg.solve(np.array(rows),error)
  assert float(np.max(np.abs(error)))<1.e-10


  yield k,z,F,D,V,dr,da

def profile(U,width=.27,radial=False,jets=True):
 X=U[0];p=X*X;d=width**2
 B=p/(p+d);G=2.*d*X/(p+d)**2
 K=2.*d*(d-3.*p)/(p+d)**3
 T=abs(X[:2])-.05
 # Uniform average over the two nearby cutoff thresholds.
 a=np.maximum(T+.0001,0.);b=np.maximum(T-.0001,0.)
 A=a*a+d;H=b*b+d
 B[:2]=((a-b)-width*np.arctan2(width*(a-b),d+a*b))/.0002
 G[:2]=(a*a/A-b*b/H)*np.sign(X[:2])/.0002
 K[:2]=2.*d*(a/A**2-b/H**2)/.0002
 R=[B,G*U[1],G*U[2]]
 if jets:
  for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
   R.append(K*U[a]*U[b]+G*U[j])
 else:U=U[:3]
 def multiply(P,Q):
  T=[P[0]*Q[0]]
  for i in (1,2):T.append(P[0]*Q[i]+P[i]*Q[0])
  if jets:
   for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
    T.append(P[0]*Q[j]+P[j]*Q[0]+P[a]*Q[b]+P[b]*Q[a])
  return np.asarray(T)
 F=np.asarray(R)
 W=multiply(np.roll(F,1,axis=1),np.roll(F,2,axis=1))
 if radial:W=multiply(W,F)
 return multiply(U,W)

def volume(X,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return 8.*dr@Q@da

def price(X,V,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Z=np.cross(V[1],X[2],axis=0)+np.cross(X[1],V[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return float(8.*dr@(dot(W,Z)/Q)@da)

def reach(Y):
 _,a,b,p,q,s=Y
 A=dot(a,a);B=dot(a,b);C=dot(b,b)
 D=A*C-B*B;N=np.cross(a,b,axis=0)/np.sqrt(D)
 P=dot(N,p);Q=dot(N,q);R=dot(N,s)
 h=.5*(A*R+C*P-2.*B*Q)/D
 k=(P*R-Q*Q)/D
 return float(1./(abs(h)+np.sqrt(np.maximum(0.,h*h-k))).max())


def partial(nodes,y):
 i=np.arange(len(nodes),dtype=float)
 V=nodes[None,:]**i[:,None]
 W=y[:,None]**(i[None,:]+1.)/(1.+i)
 return np.linalg.solve(V,W.T).T

def chart(D,Y,n,az,sites):
 # Actual surface weight f(v,phi) and its radial derivative,
 # calculated from the complete second jet in the original labels.
 _,U,V,P,Q,S=Y
 L=D.N.L;C=D.N.C
 W=np.cross(U,V,axis=0)
 K=np.sqrt(dot(W,W))
 J=np.cross(P,V,axis=0)+np.cross(U,Q,axis=0)
 F=L*D.lam*K
 Fv=L*L*D.lam*dot(W,J)/K
 m,h=K.shape
 div=az//240
 assert h==az+1 and 240*div==az
 nodes=np.linspace(0.,1.,div+1)
 op=partial(nodes,nodes[1:])*(.5*np.pi/240.)
 def angle(A):
  y=np.lib.stride_tricks.sliding_window_view(A,div+1,axis=1)[:,::div]
  z=y@op.T
  full=np.cumsum(z[:,:,-1],axis=1)
  z[:,1:]+=full[:,:-1,None]
  return np.column_stack((np.zeros(m),z.reshape(m,-1)))
 P0=angle(F);D0=angle(Fv)
 M=P0[:,-1:]
 p=P0/M
 pv=(D0-p*D0[:,-1:])/M
 pa=F/M
 rr=np.arange(n,dtype=float)/n
 op=partial(rr,np.arange(n+1,dtype=float)/n)
 rad=(M.reshape(-1,n)@op.T)*np.diff(sites)[:,None]
 total=np.cumsum(rad[::-1,-1])[::-1]
 remaining=total[:,None]-rad[:,:-1]
 A=total[0]
 r=np.sqrt(remaining.reshape(-1,1)/A)
 assert np.all(np.diff(r[:,0])<0.) and np.all(np.diff(p,axis=1)>0.)
 # Use covectors dr, r dp in the common area chart.
 # This frame need not be orthogonal for the induced metrics.
 R=(-2.*r*A/M)*(L*U-(D.lam*pv/pa)*V)
 T=(D.lam/(r*pa))*V
 a=dot(R,R);b=dot(R,T);c=dot(T,T)
 assert np.max(abs((a*c-b*b)/(2.*A)**2-1.))<1.e-8
 return r[:,0],p,np.array([a,b,c]),A

def pullback(data,ref,n,az):
 # Evaluate on the material grid of the symmetric middle. Work
 # directly in r,p variables with piecewise Lagrange interpolation
 # on each radial and angular cell. This allows a separate grid test.
 r,p,g,A=data
 u,q,w,B=ref
 assert abs(A/B-1.)<1.e-9
 m,h=p.shape
 k=np.searchsorted(-r[::n],-u,side='right')-1
 k=np.minimum(m//n-1,np.maximum(0,k))
 f=k*n
 R=np.zeros((4,m,h))
 for i in range(n+1):
  pick=f+i<m
  a=f[pick];b=u[pick]
  factor=np.ones_like(b)
  for j in range(n+1):
   if i==j:continue
   pos=a+j<m
   factor[pos]*=(b[pos]-r[a[pos]+j])/(r[a[pos]+i]-r[a[pos]+j])
  R[0,pick]+=factor[:,None]*p[a+i]
  R[1:,pick]+=factor[None,:,None]*g[:,a+i]
 p=R[0];g=R[1:]
 assert np.all(np.diff(p,axis=1)>0.)
 d=az//240
 k=np.arange(az+1,dtype=int)[None,:]
 j=np.clip((k-(p>q))/d,0.,239.).astype(np.int64)*d
 I=np.arange(m,dtype=int)[:,None]
 assert (p[I,j]<=q+1.e-10).all() and (p[I,j+d]>=q-1.e-10).all()
 G=np.zeros_like(g)
 for i in range(d+1):
  factor=np.ones_like(q)
  for l in range(d+1):
   if i!=l:factor*=(q-p[I,j+l])/(p[I,j+i]-p[I,j+l])
  for t in range(3):G[t]+=factor*g[t,I,j+i]
 a,b,c=w
 x,y,z=G
 area=(x*z-y*y)/(4.*B*B)
 # Report interpolation error before normalizing the determinant.
 error=float(abs(area-1.).max()*1.e6)
 x,y,z=G/np.sqrt(area)
 # Stable relative eigenvalues via an orthonormal middle frame.
 H=x/a-1.
 F=(y-b*x/a)/(2.*B)
 J=(a*z-2.*b*y+b*b*x/a)/(4.*B*B)-1.
 value=(abs(H+J)+np.hypot(H-J,2.*F))*5.e5
 assert np.isfinite(value).all()
 idx=np.unravel_index(value.argmax(),value.shape)
 return float(value[idx]),error,list(map(int,idx)),float(np.max(abs(u-r))),float(np.max(abs(p-q))),G

def scalar(Y,dr,da,target):
 U=profile(Y)
 x=(target-volume(Y,dr,da))/price(Y,U,dr,da)
 V=Y+x*U
 x+=(target-volume(V,dr,da))/price(V,U,dr,da)
 V=Y+x*U
 assert abs(volume(V,dr,da)/target-1.)<1.e-11
 return x,V

def trial(setup,grid,plan,x,n,az,steps):
 def source():return compute(setup,grid,plan,x,n,az,steps)
 raw=[];mid=None
 for k,z,F,D,V,dr,da in source():
  Y=F*np.exp(z)[None,:,None,None]
  raw.append(volume(Y,dr,da))
  if k==71*steps:mid=(D,Y,dr,da)
 target=.5*(max(raw)+min(raw))
 D,Y,dr,da=mid
 _,M=scalar(Y,dr,da,target)
 ref=chart(D,M,n,az,setup.sites)
 assert abs(ref[3]*8./target-1.)<1.e-11
 del mid,M
 report('BASE',n=n,az=az,steps=steps,low=min(raw),high=max(raw),target=target,elapsed=time.monotonic()-start)
 rows=[];peak=(-1.,);best=None
 for k,z,F,D,V,dr,da in source():
  Y=F*np.exp(z)[None,:,None,None]
  l,T=scalar(Y,dr,da,target)
  data=chart(D,T,n,az,setup.sites)
  v,err,idx,mr,mp,G=pullback(data,ref,n,az)
  a,b,c=ref[2]
  u=(G[0]-a)/a
  s=(G[1]-b-b*u)/(2.*ref[3])
  # Also record the mixed component relative to the middle.
  row=[k/steps,l,reach(T),v,err,mr,mp,float(abs(s).max()*1.e6),*idx]
  rows.append(row)
  if v>peak[0]:
   peak=(v,k/steps,float(D.N.v[idx[0]]),float(D.N.phi[idx[1]]))
  if k in (0,3*steps,31*steps,53*steps,71*steps):
   report('POSITION',time=k/steps,amplitude=l,measured=v,defect=err,
          at=idx,memory=memory(),elapsed=time.monotonic()-start)
 out=np.asarray(rows,dtype='<f8')
 report('TRANSPORT',n=n,az=az,steps=steps,peak=peak,
        peak_area=float(out[:,4].max()),radial=float(out[:,5].max()),angular=float(out[:,6].max()),
        shear=float(out[:,7].max()),radius=float(out[:,2].min()),amplitude=float(abs(out[:,1]).max()),
        sha256=hashlib.sha256(out.tobytes()).hexdigest(),memory=memory(),elapsed=time.monotonic()-start)
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 trial(setup,old,plan,x,5,480,1)
 trial(setup,old,plan,x,6,720,2)
if __name__=='__main__':main()