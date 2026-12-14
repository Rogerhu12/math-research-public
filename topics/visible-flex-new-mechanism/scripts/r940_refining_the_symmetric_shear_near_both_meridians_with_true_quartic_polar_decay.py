"""Refine the actual meridian layers while keeping one
exponential tensor and the real polar order.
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
 return dict(angle=angle,vertical=vertical,f=F/A,fv=Fv/A,fa=Fa/A,q=U,qa=Ua,b=D0,A=A,s=s/A,ds=-M/A,dds=-Mv/A,pa=F/M,
             paa=Fa/M,pav=(Fv-F*Mv/M)/M,Y=Y)


def endpoint_polynomial(q,order,reverse):
 z=1.-q if reverse else q
 j=order
 a=1.-z
 v=a**j*(1.+j*z)-60./(j+2)*z*z*a*a
 d=-j*(j+1)*z*a**(j-1)-120./(j+2)*z*a*(1.-2.*z)
 F=1.-a**(j+1)-j/(j+2.)*(1.-a**(j+2))-2./(j+2)*z**3*(10.+z*(-15.+6.*z))
 return v,(-d if reverse else d),(-F if reverse else F)

def speed(D,g):
 _,U,V,P,Q,S=g['Y']
 # Length densities and their ordinary derivatives.
 L=D.N.L;C=D.N.C
 u=U[:,:,[0,-1]];p=P[:,:,[0,-1]]
 a=V[:,:1,:];b=S[:,:1,:]
 w=np.sqrt(dot(u,u));h=np.sqrt(dot(a,a))
 return L*w,L**2*dot(u,p)/w,C*h,C**2*dot(a,b)/h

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


def reference_graph(D,t,ref,n,az,mode):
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
 return R,Q,eta,ea,eaa,ev

def boundary(D,t,ref,n,base):
 _,_,eta,ea,eaa,ev=base
 vert=t['vertical'];angle=t['angle']
 v=D.N.v
 a,u,b,y=speed(D,t);A,U,B,Y=speed(D,ref)
 # Meridians are integrated down from the pole. Waist angles
 # are integrated from zero. Approximate both shifts to order two.
 z=(vert(a)-vert(A))/a
 z-=.5*u*z*z/a
 dz=A/(a+z*u)
 w=(angle(b)-angle(B))/B
 w-=.5*Y*w*w/B
 dw=b/(B+w*Y)
 # The two derivatives at the pole.
 from math import comb
 wt=np.array([(-1)**(n-i+1)*comb(n,i) for i in range(n)])
 d=wt@dz[-n:]
 C=np.cos(D.N.phi)[None,:]
 S=np.sin(D.N.phi)[None,:]
 pa=ref['pa'];paa=ref['paa'];M=-ref['ds']
 beta=t['q'][0:1];x=ref['s']
 h=x*x*(1.5-.5*x)
 p=3.*x-1.5*x*x
 z2=3.-3.*x
 diff=t['q'][:1]-ref['q'][:1]
 g=pa+ea
 left=d.prod()/((d[1]*C)**2+(d[0]*S)**2)/(.5*np.pi)
 right=(pa[:1]+paa[:1]*w)*dw
 # Differences from the baseline mixed density.
 L0=(left-2./np.pi)/beta
 L1=(right-g[:1])/beta
 N=((t['f'][:,[0,-1]]+z*t['fv'][:,[0,-1]])*dz/M-g[:,[0,-1]])/beta[:,[0,-1]]
 L=np.vstack([L0,L1]);corners=L[:,[0,-1]]
 # Eliminate small sampled integral defects using bubbles that
 # vanish to first order at the endpoints.
 r=30.*x*x*(1.-x)**2
 Y=t['b']
 k=30.*Y*Y*(1.-Y)**2
 L-=angle(L*beta)[:,-1:]/angle(k*beta)[0,-1]*k
 N-=vert(N*M)[0]/vert(r*M)[0]*r
 dL=np.gradient(L,D.N.phi,axis=1,edge_order=2)
 dN=np.gradient(N,D.N.v,axis=0,edge_order=2)
 dL[:,[0,-1]]=0.;dN[0]=0.
 return L,N,dL,dN,angle(L*beta),vert(N*M),corners


def edge_basis(q,h):
 # Compact mean-zero bump, derivative and primitive.
 x=q.ravel()
 def rule(reverse):
  u=np.clip(((1.-x) if reverse else x)/h,0.,1.)
  y=1.-u*u
  b=y**3*(1.-9.*u*u)
  d=(-6.*u*y*y*(1.-9.*u*u)-18.*u*y**3)/h
  F=h*u*y**4
  return (b,-d,-F) if reverse else (b,d,F)
 return [np.column_stack(pair) for pair in zip(rule(0),rule(1))]

def decompose(q,dq,v,d,z):
 # v is a two-column edge value, d is its material derivative,
 # z is its primitive in the cumulative coordinate q.
 # Coarse approximants of the primitive are clamped with zero
 # value and two vanishing derivatives at both ends. Differentiate
 # back, preserving both traces and the mean of each difference.
 from scipy.interpolate import BSpline
 x=np.clip(q.ravel(),0.,1.)
 bins=[8,16,32,64,128,256]
 pre=np.zeros_like(z)
 dv=np.zeros_like(v)
 dd=np.zeros_like(d)
 parts=[]
 for n in bins:
  seq=np.arange(1,n,dtype=float)/n
  T=np.r_[np.zeros(6),seq,np.ones(6)]
  knots=np.array([np.mean(T[i+1:i+6]) for i in range(n+5)])
  vals=np.zeros((n+5,2))
  for i in range(2):
   if x[0]<x[-1]:
    vals[3:-3,i]=np.interp(knots[3:-3],x,z[:,i])
   else:
    vals[3:-3,i]=np.interp(knots[3:-3],x[::-1],z[::-1,i])
  H=BSpline(T,vals,5)
  a,b0,c=H(x),H(x,1),H(x,2)*dq
  parts.append((b0-dv,c-dd,a-pre,n))
  pre,dv,dd=a,b0,c
 parts.append((v-dv,d-dd,z-pre,512))
 return parts

def prepare_edges(t,ref,edges):
 L,N,dL,dN,iL,iN,C=edges
 x=ref['s'];y=t['b']
 dx=ref['ds'];dy=t['q'][0:1]
 A,U,I=edge_basis(x,.4)
 B,V,J=edge_basis(y,.4)
 # Separate the corner interpolation, then each remaining trace
 # has zero boundary data and zero integral.
 rows=decompose(y.T,dy.T,L.T-B@C.T,dL.T-(V*dy.T)@C.T,iL.T-J@C.T)
 cols=decompose(x,dx,N-A@C,dN-(U*dx)@C,iN-I@C)
 return [A,U*dx,I],[(b@C.T) for b in (B,V*dy.T,J)],rows,pole_columns(x,dx,cols)

def pole_columns(x,dx,cols):
 # The radial cumulative s is comparable to squared polar radius.
 # Partition each primitive at scales s around 1,1/2,1/4,..., then
 # differentiate back to obtain exactly the same boundary function.
 blocks=[]
 for p,q,r,n in cols:
  v=x*0.+1.;d=x*0.;dd=x*0.
  for m in range(10):
   scale=2.**m
   if 2*scale>=n:
    a=b=c=0.
   else:
    u=np.clip(2.*scale*x-1.,0.,1.)
    a=1.-u**3*(10.+u*(-15.+6.*u))
    b=-60.*scale*u*u*(1.-u)**2
    c=-240.*scale**2*u*(1.-u)*(1.-2.*u)
   w=v-a;z=d-b;t=dd-c
   blocks.append((w*p+z*r,w*q+dx*(2.*z*p+t*r),w*r,n/scale))
   v,d,dd=a,b,c
   if 2*scale>=n:break
 return blocks

def correction(t,ref,edges,order):
 left,right,rows,cols=edges
 x=ref['s'];y=t['b']
 dx=ref['ds'];dy=t['q'][0:1]
 L=[left];R=[right]
 for p,q,r,n in rows:
  a,b,c=edge_basis(x,min(.85,4./n))
  L.append((a,b*dx,c));R.append((p,q,r))
 for p,q,r,n in cols:
  a,b,c=edge_basis(y,min(.85,order/n))
  L.append((p,q,r));R.append((a,b*dy.T,c))
 A,U,I=[np.hstack(z) for z in zip(*L)]
 B,V,J=[np.hstack(z).T for z in zip(*R)]
 return A@B,A@J,U@J,I@B,I@V
def motion(D,t,ref,n,az,order,edges,base,training=False,center=None):
 res,angular,eta,ea,eaa,ev=base
 # All fields below are evaluated in mixed variables (v,theta).
 assert abs(t['A']/ref['A']-1.)<1.e-9
 x=ref['s'];dx=ref['ds'];beta=t['q'][:1];db=t['qa'][:1]
 h=x*x*(1.5-.5*x);p=3.*x-1.5*x*x;z=3.-3.*x
 da=t['q'][:1]-ref['q'][:1]
 d=t['b']-ref['b']
 dd=t['qa'][:1]-ref['qa'][:1]
 value,phi,pv,radial,ra=correction(t,ref,edges,order)
 pa=ref['pa'];paa=ref['paa'];pav=ref['pav']
 coeff=pa+ea+beta*value
 assert coeff.min()>.01
 a=(phi+eta)/pa
 a-=.5*paa*a*a/pa
 aa=coeff/(pa+paa*a)
 av=(pv+ev-pav*a)/(pa+paa*a)
 R=res-beta*radial
 Ra=angular-db*radial-beta*ra
 u=R/t['f']
 u-=.5*t['fv']*u*u/t['f']
 q=t['f']+t['fv']*u
 uv=-dx*coeff/q
 ua=(Ra-u*t['fa'])/q
 # Compose the two physical first derivatives at the separate
 # shifted arguments in the same mixed chart.
 L=D.N.L;W=D.lam
 _,U,V,P,Q,S=t['Y']
 X=U+P*(L*u);Y=V+Q*(L*u)
 first=X*uv
 second=X*(ua*L/W)+Y
 _,U,V,P,Q,S=ref['Y']
 X=U+Q*(W*a);Y=V+S*(W*a)
 A=X+Y*(av*W/L)
 E=Y*aa
 c=dot(A,A);b=dot(A,E);k=dot(E,E)
 x=dot(first,first);y=dot(first,second);z=dot(second,second)
 g=c*k-b*b
 H=x/c-1.
 F=(y-b*x/c)/np.sqrt(g)
 J=(c*z-2.*b*y+b*b*x/c)/g-1.
 if training:return .5*(H-J),F
 if center is not None:H,F,J=centered(D,center,a,X,Y,A,H,F,J)
 residual=(abs(H+J)+np.hypot(H-J,2.*F))*5.e5
 assert np.isfinite(residual).all()
 j=np.unravel_index(residual.argmax(),residual.shape)
 error=float(abs((x*z-y*y)/g-1.).max()*1.e6)
 edge=max(residual[0].max(),residual[:,[0,-1]].max())
 return [float(residual[j]),error,float(abs(u).max()),float(abs(a).max()),
         float(abs(F).max()*1.e6),float(D.N.v[j[0]]),float(D.N.phi[j[1]]),float(edge),
         float((coeff/beta).min())]

def scalar(Y,dr,da,target):
 U=profile(Y)
 x=(target-volume(Y,dr,da))/price(Y,U,dr,da)
 V=Y+x*U
 x+=(target-volume(V,dr,da))/price(V,U,dr,da)
 V=Y+x*U
 assert abs(volume(V,dr,da)/target-1.)<1.e-11
 return x,V


def basis_set(D,sites,angles,pick,initial):
 from scipy.interpolate import BSpline
 def axis(nodes,values,last):
  d=4 if last==4 else 3
  knots=np.r_[np.repeat(nodes[0],d),nodes,np.repeat(nodes[-1],d)]
  m=len(knots)-d-1
  op=BSpline(knots,np.eye(m)[:,3:m-last],d)
  return [sp.csr_matrix(op(values,k)) for k in (0,1,2)]
 sites=np.asarray(sites)
 sites=np.sort(np.r_[sites,.5*(sites[-8:-1]+sites[-7:])])
 r,j=pick
 A=axis(sites,D.N.v[r],4);nodes=np.linspace(0.,np.pi/2.,angles+1)
 half=(np.arange(16)+.5)*np.pi/(2.*angles)
 nodes=np.sort(np.r_[nodes,half,.5*np.pi-half])
 B=axis(nodes,D.N.phi[j],3)
 row=((1,0),(0,1),(2,0),(1,1),(0,2))
 if initial:return [sp.kron(A[i],B[k],format='csr') for i,k in row]
 def apply(coef):
  mat=coef.reshape(A[0].shape[1],B[0].shape[1])
  return [(B[k]@(A[i]@mat).T).T for i,k in row]
 return apply

def linear(D,ref,sites,az,n):
 # One true divergence-free vector field on the physical middle.
 # Its first variation acts on both traceless strain components.
 from scipy.sparse.linalg import splu
 r=np.arange(0,len(D.N.v))
 j=np.arange(1,az)
 pick=(r,j)
 sites=np.asarray(sites)
 angles=240
 K=basis_set(D,sites,angles,pick,True)
 op=basis_set(D,sites,angles,(slice(None),slice(None)),False)
 def tr(X):return X[...,r,:][...,j]
 _,U,V,P,Q,S=tr(ref['Y'])
 f=tr(ref['f']);fv=tr(ref['fv']);fa=tr(ref['fa'])
 L=D.N.L;W=D.lam[r,:1]
 a=dot(U,U);b=dot(U,V);c=dot(V,V)
 x=1./np.sqrt(a);z=np.sqrt(a/(a*c-b*b));y=-b*z/a
 e=x*U;g=y*U+z*V
 coeff=[(W*Q/f-(W/L)*V*fv/f**2,W*S/f-V*fa/f**2),
        (-L*P/f+U*fv/f**2,-L*Q/f+(L/W)*U*fa/f**2),
        ((W/L)*V/f,np.zeros_like(V)),(-U/f,V/f),(np.zeros_like(U),-(L/W)*U/f)]
 p=[];q=[]
 for B,(G,H) in zip(K,coeff):
  A=x*G;Z=y*G+z*H
  p.append(B.multiply((dot(e,A)-dot(g,Z)).ravel()[:,None]))
  q.append(B.multiply((dot(e,Z)+dot(g,A)).ravel()[:,None]))
 J=sp.vstack([sum(p),sum(q)],format='csr')
 del K,p,q
 h=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel())
 assert h.min()>0.
 J=(J@sp.diags(1./h)).tocsr()
 JT=J.T.tocsr()
 reg=1.e-8
 solve=splu((JT@J+reg*sp.eye(len(h))).tocsc())
 report('SOLVER',m=J.shape[0],n=J.shape[1],nonzero=J.nnz,
        low=float(h.min()),high=float(h.max()),memory=memory(),elapsed=time.monotonic()-start)
 def fit(errors,goal,count):
  # Orthogonal elimination of the common symmetric center, up to
  # the linear solver tolerance. All sites use the same operator.
  R=np.asarray([[tr(row).ravel() for row in pair] for pair in errors])
  R=np.ascontiguousarray(R.reshape(len(R),-1).T)
  a=R*0.;u=a.copy()
  def symmetric(x):
   C=x.reshape(2,len(r),len(j)).copy()
   C[0]=.5*(C[0]+C[0,:,::-1])
   C[1]=.5*(C[1]-C[1,:,::-1])
   C[:,0]=0.
   return C.ravel()
  def magnitude(x):
   return np.hypot(*x.reshape(2,-1,x.shape[1]))
  def pressure(x):
   v=x-symmetric(x.mean(axis=1))[:,None]
   v=v-J@solve.solve(JT@v)
   norm=float(magnitude(v).sum())
   if norm<1.e-15:return 0.
   return float((v*R).sum())/norm
  best=1.e20;dual=0.;old=float(magnitude(R).max())
  for k in range(count):
   rhs=a-u-R
   coef=solve.solve(JT@rhs)
   tangent=J@coef
   center=symmetric((tangent-rhs).mean(axis=1))
   y=R+tangent-center[:,None]
   peak=float(magnitude(y).max())
   if peak<best:best=peak;chosen=coef;fixed=center
   t=1.65*y-.65*a+u
   a=(t.reshape(2,-1,len(errors))/np.maximum(1.,magnitude(t)/goal)[None,:]).reshape(t.shape)
   u=t-a
   if (k+1)%8==0:
    dual=max(dual,pressure(u))
    report('ITER',iteration=k+1,peak=peak*1.e6,best=best*1.e6,dual=dual*1.e6,
           target=goal*1.e6,elapsed=time.monotonic()-start,memory=memory())
    goal=max(.000056,.45*best+.55*dual)
  Q=np.zeros((2,len(r)+1,az+1))
  Q[:,:-1,1:-1]=fixed.reshape(2,len(r),len(j))
  report('FIT',initial=old*1.e6,peak=best*1.e6,normal=float(np.hypot(*Q).max())*1.e6,
         dual=dual*1.e6,elapsed=time.monotonic()-start)
  return chosen.T/h,Q,np.r_[D.N.v,1.],D.N.phi
 return fit

def matrix_field(U):
 from scipy.interpolate import RectBivariateSpline
 _,Q,x,y=U
 return [RectBivariateSpline(x,y,z,s=0.) for z in Q]

def centered(D,center,a,X,Y,A,H,F,J):
 # In material coordinates the comparison tensor is exp(C)
 # in the middle orthonormal frame. Rotate it to the measured
 # mixed frame using the first direction of the reference surface.
 v=D.N.v[:,None];p=D.N.phi[None,:]+a
 u,r=[q.ev(v,p) for q in center]
 c=dot(X,X);b=dot(X,Y);d=dot(Y,Y)
 x=dot(X,A)/np.sqrt(c)
 y=(dot(Y,A)-b*dot(X,A)/c)*np.sqrt(c/(c*d-b*b))
 g=x*x+y*y
 cos=(x*x-y*y)/g;sin=2.*x*y/g
 R=np.hypot(u,r)
 sh=np.sinh(R)/np.maximum(R,1.e-30)
 p=np.cosh(R)+sh*(u*cos+r*sin)
 q=sh*(-u*sin+r*cos)
 return ((1.+H)/p-1.,F-q*(1.+H)/p,p*(1.+J)-2.*q*F+q*q*(1.+H)/p-1.)

def revise(base,ref,jets):
 R,Q,eta,ea,eaa,ev=base
 ds=ref['ds'];dd=ref['dds']
 v,a,vv,va,aa=jets
 return R-a,Q-aa,eta+v/ds,ea+va/ds,eaa,ev+(vv-dd*(v/ds))/ds

def trial(setup,grid,plan,x,n,az,steps,weights=None):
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

 orders=(4.,)
 search=weights is None
 chosen=(0,3,12,19,21,22,23,24,25,27,31,35,44,45.5,53,71)
 def selected():
  for k,z,F,D,V,dr,da in source():
   if k/steps not in chosen:continue
   Y=F*np.exp(z)[None,:,None,None]
   l,T=scalar(Y,dr,da,target)
   current=fields(D,T,n,az,setup.sites)
   base=reference_graph(D,current,ref,n,az,(.65,280))
   edges=prepare_edges(current,ref,boundary(D,current,ref,n,base))
   yield k,l,D,current,edges,base
 if search:
  fit=linear(D,ref,setup.sites,az,n)
  errors=[]
  for k,l,D,t,edges,base in selected():
   errors.append(motion(D,t,ref,n,az,4.,edges,base,True))
  weights=fit(errors,.000073,112)
  del errors,fit
 apply=basis_set(D,setup.sites,240,(slice(None),slice(None)),False)
 center=matrix_field(weights)
 data=[[] for _ in orders]
 for k,l,D,current,edges,base in selected():
  for mode,rows in zip(orders,data):
   jets=apply(weights[0][chosen.index(k/steps)])
   fixed=revise(base,ref,jets)
   row=[k/steps,l]+motion(D,current,ref,n,az,mode,edges,fixed,False,center)
   rows.append(row)
   report('POSITION',mode=mode,time=k/steps,measured=row[2],defect=row[3],at=row[7:9],edge=row[9],
          memory=memory(),elapsed=time.monotonic()-start)
 for mode,rows in zip(orders,data):
  out=np.asarray(rows,dtype='<f8')
  peak=out[np.argmax(out[:,2])]
  report('GRAPH',mode=mode,n=n,az=az,steps=steps,peak=peak.tolist(),
         edge=float(out[:,9].max()),density=float(out[:,10].min()),peak_area=float(out[:,3].max()),radial=float(out[:,4].max()),angular=float(out[:,5].max()),
         shear=float(out[:,6].max()),amplitude=float(abs(out[:,1]).max()),
         sha256=hashlib.sha256(out.tobytes()).hexdigest(),memory=memory(),elapsed=time.monotonic()-start)

 return weights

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
 weights=trial(setup,old,plan,x,5,720,2)
 np.savez('meridian-shear.npz',controls=weights[0],center=weights[1],v=weights[2],phi=weights[3])
 report('SAVE',sha256=hashlib.sha256(Path('meridian-shear.npz').read_bytes()).hexdigest(),shape=weights[0].shape)
 trial(setup,old,plan,x,6,960,2,weights)
if __name__=='__main__':main()