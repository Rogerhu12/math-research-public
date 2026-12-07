#include "global_skin_predicates.hpp"
#include <set>
#include <string>

struct StateInterval{Wide lo,hi;I err;};
StateInterval lower_upper(const ProofData& w,I lower,I eta,I half){
    Wide lo=Wide(M)*M*(square(lower)-2*Wide(w.sweep));
    Wide hi=w.upper+Wide(M)*eta*(4*Wide(w.gradhi)+2*Wide(w.sigma))+3*Wide(M)*M*square(eta);
    if(lo>hi)throw std::runtime_error("inverted exact interval");
    I err=M*eta+roothi(hi-lo),dx=roothi(3*square(half));
    Wide osc=4*Wide(M)*(w.gradhi+err)*dx+2*Wide(M)*M*square(dx);
    return {lo-osc,hi+osc,err};
}
I margin(const P& axis,const P& d,const StateInterval& w,I dx){
    Wide dot=0,n2=0;
    for(int k=0;k<3;++k){dot+=Wide(axis[k])*d[k];n2+=square(axis[k]);}
    if(dot<=0)return -M*Q;
    // d is the rounded dual minus x, within one integer unit of x minus the feasible mean.
    return static_cast<I>(Wide(M)*dot/roothi(n2))-w.err-M*(1+dx);
}
I split_lower(I dh,I other,I e,I variance,I eta){
    I hard=std::max(I(0),rootlo(std::max(I(0),dh-variance))-e);
    return std::min(hard,std::max(I(0),rootlo(other)-eta));
}

int main(int argc,char** argv){
  if(argc!=8)throw std::runtime_error("sites, old fixed material brackets, added true samples, mode, lower bounds, queries, final brackets");
  std::ifstream f(argv[1]);int n,nh;I scale,R,e,var,eta;f>>n>>nh>>scale>>R>>e>>var>>eta;
  if(n!=34355||nh!=22529||scale!=Q||R!=Q/2)throw std::runtime_error("wrong continuous physical source");
  std::vector<P> pts(n);
  for(auto& a:pts)for(auto& t:a)f>>t;
  std::vector<P> other(pts.begin()+nh,pts.end());
  std::ifstream extra(argv[3]);int ne;extra>>ne;for(int i=0;i<ne;++i){P a;for(auto& v:a)extra>>v;pts.push_back(a);}
  if(!f||!extra)throw std::runtime_error("incomplete feasible sites");
  std::vector<Vec> p(pts.size());for(size_t i=0;i<p.size();++i)for(int k=0;k<3;++k)p[i][k]=double(pts[i][k])/Q;
  Nearest tr(p);ExactTree et(pts),ot(other);std::ifstream old(argv[2]),lower(argv[5]);
  std::ofstream queries(argv[6]),out(argv[7]);
  const bool final=std::string(argv[4])=="apply";
  for(int i=0;i<4;++i){
    I id,dx,previous,norm0,scale0;P z,d0,delta;old>>id;
    for(auto& a:z)old>>a;for(auto& a:d0)old>>a;for(auto& a:delta)old>>a;
    old>>dx>>previous>>norm0>>scale0;
    if(!old||scale0!=Q)throw std::runtime_error("bad fixed material line");
    auto w=witnesses(z,pts,p,tr,et);I otherlo=std::max(I(0),rootlo(ot.nearest2(w.dual))-eta);
    queries<<id;for(auto v:w.dual)queries<<" "<<v;queries<<" "<<otherlo<<"\n";
    if(!final)continue;
    I id2,certified;P y;lower>>id2;for(auto& a:y)lower>>a;lower>>certified;
    if(!lower||id2!=id||y!=w.dual)throw std::runtime_error("lower bound does not match exact dual point");
    auto b=lower_upper(w,std::min(otherlo,certified),std::max(I(2),eta),0);
    P d;I len2=0;for(int k=0;k<3;++k){d[k]=w.dual[k]-z[k];len2+=d[k]*d[k];}
    // The original certified material point on z + t delta is unchanged.
    I E=(b.err+M-1)/M+2+dx;
    out<<id;for(I a:z)out<<" "<<a;for(I a:d)out<<" "<<a;for(I a:delta)out<<" "<<a;
    out<<" "<<dx<<" "<<E<<" "<<rootlo(len2)<<" "<<Q<<"\n";
    std::cout<<"SHARP_NORMAL_CONE "<<id<<" "<<dx<<" "<<E<<" "<<rootlo(len2)<<" "<<Q;
    for(I v:d)std::cout<<" "<<v;std::cout<<" old_cone "<<previous<<" "<<norm0<<"\n";
  }
  if(!queries||!out)throw std::runtime_error("incomplete output");
}
