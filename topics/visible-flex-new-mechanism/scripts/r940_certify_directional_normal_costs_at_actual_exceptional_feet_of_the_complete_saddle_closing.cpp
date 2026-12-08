// One-source construction and replay of pointwise dual cone certificates.
#ifdef PREPARE_CONTACTS
#define main original_cone_main
#include "cone.cpp"
#undef main
#include <set>
struct VectorCut { short w[3],cone; int rate; };
static_assert(sizeof(VectorCut)==12);
bool clearOf(const Bank& bank,int i,const Query&q){
 const Node&nd=bank.n[i];auto [w,z]=foot(q,nd.c);
 if(prod(w,w)>W(B+nd.rad+2)*(B+nd.rad+2))return true;
 if(nd.left>=0)return clearOf(bank,nd.left,q)&&clearOf(bank,nd.right,q);
 for(int j=nd.begin;j<nd.end;j++){
  const auto&s=bank.s[j];auto [a,t]=foot(q,s.b);
  if(prod(a,a)<W(B+s.e+2)*(B+s.e+2))return false;
 }
 return true;
}
I lowerSupport(V d,const Row&r){
 I wd=norm(d),cw=prod(d,r.w);W low=W(cw)-W(wd)*r.error;
 if(r.error<B&&cw>0){
  I ca=0;for(int j=0;j<3;j++){int k=(j+1)%3,l=(j+2)%3;ca+=std::abs(d[k]*r.w[l]-d[l]*r.w[k]);}
  W v=W(cw)*rootlo(B*B-r.error*r.error)-W(ca)*r.error;
  if(v>=0)low=std::max<W>(low,v/norm(r.w));
 }
 return low;
}
std::vector<VectorCut> adaptive(const std::vector<Row>& rows,V pm,I dh,bool ambient){
 auto unit=[](D d){double h=std::hypot(d[0],d[1],d[2]);if(h<1e-10)return D{0,0,0};for(auto&v:d)v/=h;return d;};
 auto dot=[](D a,D b){return std::inner_product(a.begin(),a.end(),b.begin(),0.);};
 auto cross=[](D a,D b){return D{a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};};
 std::vector<D> vectors;
 for(const auto&r:rows){D v{};for(int k=0;k<3;k++)v[k]=double(r.w[k])/B;vectors.push_back(v);}
 if(ambient)vectors.push_back({double(pm[0])/L,double(pm[1])/L,double(pm[2])/L});
 D d{};for(auto v:vectors)for(int k=0;k<3;k++)d[k]+=v[k];d=unit(d);
 for(int it=0;it<15;it++){double m=2;D a{};for(auto v:vectors)if(dot(d,v)<m){m=dot(d,v);a=v;}if(m>.60)break;for(int k=0;k<3;k++)d[k]+=.28*a[k];d=unit(d);}
 D e=unit(cross(d,std::abs(d[2])<.8?D{0,0,1}:D{0,1,0})),f=cross(d,e);
 std::vector<VectorCut> cuts;std::set<V> seen;
 auto write=[&](D z){z=unit(z);V v{};for(int k=0;k<3;k++)v[k]=std::llround(z[k]*15000);
  if(!seen.insert(v).second)return;I cone=30000,rate=100000000;
  for(auto &r:rows){I lo=lowerSupport(v,r);
   if(lo<0)return;cone=std::min(cone,lo/B);
   if(r.top>0)rate=std::min<I>(rate,W(lo)*U/(W(B)*r.top));}
  if(ambient){I lo=prod(v,pm)-norm(v)*dh;if(lo<0)return;cone=std::min(cone,lo/L);}
  if(!cone&&!rate)return;
  cuts.push_back({{short(v[0]),short(v[1]),short(v[2])},short(cone),int(rate)});};
 write(d);
 for(int j=0;j<32;j++){double a=2*acos(-1.)*j/32;D t{};for(int k=0;k<3;k++)t[k]=cos(a)*e[k]+sin(a)*f[k];
  double h=-1e20;for(size_t k=0;k<vectors.size();k++){
    double den=dot(d,vectors[k]);if(den<.01){h=100;break;}
    double margin=k<rows.size()?double(rows[k].error)/B:.0004;
    h=std::max(h,(-dot(t,vectors[k])+margin+.002)/std::max(.005,den-margin-.001));}
  for(double s:{h+.002,h+.025,h+.20,h+.76,h+2.0}){
   D z=t;for(int k=0;k<3;k++)z[k]+=s*d[k];write(z);}
 }
 return cuts;
}
int main(int argc,char**argv){
 if(argc!=8)return 1;Solver f;std::ifstream a(argv[1]),fr(argv[2]),prior(argv[3],std::ios::binary),b(argv[4]);int oct=std::stoi(argv[7]);
 std::string line;while(std::getline(a,line)){std::istringstream is(line);Site s;int reg,inner;if(!(is>>s.b[0]>>s.b[1]>>s.b[2]>>s.e>>s.tangent[0]>>s.tangent[1]>>s.tangent[2]>>s.et>>s.edge>>reg>>s.ll>>s.hh>>s.inward[0]>>s.inward[1]>>s.inward[2]>>s.ei>>inner))throw std::runtime_error("bad source");s.regular=reg;s.hasInward=inner;s.b=minusv(s.b,O);f.edge.s.push_back(s);}
 for(auto&z:f.mer){if(!(fr>>z.a[0]>>z.a[1]>>z.a[2]>>z.ae>>z.er[0]>>z.er[1]>>z.er[2]>>z.ee>>z.ea[0]>>z.ea[1]>>z.ea[2]>>z.te))throw std::runtime_error("missing frame");z.a=minusv(z.a,O);}
 while(std::getline(b,line)){std::istringstream is(line);Site s;if(!(is>>s.b[0]>>s.b[1]>>s.b[2]>>s.e))continue;s.b=minusv(s.b,O);f.whole.s.push_back(s);}
 if(f.whole.s.size()!=22165||f.edge.s.empty())throw std::runtime_error("empty obstacle input");f.edge.build(0,f.edge.s.size());f.whole.build(0,f.whole.s.size());
 std::ofstream out(argv[5],std::ios::binary),sa(argv[6],std::ios::binary);std::set<std::array<int,3>> bins,local;V p;I h;int level;unsigned mask;int count=0;long long total=0;
 while(prior.read((char*)p.data(),24)){prior.read((char*)&h,8);prior.read((char*)&level,4);prior.read((char*)&mask,4);if(!prior||h!=2500)throw std::runtime_error("bad core foot");V pm=minusv(p,M),u=minusv(p,O);I dh=rootup(3*h*h),l2=prod(u,u),len=rootlo(l2);Query q{u,l2,len,len-dh,dh};bool ambient=prod(pm,pm)>=W(L-dh)*(L-dh);std::vector<Row>row;if(f.inspect(f.edge,0,q,true,row)||row.empty())throw std::runtime_error("empty active cone");
  std::array<int,3> c{},bin{};for(int k=0;k<3;k++){if(pm[k]%100)throw std::runtime_error("unaligned");c[k]=pm[k]/100;bin[k]=std::floor(double(c[k])/800);}bins.insert(bin);
  auto cuts=adaptive(row,pm,dh,ambient);int n=cuts.size();out.write((char*)c.data(),12);out.write((char*)&n,4);out.write((char*)cuts.data(),n*sizeof(VectorCut));total+=n;++count;
 }
 if(count!=(oct==2?2:47139))throw std::runtime_error("incomplete initial exceptions");
 for(auto z:bins)for(int i=-6;i<=8;i++)for(int j=-6;j<=8;j++)for(int k=-6;k<=8;k++)local.insert({800*z[0]+400*i,800*z[1]+400*j,800*z[2]+400*k});
 int safe=0;for(auto c:local){V pm{},u{};for(int k=0;k<3;k++){pm[k]=100LL*c[k];u[k]=pm[k]+M[k]-O[k];}
  if(prod(pm,pm)>W(L)*L)continue;I l2=prod(u,u),len=rootlo(l2);Query q{u,l2,len,len,0};
  if(clearOf(f.whole,0,q)){sa.write((char*)c.data(),12);safe++;}
 }
 std::cout<<"new_local_sources "<<count<<" physically_adaptive_cuts "<<total<<" tested_new_anchors "<<local.size()<<" certified_new_anchors "<<safe<<std::endl;
}
#else
#define main original_left_main
#include "left.cpp"
#undef main
struct VectorCut{short w[3],cone;int rate;};
static_assert(sizeof(VectorCut)==12);
struct Detail:Left{
 std::vector<std::vector<VectorCut>> more;KD anchors;
 long long pre=0,inv=0,tot=0,clear=0,prev=0;
 void get(const char*fs,const char*fa){
  std::ifstream file(fs,std::ios::binary),a(fa,std::ios::binary);V p;int n;
  while(file.read((char*)p.data(),12)){file.read((char*)&n,4);if(n<0||n>170)throw std::runtime_error("bad physical direction count");auto&v=more.at(ids.at(key(p)));v.resize(n);file.read((char*)v.data(),n*sizeof(VectorCut));if(!file)throw std::runtime_error("incomplete adaptive cuts");}
  while(a.read((char*)p.data(),12))anchors.points.push_back(p);
 }
 bool costs(const V&y,int h,const V&p){
   const auto&v=more[ids.at(key(p))];
   for(const auto&cut:v){I m=0,one=0;for(int k=0;k<3;k++){m+=I(cut.w[k])*(y[k]-p[k]);one+=std::abs(cut.w[k]);}
    I up=m+(h+25)*one;
    if(up<I(minL)*cut.cone){++inv;return false;}
    // For any q in the core, the active row inequality is
    // 2B n_i.(q-p) <= t_i |q-p|^2. A support vector with
    // w.n_i >= rate*t_i bounds all positive decompositions of v.
    if(cut.rate>0&&up<I(98000)*cut.rate){++pre;return false;}
   }return true;
 }
 void refine(V y,int h,int depth,std::ofstream&cat){
  visits++;I dh=sqrtup(3*sq(h)),ns=INT64_MAX;V anchor{};
  anchors.nearest(y,0,ns,anchor);safe.nearest(y,0,ns,anchor);
  if(minL>dh&&ns<sq(minL-dh)){lvl++;return;}
  std::vector<V>candidates;collect(y,h,0,anchor,candidates);tot+=candidates.size();
  std::vector<V>keep;for(V p:candidates)if(costs(y,h,p))keep.push_back(p);
  if(keep.empty()){clear++;return;}I rad=0,m=price(keep,y,h,rad);if(m>=2*R){dirproof++;return;}
  if(depth>0){int nh=h/2;if(2*nh!=h)throw std::runtime_error("misaligned child");for(int j=0;j<8;j++){V z=y;for(int i=0;i<3;i++)z[i]+=((j>>i)&1)?nh:-nh;refine(z,nh,depth-1,cat);}return;}
  ++und;global=std::min(global,m);most=std::max(most,rad);int rec[]={y[0],y[1],y[2],h,int(m),int(rad),int(keep.size())};cat.write((char*)rec,sizeof(rec));
  if(m<90000&&prev<8){++prev;std::cout<<"weak_actual_candidates "<<y[0]<<" "<<y[1]<<" "<<y[2]<<" width "<<h<<" lower "<<m<<" count "<<keep.size()<<" anchor "<<anchor[0]<<" "<<anchor[1]<<" "<<anchor[2]<<std::endl;}
 }
};
int main(int argc,char**argv){
 if(argc!=12)return 1;Detail v;v.read(argv[1]);v.addbank(argv[2]);v.addbank(argv[3]);v.buildexc();v.more.resize(v.raw.size());v.get(argv[4],argv[5]);v.get(argv[6],argv[7]);if(v.anchors.points.empty())throw std::runtime_error("no new anchors");v.anchors.build(0,v.anchors.points.size());
 std::ifstream prior(argv[8],std::ios::binary);std::ofstream out(argv[9],std::ios::binary);int pair[7],count=0,work=0,slab=std::stoi(argv[10]),depth=std::stoi(argv[11]);
 while(prior.read((char*)pair,sizeof(pair))){if(pair[3]!=600)throw std::runtime_error("invalid radius");if((count++%6)==slab){work++;v.refine({pair[0],pair[1],pair[2]},pair[3],depth,out);}}
 if(count!=2838||!work)throw std::runtime_error("wrong retained cells");std::cout<<"actual_local_refinement "<<slab<<" parents "<<work<<" reached "<<v.visits<<" new_anchor_nodes "<<v.anchors.points.size()<<" proven_off_level "<<v.lvl<<" earlier_candidate_count "<<v.tot<<" cone_rejected "<<v.inv<<" directional_prepaid "<<v.pre<<" no_multiple "<<v.clear<<" local_radius_paid "<<v.dirproof<<" remaining "<<v.und<<" lower_projection "<<v.global<<" maximum_foot_radius "<<v.most<<std::endl;
}
#endif
