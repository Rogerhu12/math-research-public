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
  if(argc!=5)throw std::runtime_error("source, true fine quadrant, surface proposals, output");
  int n,nh,nf;I scale,R,e0,v0,eta,e,v;std::ifstream f(argv[1]);f>>n>>nh>>scale>>R>>e0>>v0>>eta;
  if(n!=34355||nh!=22529||R!=Q/2||scale!=Q)throw std::runtime_error("wrong native cap");
  std::vector<P> raw(n);for(auto& p:raw)for(auto& a:p)f>>a;
  std::vector<P> other(raw.begin()+nh,raw.end());std::ifstream grid(argv[2]);grid>>nf>>e>>v;
  std::vector<P> quad(nf);std::set<P> ring;
  for(auto& p:quad){for(auto& a:p)grid>>a;for(I sx:{-1,1})for(I sy:{-1,1})ring.insert({sx*p[0],sy*p[1],p[2]});}
  std::vector<P> A(ring.begin(),ring.end());A.insert(A.end(),other.begin(),other.end());
  std::vector<Vec> a(A.size());for(size_t i=0;i<a.size();++i)for(int j=0;j<3;++j)a[i][j]=double(A[i][j])/Q;
  Nearest tr(a);ExactTree tree(A),hard(quad),ofree(other);Wide target=2*Wide(M)*M*square(R);
  auto oracle=[&](const P& x){
    auto w=witnesses(x,A,a,tr,tree);P y=w.dual;y[0]=std::abs(y[0]);y[1]=std::abs(y[1]);
    return std::make_pair(w,lower_upper(w,split_lower(hard.nearest2(y),ofree.nearest2(w.dual),e,v,eta),eta,0));
  };
  int count;std::ifstream m(argv[3]);m>>count;std::ofstream out(argv[4]);
  int hits=0;I maxE=0,maxDX=0;
  for(int i=0;i<count;++i){
    int id;P p,d; m>>id;for(auto& k:p)m>>k;
    auto mid=oracle(p);I norm2=0;for(int k=0;k<3;++k){d[k]=mid.first.dual[k]-p[k];norm2+=d[k]*d[k];}
    bool hit=false;
    for(I step:{128LL,640LL,2560LL,10240LL,20480LL,40960LL,81920LL,163840LL}){
       P dm,pm,pp;I s2=0;for(int j=0;j<3;++j){dm[j]=rounddiv(step*d[j],roothi(norm2));s2+=dm[j]*dm[j];pm[j]=p[j]-dm[j];pp[j]=p[j]+dm[j];}
       I dx=roothi(s2);if(margin(dm,d,mid.second,dx)<=0)continue;
       if(oracle(pm).second.hi>=target||oracle(pp).second.lo<=target)continue;
       I E=(mid.second.err+M-1)/M+2+dx;
       out<<id;for(auto a:p)out<<" "<<a;for(auto a:d)out<<" "<<a;
       out<<" "<<dx<<" "<<E<<" "<<rootlo(norm2)<<"\n";
       hits++;maxDX=std::max(maxDX,dx);maxE=std::max(maxE,E);hit=true;break;
    }
    if(!hit){out<<id;for(auto a:p)out<<" "<<a;for(auto a:d)out<<" "<<a;out<<" -1 -1 "<<rootlo(norm2)<<"\n";}
  }
  if(!f||!grid||!m||!out)throw std::runtime_error("incomplete true samples");
  std::cout<<"COMPLETE_PROJECTED_CAP_MATERIAL_BRACKETS "<<count<<" "<<hits<<" "<<maxDX<<" "<<maxE<<" "<<Q<<std::endl;
}
