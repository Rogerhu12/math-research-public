"""Use the same reconstructed five physical positions and registrations on seven spatial grids.
Compare constrained continuous tensor interpolants on identical actual material arguments."""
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



def reflect(ref,common):
 # Remove round-off violations of the invariants before extension.
 a,b,c=ref
 y=b.values
 dif=max(np.max(np.abs(y[0][i][:,[0,-1]])) for i in range(2))
 dif=max(dif,np.max(np.abs(y[0][0][0,:])),np.max(np.abs(y[1][0][0,:])))
 for i in range(2):y[0][i][:,[0,-1]]=0.
 for i in range(2):y[i][0][0,:]=0.
 return float(dif)
class Common:
 def __init__(self,P):
  self.r=P['v'];self.p=P['phi']
  Y=P['center'].copy()
  delta=max(abs(Y[2,:,[0,-1]]).max(),abs(Y[2,0,:]).max())
  Y[2,:,[0,-1]]=0.
  Y[2,0,:]=0.
  self.Y=Y
  assert np.ptp(Y[0,-1,:])==0. and np.max(abs(Y[1:,-1,:]))==0.
  report('CENTER',mixed=float(delta),max=float(norm(Y).max()))
  self.interp=[]
  for k,l in [(3,3),(1,3)]:
   self.interp.append([RectBivariateSpline(self.r,self.p,z,kx=k,ky=l) for z in Y])
  B=Y.copy()
  B[:,1:-1,:]=(B[:,:-2,:]+4.*B[:,1:-1,:]+B[:,2:,:])/6.
  B[:,:,1:-1]=(B[:,:,:-2]+4.*B[:,:,1:-1]+B[:,:,2:])/6.
  self.smooth=B
  self.labels=['cubic','linear_radial','bilinear','flat','smoothed']
 def metrics(self,v,p):
  for group in self.interp:
   yield np.stack([s.ev(v,p) for s in group])
  i=np.clip(np.searchsorted(self.r,v,side='right')-1,0,len(self.r)-2)
  j=np.clip(np.searchsorted(self.p,p,side='right')-1,0,len(self.p)-2)
  x=(v-self.r[i])/(self.r[i+1]-self.r[i])
  y=(p-self.p[j])/(self.p[j+1]-self.p[j])
  def tensor(U,a,b):
   return (1.-a)*((1.-b)*U[:,i,j]+b*U[:,i,j+1])+a*((1.-b)*U[:,i+1,j]+b*U[:,i+1,j+1])
  yield tensor(self.Y,x,y)
  yield tensor(self.Y,x*x*(3.-2.*x),y*y*(3.-2.*y))
  yield tensor(self.smooth,x,y)

def evaluate(k,n,az,D,T,N,c,Y,extra,ref,common):
 s=N[0].shape[1]
 v,p,i,j,u,l=transport(D,T,c[:-s])
 det=i*l-j*u
 _,A=physical(D,N,c[-s:],Y,extra)
 X=(l*A[1]-u*A[2])/det
 W=(i*A[2]-j*A[1])/det
 G=(dot(X,X),dot(X,W),dot(W,W))
 base=[z.ev(v,p) for z in ref]
 H=sym_frame(base,G);H[0]-=1.
 H*=1.e6
 out=[]
 for name,Z in zip(common.labels,common.metrics(v,p)):
  price=measure(H,Z)
  a,b=np.unravel_index(np.argmax(price),price.shape)
  if name=='cubic':first=Z;a0,b0=a,b
  else:pass
  item=[float(price[a,b]),float(D.N.v[a]),float(D.N.phi[b]),float(price[a0,b0]),
        float(norm(Z-first).max()),float(norm((Z-first)[:,a0,b0]))]
  out.append(item)
 report('PRICE',clock=.5*k,n=n,az=az,prices=[z[0] for z in out],before=out[0][1:3],
        after=out[2][1:3],onold=[z[3] for z in out],change=out[2][4:],memory=memory(),
        elapsed=time.monotonic()-start)
 return out

def solve(setup,old,plan,x,clocks,params,weights,areas,ref,common):
 tests=[]
 grids=[(9,960),(8,1200),(10,960),(11,720),(7,1200),(6,1440),(5,720)]
 for n,az in grids:
  D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
  T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
  tests.append([evaluate(k,n,az,D,T,N,weights[i],Y,areas[i],ref,common)
                for i,(k,Y) in enumerate(zip(clocks,data))])
  del T,N,D,data
 tests=np.array(tests)
 np.savez('comparisons.npz',tests=tests,grids=grids,clocks=clocks)
 report('SAVE',sha256=hashlib.sha256(Path('comparisons.npz').read_bytes()).hexdigest(),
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
  common=Common(P)
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 ref=full_reference(D,data[-1])
 report('MIRROR',reference=reflect(ref,common))
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained'];table=P['table']
 clocks=[0,60,70,109,120]
 params=params[clocks]
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  weights=P['controls'];areas=P['calibration']
 solve(setup,old,plan,x,clocks,params,weights,areas,ref,common)
if __name__=='__main__':main()