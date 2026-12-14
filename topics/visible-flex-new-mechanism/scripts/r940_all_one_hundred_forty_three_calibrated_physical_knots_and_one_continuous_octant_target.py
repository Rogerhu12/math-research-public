"""Use one symmetric Hermite tensor through the 143 calibrated physical
knots. At each step project the predictor to the four homogeneous
variation rows, solve the constrained position and registration problem,
then keep one actual calibration. Independent retests visit the quarter
clocks with the original cubic terms and a normalized material chord."""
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
  for j,s in enumerate((.024,.0013,.0013,.000058,.000058,.000058)):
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

def rms_slopes(D,old,raw,trace):
 # Positive quadrature for the slope estimates. Area and length
 # restoration still use their original high-order quadratures.
 m,p=raw[0].shape
 n=m//102
 wr=np.repeat(np.diff(D.f.sites)/n,n)
 wa=np.ones(p);wa[[0,-1]]=.5
 d=wr[:,None]*D.N.radial[:,0,None]*wa[None,:]
 area=d*np.sqrt(old[0]*old[2]-old[1]**2)
 rho=[np.sum(area*trace)/np.sum(area)]
 for end in (0,-1):
  s=np.sqrt(old[0][:,end])
  rho.append((wr@(raw[0][:,end]/s))/(wr@s))
 s=np.sqrt(old[2][0,:])
 rho.append((wa@(raw[2][0,:]/s))/(wa@s))
 return np.sqrt(rho)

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
 strain=sym_frame(old,raw)
 slope=np.sqrt(norm(strain).max())
 rho=rms_slopes(D,old,raw,strain[0])
 initial=stretch(w*Y[0])
 move=np.sqrt(dot(initial,initial).max())
 return np.array([.5*k,price[a,b],D.N.v[a],D.N.phi[b],margin,np.sqrt(dot(shift,shift).max()),
                   slope,lam[3],det.min(),det.max(),move,*rho])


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
 limit=.000069 if row[0]==0 else .000118
 return float(row[1])+max(0.,-row[4])*150000.+max(0.,row[10]-limit)*1.e7+max(0.,row[6]-.0094)*2.e5+max(0.,max(row[11:])-.00148)*4.e5

def symmetric_end(x,T):
 out=x.copy()
 p=T[0][0].shape[1]-2;q=T[1][0].shape[1]-2
 for part,angle,sign in [(out[:p],81,1.),(out[p:p+q],79,-1.),(out[p+q+2:],81,1.)]:
  z=part.reshape(-1,angle)
  z[:]=.5*(z+sign*z[:,::-1])
 out[p+q+1]=0.
 return out

class Part:
 # Convert the orthonormal spherical frame of the fixed cubic
 # back to the same coframe as the material Jacobians.
 def __init__(self,H,i):
  self.H=H;self.i=i
 def ev(self,v,p):
  U=2.*self.H.length/np.pi
  W=2.*self.H.angular/(np.pi*np.sinc(.5*(1.-v)))
  return self.H.ref[self.i].ev(v,p)/(U**(2-self.i)*W**self.i)

class Zero:
 def ev(self,v,p):return np.zeros_like(v)

def common_tensor(D,F,P):
 from r940_fix_the_symmetric_cubics_with_zero_center_derivatives_and_reprice_each_material_chord import Metric,reflect
 Y=P['center'].copy()
 Y[2,:,[0,-1]]=0.
 Y[2,0,:]=0.
 common=[RectBivariateSpline(P['v'],P['phi'],z) for z in Y]
 ref=full_reference(D,F)
 reflect(ref,common)
 H=Metric(D,ref,common)
 return [Part(H,i) for i in range(3)],[Zero(),Zero(),Zero()]

def setup_chart(D,grid,ref,common):
 T=velocity(D,80,D.f.sites);N=refined_graph(D,grid)
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 a,b,c=reference(ref,common,v,p)
 ratio=D.N.C*(1.-v)/D.lam
 frame=a,b,c/ratio
 splines=target_map(D,frame)
 return T,N,frame,splines

def improve(k,D,T,N,Y,ref,common,frame,splines,candidate):
 # Previous controls predict this step. Project onto the four
 # variation rows of this position before accepting a predictor.
 E,Q,apply=system(D,T,Y,frame,N,splines)
 stride=len(D.N.phi)
 base=np.arange(E.shape[1])
 guard=((base//stride)%2==0)&((base%stride)%2==0)
 zero=np.zeros_like(candidate)
 winner=None;best=1.e10
 def symmetry(x):return symmetric_end(x,T) if k==142 else x
 for level,iterations in enumerate((135,95)):
  trial=symmetry(candidate) if winner is None else winner
  diff,peak=true_difference(D,T,N,trial,Y,ref,common,frame)
  guard|=norm(diff)>min(64.,max(44.,peak-13.))
  ids=base[guard]
  K=Local(D,E,Q,Y,N,ids)
  if winner is None:
   trial=symmetry(trial-K.c@(K.g@trial))
   if merit(present(k,D,T,N,trial,Y,None,ref,common))>200.:trial=zero
   diff,peak=true_difference(D,T,N,trial,Y,ref,common,frame)
   loss=merit(present(k,D,T,N,trial,Y,None,ref,common))
   winner=trial.copy();best=loss
  A=diff[:,ids].copy()
  K.E=A-(K.M@trial).reshape(A.shape)
  U=A*0.;bestlin=1.e10
  goal=min(73.,max(44.,peak-7.))
  K.w=np.maximum(0.,K.d+K.W@trial[-K.p:]);K.r=K.w*0.
  for it in range(iterations):
   x,F,g=K.project(A-U)
   H=1.6*F-.6*A+U
   A=prox(H,goal);U=H-A
   value=float(norm(F).max())+max(0.,-g)
   if value<bestlin:bestlin=value;new=x.copy()
   if it%10==9:goal=max(35.,min(105.,bestlin-(4. if it<55 else 1.25 if it<95 else .5)))
  assert bestlin<1.e9
  anchor=winner.copy()
  for alpha in (1.,.56):
   y=symmetry((1.-alpha)*anchor+alpha*new)
   row=present(k,D,T,N,y,Y,None,ref,common)
   loss=merit(row)
   if loss<best:winner=y;best=loss
  residual=float(np.max(abs(K.g@winner)))
  del K
  if best<61.:break
 return winner,residual

def calibrated(F,params):
 X=F*np.exp(params[:3])[None,:,None,None]
 return X+params[3]*profile(X)
def registered(D,T,N,coef):
 n=N[0].shape[1]
 v,p,i,j,k,l=transport(D,T,coef[:-n])
 x=np.pi*v/2.
 co=np.cos(x);si=np.sin(x)
 cp=np.cos(p);sp=np.sin(p)
 n=np.stack([co*cp,co*sp,si])
 e=np.stack([-si*cp,-si*sp,co])*(np.pi/(2.*D.N.L))
 f=np.stack([-sp,cp,np.zeros_like(v)])*(co/(D.N.C*(1.-v)))
 return np.stack([n,e*i+f*k,e*j+f*l])

def physical_data(k,F,base,D,S,ref,common):
 # S is the chord before normalization, including its derivatives.
 O,X,Y=S
 x,y,z=O
 rho=np.hypot(x,y);h=np.hypot(rho,z)
 assert h.min()>.90 and rho.min()>0.
 v=2./np.pi*np.arctan2(z,rho);p=np.arctan2(y,x)
 e=np.stack([-z*x/rho,-z*y/rho,rho])*(2.*D.N.L/(np.pi*h*h))
 f=np.stack([-y,x,np.zeros_like(z)])*(D.N.C*(1.-v)/(rho*rho))
 i=dot(e,X);j=dot(e,Y);u=dot(f,X);l=dot(f,Y)
 det=i*l-j*u
 assert det.min()>0.
 A=(l*F[1]-u*F[2])/det;B=(i*F[2]-j*F[1])/det
 G=(dot(A,A),dot(A,B),dot(B,B))
 H=sym_frame([r.ev(v,p) for r in ref],G);H[0]-=1.
 price=measure(H*1.e6,np.stack([q.ev(v,p) for q in common]))
 a,b=np.unravel_index(np.argmax(price),price.shape)
 Q=dot(F[1],F[1]),dot(F[1],F[2]),dot(F[2],F[2])
 V=np.cross(F[1],F[2],axis=0);V/=np.sqrt(dot(V,V))
 curv=norm(sym_frame(Q,[dot(V,t) for t in F[3:]]))
 idx=np.unravel_index(np.argmax(curv),curv.shape)
 x,y,t=F[:3]-base[:3]
 old=dot(base[1],base[1]),dot(base[1],base[2]),dot(base[2],base[2])
 move=np.sqrt(dot(x,x).max())
 slope=np.sqrt(norm(sym_frame(old,(dot(y,y),dot(y,t),dot(t,t)))).max())
 return np.array([k*.25,price[a,b],D.N.v[a],D.N.phi[b],
        1.-.298684*curv[idx],move,slope,h.min(),det.min(),D.N.v[idx[0]],D.N.phi[idx[1]]])

def sweep(setup,grid,plan,x,params,ref,common,warm):
 controls=[];scales=[];training=[]
 for k,z,F,D,V,dr,da in compute(setup,grid,plan,x,5,720,2):
  if not k:
   T,N,frame,splines=setup_chart(D,grid,ref,common)
   assert len(warm)==T[0][0].shape[1]+T[1][0].shape[1]-2+N[0].shape[1]
  Y=calibrated(F,params[k])
  candidate=controls[-1] if k else warm
  winner,residual=improve(k,D,T,N,Y,ref,common,frame,splines,candidate)
  controls.append(winner)
  extra,_=physical(D,N,winner[-N[0].shape[1]:],Y,None)
  if k==142:
   extra[:2]=np.mean(extra[:2])
  scales.append(extra)
  row=present(k,D,T,N,winner,Y,extra,ref,common)
  training.append(row)
  if k%4==0 or k==142 or row[1]>80. or row[4]<0.:
   report('POSE',clock=k*.5,error=float(row[1]),movement=float(row[10]),slope=float(row[6]),
          rms=float(max(row[11:])),margin=float(row[4]),residual=residual,
          memory=memory(),elapsed=time.monotonic()-start)
  if k%12==0 or k==142:
   np.savez('retained.npz',controls=controls,params=params[:k+1],calibration=scales,training=training)
 assert len(training)==143
 table=np.asarray(training)
 m=int(table[:,1].argmax())
 report('TRAINED',clock=float(table[m,0]),price=float(table[m,1]),margin=float(table[:,4].min()),
        movement=float(table[:,10].max()),slope=float(table[:,6].max()),
        rms=float(table[:,11:].max()),elapsed=time.monotonic()-start)
 return np.asarray(controls),np.asarray(scales)

def links(setup,grid,plan,x,params,ref,common,controls,scales,n,az):
 out=[]
 for j,z,F,D,V,dr,da in compute(setup,grid,plan,x,n,az,4):
  if j%2:
   middle=F.copy()
   continue
  k=j//2
  if not k:
   T=velocity(D,80,D.f.sites);N=refined_graph(D,grid)
  Y=calibrated(F,params[k])
  _,A=physical(D,N,controls[k,-N[0].shape[1]:],Y,scales[k])
  U=registered(D,T,N,controls[k]);delta=A-F
  if k:
   # The underlying cubic survives intact on the true cubic links.
   B=middle+.5*(previous+delta)
   out.append(physical_data(j-1,B,middle,D,.5*(last+U),ref,common))
   del B,middle
  out.append(physical_data(j,A,F,D,U,ref,common))
  if not k:
   report('MARK',n=n,az=az,axial=float(A[0,0,0,0]-A[0,1,0,-1]),
          radius=float(np.sqrt(dot(A[0],A[0])).max()))
  if k%9==0:
   report('STEP',clock=.5*k,n=n,az=az,peak=float(out[-1][1]),margin=float(out[-1][4]),
          memory=memory(),elapsed=time.monotonic()-start)
  last=U;previous=delta
 assert len(out)==285
 X=np.asarray(out)
 for i in range(2):
  t=X[i::2];a=t[t[:,1].argmax()];b=t[t[:,4].argmin()]
  report('LINE',n=n,az=az,odd=i,clock=float(a[0]),error=float(a[1]),v=float(a[2]),phi=float(a[3]),
         focal=float(b[4]),where=b[[0,9,10]].tolist(),movement=float(t[:,5].max()),
         slope=float(t[:,6].max()),h=float(t[:,7].min()),det=float(t[:,8].min()),
         large=[int(np.sum(t[:,1]>q)) for q in [75.,80.,90.,110.,130.]],elapsed=time.monotonic()-start)
 return X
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
 with np.load(path,allow_pickle=False) as P:ref,common=common_tensor(D,data[-1],P)
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained']
 params[-1,:2]=np.mean(params[-1,:2])
 path=Path('parent-graphs.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f'
 with np.load(path,allow_pickle=False) as P:
  assert P['clocks'][0]==0 and np.array_equal(P['params'][0],params[0])
  warm=P['controls'][0]
 controls,scales=sweep(setup,old,plan,x,params,ref,common,warm)
 tests=np.array([links(setup,old,plan,x,params,ref,common,controls,scales,n,a)
                 for n,a in [(7,1200),(10,960)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()