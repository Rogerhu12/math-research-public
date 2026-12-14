"""Reprice both critical links with local inverse-coordinate corrections.
The calibrated physical positions and the comparison metric are frozen.
Adjacent intervals use exactly the same correction at their common time.
Test further quarter steps and intermediate spatial labels explicitly."""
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

def chord(A,B,u,D,ref,common):
 # Normalize the linear chord and differentiate it explicitly.
 q=(1.-u)*A+u*B
 O,X,Y=q
 x,y,z=O
 rho=np.hypot(x,y);h=np.hypot(rho,z)
 assert h.min()>.90 and rho.min()>0.
 V=2./np.pi*np.arctan2(z,rho);P=np.arctan2(y,x)
 e=np.stack([-z*x/rho,-z*y/rho,rho])*(2.*D[2]/(np.pi*h*h))
 f=np.stack([-y,x,np.zeros_like(z)])*(D[3]*(1.-V)/(rho*rho))
 U=D.copy()
 U[5:11]=np.stack([V,P,np.sum(e*X,axis=0),np.sum(e*Y,axis=0),
                   np.sum(f*X,axis=0),np.sum(f*Y,axis=0)])
 return representation(U,None,ref,common)[0]

def grids(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az,ticks,link=None):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old);h=N[0].shape[1]
 prev=None
 for i,(k,Y) in enumerate(zip(clocks,data)):
  _,A=physical(D,N,weights[i,-h:],Y,areas[i])
  if link is not None:
   node,_=assemble(D,T,N,A,weights[i],ref,common)
   tip=sphere(node,link[i],ref,common)
   if not i:last=tip
   else:
    report('CHORD',n=n,az=az,clock=.5*k,minimum=float(1.-.25*np.max(np.sum((last[0]-tip[0])**2,axis=0))),
           dder=float(np.max(np.sqrt(np.sum((last[1:]-tip[1:])**2,axis=(0,1))))))
   del node
  for j in ([ticks] if i==0 else range(1,ticks+1)):
   u=j/ticks
   if j==ticks:
    R,C=A,weights[i]
   else:
    R=(1.-u)*prev+u*A
    C=(1.-u)*weights[i-1]+u*weights[i]
   raw,cost=assemble(D,T,N,R,C,ref,common)
   if link is None:yield i,u,raw,cost
   else:yield i,u,raw,cost,chord(last,tip,u,raw,ref,common)
  prev=A
  if link is not None:last=tip

def coupled(X,i,u):
 if i==0 or u==1.:return X[i]
 return (1.-u)*X[i-1]+u*X[i]

def jacobian(segments,X,ref,common,prices,indices):
 rhs=[];r=[];a=[];b=[];offset=0;start=0
 for (i,u,raw,cost),p in zip(segments,prices):
  pos=indices[(indices>=start)&(indices<start+len(cost))]-start
  start+=len(cost)
  if not len(pos):continue
  coef=coupled(X,i,u)
  G,d=derivative(raw[:,pos],coef,ref,common)
  rhs.append(d)
  H=G.tocoo()
  for s,w in ((i,u),(i-1,1.-u)):
   if not w:continue
   r.append(offset+H.row);a.append(2*nv*nw*s+H.col);b.append(H.data*w)
  offset+=len(pos)
 assert offset==len(indices)
 return sp.coo_matrix((np.concatenate(b),(np.concatenate(r),np.concatenate(a))),
          shape=(offset,X.size)).tocsr(),np.concatenate(rhs)

def fit(segments,ref,common):
 X=np.zeros((5,nv*nw,2));top=float(max(cost.max() for i,u,raw,cost in segments))
 chosen=X.copy();best=top
 rhs=[];rows=[];dual=np.empty(0)
 for step in range(18):
  prices=[];n=0;places=[]
  for i,u,raw,cost in segments:
   item,num=audit(raw,coupled(X,i,u),ref,common,cost)
   m=item.argmax();prices.append(item);n+=num
   places.append((float(item[m]),30.+.5*(i+u-1.),float(raw[0,m]),float(raw[1,m])))
  value=np.concatenate(prices)
  m=int(value.argmax());_,clock,v,p=max(places)
  if value[m]<best:best=float(value[m]);chosen=X.copy()
  ids=np.flatnonzero(value>goal-.8)
  if len(ids)>7500:ids=ids[np.argpartition(value[ids],-7500)[-7500:]]
  report('PRESSURE',clock=clock,it=step,peak=float(value[m]),best=best,active=len(ids),
         v=v,phi=p,touch=n,elapsed=time.monotonic()-start)
  if not len(ids) or value[m]<goal+.03 or step==17:break
  R,f=jacobian(segments,X,ref,common,prices,ids)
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

def solve(setup,old,plan,x,clocks,params,weights,areas,ref,common):
 args=(setup,old,plan,x,clocks,params,weights,areas,ref,common)
 parts=[]
 for n,a,t in ((8,960,4),(9,960,2),(5,720,2)):
  for i,u,raw,cost in grids(*args,n,a,t):
   report('INPUT',n=n,az=a,clock=30.+.5*(i+u-1.),error=float(cost.max()),memory=memory(),
          elapsed=time.monotonic()-start)
   parts.append((i,u,raw,cost))
 retained=fit(parts,ref,common)
 np.savez_compressed('linked-gauges.npz',controls=retained,clocks=clocks)
 del parts
 retest=[]
 for n,a,t in ((10,960,8),(7,1200,8)):
  for i,u,raw,cost,spherical in grids(*args,n,a,t,retained):
   value,touch=audit(raw,coupled(retained,i,u),ref,common,cost)
   m=value.argmax();tick=30.+.5*(i+u-1.)
   retest.append([n,a,tick,cost.max(),value[m],spherical.max(),*raw[:2,m]])
   report('RETEST',n=n,az=a,clock=tick,error=float(value[m]),original=float(cost.max()),spherical=float(spherical.max()),
          location=[float(raw[0,m]),float(raw[1,m])],touch=touch,elapsed=time.monotonic()-start)
 tests=np.array(retest)
 np.save('linked-retest.npy',tests)
 report('SAVE',sha256=hashlib.sha256(Path('linked-retest.npy').read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('linked-gauges.npz').read_bytes()).hexdigest(),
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
 solve(setup,old,plan,x,clocks,params,weights,areas,ref,common)
if __name__=='__main__':main()