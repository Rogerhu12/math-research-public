"""Full geometry check over all 71 links and their reversed mirrors."""
from r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,
 initialize,panel,curves,prepare,run)
def worker(j):
 raw=panel(j);rows=[]
 for k in range(102):
  stats=Counter();fail=[]
  d=run(curves(raw,k,j),k,stats,fail)
  rows.append((j,k,d,stats,fail))
 return rows
def main():
 initialize(sys.argv[4]);prepare()
 sector=int(sys.argv[5]);assert 0<=sector<4
 groups=[];total=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for values in pool.imap_unordered(worker,range(sector,240,4)):
   for j,k,d,s,fail in values:
    total['leaves']+=s['leaves']
    for key in ('angular','radial','time','extra'):total[key]=max(total[key],s[key])
    if fail:report('UNRESOLVED',j=j,k=k,bad=len(fail),errors=fail[:5])
   groups.extend(values)
   report('PART',j=j,done=len(groups),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,d,s,e in groups)==[(j,k) for j in range(sector,240,4) for k in range(102)]
 data=json.dumps(sorted(groups),sort_keys=True,separators=(',',':')).encode()
 Path('all-geometry-%d.json'%sector).write_bytes(data)
 report('TOTAL',sector=sector,count=len(groups),bad=sum(len(e) for j,k,d,s,e in groups),
        top=max(d for j,k,d,s,e in groups),stats=total,
        sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
