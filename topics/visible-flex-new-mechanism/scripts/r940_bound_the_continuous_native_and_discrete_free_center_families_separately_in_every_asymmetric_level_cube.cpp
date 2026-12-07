#define main unused_initial_skin_meshing_entry_point
#include "r940_evaluate_the_actual_unequal_inside_and_outside_radius_envelope_and_its_regular_boundary.cpp"
#undef main
#include <cstdint>

#include <queue>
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
    void visit(const P& p,int id,I& dist,int& nearest)const{
        const auto& n=nodes[id];
        if(n.left<0){for(int j=n.lo_id;j<n.hi_id;++j){I d=d2(p,pts[ids[j]]);if(d<dist){dist=d;nearest=ids[j];}}return;}
        int l=n.left,r=n.right;I dl=lower(p,l),dr=lower(p,r);
        if(dl>dr){std::swap(dl,dr);std::swap(l,r);}
        if(dl<dist)visit(p,l,dist,nearest);
        if(dr<dist)visit(p,r,dist,nearest);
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
    std::pair<int,I> query(const P& p)const{I d=std::numeric_limits<I>::max();int j=-1;visit(p,root,d,j);return {j,d};}
    void farthest(const P& p,I& best)const{farvisit(p,root,best);}
};
struct ProofData{Wide upper;I native2,free2,sweep,gradlo,gradhi,sigma;};
ProofData witnesses(const P& z,const std::vector<P>& a,const std::vector<Vec>& p,const BoxTree& native,const BoxTree& free){
    Vec x;for(int k=0;k<3;++k)x[k]=double(z[k])/Q;
    auto both=[&](const P& y){auto n=native.query(y),f=free.query(y);return n.second<f.second?n:f;};
    std::vector<int> ids={both(z).first};Candidate q;
    for(int it=0;it<80;++it){
        q=correct(x,p,ids);
        if(!std::isfinite(q.H))throw std::runtime_error("empty feasible candidate");
        Vec y=(D*x-J*q.m)/C;P iy;for(int k=0;k<3;++k)iy[k]=std::llround(y[k]*Q);auto n=both(iy);
        double gap=(double(C)/D)*(q.var+(y-q.m).squaredNorm()-(y-p[n.first]).squaredNorm());
        if(gap<=1e-12*std::max(1.,q.H))break;
        ids.clear();for(int j=0;j<q.size;++j)if(q.wt[j]>1e-13)ids.push_back(q.id[j]);
        if(std::find(ids.begin(),ids.end(),n.first)!=ids.end())break;
        ids.push_back(n.first);
    }
    P num={0,0,0},y;Wide var=0,gn=0;
    I total=M;
    for(int j=0;j<q.size;++j){
        I w=(j+1==q.size?total:std::min(total,I(std::floor(M*q.wt[j]))));total-=w;
        const P& s=a[q.id[j]];
        for(int k=0;k<3;++k){num[k]+=w*s[k];var+=Wide(M)*w*square(s[k]);}
    }
    for(int k=0;k<3;++k){var-=square(num[k]);gn+=square(M*z[k]-num[k]);y[k]=rounddiv(D*M*z[k]-J*num[k],C*M);}
    if(var<0||total!=0)throw std::runtime_error("invalid exact probability");
    return {D*gn+C*var,native.query(y).second,free.query(y).second,d2(y,z),rootlo(gn),roothi(gn),roothi(var)};
}
struct Budget{I e,v,eta,r;}; // e and eta in Q units, v in squared Q units.
int classify(const ProofData& w,const Budget& b,I half,I R){
    I lowd=std::max(I(0),std::min(rootlo(std::max(I(0),w.native2-b.v))-b.e,rootlo(w.free2)-1));
    Wide lo=Wide(M)*M*C*(J*square(lowd)-D*Wide(w.sweep));
    Wide hi=J*w.upper+2*Wide(M)*J*b.eta*(D*Wide(w.gradhi)+C*Wide(w.sigma))+Wide(J)*(D+C)*M*M*square(b.eta);
    if(hi<lo)throw std::runtime_error("inverted rational enclosure");
    I merror=M*b.eta+(roothi(hi-lo)+J-1)/J;
    I dx=roothi(3*square(half));
    Wide c=Wide(D)*J*(2*Wide(M)*(w.gradhi+merror)*dx+Wide(M)*M*square(dx));
    Wide target=Wide(D)*J*M*M*square(R);
    if(hi+c<target)return 0;
    if(lo-c>target)return 1;
    if(w.gradlo-merror>=M*(dx+b.r))return 2;
    return 3;
}
struct Cube{P x;I half;int depth,mask;};
int main(int argc,char** argv){
    if(argc!=4)throw std::runtime_error("usage: proof integer_sites counts pending");
    std::ifstream f(argv[1]);int n,nn;I scale,R,e,v,eta,eb,vb;f>>n>>scale>>R>>nn>>e>>v>>eta>>eb>>vb;
    shrink_factor=double(C)/D;
    if(n<=0||scale!=Q||R!=181*Q/200)throw std::runtime_error("wrong physical sites");
    std::vector<P>a(n);std::vector<Vec>p(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){f>>a[i][k];p[i][k]=double(a[i][k])/Q;if(std::abs(a[i][k])>6*Q)throw std::runtime_error("outer cube too small");}
    if(!f)throw std::runtime_error("truncated sites");
    std::ifstream fb("directed-exterior.txt");int nb;fb>>nb;std::vector<P> outside(nb);
    for(P& z:outside)for(I& x:z)fb>>x;
    if(!fb||nb<=0||nn<=0||nn>=n)throw std::runtime_error("invalid native/free classes");
    BoxTree ext(outside,0,nb);
    std::vector<P> admissible(a.begin(),a.begin()+nn);std::ofstream keep("actual-admissible-free-sites.txt");
    for(int i=nn;i<n;++i){
        I d=ext.query(a[i]).second;
        I slack=rootlo(std::max(I(0),d-vb))-eb-1-19*Q/10;
        if(slack>0){keep<<i-nn<<" "<<slack<<"\n";admissible.push_back(a[i]);}
    }
    a.swap(admissible);n=a.size();p.resize(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k)p[i][k]=double(a[i][k])/Q;
    BoxTree native(a,0,nn),free(a,nn,n);
    I diam2=0;
    for(const P& site:a){native.farthest(site,diam2);free.farthest(site,diam2);}
    // All undecided boxes are retained. All classifications use signed 128-bit integers.
    std::vector<Budget> budgets={{e,v,eta,817*Q/1000+1}, {e,v,eta,815*Q/1000+1}};
    std::ofstream counts(argv[2]),pending(argv[3]);
    counts<<"integer_units "<<Q<<" "<<M<<" "<<R<<" "<<diam2<<" "<<roothi(diam2)+2*R+2*e<<"\n";
    for(auto b:budgets)counts<<"budget "<<b.e<<" "<<b.v<<" "<<b.eta<<" "<<b.r<<"\n";
    std::queue<Cube> queue;queue.push({P{0,0,0},8*Q,0,3});
    long long totals[2][24][4]={};int level=-1;long long visited=0;
    while(!queue.empty()){
        Cube c=queue.front();queue.pop();
        if(c.depth!=level){level=c.depth;std::cout<<"EXACT_CUBE_LAYER "<<level<<" "<<visited<<" "<<queue.size()+1<<std::endl;}
        ProofData proof=witnesses(c.x,a,p,native,free);++visited;
        int rem=0;
        for(int j=0;j<2;++j)if(c.mask&(1<<j)){
            int cl=classify(proof,budgets[j],c.half,R);++totals[j][c.depth][cl];
            if(cl==3)rem|=1<<j;
        }
        if(rem&&c.depth<16&&visited+queue.size()<5600000){
            I v=c.half/2;
            for(int i=0;i<8;++i){P x=c.x;for(int k=0;k<3;++k)x[k]+=(i&(1<<k)?v:-v);queue.push({x,v,c.depth+1,rem});}
        }else if(rem)pending<<c.depth<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" "<<rem<<"\n";
    }
    for(int j=0;j<2;++j)for(int d=0;d<=level;++d)counts<<"node "<<j<<" "<<d<<" "<<totals[j][d][0]<<" "<<totals[j][d][1]<<" "<<totals[j][d][2]<<" "<<totals[j][d][3]<<"\n";
    std::cout<<"DIRECTED_ALL_SPACE_DONE "<<visited<<" "<<level<<" "<<diam2<<std::endl;
}
