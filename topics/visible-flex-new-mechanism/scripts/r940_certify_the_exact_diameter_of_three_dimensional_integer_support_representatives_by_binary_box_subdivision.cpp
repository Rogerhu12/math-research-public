// Exact diameter of the rounded three-dimensional support representatives.
// A coordinate split affects only speed. Every pruning bound is integer.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using I = std::int64_t;
using V = std::array<I,3>;
struct Node { V lo{},hi{}; int begin=0,end=0,left=-1,right=-1; };
class Diameter {
    std::vector<V> p;
    std::vector<int> order;
    std::vector<Node> nodes;
    I record=-1;
    int a=0,b=0;
    I visited=0, exact_pairs=0;
    int build(int l,int h) {
        Node o; o.begin=l;o.end=h;o.lo=o.hi=p[order[l]];
        for(int j=l+1;j<h;j++)for(int k=0;k<3;k++) {
            o.lo[k]=std::min(o.lo[k],p[order[j]][k]);o.hi[k]=std::max(o.hi[k],p[order[j]][k]);}
        int id=nodes.size();nodes.push_back(o);
        if(h-l>20) {
            int k=0;for(int j=1;j<3;j++)if(o.hi[j]-o.lo[j]>o.hi[k]-o.lo[k])k=j;
            int m=l+(h-l)/2;
            std::nth_element(order.begin()+l,order.begin()+m,order.begin()+h,
                [&](int a,int b){return p[a][k]<p[b][k] || (p[a][k]==p[b][k] && a<b);});
            int x=build(l,m),y=build(m,h);nodes[id].left=x;nodes[id].right=y;
        }
        return id;
    }
    I upper(int i,int j) const {
        I s=0;for(int k=0;k<3;k++){I d=std::max(nodes[i].hi[k]-nodes[j].lo[k],nodes[j].hi[k]-nodes[i].lo[k]);s+=d*d;}return s;
    }
    I sq(int i,int j) const { I s=0; for(int k=0;k<3;k++){I z=p[i][k]-p[j][k];s+=z*z;}return s; }
    void update(int i,int j) {I v=sq(i,j);if(v>record){record=v;a=i;b=j;}}
    void walk(int i,int j) {
        visited++; if(upper(i,j)<=record)return;
        const Node &x=nodes[i],&y=nodes[j];
        if(x.left<0 && y.left<0){
            for(int k=x.begin;k<x.end;k++)for(int l=(i==j?k+1:y.begin);l<y.end;l++){update(order[k],order[l]);exact_pairs++;}
            return;
        }
        std::array<std::array<I,3>,3> cand{};int n=0;
        auto put=[&](int u,int v){cand[n++]={upper(u,v),u,v};};
        if(i==j){put(x.left,x.right);put(x.left,x.left);put(x.right,x.right);}
        else if(y.left<0 || (x.left>=0 && x.end-x.begin>=y.end-y.begin)){put(x.left,j);put(x.right,j);}
        else{put(i,y.left);put(i,y.right);}
        std::sort(cand.begin(),cand.begin()+n,[](const auto&a,const auto&b){return a[0]>b[0];});
        for(int k=0;k<n;k++)if(cand[k][0]>record)walk(int(cand[k][1]),int(cand[k][2]));
    }
public:
    void run(const char *file,int n) {
        if(n<2 || n>5000000)throw std::runtime_error("invalid point count");
        p.resize(n);std::ifstream f(file,std::ios::binary);
        if(!f.read(reinterpret_cast<char *>(p.data()),sizeof(V)*n))throw std::runtime_error("truncated data");
        for(const auto&v:p)for(I x:v)if(x < -20000000 || x > 20000000)throw std::runtime_error("coordinate range");
        order.resize(n);std::iota(order.begin(),order.end(),0);build(0,n);
        for(int iter=0,source=0;iter<5;iter++){int far=source;for(int j=0;j<n;j++)if(sq(source,j)>sq(source,far))far=j;update(source,far);source=far;}
        walk(0,0);
        std::cout<<record<<" "<<a<<" "<<b<<" "<<visited<<" "<<exact_pairs<<" "<<nodes.size()<<"\n";
    }
};
int main(int argc,char **argv){if(argc!=3)return 2;Diameter d;d.run(argv[1],std::stoi(argv[2]));}
