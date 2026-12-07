#include <CGAL/Exact_predicates_exact_constructions_kernel.h>
#include <CGAL/Delaunay_triangulation_3.h>
#include <CGAL/Fixed_alpha_shape_3.h>
#include <CGAL/Fixed_alpha_shape_cell_base_3.h>
#include <CGAL/Fixed_alpha_shape_vertex_base_3.h>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <vector>

using K=CGAL::Exact_predicates_exact_constructions_kernel;
using B=CGAL::Triangulation_data_structure_3<CGAL::Fixed_alpha_shape_vertex_base_3<K>,CGAL::Fixed_alpha_shape_cell_base_3<K>>;
using T=CGAL::Delaunay_triangulation_3<K,B>;
using Shape=CGAL::Fixed_alpha_shape_3<T>;

class Components{
    std::vector<int> parent;
public:
    int count=0;
    int add(){int i=parent.size();parent.push_back(i);++count;return i;}
    int find(int i){while(parent[i]!=i){parent[i]=parent[parent[i]];i=parent[i];}return i;}
    void join(int a,int b){int x=find(a),y=find(b);if(x!=y){parent[x]=y;--count;}}
};

int main(int argc,char**argv){
    if(argc!=3)throw std::runtime_error("expected source integers and cell counts");
    std::ifstream input(argv[1]);
    long n,nh,Q,R,e,variance,eta,threshold;
    input>>n>>nh>>Q>>R>>e>>variance>>eta>>threshold;
    if(n<1 || Q!=2*R)throw std::runtime_error("invalid physical source");
    std::vector<K::Point_3> points;
    for(long i=0;i<n;++i){
        long x,y,z;input>>x>>y>>z;
        points.emplace_back(x,y,z);
    }
    if(!input)throw std::runtime_error("incomplete integer coordinates");
    Shape shape(points.begin(),points.end(),K::FT(2)*K::FT(double(R))*K::FT(double(R)));
    if(shape.dimension()!=3)throw std::runtime_error("source not three dimensional");
    std::array<long,4> f={0,0,0,0};
    Components inside,outside;
    std::map<Shape::Vertex_handle,int> vertices;
    for(auto i=shape.finite_vertices_begin();i!=shape.finite_vertices_end();++i){
        Shape::Vertex_handle v=i;
        if(shape.classify(v)==Shape::EXTERIOR)throw std::runtime_error("positive-radius singleton missing");
        vertices.emplace(v,inside.add());++f[0];
    }
    for(auto i=shape.finite_edges_begin();i!=shape.finite_edges_end();++i){
        auto edge=*i;
        if(shape.classify(edge)!=Shape::EXTERIOR){
            ++f[1];
            inside.join(vertices.at(edge.first->vertex(edge.second)),vertices.at(edge.first->vertex(edge.third)));
        }
    }
    int unbounded=outside.add();
    std::map<Shape::Cell_handle,int> void_cells;
    for(auto i=shape.finite_cells_begin();i!=shape.finite_cells_end();++i){
        Shape::Cell_handle cell=i;
        if(shape.classify(cell)==Shape::EXTERIOR)void_cells.emplace(cell,outside.add());
        else ++f[3];
    }
    auto void_id=[&](Shape::Cell_handle c){return shape.is_infinite(c)?unbounded:void_cells.at(c);};
    for(auto i=shape.finite_facets_begin();i!=shape.finite_facets_end();++i){
        auto facet=*i;
        if(shape.classify(facet)==Shape::EXTERIOR){
            auto a=facet.first,b=a->neighbor(facet.second);
            outside.join(void_id(a),void_id(b));
        }else ++f[2];
    }
    long chi=f[0]-f[1]+f[2]-f[3];
    long b0=inside.count,b2=outside.count-1,b1=b0+b2-chi;
    std::ofstream out(argv[2]);
    out<<n<<" "<<Q<<" "<<R<<" "<<f[0]<<" "<<f[1]<<" "<<f[2]<<" "<<f[3]<<" "<<chi<<" "<<b0<<" "<<b1<<" "<<b2<<"\n";
    std::cout<<"EXACT_FINITE_CAP_TOPOLOGY "<<n<<" "<<chi<<" "<<b0<<" "<<b1<<" "<<b2<<std::endl;
    if(b0!=1||b1!=0||b2!=0)throw std::runtime_error("actual topology has a component, tunnel, or void");
}