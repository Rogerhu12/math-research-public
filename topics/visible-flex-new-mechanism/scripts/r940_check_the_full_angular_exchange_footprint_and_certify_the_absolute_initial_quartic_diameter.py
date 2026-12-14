"""An interval bound on the actual initial diameter and on the radius
of all original shoulder cells before paying a later position increment.
It leaves the input table and the uncorrected base of the tube test fixed.
"""
import inspect,os
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly

from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import b,polar_mesh,indices

def initialize(path):
 global table,R

 cfg,af=json.loads(Path(sys.argv[2]).read_text())['segments']
 assert cfg['first']==1 and cfg['last']==8 and af['first']==0 and af['last']==1
 assert cfg['pairs']==af['pairs'] and cfg['ids']==af['ids']
 q.initialize(af)
 for attr in ('fine','mesh','L','C','h','top','k0'):cfg[attr]=af[attr]
 b.cfg=cfg;b.coeff=c.coeff;b.models=c.models;b.waist_k=c.waist_k
 b.layers=b.local_coefficients(cfg,q.scale)
 b.ports=b.local_coefficients(cfg,q.scale,1)
 b.shorts=b.local_coefficients(cfg,q.scale,2)
 plan=[]
 for filename in ('compact-pulses.json','successive-1.json','successive-3.json'):
  plan.extend(json.loads(Path(filename).read_text(),parse_float=str))
 active=indices(plan)
 assert len(active)==1290
 x=np.load(path,allow_pickle=False)['x']
 assert x.shape==(285,5649) and np.isfinite(x).all()
 key=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
 assert key=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 report('COEFFICIENTS',digest=key,polar=float(np.max(abs(x[:,-3:]))))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 knots=[af['fine'][i] for i in ids];m=40
 X,Y,Z=[(O@x[284,:-3]).reshape(-1,m+3) for O in c.operators(knots,m,False)]
 assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[284,-1]==0.

 op=c.operators(knots,m,False)
 for M in op:assert np.max(np.diff(M.indptr))<=1 and np.all(abs(M.data)==1.)
 table=[(M@x[:,:-3].T).T.reshape(len(x),len(knots)+2,m+3) for M in op]
 # Keep only the radial spline transform. In each worker we subsequently
 # form only the four columns contributing to its current angular span.
 source=inspect.getsource(c.local_coefficients)
 source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
 source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
 env=dict(vars(c));exec(source,env)
 R=env['read_radial'](af,knots)
 assert R.nrows()==612 and R.ncols()==len(knots)+2
 s.polar=polar_mesh()
 s.tail=[[zero,zero,zero] for _ in range(72)]
 s.active=active
 s.reduced=None
 s.quartic_tail=[[c.exact(u)/q.scale for u in row[-3:]] for row in x]
 raw=inspect.getsource(s.panel).replace('def panel(j):','def bare_panel(j):')
 raw=raw.replace('c.panels(j,0,reduced,72)','[[[zero]]*1836]*72')
 exec(raw,vars(s))

cache={}
def radial_coefficients(index):
 if index in cache:return cache[index]
 def columns(x):
  return R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in x[:,index:index+4]])
 ans=[[columns(M[i]) for M in table] for i in range(1)]
 cache[index]=ans
 return ans


def initial_panel(j):
 # q.panel(j) starts with the physical endpoint X. Its first spatial
 # line follows three poses, two ports and three auxiliary positions.
 # The original affine compact terms with time interval (-1,...) are active here.
 idx=c.cfg['ids'][1:]+[18]
 X=c.full_panel(idx.index(0),j)
 D=c.panels(j,0,c.lines,1)[0]
 assert len(X)==len(D)==1836
 P=[(Poly(a)+Poly(b))*q.scale for a,b in zip(X,D)]
 h=c.cfg['h'];z=(2*j+1)*h
 u=c.waves(z,2,17,h)[2][0]
 u[-1]=c.waves(z+c.unit*h,2,17,h)[2][0][-1]
 a,b0,c0=s.quartic_tail[0]
 cosine=b0+Poly(u)*c0
 ix=j//6
 W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
 H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
 B=[(L*H).tolist() for L in radial_coefficients(ix)[0]]
 Y=[]
 for k in range(102):
  for l in range(3):
   for r in range(6):
    t=18*k+l*6+r
    f=Poly(B[l][6*k+r])
    if l==2:f+=a*s.polar[0][k][r]+s.polar[1][k][r]*cosine
    Y.append(P[t]+f*q.scale)
  for times,item in s.active.get((j,k),[]):
   if times[0]<0:
    assert times[0]==-1 and times[1]==0
    axis=item[3];delta=s.displacement(k,j,item)
    factor=s.amplitude(0,times)*q.scale
    for r,dv in enumerate(delta):
     t=18*k+6*axis+r
     Y[t]=Y[t]+dv*factor
 return P,Y

weights=[[(i,j,A(c.comb(5,i)*c.comb(5,j)*(1 if i==j else 2))/c.comb(10,k))
          for i in range(6) for j in range(i,6) if i+j==k] for k in range(11)]

def squared(P,k):
 p=P[18*k:18*k+18]
 return [sum((sum((p[i+m]*p[j+m] for m in (0,6,12)),Poly([zero]))*w
             for i,j,w in row),Poly([zero])) for row in weights]

def price(W,cut,depth,center,half):
 G=[]
 for f in W:
  # Evaluate the angular polynomial on this full interval.
  G.append(f(center+half*c.unit))
 def radial(B,d):
  if all(x<cut for x in B) or not d:return max(x.upper() for x in B)
  # Stop chasing a level already exceeded at a real endpoint.
  if B[0]>cut or B[-1]>cut:return max(x.upper() for x in B)
  first=[];last=[]
  while B:
   first.append(B[0]);last.append(B[-1])
   B=[(x+y)/2 for x,y in zip(B,B[1:])]
  return max(radial(first,d-1),radial(last[::-1],d-1))
 z=radial(G,8 if depth<=1 else 2)
 if z<cut or not depth:return z
 if G[0]>cut or G[-1]>cut:return z
 h=half/2
 return max(price(W,cut,depth-1,center-h,h),price(W,cut,depth-1,center+h,h))

def worker(t):
 j=t
 P,Y=initial_panel(j)
 rows=[]
 cut=A("1.49308")**2;limit=A("1.49322160")**2
 for k in range(102):
  z=price(squared(P,k),cut,3 if 48<=k<81 else 0,zero,one)
  if z<cut:
   rows.append([j,k,1,float(z.sqrt().upper())])
  else:
   y=price(squared(Y,k),limit,10,zero,one)
   assert y<A('1.493223')**2
   rows.append([j,k,2 if y<limit else 0,float(y.sqrt().upper())])
 return rows

def main():
 initialize(sys.argv[4])
 report("ACTIVE",entries=sum(int(times[0]<0) for request in s.active.values() for times,_ in request))
 rows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for block in pool.imap_unordered(worker,range(240)):
   rows.extend(block)
   if not len(rows)%4080:report('PROGRESS',cells=len(rows),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,*_ in rows)==[(j,k) for j in range(240) for k in range(102)]
 failures=[r for r in rows if r[2]==0]
 protected=[k for k in range(102) if all(m==1 for j,h,m,v in rows if k==h)]
 assert set(range(79))<=set(protected)
 edge=[r for r in rows if 112<=r[0]<128 and r[1] in (79,80) and r[2]!=1]
 report('EDGE',all_safe=not edge,entries=edge)
 data=json.dumps(sorted(rows),separators=(',',':')).encode()
 Path('radius.json').write_bytes(data)
 report('INITIAL',counts=Counter(r[2] for r in rows),protected=protected,fail=len(failures),
        unresolved=failures[:10],largest=max(rows,key=lambda r:r[-1]),
        near=[r for r in rows if 48<=r[1]<81 and r[2]!=1][:10],
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
