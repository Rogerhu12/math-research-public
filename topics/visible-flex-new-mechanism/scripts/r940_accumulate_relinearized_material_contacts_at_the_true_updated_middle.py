"""Cut generation at the actual proposed Cartesian positions and
actual new middle. Every row uses its own updated principal vector.
Full sampled rechecks, no interval assertion.
"""
from r940_fine_material_contact_rows_for_every_link_and_the_same_physical_middle import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,validate,Cart,dot,factor,joint_rows,fit)

def contact(V,F,threshold,limit,off):
 X=V.X
 A,B=whiten(F,V.mult)
 E=err(A,B)
 peak=normop(E).ravel()
 hits=np.flatnonzero(peak>threshold)
 if not len(hits):return
 if len(hits)>limit:
  # Keep worst representatives of distinct spatial cells before
  # spending spare rows inside the same cells.
  order=hits[np.argsort(-peak[hits])]
  i,j=np.unravel_index(order,V.shape)
  cells=241*(i//off)+240*j//(V.shape[1]-1)
  loc=np.unique(cells,return_index=True)[1]
  mask=np.ones(len(hits),dtype=bool);mask[loc]=False
  hits=order[np.r_[np.sort(loc),np.flatnonzero(mask)][:limit]]
 i,j=np.unravel_index(hits,V.shape)
 a,b,c=E[:,i,j]
 sign=np.where(a+c>=0.,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+np.where(sign<0.,.5*np.pi,0.)
 u=np.cos(theta);v=np.sin(theta)
 r,s,t=V.mult
 q=r[i,j]*u+s[i,j]*v
 z=t[i,j]*v
 T=V.maps
 J=joint_rows(T[1][0],i,j).multiply(q[:,None])+joint_rows(T[2][0],i,j).multiply(z[:,None])
 W=[J@g[2] for g in T[1]]
 pol=V.pol[1,i,j]*q[:,None]+V.pol[2,i,j]*z[:,None]
 def make(Y,g):
  speed=(q*Y[1][:,i,j]+z*Y[2][:,i,j])*g
  M=sum(Q.multiply(w[:,None]) for Q,w in zip(W,speed))
  return sp.hstack([M,sp.csr_matrix(pol*speed[2,:,None])],format='csr')
 P=make(F,2.*sign)
 Q=make(X,2.*sign*(1.+peak[hits]*sign))
 return peak[hits],P,Q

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
   if l+1==71:groups[71].append((idx,t,P@C))
   else:groups[l+1].append((idx,t,P))
  groups[71].append((idx,-1.,Q@C))
  # The variables in fit() are absolute displacements from the
  # cumulative compact controls. Shift the linearized intercepts.
  if x is not None:e=e-P@((1.-t)*x[l]+t*x[l+1])+Q@x[-1]
  batches.append(e)
  done+=len(e)
 report('SCAN',az=az,n=n,steps=steps,peak=[p*1.e6 for p in peaks],at=where,
        rows=done,added=done-initial,memory=memory(),elapsed=time.monotonic()-start)
 return max(peaks)

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(720,6,2,85.,4500),(600,5,2,88.,2500),(720,7,2,88.,2200),
         (720,6,3,88.,2000),(840,7,3,88.5,1500),(960,8,4,89.,1100)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=add(setup,grid,plan,groups,batches,x,az,n,steps,cut*1.e-6,limit)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases):break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('joint-iterated.npz')
 np.savez(out,x=saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(saved.astype('<f8').tobytes()).hexdigest())
 del groups,batches
 digest=validate(setup,grid,plan,saved,960,9,4,[0.,.25,.5,1.])
 report('DONE',sha256=digest,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
