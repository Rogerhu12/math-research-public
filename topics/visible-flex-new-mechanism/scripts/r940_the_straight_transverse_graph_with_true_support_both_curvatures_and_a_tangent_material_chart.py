"""Fit the affine transverse scalar and a material chart, enforcing
near-active curvature eigenvectors. Reevaluate the two actual
principal curvatures and global support on independent grids.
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

def velocity(D,angle):
 v=D.N.v;phi=D.N.phi
 T=[]
 for k in (0,1):
  R=interval(v,D.f.sites,'odd' if k==0 else 'even','pole')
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

def system(D,T,F,target,Ht):
 _,X,Y,P,Q,S=F
 a,b,c=target
 L=D.N.L;W=D.lam
 U,H=whiten(F,target)
 A=dot(U,U);C=dot(H,H)
 residual=np.stack([.5*(A+C)-1.,.5*(A-C),dot(U,H)]).reshape(3,-1)*1.e6
 N=np.cross(U,H,axis=0);N=N/np.sqrt(dot(N,N))
 p=dot(N,P);q=dot(N,Q);s=dot(N,S)
 l=a*a*p;m=a*(b*p+c*q);r=b*b*p+2.*b*c*q+c*c*s
 normal=np.stack([-l-r,r-l,-2.*m]).reshape(3,-1)
 M=[[],[],[]]
 for field,z in enumerate(T):
  cols=[[],[],[]]
  J=[(L*P,L*Q),(X,0.),(0.,(L/W)*X)] if field==0 else [(W*Q,W*S),((W/L)*Y,0.),(0.,Y)]
  for G,B in J:
   u=a*G;w=b*G+c*B
   i=dot(U,u);k=dot(H,w)
   for col,E in zip(cols,(i+k,i-k,dot(U,w)+dot(H,u))):col.append(E)
  for j,C in zip(M,cols):
   j.append(sum(g.multiply(w.ravel()[:,None]) for g,w in zip(z,C)).tocsr())
 rows=[sp.hstack((p[:,:-2],q[:,:-2],p[:,-2:]+q[:,-2:]),format='csr') for p,q in M]
 # True derivative columns of Z = X + u L X.
 D0,D1,D2=stretch(F[0]),stretch(F[1]),stretch(F[2])
 cols=[[],[],[]]
 for G,J in ((D1,D2),(D0,0.),(0.,D0)):
  u=a*G;w=b*G+c*J
  i=dot(U,u);k=dot(H,w)
  for col,entry in zip(cols,(i+k,i-k,dot(U,w)+dot(H,u))):col.append(entry)
 return residual,[sp.hstack([B,sum(g.multiply(w.ravel()[:,None]) for g,w in zip(Ht,col))],format='csr') for B,col in zip(rows,cols)]

def norm(E):return abs(E[0])+np.hypot(E[1],E[2])
def prox(E,d):
 a,b=abs(E[0]),np.hypot(E[1],E[2])
 m=a+b>d
 x=np.clip(.5*(a+d-b),0.,d)
 y=(d-x)/np.maximum(b,1.e-30)
 return np.array([np.where(m,np.sign(E[0])*x,E[0]),np.where(m,E[1]*y,E[1]),np.where(m,E[2]*y,E[2])])


def graph_basis(D,grid):
 R=interval(D.N.v,grid['knots'],'even','pole',(0,1,2))
 angle=60
 A=interval(D.N.phi,np.linspace(0.,np.pi/2.,angle+1),'even','even',(0,1,2))
 u=np.clip((D.N.v-.53)/.33,0.,1.)
 h=[u**3*(10.+u*(-15.+6.*u)),30.*u*u*(1.-u)**2/.33,60.*u*(1.-u)*(1.-2.*u)/.33**2]
 p=D.N.L;w=D.lam[:,:1]
 assert w.shape==(len(D.N.v),1)
 result=[]
 for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  c=np.ones_like(w)/p**i/w**j
  B=sp.kron(R[i].multiply(c),A[j],format='csr')
  v=h[i] if not j else u*0.
  extra=np.repeat(v*c.ravel(),len(D.N.phi))
  result.append(sp.hstack([B,sp.csr_matrix(extra[:,None])],format='csr'))
 return result



b0=.298686
def stretch(x):
 return x*np.array([1.,1.,.0491648])[:,None,None]

def focus_rows(F,N):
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
  r,t=np.where(radius<.956e-1)
  if not len(r):continue
  angle=.5*np.arctan2(d[r,t],k[r,t])+(np.pi/2. if side<0 else 0.)
  y=z[r,t]*np.sin(angle)
  x=np.cos(angle)/np.sqrt(a[r,t])-b[r,t]/a[r,t]*y
  V=x*X[:,r,t]+y*Y[:,r,t]
  A=x*x*P[:,r,t]+2.*x*y*Q[:,r,t]+y*y*S[:,r,t]
  L=np.array([1.,1.,.0491648])[:,None]
  M=U[:,r,t];R=L*Z[:,r,t]
  X0=X[:,r,t];Y0=Y[:,r,t]
  g=dot(A,X0);l=dot(A,Y0)
  w=(g*c[r,t]-l*b[r,t])/det[r,t];v=(l*a[r,t]-g*b[r,t])/det[r,t]
  j=-side*b0
  scalar=2.*dot(V,L*V)+j*dot(M,L*(A-X0*w-Y0*v))
  grad=2.*dot(V,R)+2.*j*dot(M,L*V)
  p=j*dot(M,R)
  cols=[scalar,grad*x-p*w,grad*y-p*v,p*x*x,2.*p*x*y,p*y*y]
  ids=r*det.shape[1]+t
  rows.append(sum(A[ids].multiply(C[:,None]) for A,C in zip(N,cols)))
  rhs.append(1.e6*radius[r,t]-80.)
 if not rows:return sp.csr_matrix((0,N[0].shape[1])),np.empty(0)
 return sp.vstack(rows,format='csr'),np.concatenate(rhs)

def optimize(E,A,N,F,i):
 from scipy.sparse.linalg import splu
 Q=sp.vstack(A,format='csr')
 m=Q.shape[1];p=N[0].shape[1]
 W,d=focus_rows(F,N)
 W=W*.004;d=d*.004
 reg=W.T@W
 for j,t in enumerate((.012,.0011,.0011,.00006,.00006,.00006)):
  reg=reg+t*t*(N[j].T@N[j])
 H=(Q.T@Q+sp.block_diag([sp.csr_matrix((m-p,m-p)),reg],format='csr')).tocsc()
 D=sp.diags(1./np.sqrt(H.diagonal()))
 solve=splu((D@H@D+sp.eye(m)*1.e-9).tocsc())
 del H,reg
 start_peak=float(norm(E).max())
 best=1.e20;keep=np.zeros(m)
 a=E.copy();u=a*0.
 r=d.copy();v=r*0.
 limit=.87*start_peak
 for j in range(92):
  b=Q.T@(a-u-E).ravel()
  b[-p:]+=W.T@(r-v-d)
  x=D@solve.solve(D@b)
  fit=E+(Q@x).reshape(E.shape)
  g=d+W@x[-p:]
  peak=float(norm(fit).max())
  score=peak+max(0.,-g.min(initial=0.))
  if score<best:
   best=score;keep=x;chosen=j;metric=peak
  z=1.65*fit-.65*a+u
  a=prox(z,limit)
  u=z-a
  y=1.65*g-.65*r+v
  r=np.maximum(0.,y);v=y-r
  if (j+1)%16==0:limit=.965*metric
 report('FIT',time=.5*i,before=start_peak,peak=metric,score=best,step=chosen,
        scalar=float(abs(N[0]@keep[-p:]).max()),tangent=float(abs(keep[:-p]).max()),
        rows=Q.shape[0],cols=m,focus=W.shape[0],memory=memory(),elapsed=time.monotonic()-start)
 return keep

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


def inspect(D,T,N,coeff,F,spline,i,scale,detail=False):
 n=N[0].shape[1]
 C=scale*coeff
 P=transport(D,T,C[:-n],spline)
 Z,X,Y,J,K,H=F
 w,u,v,t,r,z=[(M@C[-n:]).reshape(X.shape[1:])*1.e-6 for M in N]
 # All three world components, all two jets, exact graph formula.
 Q=Z+stretch(w*Z)
 U=X+stretch(w*X+u*Z)
 V=Y+stretch(w*Y+v*Z)
 a=dot(U,U);b=dot(U,V);c=dot(V,V)
 G=(a,b,c)
 m=np.cross(U,V,axis=0)/np.sqrt(a*c-b*b)
 m*=np.sign(np.mean(dot(m,stretch(Q))))
 B=np.stack([dot(m,J+stretch(w*J+2.*u*X+t*Z)),
             dot(m,K+stretch(w*K+v*X+u*Y+r*Z)),
             dot(m,H+stretch(w*H+2.*v*Y+z*Z))])
 err=sym_frame(P,G);err[0]-=1.
 peak=norm(err)*1.e6
 margin=1.-b0*norm(sym_frame(G,B))
 support=dot(m,stretch(Q-b0*m))
 score=float(peak.max())
 size=abs(w)*np.sqrt(dot(stretch(Z),stretch(Z)))
 if detail:
  j,k=np.unravel_index(peak.argmax(),peak.shape)
  f,h=np.unravel_index(margin.argmin(),margin.shape)
  report('AUDIT',time=.5*i,scale=scale,peak=score,location=[float(D.N.v[j]),float(D.N.phi[k])],
         size=float(size.max()),support=float(support.min()),margin=float(margin.min()),
         count=int((margin<0.).sum()),focus=[float(D.N.v[f]),float(D.N.phi[h])],
         memory=memory(),elapsed=time.monotonic()-start)
 return score,float(size.max()),float(support.min()),float(margin.min())

def run(setup,grid,plan,x,n,az,steps,values=None):
 D=Domain(setup,setup.sites,az,n)
 G=basis(D,grid,False)
 target=static.freeze(D,grid,plan,x,80.)
 splines=target_map(D,target)
 T=velocity(D,80);N=graph_basis(D,grid)
 out=[]
 for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
  if i not in steps:continue
  if values is None:
   E,B=system(D,T,F,target,N)
   h=optimize(E,B,N,F,i)
   out.append(h)
   del E,B
   inspect(D,T,N,h,F,splines,i,1.,True)
  else:
   h=values[steps.index(i)]
   scores=[]
   for alpha in (0.,.125,.25,.5,.75,1.):
    v=inspect(D,T,N,h,F,splines,i,alpha,alpha in (0.,1.))
    scores.append(v)
   report('RETEST',time=.5*i,peaks=[v[0] for v in scores],sizes=[v[1] for v in scores],
          support=[v[2] for v in scores],margins=[v[3] for v in scores],elapsed=time.monotonic()-start)
   out.append(scores)
 return np.asarray(out)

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
 steps=[0,54,75,142]
 static.get_center=static.compile_kernel()
 X=run(setup,old,plan,x,4,720,steps)
 path=Path('transverse-controls.npz')
 np.savez(path,controls=X,steps=steps)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),shape=X.shape)
 peaks=run(setup,old,plan,x,6,960,steps,X)
 report('SUMMARY',highest=float(peaks[:,-1,0].max()),sha256=hashlib.sha256(peaks.astype('<f8').tobytes()).hexdigest())
if __name__=='__main__':main()