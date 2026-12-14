"""Explore the infinitesimal strain after arbitrary normal values
and a globally represented tangent field at physical times. The
normal values do not yet constitute a regular normal graph.
"""
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as static
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor)
from scipy.interpolate import BSpline

def interval(v,sites,left,right):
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
 return [sp.csr_matrix(C(v,j)) for j in (0,1)]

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

def best_normal(E,K):
 # In the plane transverse to trace the best value is either
 # at zero trace or the root of the derivative on one side.
 q=np.hypot(K[1],K[2]);t=K[0]
 safe=np.maximum(q,1.e-30)
 x=(K[1]*E[1]+K[2]*E[2])/safe
 y=abs(K[1]*E[2]-K[2]*E[1])/safe
 u=-E[0]/np.where(t==0.,1.e-30,t)
 w=-t*np.sign(E[0]-t*x/safe)*y/np.sqrt(np.maximum(q*q-t*t,1.e-30))
 w=(w-x)/safe
 w=np.where(q>abs(t),w,u)
 w=np.where(np.sum(K*K,axis=0)>0.,w,0.)
 # The two endpoints and zero suffice even when the smooth
 # candidate falls outside its assumed side of zero trace.
 for a in (u,0.):
  w=np.where(norm(E+a*K)<norm(E+w*K),a,w)
 return w,norm(E+w*K)

def project_fit(E,K,A,i,shape,cycles):
 import scipy.sparse.linalg as sla
 mag=np.sqrt(np.sum(K*K,axis=0))
 n=K/np.maximum(mag,1.e-24)
 def proj(z):return z-n*(n*z).sum(axis=0)
 H=sum(B.multiply(t[:,None]) for B,t in zip(A,n))
 J=sp.vstack([B-H.multiply(t[:,None]) for B,t in zip(A,n)],format='csr')
 T=sp.vstack(A,format='csr')
 col=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel())
 assert col.min()>0.
 J=(J@sp.diags(1./col)).tocsr()
 JT=J.T.tocsr()
 M=(JT@J+sp.eye(len(col))*1.e-10).tocsc()
 solve=sla.splu(M)
 del H,M
 zero=np.zeros(len(col));chosen=zero.copy();best=float(norm(E).max())
 w,measure=best_normal(E,K)
 baseline=best=float(measure.max())
 d=best*.45
 a=E*0.;u=a.copy();dual=0.;gap=0.;amp=float(abs(w).max())
 for j in range(cycles):
  x=solve.solve(JT@(a-u-E).ravel())/col
  raw=E+(T@x).reshape(E.shape)
  fit=proj(raw)+n*np.sum(n*(a-u),axis=0)
  relaxed=1.65*fit-.65*a
  a=prox(relaxed+u,d)
  u+=relaxed-a
  if j in (0,1,3,7) or (j+1)%8==0 or j==cycles-1:
   w,measure=best_normal(raw,K)
   if float(measure.max())<best:
    best=float(measure.max());chosen=x;gap=j+1;amp=float(abs(w).max())
   # A near stress for the sampled linear system only.
   v=proj(u)
   v-=(J@solve.solve(JT@v.ravel())).reshape(E.shape)
   mass=float(np.maximum(abs(v[0]),np.hypot(v[1],v[2])).sum())
   if mass>1.e-14:
    v=proj(v)/mass
    work=float((v*E).sum())-2000.*float(abs(T.T@v.ravel()).sum())
    dual=max(dual,work)
   if (j+1)%16==0:d=.5*(best+dual)
 report('SEARCH',time=i*.5,original=float(norm(E).max()),normal=baseline,peak=best,
        dual=dual,cap=2000.,iteration=gap,normal_size=amp,tangent_size=float(abs(chosen).max()),
        rows=J.shape[0],cols=J.shape[1],memory=memory(),elapsed=time.monotonic()-start)
 return chosen

def run(setup,grid,plan,x,n,az,steps,values=None):
 D=Domain(setup,setup.sites,az,n)
 G=basis(D,grid,False)
 target=static.freeze(D,grid,plan,x,80.)
 T=velocity(D,96)
 result=[]
 for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
  if i not in steps:continue
  E,K,B=system(D,T,F,target)
  if values is None:
   h=project_fit(E,K,B,i,G.shape,96)
   result.append(h)
  else:
   h=values[steps.index(i)]
   raw=E+np.array([A@h for A in B])
   w,z=best_normal(raw,K)
   v,j=np.unravel_index(np.argmax(z),G.shape)
   v0,j0=np.unravel_index(np.argmax(norm(E)),G.shape)
   report('AUDIT',time=i*.5,original=float(norm(E).max()),peak=float(z.max()),
          normal=float(best_normal(E,K)[1].max()),size=float(abs(w).max()),
          location=[float(D.N.v[v]),float(D.N.phi[j])],origin=[float(D.N.v[v0]),float(D.N.phi[j0])],
          rms=float(np.mean(z*z)**.5),memory=memory(),elapsed=time.monotonic()-start)
   result.append(z.max())
  del E,K,B
 return np.asarray(result)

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
 steps=[0,7,24,54,61,70,75,88,106,120,142]
 static.get_center=static.compile_kernel()
 X=run(setup,old,plan,x,3,240,steps)
 path=Path('tangent-controls.npz')
 np.savez(path,controls=X,steps=steps)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),shape=X.shape)
 peaks=run(setup,old,plan,x,4,480,steps,X)
 report('SUMMARY',highest=float(peaks.max()),sha256=hashlib.sha256(peaks.astype('<f8').tobytes()).hexdigest())
if __name__=='__main__':main()