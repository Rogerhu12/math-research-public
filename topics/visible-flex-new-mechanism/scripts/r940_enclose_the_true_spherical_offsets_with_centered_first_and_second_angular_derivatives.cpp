// Use center derivatives for the final tests as well as for the intermediate physical jets.
#define R940_CENTERED_SECOND_JET
#define R940_RAY_NO_MAIN
#include "r940_interval_geometric_rays_for_four_successive_spherical_deformations.cpp"
#include <cstdlib>
#include <sstream>
#include <string>

V<I> part(const V<J>& z,I J::*m){return {z[0].*m,z[1].*m,z[2].*m};}
array<I,6> bounds(const Data& d,const Box& b,bool point=false){
    auto [X,N]=position_normal(d,b,point);
    I sg(b.face%2?1:-1);
    auto x=part(X,&J::p),n=part(N,&J::p),xc=part(X,&J::cp),nc=part(N,&J::cp);
    auto u=part(X,&J::u),v=part(X,&J::v),uc=part(X,&J::cu),vc=part(X,&J::cv);
    auto uu=part(X,&J::uu),uv=part(X,&J::uv),vv=part(X,&J::vv);
    auto nu=part(N,&J::u),nv=part(N,&J::v),nuc=part(N,&J::cu),nvc=part(N,&J::cv);
    auto nuu=part(N,&J::uu),nuv=part(N,&J::uv),nvv=part(N,&J::vv);
    array<I,6> out;
    I h=dot(x,n)-d.r,hc=dot(xc,nc)-d.r;
    out[0]=intersection(h,centered(hc,dot(x,nu),dot(x,nv)));
    for(int j=0;j<3;++j){
        I s=(j==0?I(-1):j==1?I(1):I(0))*d.r;
        auto a=plus(u,times(nu,s)),b0=plus(v,times(nv,s));
        auto ac=plus(uc,times(nuc,s)),bc=plus(vc,times(nvc,s));
        auto au=plus(uu,times(nuu,s)),av=plus(uv,times(nuv,s)),bv=plus(vv,times(nvv,s));
        I area=sg*dot(n,cross(a,b0)),area_c=sg*dot(nc,cross(ac,bc));
        I d1=sg*dot(n,plus(cross(au,b0),cross(a,av)));
        I d2=sg*dot(n,plus(cross(av,b0),cross(a,bv)));
        out[j==2?5:1+2*j]=intersection(area,centered(area_c,d1,d2));
        if(j<2)out[2+2*j]=intersection(dot(u,a),centered(dot(uc,ac),dot(uu,a)+dot(u,au),dot(uv,a)+dot(u,av)));
    }
    return out;
}
int main(int argc,char** argv){
    if(argc!=5 || !std::numeric_limits<double>::is_iec559 || std::fegetround()!=FE_TONEAREST)return 2;
    std::ifstream in(argv[1]),addresses(argv[2]);std::ofstream out(argv[3]);
    int depth=std::stoi(argv[4]);Data d;d.r=readi(in);d.s=J(readi(in));d.q=J(readi(in));
    int n;in>>n;
    for(int k=0;k<n;++k){int g;in>>g;auto c=readi(in);auto a=readv(in);d.terms.push_back({a,J(c),g});}
    int stages;in>>stages;for(int j=0;j<stages;++j){
        Layer L;L.s=J(readi(in));L.q=J(readi(in));L.invvar=J(inv(readi(in)));int k;in>>k;
        for(int i=0;i<k;++i){auto c=readv(in),v=readv(in);L.fields.push_back({c,v});}
        d.layers.push_back(L);
    }
    vector<Box> cur;Box cell;while(addresses>>cell.face>>cell.level>>cell.u>>cell.v)cur.push_back(cell);
    if(cur.empty())return 1;
    std::cout<<std::setprecision(17);int total=0;
    for(int l=cur[0].level;l<=depth && !cur.empty();++l){
        vector<int> mask(cur.size(),0);vector<double> badupper(cur.size(),0.);vector<int> hit(cur.size(),-1);
        #pragma omp parallel for schedule(dynamic,16)
        for(long long i=0;i<(long long)cur.size();++i){
            try{
                auto z=bounds(d,cur[i]);for(int j=0;j<6;++j)if(!(z[j].l>0))mask[i]|=1<<j;
            }catch(const std::domain_error&){mask[i]=64;}
            if(mask[i] && i%113==0){
                try{auto z=bounds(d,cur[i],true);for(int j=0;j<6;++j)if(z[j].h<0){hit[i]=j;badupper[i]=z[j].h;break;}}
                catch(const std::domain_error&){}
            }
        }
        vector<Box> next;array<int,7> count{};int good=0;
        for(size_t i=0;i<cur.size();++i){
            auto b=cur[i];if(hit[i]>=0){std::cout<<"FAILED PHYSICAL POINT "<<b.face<<" "<<l<<" "<<b.u<<" "<<b.v<<" quantity "<<hit[i]<<" upper "<<badupper[i]<<std::endl;return 3;}
            if(!mask[i]){++good;continue;}
            for(int k=0;k<7;++k)if(mask[i]&(1<<k))++count[k];
            if(l==depth){out<<b.face<<" "<<b.level<<" "<<b.u<<" "<<b.v<<" "<<mask[i]<<"\n";continue;}
            for(int a=0;a<2;++a)for(int k=0;k<2;++k)next.push_back({b.face,l+1,2*b.u+a,2*b.v+k});
        }
        total+=good;std::cout<<"CENTERED REAL JETS "<<l<<" entered "<<cur.size()<<" certified "<<good<<" left "<<cur.size()-good<<" losses";
        for(auto k:count)std::cout<<" "<<k;std::cout<<std::endl;cur.swap(next);
    }
    std::cout<<"TOTAL CERTIFIED SPATIAL CELLS "<<total<<std::endl;
}
