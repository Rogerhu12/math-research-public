"""Reconstruct four actual cubic half-links. Keep the original cubic
polynomial and linearly interpolate the physical increments. Test the
normalized target pullback by degree eight and the focal inequality by
degree eighteen, at the named spatial grid labels in floating point."""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,memory,setup_chart,calibrated,
 improve,present,common_tensor,physical,registered,Part,Zero,compute,input_poses,full_reference,
 RectBivariateSpline,velocity,refined_graph,sym_frame,norm)
from r940_fix_the_symmetric_cubics_with_zero_center_derivatives_and_reprice_each_material_chord import (
 Metric,reflect,comb,square,sym,transpose,at_controls,eigmin,triple,relative)

def product(A,B,op):
 m=len(A)-1;n=len(B)-1
 out=[]
 for j in range(m+n+1):
  r=0.
  for i in range(max(0,j-n),min(m,j)+1):
   r=r+op(A[i],B[j-i])*(comb(m,i)*comb(n,j-i)/comb(m+n,j))
  out.append(r)
 return np.stack(out)

def elevate(X,m):
 n=len(X)-1
 C=np.zeros((m+1,n+1))
 for i in range(n+1):
  for j in range(m-n+1):
   C[i+j,i]=comb(n,i)*comb(m-n,j)/comb(m,i+j)
 return np.einsum('ij,jkab->ikab',C,X)

def matrix(n,t):
 return np.stack([comb(n,k)*t**k*(1.-t)**(n-k) for k in range(n+1)],axis=1)
recover=np.linalg.inv(matrix(3,np.arange(4)/3.))
recover4=np.linalg.inv(matrix(4,np.arange(5)/4.))
evaluate=matrix(8,np.array([.5]))[0]
def geometry(V):
 # V is the kinematic two-jet at the four Lagrange abscissae,
 # in the same fixed spatial frame throughout this link.
 X=np.einsum('ij,jkab->ikab',recover,V)
 P=X[:,:,:,:2];S=X[:,:,:,2:]
 G=product(P,P,lambda a,b:transpose(a)@b)
 N=product(P[:,:,:,0],P[:,:,:,1],lambda a,b:np.cross(a,b))
 D=product(N,N,lambda a,b:np.sum(a*b,axis=1))
 assert np.min(D)>0.
 low=np.sqrt(D.min(axis=0));high=np.sqrt(D.max(axis=0))
 II=product(N,S,lambda a,b:np.einsum('ki,kij->kj',a,b))
 C=sym(II[:,:,0],II[:,:,1],II[:,:,2])
 E=elevate(C,18)
 H=product((D+low*high)/(low+high),G,lambda a,b:a[:,None,None]*b)
 assert eigmin(H)>0.
 curvature=norm(sym_frame(triple(H),triple(E)))
 return G,1.-.298684*curvature.max(axis=0)

def material(metric,G,u0,u1):
 n,m=u0[:,:,0],u1[:,:,0]
 i,j=u0[:,:,1:],u1[:,:,1:]
 A=metric.get(n);B=metric.get(m)
 D=j-i
 h0=transpose(i)@A@i
 h1=transpose(j)@B@j
 delta=np.sum((m-n)**2,axis=1)
 q=1.-.25*delta
 a=transpose(D)@(m-n)[:,:,None]
 rank=metric.alpha*(a@transpose(a))/q[:,None,None]
 E=metric.curvature(n,m)
 low=[];high=[]
 for s in np.arange(5)/4.:
  w=s*(1.-s);L=(1.-s)*i+s*j
  H=(1.-s)*h0+s*h1
  C=transpose(D)@(B-A)@L
  Z=transpose(D)@((1.-s)*B+s*A)@D+C+transpose(C)
  Y=H-w*Z
  R=w*E[:,None,None]*square(L)
  low.append(Y-R-w*w*rank)
  high.append(Y+R)
 def bern(rows):return elevate(np.einsum('ij,jkab->ikab',recover4,np.stack(rows)),8)
 one=np.ones_like(delta)
 physical=product(np.stack([one,one-.5*delta,one]),G,lambda a,b:a[:,None,None]*b)
 small,large=bern(low),bern(high)
 bound,margin=at_controls(small,large,physical)
 knot=np.maximum(relative(small[[0,-1]],physical[[0,-1]]-small[[0,-1]],1.),
                 relative(large[[0,-1]],physical[[0,-1]]-large[[0,-1]],-1.)).max(axis=0)
 z=np.einsum('i,iabc->abc',evaluate,physical)
 V=.5*(m+n);M=metric.get(V/np.linalg.norm(V,axis=1)[:,None])
 L=.5*(i+j);H=transpose(L)@M@L-.0625*rank
 midpoint=np.maximum(relative(H,z-H,1.),relative(H,z-H,-1.))
 assert (midpoint-bound).max()<.0002
 return bound,knot,E,float(q.min()),margin,midpoint

KNOTS=[109,110,111,112,113]

def fit(setup,grid,plan,x,params,H,warm):
 ref,common=[Part(H,i) for i in range(3)],[Zero(),Zero(),Zero()]
 D,data=input_poses(setup,grid,plan,x,KNOTS,8,960,params[KNOTS])
 T,N,frame,splines=setup_chart(D,grid,ref,common)
 weights=[];scales=[]
 for k,Y in zip(KNOTS,data):
  startcoef=weights[-1] if weights else warm
  win,rem=improve(k,D,T,N,Y,ref,common,frame,splines,startcoef)
  extra,_=physical(D,N,win[-N[0].shape[1]:],Y,None)
  row=present(k,D,T,N,win,Y,extra,ref,common)
  report('POSE',clock=.5*k,error=float(row[1]),movement=float(row[10]),slope=float(row[6]),
         rms=float(max(row[11:])),margin=float(row[4]),residual=rem,
         memory=memory(),elapsed=time.monotonic()-start)
  weights.append(win);scales.append(extra)
 np.savez('retained.npz',controls=weights,calibration=scales,clocks=KNOTS,params=params[KNOTS])
 return np.asarray(weights),np.asarray(scales)

def verify(D,H,n,az,k,base0,A0,B,C,base1,A1,phi0,phi1):
 data=[]
 # Keep the physical correction affine over the actual cubic base.
 for t,F in enumerate([base0,B,C,base1]):
  y=t/3.
  X=F[1:]+(1.-y)*(A0[1:]-base0[1:])+y*(A1[1:]-base1[1:])
  data.append(X.reshape(5,3,-1).transpose(2,1,0))
 # A pointwise maximum of actual coefficient tests. No interval
 # extension in the spatial variables is claimed here.
 top=ends=extra=Emax=mid=0.;den=1.;margin=focus=1.e20;label=focal=None
 for j in range(0,len(phi0),8192):
  cut=np.s_[j:j+8192]
  G,F=geometry(np.stack([a[cut] for a in data]))
  bound,knots,E,minimum,edge,midpoint=material(H,G,phi0[cut],phi1[cut])
  idx=int(bound.argmax());i=int(F.argmin())
  if bound[idx]>top:top=float(bound[idx]);label=j+idx
  if F[i]<focus:focus=float(F[i]);focal=j+i
  mid=max(mid,float(midpoint.max()))
  ends=max(ends,float(knots.max()))
  extra=max(extra,float((bound-knots).max()))
  Emax=max(Emax,float(E.max()))
  den=min(den,minimum);margin=min(margin,edge)
 def coord(x):
  i,j=divmod(x,len(D.N.phi))
  return [float(D.N.v[i]),float(D.N.phi[j])]
 report('CUBIC',clock=k*.5,n=n,az=az,bound=top,knots=ends,extra=extra,E=Emax,
        denominator=den,margin=margin,focus=focus,midpoint=mid,peak=coord(label),focal=coord(focal),
        memory=memory(),elapsed=time.monotonic()-start)
 return [k*.5,n,az,top,ends,extra,Emax,den,margin,focus,*coord(label),*coord(focal),mid]

def audit(setup,grid,plan,x,params,H,weights,scales,n,az):
 out=[]
 for j,z,F,D,V,dr,da in compute(setup,grid,plan,x,n,az,6):
  if j<3*KNOTS[0]:continue
  if j>3*KNOTS[-1]:break
  k,r=divmod(j,3)
  if r==1:B=F.copy();continue
  if r==2:C=F.copy();continue
  i=k-KNOTS[0]
  if not i:T=velocity(D,80,D.f.sites);N=refined_graph(D,grid)
  Y=calibrated(F,params[k])
  _,A=physical(D,N,weights[i,-N[0].shape[1]:],Y,scales[i])
  phi=registered(D,T,N,weights[i]).reshape(3,3,-1).transpose(2,1,0)
  if i:out.append(verify(D,H,n,az,k,base0,A0,B,C,F,A,p0,phi))
  base0=F.copy();A0=A;p0=phi
 assert len(out)==4
 return out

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
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 with np.load(path,allow_pickle=False) as P:H=common_tensor(D,data[-1],P)[0][0].H
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained']
 params[-1,:2]=np.mean(params[-1,:2])
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f'
 with np.load(path,allow_pickle=False) as P:
  assert P['clocks'][3]==KNOTS[0] and np.array_equal(P['params'][3],params[KNOTS[0]])
  warm=P['controls'][3]
 weights,scales=fit(setup,old,plan,x,params,H,warm)
 tests=np.array([audit(setup,old,plan,x,params,H,weights,scales,n,a)
                 for n,a in [(4,480),(7,720),(10,960)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()