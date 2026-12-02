// Exhaustive integer point-ball queries for two directed normal sheets.
// Python has checked all coordinate ranges before any signed 64-bit square.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
using Z=std::int64_t;
using P=std::array<Z,3>;
struct Node {P lo,hi; int begin,end,left=-1,right=-1;};
struct Search {
  std::vector<P> minus,plus;std::vector<int> order;
  std::vector<Node> nodes;
  std::vector<Z> allowable;
  Z ns=0,nu=0,bound=0,close=0,far=0,visited=0,leaves=0;
  Z worst=std::numeric_limits<Z>::max();int wi=-1,wj=-1;
  int build(int b,int e) {
    Node node;node.lo=node.hi=minus[order[b]];node.begin=b;node.end=e;
    for(int j=b+1;j<e;j++)for(int k=0;k<3;k++){
      node.lo[k]=std::min(node.lo[k],minus[order[j]][k]);node.hi[k]=std::max(node.hi[k],minus[order[j]][k]);
    }
    int at=nodes.size();nodes.push_back(node);
    if(e-b>24){
      int axis=0;for(int k=1;k<3;k++)if(node.hi[k]-node.lo[k]>node.hi[axis]-node.lo[axis])axis=k;
      int m=(b+e)/2;std::nth_element(order.begin()+b,order.begin()+m,order.begin()+e,
        [&](int x,int y){return minus[x][axis]<minus[y][axis];});
      int l=build(b,m),r=build(m,e);nodes[at].left=l;nodes[at].right=r;
    }
    return at;
  }
  void query(int i,int at) {
    ++visited;const Node& n=nodes[at];Z dist=0;const P& p=plus[i];
    for(int k=0;k<3;k++){Z x=std::max<Z>(0,std::max(n.lo[k]-p[k],p[k]-n.hi[k]));dist+=x*x;}
    if(dist>bound)return;
    if(n.left>=0){query(i,n.left);query(i,n.right);return;}
    ++leaves;
    for(int h=n.begin;h<n.end;h++) {
      int j=order[h];Z d=0;
      for(int k=0;k<3;k++){Z x=p[k]-minus[j][k];d+=x*x;}
      if(d>bound)continue;
      Z gap=std::abs(i/nu-j/nu);gap=std::min(gap,ns-gap);
      if(std::abs(i%nu-j%nu)<=allowable[gap]){++close;continue;}
      ++far;if(d<worst){worst=d;wi=i;wj=j;}
    }
  }
};
int main(int argc,char** argv) {
  if(argc!=2)return 2;
  try {
    std::ifstream f(argv[1],std::ios::binary);Search s;
    Z head[4];f.read(reinterpret_cast<char*>(head),sizeof(head));
    Z count=head[0];s.ns=head[1];s.nu=head[2];s.bound=head[3];
    if(!f||count!=s.ns*s.nu||count<1||count>3000000||s.bound<0)throw std::runtime_error("invalid dimensions");
    auto pull=[&](auto& v){f.read(reinterpret_cast<char*>(v.data()),v.size()*sizeof(v[0]));};
    s.allowable.resize(s.ns/2+1);s.minus.resize(count);s.plus.resize(count);
    pull(s.allowable);pull(s.minus);pull(s.plus);
    if(!f)throw std::runtime_error("truncated integer sheet data");
    P lo=s.minus.front(),hi=lo;
    for(const auto* cloud:{&s.minus,&s.plus})for(P p:*cloud)for(int k=0;k<3;k++){
      lo[k]=std::min(lo[k],p[k]);hi[k]=std::max(hi[k],p[k]);
    }
    __int128 limit=0;for(int k=0;k<3;k++){__int128 d=(__int128)hi[k]-lo[k];limit+=d*d;}
    if(limit>std::numeric_limits<Z>::max())throw std::runtime_error("squared distance could overflow");
    s.order.resize(count);std::iota(s.order.begin(),s.order.end(),0);
    s.nodes.reserve(count/6+10);s.build(0,count);
    for(int i=0;i<count;i++)s.query(i,0);
    std::cout<<"{\"near_diagonal_node_pairs\":"<<s.close<<",\"unresolved_far_node_pairs\":"<<s.far
       <<",\"bounds_visited\":"<<s.visited<<",\"leaf_visits\":"<<s.leaves
       <<",\"worst_squared\":"<<(s.far?s.worst:-1)<<",\"source\":"<<s.wi<<",\"target\":"<<s.wj<<"}\n";
  }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
