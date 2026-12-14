"""At the fixed Hermite comparison allow a second physical field.
Use a spline interpolation of the true normal with all mirror parities
and keep the four first variations zero. Measure the combined movement
and slopes before restoring the four integral data once."""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,recenter,target_map,prox,
 interval,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,measure
from scipy.interpolate import RectBivariateSpline

def edges(D):
 m,p=len(D.N.v),len(D.N.phi)
 dr,da=area_weights(D)
 dr=dr/D.N.radial[:,0]
 return [(np.arange(m),np.zeros(m,dtype=int),1,dr),
         (np.arange(m),np.full(m,p-1,dtype=int),1,dr),
         (np.zeros(p,dtype=int),np.arange(p),2,da)]

def arc_rows(D,G,N,field):
 # Derivative of each physical length in the same quadrature.
 m,p=len(D.N.v),len(D.N.phi)
 Z,U,V=field[:3]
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
 def __init__(self,D,E,Q,F,N,ids,aux):
  from scipy.sparse.linalg import splu
  self.E=E[:,ids]
  self.M=Q(ids)
  self.W,self.d=focus_rows(F+aux[0],N,aux[1])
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
  constraints=np.vstack([area_row(D,F,N,aux[1]),*arc_rows(D,F,N,aux[1])])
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

def jetproduct(N,b,F):
 w,u,v,t,r,z=[(B@b).reshape(F[0].shape[1:])*1.e-6 for B in N]
 Z,X,Y,J,K,H=F
 return np.stack([w*Z,w*X+u*Z,w*Y+v*Z,w*J+2.*u*X+t*Z,w*K+v*X+u*Y+r*Z,w*H+2.*v*Y+z*Z])

def system(D,T,F,target,Ht,splines,field):
 # Exact first variation of the interpolated inverse-map target
 # on the raw label grid, plus the full graph strain variation.
 _,X,Y,P,Q,S=F
 a,b,c=target
 L=D.N.L;W=D.lam
 U,H=whiten(F,target)
 A=dot(U,U);C=dot(H,H)
 E=np.stack([.5*(A+C)-1.,.5*(A-C),dot(U,H)]).reshape(3,-1)*1.e6
 r=D.N.v;s=D.N.phi
 ratio=D.N.C*(1.-r[:,None])/W
 g,h,l=[z(r,s) for z in splines]
 G=g;B=ratio*h;R=ratio**2*l
 zero=np.zeros_like(G)
 cols=[]
 for k in range(2):
  p,w,y=[z(r,s,dx=1-k,dy=k) for z in splines]
  if not k:
   w-=h/(1.-r[:,None])
   y-=2.*l/(1.-r[:,None])
  vals=[(p,w*ratio,y*ratio**2)]
  if not k:vals.extend([(2.*G,B,zero),(zero,G*L/W,2.*B*L/W)])
  else:vals.extend([(2.*B*W/L,R*W/L,zero),(zero,B,2.*R)])
  def frame(row):
   p,q,s=row
   x=a*a*p;y=a*(b*p+c*q);z=b*b*p+2.*b*c*q+c*c*s
   return np.stack([.5*(x+z),.5*(x-z),y]).reshape(3,-1)
  cols.append(np.asarray([frame(row) for row in vals]))
 D0,D1,D2=field[:3]
 values=[]
 for G,J in ((D1,D2),(D0,0.),(0.,D0)):
  u=a*G;w=b*G+c*J
  i=dot(U,u);k=dot(H,w)
  values.append(np.stack([i+k,i-k,dot(U,w)+dot(H,u)]).reshape(3,-1))
 cols.append(np.asarray(values))
 def assemble(indices):
  out=[]
  for k in range(3):
   mats=[]
   for group,data in zip((T[0],T[1],Ht),cols):
    mats.append(sum(A[indices].multiply(row[indices,None]) for A,row in zip(group,data[:,k])).tocsr())
   p,q,t=mats
   out.append(sp.hstack([p[:,:-2],q[:,:-2],p[:,-2:]+q[:,-2:],t],format='csr'))
  return sp.vstack(out,format='csr')
 def apply(x):
  m=Ht[0].shape[1];p=T[0][0].shape[1]-2
  z=E.copy()
  for group,data,y in zip((T[0],T[1],Ht),cols,(np.r_[x[:p],x[-m-2:-m]],x[p:-m],x[-m:])):
   for A,row in zip(group,data):z+=row*(A@y)
  return z
 return E,assemble,apply

b0=.29871
def focus_rows(F,N,field):
 Z,X,Y,P,Q,S=F
 a=dot(X,X);b=dot(X,Y);c=dot(Y,Y)
 det=a*c-b*b
 U=np.cross(X,Y,axis=0)/np.sqrt(det)
 B=np.stack([dot(U,T) for T in (P,Q,S)])
 h,k,d=sym_frame((a,b,c),B)
 z=np.sqrt(a/det)
 rows=[];rhs=[]
 for side in (1.,-1.):
  radius=1.-b0*side*(h+side*np.hypot(k,d))
  r,t=np.where(radius<.052)
  if not len(r):continue
  angle=.5*np.arctan2(d[r,t],k[r,t])+(np.pi/2. if side<0 else 0.)
  y=z[r,t]*np.sin(angle)
  x=np.cos(angle)/np.sqrt(a[r,t])-b[r,t]/a[r,t]*y
  V=x*X[:,r,t]+y*Y[:,r,t]
  A=x*x*P[:,r,t]+2.*x*y*Q[:,r,t]+y*y*S[:,r,t]
  R,Rx,Ry,Rxx,Rxy,Ryy=[h[:,r,t] for h in field]
  M=U[:,r,t]
  RV=x*Rx+y*Ry
  R2=x*x*Rxx+2.*x*y*Rxy+y*y*Ryy
  X0=X[:,r,t];Y0=Y[:,r,t]
  g=dot(A,X0);l=dot(A,Y0)
  w=(g*c[r,t]-l*b[r,t])/det[r,t];v=(l*a[r,t]-g*b[r,t])/det[r,t]
  j=-side*b0
  scalar=2.*dot(V,RV)+j*dot(M,R2-Rx*w-Ry*v)
  grad=2.*dot(V,R)+2.*j*dot(M,RV)
  p=j*dot(M,R)
  cols=[scalar,grad*x-p*w,grad*y-p*v,p*x*x,2.*p*x*y,p*y*y]
  ids=r*det.shape[1]+t
  rows.append(sum(A[ids].multiply(C[:,None]) for A,C in zip(N,cols)))
  rhs.append(1.e6*radius[r,t]-80.)
 if not rows:return sp.csr_matrix((0,N[0].shape[1])),np.empty(0)
 return sp.vstack(rows,format='csr'),np.concatenate(rhs)



def area_row(D,G,N,field):
 dr,da=area_weights(D)
 Z,U,V=G[:3]
 W=np.cross(U,V,axis=0);Q=np.sqrt(dot(W,W))
 rho=dr[:,None]*da[None,:]/Q
 r,x,y=field[:3]
 w=dot(W,np.cross(x,V,axis=0)+np.cross(U,y,axis=0))
 a=dot(W,np.cross(r,V,axis=0))
 b=dot(W,np.cross(U,r,axis=0))
 return sum(K.T@(v*rho).ravel() for K,v in zip(N[:3],(w,a,b)))

def normal_field(D,Y):
 # Sample the old true unit normal on the physical knot mesh. Use
 # exact parity conditions on the three mirrors. The cubic height
 # vanishes with two derivatives at the pole on every ray.
 from scipy.interpolate import make_interp_spline
 r=D.N.v;theta=D.N.phi
 dv=len(r)//102;da=(len(theta)-1)//240
 assert 102*dv==len(r) and da*240==len(theta)-1
 a=Y[1][:,::dv,::da];b=Y[2][:,::dv,::da]
 V=np.cross(a,b,axis=0)
 V*=np.sign(np.mean(dot(V,Y[0][:,::dv,::da])))/np.sqrt(dot(V,V))
 V=np.concatenate([V,np.broadcast_to(np.array([0.,0.,np.sign(np.mean(V[2,-1,:]))])[:,None,None],(3,1,241))],axis=1)
 V[0,:,-1]=0.;V[1,:,0]=0.;V[2,0,:]=0.
 knots=np.r_[r[::dv],1.]
 az=theta[::da]
 def basis(x,target,odd1,odd2):
  zeros=np.zeros(len(x))
  B=make_interp_spline(x,np.eye(len(x)),k=3,
             bc_type=([(2 if odd1 else 1,zeros)],[(2 if odd2 else 1,zeros)]))
  return [B(target,i) for i in range(3)]
 result=[]
 for i in range(3):
  M=basis(knots,r,i==2,True)
  A=basis(az,theta,i==1,i==0)
  result.append([M[k]@V[i]@A[l].T/(D.N.L**k*D.lam**l)
         for k,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
 return np.stack(result,axis=1)

def field_data(D,Y,N,c):
 # The old graph is immutable. Add a second height before any
 # nonlinear recalibration so that exactly four scalars are used.
 original=jetproduct(N,c,np.stack([stretch(y) for y in Y]))
 field=normal_field(D,Y)
 n=np.cross(Y[1],Y[2],axis=0)
 trans=abs(dot(n,field[0]))/np.sqrt(dot(n,n))
 report('TRANSVERSE',minimum=float(trans.min()),maximum=float(trans.max()),
        memory=memory(),elapsed=time.monotonic()-start)
 return original,field

def physical(D,N,coeff,F,fixed,aux):
 old,field=aux
 shift=old+jetproduct(N,coeff,field)
 Y=F+shift
 dr,da=area_weights(D)
 z=axes(D,Y,F) if fixed is None else fixed[:3]
 Y*=np.exp(z)[None,:,None,None]
 if fixed is None:lam,data=scalar(Y,dr,da,volume(F,dr,da))
 else:lam=fixed[3];data=Y+lam*profile(Y)
 return np.r_[z,lam],data,shift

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

def present(k,D,T,N,c,Y,extra,ref,common,aux):
 n=N[0].shape[1]
 v,p,i,j,u,l=transport(D,T,c[:-n])
 det=i*l-j*u
 lam,A,linear=physical(D,N,c[-n:],Y,extra,aux)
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
 x,y=linear[1:3]
 old=dot(Y[1],Y[1]),dot(Y[1],Y[2]),dot(Y[2],Y[2])
 raw=dot(x,x),dot(x,y),dot(y,y)
 strain=sym_frame(old,raw)
 slope=np.sqrt(norm(strain).max())
 rho=rms_slopes(D,old,raw,strain[0])
 initial=linear[0]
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

def true_difference(D,T,N,x,Y,ref,common,frame,aux):
 n=N[0].shape[1]
 v,p,i,j,k,l=transport(D,T,x[:-n])
 lam,A,_=physical(D,N,x[-n:],Y,None,aux)
 U,V,S=matrix(reference(ref,common,v,p))
 G=(dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2]))
 H=(U*i*i+2.*V*i*k+S*k*k,U*i*j+V*(i*l+j*k)+S*k*l,U*j*j+2.*V*j*l+S*l*l)
 E=tuple(a-b for a,b in zip(G,H))
 exact=norm(sym_frame(H,E)).max()*1.e6
 return sym_frame(matrix(frame),E).reshape(3,-1)*1.e6,float(exact)


def merit(row):
 limit=.000069 if row[0]==0 else .000118
 return float(row[1])+max(0.,-row[4])*150000.+max(0.,row[10]-limit)*1.e7+max(0.,row[6]-.0094)*2.e5+max(0.,max(row[11:])-.00148)*4.e5

def solve(k,D,T,N,Y,ref,common,frame,splines,winner,aux):
 E,Q,apply=system(D,T,Y+aux[0],frame,N,splines,aux[1])
 stride=len(D.N.phi)
 assert stride==961
 base=np.arange(E.shape[1])
 guard=(base//stride)%2==0
 guard &= (base%stride)%2==0
 initial=present(k,D,T,N,winner,Y,None,ref,common,aux)
 best=merit(initial)
 report('BEGIN',clock=k*.5,initial=float(initial[1]),controls=len(winner),memory=memory(),elapsed=time.monotonic()-start)
 for level,iterations in enumerate((260,200,175,155)):
  diff,p=true_difference(D,T,N,winner,Y,ref,common,frame,aux)
  low=max(41.,min(61.,p-10.))
  guard|=norm(diff)>low
  ids=base[guard]
  K=Local(D,E,Q,Y,N,ids,aux)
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
  for alpha in (1.,.64,.34):
   y=(1.-alpha)*anchor+alpha*trial
   row=present(k,D,T,N,y,Y,None,ref,common,aux)
   loss=merit(row)
   report('TRIAL',clock=k*.5,level=level,alpha=alpha,linear=bestlin,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),area=float(row[7]),move=float(row[10]),rms=row[11:].tolist(),elapsed=time.monotonic()-start)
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
  assert len(oldcoef)==T[0][0].shape[1]+T[1][0].shape[1]-2+N[0].shape[1]
  h=N[0].shape[1]
  aux=field_data(D,Y,N,oldcoef[-h:])
  startcoef=oldcoef.copy();startcoef[-h:]=0.
  trial=solve(k,D,T,N,Y,ref,common,frame,splines,startcoef,aux)
  out.append(trial)
  extra,_,delta=physical(D,N,trial[-N[0].shape[1]:],Y,None,aux)
  del aux,delta,_
  areas.append(extra)
  report('RECALIBRATE',clock=k*.5,additional=extra.tolist(),elapsed=time.monotonic()-start)
  path=Path('retained.npz')
  np.savez(path,controls=np.asarray(out),clocks=clocks[:len(out)],params=params[:len(out)],calibration=areas)
 return np.asarray(out),np.asarray(areas)
def audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,az,warm):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 out=[]
 for i,(k,Y) in enumerate(zip(clocks,data)):
  aux=field_data(D,Y,N,warm[i,-N[0].shape[1]:])
  row=present(k,D,T,N,weights[i],Y,areas[i],ref,common,aux)
  del aux
  out.append(row)
  report('RETEST',clock=k*.5,n=n,az=az,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),area=float(row[7]),move=float(row[10]),rms=row[11:].tolist(),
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
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks and np.array_equal(P['params'],params)
  warm=P['controls']
 weights,areas=recover(setup,old,plan,x,clocks,params,ref,common,warm)
 tests=np.array([audit(setup,old,plan,x,clocks,params,weights,areas,ref,common,n,a,warm) for n,a in [(5,720),(7,1200),(9,960),(10,960)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,old=table[clocks])
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()