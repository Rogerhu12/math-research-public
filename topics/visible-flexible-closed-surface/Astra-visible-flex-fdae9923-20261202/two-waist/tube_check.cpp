// Interval normal-tube audit. Compile without fast-math or FMA contraction.
#include <algorithm>
#include <array>
#include <cmath>
#include <cfenv>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <utility>
#include <vector>
using std::array;
using std::vector;
struct I { double c=0,d=0; I(){} I(double a):c(a),d(0){} I(double a,double b):c(a),d(b){} };
double guard(double a){return 2e-14*(std::abs(a)+1.);}
double low(I x){return x.c-x.d-guard(std::abs(x.c)+x.d);}
double high(I x){return x.c+x.d+guard(std::abs(x.c)+x.d);}
I operator+(I a,I b){double c=a.c+b.c;double d=a.d+b.d;return I(c,d+guard(std::abs(a.c)+std::abs(b.c)+d));}
I operator-(I a){return I(-a.c,a.d);}
I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){double c=a.c*b.c; double d=std::abs(a.c)*b.d+std::abs(b.c)*a.d+a.d*b.d;return I(c,d+guard(std::abs(c)+d));}
std::uint64_t undefined_divisions=0;
I operator/(I a,I b){double sep=std::abs(b.c)-b.d-guard(std::abs(b.c)+b.d);if(sep<=0){++undefined_divisions;return I(0,1e99);}double c=a.c/b.c;double d=(a.d+std::abs(c)*b.d)/sep;return I(c,d+guard(std::abs(c)+d));}
I hull(double l,double h){double c=.5*(l+h);return I(c,.5*(h-l)+guard(std::abs(l)+std::abs(h)));}
I sq(I a){double l=low(a),h=high(a);return hull(l<=0&&h>=0?0:std::min(l*l,h*h),std::max(l*l,h*h));}
I root(I a){double l=std::max(0.,low(a)),h=std::max(0.,high(a));return hull(std::sqrt(l),std::sqrt(h));}
using V=array<I,3>;
V add(V a,V b){for(int i=0;i<3;++i)a[i]=a[i]+b[i];return a;}
V rot(V a){return {-a[1],a[0],I(0)};}
V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
I dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
I norm2(V a){return sq(a[0])+sq(a[1])+sq(a[2]);}
I pi(3.141592653589793,3e-16), rho(.344,1e-16),rc(1.2,3e-16),len(1.9,3e-16);
std::pair<I,I> trigpi(double unit,double delta=0){
 // Period reduction uses binary rational arguments only for the angular rows.
 // For the meridian cubic an extra absolute center allowance is added below.
 double k=std::floor(unit+.5),q=unit-k;
 I t=I(q,1e-14)*pi,minus=-sq(t),ct(1),st=t,cs=ct,ss=st;
 for (int j=1;j<=11;j++){ct=ct*minus/I((2*j-1)*(2*j));st=st*minus/I(2*j*(2*j+1));cs=cs+ct;ss=ss+st;}
 if(static_cast<int>(k)%2){cs=-cs; ss=-ss;}
 // The next term of each alternating series at |t|<=pi/2 is <1e-17.
 double pad=1e-14+3.1415926535898*delta;
 cs.d+=pad;ss.d+=pad;
 return {cs,ss};
}
struct Tab { I f[3][11][3]; V base[3]; };
struct Waves{I co[11],si[11];};
int base,mode,deg;
vector<double> coefficients;
vector<I> baseR,baseZ;
std::map<std::pair<int,int>,Tab> radialCache;
std::map<std::pair<int,int>,Waves> waveCache;
int polyindex(int b,int c,int m,int d,int k){return ((((b*3+c)*(mode+1)+m)*3+d)*(deg+1)+k);}
double fracphi(double y){return y*y*(3-2*y);}
const Tab &radial(int l,int j){
 auto key=std::make_pair(l,j);auto found=radialCache.find(key);if(found!=radialCache.end())return found->second;
 double den=std::ldexp(1.,l), y=(j+.5)/den, dy=.5/den;int b=std::min(base-1,(int)(y*base));I arg(y*base-(b+.5),base*dy);
 Tab table{};
 for(int c=0;c<3;c++)for(int m=0;m<=mode;m++)for(int d=0;d<3;d++){
   I v;for(int k=deg;k>=0;k--){double x=coefficients[polyindex(b,c,m,d,k)];v=v*arg+I(x,std::abs(x)*2e-16);}
   table.f[c][m][d]=v;
 }
 const int n=baseR.size()-1;
 int i=std::min(n,(int)std::round(y*n));
 I yr(y,dy),delta(y-i/(double)n,dy),ypoint(y);double yf=fracphi(y);
 auto trig=trigpi(yf,1.5000000000001*dy+1e-14);
 I cs=trig.first,sn=trig.second;
 auto atBase=trigpi(fracphi(i/(double)n),1.5000000000001*(std::abs(delta.c)+dy)+1e-14);
 I rate=I(6)*pi*yr*(I(1)-yr);
 table.base[0]={baseR[i]+len*atBase.second*delta,I(0),baseZ[i]+len*atBase.first*delta};
 table.base[1]={len*sn,I(0),len*cs};
 table.base[2]={len*cs*rate,I(0),-len*sn*rate};
 return radialCache.emplace(key,table).first->second;
}
const Waves &waves(int l,int j){
 auto key=std::make_pair(l,j);auto found=waveCache.find(key);if(found!=waveCache.end())return found->second;
 double den=std::ldexp(1.,l),v=(j+.5)/den,dv=.5/den;Waves w{};
 for(int m=0;m<=mode;m++){auto a=trigpi(m*v,m*dv);w.co[m]=a.first;w.si[m]=a.second;}
 return waveCache.emplace(key,w).first->second;
}
double marginK=1e9,marginSupport=1e9,minZ=1e9,minR=1e9;long long tested=0;
int accept(int l,int j,int h,int i){
 const Tab &t=radial(l,j);const Waves &w=waves(h,i);
 V D[3][3]{};
 for(int a=0;a<3;a++)for(int b=0;b<=2-a;b++)for(int c=0;c<3;c++){
    I v;
    for(int m=0;m<=mode;m++){
        I wave=(c==1?w.si[m]:w.co[m]);
        if(b==1)wave=(c==1?w.co[m]:-w.si[m])*I(2*m);
        if(b==2)wave=wave*I(-4*m*m);
        v=v+t.f[c][m][a]*wave;
    }
    if(!b)v=v+t.base[a][c];
    v.d+=1e-10;D[a][b][c]=v;
 }
 V x=D[0][0],v=D[1][0], tang=add(D[0][1],rot(x)), vv=D[2][0],vw=add(D[1][1],rot(v));
 V ww=add(add(D[0][2],rot(D[0][1])),rot(add(D[0][1],rot(x))));
 V normal=cross(v,tang);I area=root(norm2(normal));
 if(low(area)<=.001)return 0;
 for(I &a:normal)a=a/area;
 I E=norm2(v),F=dot(v,tang),G=norm2(tang),A=dot(vv,normal),B=dot(vw,normal),C=dot(ww,normal);
 double mK=1e9;
 for(int sig:{-1,1}){
    I aa=E+I(sig)*rho*A, bb=F+I(sig)*rho*B, cc=G+I(sig)*rho*C;
    double k=std::min(low(aa),low(aa*cc-sq(bb)));
    if(k<=0)return 1;
    mK=std::min(mK,k);
 }
 if(low(x[2])<=.01)return 2;
 I horizontal=root(sq(x[0])+sq(x[1]));
 if(low(horizontal-rho)<=.05)return 2;
 I xn=dot(x,normal);
 double sup=1e9;
 // Q(s)=n_xy dot unit(X_xy+s n_xy) increases with s, since Q=r'.
 // Therefore use the upper endpoint in Q and lower in the explicit +s term.
 for(int k=0;k<16;k++){
    I lo=rho*I(-1+k/8.),hi=rho*I(-1+(k+1)/8.);
    I a=x[0]+hi*normal[0],b=x[1]+hi*normal[1],rr=root(sq(a)+sq(b));
    if(low(rr)<=0)return 3;
    I g=(normal[0]*a+normal[1]*b)/rr;
    double lb=low(xn+lo-rc*g);
    if(lb<=0)return 3;
    sup=std::min(sup,lb);
 }
 minZ=std::min(minZ,low(x[2]));minR=std::min(minR,low(horizontal-rho));marginK=std::min(marginK,mK);marginSupport=std::min(marginSupport,sup);
 return 4;
}
struct Cell{int l,j,h,i;};
int main(int argc,char**argv){
 if(argc<2)return 2;
 std::ifstream in(argv[1]);in>>base>>mode>>deg;
 if(!in||base!=16||mode!=10||deg>18)return 2;
 coefficients.resize(base*3*(mode+1)*3*(deg+1));
 for(auto&v:coefficients){std::string s;in>>s;if(!in)return 3;v=std::strtod(s.c_str(),nullptr);}
 std::feclearexcept(FE_ALL_EXCEPT);
 const int q=4096;
 baseR.resize(q+1);baseZ.resize(q+1);baseR[0]=I(.7,2e-16);baseZ[0]=I(.11,2e-16);
 for(int i=0;i<q;i++){
    auto w=trigpi(fracphi((i+.5)/q),.7500000000001/q+1e-14);
    baseR[i+1]=baseR[i]+len*w.second/I(q);
    baseZ[i+1]=baseZ[i]+len*w.first/I(q);
 }
 if(low(baseR.back())<=1.60||high(baseR.back())>=1.65)return 4;
 std::cout<<std::setprecision(16)<<"outer_radius "<<low(baseR.back())<<" "<<high(baseR.back())<<"\n";
 int start=argc>2?std::atoi(argv[2]):6, depth=argc>3?std::atoi(argv[3]):16;
 int row0=argc>4?std::atoi(argv[4]):0, row1=argc>5?std::atoi(argv[5]):(1<<start);
 int n=1<<start;vector<Cell> queue;
 for(int j=row0;j<row1;j++)for(int i=0;i<n;i++)queue.push_back({start,j,start,i});
 std::uint64_t mass=0;long long paid=0,pending=0;int worst=0;
 for(int stage=start;!queue.empty();stage++){
    vector<Cell> next;int reasons[5]{};
    for(auto c:queue){++tested;int result=accept(c.l,c.j,c.h,c.i);reasons[result]++;
       if(result==4){paid++;mass+=std::uint64_t(1)<<(2*depth-c.l-c.h);worst=stage;}
       else if(stage<depth){for(int a=0;a<2;a++)for(int b=0;b<2;b++)next.push_back({c.l+1,2*c.j+a,c.h+1,2*c.i+b});}
       else{pending++;if(pending<=3)std::cout<<"unpaid "<<c.l<<" "<<c.j<<" "<<c.i<<" reason "<<result<<"\n";}
    }
    std::cout<<"stage "<<stage<<" mass "<<mass<<" counts "<<reasons[0]<<" "<<reasons[1]<<" "<<reasons[2]<<" "<<reasons[3]<<" "<<reasons[4]<<"\n"<<std::flush;
    queue.swap(next);
 }
 std::cout<<std::setprecision(16)<<"terminal "<<tested<<" "<<paid<<" "<<pending<<" mass "<<mass<<" expected "<<((std::uint64_t)(row1-row0)<<(2*depth-start))<<" k "<<marginK<<" support "<<marginSupport<<" z "<<minZ<<" horizontal "<<minR<<"\n";
 int range_flags=std::fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO);
 std::cout<<"arithmetic_flags "<<range_flags<<" undefined_divisions "<<undefined_divisions<<"\n";
 return (pending||range_flags||undefined_divisions)?1:0;
}
