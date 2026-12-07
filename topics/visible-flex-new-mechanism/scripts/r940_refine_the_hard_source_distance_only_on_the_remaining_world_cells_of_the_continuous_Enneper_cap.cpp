#include "global_skin_predicates.hpp"
#include <set>

int main(int argc,char**argv){
    if(argc!=6)throw std::runtime_error("expected base sites, fine hard nodes, unresolved ancestor list, output counts and remaining list");
    int n,nHard;I scale,R,oldE,oldV,eta,threshold;
    std::ifstream f(argv[1]);f>>n>>nHard>>scale>>R>>oldE>>oldV>>eta>>threshold;
    if(scale!=Q||R!=Q/2||nHard<1||n<=nHard)throw std::runtime_error("different physical cap");
    std::vector<P> a(n),hx(nHard);
    std::vector<Vec> xv(n);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){
        f>>a[i][k];xv[i][k]=double(a[i][k])/Q;
    }
    for(auto& p:hx)for(auto& x:p)f>>x;
    if(!f)throw std::runtime_error("incomplete base input");
    std::ifstream ff(argv[2]);int nf;I e,v;ff>>nf>>e>>v;
    if(nf<=nHard||e>=oldE||v>=oldV)throw std::runtime_error("fine-grid budget did not improve");
    std::vector<P> fine(nf),other(a.begin()+nHard,a.end());
    for(auto& p:fine)for(auto& x:p)ff>>x;
    if(!ff)throw std::runtime_error("incomplete higher-density hard nodes");
    Nearest tree(xv);ExactTree ab(a),hc(fine),oc(other),xp(hx);
    std::ifstream last(argv[3]);std::set<P> parents;int olddepth,mask;I oldhalf;P z;
    const int parentDepth=8;const I width=(8*Q)/(1<<parentDepth);
    long long oldremaining=0;
    while(last>>olddepth>>oldhalf>>z[0]>>z[1]>>z[2]>>mask){
        if(!(mask&2))continue;
        if(olddepth<parentDepth||oldhalf!=4*Q/(1<<olddepth))throw std::runtime_error("unexpected source cube");
        P p;for(int k=0;k<3;++k)p[k]=-4*Q+((z[k]+4*Q)/width)*width+width/2;
        parents.insert(p);++oldremaining;
    }
    if(!last.eof()||!oldremaining)throw std::runtime_error("missing previous unresolved cube data");
    std::cout<<"RESTORED_PREVIOUS_UNDECIDED_SUBREGION "<<n<<" "<<oldremaining<<" "<<parents.size()<<" "<<nf<<" "<<e<<" "<<v<<std::endl;
    std::queue<Cube> queue;
    for(P p:parents)queue.push({p,width/2,parentDepth,2});
    long long visited=0,rem=0,count[24][5]={};int level=-1;
    I nearHloss=roothi(8*Wide(R)*eta+square(eta))+2;
    std::ofstream unresolved(argv[5]);
    while(!queue.empty()){
        Cube c=queue.front();queue.pop();
        if(c.depth!=level){level=c.depth;std::cout<<"HIGH_RESOLUTION_PHYSICAL_DUAL "<<level<<" "<<visited<<" "<<queue.size()+1<<std::endl;}
        ++visited;I dx=roothi(3*square(c.half));
        if(R-nearHloss>=threshold+dx&&xp.nearest2(c.x)<=square(R-nearHloss-threshold-dx)){++count[level][4];continue;}
        auto w=witnesses(c.x,a,xv,tree,ab);
        P folded=w.dual;folded[0]=std::abs(folded[0]);folded[1]=std::abs(folded[1]);
        I h=hc.nearest2(folded),o=oc.nearest2(w.dual);
        int state=classify(w,{e,v,eta,threshold},c.half,R,h,o);
        ++count[level][state];
        if(state!=3)continue;
        if(level<16&&visited+queue.size()<3200000){
            I hh=c.half/2;
            for(int i=0;i<8;++i){P p=c.x;for(int j=0;j<3;++j)p[j]+=(i&(1<<j)?hh:-hh);queue.push({p,hh,level+1,2});}
        }else{++rem;unresolved<<level<<" "<<c.half<<" "<<c.x[0]<<" "<<c.x[1]<<" "<<c.x[2]<<" 2\n";}
    }
    std::ofstream summary(argv[4]);
    summary<<"coverage "<<oldremaining<<" "<<parents.size()<<" "<<nf<<" "<<e<<" "<<v<<" "<<eta<<" "<<threshold<<" "<<visited<<" "<<level<<" "<<rem<<"\n";
    for(int j=parentDepth;j<=level;++j)summary<<"level "<<j<<" "<<count[j][0]<<" "<<count[j][1]<<" "<<count[j][2]<<" "<<count[j][3]<<" "<<count[j][4]<<"\n";
    std::cout<<"CONTINUOUS_HARD_CAP_RESOLVED_REGION "<<visited<<" "<<level<<" "<<rem<<std::endl;
}
