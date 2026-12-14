"""Exact-rational control interpretation of the 72 smooth corrections.
Affine and cubic patches on the same fine radial mesh. The three polar
amplitudes use a C2 quintic Hermite lift with the requested pole jets.
"""
import importlib.util
from r940_refine_the_persistent_material_ceilings_including_endpoint_pulses import (
 c,q,sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,indices,fields)
from r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links import (
 Poly,Matrix,displacement,amplitude)
spec=importlib.util.spec_from_file_location("cubic",sys.argv[1])
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)

def polar_mesh():
 v=Poly([zero,one]);L=c.cfg['L']
 w=(v-A('.58'))*(one/A('.33'))
 smooth=10*w**3-15*w**4+6*w**5
 def end(x,k,g):
  f=Poly([zero]) if k<=.58 else g if k>=.91 else g*smooth
  h=f.derivative()
  return f(x),h(x),h.derivative()(x)
 def interp(g,i):
  a,z=c.cfg['mesh'][i:i+2];h=z-a
  y,d,e=end(a,c.cfg['fine'][i],g)
  Y,D,E=end(z,c.cfg['fine'][i+1],g)
  return [y,y+h*d/5,y+2*h*d/5+h*h*e/20,Y-2*h*D/5+h*h*E/20,Y-h*D/5,Y]
 return [[interp(g,i) for i in range(102)] for g in (Poly([one]),(one-v)**2*(L*L/2))]

def initialize(path):
 global reduced,polar,tail,active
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
 assert x.shape==(72,1629) and np.isfinite(x).all()
 key=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
 report('COEFFICIENTS',digest=key,polar=float(np.max(abs(x[:,-3:]))))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 knots=[af['fine'][i] for i in ids];m=20
 X,Y,Z=[(O@x[71,:-3]).reshape(-1,m+3) for O in c.operators(knots,m,False)]
 assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[71,-1]==0.
 # The local coefficient reader rotates the first field into last place.
 f=Path('one-layer.npz')
 np.savez(f,level0=np.roll(x[:,:-3],1,axis=0).ravel())
 data=dict(af,knots=knots,ids=[0]*72,corrections=[dict(add=[],angular=m)],
           sources=[{},dict(input=str(f),sha=hashlib.sha256(f.read_bytes()).hexdigest())])
 reduced=c.local_coefficients(data,q.scale)[0]
 polar=polar_mesh()
 tail=[[c.exact(v)/q.scale for v in row[-3:]] for row in x]

def panel(j):
 ids=c.cfg['ids'][1:]+[18]
 poses={i:b.full_panel(ids.index(i),j) for i in ids if i!=0}
 gaps=[]
 for p in sorted(range(1,8),key=lambda p:c.cfg['pairs'][p]):
  a,z=c.cfg['pairs'][p]
  gaps.append([poses[a],poses[z]]+b.panels(j,p-1,b.ports,2)+b.panels(j,p-1,b.shorts,11))
 h=c.cfg['h'];x=(2*j+1)*h
 u=c.waves(x,2,17,h)[2][0]
 u[-1]=c.waves(x+c.unit*h,2,17,h)[2][0][-1]
 return q.panel(j),gaps,c.panels(j,0,reduced,72),Poly(u)


def curves(raw,k,j):
 def read(M):
  return [[Poly(r) for r in M[18*k+6*i:18*k+6*(i+1)]] for i in range(3)]
 affine,gaps,shifts,cosine=raw
 X,Y,Z,U,V,G,H,J,*D=map(read,affine)
 B=list(map(read,shifts))
 assert len(B)==72
 for row,(a,b0,c0) in zip(B,tail):
  col=b0+c0*cosine
  row[2]=[f+a*p+v*col for f,p,v in zip(row[2],polar[0][k],polar[1][k])]
 for times,item in active.get((j,k),[]):
  axis=item[3]
  delta=displacement(k,j,item)
  for i in range(times[0]+1,times[-1]):
   weight=amplitude(i,times)
   B[i][axis]=[p+t*weight for p,t in zip(B[i][axis],delta)]
 def add(F,C):
  return [c.zipadd(v,t) for v,t in zip(F,C)]
 F=[c.lincomb(X,Y,D[0],zero)]
 first=X
 for w in range(4):
  last=Y if w==3 else c.combine(X,Y,U,V,[G,H,J][w],A(w+1)/4)
  for t in c.cfg['gridtime'][w][1:]:
   i=len(F)
   end=c.lincomb(first,last,D[i],t)
   if 13<=k<17 and (i==32 and 2<=j<6 or i==41 and 10<=j<14):
    end=c.push_vertex(j,k,i,end,0)
   F.append(end)
  first=last
 assert len(F)==len(D)==44
 aff=[add(f,g) for f,g in zip(F,B)]
 cub=[]
 for items in gaps:
  X,Y,U,V,*aux=map(read,items)
  first=X
  for w in range(4):
   last=Y if w==3 else c.combine(X,Y,U,V,aux[w],A(w+1)/4)
   idx=43+len(cub)
   P=b.controls(first,last,aux[3+2*w],aux[4+2*w])
   Z0=B[idx];Z1=B[idx+1]
   E=[[[(x*(3-i)+y*i)*(one/3) for x,y in zip(a,d)] for a,d in zip(Z0,Z1)] for i in range(4)]
   cub.append([add(x,y) for x,y in zip(P,E)])
   first=last
 assert len(cub)==28
 return Z,aff,cub,B

def jets(X,k):
 # At the last cell cancel the angular pole factor.
 h=c.cfg['mesh'][k+1]-c.cfg['mesh'][k]
 U=[c.grad(v,h*c.cfg['L']) for v in X]
 V=[[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in v] for v in X]
 if k==101:V=[c.down(v,h) for v in V]
 return X+U+V

def difference(A,B):return [c.zipsub(v,w) for v,w in zip(A,B)]
def total(A,B):return [c.zipadd(v,w) for v,w in zip(A,B)]
def blend(A,t):return [[r*t for r in v] for v in A]
def bernstein(P,W):
 G=[c.metric(x) for x in P]
 H=[difference(U,W) for U in G]
 def odd(i,j):
  R=c.metric(difference(P[i],P[j]))
  return blend(difference(total(H[i],H[j]),R),one/2)
 return [H[0],odd(0,1),blend(total(blend(odd(0,2),2),blend(H[1],3)),one/5),
         blend(total(odd(0,3),blend(odd(1,2),9)),one/10),
         blend(total(blend(odd(1,3),2),blend(H[2],3)),one/5),odd(2,3),H[3]]

def composed(raw,k,j):
 Z,aff,cub,B=curves(raw,k,j)
 W=c.metric(jets(Z,k))
 affine=[];cubic=[]
 F=jets(aff[0],k);G=c.metric(F)
 for X in aff[1:]:
  V=jets(X,k);Q=c.metric(V)
  affine+=c.gram(F,V,W,G,Q)
  F=V;G=Q
 for group in cub:
  output=bernstein([jets(x,k) for x in group],W)
  for row in output:cubic+=row
 return W,affine,cubic

def reflected(flat):
 # The other half at the same material label reverses the
 # angular polynomial argument and the mixed Gram entry.
 return [[Poly([p[k]*((-1)**(k+int(i%3==1))) for k in range(len(p))]) for p in row] for i,row in enumerate(flat)]


def prepare():
 # The center is local to a material Bernstein coefficient and
 # common to every time and mirror. Only interval tests can accept.
 source=c.csrc
 source=source.replace('steps=43,size=33*(1+steps*3)','steps=142,size=33*(1+86*3+56*7)')
 source=source.replace('bool continuous(const B* p,int level){','bool continuous(const B* p,int level){\n     int n=arc<86?3:7;')
 source=source.replace('both(p[2])','both(p[n-1])').replace('record(p[2])','record(p[n-1])')
 source=source.replace('while(j<2&&both','while(j<n-1&&both').replace('if(j==2){count','if(j==n-1){count')
 source=source.replace('B f[3],g[3],temp[3]','B f[7],g[7],temp[7]')
 source=source.replace('for(int k=0;k<3;k++)temp[k]=p[k];','for(int k=0;k<n;k++)temp[k]=p[k];')
 source=source.replace('for(int k=0;k<3;k++){\n       f[k]=temp[0];g[2-k]=temp[2-k];',
                       'for(int k=0;k<n;k++){\n       f[k]=temp[0];g[n-1-k]=temp[n-1-k];')
 source=source.replace('i<2-k;i++)temp','i<n-1-k;i++)temp')
 source=source.replace('B H[steps][3]','B H[steps][7]')
 source=source.replace('for(int k=0;k<steps;k++)for(int j=0;j<3;j++)H[k][j]=read(1+3*k+j);',
                       'int off=1;for(int k=0;k<steps;k++)for(int j=0;j<(k<86?3:7);j++)H[k][j]=read(off++);assert(off==651);')
 source=source.replace('for(int trial=0;trial<1;trial++)','for(int trial=0;trial<19;trial++)')
 source=source[:source.index('       bool small=')]+'       bool small=pos(W.a+T.a,W.b+T.b,W.c+T.c);\n'+source[source.index('       radius=-1.;who=-1;'):]
 source=source[:source.index('       move({0.,0.,0.}')] + source[source.index('       if(trial>=5'):]
 for key in ['n-1-k]=temp[n-1-k]','assert(off==651)','while(j<n-1','i<n-1-k;i++)temp','if(j==n-1){count','k<n;k++)temp','H[steps][7]']:
  assert key in source,key
 c.csrc=source
 c.prepare()
 report('KERNEL',sha256=hashlib.sha256(source.encode()).hexdigest())

def check(flat,k,j,levels):
 assert len(flat)==33*651
 mode=0;stats=Counter()
 def solve(a,b,depth):
  nonlocal mode
  iv=a.union(b)
  buf=c.native_data(p(iv) for p in flat)
  for i in range(mode,len(levels)):
   if i>mode and depth<7:break
   tol=c.native_data([A(str(levels[i]))/1000000,zero])
   count=np.zeros(6,dtype=np.int64)
   code=c.enclose(buf.ctypes.data,tol.ctypes.data,min(9,4+depth),count.ctypes.data)
   if not code:
    mode=i
    stats['leaves']+=int(count[0])
    for z,val in zip(('radial','temporal','projection','angular'),list(count[1:4])+[depth]):
     stats[z]=max(stats[z],int(val))
    return True
  if depth>=10:
   report('UNRESOLVED',j=j,k=k,at=float(a),arc=int(count[4]),index=int(count[5]))
   return False
  m=(a+b)/2
  return solve(a,m,depth+1) and solve(m,b,depth+1)
 passed=solve(-one,one,0)
 return levels[mode] if passed else 0,stats

def bundle(first,second,j,k):
 W,A1,C1=composed(first,k,j)
 _,A2,C2=composed(second,k,239-j)
 data=W+A1+reflected(A2)+C1+reflected(C2)
 return [p for row in data for p in c.uniform(row)]


def worker(item):
 j,spans=item
 first=panel(j);second=panel(239-j)
 result=[]
 for k in spans:
  flat=bundle(first,second,j,k)
  limit,stats=check(flat,k,j,[87,88,89,90,91,92,94,98,106])
  result.append((j,k,limit,stats))
  report('TEST',j=j,k=k,level=limit,stats=stats,elapsed=time.monotonic()-start)
 return result

def main():
 initialize(sys.argv[4]);prepare()
 probes=[(54,[0,70,76,78,101]),(111,[74,76,78,101]),(60,[0,20,21,22,101]),
         (96,[2,70,76,78]),(23,[13,50,71,94,99]),(97,[41,42,79,95]),
         (1,[0,1,19,61,90]),(63,[0,50,75,100])]
 groups=[]
 with mp.get_context('fork').Pool(4) as pool:
  for items in pool.imap_unordered(worker,probes):groups.extend(items)
 data=json.dumps(sorted(groups),sort_keys=True).encode()
 Path('sampled-cells.json').write_bytes(data)
 report('TOTAL',count=len(groups),levels=Counter(q for j,k,q,stats in groups),
        sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)

if __name__=='__main__':main()
