// Both endpoint supports of any diameter have normal parallel to its chord.
#define R940_CENTERED_SECOND_JET
#define R940_RAY_NO_MAIN
#include "r940_interval_geometric_rays_for_four_successive_spherical_deformations.cpp"
double norm_upper(V<I> z){I a=sq(z[0])+sq(z[1])+sq(z[2]);return up(std::sqrt(a.h));}

int main(int argc,char** argv){
    if(argc!=4 || !std::numeric_limits<double>::is_iec559 || std::fegetround()!=FE_TONEAREST)return 2;
    std::ifstream in(argv[1]),cells(argv[2]);std::ofstream out(argv[3]);
    Data d;d.r=readi(in);d.s=J(readi(in));d.q=J(readi(in));int n;in>>n;
    for(int k=0;k<n;++k){int g;in>>g;auto c=readi(in);auto a=readv(in);d.terms.push_back({a,J(c),g});}
    int stages;in>>stages;for(int j=0;j<stages;++j){
        Layer L;L.s=J(readi(in));L.q=J(readi(in));L.invvar=J(inv(readi(in)));int k;in>>k;
        for(int i=0;i<k;++i){auto c=readv(in),v=readv(in);L.fields.push_back({c,v});}
        d.layers.push_back(L);
    }
    out<<std::setprecision(17);Box b;
    while(cells>>b.face>>b.level>>b.u>>b.v){
        out<<b.face<<" "<<b.level<<" "<<b.u<<" "<<b.v;
        try{
            auto [X,N]=position_normal(d,b,false);auto [C,M]=position_normal(d,b,true);
            I half(std::ldexp(1.,-b.level));
            I speed=half*(I(norm_upper(components(X,1)))+I(norm_upper(components(X,2))));
            I spin=half*(I(norm_upper(components(N,1)))+I(norm_upper(components(N,2))));
            double err=std::min(speed.h,(I(.5)*speed*spin).h);
            if(!std::isfinite(err))throw std::domain_error("unbounded cell");
            for(auto ci:C)out<<" "<<ci.p.l<<" "<<ci.p.h;
            out<<" "<<err<<"\n";
        }catch(const std::domain_error&){out<<" 0 0 0 0 0 0 -1\n";}
    }
}
