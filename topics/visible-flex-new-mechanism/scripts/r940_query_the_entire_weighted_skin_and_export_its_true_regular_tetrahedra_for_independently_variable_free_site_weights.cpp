#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Polyhedron_3.h>
#include <CGAL/Regular_triangulation_3.h>
#include <cstdint>
#include <map>
#include <CGAL/make_skin_surface_mesh_3.h>
#include <Eigen/Dense>
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Vec = Eigen::Vector3d;
using Mat = Eigen::Matrix3d;
using Kernel = CGAL::Exact_predicates_inexact_constructions_kernel;

// bias[i] is the squared free radius minus the fixed donor radius squared.
std::vector<double> bias;
double max_bias=0.;
class Nearest {
    const std::vector<Vec>& p;
    std::vector<int> ids;
    void build(int lo,int hi,int depth) {
        if(hi<=lo) return;
        int mid=(lo+hi)/2, d=depth%3;
        std::nth_element(ids.begin()+lo,ids.begin()+mid,ids.begin()+hi,
            [&](int a,int b){ return p[a][d]<p[b][d]; });
        build(lo,mid,depth+1); build(mid+1,hi,depth+1);
    }
    void walk(const Vec& x,int lo,int hi,int depth,int& best,double& d2) const {
        if(hi<=lo) return;
        int mid=(lo+hi)/2, d=depth%3, id=ids[mid];
        double z=(x-p[id]).squaredNorm()-2*bias[id], v=x[d]-p[id][d];
        if(z<d2){d2=z;best=id;}
        int a=v<0?lo:mid+1,b=v<0?mid:hi;
        walk(x,a,b,depth+1,best,d2);
        if(v*v-2*max_bias<=d2) walk(x,v<0?mid+1:lo,v<0?hi:mid,depth+1,best,d2);
    }
public:
    explicit Nearest(const std::vector<Vec>& points):p(points),ids(points.size()){
        max_bias=*std::max_element(bias.begin(),bias.end());
        std::iota(ids.begin(),ids.end(),0);build(0,ids.size(),0);
    }
    std::pair<int,double> query(const Vec& x) const {
        int best=-1;double d2=std::numeric_limits<double>::infinity();
        walk(x,0,ids.size(),0,best,d2);return {best,d2};
    }
};

struct Candidate {
    std::array<int,4> id{};
    std::array<double,4> wt{};
    int size=0;
    Vec m=Vec::Zero();
    double H=std::numeric_limits<double>::infinity(),var=0,mean_bias=0;
};

Candidate correct(const Vec& x,const std::vector<Vec>& p,const std::vector<int>& ids) {
    Candidate best;
    for(unsigned mask=1;mask<(1u<<ids.size());++mask){
        unsigned count=__builtin_popcount(mask);
        if(count>4) continue;
        Candidate q;
        for(size_t j=0;j<ids.size();++j)if(mask&(1u<<j))q.id[q.size++]=ids[j];
        Vec a=p[q.id[0]], rhs=Vec::Zero();
        Mat D=Mat::Zero();
        for(int j=1;j<q.size;++j){
            D.row(j-1)=(p[q.id[j]]-a).transpose();
            rhs[j-1]=2*D.row(j-1).dot(x-a)-.5*D.row(j-1).squaredNorm()+bias[q.id[j]]-bias[q.id[0]];
        }
        Mat G=D*D.transpose();
        for(int j=q.size-1;j<3;++j)G(j,j)=1;
        Eigen::FullPivLU<Mat> lu(G);
        lu.setThreshold(3e-15);
        if(lu.rank()<3)continue;
        Vec t=lu.solve(rhs);q.wt[0]=1.;
        bool ok=true;
        for(int j=1;j<q.size;++j){q.wt[j]=t[j-1];q.wt[0]-=q.wt[j];}
        double total=0;
        for(int j=0;j<q.size;++j){
            if(q.wt[j]<-3e-12)ok=false;
            q.wt[j]=std::max(0.,q.wt[j]);total+=q.wt[j];
        }
        if(!ok)continue;
        for(int j=0;j<q.size;++j){q.wt[j]/=total;q.m+=q.wt[j]*p[q.id[j]];}
        for(int j=0;j<q.size;++j)q.var+=q.wt[j]*(p[q.id[j]]-q.m).squaredNorm();
        for(int j=0;j<q.size;++j)q.mean_bias+=q.wt[j]*bias[q.id[j]];
        q.H=(x-q.m).squaredNorm()+q.var/2-q.mean_bias;
        if(q.H<best.H)best=q;
    }
    return best;
}

void evaluate(const std::vector<Vec>& p,double r,const std::string& in,const std::string& out){
    Nearest tree(p);std::ifstream f(in);std::ofstream o(out,std::ios::binary);
    size_t n;f>>n;
    for(size_t i=0;i<n;++i){
        Vec x;f>>x.x()>>x.y()>>x.z();
        std::vector<int> S={tree.query(x).first};
        Candidate q;double gap=0;int it=0;
        for(;it<128;++it){
            q=correct(x,p,S);
            if(!std::isfinite(q.H))throw std::runtime_error("empty corrective simplex");
            Vec y=2*x-q.m;auto v=tree.query(y);
            gap=.5*(q.var+(y-q.m).squaredNorm()-2*q.mean_bias-v.second);
            if(gap<=2e-13*std::max(1.,q.H))break;
            S.clear();
            for(int j=0;j<q.size;++j)if(q.wt[j]>1e-15)S.push_back(q.id[j]);
            if(std::find(S.begin(),S.end(),v.first)!=S.end())break;
            S.push_back(v.first);
        }
        Vec g=(x-q.m)/r;double hh=(q.H-r*r)/(2*r);
        std::array<double,16> row={hh,g.x(),g.y(),g.z(),q.var,std::max(0.,gap),double(it+1),double(q.size)};
        for(int j=0;j<4;++j){row[8+j]=j<q.size?q.id[j]:-1;row[12+j]=q.wt[j];}
        o.write(reinterpret_cast<const char*>(row.data()),sizeof(row));
    }
    if(!f||!o)throw std::runtime_error("incomplete query data or result");
}

int main(int argc,char** argv){
    if(argc<4)throw std::runtime_error("usage: mesh sites off, or eval sites queries binary");
    std::ifstream f(argv[2]);size_t n;double r;f>>n>>r;
    std::vector<Vec> p(n);bias.resize(n);
    for(size_t i=0;i<n;++i){Vec& x=p[i];f>>x.x()>>x.y()>>x.z()>>bias[i];
        if(!std::isfinite(bias[i]) || r*r+bias[i]<=0)throw std::runtime_error("nonpositive source radius");}
    if(!f||n==0)throw std::runtime_error("invalid ordered sites");
    std::string cmd(argv[1]);
    if(cmd=="eval"&&argc==5){evaluate(p,r,argv[3],argv[4]);return 0;}
    if(cmd!="mesh" && cmd!="regular")throw std::runtime_error("unknown mode");
    std::vector<Kernel::Weighted_point_3> wp;wp.reserve(n);
    for(size_t i=0;i<n;++i){const auto& x=p[i];wp.emplace_back(Kernel::Point_3(x.x(),x.y(),x.z()),2*(r*r+bias[i]));}
    if(cmd=="regular"){
        using RT=CGAL::Regular_triangulation_3<Kernel>;
        std::map<std::array<double,3>,std::uint32_t> source_index;
        for(std::uint32_t i=0;i<n;++i){
            auto inserted=source_index.emplace(std::array<double,3>{p[i].x(),p[i].y(),p[i].z()},i);
            if(!inserted.second)throw std::runtime_error("duplicate physical source coordinate");
        }
        RT tri;tri.insert(wp.begin(),wp.end());
        std::ofstream output(argv[3],std::ios::binary);
        for(auto c=tri.finite_cells_begin();c!=tri.finite_cells_end();++c){
            std::array<std::uint32_t,4> ids;
            for(int j=0;j<4;++j){
                const auto& q=c->vertex(j)->point().point();
                ids[j]=source_index.at({CGAL::to_double(q.x()),CGAL::to_double(q.y()),CGAL::to_double(q.z())});
            }
            output.write(reinterpret_cast<const char*>(ids.data()),sizeof(ids));
        }
        if(!output)throw std::runtime_error("incomplete regular triangulation output");
        return 0;
    }
    CGAL::Polyhedron_3<Kernel> mesh;
    CGAL::make_skin_surface_mesh_3(mesh,wp.begin(),wp.end(),.5,0,false);
    if(!mesh.is_closed()||!mesh.is_valid()||!mesh.is_pure_triangle())
        throw std::runtime_error("invalid closed triangular skin");
    std::ofstream out(argv[3]);out<<std::setprecision(17)<<mesh;
    std::cout<<"ISOTOPIC_FINITE_SKIN "<<n<<" "<<mesh.size_of_vertices()<<" "<<mesh.size_of_facets()<<std::endl;
}
