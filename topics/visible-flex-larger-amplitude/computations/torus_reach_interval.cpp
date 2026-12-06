// Outward interval proof for one closed analytic meridian of revolution.
// stdin: K, K cosine coefficients, Z; arguments fine cells, pair cells, trial reach.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
#include <stdexcept>
struct I { double l,h; I():l(0),h(0){} I(double x):l(x),h(x){} I(double a,double b):l(a),h(b){} };
const double inf=std::numeric_limits<double>::infinity();
double dn(double v){return std::nextafter(v,-inf);} double up(double v){return std::nextafter(v,inf);}
I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};} I operator-(I a,I b){return {dn(a.l-b.h),up(a.h-b.l)};}
I operator-(I a){return {-a.h,-a.l};}
I operator*(I a,I b){double w[]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};return {dn(*std::min_element(w,w+4)),up(*std::max_element(w,w+4))};}
I operator/(I a,I b){if(b.l<=0&&b.h>=0)throw std::runtime_error("division through zero");return a*I(dn(1/b.h),up(1/b.l));}
I sq(I a){return {a.l<=0&&a.h>=0?0:dn(std::min(a.l*a.l,a.h*a.h)),up(std::max(a.l*a.l,a.h*a.h))};}
I sqrti(I a){return {dn(std::sqrt(std::max(0.,a.l))),up(std::sqrt(a.h))};}
double mag(I a){return std::max(std::abs(a.l),std::abs(a.h));} I widen(I a,double h){return a+I(-h,h);}
I hull(I a,I b){return {std::min(a.l,b.l),std::max(a.h,b.h)};}
bool nz(I a){return a.l>0||a.h<0;}
const I pi(3.141592653589793,3.1415926535897936);
I sinPoly(I a,bool cosine){I t=cosine?I(1):a,tot=t,x2=sq(a);int b=cosine?0:1;for(int j=1;j<=11;j++){t=-(t*x2)/I((2*j+b-1)*(2*j+b));tot=tot+t;}t=t*x2/I((24+b-1)*(24+b));return widen(tot,mag(t));}
struct Cell{bool valid=false;I r,z,dr,dz;I turn;};
int main(int argc,char**argv){
 int N=argc>1?std::atoi(argv[1]):32768,M=argc>2?std::atoi(argv[2]):2048;
 I target=argc>3?I(dn(std::atof(argv[3])),up(std::atof(argv[3]))):I(dn(.430),up(.430));
 if(N%M||N%4||M<4)throw std::runtime_error("invalid partition");
 int K;std::cin>>K;std::vector<I> c(K+1);double zval;I b4;for(int k=1;k<=K;k++){double d;std::cin>>d;double err=(k<=2?1.e-7:0.);c[k]={dn(d-err),up(d+err)};b4=b4+I(mag(c[k]))*I(k*k)*I(k*k);}std::cin>>zval;I Z(dn(zval),up(zval));
 std::vector<I> sint(2*N);
 for(int j=0;j<2*N;j++){int t=j;bool neg=t>=N;if(neg)t-=N;if(t>N/2)t=N-t;bool co=t>N/4;if(co)t=N/2-t;I x=pi*I(t)/I(N);I val=sinPoly(x,co);sint[j]=neg?-val:val;}
 I hw=pi/I(N),dphi=hw*I(2);std::vector<Cell> groups(M);double diam=0,kmax=0,rmin=inf;
 for(int i=0;i<N;i++){
  int j=2*i+1;I r(1),dr,dd,ddd;for(int k=1;k<=K;k++){int h=int((1LL*k*j)%(2*N));I s=sint[h],C=sint[(h+N/2)%(2*N)];r=r+c[k]*C;dr=dr-c[k]*s*I(k);dd=dd-c[k]*C*I(k*k);ddd=ddd+c[k]*s*I(k*k*k);}
  I D2=widen(dd,((I(mag(ddd))+b4*hw/I(2))*hw).h);I D1=widen(dr,(I(mag(D2))*hw).h);I R=widen(r,(I(mag(D1))*hw).h);
  I z=widen(Z*sint[j],(Z*hw).h),dz=widen(Z*sint[(j+N/2)%(2*N)],(Z*hw).h);
  I sp2=sq(D1)+sq(dz);if(sp2.l<=0||R.l<=0)throw std::runtime_error("singularity");
  I num=-(D1*z)-dz*D2;double km=mag(num/(sp2*sqrti(sp2)));double kq=mag(dz/(R*sqrti(sp2)));kmax=std::max(kmax,std::max(km,kq));rmin=std::min(rmin,R.l);
  diam=std::max(diam,(I(2)*sqrti(sq(R)+sq(z))).h);
  auto &g=groups[i/(N/M)];if(!g.valid){g.r=R;g.dr=D1;g.z=z;g.dz=dz;g.valid=true;}else{g.r=hull(g.r,R);g.dr=hull(g.dr,D1);g.z=hull(g.z,z);g.dz=hull(g.dz,dz);}
  g.turn=g.turn+I(mag(num/sp2))*dphi;
 }
 std::vector<I> pref(M+1);for(int i=0;i<M;i++)pref[i+1]=pref[i]+I(groups[i].turn.h);
 int failed=0,turnOK=0,chordOK=0,tangentOK=0;double samplefail=inf;
 I threshold=sq(I(2)*target);
 for(int i=0;i<M;i++)for(int j=i;j<M;j++){
  I forward=pref[j+1]-pref[i],back=pref[M]-(pref[j]-pref[i+1]);
  if(forward.h<pi.l||back.h<pi.l){turnOK++;continue;}
  const auto &a=groups[i],&b=groups[j];I dx=b.r-a.r,dz=b.z-a.z,dist=sq(dx)+sq(dz);
  if(dist.l>threshold.h){chordOK++;continue;}
  if(nz(dx*a.dr+dz*a.dz)||nz(dx*b.dr+dz*b.dz)){tangentOK++;continue;}
  failed++;samplefail=std::min(samplefail,dist.l);
 }
 bool success=!failed&&(I(kmax)*target).h<1&&rmin>target.h;
 std::cout<<std::setprecision(17)<<"D_upper "<<diam<<" k_upper "<<kmax<<" r_min "<<rmin<<" reach_trial "<<target.l<<" reach_over_D "<<dn(target.l/diam)<<" turn "<<turnOK<<" chord "<<chordOK<<" tangent "<<tangentOK<<" failed "<<failed<<" success "<<success<<"\n";
 return success?0:1;
}
