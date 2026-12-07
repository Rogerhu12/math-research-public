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
class ExactTree{
    const std::vector<P>& p;std::vector<int> ids;
    void build(int lo,int hi,int k){
        if(lo>=hi)return;int mid=(lo+hi)/2,d=k%3;
        std::nth_element(ids.begin()+lo,ids.begin()+mid,ids.begin()+hi,[&](int i,int j){return p[i][d]<p[j][d];});
        build(lo,mid,k+1);build(mid+1,hi,k+1);
    }
    void walk(const P& x,int lo,int hi,int k,I& best)const{
        if(lo>=hi)return;int mid=(lo+hi)/2,d=k%3;const P& a=p[ids[mid]];
        I v=x[d]-a[d];best=std::min(best,d2(x,a));
        walk(x,v<0?lo:mid+1,v<0?mid:hi,k+1,best);
        if(v*v<=best)walk(x,v<0?mid+1:lo,v<0?hi:mid,k+1,best);
    }
public:
    explicit ExactTree(const std::vector<P>& v):p(v),ids(v.size()){std::iota(ids.begin(),ids.end(),0);build(0,ids.size(),0);}
    I nearest2(const P& x)const{I b=std::numeric_limits<I>::max();walk(x,0,ids.size(),0,b);return b;}
};
struct ProofData{Wide upper;I nearest,sweep,gradlo,gradhi,sigma;};
ProofData witnesses(const P& z,const std::vector<P>& a,const std::vector<Vec>& p,const Nearest& tr,const ExactTree& et){
    Vec x;for(int k=0;k<3;++k)x[k]=double(z[k])/Q;
    std::vector<int> ids={tr.query(x).first};Candidate q;
    for(int it=0;it<80;++it){
        q=correct(x,p,ids);
        if(!std::isfinite(q.H))throw std::runtime_error("empty feasible candidate");
        Vec y=(D*x-J*q.m)/C;auto n=tr.query(y);
        double gap=(double(C)/D)*(q.var+(y-q.m).squaredNorm()-n.second);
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
    return {D*gn+C*var,et.nearest2(y),d2(y,z),rootlo(gn),roothi(gn),roothi(var)};
}
struct Budget{I e,v,eta,r;}; // e and eta in Q units, v in squared Q units.
int classify(const ProofData& w,const Budget& b,I half,I R){
    I lowd=std::max(I(0),rootlo(std::max(I(0),w.nearest-b.v))-b.e);
    Wide lo=Wide(M)*M*C*(J*square(lowd)-D*Wide(w.sweep));
    Wide hi=J*w.upper+2*Wide(M)*J*b.eta*(D*Wide(w.gradhi)+C*Wide(w.sigma))+Wide(J)*(D+C)*M*M*square(b.eta);
    if(hi<lo)throw std::runtime_error("inverted rational enclosure");
    I merror=M*b.eta+(roothi(hi-lo)+J-1)/J;
    I dx=roothi(3*square(half));
    Wide c=Wide(D)*J*(2*Wide(M)*(w.gradhi+merror)*dx+Wide(M)*M*square(dx));
    Wide target=Wide(D)*J*M*M*square(R);
    if(hi+c<target)return 0;
    // F=(H-Ri^2)/(2Ri). The lattice upper endpoint rounds outward.
    constexpr I delta=(Q*56354LL+999999999LL)/1000000000LL;
    const Wide upper_target=target+Wide(D)*J*M*M*2*R*delta;
    if(lo-c>upper_target)return 1;
    if(w.gradlo-merror>=M*(dx+b.r))return 2;
    return 3;
}
struct Cube{P x;I half;int depth,mask;};
int main(int argc,char** argv){
    if(argc!=4)throw std::runtime_error("usage: proof integer_sites counts pending");
    std::ifstream f(argv[1]);int n;I scale,R;f>>n>>scale>>R;
    shrink_factor=double(C)/D;
    if(n<=0||scale!=Q||R!=181*Q/200)throw std::runtime_error("wrong physical sites");
    std::vector<P>a(n);std::vector<Vec>p(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){f>>a[i][k];p[i][k]=double(a[i][k])/Q;if(std::abs(a[i][k])>6*Q)throw std::runtime_error("outer cube too small");}
    if(!f)throw std::runtime_error("truncated sites");
    Nearest tree(p);ExactTree exact(a);
    
    // All undecided boxes are retained. All classifications use signed 128-bit integers.
    std::vector<Budget> budgets={{1,0,1,(37*R+39)/40}};
    std::ofstream counts(argv[2]),pending(argv[3]);
    counts<<"integer_units "<<Q<<" "<<M<<" "<<R<<" "<<((Q*56354LL+999999999LL)/1000000000LL)<<" "<<((37*R+39)/40)<<"\n";
    for(auto b:budgets)counts<<"budget "<<b.e<<" "<<b.v<<" "<<b.eta<<" "<<b.r<<"\n";
    std::queue<Cube> queue;queue.push({P{0,0,0},8*Q,0,1});
    long long totals[2][24][4]={};int level=-1;long long visited=0;
    while(!queue.empty()){
        Cube c=queue.front();queue.pop();
        if(c.depth!=level){level=c.depth;std::cout<<"EXACT_CUBE_LAYER "<<level<<" "<<visited<<" "<<queue.size()+1<<std::endl;}
        ProofData proof=witnesses(c.x,a,p,tree,exact);++visited;
        int rem=0;
        for(int j=0;j<1;++j)if(c.mask&(1<<j)){
            int cl=classify(proof,budgets[j],c.half,R);++totals[j][c.depth][cl];
            if(cl==3)rem|=1<<j;
        }
        if(rem&&c.depth<14&&visited+queue.size()<5600000){
            I v=c.half/2;
            for(int i=0;i<8;++i){P x=c.x;for(int k=0;k<3;++k)x[k]+=(i&(1<<k)?v:-v);queue.push({x,v,c.depth+1,rem});}
        }else if(rem)pending<<c.depth<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" "<<rem<<"\n";
    }
    for(int j=0;j<1;++j)for(int d=0;d<=level;++d)counts<<"node "<<j<<" "<<d<<" "<<totals[j][d][0]<<" "<<totals[j][d][1]<<" "<<totals[j][d][2]<<" "<<totals[j][d][3]<<"\n";
    std::cout<<"DIRECTED_ALL_SPACE_DONE "<<visited<<" "<<level<<" "<<budgets[0].r<<std::endl;
}
