"""Quartic position corrections on all 71 independent pieces of the 79 ppm family.
Use a separate displacement at every interior Bernstein control and one shared
endpoint at each joint, including the exchange-symmetric physical center.
At every projection use the coupled first variations of all three mirror
arcs, including the full temporal basis and both free target lengths.
All figures from this script are sampled diagnostics.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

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

def inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,width,train=True):
 initial=done=sum(len(z) for z in batches)
 worst=0.;crossed=0;peak=0.;where=None;nf=0
 digest=hashlib.sha256()
 prev=71*steps+1
 sym=symmetric(grid)
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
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
 report('ENVELOPE',az=az,n=n,steps=steps,worst=worst,where=where,compared_to_old=peak,
        above=nf,crossings=crossed,added=done-initial,total=done,memory=memory(),
        sha256=digest.hexdigest(),elapsed=time.monotonic()-start)
 return worst


def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,400,3)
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
 for i,t,F,Z in corrected(D,V,plan,ref,4):
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  w=normal(F)-normal(F-Z)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  if t in (0.,.5,1.):
   for e,P in limits(V,Z[0],F[0],3,4*i+int(4*t),hits):
    append(i,t,e,P,1)
  cut=.9968 if first and not t else .9979
  for e,P in focal(V,F,setup.cfg['R'],3,cut,170,.004,hits):
   append(i,t,e+.004*.0005,P,0)
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.998),hits[1]-.001,hits[2]-1.49329,.89635-hits[3],hits[4]-.05)*1.e6


moments=4

def lengths(setup,grid,plan,table,steps,degree,diff):
 # Integrate the two meridians separately and the quarter waist.
 # Over a meridian use the left nodes of a degree-point formula
 # on each radial span. At the waist use all degree+1 nodes on
 # each of 240 angular cells. Re-evaluate on a different rule.
 def rule(n,closed):
  t=np.arange(n+int(closed))/n
  Z=t[None,:]**np.arange(len(t))[:,None]
  return np.linalg.solve(Z,1./np.arange(1,len(t)+1.))
 m=steps*71+1
 amounts=np.zeros((m,3*moments))
 D=Domain(setup,setup.sites,6,degree)
 G=basis(D,grid,diff)
 rows=np.zeros((m,3*moments,table.shape[1])) if diff else None
 w=np.outer(np.diff(setup.sites),rule(degree,False)).ravel()*D.N.L
 assert len(w)==len(D.N.v)
 meridian=np.cos(np.pi*np.outer(np.arange(moments),D.N.v))*w
 for i,t,F,Z in corrected(D,G,plan,table,steps):
  ix=i*steps+int(round(t*steps))
  for k,j in enumerate((0,len(D.N.phi)-1)):
   v=F[1,:,:,j]
   speed=np.linalg.norm(v,axis=0)
   amounts[ix,k::3]=meridian@speed
   if diff:
    indices=np.arange(len(w))*len(D.N.phi)+j
    rows[ix,k::3]=sum(P[indices].T@(u[:,None]*meridian.T) for P,u in zip(G.maps[1],v/speed)).T
 az=degree*240
 D=Domain(setup,setup.sites[:2],az,1)
 G=basis(D,grid,diff)
 w=np.zeros(az+1)
 for j in range(240):w[j*degree:j*degree+degree+1]+=rule(degree,True)
 w*=D.N.C*np.pi/480
 waist=np.cos(np.outer(2.*np.arange(moments),D.N.phi))*w
 for i,t,F,Z in corrected(D,G,plan,table,steps):
  ix=i*steps+int(round(t*steps))
  v=F[2,:,0,:]
  speed=np.linalg.norm(v,axis=0)
  amounts[ix,2::3]=waist@speed
  if diff:rows[ix,2::3]=sum(P.T@(u[:,None]*waist.T) for P,u in zip(G.maps[2],v/speed)).T
 assert np.min(amounts[:,:3])>0.
 arc=amounts[:,:2]
 belt=amounts[:,2]
 Q=lambda z:1.e6*(z.max()-z.min())/(z.max()+z.min())
 gap=[]
 for l in range(1,moments):
  a=amounts[:,3*l:3*l+2];b=amounts[:,3*l+2]
  spread=.5*np.ptp(b) if l%2==0 else np.max(abs(b))
  gap.append((float(.5e6*np.ptp(a)/arc.mean()),float(1.e6*spread/belt.mean())))
 report('ARCS',harmonics=gap,degree=degree,steps=steps,meridian=[arc.min(),arc.max(),Q(arc)],
        belt=[belt.min(),belt.max(),Q(belt)],middle_difference=arc[-1,0]-arc[-1,1],
        checksum=hashlib.sha256(amounts.astype('<f8').tobytes()).hexdigest(),
        elapsed=time.monotonic()-start)
 return amounts,rows

def assemble(setup,grid,plan,x,fraction):
 table=base if x is None else base+x
 length,P=lengths(setup,grid,plan,table,4,8,True)
 # The two middle meridians agree by symmetry.
 alive=np.ones_like(length,dtype=bool);alive[-1,1::3]=False;alive[-1,5::6]=False
 size=int(alive.sum())
 tag=np.full_like(alive,-1,dtype=int)
 tag[alive]=np.arange(size)
 # Reflection interchanges the two meridians. Odd waist moments
 # change sign and their only common value is zero.
 profile=np.array([j//3 if j%3!=2 else moments+j//6 if (j//3)%2==0 else -1 for j in range(3*moments)])
 target=np.broadcast_to(profile,length.shape)[alive]
 D=np.zeros((size,moments+(moments+1)//2))
 keep=np.flatnonzero(target>=0)
 D[keep,target[keep]]=1.
 L=length[alive]
 L-=D@((D.T@L)/D.sum(axis=0))
 b=-fraction*L
 data=[[] for _ in range(285)]
 for j in range(285):
  l=min(70,j//4)
  active=alive[j]
  for shift,h in enumerate(blend(.25*(j-4*l))):
   if not h:continue
   i=4*l+shift
   idx=tag[j,active]
   T=h*P[j,active]
   if x is not None:b[idx]+=T@x[i]
   data[i].append((idx,T))
 return D,b,data

def arcsolve(arcs,parts,C):
 # Independent response factors at the physical quartic controls.
 # The only coupling here comes from the three true arc differentials.
 from scipy.linalg import cho_factor,cho_solve
 D,b,data=arcs
 H=np.zeros((len(b),len(b)))
 small=[]
 for i,idx,h,B,W,L,w,solve,a,y,bias in parts:
  loc=np.concatenate([k for k,T in data[i]])
  P=np.vstack([T for k,T in data[i]])
  if i==284:P=(C.T@P.T).T
  G=np.stack([solve(np.ascontiguousarray(t)) for t in P],axis=1)
  H[np.ix_(loc,loc)]+=P@G
  small.append((loc,sp.csr_matrix(P),G))
 A=cho_factor(.5*(H+H.T),overwrite_a=True)
 Z=cho_solve(A,D)
 K=np.linalg.solve(D.T@Z,Z.T)
 report('ARC_FACTOR',size=len(b),minimum=float(np.diag(H).min()),
        maximum=float(np.diag(H).max()),memory=memory(),elapsed=time.monotonic()-start)
 def project(raw):
  rhs=b.copy()
  for z,(loc,P,G) in zip(raw,small):rhs[loc]-=P@z
  common=-K@rhs
  u=cho_solve(A,rhs+D@common)
  result=[z+G@u[loc] for z,(loc,P,G) in zip(raw,small)]
  return result,common
 return project

def fit(setup,grid,plan,groups,E,cycles,goal,mu,accepted,rigidity):
 arcs=assemble(setup,grid,plan,accepted,rigidity)
 D=Domain(setup,setup.sites,80,1)
 G=basis(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,(_,_,Y) in enumerate(physical(D,plan,4)):
  rows=groups[i]
  idx=np.concatenate([p[0] for p in rows]) if rows else np.zeros(0,dtype='int64')
  coeff=np.concatenate([w for u,w,P in rows]) if rows else np.zeros(0)
  B=sp.vstack([P for u,w,P in rows],format='csr') if rows else sp.csr_matrix((0,G.n if i!=284 else C.shape[1]))
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00012*G.reg+.05*sum(A.T@A for A in M)
  if i==284:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu if i%4==0 else 1.5*mu
  # Scale both incidences of a split row by sqrt of the true Bernstein weight.
  assert not len(coeff) or coeff.min()>0.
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
 assert denom.min()>0. and len(parts)==285
 project=arcsolve(arcs,parts,C)
 x=np.zeros((285,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  raw=[solve(B.T@a+W.T@(b-L)+bias) for i,idx,h,B,W,L,w,solve,a,b,bias in parts]
  fixed,common=project(raw)
  for r,(i,idx,h,B,W,L,w,solve,a,b,bias) in zip(fixed,parts):
   x[i]=C@r if i==284 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   if it==0 or (it+1)%20==0:np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b,bias=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.998*w)-v)
  if it==0 or (it+1)%20==0:
   err=-arcs[1]-arcs[0]@common
   for r,group in zip(fixed,parts):
    i=group[0]
    for q,Q in arcs[2][i]:err[q]+=Q@x[i]
   assert np.max(abs(err))<1.e-9
   report('ROUND',it=it+1,common=common.tolist(),arcerr=float(np.max(abs(err))),peak=float(motion.max()*1.e6),above=int((motion>goal).sum()),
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
 activate=parallel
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
 base=np.load('quartic-pressure.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='6d8ad583b9fefbe9eb48a0aeb1eebdca50e45bc7b297ae11a64257aa31e28193'
 groups=[[] for _ in range(285)];batches=[];x=None;best=1.e9;saved=None
 phases=[(360,4,6,74.,650),(440,4,7,74.,710),(500,4,8,74.,820),
         (580,5,9,74.,880),(640,5,10,74.,920),(720,6,11,74.,990),
         (800,6,12,74.,990)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  peak=max(peak,goal+guard)
  if x is not None:
   report('JOINT',phase=it,peak=peak,controls=hashlib.sha256((base+x).astype('<f8').tobytes()).hexdigest())
   best=peak;saved=x.copy()
  if it+1==len(phases) or (it>=6 and peak<=goal):break
  E=np.concatenate(batches)
  raw=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu,x,[.12,.15,.2,.25,.35,.4][it])
  x=.35*raw if x is None else .4*raw+.6*x
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 if saved is None:saved=np.zeros_like(base)
 out=Path('mirror-moments.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 pool.shutdown()
 lengths(setup,grid,plan,base+saved,20,9,False)
 audit(setup,grid,plan,base+saved,960,9,14)
if __name__=='__main__':main()