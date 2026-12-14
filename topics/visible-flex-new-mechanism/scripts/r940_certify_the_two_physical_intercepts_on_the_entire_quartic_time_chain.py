"""Rigorous two horizontal intercepts of the quartic movie.
All stored geometry coefficients are exact binary rationals. The mesh,
perimeter and presentation constants denote their written decimals.
"""
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
    Joint,operators)
import sys,hashlib,json
from pathlib import Path
import numpy as np
from flint import arb as A,arb_mat as Matrix,ctx
from math import comb
ctx.prec=176
pi=A.pi()
def exact(v):
 a,b=float(v).as_integer_ratio()
 return A(a)/b
def report(tag,**kw):print(tag,json.dumps(kw,default=str),flush=True)
def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites



def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']



def reload_midpoints():
 w,v=pin()
 q=Path('principal.npy')
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='05bf3c4f742320d7b9108e1d5da51333f7177b740ec40f97802db4062b9a0b68'
 z=np.load(q,allow_pickle=False)
 return w,v,z

def design(cfg,source,n,m):
 sites=source[-1]
 return dict(knots=sorted(set(cfg['knots'])|set(sites[::n])|{1}),angular=m)


def quarters():
 p=Path("quarters.npy")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='00ccda230d9f7a4e04bb983ac7b1bccb5296a6fc575bdb308e56880ec3c79fbf'
 return np.load(p,allow_pickle=False)

def restore():
 global coarse_trace
 def read(path,sha):
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 a=read('quartic-traces.npz','5d3cbb7fb7b7b0fe1fce11bc70c07f9d9413713f6538901113506911f76920bf')
 b=read('all-intervals.npz','509bd65b161499f8e6cadcf9f44971785a620d3576faea49268d983dfae2ed6a')
 c=read('endpoints.npz','9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650')
 coarse_trace=dict(zip(a['ids'],a['coeff']))
 trace=dict(zip(b['ids'],b['coeff']))
 return trace,c



def waist_integral(w,scale):
 n=256;d=14
 h=pi/(4*n)
 def jet(x):
  alpha=x
  turn=[A(1)]+[A(0) for _ in range(d-1)]
  for k,c in enumerate(w,1):
   u=(2*k*x).cos();v=(2*k*x).sin()
   alpha+=c*v/(2*k)
   turn[0]+=c*u
   for j in range(1,d):
    a=2*k*h/j
    u,v=-v*a,u*a
    turn[j]+=c*u
  s=[alpha.sin()];c=[alpha.cos()]
  for j in range(1,d+1):
   s.append(h*sum(turn[i]*c[j-1-i] for i in range(j))/j)
   c.append(-h*sum(turn[i]*s[j-1-i] for i in range(j))/j)
  return s,c
 p=np.array([A(0),A(0)],dtype=object)
 for i in range(n):
  m=(2*i+1)*h
  t=jet(m);b=jet(m+A(0,1)*h)
  for j in range(2):
   p[j]+=2*h*(sum(t[j][k]/(k+1) for k in range(0,d,2))+b[j][d]/(d+1))
 return np.array([q*scale for q in p],dtype=object)

def cubic(g,x,center=False):
 nodes=g["knots"];m=g["angular"]
 rad=A(str(nodes[1]));wide=A(str(nodes[2]))
 B=operators(nodes,m,center)
 n=B[0].shape[1]
 assert len(x)>=n
 p=[]
 for j,M in enumerate(B[:2]):
  assert np.max(np.diff(M.indptr))<=1 and np.all(abs(M.data)==1.)
  v=(M@x[:n]).reshape(len(nodes)+2,m+3)[:3,m*j:m*j+3]
  vals=[(exact(a)+4*exact(b)+exact(c))/6 for a,b,c in v]
  p.append((rad*(vals[0]+vals[2])+2*wide*vals[1])/(2*(rad+wide)))
 return np.array(p,dtype=object),n
def marks(g,x,center=False):
 a,n=cubic(g,x,center)
 assert n+(2 if center else 3)==len(x)
 return a

def originals(cfg,src):
 p,layers,_,_=src
 stage=dict(az=1,off=[0.],shift=.5)
 F=Joint(cfg,stage,p["rows"],float(p["K"]))
 result={}
 for M,x in zip(F.ims,F.unpack(p["x"])):
  z=M.header(x)
  coeff=[exact(y) for y in z[F.N.ns:F.N.ns+F.N.nw]]
  scale=exact(z[0]).exp()*A(str(F.N.C))
  result[M.id]=waist_integral(coeff,scale)
 for g,v in layers:
  at=0
  for key in cfg['ids']:
   w,n=cubic(g,v[at:],key==18)
   result[key]+=w
   at+=n
  assert len(v)==at
 assert len(result)==9
 return result

def controls(y):
 def num(a):return np.array([A(b) for b in a],dtype=object)
 # Quartic Bernstein coefficients recovered from the actual five nodes.
 U=[A(i)/4 for i in range(5)]
 T=Matrix([[comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)] for u in U])
 B=(T.inv()*Matrix([list(q) for q in y])).tolist()
 return np.asarray(B,dtype=object)
def restrict(B,t):
 # Right-hand subcurve, in the original order.
 rows=[]
 while len(B):
  rows.append(B[-1])
  B=np.array([[(1-t)*x+t*y for x,y in zip(a,b)] for a,b in zip(B,B[1:])],dtype=object)
 return np.asarray(rows[::-1],dtype=object)
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src=load_source(cfg)
 orig=originals(cfg,src)
 ids=cfg["ids"][1:]+cfg["ids"][:1]
 weights,first,second=reload_midpoints()
 q=quarters()
 trace,points=restore()
 small=design(cfg,src,4,52)
 large=design(cfg,src,3,80)
 order=sorted(ids,key=lambda i:float(orig[i][0]-orig[i][1]))
 assert order[0]==18 and order[-1]==0
 signed=[orig[i][::-1] for i in ids[:-1]]+[orig[i] for i in ids]
 endpoints={i:orig[i]+marks(large,points["pose"+str(i)],i==18) for i in ids}
 for i in ids:report('MARK',i=i,x=endpoints[i][0],y=endpoints[i][1])
 blocks=[]
 for j,(a,b) in enumerate(zip(order,order[1:])):
  Y=sum(np.array([exact(c)*z for z in p],dtype=object) for c,p in zip(weights[j],signed,strict=True))
  Y+=marks(small,first[j])+marks(large,second[j])
  Z=(3*orig[a]+6*Y-orig[b])/8+marks(small,q[j][0])
  V=(3*orig[b]+6*Y-orig[a])/8+marks(small,q[j][1])
  middle=[Z,Y,V]
  for k,p in enumerate(middle):
   if j in coarse_trace:p+=marks(small,coarse_trace[j][k])
   p+=marks(large,trace[j][k])
  B=controls([endpoints[a]]+middle+[endpoints[b]])
  D=4*(B[1:]-B[:-1])
  gap=B[:,0]-B[:,1]
  report('CONTROL',j=j,order=[a,b],x=min(float(x) for x in D[:,0]),y=max(float(x) for x in D[:,1]),
         both=all(x>A('.001') and y<A('-.001') for x,y in D),
         gain=all(x-y>A('.01') for x,y in D),
         positive=all(x>A('.1') and y>A('.1') for x,y in B),
         direction=all(x>A('.001') for x in gap[1:]))
  blocks.append(B)
 start=endpoints[0]
 T=restrict(blocks[7],A(1023)/1024)
 assert start[0]-start[1]>A('.89648')
 assert all(start[0]-y>A('.8962') and x-start[1]>A('.8962') for x,y in T)
 assert all(x>A('.001') and y<A('-.001') for x,y in 4*(T[1:]-T[:-1])*1024)
 assert all(x>A('1') and y>A('.1') and y<A('.9') for x,y in T)
 report('TERMINAL',dx=[str(start[0]-y) for x,y in T],dy=[str(x-start[1]) for x,y in T])
if __name__=='__main__':main()
