#include "global_skin_predicates.hpp"
// Use the complete analytic hard-center budget, with extra space for a relative
// smoothing. A certified ball about a hard interior point can remove only a
// wholly contained cube from the domain required for a closing-cap path.
int main(int argc,char**argv){
    if(argc!=5)throw std::runtime_error("base sites, hard exclusion radii, output prefix, final depth");
    int n,nh,depth=std::stoi(argv[4]);I scale,R,e,v,eta,unused;
    if(depth<6||depth>9)throw std::runtime_error("unsupported requested sphere resolution");
    std::ifstream f(argv[1]);f>>n>>nh>>scale>>R>>e>>v>>eta>>unused;
    if(scale!=Q||R!=Q/2||nh!=22529)throw std::runtime_error("wrong physical hard disk");
    std::vector<P> a(n),hx(nh),other;std::vector<Vec> p(n),xp(nh);
    for(int i=0;i<n;++i)for(int k=0;k<3;++k){f>>a[i][k];p[i][k]=double(a[i][k])/Q;}
    for(int i=0;i<nh;++i)for(int k=0;k<3;++k){f>>hx[i][k];xp[i][k]=double(hx[i][k])/Q;}
    if(!f)throw std::runtime_error("incomplete source cloud");
    std::vector<P> hard(a.begin(),a.begin()+nh);other.assign(a.begin()+nh,a.end());
    Nearest tree(p),nodes(xp);ExactTree all(a),hard_tree(hard),other_tree(other);
    std::ifstream radii(argv[2]);std::vector<I> exclude(nh);
    for(auto& rad:exclude)radii>>rad;
    if(!radii)throw std::runtime_error("incomplete open-hard exclusion radii");
    std::vector<std::ofstream> files(depth+1);
    for(int i=6;i<=depth;++i)files[i].open(std::string(argv[3])+std::to_string(i)+".txt");
    std::queue<Cube> queue;queue.push({P{0,0,0},4*Q,0,1});
    I counts[20][5]={};
    while(!queue.empty()){
        auto c=queue.front();queue.pop();auto w=witnesses(c.x,a,p,tree,all);
        int sign=classify(w,{e,v,eta,R+Q},c.half+8,R,hard_tree.nearest2(w.dual),other_tree.nearest2(w.dual));
        if(sign<=1){++counts[c.depth][sign];continue;}
        Vec ctr;for(int k=0;k<3;++k)ctr[k]=double(c.x[k])/Q;
        int j=nodes.query(ctr).first;
        I dx=roothi(3*square(c.half));
        if(exclude[j]>dx&&d2(c.x,hx[j])<square(exclude[j]-dx)){
            ++counts[c.depth][2];continue;
        }
        ++counts[c.depth][3];
        if(c.depth>=6){
            P ids;I side=2*c.half;for(int k=0;k<3;++k)ids[k]=(c.x[k]+8*Q-c.half)/side;
            files[c.depth]<<ids[0]<<" "<<ids[1]<<" "<<ids[2]<<"\n";
        }
        if(c.depth==depth)continue;
        I h=c.half/2;
        for(int i=0;i<8;++i){P x=c.x;for(int k=0;k<3;++k)x[k]+=(i&(1<<k)?h:-h);queue.push({x,h,c.depth+1,1});}
    }
    for(int i=0;i<=depth;++i)std::cout<<"CERTIFIED_COMPLETE_FREE_CAP_DOMAIN "<<i<<" "<<counts[i][0]<<" "<<counts[i][1]<<" "<<counts[i][2]<<" "<<counts[i][3]<<std::endl;
}
