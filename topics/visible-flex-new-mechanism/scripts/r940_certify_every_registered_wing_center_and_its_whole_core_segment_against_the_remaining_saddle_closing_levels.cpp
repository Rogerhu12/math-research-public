// The new explicit free family is priced against the complete original obstacles.
#ifdef REGISTER_EXACT_WING
#define main previous_cones_main
#include "cone.cpp"
#undef main
bool safe(const Bank&bank,int i,const Query&q,I ep){
 const auto&node=bank.n[i];auto f=foot(q,node.c);if(prod(f.first,f.first)>W(B+node.rad+ep+2)*(B+node.rad+ep+2))return true;
 if(node.left>=0)return safe(bank,node.left,q,ep)&&safe(bank,node.right,q,ep);
 for(int j=node.begin;j<node.end;j++){auto&b=bank.s[j];V w=foot(q,b.b).first;if(prod(w,w)<W(B+b.e+ep+2)*(B+b.e+ep+2))return false;}return true;
}
int main(int argc,char**argv){
 if(argc!=5)return 1;std::ifstream hard(argv[1]),fm(argv[2]),wing(argv[3]);std::ofstream dest(argv[4]);int n,nb=0;hard>>n;if(n!=22165)throw std::runtime_error("wrong obstacle enclosure");
 Bank rest;for(int j=0;j<n;j++){Site b;hard>>b.b[0]>>b.b[1]>>b.b[2]>>b.e;b.b=minusv(b.b,O);if(j<20133||j>=21649)rest.s.push_back(b);}
 // Original chart order: 20117 wide, 16 narrow, 16 flat, 1500 fillet, 4 first-sphere, 512 arc.
 if(!hard||rest.s.size()!=20649)throw std::runtime_error("wrong chart selection");rest.build(0,rest.s.size());std::vector<Site>mer;Site a;
 while(fm>>a.b[0]>>a.b[1]>>a.b[2]>>a.e){a.b=minusv(a.b,O);mer.push_back(a);}if(mer.size()!=1024)throw std::runtime_error("incomplete whole meridian");
 int ih,it,count=0,outlens=0,unround=0,other=0;V p;I e;int minh=1000,maxh=0,mina=1000,maxa=0;
 while(wing>>ih>>it>>p[0]>>p[1]>>p[2]>>e){++count;V w=minusv(p,O),mp=minusv(p,M);if(norm(mp)+e>L){++outlens;continue;}I l2=prod(w,w),l=rootlo(l2);Query q{w,l2,l,l,e};if(!safe(rest,0,q,e)){++other;continue;}
  bool ok=true;for(auto&b:mer){V d=minusv(b.b,w);I er=b.e+e;
   // Exact p on the toroidal side is already known to have endpoint distance
   // >=B from every point of the circular meridian. Only the rest of [O,p] is at issue.
   if(W(prod(d,w))>=W(norm(d))*e+W(er)*(norm(w)+e))continue;
   V u=foot(q,b.b).first;if(prod(u,u)<W(B+er+2)*(B+er+2)){ok=false;break;}}
  if(!ok){++unround;continue;}
  dest<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<e<<"\n";nb++;minh=std::min(minh,ih);maxh=std::max(maxh,ih);mina=std::min(mina,it);maxa=std::max(maxa,it);
 }
 std::cout<<"actual_free_toroidal_anchors "<<nb<<" fully_checked "<<count<<" fail_lens "<<outlens<<" other_material_undecided "<<other<<" true_meridian_undecided "<<unround<<" parameter_extrema "<<minh<<" "<<maxh<<" "<<mina<<" "<<maxa<<std::endl;
}
#else
#include "directed_library.cpp"
#include <map>
#include <set>
using W=__int128_t;
struct Anchor{V p;int err;};
struct RealWings:Detail{
 std::map<int,KD> exact;long long parents=0,vist=0,sol=0,uniq=0,passed=0,lost=0,cands=0,byWing=0;I low=100000,high=0;int printed=0;
 void adds(const char*file){std::ifstream f(file);std::array<I,3>p;I e;std::array<I,3>O={800000,-19650000,5250000},M={-672071,-15809357,13798040};int cnt=0;
  while(f>>p[0]>>p[1]>>p[2]>>e){++cnt;if(e<0||e>20000)throw std::runtime_error("unexpected source uncertainty");
   for(int j=0;j<=20;j++){V a{};for(int k=0;k<3;k++){I q=(20-j)*O[k]+j*p[k]-20*M[k];a[k]=q>=0?(q+1000)/2000:-((-q+1000)/2000);}
    int err=1+(j*e+1999)/2000;int bucket=err<=2?2:err<=8?8:err<=32?32:err<=64?64:256;if(err>bucket)throw std::runtime_error("uncovered error");exact[bucket].points.push_back(a);}}
  if(!f.eof()||!cnt)throw std::runtime_error("empty real anchors");}
 void init(){for(auto&item:exact){auto&kd=item.second;std::sort(kd.points.begin(),kd.points.end());kd.points.erase(std::unique(kd.points.begin(),kd.points.end()),kd.points.end());kd.build(0,kd.points.size());std::cout<<"actual_segment_samples "<<item.first<<" "<<kd.points.size()<<std::endl;}}
 bool dominance(V y,int h,V p,const Anchor&a)const{V q=a.p;I one=0,yp=0;for(int i=0;i<3;i++){one+=std::abs(p[i]-q[i]);yp+=std::abs(y[i]-p[i])+h;}
  return dd(y,p)-dd(y,q)>2*h*one+50*yp+2*I(a.err)*(sqrtup(dd(y,q))+sqrtup(3*sq(h)))+sq(a.err);}
 void check(V y,int h,int depth,std::ofstream&out){
  ++vist;I ns=INT64_MAX;V anchor{};anchors.nearest(y,0,ns,anchor);safe.nearest(y,0,ns,anchor);std::vector<Anchor>at;std::set<std::pair<V,int>> seen;
  for(auto&item:exact){for(int k=-1;k<8;k++){V z=y;if(k>=0)for(int j=0;j<3;j++)z[j]+=((k>>j)&1)?h:-h;I best=INT64_MAX;V a{};item.second.nearest(z,0,best,a);if(seen.emplace(a,item.first).second)at.push_back({a,item.first});}}
  for(auto&a:at){if(maxd2(y,{a.p,a.p},h)<sq(minL-a.err)){++sol;return;}}
  std::vector<V>pot;collect(y,h,0,anchor,pot);cands+=pot.size();std::vector<V>keep;
  for(V p:pot){bool valid=true;for(auto&a:at)if(dominance(y,h,p,a)){valid=false;break;}if(!valid){++byWing;continue;}if(costs(y,h,p))keep.push_back(p);}
  if(keep.empty()){++uniq;return;}I rad=0,m=price(keep,y,h,rad);if(m>=2*R){++passed;return;}
  if(depth){int hh=h/2;if(hh*2!=h)throw std::runtime_error("noninteger split");for(int i=0;i<8;i++){V z=y;for(int j=0;j<3;j++)z[j]+=(i>>j&1)?hh:-hh;check(z,hh,depth-1,out);}return;}
  ++lost;low=std::min(low,m);high=std::max(high,rad);int a[]={y[0],y[1],y[2],h,int(m),int(rad),int(keep.size())};out.write((char*)a,28);
  if(printed<6&&m<95000){++printed;std::cout<<"real_wing_remaining "<<y[0]<<" "<<y[1]<<" "<<y[2]<<" projection "<<m<<" count "<<keep.size()<<std::endl;}
 }
};
int main(int argc,char**argv){
 if(argc!=12)return 1;RealWings v;v.read(argv[1]);v.addbank(argv[2]);v.addbank(argv[3]);v.buildexc();v.more.resize(v.raw.size());v.get(argv[4],argv[5]);v.get(argv[6],argv[7]);v.anchors.build(0,v.anchors.points.size());v.adds(argv[8]);v.adds(argv[9]);v.init();
 std::ifstream f(argv[10],std::ios::binary);std::ofstream out(argv[11],std::ios::binary);int a[7];while(f.read((char*)a,28)){if(a[3]!=150)throw std::runtime_error("wrong original physical cube");++v.parents;v.check({a[0],a[1],a[2]},150,1,out);}
 if(!f.eof()||!v.parents)throw std::runtime_error("incomplete retained catalog");
 std::cout<<"actual_toroidal_clearance "<<v.parents<<" visited "<<v.vist<<" directly_off_level "<<v.sol<<" no_multiple "<<v.uniq<<" clusters_paid "<<v.passed<<" initial_candidates "<<v.cands<<" removed_by_true_wing "<<v.byWing<<" remaining "<<v.lost<<" minprojection "<<v.low<<" largest_radius "<<v.high<<std::endl;
}
#endif
