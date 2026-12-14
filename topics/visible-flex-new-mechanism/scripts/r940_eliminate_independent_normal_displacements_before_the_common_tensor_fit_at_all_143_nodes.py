"""Eliminate pointwise normal displacements at the 143 nodes and
their exchanged copies. The unknown material tensor is free. Work in
a fixed orthonormal frame of the old middle. This run performs the
numerical search for the common tensor and active stresses.
"""
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,
 memory,err,whiten,corrected,dot,cross,basis,pack)
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import kernel
from scipy.optimize import linprog

def support(P,K):
 # Directional support of the dual unit ball intersected with
 # the plane orthogonal to 2 II. Components are half trace and
 # the two coordinates of the traceless part of a symmetric form.
 a=P[:,0];x=P[:,1:]
 t=K[:,0];b=K[:,1:]
 norm=lambda u:np.linalg.norm(u,axis=1)
 pair=lambda u,v:np.sum(u*v,axis=1)
 r=norm(b)
 z=x*t[:,None]-b*a[:,None]
 v=z*np.sign(t)[:,None]/np.maximum(norm(z)[:,None],1.e-40)
 s=-pair(v,b)/np.where(t,t,1.)
 # If the support point on the disk lies outside the strip,
 # one of the two line segments is active.
 cut=(np.abs(s)>1.)|(t==0.)
 e=b/np.maximum(r[:,None],1.e-40)
 f=np.column_stack((-e[:,1],e[:,0]))
 p=t/np.maximum(r,1.e-40)
 g=np.sqrt(np.maximum(0.,1.-p*p))
 sc=np.sign(a-p*pair(x,e))
 q=-e*(sc*p)[:,None]+f*(g*np.sign(pair(x,f)))[:,None]
 s[cut]=sc[cut];v[cut]=q[cut]
 free=(r==0.)&(t==0.)
 v[free]=x[free]/np.maximum(norm(x[free])[:,None],1.e-40)
 T=np.column_stack([s,v])
 assert np.max(abs(pair(T,K)))<1.e-7
 return T,pair(T,P)

def solve(P,K):
 u=np.zeros(3)
 old=-1.;upper=np.inf;best=None
 q=[];h=[];origin=[]
 for t in range(42):
  T,w=support(P-u,K)
  upper=min(upper,float(w.max()))
  if upper<=old+.0002:break
  idx=np.argsort(-w)[:9]
  q.extend(T[idx])
  h.extend(np.sum(T[idx]*P[idx],axis=1))
  origin.extend(idx)
  M=np.asarray(q)
  res=linprog([0.,0.,0.,1.],A_ub=np.column_stack([-M,-np.ones(len(M))]),
      b_ub=-np.asarray(h),bounds=[(-5000.,5000.)]*3+[(0.,None)],method='highs-ds',
      options={'primal_feasibility_tolerance':1.e-8,'dual_feasibility_tolerance':1.e-8})
  if not res.success:break
  u=res.x[:3];wt=-res.ineqlin.marginals
  Z=np.zeros_like(P)
  np.add.at(Z,np.asarray(origin),wt[:,None]*M)
  if np.max(abs(Z.sum(axis=0)))<1.e-6:
   old=float(np.sum(Z*P));best=Z
 if best is None:return 0.,upper,None
 return old,upper,best

def gather(setup,old,plan,x,az,n):
 D=Domain(setup,setup.sites,az,n)
 G=basis(D,old,False)
 a,b,c=G.mult
 m,t=G.shape;h=t//2+1;r=143
 H=np.empty((m,h,2*r,3));K=np.empty_like(H)
 for i,(_,_,Y,Z) in enumerate(corrected(D,G,plan,x,2)):
  H[:,:,i],H[:,:,i+r]=pack(Y,G.mult)
  _,A,B,P,Q,T=Y
  N=cross(B,A);N/=np.sqrt(dot(N,N))
  p,q,z=(dot(N,R) for R in (P,Q,T))
  l=p*a*a;r0=a*(p*b+q*c);d=p*b*b+2.*q*b*c+z*c*c
  W=np.stack((l+d,l-d,2.*r0),axis=-1)
  K[:,:,i]=W[:,:h]
  K[:,:,i+r]=W[:,::-1][:,:h]*np.array([1.,1.,-1.])
 assert i==142
 return H,K

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 f=kernel()
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 H,K=gather(setup,old,plan,x,480,4)
 a,b,n,d=H.shape
 score=np.zeros((a,b,5))
 f(H.ctypes.data,a*b,n,56.,score.ctypes.data)
 peaks=score[:,:,2]
 ids=np.argsort(-peaks.ravel())[:1800]
 extras=np.random.default_rng(7828).choice(a*b,size=540,replace=False)
 records=[];top=-1.;winner=None;best_pos=None;last=0
 for m,k in enumerate(np.r_[ids,extras]):
  i,j=map(int,divmod(k,b))
  lo,hi,Z=solve(H[i,j],K[i,j])
  records.append((i,j,float(peaks[i,j]),lo,hi))
  if lo>top and Z is not None:
   top=lo;winner=Z;best_pos=(i,j)
  if m%300==0:report('SEARCH',m=m,best=top,at=best_pos,memory=memory(),elapsed=time.monotonic()-start)
  if m<1800 and m>80 and peaks[i,j]<top-.01:
   last=m;break
 assert winner is not None
 active=np.where(np.max(abs(winner),axis=1)>1.e-10)[0]
 key=np.array(best_pos,dtype=np.int64)
 path=Path('normal-stress.npz')
 np.savez(path,idx=key,stress=winner)
 data=np.asarray(records,dtype='<f8').tobytes()
 report('TOP',peak=float(peaks.max()),best=top,at=best_pos,raw=float(peaks[best_pos]),
   terms=len(active),sum=float(np.max(abs(winner.sum(axis=0)))),
   annihilator=float(np.max(abs(np.sum(winner*K[best_pos],axis=1)))),
   cost=float(np.sum(np.maximum(abs(winner[:,0]),np.linalg.norm(winner[:,1:],axis=1)))),
   sampled=m+1,break_index=last,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
   tested=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()