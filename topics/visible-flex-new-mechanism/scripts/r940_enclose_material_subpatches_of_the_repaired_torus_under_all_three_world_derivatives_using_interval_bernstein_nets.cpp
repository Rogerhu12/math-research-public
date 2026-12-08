// Directed initial-slice focal test with the whole registered physical map.
// The same transport accepts a later phase after a separate scalar normalization certificate.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
struct I { double m=0,r=0; I()=default; I(double x):m(x){} I(double x,double e):m(x),r(e){} };
constexpr double e=1.0e-14, tiny=1.e-245;
inline double grow(double v){return v*(1+e)+tiny;}
inline double lo(I a){return a.m-a.r-(abs(a.m)+a.r)*e-tiny;}
inline double hi(I a){return a.m+a.r+(abs(a.m)+a.r)*e+tiny;}
inline I box(double a,double b){double m=(a+b)*.5;return I(m,grow((b-a)*.5+e*(abs(a)+abs(b))));}
inline I operator+(I a,I b){const double m=a.m+b.m;return I(m,grow(a.r+b.r+e*abs(m)));}
inline I operator-(I a){return I(-a.m,a.r);}
inline I operator-(I a,I b){return a+(-b);}
inline I operator*(I a,I b){const double m=a.m*b.m;return I(m,grow(abs(a.m)*b.r+abs(b.m)*a.r+a.r*b.r+e*abs(m)));}
inline I inv(I a){const double l=lo(a),h=hi(a);if(l<=0 && h>=0) throw 1;return box((1/h)-abs(1/h)*e,(1/l)+abs(1/l)*e);}
inline I operator/(I a,I b){return a*inv(b);}
inline I sq(I a){const double l=lo(a),h=hi(a),d=l>0?l:(h<0?-h:0);return box(d*d*(1-e),max(l*l,h*h)*(1+e));}
inline I rt(I a){return box(sqrt(max(0.,lo(a)))*(1-e),sqrt(max(0.,hi(a)))*(1+e));}
inline I expnear(I v){I s=1;for(int k=12;k>=1;--k)s=I(1)+v*s/I(k);return s+I(0,1.e-23);}
I tab[1025];
inline I exppoint(double z){if(z< -64)return I(5e-28,5.01e-28);if(z>0)z=0;
 int k=min(1024,int(floor(-16*z)));return tab[k]*expnear(I(z)+I(k/16.));}
inline I gaussian(I z){return box(max(0.,lo(exppoint(lo(z)))),min(1.,hi(exppoint(hi(z)))));}
using V=array<I,3>;using M=array<V,3>;using J=array<V,6>;
inline V add(V a,const V&b){for(int k=0;k<3;++k)a[k]=a[k]+b[k];return a;}
inline V sub(V a,const V&b){for(int k=0;k<3;++k)a[k]=a[k]-b[k];return a;}
inline V mul(I w,V a){for(auto&v:a)v=v*w;return a;}
inline I dot(const V&a,const V&b){return (a[0]*b[0]+a[1]*b[1])+a[2]*b[2];}
inline I norm2(const V&a){return sq(a[0])+sq(a[1])+sq(a[2]);}
inline V cross(const V&a,const V&b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
inline V mat(const M&a,const V&b){return {dot(a[0],b),dot(a[1],b),dot(a[2],b)};}
inline V mean(const V&a){return {a[0].m,a[1].m,a[2].m};}
inline I readI(istream&s){int64_t l,h;s>>l>>h;return box((double)l/1099511627776.,(double)h/1099511627776.);}
inline V readV(istream&s){V a;for(auto&v:a)v=readI(s);return a;}
inline M readM(istream&s){M a;for(auto&v:a)v=readV(s);return a;}
struct G {V c,b;M B;I inv;}; struct Q {V c,n;I inv,k;};
vector<G>ga[2];vector<Q>quad;M A[2];I scaleSize;constexpr int aa[]={1,1,2},bb[]={1,2,2};
inline void linearGaussian(const J&w,J&v,const G&z){
 V d=sub(w[0],z.c);I g=gaussian(-I(.5)*z.inv*norm2(d));V base=add(z.b,mat(z.B,d));
 v[0]=add(v[0],mul(g,base));I f[3];V t[3];
 for(int i=1;i<=2;i++){f[i]=-z.inv*dot(d,w[i]);t[i]=mat(z.B,w[i]);v[i]=add(v[i],mul(g,add(t[i],mul(f[i],base))));}
 for(int k=0;k<3;k++){int i=aa[k],j=bb[k];I s=f[i]*f[j]-z.inv*(dot(w[i],w[j])+dot(d,w[3+k]));
  V q=add(mat(z.B,w[3+k]),add(mul(s,base),add(mul(f[i],t[j]),mul(f[j],t[i]))));v[3+k]=add(v[3+k],mul(g,q));}
}
inline void quadraticGaussian(const J&w,J&v,const Q&z){
 V d=sub(w[0],z.c),y=sub(d,mul(dot(d,z.n),z.n));I g=gaussian(-I(.5)*z.inv*norm2(d)),k=I(.5)*norm2(y);
 V grad=sub(y,mul(k*z.inv,d));v[0]=add(v[0],mul(z.k*g*k,z.n));I a[3],b[3],c[3];
 for(int i=1;i<=2;i++){a[i]=dot(d,w[i])*z.inv;b[i]=dot(y,w[i]);c[i]=dot(z.n,w[i]);v[i]=add(v[i],mul(z.k*g*dot(grad,w[i]),z.n));}
 for(int j=0;j<3;j++){int i=aa[j],l=bb[j];I t=dot(w[i],w[l]);
  I h=t-c[i]*c[l]-b[i]*a[l]-b[l]*a[i]+k*(a[i]*a[l]-t*z.inv)+dot(grad,w[3+j]);
  v[3+j]=add(v[3+j],mul(z.k*g*h,z.n));}
}
inline J transport(const J&x){J v;for(int j=0;j<6;j++)v[j]=mat(A[0],x[j]);
 for(const auto&z:ga[0])linearGaussian(x,v,z);J w=v;for(const auto&z:ga[1])linearGaussian(v,w,z);
 J o;for(int j=0;j<6;j++){w[j]=mul(scaleSize,w[j]);o[j]=mat(A[1],w[j]);}
 for(const auto&z:quad)quadraticGaussian(w,o,z);return o;
}
struct Net {int na=6,nb=6;V a[6][6];};
struct Cell { array<Net,6> nets; };
inline Net dnet(const Net&m,int d) {Net z=m;const int fac=(d?m.nb:m.na)-1;
 if(d)z.nb--;else z.na--;for(int i=0;i<z.na;i++)for(int j=0;j<z.nb;j++)z.a[i][j]=mul(fac,sub(m.a[i+!d][j+d],m.a[i][j]));return z;}
inline pair<Net,Net> divide(const Net&m,int axis){Net l=m,r=m;
 int len=axis?m.nb:m.na,num=axis?m.na:m.nb;V s[6];
 for(int j=0;j<num;j++){for(int i=0;i<len;i++)s[i]=axis?m.a[j][i]:m.a[i][j];
  for(int it=0;it<len;it++){if(axis){l.a[j][it]=s[0];r.a[j][len-1-it]=s[len-1-it];}
     else{l.a[it][j]=s[0];r.a[len-1-it][j]=s[len-1-it];}
   for(int i=0;i<len-1-it;i++)s[i]=mul(.5,add(s[i],s[i+1]));}}
 return {l,r};}
inline J hull(const Cell&m){J x;for(int k=0;k<6;k++)for(int b=0;b<3;b++){double l=1.e100,h=-l;
 const auto&v=m.nets[k];for(int i=0;i<v.na;i++)for(int j=0;j<v.nb;j++){I a=v.a[i][j][b];l=min(l,lo(a));h=max(h,hi(a));}
 x[k][b]=box(l,h);}return x;}
inline double mid(const V&a,const V&b){return a[0].m*b[0].m+a[1].m*b[1].m+a[2].m*b[2].m;}
inline J coords(J x){
 // Apply an arbitrary constant invertible first-order change and a tangential
 // second-order change before the ambient map, without changing the focal test.
 V v=mean(x[1]),w=mean(x[2]);double vv=mid(v,v),u=mid(v,w),ww=mid(w,w),g=vv*ww-u*u;
 if(g<1e-26)return x;
 for(int k=3;k<6;k++){double p=mid(x[k],v),q=mid(x[k],w);
   x[k]=sub(x[k],add(mul((p*ww-q*u)/g,x[1]),mul((q*vv-p*u)/g,x[2])));}
 const double a=1/sqrt(vv),c=1/sqrt(g/vv),b=-c*u/vv;J old=x;
 x[1]=mul(a,old[1]);x[2]=add(mul(b,old[1]),mul(c,old[2]));
 x[3]=mul(I(a)*I(a),old[3]);x[4]=add(mul(I(a)*I(b),old[3]),mul(I(a)*I(c),old[4]));
 x[5]=add(mul(I(b)*I(b),old[3]),add(mul(I(2)*I(b)*I(c),old[4]),mul(I(c)*I(c),old[5])));return x;
}
inline bool test(const Cell&m){J w=transport(coords(hull(m)));auto n=cross(w[1],w[2]);I h=rt(norm2(n));
 if(lo(h)<1e-12)return false;I a=norm2(w[1]),b=dot(w[1],w[2]),c=norm2(w[2]);const I r=I(18967)/I(20000);
 I f[3];for(int k=0;k<3;k++)f[k]=r*dot(w[3+k],n)/h;
 for(int sg:{-1,1}){I A=a+I(sg)*f[0],B=b+I(sg)*f[1],C=c+I(sg)*f[2];if(lo(A)<=0||lo(C)<=0||lo(A*C-sq(B))<=0)return false;}return true;
}
uint64_t nodes=0,pass=0,bad=0;int maxdepth=20,deep=0,basei=0,basej=0;
ofstream pending;
void visit(const Cell&c,int depth,uint64_t path){nodes++;deep=max(deep,depth);
 if(test(c)){pass++;return;}
 if(depth==maxdepth){bad++;pending<<basei<<' '<<basej<<' '<<depth<<' '<<path<<'\n';return;}
 Cell L,R;for(int j=0;j<6;j++){auto z=divide(c.nets[j],depth%2);L.nets[j]=z.first;R.nets[j]=z.second;}
 visit(L,depth+1,path*2);visit(R,depth+1,path*2+1);
}
int main(int argc,char**argv){if(argc!=4)return 2;int start=atoi(argv[1]),end=atoi(argv[2]);maxdepth=atoi(argv[3]);tab[0]=1;
 I decay=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*decay;
 ifstream c("true-world-intervals.txt");if(!c)return 3;
 A[0]=readM(c);A[1]=readM(c);scaleSize=readI(c);
 for(int j=0;j<2;j++){int n;c>>n;for(int i=0;i<n;i++){G q;q.c=readV(c);q.b=readV(c);q.B=readM(c);q.inv=readI(c);ga[j].push_back(q);}}
 int m;c>>m;for(int i=0;i<m;i++){Q q;q.c=readV(c);q.n=readV(c);q.inv=readI(c);q.k=readI(c);quad.push_back(q);}
 if(!c||m!=60||ga[0].size()!=32||ga[1].size()!=16)return 4;
 ifstream p("raw-rational-world-net.bin",ios::binary);int64_t den=0;p.read((char*)&den,8);
 pending.open("remaining-true-initial-focal-cells.txt");
 for(int i=0;i<96;i++)for(int j=0;j<32;j++){Cell box;int64_t raw[108];p.read((char*)raw,sizeof raw);if(i<start||i>=end)continue;
   basei=i;basej=j;for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int k=0;k<3;k++){
     int64_t x=raw[(6*a+b)*3+k];if(llabs(x)>=(1LL<<52)||den>=(1LL<<52))return 6;
     box.nets[0].a[a][b][k]=I((double)x)/I((double)den);}
   box.nets[1]=dnet(box.nets[0],0);box.nets[2]=dnet(box.nets[0],1);box.nets[3]=dnet(box.nets[1],0);
   box.nets[4]=dnet(box.nets[1],1);box.nets[5]=dnet(box.nets[2],1);
   visit(box,0,0);if(j==31)cout<<"INITIAL ROW "<<i<<" "<<nodes<<" "<<pass<<" "<<bad<<endl;
 }
 if(!p)return 7;ofstream out("initial-focal-interval-status.json");out<<"{\"start\":"<<start<<",\"end\":"<<end<<",\"nodes\":"<<nodes<<",\"pass\":"<<pass<<",\"unresolved\":"<<bad<<",\"depth\":"<<deep<<"}";cout<<"RESULT {\"part\":["<<start<<","<<end<<"],\"nodes\":"<<nodes<<",\"pass\":"<<pass<<",\"unresolved\":"<<bad<<",\"depth\":"<<deep<<"}"<<endl;
}
