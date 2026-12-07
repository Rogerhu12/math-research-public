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
    if(argc!=6)throw std::runtime_error("base sites, fine hard nodes, earlier pending cells, output counts, remaining cells");
    int n,nh,nf;I scale,R,oldE,oldV,eta,threshold,e,var;
    std::ifstream input(argv[1]);input>>n>>nh>>scale>>R>>oldE>>oldV>>eta>>threshold;
    if(scale!=Q||R!=Q/2||nh<1||n<=nh)throw std::runtime_error("invalid physical sources");
    std::vector<P> a(n),hx(nh);std::vector<Vec> p(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){input>>a[i][k];p[i][k]=double(a[i][k])/Q;}
    for(auto& s:hx)for(auto& f:s)input>>f;
    if(!input)throw std::runtime_error("short physical input");
    std::ifstream hardfile(argv[2]);hardfile>>nf>>e>>var;
    std::set<P> seen;std::vector<P> quadr(nf);
    for(int i=0;i<nf;++i){
        for(auto& x:quadr[i])hardfile>>x;
        for(int j:{-1,1})for(int k:{-1,1})seen.insert(P{j*quadr[i][0],k*quadr[i][1],quadr[i][2]});
    }
    if(!hardfile)throw std::runtime_error("incomplete analytic hard input");
    std::vector<P> dense(seen.begin(),seen.end()),other(a.begin()+nh,a.end());
    dense.insert(dense.end(),other.begin(),other.end());
    std::vector<Vec> pd(dense.size());
    for(size_t i=0;i<dense.size();++i)for(int k=0;k<3;++k)pd[i][k]=double(dense[i][k])/Q;
    Nearest finiteTree(p),denseTree(pd);
    ExactTree all(a),denseExact(dense),hardExact(quadr),otherExact(other),xp(hx);
    const int coarseDepth=9;const I width=(8*Q)/(1<<coarseDepth);
    std::ifstream last(argv[3]);std::set<P> parents;P z;int dep,mask;I hh;long long lastn=0;
    while(last>>dep>>hh>>z[0]>>z[1]>>z[2]>>mask){
        if(!(mask&2))continue;
        if(dep<coarseDepth||hh!=4*Q/(1<<dep))throw std::runtime_error("unexpected previous cell");
        P ctr;for(int k=0;k<3;++k)ctr[k]=-4*Q+((z[k]+4*Q)/width)*width+width/2;
        parents.insert(ctr);++lastn;
    }
    if(!last.eof()||!lastn)throw std::runtime_error("missing pending region");
    std::cout<<"PAIRED_SOURCE_INPUT "<<n<<" "<<dense.size()<<" "<<lastn<<" "<<parents.size()<<std::endl;
    std::queue<Cube> queue;for(const P& x:parents)queue.push({x,width/2,coarseDepth,2});
    long long seenCount=0,rem=0,counts[20][5]={};int level=-1;
    Wide target=2*Wide(M)*M*square(R);
    std::ofstream remaining(argv[5]);I nearLoss=roothi(8*Wide(R)*eta+square(eta))+2;
    while(!queue.empty()){
        auto c=queue.front();queue.pop();
        if(level!=c.depth){level=c.depth;std::cout<<"PAIRED_CONTINUOUS_WORLD_LEVEL "<<level<<" "<<seenCount<<" "<<queue.size()+1<<std::endl;}
        ++seenCount;I dx=roothi(3*square(c.half));
        if(R-nearLoss>=threshold+dx&&xp.nearest2(c.x)<=square(R-nearLoss-threshold-dx)){++counts[level][4];continue;}
        auto zero=witnesses(c.x,a,p,finiteTree,all);
        StateInterval w0=lower_upper(zero,rootlo(zero.nearest),0,c.half);
        auto truew=witnesses(c.x,dense,pd,denseTree,denseExact);
        auto folded=truew.dual;
        folded[0]=std::abs(folded[0]);folded[1]=std::abs(folded[1]);
        auto w1=lower_upper(truew,split_lower(hardExact.nearest2(folded),otherExact.nearest2(truew.dual),e,var,eta),eta,c.half);
        if(w0.hi<target&&w1.hi<target){++counts[level][0];continue;}
        if(w0.lo>target&&w1.lo>target){++counts[level][1];continue;}
        P d0,d1,axis;
        for(int k=0;k<3;++k){d0[k]=zero.dual[k]-c.x[k];d1[k]=truew.dual[k]-c.x[k];axis[k]=d0[k]+d1[k];}
        if(std::min(margin(axis,d0,w0,dx),margin(axis,d1,w1,dx))>=M*threshold){++counts[level][2];continue;}
        ++counts[level][3];
        if(level<16&&seenCount+queue.size()<1800000){
            I h=c.half/2;for(int i=0;i<8;++i){P x=c.x;for(int k=0;k<3;++k)x[k]+=(i&(1<<k)?h:-h);queue.push({x,h,level+1,2});}
        }else{++rem;remaining<<level<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" 2\n";}
    }
    std::ofstream out(argv[4]);
    out<<"coverage "<<lastn<<" "<<parents.size()<<" "<<dense.size()<<" "<<seenCount<<" "<<level<<" "<<threshold<<" "<<rem<<"\n";
    for(int j=coarseDepth;j<=level;++j)out<<"level "<<j<<" "<<counts[j][0]<<" "<<counts[j][1]<<" "<<counts[j][2]<<" "<<counts[j][3]<<" "<<counts[j][4]<<"\n";
    std::cout<<"TWO_REAL_GRADIENT_INTERVALS_ON_COMPLETE_INTERPOLATION "<<seenCount<<" "<<level<<" "<<rem<<std::endl;
}
