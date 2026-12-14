"""Test a compact change of material coordinates against all 142 links.
Retain the exact shifted radial argument and time interpolation. Interval
enclosures use the true metric with the orientation of the fixed pair.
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

def amplitude(j):
 # Sum of five consecutive cardinal splines.
 h=Poly([A(2*j+1)/2,one/2])
 def spline(x):
  if x[0]<0:x=-x
  if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
  if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
  return Poly([zero])
 return sum((spline(h-Poly([A(i)])) for i in range(mid-2,mid+3)),Poly([zero]))

def weight(k):
 p=Poly([mesh[k],mesh[k+1]-mesh[k]])
 # Terminal arcs are quintic Hermite pieces, matched to second order.
 if k<ka:
  L=mesh[ka]-mesh[kl]
  y=(Poly([mesh[ka]])-p)*(one/L)
  r=mesh[ka]-center;d=-L
 elif k>=kb:
  L=mesh[kr]-mesh[kb]
  y=(p-Poly([mesh[kb]]))*(one/L)
  r=mesh[kb]-center;d=L
 else:r=zero;d=one;y=p-Poly([center])
 h=p-Poly([center]) if ka<=k<kb else (
    (Poly([one])-10*y**3+15*y**4-6*y**5)*r+(y-6*y**3+8*y**4-3*y**5)*d)
 return [sum((h[l] if l<len(h) else zero)*A(c.comb(i,l))/c.comb(5,l) for l in range(i+1)) for i in range(6)]


chart=r'''
struct Range{
 I f[3],d[3];bool have=false;
};
Range enclosure[102];
I speeds[651],correction[7][11][3],width;
int first=0,last=0,region=0;bool scan=false;
extern "C" void profile(const double* rates){
 for(I& t:speeds){t=I(rates[0],rates[1]);rates+=2;}
 for(Range& x:enclosure)x.have=false;
}
extern "C" void sweep(int k,const double* span){
 scan=true;region=k;width=I(span[0],span[1]);
}
void collect(const I* values){
 auto& entry=enclosure[region];
 for(int a=0;a<7;a++)for(int row=1;row<651;row++)
  if(speeds[row].h>0.||speeds[row].l<0.){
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
extern "C" void shift(int k,int left,int right,const double* values){
 scan=false;
 Range R=enclosure[k];assert(R.have);
 for(int r:{k-1,k+1})if(left<=r&&r<right){
  assert(enclosure[r].have);
  for(int i=0;i<3;i++){
   R.f[i]=unite(R.f[i],enclosure[r].f[i]);
   R.d[i]=unite(R.d[i],enclosure[r].d[i]);
  }
 }
 auto take=[&](){I h(values[0],values[1]);values+=2;return h;};
 I bound_v=take(),bound_w=take();
 I quad[3]={bound_v*bound_v,bound_v*bound_w,bound_w*bound_w};
 for(int a=0;a<7;a++)for(int r=0;r<11;r++){
  I u=take(),v=take(),w=take();
  I lin[3]={I(2.)*v*R.f[0],v*R.f[1]+w*R.f[0],I(2.)*w*R.f[1]};
  for(int i=0;i<3;i++)
   correction[a][r][i]=u*R.d[i]+lin[i]+I(-1.,1.)*quad[i]*R.f[0];
 }
}
void perturb(I* values){
 for(int a=0;a<7;a++)for(int row=1;row<651;row++)if(speeds[row].h>0.||speeds[row].l<0.){
  I* p=values+a*::size+row*33;
  for(int i=0;i<3;i++)for(int r=0;r<11;r++)
   p[11*i+r]=p[11*i+r]+speeds[row]*correction[a][r][i];
 }
}
'''
def install():
 global profile,sweep,shift
 m.cpp=m.cpp.replace('extern "C" int tensor(',chart+'extern "C" int tensor(')
 m.cpp=m.cpp.replace('assert(off==651);','assert(off==651);\n if(scan){collect(out.data());return 0;}\n perturb(out.data());')
 assert 'perturb(out.data());' in m.cpp
 sharpen()
 t=m.ctypes
 lib=t.CDLL('./guard.so')
 profile=lib.profile;sweep=lib.sweep;shift=lib.shift
 profile.argtypes=[t.c_void_p]
 sweep.argtypes=[t.c_int,t.c_void_p]
 shift.argtypes=[t.c_int]*3+[t.c_void_p]
 for f in (profile,sweep,shift):f.restype=None
def temporal(knot):
 vals=[zero]
 def rho(t,side):
  if mid==110:
   if side==1 and t in (2,44,45):return one
   if side==0 and t in (3,9):return -one
   return zero
  return one if side==1 and t==knot else zero
 for degree,offset,count in ((2,0,43),(6,43,28)):
  for side in (0,1):
   for k in range(offset,offset+count):
    for a in range(degree+1):
     vals.append((rho(k,side)*(degree-a)+rho(k+1,side)*a)/degree)
 assert len(vals)==651
 return c.native_data(vals)
def elevate(rows):
 while len(rows)<11:rows=c.elevate(rows)
 return rows

def angular(q):
 # Substitute angle 2t-1 and elevate to Bernstein degree six.
 x=Poly([zero]);z=Poly([-one,2*one])
 for i in range(len(q)-1,-1,-1):x=x*z+Poly([q[i]])
 assert len(x)<=4
 return [sum(x[i]*c.comb(j,i)/c.comb(6,i) for i in range(min(j+1,len(x)))) if len(x) else zero for j in range(7)]
def patch(j,k,amplitude_e8,s,w):
 u=weight(k)
 h=amplitude(j)*(A(amplitude_e8)/100000000)
 X=[h*a for a in u]
 Y=c.grad(X,mesh[k+1]-mesh[k])
 Z=[p.derivative()*(c.cfg['L']/(c.cfg['h']*c.cfg['C'])) for p in X]
 C=[]
 for P in (X,Y,Z):
  C.append([angular(p) for p in m.transform(elevate(P),s,w)])
 vals=[C[i][r][a] for a in range(7) for r in range(11) for i in range(3)]
 bounds=[max(abs(v).upper() for row in C[i] for v in row) for i in range(3)]
 assert bounds[0]<A('.0000002') and bounds[1]<A('.000030') and bounds[2]<A('.000080')
 args=c.native_data([c.unit*z for z in bounds[1:]]+vals)
 shift(k,kl,kr,args.ctypes.data)

def check(data,j,k,level,coef):
 eps=c.native_data([A(str(level))/1000000])
 stats=Counter()
 def test(s,w,depth):
  patch(j,k,coef,s,w)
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


def worker(task):
 global mid,center
 j,mid,knot,coef=task
 center=A('.27245') if mid==110 else A('.275425') if mid==55 else A('.28435')
 speeds=temporal(knot)
 profile(speeds.ctypes.data)
 cache=reader(j,range(kl,kr))
 rows=[]
 for k in [76,77,75,78,74,73]:
  ok=False
  for level in (76.5,77.,77.25,77.4,77.6):
   ok,stats=check(cache[k],j,k,level,coef)
   if ok:break
  rows.append((j,k,coef,level if ok else 0.,stats))
  report('CELL',j=j,k=k,knot=knot,coef=coef,level=level if ok else None,stats=stats,elapsed=time.monotonic()-start)
 return rows

def main():
 global mesh,ka,kb,kl,kr
 d.initialize(sys.argv[4]);install()
 mesh=c.cfg['mesh']
 kl,ka,kb,kr=73,76,77,79
 assert min(mesh[i+1]-mesh[i] for i in range(kl,kr))>A('.000001')
 amps=[(55,3,-65),(97,4,-100),(110,45,-70)]
 jobs=[(j,m,v,z) for m,v,z in amps for j in range(m-4,m+4)]
 rows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for group in pool.imap_unordered(worker,jobs):rows.extend(group)
 assert sorted((j,k) for j,k,*_ in rows)==sorted((j,k) for j,*_ in jobs for k in range(kl,kr))
 raw=json.dumps(sorted(rows),sort_keys=True).encode()
 Path('full-material-shift.json').write_bytes(raw)
 report('DONE',count=len(rows),levels=Counter(v[3] for v in rows),missed=[v[:2] for v in rows if not v[3]],
     sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()