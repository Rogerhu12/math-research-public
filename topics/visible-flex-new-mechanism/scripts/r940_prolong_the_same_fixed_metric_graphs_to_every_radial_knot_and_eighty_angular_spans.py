"""Prolong the retained graph to every real meridian knot and
the 80 original angular half-spans, holding the Hermite comparison
unchanged. Use exactly one graph area correction on all retests."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,Local,system,recenter,target_map,prox,
 interval,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,physical,measure
from scipy.interpolate import RectBivariateSpline

def refined_graph(D,grid):
 R=interval(D.N.v,D.f.sites,'even','pole',(0,1,2))
 angle=80
 A=interval(D.N.phi,np.linspace(0.,np.pi/2.,angle+1),'even','even',(0,1,2))
 p=D.N.L;w=D.lam[:,:1]
 result=[]
 for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  c=np.ones_like(w)/p**i/w**j
  B=sp.kron(R[i][:,1:].multiply(c),A[j][:,3:-3],format='csr')
  result.append(B)
 assert result[0].shape[1]%75==0
 return result



def collocate(coarse,fine,angular):
 x=np.unique(np.r_[fine,.5*(fine[:-1]+fine[1:])])
 def mat(knots):
  if angular:return interval(x,knots,'even','even')[0][:,3:-3].toarray()
  return interval(x,knots,'even','pole')[0][:,1:].toarray()
 B,A=mat(coarse),mat(fine)
 W,_,rank,_=np.linalg.lstsq(A,B,rcond=None)
 assert rank==A.shape[1] and np.max(np.abs(A@W-B))<1.e-11
 W[abs(W)<1.e-13]=0.
 return W

def prolong(grid,D,coef):
 R=collocate(np.array(grid['knots']),np.array(D.f.sites),False)
 A=collocate(np.linspace(0.,np.pi/2.,41),np.linspace(0.,np.pi/2.,81),True)
 n=R.shape[1]*A.shape[1]
 W=R@coef[-n:].reshape(R.shape[1],A.shape[1])@A.T
 return np.r_[coef[:-n],W.ravel()]

def present(k,D,T,N,c,Y,extra,ref,common):
 n=N[0].shape[1]
 v,p,i,j,u,l=transport(D,T,c[:-n])
 det=i*l-j*u
 lam,A=physical(D,N,c[-n:],Y,extra)
 X=(l*A[1]-u*A[2])/det
 W=(i*A[2]-j*A[1])/det
 G=(dot(X,X),dot(X,W),dot(W,W))
 base=[z.ev(v,p) for z in ref];C=np.stack([z.ev(v,p) for z in common])
 H=sym_frame(base,G);H[0]-=1.
 price=measure(H*1.e6,C)
 a,b=np.unravel_index(np.argmax(price),price.shape)
 shift=A[0]-Y[0]
 V=np.cross(A[1],A[2],axis=0);V/=np.sqrt(dot(V,V))
 P=dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2])
 B=[dot(V,z) for z in A[3:]]
 margin=1.-.29871*norm(sym_frame(P,B)).max()
 w,u,t=[(z@c[-n:]).reshape(shift.shape[1:])*1.e-6 for z in N[:3]]
 x=stretch(w*Y[1]+u*Y[0]);y=stretch(w*Y[2]+t*Y[0])
 old=dot(Y[1],Y[1]),dot(Y[1],Y[2]),dot(Y[2],Y[2])
 raw=dot(x,x),dot(x,y),dot(y,y)
 slope=np.sqrt(norm(sym_frame(old,raw)).max())
 return np.array([.5*k,price[a,b],D.N.v[a],D.N.phi[b],margin,np.sqrt(dot(shift,shift).max()),
                   slope,lam,det.min(),det.max()])


def reference(ref,common,v,p):
 a,b,c=[z.ev(v,p) for z in ref]
 r=np.sqrt(a/(a*c-b*b))
 w=(1./np.sqrt(a),-b*r/a,r)
 return recenter(w,np.stack([z.ev(v,p) for z in common]))

def matrix(w):
 a,b,c=w
 return 1./a**2,-b/(a*a*c),(1.+(b/a)**2)/c**2

def true_difference(D,T,N,x,Y,ref,common,frame):
 n=N[0].shape[1]
 v,p,i,j,k,l=transport(D,T,x[:-n])
 lam,A=physical(D,N,x[-n:],Y,None)
 U,V,S=matrix(reference(ref,common,v,p))
 G=(dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2]))
 H=(U*i*i+2.*V*i*k+S*k*k,U*i*j+V*(i*l+j*k)+S*k*l,U*j*j+2.*V*j*l+S*l*l)
 E=tuple(a-b for a,b in zip(G,H))
 exact=norm(sym_frame(H,E)).max()*1.e6
 return sym_frame(matrix(frame),E).reshape(3,-1)*1.e6,float(exact)


def merit(row):
 return float(row[1])+max(0.,-row[4])*150000.+max(0.,row[5]-.000069)*1.e7+max(0.,row[6]-.00149)*2.e5

def solve(k,D,T,N,Y,ref,common,frame,splines,winner):
 E,Q,apply=system(D,T,Y,frame,N,splines)
 stride=len(D.N.phi)
 assert stride==961
 base=np.arange(E.shape[1])
 guard=(base//stride)%2==0
 guard &= (base%stride)%2==0
 initial=present(k,D,T,N,winner,Y,None,ref,common)
 best=merit(initial)
 report('BEGIN',clock=k*.5,initial=float(initial[1]),controls=len(winner),memory=memory(),elapsed=time.monotonic()-start)
 for level,iterations in enumerate((230,210,190,150)):
  diff,p=true_difference(D,T,N,winner,Y,ref,common,frame)
  low=max(41.,min(61.,p-10.))
  guard|=norm(diff)>low
  ids=base[guard]
  K=Local(D,E,Q,Y,N,ids)
  A=diff[:,ids].copy()
  K.E=A-(K.M@winner).reshape(A.shape)
  U=A*0.;bestlin=1.e10;trial=None
  goal=min(74.,max(47.,p-6.))
  K.w=np.maximum(0.,K.d+K.W@winner[-K.p:]);K.r=K.w*0.
  report('ROWS',clock=k*.5,level=level,lower=low,labels=len(ids),memory=memory(),elapsed=time.monotonic()-start)
  for it in range(iterations):
   x,F,g=K.project(A-U)
   peak=float(norm(F).max())
   H=1.58*F-.58*A+U
   A=prox(H,goal);U=H-A
   value=peak+max(0.,-g)
   if value<bestlin:
    bestlin=value;trial=x.copy()
   if it%10==9:goal=max(35.,min(105.,bestlin-(4. if it<60 else 1.25 if it<120 else .5)))
  del K
  anchor=winner.copy()
  for alpha in (1.,.6):
   y=(1.-alpha)*anchor+alpha*trial
   row=present(k,D,T,N,y,Y,None,ref,common)
   loss=merit(row)
   report('TRIAL',clock=k*.5,level=level,alpha=alpha,linear=bestlin,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),area=float(row[7]),elapsed=time.monotonic()-start)
   if loss<best:
    winner=y;best=loss
 return winner

def recover(setup,old,plan,x,clocks,params,ref,common,warm):
 D,data=input_poses(setup,old,plan,x,clocks,8,960,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 a,b,c=reference(ref,common,v,p)
 ratio=D.N.C*(1.-v)/D.lam
 frame=a,b,c/ratio
 splines=target_map(D,frame)
 out=[];areas=[]
 for k,Y,oldcoef in zip(clocks,data,warm):
  oldcoef=prolong(old,D,oldcoef)
  trial=solve(k,D,T,N,Y,ref,common,frame,splines,oldcoef)
  out.append(trial)
  areas.append(present(k,D,T,N,trial,Y,None,ref,common)[7])
  path=Path('retained.npz')
  np.savez(path,controls=np.asarray(out),clocks=clocks[:len(out)],params=params[:len(out)],area=areas)
 return np.asarray(out),np.asarray(areas)
def audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 out=[]
 for i,(k,Y) in enumerate(zip(clocks,data)):
  row=present(k,D,T,N,weights[i],Y,areas[i],ref,common)
  out.append(row)
  report('RETEST',clock=k*.5,n=n,az=az,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),area=float(row[7]),
          location=[float(row[2]),float(row[3])],memory=memory(),elapsed=time.monotonic()-start)
 return np.array(out)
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
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='cb26148ed2d59aadae34d4fbfdeac04b407581c646bdfccb51f8e6d37575206e'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  warm=P['controls']
 weights,areas=recover(setup,old,plan,x,clocks,params,ref,common,warm)
 tests=np.array([audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,a) for n,a in [(5,720),(7,1200),(6,1440)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,old=table[clocks])
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()