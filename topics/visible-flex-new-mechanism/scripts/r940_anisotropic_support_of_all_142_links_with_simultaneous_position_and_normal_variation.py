"""Transfer the tube through a much larger position and normal window.
Choose a diagonal flow by sampling, then certify the fixed chosen
parameters with the original full-cover Arb support verifier.
"""
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import cross
import importlib.util
spec=importlib.util.spec_from_file_location("tube",sys.argv[3])
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
A=c.A;one=c.one
R=A('.30')

def choose(setup):
 # First select one diagonal weight shared by every link.
 # The cutoffs in this pass affect the choice only.
 levels=[.09,.07,.05,.04,.03,.024,.020,.016,.012,.010,.008,.006,.004,.003,.002,.001]
 bounds=[[.001,.999] for q in levels]
 for lo in range(0,len(setup.sites)-1,25):
  D=Domain(setup,setup.sites[lo:lo+26],240,2)
  for name,i,t,F,X,Z in D.visit(1):
   Y,U,V=F[:3];N=cross(V,U)
   N=N/np.sqrt(dot(N,N))
   z=(Y-.30*N)*N
   u=z[0]+z[1];v=z[2]
   H=Y-.60*N
   h=np.sqrt(dot(H[:2],H[:2]));k=abs(H[2])
   for q,b in zip(levels,bounds):
    if b[1]<=b[0]:continue
    x=u-q*(.1+h)-.30*q*q;y=v-q*k
    # x + beta y > 0
    if np.min(x+b[0]*y)<0.:
     mask=y>0.
     if mask.any():b[0]=max(b[0],float(np.max(-x[mask]/y[mask])))
     if np.min(x+b[0]*y)<-1.e-8 and b[0]>=b[1]:continue
    if np.min(x+b[1]*y)<0.:
     mask=y<0.
     if mask.any():b[1]=min(b[1],float(np.min(-x[mask]/y[mask])))
    if np.any((y==0.)&(x<=0.)):b[1]=-1.
  del D
 for q,(lo,hi) in zip(levels,bounds):
  if hi>lo:
   beta=float(np.round((lo+hi)*.5,7))
   normal=float(np.round(q*.60,6))
   report('CHOOSE',beta=beta,probe=q,lower=lo,upper=hi,normal=normal)
   return str(beta),str(normal)
 raise ValueError('No positive scalar interval')

def support(P,stats):
 def spatial(Q,n):
  F=[c.enclosure(sum([list(v) for v in row],[])) for row in zip(*Q)]
  U,V=F[3:6],F[6:9]
  W=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]
  sq=sum(u*u for u in W)
  if sq>0:
   root=sq.sqrt()
   N=[u/root for u in W]
   X=[c.actual*x for x in F[:3]]
   T=[p-R*w for p,w in zip(X,N)]
   H=[p-2*R*w for p,w in zip(X,N)]
   val=T[0]*N[0]+T[1]*N[1]+beta*T[2]*N[2]
   bound=(abs(H[0]).upper()**2+abs(H[1]).upper()**2+(beta*abs(H[2]).upper())**2).sqrt()
   if val>normal*(one/10+bound+R*normal):
    stats["verified"]+=1
    stats["depth"]=max(stats["depth"],n)
    return True
  if n>=11:return False
  sub=c.split_rad if n%3!=1 else c.split_time
  return all(spatial(y,n+1) for y in sub(Q))
 def test(a,b,k):
  v=a.union(b)
  Q=[[[p(v) for p in z] for z in F] for F in P]
  if spatial(Q,0):
   stats["angular"]=max(stats["angular"],k)
   return True
  if k>=5:return False
  m=(a+b)/2
  return test(a,m,k+1) and test(m,b,k+1)
 return test(-one,one,0)

def main():
 global beta,normal
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 selected=choose(Files(cfg,af))
 beta,normal=map(A,selected)
 assert beta>0 and beta<1 and normal>0
 c.support=support
 for i,cfg in enumerate(json.loads(Path(sys.argv[4]).read_text())['segments']):
  result=c.solve(cfg)
  del result['cut']
  result.update(weight=selected[0],normal=selected[1],radius='.30')
  data=json.dumps(result,sort_keys=True).encode()
  Path('tube-%d.json'%i).write_bytes(data)
  bad=result.pop('bad')
  report('FLOW',**result,fail=len(bad),example=bad[:4],sha256=hashlib.sha256(data).hexdigest(),
         elapsed=time.monotonic()-start)
  assert not bad
if __name__=='__main__':main()
