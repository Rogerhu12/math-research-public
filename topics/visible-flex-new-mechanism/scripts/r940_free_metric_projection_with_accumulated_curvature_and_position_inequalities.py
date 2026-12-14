"""Continue from the previous joint update. The comparison tensor
is eliminated pointwise. Add focal and motion inequalities at each
relinearization of the induced fields. Sampled computation only.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,inspect,kernel,validate)
from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import focal,movement
import r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link as pressure


def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,480,3)
 masks=prepare(setup,D,plan);V=Cart(D,grid,False);C=symmetric(grid)
 ref=base if x is None else base+x
 old=V.apply(ref[0])
 initial=done=sum(len(r) for r in batches)
 hits=[0.,0.];rows=[0,0]
 def append(i,t,e,P,k):
  nonlocal done
  idx=np.arange(done,done+len(e))
  groups[i].append((idx,np.full(len(idx),1.-t),P@C if i==71 else P))
  if t:groups[i+1].append((idx,np.full(len(idx),t),P@C if i==70 else P))
  if x is not None:e=e-P@((1.-t)*x[i]+t*x[i+1] if t else x[i])
  batches.append(e+goal)
  done+=len(e);rows[k]+=len(e)
 for name,k,t,Y,X,Z in D.visit(2):
  if name=='affine' and t==1.:continue
  i=k+43*int(name=='cubic')
  if name=='affine':
   X=update(X,masks,i);Z=update(Z,masks,i+1)
   Y=(1.-t)*X+t*Z
  if not t:new=V.apply(ref[i+1])
  delta=(1.-t)*old+t*new
  F=Y+delta
  if not t or t==1.:
   l=i+int(t)
   for e,P in movement(V,delta[0],3,hits):
    append(l,0.,e,P,1)
  cut=.9977 if first and not t else .99862
  for e,P in focal(V,F,setup.cfg['R'],3,cut,240,.0032,hits):
   append(i,t,e,P,0)
  if t==.5:old=new
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.9986),hits[1]-.0001)*1.e6

def fit(setup,grid,plan,groups,E,cycles,goal,mu):
 D=Domain(setup,setup.sites,60,1)
 mask=prepare(setup,D,plan)
 G=Cart(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,Y in enumerate(positions(D,mask)):
  rows=groups[i]
  if not rows:continue
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([w for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00004*G.reg+.07*sum(A.T@A for A in M)
  if i==71:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu
  solve=factor(B.T@B+reg*Z+W.T@W)
  parts.append((i,idx,coeff,B,W,limit,w,solve,np.zeros(len(idx)),limit.copy()))
  np.add.at(denom,idx,coeff*coeff)
 assert denom.min()>0.
 x=np.zeros((72,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b in parts:
   r=solve(B.T@a+W.T@(b-L))
   x[i]=C@r if i==71 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.9985*w)-v)
  if it==0 or (it+1)%20==0:
   report('ROUND',it=it+1,peak=float(motion.max()*1.e6),above=int((motion>goal).sum()),
          memory=memory(),elapsed=time.monotonic()-start)
 return x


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
 pressure.activate=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 base=np.load('pressure-position.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5742edf96c467243e48ad22786568a65dfe4137ba98737eddf85e900aca0c049'
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(480,4,2,goal-1.,3600),(600,5,2,goal-.5,3200),(600,6,2,goal,3000),
         (600,5,3,goal,2600),(720,6,3,goal,2400),(840,7,3,goal,2300),
         (840,8,4,goal,2200),(960,9,4,goal,2200)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,10)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  peak=max(peak,goal+guard)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases) or peak<=goal:break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('safeguarded-pressure.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 peak=inspect(setup,grid,plan,base,saved,None,[],1080,11,5,goal-3.,0,7,False)
 pool.shutdown()
 digest=validate(setup,grid,plan,base+saved,1080,11,5,[1.])
 report('DONE',sha256=digest,peak=peak,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
