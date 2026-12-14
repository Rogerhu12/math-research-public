"""Certified area changes of the actual physical family at every
time after the exact calibration of the three mirror lengths.
Integrate each component by the same piecewise constant cofactor.
"""
import ctypes
from itertools import chain
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,np,c,q,m,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)
from r940_all_odd_remainder_intervals_in_the_physical_three_mirror_length_calibration import (
 zeros,worker as lengths,children,hull)

cpp=r'''
namespace integral {
using full::J;
using full::choose;
using full::weight;
using full::unpack;
constexpr int nr=16,na=8;
using Matrix=I[3];
double bound(I x){return max(std::abs(x.l),std::abs(x.h));}
I wide(I x){return I(-bound(x),bound(x));}
I sq(I x){return I(bound(x))*I(bound(x));}
void divideJ(const J& u,J& l,J& r,int axis){
 int n=axis?4:6;
 for(int k=0;k<6;k++)for(int i=0;i<24/n;i++){
  I a[6];
  for(int j=0;j<n;j++)a[j]=axis?u.p[i][j].v[k]:u.p[j][i].v[k];
  for(int j=0;j<n;j++){
   if(axis){l.p[i][j].v[k]=a[0];r.p[i][n-1-j].v[k]=a[n-1-j];}
   else{l.p[j][i].v[k]=a[0];r.p[n-1-j][i].v[k]=a[n-1-j];}
   for(int p=0;p+1<n-j;p++)a[p]=(a[p]+a[p+1])*.5;
  }
 }
}
void parts(const J& u,J* v,int n,int axis){
 if(n==1){v[0]=u;return;}
 J a,b;divideJ(u,a,b,axis);
 parts(a,v,n/2,axis);parts(b,v+n/2,n/2,axis);
}
// Integrals of Bernstein polynomials in subintervals.
I cumulative(I t,int n,int j){
 I x[14],y[14];x[0]=y[0]=I(1.);
 for(int k=1;k<=n+1;k++){x[k]=x[k-1]*t;y[k]=y[k-1]*(I(1.)-t);}
 I s;
 for(int k=j+1;k<=n+1;k++)s=s+I(choose(n+1,k))*x[k]*y[n+1-k];
 return s*reciprocal(I(n+1));
}
struct Constants{
 I wr[2][nr][11],wa[na][7],coeff[24][24];
 Constants(){
  for(int j=0;j<2;j++)for(int r=0;r<nr;r++)for(int k=0;k<=10;k++){
   I val=cumulative(I((r+1.)/nr),10+j,k)-cumulative(I(double(r)/nr),10+j,k);
   wr[j][r][k]=j?val*(11.-k)*reciprocal(I(11.)):val;
  }
  for(int a=0;a<na;a++)for(int k=0;k<=6;k++)
   wa[a][k]=cumulative(I((a+1.)/na),6,k)-cumulative(I(double(a)/na),6,k);
  for(int i=0;i<24;i++)for(int j=0;j<24;j++)
   coeff[i][j]=weight(5,i/4,j/4)*weight(3,i%4,j%4);
 }
};
void local(const J& d,Matrix& co,I& loss,I& area){
 I x[6];
 for(int k=0;k<6;k++){
  x[k]=d.p[0][0].v[k];
  for(int r=0;r<6;r++)for(int j=0;j<4;j++)x[k]=unite(x[k],d.p[r][j].v[k]);
 }
 I p=full::inner(x,x),u=full::inner(x,x+3),v=full::inner(x+3,x+3);
 I a(mid(p)),b(mid(u)),h(mid(v)),det=a*h-b*b;
 assert(a.l>0.&&det.l>0.);
 I w=reciprocal(rt(det));
 co[0]=h*w*.5;co[1]=(I(0.)-b)*w*.5;co[2]=a*w*.5;
 I s=sq((h*p-a*v)*.5)+(a*u-b*p)*(h*u-b*v);
 assert(s.h>=0.);
 loss=rt(I(s.h))*w;
 area=rt(I((p*v-u*u).h));
}

struct Data{
 double a[3][48];
 double largest[3],rad[3];
 void read(const J& d){
  for(int w=0;w<3;w++){
   largest[w]=rad[w]=0.;
   for(int i=0;i<48;i++){
    I t=d.p[(i%24)/4][i%4].v[w+3*(i/24)];
    a[w][i]=mid(t);
    largest[w]=max(largest[w],max(bound(t),std::abs(a[w][i])));
    rad[w]=max(rad[w],bound(t-I(a[w][i])));
   }
   assert(largest[w]<1e5);
  }
 }
};

struct Form{
 double g[48][48];
 I norm,noise,delta,spread,upper;
 Form(const J& Y,const Constants& c,int pole){
  J root[nr];
  parts(Y,root,nr,0);
  Matrix moments[11][7];
  for(int r=0;r<nr;r++){
   J leaf[na];
   parts(root[r],leaf,na,1);
   Matrix strips[7];
   for(int a=0;a<na;a++){
    Matrix co;I loss,area;
    local(leaf[a],co,loss,area);
    I measure=I(1./(nr*na));
    if(pole)measure=measure*(1.-(r+.5)/nr);
    spread=spread+measure*loss;
    upper=upper+measure*area;
    norm=norm+measure*(I(bound(co[0]))+I(bound(co[2]))+I(2.*bound(co[1])));
    for(int j=0;j<=6;j++)for(int k=0;k<3;k++)
     strips[j][k]=strips[j][k]+co[k]*c.wa[a][j];
   }
   for(int i=0;i<=10;i++)for(int j=0;j<=6;j++)for(int k=0;k<3;k++)
    moments[i][j][k]=moments[i][j][k]+strips[j][k]*c.wr[pole][r][i];
  }
  for(int i=0;i<48;i++)for(int j=0;j<48;j++){
   I value=c.coeff[i%24][j%24]*moments[(i%24)/4+(j%24)/4][i%4+j%4][i/24+j/24];
   g[i][j]=mid(value);
   assert(std::abs(g[i][j])<1.e5);
   noise=noise+I(bound(value-I(g[i][j])));
   delta=delta+I(std::abs(g[i][j]));
  }
 }
 I apply(const Data& u,const Data& v,int w)const{
  // Midpoints are fixed polynomial coefficients. Their discarded
  // tails may vary with angle, so charge these against norm, which
  // uses absolute values before the spatial integration.
  double z=0.;
  for(int i=0;i<48;i++){
   double p=0.;
   for(int j=0;j<48;j++)p+=g[i][j]*v.a[w][j];
   z+=u.a[w][i]*p;
  }
  I a(u.largest[w]),b(v.largest[w]);
  I tail=norm*(a*I(v.rad[w])+b*I(u.rad[w]));
  I arithmetic=a*b*(noise+delta*1.e-12)+I(1.e-250);
  return I(z)+wide(tail+arithmetic);
 }
};
extern "C" void integrate(const double* source,int pole,double* out){
 static const Constants c;
 J d;unpack(d,source);
 Form f(d,c,pole);
 auto write=[&](I x){assert(x.l<=x.h);*out++=x.l;*out++=x.h;};
 write(f.spread);write(f.upper);
 Data u[4];u[0].read(d);
 for(int j=0;j<71;j++){
  int degree=j<43?1:3;
  for(int k=degree==1?1:0;k<=degree;k++){
   unpack(d,source);u[k].read(d);
  }
  Matrix link[7];
  for(int k=0;k<=degree;k++)for(int i=0;i<=k;i++){
   I t=weight(degree,k,i)*(k==i?1.:2.);
   for(int w=0;w<3;w++)link[k+i][w]=link[k+i][w]+t*f.apply(u[k],u[i],w);
  }
  for(int k=0;k<=2*degree;k++)for(int w=0;w<3;w++)write(link[k][w]);
  if(degree==1)u[0]=u[1];
 }
}
}
'''

count=2+3*(43*3+28*7)
def prepare():
 global integrate
 m.cpp+=cpp
 m.prepare()
 integrate=ctypes.CDLL('./guard.so').integrate
 integrate.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
 integrate.restype=None

def worker(j):
 p=panel(j)
 sums=[zero]*count
 mesh=c.cfg['mesh'];factor=16*c.cfg['h']*c.cfg['C']*c.cfg['L']*q.scale**2
 a=np.zeros((count,2),dtype=np.float64)
 for k in range(102):
  _,aff,cub,_=curves(p,k,j)
  data=chain.from_iterable(m.derivs(X,k,False) for X in chain(aff,*cub))
  buf=c.native_data(m.affine_angle(data))
  assert len(buf)==156*36*10
  a.fill(np.nan)
  integrate(buf.ctypes.data,int(k==101),a.ctypes.data)
  assert np.isfinite(a).all() and np.all(a[:,0]<=a[:,1])
  width=mesh[k+1]-mesh[k]
  v=factor*width*(width if k==101 else one)
  for i,(left,right) in enumerate(a):sums[i]+=v*c.exact(left).union(c.exact(right))
 return j,[str(x) for x in sums]

def calibrate(P):
 base=[e[0][0][0]+e[1][0][0] for e in P]
 target=[A('2.286706'),A('2.286706'),base[2]]
 ratio=((one+A('.000079'))/(one-A('.000079'))).sqrt()
 slack=(ratio-one)**2/2
 def scale(data):
  L=[];G=[]
  for j in range(3):
   left,right=data[2*j:2*j+2]
   total=hull([a+b for a,b in zip(left,right)])
   length=(base[j]+total)/2-base[j]*slack*((one+c.unit)/2)
   price=hull(left)/length
   p=price*((ratio+one/ratio)/2+c.unit*(ratio-one/ratio)/2)
   assert length>zero and p>zero and p<one
   L.append(length);G.append(p)
  a,b,d=G
  u,v,w=[(T/l).log() for T,l in zip(target,L)]
  z=(d*u/a+(one-d)*v/b-w)/(d*(one-a)/a+(one-d)*(one-b)/b)
  x=(u-(one-a)*z)/a;y=(v-(one-b)*z)/b
  return [(2*(r+c.unit*A('1.11e-8'))).exp() for r in (x,y,z)]
 return scale

def conclude(P,tot):
 spread,upper=tot[:2]
 d=A('.000225')
 error=d*spread+d*d*upper/(2*(one-d))
 report('REMAINDER',spread=str(spread),area_upper=str(upper),error=str(error))
 scale=calibrate(P)
 offset=2
 bounds=[];first=None
 for i in range(71):
  n=3 if i<43 else 7
  prices=[tot[offset+u:offset+3*n:3] for u in range(3)]
  offset+=3*n
  rows=[row[i] for edge in P for row in edge]
  def price(data):
   a,b,e=data[6:]
   return hull([x+y+z for x,y,z in zip(a,b,e)])+sum((hull(p)*(v-one) for p,v in zip(data[6:],scale(data))),zero)
  data=rows+prices
  if i==0:first=price([[p[0]] for p in data])
  values=[price(z) for z in children(data,6)]
  bounds.append(hull(values)-first+c.unit*(2*error))
  if i in (0,3,9,30,31,37,38,52,70):
   report('LINK',index=i,change=str(bounds[-1]))
 assert offset==count
 lo=min(range(71),key=lambda k:float(bounds[k].lower()))
 hi=max(range(71),key=lambda k:float(bounds[k].upper()))
 report('RANGE',low=str(bounds[lo].lower()),left=lo,high=str(bounds[hi].upper()),
        right=hi,center=str(first),elapsed=time.monotonic()-start)

def main():
 initialize(sys.argv[4]);prepare()
 P=[zeros() for _ in range(3)]
 tasks=[(j,0,102) for j in range(2)]+[(2,k,k+12) for k in range(0,240,12)]
 tot=[zero]*count
 with mp.get_context('fork').Pool(4) as pool:
  for edge,table in pool.imap(lengths,tasks):
   for i,part in enumerate(table):
    for j,row in enumerate(part):
     for k,z in enumerate(row):P[edge][i][j][k]+=A(z)
  report('LENGTHS',initial=[str(y[0][0][0]+y[1][0][0]) for y in P],elapsed=time.monotonic()-start)
  seen=[]
  for j,table in pool.imap(worker,range(240)):
   seen.append(j)
   for i,z in enumerate(table):tot[i]+=A(z)
   if j<4 or j%10==9:
    report('PART',count=j+1,spread=str(tot[0]),upper=str(tot[1]),elapsed=time.monotonic()-start)
 assert seen==list(range(240))
 def endpoints(x):
  if isinstance(x,list):return [endpoints(y) for y in x]
  return [str(x.lower()),str(x.upper())]
 raw=json.dumps(endpoints([P,tot]),separators=(',',':')).encode()
 Path('area-control.json').write_bytes(raw)
 report('DATA',sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
 conclude(P,tot)
if __name__=='__main__':main()