#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using std::array;
using std::string;
double down(double x){return std::nextafter(x,-std::numeric_limits<double>::infinity());}
double up(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
struct I{
    double a,b;
    I(double x=0):a(x),b(x){}
    I(double x,double y):a(x),b(y){}
    double width()const{return b-a;}
};
I Q(double a,double b){return I(down(a/b),up(a/b));}
I operator+(I x,I y){return I(down(x.a+y.a),up(x.b+y.b));}
I operator-(I x,I y){return I(down(x.a-y.b),up(x.b-y.a));}
I operator*(I x,I y){double d[]={x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b};
    return I(down(*std::min_element(d,d+4)),up(*std::max_element(d,d+4)));}
I operator/(I x,I y){if(y.a<=0)throw std::runtime_error("denominator");
    return x*I(down(1/y.b),up(1/y.a));}
I sq(I x){double d=std::max(x.a*x.a,x.b*x.b);
    double l=(x.a<=0&&x.b>=0)?0:down(std::min(x.a*x.a,x.b*x.b));return I(l,up(d));}
I rt(I x){if(x.b<0)throw std::runtime_error("sqrt");
    return I(x.a<=0?0:down(std::sqrt(x.a)),up(std::sqrt(std::max(0.,x.b))));}
double min_abs(I x){return x.a>0?x.a:(x.b<0?-x.b:0);}
const I q=Q(27,500),H=Q(1,16),R=Q(89,200),twice_h=Q(954,250),targetD=Q(873,200);
const I q2=sq(q),dmin=I(1)-I(257)*q2;
struct Field{array<array<I,3>,3> C;};
bool impossible(I x,I y){return (sq(x)+sq(y)).a>q2.b;}
Field field(I x,I y,I l){
 I inv=I(1)/l,g=sq(x)+sq(y);g.b=std::min(g.b,q2.b);
 I e=I(1)-g,z=l*sq(x)+inv*sq(y);
 I d=I(1)-(I(1)+sq(l))*sq(x)-(I(1)+sq(inv))*sq(y);
 d.a=std::max(d.a,dmin.a);d.b=std::min(1.,d.b);
 I w=rt(d);
 I height=Q(-4,3)/H*z*(I(1)+d/(I(1)+w)),nz=I(2)*d/e-I(1);
 I tx=I(1)-g/I(3)-Q(2,3)*z*l,ty=I(1)-g/I(3)-Q(2,3)*z*inv;
 Field W;
 for(int i=-1;i<=1;i++){
   I k=I(i)*R;
   W.C[i+1]={I(2)*x*(tx/H+k*w*l/e),I(2)*y*(ty/H+k*w*inv/e),height+k*nz};
   // Positivity of both horizontal scale factors on the whole native disk
   // follows from 1-q²/3-(2/3)*256*q²-H*R*16/(1-q²)>0.
   W.C[i+1][0].a=std::max(0.,W.C[i+1][0].a);
   W.C[i+1][1].a=std::max(0.,W.C[i+1][1].a);
 }
 return W;
}

using Box=array<I,5>;struct State{Box x;int dep;};
int main(int argc,char**argv){
 if(argc!=2)return 2;int mode=std::atoi(argv[1]);
 const I rad=Q(1,250),di=Q(33,10),df=Q(43,20);
 Box init{I(0,q.b),I(0,q.b),I(0,q.b),I(0,q.b),mode==0?I(14):(mode==1?I(1,14):I(1,16))};
 if(mode!=0){init[2]=I(0);init[3]=I(0);}
 std::vector<State> work{{init,0}};unsigned long long n=0,pass=0,out=0;double minm=1e20;
 double actual_hi=0;std::ofstream pending("pending-body.txt");
 while(!work.empty()){State s=work.back();work.pop_back();n++;
 auto b=s.x;
 if(impossible(b[0],b[1])||impossible(b[2],b[3]))continue;
 auto F=field(b[0],b[1],b[4]);auto A=F.C[0];double g=0;
 if(mode==0){auto B=field(b[2],b[3],b[4]).C[0];
  I inner=sq(A[0]+B[0])+sq(A[1]+B[1])+sq(A[2]-B[2]);
  I anchor=sq(rt(sq(A[0])+sq(A[1]))+rad)+sq(A[2]+di-R);
  double value=std::max(inner.b,anchor.b);
  g=down(sq(targetD-I(2)*R).a-value);if(g>0)actual_hi=std::max(actual_hi,up(std::sqrt(value)+2*R.b));
 }else{
  I l=b[4],raw=(mode==1?I(1)/l:l);
  I depth=di-(di-df)*(raw-Q(1,14))/(I(16)-Q(1,14));
  I e=I(1)-sq(b[0])-sq(b[1]);e.a=std::max(e.a,(I(1)-q2).a);
  I d=I(1)-(I(1)+sq(l))*sq(b[0])-(I(1)+sq(I(1)/l))*sq(b[1]);d.a=std::max(d.a,dmin.a);
  I w=rt(d),nx=I(2)*w*l*b[0]/e,ny=I(2)*w*b[1]/(l*e),nz=I(2)*d/e-I(1);
  I above=A[2]+depth-R;
  I sep=nx*A[0]+ny*A[1]+nz*above-rad*rt(sq(nx)+sq(ny));
  g=std::min(sep.a,down(above.a-.1));
 }
 if(g>0){pass++;minm=std::min(minm,g);continue;}
 if(n>30000000||s.dep>65){out++;pending<<s.dep;for(I t:b)pending<<' '<<std::hexfloat<<t.a<<' '<<t.b;pending<<'\n';continue;}
 double best=-1;int ax=0;for(int i=0;i<5;i++){double a=b[i].width()*(i==4?.65/std::max(1.,b[4].a):1/q.b);if(a>best){best=a;ax=i;}}
 double mid=(b[ax].a+b[ax].b)/2;State L=s,B=s;L.dep++;B.dep++;L.x[ax].b=mid;B.x[ax].a=mid;work.push_back(L);work.push_back(B);
 }
 std::cout<<std::setprecision(16)<<"ONE_CAP_BODY "<<mode<<" total "<<n<<" certified "<<pass<<" unresolved "<<out<<" margin "<<minm<<" diameter_upper "<<actual_hi<<"\n";
}
