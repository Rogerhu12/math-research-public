// Combine a directed midpoint angular certificate and a correlated time derivative on each 3D cell.
#define main original_centered_angular_main
#include "r940_enclose_the_true_spherical_offsets_with_centered_first_and_second_angular_derivatives.cpp"
#undef main
#undef R940_CENTERED_SECOND_JET
#define R940_RAY_TIME_JET
namespace moving {
#include "r940_interval_geometric_rays_for_four_successive_spherical_deformations.cpp"

V<I> part(const V<J>& z,I J::*m){return {z[0].*m,z[1].*m,z[2].*m};}
array<I,6> temporal(const Data& d,const Box& b){
    auto [X,N]=position_normal(d,b,false);
    auto x=part(X,&J::p),n=part(N,&J::p),xt=part(X,&J::t),nt=part(N,&J::t);
    auto u=part(X,&J::u),v=part(X,&J::v),nu=part(N,&J::u),nv=part(N,&J::v);
    auto ut=part(X,&J::ut),vt=part(X,&J::vt),nut=part(N,&J::ut),nvt=part(N,&J::vt);
    I sg=b.face%2?1:-1;
    array<I,6> out;out[0]=dot(xt,n)+dot(x,nt);
    for(int j=0;j<3;++j){
        I s=I(j==0?-1:j==1?1:0)*d.r;
        auto a=plus(u,times(nu,s)),c=plus(v,times(nv,s));
        auto at=plus(ut,times(nut,s)),ct=plus(vt,times(nvt,s));
        out[j==2?5:1+2*j]=sg*dot(n,plus(cross(at,c),cross(a,ct)));
        if(j<2)out[2+2*j]=dot(ut,a)+dot(u,at);
    }
    return out;
}
Data read(const char* path){
    std::ifstream in(path);Data d;d.r=readi(in);
    auto scalar=[&](){auto v=readi(in);auto s=readi(in);return J(v,0,0,s,0,0);};
    d.s=scalar();d.q=scalar();int count;in>>count;
    for(int j=0;j<count;++j){int degree;in>>degree;auto c=scalar();auto axis=readv(in);d.terms.push_back({axis,c,degree});}
    in>>count;for(int i=0;i<count;++i){Layer l;l.s=scalar();l.q=scalar();l.invvar=J(inv(readi(in)));int m;in>>m;
        for(int j=0;j<m;++j){auto c=readv(in);V<J> a={scalar(),scalar(),scalar()};l.fields.push_back({c,a});}d.layers.push_back(l);}
    return d;
}
}

Data midpoint(const char* path){
    std::ifstream in(path);Data d;d.r=readi(in);d.s=J(readi(in));d.q=J(readi(in));int count;in>>count;
    for(int j=0;j<count;++j){int degree;in>>degree;auto c=readi(in);auto axis=readv(in);d.terms.push_back({axis,J(c),degree});}
    in>>count;for(int i=0;i<count;++i){Layer l;l.s=J(readi(in));l.q=J(readi(in));l.invvar=J(inv(readi(in)));int m;in>>m;
        for(int j=0;j<m;++j){auto c=readv(in),a=readv(in);l.fields.push_back({c,a});}d.layers.push_back(l);}
    return d;
}

int main(int argc,char** argv){
    if(argc!=7 || !std::numeric_limits<double>::is_iec559 || std::fegetround()!=FE_TONEAREST)return 2;
    Data mid=midpoint(argv[1]);auto active=moving::read(argv[2]);std::ifstream input(argv[3]);std::ofstream rem(argv[4]);
    int depth=std::stoi(argv[5]);double tau=std::stod(argv[6]);
    if(mid.r.l!=active.r.l||mid.r.h!=active.r.h||!rem||tau<0)return 2;
    vector<Box> cells;Box entry;while(input>>entry.face>>entry.level>>entry.u>>entry.v)cells.push_back(entry);
    if(cells.empty())return 2;
    for(int level=cells[0].level;level<=depth&&!cells.empty();++level){
        vector<int> failures(cells.size(),0);
        #pragma omp parallel for schedule(dynamic,16)
        for(long long i=0;i<(long long)cells.size();++i){
            const auto& c=cells[i];
            try{
                auto m=bounds(mid,c);auto t=moving::temporal(active,{c.face,c.level,c.u,c.v});
                for(int j=0;j<6;++j){
                    double drop=up(tau*std::max(std::abs(t[j].l),std::abs(t[j].h)));
                    if(!(down(m[j].l-drop)>0))failures[i]|=1<<j;
                }
            }catch(const std::domain_error&){failures[i]=64;}
        }
        vector<Box> next;int bad=0;
        for(size_t i=0;i<cells.size();++i)if(failures[i]){
            ++bad;auto c=cells[i];
            if(level==depth){rem<<c.face<<" "<<level<<" "<<c.u<<" "<<c.v<<" "<<failures[i]<<"\n";continue;}
            for(int j=0;j<2;++j)for(int k=0;k<2;++k)next.push_back({c.face,level+1,2*c.u+j,2*c.v+k});
        }
        std::cout<<"MIXED TIME-ANGLE OFFSET COVER "<<level<<" entered "<<cells.size()<<" certified "<<cells.size()-bad<<" remaining "<<bad<<std::endl;
        cells.swap(next);
    }
}
