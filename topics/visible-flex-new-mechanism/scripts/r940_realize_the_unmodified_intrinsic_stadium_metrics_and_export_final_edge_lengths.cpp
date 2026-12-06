#include "geometrycentral/surface/embed_convex.h"
#include "geometrycentral/surface/common_subdivision.h"
#include <fstream>
#include <cmath>
#include <algorithm>
#include <limits>
#include <iomanip>
#include <iostream>
#include <map>
#include <string>
using namespace geometrycentral;
using namespace geometrycentral::surface;
using namespace std;

int main(int argc, char** argv) {
  if(argc!=3) return 2;
  ifstream in(argv[1]);
  size_t nv,nf,ne;
  in>>nv>>nf>>ne;
  vector<vector<size_t>> polys(nf,vector<size_t>(3));
  for(auto& tri: polys) for(auto& v:tri) in>>v;
  map<pair<size_t,size_t>,double> lengths;
  for(size_t i=0;i<ne;++i) {
    size_t a,b;double len;in>>a>>b>>len;
    lengths[{min(a,b),max(a,b)}]=len;
  }
  if(!in) return 3;
  ManifoldSurfaceMesh mesh(polys);
  EdgeData<double> len(mesh);
  for(Edge e:mesh.edges()) {
    auto he=e.halfedge();
    size_t a=he.vertex().getIndex(), b=he.twin().vertex().getIndex();
    len[e]=lengths.at({min(a,b),max(a,b)});
  }
  EmbedConvexOptions op;
  op.embeddingTolerance=2e-9;op.newtonTolerance=2e-10;
  op.edgeConvexityTolerance=1e-8;op.metricConvexityTolerance=1e-9;
  op.maxSteps=120;op.maxNewtonIterations=64;op.maxLineSearchSteps=50;
  op.maxNewtonLineSearchSteps=48;op.verbose=false;
  ConvexEmbedder embedder(mesh,len,op);
  ofstream status(string(argv[2])+".status");
  status<<setprecision(18);
  auto& im=*embedder.currentMesh;
  double lengthError=0., oldAddition=0., mean=0.;
  for(Edge e:mesh.edges()) mean+=len[e]/mesh.nEdges();
  for(Halfedge h:mesh.interiorHalfedges()) oldAddition=max(oldAddition,
     len[h.next().next().edge()]-len[h.edge()]-len[h.next().edge()]+mean*1e-5);
  for(Edge e:im.edges()){
    auto h=e.halfedge();size_t a=h.vertex().getIndex(),b=h.twin().vertex().getIndex();
    lengthError=max(lengthError,abs(embedder.intrinsicTriangulation->edgeLengths[e]-lengths.at({min(a,b),max(a,b)})));
  }
  status<<"original_default_would_add "<<oldAddition<<" actual_delta "<<lengthError<<endl;
  if(lengthError>0.) return 7;
  ofstream original(string(argv[2])+".initial-order");
  for(Face f:mesh.faces()){
    auto h=f.halfedge();original<<f.getIndex()<<" "<<h.vertex().getIndex()<<" "<<h.next().vertex().getIndex()<<" "<<h.next().next().vertex().getIndex()<<"\n";
  }
  bool initialized=embedder.init();
  status<<"initialized "<<initialized<<endl;
  if(!initialized) return 0;
  bool converged=embedder.embed();
  status<<"converged "<<converged<<endl;
  embedder.refreshVertexCoordinates();
  ofstream out(string(argv[2])+".mesh");
  auto& mm=*embedder.currentMesh;
  out<<setprecision(17)<<mm.nVertices()<<" "<<mm.nFaces()<<"\n";
  for(Vertex v:mm.vertices()) {
    Vector3 p=embedder.embedding[v];out<<v.getIndex()<<" "<<p.x<<" "<<p.y<<" "<<p.z<<"\n";
  }
  for(Face f:mm.faces()) {
    auto he=f.halfedge();
    out<<he.vertex().getIndex()<<" "<<he.next().vertex().getIndex()<<" "<<he.next().next().vertex().getIndex()<<"\n";
  }
  out.close();
  ofstream ev(string(argv[2])+".final-edges");ev<<setprecision(17);
  for(Edge e:mm.edges()){
    auto h=e.halfedge();auto a=h.vertex();auto b=h.twin().vertex();
    ev<<a.getIndex()<<" "<<b.getIndex()<<" "<<embedder.intrinsicTriangulation->edgeLengths[e]<<"\n";
  }
  // The initial Delaunay flips are tracked by the same intrinsic triangulation
  // as all later convex flips. This is essential to keep original material labels.
  try {
    auto& cs=embedder.intrinsicTriangulation->getCommonSubdivision();
    cs.constructMesh();
    auto xyz=cs.interpolateAcrossB(embedder.embedding);
    ofstream overlay(string(argv[2])+".overlay");
    overlay<<setprecision(17)<<cs.mesh->nVertices()<<" "<<cs.mesh->nFaces()<<"\n";
    for(Vertex v:cs.mesh->vertices()) {
      auto p=xyz[v];auto sp=cs.sourcePoints[v]->posA.inSomeFace();
      overlay<<v.getIndex()<<" "<<p.x<<" "<<p.y<<" "<<p.z<<" "<<sp.face.getIndex()<<" "
             <<sp.faceCoords.x<<" "<<sp.faceCoords.y<<" "<<sp.faceCoords.z<<"\n";
    }
    for(Face f:cs.mesh->faces()){
      auto he=f.halfedge();
      overlay<<he.vertex().getIndex()<<" "<<he.next().vertex().getIndex()<<" "<<he.next().next().vertex().getIndex()<<" "
             <<cs.sourceFaceA[f].getIndex()<<" "<<cs.sourceFaceB[f].getIndex()<<"\n";
    }
    status<<"overlay "<<cs.mesh->nFaces()<<endl;
  } catch(const exception& e) {status<<"overlay_error "<<e.what()<<endl;}
  return 0;
}
