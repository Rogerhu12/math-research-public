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

from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
 operators,matrix_basis)
original_basis=basis

def basis(D,grid,fit):
 # Preserve every old angle and radial argument when applying the
 # immutable table. The extra field uses reflected nonuniform knots.
 if 'spokes' not in grid:return original_basis(D,grid,fit)
 sheet=D.test
 old=sheet.basis
 def maps(g,keep):
  N=sheet.N;m=g['angular'];knots=g['knots']
  angles=np.asarray(g['spokes'])*(np.pi/480.)
  assert len(angles)==m+1 and np.max(abs(angles+angles[::-1]-.5*np.pi))<1.e-14
  H=[operators(knots,m,d==18) for d in sheet.ids]
  blocks=[[] for _ in sheet.ids]
  for a,b in N.pairs:
   U=matrix_basis(knots,N.v,a)*N.L**(-a)/(N.radial*N.C)**b
   V=matrix_basis(angles,N.phi,b)
   if keep:J=sp.kron(sp.csr_matrix(U),sp.csr_matrix(V),format='csr')
   for i,Q in enumerate(H):
    B=[J@q if keep else (U,V,q) for q in Q]
    if keep:
     for q in B:q.eliminate_zeros();q.sort_indices()
    blocks[i].append(B)
  return blocks
 sheet.basis=maps
 try:return original_basis(D,grid,fit)
 finally:sheet.basis=old

def blend(t):
 a=1.-t
 return a**4,4.*a**3*t,6.*a*a*t*t,4.*a*t**3,t**4

def corrected(D,G,plan,x,steps):
 oldG=basis(D,prior,False)
 for i,t,Y in physical(D,plan,steps):
  z=sum(r*u for r,u in zip(blend(t),x[4*i:4*i+5]))
  oldz=sum(r*u for r,u in zip(blend(t),fixed[4*i:4*i+5]))
  Z=G.apply(z)+oldG.apply(oldz)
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
  oldV=basis(D,prior,False)
  old=V.apply(controls[0])+oldV.apply(fixed[0])
  for name,k,t,Y,X,Z in D.visit(steps):
   if name=='affine' and t==1.:continue
   l=k+43*int(name=='cubic')
   p=l*steps+int(round(t*steps))
   if name=='affine':
    X=update(X,masks,l);Z=update(Z,masks,l+1)
    Y=(1.-t)*X+t*Z
   if not t:panel=[old]+[V.apply(controls[4*l+v])+oldV.apply(fixed[4*l+v]) for v in range(1,5)]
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
 D=Domain(setup,setup.sites,660,3)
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
 for i,t,F,Z in corrected(D,V,plan,ref,4):
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  if i<43:
   for k,h in [(i,1.-t),(i+1,t)]:
    if h:Z=update_scaled(Z,masks,k,h)
  w=normal(F)-normal(F-Z)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  if t in (0.,.5,1.):
   for e,P in limits(V,Z[0],F[0],3,4*i+int(4*t),hits):
    append(i,t,e,P,1)
   length=np.sqrt(dot(Z[0],Z[0]))
   idx=distinct(length,.000124,3,105)
   if idx is not None:
    a,b=idx
    dz=Z[0][:,a,b]/length[idx]
    append(i,t,length[idx]-.000132,material(V,idx,{0:dz}),1)
  cut=.9968 if first and not t else .9979
  for e,P in focal(V,F,setup.cfg['R'],3,cut,170,.004,hits):
   append(i,t,e+.004*.0005,P,0)
 # The finest shoulder guard is independent of the whole-sphere grid.
 D=Domain(setup,setup.sites[16:25],1080,8)
 V=basis(D,grid,False)
 for i,t,F,Z in corrected(D,V,plan,ref,8):
  if i>33:break
  if i<28:continue
  for e,P in focal(V,F,setup.cfg['R'],8,.99725,150,.007,hits):
   append(i,t,e+.007*.00068,P,0)
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.998),hits[1]-.000135,hits[2]-1.49329,.89635-hits[3],hits[4]-.05)*1.e6

def shared_upper(v,d,mask,penalty):
 # The proximal update of a common maximum uses all pressure rows,
 # while every radius, displacement or curvature row keeps its own cap.
 # Minimize penalty*u + .5*sum((v_i-u)_+**2/d_i) over u>=0.
 ids=np.flatnonzero(mask&(v>0.))
 if not len(ids):return 0.
 ids=ids[np.argsort(-v[ids])]
 weight=1./d[ids]
 candidates=(np.cumsum(v[ids]*weight)-penalty)/np.cumsum(weight)
 return max(0.,float(np.max(candidates)))

def fit(setup,grid,plan,groups,E,cycles,goal,mu,accepted,mask,penalty):
 D=Domain(setup,setup.sites,240,1)
 oldG=basis(D,prior,False)
 G=basis(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,(_,_,Y) in enumerate(physical(D,plan,4)):
  rows=groups[i]
  if not rows:continue
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([w for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i])+oldG.apply(fixed[i]))
  M=G.maps[0]
  Z=H+.00012*G.reg+.05*sum(A.T@A for A in M)
  if i==284:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu if i%4==0 else 1.5*mu
  # Scale both incidences of a split row by sqrt of the true Bernstein weight.
  assert coeff.min()>0.
  coeff=np.sqrt(coeff)
  B=B.multiply(coeff[:,None]).tocsr()
  solve=factor(B.T@B+reg*Z+W.T@W)
  prev=np.zeros(Z.shape[0]) if accepted is None else accepted[i]
  if i==284 and accepted is not None:
   prev=sp.linalg.lsqr(C,prev,atol=1.e-12,btol=1.e-12)[0]
   assert np.max(abs(C@prev-accepted[i]))<1.e-11
  # Center both the splitting variables and the differential penalty
  # on the previously accepted physical positions.
  bias=reg*(Z@prev)
  parts.append((i,idx,coeff,B,W,limit,w,solve,B@prev,limit+W@prev,bias))
  np.add.at(denom,idx,coeff*coeff)
 assert denom.min()>0.
 x=np.zeros((285,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b,bias in parts:
   r=solve(B.T@a+W.T@(b-L)+bias)
   x[i]=C@r if i==284 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   if it==0 or (it+1)%20==0:np.add.at(motion,idx,h*u)
   actual.append((u,v))
  extra=shared_upper(residual,denom,mask,penalty)
  residual[mask]-=extra
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b,bias=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.998*w)-v)
  if it==0 or (it+1)%20==0:
   report('ROUND',it=it+1,metric=float(motion[mask].max()*1.e6),cap=float((goal+extra)*1.e6),geometry=float((motion[~mask].max()-goal)*1.e6),above=int((motion>goal+extra*mask).sum()),
          memory=memory(),elapsed=time.monotonic()-start)
 return x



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
  oldG=basis(D,prior,False)
  for i,t,Y in physical(D,plan,steps):
   address=i*steps+int(round(t*steps))
   b=blend(t)
   F=Y+G.apply(sum(r*u for r,u in zip(b,coeff[4*i:4*i+5])))
   F+=oldG.apply(sum(r*u for r,u in zip(b,fixed[4*i:4*i+5])))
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
 global activate,base,scan,fixed,prior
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
 prior=dict(knots=[setup.sites[i] for i in fine],angular=40)
 fixed=np.load('bundle-quartic.npz',allow_pickle=False)['x']
 assert fixed.shape==(285,5649) and hashlib.sha256(fixed.astype('<f8').tobytes()).hexdigest()=='5504bc9d14e5dc92751a91a7300e6e7348ed910c91598b66ca45106f12029c41'
 indices=[0,12,19,21,36,50,62,67]+list(range(70,82))+[86,95,101,102]
 half=[0,5,10,15,16,18,22,28,31,33,35,37,40,43,46,48,50,52,54,56,58,
       60,62,64,66,68,70,72,74,77,82,87,90,92,94,95,96,97,99,102,104,107,109,111,113,115,117,120]
 spokes=sorted(set(half+[240-j for j in half]))
 grid=dict(knots=[setup.sites[i] for i in indices],angular=len(spokes)-1,spokes=spokes)
 base=np.load('nonuniform-angles.npz',allow_pickle=False)['x']
 assert base.shape==(285,6134) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='6a74b354e662dc675265eb918061b1405436c243cf4a51d36149f12b9696c082'
 report("PARTITION",count=len(indices),angular=grid["angular"],variables=base.shape[1])
 groups=[[] for _ in range(285)];batches=[];masks=[];x=None;best=1.e9;saved=None
 accepted=np.zeros_like(base)
 phases=[(536,4,7,73.85,355),(604,4,8,73.65,380),(652,4,9,73.5,405),
         (698,5,10,73.35,440),(752,5,11,73.2,485),(898,5,12,73.05,525)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  inspect(setup,grid,plan,base,accepted,groups,batches,1080,10,16,cut,305,2,lo0=65,hi0=85)
  masks.extend(np.ones(len(e),bool) for e in batches[len(masks):])
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  masks.extend(np.zeros(len(e),bool) for e in batches[len(masks):])
  assert len(masks)==len(batches)
  E=np.concatenate(batches)
  raw=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu,accepted,np.concatenate(masks),penalty)
  factors,values=compare_steps(setup,grid,plan,accepted,raw,680,6,10)
  _,fine=compare_steps(setup,grid,plan,accepted,raw,1080,10,16,65,85)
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
 out=Path('refined-spokes.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 pool.shutdown()
 audit(setup,grid,plan,base+saved,1200,11,17)
if __name__=='__main__':main()