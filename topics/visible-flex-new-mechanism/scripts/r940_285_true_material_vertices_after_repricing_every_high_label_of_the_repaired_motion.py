"""Start from the previous 143-vertex material result. Retain all
true physical images, raise the material time dimension to 285, and
test independent eighth-link times.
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



from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import kernel,blend
from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import pack

def repaired(D,G,plan,x,steps):
 from scipy.interpolate import BPoly
 s=np.asarray(D.f.sites)
 keys=s[[73,76,77,79]]
 q=lambda r: [r-.27245,1.,0.]
 r=BPoly.from_derivatives(keys,[[0.]*3,q(keys[1]),q(keys[2]),[0.]*3],extrapolate=False)
 h=np.pi/480.
 shape=BSpline.basis_element(np.arange(-2,3,dtype=float),extrapolate=False)
 direction=np.array([.294,.874,2.079])[:,None,None]
 W=[]
 for i,j in D.N.pairs:
  a=np.nan_to_num(r(D.N.v,i))[:,None]/D.N.L**i
  b=sum(np.nan_to_num(shape(D.N.phi/h-n,j)) for n in range(128,133))[None,:]/(h*D.lam)**j
  W.append((-.00000125*D.f.scale)*a*b*direction)
 W=np.array(W)
 for i,t,F,Z in corrected(D,G,plan,x,steps):
  step=max(0.,1.-abs(i+t-45.))
  if step:F=F+step*W
  yield i,t,F,Z
static.corrected=repaired

def operator(D,T,target,splines):
 a,b,c=target
 L=D.N.L;W=D.lam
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

 def assemble(indices):
  out=[]
  for k in range(3):
   mats=[]
   for group,data in zip(T,cols):
    mats.append(sum(A[indices].multiply(row[indices,None]) for A,row in zip(group,data[:,k])).tocsr())
   p,q=mats
   out.append(sp.hstack([p[:,:-2],q[:,:-2],p[:,-2:]+q[:,-2:]],format='csr'))
  return sp.vstack(out,format='csr')
 return assemble

def target_map(D,target):
 from scipy.interpolate import RectBivariateSpline
 a,b,c=target
 r=D.N.v[:,None]
 w=D.lam/(D.N.C*(1.-r))
 U=1./a**2;V=-b*U/c*w;S=(1.+(b/a)**2)/c**2*w*w
 return [RectBivariateSpline(D.N.v,D.N.phi,z,s=0.) for z in (U,V,S)]



cpp=static.code+r'''
extern "C" void reprice(double* data,int rows,int n,double* shifts){
 for(int j=0;j<rows;j++){
  const F* a=(const F*)data+j*n;
  double hi=.0001;
  for(int k=0;k<n;k++){
   hi=std::max(hi,std::abs(a[k].a)+std::sqrt(a[k].x*a[k].x+a[k].y*a[k].y));
  }
  P z={0.,0.};double lo=0.;
  if(hi>62.){
   if(feasible(a,n,62.,z))hi=62.;
   else{
    lo=62.;
    while(hi-lo>.025){
     double q=.5*(lo+hi);
     if(feasible(a,n,q,z))hi=q;
     else lo=q;
    }
   }
  }
  double u=-1.e15,v=1.e15,g=1.+hi*1.e-6,h=1.-hi*1.e-6;
  for(int k=0;k<n;k++){
   u=std::max(u,(a[k].a-hi)/g+std::hypot(z.x-a[k].x/g,z.y-a[k].y/g));
   v=std::min(v,(a[k].a+hi)/h-std::hypot(z.x-a[k].x/h,z.y-a[k].y/h));
  }
  double* r=shifts+4*j;
  r[0]=.5*(u+v);r[1]=z.x;r[2]=z.y;r[3]=hi;
 }
}
'''
def compile_price():
 import ctypes,subprocess
 Path('reprice.cpp').write_text(cpp)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','reprice.cpp','-o','reprice.so'],check=True)
 f=ctypes.CDLL('./reprice.so').reprice
 f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p];f.restype=None
 return f

def reprice(E,m,w,assemble=None,step=None):
 from concurrent.futures import ThreadPoolExecutor
 h=w//2+1
 e=E.reshape(m,w,3,285)
 score=np.zeros((m,w))
 with ThreadPoolExecutor(4) as pool:
  for lo in range(0,m,10):
   z=e[lo:lo+10]
   n=len(z)
   if step is not None:
    data=(assemble(np.arange(lo*w,(lo+n)*w))@step.T).reshape(3,n,w,285)
    z+=data.transpose(1,2,0,3)
   a=np.concatenate([z[:,:h],z[:,::-1][:,:h]],axis=-1)
   a[:,:,2,285:]*=-1.
   a=np.ascontiguousarray(a.transpose(0,1,3,2),dtype=np.float64)
   b=np.zeros((n,h,4))
   tasks=[pool.submit(price_kernel,a.ctypes.data+570*24*i,min(300,n*h-i),570,b.ctypes.data+32*i) for i in range(0,n*h,300)]
   for task in tasks:task.result()
   b[:,-1,2]=0.
   c=np.concatenate([b,b[:,-2::-1]*np.array([1.,1.,-1.,1.])],axis=1)
   z-=c[:,:,:3,None]
   score[lo:lo+n]=c[:,:,3]
 report('REPRICE',peak=float(score.max()),above=[int((score>x).sum()) for x in (68.,70.,72.,74.,76.)],elapsed=time.monotonic()-start,memory=memory())
 return score

def search(E,active,assemble,m,az,cycles=40):
 from scipy.sparse.linalg import splu
 indices=np.flatnonzero(active)
 r,j=divmod(indices,az+1)
 rev=np.searchsorted(indices,r*(az+1)+az-j)
 assert np.array_equal(rev[rev],np.arange(len(rev)))
 J=assemble(indices)
 col=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel())
 assert col.min()>0.
 J=(J@sp.diags(1./col)).tocsr()
 JT=J.T.tocsr()
 solve=splu((JT@J+sp.eye(len(col))*1.e-8).tocsc())
 p=E.shape[-1]
 R=np.ascontiguousarray(E[indices].transpose(1,0,2),dtype=np.float64).reshape(-1,p)
 report('BASIS',count=len(indices),controls=J.shape[1],rows=J.shape[0],nnz=J.nnz,memory=memory(),elapsed=time.monotonic()-start)
 def symmetry(x):
  s=x.reshape(3,-1)
  a=s[:,rev];a[2]*=-1.
  return .5*(s+a).reshape(-1)
 def prox(X,d):
  # Blocked spectral projection into the centered ball.
  Y=X.reshape(3,-1)
  out=np.empty_like(Y)
  for lo in range(0,Y.shape[1],180000):
   h=slice(lo,lo+180000)
   z=Y[:,h]
   a,b=abs(z[0]),np.hypot(z[1],z[2])
   mask=a+b>d
   x=np.clip(.5*(a+d-b),0.,d)
   y=np.where(mask,(d-x)/np.maximum(b,1.e-30),1.)
   out[0,h]=np.where(mask,np.sign(z[0])*x,z[0])
   out[1:,h]=z[1:]*y
  return out.reshape(X.shape)
 def maximum(X):
  x,y,z=X.reshape(3,-1)
  return float((abs(x)+np.hypot(y,z)).max())
 a=R.copy();u=a*0.;goal=71.5
 best=np.inf
 for k in range(cycles):
  rhs=a-u-R
  x=solve.solve(JT@rhs)
  tangent=J@x
  c=symmetry((tangent-rhs).mean(axis=1))
  del rhs
  tangent+=R
  tangent-=c[:,None]
  peak=maximum(tangent)
  if peak<best:
   chosen=x.copy();best=peak;at=k
  tangent*=1.60;tangent-=.60*a;tangent+=u
  a=prox(tangent,goal)
  u=tangent-a
  del tangent
  if k%8==7 or k==0:
   report('ITER',peak=peak,best=best,at=at,goal=goal,size=float(abs(chosen/col[:,None]).max()),
          memory=memory(),elapsed=time.monotonic()-start)
   goal=max(60.,best-2.25)
 # Fix the common material gauge by keeping the symmetric middle
 # exactly unchanged. The linearized center can absorb the shift.
 full=(chosen/col[:,None]).T
 return full-full[-1]

def gather(setup,old,plan,x):
 az=960;n=8
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,old,False)
 m,w=V.shape
 target=V.mult
 splines=target_map(D,target)
 E=np.empty((m*w,3,285),dtype=np.float32)
 for i,(_,_,F,_) in enumerate(repaired(D,V,plan,x,4)):
  X,Y=whiten(F,target)
  a=dot(X,X);c=dot(Y,Y)
  E[:,:,i]=np.stack([.5*(a+c)-1.,.5*(a-c),dot(X,Y)]).reshape(3,-1).T*1.e6
 del V,F,X,Y
 T=velocity(D,80)
 assemble=operator(D,T,target,splines)
 lower=np.load('chart-repriced.npz',allow_pickle=False)['controls']
 assert lower.shape==(143,16081)
 pos=np.zeros((285,16081));pos[::2]=.75*lower
 pos[1::2]=.5*(pos[::2][:-1]+pos[::2][1:])
 score=reprice(E,m,w,assemble,pos)
 mask=np.zeros((m,w),dtype=bool)
 mask[::4,::8]=True
 best=float(score.max())
 winner=pos.copy()
 for k in range(5):
  labels=np.where(mask,-1.,score)
  cutoff=max(np.partition(labels.ravel(),-13000)[-13000],66.)
  mask|=labels>=cutoff
  report('ACTIVE',cutoff=float(cutoff),count=int(mask.sum()),memory=memory(),elapsed=time.monotonic()-start)
  step=search(E,mask.ravel(),assemble,m,az)
  weight=[.32,.26,.20,.17,.15][k]
  pos=pos+weight*step
  score=reprice(E,m,w,assemble,weight*step)
  if score.max()<best:
   winner=pos.copy();best=float(score.max())
  report('OUTER',episode=k,weight=weight,peak=float(score.max()),best=best,memory=memory(),elapsed=time.monotonic()-start)
  digest=hashlib.sha256(np.asarray(pos,dtype='<f8').tobytes()).hexdigest()
  report('ROUND',index=k,sha256=digest)
 return winner

def polar(D,F,z,jet=None):
 L=D.N.L;W=D.lam
 if jet is None:u=uv=up=v=vv=vp=0.
 else:u,uv,up,v,vv,vp=jet
 r=D.N.v[:,None]+u
 phi=D.N.phi[None,:]+v
 q=np.clip((r-.72)/.21,0.,1.)
 f=q**3*(10.+q*(-15.+6.*q));df=30.*q*q*(1.-q)**2/.21
 a=np.exp(-z[0]*f);b=np.exp(-z[1]*f)
 c=np.cos(phi);s=np.sin(phi)
 x=a*c;y=b*s
 h2=x*x+y*y;h=np.sqrt(h2)
 vs=h+(1.-r)*df*(z[0]*x*x+z[1]*y*y)/h
 vt=-(1.-r)*(b*b-a*a)*s*c/h
 ps=df*(z[0]-z[1])*x*y/h2
 pt=a*b/h2
 du=u+(1.-r)*(1.-h)
 dp=v+np.arctan2((b-a)*s*c,a*c*c+b*s*s)
 # The complete two-jet Taylor estimate is local at the unshifted
 # material point. The composition and its Jacobian are not linearized.
 A=F[1]+F[3]*(L*du)+F[4]*(W*dp)
 B=F[2]+F[4]*(L*du)+F[5]*(W*dp)
 K=1.
 X=K*(A*(vs*(1.+uv)+vt*vv)+B*((W/L)*(ps*(1.+uv)+pt*vv)))
 Y=K*(A*((L/W)*(vs*up+vt*(1.+vp)))+B*(ps*up+pt*(1.+vp)))
 return (None,X,Y)


def audit(setup,old,plan,x,coords,steps,n,az,levels):
 from concurrent.futures import ThreadPoolExecutor
 score=kernel()
 size=71*steps+1
 peak=np.zeros(len(levels))
 at=[None]*len(levels)
 digest=hashlib.sha256()
 with ThreadPoolExecutor(4) as pool:
  for lo in range(0,102,6):
   D=Domain(setup,setup.sites[lo:lo+7],az,n)
   V=basis(D,old,False)
   m,w=V.shape;h=az//2+1
   T=velocity(D,80)
   p=T[0][0].shape[1]-2
   out=np.empty((len(levels),m,h,2*size,3),dtype=np.float64)
   for i,(j,t,F,_) in enumerate(repaired(D,V,plan,x,steps)):
    k=int(min(3,np.floor(t*4.)))
    h0=4.*t-k
    a=1.e-6*((1.-h0)*coords[4*j+k]+h0*coords[4*j+k+1])
    jet=[(A[:,:-2]@c).reshape(m,w) for group,c in zip(T,(a[:p],a[p:-2])) for A in group]
    z=np.array([-a[-2]-a[-1],-a[-2]+a[-1]])
    for k,weight in enumerate(levels):
     Y=polar(D,F,weight*z,[weight*u for u in jet]) if weight else F
     out[k,:,:,i],out[k,:,:,i+size]=pack(Y,V.mult)
   for k,q in enumerate(out):
    S=np.zeros((m,h,5))
    jobs=[pool.submit(score,q.ctypes.data+48*size*i,min(460,m*h-i),2*size,max(55.,peak[k]),S.ctypes.data+40*i) for i in range(0,m*h,460)]
    for task in jobs:task.result()
    a,b=np.unravel_index(np.argmax(S[:,:,2]),S.shape[:2])
    if S[a,b,2]>peak[k]:
     peak[k]=S[a,b,2];at[k]=[float(D.N.v[a]),float(D.N.phi[b])]
    digest.update(np.asarray(S,dtype='<f8').tobytes())
   del out,q
   if lo%24==0:report('PART',az=az,lo=lo,peak=peak.tolist(),memory=memory(),elapsed=time.monotonic()-start)
 report('AUDIT',n=n,az=az,steps=steps,levels=levels,peak=peak.tolist(),where=at,
        sha256=digest.hexdigest(),elapsed=time.monotonic()-start,memory=memory())
 return levels[int(np.argmin(peak))]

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
 global price_kernel
 price_kernel=compile_price()
 z=gather(setup,old,plan,x)
 path=Path('independent-285.npz')
 np.savez(path,controls=z)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),shape=z.shape,size=float(abs(z).max()))
 level=audit(setup,old,plan,x,z,4,8,960,[.5,.75,1.])
 audit(setup,old,plan,x,z,8,9,1200,[0.,level])
if __name__=='__main__':main()