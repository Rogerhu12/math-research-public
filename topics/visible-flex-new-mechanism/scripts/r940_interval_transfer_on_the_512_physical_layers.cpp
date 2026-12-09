// A certificate kernel using outward IEEE binary64 arithmetic and exact constant-slope flow.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

static_assert(std::numeric_limits<double>::is_iec559);
double up(double x){return std::nextafter(x,INFINITY);}
double dn(double x){return std::nextafter(x,-INFINITY);}
struct I{double a,b; I(double x=0):a(x),b(x){} I(double x,double y):a(x),b(y){}};
I operator+(I x,I y){return {dn(x.a+y.a),up(x.b+y.b)};}
I operator-(I x){return {-x.b,-x.a};}
I operator-(I x,I y){return x+(-y);}
I operator*(I x,I y){
 double a=x.a*y.a,b=x.a*y.b,c=x.b*y.a,d=x.b*y.b;
 return {dn(std::min({a,b,c,d})),up(std::max({a,b,c,d}))};
}
I operator/(I x,I y){
 if(y.a<=0&&y.b>=0)throw std::runtime_error("denominator interval contains zero");
 return x*I(dn(1/y.b),up(1/y.a));
}
double mag(I x){return std::max(std::abs(x.a),std::abs(x.b));}
double mign(I x){return (x.a>0)?x.a:((x.b<0)?-x.b:0);}
I sym(double b){return {-b,b};}
double get(std::ifstream& in){double x;if(!in.read(reinterpret_cast<char*>(&x),8))throw std::runtime_error("short binary");return x;}
I readI(std::ifstream& in){double a=get(in),b=get(in);return {a,b};}
struct M{I a,b,c,d; M(I a=1,I b=0,I c=0,I d=1):a(a),b(b),c(c),d(d){}};
M mul(const M& x,const M& y){return {x.a*y.a+x.b*y.c,x.a*y.b+x.b*y.d,x.c*y.a+x.d*y.c,x.c*y.b+x.d*y.d};}
double ub(I x){return x.b;}
struct Stage{double gainlo,gainhi;std::array<double,6> peaks{};};
int main(int argc,char** argv){
 try{
 std::ifstream in(argv[1],std::ios::binary);
 const int n=std::atoi(argv[2]),j=std::atoi(argv[3]),m=j*j,lam=m*(m-1);
 const I w7=readI(in),A7=readI(in),r7=readI(in),wc=readI(in);
 I physical=w7/r7*lam*A7*I(.79,.91);
 std::vector<Stage> stages; I ninth;
 for(int si=515;si>=0;--si){
  I unit=readI(in);
  // Q is a chosen, exactly represented change of units, not a physical datum.
  const I Q((unit.a+unit.b)*.5*((si>=2&&si<=513)?std::sqrt(lam):1.));
  const I x=physical/Q;const double mid=(x.a+x.b)*.5,rad=mag(x-I(mid));
  M total;Stage out{};
  const int legs=(si>=2&&si<=513)?4:1;
  for(int leg=0;leg<legs;++leg){
   const I start=readI(in),length=readI(in);const int kind=static_cast<int>(get(in));
   const int count=(kind==0||kind==3)?1:n;
   for(int i=count-1;i>=0;--i){
    const I w=readI(in);const double wr=(kind==0)?0:get(in);
    const I d=length/count,r=start+d*i,r1=r+d;
    const I wm=(kind==0)?w:I(.5*(w.a+w.b));
    M flow(1-m*d/r1,-d*Q/wm,lam*d*wm/(Q*r*r1),1+m*d/r);
    const I f=total.a+total.b*x,b=total.c+total.d*x;
    double fbound,bbound;
    if(kind!=0){
     const I U=Q/w,V=lam*w/(Q*r*r);
     // Elementwise exponential of the nonnegative matrix with equal diagonals.
     const I UD=d*U.b,VD=d*V.b,diag=d*m/r;
     if(diag.b>=1 || ub(UD*VD)>=1)throw std::runtime_error("substep majorant too large");
     const I e=1/((1-diag)*(1-UD*VD));
     const I ju=d*mag(Q/w-Q/wm),jv=d*mag(lam*(w-wm)/(Q*r*r));
     const I ee=e*e;
     const double diagerr=ub(ee*(UD*jv+VD*ju));
     flow.a=flow.a+sym(diagerr);flow.d=flow.d+sym(diagerr);
     flow.b=flow.b+sym(ub(ee*(ju+UD*UD*jv)));
     flow.c=flow.c+sym(ub(ee*(jv+VD*VD*ju)));
     fbound=ub(e*(mag(f)+UD*mag(b)));
     bbound=ub(e*(mag(b)+VD*mag(f)));
    }else{
     // f_rr=0 exactly, and g=w(f_r-mf/r).
     const I fleft=(flow.a*total.a+flow.b*total.c)+(flow.a*total.b+flow.b*total.d)*x;
     fbound=std::max(mag(fleft),mag(f));
     const double frmag=mag(m*f/r1+Q*b/w);
     bbound=ub(w/Q*(frmag+m*I(fbound)/r));
    }
    const I ff=fbound,gg=I(bbound)*Q,fr=m*ff/r+gg/w,frr=wr*gg/(w*w);
    const I aa=r1*gg/(m-1),da=w*fr,dda=wr*fr+w*frr;
    const double curr[]={ff.b,fr.b,frr.b,aa.b,da.b,dda.b};
    for(int k=0;k<6;++k)out.peaks[k]=std::max(out.peaks[k],curr[k]);
    total=mul(flow,total);
   }
  }
  const I gain=total.a+total.b*x,at=total.a+total.b*mid;
  out.gainlo=mign(gain);out.gainhi=mag(gain);
  if(out.gainlo==0)throw std::runtime_error("height changes sign over enclosure: stage "+std::to_string(si)+" gain "+std::to_string(gain.a)+","+std::to_string(gain.b)+" input "+std::to_string(x.a)+","+std::to_string(x.b));
  // det(total)=1 for the true physical traceless system, for every fixed Q.
  const I bymid=(total.c+total.d*mid)/at;
  const double extent=ub(I(rad)/(I(out.gainlo)*out.gainlo));
  physical=Q*(bymid+sym(extent));
  if(si==10)ninth=physical;
  stages.push_back(out);
 }
 const I cutrad=argc>5?I(std::stod(argv[4]),std::stod(argv[5])):I(.9849999999999999,.9850000000000001);
 const I cut=m+(cutrad/wc)*physical;
 std::cout<<std::setprecision(17)<<"{\"cut\":["<<cut.a<<","<<cut.b<<"],\"ninth_physical_ratio\":["<<ninth.a<<","<<ninth.b<<"],\"stages\":[";
 for(int i=stages.size()-1;i>=0;--i){if(i!=(int)stages.size()-1)std::cout<<",";
 const auto &s=stages[i];std::cout<<"["<<s.gainlo<<","<<s.gainhi;
 for(auto z:s.peaks)std::cout<<","<<z;std::cout<<"]";}
 std::cout<<"]}\n";
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
 return 0;
}
