"""Eliminate the independent scalar normal increments at sampled
material labels during the 143-control position solve. Use all active
pressures as linear functionals of genuine Cartesian derivatives.
Reevaluate the unmodified nonlinear metric and both focal signs.
"""
import r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve as model
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,symmetric,dot,kernel,joint_rows,cross,basis,corrected,
 inspect,safeguard,fit,audit)
from r940_eliminate_independent_normal_displacements_before_the_common_tensor_fit_at_all_143_nodes import solve,gather

def block(V,Y,i,j,S):
 r,s,t=V.mult
 U,W=whiten(Y,V.mult)
 u=U[:,i,j].T;w=W[:,i,j].T
 a,b,c=S.T
 A=u*(a+b)[:,None]+w*c[:,None]
 B=u*c[:,None]+w*(a-b)[:,None]
 X=A*r[i,j,None]+B*s[i,j,None];T=B*t[i,j,None]
 P=V.maps
 Q=joint_rows(P[1][0],i,j);L=joint_rows(P[2][0],i,j)
 Z=sum((Q.multiply(p[:,None])+L.multiply(q[:,None]))@R[2] for p,q,R in zip(X.T,T.T,P[1]))
 tail=V.pol[1,i,j]*X[:,2,None]+V.pol[2,i,j]*T[:,2,None]
 # Each row acts only through dU and dV at this pose.
 return sp.hstack([Z,sp.csr_matrix(tail)],format='csr')

def stress(setup,grid,plan,x,groups,batches,az,n,minimum,limit,bias):
 controls=base if x is None else base+x
 H,K=gather(setup,grid,plan,controls,az,n)
 a,b,r,d=H.shape
 assert r==286
 score=np.zeros((a,b,5))
 model.activate(H.ctypes.data,a*b,r,minimum-1.,score.ctypes.data)
 peaks=score[:,:,2]
 ids=np.argsort(-peaks.ravel())
 ids=ids[peaks.ravel()[ids]>minimum]
 given=np.random.default_rng(20261214)
 keep=ids[:limit]
 if len(ids)>limit:
  keep=np.r_[keep,given.choice(ids[limit:],size=min(limit//3,len(ids)-limit),replace=False)]
 if az==480 and n==4:keep=np.unique(np.r_[keep,214*b+66])
 sites=[];T=[];cost=[];worst=0.;at=None
 for m in keep:
  i,j=map(int,divmod(m,b))
  lo,hi,Z=solve(H[i,j],K[i,j])
  if Z is None:continue
  if lo>worst:worst=lo;at=[i,j]
  if az==480 and n==4 and (i,j)==(214,66):
   report('PINNED',lo=lo,hi=hi,sample=float(peaks[i,j]))
  if lo<minimum:continue
  assert abs(np.sum(Z*K[i,j],axis=1)).max()<2.e-7
  assert abs(Z.sum(axis=0)).max()<1.e-6
  sites.append((i,j));T.append(Z);cost.append(lo)
 del H,K
 count=len(cost)
 if not count:
  report('NORMAL',tested=len(keep),worst=worst,at=at,rows=0);return
 S=np.asarray(T)
 positions=np.asarray(sites)
 low=np.asarray(cost)*1.e-6
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False)
 A=symmetric(grid)
 initial=sum(len(q) for q in batches)
 # Hold the stresses and auxiliary frame fixed within a linearization.
 # The planar reflection flips the off-diagonal stress.
 anchors=np.zeros(count)
 for k,(_,_,Y,_) in enumerate(corrected(D,V,plan,controls,2)):
  for side in range(2):
   Q=S[:,k+143*side]
   ids=np.flatnonzero(np.max(abs(Q),axis=1)>1.e-11)
   if not len(ids):continue
   i,j=positions[ids].T
   Z=Q[ids]
   if side:
    j=az-j;Z=Z*np.array([1.,1.,-1.])
   M=block(V,Y,i,j,Z)
   if k==0:
    v=np.random.default_rng(491).normal(size=len(base[k]))*1.e-6
    U,W=whiten(Y,V.mult)
    R,T1=whiten(V.apply(v),V.mult)
    u=U[:,i,j];w=W[:,i,j];p=R[:,i,j];q=T1[:,i,j]
    a0,a1,a2=Z.T
    expect=(a0+a1)*(u*p).sum(axis=0)+(a0-a1)*(w*q).sum(axis=0)+a2*(u*q+w*p).sum(axis=0)
    assert np.max(abs((M@v)-expect))<1.e-11
   if x is not None:np.add.at(low,ids,-(M@x[k]))
   if k==142:M=M@A
   groups[k].append((initial+ids,np.ones(len(ids)),M))
   # Euler check on the current derivatives.  The pairing with
   # the identity cancels after collecting the four pressures.
   U,W=whiten(Y,V.mult)
   u=U[:,i,j];v=W[:,i,j]
   aa=np.sum(u*u,axis=0);bb=np.sum(u*v,axis=0);dd=np.sum(v*v,axis=0)
   A0,A1,A2=Z.T
   anchors[ids]+=.5*((aa+dd-2.)*A0+(aa-dd)*A1)+bb*A2
 check=float(abs(anchors*1.e6-np.asarray(cost)).max())
 assert check<1.e-4
 batches.append(low+bias*1.e-6)
 report('NORMAL',az=az,n=n,tested=len(keep),worst=worst,at=at,rows=count,
        defect=check,bias=bias,elapsed=time.monotonic()-start,memory=memory())

def main():
 global activate,base
 from concurrent.futures import ThreadPoolExecutor
 f=kernel()
 pool=ThreadPoolExecutor(max_workers=4)
 def parallel(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,750):
   fut.append(pool.submit(f,data+24*n*i,min(750,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 model.activate=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.zeros((143,u.shape[1]))
 base[::2]=u;base[1::2]=.5*(u[1:]+u[:-1])
 model.base=base
 groups=[[] for _ in range(143)];batches=[];x=None;best=1.e9;saved=None
 phases=[(480,4,2,goal-1.,1450),(480,5,4,goal-.6,1300),(600,5,4,goal,1200),
         (720,6,4,goal,1150),(840,7,4,goal,1050),(960,8,6,goal,950)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  if it<5:stress(setup,grid,plan,x,groups,batches,480,4,goal-1.,300,1.45)
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  peak=max(peak,goal+guard)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases) or peak<=goal:break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('tangential-pressure.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 stress(setup,grid,plan,saved,[[] for _ in range(143)],[],480,4,goal-1.,510,0.)
 pool.shutdown()
 audit(setup,grid,plan,base+saved,960,9,6)
if __name__=='__main__':main()
