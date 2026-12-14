"""Mix two different unrounded tables of complete quartic physical updates.
Each input is a full 285 x 5649 displacement in the same material basis.
Measure true positions and both mirror histories. Sampled only.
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
 factors=np.arange(17)/16.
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
 global activate,base,scan,cell_offsets,cell_centers,target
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
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 target=goal*1.e-6
 cell_offsets=[];cell_centers=[]
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 alt=np.load('signed-belt.npz',allow_pickle=False)['x']
 assert alt.shape==base.shape and hashlib.sha256(alt.astype('<f8').tobytes()).hexdigest()=='f661c2161157614eda80a18b60c56e8033a7cd7d7654daf7e81263e408bd9ed7'
 diff=alt-base
 zero=np.zeros_like(base)
 factors,p=compare_steps(setup,grid,plan,zero,diff,740,6,10)
 _,q=compare_steps(setup,grid,plan,zero,diff,1080,10,16,48,86)
 values=np.maximum(p,q)
 ix=np.argmin(values)
 chosen=base+factors[ix]*diff
 out=Path('mixed-controls.npz')
 np.savez(out,x=chosen)
 report('ACCEPT',fraction=float(factors[ix]),peak=float(values[ix]),index=int(ix))
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(chosen.astype('<f8').tobytes()).hexdigest())
 pool.shutdown()
 audit(setup,grid,plan,chosen,1200,11,16)
if __name__=='__main__':main()
