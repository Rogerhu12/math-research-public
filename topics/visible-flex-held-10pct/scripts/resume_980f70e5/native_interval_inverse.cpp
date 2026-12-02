// Directed endpoint checks for the complete finite native shooting matrix.
#include <algorithm>
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
#pragma STDC FENV_ACCESS ON
using Real=long double;
using Vec=std::vector<Real>;
static_assert(LDBL_MANT_DIG==64 && DBL_MANT_DIG==53 && LDBL_MAX_EXP==16384);
static_assert(std::numeric_limits<Real>::is_iec559 && std::numeric_limits<double>::is_iec559);
void require(bool ok){if(!ok)throw std::runtime_error("finite interval inverse certificate rejected");}
void direction(int mode){require(std::fesetround(mode)==0);}
void check_arithmetic(){
 volatile Real x=1.L,y=std::ldexp(1.L,-64);
 direction(FE_DOWNWARD);volatile Real l=x+y;
 direction(FE_UPWARD);volatile Real h=x+y;
 require(l==1.L && h==std::nextafter(1.L,2.L));
}
struct Interval{Real l,h;};
struct Matrix{
 int r,c;std::vector<Interval> v;
 Matrix(int rows,int cols):r(rows),c(cols),v(rows*cols,{0,0}){}
 Interval& at(int i,int j){return v[i*c+j];}
 Interval at(int i,int j)const{return v[i*c+j];}
};
struct Nonnegative{
 int r,c;Vec v;
 Nonnegative(int rows=0,int cols=0):r(rows),c(cols),v(rows*cols){}
 Vec times(const Vec& x)const{
  require(c==int(x.size()));Vec y(r);
  for(int i=0;i<r;i++)for(int j=0;j<c;j++)y[i]+=v[i*c+j]*x[j];
  return y;
 }
};
Matrix unit(int m){Matrix a(m,m);for(int i=0;i<m;i++)a.at(i,i)={1,1};return a;}
Nonnegative absolute(const Matrix& a){Nonnegative b(a.r,a.c);for(size_t i=0;i<a.v.size();i++){
 auto x=a.v[i];require(std::isfinite(x.l)&&std::isfinite(x.h)&&x.l<=x.h);b.v[i]=std::max(-x.l,x.h);
 }return b;}
Matrix product(const Matrix& a,const Matrix& b){
 require(a.c==b.r);Matrix out(a.r,b.c);
 for(bool up:{false,true}){
  direction(up?FE_UPWARD:FE_DOWNWARD);
  for(int i=0;i<a.r;i++)for(int j=0;j<b.c;j++){
   Real sum=0;
   for(int k=0;k<a.c;k++){
    auto x=a.at(i,k),y=b.at(k,j);
    Real aa=x.l*y.l,ab=x.l*y.h,ba=x.h*y.l,bb=x.h*y.h;
    sum+=up?std::max(std::max(aa,ab),std::max(ba,bb)):std::min(std::min(aa,ab),std::min(ba,bb));
   }
   if(up)out.at(i,j).h=sum;else out.at(i,j).l=sum;
  }
 }
 return out;
}
Matrix difference(const Matrix& a,const Matrix& b){
 require(a.r==b.r&&a.c==b.c);Matrix out(a.r,a.c);
 direction(FE_DOWNWARD);for(size_t k=0;k<a.v.size();k++)out.v[k].l=a.v[k].l-b.v[k].h;
 direction(FE_UPWARD);for(size_t k=0;k<a.v.size();k++)out.v[k].h=a.v[k].h-b.v[k].l;
 return out;
}
using Indices=std::vector<int32_t>;
Matrix slice(const Matrix& a,const Indices& rows,const Indices& cols){
 Matrix b(rows.size(),cols.size());for(int i=0;i<b.r;i++)for(int j=0;j<b.c;j++)b.at(i,j)=a.at(rows[i],cols[j]);return b;
}
Vec plus(Vec a,const Vec& b){require(a.size()==b.size());for(size_t i=0;i<a.size();i++)a[i]+=b[i];return a;}
Vec plus_scaled(Vec a,const Vec& b,Real z){require(a.size()==b.size());for(size_t i=0;i<a.size();i++)a[i]+=b[i]*z;return a;}
Real peak(const Vec& v){Real max=0;for(Real t:v){require(t>=0&&std::isfinite(t));max=std::max(max,t);}return max;}
Real peak(const std::vector<Vec>& v){Real p=0;for(const auto& row:v)p=std::max(p,peak(row));return p;}
template<class T>std::vector<T> read_raw(std::istream& in,int n){std::vector<T> a(n);in.read(reinterpret_cast<char*>(a.data()),n*sizeof(T));require(bool(in));return a;}
Matrix read_matrix(std::istream& in,int r,int c){auto v=read_raw<double>(in,r*c);Matrix a(r,c);for(int i=0;i<r*c;i++){
 require(std::isfinite(v[i]));a.v[i]={v[i],v[i]};}return a;}
struct Block{Nonnegative s,e,v,u,h;};
struct Frame{Indices p,q;Matrix b;Nonnegative r;Frame(int m):b(2*m,m){};};
int main(int argc,char** argv){
 require(argc==3);check_arithmetic();std::ifstream in(argv[1],std::ios::binary);require(bool(in));
 auto dimensions=read_raw<int32_t>(in,2);int n=dimensions[0],m=dimensions[1];require(n>0&&n<=4608&&m>0&&m<=128);int k=2*m;
 auto far=read_raw<double>(in,m),scales=read_raw<double>(in,n+1);
 for(auto s:scales)require(std::isfinite(s)&&s>0);
 Vec d(k,1);for(int j=0;j<m;j++){require(std::isfinite(far[j]));d[m+j]=std::max(1.L,std::abs(Real(far[j])));}
 Indices modes(m),all(k);for(int j=0;j<m;j++)modes[j]=j;for(int j=0;j<k;j++)all[j]=j;
 std::vector<Frame> frame;frame.reserve(n+1);
 for(int i=0;i<=n;i++){
  frame.emplace_back(m);auto &f=frame.back();f.p=read_raw<int32_t>(in,m);f.b=read_matrix(in,k,m);
  std::vector<bool> seen(k,false);for(int j:f.p){require(j>=0&&j<k&&!seen[j]);seen[j]=true;}
  for(int j=0;j<k;j++)if(!seen[j])f.q.push_back(j);
  for(int a=0;a<m;a++)for(int b=0;b<m;b++)require(f.b.at(f.p[a],b).l==(a==b));
  f.r=absolute(slice(f.b,f.q,modes));
 }
 require(frame[0].p==modes&&frame[n].p==modes);
 for(int j=0;j<m;j++)for(int b=0;b<m;b++){
  Real target=j==b?(std::abs(far[j])<=1?Real(far[j]):std::copysign(1.L,Real(far[j]))):0;
  require(frame[n].b.at(m+j,b).l==target);
 }
 std::vector<Block> block(n);std::vector<Vec> bnd(n+1);Vec ones(m,1),zero(m,0);
 Matrix identity=unit(m);Real left_residual=0;
 for(int i=0;i<n;i++){
  auto orig=read_matrix(in,k,k),iv=read_matrix(in,m,m);Matrix a(k,k);auto &f=frame[i],&next=frame[i+1];
  // These four operations multiply by positive factors. Apply each directed rounding to the whole expression.
  for(bool up:{false,true}){
   direction(up?FE_UPWARD:FE_DOWNWARD);
   for(int l=0;l<k;l++)for(int j=0;j<k;j++){
    Real t=orig.at(l,j).l*d[j]/d[l]*Real(scales[i+1])/Real(scales[i]);
    if(up)a.at(l,j).h=t;else a.at(l,j).l=t;
   }
  }
  auto ab=product(a,next.b),c=slice(ab,f.p,modes),dd=slice(a,f.p,next.q),r=slice(f.b,f.q,modes);
  auto s=difference(slice(a,f.q,next.q),product(r,dd));
  auto e=difference(slice(ab,f.q,modes),product(r,c));
  auto h=difference(identity,product(iv,c));auto u=product(iv,dd);
  block[i]={absolute(s),absolute(e),absolute(iv),absolute(u),absolute(h)};
  direction(FE_UPWARD); left_residual=std::max(left_residual,peak(block[i].h.times(ones)));
 }
 auto claim=read_matrix(in,m,m);require(in.peek()==std::char_traits<char>::eof());
 direction(FE_UPWARD);
 std::vector<Vec>wk(n+1),wf(n+1),ck(n+1),cf(n+1),base(n+1),we(n+1),ce(n+1);
 wk[n]=zero;wf[n]=ones;
 for(int i=n-1;i>=0;i--){auto&t=block[i];wk[i]=plus(t.s.times(wk[i+1]),t.e.times(ones));
  wf[i]=plus(plus(t.s.times(wf[i+1]),frame[i].r.times(ones)),ones);}
 ck[0]=zero;cf[0]=ones;base[0]=ones;
 for(int i=0;i<n;i++){auto&t=block[i];ck[i+1]=plus(plus(t.v.times(ck[i]),t.u.times(wk[i+1])),t.h.times(ones));
  cf[i+1]=plus(plus(t.v.times(cf[i]),t.u.times(wf[i+1])),t.v.times(ones));base[i+1]=t.v.times(base[i]);}
 Real kap=peak(ck);require(kap<1&&left_residual<1);
 direction(FE_DOWNWARD);Real gap=1.L-kap;require(gap>0);
 direction(FE_UPWARD);Real mc=peak(cf)/gap,ysize=0,native_size=0;
 for(int i=0;i<=n;i++){
  Vec cc=plus_scaled(cf[i],ck[i],mc),ww=plus_scaled(wf[i],wk[i],mc);
  Vec rows=plus(frame[i].r.times(cc),ww);ysize=std::max({ysize,peak(cc),peak(rows)});
  for(int j=0;j<m;j++)native_size=std::max({native_size,cc[j]*d[frame[i].p[j]],rows[j]*d[frame[i].q[j]]});
 }
 we[n]=zero;for(int i=n-1;i>=0;i--)we[i]=plus(block[i].s.times(we[i+1]),block[i].e.times(base[i+1]));
 ce[0]=zero;for(int i=0;i<n;i++){auto&t=block[i];ce[i+1]=plus(plus(t.v.times(ce[i]),t.u.times(we[i+1])),t.h.times(base[i+1]));}
 Real cerror=peak(ce)/gap;Vec cut=plus_scaled(we[0],wk[0],cerror);
 Matrix dm(m,m);for(int j=0;j<m;j++)dm.at(j,j)={d[m+j],d[m+j]};
 auto diff=absolute(difference(product(dm,slice(frame[0].b,frame[0].q,modes)),claim));direction(FE_UPWARD);
 auto rows=diff.times(ones);for(int j=0;j<m;j++)rows[j]+=d[m+j]*cut[j];
 // Cast bounds upward before printing a round-trippable binary64 in hexadecimal.
 std::ofstream out(argv[2]);require(bool(out));out<<std::hexfloat;
 for(Real v:{left_residual,kap,mc,ysize,native_size,cerror,peak(rows)}){require(std::isfinite(v)&&v>=0);out<<static_cast<double>(v)<<'\n';}
 for(Real v:rows)out<<static_cast<double>(v)<<'\n';
 require(bool(out));
}
