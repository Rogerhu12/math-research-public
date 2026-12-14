"""Freeze the physical graphs of the two-grid solve and the Hermite
target. Use compact changes of the two inverse material coordinates
at the omitted labels, then test the actual differentials and target
on further grids. The pressure linearization is only a search aid."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,system,recenter,target_map,prox,
 graph_basis,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,physical,measure
from scipy.interpolate import RectBivariateSpline
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import focus_rows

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
goal=72.7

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

def assemble(D,T,N,Y,w,b,ref,common):
 n=N[0].shape[1]
 V,P,i,j,k,l=transport(D,T,w[:-n])
 _,A=physical(D,N,w[-n:],Y,b)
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

def fit(k,raw,ref,common,cost):
 X=np.zeros((nv*nw,2));top=float(cost.max())
 chosen=X.copy();best=top
 rhs=[];rows=[];dual=np.empty(0)
 for step in range(18):
  value,n=audit(raw,X,ref,common,cost)
  m=value.argmax()
  if value[m]<best:best=float(value[m]);chosen=X.copy()
  ids=np.flatnonzero(value>goal-.8)
  if len(ids)>5500:ids=ids[np.argpartition(value[ids],-5500)[-5500:]]
  report('PRESSURE',clock=.5*k,it=step,peak=float(value[m]),best=best,active=len(ids),
         v=float(raw[0,m]),phi=float(raw[1,m]),touch=n,elapsed=time.monotonic()-start)
  if not len(ids) or value[m]<goal+.03 or step==17:break
  R,f=derivative(raw[:,ids],X,ref,common)
  rows.append(R);rhs.append(f)
  H=sp.vstack(rows,format='csr')
  ids,reverse=np.unique(H.indices,return_inverse=True)
  B=sp.csr_matrix((H.data,reverse,H.indptr),shape=(H.shape[0],len(ids)))

  b=np.concatenate(rhs)-max(goal,top-1.5-.78*step)
  eta=.00045 if step<8 else .00008
  def objective(v):
   y=B.T@v
   return .5*(y@y+eta*(v@v))-b@v,B@y+eta*v-b
  result=minimize(objective,np.pad(dual,(0,len(b)-len(dual))),jac=True,method='L-BFGS-B',
                  bounds=[(0.,None)]*len(b),options=dict(ftol=2.e-11,maxiter=250))
  dual=result.x
  trial=(H.T@dual).reshape(X.shape)
  weight=.85 if value[m]<best+.1 else .38
  X=(1.-weight)*chosen+weight*trial
 return chosen

def clocks_on_grid(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az,retained=None):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=graph_basis(D,old)
 for i,(k,Y) in enumerate(zip(clocks,data)):
  raw,cost=assemble(D,T,N,Y,weights[i],areas[i],ref,common)
  before=cost.argmax()
  if retained is None:
   retained_value=cost;nnew=0
  else:
   retained_value,nnew=audit(raw,retained[i],ref,common,cost)
  m=retained_value.argmax()
  report("RETEST" if retained is not None else "INPUT",clock=k*.5,n=n,az=az,
         error=float(retained_value[m]),original=float(cost[before]),touch=nnew,
         location=[float(raw[0,m]),float(raw[1,m])],memory=memory(),elapsed=time.monotonic()-start)
  yield raw,cost,np.array([float(k)*.5,float(n),float(az),cost[before],retained_value[m],*raw[:2,m]])

def solve(setup,old,plan,x,clocks,params,weights,areas,ref,common):
 points=[[] for k in clocks];values=[[] for k in clocks]
 args=(setup,old,plan,x,clocks,params,weights,areas,ref,common)
 for n,a in [(8,1200),(7,1200),(5,720),(6,1680),(4,960)]:
  for i,(raw,cost,row) in enumerate(clocks_on_grid(*args,n,a)):
   points[i].append(raw);values[i].append(cost)
 retained=[]
 for i,k in enumerate(clocks):
  raw=np.column_stack(points[i]);cost=np.concatenate(values[i])
  points[i].clear();values[i].clear()
  retained.append(fit(k,raw,ref,common,cost))
  del raw,cost
  np.savez_compressed('gauges.npz',controls=retained,clocks=clocks[:len(retained)])
 retest=[]
 for n,a in [(9,960),(7,1440),(6,1440)]:
  for raw,cost,row in clocks_on_grid(*args,n,a,retained):
   retest.append(row)
 tests=np.array(retest)
 np.save('retest.npy',tests)
 report('SAVE',sha256=hashlib.sha256(Path('retest.npy').read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('gauges.npz').read_bytes()).hexdigest(),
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
  common=[RectBivariateSpline(P['v'],P['phi'],z) for z in P['center']]
  area=P['area']
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 ref=full_reference(D,data[-1])
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained'];table=P['table']
 clocks=[0,60,70,109,120]
 params=params[clocks]
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='0b3d2c287d828b057db7ffde20e58e2ac0bc202d1cb9674f22f2430170f64cbe'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  weights=P['controls'];areas=P['area']
 solve(setup,old,plan,x,clocks,params,weights,areas,ref,common)
if __name__=='__main__':main()