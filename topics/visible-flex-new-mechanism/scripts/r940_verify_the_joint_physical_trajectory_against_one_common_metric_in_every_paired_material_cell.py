"""Test the common comparison tensor on every material cell.
At a paired cell test all 86 affine and all 56 cubic links
on the same Bernstein mesh. All high records remain explicit.
"""
import r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history as s
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start)

def worker(j):
 first=s.panel(j);second=s.panel(239-j)
 result=[];summary=Counter()
 for k in range(102):
  flat=s.bundle(first,second,j,k)
  limit,stats=s.check(flat,k,j,[87,88,89,90,91,92,94,98,106])
  result.append((j,k,limit))
  for key in ('radial','temporal','projection','angular'):
   summary[key]=max(stats[key],summary[key])
  summary['leaves']+=stats['leaves']
 return j,result,summary

def main():
 s.initialize(sys.argv[4]);s.prepare()
 sector=int(sys.argv[5]);assert 0<=sector<4
 groups=[];acc=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for j,items,stats in pool.imap_unordered(worker,range(sector,120,4)):
   for key in ('radial','temporal','projection','angular'):
    acc[key]=max(stats[key],acc[key])
   acc['leaves']+=stats['leaves']
   groups.extend(items)
   high=[(k,p) for _,k,p in items if not p or p>87]
   report('PART',j=j,done=len(groups),upper=max(p for _,_,p in items),
          high=high[:10],count=len(high),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,p in groups)==[(j,k) for j in range(sector,120,4) for k in range(102)]
 data=json.dumps(sorted(groups),separators=(',',':')).encode()
 Path('joint-%d.json'%sector).write_bytes(data)
 report('TOTAL',sector=sector,count=len(groups),levels=Counter(q for j,k,q in groups),
        stats=acc,sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
 for j,k,p in sorted(groups):
  if p>87 or not p:report('HIGH',j=j,k=k,ceiling=p)

if __name__=='__main__':main()
