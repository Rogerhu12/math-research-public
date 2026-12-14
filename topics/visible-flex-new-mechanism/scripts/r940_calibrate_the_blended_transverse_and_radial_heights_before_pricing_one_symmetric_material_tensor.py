"""Retain the physical changes learned independently with the radial
and transverse bases. Combine their actual heights before calibration.
Keep one symmetric tensor throughout and retest each point of the
position segment including both endpoints on the same spatial grids."""
from r940_transverse_physical_height_with_mirror_compatible_normal_interpolation_and_four_integral_recoveries import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 field_data,normal_field,jetproduct,stretch,velocity,physical,present,memory)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import common_tensor

clocks=[0,60,70,109,120]
ts=[0.,.25,.5,.75,1.]

def check(setup,old,plan,x,params,ref,common,warm,radial,transverse,scales,n,az):
 D,data=input_poses(setup,old,plan,x,clocks,n,az,params)
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 h=N[0].shape[1]
 out=[]
 for i,(k,Y) in enumerate(zip(clocks,data)):
  field=normal_field(D,Y)
  values=np.stack([stretch(y) for y in Y])
  records=[]
  for j,t in enumerate(ts):
   # Radial coefficient of the transverse update is held at the
   # original radial solution. Its last h entries are normal heights.
   u=radial[i];v=transverse[i]
   b=(1.-t)*u[-h:]+t*warm[i,-h:]
   c=(1.-t)*u+t*v
   c[-h:]=t*v[-h:]
   aux=(jetproduct(N,b,values),field)
   if n==8:
    z,_,delta=physical(D,N,c[-h:],Y,None,aux)
    if j==0 or j+1==len(ts):assert np.max(abs(scales[i,j]-z))<1.e-11
    scales[i,j]=z
    del _,delta
   row=present(k,D,T,N,c,Y,scales[i,j],ref,common,aux)
   del aux
   records.append(row)
  del field,values
  y=np.array(records)
  m=int(np.argmin(y[:,1]+1.e6*np.maximum(0.,-y[:,4])))
  report('BLEND',clock=k*.5,n=n,az=az,prices=y[:,1].tolist(),margin=y[:,4].tolist(),
       displacement=y[:,5].tolist(),det=float(y[:,8].min()),best=ts[m],location=y[m,2:4].tolist(),
       position=y[[0,-1],2:4].tolist(),memory=memory(),elapsed=time.monotonic()-start)
  out.append(y)
 return np.asarray(out)
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 which=[0,6,8,18,44,48,75,90,142]

 path=Path('quarter-interior.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='16cf664b47df1e58d266de9fb1d26fc4e7bd5f01694d8a5889398518d7cb0811'
 with np.load(path,allow_pickle=False) as P:
  params=P['params'];weights=P['controls'];assert list(P['which'])==which

 path=Path('hermite-center.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='793af97adad1875fbb03fd5829981c45737b1ed36eb614ec668116d006c7f4a2'
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 with np.load(path,allow_pickle=False) as P:ref,common=common_tensor(D,data[-1],P)
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained']
 params=params[clocks]
 def restore(name,digest):
  file=Path(name)
  assert hashlib.sha256(file.read_bytes()).hexdigest()==digest
  with np.load(file,allow_pickle=False) as P:
   assert np.array_equal(P['params'],params) and list(P['clocks'])==clocks
   return P['controls'],P['calibration']
 warm,_=restore('parent-graphs.npz','84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f')
 radial,u=restore('radial.npz','57cc3e6dfda3e704fd097f18eb07a5e3892cd70d909ee99065a1d05b5738cef3')
 transverse,v=restore('transverse.npz','82d69a9146607c4e83a9bf9d5aee3f0e20f2803b6c08f157aa9fdcb97967ef75')
 scales=np.zeros((len(clocks),len(ts),4))
 scales[:,0]=u;scales[:,-1]=v
 tests=np.array([check(setup,old,plan,x,params,ref,common,warm,radial,transverse,scales,n,a)
                 for n,a in [(8,960),(5,720),(7,1200),(9,960),(10,960),(11,1200)]])
 path=Path('retested.npz')
 np.savez(path,tests=tests,scales=scales,params=params,ts=ts)
 for k,y in enumerate(tests.transpose(1,0,2,3)):
  score=y[:,:,1].max(axis=0);margin=y[:,:,4].min(axis=0)
  m=int(np.argmin(score+1.e6*np.maximum(0.,-margin)))
  report('CHOICE',clock=.5*clocks[k],prices=score.tolist(),margin=margin.tolist(),best=ts[m],
         value=float(score[m]),movement=float(y[:,m,5].max()),slope=float(y[:,m,6].max()))
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        tests=hashlib.sha256(tests.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()