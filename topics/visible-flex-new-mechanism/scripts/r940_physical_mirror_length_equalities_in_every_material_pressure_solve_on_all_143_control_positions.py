"""Keep the true arc-length equalities inside each sparse displacement
solve. Work with both physical midpoints and full-link vertices. Check
by a separate denser quadrature in space and the actual off-node motion.
"""
import r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve as model
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,symmetric,dot,kernel,joint_rows,cross,basis,corrected,physical,
 inspect,safeguard,audit,factor)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import material

def calibrate(setup,grid,plan,controls,n,az,steps,target=None,build=True):
 C=symmetric(grid)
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
 high=np.zeros(3);low=np.full(3,10.)
 out=[];err=0.;at=None
 for k,(l,t,F,Z) in enumerate(corrected(D,V,plan,controls,steps)):
  B=[];values=[]
  for i,j,q,w in edges:
   U=F[q][:,i,j]
   length=np.sqrt(dot(U,U))
   L=float(w@length)
   values.append(L)
   if build:
    M=material(V,(i,j),{q:U/length})
    B.append(np.asarray(w@M).ravel())
  values=np.array(values)
  if target is None:target=np.array([2.286706,2.286706,values[2]])
  damage=float(np.max(abs(values-target)/target)*1.e6)
  if damage>err:err=damage;at=(l,t)
  low=np.minimum(values,low);high=np.maximum(values,high)
  if build:
   E=target-values
   M=np.asarray(B)
   if k==142:
    active=[0,2]
    M=(M[active]@C);E=E[active]
   assert np.isfinite(M).all()
   out.append((M,E))
 report('CALIBRATION',n=n,az=az,steps=steps,error=err,when=at,target=target.tolist(),
        low=low.tolist(),high=high.tolist(),memory=memory(),elapsed=time.monotonic()-start)
 if build:assert len(out)==143
 return target,out

def constrained(H,index):
 # Projection in the actual local Hessian. An independent small
 # dense system for each pose avoids a dense arc normal matrix.
 M,b=equalities[index]
 direct=factor(H)
 Z=np.column_stack([direct(row) for row in M])
 correction=Z@np.linalg.inv(M@Z)
 def solve(rhs):
  y=direct(rhs)
  return y+correction@(b-M@y)
 return solve

def fit(setup,grid,plan,groups,E,cycles,goal,mu):
 D=Domain(setup,setup.sites,80,1)
 G=basis(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,(_,_,Y) in enumerate(physical(D,plan,2)):
  rows=groups[i]
  if not rows:
   h=C.shape[1] if i==142 else G.n
   rows=[(np.array([0]),np.zeros(1),sp.csr_matrix((1,h)))]
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([w for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00012*G.reg+.05*sum(A.T@A for A in M)
  if i==142:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu
  solve=constrained(B.T@B+reg*Z+W.T@W,i)
  parts.append((i,idx,coeff,B,W,limit,w,solve,np.zeros(len(idx)),limit.copy()))
  np.add.at(denom,idx,coeff*coeff)
 assert denom.min()>0.
 x=np.zeros((143,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b in parts:
   r=solve(B.T@a+W.T@(b-L))
   x[i]=C@r if i==142 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.998*w)-v)
  if it==0 or (it+1)%20==0:
   report('ROUND',it=it+1,peak=float(motion.max()*1.e6),above=int((motion>goal).sum()),
          memory=memory(),elapsed=time.monotonic()-start)
 return x




def main():
 global equalities,base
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
 target,equalities=calibrate(setup,grid,plan,base,6,480,2)
 groups=[[] for _ in range(143)];batches=[];x=None;best=1.e9;saved=None
 phases=[(360,3,2,69.,1200),(480,4,2,goal-2.,1500),(600,5,4,goal-1.,1500),
         (720,6,4,goal-.5,1400),(840,7,4,goal,1300),(960,8,6,goal,1250)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  peak=max(peak,goal+guard)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases) or (x is not None and peak<=goal and it>=4):break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('calibrated-pressure.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 pool.shutdown()
 calibrate(setup,grid,plan,base+saved,7,720,6,target,False)
 audit(setup,grid,plan,base+saved,960,9,6)
if __name__=='__main__':main()
