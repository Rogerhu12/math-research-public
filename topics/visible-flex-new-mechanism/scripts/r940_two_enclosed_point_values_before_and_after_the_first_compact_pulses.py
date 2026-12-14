"""Two actual lower bounds on the original and perturbed movies.
The widths of sampled peaks do not enter these strict inequalities.
"""
from r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links import (
 A,one,zero,sys,Path,report,json,hashlib,comb,c,initialize,panel,indices,trajectory)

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
 assert a[0][2]<0 and all(v>0 for row in b for v in row)
 report('WITNESS',j=j,k=k,link=link,lower=lo,upper=hi,
        det_lower=str(a[0][2]),det_upper=str(b[0][2]))
def main():
 initialize(json.loads(Path(sys.argv[2]).read_text()))
 assert c.cfg['fine'][76:78]==[.2665,.2903]
 data=Path(sys.argv[4]).read_bytes()
 assert hashlib.sha256(data).hexdigest()=='7343a10088f49df696a7457993d51c9b37bb906e92460626f14a84fcb0b137aa'
 active=indices(json.loads(data,parse_float=str))
 point({},86,76,37,zero,A(4)/5,A(47)/64,102.474,102.475)
 point(active,87,76,40,-one/4,A(7)/9,A(63)/64,99.623,99.624)
if __name__=='__main__':main()
