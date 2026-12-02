// CGAL 5.6's triangulated mixed complex supplies a containing regular simplex
// and its quadratic for each query. Newton projects in the changing true skin.
#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Skin_surface_3.h>
#include <CGAL/Skin_surface_polyhedral_items_3.h>
#include <CGAL/mesh_skin_surface_3.h>
#include <CGAL/subdivide_skin_surface_mesh_3.h>
#include <CGAL/Polyhedron_3.h>
#include <CGAL/version.h>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

using Kernel=CGAL::Exact_predicates_inexact_constructions_kernel;
using Traits=CGAL::Skin_surface_traits_3<Kernel>;
using Skin=CGAL::Skin_surface_3<Traits>;
using Poly=CGAL::Polyhedron_3<Kernel,CGAL::Skin_surface_polyhedral_items_3<Skin>>;
using Key=std::array<double,3>;
using Point=Skin::Bare_point;
using MixedComplex=std::remove_reference_t<decltype(std::declval<Skin&>().triangulated_mixed_complex())>;

Key coordinates(const Point& p) { return {p.x(),p.y(),p.z()}; }

void write_point(Skin& skin,Point p,const std::map<Key,int>& input,std::ofstream& out,
                 MixedComplex::Cell_handle& start) {
  auto& tmc=skin.triangulated_mixed_complex();
  auto ch=start;
  for (int j=0;j<12;++j) {
    auto exact=MixedComplex::Point(p.x(),p.y(),p.z());
    ch=tmc.locate(exact,ch);
    if (tmc.is_infinite(ch)) throw std::runtime_error("query outside the bounded mixed complex");
    auto quad=ch->info().second;
    double f=quad->value(p);
    auto grad=quad->gradient(p);
    double gg=grad.squared_length();
    if (!(gg>1e-18)) throw std::runtime_error("zero projection gradient");
    if (std::abs(f)/std::sqrt(gg)<8e-13) break;
    p=p-grad*(f/gg);
    if (j==11) throw std::runtime_error("true quadratic normal projection failed");
  }
  start=ch;
  auto quad=ch->info().second;
  auto raw=quad->gradient(p);
  auto n=raw/std::sqrt(raw.squared_length());
  std::array<int,4> ids={-1,-1,-1,-1};
  auto point_id=[&](const Skin::Vertex_handle& vh) {
    const auto it=input.find(coordinates(vh->point().point()));
    if(it==input.end()) throw std::runtime_error("artificial CGAL bounding site on output patch");
    return it->second;
  };
  auto simp=ch->info().first;
  switch(simp.dimension()) {
    case 0: { Skin::Vertex_handle v=simp;ids[0]=point_id(v);break; }
    case 1: { Skin::Edge e=simp;ids[0]=point_id(e.first->vertex(e.second));
              ids[1]=point_id(e.first->vertex(e.third));break; }
    case 2: { Skin::Facet f=simp;int j=0;for(int i=0;i<4;++i)
              if(i!=f.second)ids[j++]=point_id(f.first->vertex(i));break; }
    case 3: { Skin::Cell_handle c=simp;for(int i=0;i<4;++i)ids[i]=point_id(c->vertex(i));break; }
    default: throw std::runtime_error("invalid regular simplex");
  }
  out<<p.x()<<' '<<p.y()<<' '<<p.z()<<' '<<n.x()<<' '<<n.y()<<' '<<n.z();
  for(auto k:ids)out<<' '<<k;
  out<<' '<<std::sqrt(raw.squared_length())<<'\n';
}

int main(int argc,char** argv) {
  if(argc!=6) return 2;
  try {
    std::ifstream ins(argv[2]);
    int n;double t;ins>>n>>t;
    if(!ins||n<4||t<=0||t>=1)throw std::runtime_error("invalid skin input");
    std::vector<Skin::Weighted_point> w;std::map<Key,int> original;
    for(int i=0;i<n;++i) {
      double x,y,z,q2;ins>>x>>y>>z>>q2;
      if(!ins)throw std::runtime_error("truncated site input");
      Point p(x,y,z);original[coordinates(p)]=i;
      w.emplace_back(p,q2/t);
    }
    Skin skin(w.begin(),w.end(),t,false);
    std::ofstream out(argv[5]);out<<std::setprecision(17);
    MixedComplex::Cell_handle ch;
    if(std::string(argv[1])=="mesh") {
      Poly mesh;CGAL::mesh_skin_surface_3(skin,mesh);
      int level=std::stoi(argv[3]);
      if(level>0)CGAL::subdivide_skin_surface_mesh_3(skin,mesh,level);
      if(!mesh.is_closed()||!mesh.is_pure_triangle())throw std::runtime_error("mesh must be closed and triangular");
      out<<mesh.size_of_vertices()<<' '<<mesh.size_of_facets()<<'\n';
      std::map<const void*,int> labels;int index=0;
      for(auto v=mesh.vertices_begin();v!=mesh.vertices_end();++v) {
        labels[&*v]=index++;ch=v->halfedge()->facet()->tmc_ch;
        write_point(skin,v->point(),original,out,ch);
      }
      for(auto f=mesh.facets_begin();f!=mesh.facets_end();++f) {
        auto first=f->facet_begin(), h=first;
        do {out<<labels.at(&*h->vertex())<<' ';++h;} while(h!=first);
        out<<'\n';
      }
    } else if(std::string(argv[1])=="project") {
      std::ifstream ins2(argv[4]);int count;ins2>>count;
      if(!ins2||count<1)throw std::runtime_error("missing material points");
      out<<count<<" 0\n";
      for(int i=0;i<count;++i) {
        double x,y,z;ins2>>x>>y>>z;
        if(!ins2)throw std::runtime_error("truncated material points");
        write_point(skin,Point(x,y,z),original,out,ch);
      }
    } else throw std::runtime_error("unknown mesh operation");
    if(!out)throw std::runtime_error("could not write the extracted geometry");
    std::cerr<<"CGAL "<<CGAL_VERSION_STR<<" completed\n";
    return 0;
  } catch(const std::exception& e) { std::cerr<<e.what()<<'\n';return 1; }
}
