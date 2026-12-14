"""Non-affine ambient fields acting on the physical 40-span motion.
Fit equivariant cubics and a free metric at every link. Use the
same material axes throughout. Numerical study only.
"""
import ctypes,subprocess
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import linprog
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,corrected,
 symmetric,dot,factor,lift,cross,basis,pack)
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import witness
from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import code

def kernel():
 body=code.replace('v[4]=z.y;threshold=high;', 'v[4]=z.y;')
 body+=r"""
extern "C" void place(int size,int poses,const double* w,const double* p,F* f){
 for(int i=0;i<size;i++){
  for(int j=0;j<poses;j++){
   double a=0.,b=0.,c=0.;
   for(int k=0;k<3;k++){
    const double* row=p+j*12+4*k;
    double q=row[0],r=0.,s=0.;
    for(int l=0;l<3;l++){
     double g=row[l+1]*w[6+l];
     q+=g*w[6+l];r+=g*w[l];s+=g*w[3+l];
    }
    double u=w[k]+1.e-6*(q*w[k]+2.*r*w[6+k]);
    double v=w[3+k]+1.e-6*(q*w[3+k]+2.*s*w[6+k]);
    a+=u*u;b+=u*v;c+=v*v;
   }
   *(f++)={.5e6*(a+c-2.),.5e6*(a-c),1.e6*b};
   w+=9;
  }
 }
}
"""
 Path('ambient-cubic.cpp').write_text(body)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','ambient-cubic.cpp','-o','ambient-cubic.so'],check=True)
 lib=ctypes.CDLL('./ambient-cubic.so')
 v=ctypes.c_void_p
 lib.place.argtypes=[ctypes.c_int,ctypes.c_int,v,v,v]
 lib.place.restype=None
 lib.score.argtypes=[v,ctypes.c_int,ctypes.c_int,ctypes.c_double,v]
 lib.score.restype=None
 return lib

def gather(setup,old,plan,x,lo,end,az,n,steps):
 D=Domain(setup,setup.sites[lo:end+1],az,n)
 G=basis(D,old,False)
 m,t=G.shape;h=t//2+1;r=71*steps+1
 W=np.empty((m,h,2*r,3,3))
 for i,(k,y,F,Z) in enumerate(corrected(D,G,plan,x,steps)):
  assert i==round((k+y)*steps)
  a,b=whiten(F,G.mult)
  W[:,:,i,2]=F[0,:,:,:h].transpose(1,2,0)
  W[:,:,i+r,2]=F[0,:,:,::-1][:,:,:h].transpose(1,2,0)
  W[:,:,i,0]=a[:,:,:h].transpose(1,2,0)
  W[:,:,i,1]=b[:,:,:h].transpose(1,2,0)
  W[:,:,i+r,0]=a[:,:,::-1][:,:,:h].transpose(1,2,0)
  W[:,:,i+r,1]=-b[:,:,::-1][:,:,:h].transpose(1,2,0)
 assert i+1==r
 return W.reshape(m*h,2*r,3,3),D.N.v.copy(),D.N.phi[:h].copy()

def segment(z,steps):
 p=z%(71*steps+1)
 u=p//steps
 t=(p%steps)/steps
 return u,t

def scan(W,v,phi,lamb,steps,cut,rays=0):
 m,n=W.shape[:2]
 a,t=segment(np.arange(n),steps)
 scales=(1.-t[:,None])*lamb[a]+t[:,None]*lamb[np.minimum(a+1,71)]
 forms=np.empty((m,n,3));score=np.zeros((m,5))
 def run(i):
  j=min(m-i,450)
  lib.place(j,n,W[i].ctypes.data,scales.ctypes.data,forms[i].ctypes.data)
  lib.score(forms[i].ctypes.data,j,n,cut,score[i].ctypes.data)
 list(pool.map(run,range(0,m,450)))
 ii=int(np.argmax(score[:,2]))
 peak=float(score[ii,2]);where=[float(v[ii//len(phi)]),float(phi[ii%len(phi)])]
 if not rays or not peak:return peak,where,None
 ids=np.flatnonzero(score[:,2]>cut)
 ids=ids[np.argsort(-score[ids,2])[:rays]]
 value,clock,direction,gamma=witness(forms[ids],score[ids])
 theta=.5*np.arctan2(direction[:,:,1],direction[:,:,0])
 V=W[ids[:,None],clock]
 dx=np.cos(theta)[:,:,None]*V[:,:,0]+np.sin(theta)[:,:,None]*V[:,:,1]
 p=V[:,:,2]
 A=scales[clock].reshape(len(ids),4,3,4)
 # Physical differential of x_r (a_r + sum b_rk x_k^2).
 jac=np.concatenate([dx[:,:,:,None],dx[:,:,:,None]*p[:,:,None,:]**2+2.*p[:,:,:,None]*(p*dx)[:,:,None,:]],axis=-1)
 Y=dx+np.sum(A*jac,axis=-1)*1.e-6
 grad=(gamma[:,:,None,None]*Y[:,:,:,None]*jac).reshape(len(ids),4,12)
 index,tau=segment(clock,steps)
 target=np.zeros((len(ids),72,12))
 for u,w in ((index,1.-tau),(np.minimum(index+1,71),tau)):
  np.add.at(target,(np.arange(len(ids))[:,None],u),grad*w[:,:,None])
 T=target.reshape(len(ids),-1)
 intercept=value*1.e6-T@lamb.ravel()
 return peak,where,(sp.csr_matrix(T),intercept)

def fit(groups,lamb,step):
 M=sp.vstack([v[0] for v in groups],format='csr')
 m,h=M.shape
 b=-np.concatenate([v[1] for v in groups])
 I=sp.eye(h,format='csr');O=sp.csr_matrix((h,1))
 A=sp.vstack([sp.hstack([M,-np.ones((m,1)),sp.csr_matrix((m,h))]),
              sp.hstack([I,O,-I]),sp.hstack([-I,O,-I])],format='csr')
 b=np.r_[b,np.zeros(2*h)]
 # x and y exchange at the center, z row even in the exchanged axes.
 D=np.zeros((5,2*h+1))
 for k,l in enumerate([0,2,1,3]):
  D[k,h-12+k]=1.;D[k,h-8+l]=-1.
 D[-1,h-3]=1.;D[-1,h-2]=-1.
 bounds=[(max(-15.,a-step),min(15.,a+step)) for a in lamb.ravel()]+[(0.,None)]*(h+1)
 for j in range(12):bounds[j]=(0.,0.)
 obj=np.r_[np.zeros(h),1.,np.full(h,1.5e-4)]
 sol=linprog(obj,A_ub=A,b_ub=b,A_eq=D,b_eq=np.zeros(5),bounds=bounds,method='highs')
 assert sol.success,sol.message
 X=sol.x[:h].reshape(-1,12)
 X[-1,4:8]=X[-1,[0,2,1,3]]
 X[-1,10]=X[-1,9]
 return X,float(sol.x[h])

def optimize(data,x,groups,steps,levels):
 W,v,phi=data
 best=1.e6;saved=x.copy()
 for it,(cut,n,step) in enumerate(levels):
  peak,where,rows=scan(W,v,phi,x,steps,cut,n)
  if rows is None:
   if not peak:saved=x.copy()
   break
  if peak<best:saved=x.copy();best=peak
  groups.append(rows)
  x,cost=fit(groups,saved,step)
  report('ROUND',round=it,steps=steps,peak=peak,where=where,cost=cost,best=best,
         size=sum(len(b) for a,b in groups),largest=float(abs(x).max()),time=time.monotonic()-start,memory=memory())
 return saved

def ambient(F,row):
 X=F[0]
 C=row.reshape(3,4)*1.e-6
 def pair(u,v):
  return 2.*np.einsum('ij,jkl->ikl',C[:,1:],u*v)
 a=1.+C[:,0,None,None]+.5*pair(X,X)
 Y=F*a
 b=[None,pair(X,F[1]),pair(X,F[2])]
 for i in (1,2):Y[i]+=X*b[i]
 for j,(i,k) in enumerate([(1,1),(1,2),(2,2)],3):
  Y[j]+=b[i]*F[k]+b[k]*F[i]+X*(pair(X,F[j])+pair(F[i],F[k]))
 return Y

def audit(setup,old,plan,x,lamb):
 stats_best=[0.,0.,0.,0.,0.,0.,0.]
 prev=71*6+1;where=None;d=hashlib.sha256()
 for lo in range(0,102,6):
  D=Domain(setup,setup.sites[lo:lo+7],720,6)
  G=basis(D,old,False);h=361;m=G.shape[0]
  forms=np.empty((m,h,2*prev,3))
  for i,(j,t,F,Z) in enumerate(corrected(D,G,plan,x,6)):
   row=(1.-t)*lamb[j]+t*lamb[j+1]
   Y=ambient(F,row)
   forms[:,:,i],forms[:,:,i+prev]=pack(Y,G.mult)
   def norm(A):return np.sqrt(dot(A,A))
   def normal(U):
    n=cross(U[1],U[2]);return n/norm(n)
   s=stats_best
   s[1]=max(s[1],float(D.N.residual(G.X,Y,False,False,True)['focus'][0]))
   s[2]=max(s[2],float(norm(Y[0]-F[0]+Z[0]).max()))
   s[3]=max(s[3],float(norm(normal(Y)-normal(F-Z)).max()))
   s[4]=max(s[4],float(norm(Y[0]).max()))
   if i==0:
    s[5]=max(s[5],float(norm(Y[0]).max()))
    if lo==0:s[6]=float(Y[0,0,0,0]-Y[0,1,0,-1])
  assert i==prev-1
  level=np.zeros((m,h,5))
  lib.score(forms.ctypes.data,m*h,2*prev,max(56.,s[0]),level.ctypes.data)
  a,b=np.unravel_index(np.argmax(level[:,:,2]),(m,h))
  if level[a,b,2]>s[0]:
   s[0]=float(level[a,b,2]);where=[float(D.N.v[a]),float(D.N.phi[b])]
  d.update(np.asarray(s,dtype='<f8').tobytes())
  report('AUDIT',lo=lo,peaks=s,where=where,sha256=d.hexdigest(),elapsed=time.monotonic()-start,memory=memory())
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 global lib,pool
 lib=kernel();pool=ThreadPoolExecutor(max_workers=4)
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 lamb=np.zeros((72,12));groups=[]
 phases=[(240,2,2,[(62.,650,.78)]*8+[(67.,700,.55)]*4),
         (360,3,4,[(68.,630,.48)]*6+[(70.,700,.32)]*4)]
 for az,n,steps,levels in phases:
  data=gather(setup,old,plan,x,0,102,az,n,steps)
  lamb=optimize(data,lamb,groups,steps,levels)
  del data
 path=Path('ambient-cubic.npz')
 np.savez(path,x=lamb)
 report('ARCHIVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        array=hashlib.sha256(lamb.astype('<f8').tobytes()).hexdigest())
 pool.shutdown()
 audit(setup,old,plan,x,lamb)
if __name__=='__main__':main()