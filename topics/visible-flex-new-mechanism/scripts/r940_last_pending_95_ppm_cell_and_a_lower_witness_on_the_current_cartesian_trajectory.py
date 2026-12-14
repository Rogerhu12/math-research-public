"""Finish the sole 96-ceiling cell at 95 and check an actual
material value on the new physical initial position.
"""
from collections import Counter
from r940_refine_the_persistent_material_ceilings_including_endpoint_pulses import indices
from r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links import (
 A,one,zero,sys,Path,report,json,hashlib,comb,c,initialize,panel,trajectory,prepare)

def evaluate(bern,x,u):
 n=len(bern)-1
 return sum(comb(n,i)*u**i*(1-u)**(n-i)*p(x) for i,p in enumerate(bern))

def point(active,j,k,link,x,u,t,lo,hi):
 data,_=trajectory(panel(j),k,j,active.get((j,k),[]))
 assert len(data)==3+43*9
 W=[evaluate(r,x,u) for r in data[:3]]
 D=[]
 for l in range(3):
  a,b,d=[evaluate(data[3+9*link+i*3+l],x,u) for i in range(3)]
  D.append((1-t)**2*a+2*t*(1-t)*b+t**2*d)
 def margins(level):
  s=A(str(level))/1000000
  out=[]
  for sign in (1,-1):
   a,b,d=[s*w+sign*y for w,y in zip(W,D)]
   out.append((a,d,a*d-b*b))
  return out
 a=margins(lo);b=margins(hi)
 assert any(row[2]<0 for row in a) and all(v>0 for row in b for v in row)
 report('WITNESS',j=j,k=k,link=link,lower=lo,upper=hi,
        det_lower=[str(z[2]) for z in a],det_upper=[str(z[2]) for z in b])

def main():
 initialize(json.loads(Path(sys.argv[2]).read_text()))
 prepare()
 plan=[]
 for path in sys.argv[4:]:
  data=Path(path).read_bytes()
  report('SOURCE',file=path,sha=hashlib.sha256(data).hexdigest())
  plan.extend(json.loads(data,parse_float=str))
 active=indices(plan)
 assert len(active)==1290 and c.cfg['fine'][78:80]==[.292,.309]
 point(active,110,78,0,-one/2,A(2)/9,zero,94.371,94.372)
 data,_=trajectory(panel(79),71,79,active.get((79,71),[]))
 c.cfg.update(depth_max=13,refine=9)
 c.bounds=[c.native_data([A(95)/1000000,zero])]
 bad=[];stats=Counter()
 passed,mode=c.check(data,71,79,stats,bad)
 report('LAST',passed=passed,stats=stats,bad=bad[:5])
 assert passed
if __name__=='__main__':main()
