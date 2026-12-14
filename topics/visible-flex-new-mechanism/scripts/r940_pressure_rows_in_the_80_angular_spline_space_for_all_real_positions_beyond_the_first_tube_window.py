"""Continue from the actual forty-interval correction, moving every
physical vertex and retaining a free comparison tensor. Refine the
angular and radial correction space. Recheck the signed focal values,
marks and the full sampled motion independently.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,inspect,kernel,validate)
from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import focal,distinct,material
import r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link as pressure
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
 matrix_basis,operators,cross)

def transition(old,new):
 old=np.asarray(old);new=np.asarray(new)
 t=np.sort(np.r_[new,(new[0]+new[1])/2.,(new[-1]+new[-2])/2.])
 return np.linalg.solve(matrix_basis(new,t,0),matrix_basis(old,t,0))

def lift(x,old,new):
 # Re-express the previous trial with more control points.
 a,m=old['knots'],old['angular']
 b,n=new['knots'],new['angular']
 P=transition(a,b);Q=transition(np.linspace(0.,1.,m+1),np.linspace(0.,1.,n+1))
 first=operators(a,m,False);last=operators(b,n,False)
 O=sp.vstack(last,format='csr');d=np.asarray(O.power(2).sum(axis=0)).ravel()
 result=[];error=0.
 for i,u in enumerate(x):
  target=np.concatenate([(P@(A@u[:-3]).reshape(len(a)+2,m+3)@Q.T).ravel() for A in first])
  if i==71:
   M=sp.vstack(operators(b,n,True),format='csr')
   target=M@((M.T@target)/np.asarray(M.power(2).sum(axis=0)).ravel())
  v=(O.T@target)/d
  error=max(error,float(np.max(abs(O@v-target))))
  result.append(np.r_[v,u[-3:]])
 assert error<1.e-12
 report('LIFT',residual=error,dimension=O.shape[1]+3)
 return np.array(result)

def limits(V,Z,F,n,l,hits):
 norm=np.sqrt(dot(Z,Z))
 hits[1]=max(hits[1],float(norm.max()))
 ids=distinct(norm,.00076,n,160)
 if ids is not None:
  i,j=ids;dx=Z[:,i,j]/norm[ids]
  yield norm[ids]-.00094,material(V,ids,{0:dx})
 if l:return
 radii=np.sqrt(dot(F,F))
 hits[2]=float(radii.max());hits[3]=float(F[0,0,0]-F[1,0,-1])
 ids=distinct(radii,1.49307,n,180)
 if ids is not None:
  i,j=ids
  yield radii[ids]-1.49326,material(V,ids,{0:F[:,i,j]/radii[ids]})
 ids=(np.array([0,0]),np.array([0,len(V.N.phi)-1]))
 P=material(V,ids,{0:np.array([[-1.,0.],[0.,1.],[0.,0.]])})
 yield np.array([.89639-hits[3]]),P[0]+P[1]


def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,720,3)
 masks=prepare(setup,D,plan);V=Cart(D,grid,False);C=symmetric(grid)
 ref=base if x is None else base+x
 old=V.apply(ref[0])
 initial=done=sum(len(r) for r in batches)
 hits=[0.,0.,0.,0.,0.];rows=[0,0]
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
   for e,P in limits(V,delta[0],F[0],3,l,hits):
    append(l,0.,e,P,1)
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  w=normal(F)-normal(Y)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  cut=.9967 if first and not t else .9978
  for e,P in focal(V,F,setup.cfg['R'],3,cut,240,.0032,hits):
   append(i,t,e+.0032*.0006,P,0)
  if t==.5:old=new
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.9979),hits[1]-.001,hits[2]-1.49329,.89635-hits[3],hits[4]-.05)*1.e6

def fit(setup,grid,plan,groups,E,cycles,goal,mu):
 D=Domain(setup,setup.sites,120,1)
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
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00012*G.reg+.05*sum(A.T@A for A in M)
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
   b+=1.6*(np.minimum(2.*v-b,.9979*w)-v)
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
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 finer=sorted(set(fine+list(range(0,17))+list(range(69,81))))
 target=dict(knots=[setup.sites[i] for i in finer],angular=80)
 base=lift(base,grid,target)
 grid=target
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(600,5,2,goal-1.,3000),(720,6,2,goal-.5,3000),(720,6,3,goal,2800),
         (720,7,3,goal,2600),(840,7,3,goal,2400),(840,8,4,goal,2400),
         (960,9,4,goal,2200),(960,10,4,goal,2200),
         (960,11,5,goal,2050),(1080,12,5,goal,1900),(1200,13,5,goal,1800)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  peak=max(peak,goal+guard)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases) or peak<=goal:break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('denser-pressure.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 peak=inspect(setup,grid,plan,base,saved,None,[],1320,14,6,goal-3.,0,6,False)
 pool.shutdown()
 digest=validate(setup,grid,plan,base+saved,1320,14,6,[1.])
 report('DONE',sha256=digest,peak=peak,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
