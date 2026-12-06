// Exact weighted regular triangulation, full skin radius and body Betti numbers.
// Inputs are binary64 sites and physical radii; exact constructions start before any squaring.
#include <CGAL/Exact_predicates_exact_constructions_kernel.h>
#include <CGAL/Regular_triangulation_3.h>
#include <CGAL/squared_distance_3.h>
#include <CGAL/number_utils.h>
#include <array>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <stdexcept>
using K=CGAL::Exact_predicates_exact_constructions_kernel;
using Tr=CGAL::Regular_triangulation_3<K>;
using Q=K::FT;using P=K::Point_3;using W=K::Weighted_point_3;
using Key=std::array<int,4>;
struct Record{
    Q minco=0,maxco=0,alpha=0,k=0;
    bool got=false,infinite=false;
    int ta=-1,tb=-1;
    void add(Q m,Q M){if(!got){minco=m;maxco=M;got=true;}else{minco=std::min(minco,m);maxco=std::max(maxco,M);}}
};
struct DS{
    std::vector<int> p;
    explicit DS(int n):p(n){std::iota(p.begin(),p.end(),0);}
    int root(int a){while(a!=p[a]){p[a]=p[p[a]];a=p[a];}return a;}
    void join(int a,int b){a=root(a);b=root(b);if(a!=b)p[a]=b;}
};
Key subface(Key key,int k,int drop){
    Key z={-1,-1,-1,-1};int o=0;
    for(int j=0;j<k;++j)if(j!=drop)z[o++]=key[j];
    return z;
}
int main(int argc,char** argv){
    if(argc<3||argc>4)throw std::runtime_error("expected sites.bin, result.json and optional small-radius-cells.tsv");
    std::ofstream detail;if(argc==4){detail.open(argv[3]);detail<<std::setprecision(17);}
    long small=0;const Q cutoff=Q(99)*99/10000;
    std::array<Q,5> eps={Q(1)/400000,Q(1)/100000,Q(3)/100000,Q(1)/20000,Q(1)/10000};
    std::array<Q,5> slabmin={Q(10000),Q(10000),Q(10000),Q(10000),Q(10000)};
    std::ifstream in(argv[1],std::ios::binary);double v[4];
    std::vector<W> input;
    while(in.read(reinterpret_cast<char*>(v),sizeof(v)))input.emplace_back(P(Q(v[0]),Q(v[1]),Q(v[2])),2*Q(v[3])*Q(v[3]));
    Tr tr;tr.insert(input.begin(),input.end());
    if(tr.dimension()!=3||!tr.is_valid())throw std::runtime_error("invalid full regular triangulation");
    std::vector<W> w;std::map<Tr::Vertex_handle,int> vid;
    for(auto it=tr.finite_vertices_begin();it!=tr.finite_vertices_end();++it){vid[it]=int(w.size());w.push_back(it->point());}
    std::map<Key,Record> ff[4];std::vector<Q> tetpower;
    auto circum=K().construct_weighted_circumcenter_3_object();
    auto power=[](const P& x,const W& a){return CGAL::squared_distance(x,a.point())-a.weight();};
    std::array<long,4> count{},active{},eligible{};Q best=Q(10000);Key winner={-1,-1,-1,-1};
    int bestdim=-1;long empty=0;Q target=Q(1971)/2000; // .9855 target, and the exact attained minimum is returned.
    auto radius=[&](int d,const Key& key,Q v){++eligible[d];if(v<best){best=v;winner=key;bestdim=d;}};
    // I after subtracting k is the intersection [distance(o,sigma)^2-k, max 2*w_i^2]
    // with the full range of the power function over the dual Voronoi face.
    auto read=[&](int n,const Key& key,const Record& r,const P& o,Q k,Q alpha){
        ++count[n-1];if(alpha<=0)++active[n-1];
        Q zmin;
        const P p0=w[key[0]].point();
        if(n==1)zmin=0;
        else if(n==2)zmin=CGAL::squared_distance(o,K::Segment_3(p0,w[key[1]].point()));
        else if(n==3)zmin=CGAL::squared_distance(o,K::Triangle_3(p0,w[key[1]].point(),w[key[2]].point()));
        else{
            P p1=w[key[1]].point(),p2=w[key[2]].point(),p3=w[key[3]].point();
            K::Tetrahedron_3 t(p0,p1,p2,p3);
            if(t.has_on_unbounded_side(o)){
                zmin=CGAL::squared_distance(o,K::Triangle_3(p0,p1,p2));
                zmin=std::min(zmin,CGAL::squared_distance(o,K::Triangle_3(p0,p1,p3)));
                zmin=std::min(zmin,CGAL::squared_distance(o,K::Triangle_3(p0,p2,p3)));
                zmin=std::min(zmin,CGAL::squared_distance(o,K::Triangle_3(p1,p2,p3)));
            }else zmin=0;
        }
        Q low=std::max(zmin-k,alpha),high=w[key[0]].weight();
        for(int j=1;j<n;++j)high=std::max(high,w[key[j]].weight());
        Q cmax=k+high,dualmin=alpha-k;
        for(size_t j=0;j<eps.size();++j){
            Q c2=std::max(zmin,alpha+k-4*eps[j]),v2=std::max(dualmin,zmin-2*k);
            if(c2<=cmax&&(r.infinite||v2<=r.maxco-k))slabmin[j]=std::min(slabmin[j],(c2+v2)/4);
        }
        if(!r.infinite)high=std::min(high,r.maxco);
        if(low<=high){
            Q val=low/2;radius(n-1,key,val);
            if(argc==4&&val<cutoff){
                ++small;auto bound=CGAL::to_interval(val);
                detail<<n<<'\t'<<bound.first<<'\t'<<bound.second<<'\t'<<CGAL::to_double(o.x())<<'\t'<<CGAL::to_double(o.y())<<'\t'<<CGAL::to_double(o.z());
                for(int j=0;j<n;++j){const W& site=w[key[j]];const P& center=site.point();detail<<'\t'<<CGAL::to_double(center.x())<<'\t'<<CGAL::to_double(center.y())<<'\t'<<CGAL::to_double(center.z())<<'\t'<<CGAL::to_double(site.weight());}
                detail<<'\n';
            }
        }else ++empty;
    };
    for(auto it=tr.finite_cells_begin();it!=tr.finite_cells_end();++it){
        Key key;for(int j=0;j<4;++j)key[j]=vid.at(it->vertex(j));std::sort(key.begin(),key.end());
        P o=circum(w[key[0]],w[key[1]],w[key[2]],w[key[3]]);Q k=power(o,w[key[0]]);
        int ti=int(tetpower.size());tetpower.push_back(k);Record r;r.add(k,k);read(4,key,r,o,k,k);
        for(int j=0;j<4;++j){
            Key face=subface(key,4,j);Record& f=ff[2][face];f.add(k,k);
            int index=0;while(vid.at(it->vertex(index))!=key[j])++index;
            if(tr.is_infinite(it->neighbor(index)))f.infinite=true;
            if(f.ta<0)f.ta=ti;else f.tb=ti;
        }
    }
    for(int n=3;n>=1;--n){
        for(auto& element:ff[n-1]){
            const Key key=element.first;auto& f=element.second;
            P o=w[key[0]].point();
            if(n==3)o=circum(w[key[0]],w[key[1]],w[key[2]]);
            if(n==2)o=circum(w[key[0]],w[key[1]]);
            f.k=power(o,w[key[0]]);
            auto near=tr.nearest_power_vertex(o);
            f.alpha=power(o,near->point())>=f.k?f.k:f.minco;
            read(n,key,f,o,f.k,f.alpha);
            if(n>1)for(int j=0;j<n;++j){
                auto& child=ff[n-2][subface(key,n,j)];
                child.add(f.alpha,f.maxco);child.infinite=child.infinite||f.infinite;
            }
        }
    }
    // H^2 is the number of bounded complement chambers. Finite tetrahedra communicate through
    // missing alpha facets; an open path can be taken off all codimension-two simplices.
    int outside=tetpower.size();DS spaces(outside+1),solid(w.size());
    for(auto& [key,rec]:ff[2])if(rec.alpha>0)spaces.join(rec.ta,rec.tb<0?outside:rec.tb);
    for(auto& [key,rec]:ff[1])if(rec.alpha<=0)solid.join(key[0],key[1]);
    std::set<int> comp,holes;
    for(auto& [key,rec]:ff[0])if(rec.alpha<=0)comp.insert(solid.root(key[0]));
    for(int i=0;i<outside;++i)if(tetpower[i]>0&&spaces.root(i)!=spaces.root(outside))holes.insert(spaces.root(i));
    long chi=active[0]-active[1]+active[2]-active[3];long b0=comp.size(),b2=holes.size(),b1=b0+b2-chi;
    auto jsonarray=[](auto a){std::string s="[";for(size_t i=0;i<a.size();++i){if(i)s+=",";s+=std::to_string(a[i]);}return s+"]";};
    std::ofstream out(argv[2]);out<<std::setprecision(17);
    auto bounds=CGAL::to_interval(best);int p99=(best>=Q(99)*99/10000);
    out<<"{\"sites\":"<<input.size()<<",\"visible\":"<<w.size()<<",\"regular_faces\":"<<jsonarray(count)
       <<",\"intersecting_zero_faces\":"<<jsonarray(eligible)<<",\"empty\":"<<empty
       <<",\"zero_alpha_faces\":"<<jsonarray(active)<<",\"betti\":["<<b0<<","<<b1<<","<<b2<<"]"
       <<",\"min_radius_squared_bounds\":["<<bounds.first<<","<<bounds.second<<"],\"winner_dimension\":"<<bestdim
       <<",\"sub_99_radius_faces_written\":"<<small<<",\"winner_vertex_ids\":"<<jsonarray(winner)<<",\"pass_9855\":"<<(best>=target*target)
       <<",\"pass_9900\":"<<p99<<",\"pass_unit\":"<<(best>=Q(1))<<",\"positive_slabs\":[";
    for(size_t j=0;j<eps.size();++j){auto b=CGAL::to_interval(slabmin[j]);out<<(j?",":"")<<"["<<CGAL::to_double(eps[j])<<","<<b.first<<","<<b.second<<"]";}out<<"]}";
    std::cerr<<"EXACT_LEVEL "<<input.size()<<" sites, Betti "<<b0<<" "<<b1<<" "<<b2
       <<", entire radius squared in ["<<std::setprecision(17)<<bounds.first<<","<<bounds.second<<"]\n";
}
