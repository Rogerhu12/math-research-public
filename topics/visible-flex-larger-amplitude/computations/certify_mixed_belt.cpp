// Closed-box bounds for the whole coupled-waist path. Compile without fast math or FMA contraction.
#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
struct I {double lo,hi; I(double x=0):lo(x),hi(x){} I(double l,double h):lo(l),hi(h){}};
double dn(double x){return std::nextafter(x,-INFINITY);} double up(double x){return std::nextafter(x,INFINITY);}
I operator+(I a,I b){return {dn(a.lo+b.lo),up(a.hi+b.hi)};}
I operator-(I a){return {-a.hi,-a.lo};} I operator-(I a,I b){return a+-b;}
I operator*(I a,I b){double v[]={a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi};return {dn(*std::min_element(v,v+4)),up(*std::max_element(v,v+4))};}
I operator/(I a,I b){if(b.lo<=0)throw std::domain_error("positive denominator");return a*I(dn(1/b.hi),up(1/b.lo));}
I sq(I x){return {x.lo<=0&&x.hi>=0?0:dn(std::min(x.lo*x.lo,x.hi*x.hi)),up(std::max(x.lo*x.lo,x.hi*x.hi))};}
I root(I x){if(x.lo<0)throw std::domain_error("square root");return {dn(std::sqrt(x.lo)),up(std::sqrt(x.hi))};}
I mag(I x){return {0,std::max(-x.lo,x.hi)};}
I rat(int n,int d){return I(n)/I(d);}
using V=std::array<I,3>;
I dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
I norm(V a){return sq(a[0])+sq(a[1])+sq(a[2]);}
V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
struct Trig{std::array<I,10> s,c;I weight;};
Trig trig(int i,int n){
  I z(static_cast<double>(i)/n,static_cast<double>(i+1)/n),a=I(1)+sq(z);
  Trig g;g.weight=I(2)/a;g.s[0]=0;g.c[0]=1;g.c[1]=(I(1)-sq(z))/a;g.s[1]=I(2)*z/a;
  for(int k=2;k<=9;++k){int j=k/2,l=k-j;g.c[k]=g.c[j]*g.c[l]-g.s[j]*g.s[l];g.s[k]=g.s[j]*g.c[l]+g.c[j]*g.s[l];}
  return g;
}
struct Path{std::array<I,4> a,v;};
Path path(I t){
  const std::array<I,4> start={0,rat(-3280,100000),rat(1365,100000),rat(1193,100000)};
  const std::array<I,4> end={0,rat(14832,100000),rat(5419,100000),rat(-893,100000)};
  std::array<I,4> a,v={0,rat(20728,100000),rat(-7113,100000),rat(14,100000)};
  for(int j=1;j<4;++j)a[j]=start[j]+t*(end[j]-start[j]);
  a[0]=-rat(54,100)-rat(3,35)*a[2];v[0]=-rat(41,100)-v[2]/I(3);
  for(int j=0;j<4;++j)v[j]=sq(t)*v[j];return {a,v};
}
std::pair<I,I> rhov(Trig const&g, Path const& p){I rho=0,v=0;for(int j=0;j<4;++j){rho=rho+p.a[j]*g.c[2*j+2];v=v+p.v[j]*g.s[2*j+2];}return {rho,v};}
I cardinal(I b0,const Path& P) {
 I out=b0;
 for(int j=0;j<4;++j){int k=2*j+2;out=out+P.a[j]*(rat(1,k+1)-rat(1,k-1))/I(2);}
 return out;
}
void endpoints(I r0,I w,I pi) {
 const int n=16384;Path p=path(I(1)),z=path(I(0));std::vector<Trig> gs;std::vector<std::pair<I,I>> vv;
 for(int i=0;i<n;i++){gs.push_back(trig(i,n));vv.push_back(rhov(gs.back(),p));}
 auto avg=[&](double b){I out=0;for(int i=0;i<n;i++)out=out+gs[i].weight*root(sq(I(b)+vv[i].first)+sq(vv[i].second));return out*I(2)/(I(n)*pi);};
 double low=.78,hi=.84,sl=low,sh=hi; if(avg(low).hi>=r0.lo||avg(hi).lo<=r0.hi)throw std::domain_error("endpoint root");
 for(int i=0;i<25;i++){double b=(low+hi)/2;if(avg(b).hi<r0.lo)low=b;else hi=b;b=(sl+sh)/2;if(avg(b).lo>r0.hi)sh=b;else sl=b;}
 I l0=cardinal(r0,z),l1=cardinal(I(low,sh),p),d=root(sq(rat(36,100))+sq(rat(205,1000))+sq(l0-l1));
 double rmax=0;
 for(auto&g:gs){I y=-r0*g.s[1],zz=r0*g.c[1];for(int j=0;j<4;j++){int k=2*j+2;y=y-z.a[j]*(g.s[k+1]/I(k+1)+g.s[k-1]/I(k-1))/I(2);zz=zz+z.a[j]*(g.c[k+1]/I(k+1)-g.c[k-1]/I(k-1))/I(2);}rmax=std::max(rmax,root(sq(y)+sq(zz)+sq(w)).hi);}
 double diam=up(2*rmax);I ratio=d/I(diam);
 if(!(d.lo>.417 && diam<2.084 && ratio.lo>.2))throw std::domain_error("initial diameter or amplitude gate");
 std::fprintf(stderr,"endpoint b in [%.12f,%.12f] l0 %.12f l1 <= %.12f witness >= %.12f D <= %.12f ratio >= %.12f\n",low,sh,l0.lo,l1.hi,d.lo,diam,ratio.lo);
}
int main(int argc,char**argv){
 const int nt=argc>1?std::atoi(argv[1]):256,n=argc>2?std::atoi(argv[2]):4096; if(nt<1||n<1||(nt&(nt-1))||(n&(n-1)))return 2;
 std::vector<Trig> tr;tr.reserve(n);for(int i=0;i<n;i++)tr.push_back(trig(i,n));
 const I r0=I(.8590125446526646),w=rat(6,1000),pi(3.1415926535897927,3.141592653589794);
 endpoints(r0,w,pi);
 unsigned long long leaves=0,split=0; double kmax=0,hmax=0,jmin=2,supmin=9,wedgemin=9,projmin=9,rhomin=9,minU=9,maxU=0,w0k=0,abs_shear=0,planar_speed=9;
 for(int it=0;it<nt;++it){
  I t(double(it)/nt,double(it+1)/nt);const Path P=path(t);
  std::vector<std::pair<I,I>> vals;vals.reserve(n);for(auto&g:tr)vals.push_back(rhov(g,P));
  // Separate b's with upper and lower integral below/above target. Every point of the t box is covered.
  auto mean=[&](double b){I v=0;for(int i=0;i<n;++i){auto [h,a]=vals[i];v=v+tr[i].weight*root(sq(I(b)+h)+sq(a));}return v*I(2)/(I(n)*pi);};
  double z=(it+.5)/nt,guess=r0.lo-.052*z*z*z*z;
  double low=guess-.008,high=guess+.008;while(mean(low).hi>=r0.lo)low-=.004;while(mean(high).lo<=r0.hi)high+=.004;
  double ll=low,lr=high,ul=low,ur=high;
  for(int q=0;q<14;q++){double m=(ll+lr)/2;if(mean(m).hi<r0.lo)ll=m;else lr=m;}
  for(int q=0;q<14;q++){double m=(ul+ur)/2;if(mean(m).lo>r0.hi)ur=m;else ul=m;}
  low=ll;high=ur;
  I b0(low,high);minU=std::min(minU,low);maxU=std::max(maxU,high);
  auto cover=[&](auto&& self,int i,int den,Trig const&g)->void{
   auto coeff=rhov(g,P);I r=b0+coeff.first,v=coeff.second,r1=0,r2=0,r3=0,v1=0,v2=0,v3=0;
   I y=-b0*g.s[1],zz=b0*g.c[1],xx=0;
   for(int h=0;h<4;++h){int k=2*h+2;I a=P.a[h],b=P.v[h],c=g.c[k],s=g.s[k];
     r1=r1-I(k)*a*s;r2=r2-I(k*k)*a*c;r3=r3+I(k*k*k)*a*s;
     v1=v1+I(k)*b*c;v2=v2-I(k*k)*b*s;v3=v3-I(k*k*k)*b*c;
     xx=xx-b*c/I(k);y=y-a*(g.s[k+1]/I(k+1)+g.s[k-1]/I(k-1))/I(2);
     zz=zz+a*(g.c[k+1]/I(k+1)-g.c[k-1]/I(k-1))/I(2);
   }
   // Relative to the orthonormal frame (e_x, e_phi, e_phi_perp).
   V X={xx,y*g.c[1]+zz*g.s[1],-y*g.s[1]+zz*g.c[1]};
   V d={v,-r,0},a={v1,-r1,-r},b={v2,r-r2,-I(2)*r1},c={v3,I(3)*r1-r3,r-I(3)*r2};
   V Q=cross(d,a);I VV=norm(d),WW=norm(Q),sp=root(VV),ql=root(WW),F=dot(Q,b),kap=ql/(VV*sp),h=F/(WW*kap);
   I hp=VV*(dot(Q,c)+I(3)*F*(dot(d,a)/VV-dot(Q,cross(d,b))/WW))/(WW*ql);
   I J=I(1)-w*mag(hp);if(J.lo<=0)throw std::domain_error("folded interval");
   I kk=kap*(I(1)+sq(h)),kb=kk/J;
   V nor=cross(d,Q),B=Q,T=d;for(int m=0;m<3;++m){nor[m]=nor[m]/(sp*ql);T[m]=T[m]/sp;B[m]=B[m]/ql;}
   I supp=dot(X,nor);I wedge=X[1]*T[2]-X[2]*T[1]-w*mag(B[1]*T[2]-B[2]*T[1]);
   I proj=X[1]*nor[1]+X[2]*nor[2]-w*mag((B[0]+h*T[0])*nor[0]);
   if((kb.hi>=3.55||proj.lo<=.2||wedge.lo<=.4||mag(h).hi>=2|| (r/sp).lo<=.85) && den<131072){
       ++split;self(self,2*i,2*den,trig(2*i,2*den)); self(self,2*i+1,2*den,trig(2*i+1,2*den));return;
   }
   ++leaves;abs_shear=std::max(abs_shear,mag(h).hi);planar_speed=std::min(planar_speed,(r/sp).lo);
   kmax=std::max(kmax,kb.hi);w0k=std::max(w0k,kk.hi);hmax=std::max(hmax,mag(hp).hi);jmin=std::min(jmin,J.lo);
   supmin=std::min(supmin,supp.lo);wedgemin=std::min(wedgemin,wedge.lo);projmin=std::min(projmin,proj.lo);rhomin=std::min(rhomin,r.lo);
  };
  for(int i=0;i<n;++i)cover(cover,i,n,tr[i]);
 }
 if(!(abs_shear<2 && planar_speed>.85 && kmax<3.55 && jmin>.92 && rhomin>.309 && wedgemin>.6 && projmin>.34))throw std::domain_error("full annulus gate");
 std::fprintf(stderr,"absolute shear <= %.12f horizontal speed ratio >= %.12f\n",abs_shear,planar_speed);
 std::fprintf(stderr,"leaves=%llu split=%llu\n",leaves,split);
 std::printf("{\"time_cells\":%d,\"angle_cells\":%d,\"max_curvature\":%.12f,\"center_max_curvature\":%.12f,\"max_shear_derivative\":%.12f,\"J_min\":%.12f,\"support_min\":%.12f,\"angular_wedge_min\":%.12f,\"projected_normal_min\":%.12f,\"rho_min\":%.12f,\"b0_min\":%.12f,\"b0_max\":%.12f}\n",nt,n,kmax,w0k,hmax,jmin,supmin,wedgemin,projmin,rhomin,minU,maxU);
}
