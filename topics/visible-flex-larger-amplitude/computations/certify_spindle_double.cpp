// Certify the entire h=0 double spindle family. Compile with -ffp-contract=off and no fast math.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <stdexcept>
#include <array>
#include <vector>
struct I {double l,h; I(double x=0):l(x),h(x){} I(double a,double b):l(a),h(b){}};
double dn(double x){return std::nextafter(x,-INFINITY);} double up(double x){return std::nextafter(x,INFINITY);}
I operator+(I x,I y){return {dn(x.l+y.l),up(x.h+y.h)};} I operator-(I x){return {-x.h,-x.l};} I operator-(I x,I y){return x+(-y);}
I operator*(I x,I y){double a[]={x.l*y.l,x.h*y.l,x.l*y.h,x.h*y.h};return {dn(*std::min_element(a,a+4)),up(*std::max_element(a,a+4))};}
I operator/(I x,I y){if(y.l<=0) throw std::domain_error("interval denominator");return x*I(dn(1/y.h),up(1/y.l));}
I sq(I x){return {(x.l<=0&&x.h>=0)?0:dn(std::min(x.l*x.l,x.h*x.h)),up(std::max(x.l*x.l,x.h*x.h))};}
I root(I x){if(x.l<0)throw std::domain_error("interval square root");return {dn(std::sqrt(x.l)),up(std::sqrt(x.h))};}
I rat(int n,int d){return I(n)/I(d);} I hull(I x,I y){return {std::min(x.l,y.l),std::max(x.h,y.h)};}
I polytrig(I x,int j){I term=j?x:I(1),s=term,xx=sq(x);for(int k=1;k<=9;k++){term=-term*xx/I((2*k+j)*(2*k+j-1));s=s+term;}I next=-term*xx/I((20+j)*(19+j));return hull(s,s+next);}
I ab(I x){return {0,std::max(-x.l,x.h)};}
const I a0=rat(27,40),a1=a0+rat(1,4096),aa(a0.l,a1.h),R=rat(23,20)+rat(1,1000),cut=rat(-19,200),L=rat(4,25),fac=rat(9,50),xc=cut-L,bend=rat(1,50),q2=rat(-7,4),k=(I(-2)*cut/L+fac)/(I(1)-fac/I(2));
I sn(I t){return sq(t)*(I(3)-I(2)*t);} I p1(I t){return sq(t)*t*(I(1)-t/I(2));}I p2(I t){return sq(sq(t))*(rat(1,4)-t/I(10));}
const I v0=sq(cut)+sq(L)*(k/I(2)-(I(2)+k)*sq(fac)*p2(I(1)));
using A3=std::array<I,3>;using A4=std::array<I,4>;
A3 xv(int region,I t){if(region>=2){I x=region==2?cut*(I(1)-t):a1*t;return {sq(x),I(2)*x,I(2)};}I e=region==0?(I(1)-fac)*t:I(1)-fac+fac*t,u=region==0?I(0):t;return {v0+sq(L)*(-k*sq(e)/I(2)+(I(2)+k)*sq(fac)*p2(u)),L*(-k*e+(I(2)+k)*fac*p1(u)),-k+(I(2)+k)*sn(u)};}
I xr(int region,I t){if(region==0)return xc+L*(I(1)-fac)*t;if(region==1)return xc+L*(I(1)-fac+fac*t);if(region==2)return cut*(I(1)-t);return a1*t;}
A4 center(I u){I s=polytrig(u,1),c=polytrig(u,0),a2=sq(aa),e2=I(1)-a2*sq(s),e=root(e2),J=u/I(2)-s*c/I(2);
 I zl=u-a2*J/(I(1)+root(I(1)-a2)),zh=u-a2*J/I(2),z(zl.l,zh.h);
 return {z,a2*sq(c),I(-2)*a2*s*c/e,I(-2)*a2*((sq(c)-sq(s))/e2+a2*sq(c)*sq(s)/sq(e2))};}
const A4 mouth=center(R);
A4 zpart(int region,I t){if(region==0)return center(R*t);I u=region==1?t:I(1),h=bend*u,d=q2-mouth[3],q=mouth[1]+mouth[2]*h+mouth[3]*sq(h)/I(2)+d*sq(bend)*p2(u),p=mouth[2]+mouth[3]*h+d*bend*p1(u),g=mouth[3]+d*sn(u),z=mouth[0]+h;
 if(region==2){I f=rat(3,20)*t;q=q+p*f+q2*sq(f)/I(2);p=p+q2*f;g=q2;z=z+f;}return {z,q,p,g};}
struct Bounds {double D=0,C=0,H=1e5,G=1e5;long long boxes=0,empty=0;};
int main(int argc,char**argv){int n=argc>1?std::atoi(argv[1]):1024;if(n<16||n>8192||(n&(n-1)))return 2;
 I phi=R/aa;I xmin=aa*polytrig(phi,0);if(xmin.l<=cut.h)return 6;
 if(zpart(2,I(1))[1].h>=0||zpart(2,I(1))[2].h>=0)return 3;
 Bounds out;for(int j=0;j<3;j++)for(int m=0;m<n;m++){I tf(double(m)/n,double(m+1)/n);auto Z=zpart(j,tf);auto [z,q,p,g]=Z;if(j>0&&p.h>=0)return 5;
 for(int i=0;i<4;i++)for(int l=0;l<n;l++){I tx(double(l)/n,double(l+1)/n),x=xr(i,tx);auto [v,d,dd]=xv(i,tx);I yy=q-v;if(yy.h<0){out.empty++;continue;}yy.l=std::max(0.,yy.l);
 I u=sq(d),w=I(4)*yy,h=sq(p),g2=u+w+h;if(g2.l<=0)return 4;I s=root(g2),tr=(dd*(w+h)+I(2)*(u+h)-g*(u+w))/(g2*s),K=(-I(2)*g*u-dd*g*w+I(2)*dd*h)/sq(g2),dis=sq(tr)/I(4)-K;I sroot(0,up(std::sqrt(std::max(0.,dis.h))));
 I c=ab(tr)/I(2)+sroot,r2=sq(x-xc)+yy+sq(z),support=((x-xc)*d+I(2)*yy-z*p)/s;
 out.D=std::max(out.D,(I(2)*root(r2)).h);out.C=std::max(out.C,c.h);out.H=std::min(out.H,support.l);out.G=std::min(out.G,g2.l);out.boxes++;}}
 std::printf("{\"cells_each\":%d,\"surface_boxes\":%lld,\"empty_boxes\":%lld,\"D_upper\":%.14f,\"curvature_upper\":%.14f,\"support_lower\":%.14f,\"gradient_sq_lower\":%.14f}\n",n,out.boxes,out.empty,out.D,out.C,out.H,out.G);
 if(!(out.D<rat(249,100).l&&out.C<rat(25,7).l&&out.H>rat(7,25).h))return 1;
 const I base=rat(23,20),cc=polytrig(base,0),ph=base/aa;
 const I xx0=aa*polytrig(ph,0),xx1=aa*cc,y0=aa*polytrig(ph,1),zz1=center(base)[0];
 const I X=xx1-xx0,Z=zz1-y0;
 if(X.l<=0||Z.l<=0)return 7;
 I marks=root(sq(X)+sq(Z));
 std::printf("{\"eight_mark_RMS_lower\":%.14f}\n",marks.l);
 if(!(marks.l>rat(52,100).h))return 8;return 0;}
