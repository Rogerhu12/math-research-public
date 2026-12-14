"""Quartic position corrections on all 71 independent pieces of the 79 ppm family.
Use a separate displacement at every interior Bernstein control and one shared
endpoint at each joint, including the exchange-symmetric physical center.
All figures from this script are sampled diagnostics.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import material,distinct

def blend(t):
 a=1.-t
 return a**4,4.*a**3*t,6.*a*a*t*t,4.*a*t**3,t**4

def corrected(D,G,plan,x,steps):
 for i,t,Y in physical(D,plan,steps):
  z=sum(r*u for r,u in zip(blend(t),x[4*i:4*i+5]))
  Z=G.apply(z)
  yield i,t,Y+Z,Z

def rows(V,sym,groups,data,vel,scores,steps,ids,x,cut,limit,start_id):
 order=np.argsort(-scores[ids[0],ids[1],2])
 # Include one worst member per small angular and meridian block
 # before admitting multiple neighboring members of a single peak.
 if len(order)>limit:
  u=ids[0][order];v=ids[1][order]
  blocks=(u//2)*(scores.shape[1]+1)+(v//3)
  lead=np.sort(np.unique(blocks,return_index=True)[1])[:int(.75*limit)]
  rest=np.ones(len(order),bool);rest[lead]=False
  order=order[np.r_[lead,np.flatnonzero(rest)[:limit-len(lead)]]]
 i=ids[0][order];j=ids[1][order]
 low,clock,rays,gamma=witness(data[i,j],scores[i,j])
 # Add genuine alternative contacts by excluding one principal time
 # neighborhood in turn. The substituted time must be pulled back to
 # its real control address before forming the displacement variation.
 alternatives=[]
 ns=71*steps+1
 order=np.argsort(-low)[:160]
 for sign in (1.,-1.):
  peak=clock[order,np.argmax(sign*gamma[order],axis=1)]
  copy=(peak+ns)%(2*ns)
  view=np.ascontiguousarray(data[i[order],j[order]])
  old=np.arange(2*ns)
  excepted=((old[None,:]//ns)==(peak[:,None]//ns))&(np.abs(old[None,:]-peak[:,None])<=max(1,steps//3))
  p,q=np.where(excepted)
  view[p,q]=view[p,copy[p]]
  budget=np.zeros((len(view),5))
  activate(view.ctypes.data,len(view),2*ns,cut-.02,budget.ctypes.data)
  ids=np.flatnonzero(budget[:,2]>cut)
  if len(ids):
   L,C,R,W=witness(view[ids],budget[ids])
   C=np.where(excepted[ids[:,None],C],copy[ids,None],C)
   m=order[ids]
   alternatives.append([i[m],j[m],L,C,R,W])
 if alternatives:
  i,j,low,clock,rays,gamma=[np.concatenate(t) for t in zip([i,j,low,clock,rays,gamma],*alternatives)]
 keep=low>cut*1.e-6
 if not np.any(keep):return np.empty(0),0
 i=i[keep];j=j[keep];low=low[keep]
 clock=clock[keep];rays=rays[keep];gamma=gamma[keep]
 four=int(np.sum(np.count_nonzero(gamma,axis=1)==4))
 site,atom=np.where(gamma!=0.)
 a=i[site];b=j[site];c=clock[site,atom]
 mirrored=c>=71*steps+1
 b=np.where(mirrored,len(V.N.phi)-1-b,b)
 k=c%(71*steps+1)
 l=k//steps;f=(k%steps)/steps
 v=rays[site,atom]
 theta=.5*np.arctan2(v[:,1],v[:,0])*np.where(mirrored,-1.,1.)
 u=np.cos(theta);w=np.sin(theta)
 r,s,t=V.mult
 q=r[a,b]*u+s[a,b]*w;z=t[a,b]*w
 T=V.maps
 J=joint_rows(T[1][0],a,b).multiply(q[:,None])+joint_rows(T[2][0],a,b).multiply(z[:,None])
 W=[J@g[2] for g in T[1]]
 pol=V.pol[1,a,b]*q[:,None]+V.pol[2,a,b]*z[:,None]
 speed=(vel[a,b,k,0]*u[:,None]+vel[a,b,k,1]*w[:,None])*gamma[site,atom,None]
 B=sum(P.multiply(y[:,None]) for P,y in zip(W,speed.T))
 B=sp.hstack([B,sp.csr_matrix(pol*speed[:,2,None])],format='csr')
 for jump,weight in enumerate(blend(f)):
  for p in np.unique(l[weight!=0.]):
   v=4*p+jump
   which=np.flatnonzero((l==p)&(weight!=0.))
   scalar=weight[which]
   M=B[which]
   idx=site[which]
   if x is not None:np.add.at(low,idx,-scalar*(M@x[v]))
   if v==284:M=M@sym
   groups[v].append((idx+start_id,scalar,M))
 return low,four

def inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,width,train=True,lo0=0,hi0=102):
 initial=done=sum(len(z) for z in batches)
 worst=0.;crossed=0;peak=0.;where=None;nf=0
 digest=hashlib.sha256()
 prev=71*steps+1
 sym=symmetric(grid)
 for lo in range(lo0,hi0,width):
  D=Domain(setup,setup.sites[lo:min(lo+width,hi0)+1],az,n)
  masks=prepare(setup,D,plan)
  V=basis(D,grid,False)
  m=len(D.N.v);h=az//2+1
  H=np.empty((m,h,prev*2,3));A=V.mult
  vel=np.empty((m,az+1,prev,2,3)) if train else None
  controls=base if x is None else base+x
  old=V.apply(controls[0])
  for name,k,t,Y,X,Z in D.visit(steps):
   if name=='affine' and t==1.:continue
   l=k+43*int(name=='cubic')
   p=l*steps+int(round(t*steps))
   if name=='affine':
    X=update(X,masks,l);Z=update(Z,masks,l+1)
    Y=(1.-t)*X+t*Z
   if not t:panel=[old]+[V.apply(controls[4*l+v]) for v in range(1,5)]
   F=Y+sum(w*Z for w,Z in zip(blend(t),panel))
   if abs(t-1.+1./steps)<1.e-9:old=panel[-1]
   L,R=pack(F,A)
   H[:,:,p]=L;H[:,:,p+prev]=R
   if train:
    u,w=whiten(F,A)
    vel[:,:,p,0]=u.transpose(1,2,0);vel[:,:,p,1]=w.transpose(1,2,0)
  assert np.isfinite(H).all() and np.max(abs(H))<400.
  scores=np.zeros((m,h,5))
  activate(H.ctypes.data,m*h,prev*2,cut if train else max(worst,cut),scores.ctypes.data)
  ii,jj=np.unravel_index(np.argmax(scores[:,:,2]),(m,h))
  if scores[ii,jj,2]>worst:
   worst=float(scores[ii,jj,2])
   where=[float(D.N.v[ii]),float(D.N.phi[jj])]
  peak=max(peak,float(scores[:,:,0].max()))
  digest.update(scores.astype('<f8').tobytes())
  idx=np.where(scores[:,:,2]>cut)
  nf+=len(idx[0])
  if train and len(idx[0]):
   values,extra=rows(V,sym,groups,H,vel,scores,steps,idx,x,cut,limit,done)
   if len(values):
    batches.append(values);done+=len(values);crossed+=extra
  del D,masks,V,H,vel
 report('ENVELOPE',spans=[lo0,hi0],az=az,n=n,steps=steps,worst=worst,where=where,compared_to_old=peak,
        above=nf,crossings=crossed,added=done-initial,total=done,memory=memory(),
        sha256=digest.hexdigest(),elapsed=time.monotonic()-start)
 return worst


def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,540,4)
 V=basis(D,grid,False);C=symmetric(grid)
 ref=base if x is None else base+x
 initial=done=sum(len(r) for r in batches)
 hits=[0.,0.,0.,0.,0.];rows=[0,0]
 def append(i,t,e,P,k):
  nonlocal done
  idx=np.arange(done,done+len(e))
  for shift,h in enumerate(blend(t)):
   if not h:continue
   p=4*i+shift
   groups[p].append((idx,np.full(len(idx),h),P@C if p==284 else P))
   if x is not None:e=e-h*(P@x[p])
  batches.append(e+goal)
  done+=len(e);rows[k]+=len(e)
 masks=prepare(setup,D,plan)
 def update_scaled(T,masks,k,h):
  if k in masks:
   for s,b,a,p,r in masks[k]:T[:,a,s,b]+=h*r*p
  return T
 for i,t,F,Z in corrected(D,V,plan,ref,6):
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  if i<43:
   for k,h in [(i,1.-t),(i+1,t)]:
    if h:Z=update_scaled(Z,masks,k,h)
  w=normal(F)-normal(F-Z)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  if t in (0.,.5,1.):
   for e,P in limits(V,Z[0],F[0],4,4*i+int(4*t),hits):
    append(i,t,e,P,1)
   length=np.sqrt(dot(Z[0],Z[0]))
   idx=distinct(length,.000120,4,130)
   if idx is not None:
    a,b=idx
    dz=Z[0][:,a,b]/length[idx]
    append(i,t,length[idx]-.000129,material(V,idx,{0:dz}),1)
  cut=.9968 if first and not t else .9979
  for e,P in focal(V,F,setup.cfg['R'],4,cut,185,.006,hits):
   append(i,t,e+.006*.00075,P,0)
 # The finest shoulder guard is independent of the whole-sphere grid.
 D=Domain(setup,setup.sites[16:25],1080,10)
 V=basis(D,grid,False)
 for i,t,F,Z in corrected(D,V,plan,ref,8):
  if i>39:break
  if i<23:continue
  for e,P in focal(V,F,setup.cfg['R'],10,.99725,175,.009,hits):
   append(i,t,e+.009*.0007,P,0)
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.998),hits[1]-.000135,hits[2]-1.49329,.89635-hits[3],hits[4]-.05)*1.e6

def fit(setup,grid,plan,groups,E,cycles,goal,mu,accepted,mask,penalty):
 # Simultaneously optimize all sampled signed supports and the
 # independently bounded geometric rows in the physical dual.
 D=Domain(setup,setup.sites,80,1)
 G=basis(D,grid,True)
 C=symmetric(grid)
 jobs=[]
 source=[E-goal];start_row=len(E)
 reg=.00018*G.reg+.075*sum(P.T@P for P in G.maps[0])
 for i,(_,_,Y) in enumerate(physical(D,plan,4)):
  rows=groups[i]
  if not rows:continue
  addr=np.concatenate([r[0] for r in rows])
  wt=np.concatenate([r[1] for r in rows])
  B=sp.vstack([r[2] for r in rows],format='csr').multiply(wt[:,None])
  # Multiple directions of one supporting test can use the same
  # physical control. Combine them before taking transposes.
  ids,ix=np.unique(addr,return_inverse=True)
  J=sp.csr_matrix((np.ones(len(ix)),(ix,np.arange(len(ix)))),shape=(len(ids),len(ix)))
  B=(J@B).tocsr()
  H,_,_,W,L,w=G.normal(0 if i==0 else 1,Y+G.apply(base[i]))
  R=H+reg
  prev=accepted[i]
  if i==284:
   R=C.T@(R@C);W=W@C
   prev=(C.T@prev)/np.asarray(C.power(2).sum(axis=0)).ravel()
   assert np.max(abs(C@prev-accepted[i]))<1.e-11
  if len(L):
   ids=np.r_[ids,np.arange(start_row,start_row+len(L))]
   source.append(L-.9983*w)
   start_row+=len(L)
   B=sp.vstack([B,W],format='csr')
  R=R*(mu if i%4==0 else 1.4*mu)
  B.eliminate_zeros()
  jobs.append((i,ids,B,factor(R),prev,np.asarray(R.diagonal())))
 b=np.concatenate(source)
 mask=np.r_[mask,np.zeros(len(b)-len(mask),bool)]
 scale=np.zeros(len(b))
 for i,ids,B,solve,prev,diag in jobs:
  b[ids]+=B@prev
  scale[ids]+=B.power(2)@(1./diag)
 d=1./np.sqrt(np.maximum(scale,1.e-5))
 d=np.maximum(.08,np.minimum(d,70.))
 md=d[mask]
 dl=d*b
 def prox(z):
  # Normalize lambda = d*y. Impose d.y <= penalty only on metric rows.
  y=np.maximum(z,0.)
  m=y[mask]
  if np.dot(md,m)>penalty:
   order=np.argsort(-(m/md))
   th=np.max((np.cumsum((m*md)[order])-penalty)/np.cumsum((md*md)[order]))
   y[mask]=np.maximum(m-np.maximum(0.,th)*md,0.)
  return y
 def act(y,store=False):
  # d A R^{-1} A^T d y, returning the minimizing real positions if requested.
  x=accepted.copy() if store else None
  out=np.zeros_like(y)
  lam=d*y
  for i,ids,B,solve,prev,diag in jobs:
   t=solve(B.T@lam[ids])
   out[ids]+=B@t
   if store:
    r=prev-t
    x[i]=C@r if i==284 else r
  return out*d,x
 r=np.random.default_rng(57).normal(size=len(dl))
 for j in range(12):
  r/=np.linalg.norm(r)
  r,_=act(r)
 lips=np.linalg.norm(r)*1.15
 report('SYSTEM',count=len(b),signed=int(mask.sum()),lips=lips,elapsed=time.monotonic()-start,memory=memory())
 y=np.zeros_like(dl);K=np.zeros_like(dl)
 old=y.copy();last=K.copy()
 best=1.e20;selected=None
 for j in range(cycles):
  mom=j/(j+3.)
  look=y+mom*(y-old)
  search=K+mom*(K-last)
  lips*=.985
  while True:
   trial=prox(look+(dl-search)/lips)
   kernel,x=act(trial,True)
   change=trial-look
   if np.dot(change,kernel-search)<=lips*np.dot(change,change)+1.e-22:break
   lips*=1.65
  old,y=y,trial;last,K=K,kernel
  if j==0 or j+1==cycles or (j+1)%24==0:
   excess=b-K/d
   score=float(excess[mask].max())
   geom=float(excess[~mask].max(initial=0.))
   primal=.5*np.dot(y,K)+penalty*max(score,0.)
   dual=np.dot(y,dl)-.5*np.dot(y,K)
   report('ROUND',it=j+1,metric=(score+goal)*1.e6,guard=geom*1.e6,lips=lips,
          price=primal/penalty*1.e6,lower=dual/penalty*1.e6,active=int(np.count_nonzero(y[mask])),
          gradient=float(np.dot(md,y[mask])),elapsed=time.monotonic()-start)
   if score+1.5*geom<best:
    best=score+1.5*geom;selected=x.copy()
 return selected

def audit(setup,grid,plan,x,az,n,steps):
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel
 f=kernel()
 best=0.;where=None;focus=0.;dist=0.;nerr=0.;radius=0.;gap=1.e6;rawpeak=0.
 digest=hashlib.sha256()
 for lo in range(0,len(setup.sites)-1,10):
  D=Domain(setup,setup.sites[lo:lo+11],az,n)
  G=basis(D,grid,False);h=az//2+1;m=len(D.N.v)
  prev=71*steps+1
  forms=np.empty((m,h,2*prev,3))
  for i,t,F,Z in corrected(D,G,plan,x,steps):
   p=i*steps+int(round(t*steps))
   forms[:,:,p],forms[:,:,p+prev]=pack(F,G.mult)
   focus=max(focus,D.N.residual(G.X,F,False,False,True)['focus'][0])
   dist=max(dist,float(np.sqrt(dot(Z[0],Z[0])).max()))
   def unit(V):
    q=cross(V[1],V[2]);return q/np.sqrt(dot(q,q))
   w=unit(F)-unit(F-Z)
   nerr=max(nerr,float(np.sqrt(dot(w,w)).max()))
   if not p:
    radius=max(radius,float(np.sqrt(dot(F[0],F[0])).max()))
    if not lo:gap=float(F[0,0,0,0]-F[0,1,0,-1])
  assert np.isfinite(forms).all()
  scores=np.zeros((m,h,5))
  f(forms.ctypes.data,m*h,prev*2,max(best,.01),scores.ctypes.data)
  i,j=np.unravel_index(np.argmax(scores[:,:,2]),(m,h))
  if scores[i,j,2]>best:
   best=float(scores[i,j,2])
   where=[float(D.N.v[i]),float(D.N.phi[j])]
  rawpeak=max(rawpeak,float(scores[:,:,0].max()))
  digest.update(scores.astype('<f8').tobytes())
 report('VALIDATED',free=best,old=rawpeak,where=where,focus=focus,amplitude=dist,normal=nerr,
        radius=radius,gap=gap,elapsed=time.monotonic()-start,sha256=digest.hexdigest())

def compare_steps(setup,grid,plan,x,destination,az,n,steps,lo0=0,hi0=102):
 # Evaluate the exact quadratic dependence of all sampled Gram entries on
 # the fraction of a proposed displacement. No linearized envelopes here.
 factors=np.array([0.,.03125,.0625,.125,.25,.5,1.])
 proposed=destination-x
 prev=71*steps+1
 width=6 if n<9 else 2
 peak=np.full(len(factors),64.)
 locations=np.zeros((len(factors),2))
 for lo in range(lo0,hi0,width):
  D=Domain(setup,setup.sites[lo:min(lo+width,hi0)+1],az,n)
  G=basis(D,grid,False)
  m=len(D.N.v);h=az//2+1
  current=np.empty((m,h,2*prev,3));linear=np.empty_like(current);curve=np.empty_like(current)
  coeff=base+x
  for i,t,Y in physical(D,plan,steps):
   address=i*steps+int(round(t*steps))
   b=blend(t)
   F=Y+G.apply(sum(r*u for r,u in zip(b,coeff[4*i:4*i+5])))
   V=G.apply(sum(r*u for r,u in zip(b,proposed[4*i:4*i+5])))
   for arr,T in ((current,F),(linear,F+V),(curve,F+.5*V)):
    arr[:,:,address],arr[:,:,address+prev]=pack(T,G.mult)
  linear-=current
  curve-=current
  curve*=-4.
  curve+=2.*linear
  linear-=curve
  for j,t in enumerate(factors):
   A=current if t==0. else (linear+t*curve)*t+current
   y=np.zeros((m,h,5))
   scan(A.ctypes.data,m*h,prev*2,float(peak[j]),y.ctypes.data)
   a,b=np.unravel_index(y[:,:,2].argmax(),(m,h))
   if y[a,b,2]>peak[j]:
    peak[j]=y[a,b,2]
    locations[j]=D.N.v[a],D.N.phi[b]
   del A
  del current,linear,curve,G,D
 report('SEARCH',spans=[lo0,hi0],az=az,n=n,steps=steps,prices=peak.tolist(),where=locations.tolist(),
        memory=memory(),elapsed=time.monotonic()-start)
 return factors,peak

def main():
 global activate,base,scan
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel as first_per_block
 scan_first=first_per_block()
 from concurrent.futures import ThreadPoolExecutor
 f=kernel()
 pool=ThreadPoolExecutor(max_workers=4)
 def parallel(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,750):
   fut.append(pool.submit(f,data+24*n*i,min(750,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 def line(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,1200):
   fut.append(pool.submit(scan_first,data+24*n*i,min(1200,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 scan=line
 activate=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8]);penalty=float(sys.argv[9])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 groups=[[] for _ in range(285)];batches=[];masks=[];x=None;best=1.e9;saved=None
 accepted=np.zeros_like(base)
 phases=[(540,4,7,73.95,335),(600,4,8,73.7,370),(660,5,9,73.6,420),
         (710,5,10,73.5,460),(770,6,11,73.4,490)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  inspect(setup,grid,plan,base,accepted,groups,batches,960,9,14,cut,285,2,lo0=63,hi0=82)
  masks.extend(np.ones(len(e),bool) for e in batches[len(masks):])
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  masks.extend(np.zeros(len(e),bool) for e in batches[len(masks):])
  assert len(masks)==len(batches)
  E=np.concatenate(batches)
  raw=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu,accepted,np.concatenate(masks),penalty)
  factors,values=compare_steps(setup,grid,plan,accepted,raw,600,5,8)
  _,fine=compare_steps(setup,grid,plan,accepted,raw,1080,10,16,64,82)
  values=np.maximum(values,fine)
  step=int(np.argmin(values))
  s=float(factors[step])
  # Run separation on a longer step too. It can reveal new contacts
  # even when the actual proposal is rejected on the comparison grid.
  trial=min(1.,max(.24,1.8*s))
  x=accepted+trial*(raw-accepted)
  accepted=accepted+s*(raw-accepted)
  saved=accepted.copy()
  report('ACCEPT',it=it+1,step=s,price=float(values[step]),test=trial,count=len(E),
         table=hashlib.sha256((base+accepted).astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
 if saved is None:saved=np.zeros_like(base)
 out=Path('dual-motion.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 pool.shutdown()
 audit(setup,grid,plan,base+saved,1080,10,16)
if __name__=='__main__':main()