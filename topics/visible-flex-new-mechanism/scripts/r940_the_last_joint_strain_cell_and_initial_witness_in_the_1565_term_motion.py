"""Refine every pending contact ceiling and enclose an actual
point with large strain on the new initial surface.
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
 assert len(active)==3754 and sum(len(obj['terms']) for obj in plan)==1565
 point(active,111,74,0,-A(3)/5,A(4)/17,zero,'92.032','92.033')
 for j,k in [(110,74),(110,76),(111,74)]:
  data,_=trajectory(panel(j),k,j,active.get((j,k),[]))
  c.cfg.update(depth_max=14,refine=11)
  c.bounds=[c.native_data([A(p)/1000000,zero]) for p in ['92.05','92.1','92.15','92.25','92.5','93']]
  bad=[];stats=Counter()
  passed,mode=c.check(data,k,j,stats,bad)
  report('LAST',j=j,k=k,passed=passed,mode=mode,stats=stats,bad=bad[:5])
  assert passed
if __name__=='__main__':main()
