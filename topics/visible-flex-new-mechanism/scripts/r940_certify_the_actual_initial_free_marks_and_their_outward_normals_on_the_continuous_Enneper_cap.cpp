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

int main(int argc,char**argv){
  if(argc!=4)throw std::runtime_error("source, four rational reference marks, and true mark output required");
  std::ifstream f(argv[1]);int n,nh;I scale,R,e,var,eta;
  f>>n>>nh>>scale>>R>>e>>var>>eta;
  if(n!=34355||nh!=22529||scale!=Q||R!=Q/2)throw std::runtime_error("source mismatch");
  std::vector<P> pts(n);std::vector<Vec> p(n);
  for(int i=0;i<n;++i)for(int k=0;k<3;++k){f>>pts[i][k];p[i][k]=double(pts[i][k])/Q;}
  std::vector<P> h(pts.begin(),pts.begin()+nh),o(pts.begin()+nh,pts.end());
  Nearest tree(p);ExactTree all(pts),hard(h),other(o);Wide target=Wide(2)*M*M*square(R);
  auto val=[&](const P& x){
    auto w=witnesses(x,pts,p,tree,all);
    I lower=split_lower(hard.nearest2(w.dual),other.nearest2(w.dual),e,var,eta);
    return std::make_pair(w,lower_upper(w,lower,eta,0));
  };
  std::ifstream in(argv[2]);std::ofstream out(argv[3]);int number;in>>number;
  for(int i=0;i<number;++i){
    int id;P z,d,delta,plus,minus;in>>id;for(auto& a:z)in>>a;
    auto mid=val(z);I len2=0;for(int k=0;k<3;++k){d[k]=mid.first.dual[k]-z[k];len2+=d[k]*d[k];}
    bool done=false;
    for(I step:{100LL,250LL,600LL,1400LL,3200LL,6500LL,13500LL,27000LL}){
      I size2=0;for(int k=0;k<3;++k){delta[k]=rounddiv(step*d[k],roothi(len2));size2+=delta[k]*delta[k];plus[k]=z[k]+delta[k];minus[k]=z[k]-delta[k];}
      auto high=val(plus),low=val(minus);
      if(!(low.second.hi<target&&high.second.lo>target))continue;
      I dx=roothi(size2);
      if(margin(delta,d,mid.second,dx)<=0)continue;
      I E=(mid.second.err+M-1)/M+2+dx;
      out<<id;for(I a:z)out<<" "<<a;for(I a:d)out<<" "<<a;for(I a:delta)out<<" "<<a;
      out<<" "<<dx<<" "<<E<<" "<<rootlo(len2)<<" "<<Q<<"\n";
      std::cout<<"TRUE_INITIAL_MARK_BRACKET "<<id<<" "<<dx<<" "<<E<<" "<<rootlo(len2)<<" "<<Q<<std::endl;
      done=true;break;
    }
    if(!done)throw std::runtime_error("true initial material mark remains unbracketed");
  }
  if(!in||!out)throw std::runtime_error("incomplete directed marks");
}
