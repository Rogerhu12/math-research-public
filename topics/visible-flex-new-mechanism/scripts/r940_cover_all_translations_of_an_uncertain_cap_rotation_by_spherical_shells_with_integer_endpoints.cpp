// Exclude translations by closed necessary balls and strictly open forbidden balls.
// Input centers and radii are already enclosed in units of 1e-6 world length.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <utility>
#include <vector>
using I=std::int64_t;
struct Ball { I x,y,z,r; };
struct Box { I x,y,half; int depth; };
static I root(I q) {
    I z=static_cast<I>(std::sqrt(static_cast<long double>(q)));
    while ((z+1)*(z+1)<=q) ++z;
    while (z*z>q) --z;
    return z;
}
static bool empty_box(const Box& box,const Ball* up,int nu,const Ball* forbid,int nf,I lo,I hi) {
    for(int i=0;i<nu;++i){
        const Ball b=up[i];
        I dx=std::max<I>(0,std::abs(b.x-box.x)-box.half);
        I dy=std::max<I>(0,std::abs(b.y-box.y)-box.half);
        I q=b.r*b.r-dx*dx-dy*dy;
        if(q<0)return true;
        // Ceiling retains both extremes of the real interval.
        I k=root(q);if(k*k<q)++k;
        lo=std::max(lo,b.z-k);hi=std::min(hi,b.z+k);
        if(lo>hi)return true;
    }
    std::vector<std::pair<I,I>> ranges;
    ranges.reserve(256);
    for(int i=0;i<nf;++i){
        const Ball b=forbid[i]; if (b.r<=0)continue;
        I dx=std::abs(b.x-box.x)+box.half,dy=std::abs(b.y-box.y)+box.half;
        I q=b.r*b.r-dx*dx-dy*dy;if(q<=0)continue;
        I k=root(q); I a=b.z-k,h=b.z+k;
        if(a<lo && h>hi)return true;
        if(h>lo && a<hi && a<h)ranges.emplace_back(a,h);
    }
    std::sort(ranges.begin(),ranges.end());
    I current=lo;
    for(auto a:ranges){
        if(a.first>=current)return false;
        current=std::max(current,a.second);
        if(current>hi)return true;
    }
    return false;
}
extern "C" int cover(const Ball* up,int nu,const Ball* f,int nf,I lo,I hi,int maxdepth,I* stats){
    // 2.359296 > 1.614 + .8352^2 is the whole pole envelope at each selected phase.
    std::vector<Box> todo={{0,0,2359296,0}};
    stats[0]=stats[1]=0;
    while(!todo.empty()){
        Box b=todo.back();todo.pop_back();++stats[0];
        if(empty_box(b,up,nu,f,nf,lo,hi)){++stats[1];continue;}
        if(b.depth==maxdepth){stats[2]=b.x;stats[3]=b.y;return 0;}
        I half=b.half/2;
        for(int u:{-1,1})for(int v:{-1,1})
            todo.push_back({b.x+half*u,b.y+half*v,half,b.depth+1});
    }
    return 1;
}
