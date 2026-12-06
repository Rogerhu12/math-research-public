// Advance the Gauss-Codazzi evaluate_surface and its Cartesian position from the complete
// diameter of the new unmarked cylindrical disk. The first two row entries are
// L-kappa and M. The next three triples are displacements of X, Xu and Xw
// relative to the exact cylinder. All angles and radial_correction positions are material.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using Row = std::array<double,11>;
constexpr double R=.08858973425077611, A=1.794866829721391, B=2.2800109009609906, C=147.83134292355282, edge=.002, width=.0015;
constexpr double kap=2.8;
struct RadialCorrection {
double dr,dp,r2;};
// Retained 8bb last-span formulas in meridian arclength.
RadialCorrection radial_correction(double s) {
 if(s<=0)return {};
 double z=s/(A+C*edge*edge*edge);
 for(int j=0;j<2;j++){
 double ze=edge+z;
  z-=(z*(A+C*edge*edge*edge+1.5*C*edge*edge*z+C*edge*z*z+C*z*z*z/4)-s)/(A+C*ze*ze*ze);}
 double x=edge+z,t=z/width,v=1-t,az=A+C*x*x*x;
 double f=x*x*x*(B-C*x/4),fp=3*B*x*x-C*x*x*x,fpp=6*B*x-3*C*x*x;
 double g=std::pow(t,5)*(126+t*(-420+t*(540+t*(-315+70*t))));
 double dg=630*std::pow(t*v,4)/width, dd=2520*std::pow(t*v,3)*(1-2*t)/(width*width);
 double dp=(fp*g+f*dg)/az;
 return {f*g,dp,(fpp*g+2*fp*dg+f*dd-3*C*x*x*dp)/(az*az)};
}
struct MetricData{
double q,qu, guu[2],guw[2],gww[2],t,ex,ey;};
// Cartesian Christoffel symbols, K det(g) and its u derivative.
MetricData metric_data(double u,double w) {
 double r=std::hypot(u,w),s=r-R;
 MetricData g{};
 if(s<=0)return g;
 double ex=u/r,ey=w/r;
 RadialCorrection f=radial_correction(s);
 double rr=r+f.dr,lam=1+f.dr/r,h=-(f.dr+rr*f.dp)/(r*r),j=(f.dp-f.dr/r)/rr;
 auto gam=[&](double er1,double et1,double er2,double et2,double *v){
  double x=h*et1*et2,y=j*(et1*er2+et2*er1);
  v[0]=x*ex-y*ey;
  v[1]=x*ey+y*ex;};
 gam(ex,-ey,ex,-ey,g.guu);
 gam(ex,-ey,ey,ex,g.guw);
 gam(ey,ex,ey,ex,g.gww);
 g.q=-f.r2*rr/(r*r);
 double hq=std::min(1e-8,s*.002);
 auto qq=[&](double ss){
 auto a=radial_correction(ss);
 double x=R+ss;
 return -a.r2*(x+a.dr)/(x*x);};
 g.qu=(qq(s+hq)-qq(s-hq))/(2*hq)*ex;
 g.t=(f.dr/r)*(2+f.dr/r);
 g.ex=ex;
 g.ey=ey;
 return g;
}
// Cubic cardinal B-spline and its quadratic-exact coefficient filter.
struct Weights {
double v,d,q;};
Weights cubic_basis(double x){
 double y=std::abs(x),s=x<0?-1:1;
 if(y<1)return {2./3-y*y+.5*y*y*y,(-2*y+1.5*y*y)*s,-2+3*y};
 if(y<2)return {std::pow(2-y,3)/6,-.5*(2-y)*(2-y)*s,2-y};
 return {};
}
Weights quasi_basis(double x){
auto b=cubic_basis(x),l=cubic_basis(x-1),r=cubic_basis(x+1);
return {(8*b.v-l.v-r.v)/6,(8*b.d-l.d-r.d)/6,(8*b.q-l.q-r.q)/6};}
struct MaterialPoint{
double u,w,s,q;
int a,j;};
struct CapMarch {
 double du,dw,S,buffer,w=0;
 int N,ang;
 std::vector<Row> f,k,y,h1,h2,h3,h4,h5;
 std::vector<double> ss,cc;
 CapMarch(double d,double target):du(d),dw(.72*d),S(target),buffer(1.4*target),N(std::ceil((R+buffer)/du)+8),ang(0),f(N),k(N),y(N),h1(N),h2(N),h3(N),h4(N),h5(N),ss(N),cc(N) {
  for(int i=0;i<N;i++){
  double u=i*du;
  ss[i]=std::sin(kap*u);
  cc[i]=std::cos(kap*u);
  if(u>R){
  f[i][10]=radial_correction(u-R).dr/u;}h1[i]=h2[i]=h3[i]=h4[i]=f[i];}
 }
 int idx(double w0,double s0)const{double r=R+s0;
 return w0>=r?0:(int)std::floor(std::sqrt((r-w0)*(r+w0))/du);}
 double get(const std::vector<Row>&z,int i,int t)const{
  if(i<0){
  int parity=(t==1||t==3||t==5||t==7||t==9)?-1:1;
  return parity*z[-i][t];}
  return z[std::min(i,N-1)][t];
 }
 double u_derivative(const std::vector<Row>&z,int i,int t)const{return (get(z,i-2,t)-8*get(z,i-1,t)+8*get(z,i+1,t)-get(z,i+2,t))/(12*du);}
 // Evolution in w. Recover the normal from the two evolving tangent vectors.
 Row right_hand_side(const std::vector<Row>&z,int i,double w0)const{
  Row d{};
  double u=i*du;
  if(std::hypot(u,w0)<=R)return d;
  auto g=metric_data(u,w0);
  auto v=z[i];
  double l=kap+v[0],m=v[1],n=(m*m+g.q)/l,lu=u_derivative(z,i,0),mu=u_derivative(z,i,1);
  d[0]=mu+g.guw[0]*l+g.guw[1]*m-g.guu[0]*m-g.guu[1]*n;
  d[1]=(2*m*mu+g.qu-n*lu)/l+g.gww[0]*l+g.gww[1]*m-g.guw[0]*m-g.guw[1]*n;
  double U[3]={ss[i]+v[5],cc[i]+v[6],v[7]},V[3]={v[8],v[9],1+v[10]};
  double normal[3]={U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]};
  double norm=std::sqrt(1+g.t);
  for(int j=0;j<3;j++){
  d[2+j]=v[8+j];
  d[5+j]=g.guw[0]*U[j]+g.guw[1]*V[j]+m*normal[j]/norm;
  d[8+j]=g.gww[0]*U[j]+g.gww[1]*V[j]+n*normal[j]/norm;}
  return d;
 }
 void fill_outer_ghosts(std::vector<Row>&z,int upper){
 for(int i=upper+1;i<std::min(N,upper+7);i++)z[i]=z[upper];}
 double displacement_node(int i,int zidx,int component)const{
  int ww=std::round(w/dw);
  int lag=ww-std::abs(zidx);
  if(lag<0||lag>5||std::hypot(std::abs(i)*du,std::abs(zidx)*dw)<=R)return 0;
  const std::vector<Row>* buf[]={&f,&h1,&h2,&h3,&h4,&h5};
  double sign=(i<0&&component==1?-1.:1.)*(zidx<0&&component==2?-1.:1.);
  return sign*(*buf[lag])[std::abs(i)][2+component];
 }
 // Evaluate the actual tensor-product surface and its six material jets.
 void evaluate_surface(MaterialPoint p){
  double u=p.u,z=p.w,r=R+p.s,ex=u/r,ey=z/r;
  auto g=metric_data(u,z);
  double corner=4*du;
  double t=std::min(1.,std::max(0.,p.s/corner)),cut=t*t*t*(10+t*(-15+6*t));
  double d=30*t*t*(1-t)*(1-t)/corner,dd=(60*t-180*t*t+120*t*t*t)/(corner*corner);
  double cu=d*ex,cw=d*ey,cuu=dd*ex*ex+d*ey*ey/r,cuw=dd*ex*ey-d*ex*ey/r,cww=dd*ey*ey+d*ex*ex/r;
  double ss0=std::sin(kap*u),cc0=std::cos(kap*u);
  double pos[3],U[3],V[3],UU[3],UV[3],VV[3],duv[3],dvv[3];
  double mx=0;
  int m=(int)std::floor(u/du),n=(int)std::floor(z/dw);
  for(int c=0;c<3;c++){
  double h=0,hu=0,hw=0,huu=0,huw=0,hww=0;
   for(int i=m-2;i<=m+3;i++){
   auto a=quasi_basis(u/du-i);
   for(int j=n-2;j<=n+3;j++){
   auto b=quasi_basis(z/dw-j);
   double v=displacement_node(i,j,c);
    h+=v*a.v*b.v;
    hu+=v*a.d*b.v;
    hw+=v*a.v*b.d;
    huu+=v*a.q*b.v;
    huw+=v*a.d*b.d;
    hww+=v*a.v*b.q;}}
   hu/=du;
   hw/=dw;
   huu/=(du*du);
   huw/=(du*dw);
   hww/=(dw*dw);
   duv[c]=cut*hu+cu*h;
   dvv[c]=cut*hw+cw*h;
   pos[c]=(c==0?2*std::pow(std::sin(kap*u/2),2)/kap:(c==1?ss0/kap:z))+cut*h;
   U[c]=(c==0?ss0:(c==1?cc0:0))+duv[c];
   V[c]=(c==2)+dvv[c];
   UU[c]=(c==0?kap*cc0:(c==1?-kap*ss0:0))+cut*huu+2*cu*hu+cuu*h;
   UV[c]=cut*huw+cu*hw+cw*hu+cuw*h;
   VV[c]=cut*hww+2*cw*hw+cww*h;
   mx+=h*h*cut*cut;
  }
  auto dot=[](const double*x,const double*y){
  return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];};
  double a=2*(ss0*duv[0]+cc0*duv[1])+dot(duv,duv)-g.t*ey*ey,c=2*dvv[2]+dot(dvv,dvv)-g.t*ex*ex,b=ss0*dvv[0]+cc0*dvv[1]+duv[2]+dot(duv,dvv)+g.t*ex*ey;
  double ev=.5*(std::abs(a+c)+std::hypot(a-c,2*b));
  double normal[3]={U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]};
  double area=std::sqrt(dot(normal,normal));
  for(auto &z1:normal)z1/=area;
  double l=dot(UU,normal),m1=dot(UV,normal),n1=dot(VV,normal),k=(l*n1-m1*m1)/(area*area),tr=(dot(V,V)*l-2*dot(U,V)*m1+dot(U,U)*n1)/(area*area);
  double aK=g.q/(1+g.t),kn=.5*(std::abs(tr)+std::sqrt(std::max(0.,tr*tr-4*k)));
  rGram=std::max(rGram,ev);
  rGauss=std::max(rGauss,std::abs(k-aK));
  rT=std::max(rT,std::abs(aK));
  rCurv=std::max(rCurv,kn);
  rMove=std::max(rMove,std::sqrt(mx));
  if(p.s==S)rGB=std::max(rGB,std::abs(k-aK));
  if(p.j==0||p.j==512){
  double v=p.j==0?std::max(std::abs(pos[2]),std::max(std::abs(V[0]),std::abs(V[1]))):std::max(std::abs(pos[1]),std::max(std::abs(U[0]),std::abs(U[2])));
  rMirror=std::max(rMirror,v);}
  if(out && p.a==16){
  std::fprintf(out,"%.17g",p.q);
  for(auto v:{pos,U,V,UU,UV,VV})for(int c=0;c<3;c++)std::fprintf(out," %.17g",v[c]);
  std::fprintf(out,"\n");}
 }
 std::vector<MaterialPoint> sample_points;
 FILE *out=nullptr;
 double rGram=0,rGauss=0,rGB=0,rCurv=0,rT=0,rMirror=0,rMove=0;
 double bounds[3][3]{};
 // Exhaust every raw displacement coefficient or first difference used by
 // the local support proof. The comparisons include both signs of the axes.
 void audit_coefficients(int i){
  if(std::hypot(i*du,w)>R+S+8*du)return;
  if(!(kap+f[i][0]>.1))std::exit(2);
  for(int c=0;c<3;c++)if(!(std::abs(f[i][2+c])<1e-7)){
  std::fprintf(stderr,"coefficient magnitude");
  std::exit(3);}
  for(int mode=0;mode<3;mode++){
   if(mode==0 && std::hypot(i*du,w)>R+12*du)continue;
   double v[3]{};
   for(int c=0;c<3;c++){
   v[c]=f[i][2+c];
   if(mode==1)v[c]-=get(f,i-1,2+c);
   if(mode==2)v[c]-=h1[i][2+c];}
   double z=kap*(i*du),z2=z*z;
   double si=z*(1-z2/6+z2*z2/120),co=1-z2/2+z2*z2/24-z2*z2*z2/720;
   double scale=mode==2?dw:du;
   if(!(std::abs(v[0])+std::abs(v[1])+std::abs(v[2])<5e-5*scale && std::abs(si*v[0]+co*v[1])<2e-9*scale && std::abs(v[2])<2e-9*scale)){
   std::fprintf(stderr,"control test failed at %g %g %d\n",i*du,w,mode);
   std::exit(4);}
   bounds[mode][0]=std::max(bounds[mode][0],std::hypot(std::hypot(v[0],v[1]),v[2]));
   bounds[mode][1]=std::max(bounds[mode][1],std::abs(ss[i]*v[0]+cc[i]*v[1]));
   bounds[mode][2]=std::max(bounds[mode][2],std::abs(v[2]));
  }
 }
 void run(){
  for(int a=0;a<=16;a++)for(int j=0;j<=512;j++){
  double s=S*a/16,q=std::acos(-1.)*.5*j/512;
  sample_points.push_back({j==512?0:(R+s)*std::cos(q),j==0?0:(R+s)*std::sin(q),s,q,a,j});}
  std::sort(sample_points.begin(),sample_points.end(),[](MaterialPoint a,MaterialPoint b){return a.w<b.w;});
  size_t seen=0;
  long step=0;
  while(w<R+S+5*dw){
   int lo=std::max(0,idx(w+dw,0)-3),hi=std::min(N-5,idx(w,buffer));
   for(int i=std::max(0,lo-4);i<=std::min(N-1,hi+5);i++){
   h5[i]=h4[i];
   h4[i]=h3[i];
   h3[i]=h2[i];
   h2[i]=h1[i];
   h1[i]=f[i];}
   fill_outer_ghosts(f,hi);
   for(int i=lo;i<=hi;i++){
   k[i]=right_hand_side(f,i,w);
   for(int j=0;j<11;j++)y[i][j]=f[i][j]+dw*.5*k[i][j];}
   fill_outer_ghosts(y,hi);
   for(int i=lo;i<=hi;i++)k[i]=right_hand_side(y,i,w+dw*.5);
   for(int i=lo;i<=hi;i++)for(int j=0;j<11;j++)f[i][j]+=dw*k[i][j];
   step++;
   w=step*dw;
   for(int i=lo;i<=hi;i++)audit_coefficients(i);
   while(seen<sample_points.size() && (int)std::floor(sample_points[seen].w/dw)+3<=step)evaluate_surface(sample_points[seen++]);
  }
  for(int a=0;a<3;a++)std::printf("bounds %d: %.14g %.14g %.14g\n",a,bounds[a][0],bounds[a][1],bounds[a][2]);
  std::printf("actual spline points %zu Gram %.12g Kerror %.12g Kboundaryerror %.12g Ktarget %.12g kappa %.12g movement %.12g mirror %.12g\n",seen,rGram,rGauss,rGB,rT,rCurv,rMove,rMirror);
 }
};
int main(int argc,char** argv){
 if(argc<2 || argc>3){
 std::fprintf(stderr,"usage: cylinder du [ring.txt]\n");
 return 1;}
 double du=std::atof(argv[1]);
 if(!(du==4e-6 || du==2.5e-6 || du==1.5e-6 || du==9e-7))return 1;
 CapMarch m(du,.00006);
 if(argc==3){
 m.out=std::fopen(argv[2],"w");
 if(!m.out)return 1;}
 m.run();
 if(m.out && std::fclose(m.out))return 1;
 return std::fflush(stdout) != 0;
}
