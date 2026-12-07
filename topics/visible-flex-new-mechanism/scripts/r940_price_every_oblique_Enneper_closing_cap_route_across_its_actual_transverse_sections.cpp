#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <tuple>
#include <vector>
using I=long long;
using Point=std::array<I,3>;
using Pair=std::pair<I,I>;
constexpr I Q=6553600,H=Q/32;
I root_floor(I n){
    I x=std::sqrt((long double)n);
    while(x*x>n)--x;
    while((x+1)*(x+1)<=n)++x;
    return x;
}
I nearest_grid(I n){return n>=0?(n+H/2)/H:-((-n+H/2)/H);}
I sq(I n){return n*n;}
struct Section {
    std::vector<Pair> tiles;
    std::map<Pair,I> cache;
    I lower_radius(Pair c){
        auto it=cache.find(c);if(it!=cache.end())return it->second;
        I best=std::numeric_limits<I>::max();
        for(const auto &p:tiles){
            I u=std::max({0LL,p.first-c.first,c.first-p.first-1});
            I v=std::max({0LL,p.second-c.second,c.second-p.second-1});
            best=std::min(best,u*u+v*v);
        }
        if(best==std::numeric_limits<I>::max())throw std::runtime_error("empty separating section");
        return cache[c]=root_floor(H*H*best);
    }
};
void append_hull(std::vector<Pair>& h,Pair p){
    while(h.size()>=2){
        auto a=h[h.size()-2],b=h.back();
        if((b.second-a.second)*(p.first-b.first)>(p.second-b.second)*(b.first-a.first))break;
        h.pop_back();
    }
    h.push_back(p);
}
I price(const Point& a,const Point& b,int axis,Pair c,std::map<I,Section>& sections){
    int v=(axis+1)%3,w=(axis+2)%3;
    auto radius=[&](const Point& p){return root_floor(sq(p[v]-c.first*H)+sq(p[w]-c.second*H));};
    std::vector<Pair> h;append_hull(h,{a[axis],radius(a)});
    for(auto it=sections.upper_bound(a[axis]+3);it!=sections.end()&&it->first<b[axis]-3;++it)
        append_hull(h,{it->first,it->second.lower_radius(c)});
    append_hull(h,{b[axis],radius(b)});I dist=-6;
    for(size_t k=1;k<h.size();++k)
        dist+=root_floor(sq(h[k].first-h[k-1].first)+sq(h[k].second-h[k-1].second));
    return dist;
}
int main(int argc,char**argv){
    if(argc!=5)throw std::runtime_error("expected marked points, possible cubes, pending angular rectangles and output");
    std::ifstream a0(argv[1]),c0(argv[2]),f(argv[3]);std::ofstream out(argv[4]);
    int n,m,nn;a0>>n;std::vector<Point> mark(n);
    for(auto& p:mark)for(auto& x:p)a0>>x;
    c0>>nn;std::array<std::map<I,std::set<Pair>>,3> sets;
    for(int i=0;i<nn;++i){
        Point c;for(auto& x:c)c0>>x;
        for(int axis=0;axis<3;++axis)for(int offset=0;offset<=1;++offset){
            I j=c[axis]+offset-256;if(j%2)continue;
            sets[axis][j*H].insert({c[(axis+1)%3]-256,c[(axis+2)%3]-256});
        }
    }
    std::array<std::map<I,Section>,3> sec;
    for(int i=0;i<3;++i)for(auto& p:sets[i])
        sec[i][p.first*1LL].tiles.assign(p.second.begin(),p.second.end());
    f>>m;I count=0,maxgain=0;
    for(int row=0;row<m;++row){
        int i,j;I requested;f>>i>>j>>requested;
        I best=0;int bestaxis=-1;Pair bestcenter{};
        for(int ax=0;ax<3;++ax){
            const Point* a=&mark[i];const Point* b=&mark[j];if((*b)[ax]<(*a)[ax])std::swap(a,b);
            if((*b)[ax]-(*a)[ax]<Q/4)continue;
            int v=(ax+1)%3,w=(ax+2)%3;
            auto cx=nearest_grid(((*a)[v]+(*b)[v])/2),cy=nearest_grid(((*a)[w]+(*b)[w])/2);
            // Real center locations are used to propose physical projected barriers.
            // Every candidate, including the best one, receives the same integer proof.
            std::set<Pair> ctr={{cx,cy},{nearest_grid((*a)[v]),nearest_grid((*a)[w])},
              {nearest_grid((*b)[v]),nearest_grid((*b)[w])},{0,0}};
            for(int d:{4,10,22,38})for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)
                if(dx||dy)ctr.insert({cx+d*dx,cy+d*dy});
            for(auto center:ctr){
                I pr=price(*a,*b,ax,center,sec[ax]);
                if(pr>best){best=pr;bestaxis=ax;bestcenter=center;}
            }
        }
        if(best>requested)++count;
        maxgain=std::max(maxgain,best-requested);
        out<<i<<" "<<j<<" "<<requested<<" "<<best<<" "<<bestaxis<<" "<<bestcenter.first<<" "<<bestcenter.second<<"\n";
    }
    if(!a0||!c0||!f||!out)throw std::runtime_error("incomplete actual section proof");
    std::cout<<"DIRECTED_CAP_SECTION_HULL_BOUNDS "<<m<<" "<<count<<" "<<maxgain<<" "<<Q<<std::endl;
}
