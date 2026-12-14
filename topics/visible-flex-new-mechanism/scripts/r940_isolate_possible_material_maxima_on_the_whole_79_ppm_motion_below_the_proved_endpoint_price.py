"""Full 77.64 ppm sublevel scan of the pinned 79 ppm physical motion.
Only certified sublevel cells are discarded. Every unsuccessful cell is
retained as a possible site of the true optimum over all times and directions.
"""
import os
import r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center as m
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,Path,A,one,zero,c,q,report,panel,curves,initialize,mp,time,start,Counter,json,hashlib)

def sweep(j):
 a=panel(j);b=panel(239-j)
 missed=[];stats=Counter()
 for k in range(102):
  data=m.raw(a,b,j,k)
  ok,s=m.verify(data,77.64)
  if not ok:missed.append(k)
  else:
   stats.update({'ok':1,'boxes':int(s['boxes']),'radial_tests':int(s['radial_tests'])})
   for ky in ('angular','radial','temporal','projection','restart'):
    stats[ky]=max(stats[ky],int(s[ky]))
 return j,missed,dict(stats)
def main():
 part=int(os.environ['PART'])
 assert 0<=part<3
 initialize(sys.argv[4])
 original=c.prepare
 def refined():
  a=c.csrc.replace('trial<19;trial++','trial<42;trial++').replace(':.9985)',':.9996)')
  a=a.replace('eps,I(0.),0,8,ct','eps,I(0.),0,10,ct')
  assert 'trial<42;' in a and ':.9996)' in a and 'eps,I(0.),0,10,ct' in a
  c.csrc=a
  original()
 c.prepare=refined
 m.prepare()
 out=[]
 work=list(range(part,120,3))
 with mp.get_context('fork').Pool(4) as pool:
  for j,missed,stats in pool.imap_unordered(sweep,work):
   assert stats['ok']+len(missed)==102
   out.append((j,missed,stats))
   report('ROW',j=j,missed=missed,stats=stats,count=len(out),elapsed=time.monotonic()-start)
 assert sorted(x[0] for x in out)==work
 data=json.dumps(sorted(out),sort_keys=True).encode()
 Path('sublevels.json').write_bytes(data)
 report('DONE',part=part,count=sum(x[2]['ok'] for x in out),
        pending=sum(len(x[1]) for x in out),sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
