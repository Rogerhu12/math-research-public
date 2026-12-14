"""The shifted forty-interval physical trajectory. Independent material and
curvature tests on exactly the same physical inputs, including all
cubic links. Failed cells are recorded individually.
"""
import r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center as m
import r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound as g
from r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,
 panel,curves,raw,verify)
import r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history as s
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import c,b,q,indices,polar_mesh

def initialize(path):

 cfg,af=json.loads(Path(sys.argv[2]).read_text())['segments']
 assert cfg['first']==1 and cfg['last']==8 and af['first']==0 and af['last']==1
 assert cfg['pairs']==af['pairs'] and cfg['ids']==af['ids']
 q.initialize(af)
 for attr in ('fine','mesh','L','C','h','top','k0'):cfg[attr]=af[attr]
 b.cfg=cfg;b.coeff=c.coeff;b.models=c.models;b.waist_k=c.waist_k
 b.layers=b.local_coefficients(cfg,q.scale)
 b.ports=b.local_coefficients(cfg,q.scale,1)
 b.shorts=b.local_coefficients(cfg,q.scale,2)
 plan=[]
 for filename in ('compact-pulses.json','successive-1.json','successive-3.json'):
  plan.extend(json.loads(Path(filename).read_text(),parse_float=str))
 active=indices(plan)
 assert len(active)==1290
 x=np.load(path,allow_pickle=False)['x']
 assert x.shape==(72,5649) and np.isfinite(x).all()
 key=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
 assert key=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 report('COEFFICIENTS',digest=key,polar=float(np.max(abs(x[:,-3:]))))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 knots=[af['fine'][i] for i in ids];m=40
 X,Y,Z=[(O@x[71,:-3]).reshape(-1,m+3) for O in c.operators(knots,m,False)]
 assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[71,-1]==0.
 # The local coefficient reader rotates the first field into last place.
 f=Path('one-layer.npz')
 np.savez(f,level0=np.roll(x[:,:-3],1,axis=0).ravel())
 data=dict(af,knots=knots,ids=[0]*72,corrections=[dict(add=[],angular=m)],
           sources=[{},dict(input=str(f),sha=hashlib.sha256(f.read_bytes()).hexdigest())])
 reduced=c.local_coefficients(data,q.scale)[0]
 polar=polar_mesh()
 tail=[[c.exact(v)/q.scale for v in row[-3:]] for row in x]

 s.reduced=reduced;s.polar=polar;s.tail=tail;s.active=active

def geometry(U,k,stats,fail):
 # Check all movement coefficients here with the larger
 # anisotropic position-only window and the new diameter limit.
 Z,aff,cub,B=U
 goal=A('.00014');top=0.
 for j,row in enumerate(B):
  v=sum(max(abs(p(c.unit)).upper() for p in block)**2 for block in row)
  d=v.sqrt()*q.scale
  if not d<goal:fail.append(('movement',j,str(d)))
  top=max(top,float(d.upper()))
 # The original curvature routine is unchanged. Its smaller
 # displacement window is replaced by the above independent check.
 g.run((Z,aff,cub,[]),k,stats,fail)
 return top

def worker(j):
 b=239-j;a=panel(j);d=panel(b)
 out=[]
 for k in range(102):
  U=raw(a,d,j,k)
  ceiling=0
  for level in (79,80,81,82,84,88,94):
   good,s=verify(U,level)
   if good:
    ceiling=level;break
  geo=[]
  for h,cell in ((j,a),(b,d)):
   z=Counter();bad=[]
   dist=geometry(curves(cell,k,h),k,z,bad)
   geo.append((h,dist,z,bad))
  out.append((j,k,ceiling,s,geo))
 return out

def main():
 initialize(sys.argv[4])
 # Compile a single interval library containing both entry points.
 m.cpp+=g.cpp
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.certify.restype=m.ctypes.c_int
 g.radius=m.c.native_data([A('.298672')])
 sector=int(sys.argv[5]);assert 0<=sector<2
 groups=[];total=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for values in pool.imap_unordered(worker,range(sector,120,2)):
   for j,k,ceiling,s,geo in values:
    if ceiling!=79:report('HIGH',j=j,k=k,ceiling=ceiling)
    for key in ('radial_tests','boxes'):total[key]+=s[key]
    for key in ('angular','radial','temporal','projection','restart'):total[key]=max(total[key],s[key])
    for h,dist,z,bad in geo:
     total['leaves']+=z['leaves']
     for key in ('angular','radial','time','extra'):total['focal_'+key]=max(total['focal_'+key],z[key])
     if bad:report('UNRESOLVED',j=h,k=k,bad=len(bad),errors=bad[:5])
   groups.extend(values)
   report('PART',j=j,done=len(groups),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,*_ in groups)==[(j,k) for j in range(sector,120,2) for k in range(102)]
 data=json.dumps(sorted(groups),sort_keys=True,separators=(',',':')).encode()
 Path('lifted-cell-%d.json'%sector).write_bytes(data)
 report('TOTAL',sector=sector,count=len(groups),levels=Counter(z[2] for z in groups),
        bad=sum(len(q[-1]) for z in groups for q in z[-1]),top=max(q[1] for z in groups for q in z[-1]),
        stats=total,sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
