"""Fit one physical scalar in the interpolated unit normal direction.
The direction is a C2 tensor-product spline of old normal samples,
never a differentiated C1 normal. Combine with the material maps.
"""
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as static
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor)
from scipy.interpolate import BSpline

def interval(v,sites,left,right,orders=(0,1)):
 # Clamped cubic. Reflect the two tangential coordinate speeds
 # with opposite parity. The general part vanishes to order three
 # at the pole, with two separate affine poles below.
 K=np.r_[np.repeat(sites[0],3),sites,np.repeat(sites[-1],3)]
 m=len(K)-4
 B=BSpline(K,np.eye(m),3)
 A=np.eye(m)
 for side,mode in enumerate((left,right)):
  t=A if not side else A[::-1]
  if mode=='pole':
   t[:3]=0.
  elif mode=='even':
   t[0]=t[1]
  else:
   assert mode=='odd'
   w=B(sites[0] if not side else sites[-1],2)
   if side:w=w[::-1]
   t[0]=0.;t[2]=-w[1]/w[2]*t[1]
 E=A[:,np.any(A!=0.,axis=0)]
 C=BSpline(K,E,3)
 return [sp.csr_matrix(C(v,j)) for j in orders]

def velocity(D,angle,sites):
 v=D.N.v;phi=D.N.phi
 T=[]
 for k in (0,1):
  R=interval(v,sites,'odd' if k==0 else 'even','pole')
  mode='odd' if k==1 else 'even'
  A=interval(phi,np.linspace(0.,np.pi/2.,angle+1),mode,mode)
  T.append([sp.kron(R[i],A[j],format='csr') for i,j in [(0,0),(1,0),(0,1)]])
 r=v[:,None];q=phi[None,:]
 a=np.clip((r-.72)/.21,0.,1.)
 b=a**3*(10.+a*(-15.+6.*a));d=30.*a*a*(1.-a)**2/.21
 c=np.cos(2.*q);s=np.sin(2.*q);e=np.ones_like(c);z=np.zeros_like(c)
 p=-(1.-r)*b;h=b-(1.-r)*d
 extra=(((p*e,p*c),(h*e,h*c),(p*z,-2.*p*s)),
        ((b*z,-b*s),(d*z,-d*s),(b*z,-2.*b*c)))
 for group,add in zip(T,extra):
  for i,Q in enumerate(add):
   group[i]=sp.hstack([group[i],sp.csr_matrix(np.stack(Q,axis=-1).reshape(-1,2))],format='csr')
 return T


def normal_field(D,F):
 # Reconstruct the same C2 direction at every retest resolution.
 from scipy.interpolate import RectBivariateSpline
 r=D.N.v;theta=D.N.phi
 dv=len(r)//102;da=(len(theta)-1)//240
 assert 102*dv==len(r) and da*240==len(theta)-1
 a=F[1][:,::dv,::da];b=F[2][:,::dv,::da]
 Y=F[0][:,::dv,::da]
 V=np.cross(a,b,axis=0)
 V*=np.sign(np.mean(dot(V,Y)))/np.sqrt(dot(V,V))
 V=np.concatenate([V,np.broadcast_to(np.array([0.,0.,np.sign(np.mean(V[2,-1,:]))])[:,None,None],(3,1,241))],axis=1)
 # The values at the coordinate boundary are immaterial where
 # the graph coefficient and its first two derivatives vanish.
 R=np.r_[r[::dv],1.]
 coarse=theta[::da]
 B=[RectBivariateSpline(R,coarse,y) for y in V]
 L=D.N.L;W=D.lam
 return [np.stack([b(r,theta,dx=i,dy=j) for b in B])/(L**i*W**j)
         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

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

def norm(E):return abs(E[0])+np.hypot(E[1],E[2])
def prox(E,d):
 a,b=abs(E[0]),np.hypot(E[1],E[2])
 m=a+b>d
 x=np.clip(.5*(a+d-b),0.,d)
 y=(d-x)/np.maximum(b,1.e-30)
 return np.array([np.where(m,np.sign(E[0])*x,E[0]),np.where(m,E[1]*y,E[1]),np.where(m,E[2]*y,E[2])])


def graph_basis(D,grid):
 R=interval(D.N.v,D.f.sites,'even','pole',(0,1,2))
 angle=80
 A=interval(D.N.phi,np.linspace(0.,np.pi/2.,angle+1),'even','even',(0,1,2))
 p=D.N.L;w=D.lam[:,:1]
 result=[]
 for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  c=np.ones_like(w)/p**i/w**j
  B=sp.kron(R[i][:,1:].multiply(c),A[j][:,4:-4],format='csr')
  result.append(B)
 assert result[0].shape[1]%73==0
 return result



b0=.29871
def stretch(x):
 return x*np.array([1.,1.,.0491648])[:,None,None]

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


def target_map(D,target):
 from scipy.interpolate import RectBivariateSpline
 a,b,c=target
 r=D.N.v[:,None]
 w=D.lam/(D.N.C*(1.-r))
 U=1./a**2;V=-b*U/c*w;S=(1.+(b/a)**2)/c**2*w*w
 return [RectBivariateSpline(D.N.v,D.N.phi,z,s=0.) for z in (U,V,S)]

def transport(D,T,coef,spline):
 # The inverse map takes old physical labels into the material
 # coordinate system. Apply the two polar affine factors exactly.
 c=coef*1.e-6
 shape=(len(D.N.v),len(D.N.phi))
 count=T[0][0].shape[1]-2
 (u,uv,up),(w,wv,wp)=[[-(A[:,:-2]@x).reshape(shape) for A in group] for group,x in zip(T,(c[:count],c[count:-2]))]
 r=D.N.v[:,None]+u
 q=D.N.phi[None,:]+w
 t=np.clip((r-.72)/.21,0.,1.)
 f=t**3*(10.+t*(-15.+6.*t))
 df=30.*t**2*(1.-t)**2/.21
 da=c[-2]+c[-1];db=c[-2]-c[-1]
 a=np.exp(-f*da);b=np.exp(-f*db)
 cos=np.cos(q);sin=np.sin(q);x=a*cos;y=b*sin
 h2=x*x+y*y;h=np.sqrt(h2)
 vs=h+(1.-r)*df*(da*x*x+db*y*y)/h
 vt=-(1.-r)*(b*b-a*a)*sin*cos/h
 ps=df*(da-db)*x*y/h2
 pt=a*b/h2
 v=1.-(1.-r)*h
 p=q+np.arctan2((b-a)*sin*cos,a*cos*cos+b*sin*sin)
 L=D.N.L;W=D.lam
 i=vs*(1.+uv)+vt*wv
 j=L/W*(vs*up+vt*(1.+wp))
 k=D.N.C*(1.-v)/L*(ps*(1.+uv)+pt*wv)
 l=D.N.C*(1.-v)/W*(ps*up+pt*(1.+wp))
 assert (i*l-j*k).min()>0. and v.min()>-1.e-9 and p.min()>-1.e-9 and p.max()<1.571
 U,V,S=[a.ev(v,p) for a in spline]
 return (U*i*i+2.*V*i*k+S*k*k,
         U*i*j+V*(i*l+j*k)+S*k*l,
         U*j*j+2.*V*j*l+S*l*l)

def sym_frame(G,H):
 a,b,c=G
 d=a*c-b*b
 p,q,s=H
 e=p/a
 f=(q-b*e)/np.sqrt(d)
 g=(a*s-2.*b*q+b*b*e)/d
 return np.stack([.5*(e+g),.5*(e-g),f])



def area_weights(D):
 m=len(D.N.v);az=len(D.N.phi)-1
 n=m//102
 assert m==n*102 and az%240==0
 z=np.arange(n,dtype=float)
 dr=np.linalg.solve((z[None,:]/n)**z[:,None],1./(z+1.))
 dr=np.kron(np.diff(D.f.sites),dr)*D.N.L*D.N.radial[:,0]
 div=az//240
 z=np.arange(div+1,dtype=float)
 c=np.linalg.solve((z[None,:]/div)**z[:,None],1./(z+1.))
 da=np.zeros(az+1)
 for j in range(240):da[j*div:j*div+div+1]+=c
 da*=D.N.C*np.pi/480.
 return dr,da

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

def symmetric_end(x,p,q):
 out=x.copy()
 for part,angle,sign in [(out[:p],81,1.),(out[p:p+q],79,-1.),(out[p+q+2:],73,1.)]:
  z=part.reshape(-1,angle)
  z[:]=.5*(z+sign*z[:,::-1])
 out[p+q+1]=0.
 return out

def inspect(D,T,N,coeff,F,spline,i,scale,detail=False):
 n=N[0].shape[1]
 C=scale*coeff
 P=transport(D,T,C[:-n],spline)
 Z,X,Y,J,K,H=F
 w,u,v,t,r,z=[(M@C[-n:]).reshape(X.shape[1:])*1.e-6 for M in N]
 # All three world components, all two jets, exact graph formula.
 field=normal_field(D,F)
 B,Bx,By,Bxx,Bxy,Byy=field
 Q=Z+w*B
 U=X+w*Bx+u*B
 V=Y+w*By+v*B
 R=J+w*Bxx+2.*u*Bx+t*B
 S=K+w*Bxy+v*Bx+u*By+r*B
 W=H+w*Byy+2.*v*By+z*B
 dr,da=area_weights(D)
 if detail:
  E=(dot(X,X),dot(X,Y),dot(Y,Y))
  dx=U-X;dy=V-Y
  raw=(dot(dx,dx),dot(dx,dy),dot(dy,dy))
  slope=np.sqrt(norm(sym_frame(E,raw)).max())
  linear=float(area_row(D,F,N,field)@(C[-n:]*1.e-6))
  report('GRAPH',time=.5*i,slope=float(slope),linear=linear,before=volume(F,dr,da),transverse=float(abs(dot(W0:=np.cross(X,Y,axis=0),B)/np.sqrt(dot(W0,W0))).min()))
 lam,data=scalar(np.array([Q,U,V,R,S,W]),dr,da,volume(F,dr,da))
 Q,U,V,R,S,W=data
 a=dot(U,U);b=dot(U,V);c=dot(V,V)
 G=(a,b,c)
 m=np.cross(U,V,axis=0)/np.sqrt(a*c-b*b)
 m*=np.sign(np.mean(dot(m,stretch(Q))))
 B=np.stack([dot(m,R),dot(m,S),dot(m,W)])
 err=sym_frame(P,G);err[0]-=1.
 peak=norm(err)*1.e6
 margin=1.-b0*norm(sym_frame(G,B))
 support=dot(m,stretch(Q-b0*m))
 score=float(peak.max())
 size=np.sqrt(dot(Q-Z,Q-Z))
 if detail:
  j,k=np.unravel_index(peak.argmax(),peak.shape)
  f,h=np.unravel_index(margin.argmin(),margin.shape)
  report('AUDIT',time=.5*i,compensation=float(lam),scale=scale,peak=score,location=[float(D.N.v[j]),float(D.N.phi[k])],
         size=float(size.max()),support=float(support.min()),margin=float(margin.min()),
         count=int((margin<0.).sum()),focus=[float(D.N.v[f]),float(D.N.phi[h])],
         memory=memory(),elapsed=time.monotonic()-start)
 return score,float(size.max()),float(support.min()),float(margin.min())

def compute(setup,grid,plan,controls,n,az,steps):
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False)
 # Open radial end at the polar chart. Integrate each radial
 # interpolation polynomial on the left n labels of the fine span.
 m,p=V.shape
 a=np.arange(n,dtype=float)
 wt=np.linalg.solve((a[None,:]/n)**a[:,None],1./(a+1.))
 dr=np.kron(np.diff(setup.sites),wt)*D.N.L
 # Each original angular span uses a full closed Newton-Cotes
 # rule. Combine endpoint weights at the common knots.
 div=az//240
 assert div*240==az
 a=np.arange(div+1,dtype=float)
 co=np.linalg.solve((a[None,:]/div)**a[:,None],1./(a+1.))
 da=np.zeros(az+1)
 for j in range(240):da[j*div:j*div+div+1]+=co
 da*=D.N.C*np.pi/480.
 edges=[(np.arange(m),np.zeros(m,dtype=int),1,dr),
        (np.arange(m),np.full(m,p-1),1,dr),
        (np.zeros(p,dtype=int),np.arange(p),2,da)]


 dr=np.asarray(dr)*D.N.radial[:,0]
 for k,(l,t,F,Z) in enumerate(corrected(D,V,plan,controls,steps)):
  speeds=[(F[q][:,i,j]**2,w) for i,j,q,w in edges]
  if k==0:
   target=np.array([2.286706,2.286706,da@np.sqrt(speeds[2][0].sum(axis=0))])
  z=np.zeros(3)
  for rep in range(4):
   rows=[];error=[]
   scales=np.exp(2.*z)
   for goal,(P,w) in zip(target,speeds):
    A=scales[:,None]*P;v=np.sqrt(A.sum(axis=0))
    length=w@v
    rows.append(A@(w/v)/length)
    error.append(np.log(goal/length))
   z+=np.linalg.solve(np.array(rows),error)
  assert float(np.max(np.abs(error)))<1.e-10


  yield k,z,F,D,V,dr,da

def profile(U,width=.27,radial=False,jets=True):
 X=U[0];p=X*X;d=width**2
 B=p/(p+d);G=2.*d*X/(p+d)**2
 K=2.*d*(d-3.*p)/(p+d)**3
 T=abs(X[:2])-.05
 # Uniform average over the two nearby cutoff thresholds.
 a=np.maximum(T+.0001,0.);b=np.maximum(T-.0001,0.)
 A=a*a+d;H=b*b+d
 B[:2]=((a-b)-width*np.arctan2(width*(a-b),d+a*b))/.0002
 G[:2]=(a*a/A-b*b/H)*np.sign(X[:2])/.0002
 K[:2]=2.*d*(a/A**2-b/H**2)/.0002
 R=[B,G*U[1],G*U[2]]
 if jets:
  for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
   R.append(K*U[a]*U[b]+G*U[j])
 else:U=U[:3]
 def multiply(P,Q):
  T=[P[0]*Q[0]]
  for i in (1,2):T.append(P[0]*Q[i]+P[i]*Q[0])
  if jets:
   for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
    T.append(P[0]*Q[j]+P[j]*Q[0]+P[a]*Q[b]+P[b]*Q[a])
  return np.asarray(T)
 F=np.asarray(R)
 W=multiply(np.roll(F,1,axis=1),np.roll(F,2,axis=1))
 if radial:W=multiply(W,F)
 return multiply(U,W)

def volume(X,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return 8.*dr@Q@da

def price(X,V,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Z=np.cross(V[1],X[2],axis=0)+np.cross(X[1],V[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return float(8.*dr@(dot(W,Z)/Q)@da)

def scalar(Y,dr,da,target):
 U=profile(Y)
 x=(target-volume(Y,dr,da))/price(Y,U,dr,da)
 V=Y+x*U
 x+=(target-volume(V,dr,da))/price(V,U,dr,da)
 V=Y+x*U
 assert abs(volume(V,dr,da)/target-1.)<1.e-11
 return x,V



def make_frame(Y):
 a=dot(Y[1],Y[1]);b=dot(Y[1],Y[2]);c=dot(Y[2],Y[2])
 r=np.sqrt(a/(a*c-b*b))
 return 1./np.sqrt(a),-b*r/a,r

def recenter(B,C):
 a,b,c=B
 h,x,y=C*1.e-6
 p=1.+h+x;d=1.+h-x;t=np.sqrt(p*(p*d-y*y))
 return a/np.sqrt(p),(p*b-y*a)/t,p*c/t

class Local:
 def __init__(self,D,E,Q,F,N,ids,field):
  from scipy.sparse.linalg import splu
  self.E=E[:,ids]
  self.M=Q(ids)
  self.W,self.d=focus_rows(F,N,field)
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
  self.g=np.r_[np.zeros(n-p),area_row(D,F,N,field)]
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

def train(D,grid,data):
 refs=make_frame(data[-1])
 splines=target_map(D,refs)
 T=velocity(D,80,D.f.sites)
 N=graph_basis(D,grid)
 m=len(D.N.v);w=len(D.N.phi)
 ids=np.arange(m*w)
 n=len(ids)
 def symmetric(Z):
  z=Z.reshape(3,m,-1)
  other=z[:,:,::-1]*np.array([1.,1.,-1.])[:,None,None]
  return .5*(z+other).reshape(3,n)
 blocks=[]
 for i,F in enumerate(data):
  field=normal_field(D,F)
  E,Q,apply=system(D,T,F,refs,N,splines,field)
  K=Local(D,E,Q,F,N,ids,field)
  blocks.append(K)
  report('BASIS',block=i,rows=n,controls=K.M.shape[1],focal=K.regions,memory=memory(),elapsed=time.monotonic()-start)
  del E,Q,apply,field
 p,q=[z[0].shape[1]-2 for z in T]
 del T,N
 A=np.array([B.E for B in blocks])
 B=np.broadcast_to(symmetric(A.mean(axis=0)),A.shape).copy()
 U=A*0.;V=B*0.
 best=np.inf;goal=70.
 for it in range(320):
  center=symmetric((B-V).mean(axis=0))
  peak=0.;viol=0.;coefs=[]
  for i,L in enumerate(blocks):
   x,Y,g=L.project(A[i]-U[i])
   coefs.append(x)
   peak=max(peak,float(norm(Y-center).max()))
   viol=max(viol,-g)
   H=1.58*Y-.58*A[i]+U[i]
   T=1.58*center-.58*B[i]+V[i]
   # Graph of the common center and independent affine maps.
   # Equal weights at each contact give a two-sided spectral prox.
   E=prox(H-T,goal)
   A[i]=.5*(H+T+E)
   B[i]=.5*(H+T-E)
   U[i]=H-A[i];V[i]=T-B[i]
  merit=peak+viol
  if merit<best:
   best=merit;win=np.asarray(coefs);common=center.copy();at=it
  if it==0 or it%10==9:
   report('ITER',iteration=it,peak=peak,focal=viol/.012,goal=goal,best=best,at=at,
          memory=memory(),elapsed=time.monotonic()-start)
   goal=max(42.,min(83.,best-(6. if it<90 else 3. if it<225 else 1.5)))
 win[-1]=symmetric_end(win[-1],p,q)
 C=common.reshape(3,m,-1)
 z=C[:,-1:].copy()
 z[0]=z[0].mean();z[1:]=0.
 return win,np.concatenate([C,z],axis=1),np.r_[D.N.v,1.],D.N.phi

def input_poses(setup,grid,plan,x,which,n,az,coeff=None):
 scales=[];data=[]
 for k,z,F,D,V,dr,da in compute(setup,grid,plan,x,n,az,2):
  if k not in which:continue
  if coeff is None:
   Y=F*np.exp(z)[None,:,None,None]
   ell,T=scalar(Y,dr,da,23.06099610645241)
   scales.append(np.r_[z,ell])
  else:
   s=coeff[which.index(k)]
   Y=F*np.exp(s[:3])[None,:,None,None]
   T=Y+s[3]*profile(Y)
   data.append(T)
 if coeff is None:return np.array(scales)
 return D,data

def audit(D,grid,data,which,weights,levels):
 from scipy.interpolate import RectBivariateSpline
 x,c,r,s=weights
 G=make_frame(data[-1])
 C=np.asarray([RectBivariateSpline(r,s,z)(D.N.v,D.N.phi) for z in c])
 target=recenter(G,C)
 splines=target_map(D,target)
 T=velocity(D,80,D.f.sites);N=graph_basis(D,grid)
 results=[]
 for k,Y,coeff in zip(which,data,x):
  rows=[]
  for a in levels:
   rows.append(inspect(D,T,N,coeff,Y,splines,k,a,a==1.))
  results.append(rows)
 results=np.asarray(results,dtype='<f8')
 report('RETEST',levels=levels,phases=len(which),peak=results[:,:,0].max(axis=0).tolist(),
        height=results[:,:,1].max(axis=0).tolist(),support=results[:,:,2].min(axis=0).tolist(),
        margins=results[:,:,3].min(axis=0).tolist(),sha=hashlib.sha256(results.tobytes()).hexdigest(),
        memory=memory(),elapsed=time.monotonic()-start)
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
 params=input_poses(setup,old,plan,x,which,6,960)
 report('SCALE',axes=float(abs(params[:,:3]).max()),area=float(abs(params[:,3]).max()),elapsed=time.monotonic()-start)
 D,data=input_poses(setup,old,plan,x,which,4,480,params)
 weights=train(D,old,data)
 path=Path('normal-interior.npz')
 np.savez(path,controls=weights[0],center=weights[1],v=weights[2],phi=weights[3],params=params,which=which)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),shape=weights[0].shape)
 audit(D,old,data,which,weights,[0.,.5,1.])
 del D,data
 D,data=input_poses(setup,old,plan,x,which,6,960,params)
 audit(D,old,data,which,weights,[0.,.5,1.])
if __name__=='__main__':main()