"""Keep the seven true physical patches. Move a compact block
of material radial labels at the last 76.5 ppm pressure and
verify all time controls using the actual radial argument.
"""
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
  a=a.replace('  void move(Sym',newcode+'  void move(Sym')
  a=a.replace('auto x=local(v);','auto x=local(v);table.push_back(x);')
  a=a.replace('for(int trial=0;trial<19;trial++){','table.clear();for(int trial=0;trial<60;trial++){')
  a=a.replace('if(!ok&&who>=0)move(target,', 'if(trial>=5){if(!refresh(table))break;continue;}\n       if(!ok&&who>=0)move(target,')
  a=a.replace('level>=9','level>=12').replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  for z in ['table.push_back(x);','table.clear();','if(!refresh(table))','eps,I(0.),0,11,ct']:assert z in a
  c.csrc=a
  original()
 c.prepare=insert
 m.cpp+=g.cpp
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.g0=A('.298749')
 g.radius=c.native_data([g.g0])


chart=r'''
struct Range {
 I f[3],d[3];bool have=false;
};
Range enclosure[102][142];
struct Step {
 I e[7][11][3],v,w;bool present=false;
};
Step field[144];
I width;
int region=0,left=0,right=0;bool scan=false;
extern "C" void restart(int k,int l,int r){
 scan=false;region=k;left=l;right=r;
 for(Step& x:field)x=Step{};
}
extern "C" void sweep(int k,const double* span){
 scan=true;region=k;width=I(span[0],span[1]);
 for(Range& x:enclosure[k])x.have=false;
}
extern "C" void shift(int key,const double* values){
 assert(0<=key&&key<144);
 Step& u=field[key];
 auto take=[&](){I h(values[0],values[1]);values+=2;return h;};
 u.v=take();u.w=take();
 for(auto& a:u.e)for(auto& r:a)for(I& x:r)x=take();
 u.present=true;
}
void collect(const I* values,int arc,int off,int n){
 auto& entry=enclosure[region][arc];
 for(int a=0;a<7;a++)for(int row=off;row<=off+n;row++){
  const I* p=values+a*::size+row*33;
  for(int i=0;i<3;i++)for(int r=0;r<10;r++){
   I x=p[i*11+r],y=p[i*11+r+1],v=(y-x)*I(10.)*reciprocal(width);
   I g=unite(x,y);
   if(!entry.have&&r==0){entry.f[i]=g;entry.d[i]=v;}
   else{entry.f[i]=unite(entry.f[i],g);entry.d[i]=unite(entry.d[i],v);}
  }
  entry.have=true;
 }
 assert(entry.have);
}
void apply_shift(I* values,int arc,int off,int n,int key){
 auto& S=field[key];auto& T=field[key+1];
 if(!S.present&&!T.present)return;
 Range R=enclosure[region][arc];assert(R.have);
 for(int r:{region-1,region+1})if(left<=r&&r<right){
  auto& N=enclosure[r][arc];assert(N.have);
  for(int i=0;i<3;i++){
   R.d[i]=unite(R.d[i],N.d[i]);
  }
 }
 for(int i=0;i<3;i++)R.f[i]=R.f[i]+I(-.00000021,.00000021)*R.d[i];
 I gv=unite(S.v,T.v),gw=unite(S.w,T.w);
 I quad[3]={gv*gv,gv*gw,gw*gw};
 for(int j=0;j<=n;j++){
  I l=I(n-j)*reciprocal(I(n)),h=I(j)*reciprocal(I(n));
  for(int a=0;a<7;a++)for(int r=0;r<11;r++){
   auto mix=[&](int i){return l*S.e[a][r][i]+h*T.e[a][r][i];};
   I u=mix(0),v=mix(1),w=mix(2);
   I lin[3]={I(2.)*v*R.f[0],v*R.f[1]+w*R.f[0],I(2.)*w*R.f[1]};
   I* p=values+a*::size+(off+j)*33+r;
   for(int i=0;i<3;i++)
    p[11*i]=p[11*i]+u*R.d[i]+lin[i]+quad[i]*R.f[0];
  }
 }
}
void modify(I* values){
 int arc=0,off=1;
 for(int n:{2,6})for(int side=0;side<2;side++){
  for(int t=(n==2?0:43);t<(n==2?43:71);t++){
   if(scan)collect(values,arc,off,n);
   else apply_shift(values,arc,off,n,72*side+t);
   off+=n+1;arc++;
  }
 }
 assert(off==651&&arc==142);
}
'''
def install():
 global restart,sweep,shift
 m.cpp=m.cpp.replace('extern "C" int tensor(',chart+'extern "C" int tensor(')
 m.cpp=m.cpp.replace('assert(off==651);','assert(off==651);\n modify(out.data());if(scan)return 0;')
 assert 'modify(out.data());' in m.cpp
 sharpen()
 t=m.ctypes
 lib=t.CDLL('./guard.so')
 restart=lib.restart;sweep=lib.sweep;shift=lib.shift
 restart.argtypes=[t.c_int]*3
 sweep.argtypes=[t.c_int,t.c_void_p]
 shift.argtypes=[t.c_int,t.c_void_p]
 for f in (restart,sweep,shift):f.restype=None
def elevate(rows):
 while len(rows)<11:rows=c.elevate(rows)
 return rows

def angle_coeff(q):
 # Substitute angle 2t-1 and elevate to Bernstein degree six.
 x=Poly([zero]);z=Poly([-one,2*one])
 for i in range(len(q)-1,-1,-1):x=x*z+Poly([q[i]])
 assert len(x)<=4
 return [sum(x[i]*c.comb(j,i)/c.comb(6,i) for i in range(min(j+1,len(x)))) if len(x) else zero for j in range(7)]
def check(data,j,k,level):
 eps=c.native_data([A(str(level))/1000000])
 stats=Counter()
 def test(s,w,depth):
  patch(j,k,s,w)
  buf=c.native_data(m.affine_angle(m.transform(data,s,w)))
  assert len(buf)==313*36*10
  count=np.zeros(8,dtype=np.int64)
  code=m.tensor(buf.ctypes.data,eps.ctypes.data,2+depth,count.ctypes.data)
  if not code:
   stats['boxes']+=int(count[7]);stats['radial_tests']+=int(count[0])
   for name,value in zip(('radial','temporal','projection','angular','restart'),list(count[1:4])+[count[6],depth]):
    stats[name]=max(stats[name],int(value))
   return True
  if depth==2:return False
  h=w/2
  return test(s-h,h,depth+1) and test(s+h,h,depth+1)
 return test(zero,one,0),stats

def reader(j,spans):
 a=panel(j);b=panel(239-j)
 cache={}
 for k in spans:
  data=m.raw(a,b,j,k)
  cache[k]=data
  w=c.native_data([mesh[k+1]-mesh[k]])
  sweep(k,w.ctypes.data)
  buf=c.native_data(m.affine_angle(data))
  args=c.native_data([A('.000077')]);ct=np.zeros(8,dtype=np.int64)
  assert m.tensor(buf.ctypes.data,args.ctypes.data,0,ct.ctypes.data)==0
 return cache


def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    def spline(x):
        if x[0]<0:x=-x
        if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
        if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
        return Poly([zero])
    return sum((spline(h-Poly([A(i)]))*(one if r==0 else A(i-ctr)/150)
                for i in range(ctr-width,ctr+width+1)),Poly([zero]))

def radial(k,r):
    p=Poly([mesh[k],mesh[k+1]-mesh[k]])
    p=profile(k,r,p)
    return [sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                for l in range(i+1)) for i in range(6)]

def profile(k,r,p):
    if ka<=k<kb:return (p-Poly([center]))*A('2.25') if r==0 else Poly([one])
    if k<ka:
        d=mesh[kl]-mesh[ka]
        y=(p-Poly([mesh[ka]]))*(one/d);v=mesh[ka]-center
    else:
        d=mesh[kr]-mesh[kb]
        y=(p-Poly([mesh[kb]]))*(one/d);v=mesh[kb]-center
    h=Poly([one])-10*y**3+15*y**4-6*y**5
    return (h*v+(y-6*y**3+8*y**4-3*y**5)*d)*A('2.25') if r==0 else h

def field(j,k,side):
    hs=[]
    for r in range(2):
        h=angular(j,r)
        if side:h=Poly([h[n]*(-1)**n for n in range(len(h))])
        hs.append([h*p for p in radial(k,r)])
    return hs

def modified(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    if not kl<=k<kr:return T,aff,cub,B
    side=int(j>=120)
    i=239-j if side else j
    if not left<=i<right:return T,aff,cub,B
    h=field(i,k,side)
    for (sgn,t),x in zip(physical_vertices,physical_coefficients):
        if sgn!=side:continue
        assert 1<=t<=70
        for axis in range(3):
            a,b=[A(int(p))/10000000000 for p in x[:,axis]]
            if a==0 and b==0:continue
            Y=[v*a+w*b for v,w in zip(*h)]
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B


def patch(j,k,s,w):
 restart(k,kl,kr)
 global ctr,width,center
 # Same radial cutoffs as the physical field. Use a smaller
 # angular support and move the zero of the affine profile.
 width=2;center=A('.28534166666666666666666666666667')
 h=field(j,k,False)
 width=4;center=A('.27443')
 for (side,t),x in zip(knots,plan_values):
  if not x.any():continue
  a,b=[A(int(p))/10000000000 for p in x]
  X=[v*a+z*b for v,z in zip(*h)]
  Y=c.grad(X,mesh[k+1]-mesh[k])
  Z=[p.derivative()*(c.cfg['L']/(c.cfg['h']*c.cfg['C'])) for p in X]
  C=[]
  for P in (X,Y,Z):
   C.append([angle_coeff(p) for p in m.transform(elevate(P),s,w)])
  vals=[C[i][r][a] for a in range(7) for r in range(11) for i in range(3)]
  bounds=[max(abs(v).upper() for row in D for v in row) for D in C]
  assert bounds[0]<A('.0000002') and bounds[1]<A('.000030') and bounds[2]<A('.000080')
  args=c.native_data([c.unit*z for z in bounds[1:]]+vals)
  shift(72*side+t,args.ctypes.data)


def setup_plan(coef):
 global plan_values,knots
 knots=[(1,45),(1,46)]
 plan_values=np.array([[coef,0],[coef,0]],dtype='int64')
trials=(-900,900,-1600,1600,-600,600,-2250,2250,-3500,3500,-5000,5000)
def probe(j):
 cache=reader(j,range(kl,kr))
 passed=[]
 for a in trials:
  setup_plan(a)
  ok,b=check(cache[76],j,76,76.5)
  report('PROBE',j=j,coef=a,pass76=ok,stats=b,elapsed=time.monotonic()-start)
  if ok:passed.append(a)
  if len(passed)>=3 and j==111:break
 return passed
def worker(j):
 setup_plan(selection)
 cache=reader(j,range(kl,kr))
 rows=[]
 for k in range(kl,kr):
  ok,stats=check(cache[k],j,k,76.5)
  rows.append((j,k,ok,stats))
  report('CELL',j=j,k=k,ok=ok,stats=stats,elapsed=time.monotonic()-start)
 return rows

def main():
 global mesh,kl,ka,kb,kr,ctr,width,left,right,center,selection
 global physical_vertices,physical_coefficients
 d.initialize(sys.argv[4]);install()
 mesh=c.cfg['mesh']
 kl,ka,kb,kr=73,76,77,79
 ctr,width,left,right=111,4,105,117
 center=A('.27443')
 assert min(mesh[i+1]-mesh[i] for i in range(kl,kr))>A('.000001')
 physical_vertices,physical_coefficients=zip(*json.loads(Path('chosen-111.json').read_text()))
 physical_coefficients=np.asarray(physical_coefficients,dtype='int64')
 assert len(set(tuple(v) for v in physical_vertices))==len(physical_vertices)
 assert physical_coefficients.shape[1:]==(2,3)
 m.curves=modified
 with mp.get_context('fork').Pool(4) as pool:
  results=pool.map(probe,[111,110,112,109])
 selection=next((a for a in trials if all(a in z for z in results)),None)
 if selection is None:selection=results[0][0] if results[0] else trials[0]
 report('SELECT',coef=selection)
 allrows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for rows in pool.imap_unordered(worker,range(107,115)):allrows.extend(rows)
 assert sorted((j,k) for j,k,*_ in allrows)==[(j,k) for j in range(107,115) for k in range(kl,kr)]
 raw=json.dumps([selection,sorted(allrows)],sort_keys=True).encode()
 Path('material-111.json').write_bytes(raw)
 report('DONE',count=len(allrows),missed=[v[:2] for v in allrows if not v[2]],
     sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()