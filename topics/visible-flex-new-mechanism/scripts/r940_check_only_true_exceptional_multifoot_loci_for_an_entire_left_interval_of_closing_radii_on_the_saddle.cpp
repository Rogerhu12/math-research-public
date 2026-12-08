// Complete level-set certification for the NEW body (Omega+B_.972) eroded by B_.482.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>
using I=long long;
using V=std::array<int,3>;
const int N=195,UNIT=100000,STEP=2000,SX=1000,L=97200,R=48200;
const std::array<int,9> margins={96400,95000,93000,90000,85000,80000,75000,70000,60000};
I sq(I x){return x*x;}
I dd(const V&a,const V&b){I n=0;for(int k=0;k<3;++k)n+=sq(a[k]-b[k]);return n;}
I sqrtup(I x){I a=std::sqrt(double(x));while(sq(a)<x)++a;while(a&&sq(a-1)>=x)--a;return a;}
int index(int i,int j,int k){return (i*N+j)*N+k;}
V aspoint(int i,int j,int k){return {(i-97)*STEP,(j-97)*STEP,(k-97)*STEP};}
struct Box{V lo,hi;};
I mind2(const V&y,const Box&z,int h){I r=0;for(int j=0;j<3;j++){int d=std::max({0,z.lo[j]-y[j]-h,y[j]-z.hi[j]-h});r+=sq(d);}return r;}
I maxd2(const V&y,const Box&z,int h){I r=0;for(int j=0;j<3;j++){I d=std::max(std::abs(y[j]-z.lo[j]),std::abs(y[j]-z.hi[j]))+h;r+=sq(d);}return r;}
struct Node{Box box;int a,b,left=-1,right=-1;};
struct KD{
 std::vector<V> points;std::vector<Node> nodes;
 int build(int a,int b){
  if(a>=b)throw std::runtime_error("empty node");Box z{points[a],points[a]};
  for(int i=a+1;i<b;i++)for(int j=0;j<3;j++){z.lo[j]=std::min(z.lo[j],points[i][j]);z.hi[j]=std::max(z.hi[j],points[i][j]);}
  int n=nodes.size();nodes.push_back({z,a,b});if(b-a<=12)return n;
  int k=0;for(int j=1;j<3;j++)if(z.hi[j]-z.lo[j]>z.hi[k]-z.lo[k])k=j;
  int m=(a+b)/2;std::nth_element(points.begin()+a,points.begin()+m,points.begin()+b,[k](V p,V q){return p[k]<q[k];});
  int l=build(a,m),r=build(m,b);nodes[n].left=l;nodes[n].right=r;return n;
 }
 void nearest(const V&y,int i,I&best,V&arg)const{
  const Node&n=nodes[i];if(mind2(y,n.box,0)>=best)return;
  if(n.left<0){for(int j=n.a;j<n.b;j++){I v=dd(y,points[j]);if(v<best){best=v;arg=points[j];}}return;}
  int a=n.left,b=n.right;if(mind2(y,nodes[a].box,0)>mind2(y,nodes[b].box,0))std::swap(a,b);
  nearest(y,a,best,arg);nearest(y,b,best,arg);
 }
};
struct Cover{
 KD safe,possible,boundary;int maxDepth;
 I counts[15]={},lowerNum[10]={};int bestGlobal=1000000;std::ofstream catalog;
 void read(const char*path){
  std::ifstream in(path,std::ios::binary);std::vector<unsigned char>m(N*N*N);in.read(reinterpret_cast<char*>(m.data()),m.size());
  if(in.gcount()!=I(m.size())||in.peek()!=std::char_traits<char>::eof())throw std::runtime_error("wrong cube source");
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){V idx{i,j,k},p=aspoint(i,j,k);auto val=m[index(i,j,k)];
   if(val!=0&&val!=1&&val!=3)throw std::runtime_error("invalid cell mask");
   if(val&2)safe.points.push_back(p);
   if(!(val&1))continue;
   possible.points.push_back(p);
   bool interior=true;for(int u=0;u<3&&interior;u++)for(int v:{-2,2}){V x=idx;x[u]+=v;if(x[u]<0||x[u]>=N||!(m[index(x[0],x[1],x[2])]&2)){interior=false;break;}}
   // The six true points at +/- .04 along each axis remove the entire
   // half-.01 candidate cube from the nearest locus at distance .972.
   if(!interior)boundary.points.push_back(p);
  }
  if(safe.points.size()!=1297196u||possible.points.size()!=1453517u)throw std::runtime_error("incomplete original core masks");
  safe.build(0,safe.points.size());possible.build(0,possible.points.size());boundary.build(0,boundary.points.size());
  std::cout<<"source_safe_possible_nearest_candidates "<<safe.points.size()<<" "<<possible.points.size()<<" "<<boundary.points.size()<<std::endl;
 }
 // For any y in the query cube with d_Omega(y)=L, every nearest x is in
 // one listed physical source cube. Safe points provide an additional
 // whole-cube upper distance to discard more possibilities.
 void range(const V&y,int h,int i,std::vector<V>&candidates)const{
  const Node&n=boundary.nodes[i];int pad=h+SX;
  if(mind2(y,n.box,pad)>sq(L)||maxd2(y,n.box,pad)<sq(L))return;
  if(n.left>=0){range(y,h,n.left,candidates);range(y,h,n.right,candidates);return;}
  for(int a=n.a;a<n.b;a++){const V&p=boundary.points[a];Box b{p,p};if(mind2(y,b,pad)<=sq(L)&&maxd2(y,b,pad)>=sq(L))candidates.push_back(p);}
 }
 static I ballprice(V c,const std::vector<V>&cand){I z=0;for(const V&p:cand){Box b{p,p};z=std::max(z,maxd2(c,b,SX));}return z;}
 int measure(const V&y,int h,const V&safe0,bool fine,I&rad){
  std::vector<V>cand;cand.reserve(1024);range(y,h,0,cand);
  if(cand.empty()){rad=0;return L;}
  Box a{cand[0],cand[0]};for(const V&p:cand)for(int j=0;j<3;j++){a.lo[j]=std::min(a.lo[j],p[j]);a.hi[j]=std::max(a.hi[j],p[j]);}
  V c{};for(int j=0;j<3;j++)c[j]=(a.lo[j]+a.hi[j])/2;
  I best=ballprice(c,cand);
  if(fine&&best>sq(L)-sq(margins[0])){V walk=c;for(int it=0;it<9;it++){
    I score=-1;V far{};for(const V&p:cand){Box b{p,p};I d=maxd2(walk,b,SX);if(d>score){score=d;far=p;}}
    best=std::min(best,score);for(int j=0;j<3;j++)walk[j]+=(far[j]-walk[j])/(it+3);
   }}
  rad=sqrtup(best);int price=sq(L)>best?std::max<I>(0,sqrtup(sq(L)-best)-1):0;
  // A fixed inward direction provides a second exact bound for every
  // allowed y. The extreme of a linear functional on a box is explicit.
  V v{};I norm=0,one=0;for(int j=0;j<3;j++){v[j]=safe0[j]-y[j];norm+=sq(v[j]);one+=std::abs(v[j]);}
  if(norm){I low=INT64_MAX;for(auto p:cand){I d=0;for(int j=0;j<3;j++)d+=I(v[j])*(p[j]-y[j]);low=std::min(low,d);}
   low-=one*(h+SX);if(low>0)price=std::max<I>(price,low/sqrtup(norm));}
  return price;
 }
 void visit(V y,int h,int depth){
  ++counts[0];I dh=sqrtup(3*sq(h));I ns=INT64_MAX,np=INT64_MAX;V a{},b{};
  // Entire level is contained in the known lens plus the outer radius.
  if(mind2({0,0,0},{y,y},h)>sq(192000+L)){++counts[1];return;}
  safe.nearest(y,0,ns,a);if(dh<L&&ns<sq(L-dh)){++counts[2];return;}
  possible.nearest(y,0,np,b);I extra=dh+sqrtup(3*sq(SX));if(np>sq(L+extra)){++counts[3];return;}
  // A surrounding lens halfspace controls the whole nearest set when
  // the query cube is sufficiently far from M (the coordinate origin).
  I support=std::max<I>(0,sqrtup(dd(y,{0,0,0}))-1-dh-192000);
  if(support>=margins[0]){++counts[4];++lowerNum[0];return;}
  I rad=0;int price=0;
  // Search the exact source cells only once the world query is localized.
  if(h<=1200){price=std::max<I>(support,measure(y,h,a,depth==maxDepth,rad));}
  if(price>=margins[0]){++counts[5];++lowerNum[0];return;}
  if(depth<maxDepth){if(h%2)throw std::runtime_error("inexact octree split");int nh=h/2;++counts[6];for(int i=0;i<8;i++){V v=y;for(int j=0;j<3;j++)v[j]+=(i>>j&1)?nh:-nh;visit(v,nh,depth+1);}return;}
  ++counts[7];bestGlobal=std::min(bestGlobal,price);int k=1;while(k<9&&price<margins[k])k++;++lowerNum[k];
  int rec[]={y[0],y[1],y[2],h,price,int(rad)};catalog.write((char*)rec,sizeof(rec));
 }
};

#include <unordered_map>
struct Support{int id;short m;};
uint64_t key(V p){return (uint64_t(p[0]+400000)<<40)|(uint64_t(p[1]+400000)<<20)|uint64_t(p[2]+400000);}
struct Left:Cover{
 std::vector<V> dirs;std::vector<int> l1;
 std::vector<std::vector<short>> raw;
 std::vector<std::vector<Support>> cuts,ncuts;
 std::unordered_map<uint64_t,int> ids;
 KD exc;int minL=97199;long long visits=0,noc=0,oldproof=0,lvl=0,dirproof=0,und=0,allCand=0,omit=0;
 I global=100000,most=0;int maxchild;
 void addbank(const char*name){
  std::ifstream b(name,std::ios::binary);int n;b.read((char*)&n,4);if(!b||n<50||n>1000)throw std::runtime_error("corrupt cone header");
  bool first=dirs.empty();for(int j=0;j<n;j++){V w{};b.read((char*)w.data(),12);if(first){dirs.push_back(w);l1.push_back(std::abs(w[0])+std::abs(w[1])+std::abs(w[2]));}else if(w!=dirs[j])throw std::runtime_error("different cone ordering");}
  V p;while(b.read((char*)p.data(),12)){std::vector<short> a(n);b.read((char*)a.data(),2*n);if(!b)throw std::runtime_error("incomplete physical cone");auto [it,ok]=ids.emplace(key(p),raw.size());if(!ok)throw std::runtime_error("duplicate physical point");exc.points.push_back(p);raw.push_back(a);}
  if(!b.eof())throw std::runtime_error("truncated physical cone array");
 }
 void buildexc(){
  if(raw.size()!=47141)throw std::runtime_error("wrong exceptional cover");exc.build(0,exc.points.size());ncuts.resize(exc.nodes.size());cuts.resize(raw.size());std::vector<I> normv(dirs.size());
  for(size_t j=0;j<dirs.size();j++)normv[j]=sqrtup(dd(dirs[j],{0,0,0}));
  auto sortlist=[&](std::vector<Support>&lst){std::sort(lst.begin(),lst.end(),[&](auto a,auto b){return I(a.m)*normv[b.id]>I(b.m)*normv[a.id];});};
  for(size_t i=0;i<raw.size();i++){for(size_t j=0;j<dirs.size();j++)if(raw[i][j]>0)cuts[i].push_back({int(j),raw[i][j]});sortlist(cuts[i]);}
  for(size_t k=0;k<exc.nodes.size();k++){const auto&node=exc.nodes[k];std::vector<short> minv(dirs.size(),30000);
   for(int i=node.a;i<node.b;i++){const auto&value=raw[ids.at(key(exc.points[i]))];for(size_t j=0;j<dirs.size();j++)minv[j]=std::min(minv[j],value[j]);}
   for(size_t j=0;j<dirs.size();j++)if(minv[j]>0)ncuts[k].push_back({int(j),minv[j]});sortlist(ncuts[k]);if(ncuts[k].size()>14)ncuts[k].resize(14);
  }
 }
 bool outside(V y,int h,Box b,const std::vector<Support>&v)const{
  for(auto a:v){V w=dirs[a.id];I upper=I(h+25)*l1[a.id];for(int j=0;j<3;j++)upper+=I(w[j])*(y[j]-(w[j]>0?b.lo[j]:b.hi[j]));
   if(upper<I(minL)*a.m)return true;}return false;
 }
 void collect(V y,int h,int i,V q,std::vector<V>&out)const{
  const auto&n=exc.nodes[i];if(mind2(y,n.box,h+25)>sq(L)||maxd2(y,n.box,h+25)<sq(minL)||outside(y,h,n.box,ncuts[i]))return;
  if(n.left>=0){collect(y,h,n.left,q,out);collect(y,h,n.right,q,out);return;}
  I yq=dd(y,q);for(int j=n.a;j<n.b;j++){V p=exc.points[j];Box b{p,p};
   if(mind2(y,b,h+25)>sq(L)||maxd2(y,b,h+25)<sq(minL))continue;
   I lq=0,yp=0;for(int d=0;d<3;d++){lq+=std::abs(p[d]-q[d]);yp+=std::abs(y[d]-p[d])+h;}
   if(dd(y,p)-yq>2*h*lq+50*yp)continue;
   if(!outside(y,h,b,cuts[ids.at(key(p))]))out.push_back(p);
  }
 }
 I price(std::vector<V>&pts,V y,int h,I&radius){
  if(pts.empty()){radius=0;return L;}
  Box b{pts[0],pts[0]};for(V p:pts)for(int j=0;j<3;j++){b.lo[j]=std::min(b.lo[j],p[j]);b.hi[j]=std::max(b.hi[j],p[j]);}
  V c{};for(int j=0;j<3;j++)c[j]=(b.lo[j]+b.hi[j])/2;
  I best=INT64_MAX,mproj=0;
  for(int it=0;it<8;it++){
   I var=0,lo=INT64_MAX,w1=0;V far{},w{};for(int j=0;j<3;j++){w[j]=c[j]-y[j];w1+=std::abs(w[j]);}
   for(V p:pts){I d=maxd2(c,{p,p},25);if(d>var){var=d;far=p;}I v=0;for(int j=0;j<3;j++)v+=I(w[j])*(p[j]-y[j]);lo=std::min(lo,v);}
   best=std::min(best,var);I wn=sqrtup(dd(w,{0,0,0}));if(wn&&lo>(h+25)*w1)mproj=std::max(mproj,(lo-(h+25)*w1)/wn);
   if(best<=sq(minL)-sq(2*R)||mproj>=2*R)break;
   for(int j=0;j<3;j++)c[j]+=(far[j]-c[j])/(it+3);
  }
  radius=sqrtup(best);return std::max<I>(mproj,best<sq(minL)?sqrtup(sq(minL)-best)-1:0);
 }
 void full(V y,int h,int dep,std::ofstream&cat){
  visits++;const Box&ex=exc.nodes[0].box;
  if(mind2(y,ex,h+25)>sq(L)||maxd2(y,ex,h+25)<sq(minL)||outside(y,h,ex,ncuts[0])){noc++;return;}
  if(mind2({0,0,0},{y,y},h)>sq(192000+L)){lvl++;return;}
  I dh=sqrtup(3*sq(h)),ns=INT64_MAX,dp=INT64_MAX;V q{},a{};safe.nearest(y,0,ns,q);
  if(minL>dh&&ns<sq(minL-dh)){lvl++;return;}
  possible.nearest(y,0,dp,a);if(dp>sq(L+dh+sqrtup(3*sq(SX)))){lvl++;return;}
  I m=0,rad=0;std::vector<V>pts;if(h<=2400){
    collect(y,h,0,q,pts);allCand+=pts.size();
    if(pts.empty()){noc++;return;}m=price(pts,y,h,rad);if(m>=2*R){dirproof++;return;}
  }
  if(dep<maxchild){int nh=h/2;if(2*nh!=h)throw std::runtime_error("nonbinary physical cell");
   for(int k=0;k<8;k++){V p=y;for(int j=0;j<3;j++)p[j]+=(k>>j&1)?nh:-nh;full(p,nh,dep+1,cat);}return;}
  ++und;global=std::min(global,m);most=std::max(most,rad);int rec[]={y[0],y[1],y[2],h,int(m),int(rad),int(pts.size())};cat.write((char*)rec,sizeof(rec));
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;Left v;v.read(argv[1]);v.addbank(argv[2]);v.addbank(argv[3]);v.buildexc();int oct=std::stoi(argv[4]);v.maxchild=std::stoi(argv[5]);int h=153600;V c{};for(int j=0;j<3;j++)c[j]=(oct>>j&1)?h:-h;
 std::ofstream f(argv[6],std::ios::binary);v.full(c,h,0,f);std::cout<<"left_critical_only "<<oct<<" reached_level_min "<<v.minL<<" direct_foot_boxes "<<v.raw.size()<<" visited "<<v.visits<<" no_or_unique_or_prepaid "<<v.noc<<" exterior_or_interior "<<v.lvl<<" passed_cluster "<<v.dirproof<<" unproved "<<v.und<<" minimum_projection "<<v.global<<" largest_core_cluster_bound "<<v.most<<" cumulative_candidates "<<v.allCand<<std::endl;
}
