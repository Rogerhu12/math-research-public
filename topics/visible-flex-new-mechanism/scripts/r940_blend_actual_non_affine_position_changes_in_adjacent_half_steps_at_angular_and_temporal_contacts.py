"""Low-dimensional coupled repair in the true nonaffine directions
obtained at separate physical half-step poses. Share the comparison
metric and impose off-node curvature constraints. Samples only.
"""
from scipy.optimize import linprog
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross,material
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical,corrected
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

def blend(t):
 return (1.-t)*(1.-2.*t),4.*t*(1.-t),t*(2.*t-1.)

def rows(V,sym,groups,data,vel,scores,steps,ids,x,cut,limit,start_id):
 order=np.argsort(-scores[ids[0],ids[1],2])[:limit]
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
   v=2*p+jump
   which=np.flatnonzero((l==p)&(weight!=0.))
   scalar=weight[which]
   M=B[which]
   idx=site[which]
   if x is not None:np.add.at(low,idx,-scalar*(M@x[v]))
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
   if not t:mid=V.apply(controls[2*l+1]);new=V.apply(controls[2*l+2])
   one,two,three=blend(t)
   F=Y+one*old+two*mid+three*new
   if abs(t-1.+1./steps)<1.e-9:old=new
   L,R=pack(F,A)
   H[:,:,p]=L;H[:,:,p+prev]=R
   if train:
    u,w=whiten(F,A)
    vel[:,:,p,0]=u.transpose(1,2,0);vel[:,:,p,1]=w.transpose(1,2,0)
  assert np.isfinite(H).all() and np.max(abs(H))<2.e4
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


def safeguard(setup,grid,plan,groups,batches,x,az,n,steps):
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False);C=symmetric(grid)
 ref=base if x is None else base+x
 initial=done=sum(len(r) for r in batches)
 hits=[0.,0.,0.,0.,0.];rows=[0,0]
 def append(i,t,e,P,k):
  nonlocal done
  idx=np.arange(done,done+len(e))
  for shift,h in enumerate(blend(t)):
   if not h:continue
   p=2*i+shift
   groups[p].append((idx,np.full(len(idx),h),P))
   if x is not None:e=e-h*(P@x[p])
  batches.append(e)
  done+=len(e);rows[k]+=len(e)
 for i,t,F,Z in corrected(D,V,plan,ref,steps):
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  w=normal(F)-normal(F-Z)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  norm=np.sqrt(dot(Z[0],Z[0]));hits[1]=max(hits[1],float(norm.max()))
  if not i and not t:
   for e,P in limits(V,Z[0],F[0],n,0,hits):append(i,t,e,P,1)
  idx=np.flatnonzero(norm.ravel()>.000169)
  if len(idx):
   ids=np.unravel_index(idx[np.argsort(-norm.ravel()[idx])[:22]],norm.shape)
   P=material(V,ids,{0:Z[0][:,ids[0],ids[1]]/norm[ids]})
   append(i,t,norm[ids]-.000196,P,1)
  for e,P in focal(V,F,setup.cfg['R'],n,.99735,160,.0055,hits):
   append(i,t,e+.0055*.00023,P,0)
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(0.,.04*(hits[0]-.99897),hits[1]-.000211,hits[2]-1.49330,.89636-hits[3],hits[4]-.05)*1.e6


def compress(groups,batches,meter,directions):
 # Each actual displacement column can be borrowed by a nearby
 # time node. Keep first and central poses in their own subspaces.
 b=np.concatenate(batches)*1.e6
 n=len(b)
 ii=[];jj=[];values=[]
 for i,entries in enumerate(groups):
  if not entries:continue
  idx=np.concatenate([r for r,w,M in entries])
  scalar=np.concatenate([w for r,w,M in entries])
  B=sp.vstack([M for r,w,M in entries],format='csr')
  H=(B@directions[i].T)*(1.e6*scalar[:,None])
  ii.extend([idx]*H.shape[1])
  for h in range(H.shape[1]):
   jj.append(np.full(idx.shape,H.shape[1]*i+h));values.append(H[:,h])
 P=sp.coo_matrix((np.concatenate(values),(np.concatenate(ii),np.concatenate(jj))),shape=(n,143*directions.shape[1])).tocsr()
 P.eliminate_zeros()
 return P,b,np.arange(n)<meter

def solve(data,bounds):
 P=sp.vstack([q[0] for q in data],format='csr')
 b=np.concatenate([q[1] for q in data])
 free=np.concatenate([q[2] for q in data]).astype(float)
 h=P.shape[1]
 # First auxiliary variable is the spectral norm in ppm. The
 # second is a heavily penalized slack for curvature and movement.
 aux=sp.csr_matrix(np.column_stack([-free,free-1.]))
 I=sp.eye(h,format='csr');z=sp.csr_matrix((h,2))
 A=sp.vstack([sp.hstack([P,aux,sp.csr_matrix((len(b),h))]),sp.hstack([I,z,-I]),sp.hstack([-I,z,-I])],format='csr')
 rhs=np.r_[-b,np.zeros(2*h)]
 obj=np.r_[np.zeros(h),1.,16.,np.full(h,.00035)]
 res=linprog(obj,A_ub=A,b_ub=rhs,bounds=bounds+[(0.,None)]*(h+2),method='highs-ds')
 assert res.success
 report('OPT',rows=len(b),limit=res.x[h],slack=res.x[h+1],norm=res.x[-h:].sum(),elapsed=time.monotonic()-start,memory=memory())
 return res.x[:h]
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
 from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import lift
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
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 finer=sorted(set(fine+list(range(0,17))+list(range(69,81))))
 grid=dict(knots=[setup.sites[i] for i in finer],angular=80)
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 y=np.load('early-node.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest()=='f1538385f3dcc7154f5a8f32a830d4aa684bafd423acc68a8c730f82dd86938e'
 b=lift(u,old,grid)
 base=np.zeros_like(y)
 base[::2]=b;base[1::2]=.5*(b[1:]+b[:-1])
 delta=y-base
 basis_count=5
 directions=np.zeros((143,basis_count,base.shape[1]))
 bounds=[]
 for i in range(143):
  for k,r in enumerate((0,-1,1,-2,2)):
   if 0<=i+r<=142 and (not r or 0<i<142):
    directions[i,k]=delta[i+r]
    bounds.append((-.1,1.) if r==0 else (-.25,.25))
   else:bounds.append((0.,0.))
 x=None;best=1.e9;saved=base.copy();history=[]
 phases=[(240,2,2,68.),(360,3,4,69.),(480,4,4,71.),(480,5,6,72.),
         (600,5,6,73.),(600,6,8,74.),(720,7,8,74.)]
 for it,(az,n,steps,cut) in enumerate(phases):
  groups=[[] for _ in range(143)];batches=[]
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,850,8)
  meter=sum(map(len,batches))
  guard=safeguard(setup,grid,plan,groups,batches,x,min(600,az),min(n,4),max(4,steps))
  merit=peak+guard
  if x is not None and it>=3 and merit<best:
   best=merit;saved=base+x
  if meter==0 or it+1==len(phases):break
  history.append(compress(groups,batches,meter,directions))
  del groups,batches
  coeff=solve(history,bounds).reshape(143,basis_count)
  x=np.einsum('ik,ikv->iv',coeff,directions)
 path=Path('blend.npz')
 np.savez(path,x=saved)
 report('SAVED',score=best,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        array=hashlib.sha256(saved.astype('<f8').tobytes()).hexdigest())
 del history
 pool.shutdown()
 audit(setup,grid,plan,saved,960,9,10)
if __name__=='__main__':main()