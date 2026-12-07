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
const I q=Q(27,500),H=Q(1,16),R=Q(121,250),targetD=Q(483,100);
I twice_h=Q(954,250);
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
using Box=array<I,5>;
struct State{Box x;int depth;};
struct Audit{uint64_t total=0,skipped=0,good=0,pending=0;int depth=0;double min_margin=100;};
I mixed(const array<I,3>&x,const array<I,3>&y){return sq(x[0]-y[1])+sq(x[1]-y[0])+sq(x[2]+y[2]+twice_h);}
double price(const Box &b,string mode){
 Field P=field(b[0],b[1],b[4]),L=field(b[2],b[3],b[4]);
 if(mode=="diameter"){
   auto a=P.C[0],c=L.C[0];
   I same=sq(a[0]+c[0])+sq(a[1]+c[1])+sq(a[2]-c[2]);
   I other=sq(a[0]+c[1])+sq(a[1]+c[0])+sq(a[2]+c[2]+twice_h);
   return down(sq(targetD-I(2)*R).a-std::max(same.b,other.b));
 }
 if(mode=="focus"){
   double best=-100;
   for(int s:{0,2})for(int t:{0,2})best=std::max(best,mixed(P.C[s],L.C[t]).a);
   return down(best-sq(I(4)*R).b);
 }
 double gap=100;
 for(auto p:array<array<int,2>,6>{{{0,1},{2,1},{1,0},{1,2},{2,0},{0,2}}}){
  int s=p[0],t=p[1];I cost=(s==1||t==1)?R:I(2)*R;
  gap=std::min(gap,down(mixed(P.C[s],L.C[t]).a-sq(cost).b));
 }
 return gap;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 const string mode=argv[1];int slab=std::atoi(argv[2]),parts=std::atoi(argv[3]);
 I safety=I(1)-q2/I(3)-Q(2,3)*I(256)*q2-H*R*I(16)/(I(1)-q2);
 if(safety.a<=0)return 3;
 I zl=I(1)+Q(15*slab,parts),zr=I(1)+Q(15*(slab+1),parts);
 I minL=slab==0?Q(127,8):Q(113,8);
 I maxL=I(16);
 if(slab!=0){twice_h=twice_h+Q(3,50); minL=Q(113,8)+Q(15*(slab-1),8*(parts-1)); maxL=Q(113,8)+Q(15*slab,8*(parts-1));}
 Box b{I(0,q.b),I(0,q.b),I(0,q.b),I(0,q.b),I(minL.a,maxL.b)};
 std::vector<State> open{{b,0}};
 Audit a;std::ofstream unresolved("pending-"+mode+"-"+std::to_string(slab)+".txt");
 auto save=[&](const State&s){a.pending++;unresolved<<s.depth;for(I z:s.x)unresolved<<' '<<std::hexfloat<<z.a<<' '<<z.b;unresolved<<'\n';};
 while(!open.empty()){
  State s=open.back();open.pop_back();a.total++;a.depth=std::max(a.depth,s.depth);
  if(impossible(s.x[0],s.x[1])||impossible(s.x[2],s.x[3])){a.skipped++;continue;}
  double g=price(s.x,mode);
  if(g>1e-10){a.good++;a.min_margin=std::min(a.min_margin,g);continue;}
  if(a.total>7500000||s.depth>=65){save(s);if(a.total>7500000){for(auto &j:open)save(j);open.clear();}continue;}
  array<double,5> weights{1/q.b,.72/q.b,1/q.b,.72/q.b,.9/std::max(1.,s.x[4].a)};
  int id=0;double w=-1;for(int i=0;i<5;i++)if(s.x[i].width()*weights[i]>w){id=i;w=s.x[i].width()*weights[i];}
  double m=(s.x[id].a+s.x[id].b)/2;State lo=s,hi=s;lo.depth++;hi.depth++;lo.x[id].b=m;hi.x[id].a=m;
  open.push_back(hi);open.push_back(lo);
 }
 std::cout<<std::setprecision(16)<<"PAIR_BOX "<<mode<<" slab "<<slab<<" total "<<a.total<<" outside "<<a.skipped
          <<" certified "<<a.good<<" unresolved "<<a.pending<<" max_depth "<<a.depth<<" squared_margin "<<a.min_margin<<"\n";
 return 0;
}
