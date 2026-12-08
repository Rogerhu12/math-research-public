// One-source construction and replay of pointwise dual cone certificates.
#ifdef RECORD_MATERIAL_NORMALS
#define main original_cone_main
#include "cone.cpp"
#undef main
#include <set>
int main(int argc,char**argv){
 if(argc!=6)return 1;Solver f;std::ifstream a(argv[1]),fr(argv[2]),prior(argv[3],std::ios::binary);int oct=std::stoi(argv[5]);
 std::string line;while(std::getline(a,line)){std::istringstream is(line);Site s;int reg,inner;if(!(is>>s.b[0]>>s.b[1]>>s.b[2]>>s.e>>s.tangent[0]>>s.tangent[1]>>s.tangent[2]>>s.et>>s.edge>>reg>>s.ll>>s.hh>>s.inward[0]>>s.inward[1]>>s.inward[2]>>s.ei>>inner))throw std::runtime_error("bad source");s.regular=reg;s.hasInward=inner;s.b=minusv(s.b,O);f.edge.s.push_back(s);}
 for(auto&z:f.mer){if(!(fr>>z.a[0]>>z.a[1]>>z.a[2]>>z.ae>>z.er[0]>>z.er[1]>>z.er[2]>>z.ee>>z.ea[0]>>z.ea[1]>>z.ea[2]>>z.te))throw std::runtime_error("missing frame");z.a=minusv(z.a,O);}
 if(f.edge.s.empty())throw std::runtime_error("absent real edge bank");f.edge.build(0,f.edge.s.size());

 std::ofstream out(argv[4],std::ios::binary);V p;I h;int level;unsigned mask;int count=0;long long total=0;constexpr int D=16000;
 while(prior.read((char*)p.data(),24)){prior.read((char*)&h,8);prior.read((char*)&level,4);prior.read((char*)&mask,4);if(!prior||h!=2500)throw std::runtime_error("bad first footprint");V pm=minusv(p,M),u=minusv(p,O);I dh=rootup(3*h*h),l2=prod(u,u),len=rootlo(l2);Query q{u,l2,len,len-dh,dh};bool ambient=prod(pm,pm)>=W(L-dh)*(L-dh);std::vector<Row>rows;if(f.inspect(f.edge,0,q,true,rows)||rows.empty())throw std::runtime_error("invalid old scope");
  std::array<int,3> pos{};for(int j=0;j<3;j++){if(pm[j]%100)throw std::runtime_error("unaligned");pos[j]=pm[j]/100;}
  std::map<std::array<int,3>,std::pair<int,int>> bank;
  auto add=[&](V w,I er,I divider,I t){std::array<int,3> n{};V rem{};for(int j=0;j<3;j++){n[j]=40*rounded(W(D)*w[j],40*divider);rem[j]=W(D)*w[j]-W(n[j])*divider;}I dx=ceilq(W(D)*er+norm(rem),divider);auto&x=bank[n];x.first=std::max<int>(x.first,dx);x.second=std::max<int>(x.second,ceilq(W(D)*t,U));};
  for(auto r:rows)add(r.w,r.error,B,r.top);if(ambient)add(pm,dh,L,0);
  int n=bank.size();out.write((char*)pos.data(),12);out.write((char*)&n,4);
  for(auto [v,res]:bank){int z[]={v[0],v[1],v[2],res.first,res.second};out.write((char*)z,sizeof(z));}
  ++count;total+=n;
 }
 if(count!=(oct==2?2:47139))throw std::runtime_error("wrong material scope");std::cout<<"conditional_normal_bank "<<count<<" material_cap_records "<<total<<std::endl;
}
#else
#include "directed_library.cpp"

#include <map>
#include <unordered_map>
#include <set>
#include <numeric>
using W=__int128_t;
constexpr int S=16000;
struct Cap{V n;int e,t;};
struct Group{Box b;std::map<V,std::pair<int,int>> values;std::vector<Cap> rows;};
struct Plane{V w;I threshold;};
struct Rule{bool blocked=false;std::vector<Plane> cuts;};
int floordiv(int x,int d){return x>=0?x/d:-((-x+d-1)/d);}
I dotV(V a,V b){I k=0;for(int j=0;j<3;j++)k+=I(a[j])*b[j];return k;}
V diff(V a,V b){for(int j=0;j<3;j++)a[j]-=b[j];return a;}
I plen(V a){return sqrtup(dotV(a,a));}
I floorpos(I a){I x=sqrtup(a);return x*x==a?x:x-1;}
Box plus(Box b,int e){for(int i=0;i<3;i++){b.lo[i]-=e;b.hi[i]+=e;}return b;}
void extend(Box&b,V a){for(int j=0;j<3;j++){b.lo[j]=std::min(b.lo[j],a[j]);b.hi[j]=std::max(b.hi[j],a[j]);}}
I lower_n(V d,const Cap&c){
 I raw=dotV(c.n,d),one=plen(d);I m=raw-one*c.e;
 if(c.e<S&&raw>0){I a=0;for(int j=0;j<3;j++){int k=(j+1)%3,l=(j+2)%3;a+=std::abs(I(d[k])*c.n[l]-I(d[l])*c.n[k]);}
  W val=W(raw)*floorpos(I(S)*S-I(c.e)*c.e)-W(a)*c.e;
  if(val>0)m=std::max<I>(m,val/plen(c.n));}return m;
}
struct PairBody:Detail{
 std::vector<Group> group;std::map<V,int> tile;std::vector<int> srcGroup;
 std::unordered_map<uint64_t,Rule> cache;
 long long input=0,refined=0,pair_tests=0,absent=0,linear=0,smallstar=0,cliqueok=0,unpaid=0,totalpairs=0;
 int diag=0; I minproj=100000,maxrad=0;
 void facets(const char*path){std::ifstream f(path,std::ios::binary);V p;int n;
  while(f.read((char*)p.data(),12)){f.read((char*)&n,4);if(n<=0||n>5000)throw std::runtime_error("wrong compressed normal count");V tileid{};for(int j=0;j<3;j++)tileid[j]=floordiv(p[j],2800);
   auto [it,newgroup]=tile.emplace(tileid,group.size());int g=it->second;if(newgroup)group.push_back({{p,p},{},{}});extend(group[g].b,p);
   srcGroup.at(ids.at(key(p)))=g;
   int z[5];for(int k=0;k<n;k++){f.read((char*)z,20);if(!f)throw std::runtime_error("bad stored normals");V x{z[0],z[1],z[2]};auto&u=group[g].values[x];u.first=std::max(u.first,z[3]);u.second=std::max(u.second,z[4]);}
  }
 }
 void prepare(){for(auto&g:group){g.b=plus(g.b,25);for(auto [a,et]:g.values)g.rows.push_back({a,et.first,et.second});g.values.clear();}
  if(std::any_of(srcGroup.begin(),srcGroup.end(),[](int z){return z<0;}))throw std::runtime_error("missing original core point");}
 Rule rule(int i,int j){const auto&a=group[i];const auto&b=group[j];V lo{},hi{},d{},spread{};I maxsq=0;
  for(int k=0;k<3;k++){lo[k]=b.b.lo[k]-a.b.hi[k];hi[k]=b.b.hi[k]-a.b.lo[k];d[k]=(lo[k]+hi[k])/2;spread[k]=std::max(d[k]-lo[k],hi[k]-d[k]);maxsq+=sq(std::max(std::abs(lo[k]),std::abs(hi[k])));}
  std::vector<Cap>eligible;for(const auto&c:a.rows){I lower=lower_n(d,c);for(int k=0;k<3;k++)lower-=I(std::min(S,std::abs(c.n[k])+c.e))*spread[k];
   // For two true nearest points both in the core the second point satisfies
   // every actually active obstacle at the first one.
   if(W(2*98000)*lower<=W(c.t)*maxsq)eligible.push_back(c);}
  Rule out;if(eligible.empty()){out.blocked=true;return out;}
  using D=std::array<double,3>;auto unit=[](D a){double e=std::hypot(a[0],a[1],a[2]);if(e>0)for(auto&v:a)v/=e;return a;};
  auto cross=[](D a,D b){return D{a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};};
  D mean{};for(const auto&n:eligible)for(int k=0;k<3;k++)mean[k]+=n.n[k];mean=unit(mean);
  for(int it=0;it<10;it++){double worst=2;const Cap*at=nullptr;for(const auto&n:eligible){double v=(mean[0]*n.n[0]+mean[1]*n.n[1]+mean[2]*n.n[2])/S;if(v<worst){worst=v;at=&n;}}
   if(!at||worst>.995)break;for(int k=0;k<3;k++)mean[k]+=(.4/(it+1))*at->n[k]/S;mean=unit(mean);}
  D ex=unit(cross(mean,std::abs(mean[2])<.8?D{0,0,1}:D{1,0,0})),ey=cross(mean,ex);
  auto check=[&](D wd){wd=unit(wd);V w{};for(int k=0;k<3;k++)w[k]=std::llround(wd[k]*10000);I mc=25000,mt=20000000;
   for(auto c:eligible){I low=lower_n(w,c);if(low<0)return;mc=std::min(mc,low/S);if(c.t)mt=std::min(mt,low/c.t);}
   // For a genuine multiple foot, let (y-p)/level=sum alpha_i n_i.
   // Its equal-distance partner forces sum alpha_i*t_i >= B/level.
   I t=std::max(I(minL)*mc,I(98000)*mt);if(t>I(L)*plen(w))out.blocked=true;
   else if(t>0)out.cuts.push_back({w,t});
  };
  check(mean);if(out.blocked)return out;
  for(int k=0;k<8;k++){double ang=acos(-1.)*k/4;D a=mean,t{};for(int j=0;j<3;j++)t[j]=cos(ang)*ex[j]+sin(ang)*ey[j];
   for(double factor:{.35,1.10,3.20}){for(int j=0;j<3;j++)a[j]=mean[j]+factor*t[j];check(a);if(out.blocked)return out;}}
  return out;
 }
 bool pair(V y,int h,int g,int j,Box b){
  ++pair_tests;uint64_t keypair=(uint64_t(g)<<32)|unsigned(j);auto iter=cache.find(keypair);if(iter==cache.end())iter=cache.emplace(keypair,rule(g,j)).first;const Rule&r=iter->second;
  if(r.blocked){++absent;return false;}for(const auto&c:r.cuts){I up=0;for(int k=0;k<3;k++)up+=I(c.w[k])*(y[k]-(c.w[k]>0?b.lo[k]:b.hi[k]))+I(h)*std::abs(c.w[k]);
   if(up<c.threshold){++linear;return false;}}return true;
 }
 I boxprice(const std::vector<int>&ids,const std::vector<Box>&bounds,V y,int h,I&rad){
  std::vector<V>pt;pt.reserve(8*ids.size());for(int i:ids){const Box&b=bounds[i];for(int k=0;k<8;k++){V z{};for(int j=0;j<3;j++)z[j]=(k>>j)&1?b.hi[j]:b.lo[j];pt.push_back(z);}}
  // The existing price() adds 25 in every coordinate, exactly restoring the
  // source-cube padding after bounding the original integer centers.
  return price(pt,y,h,rad);
 }
 bool cliques(std::vector<int>chosen,std::vector<int>left,const std::vector<std::vector<char>>&ok,const std::vector<Box>&bounds,V y,int h,int &budget){
  if(--budget<0)return false;std::vector<int>all=chosen;all.insert(all.end(),left.begin(),left.end());I rad;if(boxprice(all,bounds,y,h,rad)>=2*R)return true;
  for(size_t a=0;a<left.size();a++)for(size_t b=a+1;b<left.size();b++)if(!ok[left[a]][left[b]]){
    // Every actual set of nearest points omits at least one endpoint.
    auto one=left;one.erase(one.begin()+a);if(!cliques(chosen,one,ok,bounds,y,h,budget))return false;
    left.erase(left.begin()+b);return cliques(chosen,left,ok,bounds,y,h,budget);}
  return false;
 }
 void analyze(V y,int h,std::ofstream&out){
  ++input;I ns=INT64_MAX;V anchor{};anchors.nearest(y,0,ns,anchor);safe.nearest(y,0,ns,anchor);std::vector<V>pot;collect(y,h,0,anchor,pot);
  std::map<int,Box> gr;for(V p:pot)if(costs(y,h,p)){int id=srcGroup[ids.at(key(p))];auto [it,first]=gr.emplace(id,Box{p,p});if(!first)extend(it->second,p);}
  std::vector<int>ids;std::vector<Box>bounds;for(auto [id,b]:gr){ids.push_back(id);bounds.push_back(b);}
  int n=ids.size();std::vector<std::vector<char>> compat(n,std::vector<char>(n,1));for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
   compat[i][j]=compat[j][i]=pair(y,h,ids[i],ids[j],plus(bounds[i],25))&&pair(y,h,ids[j],ids[i],plus(bounds[j],25));}
  totalpairs+=n*(n-1)/2;bool all=true;I worst=L,bigr=0;std::vector<int>bad;
  for(int i=0;i<n;i++){std::vector<int>nb;for(int j=0;j<n;j++)if(compat[i][j])nb.push_back(j);I rad,m=boxprice(nb,bounds,y,h,rad);if(m>=2*R)continue;
   int budget=12;if(cliques({},nb,compat,bounds,y,h,budget))continue;all=false;worst=std::min(worst,m);bigr=std::max(bigr,rad);bad.push_back(i);}
  if(all){++smallstar;return;}++unpaid;minproj=std::min(minproj,worst);maxrad=std::max(maxrad,bigr);int rec[]={y[0],y[1],y[2],h,int(worst),int(bigr),int(bad.size())};out.write((char*)rec,sizeof(rec));
  if(diag<7){++diag;int i=bad.front(),j=i;I far=0;for(int k=0;k<n;k++)if(compat[i][k]&&dd(bounds[i].lo,bounds[k].lo)>far){j=k;far=dd(bounds[i].lo,bounds[k].lo);}
    std::cout<<"conditional_pair_example "<<y[0]<<" "<<y[1]<<" "<<y[2]<<" groups "<<n<<" candidate_centers";
    for(V p:{bounds[i].lo,bounds[i].hi,bounds[j].lo,bounds[j].hi})for(int x:p)std::cout<<" "<<x;
    std::cout<<" target "<<worst<<" conservative_pair_distance "<<sqrtup(far)<<std::endl;}
 }
};
int main(int argc,char**argv){
 if(argc!=12)return 1;PairBody v;v.read(argv[1]);v.addbank(argv[2]);v.addbank(argv[3]);v.buildexc();v.more.resize(v.raw.size());v.get(argv[4],argv[5]);v.get(argv[6],argv[7]);v.anchors.build(0,v.anchors.points.size());v.srcGroup.resize(v.raw.size(),-1);v.facets(argv[8]);v.facets(argv[9]);v.prepare();
 std::ifstream f(argv[10],std::ios::binary);std::ofstream output(argv[11],std::ios::binary);int in[7];while(f.read((char*)in,28)){if(in[3]!=150)throw std::runtime_error("unexpected predecessor");v.analyze({in[0],in[1],in[2]},in[3],output);}
 if(!f.eof()||!v.input)throw std::runtime_error("incomplete retained cover");
 std::cout<<"simultaneous_foot_test "<<v.input<<" source_tiles "<<v.group.size()<<" possible_group_pairs "<<v.totalpairs<<" one_way_tests "<<v.pair_tests<<" impossible_from_other_foot "<<v.absent<<" excluded_by_actual_query "<<v.linear<<" passed_all_clusters "<<v.smallstar<<" still_unproved "<<v.unpaid<<" worst_remaining_projection "<<v.minproj<<" largest_remaining_radius "<<v.maxrad<<std::endl;
}
#endif
