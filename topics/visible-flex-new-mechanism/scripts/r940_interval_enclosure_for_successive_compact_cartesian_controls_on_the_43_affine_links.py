"""Enclose actual Cartesian positions after adding compact physical
controls. Use the true middle metric and test every affine time.
Only cells meeting changed supports are rechecked. The complementary
cell ceilings are produced in the earlier four-sector sweep.
"""
import sys,json,hashlib,time,ctypes
from math import comb
from collections import Counter
from pathlib import Path
import numpy as np
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw),flush=True)
import importlib.util,multiprocessing as mp
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly
spec=importlib.util.spec_from_file_location('certified_poses',sys.argv[3])
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
one=A(1);zero=A(0);unit=A(0,1)
def initialize(af):
 global scale
 c.cfg=cfg=af
 u=Path(cfg['sources'][1]['input'])
 u.write_bytes(Path('joined.npz').read_bytes())
 p=Path(cfg['sources'][0]['input'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
 raw=np.load(p,allow_pickle=False)
 V,c.waist_k,K,n=c.bycontrol(cfg,raw)
 cfg['L']=A(str(cfg['length']));C=cfg['C']=A(str(cfg['perimeter_scale']))
 cfg['fine']=sorted(set(cfg['knots']+sum([s['add'] for s in cfg['corrections']],[])))
 cfg['mesh']=[A(str(z)) for z in cfg['fine']]
 cfg['k0']=one;scale=c.exact(raw['x'][0]).exp()
 cfg['R1']=A(str(cfg['R']))/scale
 cfg['eps']=A(str(cfg['limit']));cfg['radius']=A(str(cfg['outer']))/scale
 cfg['top']=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n)
 c.coeff=[c.bernstein(cfg,v[n:],K) for v in V]
 nt=cfg['quadrant'];d=cfg['order']
 assert nt==240 and len(cfg['mesh'])==103
 cfg['h']=c.pi/(4*nt)
 c.models=[c.angles(zero,v[:n],cfg['top'],2*nt,d,C) for v in V]
 c.layers=c.local_coefficients(cfg,scale)
 c.ports=c.local_coefficients(cfg,scale,1)
 c.shorts=c.local_coefficients(cfg,scale,2)
 c.lines=c.local_coefficients(cfg,scale,3)
 report('PREPARED',elapsed=time.monotonic()-start)

FOCAL=r'''
// Layout [affine endpoint][5 vectors][3 components][6 controls].
bool test_focal(const I* p,I b){
 I v[15];
 for(int i=0;i<15;i++){
  I a=p[6*i];
  for(int l=0;l<2;l++)for(int j=0;j<6;j++)a=unite(a,p[l*90+i*6+j]);
  v[i]=a;
 }
 I* w=v+3;
 I n[]={v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]};
 auto dot=[](const I* u,const I* w){return u[0]*w[0]+u[1]*w[1]+u[2]*w[2];};
 I d=dot(n,n);
 if(d.l<=0)return false;
 I s=rt(d),E=s*dot(v,v),F=s*dot(v,w),G=s*dot(w,w);
 I P=b*dot(n,v+6),Q=b*dot(n,v+9),D=b*dot(n,v+12);
 return pos(E-P,F-Q,G-D)&&pos(E+P,F+Q,G+D);
}
bool split_focal(const I* p,I b,int d,int t,long long* counts){
 if(test_focal(p,b)){
   ++counts[0];
   counts[1]=max(counts[1],(long long)d);
   counts[2]=max(counts[2],(long long)t);
   return true;
 }
 // The heuristic only chooses where to subdivide. A failed
 // choice always leads to a fresh angular split or a failure.
 double ar=0.,at=0.,aw=0.;
 for(int i=0;i<90;i++){
  at=max(at,std::abs(mid(p[i+90])-mid(p[i])));
  for(int k:{i,i+90}){
   aw=max(aw,p[k].h-p[k].l);
   ar=max(ar,std::abs(mid(p[k])-mid(p[k-i%6])));
  }
 }
 if(std::max(ar,at)<aw*.25)return false;
 I l[180],r[180];
 if(ar>at){
  if(d>=11)return false;
  for(int j=0;j<180;j+=6)divide(p+j,l+j,r+j,6,1);
  ++d;
 }else{
  if(t>=9)return false;
  for(int j=0;j<90;j++)divide(p+j,l+j,r+j,2,90);
  ++t;
 }
 return split_focal(l,b,d,t,counts)&&split_focal(r,b,d,t,counts);
}
extern "C" int local_focal(const double* x,const double* b,long long* counts){
 I p[180];
 for(int i=0;i<180;i++){
  assert(std::isfinite(x[2*i])&&std::isfinite(x[2*i+1])&&x[2*i]<=x[2*i+1]);
  p[i]=I(x[2*i],x[2*i+1]);
 }
 return split_focal(p,I(b[0],b[1]),0,0,counts);
}
'''

def prepare():
 global focal,radius
 c.csrc+=FOCAL
 c.prepare()
 focal=ctypes.CDLL('./guard.so').local_focal
 focal.argtypes=[ctypes.c_void_p]*3
 focal.restype=ctypes.c_int
 radius=c.native_data([A('.2986652')])
 c.cfg.update(refine=2,depth_max=11)
 c.bounds=[c.native_data([A(q)/1000000,zero]) for q in [96,98,99,100]]
def cubic(x,knots,panel,ids):
 # A single cubic basis function. panel is a full mesh cell
 # between knots number i and i+1, both boundaries allowed.
 i=max(j for j,k in enumerate(ids) if k<=panel)
 assert i<4 and panel+1<=ids[i+1]
 def basis(j,k):
  if not k:return one if i==j else zero
  a=(x-knots[j])*(one/(knots[j+k]-knots[j]))
  b=(-x+knots[j+k+1])*(one/(knots[j+k+1]-knots[j+1]))
  return a*basis(j,k-1)+b*basis(j+1,k-1)
 return basis(0,3)

def amplitude(t,block):
 a,b,d,e=block
 if t<=a or t>=e:return zero
 if t<=b:return A(t-a)/(b-a)
 if t>=d:return A(e-t)/(e-d)
 return one

def indices(plan):
 active={}
 total=zero
 for request in plan:
  times=request['time']
  a,b,d,e=times;assert 0<=a<b<=d<e<=43
  for item in request['terms']:
   kind,nodes,col,axis,amp=item
   assert len(col)==5 and 0<col[0]<col[-1]<240
   assert all(x<y for x,y in zip(col,col[1:]))
   assert all(x<y for x,y in zip(nodes,nodes[1:]))
   assert 0<=nodes[0]<=nodes[-1]<102
   assert axis in [0,1,2]
   if kind=='odd':
    assert len(nodes)==1 and nodes[-1]>0 and axis==2
   elif kind=='flat':
    assert len(nodes)==2 and axis<2
   else:
    assert kind=='bump' and len(nodes)==5 and nodes[0]>0
   total+=abs(A(str(amp)))*A('1e-9')*(4 if kind=='odd' else 1)
   for j in range(col[0],col[-1]):
    for k in range(nodes[0] if kind=='bump' else 0,nodes[-1]):
     active.setdefault((j,k),[]).append((times,item))
 assert total<A('.000107')
 report('WINDOW',sum_bound=str(total),cells=len(active))
 return active

def displacement(k,j,item):
 kind,nodes,col,axis,amp=item
 U=c.cfg['mesh']
 x=Poly([A(j)+one/2,one/2])
 factor=cubic(x,list(map(A,col)),j,col)*(A(str(amp))*A('1e-9')/scale)
 u=[A(2*i+1)/12 for i in range(6)]
 M=Matrix([[comb(5,l)*t**l*(1-t)**(5-l) for l in range(6)] for t in u]).inv()
 a,b=U[k:k+2]
 def sample(x):
  if kind=='bump':return cubic(x,[U[h] for h in nodes],k,nodes)
  if kind=='odd':
   y=x/U[nodes[0]]
   return y*(1-y)**3*(1+3*y)
  if k<nodes[0]:return one
  p,q=[U[h] for h in nodes]
  y=(x-p)/(q-p)
  return 1-10*y**3+15*y**4-6*y**5
 V=M*Matrix([[sample(a+(b-a)*t)] for t in u])
 return [factor*V[l,0] for l in range(6)]

def panel(j):
 ids=c.cfg['ids'][1:]+[18]
 poses=[c.full_panel(ids.index(i),j) for i in (0,2,18)]
 ports=c.panels(j,0,c.ports,2)
 aux=c.panels(j,0,c.shorts,3)
 vert=c.panels(j,0,c.lines,len(c.lines[1]))
 return poses+ports+aux+vert

def fields(X,k):
 h=(c.cfg['mesh'][k+1]-c.cfg['mesh'][k])*c.cfg['L']
 a=one/(c.cfg['h']*c.cfg['C'])
 meridian=lambda f:[c.grad(z,h) for z in f]
 angular=lambda f:[[p.derivative()*a for p in z] for z in f]
 U=meridian(X);V=angular(X)
 jet=X+U+V
 controls=[]
 for z in U+V+meridian(U)+angular(U)+angular(V):
  while len(z)<6:z=c.elevate(z)
  assert len(z)==6
  controls.extend(p*scale for p in z)
 assert len(controls)==90
 return jet,c.metric(jet),controls

def trajectory(raw,k,j,requests):
 def read(M):
  return [[Poly(r) for r in M[18*k+6*i:18*k+6*(i+1)]] for i in range(3)]
 X,Y,Z,U,V,G,H,J,*D=map(read,raw)
 W=fields(Z,k)[1]
 F=[c.lincomb(X,Y,D[0],zero)]
 first=X
 for w in range(4):
  last=Y if w==3 else c.combine(X,Y,U,V,[G,H,J][w],A(w+1)/4)
  for t in c.cfg['gridtime'][w][1:]:
   i=len(F)
   end=c.lincomb(first,last,D[i],t)
   if 13<=k<17 and (i==32 and 2<=j<6 or i==41 and 10<=j<14):
    # With three components push_vertex returns just the three positions.
    end=c.push_vertex(j,k,i,end,0)
   F.append(end)
  first=last
 assert len(F)==len(D)==44
 changed=set()
 for times,item in requests:
  axis=item[3]
  delta=displacement(k,j,item)
  for i in range(times[0]+1,times[-1]):
   weight=amplitude(i,times)
   F[i][axis]=[p+q*weight for p,q in zip(F[i][axis],delta)]
   changed.update((i-1,i))
 data=W[:];blocks=[]
 for i,x in enumerate(F):
  J,G,B=fields(x,k)
  if i:
   data+=c.gram(P,J,W,T,G)
   if i-1 in changed:blocks.append((i-1,L+B))
  P,T,L=J,G,B
 return data,blocks
def guard(controls,stats):
 def recurse(x,y,depth):
  iv=x.union(y)
  data=c.native_data(p(iv) for p in controls)
  counter=np.zeros(3,dtype=np.int64)
  if focal(data.ctypes.data,radius.ctypes.data,counter.ctypes.data):
   stats['focal_boxes']+=int(counter[0])
   stats['focal_angle']=max(stats['focal_angle'],depth)
   stats['focal_radial']=max(stats['focal_radial'],int(counter[1]))
   stats['focal_time']=max(stats['focal_time'],int(counter[2]))
   return True
  if depth>=11:return False
  m=(x+y)/2
  return recurse(x,m,depth+1) and recurse(m,y,depth+1)
 return recurse(-one,one,0)

def worker(j):
 raw=panel(j)
 stats=Counter();bad=[];output=[]
 for (q,k),records in sorted(active.items()):
  if q!=j:continue
  data,blocks=trajectory(raw,k,j,records)
  ok,mode=c.check(data,k,j,stats,bad)
  for i,controls in blocks:
   stats['focal_links']+=1
   if not guard(controls,stats):
    bad.append([j,k,'focal',i]);ok=False
  output.append([j,k,[96,98,99,100][mode] if ok else 0])
 return j,output,stats,bad

def main():
 global active
 af=json.loads(Path(sys.argv[2]).read_text())
 plan=[]
 for path in sys.argv[4:]:
  source=Path(path).read_bytes()
  report('SOURCE',file=path,sha=hashlib.sha256(source).hexdigest())
  plan.extend(json.loads(source,parse_float=str))
 active=indices(plan);assert active
 initialize(af);prepare()
 angles=sorted(set(j for j,k in active))
 output=[];bad=[];counts=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for j,rows,s,trouble in pool.imap_unordered(worker,angles):
   for key in ('angular','radial','temporal','focal_angle','focal_radial','focal_time'):
    counts[key]=max(counts[key],s.pop(key,0))
   counts.update(s)
   report('PANEL',j=j,cells=len(rows),trouble=len(trouble),example=trouble[:2],
          elapsed=time.monotonic()-start)
   output+=rows;bad+=trouble
 assert [(j,k) for j,k,e in sorted(output)]==sorted(active)
 data=json.dumps(sorted(output),separators=(',',':')).encode()
 Path('updated-cells.json').write_bytes(data)
 report('CERTIFIED',cells=len(output),bad=len(bad),levels=Counter(v for j,k,v in output),
        counts=counts,sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
 for row in bad[:25]:report('UNRESOLVED',record=row)
if __name__=='__main__':main()
