"""Add the compensated radial height at a fixed Hermite comparison.
Use coordinate addition with the same first variation as the exponential,
then remeasure the actual nonlinear chart, positions and derivatives.
"""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,system,recenter,target_map,prox,
 graph_basis,velocity,area_weights,scalar,volume,stretch,norm,profile,
 compute,sym_frame)
from r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span import full_reference,transport,measure
from scipy.interpolate import RectBivariateSpline

def present(k,D,T,N,c,Y,extra,ref,common,aux):
 v,p,i,j,u,l,lam,A,U=updated(D,T,N,c,Y,extra,aux)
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
 x,y=U[1:3]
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

def true_difference(D,T,N,x,Y,ref,common,frame,aux):
 v,p,i,j,k,l,lam,A,_=updated(D,T,N,x,Y,None,aux)
 U,V,S=matrix(reference(ref,common,v,p))
 G=(dot(A[1],A[1]),dot(A[1],A[2]),dot(A[2],A[2]))
 H=(U*i*i+2.*V*i*k+S*k*k,U*i*j+V*(i*l+j*k)+S*k*l,U*j*j+2.*V*j*l+S*l*l)
 E=tuple(a-b for a,b in zip(G,H))
 exact=norm(sym_frame(H,E)).max()*1.e6
 return sym_frame(matrix(frame),E).reshape(3,-1)*1.e6,float(exact)


def merit(row):
 return float(row[1])+max(0.,-row[4])*150000.+max(0.,row[5]-.000069)*1.e7+max(0.,row[6]-.00149)*2.e5

def jets(h,v,p):
 # Hermite data, value and actual derivatives in (v,phi).
 r=np.clip(np.searchsorted(h.r,v,side='right')-1,0,len(h.r)-2)
 q=np.clip(np.searchsorted(h.p,p,side='right')-1,0,len(h.p)-2)
 def pair(x,grid,id):
  d=grid[id+1]-grid[id];s=(x-grid[id])/d;a=1.-s
  return ((a*a*(1.+2.*s),s*s*(1.+2.*a),d*a*a*s,-d*s*s*a),
          (-6.*a*s/d,6.*a*s/d,a*(1.-3.*s),s*(3.*s-2.)))
 R,S=pair(v,h.r,r)
 U,V=pair(p,h.p,q)
 z,dx,dy=[np.zeros_like(v) for _ in range(3)]
 for i in range(4):
  for j in range(4):
   x=h.values[j//2][i//2][r+i%2,q+j%2]
   z+=R[i]*U[j]*x;dx+=S[i]*U[j]*x;dy+=R[i]*V[j]*x
 return z,dx,dy

def compensated(D,Y,ref,common):
 # At each label freeze the basis (d/dv / L, d/dphi / W)
 # before differentiating both the metric and the covector a.
 L=D.N.L;W=D.lam
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 rho=D.N.C*(1.-v)/W
 B=np.asarray([jets(h,v,p) for h in ref])
 C=np.asarray([[h(D.N.v,D.N.phi,dx=i,dy=j) for i,j in ((0,0),(1,0),(0,1))] for h in common])
 def metric(B,C,rho):
  a,b,c=B
  m=np.sqrt(a/(a*c-b*b))
  return matrix(recenter((1./np.sqrt(a),-b*m/a,m/rho),C))
 H=metric(B[:,0],C[:,0],rho)
 # Exact derivatives of the algebraic recentering expression by
 # complex step, after the real spline differentiations above.
 d=1.e-23j
 def derivative(i,dr,L):
  z=metric(B[:,0]+d*B[:,i],C[:,0]+d*C[:,i],rho+dr*d)
  return tuple(u.imag/(d.imag*L) for u in z)
 M=derivative(1,-D.N.C/W,L)
 N=derivative(2,0.,W)
 Z,X,Y,P,Q,R=Y
 V=Z.copy()
 V[2]-=.70
 A=dot(X,V);J=dot(Y,V)
 G=dot(X,X),dot(X,Y),dot(Y,Y)
 a,b,c=H
 det=a*c-b*b
 def invert(x,y):return (c*x-b*y)/det,(a*y-b*x)/det
 e,f=invert(A,J)
 q=dot(V,V)-A*e-J*f
 x=G[0]+dot(P,V);y=G[1]+dot(Q,V);z=G[2]+dot(R,V)
 er,fr=invert(x-M[0]*e-M[1]*f,y-M[1]*e-M[2]*f)
 ep,fp=invert(y-N[0]*e-N[1]*f,z-N[1]*e-N[2]*f)
 # Both du coefficients are zero. Keep only -2<V,Hess_h F>.
 g=2.*G[0]-(M[0]*e+N[0]*f+2.*(a*er+b*fr))
 h=2.*G[1]-(M[1]*e+N[1]*f+a*ep+b*fp+b*er+c*fr)
 l=2.*G[2]-(M[2]*e+N[2]*f+2.*(b*ep+c*fp))
 check=max(abs(a*e+b*f-A).max(),abs(b*e+c*f-J).max())
 assert check<1.e-11
 return (e,f,er,ep,fr,fp),sym_frame(H,(g,h,l)).reshape(3,-1),float(q.min())

def corrected_chart(D,T,coef,M,N,F):
 n=N[0].shape[1];m=M[0].shape[1]
 a,b,c=coef[:-m-n],coef[-m-n:-m],coef[-m:]
 v,p,i,j,k,l=transport(D,T,a)
 # The coordinate update and Exp_h have identical first variations.
 # Here the finite update is explicitly coordinate addition.
 (e,f,er,ep,fr,fp),_,_=F
 w,r,s=[(Q@c).reshape(v.shape)*1.e-6 for Q in M[:3]]
 ratio=D.N.C*(1.-v)/D.lam
 v=v+w*e/D.N.L;p=p+w*f/D.lam
 i=i+r*e+w*er;j=j+s*e+w*ep
 new=D.N.C*(1.-v)/D.lam
 k=new*(k/ratio+r*f+w*fr);l=new*(l/ratio+s*f+w*fp)
 assert v.min()>-1.e-9 and v.max()<1. and p.min()>-1.e-9 and p.max()<1.571 and (i*l-j*k).min()>0.
 return v,p,i,j,k,l,b,c

def radial(F):
 V=F[0].copy();V[2]-=.70
 return V,*F[1:]

def jetproduct(N,b,F):
 w,u,v,t,r,z=[(B@b).reshape(F[0].shape[1:])*1.e-6 for B in N]
 Z,X,Y,J,K,H=F
 return np.stack([w*Z,w*X+u*Z,w*Y+v*Z,w*J+2.*u*X+t*Z,w*K+v*X+u*Y+r*Z,w*H+2.*v*Y+z*Z])

def updated(D,T,N,coef,Y,extra,aux):
 M,F=aux
 v,p,i,j,k,l,b,c=corrected_chart(D,T,coef,M,N,F)
 # Both terms remain physical images. Apply exact product rules
 # first and solve the area equation again on this same image.
 Z=jetproduct(N,b,Y)*np.array([1.,1.,.0491648])[None,:,None,None]
 U=Z+jetproduct(M,c,radial(Y))
 dr,da=area_weights(D)
 if extra is None:lam,A=scalar(Y+U,dr,da,volume(Y,dr,da))
 else:lam,A=extra,Y+U+extra*profile(Y+U)
 return v,p,i,j,k,l,lam,A,U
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

class Local:
 def __init__(self,D,E,Q,F,N,ids,aux):
  from scipy.sparse.linalg import splu
  self.E=E[:,ids]
  M,R=aux
  self.M=sp.hstack([Q(ids),sp.vstack([M[0][ids].multiply(z[ids,None]) for z in R[1]])],format="csr")
  W,self.d=focus_rows(F,N,[stretch(Z) for Z in F])
  V,d=focus_rows(F,M,radial(F))
  assert np.array_equal(d,self.d)
  self.W=sp.hstack([W,V],format="csr")
  self.W*=.012
  self.d=(self.d-70.)*.012
  self.w=self.d.copy();self.r=self.w*0.
  self.regions=self.W.shape[0]
  n=self.M.shape[1]
  p=self.W.shape[1]
  self.p=p
  reg=self.W.T@self.W
  for j,s in enumerate((.036,.002,.002,.00011,.00011,.00011)):
   A=N[j][ids];B=M[j][ids]
   reg=reg+s*s*sp.block_diag([A.T@A,B.T@B],format="csr")
  reg=sp.block_diag([sp.csr_matrix((n-p,n-p)),reg],format='csc')
  H=(self.M.T@self.M+reg).tocsc()
  L=sp.diags(1./np.sqrt(np.maximum(H.diagonal(),1.e-12)))
  self.L=L
  self.lu=splu((L@H@L+sp.eye(n)*1.e-8).tocsc())
  self.g=np.r_[np.zeros(n-p),area_row(D,F,N,[stretch(Z) for Z in F]),area_row(D,F,M,radial(F))]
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

def solve(k,D,T,N,Y,ref,common,frame,splines,winner):
 E,Q,apply=system(D,T,Y,frame,N,splines)
 stride=len(D.N.phi)
 assert stride==961
 M=[z[:,35:].tocsr() for z in N]
 aux=(M,compensated(D,Y,ref,common))
 winner=np.r_[winner,np.zeros(M[0].shape[1])]
 base=np.arange(E.shape[1])
 guard=np.ones(len(base),dtype=bool)
 initial=present(k,D,T,N,winner,Y,None,ref,common,aux)
 best=merit(initial)
 report('BEGIN',clock=k*.5,initial=float(initial[1]),controls=len(winner),q2=aux[1][2],memory=memory(),elapsed=time.monotonic()-start)
 for level,iterations in enumerate((240,150,110)):
  diff,p=true_difference(D,T,N,winner,Y,ref,common,frame,aux)
  low=max(45.,min(63.,p-9.))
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
  for alpha in (1.,.6):
   y=(1.-alpha)*anchor+alpha*trial
   row=present(k,D,T,N,y,Y,None,ref,common,aux)
   loss=merit(row)
   report('TRIAL',clock=k*.5,level=level,alpha=alpha,linear=bestlin,error=float(row[1]),margin=float(row[4]),
          displacement=float(row[5]),slope=float(row[6]),area=float(row[7]),elapsed=time.monotonic()-start)
   if loss<best:
    winner=y;best=loss
 return winner

def recover(setup,old,plan,x,clocks,params,ref,common,warm):
 D,data=input_poses(setup,old,plan,x,clocks,4,960,params)
 T=velocity(D,80,D.f.sites);N=graph_basis(D,old)
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 a,b,c=reference(ref,common,v,p)
 ratio=D.N.C*(1.-v)/D.lam
 frame=a,b,c/ratio
 splines=target_map(D,frame)
 out=[]
 for k,Y,oldcoef in zip(clocks,data,warm):
  trial=solve(k,D,T,N,Y,ref,common,frame,splines,oldcoef)
  out.append(trial)
  path=Path('retained.npz')
  np.savez(path,controls=np.asarray(out),clocks=clocks[:len(out)],params=params[:len(out)])
 return np.asarray(out)
def audit(setup,old,plan,x,clocks,params,weights,ref,common,n,az):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=graph_basis(D,old)
 out=[]
 for i,(k,Y) in enumerate(zip(clocks,data)):
  aux=([z[:,35:].tocsr() for z in N],compensated(D,Y,ref,common))
  row=present(k,D,T,N,weights[i],Y,None,ref,common,aux)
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
 weights=recover(setup,old,plan,x,clocks,params,ref,common,warm)
 tests=np.array([audit(setup,old,plan,x,clocks,params,weights,ref,common,n,a) for n,a in [(5,720),(7,1200),(5,1920)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,old=table[clocks])
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()