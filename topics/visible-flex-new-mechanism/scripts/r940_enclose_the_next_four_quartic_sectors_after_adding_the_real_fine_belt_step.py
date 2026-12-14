"""Independent tensor and two-sided tube tests on the 285-control physical
displacements. Replace the old extra 72 rows, retain every earlier compact term,
elevate the base positions in time and test the five actual controls per link.
"""
import inspect,os
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
newcode=r"""
  bool refresh(const std::vector<Sym>& h){
    for(double s:{.003,.0005,.0001,.00001,.000001})if(at_cost(h,s))return true;
    return false;
  }
  bool at_cost(const std::vector<Sym>& h,double e){
    // A two dimensional search proposes the comparison tensor.
    // Only the independent interval tests inside verify can accept it.
    struct P { double x,y; };
    P p[132]={{-.0005,-.0005},{.0005,-.0005},{.0005,.0005},{-.0005,.0005}},r[132];
    int n=4;
    const double cost=eps.l*(1.-e);
    for(int pass=0;pass<95;pass++){
      const P v=p[0];double area=0,cx=0,cy=0;
      for(int j=2;j<n;j++){
        double a=p[j-1].x-v.x,b=p[j-1].y-v.y,c=p[j].x-v.x,d=p[j].y-v.y;
        double w=a*d-b*c;area+=w;cx+=w*(a+c);cy+=w*(b+d);
      }
      if(!(area>1.e-46))return false;
      cx=cx/(3.*area)+v.x;cy=cy/(3.*area)+v.y;
      double lo=-1.,hi=-1.,ax=0.,ay=0.,bx=0.,by=0.;
      for(auto t:h){
        double a=cx-t.b/(1.+cost),b=cy-t.c/(1.+cost),f=std::sqrt(a*a+b*b);
        double u=(t.a-cost)/(1.+cost)+f;
        if(u>lo){lo=u;ax=f>0?a/f:0.;ay=f>0?b/f:0.;}
        a=cx-t.b/(1.-cost);b=cy-t.c/(1.-cost);f=std::sqrt(a*a+b*b);
        u=(-t.a-cost)/(1.-cost)+f;
        if(u>hi){hi=u;bx=f>0?a/f:0.;by=f>0?b/f:0.;}
      }
      if(lo+hi<=0.){Y={(lo-hi)*.5,cx,cy};return true;}
      int l=0;
      auto dot=[&](P w){return lo+hi+(ax+bx)*(w.x-cx)+(ay+by)*(w.y-cy);};
      for(int j=0;j<n;j++){
        auto a=p[j],b=p[(j+1)%n];
        double f=dot(a),g=dot(b);
        if(f<=0.)r[l++]=a;
        if((f<=0.)!=(g<=0.)){
          double s=f/(f-g);
          r[l++]={a.x+s*(b.x-a.x),a.y+s*(b.y-a.y)};
        }
      }
      if(l<3)return false;
      assert(l<120);n=l;
      for(int j=0;j<n;j++)p[j]=r[j];
    }
    return false;
  }
  std::vector<Sym> table;
"""
def sharpen():
 original=c.prepare
 def insert():
  a=c.csrc
  for old,new in [('1+86*3+56*7','1+142*9'),('arc<86?3:7','9'),('k<86?3:7','9'),
             ('H[steps][7]','H[steps][9]'),('B f[7],g[7],temp[7]','B f[9],g[9],temp[9]'),
             ('off==651','off==1279')]:
   assert old in a,old
   a=a.replace(old,new)
  a=a.replace('  void move(Sym',newcode+'  void move(Sym')
  a=a.replace('auto x=local(v);','auto x=local(v);table.push_back(x);')
  a=a.replace('for(int trial=0;trial<19;trial++){','table.clear();for(int trial=0;trial<60;trial++){')
  a=a.replace('if(!ok&&who>=0)move(target,', 'if(trial>=5){if(!refresh(table))break;continue;}\n       if(!ok&&who>=0)move(target,')
  a=a.replace('level>=9','level>=12').replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  for z in ['table.push_back(x);','table.clear();','if(!refresh(table))','eps,I(0.),0,11,ct']:assert z in a
  c.csrc=a
  original()
 c.prepare=insert
 p=m.cpp
 p=p[:p.index(' int off=1;')]+"""
 int off=1;
 for(int i=0;i<142;i++){
  J p[5];
  for(J& y:p)unpack(y,buf);
  for(int a=0;a<5;a++)for(int b=0;b<5;b++)
   weights.add(p[a],p[b],out.data()+(off+a+b)*33,weight(4,a,b));
  off+=9;
 }
 assert(off==1279);
 """+p[p.index(' for(int a=0;a<angles;a++){'):]
 geom=g.cpp.replace('assert(nt==2||nt==4);','assert(nt==5);').replace('Jet d[96];','Jet d[120];')
 assert 'Jet d[120]' in geom and 'assert(nt==5);' in geom
 m.cpp=p+geom
 exec(inspect.getsource(m.verify).replace("313*36","711*36"),vars(m))
 run=inspect.getsource(g.run)
 run=run[:run.index(' old=pack(aff[0])')]+"""
 for j,group in enumerate(cub):
  if not test(list(map(pack,group)),j):fail.append(('focal',j))
 return top
 """
 exec(run,vars(g))
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.g0=A('.298672')
 g.radius=c.native_data([g.g0])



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
 ans=[[columns(M[i]) for M in table] for i in range(285)]
 cache[index]=ans
 return ans

def full(j):
 u=s.bare_panel(j)
 h=c.cfg['h'];z=(2*j+1)*h
 ix=j//6
 W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
 H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
 return u,[[(L*H).tolist() for L in data] for data in radial_coefficients(ix)]

def combine(X,Y,t):
 return [[a*(one-t)+b*t for a,b in zip(v,w)] for v,w in zip(X,Y)]
def add(X,Y):
 return [c.zipadd(a,b) for a,b in zip(X,Y)]
def elevate(X):
 n=len(X)
 return [X[0]]+[combine(X[i],X[i-1],A(i)/n) for i in range(1,n)]+[X[-1]]

def quartics(U,j,k):
 raw,plan=U
 T,aff,cub,B=curves(raw,k,j)
 J=[]
 for data,(a,b0,c0) in zip(plan,s.quartic_tail):
  row=[[Poly(v) for v in d[6*k:6*k+6]] for d in data]
  col=b0+c0*raw[-1]
  row[2]=[f+a*p+v*col for f,p,v in zip(row[2],s.polar[0][k],s.polar[1][k])]
  J.append(row)
 forms=[];motion=[]
 for i in range(71):
  P=[aff[i],aff[i+1]] if i<43 else cub[i-43]
  while len(P)<5:P=elevate(P)
  forms.append([add(x,y) for x,y in zip(P,J[4*i:4*i+5])])
  for p in range(4):motion.append(add(combine(B[i],B[i+1],A(p)/4),J[4*i+p]))
 motion.append(add(B[-1],J[-1]))
 assert len(forms)==71 and len(motion)==285
 return T,[],forms,motion


def pair(a,b,j,k):
 U=quartics(a,j,k)
 V=quartics(b,239-j,k)
 data=m.derivs(U[0],k,False)
 for side,item in enumerate((U,V)):
  for link in item[2]:
   for p in link:data.extend(m.derivs(p,k,side))
 assert len(data)==711*36
 for level in (74.75,75.,75.15,75.25,75.4,75.5,75.75,76.25,77.,79.):
  ok,delta=m.verify(data,level)
  if ok:break
 if not ok:level=0
 z=Counter();bad=[]
 move=max(d.geometry(U,k,z,bad),d.geometry(V,k,z,bad))
 if not level or level>=75.25 or bad:report('CELL',j=j,k=k,level=level,metric=delta,tube=z,bad=bad[:5],amplitude=move,elapsed=time.monotonic()-start)
 return j,k,level,delta,z,move,bad

def worker(sector):
 cache.clear()
 out=[]
 for j in range(6*sector,6*sector+6):
  a=full(j);b=full(239-j)
  if j==0:
   U=quartics(a,0,0)[2][0]
   V=quartics(b,239,0)[2][0]
   X0=U[0][0][0](-one)*q.scale
   Y0=V[0][1][0](one)*q.scale
   X1=U[-1][0][0](-one)*q.scale
   report('ENDS',X0=str(X0),X1=str(X1),Y0=str(Y0),delta=str(X0-Y0),slope=str(X0-X1))
   assert X0-Y0>A('.89645') and abs(X0-X1)>A('.0000001')
  for k in range(102):out.append(pair(a,b,j,k))
  del a,b
  report('COLUMN',j=j,sector=sector,pairs=len(out),elapsed=time.monotonic()-start)
 return out

def main():
 initialize(sys.argv[4]);sharpen()
 part=int(os.environ['PART'])
 assert part in (2,4)
 tasks=list(range(part,20,5))
 results=[]
 with mp.get_context('fork').Pool(4) as pool:
  for rows in pool.imap_unordered(worker,tasks):results.extend(rows)
 assert sorted((j,k) for j,k,*_ in results)==sorted((j,k) for z in tasks for j in range(6*z,6*z+6) for k in range(102))
 data=json.dumps(sorted(results),sort_keys=True).encode()
 Path('support.json').write_bytes(data)
 report('DONE',part=part,cells=len(results),prices=Counter(v[2] for v in results),
   failed=[(j,k) for j,k,l,*_ in results if l>75.25 or not l][:75],
   leaves=sum(v[4]['leaves'] for v in results),bad=sum(len(v[-1]) for v in results),
   maxmove=max(v[-2] for v in results),sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
