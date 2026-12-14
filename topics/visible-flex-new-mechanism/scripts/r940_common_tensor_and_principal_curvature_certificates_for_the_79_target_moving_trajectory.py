"""All cells of the next shifted trajectory. Independent material and
curvature tests on exactly the same physical inputs, including all
cubic links. Failed cells are recorded individually.
"""
import r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center as m
import r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound as g
from r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,
 initialize,panel,curves,raw,verify)

def worker(j):
 b=239-j;a=panel(j);d=panel(b)
 out=[]
 for k in range(102):
  U=raw(a,d,j,k)
  ceiling=0
  for level in (85,86,88,90,94):
   good,s=verify(U,level)
   if good:
    ceiling=level;break
  geo=[]
  for h,cell in ((j,a),(b,d)):
   z=Counter();bad=[]
   dist=g.run(curves(cell,k,h),k,z,bad)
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
 g.radius=m.c.native_data([A('.2986652')])
 sector=int(sys.argv[5]);assert 0<=sector<4
 groups=[];total=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for values in pool.imap_unordered(worker,range(sector,120,4)):
   for j,k,ceiling,s,geo in values:
    if ceiling!=85:report('HIGH',j=j,k=k,ceiling=ceiling)
    for key in ('radial_tests','boxes'):total[key]+=s[key]
    for key in ('angular','radial','temporal','projection','restart'):total[key]=max(total[key],s[key])
    for h,dist,z,bad in geo:
     total['leaves']+=z['leaves']
     for key in ('angular','radial','time','extra'):total['focal_'+key]=max(total['focal_'+key],z[key])
     if bad:report('UNRESOLVED',j=h,k=k,bad=len(bad),errors=bad[:5])
   groups.extend(values)
   report('PART',j=j,done=len(groups),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,*_ in groups)==[(j,k) for j in range(sector,120,4) for k in range(102)]
 data=json.dumps(sorted(groups),sort_keys=True,separators=(',',':')).encode()
 Path('physical-sector-%d.json'%sector).write_bytes(data)
 report('TOTAL',sector=sector,count=len(groups),levels=Counter(z[2] for z in groups),
        bad=sum(len(q[-1]) for z in groups for q in z[-1]),top=max(q[1] for z in groups for q in z[-1]),
        stats=total,sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
