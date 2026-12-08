#ifdef EXACT_VOXEL_DIAMETER
// Computing exact farthest pairs of an integer voxel cover. Bounding boxes only overestimate.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <vector>
using I=long long;using V=std::array<int,3>;
struct Node{V lo,hi;int a,b,left=-1,right=-1;};
struct Far{
 std::vector<V>v;std::vector<Node>t;I goal=0,nodes=0,pts=0;V first{},last{};int extra=1;
 int build(int a,int b){V lo=v[a],hi=lo;for(int j=0;j<3;j++)for(int i=a+1;i<b;i++){lo[j]=std::min(lo[j],v[i][j]);hi[j]=std::max(hi[j],v[i][j]);}int m=t.size(),dim=0;t.push_back({lo,hi,a,b});for(int j=1;j<3;j++)if(hi[j]-lo[j]>hi[dim]-lo[dim])dim=j;
  if(b-a>12){int cut=(a+b)/2;std::nth_element(v.begin()+a,v.begin()+cut,v.begin()+b,[=](const V&x,const V&y){return x[dim]<y[dim];});int l=build(a,cut),r=build(cut,b);t[m].left=l;t[m].right=r;}return m;}
 void consider(V a,V b){I g=0;for(int j=0;j<3;j++){I d=std::abs(a[j]-b[j])+extra;g+=d*d;}++pts;if(g>goal){goal=g;first=a;last=b;}}
 I bound(const Node&a,const Node&b){I g=0;for(int j=0;j<3;j++){I d=std::max(a.hi[j]-b.lo[j],b.hi[j]-a.lo[j])+extra;g+=d*d;}return g;}
 void search(int x,int y){++nodes;const auto&a=t[x],&b=t[y];if(bound(a,b)<=goal)return;
  if(a.left<0&&b.left<0){for(int i=a.a;i<a.b;i++)for(int j=b.a;j<b.b;j++)consider(v[i],v[j]);return;}
  if(x==y){search(a.left,a.right);search(a.left,a.left);search(a.right,a.right);return;}
  if(b.left<0||(a.left>=0&&a.b-a.a>=b.b-b.a)){int l=a.left,r=a.right;if(bound(t[l],b)<bound(t[r],b))std::swap(l,r);search(l,y);search(r,y);}
  else{int l=b.left,r=b.right;if(bound(a,t[l])<bound(a,t[r]))std::swap(l,r);search(x,l);search(x,r);}
 }
};
int main(int argc,char**argv){
 if(argc!=3)return 1;std::ifstream in(argv[1]);Far f;f.extra=std::stoi(argv[2]);V p;while(in>>p[0]>>p[1]>>p[2])f.v.push_back(p);if(f.v.empty())return 2;
 f.build(0,f.v.size());for(unsigned i=0;i<f.v.size();i+=50)for(unsigned j=0;j<f.v.size();j+=103)f.consider(f.v[i],f.v[j]);f.search(0,0);
 std::cout<<"columns_endpoints "<<f.v.size()<<" exact_squared_grid_diameter "<<f.goal<<" extra "<<f.extra<<" pair_nodes "<<f.nodes<<" point_tests "<<f.pts<<" witnesses";for(auto q:{f.first,f.last})for(int u:q)std::cout<<" "<<u;std::cout<<"\n";
}

#else
// Directed feature octree. Floating vectors below only propose separating directions.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <map>
#include <sstream>
#include <vector>
using I=long long; using W=__int128_t;
using V=std::array<I,3>; using D=std::array<double,3>;
constexpr I U=10000000,B=9800000,R=4900000,L=19200000;
const V O={800000,-19650000,5250000},M={-672071,-15809357,13798040};
const std::array<I,8> tests={4820000,4700000,4500000,4200000,3500000,2500000,1200000,0};
V minusv(V a,V b){for(int k=0;k<3;k++)a[k]-=b[k];return a;}
I prod(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
I ceilq(W a,W b){return (I)((a+b-1)/b);}
I rootlo(I v){I x=std::sqrt((long double)v);while(W(x+1)*(x+1)<=v)++x;while(W(x)*x>v)--x;return x;}
I rootup(I v){I x=rootlo(v);return x+(x*x!=v);}
I norm(V a){return rootup(prod(a,a));}
I rounded(W a,I b){return a>=0?(I)((a+b/2)/b):-(I)((-a+b/2)/b);}
struct Site{V b;I e;V tangent{},inward{};I et=U,ei=U;int edge=-1;I ll=0,hh=0;bool regular=false,hasInward=false;};
struct Node{V c;I rad;int begin,end,left=-1,right=-1;};
struct Bank{std::vector<Site>s;std::vector<Node>n;
 int build(int a,int b){
  V lo=s[a].b,hi=lo;I maxe=0;
  for(int i=a;i<b;i++){maxe=std::max(maxe,s[i].e);for(int j=0;j<3;j++){lo[j]=std::min(lo[j],s[i].b[j]);hi[j]=std::max(hi[j],s[i].b[j]);}}
  V c{},ext{};int dim=0;
  for(int j=0;j<3;j++){c[j]=(lo[j]+hi[j])/2;ext[j]=std::max(c[j]-lo[j],hi[j]-c[j]);if(ext[j]>ext[dim])dim=j;}
  int k=n.size();n.push_back({c,norm(ext)+maxe,a,b});if(b-a<=8)return k;
  int m=(a+b)/2;std::nth_element(s.begin()+a,s.begin()+m,s.begin()+b,[dim](const auto&l,const auto&r){return l.b[dim]<r.b[dim];});
  int left=build(a,m),right=build(m,b);n[k].left=left;n[k].right=right;return k;
 }};
struct Query{V u;I l2,l,low,dh;};
std::pair<V,I> foot(const Query&q,V b){
 I p=std::clamp(prod(q.u,b),I(0),q.l2);V w=b;
 if(q.l2)for(int j=0;j<3;j++)w[j]-=rounded(W(q.u[j])*p,q.l2);
 return {w,p};
}
struct Row{V w;I error,top;int edge;const Site*site;};
struct Stats{I tested=0,outside=0,forbidden=0,vacuous=0,cut=0,covered[9]={},end=0,rowsRejected=0;};
struct Survivor{V p;I h;int level;unsigned featureMask;};
struct Solver{
 Bank edge,whole,witness;struct Frame{V a,er,ea;I ae,ee,te;};std::array<Frame,2> mer{};I secondReject=0,pointBall=0;Stats stat;std::map<unsigned long long,I>clusters;int maxDepth;std::ofstream leaf;
 // All coordinates in the two trees are relative to O. Nearest point rounding has norm error < 1.
 bool inspect(const Bank&bank,int i,const Query&q,bool take,std::vector<Row>&rows){
  const Node&nd=bank.n[i];auto [wc,pc]=foot(q,nd.c);I cc=prod(wc,wc),eps=nd.rad+q.dh+2;
  if(cc>W(B+eps)*(B+eps))return false;
  if(B>eps && cc<W(B-eps)*(B-eps))return true;
  if(nd.left>=0)return inspect(bank,nd.left,q,take,rows)||inspect(bank,nd.right,q,take,rows);
  for(int k=nd.begin;k<nd.end;k++){
   const auto&s=bank.s[k];auto [w,p]=foot(q,s.b);I d2=prod(w,w),unc=s.e+q.dh+2;
   if(d2>W(B+unc)*(B+unc))continue;
   if(B>unc&&d2<W(B-unc)*(B-unc))return true;
   if(!take)continue;
   if(q.low<=0){rows.push_back({w,4*B,U,s.edge,&s});continue;}
   I nb=norm(s.b),e=s.e+2+std::max(q.dh,ceilq(W(nb)*q.dh,q.low));
   I t=std::min<I>(U,ceilq(W(U)*p,q.l2)+ceilq(W(U)*s.e,q.low)+(I)std::min<W>(U,(W(U)*nb*q.dh+W(q.low)*q.low-1)/(W(q.low)*q.low)));
   if(W(prod(w,s.b))+W(norm(s.b))*e < W(B)*(B-s.e) || (t<U && W(prod(w,s.b))-W(norm(s.b))*e > W(B)*(B+s.e))){++stat.rowsRejected;continue;}
   if(s.hasInward && W(prod(w,s.inward))+W(norm(s.inward))*e+W(B)*s.ei<0){++stat.rowsRejected;continue;}
   if(s.regular && W(std::abs(prod(w,s.tangent)))>W(norm(s.tangent))*e+W(B)*s.et){
     ++stat.rowsRejected;continue;
   }

   if(take&&s.regular&&(s.edge==10||s.edge==11)){
    // This rounding edge is a circle with a fixed physical center A in
    // the meridian plane. Every open-parameter closest point satisfies
    // (c-A).T=0 and (c-A).(b-A)>=0. The second inequality is the
    // actual second derivative test for the distance to the full circle.
    const Frame&f=mer[s.edge-10];
    V ub=minusv(s.b,q.u),mb=minusv(ub,q.u);
    I pd=prod(q.u,ub);W loss=W(norm(mb)+q.dh)*q.dh+W(norm(q.u)+q.dh)*s.e;
    bool endpoint=(W(pd)>=loss);
    V cc=endpoint?q.u:minusv(s.b,w);
    I er=endpoint?q.dh:s.e+e;
    V x=minusv(cc,f.a);er+=f.ae;
    I eta=rounded(W(prod(x,f.ea)),U);V xp=x;
    for(int j=0;j<3;j++)xp[j]-=rounded(W(eta)*f.ea[j],U);
    I rounding=3+ceilq(W(3)*norm(x)*f.te,U);
    I projErr=er+rounding;
    if(W(std::abs(prod(xp,s.tangent)))>W(norm(xp))*s.et+W(U)*projErr){
        ++secondReject;continue;
    }
    V rad=minusv(s.b,f.a);
    if(W(prod(xp,rad))+W(norm(xp))*(s.e+f.ae)+W(B)*projErr<0){
        ++secondReject;continue;
    }
   }
   rows.push_back({w,e,t,s.edge,&s});
  }
  return false;
 }
 bool valid(V d,I rad,const V&pm,I dh,bool ambient,const std::vector<Row>&rows){
  I h=norm(d);if(!h)return false;
  if(ambient&&W(prod(d,pm))+W(rootlo(prod(d,d)))*(R+rad)<W(h)*dh)return false;
  for(const auto&r:rows){
   const W target=W(h)*(R+rad)*r.top;
   auto lower=[&](V v)->I{
    I hw=norm(v),cw=prod(v,r.w);W lo=W(cw)-W(hw)*r.error;
    if(r.error<B&&cw>0){
     I crossOne=0;for(int j=0;j<3;j++){int k=(j+1)%3,l=(j+2)%3;crossOne+=std::abs(v[k]*r.w[l]-v[l]*r.w[k]);}
     W n=W(cw)*rootlo(B*B-r.error*r.error)-W(crossOne)*r.error;
     if(n>=0)lo=std::max(lo,n/norm(r.w));
    }return (I)std::max<W>(-W(5000000000000000000LL),lo);
   };
   if(W(U)*lower(d)>=target)continue;
   if(r.error>=B)return false;
   const auto&site=*r.site;
   auto projected=[&](V axis,I coef,I gain,I penalty)->bool{
    V rem=d;for(int j=0;j<3;j++)rem[j]-=rounded(W(coef)*axis[j],U);
    // Component rounding has Euclidean error at most sqrt(3)/2 < 1 in direction units.
    return W(U)*(lower(rem)-B)+W(coef)*gain-W(std::abs(coef))*penalty>=target;
   };
   if(site.regular){
    I coef=rounded(W(U)*prod(d,site.tangent),std::max<I>(1,prod(site.tangent,site.tangent)));
    if(projected(site.tangent,coef,0,B*site.et))continue;
   }
   I k=rounded(W(U)*prod(d,site.b),std::max<I>(1,prod(site.b,site.b)));
   if((k>0||r.top<U)&&projected(site.b,k,B*B,B*site.e))continue;
   return false;
  }
  return true;
 }
 bool direction(const std::vector<Row>&rows,const V&pm,I dh,bool amb,I r,bool detailed=false){
  if(rows.empty())return true;
  D dir{};for(const auto&row:rows)for(int j=0;j<3;j++)dir[j]+=row.w[j];
  auto normalize=[](D&d){double len=std::sqrt(std::inner_product(d.begin(),d.end(),d.begin(),0.0));if(len<1)d={1,0,0};else for(auto&x:d)x/=len;};
  normalize(dir);
  for(int i=0;i<14;i++){
   V d{};for(int j=0;j<3;j++)d[j]=std::llround(U*dir[j]);
   if(valid(d,r,pm,dh,amb,rows))return true;
   double minv=1e10;V worst{};
   for(const auto&row:rows){double slack=std::inner_product(dir.begin(),dir.end(),row.w.begin(),0.)-row.error-double(R+r)*row.top/U;
    if(slack<minv){minv=slack;worst=row.w;}}
   if(amb&&std::inner_product(dir.begin(),dir.end(),pm.begin(),0.)+R+r-dh<minv)worst=pm;
   double nl=std::max<I>(1,norm(worst));double step=.33/(1+.22*i);for(int j=0;j<3;j++)dir[j]+=step*worst[j]/nl;normalize(dir);
  }
  if(!detailed)return false;
  // Finite candidates locate a feasible spherical-cap intersection; valid() alone certifies it.
  struct Approx{D a;double t,v;};std::vector<Approx>active;
  for(const auto&row:rows){
   if(row.error>=B)continue;double ell=std::sqrt(double(prod(row.w,row.w)));if(ell<1)continue;
   D a{};for(int j=0;j<3;j++)a[j]=row.w[j]/ell;
   double delta=std::min(1.,double(row.error)/B),threshold=std::min(1.,double(R+r)*row.top/(double(U)*B));
   double cs=threshold*std::sqrt(1-delta*delta)+delta*std::sqrt(1-threshold*threshold);
   if(std::acos(threshold)<std::asin(delta))cs=1.;
   active.push_back({a,cs,std::inner_product(dir.begin(),dir.end(),a.begin(),0.)-cs});
  }
  if(amb){double z=std::sqrt(double(prod(pm,pm)));if(z>0){D a{};for(int j=0;j<3;j++)a[j]=pm[j]/z;double t=(dh-R-r)/z;active.push_back({a,t,std::inner_product(dir.begin(),dir.end(),a.begin(),0.)-t});}}
  std::sort(active.begin(),active.end(),[](auto&a,auto&b){return a.v<b.v;});
  std::vector<Approx>pars;for(auto s:active){bool near=false;for(auto t:pars)if(std::inner_product(s.a.begin(),s.a.end(),t.a.begin(),0.)>.99995&&std::abs(s.t-t.t)<.001)near=true;if(!near)pars.push_back(s);if(pars.size()==8)break;}
  auto testD=[&](D v){V d{};for(int i=0;i<3;i++)d[i]=std::llround(v[i]*U);return valid(d,r,pm,dh,amb,rows);};
  for(unsigned i=0;i<pars.size();i++){
   if(testD(pars[i].a))return true;
   for(unsigned j=0;j<i;j++){
    const auto&x=pars[i];const auto&y=pars[j];double z=std::inner_product(x.a.begin(),x.a.end(),y.a.begin(),0.);double den=1-z*z;if(den<1e-10)continue;
    double A=(x.t-z*y.t)/den,C=(y.t-z*x.t)/den;D mid{},cr{};
    for(int k=0;k<3;k++){mid[k]=A*x.a[k]+C*y.a[k];cr[k]=x.a[(k+1)%3]*y.a[(k+2)%3]-x.a[(k+2)%3]*y.a[(k+1)%3];}
    double rem=1-std::inner_product(mid.begin(),mid.end(),mid.begin(),0.);if(rem<-.000001)continue;
    double d=std::sqrt(std::max(0.,rem)/den);for(double sign:{-1.,1.}){D u=mid;for(int k=0;k<3;k++)u[k]+=sign*d*cr[k];if(testD(u))return true;}
   }
  }
  return false;
 }
// Additional same-foot constraints used only on the stored unresolved complete cover.
bool disjoint(const Site&a,const Site&b){
 I ar=B+a.e,br=B+b.e,aa=prod(a.b,a.b)-ar*ar,bb=prod(b.b,b.b)-br*br,x=prod(a.b,b.b)+ar*br;
 return aa>0&&bb>0&&(x<0||W(x)*x<W(aa)*bb);
}
bool ballTest(const std::vector<Row>&rows,const V&p0,const Query&q,I rad,bool ambient){
 if(rows.empty())return true;
 // A common direction may depend on the actual center in the cube.
 // The residual of projection onto any fixed closed segment is nonexpansive in its source.
 V lo=rows[0].site->b,hi=lo;for(const auto&row:rows)for(int j=0;j<3;j++){lo[j]=std::min(lo[j],row.site->b[j]);hi[j]=std::max(hi[j],row.site->b[j]);}
 V mid{};for(int j=0;j<3;j++)mid[j]=(lo[j]+hi[j])/2;
 auto check=[&](V cc){
  if(ambient){auto [ww,pr]=foot(q,cc);const I om=norm(ww),dn=q.low<=0?4*B:2+std::max(q.dh,ceilq(W(norm(cc))*q.dh,q.low)); V pm=minusv(p0,M);
   if(om<=dn || W(prod(ww,pm))-W(norm(pm))*dn + W(R+rad)*(rootlo(prod(ww,ww))-dn) < W(om+dn)*q.dh)return false;}
  for(const auto&row:rows){I d=norm(minusv(cc,row.site->b))+row.site->e;
   if(d>=B||W(U)*U*(B*B-d*d)<W(R+rad)*(R+rad)*row.top*row.top)return false;
  }return true;};
 if(check(mid))return true;
 // Weighted enclosing-ball trials. Every accept reuses the integer certificate above.
 D c{};for(int j=0;j<3;j++)c[j]=mid[j];
 for(int it=0;it<10;it++){
  double most=-1e20;const Site*far=nullptr;
  for(const auto&row:rows){double dist=0;for(int j=0;j<3;j++)dist+=(row.site->b[j]-c[j])*(row.site->b[j]-c[j]);double lim=std::sqrt(std::max(0.,double(B*B)-std::pow(double(R+rad)*row.top/U,2)))-row.site->e;
    double v=std::sqrt(dist)-lim;if(v>most){most=v;far=row.site;}}
  for(int j=0;j<3;j++){c[j]+=(far->b[j]-c[j])/(2+it);mid[j]=std::llround(c[j]);}
  if(check(mid))return true;
 }return false;
}

 bool solveGroup(const std::vector<Row>&g,V p,const Query&q,V pm,bool amb,I rad){
   return g.empty()||ballTest(g,p,q,rad,amb)||direction(g,pm,q.dh,amb,rad,true);
 }
 bool separatedGroups(const std::vector<Row>&rows,V p,const Query&q,V pm,bool amb,I rad){
   if(solveGroup(rows,p,q,pm,amb,rad))return true;
   std::vector<Row>a,b,both;for(auto row:rows){
    const Site&s=*row.site;bool planar=(s.edge==2||((s.edge==0||s.edge==1)&&s.hh<=-900000));
    if(planar)a.push_back(row);else if(s.edge==20)b.push_back(row);else both.push_back(row);
   }
   if(a.empty()||b.empty())return false;
   // Exact continuum disjunction is verified on the directed centers by the separate BigInt certificate.
   a.insert(a.end(),both.begin(),both.end());b.insert(b.end(),both.begin(),both.end());
   return solveGroup(a,p,q,pm,amb,rad)&&solveGroup(b,p,q,pm,amb,rad);
 }
 void refine(V p,I h,int depth,int maxNew){
   ++stat.tested;V pm=minusv(p,M);I dh=rootup(3*h*h),pm2=prod(pm,pm);
   if(pm2>W(L+dh)*(L+dh)){++stat.outside;return;}
   bool amb=L<=dh||pm2>=W(L-dh)*(L-dh);
   V u=minusv(p,O);I l2=prod(u,u),l=rootlo(l2);Query q{u,l2,l,l-dh,dh};std::vector<Row>rows;
   if(inspect(witness,0,q,false,rows)){++stat.forbidden;++pointBall;return;}
   if(inspect(edge,0,q,true,rows)){++stat.forbidden;return;}
   if(rows.empty()){++stat.vacuous;return;}
   if(inspect(whole,0,q,false,rows)){++stat.forbidden;return;}
   if(separatedGroups(rows,p,q,pm,amb,tests[0])){++stat.covered[0];return;}
   if(depth<maxNew){I hh=h/2;if(2*hh!=h)throw std::runtime_error("noninteger subdivision");
     ++stat.cut;for(int j=0;j<8;j++){V c=p;for(int k=0;k<3;k++)c[k]+=(j>>k&1)?hh:-hh;refine(c,hh,depth+1,maxNew);}return;}
   int lev=1;while(lev<8&&!separatedGroups(rows,p,q,pm,amb,tests[lev]))++lev;
   ++stat.covered[lev];++stat.end;unsigned feat=0;for(auto row:rows)feat|=1u<<row.edge;
   ++clusters[(static_cast<unsigned long long>(lev)<<40)|(static_cast<unsigned long long>(amb)<<39)|feat];
   for(I v:p)leaf.write((const char*)&v,sizeof(I));leaf.write((const char*)&h,sizeof(I));leaf.write((const char*)&lev,sizeof(int));leaf.write((const char*)&feat,sizeof(unsigned));
 }

 void walk(V p,I h,int depth){
  ++stat.tested;V pm=minusv(p,M);I dh=rootup(3*h*h),pm2=prod(pm,pm);
  if(pm2>W(L+dh)*(L+dh)){++stat.outside;return;}
  bool amb=L<=dh||pm2>=W(L-dh)*(L-dh);
  V u=minusv(p,O);I l2=prod(u,u),l=rootlo(l2);
  Query q{u,l2,l,l-dh,dh};std::vector<Row>rows;
  if(inspect(edge,0,q,true,rows)){++stat.forbidden;return;}
  if(rows.empty()){++stat.vacuous;return;}
  if(inspect(whole,0,q,false,rows)){++stat.forbidden;return;}
  if(direction(rows,pm,dh,amb,tests[0],depth==maxDepth)){++stat.covered[0];return;}
  if(depth>=maxDepth){
   int level=1;while(level<(int)tests.size()&&!direction(rows,pm,dh,amb,tests[level],true))++level;
   ++stat.covered[level];++stat.end;unsigned feat=0;for(const auto&row:rows)if(row.edge>=0&&row.edge<32)feat|=1u<<row.edge;
   ++clusters[(static_cast<unsigned long long>(level)<<40)|(static_cast<unsigned long long>(amb)<<39)|feat];
   for(I coord:p)leaf.write((const char*)&coord,sizeof(I));leaf.write((const char*)&h,sizeof(I));leaf.write((const char*)&level,sizeof(int));leaf.write((const char*)&feat,sizeof(unsigned));return;
  }
  ++stat.cut;I nh=h/2;if(2*nh!=h)throw std::runtime_error("octant split lost an integer");
  for(int bits=0;bits<8;bits++){V v=p;for(int j=0;j<3;j++)v[j]+=(bits>>j&1)?nh:-nh;walk(v,nh,depth+1);}
 }
};

int main(int argc,char**argv){
 if(argc!=6)return 2;Solver f;std::ifstream a(argv[1]),fr(argv[2]),prior(argv[3],std::ios::binary);int oct=std::stoi(argv[5]);
 std::string line;while(std::getline(a,line)){std::istringstream in(line);Site x;int reg,inner;if(!(in>>x.b[0]>>x.b[1]>>x.b[2]>>x.e>>x.tangent[0]>>x.tangent[1]>>x.tangent[2]>>x.et>>x.edge>>reg>>x.ll>>x.hh>>x.inward[0]>>x.inward[1]>>x.inward[2]>>x.ei>>inner))throw std::runtime_error("bad edge row");x.regular=reg;x.hasInward=inner;x.b=minusv(x.b,O);f.edge.s.push_back(x);}
 for(auto&z:f.mer){if(!(fr>>z.a[0]>>z.a[1]>>z.a[2]>>z.ae>>z.er[0]>>z.er[1]>>z.er[2]>>z.ee>>z.ea[0]>>z.ea[1]>>z.ea[2]>>z.te))throw std::runtime_error("absent two meridian frames");z.a=minusv(z.a,O);}
 f.edge.build(0,f.edge.s.size());std::ofstream out(argv[4],std::ios::binary);
 std::vector<V> directions;for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)for(int k=-3;k<=3;k++){if(i==0&&j==0&&k==0)continue;if(std::gcd(std::gcd(std::abs(i),std::abs(j)),std::abs(k))!=1)continue;directions.push_back({i*1000,j*1000,k*1000});}
 int nd=directions.size();out.write((char*)&nd,sizeof(nd));for(auto w:directions)for(I n:w){int h=n;out.write((char*)&h,4);}
 I cnt=0;V p;I h;int level;unsigned mask;I total=0;V lo={100000000,100000000,100000000},hi={-100000000,-100000000,-100000000};
 while(prior.read((char*)p.data(),24)){prior.read((char*)&h,8);prior.read((char*)&level,4);prior.read((char*)&mask,4);if(!prior||h!=2500)throw std::runtime_error("invalid last obstacle cube");
  V pm=minusv(p,M),u=minusv(p,O);int hh=h/100;I dh=rootup(3*h*h),l2=prod(u,u),len=rootlo(l2);Query q{u,l2,len,len-dh,dh};
  bool ambient=prod(pm,pm)>=W(L-dh)*(L-dh);std::vector<Row>rows;
  if(f.inspect(f.edge,0,q,true,rows)||rows.empty())throw std::runtime_error("old certified residual was already excluded");
  for(int i=0;i<3;i++){if(pm[i]%100)throw std::runtime_error("retained cell left new integer lattice");int n=pm[i]/100;out.write((char*)&n,4);lo[i]=std::min<I>(lo[i],n-hh);hi[i]=std::max<I>(hi[i],n+hh);}
  std::vector<short>bounds;for(V w:directions){I wn=norm(w),mini=20000;
   for(const Row&row:rows){I lb=prod(w,row.w)-wn*row.error;if(lb<=0){mini=0;break;}mini=std::min(mini,lb/B);}
   if(ambient){I lb=prod(w,pm)-wn*dh;mini=lb>0?std::min(mini,lb/L):0;}
   bounds.push_back(mini);total+=(mini>0);
  }
  out.write((char*)bounds.data(),bounds.size()*sizeof(short));cnt++;
 }
 if(!prior.eof()||cnt!=(oct==2?2:47139))throw std::runtime_error("incomplete last set E");
 std::cout<<"complete_exceptional_foot_boxes "<<cnt<<" rational_support_directions "<<nd<<" strict_cuts "<<total<<" enclosing_box";for(auto x:lo)std::cout<<" "<<x;for(auto x:hi)std::cout<<" "<<x;std::cout<<std::endl;return 0;
}
#endif
