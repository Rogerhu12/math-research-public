"""Move the angular material coordinate only, on the real seventh
motion with the original 55 patch. Recheck all touched cells including
two-sided angles, neighboring angular derivatives and all times.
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
 I f[3],d[3],h[3];bool have=false;
};
Range enclosure[3][102][142];
struct Step {
 I e[7][11][18],v[4];bool present=false;
};
Step field[144];
I width;
int region=0,left=0,right=0,side0=0;
extern "C" void restart(int k,int l,int r){
 scan=false;region=k;left=l;right=r;
 for(Step& x:field)x=Step{};
}
extern "C" void sweep(int k,int which,const double* span,const double* gradient){
 scan=true;region=k;width=I(span[0],span[1]);
 side0=which;source_gradient=gradient;
 for(Range& x:enclosure[side0][k])x.have=false;
}
extern "C" void shift(int key,const double* values){
 assert(0<=key&&key<144);
 Step& u=field[key];
 auto take=[&](){I h(values[0],values[1]);values+=2;return h;};
 for(I& x:u.v)x=take();
 for(auto& a:u.e)for(auto& r:a)for(I& x:r)x=take();
 u.present=true;
}
void collect(const I* values,int arc,int off,int n){
 auto& entry=enclosure[side0][region][arc];
 for(int a=0;a<7;a++)for(int row=off;row<=off+n;row++){
  const I* p=values+a*::size+row*33;
  const I* q=angular_data+a*::size+row*33;
  for(int i=0;i<3;i++)for(int r=0;r<10;r++){
   I x=p[i*11+r],y=p[i*11+r+1],v=(y-x)*I(10.)*reciprocal(width);
   I g=unite(x,y),z=unite(q[i*11+r],q[i*11+r+1]);
   if(!entry.have&&r==0){entry.f[i]=g;entry.d[i]=v;entry.h[i]=z;}
   else{entry.f[i]=unite(entry.f[i],g);entry.d[i]=unite(entry.d[i],v);entry.h[i]=unite(entry.h[i],z);}
  }
  entry.have=true;
 }
 assert(entry.have);
}
I linear(int i,I a,I b,I c,I p,I q,I r,I s){
 if(i==0)return I(2.)*(a*p+b*r);
 if(i==1)return b*(p+s)+a*q+c*r;
 return I(2.)*(b*q+c*s);
}
void apply_shift(I* values,int arc,int off,int n,int key){
 auto& S=field[key];auto& T=field[key+1];
 if(!S.present&&!T.present)return;
 Range R=enclosure[1][region][arc];assert(R.have);
 for(int ell=0;ell<3;ell++)for(int r:{region-1,region,region+1})if(left<=r&&r<right){
  auto& N=enclosure[ell][r][arc];assert(N.have);
  for(int i=0;i<3;i++){
   R.d[i]=unite(R.d[i],N.d[i]);R.h[i]=unite(R.h[i],N.h[i]);
  }
 }
 I C[4][3],err[3];
 for(int c=0;c<4;c++)for(int i=0;i<3;i++)
  C[c][i]=values[(c%2)*6*::size+(c/2)*10+11*i];
 I sech=reciprocal(I(60.));
 for(int a=0;a<7;a++)for(int r=0;r<11;r++)for(int i=0;i<3;i++){
  I h;
  for(int k=0;k<4;k++)
   h=h+C[k][i]*I((k%2?a:6-a)*(k/2?r:10-r))*sech;
  for(int j=0;j<=n;j++){
   I z=values[a*::size+(off+j)*33+11*i+r]-h;
   if(a==0&&r==0&&j==0)err[i]=z;
   else err[i]=unite(err[i],z);
  }
 }
 for(int i=0;i<3;i++){
  I gap=I(-.00000021,.00000021)*(R.d[i]+I(-1.,1.)*R.h[i]);
  R.f[i]=R.f[i]+gap;err[i]=err[i]+gap;
 }
 I p=unite(S.v[0],T.v[0]),q=unite(S.v[1],T.v[1]),r=unite(S.v[2],T.v[2]),s=unite(S.v[3],T.v[3]);
 I a=R.f[0],b=R.f[1],c=R.f[2];
 I quad[3]={a*p*p+I(2.)*b*p*r+c*r*r,
   a*p*q+b*(p*s+q*r)+c*r*s,a*q*q+I(2.)*b*q*s+c*s*s};
 for(int j=0;j<=n;j++){
  I l=I(n-j)*reciprocal(I(n)),h=I(j)*reciprocal(I(n));
  for(int u=0;u<7;u++)for(int v=0;v<11;v++){
   auto mix=[&](int i){return l*S.e[u][v][i]+h*T.e[u][v][i];};
   I x=mix(0),y=mix(1),D[4][4],P[4];
   for(int k=0;k<4;k++)for(int i=0;i<4;i++){
    D[k][i]=mix(2+4*k+i);P[i]=P[i]+D[k][i];
   }
   I* z=values+u*::size+(off+j)*33+v;
   for(int i=0;i<3;i++){
    I change=linear(i,err[0],err[1],err[2],P[0],P[1],P[2],P[3]);
    for(int k=0;k<4;k++)
     change=change+linear(i,C[k][0],C[k][1],C[k][2],D[k][0],D[k][1],D[k][2],D[k][3]);
    z[11*i]=z[11*i]+x*R.d[i]+y*R.h[i]+change+quad[i];
   }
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
 m.cpp=m.cpp.replace('struct V{I v[6];};','struct V{I v[6],g[6];};\nbool scan=false;\nconst double* source_gradient;\nI *angular_data,*first;')
 m.cpp=m.cpp.replace('void unpack(J& y','void input(J& y')
 m.cpp=m.cpp.replace('inline I inner(',r'''
void unpack(J& y,const double*& v){
 if(scan){
  input(y,source_gradient);
  for(auto& row:y.p)for(V& b:row)for(int i=0;i<6;i++)b.g[i]=b.v[i];
 }
 input(y,v);
}
inline I inner(''')
 m.cpp=m.cpp.replace('z[2*rad]=z[2*rad]+f*inner(u+3,v+3);',r'''
    z[2*rad]=z[2*rad]+f*inner(u+3,v+3);
    if(scan){
      I* e=angular_data+(z-first);
      auto a0=x.p[r][a].g,b0=y.p[t][b].g;
      e[0]=e[0]+f*(inner(a0,v)+inner(u,b0));
      e[rad]=e[rad]+f*(inner(a0,v+3)+inner(u,b0+3));
      e[2*rad]=e[2*rad]+f*(inner(a0+3,v+3)+inner(u+3,b0+3));
    }''')
 m.cpp=m.cpp.replace(' Product weights;',r'''
 std::vector<I> angular(scan?angles*::size:0);
 first=out.data();angular_data=angular.data();
 Product weights;''')
 for k in ('bool scan=false','angular_data+(z-first)','input(y,source_gradient)','first=out.data()'):assert k in m.cpp
 m.cpp=m.cpp.replace('extern "C" int tensor(',chart+'extern "C" int tensor(')
 m.cpp=m.cpp.replace('assert(off==651);','assert(off==651);\n modify(out.data());if(scan)return 0;')
 assert 'modify(out.data());' in m.cpp
 sharpen()
 t=m.ctypes
 lib=t.CDLL('./guard.so')
 restart=lib.restart;sweep=lib.sweep;shift=lib.shift
 restart.argtypes=[t.c_int]*3
 sweep.argtypes=[t.c_int,t.c_int,t.c_void_p,t.c_void_p]
 shift.argtypes=[t.c_int,t.c_void_p]
 for f in (restart,sweep,shift):f.restype=None
def elevate(rows):
 while len(rows)<11:rows=c.elevate(rows)
 return rows

def angle_coeff(q):
 # Substitute angle 2t-1 and elevate to Bernstein degree six.
 x=Poly([zero]);z=Poly([-one,2*one])
 for i in range(len(q)-1,-1,-1):x=x*z+Poly([q[i]])
 assert len(x)<=5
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
 cache={}
 for i in (j-1,j,j+1):
  a=panel(i);b=panel(239-i)
  for k in spans:
   data=m.raw(a,b,i,k)
   if i==j:cache[k]=data
   w=c.native_data([mesh[k+1]-mesh[k]])
   grad=c.native_data(m.affine_angle([p.derivative()*(one/c.cfg["h"]) for p in data]))
   sweep(k,i-j+1,w.ctypes.data,grad.ctypes.data)
   buf=c.native_data(m.affine_angle(data))
   args=c.native_data([A('.000077')]);ct=np.zeros(8,dtype=np.int64)
   assert len(buf)==len(grad)==313*36*10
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
 global ctr,width
 ctr,width=59,2
 h=field(j,k,False)
 ctr,width=55,4
 L,C,D=c.cfg['L'],c.cfg['C'],c.cfg['h']
 for (side,t),x in zip(knots,plan_values):
  if not x.any():continue
  U,W=[[a*(A(int(x[0,axis]))/10000000000)+b*(A(int(x[1,axis]))/10000000000)
        for a,b in zip(*h)] for axis in range(2)]
  derivatives=[c.grad(U,mesh[k+1]-mesh[k]),[p.derivative()*(L/(D*C)) for p in U],
        [p*(C/L) for p in c.grad(W,mesh[k+1]-mesh[k])],[p.derivative()*(one/D) for p in W]]
  def coeff(P):return [angle_coeff(p) for p in m.transform(elevate(P),s,w)]
  B=[coeff(P) for P in [U,W]+derivatives]
  bounds=[max(abs(v).upper() for row in b for v in row) for b in B]
  assert max(bounds[:2])<A('.0000002') and max(bounds[2:])<A('.000080')
  out=[B[0],B[1]]
  for corner in range(4):
   l=Poly([one/2,one/2 if corner%2 else -one/2])
   for P in derivatives:
    M=m.transform(P,s,w)
    d=len(M)
    if corner//2:
     V=[Poly([zero])]+[p*l*(A(i+1)/d) for i,p in enumerate(M)]
    else:
     V=[p*l*(A(d-i)/d) for i,p in enumerate(M)]+[Poly([zero])]
    out.append([angle_coeff(p) for p in elevate(V)])
  vals=[b[r][a] for a in range(7) for r in range(11) for b in out]
  args=c.native_data([c.unit*z for z in bounds[2:]]+vals)
  shift(72*side+t,args.ctypes.data)


def plan(y):
 global knots,plan_values
 p,q=y
 knots=[(0,2),(0,35),(0,36)]
 plan_values=np.zeros((3,2,2),dtype='int64')
 plan_values[:,1,1]=[p,q,q]

trials=[(-2100,2100),(-2600,2600),(-3000,3000),(0,4600),(-4800,0),(-3750,650),(-1800,3000),(-3700,2800),(-4000,4000)]

def probe(y):
 plan(y)
 level=76.1
 for v in [75.85,76.,76.05,76.1,76.15,76.2,76.25]:
  ok,stats=check(base,59,76,v)
  if ok:level=v;break
 report('PROBE',parameters=y,ok=ok,level=level,elapsed=time.monotonic()-start)
 return level if ok else 1000.

def worker(j):
 cache=reader(j,range(73,79))
 plan(selected)
 rows=[]
 for k in range(73,79):
  for level in [75.9,76.,76.05,76.1,76.15,76.2,76.25,76.3]:
   ok,stats=check(cache[k],j,k,level)
   if ok:break
  rows.append((j,k,level if ok else 1000.,stats))
  report('CELL',j=j,k=k,ok=ok,level=level,stats=stats,elapsed=time.monotonic()-start)
 return rows

def main():
 global mesh,kl,ka,kb,kr,ctr,width,left,right,center
 global physical_vertices,physical_coefficients,base,selected
 d.initialize(sys.argv[4]);install()
 mesh=c.cfg['mesh']
 kl,ka,kb,kr=73,76,77,79
 ctr,width,left,right=55,4,49,61
 center=A('.275425')
 assert min(mesh[k+1]-mesh[k] for k in range(kl,kr))>A('.000001') and c.cfg['h']>A('.000001')
 physical_vertices,physical_coefficients=zip(*json.loads(Path('chosen-55.json').read_text()))
 physical_coefficients=np.asarray(physical_coefficients,dtype='int64')
 assert len(set(tuple(v) for v in physical_vertices))==len(physical_vertices)
 assert physical_coefficients.shape[1:]==(2,3)
 m.curves=modified
 base=reader(59,range(73,79))[76]
 with mp.get_context('fork').Pool(4) as pool:
  passed=pool.map(probe,trials)
 best=1001.
 for idx in np.argsort(passed,kind='stable')[:4]:
  selected=trials[idx]
  report('SELECT',parameters=selected)
  rows=[]
  with mp.get_context('fork').Pool(4) as pool:
   for group in pool.imap_unordered(worker,range(55,63)):rows.extend(group)
  assert sorted((j,k) for j,k,*_ in rows)==[(j,k) for j in range(55,63) for k in range(73,79)]
  raw=json.dumps([selected,sorted(rows)],sort_keys=True).encode()
  price=max(v[2] for v in rows)
  if price<best:
   Path('angle-59.json').write_bytes(raw);best=price
   report('DONE',count=len(rows),price=price,parameters=selected,missed=[v[:3] for v in rows if v[2]>76.],
          sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
  if best<=76.:break
if __name__=='__main__':main()
