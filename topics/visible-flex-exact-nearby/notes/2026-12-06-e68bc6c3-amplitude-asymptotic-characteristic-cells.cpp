/* Dyadic interval enclosure of original-material characteristic rectangles for a hyperboloid metric. C++20. */
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using i64=std::int64_t;using i128=__int128_t;
constexpr int bits=40;constexpr i64 one=i64(1)<<bits;
struct I {i64 l,h;};
I exact(i64 a){return {a*one,a*one};}
I rat(i64 a,i64 b){i128 x=i128(a)*one; return {i64(x/b-(x%b<0)),i64(x/b+(x%b>0))};}
i64 fit(i128 x){if(x>std::numeric_limits<i64>::max()||x< -i128(std::numeric_limits<i64>::max()))throw std::runtime_error("fixed-point range");return static_cast<i64>(x);}
I operator+(I a,I b){return {fit(i128(a.l)+b.l),fit(i128(a.h)+b.h)};}
I operator-(I a){return {-a.h,-a.l};} I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){i128 x=i128(a.l)*b.l,y=i128(a.l)*b.h,z=i128(a.h)*b.l,v=i128(a.h)*b.h;return {fit(std::min({x,y,z,v})>>bits),fit(-((-std::max({x,y,z,v}))>>bits))};}
I inv(I a){if(a.l<=0)throw std::runtime_error("divisor");auto q=i128(one)*one;return {fit(q/a.h),fit((q+a.l-1)/a.l)};}
I operator/(I a,I b){return a*inv(b);}I sq(I a){if(a.l>=0||a.h<=0)return a*a;return {0,std::max((a*a).h,i64(0))};}
I hull(I a,I b){return {std::min(a.l,b.l),std::max(a.h,b.h)};}I bar(I a,I b){auto v=I{std::max(a.l,b.l),std::min(a.h,b.h)};if(v.h<v.l) throw std::runtime_error("intersection");return v;}
i64 mag(I a){return std::max(std::abs(a.l),std::abs(a.h));}
bool sub(I a,I b){return a.l>=b.l&&a.h<=b.h;}
i64 isqrt(i128 a){if(a<0)throw std::runtime_error("sqrt");auto x=i64(std::sqrt((long double)a));while(i128(x+1)*(x+1)<=a)++x;while(i128(x)*x>a)--x;return x;}
I root(I a){return {isqrt(i128(a.l)*one),isqrt(i128(a.h)*one)+1};}
I pad(I a,i64 n){return {fit(i128(a.l)-n),fit(i128(a.h)+n)};}
double v(i64 n){return double(n)/one;}
using S=std::array<I,7>;enum Coord{sa,ca,vv,sb,cb,rr,chi};
struct edge {std::array<I,4>A,B;};
const I z=exact(0),o=exact(1),two=exact(2),pi=I{3454217652357LL,3454217652358LL}; // floor/ceil 2^40 pi checked below
I X0,Y0,C0;const I lim=rat(3,10);
struct Vec{S f;I secondChi;I sd;};
void point(I X,I& xx,I& yy,I& g){if(mag(X)>lim.h)throw std::runtime_error("chi box");
 I x2=sq(X),co=pad(o+x2*(rat(-1,2)+x2*(rat(1,24)+x2*(rat(-1,720)+x2*rat(1,40320)))),256);
 I sn=pad(X*(o+x2*(rat(-1,6)+x2*(rat(1,120)+x2*rat(-1,5040)))),256);
 xx=X0*co+Y0*sn;yy=Y0*co-X0*sn;g=xx*yy/(o+sq(xx));
}
Vec field(const S& y){I a=y[sa],b=y[sb],c=y[ca],d=y[cb],r=y[rr],l=y[vv],x,w,g;point(y[chi],x,w,g);
 I cd=c*d+a*b,sd=a*d-c*b,plus=a*d+c*b;
 // f_beta/g = sin(beta) cos(2 alpha), f_alpha/g = sin(alpha) cos(2 beta).
 I fb=b*(two*sq(c)-o),fa=a*(two*sq(d)-o);
 I V=two*a*cd*plus+c*(two*sq(c)-o),W=two*b*cd*plus+d*(two*sq(d)-o),RG=r*g,LG=l*g,RLG=r*LG;
 I da=RG*fb,db=LG*fa;
 return {{{da*c,-da*a,RLG*W,db*d,-db*b,RLG*V,r*d}},l*c,sd};
}
struct info{I q,shape,sd,S,P;};
info geom(const S& y){I sa1=y[sa],ca1=y[ca],sb1=y[sb],cb1=y[cb],x,yy,g;point(y[chi],x,yy,g);I qrad=inv(root(o+sq(x))),c=yy*qrad,sd=sa1*cb1-ca1*sb1;
 if(sd.l<=0)return {{-100*one,100*one},{0,100*one},sd,{-100*one,100*one},{-100*one,100*one}};
 I weight=two*qrad/sd,Q=weight*ca1*cb1,trace=weight*(ca1*cb1+sq(c)*sa1*sb1),kap=qrad*c;
 I w=I{rat(15753619,10000000).l,rat(15753621,10000000).h}*Y0/yy;
 I T={0,mag(trace)};return {Q,(T+root(sq(T)+exact(4)*sq(kap)))/(two*w),sd,weight*sq(c)*sa1*sb1,kap*(sa1*cb1+ca1*sb1)/sd};
}
std::pair<edge,S> cell(const edge& start,I hx,I hy,bool diagonal){
 S y={start.A[0],start.A[1],start.A[2],start.B[0],start.B[1],start.B[2],start.A[3]};
 auto init=y;I dhx{0,hx.h},dhy{0,hy.h};I unit{-one,one};Vec f;
 for(int k=0;;k++){
    f=field(y);S q;bool fits=true;for(int i=0;i<7;i++){I dt=(i<3||i==chi)?dhx:dhy;q[i]=init[i]+dt*f.f[i];if(i==sa||i==ca||i==sb||i==cb)q[i]=bar(q[i],unit);if(!sub(q[i],y[i]))fits=false;}
    if(fits)break;if(k==12)throw std::runtime_error("rough box");for(int i=0;i<7;i++){auto n=hull(q[i],y[i]);i64 m=mag(((i<3||i==chi)?dhx:dhy)*f.f[i])/5+64;y[i]=pad(n,m);if(i==sa||i==ca||i==sb||i==cb)y[i]=bar(y[i],unit);if(mag(y[i])>100*one)throw std::runtime_error("wide rough box");}
 }
 // The second chi transport is compatible with the first by the coordinate mixed derivatives.
 y[chi]=bar(y[chi],start.B[3]+dhy*f.secondChi);f=field(y);edge end;
 I dx=diagonal?dhx:hx,dy=diagonal?dhy:hy;
 for(int i=0;i<3;i++){end.A[i]=start.A[i]+dx*f.f[i];end.B[i]=start.B[i]+dy*f.f[i+3];if(i<2){end.A[i]=bar(end.A[i],unit);end.B[i]=bar(end.B[i],unit);}}
 end.A[3]=bar(start.A[3]+dx*f.f[chi],y[chi]);end.B[3]=bar(start.B[3]+dy*f.secondChi,y[chi]);return {end,y};
}
int main(int argc,char**argv){std::ifstream in(argv[1]);int N,M;in>>N>>M;if(N<32||M<N)return 2;int layers=argc>2?std::stoi(argv[2]):N/12;
 I oldcap=rat(39,100),t=rat(14901177,500000000),U=inv(root(rat(17,5)))+sq(oldcap)*t,qr=root(o-sq(U));C0=oldcap/qr;X0=U/qr;Y0=C0/qr;
 // 3141592653589793/10^15 < pi < 3141592653589794/10^15.
 if(pi.l>rat(3141592653589793LL,1000000000000000LL).l||pi.h<rat(3141592653589794LL,1000000000000000LL).h)throw std::runtime_error("pi enclosure");
 std::vector<char> oldA(N),oldB(N),newA(N),newB(N);bool terminal=false; std::vector<edge> fs(N),nx(N);std::vector<I> h(N);
 for(int i=0;i<N;i++){int j,k;I A,B;in>>j>>k>>A.l>>A.h>>B.l>>B.h;if(!in||k<=j||A.l<=B.h)return 3;
 h[i]=pi*rat(k-j,2*M); I da=root(sq(A)+sq(C0)),db=root(sq(B)+sq(C0));
 I ca0=C0/da,sa0=A/da,cb0=C0/db,sb0=B/db;
 // Margin-conserving original-label densities, with no reparameterization error.
 I r=db/(A-B),l=da/(A-B);fs[i].A={sa0,ca0,l,z};fs[i].B={sb0,cb0,r,z};}
 i64 best=100*one,wb=0,sd=100*one,maxk=0;int wi=0,wl=0;I target=rat(3,100);i64 low=0,allX=0,minQ=100*one,maxSP=-100*one,maxP=0,maxSm=0;
 for(int lev=0;lev<=layers;lev++){low=100*one;allX=0;for(int j=0;j<N;j++){
  edge st=lev?edge{fs[j].A,fs[(j+1)%N].B}:fs[j];auto [out,y]=cell(st,h[(j+lev)%N],h[j],lev==0);nx[j]=out;
  low=std::min({low,out.A[3].l,out.B[3].l});allX=std::max({allX,out.A[3].h,out.B[3].h});
  info info=geom(y);sd=std::min(sd,info.sd.l);if(y[chi].l<=target.h){maxk=std::max(maxk,info.shape.h);minQ=std::min(minQ,info.q.l);maxSP=std::max(maxSP,info.S.h);maxP=std::max(maxP,mag(info.P));maxSm=std::max(maxSm,mag(info.S));}
  newA[j]=info.q.h<rat(-1,1000).l&&(oldA[j]||st.A[3].h<target.l);newB[j]=info.q.h<rat(-1,1000).l&&(oldB[(j+1)%N]||st.B[3].h<target.l);if((newA[j]&&out.A[3].l>target.h)||(newB[j]&&out.B[3].l>target.h))terminal=true;
  if(y[chi].h<target.l&&info.q.h<best){best=info.q.h;wi=j;wl=lev;wb=y[chi].h;}
 }
 fs.swap(nx);oldA.swap(newA);oldB.swap(newB);if(lev%(std::max(1,N/128))==0||low>target.h||lev==layers){std::cout<<lev<<" outer "<<v(low)<<" "<<v(allX)<<" sin "<<v(sd)<<" K "<<v(maxk)<<" qWitness "<<v(best)<<" at "<<wi<<","<<wl<<" below "<<v(wb)<<" terminal "<<terminal<<" Qlo "<<v(minQ)<<" Splus "<<v(maxSP)<<" Pabs "<<v(maxP)<<" Sabs "<<v(maxSm)<<std::endl;}
 if(sd<=0)throw std::runtime_error("coordinate separation");if(low>target.h){if(terminal&&best<rat(-1,1000).l&&maxk<rat(430,100).l&&sd>rat(85,1000).h&&minQ>rat(-15,1000).h&&maxSP<rat(304,1000).l&&maxP<rat(1418,1000).l&&maxSm<rat(4196,1000).l)return 0;return 4;}
 }return 5;
}
