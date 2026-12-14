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
 b=np.where(mirrored,scores.shape[1]+b,b)
 k=c%(71*steps+1)
 l=k//steps;f=(k%steps)/steps
 v=rays[site,atom]
 theta=.5*np.arctan2(v[:,1],v[:,0])*np.where(mirrored,-1.,1.)
 u=np.cos(theta);w=np.sin(theta)
 W=[L[b].multiply(u[:,None])+R[b].multiply(w[:,None]) for L,R in zip(*V)]
 speed=(vel[a,b,k,0]*u[:,None]+vel[a,b,k,1]*w[:,None])*gamma[site,atom,None]
 B=sum(P.multiply(y[:,None]) for P,y in zip(W,speed.T))
 B=B.tocsr()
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


def weights(n):
 return np.array([blend(t) for t in np.arange(n)/n])@np.linalg.inv(np.array([blend(t/4.) for t in range(5)]))

def interpolate(data,steps):
 # Cardinal samples of the whitened, real Cartesian derivatives.
 # Hold the signed reflection unchanged until forming the Gram rows.
 a=np.arange(71)[:,None]*4+np.arange(5)
 k=data.shape[0]
 out=np.empty((k,71*steps+1,2,3))
 out[:,:-1]=np.einsum('tasij,bs->tabij',data[:,a],weights(steps)).reshape(k,-1,2,3)
 out[:,-1]=data[:,-1]
 return out

def actual_prices(Y):
 # Real first-side labels followed by corresponding opposite labels.
 A=Y[:,:,0];B=Y[:,:,1]
 h=np.empty(Y.shape[:-2]+(3,))
 x=np.einsum('ijk,ijk->ij',A,A)-1.
 y=np.einsum('ijk,ijk->ij',B,B)-1.
 h[:,:,0]=.5*(x+y)
 h[:,:,1]=.5*(x-y)
 h[:,:,2]=np.einsum('ijk,ijk->ij',A,B)
 m=len(h)//2
 h[m:,:,2]*=-1.
 return np.hstack([h[:m],h[m:]])*1.e6

def derivative_ops(V,a,b):
 r,s,t=V.mult
 b=np.r_[b,len(V.N.phi)-1-b]
 a=np.r_[a,a]
 T=V.maps
 J=joint_rows(T[1][0],a,b)
 K=joint_rows(T[2][0],a,b)
 A=J.multiply(r[a,b,None])
 B=J.multiply(s[a,b,None])+K.multiply(t[a,b,None])
 P=V.pol[1,a,b]*r[a,b,None]
 Q=V.pol[1,a,b]*s[a,b,None]+V.pol[2,a,b]*t[a,b,None]
 ans=[]
 for h,z in ((A,P),(B,Q)):
  parts=[h@g[2] for g in T[1]]
  ans.append([sp.hstack([L,sp.csr_matrix(z) if j==2 else sp.csr_matrix((len(a),3))],format='csr') for j,L in enumerate(parts)])
 return ans

def cardinal_values(x):
 # Retained physical values are measured at quarter times. The
 # increment is in Bernstein controls, so it must be evaluated at
 # those times before combination and any cardinal interpolation.
 out=np.empty_like(x)
 B=np.array([blend(t/4.) for t in range(4)])
 indices=np.arange(71)[:,None]*4+np.arange(5)
 out[:284]=(B@x[indices]).reshape(284,-1)
 out[284]=x[284]
 return out

def evaluate_ops(rows,x):
 x=cardinal_values(x)
 n=rows[0][0].shape[0]
 z=np.empty((n,285,2,3))
 for i in range(2):
  for j in range(3):
   z[:,:,i,j]=rows[i][j]@x.T
 return z

def make_bank(setup,grid,plan,x,az,n,cut,cap):
 # Work on three complete radial cells at a time. Keep genuine time
 # columns and derivatives of exactly the same pair of spatial labels.
 bank=[]
 peak=0.;orig=0;kept=0;high=0;probe=0.
 digest=hashlib.sha256()
 for lo in range(0,102,3):
  D=Domain(setup,setup.sites[lo:lo+4],az,n)
  V=basis(D,grid,False)
  h=az//2+1;m=len(D.N.v)
  Y=np.empty((m,az+1,285,2,3))
  for i,t,F,_ in corrected(D,V,plan,base,4):
   p=4*i+int(round(4*t))
   u,v=whiten(F,V.mult)
   Y[:,:,p,0]=np.moveaxis(u,0,-1)
   Y[:,:,p,1]=np.moveaxis(v,0,-1)
  # Scan the nominal table on the complete spatial grid before
  # thinning. Recheck the updated field on an independent grid.
  coarse=np.empty((m,h,5))
  for i in range(m):
   W=np.concatenate([Y[i,:h],Y[i,::-1][:h]])
   H=actual_prices(interpolate(W,12))
   activate(H.ctypes.data,h,2*853,cut,coarse[i].ctypes.data)
   del W,H
  digest.update(coarse.astype('<f8').tobytes())
  peak=max(peak,float(np.max(coarse[:,:,2])))
  keep=np.zeros((m,h),bool)
  for k in range(3):
   values=coarse[k*n:k*n+n,:,2].reshape(-1)
   ids=np.argsort(-values)
   valid=ids[values[ids]>cut]
   orig+=len(valid)
   if len(valid):
    a=valid//h;b=valid%h
    blocks=(a//2)*(h+1)+(b//5)
    leaders=valid[np.sort(np.unique(blocks,return_index=True)[1])]
    target=keep[k*n:k*n+n].reshape(-1)
    target[leaders[:cap]]=True
    target[valid[:cap//2]]=True
    high+=int(np.sum(values>74.5))
   # A sparse net also monitors initially inactive locations.
   keep[k*n+1::n,::29]=True
  a,b=np.where(keep)
  # Limit individual transient arrays and preserve ordering.
  for pos in range(0,len(a),720):
   i=a[pos:pos+720];j=b[pos:pos+720]
   ops=derivative_ops(V,i,j)
   raw=np.concatenate([Y[i,j],Y[i,az-j]])
   loc=np.column_stack([D.N.v[i],D.N.phi[j]])
   if not pos:
    seen=evaluate_ops(ops,x)
    for p in (0,1,3,175,205,282,284):
     l=min(p//4,70)
     control=sum(h*g for h,g in zip(blend(p/4.-l),x[4*l:4*l+5]))
     u,v=whiten(V.apply(control),V.mult)
     for sl,idx in ((slice(0,len(i)),j),(slice(len(i),None),az-j)):
      exact=np.stack([u[:,i,idx].T,v[:,i,idx].T],axis=1)
      probe=max(probe,float(np.max(abs(exact-seen[sl,p]))))
   bank.append((loc,ops,raw))
   kept+=len(i)
  del Y,V,D
  if lo%24==0:report('PACK',lo=lo,selected=kept,memory=memory(),elapsed=time.monotonic()-start)
 report('NET',n=n,az=az,peak=peak,total=orig,high=high,selected=kept,probe=probe,
        digest=digest.hexdigest(),elapsed=time.monotonic()-start,memory=memory())
 assert probe<1.e-11
 return bank

def inspect(bank,grid,x,groups,batches,steps,cut,limit):
 sym=symmetric(grid)
 done=sum(len(b) for b in batches)
 initial=done;peak=0.;four=0
 for loc,ops,raw in bank:
  n=len(loc)
  velocity=interpolate(raw+evaluate_ops(ops,x),steps)
  H=actual_prices(velocity)
  scores=np.zeros((1,n,5))
  activate(H.ctypes.data,n,H.shape[1],cut,scores.ctypes.data)
  peak=max(peak,float(scores[:,:,2].max()))
  ix=np.where(scores[:,:,2]>cut)
  if len(ix[0]):
   residual,extra=rows(ops,sym,groups,H[None],velocity[None],scores,steps,ix,x,cut,limit,done)
   if len(residual):
    batches.append(residual);done+=len(residual);four+=extra
  del H,scores,velocity
 report('ENVELOPE',steps=steps,worst=peak,added=done-initial,total=done,four=four,elapsed=time.monotonic()-start,memory=memory())
 return peak

def choose(bank,accepted,proposal,steps):
 fractions=np.array([0.,.03125,.0625,.125,.25,.5,.75,1.])
 prices=np.full(len(fractions),65.);locations=np.zeros((len(fractions),2))
 for loc,ops,raw in bank:
  Y=interpolate(raw+evaluate_ops(ops,accepted),steps)
  X=interpolate(evaluate_ops(ops,proposal-accepted),steps)
  h=actual_prices(Y)
  u=actual_prices(Y+X)-h
  v=2.*u-4.*(actual_prices(Y+.5*X)-h)
  u-=v
  for k,t in enumerate(fractions):
   data=h+t*(u+t*v)
   scores=np.zeros((len(loc),5))
   scan(data.ctypes.data,len(loc),data.shape[1],float(prices[k]),scores.ctypes.data)
   i=int(np.argmax(scores[:,2]))
   if scores[i,2]>prices[k]:
    prices[k]=scores[i,2];locations[k]=loc[i]
   del data
  del h,u,v,X,Y
 report('SEARCH',steps=steps,prices=prices.tolist(),where=locations.tolist(),elapsed=time.monotonic()-start,memory=memory())
 return fractions,prices
def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,720,4)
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
 D=Domain(setup,setup.sites,80,1)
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
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i]))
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
 base=np.load('extended-belt.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='fa157ff7ac968be20340d0e956b7ff44b59facb42bcb5668133463ee7b7c3095'
 groups=[[] for _ in range(285)];batches=[];masks=[];x=None;best=1.e9;saved=None
 accepted=np.zeros_like(base)
 bank=make_bank(setup,grid,plan,base,1080,10,69.5,270)
 phases=[(11,73.42,95),(13,73.25,112),(16,73.12,128),(12,73.02,135),
         (15,72.92,135),(17,72.8,142),(18,72.7,150),(20,72.6,150)]
 x=accepted.copy()
 for it,(steps,cut,limit) in enumerate(phases):
  inspect(bank,grid,x,groups,batches,steps,cut,limit)
  if it>0:
   inspect(bank,grid,accepted,groups,batches,16,cut,min(64,limit//2))
  masks.extend(np.ones(len(e),bool) for e in batches[len(masks):])
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  masks.extend(np.zeros(len(e),bool) for e in batches[len(masks):])
  assert len(masks)==len(batches)
  E=np.concatenate(batches)
  raw=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu,accepted,np.concatenate(masks),penalty)
  factors,values=choose(bank,accepted,raw,16)
  step=int(np.argmin(values))
  s=float(factors[step])
  x=accepted+min(1.,max(.23,1.8*s))*(raw-accepted)
  accepted+=s*(raw-accepted)
  report('ACCEPT',it=it+1,step=s,price=float(values[step]),count=len(E),
         table=hashlib.sha256((base+accepted).astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
 out=Path('cardinal-pressure.npz')
 np.savez(out,x=base+accepted)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+accepted).astype('<f8').tobytes()).hexdigest())
 del groups,batches,bank
 pool.shutdown()
 audit(setup,grid,plan,base+accepted,1200,12,16)
if __name__=='__main__':main()
