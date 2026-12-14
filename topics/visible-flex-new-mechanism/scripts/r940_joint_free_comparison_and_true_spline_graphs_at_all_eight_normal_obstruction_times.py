"""At the four obstruction times and their exchanged copies, fit
four regular graph heights and all inverse maps jointly with one
comparison tensor. Use a shared symmetric material center.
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

def system(D,T,F,target):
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
 return residual,normal,[sp.hstack((p[:,:-2],q[:,:-2],p[:,-2:]+q[:,-2:]),format='csr') for p,q in M]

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


def block(E,K,T,N,i,mu):
 from scipy.sparse.linalg import splu
 Q=sp.vstack([sp.hstack([A,N[0].multiply(t[:,None])]) for A,t in zip(T,K)],format='csr')
 m=Q.shape[1];p=N[0].shape[1]
 reg=0.
 for j,t in enumerate((.038,.004,.004,.00017,.00017,.00017)):
  reg=reg+t*t*(N[j].T@N[j])
 H=(Q.T@Q+sp.block_diag([sp.csr_matrix((m-p,m-p)),mu*reg],format='csr')).tocsc()
 D=sp.diags(1./np.sqrt(H.diagonal()))
 solve=splu((D@H@D+sp.eye(m)*1.e-8).tocsc())
 del H,reg
 def step(b):
  x=D@solve.solve(D@(Q.T@b.ravel()))
  return x,E+(Q@x).reshape(E.shape)
 report('FACTOR',time=.5*i,nonzero=Q.nnz,size=m,memory=memory(),elapsed=time.monotonic()-start)
 return step

def joint(E,operators,shape,N,cycles,goal):
 m,q=shape
 def mirror(v):
  y=v.reshape(3,m,q)[:,:,::-1].copy()
  y[2]*=-1.
  return .5*(v+y.reshape(3,-1))
 def projection(Y,d):
  a,b=abs(Y[:,0]),np.hypot(Y[:,1],Y[:,2])
  mask=a+b>d
  x=np.clip(.5*(a+d-b),0.,d)
  y=(d-x)/np.maximum(b,1.e-30)
  r=Y.copy()
  r[:,0]=np.where(mask,np.sign(Y[:,0])*x,Y[:,0])
  r[:,1:]*=np.where(mask,y,1.)[:,None]
  return r
 def value(Y):return float((abs(Y[:,0])+np.hypot(Y[:,1],Y[:,2])).max())
 c=mirror(E.mean(axis=0));a=E.copy();u=E*0.
 best=1.e9
 for k in range(cycles+1):
  if not k:
   true=E
   w=E
   d=value(w)
  else:
   X,Y=zip(*(op(z) for op,z in zip(operators,a-u-E)))
   true=np.asarray(Y)
   w=1.6*true-.6*a+u
  # Projection on one symmetric center and eight measured
  # ranges. The four extra times are the exchanged images.
  for it in range(24 if not k else 4):
   r=projection(w-c[None],d)
   c=mirror((w-r).mean(axis=0))
   if not k:d=.97*value(w-c)
  a=projection(w-c[None],d)+c[None]
  u=w-a
  peak=value(true-c)
  if not k:
   report('BASE',peak=peak,mean=float(abs(c).max()))
   d=goal
  elif peak<best:
   best=peak;coef=np.asarray(X);center=c.copy();at=k
  if k and (k%12==0 or k==cycles):
   p=N[0].shape[1]
   report('ITER',iteration=k,d=d,peak=peak,best=best,at=at,center=float(abs(center).max()),
          size=float(abs(N[0]@coef[:,-p:].T).max()),memory=memory(),elapsed=time.monotonic()-start)
   d=max(goal,.86*best)
 return coef,center.reshape(3,m,q)

def corrected_metric(target,center):
 # Columns of the physical coordinate vectors in the old
 # common Cholesky frame are (1/a,0) and (-b/ac,1/c).
 a,b,c=target
 p,q,r=center*1.e-6
 f=1.+p+q;g=r;h=1.+p-q
 U=f/a**2;V=(g-b*f/a)/(a*c);S=(h-2.*b*g/a+(b/a)**2*f)/c**2
 z=np.sqrt(U/(U*S-V**2))
 return 1./np.sqrt(U),-z*V/U,z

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
 _,U,V,J,K,H=F
 a=dot(U,U);b=dot(U,V);c=dot(V,V)
 G=np.stack((a,b,c))
 det=a*c-b*b
 normal=np.cross(U,V,axis=0)/np.sqrt(det)
 B=np.stack([dot(normal,X) for X in (J,K,H)])
 p,q,s=B
 third=np.stack([p*p*c-2.*p*q*b+q*q*a,
                 p*q*c-(p*s+q*q)*b+s*q*a,
                 q*q*c-2.*q*s*b+s*s*a])/det
 w,u,v,t,r,z=[(M@C[-n:]).reshape(a.shape)*1.e-6 for M in N]
 g=(u*c-v*b)/det;l=(v*a-u*b)/det
 slope=np.sqrt(g*u+l*v)
 Y=G-2.*w*B+w*w*third+np.stack([u*u,u*v,v*v])
 error=sym_frame(P,Y);error[0]-=1.
 peak=norm(error)*1.e6
 # The leading focal terms of the sufficient convex bound.
 # The old third derivative term still needs the additional
 # product 0.304 |w| |dw| Lambda.
 grad=g*U+l*V
 W=np.stack([t-dot(grad,J),r-dot(grad,K),z-dot(grad,H)])
 z=sym_frame(G,G-2.*w*B)
 S=sym_frame(G,.29869*(B-w*third+W))
 state=[]
 for val in (z-S,z+S):
  state.append(val[0]-np.hypot(val[1],val[2])-.534*slope**2)
 margin=np.minimum(*state)
 score=float(peak.max())
 if detail:
  j,k=np.unravel_index(peak.argmax(),peak.shape)
  f,h=np.unravel_index(margin.argmin(),margin.shape)
  report('AUDIT',time=.5*i,scale=scale,peak=score,location=[float(D.N.v[j]),float(D.N.phi[k])],
         size=float(abs(w).max()),slope=float(slope.max()),margin=float(margin.min()),
         count=int((margin<0.).sum()),focus=[float(D.N.v[f]),float(D.N.phi[h])],
         budget=float(np.min(margin/np.maximum(.304*abs(w)*slope,1.e-30))),
         memory=memory(),elapsed=time.monotonic()-start)
 return score,float(abs(w).max()),float(slope.max()),float(margin.min())


def run(setup,grid,plan,x,n,az,steps,values=None):
 from scipy.interpolate import RectBivariateSpline
 D=Domain(setup,setup.sites,az,n)
 G=basis(D,grid,False)
 target=static.freeze(D,grid,plan,x,80.)
 T=velocity(D,80)
 N=graph_basis(D,grid)
 if values is None:
  ops=[];res=[]
  for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
   if i not in steps:continue
   E,K,B=system(D,T,F,target)
   res.append(E)
   ops.append(block(E,K,B,N,i,.35))
   del E,K,B
  fit,z=joint(np.asarray(res),ops,G.shape,N,84,30.)
  X=(fit,z,D.N.v,D.N.phi)
  del ops,res
 else:
  fit,Z,r,p=values
  z=np.array([RectBivariateSpline(r,p,Q,s=0.)(D.N.v,D.N.phi) for Q in Z])
  X=values
 maps=[target_map(D,corrected_metric(target,alpha*z)) for alpha in (.25,.5,.75,1.)]
 out=[]
 for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
  if i not in steps:continue
  h=fit[steps.index(i)]
  scores=[]
  for j,splines in enumerate(maps):
   alpha=.25*(j+1.)
   scores.append(inspect(D,T,N,h,F,splines,i,alpha,j==3))
  report('RETEST',time=.5*i,az=az,peaks=[v[0] for v in scores],preliminary=[v[3] for v in scores])
  out.append(scores)
 return X,np.asarray(out)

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
 steps=[0,2,46,72]
 static.get_center=static.compile_kernel()
 X,coarse=run(setup,old,plan,x,3,480,steps)
 path=Path('shared-graphs.npz')
 np.savez(path,controls=X[0],center=X[1],r=X[2],p=X[3],steps=steps)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),shape=X[0].shape)
 _,peaks=run(setup,old,plan,x,5,720,steps,X)
 report('SUMMARY',highest=float(peaks[:,-1,0].max()),sha256=hashlib.sha256(peaks.astype('<f8').tobytes()).hexdigest())
if __name__=='__main__':main()