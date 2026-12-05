// Exact material-circle quadrature for the low circular rows of the R407 donor.
#include "2026-12-05-a95a6ced-negative-jet-raw-audit.cpp"
static Y mulc(Y a,Y b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
extern "C" int astro_circular(const double* s,const double* F,int M,int N,int K,double* out){
 if((N&(N-1))||N<=2*(M+7)||K<0||K>128)return 1;
 tables(N);if(badroot||std::fegetround()!=FE_TONEAREST)return 2;
 std::vector<Y> z(N);std::vector<long double> v(N),f(N),q(K+1);
 for(int k=0;k<=M;k++){long double a=jet(s,0,1,M,k);z[k]={a,0};if(k)z[N-k]=z[k];}
 inverse(z);for(int i=0;i<N;i++)v[i]=z[i].r;
 std::fill(z.begin(),z.end(),Y{0,0});for(int k=0;k<=M+7;k++){z[k]={F[k],0};if(k)z[N-k]=z[k];}
 inverse(z);for(int i=0;i<N;i++)f[i]=z[i].r;
 std::fill(z.begin(),z.end(),Y{0,0});for(int k=1;k<=M+7;k++){long double a=static_cast<long double>(F[k])/(2*k);z[k]={0,-a};z[N-k]={0,a};}
 inverse(z);
 constexpr long double pi=3.141592653589793238462643383279502884L;
 for(int i=0;i<N;i++){
  if(-v[i]<=.1L||f[i]<.5L)return 3;
  long double x=2*(z[i].r+(static_cast<long double>(F[0])-1)*pi*i/N);
  if(std::abs(x)>.75L)return 4;
  Y rot{1,0},term{1,0};for(int j=1;j<=28;j++){term={-term.i*x/j,term.r*x/j};rot={rot.r+term.r,rot.i+term.i};}
  Y b=mulc(roots[i],rot),pow{1,0};long double wt=-f[i]/v[i];
  for(int j=0;j<=K;j++){q[j]+=wt*pow.r;pow=mulc(pow,b);}
 }
 for(int j=0;j<=K;j++)out[j]=double(q[j]/N);return 0;
}
