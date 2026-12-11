// Validate the submitted binary64 PLY coordinates themselves, using CGAL's filtered exact predicates.
#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Surface_mesh.h>
#include <CGAL/boost/graph/helpers.h>
#include <CGAL/Polygon_mesh_processing/self_intersections.h>
#include <CGAL/Polygon_mesh_processing/orientation.h>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
int main(int argc,char** argv) {
  if(argc!=2)return 1;
  const std::uint16_t endian=1;
  if(*reinterpret_cast<const unsigned char*>(&endian)!=1)return 2;
  using K=CGAL::Exact_predicates_inexact_constructions_kernel;
  using Mesh=CGAL::Surface_mesh<K::Point_3>;
  namespace PMP=CGAL::Polygon_mesh_processing;
  std::ifstream in(argv[1],std::ios::binary);
  std::string line;std::size_t nv=0,nf=0;
  while(std::getline(in,line)&&line!="end_header"){
    if(line.compare(0,15,"element vertex ")==0)nv=std::stoul(line.substr(15));
    if(line.compare(0,13,"element face ")==0)nf=std::stoul(line.substr(13));
  }
  if(nv==0||nf==0||!in.good())return 3;
  Mesh mesh;std::vector<Mesh::Vertex_index> vertices;
  for(std::size_t i=0;i<nv;++i){
    double p[3];in.read(reinterpret_cast<char*>(p),sizeof(p));
    vertices.push_back(mesh.add_vertex(K::Point_3(p[0],p[1],p[2])));
  }
  for(std::size_t i=0;i<nf;++i){
    std::uint8_t n;std::uint32_t ids[3];
    in.read(reinterpret_cast<char*>(&n),1);in.read(reinterpret_cast<char*>(ids),sizeof(ids));
    if(n!=3||ids[0]>=nv||ids[1]>=nv||ids[2]>=nv)return 4;
    auto f=mesh.add_face(vertices[ids[0]],vertices[ids[1]],vertices[ids[2]]);
    if(f==Mesh::null_face())return 5;
  }
  if(!in||in.peek()!=std::char_traits<char>::eof()||!CGAL::is_closed(mesh)||!CGAL::is_triangle_mesh(mesh))return 6;
  if(PMP::does_self_intersect(mesh))return 7;
  if(!PMP::is_outward_oriented(mesh))return 8;
  std::cout<<"{\"closed\":true,\"triangular\":true,\"outward\":true,\"self_intersection\":false}\n";
}
