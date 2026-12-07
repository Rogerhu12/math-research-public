#include "paired_Enneper_bounds.hpp"
#include <memory>

struct QueryResult{StateInterval b;P grad;I error;};
struct DenseOracle{
    std::vector<P> fine,barrier,free,sites;
    std::vector<Vec> world;
    std::unique_ptr<ExactTree> all,fh,gb,gf;
    std::unique_ptr<Nearest> guesses;
    I eta,e,var,R;
    DenseOracle(const char* filename,const char* hardname,int barrierEnd){
        int n,nh,nf;I scale,oe,ov,threshold;
        std::ifstream f(filename);f>>n>>nh>>scale>>R>>oe>>ov>>eta>>threshold;
        if(scale!=Q||R!=Q/2||nh>=barrierEnd||barrierEnd>=n)throw std::runtime_error("wrong source groups");
        for(int i=0;i<n;++i){
            P a;for(auto& x:a)f>>x;
            if(i>=nh)(i<barrierEnd?barrier:free).push_back(a);
        }
        std::ifstream h(hardname);h>>nf>>e>>var;
        std::set<P> seen;
        for(int i=0;i<nf;++i){
            P a;for(auto& x:a)h>>x;
            fine.push_back(a);
            for(int j:{-1,1})for(int k:{-1,1})seen.insert(P{j*a[0],k*a[1],a[2]});
        }
        if(!f||!h)throw std::runtime_error("truncated physical ranges");
        sites.assign(seen.begin(),seen.end());sites.insert(sites.end(),barrier.begin(),barrier.end());sites.insert(sites.end(),free.begin(),free.end());
        world.resize(sites.size());for(size_t i=0;i<sites.size();++i)for(int k=0;k<3;++k)world[i][k]=double(sites[i][k])/Q;
        all=std::make_unique<ExactTree>(sites);fh=std::make_unique<ExactTree>(fine);
        gb=std::make_unique<ExactTree>(barrier);gf=std::make_unique<ExactTree>(free);guesses=std::make_unique<Nearest>(world);
    }
    QueryResult query(const P& x)const{
        auto w=witnesses(x,sites,world,*guesses,*all);P f=w.dual,g;
        f[0]=std::abs(f[0]);f[1]=std::abs(f[1]);
        I low=std::min(split_lower(fh->nearest2(f),gb->nearest2(w.dual),e,var,eta),rootlo(gf->nearest2(w.dual)));
        StateInterval b=lower_upper(w,low,eta,0);
        for(int k=0;k<3;++k)g[k]=w.dual[k]-x[k];
        return {b,g,(b.err+M-1)/M+1};
    }
};
Wide dotprod(const P& a,const P& b){Wide u=0;for(int k=0;k<3;++k)u+=Wide(a[k])*b[k];return u;}
I upperquot(Wide pos,Wide den){if(pos<=0)return 0;return I((pos+den-1)/den);}
void surface_points(const DenseOracle& oracle,const char* prior,const char* output){
    std::ifstream in(prior);std::ofstream out(output);
    int count;in>>count;const Wide target=2*Wide(M)*M*square(oracle.R);
    I overall=0,bad=0;
    for(int row=0;row<count;++row){
        P initial,dir;
        for(auto& x:initial)in>>x;for(auto& x:dir)in>>x;
        I norm=roothi(dotprod(dir,dir));if(!norm)throw std::runtime_error("zero initial direction");
        P x=initial,bx=x,bg={0,0,0};
        I best=std::numeric_limits<I>::max(),left=0,right=0,bge=0;
        for(int it=0;it<3;++it){
            auto w=oracle.query(x);
            Wide dot=dotprod(dir,w.grad);
            I cap=(Q+99)/100;
            I slope=dot>0?I(dot/norm)-w.error-cap:-1;
            if(slope<=0)break;
            Wide den=4*Wide(M)*M*slope;
            I neg=upperquot(w.b.hi-target,den),pos=upperquot(target-w.b.lo,den);
            I br=std::max(neg,pos);
            if(br<=cap&&br<best){best=br;bx=x;bg=w.grad;bge=w.error+br+3;left=neg;right=pos;}
            // This floating predictor only proposes the next integer point; each
            // saved interval above is proved from freshly evaluated rational bounds.
            long double shift=-(static_cast<long double>(w.b.hi+w.b.lo-2*target))/(8.0L*M*M*std::max<I>(1,I(dot/norm)));
            shift=std::clamp(shift,-static_cast<long double>(cap/2),static_cast<long double>(cap/2));
            P y;for(int k=0;k<3;++k)y[k]=x[k]+std::llround(shift*dir[k]/norm);
            if(y==x)break;x=y;
        }
        if(best==std::numeric_limits<I>::max()){++bad;out<<"0 0 0 0 0 0 0 0 0 0\n";continue;}
        I original_error=roothi(d2(bx,initial))+best+2;
        overall=std::max(overall,original_error);
        for(auto y:bx)out<<y<<" ";for(auto y:bg)out<<y<<" ";
        out<<left<<" "<<right<<" "<<bge<<" "<<original_error<<"\n";
    }
    if(!in)throw std::runtime_error("truncated source world vertices");
    std::cout<<"ALL_ACTUAL_WORLD_POINT_BRACKETS "<<count<<" "<<bad<<" "<<overall<<" "<<Q<<std::endl;
    if(bad)throw std::runtime_error("at least one world vertex lacks a true defining level bracket");
}
void cap_cones(const DenseOracle& oracle,const char* raw,const char* result){
    int n,dep;std::ifstream input(raw);input>>n>>dep;
    I side=16*Q/(1<<dep),h=side/2;
    const Wide target=2*Wide(M)*M*square(oracle.R);long long live=0;
    std::ofstream out(result,std::ios::binary);
    for(int i=0;i<n;++i){
        P z,ctr;for(int k=0;k<3;++k){input>>z[k];ctr[k]=-8*Q+z[k]*side+h;}
        auto w=oracle.query(ctr);
        I dx=roothi(3*square(h))+3,g=roothi(dotprod(w.grad,w.grad));
        std::array<int,3> perm={0,1,2};
        do{
            P off={-h,-h,-h};Wide low=dotprod(w.grad,off),high=low;
            for(int k:perm){off[k]+=side;Wide val=dotprod(w.grad,off);low=std::min(low,val);high=std::max(high,val);}
            Wide err=3*Wide(g)+Wide(w.error)*dx;
            Wide lo=w.b.lo+4*Wide(M)*M*(low-err)-2*Wide(M)*M*square(dx);
            Wide hi=w.b.hi+4*Wide(M)*M*(high+err)+2*Wide(M)*M*square(dx);
            I active=(lo<=target&&target<=hi);
            std::array<I,5> line={active,w.grad[perm[0]],w.grad[perm[1]],w.grad[perm[2]],w.error+dx+3};
            out.write(reinterpret_cast<const char*>(line.data()),sizeof(I)*5);live+=active;
        }while(std::next_permutation(perm.begin(),perm.end()));
    }
    if(!input||!out)throw std::runtime_error("incomplete true-cap cone output");
    std::cout<<"TRUE_CAP_DIRECTION_DOMAINS "<<dep<<" "<<n*6<<" "<<live<<std::endl;
}
int main(int argc,char**argv){
    if(argc!=8)throw std::runtime_error("sites fine barrier-count points output cones output");
    DenseOracle oracle(argv[1],argv[2],std::stoi(argv[3]));
    surface_points(oracle,argv[4],argv[5]);cap_cones(oracle,argv[6],argv[7]);
}
