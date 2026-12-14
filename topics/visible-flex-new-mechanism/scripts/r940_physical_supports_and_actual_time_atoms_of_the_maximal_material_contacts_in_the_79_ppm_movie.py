"""Contacts of the real 79 ppm motion, with spatial supports and all active times."""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical,corrected
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

def main():
 global activate
 from concurrent.futures import ThreadPoolExecutor
 score_cells=kernel()
 pool=ThreadPoolExecutor(max_workers=4)
 def parallel(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,750):
   fut.append(pool.submit(score_cells,data+24*n*i,min(750,rows-i),n,cut,out+40*i))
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
 from scipy.spatial import cKDTree
 az,n,steps=960,8,10
 prev=71*steps+1
 h=az//2+1
 width=6
 base=np.zeros((143,u.shape[1]));base[::2]=u;base[1::2]=.5*(u[:-1]+u[1:])
 coords=[];scores=[];clocks=[];dirs=[];weights=[];lower=[];shapes=[]
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
  G=basis(D,grid,False);m=len(D.N.v)
  H=np.empty((m,h,2*prev,3))
  for i,t,F,Z in corrected(D,G,plan,base,steps):
   p=i*steps+int(round(t*steps))
   H[:,:,p],H[:,:,p+prev]=pack(F,G.mult)
  assert np.isfinite(H).all() and np.max(abs(H))<400.
  f=np.zeros((m,h,5))
  activate(H.ctypes.data,m*h,2*prev,goal,f.ctypes.data)
  x,y=np.where(f[:,:,2]>goal)
  for b in range(0,len(x),300):
   a,c=x[b:b+300],y[b:b+300]
   low,clock,rays,gamma=witness(H[a,c],f[a,c])
   coords.append(np.stack([D.N.v[a],D.N.phi[c]],axis=1))
   shapes.append(np.stack([r[a,c] for r in G.mult],axis=1))
   scores.append(f[a,c]);clocks.append(clock);dirs.append(rays);weights.append(gamma);lower.append(low*1.e6)
  report('BLOCK',lo=lo,m=m,above=len(x),count=sum(len(x) for x in scores),peak=f[:,:,2].max(),
      elapsed=time.monotonic()-start,memory=memory())
  del D,G,H,f
 pool.shutdown()
 X,S,T,V,K,L,G=[np.concatenate(z) for z in (coords,scores,clocks,dirs,weights,lower,shapes)]
 order=np.argsort(-S[:,2]);X,S,T,V,K,L,G=[z[order] for z in (X,S,T,V,K,L,G)]
 # Distances are search coordinates. All decisions need separate metric evaluations.
 xy=X*np.array([2.28,1.])
 for cut in [74.,75.,76.,76.5,77.,77.25,77.4,77.5,77.55]:
  if cut<goal:continue
  keep=S[:,2]>=cut
  Y=xy[keep]
  if not len(Y):continue
  ds={}
  tree=cKDTree(Y)
  for r in [.0005,.001,.002,.004,.008,.016,.032]:
   gone=np.zeros(len(Y),dtype=bool);q=0
   for i,row in enumerate(Y):
    if gone[i]:continue
    gone[tree.query_ball_point(row,r)]=True;q+=1
   ds[str(r)]=q
  tm=np.where(K[keep]!=0.,T[keep],-1)
  actual=tm[tm>=0]
  links=(actual%prev)//steps
  count=np.bincount(links,minlength=72)
  report('PRICE',cut=cut,n=int(keep.sum()),packing=ds,links=int((count>0).sum()),
   gap=int((links<43).sum()),off=int(((actual%prev)%steps>0).sum()),used=len(actual),four=int((np.count_nonzero(K[keep],axis=1)==4).sum()),
   vmin=X[keep,0].min(),vmax=X[keep,0].max(),phimin=X[keep,1].min(),phimax=X[keep,1].max())
 report('VERIFY',top=S[0,2],at=X[0].tolist(),active=L[0],both=bool(np.max(T[0])>=prev),
    gap=np.max(S[:,2]-L),count=len(X),elapsed=time.monotonic()-start,memory=memory())
 out=Path('contacts.npz')
 np.savez(out,points=X,scores=S,clock=T,rays=V,gamma=K,low=L,mult=G,steps=steps)
 report('HASH',sha=hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
