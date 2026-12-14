"""Retain the high angular remainder of the actual area discrepancy.
Use modal smoothing for only its first harmonics. Test the material
map with genuine second physical jets and independent grids.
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


def fields(D,Y,n,az,sites):
 _,U,V,P,Q,S=Y
 L=D.N.L;C=D.N.C
 W=np.cross(U,V,axis=0)
 K=np.sqrt(dot(W,W))
 J=np.cross(P,V,axis=0)+np.cross(U,Q,axis=0)
 T=np.cross(Q,V,axis=0)+np.cross(U,S,axis=0)
 F=L*D.lam*K
 Fv=L*L*D.lam*dot(W,J)/K
 Fa=L*D.lam**2*dot(W,T)/K
 m,h=K.shape
 div=az//240
 assert h==az+1 and 240*div==az
 nodes=np.linspace(0.,1.,div+1)
 op=partial(nodes,nodes[1:])*(.5*np.pi/240.)
 def angle(A,op=op):
  m=A.shape[0]
  y=np.lib.stride_tricks.sliding_window_view(A,div+1,axis=1)[:,::div]
  z=y@op.T
  full=np.cumsum(z[:,:,-1],axis=1)
  z[:,1:]+=full[:,:-1,None]
  return np.column_stack((np.zeros(m),z.reshape(m,-1)))
 M=angle(F)[:,-1:]
 Mv=angle(Fv)[:,-1:]
 rr=np.arange(n,dtype=float)/n
 op=partial(rr,np.arange(n+1,dtype=float)/n)
 def vertical(A):
  rad=(op@A.reshape(-1,n,A.shape[1]))*np.diff(sites)[:,None,None]
  total=np.cumsum(rad[::-1,-1],axis=0)[::-1]
  return (total[:,None,:]-rad[:,:-1]).reshape(m,-1)
 s=vertical(M);A=s[0,0]
 U=vertical(F)/A
 Ua=vertical(Fa)/A
 D0=angle(U[:1])
 return dict(f=F/A,fv=Fv/A,fa=Fa/A,q=U,qa=Ua,b=D0,A=A,s=s/A,ds=-M/A,dds=-Mv/A,pa=F/M,
             paa=Fa/M,pav=(Fv-F*Mv/M)/M,Y=Y)


def mean_shift(D,ref,R,az,mode,Rphi,Rv,Rvphi,Rvv):
 sigma,count=mode
 # Given the residual radial primitives, use a scalar potential
 # J whose angular derivative compensates their angular modes.
 # A tridiagonal solve for each mode damps rapid radial changes.
 from scipy.fft import dct,dst
 from scipy.linalg import solve_banded
 count=min(az-1,count)
 r=D.N.v
 m=len(r)
 w=2.*np.arange(1,count+1)
 a=dct(R,1,axis=1)[:,1:count+1]/az
 rhs=a*w
 v=np.r_[r,1.]
 h=np.diff(v)
 left=2./(h[:-1]*(h[:-1]+h[1:]))
 right=2./(h[1:]*(h[:-1]+h[1:]))
 radius=(sigma*(1.-r[1:]))**2
 y=np.zeros_like(a)
 ab=np.zeros((3,m-1))
 ab[0,1:]=-right[:-1]*radius[:-1]
 ab[2,:-1]=-left[1:]*radius[1:]
 for j,q in enumerate(w):
  ab[1]=q*q+radius*(left+right)
  y[1:,j]=solve_banded((1,1),ab,rhs[1:,j],check_finite=False)
 # Match a C2 piecewise quintic to these values and two jets.
 # Suppress the correction at the pole to avoid a direction
 # dependent polar differential. The endpoint factors also
 # keep the reflected waist jet compatible.
 d2=np.zeros_like(y)
 d2[1:]=(y[1:]*w*w-rhs[1:])/radius[:,None]
 d1=np.gradient(np.vstack([y,np.zeros(count)]),v,axis=0,edge_order=2)[:-1]
 x=np.clip((r-.90)/.085,0.,1.)
 H=(1.-x**3*(10.+x*(-15.+6.*x)))[:,None]
 P=(-30.*x*x*(1.-x)**2/.085)[:,None]
 Q=(-60.*x*(1.-x)*(1.-2.*x)/.085**2)[:,None]
 y,d1,d2=H*y,H*d1+P*y,H*d2+2.*P*d1+Q*y
 def cosine(x):
  return dct(np.pad(x,((0,0),(1,az-count))),1,axis=1)*.5
 def sine(x):
  return np.pad(dst(np.pad(x,((0,0),(0,az-1-count))),1,axis=1)*.5,((0,0),(1,1)))
 u=cosine(y*w)
 ua=sine(-y*w*w)
 ds=ref['ds'];dd=ref['dds']
 # u=J_phi, eta=J_v/ds and eta_v=partial_v(eta).
 eta=sine(d1/ds)
 du=d1*w/ds
 ea=cosine(du)
 eaa=sine(-du*w)
 tmp=d2/ds-d1*dd/ds**2
 ev=sine(tmp)
 eva=cosine(tmp*w)
 # The retained remainder is the actual field minus its mean and
 # the low cosine polynomial. Integrate the full angular primitive
 # before subtracting the primitive of the low part.
 div=az//240
 nodes=np.linspace(0.,1.,div+1)
 op=partial(nodes,nodes[1:])*(.5*np.pi/240.)
 def high(x):
  Y=np.lib.stride_tricks.sliding_window_view(x,div+1,axis=1)[:,::div]
  Z=Y@op.T
  full=np.cumsum(Z[:,:,-1],axis=1)
  Z[:,1:]+=full[:,:-1,None]
  primitive=np.column_stack((np.zeros(m),Z.reshape(m,-1)))
  base=primitive[:,-1:]/(.5*np.pi)
  a=dct(x,1,axis=1)[:,1:count+1]/az
  value=x-base-cosine(a)
  angular=sine(-a*w)
  integrated=primitive-base*D.N.phi-sine(a/w)
  return value,angular,integrated
 v0,l0,q0=high(R)
 v1,l1,q1=high(Rv)
 v2,l2,q2=high(Rvv)
 u+=H*v0
 ua+=H*(Rphi-l0)
 angular=(H*v1+P*v0)/ds
 primitive=(H*q1+P*q0)/ds
 eta+=primitive
 ea+=angular
 eaa+=(H*(Rvphi-l1)+P*(Rphi-l0))/ds
 ev+=(H*q2+2.*P*q1+Q*q0-dd*primitive)/ds
 eva+=(H*v2+2.*P*v1+Q*v0-dd*angular)/ds
 return u,ua,eta,ea,eaa,ev,eva

def motion(D,t,ref,n,az,mode):
 # Common conditional angle at the reference. The extra
 # displacement is the angular primitive of the change in area
 # between the pole and the waist. Use one smooth weight in s.
 assert abs(t['A']/ref['A']-1.)<1.e-9
 s=ref['s'];ds=ref['ds'];f=ref['f']
 h=s*s*(1.5-.5*s)
 p=3.*s-1.5*s*s
 z=3.-3.*s
 da=t['q'][0]-ref['q'][0]
 d=t['b']-ref['b']
 dd=t['qa'][0]-ref['qa'][0]
 R=t['q']-ref['q']-h*da
 Q=t['qa']-ref['qa']-h*dd
 rv=ref['f']-t['f']-p*ds*da
 ra=ref['fa']-t['fa']-p*ds*dd
 rr=ref['fv']-t['fv']-(z*ds*ds+p*ref['dds'])*da
 u,ua,eta,ea,eaa,ev,eva=mean_shift(D,ref,R,az,mode,Q,rv,ra,rr)
 R-=u;Q-=ua
 eta+=p*d
 ea+=p*da
 eaa+=p*dd
 ev+=z*ds*d
 eva+=z*ds*da
 V=ref['pa']+ea
 W=ref['paa']+eaa
 assert V.min()>.01
 a=-eta/V
 a-=.5*W*a*a/V
 av=-(ref['pav']*a+ev+eva*a)/(V+W*a)
 aa=ref['pa']/(V+W*a)
 # Only the angular derivative of the small difference
 # needs one sampled derivative for this Taylor test.
 B=np.gradient(Q,np.pi*.5/az,axis=1,edge_order=2)
 theta=t['f']+a*t['fa']
 u=(R+a*(Q+.5*a*B))/theta
 u-=.5*t['fv']*u*u/theta
 den=theta+t['fv']*u
 w=(Q+a*B-u*t['fa'])/den
 ua=w*aa
 uv=(f+a*ref['fa']-ds*(ea+a*eaa))/den+w*av
 # Taylor through the physical second jet. Test the true
 # quadratic Gram of the composed differential estimate.
 _,U,V,P,Q,S=t['Y']
 L=D.N.L;W=D.lam
 X=U+P*(L*u)+Q*(W*a)
 Y=V+Q*(L*u)+S*(W*a)
 first=X*uv+Y*(av*W/L)
 second=X*(ua*L/W)+Y*aa
 _,A,E,*_=ref['Y']
 c=dot(A,A);b=dot(A,E);k=dot(E,E)
 x=dot(first,first);y=dot(first,second);z=dot(second,second)
 g=c*k-b*b
 H=x/c-1.
 F=(y-b*x/c)/np.sqrt(g)
 J=(c*z-2.*b*y+b*b*x/c)/g-1.
 residual=(abs(H+J)+np.hypot(H-J,2.*F))*5.e5
 assert np.isfinite(residual).all()
 j=np.unravel_index(residual.argmax(),residual.shape)
 error=float(abs((x*z-y*y)/g-1.).max()*1.e6)
 return [float(residual[j]),error,float(abs(u).max()),float(abs(a).max()),
         float(abs(F).max()*1.e6),float(D.N.v[j[0]]),float(D.N.phi[j[1]])]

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
 ref=fields(D,M,n,az,setup.sites)
 assert abs(ref['A']*8./target-1.)<1.e-11
 del mid,M
 report('BASE',n=n,az=az,steps=steps,low=min(raw),high=max(raw),target=target,elapsed=time.monotonic()-start)
 modes=[(.26,96),(.46,180),(.65,280),(.35,350)]
 data=[[] for _ in modes]
 for k,z,F,D,V,dr,da in source():
  Y=F*np.exp(z)[None,:,None,None]
  l,T=scalar(Y,dr,da,target)
  current=fields(D,T,n,az,setup.sites)
  for mode,rows in zip(modes,data):
   row=[k/steps,l]+motion(D,current,ref,n,az,mode)
   rows.append(row)
   if k in (0,3*steps,27*steps,31*steps,53*steps,71*steps):
    report('POSITION',mode=mode,time=k/steps,measured=row[2],defect=row[3],at=row[-2:],
           memory=memory(),elapsed=time.monotonic()-start)
 for mode,rows in zip(modes,data):
  out=np.asarray(rows,dtype='<f8')
  peak=out[np.argmax(out[:,2])]
  report('GRAPH',mode=mode,n=n,az=az,steps=steps,peak=peak.tolist(),
         peak_area=float(out[:,3].max()),radial=float(out[:,4].max()),angular=float(out[:,5].max()),
         shear=float(out[:,6].max()),amplitude=float(abs(out[:,1]).max()),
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