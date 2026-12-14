"""World-axis square scale factors on top of the 40-span trajectory.
No changes of material labels. Contact constraints use scalar prices
in physical directions, exactly linear in the three squared scales
at fixed tolerance. Numerical search and independent sampled check.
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
    double q=1.+p[3*j+k]*1.e-6;
    a+=w[k]*w[k]*q;b+=w[k]*w[3+k]*q;c+=w[3+k]*w[3+k]*q;
   }
   *(f++)={.5e6*(a+c-2.),.5e6*(a-c),1.e6*b};
   w+=6;
  }
 }
}
"""
 Path('physical-axis.cpp').write_text(body)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','physical-axis.cpp','-o','physical-axis.so'],check=True)
 lib=ctypes.CDLL('./physical-axis.so')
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
 W=np.empty((m,h,2*r,2,3))
 for i,(k,y,F,Z) in enumerate(corrected(D,G,plan,x,steps)):
  assert i==round((k+y)*steps)
  a,b=whiten(F,G.mult)
  W[:,:,i,0]=a[:,:,:h].transpose(1,2,0)
  W[:,:,i,1]=b[:,:,:h].transpose(1,2,0)
  W[:,:,i+r,0]=a[:,:,::-1][:,:,:h].transpose(1,2,0)
  W[:,:,i+r,1]=-b[:,:,::-1][:,:,:h].transpose(1,2,0)
 assert i+1==r
 return W.reshape(m*h,2*r,2,3),D.N.v.copy(),D.N.phi[:h].copy()

def segment(z,steps):
 p=z%(71*steps+1)
 u=(2*p)//steps
 t=((2*p)%steps)/steps
 return u,t

def scan(W,v,phi,lamb,steps,cut,rays=0):
 m,n=W.shape[:2]
 a,t=segment(np.arange(n),steps)
 scales=(1.-t[:,None])*lamb[a]+t[:,None]*lamb[np.minimum(a+1,142)]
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
 P=np.maximum(gamma,0.);P/=P.sum(axis=1,keepdims=True)
 Q=np.maximum(-gamma,0.);Q/=Q.sum(axis=1,keepdims=True)
 # In each group, scalar price = sum over the three axes of
 # squared components times the corresponding squared scale.
 theta=.5*np.arctan2(direction[:,:,1],direction[:,:,0])
 L=W[ids[:,None],clock]
 R=(np.cos(theta)[:,:,None]*L[:,:,0]+np.sin(theta)[:,:,None]*L[:,:,1])**2
 index,tau=segment(clock,steps)
 def row(weights):
  target=np.zeros((len(ids),143,3))
  for u,w in ((index,1.-tau),(np.minimum(index+1,142),tau)):
   np.add.at(target,(np.arange(len(ids))[:,None],u),R*(weights*w)[:,:,None])
  return target.reshape(len(ids),-1)
 A=row(P);B=row(Q)
 l=1.+lamb.ravel()*1.e-6
 up=A@l;low=B@l
 assert np.max(abs((up-low)/(up+low)-value))<1.e-10
 return peak,where,(A,B)

def fit(groups,q,limit,safe):
 # Minimize worst signed excess at the stipulated q. The
 # auxiliary absolute values keep unused positions at identity.
 z=np.vstack([a for a,b in groups]);w=np.vstack([b for a,b in groups])
 M=.5*((1.-q*1.e-6)*z-(1.+q*1.e-6)*w)
 b=-M.sum(axis=1)*1.e6
 m,h=M.shape
 # Variables: three deviations per node in ppm, epigraph, 1-norm.
 I=sp.eye(h,format='csr');O=sp.csr_matrix((h,1))
 A=sp.vstack([sp.hstack([sp.csr_matrix(M),-np.ones((m,1)),sp.csr_matrix((m,h))]),
              sp.hstack([I,O,-I]),sp.hstack([-I,O,-I])],format='csr')
 b=np.r_[b,np.zeros(2*h)]
 D=np.zeros((1,2*h+1));D[0,-h-4:-h-2]=[1.,-1.]
 bounds=[(-limit,limit)]*h+[(None,None)]+[(0.,None)]*h
 # Keep the initial and final axes fixed for the tube-safe version.
 if safe:
  for i in range(3):bounds[i]=(0.,0.)
  # 2 min >= max guarantees sigma_min^2 / sigma_max >= 1.
  con=[]
  for i in range(1,143):
   for j in range(3):
    for k in range(3):
     row=np.zeros(2*h+1);row[3*i+k]=1.;row[3*i+j]-=2.
     con.append(row)
  A=sp.vstack([A,sp.csr_matrix(np.asarray(con))],format='csr')
  b=np.r_[b,np.zeros(len(con))]
 obj=np.r_[np.zeros(h),1.,np.full(h,1.e-7)]
 sol=linprog(obj,A_ub=A,b_ub=b,A_eq=D,b_eq=[0.],bounds=bounds,method='highs')
 assert sol.success,sol.message
 return sol.x[:h].reshape(-1,3),float(sol.x[h])

def optimize(data,boot,groups,safe,steps,levels):
 W,v,phi=data
 x=boot;best=1.e6;saved=None
 for it,(cut,n) in enumerate(levels):
  peak,where,rows=scan(W,v,phi,x,steps,cut,n)
  if rows is None:break
  if peak<best:saved=x.copy();best=peak
  groups.append(rows)
  x,cost=fit(groups,74.,34.,safe)
  report('ROUND',round=it,safe=safe,steps=steps,peak=peak,where=where,cost=cost+74.,
         size=sum(len(a) for a,b in groups),largest=float(abs(x).max()),time=time.monotonic()-start,memory=memory())
 if saved is None:saved=boot
 return saved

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
 cand={j:np.zeros((143,3)) for j in (True,False)}
 groups=[]
 for az,n,steps,levels in [(240,2,2,[(61.,400)]*9),(360,3,4,[(68.,480)]*7)]:
  data=gather(setup,old,plan,x,0,102,az,n,steps)
  for safe in (False,True):
   cand[safe]=optimize(data,cand[safe],groups,safe,steps,levels)
  del data
 path=Path('axis-squares.npz')
 np.savez(path,free=cand[False],safe=cand[True])
 report('ARCHIVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest())
 candidates=[np.zeros((143,3)),cand[False],cand[True]]
 stats=[0.]*3;where=[None]*3
 d=hashlib.sha256()
 for lo in range(0,102,6):
  W,v,phi=gather(setup,old,plan,x,lo,lo+6,720,6,6)
  for i,z in enumerate(candidates):
   peak,at,_=scan(W,v,phi,z,6,max(stats[i],60.))
   if peak>stats[i]:stats[i]=peak;where[i]=at
  d.update(np.asarray(stats,dtype='<f8').tobytes())
  report('AUDIT',lo=lo,peaks=stats,where=where,sha256=d.hexdigest(),elapsed=time.monotonic()-start,memory=memory())
  del W
 pool.shutdown()
if __name__=='__main__':main()