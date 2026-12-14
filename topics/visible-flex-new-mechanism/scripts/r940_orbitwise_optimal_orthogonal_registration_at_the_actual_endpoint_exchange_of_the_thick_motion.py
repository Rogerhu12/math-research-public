"""Sample the exact mirror-orbit displacement functional on two real families.
Evaluate the entire first octant, including both meridians and the waist.
All values returned by this file use floating point samples only.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import material,distinct


def evaluate(setup,grid,plan,selected,az,n):
 record={key:{} for key in selected}
 def charge(key,name,value,site,Y,Q):
  i,j=map(int,np.unravel_index(np.argmax(value),value.shape))
  worst=float(value[i,j])
  if name in record[key] and record[key][name][0]>=worst:return
  record[key][name]=[worst,[float(site.v[i]),float(site.phi[j])],Y[:,i,j].tolist(),Q[:,i,j].tolist()]
 digest=hashlib.sha256()
 total=0
 for lo in range(0,102,6):
  D=Domain(setup,setup.sites[lo:lo+7],az,n)
  G=basis(D,grid,False)
  # physical() includes the nonempty old corrections at vertex zero.
  l,t,F=next(physical(D,plan,1))
  assert l==0 and t==0.
  for key,z in selected.items():
   Y=F[0]+G.apply(z)[0]
   Q=Y[[1,0,2],:,::-1]
   assert np.min(Y*Q)>-1.e-12
   if lo==0:
    record[key]['axial']=float(Y[0,0,0]-Y[1,0,-1])
    record[key]['z_check']=float(np.max(abs(Y[2,0,:])))
   ds=np.sqrt(dot(Y-Q,Y-Q))
   charge(key,'orbit',ds,D.N,Y,Q)
   charge(key,'diameter',2.*np.sqrt(dot(Y,Y)),D.N,Y,Q)
   # Exclude small neighborhoods of the axial waist orbits.
   m=(D.N.v[:,None]>=.004)|((D.N.phi>=.025)&(D.N.phi<=np.pi/2-.025))[None,:]
   charge(key,'outside',np.where(m,ds,0.),D.N,Y,Q)
   charge(key,'height_only',np.abs(Y[2]-Q[2]),D.N,Y,Q)
   digest.update(ds.astype('<f8').tobytes())
  total+=int(np.prod(G.shape))
 report('OCTANT',az=az,n=n,points=total,prices=record,
        sha=digest.hexdigest(),elapsed=time.monotonic()-start,memory=memory())

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('cone-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='f33abd3f0362c2fa11b5e027233e160a27e2092929ce202cf0a9014941e4c470'
 assert u.shape==(72,5649)
 selected={'old72':u[0],'cone285':base[0]}
 for az,n in [(240,2),(480,4),(960,8)]:
  evaluate(setup,grid,plan,selected,az,n)
if __name__=='__main__':main()
