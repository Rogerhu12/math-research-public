// Evaluate the whole frozen rim against the 48 exact material-angle harmonics.
#include "2026-12-05-a95a6ced-negative-jet-raw-audit.cpp"
static Y product(Y a,Y b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
extern "C" int astro_compare_trial(const double* spec,const double* F,const double* weights,int count,int M,int N,double* result){
 if(count<1||count>2048)return 5;
 if((N&(N-1))||N<=2*(M+7))return 1;
 tables(N);if(badroot||std::fegetround()!=FE_TONEAREST)return 2;
 std::vector<Y> tmp(N);std::vector<long double> u(N),v(N),ur(N),vr(N),clock(N);
 for(int d=0;d<2;++d){
   std::fill(tmp.begin(),tmp.end(),Y{0,0});
   for(int k=0;k<=M;++k){long double x=jet(spec,0,0,M,k),y=jet(spec,0,1,M,k),g=d?2*k:1;
    tmp[k]=phase(g*(x+y),1+d);if(k)tmp[N-k]=phase(g*(y-x),1-d);}
   inverse(tmp);for(int i=0;i<N;++i){(d?ur:u)[i]=tmp[i].r;(d?vr:v)[i]=tmp[i].i;}
 }
 std::fill(tmp.begin(),tmp.end(),Y{0,0});
 for(int k=0;k<=M+7;++k){tmp[k]={F[k],0};if(k)tmp[N-k]=tmp[k];}
 inverse(tmp);for(int i=0;i<N;++i)clock[i]=tmp[i].r;
 std::fill(tmp.begin(),tmp.end(),Y{0,0});for(int k=1;k<=M+7;++k){long double z=static_cast<long double>(F[k])/(2*k);tmp[k]={0,-z};tmp[N-k]={0,z};}
 inverse(tmp);
 constexpr long double pi=3.141592653589793238462643383279502884L;
 std::vector<long double> integrand(N);
 long double mx=0,lo=1e15L,hi=-1e15L,ph=0;
 for(int i=0;i<N;++i){
   if(-v[i]<.1L||clock[i]<.5L)return 3;
   long double z=2*(tmp[i].r+(static_cast<long double>(F[0])-1)*pi*i/N);
   if(std::abs(z)>.75L)return 4;
   Y term{1,0},rotation{1,0};for(int k=1;k<=28;++k){term={-term.i*z/k,term.r*z/k};rotation={rotation.r+term.r,rotation.i+term.i};}
   Y base=product(roots[i],rotation),power{1,0};
   long double target=0,der=0;
   for(int k=1;k<=count;++k){power=product(power,base);target+=weights[k-1]*power.i;der+=static_cast<long double>(2*k)*weights[k-1]*power.r;}
   long double b=u[i]/v[i],bt=(ur[i]/v[i]-u[i]*vr[i]/(v[i]*v[i]))/clock[i]-der;
   mx=std::max(mx,std::abs(b-target));lo=std::min(lo,bt);hi=std::max(hi,bt);ph=std::max(ph,std::abs(z));
   integrand[i]=(b-target)*clock[i];
 }
 long double sum=0,minsum=0,maxsum=0;
 for(int i=0;i<N;++i){sum+=(integrand[i]+integrand[(i+1)%N])/(2*N);minsum=std::min(minsum,sum);maxsum=std::max(maxsum,sum);}
 // The terminal integrand in the composite trapezoid uses the periodic raw
 // field; a nonunit stored clock mean is charged separately by the driver.
 long double vals[]={mx,lo,hi,pi*(maxsum-minsum),v[0],v[N/2],ph};
 for(int j=0;j<7;++j)result[j]=double(vals[j]);return 0;
}

extern "C" int astro_compare48(const double* spec,const double* F,const double* weights,int M,int N,double* result){
 return astro_compare_trial(spec,F,weights,48,M,N,result);
}
