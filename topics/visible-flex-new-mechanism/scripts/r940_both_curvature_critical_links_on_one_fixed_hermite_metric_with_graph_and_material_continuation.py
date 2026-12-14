"""Follow both critical links of the four-scalar motion on one fixed
Hermite comparison. Solve five actual graph and inverse-chart knots.
Between consecutive knots interpolate the physical Cartesian maps and
inverse chart coefficients in the old labels and audit all spatial jets.
This is a numerical timing test, with no claim of exact arc length or
area preservation between knots."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,focus_rows,system,recenter,target_map,prox,
 interval,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame,area_row)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,measure
from scipy.interpolate import RectBivariateSpline

def edges(D):
 m,p=len(D.N.v),len(D.N.phi)
 dr,da=area_weights(D)
 dr=dr/D.N.radial[:,0]
 return [(np.arange(m),np.zeros(m,dtype=int),1,dr),
         (np.arange(m),np.full(m,p-1,dtype=int),1,dr),
         (np.zeros(p,dtype=int),np.arange(p),2,da)]

def arc_rows(D,G,N):
 # Derivative of each physical length in the same quadrature.
 m,p=len(D.N.v),len(D.N.phi)
 Z,U,V=map(stretch,G[:3])
 for i,j,h,w in edges(D):
  X=G[h][:,i,j]
  speed=np.sqrt(np.sum(X*X,axis=0))
  Y=(U if h==1 else V)[:,i,j]
  a=np.sum(X*Y,axis=0)*w/speed
  b=np.sum(X*Z[:,i,j],axis=0)*w/speed
  l=i*p+j
  yield N[0][l].T@a+N[h][l].T@b

def axes(D,G,F):
 links=[]
 for i,j,h,w in edges(D):
  goal=w@np.sqrt(np.sum(F[h][:,i,j]**2,axis=0))
  links.append((goal,w,G[h][:,i,j]**2))
 z=np.zeros(3)
 for t in range(4):
  rows=[];r=[]
  for goal,w,Q in links:
   V=np.exp(2.*z)[:,None]*Q
   speed=np.sqrt(V.sum(axis=0))
   length=w@speed
   rows.append(V@(w/speed)/length)
   r.append(np.log(goal/length))
  if max(abs(np.asarray(r)))<1.e-13:return z
  z+=np.linalg.solve(np.array(rows),r)
 raise ArithmeticError('edge calibration')

class Local:
 def __init__(self,D,E,Q,F,N,ids):
  from scipy.sparse.linalg import splu
  self.E=E[:,ids]
  self.M=Q(ids)
  self.W,self.d=focus_rows(F,N)
  self.W*=.012
  self.d=(self.d-70.)*.012
  self.w=self.d.copy();self.r=self.w*0.
  self.regions=self.W.shape[0]
  n=self.M.shape[1]
  p=self.W.shape[1]
  self.p=p
  reg=self.W.T@self.W
  for j,s in enumerate((.036,.002,.002,.00011,.00011,.00011)):
   A=N[j][ids];reg=reg+s*s*(A.T@A)
  reg=sp.block_diag([sp.csr_matrix((n-p,n-p)),reg],format='csc')
  H=(self.M.T@self.M+reg).tocsc()
  L=sp.diags(1./np.sqrt(np.maximum(H.diagonal(),1.e-12)))
  self.L=L
  self.lu=splu((L@H@L+sp.eye(n)*1.e-8).tocsc())
  constraints=np.vstack([area_row(D,F,N),*arc_rows(D,F,N)])
  self.g=np.column_stack([np.zeros((4,n-p)),constraints])
  self.g/=np.linalg.norm(self.g,axis=1)[:,None]
  self.c=L@self.lu.solve(L@self.g.T)
  T=self.g@self.c
  self.c=np.linalg.solve(T.T,self.c.T).T
  assert np.max(abs(self.g@self.c-np.eye(4)))<1.e-6
  # Single precision only during the search, re-evaluate the
  # fitted maps and physical images in double precision below.
  self.M=self.M.astype(np.float32)
 def project(self,A):
  v=np.asarray(self.M.T@(A-self.E).ravel().astype(np.float32),dtype=np.float64)
  v[-self.p:]+=self.W.T@(self.w-self.r-self.d)
  x=self.L@self.lu.solve(self.L@v)
  x-=self.c@(self.g@x)
  y=self.E+(self.M@x.astype(np.float32)).reshape(A.shape)
  g=self.d+self.W@x[-self.p:]
  temp=1.58*g-.58*self.w+self.r
  self.w=np.maximum(0.,temp);self.r=temp-self.w
  return x,y,float(g.min(initial=0.))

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
 z=axes(D,Y,F) if fixed is None else fixed[:3]
 Y*=np.exp(z)[None,:,None,None]
 if fixed is None:lam,data=scalar(Y,dr,da,volume(F,dr,da))
 else:lam=fixed[3];data=Y+lam*profile(Y)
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



def collocate(coarse,fine,angular):
 x=np.unique(np.r_[fine,.5*(fine[:-1]+fine[1:])])
 def mat(knots,old):
  B=interval(x,knots,'even','even' if angular else 'pole')[0].toarray()
  if not old:return B
  return B[:,3:-3] if angular else B[:,1:]
 B,A=mat(coarse,True),mat(fine,False)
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
                   slope,lam[3],det.min(),det.max()])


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
  oldcoef=out[-1] if out else prolong(old,D,oldcoef)
  trial=solve(k,D,T,N,Y,ref,common,frame,splines,oldcoef)
  out.append(trial)
  extra,_=physical(D,N,trial[-N[0].shape[1]:],Y,None)
  areas.append(extra)
  report('RECALIBRATE',clock=k*.5,additional=extra.tolist(),elapsed=time.monotonic()-start)
  path=Path('retained.npz')
  np.savez(path,controls=np.asarray(out),clocks=clocks[:len(out)],params=params[:len(out)],calibration=areas)
 return np.asarray(out),np.asarray(areas)
def sampled(D,T,N,coef,A,Y,ref,common):
 n=N[0].shape[1]
 v,p,i,j,u,l=transport(D,T,coef[:-n])
 det=i*l-j*u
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
 x,y=A[1]-Y[1],A[2]-Y[2]
 old=dot(Y[1],Y[1]),dot(Y[1],Y[2]),dot(Y[2],Y[2])
 raw=dot(x,x),dot(x,y),dot(y,y)
 slope=np.sqrt(norm(sym_frame(old,raw)).max())
 return np.array([price[a,b],D.N.v[a],D.N.phi[b],margin,np.sqrt(dot(shift,shift).max()),
                   slope,det.min(),det.max()])

def audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 out=[];s=N[0].shape[1]
 prev=None
 for i,(k,Y) in enumerate(zip(clocks,data)):
  _,A=physical(D,N,weights[i,-s:],Y,areas[i])
  for j in ([8] if i==0 else range(1,9)):
   u=j/8.
   if j==8:
    R,P,C=A,Y,weights[i]
   else:
    R=(1.-u)*prev+u*A
    P=(1.-u)*data[i-1]+u*Y
    C=(1.-u)*weights[i-1]+u*weights[i]
   tick=(k+u-1.)*.5
   row=np.r_[tick,sampled(D,T,N,C,R,P,ref,common)]
   out.append(row)
   report('RETEST',clock=tick,n=n,az=az,error=float(row[1]),margin=float(row[4]),
           displacement=float(row[5]),slope=float(row[6]),det=row[7:].tolist(),
           location=[float(row[2]),float(row[3])],memory=memory(),elapsed=time.monotonic()-start)
  prev=A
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
 clocks=[60,61,62,63,64]
 params=params[clocks]
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='cb26148ed2d59aadae34d4fbfdeac04b407581c646bdfccb51f8e6d37575206e'
 with np.load(path,allow_pickle=False) as P:
  assert P['clocks'][1]==60 and np.array_equal(P['params'][1],params[0])
  warm=[P['controls'][1]]*len(clocks)
 weights,areas=recover(setup,old,plan,x,clocks,params,ref,common,warm)
 tests=np.array([audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,a) for n,a in [(5,720),(7,1200)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,old=table[clocks])
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()