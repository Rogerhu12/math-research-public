// Angular verification of a finite Taylor slab. Inputs are exact binary64
// coefficient representatives. No approximation property of their generator
// is used. The Python driver encloses the analytic radial and infinite-clock
// data, omitted high time coefficients and Bernstein factors.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>
#include <limits>
#include <cfenv>
#include <cstdlib>
struct Y{long double r,i;};
static std::vector<Y> roots;static std::vector<int> rev;
static int held=0;
static bool badroot=false;
static void tables(int N){
 if(held==N)return;
 roots.assign(N,{1,0});rev.resize(N);int L=0;while((1<<L)<N)++L;
 for(int k=0;k<N;++k){unsigned v=k,r=0;for(int j=0;j<L;++j){r=2*r+(v&1);v>>=1;}rev[k]=r;}
 long double cs=-1,sn=0;int m=2;roots[0]={1,0};roots[1]={-1,0};
 for(m=4;m<=N;m*=2){
   if(m==4){cs=0;sn=1;}else{auto a=(1+cs)/2,t=std::sqrt(a); if(std::abs(t*t-a)>8*std::numeric_limits<long double>::epsilon())badroot=true;sn=sn/(2*t);cs=t;}
   // Repeated squaring in angle is avoided: each table power uses no more
   // than log2(N) complex products of principal half-angle rotations.
   for(int j=m/2-1;j>=0;--j){Y q=roots[j];roots[2*j+1]={q.r*cs-q.i*sn,q.r*sn+q.i*cs};roots[2*j]=q;}
 }
 held=N;
}
static void inverse(std::vector<Y>& a){
 int N=a.size();for(int j=0;j<N;j++)if(j<rev[j])std::swap(a[j],a[rev[j]]);
 for(int m=2;m<=N;m*=2){int half=m/2,dd=N/m;
  for(int j=0;j<N;j+=m)for(int k=0,index=0;k<half;k++,index+=dd){Y src=a[j+k+half],x=a[j+k],w=roots[index];
   Y b={w.r*src.r-w.i*src.i,w.i*src.r+w.r*src.i};
   a[j+k]={x.r+b.r,x.i+b.i};a[j+k+half]={x.r-b.r,x.i-b.i};
  }
 }
}
static Y phase(long double x,int dir){switch(dir&3){case 0:return{x,0};case 1:return{0,x};case 2:return{-x,0};default:return{0,-x};}}
static long double jet(const double* y,int d,int p,int M,int k){return y[2*((2*d+p)*(M+1)+k)+(p?0:1)];}
constexpr int MAXP=12;
static void multiply(const long double* x,const long double* y,long double* g,int d){for(int i=0;i<d;i++){long double t=0;for(int j=0;j<=i;j++)t+=x[j]*y[i-j];g[i]=t;}}
extern "C" int astro_slab(const double* coeff,const double* F,const double* R,int M,int N,int P,double h,double* mx,double* geom){
 if((N&(N-1))||P>MAXP||M*8+15>=N||h<=0||std::numeric_limits<long double>::digits<64)return 1;
 tables(N);if(badroot||std::fegetround()!=FE_TONEAREST)return 2;std::vector<Y> tmp(N);std::vector<long double> grid(size_t(P+1)*4*N),clock(N);
 auto at=[&](int j,int v,int k)->long double&{return grid[(size_t(j)*4+v)*N+k];};
 for(int j=0;j<=P;j++)for(int d=0;d<2;d++){
   std::fill(tmp.begin(),tmp.end(),Y{0,0});
   for(int k=0;k<=M;k++){long double u=jet(coeff,j,0,M,k),v=jet(coeff,j,1,M,k),fac=d?2*k:1;
    tmp[k]=phase(fac*(u+v),1+d);if(k)tmp[N-k]=phase(fac*(v-u),1-d);}
   inverse(tmp);for(int k=0;k<N;k++){at(j,2*d,k)=tmp[k].r;at(j,2*d+1,k)=tmp[k].i;}
 }
 std::fill(tmp.begin(),tmp.end(),Y{0,0});
 for(int k=0;k<=M+7;k++){tmp[k]={F[k],0};if(k)tmp[N-k]=tmp[k];}inverse(tmp);
 for(int k=0;k<N;k++)clock[k]=tmp[k].r;
 std::fill(mx,mx+2*P,0);std::fill(geom,geom+4,0);
 for(int k=0;k<N;k++){
  long double u[MAXP+1],v[MAXP+1],ur[MAXP+1],vr[MAXP+1];long double A[4]={};
  for(int j=0;j<=P;j++){u[j]=at(j,0,k);v[j]=at(j,1,k);ur[j]=at(j,2,k);vr[j]=at(j,3,k);
    A[0]+=std::abs(u[j]);A[1]+=std::abs(v[j]);A[2]+=std::abs(ur[j]);A[3]+=std::abs(vr[j]);}
  for(int m=0;m<4;m++)geom[m]=std::max(geom[m],double(A[m]));
  long double u2[MAXP],v2[MAXP],u3[MAXP],uv2[MAXP],vu2[MAXP],v3[MAXP],uur[MAXP],vvr[MAXP],uvr[MAXP],vur[MAXP];
  multiply(u,u,u2,P);multiply(v,v,v2,P);multiply(u,u2,u3,P);multiply(u,v2,uv2,P);
  multiply(v,u2,vu2,P);multiply(v,v2,v3,P);multiply(u,ur,uur,P);multiply(v,vr,vvr,P);
  multiply(u,vr,uvr,P);multiply(v,ur,vur,P);
  for(int j=0;j<P;j++){
   long double fu=(j+1)*u[j+1]/h,fv=(j+1)*v[j+1]/h,gu=0,gv=0;
   for(int i=0;i<=j;i++){int m=j-i;long double a=R[i],ak=R[P+i],b=R[2*P+i],bk=R[3*P+i];
     fu+=b*(u[m]+u3[m])+bk*uv2[m];fv+=b*(vu2[m]-v[m])+bk*v3[m];
     gu+=a*uur[m]+ak*vvr[m];gv+=a*(uvr[m]-vur[m]);
   }
   mx[j]=std::max(mx[j],double(std::abs(clock[k]*fu-gu)));
   mx[P+j]=std::max(mx[P+j],double(std::abs(clock[k]*fv-gv)));
  }
 }
 return 0;
}

extern "C" int astro_rim(const double* y,const double* F,int M,int N,double* out){
 if((N&(N-1))||N<=2*(M+7))return 1;tables(N);if(badroot||std::fegetround()!=FE_TONEAREST)return 2;
 std::vector<Y> tmp(N);std::vector<long double> u(N),v(N),ur(N),vr(N);
 for(int d=0;d<2;d++){
  std::fill(tmp.begin(),tmp.end(),Y{0,0});
  for(int k=0;k<=M;k++){long double a=jet(y,0,0,M,k),b=jet(y,0,1,M,k),g=d?2*k:1;
   tmp[k]=phase(g*(a+b),1+d);if(k)tmp[N-k]=phase(g*(b-a),1-d);}
  inverse(tmp);for(int i=0;i<N;i++){(d?ur:u)[i]=tmp[i].r;(d?vr:v)[i]=tmp[i].i;}
 }
 std::fill(tmp.begin(),tmp.end(),Y{0,0});
 for(int k=0;k<=M+7;k++){tmp[k]={F[k],0};if(k)tmp[N-k]=tmp[k];}inverse(tmp);
 long double maxU=0,maxV=0,maxUr=0,maxVr=0,minV=1e30,maxB=0,minBt=1e30,maxBt=-1e30;
 long double primitive=0,low=0,high=0;
 for(int i=0;i<N;i++){
   long double f=tmp[i].r; if(-v[i]<.1L||f<.5L)return 3;
   long double b=u[i]/v[i],bt=(ur[i]/v[i]-u[i]*vr[i]/(v[i]*v[i]))/f;
   minV=std::min(minV,-v[i]);maxU=std::max(maxU,std::abs(u[i]));maxV=std::max(maxV,std::abs(v[i]));
   maxUr=std::max(maxUr,std::abs(ur[i]));maxVr=std::max(maxVr,std::abs(vr[i]));maxB=std::max(maxB,std::abs(b));
   minBt=std::min(minBt,bt);maxBt=std::max(maxBt,bt);
   primitive+=b*f/N;low=std::min(low,primitive);high=std::max(high,primitive);
 }
 long double a[]={maxU,maxV,maxUr,maxVr,minV,maxB,minBt,maxBt,high-low};
 for(int i=0;i<9;i++)out[i]=double(a[i]);return 0;
}
