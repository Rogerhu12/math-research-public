"""Keep the physical and registration data. Reconstruct one symmetric
Hermite comparison with zero derivatives of the small center at the
knots, then test both quartic signs over every spatial grid point."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,system,recenter,target_map,prox,
 interval,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,measure
from scipy.interpolate import RectBivariateSpline
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import focus_rows

def physical(D,N,coeff,F,fixed):
 Z,X,Y,J,K,H=F
 w,u,v,t,r,z=[(M@coeff).reshape(X.shape[1:])*1.e-6 for M in N]
 # All three world components, all two jets, exact graph formula.
 Q=Z+stretch(w*Z)
 U=X+stretch(w*X+u*Z)
 V=Y+stretch(w*Y+v*Z)
 R=J+stretch(w*J+2.*u*X+t*Z)
 S=K+stretch(w*K+v*X+u*Y+r*Z)
 W=H+stretch(w*H+2.*v*Y+z*Z)
 dr,da=area_weights(D)

 Y=np.array([Q,U,V,R,S,W])
 z=fixed[:3]
 Y*=np.exp(z)[None,:,None,None]
 lam=fixed[3];data=Y+lam*profile(Y)
 return np.r_[z,lam],data

def refined_graph(D,grid):
 R=interval(D.N.v,D.f.sites,'even','pole',(0,1,2))
 angle=80
 A=interval(D.N.phi,np.linspace(0.,np.pi/2.,angle+1),'even','even',(0,1,2))
 p=D.N.L;w=D.lam[:,:1]
 result=[]
 for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  c=np.ones_like(w)/p**i/w**j
  B=sp.kron(R[i].multiply(c),A[j],format='csr')
  result.append(B)
 assert result[0].shape[1]%81==0
 return result



def reference(ref,common,v,p):
 a,b,c=[z.ev(v,p) for z in ref]
 r=np.sqrt(a/(a*c-b*b))
 w=(1./np.sqrt(a),-b*r/a,r)
 return recenter(w,np.stack([z.ev(v,p) for z in common]))

def matrix(w):
 a,b,c=w
 return 1./a**2,-b/(a*a*c),(1.+(b/a)**2)/c**2

from scipy.optimize import minimize
from scipy.ndimage import maximum_filter
n1,n2=500,480
nv,nw=n1+1,n2+1
unit=1.e-9
goal=72.95

def locate(v,p):
 a=v*n1;b=p*(n2*2/np.pi)
 i=np.clip(a.astype(np.int32),0,n1-1)
 j=np.clip(b.astype(np.int32),0,n2-1)
 return i,j,a-i,b-j

def basis4(x):
 y=1.-x
 w=np.stack([y**3,4.-6.*x**2+3.*x**3,4.-6.*y**2+3.*y**3,x**3],axis=1)/6.
 d=np.stack([-3.*y**2,-12.*x+9.*x**2,12.*y-9.*y**2,3.*x**2],axis=1)/6.
 return w,d

def charts(raw):
 v,p,L,C,M=raw[:5]
 i,j,x,y=locate(v,p)
 I=i[:,None]+np.arange(-1,3);J=j[:,None]+np.arange(-1,3)
 valid=((I>=2)&(I<=n1-2))[:,:,None]&((J>=2)&(J<=n2-2))[:,None,:]
 ids=(I[:,:,None]*nw+J[:,None,:]).reshape(-1,16)
 a,b=basis4(x);d,e=basis4(y)
 def design(r,s):
  z=((r[:,:,None]*s[:,None,:])*valid).reshape(-1,16)
  B=sp.csr_matrix((z.ravel(),np.clip(ids,0,nv*nw-1).ravel(),np.arange(0,16*len(v)+1,16)),
                  shape=(len(v),nv*nw))
  B.eliminate_zeros()
  return B
 return design(a,d),design(b*(n1/L)[:,None],d),design(a,e*((2.*n2/np.pi)/M)[:,None])

def mark(raw,coef):
 z=coef.reshape(nv,nw,2)
 J=maximum_filter(np.any(z!=0.,axis=2),size=5,mode='constant')
 i,j,_,_=locate(raw[0],raw[1])
 return np.flatnonzero(J[i,j])

def representation(A,coef,ref,common,J=None):
 v,p,L,C,M,V,P,i,j,k,l,a,b,c=A
 if J is not None:
  U,R,S=[H@coef*unit for H in J]
  W=V+U[:,0]/L
  P=P+U[:,1]/C
  i=i+R[:,0];j=j+S[:,0]
  k=(1.-W)*(k/(1.-V)+R[:,1])
  l=(1.-W)*(l/(1.-V)+S[:,1])
  V=W
 assert np.all((V>=-1.e-10)&(V<1.)&(P>=-1.e-10)&(P<=np.pi/2.+1.e-10)) and np.min(i*l-j*k)>0.
 h,g,t=matrix(reference(ref,common,V,P))
 G=h*i*i+2.*g*i*k+t*k*k,h*i*j+g*(i*l+j*k)+t*k*l,h*j*j+2.*g*j*l+t*l*l
 E=sym_frame(G,(a-G[0],b-G[1],c-G[2]))*1.e6
 return norm(E),E,(V,P,i,j,k,l,h,g,t),G

def assemble(D,T,N,A,w,ref,common):
 n=N[0].shape[1]
 V,P,i,j,k,l=transport(D,T,w[:-n])
 Q=dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2])
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 Z=np.stack([np.broadcast_to(x,v.shape) for x in (v,p,D.N.L,D.N.C,D.lam,V,P,i,j,k,l,*Q)]).reshape(14,-1)
 cost=representation(Z,None,ref,common)[0]
 return Z,cost

def audit(raw,coef,ref,common,cost):
 value=cost.copy()
 k=mark(raw,coef)
 for d in range(0,len(k),30000):
  ii=k[d:d+30000]
  z=raw[:,ii]
  value[ii]=representation(z,coef,ref,common,charts(z))[0]
 return value,len(k)

def derivative(A,coef,ref,common):
 J=charts(A)
 cost,E,(V,P,i,j,k,l,h,g,t),(a,b,c)=representation(A,coef,ref,common,J)
 sign=np.where(E[0]>=0.,1.,-1.)
 angle=.5*np.arctan2(E[2],E[1])+np.where(sign<0.,np.pi/2.,0.)
 y=np.sin(angle)*np.sqrt(a/(a*c-b*b))
 x=np.cos(angle)/np.sqrt(a)-y*b/a
 u=i*x+j*y;w=k*x+l*y
 z=2.*unit*(1.e6*sign+cost)
 alpha=z*(h*u+g*w);beta=z*(g*u+t*w)
 delta=J[1].multiply(x[:,None])+J[2].multiply(y[:,None])
 H1=delta.multiply(alpha[:,None])-J[0].multiply((beta*w/((1.-V)*A[2]))[:,None])
 H2=delta.multiply((beta*(1.-V))[:,None])
 # Derivatives of h at the changed arguments omitted in this
 # prediction. Every candidate is retested by representation().
 H1=H1.tocoo();H2=H2.tocoo()
 R=sp.coo_matrix((np.r_[H1.data,H2.data],(np.r_[H1.row,H2.row],np.r_[2*H1.col,2*H2.col+1])),
                 shape=(len(V),2*nv*nw)).tocsr()
 R.eliminate_zeros()
 return R,cost+R@coef.ravel()

def reflect(ref,common):
 # Remove round-off violations of the invariants before extension.
 a,b,c=ref
 y=b.values
 dif=max(np.max(np.abs(y[0][i][:,[0,-1]])) for i in range(2))
 dif=max(dif,np.max(np.abs(y[0][0][0,:])),np.max(np.abs(y[1][0][0,:])))
 for i in range(2):y[0][i][:,[0,-1]]=0.
 for i in range(2):y[i][0][0,:]=0.
 return float(dif)
def sphere(A,coef,ref,common):
 # Actual endpoint charts and their Cartesian derivatives.
 Y=A.copy()
 k=mark(Y,coef)
 for d in range(0,len(k),30000):
  ii=k[d:d+30000]
  z=Y[:,ii]
  B=representation(z,coef,ref,common,charts(z))[2][:6]
  Y[5:11,ii]=np.stack(B)
 v,p,L,C,M,V,P,i,j,k,l,a,b,c=Y
 x=np.pi*V/2.
 co=np.cos(x);si=np.sin(x)
 cp=np.cos(P);sp=np.sin(P)
 n=np.stack([co*cp,co*sp,si])
 e=np.stack([-si*cp,-si*sp,co])*(np.pi/(2.*L))
 f=np.stack([-sp,cp,np.zeros_like(V)])*(co/(C*(1.-V)))
 return np.stack([n,e*i+f*k,e*j+f*l])

from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import Reference
from math import comb

def radius(x):
 a,b,c=x
 return abs((a+c)*.5)+np.hypot(.5*(a-c),b)

def lifted(G,C,U,W):
 # Components in the unit north and east frame. The argument U
 # is the radial scale of the north vector and W the east scale.
 a,b,c=G
 h,p,y=C*1.e-6
 x=U*np.sqrt(a);z=W*b/np.sqrt(a);t=W*np.sqrt(c-b*b/a)
 return np.stack([x*x*(1.+h+p),x*(z*(1.+h+p)+y*t),
                  z*z*(1.+h+p)+2.*z*y*t+t*t*(1.+h-p)])

def controls(B,r,p,low,high):
 h=np.diff(r)[low:high,None]/3.;w=np.diff(p)[None,:]/3.
 a,x,y,z=B
 y0=np.empty((4,4,3,high-low,len(p)-1))
 for i in range(2):
  for j in range(2):
   m=3*i;n=3*j
   u,v=1-2*i,1-2*j
   I=np.s_[:,low+i:high+i,j:len(p)-1+j]
   y0[m,n]=a[I]
   y0[m+u,n]=a[I]+u*h*x[I]
   y0[m,n+v]=a[I]+v*w*y[I]
   y0[m+u,n+v]=a[I]+u*h*x[I]+v*w*y[I]+u*v*h*w*z[I]
 return y0

class Metric:
 def __init__(self,D,ref,common):
  self.length=float(D.N.L);self.angular=float(D.N.C)
  r=self.r=ref[0].r;p=self.p=ref[0].p
  a,x,y=[np.stack([f.values[i][j] for f in ref]) for i,j in ((0,0),(0,1),(1,0))]
  q,dx,dy=[np.stack([f(r,p,dx=i,dy=j) for f in common]) for i,j in ((0,0),(1,0),(0,1))]
  # Flat slopes of the small center. Preserve those of the true
  # reference. Enforce the spatial quarter-turn identification.
  dx*=0.;dy*=0.
  for frame,odd in ((a,1),(x,1),(y,1),(q,2)):
   for k,B in enumerate(frame):
    sign=(-1.)**((k==odd)+(frame is y))
    B[:]=.5*(B+sign*B[:,::-1])
  U=2.*self.length/np.pi
  W=lambda t:(2.*self.angular/np.pi)/np.sinc(.5*(1.-t))
  v=r[:,None]
  A=lifted(a,q,U,W(v))
  z=1.e-23j
  X=lifted(a+x*z,q+dx*z,U,W(v+z)).imag/z.imag
  Y=lifted(a+y*z,q+dy*z,U,W(v)).imag/z.imag
  A[1,0,:]=0.;A[1,:,[0,-1]]=0.
  Y[1,0,:]=0.;X[1,:,[0,-1]]=0.
  A[1,-1,:]=0.;Y[:,-1,:]=0.
  self.alpha=float(A[0,-1].mean())
  A[0,-1,:]=A[2,-1,:]=self.alpha
  Z=.5*(np.gradient(X,p,axis=2,edge_order=2)+np.gradient(Y,r,axis=1,edge_order=2))
  self.ref=[Reference(r,p,a,b,c) for a,b,c in zip(A,X,Y)]
  for f,t in zip(self.ref,Z):f.values[1][1]=t
  pieces=[];margin=1.e8
  for low in range(0,len(r)-1,42):
   high=min(low+42,len(r)-1)
   B=controls((A,X,Y,Z),r,p,low,high)
   def extrema(t):
    return np.max(radius(np.moveaxis(t,2,0)),axis=(0,1))
   a,b,c=np.moveaxis(B,2,0)
   margin=min(margin,float(np.min(.5*(a+c)-np.hypot(.5*(a-c),b))))
   B[:,:,[0,2],:,:]-=self.alpha
   h=np.diff(r)[low:high,None];w=np.diff(p)[None,:]
   pieces.append(np.stack([extrema(B),
        3.*extrema(np.diff(B,axis=0))/h,3.*extrema(np.diff(B,axis=1))/w,
        6.*extrema(np.diff(B,2,axis=0))/(h*h),
        9.*extrema(np.diff(np.diff(B,axis=1),axis=0))/(h*w),
        6.*extrema(np.diff(B,2,axis=1))/(w*w)]))
  self.bounds=maximum_filter(np.concatenate(pieces,axis=1),size=(1,5,5),mode='nearest')
  self.total=np.max(self.bounds,axis=(1,2))
  assert margin>0.
  report('TENSOR',alpha=self.alpha,minimum=margin,bounds=self.total.tolist(),
         memory=memory(),elapsed=time.monotonic()-start)
 def get(self,n):
  x,y,z=n.T
  p=np.arctan2(y,x);rho=np.hypot(x,y)
  v=2./np.pi*np.arctan2(z,rho)
  B=np.stack([np.stack([-z*x/rho,-z*y/rho,rho],axis=1),np.stack([-y/rho,x/rho,0.*z],axis=1)],axis=2)
  a,b,c=[f.ev(v,p) for f in self.ref]
  H=sym(a-self.alpha,b,c-self.alpha)
  return (B@H@transpose(B))+self.alpha*np.eye(3)
 def curvature(self,n,m):
  # Uniform along the entire short spherical arc. Include all
  # coefficients in every traversed Hermite cell in this bound.
  d=m-n
  ds=np.sum(d*d,axis=1)
  q=1.-.25*ds
  assert q.min()>.49999
  t=np.clip(-np.sum(n[:,:2]*d[:,:2],axis=1)/np.maximum(1.e-200,np.sum(d[:,:2]**2,axis=1)),0.,1.)
  rho=np.linalg.norm(n[:,:2]+t[:,None]*d[:,:2],axis=1)
  assert rho.min()>0.
  determinant=n[:,0]*m[:,1]-n[:,1]*m[:,0]
  speed=np.sqrt(ds/q)
  v1=2./np.pi*speed
  p1=abs(determinant)/rho**2
  v2=(2./np.pi*p1*p1*rho+v1*ds)/q
  p2=2.*p1*np.linalg.norm(d[:,:2],axis=1)/rho
  v=np.arctan2(n[:,2],np.linalg.norm(n[:,:2],axis=1))*2./np.pi
  p=np.arctan2(n[:,1],n[:,0]);end=np.arctan2(m[:,1],m[:,0])
  def locate(x,y):return np.clip(np.searchsorted(x,y,side='right')-1,0,len(x)-2)
  i,j=locate(self.r,v),locate(self.p,p)
  wide=((locate(self.r,v-v1)<i-2)|(locate(self.r,v+v1)>i+2)|(abs(locate(self.p,end)-j)>2))
  bound=self.bounds[:,i,j]
  bound[:,wide]=self.total[:,None]
  z,a,b,c,e,f=bound
  omega1=np.hypot(v1*np.pi*.5,p1)
  omega2=np.hypot(v2*np.pi*.5,p2)+p1*v1*np.pi*.5
  R1=a*v1+b*p1
  R2=c*v1**2+2.*e*v1*p1+f*p1**2+a*v2+b*p2
  return .5*R2+2.*omega1*R1+(omega2+2.*omega1**2)*z

def transpose(B):
 return B.swapaxes(-1,-2)
def sym(a,b,c):
 return np.stack([a,b,b,c],axis=-1).reshape(a.shape+(2,2))
def square(X):
 return transpose(X)@X
def triple(X):return X[...,0,0],X[...,0,1],X[...,1,1]
def relative(H,E,sign):
 a,b,c=sym_frame(triple(H),triple(E))
 return 1.e6*(sign*a+np.hypot(b,c))
def eigmin(X):
 a,b,c=triple(X)
 return np.min(.5*(a+c)-np.hypot(.5*(a-c),b))

def at_controls(H,D,A):
 # H and D have one 2 by 2 matrix per spatial sample. A is the
 # degree four array of Bernstein coefficients of the test sign.
 margin=min(eigmin(H),eigmin(D))
 assert margin>0.
 return np.maximum(relative(H,A-H,1.),relative(D,A-D,-1.)).max(axis=0),float(margin)

def link(metric,x0,x1,u0,u1):
 # x_i is the true derivative of physical position and u_i
 # collects unit sphere position and its material derivative.
 n,m=u0[:,:,0],u1[:,:,0]
 i,j=u0[:,:,1:],u1[:,:,1:]
 A=metric.get(n);B=metric.get(m)
 D=j-i
 h0=transpose(i)@A@i
 h1=transpose(j)@B@j
 g0=square(x0);g1=square(x1)
 delta=np.sum((m-n)**2,axis=1)
 q=1.-.25*delta
 d=delta[:,None,None]
 a=transpose(D)@(m-n)[:,:,None]
 rank=metric.alpha*(a@transpose(a))/q[:,None,None]
 E=metric.curvature(n,m)
 P=-square(x1-x0)
 t=np.arange(5)/4.
 T=np.linalg.inv(np.stack([comb(4,k)*t**k*(1.-t)**(4-k) for k in range(5)],axis=1))
 def bern(rows):return np.einsum('ij,jkab->ikab',T,np.stack(rows))
 low=[];high=[];physical=[];sample=[]
 for s in t:
  w=s*(1.-s)
  L=(1.-s)*i+s*j
  H=(1.-s)*h0+s*h1
  X=square((1.-s)*x0+s*x1)
  C=transpose(D)@(B-A)@L
  Z=transpose(D)@((1.-s)*B+s*A)@D+C+transpose(C)
  Y=H-w*Z
  R=w*E[:,None,None]*square(L)
  low.append(Y-R-w*w*rank)
  high.append(Y+R)
  physical.append((1.-s)*g0+s*g1+w*(P-d*X))
  V=(1.-s)*n+s*m
  M=metric.get(V/np.linalg.norm(V,axis=1)[:,None])
  pull=transpose(L)@M@L-w*w*rank*(q[:,None,None]/(1.-w*d))
  sample.append(np.maximum(relative(pull,physical[-1]-pull,1.),relative(pull,physical[-1]-pull,-1.)))
 bound,margin=at_controls(bern(low),bern(high),bern(physical))
 sampled=np.stack(sample)
 bad=np.max(sampled.max(axis=0)-bound)
 assert bad<.0001
 return bound,sampled[[0,-1]].max(axis=0),sampled.max(axis=0),E,float(q.min()),margin
def track(D,T,N,F,x,c,ref,common):
 h=N[0].shape[1]
 _,A=physical(D,N,x[-h:],F,c)
 raw,cost=assemble(D,T,N,A,x,ref,common)
 n=sphere(raw,np.zeros((nv*nw,2)),ref,common)
 return A[1:3].reshape(2,3,-1).transpose(2,1,0),n.transpose(2,1,0),cost

def solve(setup,old,plan,x,clocks,params,weights,areas,ref,common,metric):
 tests=[]
 for n,az in [(5,720),(7,1200),(9,960),(10,960)]:
  D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
  T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
  prev=None
  for i,F in enumerate(data):
   state=track(D,T,N,F,weights[i],areas[i],ref,common)
   if i:
    top=point=ends=extra=Emax=0.;den=1.;margin=1.e20;where=None
    x0,p0,c0=prev;x1,p1,c1=state
    for j in range(0,len(x0),16384):
     k=np.s_[j:j+16384]
     bound,oldpeak,score,E,minimum,edge=link(metric,x0[k],x1[k],p0[k],p1[k])
     idx=int(bound.argmax())
     if bound[idx]>top:
      top=float(bound[idx])
      where=np.unravel_index(j+idx,(len(D.N.v),len(D.N.phi)))
     point=max(point,float(score.max()))
     ends=max(ends,float(oldpeak.max()))
     extra=max(extra,float(np.max(bound-oldpeak)))
     Emax=max(Emax,float(E.max()))
     den=min(den,minimum);margin=min(margin,edge)
    v=float(D.N.v[where[0]]);p=float(D.N.phi[where[1]])
    orig=float(max(c0.max(),c1.max()))
    tests.append([n,az,.5*clocks[i],orig,top,point,ends,extra,Emax,den,margin,v,p])
    report('LINK',n=n,az=az,clock=.5*clocks[i],bound=top,sample=point,knots=ends,original=orig,
           extra=extra,E=Emax,denominator=den,margin=margin,v=v,phi=p,memory=memory(),
           elapsed=time.monotonic()-start)
   prev=state
  del T,N,data,D,prev,state
 tests=np.array(tests)
 np.save('chord-prices.npy',tests)
 report('SAVE',sha256=hashlib.sha256(Path('chord-prices.npy').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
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
 which=[0,6,8,18,44,48,75,90,142]

 path=Path('quarter-interior.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='16cf664b47df1e58d266de9fb1d26fc4e7bd5f01694d8a5889398518d7cb0811'
 with np.load(path,allow_pickle=False) as P:
  params=P['params'];weights=P['controls'];assert list(P['which'])==which

 path=Path('hermite-center.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='793af97adad1875fbb03fd5829981c45737b1ed36eb614ec668116d006c7f4a2'
 with np.load(path,allow_pickle=False) as P:
  Y=P['center']
  delta=max(abs(Y[2,:,[0,-1]]).max(),abs(Y[2,0,:]).max())
  Y[2,:,[0,-1]]=0.
  Y[2,0,:]=0.
  common=[RectBivariateSpline(P['v'],P['phi'],z) for z in Y]
  area=P['area']
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 ref=full_reference(D,data[-1])
 report('MIRROR',reference=reflect(ref,common),center=float(delta))
 metric=Metric(D,ref,common)
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained'];table=P['table']
 clocks=[60,61,62,63,64]
 params=params[clocks]
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2a341d0c46fb1d1678cb2aef96649cadd4d64b3c1ffd89e1dbc839a2f2623fd5'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  weights=P['controls'];areas=P['calibration']
 solve(setup,old,plan,x,clocks,params,weights,areas,ref,common,metric)
if __name__=='__main__':main()