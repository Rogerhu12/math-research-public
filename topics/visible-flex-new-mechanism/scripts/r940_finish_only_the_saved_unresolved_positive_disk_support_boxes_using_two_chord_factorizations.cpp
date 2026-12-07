#define main previous_support_run
#include "original_support.cpp"
#undef main
#include <sstream>
I intersect(I a,I b){I z(std::max(a.a,b.a),std::min(a.b,b.b));if(z.a>z.b)throw std::logic_error("empty analytic overlap");return z;}
I trace_support(const Box& b){
 I a=b[0],s=b[1],tau=b[2],l=b[3],il=I(1)/l,c=l+il;
 I ca=(I(1)-sq(a))/(I(1)+sq(a)),sa=I(2)*a/(I(1)+sq(a));
 I cb=(I(1)-sq(s))/(I(1)+sq(s)),sb=I(2)*s/(I(1)+sq(s));
 unit_trim(ca);unit_trim(sa);unit_trim(cb);unit_trim(sb);cb.a=std::max(0.,cb.a);
 V end{q*ca,q*sa},v{cb*ca-sb*sa,cb*sa+sb*ca};unit_trim(v[0]);unit_trim(v[1]);
 I m0=I(2)*q*cb,len=m0*tau,u=m0*(I(1)-tau),pv=q*cb-len;
 V p{end[0]-len*v[0],end[1]-len*v[1]};
 for(I &x:p){x.a=std::max(x.a,-q.b);x.b=std::min(x.b,q.b);}
 V y{l*p[0],il*p[1]},w{l*v[0],il*v[1]};
 I G=intersect(dot(w,v),il+(l-il)*sq(v[0]));G.a=std::max(G.a,il.a);G.b=std::min(G.b,l.b);
 I A=dot(y,v),m=I(2)*A+len*G;
 m=intersect(m,(p[0]+end[0])*w[0]+(p[1]+end[1])*w[1]);
 I E=I(1)-q2,e=E+len*u,zp=l*sq(p[0])+il*sq(p[1]);
 I k=I(1)-(I(1)+sq(l))*sq(p[0])-(I(1)+sq(il))*sq(p[1]);
 I kz=I(1)-(I(1)+sq(l))*sq(end[0])-(I(1)+sq(il))*sq(end[1]);
 k.a=std::max(dmin.a,k.a);k.b=std::min(1.,k.b);kz.a=std::max(dmin.a,kz.a);kz.b=std::min(1.,kz.b);
 I ch=rt(k),zz=rt(kz),W=(I(0)-c)*m/(ch+zz);
 I ydotw=intersect(dot(y,w),c*A-pv);
 I base=u*A+zp+I(2)*m*ydotw+G*(e/I(2)+k)-(I(2)*k-e)*sq(W)/c*(I(.5)+zz/ch);
 I penalty=I(3)*H*R/(I(2)*ch*E)*(sq(ch*w[0]-W*y[0])+sq(ch*w[1]-W*y[1]));
 return I(4)*ch/(I(3)*H*e)*(base-penalty);
}
std::pair<Node,Node> splitbox(const Node& n){
 double best=-1;int d=0;const double weights[]={1.7,1.2,.8,.7/std::max(1.,n.b[3].a)};
 for(int i=0;i<4;i++){double h=n.b[i].width()*weights[i];if(h>best){best=h;d=i;}}
 Node a=n,b=n;double m=(a.b[d].a+b.b[d].b)/2;a.b[d].b=m;b.b[d].a=m;a.dep++;b.dep++;return {a,b};
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 int cut=std::atoi(argv[1]),shard=std::atoi(argv[2]),count=std::atoi(argv[3]);unsigned long long seen=0,accepted=0,out=0,old=0,num=0,selected=0;
 double margin=1e10;std::string line;std::ifstream in("pending-"+std::to_string(cut)+".txt");std::vector<Node> work;
 while(std::getline(in,line)){std::istringstream st(line);Node n;st>>n.dep;
  for(I &v:n.b){std::string lo,hi;st>>lo>>hi;v.a=std::strtod(lo.c_str(),nullptr);v.b=std::strtod(hi.c_str(),nullptr);}
  if(!st)throw std::runtime_error("saved node");old++;std::vector<Node> p{n};
  for(int k=0;k<8;k++){std::vector<Node> next;for(auto v:p){auto z=splitbox(v);next.push_back(z.first);next.push_back(z.second);}p.swap(next);}
  for(auto v:p){if(num++%count==(unsigned)shard){work.push_back(v);selected++;}}
 }
 if(old!=(cut==6?8:18))throw std::runtime_error("unexpected recovery count");
 std::ofstream left("remaining.txt");auto keep=[&](Node n){out++;left<<n.dep;for(I z:n.b)left<<' '<<std::hexfloat<<z.a<<' '<<z.b;left<<'\n';};
 while(!work.empty()){Node n=work.back();work.pop_back();seen++;double h=trace_support(n.b).a;
  if(h<=0)h=cost(n.b).a;
  if(h>0){accepted++;margin=std::min(margin,h);continue;}
  if(n.dep>=74||seen>=80000000){keep(n);if(seen>=80000000){for(auto j:work)keep(j);work.clear();}continue;}
  auto z=splitbox(n);work.push_back(z.first);work.push_back(z.second);
 }
 std::cout<<std::setprecision(16)<<"SUPPORT_RESUME "<<cut<<' '<<shard<<" selected "<<selected<<" boxes "<<seen<<" certified "<<accepted<<" unresolved "<<out<<" margin "<<margin<<"\n";
}
