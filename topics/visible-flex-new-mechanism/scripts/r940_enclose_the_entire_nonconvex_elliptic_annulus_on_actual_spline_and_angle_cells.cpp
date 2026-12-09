// Outward double endpoints. All arithmetic is compiled without contraction or fast-math.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <vector>
using namespace std;
const double INF=numeric_limits<double>::infinity();
double dn(double x){return nextafter(x,-INF);} double up(double x){return nextafter(x,INF);}
struct I{double l,h;I(double n=0):l(n),h(n){} I(double a,double b):l(a),h(b){}};
I wide(double x){return I(dn(x),up(x));} I sym(double a){return I(-a,a);}
double mag(I a){return max(abs(a.l),abs(a.h));} I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};}
I operator-(I a){return {-a.h,-a.l};} I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){double x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
return {dn(min(min(x,y),min(z,w))),up(max(max(x,y),max(z,w)))};}
bool singular=false; I inv(I a){if(a.l<=0&&a.h>=0){singular=true;return {-1e100,1e100};}return {dn(1/a.h),up(1/a.l)};}
I operator/(I a,I b){return a*inv(b);} I sq(I a){double z=mag(a);
return {a.l<=0&&a.h>=0?0:dn(min(a.l*a.l,a.h*a.h)),up(z*z)};}
I root(I a){return {dn(sqrt(max(0.,a.l))),up(sqrt(max(0.,a.h)))};}
I readi(istream&f){double a,b;f>>a>>b;return {a,b};}
const I PI=I(3.1415926535897927,3.1415926535897936), HALF=PI/2;
pair<I,I> tr(I x){
 double m=x.l+(x.h-x.l)*.5;int k=(int)nearbyint(m/1.5707963267948966);
 I v=I(m)-I(k)*HALF,p=sq(v);
 if(mag(v)>.81)throw runtime_error("trig reduction");
 I S(1),C(1);for(int n=9;n>0;n--){S=1-p*S/double(2*n*(2*n+1));C=1-p*C/double(2*n*(2*n-1));}
 S=S*v+sym(1e-18);C=C+sym(1e-18);
 double rad=up(max(m-x.l,x.h-m));S=S+sym(rad);C=C+sym(rad);
 switch((k%4+4)%4){case 0:return {S,C};case 1:return {C,-S};case 2:return {-S,-C};default:return {-C,S};}
}
struct D{array<I,6>a;D(I v=0){a.fill(I(0));a[0]=v;} D(double x):D(I(x)){}};
D operator+(D x,D y){for(int i=0;i<6;i++)x.a[i]=x.a[i]+y.a[i];return x;}
D operator-(D x){for(I&v:x.a)v=-v;return x;}D operator-(D x,D y){return x+-y;}
D operator*(D x,D y){D z;auto&a=x.a;auto&b=y.a;auto&c=z.a;
c={a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]};return z;}
D lift(D x,I v,I d,I e){auto&a=x.a;D y;y.a={v,d*a[1],d*a[2],d*a[3]+e*sq(a[1]),d*a[4]+e*a[1]*a[2],d*a[5]+e*sq(a[2])};return y;}
D rec(D x){I v=inv(x.a[0]);return lift(x,v,-sq(v),2*v*sq(v));}
D operator/(D x,D y){return x*rec(y);}D sr(D x){I v=root(x.a[0]);I d=inv(2*v);return lift(x,v,d,-d/(2*x.a[0]));}
pair<D,D> sc(D x){auto q=tr(x.a[0]);return {lift(x,q.first,q.second,-q.first),lift(x,q.second,-q.first,-q.second)};}
D step(D s,double lo,double hi){I den=wide(hi)-wide(lo);D t=(s-D(wide(lo)))/D(den);I h=t.a[0];
if(h.h<=0)return D(0);if(h.l>=1)return D(1);h={max(0.,h.l),min(1.,h.h)};I j=1-h,v;
if(h.l>.5)v=1-j*sq(j)*(10+j*(-15+6*j));else v=h*sq(h)*(10+h*(-15+6*h));
return lift(t,v,30*sq(h)*sq(j),60*h*j*(1-2*h));}
struct Poly{vector<vector<I>> c;Poly(){}Poly(vector<I>v){c.push_back(v);while(v.size()>1){
vector<I>w;for(size_t j=1;j<v.size();j++)w.push_back((v[j]-v[j-1])*double(v.size()-1));v=w;c.push_back(v);}}
I center(int d,I t)const{auto v=c[d];while(v.size()>1){for(size_t i=0;i+1<v.size();i++)v[i]=v[i]+t*(v[i+1]-v[i]);v.pop_back();}return v[0];}
D evaluate(I s,I lo,I hi)const{I h=hi-lo;I x=(s-lo)/h;double mid=x.l+(x.h-x.l)*.5;
I dx=x-I(mid);int n=int(c.size())-1;vector<I>a(n+1);
for(int j=0;j<=n;j++)a[j]=center(j,I(mid));
D z;for(int d=0;d<=2;d++){I f=a[n];for(int j=n-1;j>=d;j--)f=a[j]+f*dx/double(j-d+1);
if(d==1)f=f/h;if(d==2)f=f/sq(h);z.a[d==0?0:d==1?1:3]=f;}return z;}
};
struct Span{double lo,hi;array<Poly,12> spl;};
array<Poly,4> base;array<I,6> add;array<I,3> A;double endb[3][3][3];vector<Span> spans;
const I ax=wide(3.65),bz=wide(.60),c=wide(1.04);const int NG=32768;array<I,NG+1> tab;I total;
struct AW{I v,d;};
AW speed(I t){auto sc=tr(t*HALF);I sn=sc.first,cs=sc.second;
I h=sq(bz)+(sq(ax)-sq(bz))*sq(sn),dh=2*(sq(ax)-sq(bz))*sn*cs*HALF;
I v=root(h);return {v+c*ax*bz/h,(inv(2*v)-c*ax*bz/sq(h))*dh};}
void init_angle(){tab[0]=0;for(int j=0;j<NG;j++){
I x=(j+.5)/double(NG);I v=speed(x).v;
I er=I(50000)/(I(24)*I(NG)*I(NG)*I(NG));tab[j+1]=tab[j]+v/I(NG)+sym(er.h);}
total=tab[NG];}
I omega_endpoint(double x){int n=min(NG,max(0,int(floor(x*NG))));I a=n/double(NG);
return (tab[n]+(I(x)-a)*speed(I(a.l,x)).v)*HALF/total;}
struct AC{D phi,u;};map<pair<double,double>,AC> aC;
const AC& angular(double l,double h){auto key=make_pair(l,h);auto it=aC.find(key);if(it!=aC.end())return it->second;
I x(l,h);D phi(x*HALF);phi.a[2]=HALF;I ul=omega_endpoint(l),uh=omega_endpoint(h);D u(I(ul.l,uh.h));
auto sw=speed(x);u.a[2]=sw.v*HALF/total;u.a[5]=sw.d*HALF/total;return aC.emplace(key,AC{phi,u}).first->second;}
struct RC{D s,blend,turn,envelope,chi;array<D,4> main;array<D,12> co;};map<pair<double,double>,RC> rc;
const RC& radial(int j,double l,double h){auto key=make_pair(l,h);auto it=rc.find(key);if(it!=rc.end())return it->second;
D s(I(l,h));s.a[1]=1;D q=step(s,.04,.94),w=(1-step(s,.04,.63))*D(c),chi=1-step(s,0,.39);
D v=s*(1-s);D en=64*v*v*v;RC fe{s,q,w,en,chi};for(int k=0;k<4;k++)fe.main[k]=base[k].evaluate(I(l,h),0,1);
for(int k=0;k<12;k++)fe.co[k]=spans[j].spl[k].evaluate(I(l,h),spans[j].lo,spans[j].hi);
return rc.emplace(key,fe).first->second;}
struct Witness{double f,d,sp;};long long visits=0,paid=0,remain=0;
double minf=1e200,mind=1e200,mins=1e200;ofstream openboxes;
Witness check(int k,double l,double h,double bl,double bh){
 singular=false;const RC&r=radial(k,l,h);const AC&t=angular(bl,bh);D ang=t.phi+r.blend*(t.u-t.phi);
 auto ss=sc(ang);D sn=ss.first,cs=ss.second;D vs=sr(D(sq(bz))+(D(sq(ax)-sq(bz))*sn)*sn);
 D X=(r.main[0]+r.turn*(D(bz)/vs-1))*cs;
 D Z=(r.main[1]+r.turn*(D(ax)/vs-1))*sn;
 D Y=r.main[2]+(r.main[3]-r.main[2])*sn*sn;
 D fourth=sc(4*ang).second;auto third=sc(3*ang);D q=2*r.s-1;
 X=X+r.envelope*(D(add[0])+D(add[1])*q)*third.second;
 Z=Z+r.envelope*(D(add[2])+D(add[3])*q)*third.first;
 Y=Y+r.envelope*(D(add[4])+D(add[5])*q)*fourth;
 array<D,3>w={X,Y,Z};auto u=t.u;D s=r.s;
 for(int m=0;m<4;m++){
 auto odd=sc((2*m+1)*u);D even=sc(2*m*u).second;
 w[0]=w[0]+r.co[m]*odd.second;w[1]=w[1]+r.co[4+m]*even;w[2]=w[2]+r.co[8+m]*odd.first;
 }
 // All quadrants satisfy these bounds, even if the original numerical Fourier data have tiny asymmetric roundoff.
 for(int axis=0;axis<3;axis++){
  D rr=0;
  for(int n=0;n<3;n++){D e(sym(endb[n][0][axis]));e.a[2]=sym(endb[n][1][axis])*t.u.a[2];
   e.a[5]=sym(endb[n][2][axis])*sq(t.u.a[2])+sym(endb[n][1][axis])*t.u.a[5];
   // endb contains the unscaled longitudinal endpoint jets.
   I speed=base[2].center(1,0);D weight=n==0?D(1):n==1?s*D(speed):.5*s*s*D(sq(speed));
   rr=rr+e*weight;
  }
  if(axis==1)rr=rr-D(wide(.08));w[axis]=w[axis]+r.chi*rr;
 }
 array<I,3> cross;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;
 cross[i]=w[j].a[1]*w[k].a[2]-w[k].a[1]*w[j].a[2];}
 I norm=root(sq(cross[0])+sq(cross[1])+sq(cross[2]));if(norm.l<=0)return {-1e9,-1e9,-1e9};
 I gs=0,gu=0,gx=0,bs=0,bu=0,bx=0,sp=0,ds=0;I r0=wide(.95);
 for(int i=0;i<3;i++){I n=cross[i]/norm;gs=gs+sq(w[i].a[1]);gu=gu+sq(w[i].a[2]);gx=gx+w[i].a[1]*w[i].a[2];bs=bs+n*w[i].a[3];bu=bu+n*w[i].a[5];bx=bx+n*w[i].a[4];
 sp=sp+n*A[i]*(w[i].a[0]-r0*n);ds=ds+sq(w[i].a[0]);}
 double foc=1e200;for(double e:{-1.,1.}){I a=gs+e*r0*bs,b=gu+e*r0*bu,h=gx+e*r0*bx;
 foc=min(foc,min(a.l,(a*b-sq(h)).l));}
 if(singular||!isfinite(foc)||!isfinite(ds.h)||!isfinite(sp.l))return {-1e9,-1e9,-1e9};return {foc,(sq(wide(4.75))-ds).l,sp.l};}
void solve(int k,double l,double h,double b,double e,int depth,long long budget){
 if(visits>=budget){remain++;openboxes<<k<<" "<<l<<" "<<h<<" "<<b<<" "<<e<<" "<<depth<<"\n";return;}
 visits++;auto v=check(k,l,h,b,e);if(v.f>0&&v.d>0&&v.sp>0){paid++;minf=min(minf,v.f);mind=min(mind,v.d);mins=min(mins,v.sp);return;}
 if(depth>=30){remain++;openboxes<<k<<" "<<l<<" "<<h<<" "<<b<<" "<<e<<" "<<depth<<"\n";return;}
 if((h-l)*1.6>e-b){double m=(h+l)*.5;solve(k,l,m,b,e,depth+1,budget);solve(k,m,h,b,e,depth+1,budget);}
 else{double m=(b+e)*.5;solve(k,l,h,b,m,depth+1,budget);solve(k,l,h,m,e,depth+1,budget);}}
int main(int argc,char**argv){ifstream f(argv[1]);vector<I>v(11);for(auto &p:base){for(I &a:v)a=readi(f);p=Poly(v);}
for(I&a:add)a=readi(f);for(I&a:A)a=readi(f);for(auto &a:endb)for(auto&b:a)for(double&z:b)f>>z;
int n;f>>n;spans.resize(n);for(auto&s:spans){f>>s.lo>>s.hi;for(auto&p:s.spl){vector<I>b(4);for(I&i:b)i=readi(f);p=Poly(b);}}
if(!f)throw runtime_error("input shape");openboxes.open(argv[2]);openboxes<<setprecision(17);
init_angle();long long budget=atoll(argv[3]);for(int i=0;i<n;i++){
 vector<double> z={spans[i].lo,spans[i].hi};for(double x:{.04,.39,.63,.94})if(x>z[0]&&x<z[1])z.push_back(x);
 sort(z.begin(),z.end());for(size_t a=1;a<z.size();a++)for(int j=0;j<16;j++)solve(i,z[a-1],z[a],j/16.,(j+1)/16.,0,budget);
 cout<<"PHYSICAL_INTERVAL_SPAN "<<i<<" "<<visits<<" "<<paid<<" "<<remain<<endl;}
cout<<setprecision(17)<<"ACTUAL_COMPLETE_FREE_CERTIFICATE "<<visits<<" "<<paid<<" "<<remain<<" "<<minf<<" "<<mind<<" "<<mins<<endl;}
