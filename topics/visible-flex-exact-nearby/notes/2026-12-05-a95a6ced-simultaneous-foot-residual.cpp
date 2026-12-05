// Certify the complete angular residual of a trial waist-label lift on one time cell.
// The included radix-two evaluator is the one independently audited in R407.
#include "2026-12-05-a95a6ced-negative-jet-raw-audit.cpp"
extern "C" int astro_foot(const double *field,const double *l,const double *cf,const double *rad,
 int K,int M,int KF,int N,int sign,double h,double *out) {
 if ((N&(N-1))||N<=2*std::max(K+M,KF+M)||h<=0||std::abs(sign)!=1||
     std::numeric_limits<long double>::digits<64) return 1;
 tables(N);if(badroot||std::fegetround()!=FE_TONEAREST)return 2;
 std::vector<Y> tmp(N);
 std::vector<long double> fc(N),z(size_t(16)*N);
 auto at=[&](int j,int k)->long double&{return z[size_t(j)*N+k];};
 auto zero=[&](){std::fill(tmp.begin(),tmp.end(),Y{0,0});};
 auto reflect=[&](int k,Y q){tmp[k]=q;if(k) tmp[N-k]={q.r,-q.i};};
 zero();for(int k=0;k<=KF;k++)reflect(k,{cf[k],0});inverse(tmp);
 for(int k=0;k<N;k++)fc[k]=tmp[k].r;
 for(int j=0;j<4;j++){
  for(int t=0;t<2;t++){
   zero();for(int k=0;k<=K;k++){long double v=field[(t*4+j)*(K+1)+k];reflect(k,t?Y{v,0}:Y{0,v});}
   inverse(tmp);for(int k=0;k<N;k++)at(4*t+j,k)=tmp[k].r;
  }
  for(int r=0;r<2;r++){
   zero();for(int k=0;k<=M;k++){
    auto ptr=l+2*(j*(M+1)+k);Y v={ptr[0],ptr[1]};
    if(r)v={-2*k*v.i,2*k*v.r};reflect(k,v);
   }
   inverse(tmp);for(int k=0;k<N;k++) at(8+4*r+j,k)=tmp[k].r;
  }
 }
 long double peak=0;
 for(int i=0;i<N;i++){
  long double w[7]={},v[10]={};
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)
   w[a+b]+=rad[a]*at(b,i)+sign*rad[4+a]*at(4+b,i);
  for(int a=0;a<7;a++)for(int b=0;b<4;b++)v[a+b]-=w[a]*((b==0?1.0L:0.0L)+at(12+b,i));
  for(int b=0;b<3;b++)v[b]+=fc[i]*((b+1)*at(8+b+1,i)/h);
  long double row=0;for(auto q:v)row+=std::abs(q);
  peak=std::max(peak,row);
 }
 *out=double(peak);return 0;
}
