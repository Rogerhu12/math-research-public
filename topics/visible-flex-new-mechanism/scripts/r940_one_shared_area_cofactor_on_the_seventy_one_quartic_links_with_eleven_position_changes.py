"""Area of the entire eleven-change motion after calibrating all
three mirror lengths. Spatial form adapted from the 40-span program
at aceaa7927ed0248e419d44298a4ff7091661086e, with 71 quartics.
"""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
patches=[
 [
  "local96",
  "16777900005",
  "658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980",
  "abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd",
  96,
  3,
  71,
  ".2408"
 ],
 [
  "local37",
  "16780984662",
  "4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc",
  "36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1",
  37,
  3,
  50,
  ".12191"
 ],
 [
  "cross620",
  "16791486797",
  "d5a1886166e69a104dc8011be5f3e7313c92755b1be9046940a9b9b9928e5bbe",
  "4375333d26aa21640dafc177c63a1c3c4cc954d94f8912e57ea923d48968a502",
  62,
  4,
  71,
  ".2408"
 ],
 [
  "nextSix0",
  "16790538201",
  "2a9bfa79c8c9e80dbc504067ec82985385c55ab055f8912b68c24e57c61707b8",
  "359167c5d40321cf9a5aa41f08d579b4dfe7ec2ea7f17781939c8cd02614cf3c",
  105,
  2,
  71,
  ".2408"
 ],
 [
  "nextSix1",
  "16791088950",
  "5f072c4f697316f5e15939ac987642ff3fc65a437d4085a02449f9bea2d762ab",
  "4c476515a5753510cb80f933ec8ebd2386f59fac2bb578b69a808c85ac995722",
  108,
  2,
  76,
  "auto"
 ],
 [
  "cross621",
  "16789358785",
  "b02e65c602e5edb955d6592e027a3a3683d5bac30b2e7eb1c41baad2f800aeed",
  "a5bb685c3dc5770de5647bfeccbe77db59dac7f674d63799fb0a10bf2970467c",
  62,
  2,
  50,
  ".12191"
 ],
 [
  "end1180",
  "16790394875",
  "5a47541a277a9150f3d5f6a93f217043c3fc575f4ec9e776f59ed49d0528f430",
  "054659c16484071265a4ed56d599f5df94c48745cd98443f3da2107da66677a4",
  116,
  2,
  78,
  "auto"
 ],
 [
  "nextSix2",
  "16792510692",
  "816fac9ed25b50e53dead8de48153048adcc3709a630d85ff12d9e41ffe731af",
  "15811240606df7a4f5c72811650b0b7047e5e0eb476304b1a26dcc742ea0e144",
  108,
  2,
  50,
  ".12191"
 ],
 [
  "cross622",
  "16791593981",
  "676780585a251924027c3ce38a68044a061b3837240e7e7336c9130d05c89450",
  "3d05f5011b03f8ce688853afa9f0052c3abb0eac2088ac58844397b112458980",
  97,
  2,
  50,
  ".12191"
 ],
 [
  "nextSix3",
  "16792787734",
  "5e925d701cc61a47a5ab4ef0c8cb003237b7a01beb770c3ad56dff845ec9aa85",
  "f4fefc935ab85af312c2eba07441f7fa66f268ee7fcc47fe65e7f256b7e57e73",
  106,
  2,
  58,
  "auto"
 ],
 [
  "nextSix4",
  "16792423965",
  "373c88d6652696bec78bf1edd26d7b54f13b0ffdf4f2ac4dc13c0cf4bc248662",
  "d52d3fffc728d4f0580123a4e38d653b22185decd52f4060e7467142e8af09ce",
  20,
  2,
  60,
  "auto"
 ]
]

def restore():
 out={}
 for p,arc,zsha,sha,c,w,k,center in patches:
  path=Path(p+'.zip')
  for delay in (0,10,25,60):
   time.sleep(delay)
   with path.open('wb') as fp:
    rc=subprocess.run(['gh','api','/repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+arc+'/zip'],stdout=fp).returncode
   if not rc and hashlib.sha256(path.read_bytes()).hexdigest()==zsha:break
  else:raise RuntimeError(p)
  with zipfile.ZipFile(path) as z:lines=z.read('chosen.json')
  assert hashlib.sha256(lines).hexdigest()==sha
  out[p]=json.loads(lines)
 return out

def modified(raw,j,k):
    matches=[a for a in patches if a[4]-a[5]-2<=min(j,239-j)<a[4]+a[5]+2 and a[6]-2<=k<a[6]+3]
    if not matches:return False,p.quartics(raw,j,k)[2]
    assert len(matches)==1
    key,arc,zsha,sha,p.ctr,p.width,p.ka,where=matches[0]
    p.kl,p.kb,p.kr=p.ka-2,p.ka+1,p.ka+3
    p.mesh=c.cfg['mesh']
    p.center=(p.mesh[p.ka]+p.mesh[p.kb])/2 if where=='auto' else A(where)
    p.knots=[row for row,_ in records[key]]
    p.X=[np.asarray(z,dtype=np.int64) for _,z in records[key]]
    assert all(x.shape==(8,3) for x in p.X)
    assert all(0<=t<284 for _,t in p.knots)
    return True,p.modified(raw,j,k)[2]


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
 Data u[5];u[0].read(d);
 for(int j=0;j<71;j++){
  int degree=4;
  for(int k=(j==0);k<=degree;k++){
   unpack(d,source);u[k].read(d);
  }
  Matrix link[9];
  for(int k=0;k<=degree;k++)for(int i=0;i<=k;i++){
   I t=weight(degree,k,i)*(k==i?1.:2.);
   for(int w=0;w<3;w++)link[k+i][w]=link[k+i][w]+t*f.apply(u[k],u[i],w);
  }
  for(int k=0;k<=2*degree;k++)for(int w=0;w<3;w++)write(link[k][w]);

 }
}
}
'''

count=2+3*71*9
def prepare():
 global integrate
 c.csrc+=m.cpp[:m.cpp.index('int tree(')]+'}\n'+cpp
 c.prepare()
 integrate=ctypes.CDLL('./guard.so').integrate
 integrate.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
 integrate.restype=None

def worker(group):
 p.cache.clear()
 sums=[zero]*count
 mesh=c.cfg['mesh'];factor=16*c.cfg['h']*c.cfg['C']*c.cfg['L']*q.scale**2
 a=np.zeros((count,2),dtype=np.float64)
 n=0
 for j in group:
  raw=p.full(j)
  for k in range(102):
   patch,frames=modified(raw,j,k)
   n+=int(patch)
   data=[u for link in frames for X in link for u in m.derivs(X,k,False)]
   buf=c.native_data(g.affine_angle(data))
   assert len(buf)==355*36*10
   a.fill(np.nan)
   integrate(buf.ctypes.data,int(k==101),a.ctypes.data)
   assert np.isfinite(a).all() and np.all(a[:,0]<=a[:,1])
   width=mesh[k+1]-mesh[k]
   v=factor*width*(width if k==101 else one)
   for i,(left,right) in enumerate(a):sums[i]+=v*c.exact(left).union(c.exact(right))
  report("ANGLE",angle=j,elapsed=time.monotonic()-start)
 return group,n,[(str(x.lower()),str(x.upper())) for x in sums]

def main():
 global records
 p.initialize(sys.argv[4])
 prepare()
 records=restore()
 part=int(os.environ["PATCH"])
 groups=[list(range(6*i,6*i+6)) for i in range(40) if i%2==part]
 tot=[zero]*count
 changed=0;seen=[]
 with mp.get_context('fork').Pool(4) as pool:
  for group,n,table in pool.imap(worker,groups):
   seen+=group;changed+=n
   for i,(a,b) in enumerate(table):tot[i]+=A(a).union(A(b))
   report("PART",angle=group[-1],cells=102*len(seen),changed=changed,
          spread=str(tot[0]),upper=str(tot[1]),elapsed=time.monotonic()-start)
 assert seen==sum(groups,[])
 data=json.dumps(dict(angles=seen,changed=changed,
    integrals=[(str(x.lower()),str(x.upper())) for x in tot]),separators=(',',':')).encode()
 Path('area.json').write_bytes(data)
 report('RESULT',cells=102*len(seen),changed=changed,sha=hashlib.sha256(data).hexdigest(),
    spread=str(tot[0]),upper=str(tot[1]),elapsed=time.monotonic()-start)
if __name__=='__main__':main()