"""Train on the actual positions of the validated joint-motion trial.
Mode 0 holds that new physical middle exactly fixed. Mode 1 tests
a further update of it. Linear and true sampled checks only.
"""
from r940_fine_material_contact_rows_for_every_link_and_the_same_physical_middle import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain as OriginalDomain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,validate,Cart,dot,factor,joint_rows)

from r940_accumulate_relinearized_material_contacts_at_the_true_updated_middle import contact
from r940_joint_low_mode_normal_and_tangential_positions_against_one_moving_physical_middle import score,positions

# Reproduce each original position before applying the joint
# interpolated controls. Keep the raw endpoints unmodified.
class Domain:
 def __init__(self,setup,sites,az,n):
  self.raw=D=OriginalDomain(setup,sites,az,n)
  self.N=D.N;self.test=D.test;self.cfg=D.cfg
  self.old=Cart(D,previous,False)
  self.base=dict(D.base)
  self.base[18]=D.base[18]+self.old.apply(oldx[71])
 def visit(self,steps):
  last=-2
  for name,i,t,Y,X,Z in self.raw.visit(steps):
   j=i+(43 if name=='cubic' else 0)
   if j!=last:
    a=b if j==last+1 else self.old.apply(oldx[j])
    b=self.old.apply(oldx[j+1])
    last=j
   self.current=(1.-t)*a+t*b
   yield name,i,t,Y+self.current,X+a,Z+b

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
  coeff=np.concatenate([np.full(len(u),w) for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(1,Y)
  M=G.maps[0]
  Z=H+.00003*G.reg+.05*sum(A.T@A for A in M)
  if i==71:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu*(28. if i==71 else 1.)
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
def add(setup,grid,plan,groups,batches,x,az,n,steps,threshold,limit):
 D=Domain(setup,setup.sites,az,n)
 masks=prepare(setup,D,plan);V=Cart(D,grid,False)
 C=symmetric(grid)
 if x is not None:
  V.X=V.X+V.apply(x[-1])
  V.mult=create(None,V.X)
  old=V.apply(x[0])
 initial=done=sum(len(r) for r in batches)
 peaks=[0.,0.];where=[0.,0.]
 for group,k,t,Y,X,B in D.visit(steps):
  if t==1.:continue
  l=k+43*int(group=='cubic')
  if group=='affine':
   X=update(X,masks,l);B=update(B,masks,l+1);Y=(1.-t)*X+t*B
  if x is not None:
   if not t:next_delta=V.apply(x[l+1])
   Y=Y+(1.-t)*old+t*next_delta
   if abs(t-1.+1./steps)<1.e-9:old=next_delta
  z=contact(V,Y,threshold,limit,n)
  if z is None:continue
  e,P,Q=z
  quadrant=int(group=='cubic')
  if e.max()>peaks[quadrant]:
   peaks[quadrant]=float(e.max());where[quadrant]=float(l+t)
  idx=np.arange(done,done+len(e))
  groups[l].append((idx,1.-t,P))
  if t:
   if l+1==71:
    if moving:groups[71].append((idx,t,P@C))
   else:groups[l+1].append((idx,t,P))
  if moving:groups[71].append((idx,-1.,Q@C))
  # The variables in fit() are absolute displacements from the
  # cumulative compact controls. Shift the linearized intercepts.
  if x is not None:e=e-P@((1.-t)*x[l]+t*x[l+1])+Q@x[-1]
  batches.append(e)
  done+=len(e)
 report('SCAN',az=az,n=n,steps=steps,peak=[p*1.e6 for p in peaks],at=where,
        rows=done,added=done-initial,memory=memory(),elapsed=time.monotonic()-start)
 return max(peaks)

def validate(setup,grid,plan,x,az,n,links,blends):
 rows=[];angles={}
 for lo in range(0,len(setup.sites)-1,20):
  D=Domain(setup,setup.sites[lo:lo+21],az,n)
  mask=prepare(setup,D,plan);G=Cart(D,grid,False)
  U=D.base[18];Z=G.apply(x[-1])
  targets=[U+f*Z for f in blends]
  old=G.apply(x[0]);tab=[]
  for group,l,t,Y,X,B in D.visit(links):
   if group=='affine' and t==1.:continue
   i=l+(43 if group!='affine' else 0)
   if group=='affine':
    X=update(X,mask,i);B=update(B,mask,i+1)
    Y=(1.-t)*X+t*B
   if not t:next_delta=G.apply(x[i+1])
   C=(1.-t)*old+t*next_delta
   vals=[score(T,Y+f*C,setup.cfg['R'],D.current+f*C) for T,f in zip(targets,blends)]
   if abs(t-1.+1./links)<1.e-9:old=next_delta
   tab.append(vals)
  a=np.asarray(tab)
  assert len(tab)==71*links+1
  rows.append(a)
  report('VALIDATE',first=lo,peak=a[:,:,0].max(axis=0).tolist(),
         elapsed=time.monotonic()-start,memory=memory())
  del D,G,mask
 v=np.maximum.reduce(rows)
 for i,f in enumerate(blends):
  u=v[:,i]
  report('PEAK',blend=f,ppm=float(u[:,0].max()),focus=float(u[:,1].max()),
         amplitude=float(u[:,2].max()),differential=float(u[:,3].max()),
         at=(np.argmax(u,axis=0)/links).tolist(),
         bygroup=[float(s[:,0].max()) for s in (u[:43*links],u[43*links:])])
 return hashlib.sha256(v.astype('<f8').tobytes()).hexdigest()

def main():
 global moving,previous,oldx
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 previous=dict(knots=[setup.sites[i] for i in ids],angular=20)
 oldx=np.load('joint-iterated.npz',allow_pickle=False)['x']
 assert hashlib.sha256(oldx.astype('<f8').tobytes()).hexdigest()=='fceb54d289d63a558c3a6ac30af589452b2ce3ca805dfa27776fbe0c055ddf85'
 moving=bool(int(sys.argv[9]))
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 report('GRID',moving=moving,knots=len(fine),angular=40)
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(720,6,2,goal-3.,4500),(600,5,2,goal-1.,2500),(720,7,2,goal-1.,2200),
         (720,6,3,goal-.5,1900),(840,7,3,goal-.25,1600),(960,8,4,goal,1400)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=add(setup,grid,plan,groups,batches,x,az,n,steps,cut*1.e-6,limit)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases):break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 assert moving or np.max(abs(saved[-1]))==0.
 out=Path('refined-positions.npz')
 np.savez(out,x=saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(saved.astype('<f8').tobytes()).hexdigest())
 del groups,batches
 digest=validate(setup,grid,plan,saved,960,9,4,[0.,.5,1.])
 report('DONE',sha256=digest,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
