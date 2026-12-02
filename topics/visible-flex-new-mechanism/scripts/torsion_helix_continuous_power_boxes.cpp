// Integer enclosure of the dual of a continuum of power sites. The floating
// small-ball fit only proposes integer witnesses; every accepted comparison is exact.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using I=std::int64_t;
using W=__int128_t;
using V=std::array<I,3>;
using D=std::array<long double,3>;
struct B { V lo,hi; };
struct Site { B cap,node; I wlo,whi; int kind=0; B dual{},ds{},du{}; };
struct Point { V x; I w; };
I dmin(const B& a,const B& b){
    I v=0;
    for(int j=0;j<3;j++){I z=std::max<I>({0,a.lo[j]-b.hi[j],b.lo[j]-a.hi[j]});v+=z*z;}
    return v;
}
I dmax(const B& a,const B& b){
    I v=0;
    for(int j=0;j<3;j++){I z=std::max(std::abs(a.lo[j]-b.hi[j]),std::abs(a.hi[j]-b.lo[j]));v+=z*z;}
    return v;
}
V midpoint(const B& b){V p;for(int j=0;j<3;j++)p[j]=b.lo[j]+(b.hi[j]-b.lo[j])/2;return p;}
void check(const B& b){
    for(int j=0;j<3;j++)if(b.lo[j]>b.hi[j]||b.lo[j]<=-(I(1)<<29)||b.hi[j]>=(I(1)<<29))
        throw std::runtime_error("Unordered enclosure or integer safety range exceeded");
}
void getbox(std::istream& in,B& b){for(auto& x:b.lo)in>>x;for(auto& x:b.hi)in>>x;check(b);}
void putbox(std::ostream& out,const B& a){for(I x:a.lo)out<<x<<' ';for(I x:a.hi)out<<x<<' ';}
I power(const Point& p,const V& v){return dmax(B{v,v},B{p.x,p.x})-p.w;}
bool same(const Point& a,const Point& b){return a.x==b.x&&a.w==b.w;}
D num(const V& v){return D{(long double)v[0],(long double)v[1],(long double)v[2]};}
long double dot(const D&a,const D&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
D dif(const D&a,const D&b){return D{a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
struct Fit{V b;std::vector<Point> support;};
Fit fit(const std::vector<Point>& pool){
    long double best=std::numeric_limits<long double>::infinity();
    Fit out{pool.front().x,{pool.front()}};
    int m=static_cast<int>(pool.size());
    for(int mask=1;mask<(1<<m);++mask){
        int k=__builtin_popcount(unsigned(mask)); if(k>4)continue;
        std::array<Point,4> p{};int z=0;
        for(int j=0;j<m;j++)if(mask&(1<<j))p[z++]=pool[j];
        D x=num(p[0].x),d[3]{};long double a[3][4]{};
        for(int i=0;i<k-1;i++)d[i]=dif(num(p[i+1].x),x);
        for(int i=0;i<k-1;i++){
            for(int j=0;j<k-1;j++)a[i][j]=dot(d[i],d[j]);
            a[i][k-1]=(dot(d[i],d[i])+p[0].w-p[i+1].w)/2;
        }
        bool singular=false;
        for(int j=0;j<k-1;j++){
            int piv=j;for(int i=j+1;i<k-1;i++)if(std::abs(a[i][j])>std::abs(a[piv][j]))piv=i;
            if(std::abs(a[piv][j])<1.e-6L){singular=true;break;}
            for(int h=j;h<k;h++)std::swap(a[piv][h],a[j][h]);
            long double t=a[j][j];for(int h=j;h<k;h++)a[j][h]/=t;
            for(int i=0;i<k-1;i++)if(i!=j){t=a[i][j];for(int h=j;h<k;h++)a[i][h]-=t*a[j][h];}
        }
        if(singular)continue;
        for(int i=0;i<k-1;i++)for(int j=0;j<3;j++)x[j]+=a[i][k-1]*d[i][j];
        if(std::any_of(x.begin(),x.end(),[](long double v){return !std::isfinite(v)||std::abs(v)>=(I(1)<<29)-1;}))continue;
        V b;for(int j=0;j<3;j++)b[j]=std::llround(x[j]);
        I val=std::numeric_limits<I>::min();for(const auto& t:pool)val=std::max(val,power(t,b));
        if(val<best){best=val;out.b=b;out.support.assign(p.begin(),p.begin()+k);}
    }
    return out;
}
struct Entry {B box;std::vector<int> cand;V start;int depth;};
struct Test {int kind;std::vector<int> cand;V b;};
bool overlaps(const B& a,const B& b){
    for(int j=0;j<3;j++)if(a.lo[j]>b.hi[j]||a.hi[j]<b.lo[j])return false;
    return true;
}
std::array<I,2> dotbox(const B& a,const B& c,const B& v){
    I lo=0,hi=0;for(int j=0;j<3;j++){
        I x=a.lo[j]-c.hi[j],y=a.hi[j]-c.lo[j];
        std::array<I,4> vals{{x*v.lo[j],x*v.hi[j],y*v.lo[j],y*v.hi[j]}};
        lo+=*std::min_element(vals.begin(),vals.end());hi+=*std::max_element(vals.begin(),vals.end());
    }return {lo,hi};
}
struct Solver{
    std::vector<Site>s;I T;int rounds;bool normal_filter=false;
    I normal_prunes=0,stationary_prunes=0;
    bool eligible(const Site& p,const B& a){
        if(!normal_filter||!p.kind)return true;
        if(!overlaps(p.dual,a)){normal_prunes++;return false;}
        if(p.kind==1){
            // The ds slot stores the full directed unit-normal box for interiors.
            for(int j=0;j<3;j++){
                int k=(j+1)%3;
                auto product=[&](int i,int l){
                    I x=a.lo[i]-p.cap.hi[i],y=a.hi[i]-p.cap.lo[i];
                    std::array<I,4> t{{x*p.ds.lo[l],x*p.ds.hi[l],y*p.ds.lo[l],y*p.ds.hi[l]}};
                    return std::array<I,2>{{*std::min_element(t.begin(),t.end()),*std::max_element(t.begin(),t.end())}};
                };
                auto u=product(j,k),v=product(k,j);
                if(u[0]>v[1]||v[0]>u[1]){normal_prunes++;return false;}
            }
            if(dotbox(a,p.cap,p.ds)[0]>0){normal_prunes++;return false;}
            return true;
        }
        const auto f=dotbox(a,p.cap,p.ds);
        if(f[0]>0||f[1]<0){stationary_prunes++;return false;}
        const auto g=dotbox(a,p.cap,p.du);
        if((p.kind==2&&g[0]>0)||(p.kind==3&&g[1]<0)){stationary_prunes++;return false;}
        return true;
    }
    struct Node {B hull,dual;I w;int begin,end,first=-1,second=-1;};
    std::vector<int> ids;
    std::vector<Node> tree;
    int hot=0;
    int build(int begin,int end){
        const Site& first=s[ids[begin]];Node v{first.cap,first.dual,first.whi,begin,end};
        for(int i=begin+1;i<end;i++){
            const Site& p=s[ids[i]];v.w=std::max(v.w,p.whi);
            for(int a=0;a<3;a++){v.hull.lo[a]=std::min(v.hull.lo[a],p.cap.lo[a]);v.hull.hi[a]=std::max(v.hull.hi[a],p.cap.hi[a]);v.dual.lo[a]=std::min(v.dual.lo[a],p.dual.lo[a]);v.dual.hi[a]=std::max(v.dual.hi[a],p.dual.hi[a]);}
        }
        int index=int(tree.size());tree.push_back(v);
        if(end-begin>12){
            int axis=0;for(int j=1;j<3;j++)if(v.hull.hi[j]-v.hull.lo[j]>v.hull.hi[axis]-v.hull.lo[axis])axis=j;
            int m=(begin+end)/2;
            std::nth_element(ids.begin()+begin,ids.begin()+m,ids.begin()+end,[&](int a,int b){
                return s[a].cap.lo[axis]+s[a].cap.hi[axis]<s[b].cap.lo[axis]+s[b].cap.hi[axis];});
            int a=build(begin,m),b=build(m,end);tree[index].first=a;tree[index].second=b;
        }
        return index;
    }
    I lb(int k,const B& a)const{return dmin(a,tree[k].hull)-tree[k].w;}
    void upper_site(int k,const B& a,I& hi){
        const Node& v=tree[k];if(hi<0||lb(k,a)>=hi)return;
        if(v.first<0){
            for(int i=v.begin;i<v.end;i++){int id=ids[i];I t=dmax(a,s[id].node)-s[id].wlo;
                if(t<hi){hi=t;hot=id;}}
        }else{
            int x=v.first,y=v.second;if(lb(y,a)<lb(x,a))std::swap(x,y);
            upper_site(x,a,hi);upper_site(y,a,hi);
        }
    }
    void candidates(int k,const B& a,I t,std::vector<int>& out){
        const Node& v=tree[k];if(lb(k,a)>t||(normal_filter&&!overlaps(v.dual,a)))return;
        if(v.first<0){
            for(int i=v.begin;i<v.end;i++){int id=ids[i];if(dmin(a,s[id].cap)-s[id].whi<=t&&eligible(s[id],a))out.push_back(id);}
        }else{candidates(v.first,a,t,out);candidates(v.second,a,t,out);}
    }
    std::vector<int> seed(const B& a){
        I hi=dmax(a,s[hot].node)-s[hot].wlo;upper_site(0,a,hi);
        // Keeping hot also records a genuine-site upper bound. Under the
        // target hypothesis all active generators occur in the BVH subset.
        std::vector<int> out;if(hi>=0)candidates(0,a,std::min(hi,T),out);
        if(std::find(out.begin(),out.end(),hot)==out.end())out.push_back(hot);
        return out;
    }
    Test decide(const Entry&e){
        I lo=std::numeric_limits<I>::max(),hi=std::numeric_limits<I>::max();
        std::vector<I> lows;lows.reserve(e.cand.size());
        for(int id:e.cand){
            const auto& p=s[id];I l=dmin(e.box,p.cap)-p.whi;
            lo=std::min(lo,l);hi=std::min(hi,dmax(e.box,p.node)-p.wlo);lows.push_back(l);
        }
        if(hi<0)return {1,{},{}};
        if(lo>T)return {2,{},{}};
        // At a possible violation theta lies in [max(0,lo),min(T,hi)].
        I t=std::min(T,hi),low=std::max<I>(0,lo),maxw=0;
        std::vector<int> cand;B hull{};bool first=true;
        for(size_t i=0;i<lows.size();i++)if(lows[i]<=t&&eligible(s[e.cand[i]],e.box)){
            int id=e.cand[i];cand.push_back(id);const auto& p=s[id];maxw=std::max(maxw,p.whi);
            if(first){hull=p.cap;first=false;}
            else for(int j=0;j<3;j++){hull.lo[j]=std::min(hull.lo[j],p.cap.lo[j]);hull.hi[j]=std::max(hull.hi[j],p.cap.hi[j]);}
        }
        if(cand.empty())return {2,{},{}};
        if(maxw<low)return {3,{},{}};
        // Cheap Cartesian separation of the whole candidate convex hull.
        if(dmin(e.box,hull)>2*t)return {4,{},{}};
        V b=e.start,mid=midpoint(hull);std::vector<Point> work;
        for(int it=0;it<rounds;it++){
            if(it==1)b=mid;
            I peak=std::numeric_limits<I>::min();Point far{};
            for(int id:cand){
                const auto& p=s[id];V c;
                for(int j=0;j<3;j++)c[j]=std::abs(b[j]-p.cap.lo[j])>=std::abs(b[j]-p.cap.hi[j])?p.cap.lo[j]:p.cap.hi[j];
                Point trial{c,p.wlo};I val=power(trial,b);
                if(val>peak){peak=val;far=trial;}
            }
            if(peak< -t)return {5,{},b};
            // Independent exact projection in a proposed direction. Dot squares
            // and their comparison use signed 128-bit intermediates.
            V dir=midpoint(e.box);I len=0,pmin=0,pmax=std::numeric_limits<I>::min();
            for(int j=0;j<3;j++){dir[j]-=b[j];len+=dir[j]*dir[j];pmin+=dir[j]*(dir[j]>=0?e.box.lo[j]:e.box.hi[j]);}
            for(int id:cand){I px=0;for(int j=0;j<3;j++)px+=dir[j]*(dir[j]>=0?s[id].cap.hi[j]:s[id].cap.lo[j]);pmax=std::max(pmax,px);}
            I sep=pmin-pmax;
            if(sep>0&&W(sep)*sep>W(2)*t*len)return {6,{},b};
            if(it==0){work={far};continue;}
            if(std::any_of(work.begin(),work.end(),[&](const Point& p){return same(p,far);}))break;
            work.push_back(far);Fit f=fit(work);work=std::move(f.support);b=f.b;
        }
        return {0,std::move(cand),b};
    }
};
int main(int argc,char**argv){
    try{
        if(argc<7||argc>9)throw std::runtime_error("args sites frontier_in|- frontier_out visit_budget max_depth fit_rounds");
        std::ifstream in(argv[1]);std::ofstream unresolved(argv[3]);if(!in||!unresolved)throw std::runtime_error("Missing input/output");
        I budget=std::stoll(argv[4]);int maxdepth=std::stoi(argv[5]);Solver sol;sol.rounds=std::stoi(argv[6]);sol.normal_filter=(argc==9&&std::stoi(argv[8])==1);
        if(budget<1||maxdepth<1||sol.rounds<2)throw std::runtime_error("Invalid positive solver bounds");
        int n;in>>n>>sol.T;if(n<1||n>5000000||sol.T<0||sol.T>=(I(1)<<58))throw std::runtime_error("Unsupported input scale/count");
        B domain;getbox(in,domain);sol.s.resize(n);
        for(auto& p:sol.s){getbox(in,p.cap);getbox(in,p.node);in>>p.wlo>>p.whi;
            if(sol.normal_filter){in>>p.kind;getbox(in,p.dual);getbox(in,p.ds);getbox(in,p.du);if(p.kind<0||p.kind>3)throw std::runtime_error("Unknown generator role");}else p.dual=domain;
            if(p.wlo<0||p.whi<p.wlo||p.whi>=(I(1)<<58))throw std::runtime_error("Invalid site weight");
            for(int j=0;j<3;j++)if(p.node.lo[j]<p.cap.lo[j]||p.node.hi[j]>p.cap.hi[j])throw std::runtime_error("Node sample lacks panel coverage");
        }
        if(!in)throw std::runtime_error("Truncated input");
        std::vector<B> roots;
        if(std::string(argv[2])=="-")roots.push_back(domain);
        else{std::ifstream old(argv[2]);if(!old)throw std::runtime_error("Missing parent frontier");
            while(old>>std::ws&&!old.eof()){B b;getbox(old,b);if(!old)throw std::runtime_error("Invalid frontier");
                for(int j=0;j<3;j++)if(b.lo[j]<domain.lo[j]||b.hi[j]>domain.hi[j])throw std::runtime_error("Frontier leaves root");
                roots.push_back(b);}
        }
        int merge_depth=argc>=8?std::stoi(argv[7]):-1;
        if(merge_depth>=0&&std::string(argv[2])!="-"){
            // Use only ancestors of the actual unresolved boxes. When the
            // source box crosses a cut, keep that original box exactly.
            std::set<std::array<I,6>> keys;
            for(const B& oldbox:roots){
                B a=domain;
                for(int d=0;d<merge_depth;d++){
                    if(a.lo==oldbox.lo&&a.hi==oldbox.hi)break;
                    int ax=0;for(int j=1;j<3;j++)if(a.hi[j]-a.lo[j]>a.hi[ax]-a.lo[ax])ax=j;
                    I m=(a.hi[ax]+a.lo[ax])/2;
                    if(oldbox.hi[ax]<=m)a.hi[ax]=m;
                    else if(oldbox.lo[ax]>=m)a.lo[ax]=m;
                    else{a=oldbox;break;}
                }
                keys.insert({a.lo[0],a.lo[1],a.lo[2],a.hi[0],a.hi[1],a.hi[2]});
            }
            std::cerr<<"DUAL_FRONTIER_ANCESTORS "<<roots.size()<<" -> "<<keys.size()<<'\n';roots.clear();
            for(const auto& k:keys)roots.push_back(B{{k[0],k[1],k[2]},{k[3],k[4],k[5]}});
        }
        sol.ids.resize(n);std::iota(sol.ids.begin(),sol.ids.end(),0);sol.tree.reserve(2*n);sol.build(0,n);
        std::array<I,7> bins{};I visits=0,left=0,maxcand=0;int deepest=0;
        auto save=[&](const B& b){putbox(unresolved,b);unresolved<<'\n';left++;};
        for(const B& root:roots){
            if(visits>=budget){save(root);continue;}
            std::vector<Entry> stack;stack.push_back({root,sol.seed(root),midpoint(root),0});
            while(!stack.empty()){
                Entry e=std::move(stack.back());stack.pop_back();
                if(visits>=budget){save(e.box);continue;}
                visits++;deepest=std::max(deepest,e.depth);maxcand=std::max<I>(maxcand,e.cand.size());
                Test q=sol.decide(e);bins[q.kind]++;
                if(!q.kind){
                    int axis=0;for(int j=1;j<3;j++)if(e.box.hi[j]-e.box.lo[j]>e.box.hi[axis]-e.box.lo[axis])axis=j;
                    if(e.depth>=maxdepth||e.box.hi[axis]-e.box.lo[axis]<2){
                        if(left<8){std::cerr<<"DUAL_UNRESOLVED_ACTIVE_EXAMPLE ";putbox(std::cerr,e.box);std::cerr<<"candidates "<<q.cand.size();
                            for(size_t i=0;i<std::min<size_t>(16,q.cand.size());i++)std::cerr<<" "<<q.cand[i]<<":"<<sol.s[q.cand[i]].kind;
                            std::cerr<<'\n';}
                        save(e.box);continue;
                    }
                    B l=e.box,r=e.box;I mid=(e.box.hi[axis]+e.box.lo[axis])/2;
                    l.hi[axis]=mid;r.lo[axis]=mid;
                    stack.push_back({r,q.cand,q.b,e.depth+1});stack.push_back({l,std::move(q.cand),q.b,e.depth+1});
                }
                if(visits%250000==0)std::cerr<<"DUAL_COVER_PROGRESS "<<visits<<" frontier "<<left<<" depth "<<deepest<<'\n';
            }
        }
        unresolved.flush();if(!unresolved)throw std::runtime_error("Incomplete frontier write");
        std::cout<<visits<<' '<<left<<' '<<maxcand<<' '<<deepest;
        for(I k:bins)std::cout<<' '<<k;std::cout<<' '<<sol.normal_prunes<<' '<<sol.stationary_prunes<<'\n';
        return 0;
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 2;}
}
