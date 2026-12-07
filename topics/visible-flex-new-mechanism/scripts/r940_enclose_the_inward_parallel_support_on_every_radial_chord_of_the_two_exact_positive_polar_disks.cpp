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
const I q=Q(27,500),H=Q(1,16),R=Q(121,250),twice_h=Q(954,250),targetD=Q(483,100);
const I q2=sq(q),dmin=I(1)-I(257)*q2;

// In the native material chart q is the positive disk radius and R is the rolling radius.
using Box=array<I,4>;
using V=array<I,2>;
I dot(V a,V b){return a[0]*b[0]+a[1]*b[1];}
void unit_trim(I &x){x.a=std::max(-1.,x.a);x.b=std::min(1.,x.b);}
I cost(const Box& b){
 I a=b[0],s=b[1],tau=b[2],l=b[3],il=I(1)/l,c=l+il;
 I ca=(I(1)-sq(a))/(I(1)+sq(a)),sa=I(2)*a/(I(1)+sq(a));
 I cb=(I(1)-sq(s))/(I(1)+sq(s)),sb=I(2)*s/(I(1)+sq(s));
 unit_trim(ca);unit_trim(sa);unit_trim(cb);unit_trim(sb);cb.a=std::max(0.,cb.a);
 V end{q*ca,q*sa},v{cb*ca-sb*sa,cb*sa+sb*ca};unit_trim(v[0]);unit_trim(v[1]);
 I len=I(2)*q*cb*tau;V p{end[0]-len*v[0],end[1]-len*v[1]};
 for(I &x:p){x.a=std::max(x.a,-q.b);x.b=std::min(x.b,q.b);}
 V y{l*p[0],il*p[1]},w{l*v[0],il*v[1]};
 I G=dot(w,v),A=dot(y,v),pv=dot(p,v),e=I(1)-sq(p[0])-sq(p[1]),E=I(1)-q2;
 e.a=std::max(e.a,E.a);e.b=std::min(e.b,1.);G.a=std::max(G.a,il.a);G.b=std::min(G.b,l.b);
 I k=I(1)-(I(1)+sq(l))*sq(p[0])-(I(1)+sq(il))*sq(p[1]);
 I kz=I(1)-(I(1)+sq(l))*sq(end[0])-(I(1)+sq(il))*sq(end[1]);
 k.a=std::max(k.a,dmin.a);kz.a=std::max(kz.a,dmin.a);k.b=std::min(k.b,1.);kz.b=std::min(kz.b,1.);
 I ch=rt(k),zz=rt(kz),wp= (I(0)-c)*(I(2)*A+len*G)/(ch+zz),u=I(2)*pv+len;
 // B=[X(q)-X(p)-len dX_p(v)]/len^2 and J=[N(q)-N(p)]/len.
 // Factor the axial B term as W^2*(3 ch/2+len*W)-3 ch*cG/2.
 I Bz=Q(4,3)/(H*c)*(sq(wp)*(ch/I(2)+zz)-Q(3,2)*ch*c*G);
 I nz=I(2)*k/e-I(1);
 I val=(I(0)-nz)*Bz;
 // Stereographic poles t=y/ch give the exact squared normal chord with no longitudinal cancellation.
 for(int i=0;i<2;i++){
   I Bi=Q(-2,3)/H*(u*v[i]+p[i]+(I(4)*A+I(2)*len*G)*w[i]+I(2)*G*y[i]);
   I Ji=ch*w[i]-wp*y[i];
   val=val-I(2)*ch*y[i]/e*Bi-I(2)*R/(e*E)*sq(Ji);
 }
 return val;
}
struct Node{Box b;int dep;};
int main(int argc,char**argv){
 if(argc!=3)return 2;
 int j=std::atoi(argv[1]),k=std::atoi(argv[2]);
 Box B{I(0,1),I(-1,1),I(0,1),I(1+15.*j/k,1+15.*(j+1)/k)};
 std::vector<Node> work{{B,0}};unsigned long long checked=0,pass=0,unresolved=0;double lower=1e20;int deep=0;
 std::ofstream pending("pending-"+std::to_string(j)+".txt");
 auto keep=[&](Node n){unresolved++;pending<<n.dep;for(I z:n.b)pending<<" "<<std::hexfloat<<z.a<<" "<<z.b;pending<<"\n";};
 while(!work.empty()){
  Node n=work.back();work.pop_back();checked++;deep=std::max(deep,n.dep);
  I s=cost(n.b);if(s.a>0){pass++;lower=std::min(lower,s.a);continue;}
  if(checked>=4500000 || n.dep>=60){keep(n);if(checked>=4500000){for(Node p:work)keep(p);work.clear();}continue;}
  double best=-1;int d=0;const double weights[]={1.7,1.2,.8,.7/std::max(1.,n.b[3].a)};
  for(int i=0;i<4;i++){double f=n.b[i].width()*weights[i];if(f>best){best=f;d=i;}}
  Node left=n,right=n;double m=(n.b[d].a+n.b[d].b)/2;
  left.b[d].b=m;right.b[d].a=m;left.dep++;right.dep++;work.push_back(right);work.push_back(left);
 }
 std::cout<<std::setprecision(16)<<"SUPPORT_BOX "<<j<<" "<<k<<" boxes "<<checked<<" certified "<<pass<<" unresolved "<<unresolved<<" margin "<<lower<<" depth "<<deep<<"\n";
 return 0;
}
