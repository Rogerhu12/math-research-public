"""Enclose the three-scale area response on each quarter-link separately.
Save lower and upper endpoints before conversion to decimal strings.
"""
import ctypes
from itertools import chain
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,np,c,q,m,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)
cpp=r'''
namespace slope {
struct J{struct Knot{I v[9];}p[6][4];};
constexpr int nr=4,na=2;
using Row=I[9];
double bound(I x){return max(std::abs(x.l),std::abs(x.h));}
void unpack(J& y,const double*& v,I multiplier){
 I third=reciprocal(I(3.));
 for(int i=0;i<9;i++)for(int j=0;j<6;j++){
  I a[5];
  for(I& u:a){
   assert(std::isfinite(v[0])&&std::isfinite(v[1])&&v[0]<=v[1]);
   u=I(v[0],v[1])*multiplier;v+=2;
  }
  auto p=y.p[j];
  p[0].v[i]=a[0]-a[1]+a[2]-a[3]+a[4];
  p[1].v[i]=a[0]-(a[1]+a[2])*third+a[3]+a[4];
  p[2].v[i]=a[0]+(a[1]-a[2])*third-a[3]+a[4];
  p[3].v[i]=a[0]+a[1]+a[2]+a[3]+a[4];
 }
}
void divideJ(const J& u,J& l,J& r,int axis){
 int n=axis?4:6;
 for(int k=0;k<9;k++)for(int i=0;i<24/n;i++){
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

I squared(I x){
 I q=x*x;
 return I(max(0.,q.l),q.h);
}
I clipped(I x,I a){
 I q=x-a;
 return I(max(0.,q.l),max(0.,q.h));
}
void field(I x,I a,I d2,I& b,I& g){
 I y=clipped(x,a)-clipped(I(0.)-x,a);
 I inv=reciprocal(d2+squared(y));
 b=I(1.)-d2*inv;
 g=I(2.)*d2*y*inv*inv;
}
I eval(const I* x,I d2,I strip,int& weak){
 I B[3],G[3],W[3];
 for(int j=0;j<3;j++){
  int t=(j+1)%3,k=(j+2)%3;
  field(x[j],j==2?I(0.):strip,d2,B[j],G[j]);
  W[j]=x[3+t]*x[6+k]-x[6+t]*x[3+k];
 }
 I D=squared(W[0])+squared(W[1])+squared(W[2]);
 assert(D.h>0.);
 if(D.l<=0.){
  ++weak;return I(-12.,12.)*rt(I(D.h));
 }
 I value;
 for(int i=0;i<3;i++){
  int j=(i+1)%3,k=(i+2)%3;
  value=value+(squared(W[j])+squared(W[k]))*B[j]*B[k]
    -x[i]*W[i]*(G[j]*B[k]*W[j]+G[k]*B[j]*W[k]);
 }
 return value*reciprocal(rt(D));
}
struct Hull{
 Row s[nr][na];
 void build(const J& Y){
  J u[nr];parts(Y,u,nr,0);
  for(int r=0;r<nr;r++){
   J v[na];parts(u[r],v,na,1);
   for(int a=0;a<na;a++)for(int k=0;k<9;k++){
    I x=v[a].p[0][0].v[k];
    for(int h=0;h<6;h++)for(int j=0;j<4;j++)x=unite(x,v[a].p[h][j].v[k]);
    s[r][a][k]=x;
   }
  }
 }
};
constexpr int nt=4;
void separate(I* y,int n,I* out,int length){
 if(length==1){
  I t=y[0];
  for(int i=1;i<n;i++)t=unite(t,y[i]);
  *out=t;
  return;
 }
 I a[4],b[4],v[4];
 for(int i=0;i<n;i++)v[i]=y[i];
 for(int i=0;i<n;i++){
  a[i]=v[0];b[n-i-1]=v[n-i-1];
  for(int j=0;j<n-i-1;j++)v[j]=(v[j]+v[j+1])*.5;
 }
 separate(a,n,out,length/2);
 separate(b,n,out+length/2,length/2);
}
extern "C" void response(const double* source,const double* constants,
                         int pole,int ridge,double* out){
 auto read=[](const double* p){assert(p[0]<=p[1]);return I(p[0],p[1]);};
 I scale=read(constants),d2=read(constants+2),strip=read(constants+4);
 Hull u[4];J d;
 unpack(d,source,scale);
 u[0].build(d);
 double radius=0.,small=0.;
 int weak=0;
 for(int j=0;j<71;j++){
  int n=j<43?2:4;
  for(int k=n==2?1:0;k<n;k++){unpack(d,source,scale);u[k].build(d);}
  I sum[nt];
  for(int r=0;r<nr;r++)for(int a=0;a<na;a++){
   I Z[nt][9];
   for(int h=0;h<9;h++){
    I q[4],s[nt];
    for(int k=0;k<n;k++)q[k]=u[k].s[r][a][h];
    separate(q,n,s,nt);
    for(int i=0;i<nt;i++)Z[i][h]=s[i];
   }
   I weight=I(1./(nr*na));
   if(pole)weight=weight*(1.-(r+.5)/nr);
   for(int i=0;i<nt;i++){
    auto z=Z[i];
    I p=squared(z[0])+squared(z[1])+squared(z[2]);
    radius=max(radius,p.h);
    if(ridge&&(j==30||j==31))small=max(small,bound(z[1]));
    sum[i]=sum[i]+weight*eval(z,d2,strip,weak);
   }
  }
  for(int i=0;i<nt;i++){
   out[2*(nt*j+i)]=sum[i].l;out[2*(nt*j+i)+1]=sum[i].h;
  }
  if(n==2)u[0]=u[1];
 }
 out[142*nt]=radius;out[142*nt+1]=small;out[142*nt+2]=weak;
}
}
'''
def prepare():
 global response,constants
 m.cpp+=cpp
 m.prepare()
 response=ctypes.CDLL('./guard.so').response
 response.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
 response.restype=None
 constants=c.native_data([q.scale*(c.unit*A('.0000332')).exp(),A('.27')**2,
                          A('.05')+c.unit*A('.0001')])

def worker(j):
 p=panel(j)
 sums=[zero]*284
 radius=zero;small=zero;weak=0
 mesh=c.cfg['mesh'];factor=16*c.cfg['h']*c.cfg['C']*c.cfg['L']
 a=np.zeros(571,dtype=np.float64)
 for k in range(102):
  _,aff,cub,_=curves(p,k,j)
  data=chain.from_iterable(chain(*X,m.derivs(X,k,False)) for X in chain(aff,*cub))
  buf=c.native_data(m.affine_angle(data))
  assert len(buf)==156*54*10
  a.fill(np.nan)
  response(buf.ctypes.data,constants.ctypes.data,int(k==101),int(j==4 and k in (19,20)),a.ctypes.data)
  assert np.isfinite(a).all()
  width=mesh[k+1]-mesh[k]
  v=factor*width*(width if k==101 else one)
  for i,(left,right) in enumerate(a[:568].reshape(284,2)):
   assert left<=right
   sums[i]+=v*c.exact(left).union(c.exact(right))
  radius=max(radius,c.exact(a[568]));small=max(small,c.exact(a[569]));weak+=int(a[570])
 return j,[(str(x.lower()),str(x.upper())) for x in sums],str(radius.sqrt().upper()),str(small),weak

def main():
 initialize(sys.argv[4]);prepare()
 tot=[zero]*284;rows=[];r=zero;u=zero;weak=0
 with mp.get_context('fork').Pool(4) as pool:
  for j,table,radius,small,w in pool.imap(worker,range(240)):
   rows.append((j,table,radius,small,w))
   for i,z in enumerate(table):tot[i]+=A(z[0]).union(A(z[1]))
   r=max(r,A(radius).upper());u=max(u,A(small).upper());weak+=w
   if j<6 or j%15==14:
    report('PART',count=j+1,radius=str(r),strip=str(u),weak=weak,elapsed=time.monotonic()-start)
 assert [z[0] for z in rows]==list(range(240))
 raw=json.dumps(rows,separators=(',',':')).encode()
 Path('slope-refined.json').write_bytes(raw)
 lo=min(range(284),key=lambda k:float(tot[k].lower()))
 hi=max(range(284),key=lambda k:float(tot[k].upper()))
 for i in (0,3,9,30,31,37,38,52,70):report('LINK',index=i,low=str(min(t.lower() for t in tot[4*i:4*i+4])),high=str(max(t.upper() for t in tot[4*i:4*i+4])))
 report('RANGE',low=str(min(z.lower() for z in tot)),left=lo,high=str(max(z.upper() for z in tot)),right=hi,
        radius=str(r),strip=str(u),weak=weak,sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)

if __name__=='__main__':main()