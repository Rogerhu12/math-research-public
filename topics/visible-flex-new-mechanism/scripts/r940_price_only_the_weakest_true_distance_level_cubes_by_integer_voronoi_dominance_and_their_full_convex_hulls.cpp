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
 // Intersect the possible physical foot boxes with the Voronoi dominance
 // inequalities of true safe core points taken at the eight corners of Y.
 int sharpen(const V&y,int h,V&bestAxis,int&nc,int&post,int&full,int old){
  I ns=INT64_MAX;V nearest{};safe.nearest(y,0,ns,nearest);
  I dh=sqrtup(3*sq(h));if(dh<L&&ns<sq(L-dh)){full=1;return L;}
  std::vector<V> anchors={nearest};
  for(int b=0;b<8;b++){V v=y,w{};for(int j=0;j<3;j++)v[j]+=(b>>j&1)?h:-h;I k=INT64_MAX;safe.nearest(v,0,k,w);if(std::find(anchors.begin(),anchors.end(),w)==anchors.end())anchors.push_back(w);}
  std::vector<V> cand;range(y,h,0,cand);nc=cand.size();
  std::vector<V> cut;cut.reserve(nc);
  for(auto p:cand){
   I yp=dd(y,p),ax=0;for(int j=0;j<3;j++)ax+=std::abs(y[j]-p[j])+h;
   bool ok=true;for(auto q:anchors){I qp=0;for(int j=0;j<3;j++)qp+=std::abs(q[j]-p[j]);
    if(yp-dd(y,q)>2*h*qp+2*SX*ax){ok=false;break;}}
   if(ok)cut.push_back(p);
  }
  post=cut.size();if(cut.empty()){full=2;return L;}
  // Primal iterate suggests a vector. Only the independent exact lower
  // support over every feasible cube accepts a direction.
  int best=old;
  auto test=[&](V w){I ell=dd(w,{0,0,0});if(!ell)return;
    I lin=INT64_MAX,one=0;for(int j=0;j<3;j++)one+=std::abs(w[j]);
    for(auto a:cut){I q=0;for(int j=0;j<3;j++)q+=I(w[j])*(a[j]-y[j]);lin=std::min(lin,q);}
    lin-=(h+SX)*one;if(lin>0){int lb=lin/sqrtup(ell);if(lb>best){best=lb;bestAxis=w;}}
  };
  V nominal{};for(int j=0;j<3;j++)nominal[j]=nearest[j]-y[j];test(nominal);
  // Star optimality for every true foot, with exact O-M in 1e-7 units.
  V om7={1472071,-3840643,-8548040}; // O-M
  V oy7{};for(int j=0;j<3;j++)oy7[j]=om7[j]-100*y[j];
  I far=sqrtup(dd(oy7,{0,0,0}))+100*dh;
  if(far){int lb=100*sq(L)/far;if(lb>best){best=lb;bestAxis=oy7;}}
  std::array<double,3> c{},n{};for(int j=0;j<3;j++)c[j]=nearest[j]-y[j];
  for(int i=0;i<21;i++){
   V ww{};for(int j=0;j<3;j++)ww[j]=std::lround(c[j]);test(ww);if(best>=margins[0])break;
   double low=1e100;V cur{};for(auto a:cut){double d=0;for(int j=0;j<3;j++)d+=c[j]*(a[j]-y[j]);if(d<low){low=d;cur=a;}}
   double q0=0,qq=0;for(int j=0;j<3;j++){n[j]=cur[j]-y[j]-c[j];q0-=n[j]*c[j];qq+=n[j]*n[j];}
   if(qq<.001||q0<1.e-8)break;double t=std::clamp(q0/qq,0.,1.);for(int j=0;j<3;j++)c[j]+=t*n[j];
  }
  // An exact ball around the retained candidates also gives an inward
  // bound by the variance identity for equal-distance true feet.
  Box box{cut[0],cut[0]};for(auto a:cut)for(int j=0;j<3;j++){box.lo[j]=std::min(box.lo[j],a[j]);box.hi[j]=std::max(box.hi[j],a[j]);}
  V mid{};for(int j=0;j<3;j++)mid[j]=(box.lo[j]+box.hi[j])/2;
  I rb=ballprice(mid,cut);if(rb<sq(L))best=std::max<I>(best,sqrtup(sq(L)-rb)-1);
  return best;
 }

};

int main(int argc,char**argv){
 if(argc!=5)return 2;Cover c;c.read(argv[1]);std::ifstream in(argv[2],std::ios::binary);if(!in)throw std::runtime_error("missing prior lower catalog");std::ofstream out(argv[3],std::ios::binary);
 int geom=std::stoi(argv[4]),cnt=0,input=0,already=0,exam=0,excluded=0,oldmin=INT32_MAX,newmin=INT32_MAX,keptmin=INT32_MAX,classified[10]={},record[6],example[7]={};
 while(in.read((char*)record,sizeof(record))){
  ++input;int old=record[4];if(old>=75000){keptmin=std::min(keptmin,old);++already;continue;}++cnt;oldmin=std::min(oldmin,old);V parent={record[0],record[1],record[2]};int hh=record[3]/2;if(hh*2!=record[3])throw std::runtime_error("partial split");
  for(int bits=0;bits<8;bits++){V y=parent;for(int j=0;j<3;j++)y[j]+=(bits>>j&1)?hh:-hh;
    V axis{};int nc=0,post=0,full=0;int b=c.sharpen(y,hh,axis,nc,post,full,old);++exam;if(full){++excluded;continue;}
    int kk=0;while(kk<9&&b<margins[kk])kk++;classified[kk]++;
    int line[]={y[0],y[1],y[2],hh,b,nc,post};out.write((char*)line,sizeof(line));
    if(b<newmin){newmin=b;std::copy(line,line+7,example);}
  }
 }
 if(!in.eof())throw std::runtime_error("partial six-int catalog");std::cout<<"held_gamma_octant "<<geom<<" input "<<input<<" kept_above_75 "<<already<<" low_parents "<<cnt<<" new_children "<<exam<<" excluded "<<excluded<<" old_low "<<oldmin<<" new_low "<<newmin<<" worst_point";for(int v:example)std::cout<<" "<<v;std::cout<<" certified_global "<<std::min(keptmin,newmin)<<" bins";for(int v:classified)std::cout<<" "<<v;std::cout<<std::endl;
}
