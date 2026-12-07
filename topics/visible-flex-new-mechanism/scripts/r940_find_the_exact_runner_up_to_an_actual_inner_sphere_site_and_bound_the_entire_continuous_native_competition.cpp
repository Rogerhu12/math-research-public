#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
using I=long long;
using Wide=__int128_t;
using UWide=__uint128_t;
using P=std::array<I,3>;
constexpr I Q=25*(1<<18), M=1<<16;
constexpr I C=181, D=380, J=D-C;
Wide square(I x){return Wide(x)*x;}
I d2(const P& a,const P& b){I n=0;for(int k=0;k<3;++k){I d=a[k]-b[k];n+=d*d;}return n;}
I rootlo(Wide n){
    if(n<=0)return 0;
    I x=static_cast<I>(std::sqrt(static_cast<long double>(n)));
    while(square(x)>n)--x;
    while(square(x+1)<=n)++x;
    return x;
}
I roothi(Wide n){I a=rootlo(n);return a+(square(a)<n);}
I rounddiv(I a,I b){return a>=0?(a+b/2)/b:-((-a+b/2)/b);}
class BoxTree {
    struct Node { P lo,hi; int left,right,lo_id,hi_id; };
    const std::vector<P>& pts; std::vector<int> ids; std::vector<Node> nodes; int root=-1;
    int build(int lo,int hi) {
        Node n{pts[ids[lo]],pts[ids[lo]],-1,-1,lo,hi};
        for(int j=lo+1;j<hi;++j)for(int k=0;k<3;++k){
            n.lo[k]=std::min(n.lo[k],pts[ids[j]][k]);n.hi[k]=std::max(n.hi[k],pts[ids[j]][k]);
        }
        int ix=int(nodes.size());nodes.push_back(n);
        if(hi-lo>12){
            int dim=0;for(int k=1;k<3;++k)if(n.hi[k]-n.lo[k]>n.hi[dim]-n.lo[dim])dim=k;
            int m=(lo+hi)/2;
            std::nth_element(ids.begin()+lo,ids.begin()+m,ids.begin()+hi,[&](int i,int j){return pts[i][dim]<pts[j][dim];});
            int l=build(lo,m),r=build(m,hi);nodes[ix].left=l;nodes[ix].right=r;
        }
        return ix;
    }
    I lower(const P& p,int id)const {
        I d=0;const auto& n=nodes[id];
        for(int k=0;k<3;++k){I v=std::max({I(0),n.lo[k]-p[k],p[k]-n.hi[k]});d+=v*v;}return d;
    }
    I upper(const P& p,int id)const {
        I d=0;const auto& n=nodes[id];
        for(int k=0;k<3;++k){I v=std::max(std::abs(n.lo[k]-p[k]),std::abs(n.hi[k]-p[k]));d+=v*v;}return d;
    }
    void visit(const P& p,int id,I& dist,int& nearest,int omit)const{
        const auto& n=nodes[id];
        if(n.left<0){for(int j=n.lo_id;j<n.hi_id;++j){if(ids[j]==omit)continue;I d=d2(p,pts[ids[j]]);if(d<dist){dist=d;nearest=ids[j];}}return;}
        int l=n.left,r=n.right;I dl=lower(p,l),dr=lower(p,r);
        if(dl>dr){std::swap(dl,dr);std::swap(l,r);}
        if(dl<dist)visit(p,l,dist,nearest,omit);
        if(dr<dist)visit(p,r,dist,nearest,omit);
    }
    void farvisit(const P& p,int id,I& best)const{
        if(upper(p,id)<=best)return;
        const auto& n=nodes[id];
        if(n.left<0){for(int j=n.lo_id;j<n.hi_id;++j)best=std::max(best,d2(p,pts[ids[j]]));return;}
        int l=n.left,r=n.right;if(upper(p,l)<upper(p,r))std::swap(l,r);
        farvisit(p,l,best);farvisit(p,r,best);
    }
public:
    BoxTree(const std::vector<P>& p,int first,int last):pts(p),ids(last-first){
        if(first>=last)throw std::runtime_error("empty class");
        std::iota(ids.begin(),ids.end(),first);root=build(0,ids.size());
    }
    std::pair<int,I> query(const P& p,int omit=-1)const{I d=std::numeric_limits<I>::max();int j=-1;visit(p,root,d,j,omit);return {j,d};}
    void farthest(const P& p,I& best)const{farvisit(p,root,best);}
};

int main(int argc,char** argv) {
    if(argc!=4)throw std::runtime_error("expected center, query and result paths");
    std::ifstream s(argv[1],std::ios::binary),q(argv[2],std::ios::binary);
    std::ofstream out(argv[3],std::ios::binary);I hd[3];
    s.read(reinterpret_cast<char*>(hd),sizeof(hd));
    std::vector<P>a(hd[0]+hd[1]+hd[2]);
    s.read(reinterpret_cast<char*>(a.data()),a.size()*sizeof(P));
    if(!s||hd[0]<1||hd[1]<1||hd[2]<1)throw std::runtime_error("invalid center file");
    BoxTree nt(a,0,hd[0]),ft(a,hd[0],hd[0]+hd[1]),hard(a,hd[0]+hd[1],a.size());
    I row[7];
    while(q.read(reinterpret_cast<char*>(row),sizeof(row))){
        P x={row[0],row[1],row[2]},y={row[3],row[4],row[5]};I id=row[6];
        if(id<0||id>=hd[1])throw std::runtime_error("invalid excluded site index");
        std::array<I,3> r={nt.query(y).second,ft.query(y,hd[0]+id).second,hard.query(x).second};
        out.write(reinterpret_cast<char*>(r.data()),sizeof(r));
    }
}
