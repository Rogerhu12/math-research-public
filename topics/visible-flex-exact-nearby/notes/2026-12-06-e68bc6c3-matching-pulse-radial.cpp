// Interval enclosure of the two-parameter smooth meridian, independent of the angular design.
// Compile with g++ -O3 -std=c++17 -fno-fast-math -ffp-contract=off.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using std::max;
using std::min;
struct I { double l,h; I(double v=0):l(v),h(v){} I(double lo,double hi):l(lo),h(hi){} };
constexpr double eps=0x1p-48;
double down(double x){return x-eps*(std::abs(x)+1);}
double up(double x){return x+eps*(std::abs(x)+1);}
I dec(double x){return {down(x),up(x)};}
I operator+(I a,I b){return {down(a.l+b.l),up(a.h+b.h)};}
I operator-(I a){return {-a.h,-a.l};}
I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){
 double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;
 return {down(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s)))};
}
I operator/(I a,I b){
 if(b.l<=0&&b.h>=0)throw std::runtime_error("division through zero");
 return a*I(down(1/b.h),up(1/b.l));
}
I sq(I v){double a=v.l*v.l,b=v.h*v.h;return {(v.l<=0&&v.h>=0)?0:down(min(a,b)),up(max(a,b))};}
I root(I v){if(v.l<0)throw std::runtime_error("sqrt");return {down(std::sqrt(v.l)),up(std::sqrt(v.h))};}
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
double ab(I v){return max(std::abs(v.l),std::abs(v.h));}
I clip(I a,double low,double high){return {max(low,min(high,a.l)),max(low,min(high,a.h))};}
void need(bool ok,const char*msg){if(!ok)throw std::runtime_error(msg);}
struct J {I v,d;};
// Around |z|<=5, the 42nd-order Taylor remainder is <5^43/43!.
// Absolute rounding error of the scalar 42-term recurrence is <400*u*exp(5).
J trig(I z){
 need(ab(z)<5,"trig domain");
 double m=(z.l+z.h)/2, r=up(max(std::abs(m-z.l),std::abs(z.h-m)));
 double term=1,s=0,c=1;
 for(int j=1;j<=42;j++){term*=m/j;if((j&3)==1)s+=term;else if((j&3)==2)c-=term;else if((j&3)==3)s-=term;else c+=term;}
 double ee=up(r+1.e-11);return {{down(s-ee),up(s+ee)},{down(c-ee),up(c+ee)}};
}
double S(double x){x=max(0.,min(1.,x));return x*x*x*(10+x*(-15+6*x));}
double ramp(double x){if(x<=-.05)return 0;if(x>=.05)return x;
 double t=(x+.05)/.1;return .1*t*t*t*t*(2.5+t*(t-3));}
J pulse(I z,bool base){
 if(z.l>3.3||(!base&&z.h<-.07))return {};
 auto sc=trig(z);
 if(base&&z.h<1.6)return sc;
 I x=sc.v;
 if(x.l>.050000000003)return sc;
 if(x.h<-.050000000003)return {};
 // The rounded ramp is convolved in x with a symmetric probability kernel of radius 1e-12.
 double l=down(x.l-2e-12),h=up(x.h+2e-12);
 I val{max(0.,down(ramp(l)-2e-13)),up(ramp(h)+2e-13)};
 I der=clip(I(down(S((l+.05)/.1)-2e-13),up(S((h+.05)/.1)+2e-13)),0,1);
 return {val,der*sc.d};
}
struct Floor {I v,d,dd;};
Floor floorjet(I y){
 I t=(y-dec(.005))/dec(.395)+I(-2e-12,2e-12);
 if(t.h<0)return {};if(t.l>1)return {1,0,0};
 I x=clip(t,0,1),v=I(max(0.,down(S(x.l)-1e-13)),min(1.,up(S(x.h)+1e-13)));
 I d=30*sq(x)*sq(1-x)/dec(.395),dd=60*x*(1-x)*(1-2*x)/sq(dec(.395));
 return {v,d,dd};
}
struct Shape {I a,b,da,db,extra;};
Shape shape(I y,I w,I c){
 auto p=pulse(w*y,true);auto q=pulse(w*(y-c),false);auto f=floorjet(y);
 return {dec(.025)*f.v+2*p.v/w,q.v,dec(.025)*f.d+2*p.d,w*q.d,
         dec(.025)*(f.dd+sq(w)*f.v)};
}
struct State {I a=I(1.14981193481480,1.14981193481483),v=I(.56709422814239,.56709422814244),g=0,e=0;};
struct Bounds{double co=-1,L=-1,tau=-1,gU=1e6,gL=1e6,mK=1e6,der=1e6,W=0;};
struct Cell{double lo,hi;Bounds b;};
// The amplitude center serves only to propose interval endpoints.
double trial(double om,double c){
 const int n=280;double h=.72/n,f[n+1],g[n+1];
 for(int i=0;i<=n;i++){auto s=shape(i*h,om,c); f[i]=(s.a.l+s.a.h)/2;g[i]=(s.b.l+s.b.h)/2;}
 auto energy=[&](double A){double a=1.1498119348148124,v=.5670942281424102;
  for(int i=0;i<n;i++){double t=v-h*(f[i]+A*g[i])*a/2;a+=h*t;v=t-h*(f[i+1]+A*g[i+1])*a/2;}return v*v+.025*a*a;};
 double ll=2.7,hh=3.8;for(int j=0;j<25;j++){double m=(ll+hh)/2;if(energy(m)>1)hh=m;else ll=m;}return (ll+hh)/2;
}
Cell verify(I tt,I ss,double pad,int den){
 I w=dec(5.3)+dec(.8)*tt, c=dec(.0196)+dec(.0377)*tt+dec(.005)*ss;
 double tmp=trial((w.l+w.h)/2,(c.l+c.h)/2),lo=tmp-pad,hi=tmp+pad;
 std::array<I,3> amps={I(lo),I(hi),I(lo,hi)};std::array<State,3> states;
 I h=I(1)/den,h2=sq(h)/2,ht(0,h.h),p=dec(.20),tau=0,gu=0,gl=0;
 Bounds B;
 for(int i=0;i<72*den/100;i++){
  I y0=I(i)/den,yy=hull(y0,I(i+1)/den);
  auto S0=shape(y0,w,c),sw=shape(yy,w,c);
  for(int j=0;j<3;j++){
   I A=amps[j],K=sw.a+A*sw.b,K0=S0.a+A*S0.b,Kp=sw.da+A*sw.db;
   auto &z=states[j];I aw=z.a+I(-2,2)*ht,vw=z.v+I(-8,8)*ht;
   need(aw.l>0&&aw.h<2&&ab(vw)<2&&ab(K*aw)<8,"state rectangle");
   if(i&&yy.h<.69)need(K.l>0,"positive curvature");
   I an=z.a+h*z.v-h2*K*aw, vn=z.v-h*K0*z.a-h2*(Kp*aw+K*vw);
   if(j==2){
    I slope=vw/aw,co=4*K+sq(w);I remainder=sw.extra+slope*Kp;
    if(remainder.l<0){need(K.l>0,"cofactor root");co=co-remainder/K;}
    B.co=max(B.co,co.h);
    I gw=z.g+I(-9,9)*ht,ew=z.e+I(-25,25)*ht;
    I gpp=-(K*gw+sw.b*aw);
    need(ab(ew)<9 && ab(gpp)<25,"amplitude rectangle");
    I gn=z.g+h*z.e+h2*gpp;
    z.e=z.e-h*(K0*z.g+S0.b*z.a)-h2*(Kp*gw+K*ew+sw.db*aw+sw.b*vw);z.g=gn;
    if(i<21*den/100){
     need(aw.l>1&&vw.l>0&&vw.h<1,"barrier collar");
     I pw=hull(p,p+30*h),tw=hull(tau,tau+5*h);
     I taup=1/(sq(aw)*pw),dp=dec(.02)+dec(1.07)/(sq(aw)*(1-dec(2.14)*tw))
              +slope/pw*(sq(aw)*K+sq(dec(.237))/sq(aw));
     need(taup.l>=0&&taup.h<5&&dp.l>=0&&dp.h<30,"barrier rectangle");
     I ri=1/root(1-sq(vw));
     gu=gu+h*sq(aw)*K*(1/pw-ri);
     gl=gl+h*sq(aw)*K*(ri-1/(4-2*yy));
     tau=tau+h*taup;p=p+h*dp;
    }
    if(i<43*den/100)B.W=max(B.W,(sq(vw)+sq(aw)*K).h);
    if(i>=18*den/100&&i<43*den/100)B.mK=min(B.mK,K.l);
   }
   z.a=an;z.v=vn;
  }
 }
 auto energy=[&](const State&s){return sq(s.v)+dec(.025)*sq(s.a);};
 auto&z=states[2];I d=2*(z.v*z.e+dec(.025)*z.a*z.g);
 need(energy(states[0]).h<1&&energy(states[1]).l>1&&d.l>0,"amplitude bracket");
 need(z.v.h<0&&z.a.l>.4,"regular sphere");I u=dec(.025)*sq(z.a);
 I length=dec(.72)+z.a*(1+u/6+3*sq(u)/40+sq(u)*u/(7*(1-u)));
 B.L=length.h;B.der=d.l;B.tau=tau.h;B.gU=gu.l;B.gL=gl.l;
 return {lo,hi,B};
}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<double>::is_iec559);
 int nt=argc>1?std::atoi(argv[1]):96,ns=argc>2?std::atoi(argv[2]):12,den=argc>3?std::atoi(argv[3]):2000;
 int start=argc>4?std::atoi(argv[4]):0,end=argc>5?std::atoi(argv[5]):nt;
 double pad=argc>6?std::atof(argv[6]):.05;need(den%100==0&&nt>0&&ns>0&&start>=0&&end<=nt,"parameter grid");
 Bounds all;double last=0,maxgap=0;int done=0;std::vector<double> prev(ns);
 if(start>0)for(int j=0;j<ns;j++) {
   I t=hull(I(start-1)/nt,I(start)/nt),s=hull(I(2*j)/ns-1,I(2*(j+1))/ns-1);
   I w=dec(5.3)+dec(.8)*t,c=dec(.0196)+dec(.0377)*t+dec(.005)*s;
   prev[j]=trial((w.l+w.h)/2,(c.l+c.h)/2)-pad;
 }
 for(int i=start;i<end;i++)for(int j=0;j<ns;j++){
  try{
   I t=hull(I(i)/nt,I(i+1)/nt),s=hull(I(2*j)/ns-1,I(2*(j+1))/ns-1);
   auto a=verify(t,s,pad,den);auto b=a.b;
   if(std::getenv("PULSE_DEBUG"))std::cerr<<i<<" "<<j<<" co="<<b.co<<" L="<<b.L<<" gains="<<b.gU<<" "<<b.gL<<" tau="<<b.tau<<" mK="<<b.mK<<"\n";
   need(b.co<53.8756&&b.L<1.690&&b.gU>.217&&b.gL>.217&&b.tau<.45&&b.mK>1.96&&b.W<11,"geometry");
   all.co=max(all.co,b.co);all.L=max(all.L,b.L);all.gU=min(all.gU,b.gU);all.gL=min(all.gL,b.gL);
   all.tau=max(all.tau,b.tau);all.mK=min(all.mK,b.mK);all.der=min(all.der,b.der);
   all.W=max(all.W,b.W);if(j>0)maxgap=max(maxgap,std::abs(last-a.lo));
   if(i>0)maxgap=max(maxgap,std::abs(prev[j]-a.lo));
   need(maxgap+1e-6<2*pad,"adjacent amplitude intervals");
   prev[j]=last=a.lo;done++;
  }catch(const std::exception&e){std::cerr<<"failed "<<i<<' '<<j<<' '<<e.what()<<"\n";return 1;}
 }
 std::cout<<std::setprecision(14)<<"cells "<<done<<" co "<<all.co<<" L "<<all.L<<" tau "<<all.tau
 <<" gains "<<all.gU<<' '<<all.gL<<" innerK "<<all.mK<<" E_A "<<all.der<<" W "<<all.W<<" adjacentGap "<<maxgap<<"\n";
}
