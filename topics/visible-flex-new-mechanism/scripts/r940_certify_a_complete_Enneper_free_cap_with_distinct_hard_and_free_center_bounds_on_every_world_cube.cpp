#define main unused_initial_skin_meshing_entry_point
#include "r940_mesh_the_actual_closed_wells_body_and_evaluate_its_piecewise_quadratic_primal_and_dual.cpp"
#undef main
#include <cstdint>

#include <queue>
using I=long long;
using Wide=__int128_t;
using UWide=__uint128_t;
using P=std::array<I,3>;
constexpr I Q=25*(1<<18), M=1<<16;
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
struct ProofData{Wide upper;I nearest,sweep,gradlo,gradhi,sigma;P dual;};
ProofData witnesses(const P& z,const std::vector<P>& a,const std::vector<Vec>& p,const Nearest& tr,const ExactTree& et){
    Vec x;for(int k=0;k<3;++k)x[k]=double(z[k])/Q;
    std::vector<int> ids={tr.query(x).first};Candidate q;
    for(int it=0;it<80;++it){
        q=correct(x,p,ids);
        if(!std::isfinite(q.H))throw std::runtime_error("empty feasible candidate");
        Vec y=2*x-q.m;auto n=tr.query(y);
        double gap=.5*(q.var+(y-q.m).squaredNorm()-n.second);
        if(gap<=1e-12*std::max(1.,q.H))break;
        ids.clear();for(int j=0;j<q.size;++j)if(q.wt[j]>1e-13)ids.push_back(q.id[j]);
        if(std::find(ids.begin(),ids.end(),n.first)!=ids.end())break;
        ids.push_back(n.first);
    }
    P num={0,0,0},y;Wide var=0,gn=0;
    I total=M;
    for(int j=0;j<q.size;++j){
        I w=(j+1==q.size?total:std::clamp(I(std::floor(M*q.wt[j])),I(0),total));total-=w;
        const P& s=a[q.id[j]];
        for(int k=0;k<3;++k){num[k]+=w*s[k];var+=Wide(M)*w*square(s[k]);}
    }
    for(int k=0;k<3;++k){var-=square(num[k]);gn+=square(M*z[k]-num[k]);y[k]=rounddiv(2*M*z[k]-num[k],M);}
    if(var<0||total!=0)throw std::runtime_error("invalid exact probability");
    return {2*gn+var,et.nearest2(y),d2(y,z),rootlo(gn),roothi(gn),roothi(var),y};
}
struct Budget{I e,v,eta,r;};
int classify(const ProofData& w,const Budget& b,I half,I R,I nearH,I nearO){
    I lowd;
    if(b.e==0)lowd=rootlo(w.nearest);
    else{
        I hard=std::max(I(0),rootlo(std::max(I(0),nearH-b.v))-b.e);
        I other=std::max(I(0),rootlo(nearO)-b.eta);
        lowd=std::min(hard,other);
    }
    Wide lo=Wide(M)*M*(square(lowd)-2*Wide(w.sweep));
    Wide hi=w.upper+Wide(M)*b.eta*(4*Wide(w.gradhi)+2*Wide(w.sigma))+3*Wide(M)*M*square(b.eta);
    if(hi<lo)throw std::runtime_error("inverted interval");
    I error=M*b.eta+roothi(hi-lo),dx=roothi(3*square(half));
    Wide osc=4*Wide(M)*(w.gradhi+error)*dx+2*Wide(M)*M*square(dx);
    Wide target=2*Wide(M)*M*square(R);
    if(hi+osc<target)return 0;
    if(lo-osc>target)return 1;
    if(w.gradlo-error>=M*(dx+b.r))return 2;
    return 3;
}
struct Cube{P x;I half;int depth,mask;};
int main(int argc,char**argv){
    if(argc==4 && std::string(argv[1])=="--clear"){
        std::ifstream ff(argv[2]);int h,p;I target;ff>>h>>p>>target;
        if(h<1||p<1||target<=0)throw std::runtime_error("bad separation data");
        std::vector<P> poles(h);for(auto& x:poles)for(auto& y:x)ff>>y;
        ExactTree t(poles);I m=std::numeric_limits<I>::max();
        for(int i=0;i<p;++i){P x;for(auto& y:x)ff>>y;m=std::min(m,t.nearest2(x));}
        if(!ff || m<square(target))throw std::runtime_error("true hard exterior clearance budget failed");
        std::ofstream proof(argv[3]);proof<<h<<" "<<p<<" "<<m<<" "<<target<<"\n";
        std::cout<<"EXACT_FREE_TO_FULL_HARD_SEPARATION "<<h<<" "<<p<<" "<<m<<" "<<target<<std::endl;return 0;
    }
    if(argc!=4)throw std::runtime_error("usage: sites counts pending");
    std::ifstream f(argv[1]);int n,nHard;I scale,R,e,var,eta,threshold;
    f>>n>>nHard>>scale>>R>>e>>var>>eta>>threshold;
    if(scale!=Q||R!=Q/2||nHard<=0||n<=nHard||threshold<=0||threshold>R||eta<=0||e<=eta||var<=0)
        throw std::runtime_error("bad physical budget");
    std::vector<P>a(n),hx(nHard);
    std::vector<Vec> xf(n);
    for(int i=0;i<n;++i)for(int j=0;j<3;++j){f>>a[i][j];if(std::abs(a[i][j])>3*Q)throw std::runtime_error("external cube");xf[i][j]=double(a[i][j])/Q;}
    for(auto& z:hx)for(auto& c:z)f>>c;
    if(!f)throw std::runtime_error("missing source nodes");
    std::vector<P> hard(a.begin(),a.begin()+nHard),other(a.begin()+nHard,a.end()),rec;
    Nearest tree(xf);ExactTree ac(a),hc(hard),oc(other),xp(hx);
    I d2max=0;for(int i=0;i<n;i++)for(int j=0;j<i;++j)d2max=std::max(d2max,d2(a[i],a[j]));
    I finiteD=roothi(d2max)+2*R;
    std::vector<Budget> budget={{0,0,0,threshold},{e,var,eta,threshold}};
    std::queue<Cube> todo;todo.push({P{0,0,0},4*Q,0,3});
    long long counts[2][24][5]={};long long visits=0,nrem[2]={},signChanges=0;
    std::ofstream pending(argv[3]),summary(argv[2]);int level=-1;
    I near_trace_loss=roothi(8*Wide(R)*eta+square(eta))+2;
    while(!todo.empty()){
        auto c=todo.front();todo.pop();
        if(c.depth!=level){level=c.depth;std::cout<<"SIGNED_HARD_CUBE_LEVEL "<<level<<" "<<visits<<" "<<todo.size()+1<<std::endl;}
        ++visits;
        // At exact hard grid nodes, both the true extremal and the integer finite
        // extremal have R grad in a certified ball about the same known R N.
        I dx=roothi(3*square(c.half));
        if(R-near_trace_loss>=threshold+dx && xp.nearest2(c.x)<=square(R-near_trace_loss-threshold-dx)){
            for(int j=0;j<2;j++)if(c.mask&(1<<j))counts[j][level][4]++;
            continue;
        }
        ProofData w=witnesses(c.x,a,xf,tree,ac);
        // The finite cloud splits into hard nodes and all remaining sites.
        I h=0,o=0;if(c.mask&2){h=hc.nearest2(w.dual);o=oc.nearest2(w.dual);}
        int rem=0;int states[2]={-1,-1};
        for(int j=0;j<2;j++)if(c.mask&(1<<j)){
            int val=classify(w,budget[j],c.half,R,h,o);++counts[j][level][val];states[j]=val;
            if(val==3)rem|=1<<j;
        }
        if(c.mask==3&&((states[0]==0&&states[1]==1)||(states[0]==1&&states[1]==0)))++signChanges;
        if(rem&&c.depth<15&&visits+todo.size()<4200000){
            I v=c.half/2;
            for(int i=0;i<8;i++){P y=c.x;for(int j=0;j<3;j++)y[j]+=(i&(1<<j)?v:-v);todo.push({y,v,level+1,rem});}
        }else if(rem){
            for(int j=0;j<2;j++)if(rem&(1<<j))++nrem[j];
            pending<<level<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" "<<rem<<"\n";
        }
    }
    summary<<"header "<<n<<" "<<nHard<<" "<<Q<<" "<<R<<" "<<e<<" "<<var<<" "<<eta<<" "<<threshold<<" "<<finiteD<<" "<<finiteD+2*e<<" "<<visits<<" "<<level<<" "<<nrem[0]<<" "<<nrem[1]<<" "<<signChanges<<"\n";
    for(int j=0;j<2;j++)for(int d=0;d<=level;d++)summary<<"node "<<j<<" "<<d<<" "<<counts[j][d][0]<<" "<<counts[j][d][1]<<" "<<counts[j][d][2]<<" "<<counts[j][d][3]<<" "<<counts[j][d][4]<<"\n";
    std::cout<<"ACTUAL_CONTINUOUS_HARD_GLOBAL_TUBE "<<visits<<" "<<level<<" "<<nrem[0]<<" "<<nrem[1]<<" "<<finiteD<<" "<<finiteD+2*e<<" "<<threshold<<std::endl;
}