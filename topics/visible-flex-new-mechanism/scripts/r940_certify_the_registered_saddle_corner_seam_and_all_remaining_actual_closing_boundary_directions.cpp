#if defined(CERTIFY_CONTACT_ARC)
// Validate the complete material-corner seam and transfer its real witnesses.
#define main original_material_cone_entry
#include "cone.cpp"
#undef main
#include <set>
bool clearBank(const Bank&bank,int i,const Query&q,I ep){
 const auto&nd=bank.n[i];auto [a,j]=foot(q,nd.c);if(prod(a,a)>W(B+nd.rad+ep+2)*(B+nd.rad+ep+2))return true;
 if(nd.left>=0)return clearBank(bank,nd.left,q,ep)&&clearBank(bank,nd.right,q,ep);for(int k=nd.begin;k<nd.end;k++){const auto&s=bank.s[k];V z=foot(q,s.b).first;if(prod(z,z)<W(B+s.e+ep+2)*(B+s.e+ep+2))return false;}return true;
}
struct Jet{V b,ds,dv;I e,es,ev;};
bool monotone(const Jet&j,V u,I ep){
 I len=norm(u),l=std::max<I>(1,rootlo(prod(u,u))-ep);I lhi=len+ep;
 I dot=prod(j.b,u),de=norm(j.b)*ep+(len+ep)*j.e;
 I lo=std::min<I>(U,std::max<I>(0,W(U)*std::max<I>(0,dot-de)/(W(lhi)*lhi)));
 I hi=std::min<I>(U,ceilq(W(U)*std::max<I>(0,dot+de),W(l)*l));
 if(lo>hi)throw std::runtime_error("inconsistent projected segment");I t=(lo+hi)/2,dt=std::max(t-lo,hi-t);V d{};for(int k=0;k<3;k++)d[k]=rounded(W(t)*u[k],U)-j.b[k];
 I e=ep+j.e+2+ceilq(W(len)*dt,U);
 auto positive=[&](V dv,I ed){return W(prod(d,dv))>=W(norm(d))*ed+W(e)*(norm(dv)+ed);};
 return positive(j.ds,j.es)&&positive(j.dv,j.ev);
}
int main(int argc,char**argv){
 if(argc!=4)return 1;std::string root=argv[1],hard=argv[2],dst=argv[3];Bank far;std::vector<Site>mer;std::vector<Jet>jets;
 std::ifstream mid(root+"/midpoints.txt");std::ifstream all(hard),wide(root+"/far-wide.txt"),near(root+"/near-wide.txt"),curves(root+"/curve.txt"),levels(root+"/level.txt"),fan(root+"/meridian-slices.txt");
 int n;all>>n;if(n!=22165)throw std::runtime_error("incorrect hard chart count");
 for(int i=0;i<n;i++){Site s;all>>s.b[0]>>s.b[1]>>s.b[2]>>s.e;s.b=minusv(s.b,O);if((i>=20117&&i<20133)||i>=21649)far.s.push_back(s);}
 Site s;while(wide>>s.b[0]>>s.b[1]>>s.b[2]>>s.e){s.b=minusv(s.b,O);far.s.push_back(s);}if(far.s.size()<600)throw std::runtime_error("absent far chart");far.build(0,far.s.size());
 while(fan>>s.b[0]>>s.b[1]>>s.b[2]>>s.e){s.b=minusv(s.b,O);mer.push_back(s);}if(mer.size()!=1024)throw std::runtime_error("missing complete true meridian");
 Jet j;while(near>>j.b[0]>>j.b[1]>>j.b[2]>>j.e>>j.ds[0]>>j.ds[1]>>j.ds[2]>>j.es>>j.dv[0]>>j.dv[1]>>j.dv[2]>>j.ev){j.b=minusv(j.b,O);jets.push_back(j);}if(jets.size()!=256)throw std::runtime_error("incomplete corner derivative boxes");
 std::ofstream ca(dst+"/true-seam.txt"),ga(dst+"/true-gamma.txt"),parts(dst+"/true-intervals.txt");std::set<int> admitted;int lo,hi,total=0,miss[4]={};V p;I e;
 while(curves>>lo>>hi>>p[0]>>p[1]>>p[2]>>e){++total;if(hi-lo!=50)throw std::runtime_error("wrong physical parameter interval");
  V pm=minusv(p,M),u=minusv(p,O);if(norm(pm)+e>L){++miss[0];continue;}I l2=prod(u,u),l=rootlo(l2);Query q{u,l2,l,l-e,e};
  if(!clearBank(far,0,q,e)){++miss[1];continue;}
  bool ok=true;for(const auto&z:mer){V d=minusv(z.b,u);I er=e+z.e;
   if(W(prod(d,u))>=W(norm(d))*e+W(er)*(norm(u)+e))continue;auto [f,t]=foot(q,z.b);if(prod(f,f)<W(B+er+2)*(B+er+2)){ok=false;break;}}
  if(!ok){++miss[2];continue;}
  for(const auto&z:jets)if(!monotone(z,u,e)){ok=false;break;}if(!ok){++miss[3];continue;}
  admitted.insert(lo);parts<<lo<<" "<<hi<<"\n";
 }
 while(mid>>lo>>p[0]>>p[1]>>p[2]>>e)if(admitted.count(lo))ca<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<e<<"\n";
 int lam,ny=0;while(levels>>lo>>lam>>p[0]>>p[1]>>p[2]>>e)if(admitted.count(lo)){ga<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<e<<"\n";++ny;}
 int left=0,start=-1,tail=-1000,best=0,bl=0,br=0;for(int z:admitted){if(z!=tail+50)start=z;tail=z;if(tail+50-start>best){best=tail+50-start;bl=start;br=tail+50;}}
 std::cout<<"simultaneously_certified_true_contact_curve "<<admitted.size()<<" tested "<<total<<" far_source_count "<<far.s.size()<<" exact_corner_derivative_charts "<<jets.size()<<" discarded_lens_far_meridian_corner "<<miss[0]<<" "<<miss[1]<<" "<<miss[2]<<" "<<miss[3]<<" longest_contiguous_h_magnitude "<<bl<<" "<<br<<" at_scale 100000 genuine_outer_level_points "<<ny<<std::endl;
}

#elif defined(REMOVE_IMPOSSIBLE_CORE_FOOTPRINTS)
// Recheck only old exceptional core cells with genuine initial donor samples.
#define main previous_core_entry
#include "cone.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=6)return 1;Solver s;std::ifstream a(argv[1]),b(argv[2]),p(argv[3],std::ios::binary);std::ofstream out(argv[4],std::ios::binary);
 for(auto stream:{&a,&b}){Site x;while(*stream>>x.b[0]>>x.b[1]>>x.b[2]>>x.e){x.b=minusv(x.b,O);s.witness.s.push_back(x);}}
 if(s.witness.s.size()<10000)throw std::runtime_error("missing new donor support");s.witness.build(0,s.witness.s.size());
 V q;I h;int level,oct=std::stoi(argv[5]);unsigned feat;int n=0,excluded=0;
 while(p.read((char*)q.data(),24)){p.read((char*)&h,8);p.read((char*)&level,4);p.read((char*)&feat,4);if(h!=2500||!p)throw std::runtime_error("old foot scale");++n;
  auto u=minusv(q,O),pm=minusv(q,M);I dh=rootup(3*h*h),l2=prod(u,u),l=rootlo(l2);Query z{u,l2,l,l-dh,dh};std::vector<Row> ignore;
  if(s.inspect(s.witness,0,z,false,ignore)){++excluded;int a[3];for(int k=0;k<3;k++)a[k]=pm[k]/100;out.write((char*)a,12);}
 }
 if(n!=(oct==2?2:47139))throw std::runtime_error("partial source dataset");std::cout<<"new_actual_corner_excluded_source_cubes "<<excluded<<" of "<<n<<" true_donor_and_static_samples "<<s.witness.s.size()<<std::endl;
}

#else
// Complete direction checks on the boundary of the new closing, with genuine exterior points.
#include "wing_library.cpp"
struct WitnessKD{
 std::map<int,KD> sets;
 void add(std::array<I,3>p,I e){const V mm={-672071,-15809357,13798040};V a;for(int j=0;j<3;j++){I q=p[j]-mm[j];a[j]=q>=0?(q+50)/100:-((-q+50)/100);}int err=1+(e+99)/100;sets[err<=2?2:err<=8?8:err<=32?32:err<=96?96:std::max(256,err)].points.push_back(a);}
 void init(){for(auto&[w,k]:sets){std::sort(k.points.begin(),k.points.end());k.points.erase(std::unique(k.points.begin(),k.points.end()),k.points.end());k.build(0,k.points.size());}}
 bool near(V x,I re,I uncertainty)const{for(auto&[e,k]:sets){I lim=re-uncertainty-e;if(lim<=0)continue;I best=sq(lim);V p{};k.nearest(x,0,best,p);if(best<sq(lim))return true;}return false;}
};
struct Physical:RealWings{
 static constexpr int S=32768;
 struct Half{V w;I len,minimum;};
 WitnessKD exterior,gamma;std::vector<char>dead;
 long long visited=0,genuineb=0,genuinez=0,byext=0,worldpaid=0,worldnet=0,byrem=0;
 int samples=0;V current{},faildir{};int worldh=0,faile=0;
 void loadHard(const char*inside,const char*outside,const char*newOutside,const char*level){
  std::ifstream a(inside),b(outside),n(newOutside),z(level);std::array<I,3>x{},y{},q{};I xe,ye;
  int cnt=0;while(b>>y[0]>>y[1]>>y[2]>>ye){if(!(a>>x[0]>>x[1]>>x[2]>>xe))throw std::runtime_error("unpaired hard inputs");exterior.add(y,ye);for(int j=0;j<3;j++)q[j]=(243LL*y[j]+2*x[j])/245;gamma.add(q,(243*ye+2*xe+244)/245+2);++cnt;}
  if(cnt!=5674)throw std::runtime_error("lost previous real hard samples");
  while(n>>y[0]>>y[1]>>y[2]>>ye)exterior.add(y,ye);
  while(z>>y[0]>>y[1]>>y[2]>>ye)gamma.add(y,ye);
  exterior.init();gamma.init();
 }
 void exclusions(const char*file){std::ifstream f(file,std::ios::binary);V q;while(f.read((char*)q.data(),12))dead.at(ids.at(key(q)))=1;}
 std::vector<Half> bounds(const std::vector<V>&p,V y,int h){
  using D=std::array<double,3>;auto unit=[](D a){double n=std::hypot(a[0],a[1],a[2]);if(n>0)for(auto&v:a)v/=n;return a;};
  auto cross=[](D a,D b){return D{a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};};
  std::map<V,Box> boxes;D av{};for(auto pp:p){V z{};for(int j=0;j<3;j++){z[j]=std::floor(double(pp[j])/1600);av[j]+=double(pp[j]-y[j])/p.size();}auto [it,f]=boxes.emplace(z,Box{pp,pp});for(int j=0;j<3;j++){it->second.lo[j]=std::min(it->second.lo[j],pp[j]);it->second.hi[j]=std::max(it->second.hi[j],pp[j]);}}
  D c=unit(av),e=unit(cross(c,std::abs(c[2])<.7?D{0,0,1}:D{1,0,0})),f=cross(c,e);
  std::vector<Half>out;auto put=[&](D a){a=unit(a);V w{};I one=0;for(int j=0;j<3;j++){w[j]=std::llround(10000*a[j]);one+=std::abs(w[j]);}
   I m=INT64_MAX;for(auto&entry:boxes){const auto&z=entry.second;I d=0;for(int j=0;j<3;j++)d+=I(w[j])*((w[j]>0?z.lo[j]:z.hi[j])-y[j]);m=std::min(m,d);}
   m-=(h+25)*one;if(m>0)out.push_back({w,sqrtup(dd(w,{0,0,0})),m});};put(c);
  for(int j=0;j<20;j++)for(double t:{.16,.55,1.5,4.}){D a=c;for(int d=0;d<3;d++)a[d]+=t*(e[d]*std::cos(acos(-1.)*j/10)+f[d]*std::sin(acos(-1.)*j/10));put(a);}
  return out;
 }
 bool angle(int axis,int sign,int u,int v,int h,const std::vector<Half>&planes){
  ++visited;V raw{};raw[axis]=sign*S;raw[(axis+1)%3]=u;raw[(axis+2)%3]=v;I n=sqrtup(dd(raw,{0,0,0}));V center{};
  for(int d=0;d<3;d++)center[d]=I(raw[d])*S/n;
  // ||raw||>=S. Division by the ceiling, followed by component truncation,
  // contributes <3 in units S. The normalized cube-face differential is <=1/S.
  I ev=sqrtup(2*sq(h))+4;
  for(auto&p:planes){I dot=0;for(int j=0;j<3;j++)dot+=I(center[j])*p.w[j];if(W(2*R)*(dot+p.len*ev)<=W(p.minimum)*S){++byext;return true;}}
  V x=current;for(int j=0;j<3;j++)x[j]+=I(R)*center[j]/S;I ex=sqrtup(3*sq(worldh))+(R*ev+S-1)/S+3;
  if(exterior.near(x,49000,ex)){++genuineb;return true;}if(gamma.near(x,48199,ex)){++genuinez;return true;}
  if(h<=256){faildir=center;faile=ev;return false;}int hh=h/2;for(int i=0;i<4;i++)if(!angle(axis,sign,u+((i&1)?hh:-hh),v+((i&2)?hh:-hh),hh,planes))return false;return true;
 }
 void test(V y,int h,std::ofstream&out){
  ++parents;I b=INT64_MAX;V a;anchors.nearest(y,0,b,a);safe.nearest(y,0,b,a);std::vector<Anchor>at;std::set<std::pair<V,int>>seen;
  for(auto&it:exact)for(int i=-1;i<8;i++){V z=y;if(i>=0)for(int k=0;k<3;k++)z[k]+=((i>>k)&1)?h:-h;I best=INT64_MAX;V q;it.second.nearest(z,0,best,q);if(seen.emplace(q,it.first).second)at.push_back({q,it.first});}
  for(auto&q:at)if(maxd2(y,{q.p,q.p},h)<sq(minL-q.err)){++sol;return;}
  if(exterior.near(y,800,sqrtup(3*sq(h)))){++sol;return;}
  std::vector<V>pot,p;collect(y,h,0,a,pot);
  for(V pp:pot){if(dead[ids.at(key(pp))]){++byrem;continue;}bool good=true;for(auto&q:at)if(dominance(y,h,pp,q)){good=false;break;}if(good&&costs(y,h,pp))p.push_back(pp);}
  if(p.empty()){++uniq;return;}I rad,m=price(p,y,h,rad);if(m>=2*R){++passed;return;}
  auto planes=bounds(p,y,h);current=y;worldh=h;bool ok=true;for(int axis=0;axis<3&&ok;axis++)for(int s:{-1,1})if(!angle(axis,s,0,0,S,planes)){ok=false;break;}
  if(ok){++worldpaid;return;}++worldnet;int keep[]={y[0],y[1],y[2],h,int(m),int(rad),int(p.size()),faildir[0],faildir[1],faildir[2],faile};out.write((char*)keep,sizeof(keep));
  if(samples<5){++samples;std::cout<<"remaining_actual_direction "<<y[0]<<" "<<y[1]<<" "<<y[2]<<" v_scale "<<S<<" ray "<<faildir[0]<<" "<<faildir[1]<<" "<<faildir[2]<<" ray_error "<<faile<<" lower "<<m<<" radius "<<rad<<std::endl;}
 }
};
int main(int argc,char**argv){
 if(argc!=4)return 1;std::string dir=argv[1];auto at=[&](std::string f){return dir+"/"+f;};Physical v;v.read(at("cell.bin").c_str());v.addbank(at("foot-2.bin").c_str());v.addbank(at("foot-3.bin").c_str());v.buildexc();v.dead.resize(v.raw.size());v.more.resize(v.raw.size());for(int i:{2,3}){auto k=std::to_string(i);v.get(at("adaptive-"+k+".bin").c_str(),at("anchor-"+k+".bin").c_str());v.exclusions(at("dead-"+k+".bin").c_str());}
 v.anchors.build(0,v.anchors.points.size());v.adds(at("hard-inner.txt").c_str());v.adds(at("registered-wing.txt").c_str());std::ifstream ff(at("true-seam.txt"));if(ff.peek()!=EOF)v.adds(at("true-seam.txt").c_str());v.init();v.loadHard(at("hard-inner.txt").c_str(),at("hard-outer-samples.txt").c_str(),at("true-outer-edges.txt").c_str(),at("true-gamma.txt").c_str());
 std::ifstream file(argv[2],std::ios::binary);std::ofstream out(argv[3],std::ios::binary);int a[7];while(file.read((char*)a,28)){if(a[3]!=75)throw std::runtime_error("missed original scale");v.test({a[0],a[1],a[2]},75,out);}
 if(!v.parents||!file.eof())throw std::runtime_error("invalid remaining field");
 std::cout<<"actual_boundary_directions "<<v.parents<<" off_level "<<v.sol<<" no_multiple "<<v.uniq<<" cluster_radius_paid "<<v.passed<<" areas_proved_only_with_boundary_directions "<<v.worldpaid<<" unresolved "<<v.worldnet<<" sphere_direction_patches "<<v.visited<<" paid_by_directional_inner_ball "<<v.byext<<" forbidden_by_actual_hard_outer "<<v.genuineb<<" forbidden_by_genuine_outer_level "<<v.genuinez<<" deleted_original_foot_occurrences "<<v.byrem<<std::endl;
}

#endif
