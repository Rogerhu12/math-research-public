"""Warm-start one chart and graph on two spatial grids at once.
Keep the seven-point quadrature scalar fixed on every independent
retest, so that all checks evaluate exactly the same physical map."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,system,recenter,target_map,prox,
 graph_basis,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,physical,measure
from scipy.interpolate import RectBivariateSpline
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import focus_rows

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

def true_difference(D,T,N,x,Y,ref,common,frame,fixed):
 n=N[0].shape[1]
 v,p,i,j,k,l=transport(D,T,x[:-n])
 lam,A=physical(D,N,x[-n:],Y,fixed)
 U,V,S=matrix(reference(ref,common,v,p))
 G=(dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2]))
 H=(U*i*i+2.*V*i*k+S*k*k,U*i*j+V*(i*l+j*k)+S*k*l,U*j*j+2.*V*j*l+S*l*l)
 E=tuple(a-b for a,b in zip(G,H))
 exact=norm(sym_frame(H,E)).max()*1.e6
 return sym_frame(matrix(frame),E).reshape(3,-1)*1.e6,float(exact),lam


def merit(row):
 return float(row[1])+max(0.,-row[4])*150000.+max(0.,row[5]-.000069)*1.e7+max(0.,row[6]-.00149)*2.e5

class Local:
 def __init__(self,tables,labels,calcs,winner):
  from scipy.sparse.linalg import splu
  # Keep the three entries in the same order on the concatenated grid.
  matrices=[]
  pos=[]
  rhs=[]
  for (D,T,N,Y,frame,E,Q),selected,diff in zip(tables,labels,calcs):
   m=len(selected)
   L=Q(selected)
   matrices.append([L[i*m:i*m+m].astype(np.float32) for i in range(3)])
   pos.append(focus_rows(Y,N))
   rhs.append(diff[:,selected])
   del L
  self.M=sp.vstack([A[i] for i in range(3) for A in matrices],format='csr')
  del matrices
  self.E=np.column_stack(rhs)
  self.E-=(self.M@winner).reshape(self.E.shape)
  self.W=sp.vstack([p[0] for p in pos],format='csr')
  self.d=np.concatenate([p[1] for p in pos])
  D,T,N,F,_,_,_=tables[-1]
  ids=labels[-1]
  self.W*=.012
  self.d=(self.d-70.)*.012
  self.w=self.d.copy();self.r=self.w*0.
  self.regions=self.W.shape[0]
  n=self.M.shape[1]
  p=self.W.shape[1]
  self.p=p
  reg=self.W.T@self.W
  for j,s in enumerate((.036,.002,.002,.00011,.00011,.00011)):
   A=tables[0][2][j][labels[0]];reg=reg+s*s*(A.T@A)
  reg=sp.block_diag([sp.csr_matrix((n-p,n-p)),reg],format='csc')
  H=reg
  for block in range(0,self.M.shape[0],160000):
   G=self.M[block:block+160000].astype(float)
   H=H+(G.T@G).tocsc()
  L=sp.diags(1./np.sqrt(np.maximum(H.diagonal(),1.e-12)))
  self.L=L
  self.lu=splu((L@H@L+sp.eye(n)*1.e-8).tocsc())
  self.g=np.r_[np.zeros(n-p),area_row(D,F,N)]
  self.c=L@self.lu.solve(L@self.g)
  self.c/=self.c@self.g
  # Single precision only during the search, re-evaluate the
  # fitted maps and physical images in double precision below.
  self.M=self.M.astype(np.float32)
 def project(self,A):
  v=np.asarray(self.M.T@(A-self.E).ravel().astype(np.float32),dtype=np.float64)
  v[-self.p:]+=self.W.T@(self.w-self.r-self.d)
  x=self.L@self.lu.solve(self.L@v)
  x-=self.c*(self.g@x)
  y=self.E+(self.M@x.astype(np.float32)).reshape(A.shape)
  g=self.d+self.W@x[-self.p:]
  temp=1.58*g-.58*self.w+self.r
  self.w=np.maximum(0.,temp);self.r=temp-self.w
  return x,y,float(g.min(initial=0.))

def score_pair(k,tables,winner,ref,common):
 rows=[];fixed=None
 for D,T,N,Y,frame,E,Q in reversed(tables):
  row=present(k,D,T,N,winner,Y,fixed,ref,common)
  fixed=row[7]
  rows.append(row)
 return max(merit(v) for v in rows),np.array(rows[::-1])

def solve(k,tables,ref,common,winner):
 initial,rows=score_pair(k,tables,winner,ref,common)
 best=initial
 fixed=rows[-1,7]
 labels=[np.arange(tables[0][5].shape[1])]
 n=tables[1][5].shape[1];index=np.arange(n);stride=len(tables[1][0].N.phi)
 use=(index%stride%7==0)&(index//stride%3==0)
 report('BEGIN',clock=k*.5,initial=rows[:,1].tolist(),controls=len(winner),memory=memory(),elapsed=time.monotonic()-start)
 for level,iterations in enumerate((180,140,115,95)):
  diffs=[];peak=0.
  for D,T,N,Y,frame,E,Q in tables:
   v,p,_=true_difference(D,T,N,winner,Y,ref,common,frame,fixed)
   diffs.append(v);peak=max(peak,p)
  local=norm(diffs[1])
  fresh=np.nonzero((local>max(46.,min(67.,peak-8.)))&~use)[0]
  if len(fresh)>94000:fresh=fresh[np.argpartition(local[fresh],-94000)[-94000:]]
  use[fresh]=True
  labels=labels[:1]+[index[use]]
  K=Local(tables,labels,diffs,winner)
  A=np.column_stack([f[:,ids] for f,ids in zip(diffs,labels)])
  U=A*0.;bestlin=1.e10;trial=None
  goal=min(76.,max(47.,peak-7.))
  K.w=np.maximum(0.,K.d+K.W@winner[-K.p:]);K.r=K.w*0.
  report('ROWS',clock=k*.5,level=level,labels=[len(z) for z in labels],memory=memory(),elapsed=time.monotonic()-start)
  for it in range(iterations):
   x,F,g=K.project(A-U)
   peak=float(norm(F).max())
   H=1.58*F-.58*A+U
   A=prox(H,goal);U=H-A
   value=peak+max(0.,-g)
   if value<bestlin:
    bestlin=value;trial=x.copy()
   if it%10==9:goal=max(35.,min(105.,bestlin-(3. if it<45 else .9 if it<95 else .4)))
  del K,A,U,H
  anchor=winner.copy()
  for alpha in (1.,.60):
   y=(1.-alpha)*anchor+alpha*trial
   loss,rows=score_pair(k,tables,y,ref,common)
   report('TRIAL',clock=k*.5,level=level,alpha=alpha,linear=bestlin,error=rows[:,1].tolist(),
          margin=float(rows[:,4].min()),displacement=float(rows[:,5].max()),slope=float(rows[:,6].max()),
          area=rows[-1,7],elapsed=time.monotonic()-start)
   if loss<best:
    winner=y;best=loss;fixed=rows[-1,7]
 loss,rows=score_pair(k,tables,winner,ref,common)
 assert abs(rows[-1,7]-fixed)<1.e-13
 report('FINAL',clock=k*.5,errors=rows[:,1].tolist(),area=fixed,memory=memory(),elapsed=time.monotonic()-start)
 return winner,fixed

def recover(setup,old,plan,x,clocks,params,ref,common,warm):
 grids=[]
 for n,az in ((4,960),(7,1200)):
  D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
  T=velocity(D,80,D.f.sites);N=graph_basis(D,old)
  v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
  a,b,c=reference(ref,common,v,p)
  ratio=D.N.C*(1.-v)/D.lam
  frame=a,b,c/ratio
  splines=target_map(D,frame)
  grids.append((D,data,T,N,frame,splines))
 out=[];corrections=[]
 for i,(k,oldcoef) in enumerate(zip(clocks,warm)):
  tables=[]
  for D,data,T,N,frame,splines in grids:
   Y=data[i]
   E,Q,_=system(D,T,Y,frame,N,splines)
   tables.append((D,T,N,Y,frame,E,Q))
  trial,area=solve(k,tables,ref,common,oldcoef)
  out.append(trial);corrections.append(area)
  del tables,E,Q,_
  path=Path('retained.npz')
  np.savez(path,controls=np.asarray(out),clocks=clocks[:len(out)],params=params[:len(out)],area=corrections)
 return np.asarray(out),np.asarray(corrections)
def audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=graph_basis(D,old)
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
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='c476ed439e6c2f825dfd492c428fc0fbb1c8cda6bd695baa8bf601f07aa6989a'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  warm=P['controls']
 weights,areas=recover(setup,old,plan,x,clocks,params,ref,common,warm)
 tests=np.array([audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,a) for n,a in [(5,720),(6,1680),(8,1200)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,old=table[clocks])
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()