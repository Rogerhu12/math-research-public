// CGAL 5.6 mixed quadratic signs and bracketed edge intersections for a
// conforming Cartesian extraction of the same weighted skin.
#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Skin_surface_3.h>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

using K=CGAL::Exact_predicates_inexact_constructions_kernel;
using Skin=CGAL::Skin_surface_3<CGAL::Skin_surface_traits_3<K>>;
using TMC=std::remove_reference_t<decltype(std::declval<Skin&>().triangulated_mixed_complex())>;
using Point=Skin::Bare_point;
using XYZ=std::array<double,3>;

int main(int argc,char** argv) {
  if(argc!=5)return 2;
  try {
    std::ifstream sites(argv[2]),query(argv[3]);std::ofstream out(argv[4]);
    int count=0;double t=0.;sites>>count>>t;
    if(!sites||count<4||t<=0.||t>=1.)throw std::runtime_error("invalid weighted sites");
    std::vector<Skin::Weighted_point> weights;
    for(int i=0;i<count;++i) {
      double x,y,z,q;sites>>x>>y>>z>>q;
      if(!sites||q<=0.)throw std::runtime_error("invalid size");
      weights.emplace_back(Point(x,y,z),q/t);
    }
    Skin skin(weights.begin(),weights.end(),t,false);
    auto& mixed=skin.triangulated_mixed_complex();TMC::Cell_handle hint;
    int exterior=0;
    auto value=[&](const XYZ& a) {
      auto ch=mixed.locate(TMC::Point(a[0],a[1],a[2]),hint);
      if(mixed.is_infinite(ch)){++exterior;return 1.;}
      hint=ch;
      return double(ch->info().second->value(Point(a[0],a[1],a[2])));
    };
    std::string mode(argv[1]);int n=0;query>>n;out<<std::setprecision(17);
    if(!query||n<1||(mode!="field"&&mode!="edges"))throw std::runtime_error("invalid evaluation request");
    for(int i=0;i<n;++i) {
      XYZ x;query>>x[0]>>x[1]>>x[2];
      if(!query)throw std::runtime_error("truncated point");
      double fx=value(x);
      if(mode=="field"){out<<fx<<'\n';continue;}
      XYZ y;query>>y[0]>>y[1]>>y[2];double fy=value(y);
      if(!query||((fx<0)==(fy<0)))throw std::runtime_error("edge no longer brackets the actual level");
      if(fx>=0.){std::swap(x,y);std::swap(fx,fy);}
      XYZ mid;double fm=0.;
      for(int j=0;j<40;++j) {
        for(int k=0;k<3;++k)mid[k]=.5*(x[k]+y[k]);
        fm=value(mid);
        if(fm<0.)x=mid;else y=mid;
      }
      for(int k=0;k<3;++k)mid[k]=.5*(x[k]+y[k]);
      out<<mid[0]<<' '<<mid[1]<<' '<<mid[2]<<' '<<value(mid)<<'\n';
    }
    std::cerr<<"Cartesian queries "<<mode<<" "<<n<<" exterior "<<exterior<<"\n";
    return 0;
  } catch(const std::exception& err){std::cerr<<err.what()<<"\n";return 1;}
}
